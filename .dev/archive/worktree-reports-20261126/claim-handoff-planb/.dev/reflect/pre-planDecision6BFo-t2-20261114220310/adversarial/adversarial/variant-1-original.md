persona: analyzer
model_class: sonnet
model: sonnet
(card text as returned by the reviewer; the orchestrator added only these three header lines)

verdict: PASS-WITH-NOTES. Every file path, symbol and line number re-read matches the repo, and the approval-core design holds. One deliverable (Task 3's lock) would fail on first use, and several test and ordering gaps remain.

coverage: R1 B1b handoff: T9,T11,T12. R2 Q34 G1 with guard-loss acceptance: T8. R3 G2: T13,T14. R4 label and comment approval with rules: T4,T5,T6. R5 one record key: T3 with T4,T6. R6 helper, hash, stage-status: T1,T2,T3,T6. R7 latency: T16,T18. R8 watcher prompt change and pins: T11. R9 coordinator duties, brief builder, contract updates: T7,T9,T10. R10 docs: T12,T16,T17. R11 merged-spec change list: T18. R12 FU-1 a-j, order, dependencies, tests: T8 plus Depends lines. R13 open owner decisions from Q35: T18 (Q35-Q41 only; partly covered, see F6).

findings:
- F1 | medium | Task 3 | src/superclaude/cli/issue_watch/record.py:391-397,403. FileStore.lock() opens an existing `lock` file with no O_CREAT and raises LockError("lock_missing") if absent; LOCK_EX|LOCK_NB means a concurrent second caller gets LockHeld. The plan never creates the lock file in a fresh approvals directory, so the first record-create would fail, and "appends evidence" is refused for a concurrent caller unless it retries. Fix: add an init step creating the directory and the 0600 `lock` file; say LockHeld means retry the append; test both.
- F2 | medium | Task 11 | tests/issue_watch/test_no_text.py:66, test_security_invariants.py:67, test_launch.py:36. The task's test list omits three prompt constants (PROMPT_SHAPE, _PROMPT_RE, PROMPT) and the accepted/rejected input lists (test_security_invariants.py:79-111, test_launch.py:89,121-134); "/sc:issue --claim 1" at test_security_invariants.py:81 flips from accepted to rejected. The "113 mentions in 11 files" figure is mixed; a grep of tests/issue_watch finds 85 matches in 7 files. Two cited lines are off (launch_argv call at test_no_text.py:465; literals in test_cli.py at :240 and :604). Fix: add the constants and lists; make acceptance "uv run pytest tests/issue_watch/ is green".
- F3 | medium | Tasks 8, 9, 10, 11. Task 9 waits on the Task 8 live run and Task 10 waits on Task 9, yet the Task 8 run must show the ask/reply round trip; read literally the dependencies are circular. Fix: state that the Task 8 run uses a hand-written throwaway brief without the Task 10 rule or Task 7 builder, and that Tasks 9 and 10 are written after its receipt.
- F4 | minor | Task 4 | predicates.py:85,96,133-139. Task 4 matches the label actor id against the assignee, but DiscoveredIssue.assignees holds logins and LabelEvent.actor_id is an int; CommentEdit has only author_login, so comment-author checks depend on the Task 5 projection. Fix: state the login-to-id mapping and which fields Task 5 supplies.
- F5 | minor | Tasks 16, 17. Line numbers on origin/master (46, 41, 816, 864, 629) cannot be checked at base 0406ef5b0 [INFERRED]; re-read after the rebase.
- F6 | minor | Task 18. The source asks for open decisions numbered from Q35; Task 18 lists Q35-Q41, all answered, and opens none after. Undecided: the G2 release route (Task 13) and the PR go for Tasks 16 and 17. Fix: add numbered open items for them.

checked and correct: main.py:563-565; record.py:310/370/381; launch.py:33/84/95/119; predicates.py:253-255, :228-231; launch-level-guard.sh:318, :347-364, :353, :45, :474-478; orca_worktree.py:681-697 and :1485; issue.md:16 and :43-44; WORKER-CONTRACT.md:53-58; tests/docs has no issue-watcher test.
not read: guard :376-387; the "27 checks" claim; any Orca runtime fact.

confidence: 0.8
