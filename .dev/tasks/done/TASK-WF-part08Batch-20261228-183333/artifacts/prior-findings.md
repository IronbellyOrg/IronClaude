```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.45
citations_total: 41
citations_revalidated: 41
citations_dropped: 2
citations_inferred: 17
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: a pre-run review of the plan for part 08 of issue 1671 (ten more scored test cases, c11 to c20, for an experiment in which one model finds defects and another tries to disprove them).
Verdict: FAIL. One acceptance check in Task 3 cannot be met while the plan is being run.
What each answer does: Fix the one sentence: the plan can be run. Run it unchanged: the reviewer of Task 3 is expected to mark that check "cannot verify", which does not count as a pass.
Risks: six lesser weaknesses (below) stay if only the blocking one is fixed.

## Blocking

### F2 (label HIGH). Blocking (Decision): Task 3 requires hosted checks on a pull request that does not exist yet

- **Where:** `PLAN:64`: "`make test` is left to the hosted checks, which must pass on the pull request (F2)."
- **Why it breaks:** no plan step opens a pull request. The executor's review rule says "AC not observable from the diff and no check/log/test added → `cannot-verify`" and "`cannot-verify` is not a pass" (`IMPL/refs/qa.md:121`). Under `--unattended` only, a criterion that needs a pull request is not performed and ends blocked (`IMPL/refs/unattended.md:150`).
- **Fix:** end the sentence at "`make test` is left to the hosted checks". Move "the hosted checks must pass on the pull request before merge" to Constraints.
- **Support:** the plan for part 07 used the shorter ending (`P7/TASK-WF-part07Batch-20261228-065114.md:63`) and its task passed (`P7/progress.md:8`).

## Medium (real weaknesses, do not fail the review)

| Id | Problem | Where | Suggested fix |
|---|---|---|---|
| F1 | If part 08 is the last of parts 6 to 9 to merge, no step runs the checker on the full set of 33 | `PLAN:64`; `SPEC:189` | Add: in that case run `check_cases.py --full F/cases` and save the output |
| F3 | The changed-paths check sees committed files only, so before a commit it passes on nothing (the plan's own record lists this as unrepaired and says the check is run after the local commit) | `PLAN:66`; package `return-contract.yaml` | Also list `git status --porcelain` paths |
| F5 | Replacing a rejected planted case leaves its old line in `defects.jsonl`, which the "every planted line" packet check cannot find | `PLAN:45`, `PLAN:51`; `F/review_packet.py:37` | Replace that case's line, do not append |
| F6 | Unlikely: if the spare cases from unused packages run out, the note drawn for earlier case c02 changes and the first batch's test fails, while the plan forbids editing c02 | `PLAN:24`; `F/ftd/draw.py:88` | Stop and tell the coordinator in that case |
| F7 | No file is named for the pull request text that a Task 3 check reads | `PLAN:65`; `P7/TASK-WF-part07Batch-20261228-065114.md:64` | Name `./artifacts/pr-body.md` |
| F8 | A third batch built in parallel that merges its rejections first can change which spare fills a slot in this batch | `PLAN:60`; `F/TRIMMING.md:15`; `F/ftd/draw.py:67` | Coordinator holds the third batch's rejections until this one merges |

## Notes

- F4: the plan's new same-task uniqueness test passes before the cases exist (`PLAN:31`, `PLAN:37`). The existing batch test does fail first (`F/tests/test_batch_cases.py:30`).
- F9: "redraw" does not say the draw file is rewritten; the tests would catch it (`PLAN:31`; `F/tests/test_pilot_cases.py:103`).

## Inferred requirements (Pass 2)

The spec has no numbered requirements, so all 17 were read out of part 08 (`SPEC:149-217`). Matching quality is the reviewer's judgement.

| INF id | Requirement (short, paraphrased) | Spec line | Match |
|---|---|---|---|
| INF-001 | ten cases from the seeded draw, five clean, five planted, two security or data-loss | 178 | covered |
| INF-002 | plain files within 130 lines and 24 KB, with answer key and ruling | 179 | covered |
| INF-003 | one defect on an added line per planted case, listed | 180 | covered |
| INF-004 | second reader rules each case from saved text | 181 | covered |
| INF-005 | case list entries including trimming removals | 182 | covered |
| INF-006 | rejected case replaced by next spare; planted code never run | 184 | covered |
| INF-007 | make test, make lint, make verify-sync pass and are shown | 188 | partial |
| INF-008 | full set of 33 passes when the last of parts 6 to 9 lands | 189 | uncovered |
| INF-009 | no finished task in two batches | 190 | covered |
| INF-010 | checker passes on the ten cases | 191 | covered |
| INF-011 | no secret-pattern match | 192 | covered |
| INF-012 | neutral ids; nothing sent to a model says planted | 193 | covered |
| INF-013 | only experiment folder and .dev/tasks, under 1,500 lines | 194 | covered |
| INF-014 | failing-first test for the ten cases | 198 | covered |
| INF-015 | failing-first test on package uniqueness | 199 | covered |
| INF-016 | coordinator-named second reader | 204 | covered |
| INF-017 | trimming rules; planted line in every packet | 217 | covered |

Coverage: 16 of 17 covered or partly covered (0.94); 15 of 17 fully.

## How this was reviewed

- One first pass by the orchestrator, then three independent read-only reviewers (sonnet, haiku, opus). Each card was re-graded blind (0.45, 0.35, 0.45). The header confidence is the merged base card's score.
- Merge by the adversarial-debate step: advocates agreed on 0.80 of points. It reported itself partial: the scoring rubric was skipped, only part of its instructions were read, and the base card was picked from the blind scores (`adversarial/return-contract.yaml`).
- One probe rated F7 high; the merge graded it Medium because the same wording passed in part 07.
- Departures from the protocol: the requirements table was built by the orchestrator, not a requirements agent; the reuse audit was skipped (the plan proposes no new components); memory files were not read; the review engine was the older three-reviewer rotation because this session runs behind a model gateway; the class of the plan's author model is unknown.

## Not checked

- The citation checker rejected two line numbers in the first draft (`qa.md` line 122 and plan line 58). Both were replaced by the correct lines; no finding was removed. That is why the status says partial.

- Whether the named second reader (`claude-sonnet-5-6`) differs from the model being tested in the experiment, which the experiment spec requires (FR-33). UNVERIFIED.
- No test, lint or checker command was run; this is a pre-run review.

## Grounding

PLAN = `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part08Batch-20261228-181534/TASK-WF-part08Batch-20261228-181534.md`
SPEC = `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1671-p08-o1/issue.md`
F = `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove`
P7 = `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/done/TASK-WF-part07Batch-20261228-065114`
IMPL = `/home/coder/.claude/skills/sc-implement-protocol`
