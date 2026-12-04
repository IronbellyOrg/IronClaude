# Evidence Validation Report (Tier 2 report)

Persisted by the orchestrator from the evidence-validator agent's returned result for `REPORT.md.draft`. The first-pass validation of the earlier Tier 1 report is kept in `evidence-validation-first-pass.md`.

**Timestamp**: 2026-12-03T15:26:56Z
**Total citations**: 38 (unique) | **Verified**: 37 | **Dropped**: 0 | **Passed through (command, no re-execution)**: 1 | **Suggested report status**: success at validator level; the orchestrator keeps `partial` (confidence 0.67 below 0.85, hardening closure NOT PROVEN, debate non-convergence, self-review blockers).

## Verified

All 16 transcript lines (881 L1422, L1426, L1454, L1455, L1516, L1544, L1570, L1828, L1884; 706 L2896, L5259, L5332, L5361, L5444, L6695, L7116), all source citations (`launch-prompt.md:45-53`, `WORKER-CONTRACT.md:23, 42, 301`, `launch-level-pre-push.sh:17`, `sc-pr-submit-protocol/SKILL.md:298, 299`, `fsm.py:620`, `remediate.py:73-74, 81-82`, `remediation.md:31, 84, 91`, `SKILL.md:95, 101`, `managed-workspace.md:10`) and the three contract files were re-read and match. The search claim "0 matches in 23 files" for `src/superclaude/skills/sc-pr-submit-protocol/` was re-confirmed independently (Glob lists 23 files; Grep found none). The "84 seconds" (L1426 10:09:29.9Z to L1570 10:10:53.6Z, 83.7 s) and "stopped and pushed nothing after L6695" (no `git push` after it in the 706 transcript) are supported. "1132 and 1137 carried exactly six" is right for the route input (706 route call fed `--blocking 6`) and the open blockers.

## Dropped

None.

## Passed through (not re-executed)

`gh pr view` of 1129, 1132 and 1137 (bodies, merge times 11:57:27Z, 13:01:40Z, 13:18:29Z). The 881 L1570 body text and the 706 L5444 title are independently confirmed from the transcripts; the merge times and the 1132 and 1137 bodies are not.

## Structural assertions

A1 no (max calibrated 0.67; the tokens are in captured output with provenance); A2 skipped (diff_path absent); A3 no (Date 15:25:56Z within the allowance of the newest artifact mtime, not T00:00:00Z); A4 no (closure verdict `blocked` is in the allowed set); A5 no (adversarial was invoked; all four calibrations declare `mixed`); A6 no (no Reference-context values: total-rows=0); A7 no (RUN-SITE not `pending-producers`; producer-count=0); A8 no (the failing arm is two worker sessions, not a CI job); A9 skipped (no probe rows); A10 no (`capability-verdict: n/a`). No structural FAIL.

## Corrections the validator asked for (all applied to the draft)

1. Evidence 5: "no caller in `src/superclaude` code" needs the fuller list of hits: prose at `SKILL.md:299` and `:308` and `refs/conflict-mechanical.md:68, :162`, tests (`test_conflict_e2e.py`, `test_conflict_sync_protocol.py`, `test_merge_guard_protocol.py:553`, `test_pre_pr_checks.py`, `test_static_grep.py`, `tests/skills/test_worker_contract.py`), docs (`docs/testing/v5.0.0/user/D07-pr-submit.md:75`, `CHANGELOG.md:559`). Two long matching lines (`SKILL.md:299`, `:308`) were truncated by the search tool; `:299` was read directly, `:308` assumed prose.
2. Follow-up item: "no caller in `src/superclaude` code".
3. Evidence 10: the skill name in the transcript is `sc:pr-submit-protocol` (colon).
4. Add a clause that the 706 contract stores a stale `finding_counts` blocking 9 against the routed 6, and say that the 84 seconds count from the `escalate` result (the `mark` call was 66 seconds before the PR call).

Other notes: a file named `evidence-validation.md` already existed (the first-pass validation, now renamed). The existing pin tests named in the last Grounding Gap bullet were not checked for what they assert. Claims about the pre-push hook cost are second-hand from the system-architect card. No repo-rule violation found.
