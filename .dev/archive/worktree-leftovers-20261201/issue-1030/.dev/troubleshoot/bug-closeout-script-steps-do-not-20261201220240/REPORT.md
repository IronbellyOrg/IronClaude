# Troubleshoot Report

**Target**: Closeout script steps do not refuse a pull request that has not merged, so a hand-run on an open pull request prints a result as if it merged (scope: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh)
**Type**: bug
**Tier reached**: 2
**Confidence**: 0.75 (highest calibrated card, quality-engineer; the Tier 1 card and two other Tier 2 cards calibrated 0.30, low only because nothing was executed)
**Status**: success
**Escalation reason**: low_confidence
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/doc-context.md
**Duration**: 1866
**Date**: 2026-12-01T22:33:46Z

---

## Summary

`settle.sh` never tests whether the pull request it was given has merged. Its only merge-related check is the caller-supplied `--match differs` flag, and the one rule that says "only a merged pull request goes on" is a model instruction in `SKILL.md`, outside the script. So a hand-run of any of the five PR steps (issue, audit, evidence, entry, task) on an open or closed-unmerged pull request reaches its printers, and for issue, entry, task and (a directory only) evidence also its writes. This is established from source by four independent readers; it was not observed at runtime, because no run was made (re-run permission is unknown), so the exact line a live open-PR run prints is inferred. The fix is one merge test per step with a new closed `not_merged` reason. Three placements of the gates were debated; the winner keeps every existing test that pins call order, token sets and exit codes.

## Documentation Context

- **Relevant refs**: docs/designs/sc-closeout.md, docs/designs/issue-closeout-coordinator-route.md, SKILL.md and refs/settle.md of the closeout skill folder
- **Documented behavior**: the skill writes only after MERGED (design decision D3); `SKILL.md:63` says the `differs` rule "lives in the script"; the merge check itself is stated at skill level only.
- **Restrictions honored**: the new reason stays inside the closed `why` set that `check` reads at run time; `--match differs` keeps precedence; `branch-landed.sh` is unchanged; the plugin twin stays a byte copy; nothing under `.claude/` is staged.
- **Restrictions overridden**: None
- **Card path**: .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/doc-context.md

## Diagnosability Context

**Verdict**: partial
**Complexity classification**: trivial
**Captured-bytes (failing run)**: n/a

Existing signal is one fixed-token stdout line per step; gh and orca stderr is discarded and no result line carries a merge-state field. The gap is that a live run cannot show why a line was printed, and none was run. The diagnosis therefore rests on static source reading, which is complete for "no step tests merge state" but does not prove what a live open-PR run prints.

(Full card: .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/diagnosability-context.md)
(Tasklist (informational): .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/diagnosability-tasklist.md)

## Diagnosis

**Root cause**: no step of `settle.sh` decides from the pull request's `mergedAt` or `state`; the merge rule exists only as a model instruction (`SKILL.md:62`) and as a second-hand `--match` flag.

**Cause class**: Logic regression (missing guard; the check was never written).

**Detailed explanation**: `load_pr` requests `mergedAt` but checks only that the answer is a JSON object, so issue and audit proceed on an open PR. Evidence reads `mergedAt` into its file and never refuses. Entry has no PR argument at all, and task parses the PR number but uses it only in the text it writes to Orca. The single indirect test (`settle.sh:583`) refuses only a done verdict that cites a PR the evidence lists as not merged, so it does not cover the marker path, the not-done path, audit, evidence, entry or task. What is not established: the exact lines a live hand-run prints, because nothing was executed; that half stays unobserved.

## Evidence

1. `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:763-765` — `load_pr` requests `mergedAt` and then tests only `jq -e 'type == "object"'`.
2. `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:801` and `:875` — `cmd_issue` and `cmd_audit` call `load_pr` and test no merge state afterwards.
3. `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:947` and `:956` — `cmd_evidence` creates its directory with `mktemp -d`, then reads `mergedAt` and never refuses (it only writes it at `:1040`).
4. `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1089-1096` and `:1103-1110` — `cmd_entry` accepts only `--key`, `--issue-open` and `--match`, and returns `already_final how=issue_open` at `:1108` without reading any PR.
5. `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1160` and `:1247` — `cmd_task` parses the PR and uses it only in `--result "merged $GH_REPO#$PR"` for `orca orchestration task-update`.
6. `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:583` — the one indirect test, `[ "$V_WORD" = "done" ] && [ -n "$st" ] && [ "$st" != MERGED ]`, refuses only a done verdict that cites a non-merged PR.
7. `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:792`, `:869`, `:940`, `:1103`, `:1183` — the `--match differs` checks are the only merge-related gate in each step.
8. `src/superclaude/skills/sc-closeout-protocol/SKILL.md:62-63` — wave 1 holds the only `MERGED` precondition; line 63 says "the rule lives in the script".
9. `src/superclaude/skills/sc-closeout-protocol/refs/settle.md:32` — the closed set of `why` tokens holds no unmerged reason.
10. `tests/skills/test_closeout_protocol.py:2548-2559` and `:2607` — `EXPECTED_EVIDENCE_CALLS` lists `issue view` first, then the seven-field `pr view`, and `assert calls[:5] == EXPECTED_EVIDENCE_CALLS` pins it, so a new or reordered PR read in evidence breaks it.
11. `tests/skills/test_closeout_protocol.py:4129-4136` and `:4106-4109` — pin one `PRJ=$(gh pr view ...` line, forbid `gh `, `orca` and `git ` inside the `cmd_audit` body, and pin the set of audit `why` tokens.
12. behaviour-definition: row 1 (behaviour-definitions.md) — `MergedAt *time.Time` in cli/cli `api/queries_pr.go`; a nullable field, so an unmerged PR gives null, which `(.mergedAt // "")` already treats as empty.

## Proposed Fix

The merged proposal is at `.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/adversarial/merged-output.md` (Variant 3 plus ten changes from the debate). In short: one merge predicate `(.mergedAt // "") != ""` per step, after the `--match differs` check and before any output or write; an empty `mergedAt` prints `escalated why=not_merged` through the step's own printer, exits 1 and writes nothing; a failed or unreadable PR read keeps the step's lookup token.

- issue and audit: gate inside `load_pr` (one jq test on the existing `PRJ`), with `ISSUE_N=$OPT_ISSUE` set first so the line carries `n=`, and the literal `issue_out escalated why=not_merged` kept where the source scan reads it.
- evidence: gate on the `tpr` already read at `settle.sh:956-958`, remove the evidence directory as `ev_fail` does, print `EVIDENCE escalated why=not_merged`; no new read and no reorder.
- task: gate after the `not_reached` branch (`:1194-1197`) and before `make_work` and the orca checks; `--dispatch` reaches it.
- entry: `--pr N` accepted at parse, required with a usage error only after the `--match differs` check (`:1103`); the gate runs before the `--issue-open` early return and before the `report-entry` call.
- New closed token `not_merged`, fixed sentence "The pull request has not merged, so nothing was checked and nothing was changed. Run closeout again after it merges."
- A small helper that only returns "merged or not" (for example `pr_merged <json>`) is allowed if each step keeps its own literal `escalated why=not_merged` printer, so the one-shared-decision wording of the issue is met without hiding the token from the scan at `:4097-4109` (self-review finding, minor).

**Files to change**:
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` — the five gates, `entry --pr`, header usage (`:17`) and comments (`:21-22`, `:36`)
- `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` — rows and paragraphs at `:25`, `:28`, `:32`, `:36` and a new row after `:61`
- `src/superclaude/skills/sc-closeout-protocol/refs/result.md` (`:27` audit reasons, `:66` entry usage), `templates/result.md:12`, `SKILL.md` (`:63-67`, `:89`)
- `docs/designs/sc-closeout.md` — `:180`, `:187`, `:232`, `:235`, `:285`, `:359`, `:412`
- `tests/skills/test_closeout_protocol.py` — new matrix, `AUDIT_WHY_TOKENS` (`:4026-4034`), and the entry calls that omit `--pr` (`:2886`, `:2894`, `:2901`, `:3099`, `:3118`, `:3173`, `:3628`, `:3784`)
- `plugins/superclaude/skills/sc-closeout-protocol/` — whole skill directory copied from src (it differs in 5 files today; nothing in the Makefile writes `plugins/`)

**Test to verify**:
- new matrix in `tests/skills/test_closeout_protocol.py`: issue, audit, evidence, entry, task, task with `--dispatch` and entry with `--issue-open`, each against an OPEN and a CLOSED-without-merge target PR (plus a draft PR row), asserting `escalated why=not_merged`, exit 1, only the PR read among gh calls, no orca call, no report-entry call, no marker note, no evidence directory; unreadable-PR cases that keep each step's lookup token; `--match differs` on an open PR still printing `merge_differs` with zero gh calls; `entry` without `--pr` exiting 2; `check` accepting `why=not_merged`
- existing merged-path tests pass unchanged apart from the added `--pr`
- `tests/commands/test_closeout_command.py::test_closeout_plugin_mirror_is_a_byte_copy_of_src` passes

**Apply with**: reply **yes** to the remediation offer; `/sc:workflow` then builds the tasklist package and prints the `/sc:implement` command for you to run.

## Alternative Fixes Considered

The debate (quick depth, three advocates, dual-pass scoring) scored Variant 3 0.866, Variant 1 0.831 and Variant 2 0.829; Variant 3 won the 5% tiebreaker on 8 points won against 1 and 0.

- **Fix 1 — one shared `require_merged` function, an extra PR read before `mktemp` in evidence, the task gate before `not_reached`, `entry --pr` required at parse** (from the Tier 1 and root-cause-analyst cards)
  - Rejected because: the extra evidence read breaks `calls[:5] == EXPECTED_EVIDENCE_CALLS` (`tests/skills/test_closeout_protocol.py:2607`); the task gate breaks `:3013-3019`; the required `--pr` breaks `:2905` and `:3134`; a top-level helper that prints the token is invisible to the scan at `:4097-4109`. The Variant 1 advocate conceded all four.
- **Fix 2 — inline predicate, evidence read moved above `mktemp`, task gate before `not_reached`, `entry --pr` required at parse** (from the refactoring-expert card)
  - Rejected because: moving the evidence read puts `pr view` ahead of `issue view` and breaks `:2607`; the task gate and the required `--pr` break the same tests as Fix 1. The Variant 2 advocate conceded; its extra documentation anchors and named failure tokens were merged into the winner.

## Risk + Rollback

- **Likelihood of regression**: medium, in the test suite: many existing entry and task calls have no pull request in their fixture world and need a PR added or `--pr`; at least ten entry calls and about twenty task calls, to be counted at implementation. `:2894` becomes a usage failure (exit 2) and `:2901` must be updated.
- **Test coverage of the changed code**: good once the matrix is added; none of the five steps has an open-PR test today.
- **Mitigations**: one live read-only `gh pr view <a merged PR> --repo IronbellyOrg/IronClaude --json mergedAt` check during validation (pending permission) for the empty-`mergedAt` risk; keep the `--match differs` path network-free for the entry and task contract change; the extra issue read in evidence before refusal is read-only and accepted.
- **Rollback**: `git revert` of the change; the plugin twin is reverted with it.

## Follow-up tasks

- Plugin mirror drift: the twin already differs from src in 5 files and nothing in the Makefile writes `plugins/`; the docstring of `tests/commands/test_closeout_command.py:135` says `build-plugin` copies it, which the Makefile contradicts. `Suggested type`: `docs`.
- Optional later hardening: also require `state == MERGED` in the predicate. `Suggested type`: `refactor`.

## Grounding Gaps

- No run was made: re-run permission is unknown, so what a live hand-run prints is inferred from source. The five measurements (M1-M5) in the tasklist are pending, and the live `mergedAt` check on a real merged PR (assumption A-001) is pending.
- codegraph index was truncated and stale (`graph:stale`), so symbol and caller lookups used Grep and Read.
- The Wave 1.6 producer-discriminator trigger fired literally (11 surviving rows); its purpose, separating competing explanations for one observed value, does not apply here because the rows are independent sites lacking the same guard. No probe pairs were queued; the interpretation is recorded in diagnosability-context.md.
- The adversarial debate ran at quick depth: Round 2 and the invariant probe were skipped by design; two low-severity points (S-001 layout, C-005 read-failure wording) stayed unresolved.
- `docs/user-guide/commands.md` and two other docs with closeout mentions were not read.
- The plugin drift (5 files) is inferred from Glob and Grep, not from a byte diff, and the parity test was not run.
- Fixtures in `tests/skills/test_closeout_protocol.py` were read by the quality-engineer worker, the advocates and the calibrators, not executed. Two line anchors in the self-review (`refs/result.md:60`, `settle.sh:16`) were wrong and were corrected by the parent to `refs/result.md:66` and `settle.sh:17`.

## Next Steps

- Pending tasklist rows (informational, from diagnosability-tasklist.md): M1 `settle.sh audit <PR>` on an open-PR fixture prints `AUDIT clear|flagged` rather than `AUDIT escalated` (true => the guard is absent, false => refuted); M2 to M5 the same shape for issue, evidence, entry with `--issue-open`, and task with `--dispatch`. Pending because re-run permission is unknown; the regression matrix above runs them through the existing fake-gh fixtures. Task 1: run those five through `make_world` with the target PR set to open then closed; rollback is deleting the added cases.
- Tier 2 with `--fix`, awaiting user accept: reply **yes** to proceed to the remediation chain (`sc:workflow` plan route), or apply the fix manually.
- After `/sc:implement`: run `/sc:reflect --mode post --spec <REPORT.md> --tasklist <pkg-now>/<id>.md --task-log <pkg-now>/progress.md --diff <baseline_ref>` before committing (`<pkg-now>` is the package under `.dev/tasks/to-do/` or `.dev/tasks/done/`).

## Audit

- **Hypothesis cards**: tier1-hypothesis.md, tier2-root-cause-analyst-hypothesis.md, tier2-refactoring-expert-hypothesis.md, tier2-quality-engineer-hypothesis.md (all in the output directory)
- **Adversarial artifacts** (Tier 2 only): .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/adversarial/adversarial/ (merged output: .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/adversarial/merged-output.md)
- **Self-review** (Tier 2 only): PASS, no blocking finding (self-review.md)
- **Audit log**: .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/audit.log

## Pipeline Hardening Closure

**Applicable**: true
**Closure verdict**: blocked
**Waiver status**: none
**Backtest status**: not_run
**Off-path review**: required

**Wave statuses**:

- **HC0 Applicability + Boundary Scan**: PASS — four boundaries touched (CLI/subprocess, gate-status-enum, duplicate-evaluator, sibling-pipeline)
- **HC1 Runtime-Entrypoint Verification**: N/A without result — specified, not proven: neither the fix-reverted nor the fix-applied witness exists yet
- **HC2 Contract Enumeration**: PASS — ledger holds 16 classified rows, no unclassified live consumer
- **HC3 Unmask + Sweep**: N/A — no prose classifier; sibling sweep K_true 5, K_swept 0 until the matrix exists
- **HC4 Effective-Input Proof**: N/A — the fix changes no review selector
- **HC5 Off-Path Reviewer + Waiver**: required, not yet performed (the later `/sc:reflect --mode post`); the adversarial debate and the self-review were not an off-path post-implementation review

**Evidence cards**:

- Runtime-entrypoint card: .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/runtime-entrypoint-card.md
- Contract ledger: .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/contract-ledger.md
- Unmask/sweep card: .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/unmask-sweep.md
- Effective-input card: .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/effective-input.md

**Known escapes caught**: None claimed

**Closure blockers**:

- NOT PROVEN — mandatory runtime proof waived or absent (HC1 witnesses and HC5 off-path review are outputs of the remediation, not of this diagnosis; the plan must carry them as required steps)
