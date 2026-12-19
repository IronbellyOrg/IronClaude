# Hypothesis: settle.sh has no merge test of its own, and its one indirect test (`:583`) covers only a done verdict that cites a PR the evidence lists as not merged, so an open-PR hand-run reaches printers and writes on every step

**Agent**: root-cause-analyst (troubleshoot-analyst worker, lens only)
**Tier**: 2
**Timestamp**: 2026-12-01T22:11:30Z
**Cause class**: Logic regression (missing guard); the code never had the check.
**Claim class**: `mixed` (missing guard is `static_defect`; the printed and written output on an open PR is `runtime_behavior`)
**Evidence class**: `source_static`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts (docs/designs/sc-closeout.md D3 and `SKILL.md:62-63` put the merge rule in the script; the script has none; docs not re-read by this worker)
runs-in=not required (execution-locus SAME-ENV: yes)

## Claim

Agrees with Tier 1: no step of `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` decides from `mergedAt` or PR `state`. Extends it in one respect: Tier 1's "no merged test on any path" is slightly too strong, because there is one indirect test at `:583`; it does not cover the symptom. An open-PR hand-run reaches a printer on all 11 producer paths and a real write on P2, P3, P7, P9 and P11. The decision belongs in a shared script gate, because `find_issue`, `read_issue`, `reopen_guard`, `do_close`, `write_done`, `write_not_done` and `cmd_check` contain no merge test.

## Evidence

- `settle.sh:250-300` (`find_issue`) reads the issue via `gh api repos/.../issues/$n`, tests only `has("pull_request")` and counts; `:367-372` (`read_issue`) tests only that the answer is an object. Neither touches PR state. P1, P4, P5, P6 sit after these calls.
- `settle.sh:374-390` (`reopen_guard`) tests closed/reopened events against `MARK_AT`; `:689-707` (`do_close`) tests only the issue `state`. Both are issue-side.
- `settle.sh:717-753`: `write_done` / `write_not_done` read `.mergedAt` at `:728` and `:745` only to format a date (default `unknown`); not a test. `:763` PRJ read never tests `mergedAt` (`:765` checks `type == "object"` only).
- The one indirect test is `settle.sh:583`: `if [ "$V_WORD" = "done" ] && [ -n "$st" ] && [ "$st" != MERGED ]` refuses a done verdict that cites, in a CRITPR line, a PR whose `state=` in evidence.md is not MERGED (`EVIDENCE_TABLE_AWK` `:531-540`). It runs only inside `verdict_load`, reached only after the marker path and only on `--verdict`. It guards P3 (done only) and P5. It does not guard P1, P2, P4, P6, the not_done branch of P3, or P7-P11, nor a done verdict that cites no PR.
- `settle.sh:127-158` (`cmd_check`) validates status words and `why` tokens against `refs/settle.md` rows only; it reads no PR.

Write-reaching path per step (open PR, `--match` not `differs`):

| step | path to the first write | write | producers |
|---|---|---|---|
| issue, marker already on the issue | `:801 load_pr`, `:803 find_issue`, `:804 read_issue`, `:817 scan_marker`, `:822 reopen_guard`, `:823 do_close` | `gh issue close` `:698` | P2 (P1 prints only, `:813`) |
| issue, done verdict | `:827 verdict_load` passes unless `:583` refuses, `:832 write_done`, `:731 post_note`, `:735 do_close` | `gh issue comment` `:672`, `gh issue close` `:698` | P3 |
| issue, not_done verdict | `:833 write_not_done`, `:748 post_note` | `gh issue comment` `:672`; `:583` never applies (done only) | P3 |
| audit | `:875 load_pr`, `:880 find_issue`, `:881 read_issue`, `:889-891` print | no gh write; `make_work` `:874` makes a temp dir | P4, P5, P6 |
| evidence | `:944 resolve_repo`, `:947 mktemp -d`, `:1003` file write, `:1076` print | filesystem only | P7 |
| entry | `:1103` only gate; `:1108` prints already_final for `--issue-open`, else `:1116` | `superclaude orchestrator report-entry --key --closed` | P8, P9 |
| task | `:1186 resolve_repo`, `:1194` needs `--dispatch` or `--issue-done`, `:1200-1204` needs orca, `:1247` | `orca orchestration task-update ... --result "merged $GH_REPO#$PR"` | P10, P11 |

behaviour-definition: row 1 (inherited from the Tier 1 card; not re-verified by this worker).

## Proposed Fix

Same single claim and fix as Tier 1: one shared `require_merged` gate in `settle.sh` after the `--match differs` check and before any read or write. issue and audit call it right after `load_pr` (`:801`, `:875`); evidence after `resolve_repo` (`:944`) before `mktemp` (`:947`); task after `resolve_repo` (`:1186`) before `:1194`; entry gains `--pr` and `resolve_repo`, and calls it after `:1103` before `:1107`. Non-empty `mergedAt` passes; empty prints `why=not_merged` through the step's printer and exits 1 with no write; a failed read keeps the step's lookup token. Add `not_merged` to `refs/settle.md` so `cmd_check` accepts it.

Test: an open target PR on each of the five steps asserting `escalated why=not_merged`, exit 1 and only the PR read in the gh log; a case for the `:583` path; a case where the marker is present on an open PR (the P2 path) showing `do_close` is not reached.

## Confidence

Self-reported: 0.65 (capped: `runtime_behavior` claim with `source_static` evidence).
- Evidence grounding: 1.0. Every line cited was read in this pass.
- Runtime check: 0.5. No executed reproducer.
- Symptom coverage: 1.0.
- Reproducibility fit: 0.5.
- Fix directness: 1.0.
- Domain coherence: 1.0.

## Risks

- Required `entry --pr` breaks every caller and test that omits it (`SKILL.md:66`, tests near `:2905`).
- A merged PR whose API answer has an empty `mergedAt` would be refused.
- One more `gh` call in evidence, entry and task.
- `:583` still guards done verdicts, so the new gate must run first, or its not-merged message is shadowed by `no_verdict` for the issue step.

## If I'm wrong, it's probably because...

Merge is meant to be decided only by `branch-landed.sh` and the model, and `--match differs` is the intended and sufficient contract (`SKILL.md:63` read the other way).

## Falsification standard

Parent-run, not run by this worker: against an open PR in the scratch harness, `settle.sh issue <PR> --issue N` with a counting marker on the issue and a fake `gh` that logs calls. Expected under this claim: `gh issue close` appears in the log and the output is `ISSUE settled how=closed_now`. If instead the output is `escalated` and the log has no `issue close`, this hypothesis is false.

## Evidence classification

- **Claim class**: `mixed`.
- **Evidence class**: `source_static`.
- **Runtime check performed?**: no. The worker has no shell.
- **If REFUTE verdict, coverage statement**: Not applicable (AFFIRM).

## Alternatives considered

- "`:583` makes the issue step safe": rejected; it covers done-verdict writes only when a criterion cites a PR the evidence lists as not merged. Marker path, not_done, P1, audit not_done, evidence, entry and task are not covered.
- "`load_pr` is the one choke point": rejected (as Tier 1); evidence reads its own PR copy at `:956`, and entry and task never read a PR.

## Grounding gaps

- No runtime capture of an open-PR hand-run; printed lines and writes inferred from source.
- Not read by the worker: `VERDICT_AWK` rules `:396-517` (whether a done verdict must cite the target PR in a CRITPR line is unknown); `merger_name` partly; the note templates.
