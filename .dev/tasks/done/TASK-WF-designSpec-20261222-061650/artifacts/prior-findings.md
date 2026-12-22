review: 2 of 4
verdict: PASS

Reviewer: reflect-reviewer (read-only), opus class. Candidate: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-061151/TASK-WF-designSpec-20261222-061151.md` (sha256 1eb17a6b4dee0a2b6fc352440a405b9ecca4744e1a181e6697e86fa53db66665). Baseline: `.dev/tasks/archive/TASK-WF-designSpec-20261222-053020/TASK-WF-designSpec-20261222-053020.md` (sha256 1c5783d50b2c1add1aba9a360458d26b46ad36515281a6c81ab3b68d9a1d197b). Prior report: `.dev/reflect/pre-designSpec1593-20261222053542/REPORT.md` (sha256 5edd5ae23418724041fc037f49d411be9494c3d5aadef062b1b77e88be10519c). Diff supplied by the coordinator: `.dev/reflect/pre-designSpec1593-20261222053542/rereview-1/diff-w.txt`.

All three blocking findings from review 1 are fixed, and the changes added nothing new that blocks.

## Step 1: Evidence block (diff-w.txt)

BEFORE (baseline)
- line 6: `slug: TASK-WF-designSpec-20261222-053020`
- Task 4 acceptance (line 83): `uv run pytest tests/skills/test_launch_prompt_handoff.py -q` passes.
- Task 5 acceptance (line 96): `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_worker_contract.py -q` shows no new failure from these pins.
- Task 6 (line 103): `... remove the entry for "or, when it holds none, whose result.done names one" (about line 6379); replace "A later completion for the same issue replaces the saved number" at both places (about lines 6389 and 6798); ...`
- Task 10 (line 156): `Each row must give zero questions on the old text where the plan says so (partial without grant row, O3, two pull requests, stage start, Status move, two copies).`

AFTER (candidate)
- line 6: `slug: TASK-WF-designSpec-20261222-061151`
- Task 4 (line 76), added sentence: `(F3) In the same step move the whole-file sha256 pin of templates/launch-prompt.md in tests/skills/test_issue_protocol.py (about lines 2609-2623, checked by test_stage_text_is_unchanged, about lines 2669-2676) to the sha256 of the edited file, with a comment that names the previous digest and says the card-moving text (the stage.md clause at about lines 32 and 68) is unchanged.`
- Task 4 acceptance (line 83): `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_protocol.py -q` passes.
- Task 5 (line 90), added sentence: `(F3) The third pin moved is the whole-file sha256 of templates/launch-prompt.md in tests/skills/test_issue_protocol.py ...: move the digest Task 4 recorded to the sha256 of the edited file, with a comment that names that previous digest and says the card-moving text ... is unchanged.`
- Task 5 acceptance (line 96): `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_worker_contract.py tests/skills/test_issue_protocol.py -q` shows no new failure from these pins.
- Task 6 (line 103), inserted sentence: `(F1) delete the two saved_number entries of _PM_PHRASES that pin the replaced sentence (about lines 6359 and 6360); replace the _PM_MUTATIONS pair whose old side is "result.done keeps that line and is the fallback when the run note holds no number" (about line 6660) with a pair on the new text (revert "adds its number beside the saved ones" to the old replace sentence); change the _PM_WALKTHROUGH phrases "before and independent of complete" (about line 6776) and "result.done keeps that line and is the fallback" (about line 6783) to "before step (1) of any issue" and "in the worktree_path of each of the issue's handoff records";`
- Task 10 (line 156): `Each row must give zero questions on the old text where the plan says so (partial without grant row, O3, stage start, Status move, two copies); (F2) the two-pull-request row gives 1 question on the old text (the second number replaces the first) and 2 on the new text.`

## Review 1's blocking findings

F1 (Task 6 missed five test checks on the text it replaces): resolved. A search of all of `tests/` for every piece of text Task 6 replaces or deletes finds matches only in `tests/skills/test_worker_contract.py` at :6359, :6360, :6379, :6389, :6660, :6776, :6783 and :6798, and the AFTER text handles all eight (:6359 and :6360 deleted, :6379 removed, :6389 and :6798 replaced, :6660 becomes a new mutation pair that `_pm_problems` (:6535-6544) flags, :6776 and :6783 move to two phrases that Task 6 also adds as required phrases). The one remaining `saved_number` entry (:6361) stays true. Task 6's own acceptance can be reached.

F2 (Task 10 put the two-pull-request row in the zero-question list): resolved. The AFTER text matches `merged-requirements.md:274` ("(b) and (c) give 0 questions, (d) gives 1") and `WORKER-CONTRACT.md:479`.

F3 (Tasks 4 and 5 edit the launch prompt without moving its whole-file checksum): resolved. `tests/skills/test_issue_protocol.py:2609-2623` holds the only checksum pin (digest `05140e02...` at :2623); Tasks 4 and 5 now both move it and both run that test file; no other copy of the digest exists in `tests/`. The card-moving `stage.md` clause at launch-prompt.md lines 32 and 68 stays unchanged. Task 5 depends on Task 4, so the digest Task 4 recorded exists when Task 5 runs.

## New findings

N1 (minor, origin=changed, does not block). The Task 10 fix (F2) says the two-pull-request row gives 1 question on the old text. `source.md:133` summarizes T-C5 as "rows give 0 questions on old text", and the plan says the spec wins when it disagrees with the text of record, so a strict reader could revert the correct value of 1. The value 1 is right (merged-requirements.md:274 and the current contract). Fix: tighten source.md:133 or say in the plan that the row counts of merged-requirements.md:274 take precedence there.

## Coverage

Covered: every hunk of diff-w.txt; blockers F1, F2, F3 against the AFTER text only; `tests/skills/test_worker_contract.py:6330-6410`, `:6520-6770`, `:6772-6890`; `tests/skills/test_issue_protocol.py:2590-2684` and its other launch-prompt references; `src/superclaude/core/WORKER-CONTRACT.md:478-480`; the whole of `launch-prompt.md`; `merged-requirements.md:274`, `source.md:118` and `:133`. Not re-checked as instructed: Medium findings F4 to F9 and Notes F10 to F14. Not checked: no tests were run (read-only reviewer).

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the two-pull-request row gives 1 question on the old text (the second number replaces the first) and 2 on the new text", "refs": [".dev/tasks/to-do/TASK-WF-designSpec-20261222-061151/source.md:133", ".dev/brainstorms/20261222-040335-pr-submit-merge-alert/merged-requirements.md:274"], "claim": "source.md:133 summarizes T-C5 as 'rows give 0 questions on old text' and the plan says source.md wins on conflict, so a strict reader could revert the correct value of 1 that merged-requirements.md:274 states."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
```
