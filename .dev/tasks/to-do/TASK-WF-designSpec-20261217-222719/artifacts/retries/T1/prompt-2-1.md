996f3eda51af3519205e4d9e9c15148edc655740
Review one task for spec compliance.

Task brief: ## Task 1: Scaffold the decide command group and register it

Create the files that later tasks fill, and register the group, so no later task edits a shared registration file. Add the single name `decide_cmd` to the module tuple in `src/superclaude/cli/review/__init__.py` (lines 19 to 38; the loader imports `<name>_cmd` modules that expose `command` and skips a missing one). Create `src/superclaude/cli/review/decide_cmd.py` (a thin module whose `command` is the click group defined in `decide/commands.py`), `src/superclaude/cli/review/decide/__init__.py`, `decide/commands.py` (group `decide` with subcommands `intake` and `finalize` and the subgroup `eval`), `decide/eval/__init__.py`, `decide/eval/cli.py` (fifteen eval subcommands: `harvest`, `select`, `build-case`, `build-probes`, `leak-check`, `freeze`, `verify`, `leak-guard`, `calibrate`, `run`, `case-audit`, `judge`, `audit`, `score`, `report`), `decide/eval/_proc.py` (the one helper that runs read-only `gh`, `git`, `superclaude review panel resolve` and `claude --version` commands (M15); implemented in this task with a fixed allow-list of leading words and a test), and one near-empty module file for each of: `decide/contract.py`, `decide/eval/{cases,probes,harvest,leak,stats,score,judge,calls,freeze,runner,evidence,proxy,case_audit,report}.py`. Every subcommand body imports exactly one named function from its module (for `calibrate`, `judge` and `score` that module is `runner.py`, which Task 13 owns; F3); until the owning task writes it, that function prints "not built yet" and exits 2 (scaffolding, labelled in its docstring). Layer rule (requirements NFR-A-001): modules of the CORE layer (`cases`, `probes`, `harvest`, `leak`, `stats`, `score`, `judge`, `calls`, `freeze`, `report`) must not import `runner`, `evidence`, `proxy`, `case_audit` or `src/superclaude/cli/pipeline/process.py`, and must not import `subprocess` or `os.system`; they reach `gh`, `git` and `panel resolve` only through `_proc.py`.

Acceptance criteria:
- `uv run superclaude review decide --help` lists `intake`, `finalize` and `eval`, and `uv run superclaude review decide eval --help` lists all fifteen eval subcommands above.
- `tests/review/test_review_cli.py` (`test_review_help_lists_the_subcommands`, which checks that `review --help` names panel, merge, ledger and telemetry) and `src/superclaude/cli/main.py` lines 606 to 608 (which register `review_group`) keep working: `uv run pytest tests/review -q` passes.
- A new test `tests/review/decide/test_layers.py` walks the imports of every CORE module and fails if one imports a LIVE module, `superclaude.cli.pipeline.process` or `subprocess`; a second test shows `_proc.py` refuses a command whose first word is not on its allow-list.
- `uv run ruff check src/superclaude/cli/review tests/review/decide` is clean.

AC ids (in the order of the Acceptance criteria list): T1.AC1, T1.AC2, T1.AC3, T1.AC4
Global constraints: - Scope is Track A only (the v0 baseline and the owner30 eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). The source ends with a Revision 1 section (rules RV-1 to RV-11 and a list of defects not to repeat) written after the review of the first plan; where it differs from the design, the Revision wins for this plan. Task bodies repeat the rules a reviewer needs; the requirements hold the full text.
- Deferred to plan 2 (Tracks B and C), not built here: the card and pack pipeline (cards that pass a script gate and a blind-reader and grader gate, JSON cards with both renders and the delivery states, the seven authority labels with legends and owner-origin evidence, and the evidence, classification, debate, verification, sensitivity and recording stages), the depth option and review-panel pipeline, the decider agent, and the invocation path and decision sessions. A `Covers:` line in this plan names only what its task builds.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` under that root, never inside a study root's `cases/` folder.
- The contract sections 2 to 5 are not changed beyond the amendments already recorded in sections 5 and 6 of the contract. Eval subcommands use exit codes 0, 1 and 2 only; `/sc:decide`, `intake` and `finalize` use 0, 20, 21, 22, 1 and 2.
- Python work uses `uv run` (for example `uv run pytest tests/review/decide -v`). Primitives are edited under `src/superclaude/` and then `make sync-dev` is run; installed primitives never name a `src/superclaude/` path.
- The live (paid) model runs named in this plan (LR-0 to LR-4) are part of the plan, and LR-5 (the design's Phase 3 run) is named here but run under plan 2 (M13); the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch; if the branch must take `origin/integration` it merges it in and re-checks the freeze order proof.
- Answered by the owner: the repository is treated as public (A-1, stated in the Constraints bullet on committed files) and `glm-5.4` stands for a Tier 2 worker in v0 (A-2).
- Owner questions with defaults in force, none of which blocks a task: whether `freeze` compares the project `.claude/` copy of `refs/v0-prompt.md` instead of the `~/.claude/` copy (default yes, RV-9; the owner may override); and, only if fewer than 30 eligible past decisions exist, whether to run with n equal to that count.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: fewer than 30 eligible cases (Tasks 15 and 18), fewer than 14 eligible decisions available beyond the drawn 30 (Task 15, L6), a smoke failure of the baseline, judge, reader or main-comparison model (Task 17).
- Tasks 2 to 8 and Task 10 write disjoint files and may run in parallel after Task 1 (Task 3 also needs Task 2, and Tasks 12 and 13 need Task 2); Task 9 follows Tasks 7 and 8; Tasks 11 to 14 depend on the scorer, case and contract tasks they import and write disjoint files.
Start sha: 996f3eda51af3519205e4d9e9c15148edc655740
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/__init__.py b/src/superclaude/cli/review/__init__.py
index 75ac37831..22a091fc6 100644
--- a/src/superclaude/cli/review/__init__.py
+++ b/src/superclaude/cli/review/__init__.py
@@ -28,6 +28,7 @@ for _name in (
     "manifest_cmd",
     "safety_cmd",
     "fixcheck_cmd",
+    "decide_cmd",
 ):
     try:
         _module = importlib.import_module(f"{__name__}.{_name}")

New files (untracked; their full contents are on disk at these repo-relative paths under /home/coder/workspaces/worktrees/IronClaude/issue-917, read them with the Read tool; they did not exist at the start snapshot):
- src/superclaude/cli/review/decide/__init__.py
- src/superclaude/cli/review/decide/commands.py
- src/superclaude/cli/review/decide/contract.py
- src/superclaude/cli/review/decide/eval/__init__.py
- src/superclaude/cli/review/decide/eval/_proc.py
- src/superclaude/cli/review/decide/eval/calls.py
- src/superclaude/cli/review/decide/eval/case_audit.py
- src/superclaude/cli/review/decide/eval/cases.py
- src/superclaude/cli/review/decide/eval/cli.py
- src/superclaude/cli/review/decide/eval/evidence.py
- src/superclaude/cli/review/decide/eval/freeze.py
- src/superclaude/cli/review/decide/eval/harvest.py
- src/superclaude/cli/review/decide/eval/judge.py
- src/superclaude/cli/review/decide/eval/leak.py
- src/superclaude/cli/review/decide/eval/probes.py
- src/superclaude/cli/review/decide/eval/proxy.py
- src/superclaude/cli/review/decide/eval/report.py
- src/superclaude/cli/review/decide/eval/runner.py
- src/superclaude/cli/review/decide/eval/score.py
- src/superclaude/cli/review/decide/eval/stats.py
- src/superclaude/cli/review/decide_cmd.py
- tests/review/decide/test_layers.py

Codegraph context: index_state: fresh; checked_at: see below; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/review/decide/eval/_proc.py b/src/superclaude/cli/review/decide/eval/_proc.py
index a7d373915..9e2137bcd 100644
--- a/src/superclaude/cli/review/decide/eval/_proc.py
+++ b/src/superclaude/cli/review/decide/eval/_proc.py
@@ -2,8 +2,18 @@
 
 CORE modules must not import `subprocess`; they reach `gh`, `git`,
 `superclaude review panel resolve` and `claude --version` only through
-`run_readonly`. The command is a list (never a shell string) and its leading
-words must match the allow-list below, otherwise `ProcRefused` is raised.
+`run_readonly`. The command is a list (never a shell string), otherwise
+`ProcRefused` is raised. What is checked:
+
+- `git`: the first word must be in `GIT_READ`; `git remote` must also be bare,
+  `-v`, `get-url <name>` or `show <name>`.
+- `gh`: the (group, verb) pair must be in `GH_READ`; `gh api` takes any path.
+- `superclaude review panel resolve ...` and `claude --version` only.
+- For `git` and `gh`, any argument that is a write word or write flag
+  (`WRITE_WORDS`, or a short flag from `WRITE_SHORT_FLAGS` with or without an
+  attached value) is refused anywhere in the command.
+
+This is a guard against mistakes in our own calls, not a sandbox.
 """
 
 from __future__ import annotations
@@ -25,8 +35,18 @@ GIT_READ = frozenset(
         "merge-base",
     }
 )
-GH_GROUPS = frozenset({"issue", "pr", "repo", "api", "search"})
-# Any of these words or flags anywhere in a gh or git command makes it a write.
+# gh: only these (group, verb) pairs run; `api` takes any path (its write flags are refused below).
+GH_READ = {
+    "issue": frozenset({"view", "list", "status"}),
+    "pr": frozenset({"view", "list", "status", "diff", "checks"}),
+    "repo": frozenset({"view", "list"}),
+    "search": frozenset({"issues", "prs", "repos", "commits", "code"}),
+    "api": None,
+}
+# `git remote` is read-only only as: bare, `-v`, `get-url <name>`, `show <name>`.
+GIT_REMOTE_READ = ([], ["-v"])
+GIT_REMOTE_READ_VERBS = frozenset({"get-url", "show"})
+# Any argument that equals one of these (before an `=`) makes a gh or git command a write.
 WRITE_WORDS = frozenset(
     {
         "create",
@@ -45,16 +65,15 @@ WRITE_WORDS = frozenset(
         "rm",
         "set-url",
         "prune",
-        "-X",
         "--method",
         "--input",
-        "-f",
-        "-F",
         "--field",
         "--raw-field",
         "--output",
     }
 )
+# Short write flags, matched as a prefix so `-XPOST`, `-fkey=v` and `-Fkey=v` are caught too.
+WRITE_SHORT_FLAGS = ("-X", "-f", "-F")
 DEFAULT_TIMEOUT_S = 60
 
 
@@ -69,8 +88,17 @@ def check_allowed(argv: list[str]) -> None:
     head, rest = argv[0], argv[1:]
     if head == "git":
         ok = bool(rest) and rest[0] in GIT_READ
+        if ok and rest[0] == "remote":
+            tail = rest[1:]
+            ok = (
+                tail in GIT_REMOTE_READ
+                or (len(tail) == 2 and tail[0] in GIT_REMOTE_READ_VERBS)
+            )
     elif head == "gh":
-        ok = bool(rest) and rest[0] in GH_GROUPS
+        ok = bool(rest) and rest[0] in GH_READ
+        verbs = GH_READ.get(rest[0]) if ok else None
+        if ok and verbs is not None:
+            ok = len(rest) > 1 and rest[1] in verbs
     elif head == "superclaude":
         ok = rest[:3] == ["review", "panel", "resolve"]
     elif head == "claude":
@@ -82,9 +110,13 @@ def check_allowed(argv: list[str]) -> None:
             f"command not on the read-only allow-list: {' '.join(argv[:3])}"
         )
     if head in ("git", "gh"):
-        bad = {a.split("=", 1)[0] for a in rest} & WRITE_WORDS
+        bad = sorted(
+            a
+            for a in rest
+            if a.split("=", 1)[0] in WRITE_WORDS or a.startswith(WRITE_SHORT_FLAGS)
+        )
         if bad:
-            raise ProcRefused(f"write word in command: {sorted(bad)[0]}")
+            raise ProcRefused(f"write word or flag in command: {bad[0]}")
 
 
 def run_readonly(
diff --git a/tests/review/decide/test_layers.py b/tests/review/decide/test_layers.py
index 1eaf52758..d2e0a979f 100644
--- a/tests/review/decide/test_layers.py
+++ b/tests/review/decide/test_layers.py
@@ -51,14 +51,21 @@ EVAL_SUBCOMMANDS = (
 )
 
 
-def imported_names(source: str) -> set[str]:
-    """Every dotted module an import statement names, plus `from m import x` as `m.x`."""
+def imported_names(source: str, package: str = PKG) -> set[str]:
+    """Every dotted module an import statement names, plus `from m import x` as `m.x`.
+
+    A relative import is resolved against `package`, the package the source lives in.
+    """
     found: set[str] = set()
     for node in ast.walk(ast.parse(source)):
         if isinstance(node, ast.Import):
             found.update(a.name for a in node.names)
         elif isinstance(node, ast.ImportFrom):
             base = node.module or ""
+            if node.level:
+                parts = package.split(".")
+                parent = ".".join(parts[: len(parts) - node.level + 1])
+                base = f"{parent}.{base}" if base else parent
             found.add(base)
             found.update(f"{base}.{a.name}" for a in node.names)
     return found
@@ -79,6 +86,9 @@ def test_import_walker_catches_each_forbidden_form():
     assert f"{PKG}.runner" in imported_names(f"from {PKG} import runner")
     assert f"{PKG}.runner" in imported_names(f"import {PKG}.runner")
     assert "subprocess" in imported_names("import subprocess")
+    assert f"{PKG}.runner" in imported_names("from .runner import run_main")
+    assert f"{PKG}.runner" in imported_names("from . import runner")
+    assert f"{PKG}.runner" in imported_names("from ..eval.runner import x")
     assert uses_os_system("import os\nos.system('x')")
     assert uses_os_system("from os import system")
     assert not uses_os_system("import os\nos.getcwd()")
@@ -113,6 +123,18 @@ def test_live_module_exists(name):
         ["gh", "issue", "comment", "1"],
         ["superclaude", "review", "panel", "run"],
         ["claude", "--help"],
+        ["gh", "repo", "fork", "o/r"],
+        ["gh", "repo", "sync"],
+        ["gh", "pr", "update-branch", "1"],
+        ["gh", "pr", "checkout", "1"],
+        ["gh", "issue", "pin", "1"],
+        ["git", "remote", "update"],
+        ["git", "remote", "remove", "origin"],
+        ["git", "remote", "rename", "a", "b"],
+        ["git", "remote", "set-head", "origin", "x"],
+        ["gh", "api", "repos/o/r", "-XPOST"],
+        ["gh", "api", "repos/o/r", "-fkey=value"],
+        ["gh", "api", "repos/o/r", "-Fkey=value"],
     ],
 )
 def test_proc_refuses_commands_off_the_allow_list(argv):
@@ -128,6 +150,13 @@ def test_proc_refuses_commands_off_the_allow_list(argv):
         ["gh", "pr", "list"],
         ["superclaude", "review", "panel", "resolve", "--help"],
         ["claude", "--version"],
+        ["gh", "repo", "view", "o/r"],
+        ["gh", "pr", "view", "1"],
+        ["gh", "pr", "diff", "1"],
+        ["gh", "api", "repos/o/r/issues"],
+        ["git", "remote", "get-url", "origin"],
+        ["git", "remote", "-v"],
+        ["git", "log", "--format=%H", "-1"],
     ],
 )
 def test_proc_accepts_allowed_read_commands(argv):
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC3 at=tests/review/decide/test_layers.py:54-64 anchor="fails if one imports a LIVE module" chk=y,n,n,n family=layer-walker-relative-imports fix=resolve ImportFrom.level>0 against PKG in imported_names and add a relative-import case to the walker self-test first=A1 origin=new: imported_names ignores ImportFrom.level, so `from .runner import x` and `from . import runner` in a CORE module pass the layer test
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/eval/_proc.py:84-87 anchor=_proc.py:29,84-87 chk=n,y,n,n family=proc-readonly-guard-gaps fix=allow-list the verb after the group for gh and git remote, match short write flags by prefix, add tests first=A1 origin=new: comment at line 29 says any write word or flag makes the command a write, but the whole-argument match misses `-XPOST`, `-fkey=v`, and verbs outside the denylist (`gh repo fork`, `git remote update`) pass the group-only allow-list
Saved-probe re-check hit locations (may be empty): probe layer-walker-relative-imports hits:
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:54:def imported_names(source: str, package: str = PKG) -> set[str]:
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:63:        elif isinstance(node, ast.ImportFrom):
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:64:            base = node.module or ""
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:65:            if node.level:
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:67:                parent = ".".join(parts[: len(parts) - node.level + 1])
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:79:        if isinstance(node, ast.ImportFrom) and node.module == "os":
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:86:    assert f"{PKG}.runner" in imported_names(f"from {PKG} import runner")
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:87:    assert f"{PKG}.runner" in imported_names(f"import {PKG}.runner")
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:88:    assert "subprocess" in imported_names("import subprocess")
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:89:    assert f"{PKG}.runner" in imported_names("from .runner import run_main")
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:90:    assert f"{PKG}.runner" in imported_names("from . import runner")
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:91:    assert f"{PKG}.runner" in imported_names("from ..eval.runner import x")
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:102:    bad = imported_names(source) & FORBIDDEN_MODULES
probe proc-readonly-guard-gaps hits:
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:131:        ["git", "remote", "update"],
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:132:        ["git", "remote", "remove", "origin"],
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:133:        ["git", "remote", "rename", "a", "b"],
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:134:        ["git", "remote", "set-head", "origin", "x"],
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:157:        ["git", "remote", "get-url", "origin"],
/home/coder/workspaces/worktrees/IronClaude/issue-917/tests/review/decide/test_layers.py:158:        ["git", "remote", "-v"],
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/_proc.py:8:- `git`: the first word must be in `GIT_READ`; `git remote` must also be bare,
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/_proc.py:12:- For `git` and `gh`, any argument that is a write word or write flag
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/_proc.py:13:  (`WRITE_WORDS`, or a short flag from `WRITE_SHORT_FLAGS` with or without an
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/_proc.py:23:GIT_READ = frozenset(
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/_proc.py:34:        "remote",
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/_proc.py:50:WRITE_WORDS = frozenset(
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/_proc.py:90:        ok = bool(rest) and rest[0] in GIT_READ
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/_proc.py:91:        if ok and rest[0] == "remote":
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/_proc.py:116:            if a.split("=", 1)[0] in WRITE_WORDS or a.startswith(WRITE_SHORT_FLAGS)
/home/coder/workspaces/worktrees/IronClaude/issue-917/src/superclaude/cli/review/decide/eval/_proc.py:119:            raise ProcRefused(f"write word or flag in command: {bad[0]}")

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
