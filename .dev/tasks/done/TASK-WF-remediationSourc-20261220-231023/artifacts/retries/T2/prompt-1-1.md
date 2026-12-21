2e0247be15646b50c708daa7a693f175c0e76bd1
Review one task for spec compliance.

Task brief: T2 = "Task 2: Rewrite test_only_the_destination_projects_asks_are_kept with a real .git layout". Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/TASK-WF-remediationSourc-20261220-231023.md, section `## Task 2` (lines 54-63; read only that section). Task text: In `tests/asks/test_asks.py`, rewrite `test_only_the_destination_projects_asks_are_kept`. Today its `root` (`base/IronClaude/issue-980`) has no `.git`, so after Task 1 the scope helper falls back to the root alone and the sibling worktree ask `B` (`issue-981`) would be dropped. Build the layout the sweep sees: a main checkout `tmp_path/IronClaude` with a `.git/worktrees/issue-980` directory, the worktree folder `tmp_path/worktrees/IronClaude` holding `issue-980` and `issue-981`, a `.git` pointer file in `issue-980` with the single line `gitdir: <main>/.git/worktrees/issue-980`, and the look-alike `tmp_path/worktrees/IronClaude-tools/issue-5`. Keep the six asks and the expectation that the kept list is the own-project ask, the sibling worktree ask and the keyless `orca:` ask, in that order; keep the `no_root` half (a payload with `scope` holding only runs keeps only the `orca:` ask). Keep the existing module-level constants (`ROOT`, `OWN_KEY`, `FOREIGN_KEY`) used by other tests.
Acceptance criteria:
T2.AC1: `uv run pytest tests/asks/test_asks.py::test_only_the_destination_projects_asks_are_kept -q` passes against the Task 1 code, with the sibling worktree ask `B` (`issue-981`) kept because it sits in the worktree folder of a root that has a real `.git` pointer. (log: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/artifacts/t2-test-one.log line 11: 1 passed)
T2.AC2: The test keeps the prefix look-alike (`IronClaude-tools`) dropped and the `transcript:` row with no key dropped.
T2.AC3: `uv run pytest tests/asks -q` passes; the rewritten test is the only existing test in `tests/asks` whose setup changed. (log: /home/coder/workspaces/worktrees/IronClaude/issue-1238/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-231023/artifacts/t2-test-asks.log line 39: 1003 passed)
Global constraints: (from the plan's `## Constraints`) 1. Change only `src/superclaude/cli/asks/relay.py` and `tests/asks/test_asks.py`; `src/superclaude/cli/sweep/scope.py` stays unchanged and `relay.py` gets no new import. 2. `_in_project`, the expiry handling and the no-usable-root rule stay as they are. 3. `own_project_keys` stays the one shared set; no second helper, no key filter in `_scan`, `send` or `pending_relays`, and no migration of rows already stored under a foreign key. 4. Never compare project keys by string prefix: the key encoding is lossy (`/` and `-` both become `-`), so `IronClaude-tools` must not match `IronClaude`. 5. Tests build their folder layouts under `tmp_path` and never touch the real worktree or home folders of the machine.
Start sha: 2e0247be15646b50c708daa7a693f175c0e76bd1
Diff against the start snapshot: git diff 2e0247be15646b50c708daa7a693f175c0e76bd1 -- src tests (the only changed file is tests/asks/test_asks.py; read it live at /home/coder/workspaces/worktrees/IronClaude/issue-1238/tests/asks/test_asks.py lines 60-125):
@@ -69,7 +69,14 @@ def payload_of(
 def test_only_the_destination_projects_asks_are_kept(tmp_path):
-    base = tmp_path / "worktrees"
+    # The layout the sweep sees: a main checkout whose `.git` knows the worktree `issue-980`, the
+    # worktree folder `<tmp>/worktrees/IronClaude` holding both workers, and a `.git` pointer file
+    # in `issue-980` (the root). `project_scope` reads the pointer, so the sibling `issue-981`
+    # is found through the worktree folder.
+    top = tmp_path.resolve()
+    main = top / "IronClaude"
+    (main / ".git" / "worktrees" / "issue-980").mkdir(parents=True)
+    base = top / "worktrees"
     root = base / "IronClaude" / "issue-980"
     sibling = base / "IronClaude" / "issue-981"
     lookalike = (
@@ -77,6 +84,7 @@ def test_only_the_destination_projects_asks_are_kept(tmp_path):
     )  # same prefix once `/` becomes `-`
     for folder in (root, sibling, lookalike):
         folder.mkdir(parents=True)
+    (root / ".git").write_text(f"gitdir: {main}/.git/worktrees/issue-980\n")
     key = relay._project_key
(The rest of the test is unchanged. Task 1's code in src/superclaude/cli/asks/relay.py:174-207 and src/superclaude/cli/sweep/scope.py are the code the test runs against; both are unchanged by this task.)
Codegraph context: index_state: fresh; checked_at: 2026-12-20T23:15:52Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1238; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1238. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the changed test function has no dependents (a test is not called); the code it exercises is `relay.own_project_asks` (relay.py:210) which reads `own_project_keys` (relay.py:174).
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
