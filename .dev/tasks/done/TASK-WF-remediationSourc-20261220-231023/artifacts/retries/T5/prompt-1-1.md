92e078acde5f98720cd723a0d25e01b1d839d792
Review one task for spec compliance.

Task brief: T5 = "Task 5: Add the edge-layout tests for the key set". Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/TASK-WF-remediationSourc-20261220-231023.md, section `## Task 5` (starts at line 98; read only that section). Task text: In `tests/asks/test_asks.py`, using the Task 3 helper, add tests for these layouts, one test each: the look-alike folders `IronClaude-tools` beside the main checkout and `worktrees/IronClaude-tools/issue-5` are dropped from both roots; a main checkout with a `.git` directory but no `worktrees/<name>` folder raises nothing and yields the keys of the root and the scope folders; a root with no `.git` and a root whose `.git` file has a malformed first line each yield only their own key; a symlink to the worker worktree, created at `tmp_path/link-to-issue-7` outside the worktree folder, used as the root yields the real path's keys plus the link's own key; a linked worktree that lives outside the worktree folder keeps its own root key, the main checkout key and the keys of the real children of the worktree folder, and none of the folders beside it. Variant layouts (no `worktrees/<name>` folder, no `.git`, malformed `.git`, symlink, external worktree) are built inline from `tmp_path`, not by the Task 3 helper. (Orchestrator note: the no-`.git` and malformed-`.git` layouts are one parametrized test with two cases, which is how the plan's "five tests" reads: look-alike, no worktree folder, no usable `.git`, symlink, external worktree.)
Acceptance criteria:
T5.AC1: Each of the five tests passes against the Task 1 code; the test for the missing worktree folder shows no exception.
T5.AC2: None of the tests creates a path outside `tmp_path`; the symlink test removes nothing it did not create.
T5.AC3: The symlink test asserts that the symlinked root's keys minus `_project_key(str(link))` equal the real worker root's keys, and that `_project_key(str(link))` is in the symlinked root's keys.
T5.AC4: `uv run pytest tests/asks/test_asks.py -q` passes. (log: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/artifacts/t5-test.log line 13 region shows the run; the summary line reads 158 passed)
Global constraints: (from the plan's `## Constraints`) 1. Change only `src/superclaude/cli/asks/relay.py` and `tests/asks/test_asks.py`; `src/superclaude/cli/sweep/scope.py` stays unchanged and `relay.py` gets no new import. 2. `_in_project`, the expiry handling and the no-usable-root rule stay as they are. 3. `own_project_keys` stays the one shared set; no second helper, no key filter in `_scan`, `send` or `pending_relays`, and no migration of rows already stored under a foreign key. 4. Never compare project keys by string prefix: the key encoding is lossy (`/` and `-` both become `-`), so `IronClaude-tools` must not match `IronClaude`. 5. Tests build their folder layouts under `tmp_path` and never touch the real worktree or home folders of the machine.
Start sha: 92e078acde5f98720cd723a0d25e01b1d839d792
Diff against the start snapshot: git diff 92e078acde5f98720cd723a0d25e01b1d839d792 -- src tests (the only changed file is tests/asks/test_asks.py; the change is purely additive: the small function `_keys_from` (line 205) and the five test functions at lines 211, 225, 237 (parametrized, two cases), 247 and 258, inserted after `test_a_worker_root_keeps_the_main_checkouts_ask_and_drops_other_projects` and before `test_a_foreign_ask_is_never_recorded_or_sent`; read /home/coder/workspaces/worktrees/IronClaude/issue-1238/tests/asks/test_asks.py lines 130-290. No existing line changed. The pytest run shows 158 passed.)
Codegraph context: index_state: fresh; checked_at: 2026-12-20T23:15:52Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1238; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1238. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the added tests have no dependents; the code under test is `relay.own_project_keys` (relay.py:174) and `project_scope` (src/superclaude/cli/sweep/scope.py:73), both unchanged by this task; the helper `_build_project_layout` (test_asks.py:133) is Task 3's.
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
