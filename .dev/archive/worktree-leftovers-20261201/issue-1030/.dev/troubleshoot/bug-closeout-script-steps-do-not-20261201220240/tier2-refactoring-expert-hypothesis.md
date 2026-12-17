# Hypothesis: settle.sh has no merge check of its own, and the smallest correct fix is one jq test on one `mergedAt` read per step, with the guard placed inside `load_pr` for issue and audit

**Agent**: refactoring-expert (troubleshoot-analyst worker, lens only)
**Tier**: 2
**Timestamp**: 2026-12-01T22:12:30Z
**Cause class**: Logic regression (missing guard); the check was never written.
**Claim class**: `mixed` (missing guard is `static_defect`; what a hand-run prints is `runtime_behavior`)
**Evidence class**: `source_static`
**Verdict direction**: `AFFIRM` (agrees with Tier 1 on cause and on the new token; extends on placement, entry interface, audit-test coupling and plugin sync)
**Consistency with docs**: conflicts. `SKILL.md:62` puts the only merge precondition in the model's wave 1; `SKILL.md:63` and `docs/designs/sc-closeout.md:187` say the rule lives in the script, but only `--match differs` is checked there.
runs-in=not required (execution-locus SAME-ENV: yes)

## Claim

Every `settle.sh` step takes its merge decision only from `--match differs` (issue :792, audit :869, evidence :940, entry :1103, task :1183). No step tests whether the target PR merged. `load_pr` (:763) fetches `mergedAt` and tests only `type == "object"` (:765), so an open PR flows into reads and writes. The smallest fix is one `(.mergedAt // "") != ""` test per step, after the `differs` gate and before any step output or GitHub or Orca write, reusing the PR read each step already makes (one small read for entry and task), plus one closed `why` token, `not_merged`.

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | source_citation | `settle.sh:759-769` | `load_pr` requests `mergedAt`, never tests it. `cmd_issue` calls it at :801, `cmd_audit` at :875, both after `make_work` (:797, :874), a scratch `mktemp -d` (:103-105), not a GitHub write. |
| E2 | source_citation | `settle.sh:944-958` | `cmd_evidence`: `mktemp -d` :947, issue read :953, PR read with `mergedAt` :956. `ev_fail` (:906-913) removes `EV_DIR` only when non-empty, so moving the PR read above :947 is safe. |
| E3 | source_citation | `settle.sh:1084-1137, 1158-1197` | `cmd_entry` has no PR argument and no `resolve_repo`. `cmd_task` parses PR (:1160), `resolve_repo` :1186, usage check :1187-1190, `not_reached` branch :1194-1197. |
| E4 | source_citation | `settle.sh:219-230, 1144-1154, 941, 1104` | Four printers: `issue_out` (ISSUE and AUDIT), `task_out`, inline printf for EVIDENCE and ENTRY. One shared printing function cannot serve all steps. |
| E5 | source_citation | `tests/skills/test_closeout_protocol.py:4097-4109` | A test collects `issue_out (\w+) (how|why)=(\w+)` from only the bodies of `cmd_audit`, `load_pr`, `find_issue`, `read_issue` and requires the `why` set to equal `AUDIT_WHY_TOKENS` (:4026-4034). A guard in a new top-level function is invisible to it; a guard in `load_pr` is seen, and the test then requires `not_merged` in four skill files (:4058-4095). |
| E6 | source_citation | `Makefile:109-157, 65-87`; `scripts/build_superclaude_plugin.py:17,47` | `sync-dev` writes only `.claude/{skills,agents,commands/sc,hooks,templates}`; `build-plugin` writes `dist/plugins/superclaude`; `sync-plugin-repo` rsyncs dist to `../SuperClaude_Plugin`. No target writes `plugins/`. |
| E7 | source_citation | `tests/commands/test_closeout_command.py:135-152` | Parity test: equal file tree and equal bytes for every file of `plugins/superclaude/skills/sc-closeout-protocol/`, plus exec bit on both scripts. Its docstring says `build-plugin` copies verbatim, which contradicts the Makefile. |
| E8 | source_citation | Glob and Grep on both trees | Same 13 files in both. Plugin `settle.sh` has `merge_differs` at 4 sites (:775, :870, :1033, :1113); grep for `audit` gives 0 hits in the plugin tree and 28 hits in 5 src files (`SKILL.md`, `refs/result.md`, `refs/settle.md`, `scripts/settle.sh`, `templates/result.md`). So 5 files differ from src today and the parity test fails today for them (inferred from greps; not run). |
| E9 | behaviour-definition | row 1 (bound by the parent) | `gh pr view --json mergedAt` is null for an open or closed-unmerged PR. |

## Proposed Fix

(1) Function and call order. No single shared function, because the four printers differ (E4); the shared part is the jq predicate `(.mergedAt // "") != ""`, placed after the `differs` gate and before any output or write:
- issue and audit: edit `load_pr` (:763-765): after the object test add `jq -e '(.mergedAt // "") != ""' >/dev/null 2>&1 <<<"$PRJ" || { ISSUE_N=$OPT_ISSUE; issue_out escalated why=not_merged none; }`. One PRJ read, no second gh call; a failed read keeps `issue_lookup_failed`. The literal `issue_out escalated why=not_merged` line keeps the E5 test seeing it; `find_issue` (:803, :880) is not reached.
- evidence: move the `tpr=$(gh pr view ...)` read and its two `ev_fail` checks (:956-958) above `mktemp` (:947), after `resolve_repo` (:944); declare `tpr` earlier; then `jq -e '(.mergedAt // "") != ""' <<<"$tpr" >/dev/null 2>&1 || { printf 'EVIDENCE escalated why=not_merged\n'; exit 1; }` (same shape as :941). A failed read keeps `ev_fail` (`EVIDENCE fail why=gh_failed`).
- task: after the usage check (:1190), before the `not_reached` branch (:1194), one `gh pr view "$PR" --repo "$GH_REPO" --json mergedAt` read; failed read or non-object gives `task_out escalated why=task_lookup_failed`; empty `mergedAt` gives `task_out escalated why=not_merged`. The usage check stays first so exit-2 usage errors do not depend on the network.
- entry: after the `differs` check (:1103), before the `--issue-open` branch (:1107): `resolve_repo` and the same read; failed read gives `ENTRY escalated key=%s why=entry_command_failed`; empty `mergedAt` gives `ENTRY escalated key=%s why=not_merged`. The guard also runs before `already_final how=issue_open`.

(2) Token `not_merged`; sentence "The pull request has not merged, so nothing was checked and nothing was changed. Run closeout again after it merges." Anchors that must list it: `refs/settle.md:25` (EVIDENCE shape), `:28` (audit why list), `:32` (closed why set), `:36` (checked-first paragraph), `:61-62` (new `| any | not_merged | ... |` row; `cmd_check` at `settle.sh:132` picks up `any` rows with no code change); `refs/result.md:27`; `templates/result.md:12`; `SKILL.md:67`, `:63`, `:89` (hand-run guard note and a new error-table row); `docs/designs/sc-closeout.md:235`, `:285`, `:412`, `:187`; `settle.sh:14-22` (header comment); `tests/skills/test_closeout_protocol.py:4026-4034` (`AUDIT_WHY_TOKENS`).

(3) Entry interface: `--pr <PR>` required (an optional flag leaves a hand-run `entry --key k` writing the report entry on an open PR). Parse with `parse_pr "$2"` and `need_value`; missing flag gives `setfail usage "entry needs --pr"` (exit 2). Callers to change: `SKILL.md:66`, `refs/result.md:66`, usage lines at `settle.sh:17` and `docs/designs/sc-closeout.md:180` and `:359`, `refs/settle.md:36`, and six test calls `test_closeout_protocol.py:2886`, `:2894`, `:2901`, `:2905`, `:3099`, `:3118` (each also needs a fake `gh pr view` answer carrying `mergedAt`, because entry tests currently make no gh calls). Not read: `docs/designs/sc-closeout.md:232`, `:333-334`, `:361`.

(4) Plugin twin: file lists identical but five files already differ (E8), so the parity test (E7) fails today. Nothing in the Makefile or build script writes `plugins/` (E6): the twin is a hand-maintained mirror. After the src edit, copy the skill directory from src to plugins keeping exec bits (for example `rsync -a src/superclaude/skills/sc-closeout-protocol/ plugins/superclaude/skills/sc-closeout-protocol/`); all 13 files incl. the five that drift. Stage `plugins/` and `src/` only, never `.claude/`.

Tests: new cases in `test_closeout_protocol.py` (style of :1654-1658) for open and closed-unmerged PR on each of the five steps asserting `escalated why=not_merged`, exit 1, only the PR read among gh calls, no orca call, report command, marker note or evidence dir; a failed PR read keeps the step's lookup token; `--match differs` on an open PR still prints `merge_differs` with zero gh calls; `entry` without `--pr` exits 2.

## Confidence

Self-reported: 0.78 (source_static cap applies).
- Evidence grounding: 1.0.
- Runtime check: 0.5. No executed run.
- Symptom coverage: 1.0.
- Reproducibility fit: 0.5.
- Fix directness: 1.0.
- Domain coherence: 0.5. Existing fixtures were not read and may lack `mergedAt`.

## Risks

- Every existing test fixture whose fake `gh pr view` answer lacks a non-empty `mergedAt` now stops at `not_merged`; the fixture helper was not read, so this could be many tests.
- A merged PR whose API answer has an empty `mergedAt` is refused.
- Evidence now reads the PR before the issue; a test pinning the order of gh calls could break.
- The plugin mirror is out of sync before this fix; copying only the changed files keeps the parity test failing.

## If I'm wrong, it's probably because...

Between `:803` and `:840`, or in `find_issue` / `read_issue` (`:250` onward), `mergedAt` is already tested. The Tier 1 worker, the root-cause worker and the parent report none.

## Falsification standard

A captured hand-run of `settle.sh issue <open-PR>` with fake gh that prints `escalated` for a reason other than `merge_differs` before any write refutes the claim. A hand-run of `settle.sh entry --key k --issue-open` printing `already_final` today, with no PR argument at all, supports it.

## Evidence classification

- **Claim class**: `mixed`.
- **Evidence class**: `source_static`.
- **Runtime check performed?**: no. This lens has no shell.
- **If REFUTE verdict, coverage statement**: Not applicable (AFFIRM).

## Alternatives considered

- A shared `require_merged` function: rejected for issue and audit (the E5 test reads only four function bodies; four printers differ). A shared predicate with per-step output is the minimum. (Tier 1 and root-cause proposed a shared function; this differs in placement only.)
- A new gh read in `load_pr`: rejected; `PRJ` already carries `mergedAt`.
- Optional `--pr` for entry: rejected; a hand-run without it keeps the hole.
- Gate in `branch-landed.sh` only: rejected; the hand-run bypasses wave 1.

## Grounding gaps

- The `Scratch` fake-gh fixtures and every test that calls issue, audit, evidence or task were not read; whether their default PR JSON carries `mergedAt` is unknown.
- `docs/designs/sc-closeout.md` lines :232, :333, :334, :351, :361, :497+ were not read; the anchors in (2) are a floor.
- `producers.md` was not read; `not_merged` is a new token with no existing producer.
- Plugin drift is inferred from Glob and Grep, not from a byte diff; the parity test was not run.
