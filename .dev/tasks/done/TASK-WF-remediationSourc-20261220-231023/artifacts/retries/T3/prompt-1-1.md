5abc6cb101d2634783d97725b91b9e55d0d03dda
Review one task for spec compliance.

Task brief: T3 = "Task 3: Add the main-checkout test with a real foreign project beside it" (Covers REQ-1238002). Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/TASK-WF-remediationSourc-20261220-231023.md, section `## Task 3` (starts at line 67; read only that section). Task text: In `tests/asks/test_asks.py`, add a helper `_build_project_layout(tmp_path)` that returns the paths of the main checkout, the worker worktree, `OtherProject` and the foreign worker, and builds this layout under `tmp_path`: a main checkout `IronClaude` with a `.git` directory and `.git/worktrees/issue-7`, a worker worktree `worktrees/IronClaude/issue-7` whose `.git` file points at that admin folder, an unrelated project folder `OtherProject` beside the main checkout with its own `.git` directory, and a foreign worker `worktrees/OtherProject/issue-9`. Add `test_main_checkout_root_keeps_workers_and_drops_other_projects`: with `payload["scope"]["root"]` set to the main checkout, asks keyed by `relay._project_key(str(worker))` and `relay._project_key(str(main))` are kept, and asks keyed by the key of `OtherProject` and of the foreign worker are dropped.
Acceptance criteria:
T3.AC1: The new test passes against the Task 1 code and fails against the old code (the old code kept the `OtherProject` ask), so it states from the main checkout that a worker ask under `<tmp>/worktrees/<Project>/<worker>` is kept and another project's ask is dropped.
T3.AC2: To show the new test fails against the old code, run it before applying Task 1, or against a scratch copy of `git show HEAD:src/superclaude/cli/asks/relay.py`, and record which assertion fails. (The old-code run is saved at /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/artifacts/t3-old-code.log: it swapped in the HEAD copy of relay.py, ran only this test, then restored the working copy.)
T3.AC3: The helper creates real directories and `.git` entries only under `tmp_path`.
T3.AC4: `uv run pytest tests/asks/test_asks.py -q` passes. (log: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/artifacts/t3-test.log line 13: 150 passed)
Global constraints: (from the plan's `## Constraints`) 1. Change only `src/superclaude/cli/asks/relay.py` and `tests/asks/test_asks.py`; `src/superclaude/cli/sweep/scope.py` stays unchanged and `relay.py` gets no new import. 2. `_in_project`, the expiry handling and the no-usable-root rule stay as they are. 3. `own_project_keys` stays the one shared set; no second helper, no key filter in `_scan`, `send` or `pending_relays`, and no migration of rows already stored under a foreign key. 4. Never compare project keys by string prefix: the key encoding is lossy (`/` and `-` both become `-`), so `IronClaude-tools` must not match `IronClaude`. 5. Tests build their folder layouts under `tmp_path` and never touch the real worktree or home folders of the machine.
Start sha: 5abc6cb101d2634783d97725b91b9e55d0d03dda
Diff against the start snapshot: git diff 5abc6cb101d2634783d97725b91b9e55d0d03dda -- src tests (the only changed file is tests/asks/test_asks.py; the added code is the function `_build_project_layout` (line 133) and `test_main_checkout_root_keeps_workers_and_drops_other_projects` (line 153); read /home/coder/workspaces/worktrees/IronClaude/issue-1238/tests/asks/test_asks.py lines 100-185. The change is purely additive: those two functions are inserted between `test_a_main_checkout_root_keeps_the_asks_of_its_worktrees` and `test_a_foreign_ask_is_never_recorded_or_sent`; no existing line changed.)
Codegraph context: index_state: fresh; checked_at: 2026-12-20T23:15:52Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1238; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1238. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the added helper and test are new and have no dependents yet (Tasks 4 to 6 will call the helper); the code under test is `relay.own_project_asks` (relay.py:210) and `relay.own_project_keys` (relay.py:174), unchanged by this task.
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
