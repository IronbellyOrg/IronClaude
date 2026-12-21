eb639878b74414f64b28e836b443ef490e26b357
Review one task for spec compliance.

Task brief: T4 = "Task 4: Add the same-answer test from the main root and from a worker root" (Covers REQ-1238001). Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/TASK-WF-remediationSourc-20261220-231023.md, section `## Task 4` (starts at line 81; read only that section). Task text: In `tests/asks/test_asks.py`, using the Task 3 helper, add `test_own_project_keys_are_the_same_from_the_main_root_and_a_worker_root` asserting `relay.own_project_keys` is equal for a payload whose root is the main checkout and for one whose root is the worker worktree, and `test_a_worker_root_keeps_the_main_checkouts_ask_and_drops_other_projects` asserting that from the worker root an ask keyed by the main checkout is kept and the `OtherProject` ask is dropped (the old code dropped the main checkout's ask from a worker root).
Acceptance criteria:
T4.AC1: Both tests pass against the Task 1 code and fail against the old code.
T4.AC2: To show the new tests fail against the old code, run them before applying Task 1, or against a scratch copy of `git show HEAD:src/superclaude/cli/asks/relay.py`, and record which assertion fails. (Saved at /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/artifacts/t4-old-code.log: the HEAD copy of relay.py was swapped in, only these two tests ran, then the working copy was restored.)
T4.AC3: The key-set equality test also asserts the set holds neither the key of `OtherProject` nor the key of the folder that holds all projects' main checkouts.
T4.AC4: The equality holds for a worker that is a direct child of the worktree folder; the set from an external linked worktree is a superset (Task 5).
T4.AC5: `uv run pytest tests/asks/test_asks.py -q` passes. (log: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/artifacts/t4-test.log line 13: 152 passed)
Global constraints: (from the plan's `## Constraints`) 1. Change only `src/superclaude/cli/asks/relay.py` and `tests/asks/test_asks.py`; `src/superclaude/cli/sweep/scope.py` stays unchanged and `relay.py` gets no new import. 2. `_in_project`, the expiry handling and the no-usable-root rule stay as they are. 3. `own_project_keys` stays the one shared set; no second helper, no key filter in `_scan`, `send` or `pending_relays`, and no migration of rows already stored under a foreign key. 4. Never compare project keys by string prefix: the key encoding is lossy (`/` and `-` both become `-`), so `IronClaude-tools` must not match `IronClaude`. 5. Tests build their folder layouts under `tmp_path` and never touch the real worktree or home folders of the machine.
Start sha: eb639878b74414f64b28e836b443ef490e26b357
Diff against the start snapshot: git diff eb639878b74414f64b28e836b443ef490e26b357 -- src tests (the only changed file is tests/asks/test_asks.py; the change is purely additive: the two functions named above at lines 172 and 188, inserted after `test_main_checkout_root_keeps_workers_and_drops_other_projects` and before `test_a_foreign_ask_is_never_recorded_or_sent`; read /home/coder/workspaces/worktrees/IronClaude/issue-1238/tests/asks/test_asks.py lines 130-215. No existing line changed.)
Codegraph context: index_state: fresh; checked_at: 2026-12-20T23:15:52Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1238; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1238. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the added tests have no dependents; the code under test is `relay.own_project_keys` (relay.py:174) and `relay.own_project_asks` (relay.py:210), unchanged by this task; the helper `_build_project_layout` (test_asks.py:133) is Task 3's and is only called here.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
