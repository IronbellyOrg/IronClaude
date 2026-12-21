# Evidence Validation Report

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/REPORT.md.draft
**Timestamp**: 2026-12-20T23:16:55Z
**Validator**: evidence-validator agent (restricted profile), persisted by the parent on receipt (2026-12-20T23:20Z).
**Total citations**: 32 (30 file:line or behaviour-row citations, 2 commands). All 12 numbered Evidence items are counted, plus every other file:line the draft cites in its body.
**Verified**: 29
**Dropped**: 1
**Passed through (command, no reexec)**: 2
**Suggested report status**: partial

The draft's own `**Status**: success` does not match this: one citation was dropped and structural rule A5 fired.

## Verified citations

| # | Type | Location | Verdict |
|---|------|----------|---------|
| 1 | file:line | `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:338` (Evidence 1) | verified. The pre-push head guard reads only `headRefName,headRefOid,isCrossRepository` and has no `state`. |
| 2 | file:line | `SKILL.md:339` (Evidence 2) | verified. Headed "L3 with `--merge-guard draft` only"; holds the only OPEN rule. |
| 3 | file:line | `refs/merge-guard.md:155-158` (Evidence 3) | verified. Section 3 says the OPEN read applies "whatever the guard phase is, including `disabled`". |
| 4 | file:line | `refs/conflict-mechanical.md:156-164` (Evidence 4) | verified. "Three deltas", the same head read without `state`, failure `sync_head_mismatch`. |
| 5 | file:line | `refs/conflict-mechanical.md:197` (Evidence 4) | verified. `git push origin <target_sha>:<HEAD_BRANCH>`. |
| 6 | file:line | `src/superclaude/pr_submit/fsm.py:665-689` (Evidence 5) | verified. `pr_head_ok` is a pure string check with no state or remote-branch input. |
| 7 | file:line | `src/superclaude/pr_submit/merge_guard.py:515-516` (Evidence 6) | verified. `read.state != "OPEN"` returns `HALT_PR_NOT_OPEN`; `_inert` at 507 runs first. |
| 8 | file:line | `merge_guard.py:578-579` (Evidence 6) | verified with caveat (see Notes 1). |
| 9 | file:line | `merge_guard.py:488-495` (Evidence 6) | verified. `_inert` returns `"mode_off"` first. |
| 10 | file:line | `tests/pr_submit/test_merge_guard_scenarios.py:290-298` (Evidence 7) | verified. `pre_push` returns True when `not self.active`, before any read. |
| 11 | file:line | `src/superclaude/pr_submit/conflicts.py:151-178` (Evidence 10) | verified. `HALT_REASONS` has no `pr_not_open`. |
| 12 | file:line | `tests/pr_submit/test_merge_guard_protocol.py:682-687` (Evidence 11) | verified. `PREPUSH_SENTENCE`. |
| 13 | file:line | `test_merge_guard_protocol.py:849-857` (Evidence 11) | verified. Pins the sentence exactly once inside the single Wave 6 line. |
| 14 | file:line | `tests/skills/test_worker_contract.py:3472-3475` (Evidence 11) | verified. The key holds the whole Wave 6 line text. |
| 15 | behaviour row | `behaviour-definitions.md` row 1 (Evidence 12) | verified. |
| 16 | behaviour row | `behaviour-definitions.md` row 3 (Evidence 12) | verified. |
| 17 | behaviour row | `behaviour-definitions.md` row 4 (Evidence 12) | verified. The measurement matches `repro/ls-remote-measure.txt`. |
| 18 | file:line | `test_worker_contract.py:3536-3543` (Alternatives F1) | verified. |
| 19 | file:line | `SKILL.md:329` (Alternatives) | verified. "At L3 with `--merge-guard off`, print ... and make no draft-state call." |
| 20 | file:line | `tests/pr_submit/test_static_grep.py:136-147` | verified. |
| 21 | file:line | `tests/pr_submit/test_conflict_sync_protocol.py:165-170` | verified. |
| 22 | file:line | `tests/pr_submit/test_conflicts_core.py:1304-1314` | verified. |
| 23 | file:line | `refs/state-machine.md:220` | verified. Line 220 ends the pre-push exception blockquote. |
| 24 | file:line | `src/superclaude/skills/sc-release-protocol/scripts/release.sh:372` | verified. |
| 25 | file:line | `release.sh:460` | verified. |
| 26 | file:line | `release.sh:492` | verified. |
| 27 | file:line | `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:107` | verified. |
| 28 | file:line | `.dev/iterations/iteration-4/stories/1153.md:23` | verified. |
| 29 | file:line | `docs/developer-guide/pr-submit-merge-guard.md:5` | verified. |

A search of `docs/` found no match for `pr_not_open`, so the draft's statement that no user or developer doc names it holds.

## Dropped citations

| # | Type | Location | Reason | Recommended action |
|---|------|----------|--------|--------------------|
| 1 | file:line | `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:413` (Follow-up tasks) | snippet-mismatch. The draft says this line is an `awk 'NR == 1 {print $1}'` on `ls-remote origin "refs/heads/<name>"`. Line 413 is `out=$(git ls-remote origin "refs/heads/$1" </dev/null 2>/dev/null) \|\| return 1`, and line 414 prints `"${out%%[[:space:]]*}"`. That is shell expansion, not `awk`. | Remove the citation, or reword it as "takes the first token of the `ls-remote` output (`remote_tip`, `promote.sh:411-415`)". The first-line behaviour is the same, so the hazard is real, but the quoted form is wrong. |

## Passed-through citations (command, allow_command_reexec=false)

| # | Command | Note |
|---|---------|------|
| 1 | `uv run pytest .dev/troubleshoot/.../repro/test_repro_unchecked_state.py -q -p no:cacheprovider -o pythonpath=.` (Evidence 8) | Not re-executed by policy. `3 passed in 0.65s` is recorded in `tier1-observation.md`, "Executed observation (same shell)". The driver models the protocol text. |
| 2 | `uv run pytest .dev/troubleshoot/.../repro/test_repro_ls_remote_tail.py -q -s -p no:cacheprovider -o pythonpath=.` (Evidence 9) | Not re-executed by policy. `repro/ls-remote-measure.txt` records `1 passed in 0.13s`, git 2.47.3 and the decoy line with rc 0 under `--exit-code`; the run time rests on the parent's transcription. |

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| A1 | no (borderline) | none | none | Highest calibrated confidence is 0.75 (`tier2-system-architect-calibration.md:36`, `tier2-quality-engineer-calibration.md:36`; the others 0.67). The headline is a missing check, not an emitted token; neither captured span is a failing-run output. If the orchestrator reads `MERGED` or `OPEN` as the headline token, the Grounding Gaps clause would fire. Partial either way. |
| A2 | skipped | none | none | input absent: diff_path (null) |
| A3 | no | none | none | Draft Date 2026-12-20T23:15:05Z is not later than the latest artifact mtime plus 5 min, and is not T00:00:00Z. Duration 1920 s matches the start at 22:43:05Z (`audit.log:13`). |
| A4 | no | none | none | The closure verdict `blocked` is in the allowed set. |
| A5 | yes | `consensus_on_unobserved` | partial | `candidate-fixes.md:13-15` says consensus and Wave 4 was not run. The calibrations state the evidence class is static. The cards also carry a dynamic claim that GitHub returns head fields for a merged pull request (`tier1-calibration.md:66`, `tier2-quality-engineer-calibration.md:66`). The `ls-remote` tail match was measured, but the GitHub behaviour was not. |
| A6 | no | none | none | No discriminator or Reference-context rows (total-rows=0); first_instrumented_run empty. |
| A7 | no | none | none | `producers.md` has no producer rows; RUN-SITE is a concrete site (`execution-locus.md:6`). |
| A8 | no | none | none | OBSERVE-VIA is same-shell; no CI arm identified. |
| A9 | no | none | none | No literal Reference-context value and no captured reference arm. |
| A10 | no | none | none | capability-verdict is n/a; usable-capture-routes: 1. |

## Notes

1. **Evidence 6 wording is too strong.** The lines and snippets match. The gloss "both sit behind `_inert` (`:488-495`)" is not true for `_open_gate` (`merge_guard.py:574-580`): `post_ready_decision` (`:720-737`) calls `_open_gate` directly and takes no `mode` input. In practice the post-ready window only runs after a guarded release, so the off-mode conclusion survives. Say "reached only from the guard's decisions; engage, checkpoint and final release return `mode_off` first". The same wording is in the Diagnosis sentence "inert when the guard mode is off".
2. **The one drop is in Follow-up tasks, not Evidence.** All 12 Evidence items verified.
3. **Proposal anchors hold.** Every file:line the proposal relies on exists as described.
4. **Status conflict.** The draft says `success`; this validation suggests `partial` (the drop plus A5). Its hardening closure is `blocked`, and `hardening-closure.md` says the report status stays `success`. The orchestrator merges monotonically (failed, blocked, partial, success).
5. **Repo rules.** No violation found (stages only `src/` and tests; no bare `gh pr create`; no upstream interaction; no `src/superclaude/...` path in new prose).
6. **Inputs.** Every input was supplied except diff_path (null), so A2 was skipped. The draft's own mtime was not in `artifact_mtimes`.

Not checked: the two pytest commands were not re-run (policy); `evaluate_push_decision` at `fsm.py:220-251` was not read (the draft mentions it without a line citation).
