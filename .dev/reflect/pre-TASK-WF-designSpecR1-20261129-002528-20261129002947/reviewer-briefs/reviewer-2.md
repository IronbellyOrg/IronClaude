# Reviewer brief 2 (persona: qa, model class: opus)

You are reviewer 2 of the Tier 2 ensemble for a UC-1 (pre-execution) review. You are read-only: you return your card as your final reply and write nothing; the orchestrator saves it to `/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/reviewer-cards/reviewer-2-card.md`.

What is reviewed: the plan `/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md` (14 tasks, phase P0 only) against its driving spec `/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md` (the design for issue 721 in sections 1 to 11, plus section 12, the revision list). Both files are on disk; Read them in full as needed. The plan defers phases P1 to P3 on purpose (plan line 19); judge P1 to P3 content only for whether the statement of the deferral is sound, not as a missing deliverable.

This plan REPLACES an earlier plan whose review (`/home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/REPORT.md`) found 9 Blocking, 9 Medium and 6 HIGH invariant findings; section 12 of the spec lists them. Check that each Blocking finding of section 12.1 is fixed in the plan text, that the findings of section 12.2 are not repeated, and above all look for NEW defects that the repair introduced (a regenerated plan often fixes the listed findings and reintroduces the same classes elsewhere).

Independence: do not assume the Tier 1 card below is right. Verify each claim of it by Reading the cited lines, then look for defects it missed. Ground every finding at a `path:line` that you have Read. Rules for this job:
- Grade each finding by the Review severity rule in your agent file: start the description with `Blocking (Decision):`, `Blocking (Missing):`, `Blocking (Safety):`, `Medium:` or `Note:`, name the affected action for a Blocking grade, and say which limb applies. HIGH, MEDIUM and LOW labels are information only.
- Persona lens: qa.
- Defect classes worth checking in plans of this kind: an acceptance line that cannot fail or cannot be run as written; a field, flag or file that one task writes and no task reads (or the reverse); a task that needs a module, file or value that a later task creates; a global Constraint that a later task contradicts; a verification step that cannot see untracked files, tags or refs, or that fails on state that already existed; a number, name or line in the plan that differs from the spec; a spec requirement for phase P0 that no task delivers; an owner value fixed by an acceptance line.
- Reply format (Markdown, nothing else). Keep the whole reply under 3500 characters if you can, because a longer reply is cut off by the harness: use short cells and repository-relative paths, no repeated absolute prefixes, and put detail in the Evidence cell only where needed.
  1. `# Reviewer 2 card` with lines `Persona: qa`, `Model class: opus`.
  2. `## Findings`: a table with columns `#`, `Grade`, `Location (path:line)`, `What is wrong and the affected action`, `Evidence (path:line, quoted)`, `Fix`. Escape any pipe character inside a cell as `\|`.
  3. `## Coverage verdict`: for the spec items in your coverage slice, one line each for those you disagree with the matrix on, with the plan line that proves it.
  4. `## Confirmed T1 findings`: one line each for G1 to G5 of the T1 card (confirmed, changed grade, or not confirmed with the reason).
  5. `## Notes`: anything you could not verify and why.

Extra instruction for the qa persona: Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Walk every row marked unmapped, and every row marked matched whose scope is P1, P2 or P3 (a word overlap is not delivered work).

## T1 card excerpt


Parsed requirement ids: 0 in both files (the spec labels requirements `FR-n`, `O-n`, `DD-n`). Pass 2 produced 81 quote-pinned rows (the 56 of the first run, whose spec lines are unchanged, plus 25 for section 12 of the revised spec), none dropped (`artifacts/coverage-matrix.json`). 81 inferred rows exceed 0 parsed rows, so `coverage_degraded: parsed-sparse` forbids a Tier 1 stop.

- Union coverage by the containment rule: 47 of 81 matched, `coverage_pct_union` 0.5802, `S_dev_density` 0.4198 (first run: 0.3929 and 0.6071).
- 35 of the 81 rows belong to the deferred phases P1 to P3 (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:19`); 9 of them matched by word overlap only.
- 46 rows are P0. 38 matched (0.8261). The 8 unmatched P0 rows are INF-009, 035, 053, 054, 055 (delivered in substance, as in the first run) and INF-065, 066, 070 (rebuild after the registry exists, the saved commit for the scope check, the empty-population guard), which the plan delivers in Task 11, Task 1 and Task 14, and Task 5 (`.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:84`) in different words.
- The nine Blocking findings of the first review are each addressed in the new text: the scope check (Task 1 baseline at line 37, Task 14 `scope_check.py` at line 192), table rebuild-twice (Task 10 and Task 11 acceptance), proposal version and recording place (Task 14 body, line 192), first-commit acquisition and start resolution (Task 4, line 71, and Task 8, line 120), the manifest hash moved to Task 6 (line 95), thin status at floors 5, 10 and 15 (Tasks 12 and 13), gap rule and thresholds in the manifest (Task 6, line 95), the widened Constraint (line 22), and the classifier handoff (Task 11, line 155).


## Grounding hunks

codegraph run state: index_state=unlisted checked_at=2026-11-29T00:25:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-721 projectPath=not-used (codegraph unavailable; use Read, Grep and Glob only)

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md:1-281

````markdown
---
title: "Design: evidence-based claim estimate (#721)"
type: architecture
format: spec
status: draft for owner approval (Clay)
input: .dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md
created: 2026-11-28T23:09:21Z
---

# Design: evidence-based claim estimate (#721)

Grounding: graph:absent (the codegraph server disconnected during this session; every lookup below was done with Glob, Grep and Read at commit 44e877319 of `integration`).

This design turns the merged requirements (71 requirements FR-1..FR-71, 21 owner decisions O-1..O-21, `merged-requirements.md`) into components, files, data formats and a build order. It makes no code change. It decides the points the requirements left open (section 9) and names what still needs Clay (section 10). Nothing under `src/` is built before Clay approves the evidence and this design (FR-66); the first phase therefore builds no product code.

## 1. Phases and gates

The four phases follow the requirements' "switch" structure. The headline `Effort estimate:` is today's number until phase 2.

| Phase | What it delivers | Touches `src/`? | Gate to leave the phase |
|---|---|---|---|
| P0 Evidence | The dataset snapshot, per-class distributions with n, the thin-class list, the coverage report, a back-test design and a proposal for Clay | No. Tools live under `.dev/estimation/tools/` | Clay's written approval of the snapshot and the proposal (FR-66) |
| P1 Shadow | New lines in the summary that no rule reads: breakdown, class line, basis; the estimate agent, filter, lookup script, registry, definitions file, table; the CLI that rebuilds data | Yes, additive only | FR-46 tests pass; Clay approves each registry with its per-claim table (FR-34) |
| P2 Switch | One commit after #772 merges: new definitions become launch inputs, the guess leaves the accuracy worker, the cutoff decision, every restated copy, tests | Yes | Clay's written approval of the before-and-after route table (FR-48) |
| P3 Adoption | A class-based arm replaces the breakdown Total as headline only if the pre-registered acceptance rule passes | Table header only | Acceptance rule passes (FR-59) |

P0 produces the "first deliverable" the owner asked for. P1 to P3 are planned here so the plan can be approved as a whole, but the plan must say that executing P1 starts only after the P0 approval is on record.

## 2. Component map

```text
 .dev/estimation/                 (project data, never read at claim time, FR-64)
   tools/            P0 scripts (throwaway, tested)  --promoted to the CLI in P1-->
   dataset/<snapshot>/{raw/*.json, dataset.jsonl, rejects.jsonl, manifest.json}
   subsystems.json   registry (one per repository, reviewed by PR)
   preregistration.json   back-test rules, frozen before any estimate (FR-54, FR-55)
   shadow/           prospective records collected from claims (P1 on)

 src/superclaude/cli/estimate/     package code, P1 (build-dataset, build-table, backtest, collect)
        |  builds
        v
 src/superclaude/skills/sc-issue-protocol/            installed to ~/.claude/skills/
   data/estimate-table.json        aggregate-only table, git-versioned (FR-65)
   refs/estimate.md                definitions + one constants block (FR-27, FR-36)
   scripts/estimate_filter.py      facts file for the estimate agent (FR-39, FR-40)
   scripts/estimate_lookup.py      validate, subsystem ids, Total, class lookup, basis (FR-17..FR-23)
   templates/issue-summary.md      +Estimate basis line, +## Effort breakdown section
   refs/claim.md                   Wave 4 step 4b, Wave 5 step 3 label (FR-45)
 src/superclaude/agents/issue-estimator.md   new agent, no Bash (FR-42)
 src/superclaude/hooks/scripts/estimate-agent-guard.sh   PreToolUse guard (FR-42, FR-43)
```

Data flows one way: records (P0 and `collect`) feed the table; the table, registry and definitions feed the lookup script; the lookup script writes the summary lines; Wave 5 reads the summary lines. No component reads upstream of the one before it, and the claim never rebuilds the table (FR-64).

Why this split: `src/superclaude/cli/` code is not installed into `~/.claude/` (CLAUDE.md "Never Hardcode `src/superclaude/` Paths"), so everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"` like `origin_repo.py` and `orca_worktree.py` today. Dataset building and back-testing are developer tools and live in the package, behind one new command group `superclaude estimate`, registered in `src/superclaude/cli/main.py` next to `issue-watch` and `issue-pipeline` (`main.py:579,583`).

## 3. Data formats

JSON throughout the installed side: the installed scripts are stdlib-only and the package supports Python 3.10 (`pyproject.toml:16`), which has no `tomllib`; there is no YAML parser in the stdlib.

### 3.1 Dataset record (P0 and `build-dataset`)

One line of `dataset.jsonl` per issue, keys in a fixed order, no key omitted, null for unknown (FR-1, FR-7):

`schema_version`, `record_key` (`<owner>/<repo>#<n>`, lower case), `repo`, `issue_number`, `issue_url`, `completion_reason`, `issue_type`, `create_time_complexity`, `claim_complexity`, `claim_estimate_hours`, `claim_estimate_source`, `claim_created_at`, `claim_updated_at`, `claimant_kind`, `start_at`, `start_kind`, `merged_prs` (each `number`, `url`, `merged_at`, `link_channel`, `changed_paths`), `closed_at`, `end_at`, `end_kind`, `elapsed_hours`, `active_hours_by_threshold` (list of `idle_seconds`, `union_hours`, `summed_hours`), `active_coverage`, `subsystems` (from the registry, or null with no registry), `quality_flags`, `sources` (each `kind`, `locator`, `content_hash`).

Rules that make the file reproducible (FR-9): keys sorted by a fixed list, numbers printed with `repr` of a `Decimal`, no timestamps of the run in any file, snapshot id = first 12 hex characters of the SHA-256 of the manifest's policy and source hashes. Raw `gh` JSON is stored under `raw/` with a `.sha256` beside each file, and the query text under `manifest.json`.

### 3.2 Table (`data/estimate-table.json`)

```json
{
  "header": {
    "schema_version": "1", "snapshot_date": "<date>", "source_commit": "<sha>",
    "dataset_sha256": "<sha>", "registry_sha256": "<sha>", "definitions_sha256": "<sha>",
    "repositories_covered": ["<owner>/<repo>"], "policies": {"gap_rule": "min(gap,T)",
    "idle_thresholds_s": [], "primary_idle_s": null, "clock_end": null, "range_quantiles": []},
    "adopted_arm": null
  },
  "classes": [
    {"key": "feature|complex", "threshold_s": 900, "n": 0, "p25": null, "p50": null,
     "p75": null, "range_hi": null, "min": null, "max": null}
  ]
}
```

No issue number appears (FR-14). There is no stored `thin` field: thin is computed from the floor at lookup (FR-23). Every empty list or null above is a value Clay sets (O-1, O-2, O-3, O-6); the file is valid with them empty, and then every class is thin.

### 3.3 Registry (`.dev/estimation/subsystems.json`, in the repository, not the skill folder)

```json
{"schema_version": "1", "repository": "<owner>/<repo>",
 "ignore": [".dev/", ".claude/"],
 "entries": [{"name": "...", "capability": "...", "boundary": "...",
              "prefixes": ["src/.../"], "restates": []}]}
```

The file lives in the repository because an entry for this skill names `src/superclaude/skills/...` and the existing test fails on that text anywhere in the skill folder (`tests/skills/test_issue_protocol.py:972-983`, FR-35). `restates` lists the entry names whose sources a doc entry restates; a restating path counts 0 only when the change also touches a listed source, else 1 (FR-28). The fixed path is named once in `refs/estimate.md` (FR-27); a repository without the file gets today's behaviour (FR-30).

### 3.4 Constants block in `refs/estimate.md`

One fenced block, the only machine-read part of the definitions file:

```json
{"estimate_constants": {"phase": 1, "floor": null, "registry_path": ".dev/estimation/subsystems.json",
 "table_path": "data/estimate-table.json", "primary_idle_s": null, "band_simple_medium_h": null}}
```

`phase` is `1`, `2` or `3` and changes only in the switch commit (to 2) and in an adoption commit (to 3). `floor: null` means every class is thin (FR-23). `band_simple_medium_h: null` keeps today's simple and medium bands until O-5 is decided. A test reads this block and the table header and fails when `definitions_sha256` or `registry_sha256` differ (FR-67).

### 3.5 Summary file lines per phase

| Line | Phase 1 (shadow) | Phase 2 (switch) | Phase 3 (adopted) |
|---|---|---|---|
| `- Type:` | accuracy worker | accuracy worker | accuracy worker |
| `- Complexity:` | accuracy worker (today's rubric) | lookup script | lookup script |
| `- Effort estimate: N hours` | accuracy worker (today's number) | lookup script, = `Total:` | lookup script, = class p50, else coarser key, else `Total:` |
| `- spec-route:` | accuracy worker | orchestrator, derived from the two lines above | same |
| `- Estimate basis:` | lookup script, not read by any rule | lookup script, not read by any rule | lookup script |
| `## Effort breakdown (worker estimate, not measured[, not used for routing])` | lookup script, written from the estimate agent's output | same, without "not used for routing" | same |

`Estimate basis:` takes one of these forms (the form list FR-21 needs, which the requirements left open): `reference class <key> (n=<n>, p50 <h>, range <lo>-<hi> h, snapshot <date> <short sha>)`; `thin evidence (class <key>, n=<n>[, observed <min>-<max> h], snapshot <date> <short sha>)`; `no records for class <key>`; `no adopted reference class: worker breakdown total`; `no subsystem registry for <repo>`; `no table: <cause>` where `<cause>` is `missing`, `invalid`, `unsupported schema`, `registry changed since table <date>`, `definitions changed since table <date>` or `repository not covered`; `estimate job: <failure cause>` (phase 1 only); `no predicted paths`. The headline line is always `- Effort estimate: <number> hours` (FR-15); the lookup script's JSON output carries `headline_hours` and refuses to print anything else on that line.

The breakdown lines keep a fixed grammar so a test can parse them: `- <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>` followed by `- Total: <hours> hours`. `<id>` is the registry entry name assigned by the script, never by the worker (FR-29).

## 4. The lookup script (`scripts/estimate_lookup.py`)

Stdlib only, Python 3.10, no network, no git. One entry point, three subcommands, JSON on stdout, non-zero exit only for a bad invocation (every data problem is a result, not a crash, FR-25).

| Subcommand | Input | Output |
|---|---|---|
| `validate-breakdown --in <run output>` | the estimate agent's file | `{valid, pieces, total, cause}`; at least one piece, every piece a finite positive decimal (FR-17); `Total` by `decimal.Decimal`, so 4.4 + 5.7 + 5.3 + 0.6 is exactly 16 (FR-18) |
| `classify --in <run output> --repo <owner/repo> --root <repo root>` | validated pieces with predicted paths | `{entries, count, complex, word, basis_hint}`; registry load and validation (FR-29), `ignore` and `restates` handling (FR-28), zero predicted paths gives `not-complex` and `no predicted paths` while a failed discovery never does (FR-31), no registry gives `no subsystem registry for <repo>` and no structural result (FR-30) |
| `apply --summary <path> --run <id> ...` | the two results above | writes or replaces, between `<!-- estimate:begin -->` and `<!-- estimate:end -->` markers, the breakdown section and the `Estimate basis:` line; in phases 2 and 3 also rewrites the `Complexity:` and `Effort estimate:` lines; idempotent; refuses a summary that already holds two `Effort estimate:` lines (FR-16) |

Lookup steps in `apply`: read the table once and pin its bytes (FR-68); validate the schema, the hashes, the repository, the header fields (FR-65); compute the class key (type plus `complex|not-complex`, FR-33); look up the key at each coarser level until `n` reaches the floor; build the basis form; compute the headline by phase (section 3.5). Any failure gives `no table: <cause>` and the phase's fallback headline; nothing raises.

`apply` is the only writer of the new lines, so the line-ownership table of section 3.5 is enforced in one place and tested in one place (FR-26).

## 5. The estimate agent, the filter and the guard

### 5.1 Agent (`src/superclaude/agents/issue-estimator.md`)

New agent file, tier pin equal to `issue-worker-t2` (`claude-gw-tier2`), tools `Read, Grep, Glob, Write`, no `Bash` (FR-42). The pin is the tier restricted users are served, so no T1-to-T2 fallback is needed (O-12, `refs/tiers.md:36`). The body says nothing about complexity, tiers or routing and carries none of the strings in FR-37. Its job text: read the facts file and the definitions file, predict the changed paths, write the pieces. It writes exactly one file, `<D>/estimate/<run-id>/output.md`.

The spawn prompt carries the job name, the repository, the issue number, the run identifier and the two absolute input paths and nothing else (FR-38).

### 5.2 Filter (`scripts/estimate_filter.py`)

Deterministic, no model. Inputs: the issue JSON the orchestrator already fetches (`refs/claim.md:27`), the `Merged pull requests` and `Commits` tables of `scout.md` (the `First guesses` block is cut by heading, never read), and the run identifier. Output: `<D>/estimate/<run-id>/input.md`. Rules (FR-39, FR-40):

- Keep title, body requirement lines, and non-marked comments; drop whole every comment that carries `<!-- sc:issue:claim -->` or `<!-- sc:issue:accuracy-check -->`.
- Mask, line by line, any line that names complexity, effort, size, hours or a T-shirt size (a closed pattern list kept in the script and pinned by fixtures); mask the body's `Effort Estimate (hours)` and `Complexity` lines always.
- Never read an issue field, a label, a story file, an analysis report or an earlier run's files.
- The facts it keeps from `scout.md` are PR numbers, titles, merge dates and changed paths, with `.dev/` and `.claude/` paths dropped by the registry's `ignore` list.

The filter fixtures include #721's body (requirement lines survive) and its own review comment containing `Complexity / size: Complex / L` (masked). Precision on the fixture set is printed by the test run (FR-40).

### 5.3 Guard (`src/superclaude/hooks/scripts/estimate-agent-guard.sh`)

A `PreToolUse` command hook declared in the agent's own frontmatter (`hooks: PreToolUse: - matcher: "Read|Grep|Glob|Write"`), so it runs only while the estimate agent is active (Claude Code subagent docs, section "Hooks in subagent frontmatter", read 2026-11-28). It reads the tool input JSON on stdin and exits 2 to block (documented). Rules:

- The allowlist is built from the run identifier and the repository root: the run's own `input.md`, the definitions file, and the code roots outside `.dev/` and `.claude/`. No wildcard (FR-43).
- A Read, Grep or Glob with no path, a path that resolves outside the allowlist after `realpath`, a pattern containing `..`, or a symlink out is refused; Write is refused for any path but the run's own `output.md`.
- UNVERIFIED at design time: the field names of the tool input for Read, Grep and Glob (`file_path` for Read and Write; `path` for Grep and Glob are the expected ones). The build step reads the hook input reference first and the unit tests pin whatever it says (FR-42).

Two limits come from the documentation and are design inputs, not defects of this design: frontmatter hooks need the project-level agent file's folder to be trusted, and plugin subagents ignore the `hooks` field. So in a plugin install the guard does not run. Section 9 (DD-3) decides what the claim does then.

### 5.4 Run paths and records

`<D>/estimate/<run-id>/` holds `input.md`, `output.md` and `result.json` (the lookup script's output). `<run-id>` is a UTC timestamp plus 6 hex characters. Nothing deletes another run's files (FR-43); the orchestrator publishes an output only when its run id matches the one it spawned. A re-claim makes a new run directory and `apply` replaces only the marker block.

## 6. Changes to existing files

| File | Change (P1 unless noted) | Requirements |
|---|---|---|
| `refs/claim.md` Wave 4 | After the accuracy job: step 4b, run filter, spawn the estimate agent (failure never stops the claim), run `validate-breakdown`, `classify`, `apply`, record a shadow record (section 7). P2: delete the routing clause from the worker bullets | FR-25, FR-37, FR-38 |
| `refs/claim.md` Wave 5 step 3 | Add the label "Launch level rule" at its start; keep it between step 2 and the plan-boundary step; keep every pinned sentence. P2: the cutoff text, with the time basis | FR-45, FR-46, FR-49 |
| `refs/claim.md` rubric lines 66-74 | P1 unchanged. P2: replace with a pointer to `refs/estimate.md` (the definitions live in one place) | FR-27 |
| `refs/estimate.md` | New: definitions (subsystem, complexity, time basis), channel rules, constants block | FR-27, FR-36 |
| `refs/tiers.md` | Add the estimate agent's tier and its no-fallback rule | O-12 |
| `templates/issue-summary.md` | Add the marker block and the `Estimate basis:` line. P2: drop the "handled by issue-worker-t2" comment (the orchestrator adds that note after the worker returns) | FR-16, FR-37 |
| `templates/scout-report.md` | P1 unchanged. P2: move the `First guesses` block into a new routing template the orchestrator alone reads | FR-37, FR-41 |
| `templates/claim-comment.md`, `templates/next-steps.md` | Print the headline only; the `Stage:` and `Level:` lines keep their place | FR-24, FR-52 |
| `agents/issue-worker-t1.md`, `issue-worker-t2.md` | P2: remove "when `scout.md` sizes the issue `complex`" and "complex claims" from job text and description; the T1-to-T2 fallback note is added by the orchestrator | FR-37, FR-41 |
| `SKILL.md`, `commands/issue.md:43`, `core/HOW-WE-WORK.md:301` and its plugin mirror, `docs/user-guide/commands.md:327`, `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md` | P2 only: every restated copy of the 16-hour rule, in the one switch commit | FR-47 |
| `src/superclaude/cli/main.py` | Register the `estimate` group | section 2 |

`tests/skills/test_issue_protocol.py:895-927` pins the Wave 5 step 3 sentences and their order; P1 must leave it unedited (FR-46). P2 edits it in the same commit as the text.

## 7. Prospective records and evaluation (the gap the requirements left)

Each claim writes `<D>/estimate/<run-id>/result.json` (phase, headline, Total, entries, basis, predicted paths, estimate agent run id, session mode names, FR-44). `superclaude estimate collect` copies these into `.dev/estimation/shadow/<owner>-<repo>-<n>-<run-id>.json` from the checkout it runs in and from any worktree path listed by `orca worktree list`, and adds the actual merged paths when the issue has closed. Records are plain JSON, one per run, never edited.

The pre-registration file (`preregistration.json`) names: the sample rule, exclusions, thresholds, arms, measures, margin M, confusion cap, minimum evaluable coverage and primary T; `backtest` refuses to run when it is missing or any acceptance field is empty (FR-54). Replay runs in a `git archive <claim commit>` export under a temporary directory with `--until=<claim time>` on any `git log`, a pull request search bounded `merged:<created>..<claim time>`, issue text rebuilt from `userContentEdits` under the `includesCreatedEdit` rule, and commit facts built outside the estimator (FR-56, FR-57). Replay is the secondary evaluation; prospective records are primary (O-8). O-19 asks Clay to confirm that an export is not covered by the worktree rule.

## 8. Build order and tests

| Step | Phase | Deliverable | Tests |
|---|---|---|---|
| 1 | P0 | `.dev/estimation/tools/`: dataset builder (adapters for issues, PRs, claim comments, transcripts), clock, active time at the thresholds, rejects ledger; run it on the IronbellyOrg repositories | `tests/estimate/` fixtures for FR-3..FR-12 run against the tools in place |
| 2 | P0 | Distribution table with n, thin list, source coverage; the evidence report; the back-test design; the proposal | Rebuild twice, byte-identical (FR-9); report names every UNVERIFIED source (FR-13) |
| 3 | P0 stop | Clay's decision on the snapshot, the proposal and O-1..O-21 | recorded in the pull request and the story file |
| 4 | P1 | `estimate_lookup.py`, `estimate_filter.py`, `refs/estimate.md`, registry, empty table | FR-15..FR-23, FR-27..FR-31 unit tests under `tests/skills/test_issue_estimate_*.py` |
| 5 | P1 | `issue-estimator.md`, the guard hook, hook install entry | FR-37..FR-44 including one real spawn |
| 6 | P1 | Wave 4 step 4b, summary template, shadow records, `estimate collect` | FR-25, FR-26, FR-46 fixtures; `test_issue_protocol.py` unchanged and green |
| 7 | P1 | Promote the P0 tools into `src/superclaude/cli/estimate/` and register the group | the P0 tests move with the code |
| 8 | P2 | The switch commit | FR-47..FR-53; the before-and-after route table |
| 9 | P3 | Back-test, adoption | FR-54..FR-63 |

Every P1 and P2 step ends with `make sync-dev` and `make verify-sync`, and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` is checked against the allowed list (FR-70).

## 9. Design decisions made here

| ID | Decision | Reason |
|---|---|---|
| DD-1 | P0 tools stay under `.dev/estimation/tools/` and are promoted to `src/superclaude/cli/estimate/` in P1 | FR-66: nothing under `src/` before approval |
| DD-2 | JSON for registry, table and constants | stdlib-only installed scripts; Python 3.10 has no `tomllib`; no YAML in the stdlib |
| DD-3 | If the estimate agent runs where the guard cannot (a plugin install, or an untrusted project folder), the claim records `isolation: instruction-only` on the shadow record and the run is excluded from the primary evaluation | the documentation says plugin subagents ignore `hooks`; a record without the guard is not comparable |
| DD-4 | Phase and floor live in the constants block of `refs/estimate.md`, not in the table | the table is rebuilt by data; the phase changes by a reviewed commit |
| DD-5 | The Launch level rule stays prose in `refs/claim.md` with a label; #773 cites the label | the story says "one named place in `claim.md`"; the pinned tests read prose |
| DD-6 | `apply` is the only writer of the new summary lines | one place enforces line ownership |
| DD-7 | `spec-route:` is derived by the orchestrator after the switch | removes a second writer of a line that depends on complexity |

## 10. What still needs Clay, and what to check at build

Clay's decisions are `merged-requirements.md` section 13, O-1 to O-21. This design adds two:

- DD-3 (what happens without the guard) needs Clay's confirmation with O-11.
- Where shadow records are kept: this design proposes `.dev/estimation/shadow/` in the repository and says whether it is tracked is Clay's call, because the root rule stages `.dev/tasks/` always and never `.dev/issues/` (CLAUDE.md), and `.dev/estimation/` is neither.

UNVERIFIED at design time, each to be checked as the first act of the step that needs it: the PreToolUse input field names for Read, Grep and Glob (step 5); whether a frontmatter hook runs under `bypassPermissions` (step 5); whether the `data/` folder is included by the plugin build script `scripts/build_superclaude_plugin.py` (step 4); transcript retention and issue-to-session attribution (step 1); the Complexity issue field fill on closed issues (step 1); the current state of #772, #774, #773, #891, #899 and #572 (before step 4).

## 11. Requirement coverage

| Requirements | Component | Section |
|---|---|---|
| FR-1..FR-14 | dataset tools, table builder | 3.1, 3.2, 7, 8 steps 1-2 |
| FR-15..FR-26 | lookup script, summary lines | 3.5, 4 |
| FR-27..FR-36 | `refs/estimate.md`, registry, classify | 3.3, 3.4, 4 |
| FR-37..FR-44 | estimate agent, filter, guard, run paths | 5 |
| FR-45..FR-53 | Wave 5 label, switch commit, templates | 6, 8 steps 8 |
| FR-54..FR-63 | pre-registration, collect, backtest | 7 |
| FR-64..FR-71 | table publishing, hashes, safety | 3.2, 3.4, 4, 8 |

## 12. Revision 1: findings of the pre-execution review that the P0 plan must fix

The first P0 plan (package `TASK-WF-designSpec-20261128-231131`, now archived) was reviewed by `/sc:reflect --mode pre`. The review report is `.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/REPORT.md`. The regenerated plan covers phase P0 only, as before, and must fix the nine blocking findings below and must not repeat the HIGH-labelled and Medium findings that follow them. This section changes no design decision of sections 1 to 11; it states what the P0 plan must do to meet them.

### 12.1 Blocking findings to fix

- Scope check blind to new files (M-01, Blocking Decision). The final check that nothing under `src/`, `tests/`, `plugins/`, `docs/` or `.claude/` changed must see newly created untracked files, not only tracked changes. Save the list of files already untracked, and the commit hash of HEAD, at the start; at the end compare the tracked diff against the saved commit (never against a remote ref that another session can move) plus the untracked list, minus the saved list. Allowed paths: `.dev/estimation/`, this package, `.dev/reflect/` and `docs/memory/reflect/` (the memory file that `/sc:reflect` itself writes). Prove the check works with a throwaway file under `src/` that must make it fail.
- Table reproducibility (M-02, Blocking Missing). Two builds of the table from the same snapshot and registry give byte-identical `table.json` and `table-report.md` (fixed row and key order, Decimal printing, no run timestamp), at the first table run and again after the registry rows are added.
- Approval record (M-03, Blocking Missing). The proposal carries a version line and ends by asking Clay to reply in the pull request and the story file naming the snapshot identifier and the proposal version; it lists the content hashes of the files that the identifier names, so approval ties to content. A change to any listed file after approval needs a new version.
- Clock-start inputs (M-04, Blocking Missing). First-commit times of the linked pull requests are acquired. The start of a record is resolved after the transcript intervals exist: the earliest listed event wins, including the first attributed transcript event, and elapsed time and the `pre-claim` flag are recomputed.
- Task 1 acceptance that only a later task can meet (M-05, Blocking Decision). The check that the manifest holds the policy SHA-256 belongs to the task that builds the manifest, not to the task that freezes the policy.
- Hard-coded thin floor (M-06, Blocking Decision). No acceptance line may fix the thin-evidence floor at 10 (owner decision O-3 withdrew that value). Thin status is shown at the illustration floors 5, 10 and 15, labelled owner value O-3, in every place a thin list is asked for.
- Gap rule and thresholds in the manifest (M-07, Blocking Missing). `manifest.json` holds the gap rule and every idle threshold, and each record's thresholds equal that list.
- Constraint on naming repositories (M-08, Blocking Decision). The Constraint that every `gh` call names its repository must allow the two calls the plan needs: `gh repo list IronbellyOrg` and `gh api graphql` with the owner and repository named inside the query.
- Producer of the complex and not-complex rows (M-09, Blocking Missing). Say which module classifies paths: the table builder calls the one path classifier; the dataset is rebuilt after the registry exists so that records carry `subsystems`; a dataset-wide test fails when a pull request path is neither mapped, ignored nor listed as unmapped (FR-11); the security or data-migration flag is read from the issue labels acquired earlier, and a record with neither label is not flagged.

### 12.2 HIGH-labelled and Medium findings that counted toward the route (do not repeat)

- A fix that saves the untracked list is insufficient alone: a remote ref moves after a fetch (the scope check must use the saved commit), a modified tracked file is invisible to an untracked list (allow the reflect memory file path explicitly), and new files under the ignored `.claude/` folder are invisible (INV-001).
- A fixture rebuild test passes while the live transcript scan changes with retention (default 30 days): store the transcript interval file once, and hash it into the snapshot sources (INV-002, M-14).
- An approval that names an identifier is empty unless the identifier changes when the files under it change: the identifier inputs include the policy, the raw sources, the transcript interval file and the registry hash (INV-003, INV-010).
- Task 5 fixes the start before Task 7 builds transcripts (INV-004); resolve the start after the intervals exist.
- A manifest hash is no proof of order (INV-005); the thin labels need a floor in every place (INV-006); each record's thresholds must equal the manifest list (INV-007); the explicit repository grep must cover every module that calls `gh` (INV-008); the security or data-migration flag needs a defined source (INV-009).
- An empty or unexpectedly small population must fail the run, not pass vacuously (INV-011).
- Subagent transcripts sit one level deeper (`<project>/<session>/subagents/`) and must be read, or active hours are undercounted (INV-012).
- GitHub caps the pull request files endpoint at 3000 files and pagination ends normally; compare the number of paths with the changed-file count of the pull request and flag a mismatch (INV-013).
- Owner values written as nulls must keep their illustration value next to the marker, or the tools have nothing to read (INV-014); a retry bound of three is a plan default and must be a configured value, not a fixed number in an acceptance line (INV-015).
- Session attribution must derive the repository (from the worktree folder name or the transcript project folder name), read sessions started in a subfolder of a worktree, and be tested with two repositories that share an issue number (M-10).
- The claim-marker search needs a known positive: issue 721's own claim comment must be found and the result recorded (M-11).
- Task 9 depends on the task that builds the dataset (M-12).
- Tasks that write before the identifier exists write to a provisional folder under the routed root; the build task renames it to the identifier (M-13).
- The clock end (O-2) carries the owner-value marker with merge as the illustration, and the table reports elapsed hours at both ends (M-15).
- Every `gh api repos/...` call carries `--method GET`, and no GraphQL text contains `mutation`, checked by test (M-16).
- Stored raw files end with exactly one newline and have no trailing spaces, and each page is under 1000 KB, so repository hooks do not change a file after its hash is written (M-17).
- The departure from the `tests/estimate/` location is listed as a decision for Clay (M-18).
- The review found these points settled or not required, and the plan must not add them: resume support for acquisition (not required), reading the edit history of claim comments (acquired, not read), a fuller coverage walk of the matrix.
````

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:17-29

```text
## Constraints

- This plan covers phase P0 only (section 1 and build steps 1 to 3 of ./source.md). Phases P1, P2 and P3 (build steps 4 to 9: the lookup script, filter, estimate agent, guard hook, Wave 4 and Wave 5 edits, the switch commit, adoption, and the promotion of the P0 tools into `src/superclaude/cli/estimate/`) are deferred on purpose, not dropped. The source (section 1, requirement FR-66) forbids any change under `src/` before Clay approves the snapshot and the proposal, and `/sc:implement` cannot wait for an approval. After Clay approves, a second `/sc:workflow` run on ./source.md, with the approval recorded, plans P1 to P3.
- Every file this plan creates lands under `.dev/estimation/` (tools, tests, policy, registry draft, pre-registration draft, dataset, evidence) or under this package's `./artifacts/`. The only other paths that may change are written by the review tooling, not by a task: `.dev/reflect/` and `docs/memory/reflect/`. No file under `src/`, `tests/`, `plugins/`, `docs/` (except `docs/memory/reflect/`) or `.claude/` changes.
- Tools are stdlib-only Python 3.10 run with `uv run python <script>`. Tests live beside the tools under `.dev/estimation/tools/` and run with `uv run pytest .dev/estimation/tools -q` (the project's `testpaths` is `tests`, so `make test` does not collect them). Step 1 of section 8 of ./source.md names `tests/estimate/`; this plan departs from it for the reason just given, and Task 14 lists the departure as a decision for Clay.
- GitHub access is read-only. Every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path), with two exceptions: `gh repo list IronbellyOrg`, which names the owner, and `gh api graphql`, whose query text names the owner and the repository. Every `gh api repos/...` call carries `--method GET`. No GraphQL text contains `mutation`. No write, no comment, no label, no issue-field change. Only `IronbellyOrg` repositories are queried; no repository of `SuperClaude-Org` is touched.
- Private data stays local. `gh` lists `IronbellyOrg/IronClaude` as PUBLIC while the project instructions call it a private fork; the plan trusts `gh` and treats any repository that is not PUBLIC as private. Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under `.dev/estimation/local/`, which an added `.dev/estimation/.gitignore` excludes; committed outputs for such repositories hold counts and distributions only.
- No transcript body, prompt text, tool output or credential is read into any stored file; only timestamps, session identifiers, `cwd` and `gitBranch` values are used (requirement FR-71).
- Effort is active working time, never wall-clock time; wall-clock figures are reported only as labelled upper bounds.
- No value that Clay owns (idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound) is chosen. Each is stored in `policy.json` as an object that holds its illustration value next to `"owner_value": true`, and is reported at the illustration value or at several values, labelled as illustration. No acceptance line of any task fixes such a value.
- Every stored file ends with exactly one newline and has no trailing spaces, and every stored page is under 1000 KB, so the repository's pre-commit hooks leave it unchanged after its hash is written.
- No live Jev call and no external model service is used in any step.
- The pull request goes to the fork only through `/sc:pr-submit --monitor 3`; nothing is merged; nothing under `.claude/` or `.dev/issues/` is staged.
```

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md:188-198

```text
## Task 14: Write the proposal for Clay and check the scope

Depends on: Task 12, Task 13

Create `.dev/estimation/tools/scope_check.py`, `.dev/estimation/tools/test_scope_check.py`, `.dev/estimation/evidence/proposal.md` and `.dev/estimation/evidence/README.md`. `scope_check.py` reads the three baseline files saved in `./artifacts/` by Task 1, then lists the tracked changes against the saved commit (`git diff --name-only <saved commit>`), the files that are untracked now (`git ls-files --others --exclude-standard`) minus the untracked baseline, and the ignored files under `.claude/` now minus the ignored baseline; it passes only when every listed path lies under `.dev/estimation/`, this package, `.dev/reflect/` or `docs/memory/reflect/`, and prints each path outside them. The proposal is written in plain English for a reader who has seen none of this work. It opens with a table of what is done and what is next, and carries a version line (`version: 1`). It states what the evidence shows and does not show (with the sample sizes, thin classes at each illustration floor, and source coverage), how the claim would use the evidence instead of the model's guess (the three phases of the design: today's number until a reviewed switch, the breakdown Total after it, a class median only if a pre-registered rule passes), what P1 to P3 would build and in which order, and what each stays blocked on (#772, #774, #773, #891, #899, #572, #918, #923, #930). It then lists every decision of Clay, O-1 to O-21 of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` section 13 and the three added decisions (the two of section 10 of ./source.md, and the departure from `tests/estimate/` named in the Constraints), one at a time: the question, why it matters in one or two sentences, what each answer does, the recommendation, and the data from this phase that bears on it; decisions the data does not inform are marked as needing Clay without a recommendation. The proposal names the snapshot identifier it was built from and lists the SHA-256 of `dataset.jsonl`, `table.json`, `table-report.md` and `manifest.json` of that snapshot, so that an approval that names the identifier and the version names these bytes. It ends by asking Clay to reply in the pull request and in the story file, naming the snapshot identifier and the proposal version, to approve or to ask for changes, and states that a second planning run for P1 to P3 starts only after that approval and that any change to a listed file after approval needs a new version. `README.md` in the same folder indexes the evidence files, the snapshot identifier and how to rebuild it.

Acceptance criteria:
- `proposal.md` contains a `version:` line and an entry for each of O-1 to O-21 and for the three added decisions, each with the answer lines (what each answer would do), and no entry chooses a value that the plan marks as owned by Clay without labelling it a recommendation.
- Every number in `proposal.md` is copied from `findings.md`, `table-report.md` or `baseline-arm0.md` with its n, the proposal names the snapshot identifier it was built from, and the listed SHA-256 values equal the hashes of the files at that identifier.
- The last section of `proposal.md` names the pull request and the story file as the places where Clay records the approval, with the identifier and the version.
- `scope_check.py` passes on the finished work, and a test that creates a throwaway file under `src/` shows that it fails and names the file (the file is removed afterwards).
```

## Coverage slice

| Requirement | Scope | Spec citation | Best plan item | Ratio | Status | Quote |
|---|---|---|---|---|---|---|
| INF-001 | P0 | source.md:14 | Constraints | 0.7778 | matched (containment) | Nothing under `src/` is built before Clay approves the evidence and this design (FR-66) |
| INF-002 | P0 | source.md:22 | Task 14 | 0.7692 | matched (containment) | The dataset snapshot, per-class distributions with n, the thin-class list, the coverage report, a back-test design and a proposal for Clay |
| INF-003 | P0 | source.md:22 | Constraints | 1.0 | matched (containment) | Clay's written approval of the snapshot and the proposal (FR-66) |
| INF-004 | P1 | source.md:23 | Task 14 | 0.5238 | unmapped | New lines in the summary that no rule reads: breakdown, class line, basis; the estimate agent, filter, lookup script, registry, definitions file, table; the CLI that rebuilds data |
| INF-005 | P2 | source.md:24 | Task 14 | 0.3529 | unmapped | One commit after #772 merges: new definitions become launch inputs, the guess leaves the accuracy worker, the cutoff decision, every restated copy, tests |
| INF-006 | P3 | source.md:25 | Task 14 | 0.6667 | matched (containment) | A class-based arm replaces the breakdown Total as headline only if the pre-registered acceptance rule passes |
| INF-007 | P0 | source.md:27 | Constraints | 0.6667 | matched (containment) | executing P1 starts only after the P0 approval is on record |
| INF-008 | P1 | source.md:55 | Task 11 | 0.5714 | unmapped | so everything a claim runs is a stdlib-only script in the skill folder |
| INF-009 | P0 | source.md:59 | Constraints | 0.4545 | unmapped | the installed scripts are stdlib-only and the package supports Python 3.10 (`pyproject.toml:16`) |
| INF-010 | P0 | source.md:63 | Task 5 | 0.6429 | matched (containment) | One line of `dataset.jsonl` per issue, keys in a fixed order, no key omitted, null for unknown (FR-1, FR-7) |
| INF-011 | P0 | source.md:67 | Task 6 | 0.6364 | matched (containment) | keys sorted by a fixed list, numbers printed with `repr` of a `Decimal`, no timestamps of the run in any file |
| INF-012 | P0 | source.md:67 | Task 4 | 1.0 | matched (containment) | Raw `gh` JSON is stored under `raw/` with a `.sha256` beside each file, and the query text under `manifest.json` |
| INF-013 | P0 | source.md:87 | Constraints | 0.6667 | matched (containment) | No issue number appears (FR-14). There is no stored `thin` field: thin is computed from the floor at lookup (FR-23). |
| INF-014 | P0 | source.md:98 | Task 11 | 0.75 | matched (containment) | a restating path counts 0 only when the change also touches a listed source, else 1 (FR-28) |
| INF-015 | P1 | source.md:98 | Constraints | 0.4286 | unmapped | a repository without the file gets today's behaviour (FR-30) |
| INF-016 | P1 | source.md:109 | Task 11 | 0.4167 | unmapped | A test reads this block and the table header and fails when `definitions_sha256` or `registry_sha256` differ (FR-67). |
| INF-017 | P1 | source.md:122 | Task 5 | 0.5556 | unmapped | The headline line is always `- Effort estimate: <number> hours` (FR-15) |
| INF-018 | P1 | source.md:124 | Constraints | 0.4 | unmapped | `<id>` is the registry entry name assigned by the script, never by the worker (FR-29). |
| INF-019 | P1 | source.md:128 | Task 3 | 0.3636 | unmapped | non-zero exit only for a bad invocation (every data problem is a result, not a crash, FR-25) |
| INF-020 | P1 | source.md:138 | Task 12 | 0.4 | unmapped | `apply` is the only writer of the new lines, so the line-ownership table of section 3.5 is enforced in one place and tested in one place (FR-26). |
| INF-021 | P1 | source.md:144 | Constraints | 0.5 | unmapped | tools `Read, Grep, Glob, Write`, no `Bash` (FR-42) |
| INF-022 | P1 | source.md:152 | Task 3 | 0.5556 | unmapped | drop whole every comment that carries `<!-- sc:issue:claim -->` or `<!-- sc:issue:accuracy-check -->` |
| INF-023 | P1 | source.md:161 | Constraints | 0.2857 | unmapped | A `PreToolUse` command hook declared in the agent's own frontmatter |
| INF-024 | P1 | source.md:163 | Task 14 | 0.4211 | unmapped | The allowlist is built from the run identifier and the repository root: the run's own `input.md`, the definitions file, and the code roots outside `.dev/` and `.claude/`. No wildcard (FR-43). |
| INF-025 | P1 | source.md:171 | Constraints | 0.3077 | unmapped | Nothing deletes another run's files (FR-43); the orchestrator publishes an output only when its run id matches the one it spawned. |
| INF-026 | P1 | source.md:177 | Constraints | 0.4615 | unmapped | After the accuracy job: step 4b, run filter, spawn the estimate agent (failure never stops the claim) |
| INF-027 | P1 | source.md:178 | Task 11 | 0.375 | unmapped | keep it between step 2 and the plan-boundary step; keep every pinned sentence |
| INF-028 | P1 | source.md:189 | Constraints | 0.5833 | unmapped | pins the Wave 5 step 3 sentences and their order; P1 must leave it unedited (FR-46) |
| INF-029 | P2 | source.md:186 | Task 14 | 0.4286 | unmapped | every restated copy of the 16-hour rule, in the one switch commit |
| INF-030 | P1 | source.md:193 | Constraints | 0.75 | matched (containment) | `superclaude estimate collect` copies these into `.dev/estimation/shadow/<owner>-<repo>-<n>-<run-id>.json` |
| INF-031 | P0 | source.md:195 | Task 13 | 1.0 | matched (containment) | The pre-registration file (`preregistration.json`) names: the sample rule, exclusions, thresholds, arms, measures, margin M, confusion cap, minimum evaluable coverage and primary T |
| INF-032 | P3 | source.md:195 | Task 5 | 0.5556 | unmapped | `backtest` refuses to run when it is missing or any acceptance field is empty (FR-54). |
| INF-033 | P3 | source.md:195 | Task 14 | 0.4167 | unmapped | Replay runs in a `git archive <claim commit>` export under a temporary directory with `--until=<claim time>` on any `git log` |
| INF-034 | P0 | source.md:195 | Task 13 | 0.8571 | matched (containment) | Replay is the secondary evaluation; prospective records are primary (O-8). |
| INF-035 | P0 | source.md:201 | Constraints | 0.4706 | unmapped | dataset builder (adapters for issues, PRs, claim comments, transcripts), clock, active time at the thresholds, rejects ledger; run it on the IronbellyOrg repositories |
| INF-036 | P0 | source.md:202 | Task 14 | 0.75 | matched (containment) | Distribution table with n, thin list, source coverage; the evidence report; the back-test design; the proposal |
| INF-037 | P0 | source.md:202 | Task 11 | 0.6364 | matched (containment) | Rebuild twice, byte-identical (FR-9); report names every UNVERIFIED source (FR-13) |
| INF-038 | P0 | source.md:203 | Task 14 | 1.0 | matched (containment) | Clay's decision on the snapshot, the proposal and O-1..O-21 |
| INF-039 | P1 | source.md:204 | Task 11 | 0.6667 | matched (containment) | `estimate_lookup.py`, `estimate_filter.py`, `refs/estimate.md`, registry, empty table |
| INF-040 | P1 | source.md:205 | Constraints | 0.5714 | unmapped | `issue-estimator.md`, the guard hook, hook install entry |
| INF-041 | P1 | source.md:206 | Constraints | 0.5 | unmapped | Wave 4 step 4b, summary template, shadow records, `estimate collect` |
| INF-042 | P1 | source.md:207 | Constraints | 0.6667 | matched (containment) | Promote the P0 tools into `src/superclaude/cli/estimate/` and register the group |
| INF-043 | P2 | source.md:208 | Task 12 | 0.6 | matched (containment) | FR-47..FR-53; the before-and-after route table |
| INF-044 | P3 | source.md:209 | Constraints | 0.6667 | matched (containment) | Back-test, adoption |
| INF-045 | P1 | source.md:211 | Constraints | 0.75 | matched (containment) | Every P1 and P2 step ends with `make sync-dev` and `make verify-sync` |
| INF-046 | P0 | source.md:217 | Constraints | 0.8182 | matched (containment) | P0 tools stay under `.dev/estimation/tools/` and are promoted to `src/superclaude/cli/estimate/` in P1 |
| INF-047 | P0 | source.md:218 | Task 11 | 0.75 | matched (containment) | JSON for registry, table and constants |
| INF-048 | P1 | source.md:219 | Task 13 | 0.6 | matched (containment) | the claim records `isolation: instruction-only` on the shadow record and the run is excluded from the primary evaluation |
| INF-049 | P1 | source.md:220 | Constraints | 0.5556 | unmapped | Phase and floor live in the constants block of `refs/estimate.md`, not in the table |
| INF-050 | P1 | source.md:221 | Task 11 | 0.6364 | matched (containment) | The Launch level rule stays prose in `refs/claim.md` with a label; #773 cites the label |
| INF-051 | P1 | source.md:222 | Task 5 | 0.4 | unmapped | `apply` is the only writer of the new summary lines |
| INF-052 | P2 | source.md:223 | Constraints | 0.4 | unmapped | `spec-route:` is derived by the orchestrator after the switch |
| INF-053 | P0 | source.md:229 | Constraints | 0.3333 | unmapped | DD-3 (what happens without the guard) needs Clay's confirmation with O-11. |
| INF-054 | P0 | source.md:230 | Task 11 | 0.4615 | unmapped | Where shadow records are kept: this design proposes `.dev/estimation/shadow/` in the repository and says whether it is tracked is Clay's call |
| INF-055 | P0 | source.md:232 | Constraints | 0.5833 | unmapped | transcript retention and issue-to-session attribution (step 1); the Complexity issue field fill on closed issues (step 1) |
| INF-056 | P1 | source.md:232 | Constraints | 0.4286 | unmapped | whether a frontmatter hook runs under `bypassPermissions` (step 5) |
| INF-057 | P0 | source.md:252 | Task 14 | 0.625 | matched (containment) | Scope check blind to new files (M-01, Blocking Decision). |
| INF-058 | P0 | source.md:253 | Task 11 | 0.9091 | matched (containment) | Two builds of the table from the same snapshot and registry give byte-identical `table.json` and `table-report.md` |
| INF-059 | P0 | source.md:254 | Task 14 | 1.0 | matched (containment) | The proposal carries a version line and ends by asking Clay to reply in the pull request and the story file naming the snapshot identifier and the proposal version |
| INF-060 | P0 | source.md:255 | Task 4 | 0.8571 | matched (containment) | First-commit times of the linked pull requests are acquired. |
| INF-061 | P0 | source.md:256 | Task 6 | 0.7 | matched (containment) | The check that the manifest holds the policy SHA-256 belongs to the task that builds the manifest, not to the task that freezes the policy. |
| INF-062 | P0 | source.md:257 | Constraints | 0.8571 | matched (containment) | No acceptance line may fix the thin-evidence floor at 10 |
| INF-063 | P0 | source.md:258 | Task 8 | 0.8182 | matched (containment) | `manifest.json` holds the gap rule and every idle threshold, and each record's thresholds equal that list. |
| INF-064 | P0 | source.md:259 | Constraints | 0.7 | matched (containment) | must allow the two calls the plan needs: `gh repo list IronbellyOrg` and `gh api graphql` |
| INF-065 | P0 | source.md:260 | Task 5 | 0.5714 | unmapped | the dataset is rebuilt after the registry exists so that records carry `subsystems` |
| INF-066 | P0 | source.md:264 | Task 14 | 0.5556 | unmapped | a remote ref moves after a fetch (the scope check must use the saved commit) |
| INF-067 | P0 | source.md:265 | Task 7 | 0.875 | matched (containment) | store the transcript interval file once, and hash it into the snapshot sources |
| INF-068 | P0 | source.md:266 | Task 6 | 0.8182 | matched (containment) | the identifier inputs include the policy, the raw sources, the transcript interval file and the registry hash |
| INF-069 | P0 | source.md:267 | Task 5 | 0.75 | matched (containment) | resolve the start after the intervals exist |
| INF-070 | P0 | source.md:269 | Task 5 | 0.3 | unmapped | An empty or unexpectedly small population must fail the run, not pass vacuously (INV-011). |
| INF-071 | P0 | source.md:270 | Task 7 | 0.8 | matched (containment) | Subagent transcripts sit one level deeper |
| INF-072 | P0 | source.md:271 | Task 5 | 0.75 | matched (containment) | compare the number of paths with the changed-file count of the pull request and flag a mismatch (INV-013) |
| INF-073 | P0 | source.md:272 | Constraints | 0.6667 | matched (containment) | Owner values written as nulls must keep their illustration value next to the marker |
| INF-074 | P0 | source.md:273 | Task 7 | 0.75 | matched (containment) | Session attribution must derive the repository |
| INF-075 | P0 | source.md:274 | Task 3 | 0.7778 | matched (containment) | issue 721's own claim comment must be found and the result recorded (M-11) |
| INF-076 | P0 | source.md:275 | Task 6 | 0.8333 | matched (containment) | Task 9 depends on the task that builds the dataset (M-12). |
| INF-077 | P0 | source.md:276 | Task 2 | 0.6 | matched (containment) | write to a provisional folder under the routed root; the build task renames it to the identifier (M-13) |
| INF-078 | P0 | source.md:277 | Task 10 | 1.0 | matched (containment) | the table reports elapsed hours at both ends (M-15) |
| INF-079 | P0 | source.md:278 | Constraints | 0.8571 | matched (containment) | Every `gh api repos/...` call carries `--method GET`, and no GraphQL text contains `mutation`, checked by test (M-16). |
| INF-080 | P0 | source.md:279 | Constraints | 0.875 | matched (containment) | Stored raw files end with exactly one newline and have no trailing spaces |
| INF-081 | P0 | source.md:280 | Task 14 | 0.75 | matched (containment) | The departure from the `tests/estimate/` location is listed as a decision for Clay (M-18). |
