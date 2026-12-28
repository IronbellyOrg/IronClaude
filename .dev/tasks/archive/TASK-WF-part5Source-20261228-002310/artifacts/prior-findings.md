review: 2 of 4

# Re-review of the amended part 5 plan (issue 1774)

## In plain words

Background: re-check after the coordinator's two security points were added to the plan.
What each answer does: No answer needed.
Risks: the planned branch-name read could ask another repository. It is repaired before approval.

## Findings

| Id | Grade | Fault | Fix |
|---|---|---|---|
| N1 | Blocking (Safety) | The planned BASE= call passes --repo "$REPO" in a fresh shell that never sets REPO, so gh gets an empty value and may pick its own default repository, possibly the upstream parent. | Write --repo "${REPO:?}" everywhere the plan writes that call, and have the new test pin that form. |
| N2 | Medium: | tests/skills/test_worker_contract.py keeps an exact list of gh pr lines (near line 3356); the plan does not name it. | Name the list in Task 2. |

## Findings block

```findings-v1
{"prior":"S1","status":"resolved"}
{"prior":"S2","status":"resolved"}
{"id":"N1","severity":"MAJOR","blocking":true,"category":"safety","anchor":"BASE=\"$(gh pr view <N> --repo \"$REPO\" --json baseRefName -q .baseRefName)\"","refs":["src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:7"],"claim":"REPO is not set in the call that reads BASE, so gh can resolve another repository."}
{"id":"N2","severity":"MAJOR","blocking":false,"category":"other","anchor":"and the pins in `tests/pr_submit/test_static_grep.py` and `test_conflict_sync_protocol.py` follow (S1)","refs":["tests/skills/test_worker_contract.py:3356"],"claim":"The exact-line list of gh pr lines is not named."}
```
