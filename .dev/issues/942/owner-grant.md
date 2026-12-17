
# Owner grant for issue 942: choose the fix (turn prompt suggestions off in worker worktrees)

- Date: 2026-11-30 (owner's chat message, recorded by the coordinator COORD-IronClaude from that message)
- Owner's words: "C", answering the coordinator's question where to put the switch (A: user settings, B: the ccsession-orca wrapper, C: a per-worktree settings file written by the claim and start steps in this repo). Earlier the same day: "the solution is simple: Turn suggestions off for worker sessions (promptSuggestionEnabled: false or CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false)".
- Scope: one comment on issue 942 recording the decision, and a plan (no code edit) for writing a worker-only settings file in the worker worktrees, built by the issue 942 worker and approved by the owner at its plan hash.
- Not covered: editing `~/.claude/settings.json`, the `ccsession-orca` wrapper, any code edit, commit, push or pull request.

Grant 2026-12-01 (owner, in chat, "2) yes"): the worker applies the N1 wording fix to plan TASK-WF-ownerDecisionC-20261130-213517 (lines 67, 73, 167 and the checks of Tasks 2 and 7: the executor checks only that the before reading exists and that git diff --name-only lists neither owner file; the coordinator takes the after reading after the worker reports done), archives the old plan, recomputes the hash. The two review marks are cleared only if a re-review shows no Blocking finding. Plan approval of the new hash is a separate step.

Grant 2026-12-01 (owner, in chat, "you don't need to bring me the file, if it is approved then move both to the sc:implement phase"): when the repaired plan's re-review shows zero Blocking findings (review_verdict not FAIL) and the coordinator's scope checks pass (files added only as granted; no push, merge, commit or outward action scheduled), the coordinator binds the final hash itself and starts /sc:implement with no further stop. A failed check or a still-failing review comes back to the owner. This does not cover a commit, push or PR: for 949 the PR grant stands (coordinator opens it through /sc:pr-submit --monitor 3 after the changed-file check); 942 has no PR grant.

Standing grant 2026-12-01 (owner, in chat): same as 949: when the re-review of the new plan shows zero Blocking findings, no FAIL in the contract and the scope check passes, bind the hash and send /sc:implement with no further stop. Any failed check goes to the owner.

Approved 2026-12-01 (owner, in chat: "approve 942 and 950 and 949 and move them to implement"): plan TASK-WF-ownerDecisionC-20261201-011127, plan-sha256 43bb5b0b32c53e7e3cf4fc5350c2a53deac02d7589a3e010131d8991461e3303, re-review PASS with notes, 0 Blocking. I updated the contract's stale finding_counts and fix_cycles from the rereview-1 card (note in the contract). /sc:implement sent. Overlap: this change and issue 949 both edit orca_worktree.py; rebase conflicts are resolved at PR time.

Grant 2026-12-01 (owner, in chat, "yes"): open the pull request for 942 through /sc:pr-submit --monitor 3 on the fork after the changed-file check; never merge. After reading of the two owner files taken 2026-12-01T02:42Z: identical to the before reading (settings.json and ccsession-orca unchanged). Committed on ironbelly/issue-942 and rebased onto origin/integration; .dev/troubleshoot/diagnosability-rounds.json (changed before the task) was not staged.
