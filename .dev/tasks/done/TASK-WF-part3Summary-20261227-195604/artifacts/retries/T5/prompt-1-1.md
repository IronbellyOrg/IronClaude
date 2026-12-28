765eaf2299bb39915a1e24a0bf6d7ed715b1d7fb
Review one task for spec compliance.

Task brief: ## Task 5: Decode every runner safely and correct the launch report

Pass `encoding="utf-8", errors="replace"` in the text runners of `find_related_comment.py`, `issue_criteria.py`, `jev_trial.py`, `orca_worktree.py` and `origin_repo.py` (C-0812). In `orca_worktree.py`: build the `L2 pre-push: owned` line from `L2_VERSION_LINE` and the same branch list the self-test uses, and correct the `version-1` docstring (C-0814); `cmd_enforce` runs `issue_branch` for `--level full-submit` and refuses with `W-LAUNCH-FAILED` when it raises, and the module text lists `enforce` and the `prompt` options `--stage`, `--round` and `--prior-pr` (C-0816). The coordinator step H6 in `src/superclaude/core/WORKER-CONTRACT.md` calls `enforce` with the handoff level on the issue worktree and keeps working.

Acceptance criteria:
- A command writing a byte that is not UTF-8 gives a result object, not a traceback.
- The launch report names version 6 and main, master, integration and staging.
- `enforce --level full-submit` on a worktree whose branch is not the issue's fails; on the issue branch it answers as before. These tests fail without the fix.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2163
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_l2_install.py tests/skills/test_issue_handoff_agreement.py -q` passes.


AC ids in order:
T5.AC1: A command writing a byte that is not UTF-8 gives a result object, not a traceback.
T5.AC2: The launch report names version 6 and main, master, integration and staging.
T5.AC3: `enforce --level full-submit` on a worktree whose branch is not the issue's fails; on the issue branch it answers as before. These tests fail without the fix.
T5.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2163
T5.AC5: `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_l2_install.py tests/skills/test_issue_handoff_agreement.py -q` passes.

Coordinator instruction given during the build; it overrides the task text where they differ: "[coordinator] While you build part 3, from my review (not blocking): match the whole origin address as origin_repo.py:66-69 does and test a lookalike name such as IronClaude-x; check repo is text before lower-casing it in issue_prepare.py:528 so a malformed config does not crash; report the estimate helper copy finding as partly fixed."
Global constraints: 

- One pull request for this part; no follow-up issues. Part 4 is not touched.
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Do not run the formatter on `eval_allowed_files.py`; `pyproject.toml` freezes its formatting.
- Do not edit `refs/estimate.md`: the shipped estimate table holds a hash of its text.
- Change no stop code, output key or command line of a script unless its task says so.
- Scripts named below are under `src/superclaude/skills/sc-issue-protocol/scripts/`.


Start sha: 765eaf2299bb39915a1e24a0bf6d7ed715b1d7fb
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py b/src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py
index adce1ee7f9..62cecd8630 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/find_related_comment.py
@@ -38,7 +38,13 @@ def run_gh(args: list[str]) -> tuple[int, str]:
     """The only process start: the GitHub CLI with a list of arguments, no shell."""
     try:
         done = subprocess.run(
-            ["gh", *args], capture_output=True, text=True, timeout=TIMEOUT, check=False
+            ["gh", *args],
+            capture_output=True,
+            text=True,
+            encoding="utf-8",
+            errors="replace",
+            timeout=TIMEOUT,
+            check=False,
         )
     except FileNotFoundError:
         return 127, ""
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
index 7a241cd2c8..574ea61254 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
@@ -505,6 +505,8 @@ def _fetch_body(repo: str, number: int) -> str:
             ],
             capture_output=True,
             text=True,
+            encoding="utf-8",
+            errors="replace",
             check=False,
         )
     except OSError as exc:
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
index c5092d1c40..46026408a5 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py
@@ -286,6 +286,8 @@ def store_dir() -> Path | None:
         ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
         capture_output=True,
         text=True,
+        encoding="utf-8",
+        errors="replace",
     )
     common = Path(result.stdout.strip())
     if result.returncode != 0 or common.name != ".git":
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 4c4fd95fba..4ccc130802 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -3,7 +3,7 @@
 
 Standard library only. Called by the claim flow as
 ``orca_worktree.py <subcommand> ...`` (subcommands ``preflight``, ``worktree``,
-``prompt``, ``launch``, ``pending``); the skill reads the one JSON object printed
+``prompt``, ``launch``, ``pending``, ``enforce``); the skill reads the one JSON object printed
 on stdout. ``pending --level worktree|full|full-submit`` writes one launch record
 (``publish_pending``) and prints ``{"ok": true, "nonce": "<32 hex>", "level": ...}``
 so a coordinator can bind the worker it starts to the launch-level guard. For
@@ -47,12 +47,18 @@ changes ``status``, and a reused worktree gets no ``terminal`` call. The step al
 writes the worker-only ``.claude/settings.local.json`` (prompt suggestions off)
 into the worktree; a refusal is the non-fatal warning ``W-WORKER-SETTINGS-FAILED``.
 
-``prompt --template <file> --level worktree|full [--submit] --number <N>
---repo <owner/repo> [--source <D>] --out <file>`` renders ``launch-prompt.md`` from the four blocks of
+``prompt --template <file> --level worktree|full [--submit] [--stage <S>]
+[--round <K>] [--prior-pr <P>]... --number <N> --repo <owner/repo> [--source <D>]
+--out <file>`` renders ``launch-prompt.md`` from the four blocks of
 ``templates/launch-prompt.md`` (``common``, the level block, ``submit`` with
 ``--submit``) and prints ``{"status": "written", "path": "<out>"}``. ``--submit``
 with ``--level worktree`` is a bad argument (exit 2).
 
+``enforce --number <N> --source <D> --level worktree|full|full-submit`` runs the
+pre-start checks of ``launch`` and installs the enforcement layers; it starts no
+agent and writes no launch record. For ``full-submit`` the worktree must be on a
+branch of issue ``<N>``. It prints ``{status, warning, detail, layers}``.
+
 ``launch --number <N> --source <D> --level worktree|full [--submit]`` starts one
 Claude Code agent in the worktree recorded in ``<D>/worktree.json``. It first
 runs the IR-4 preflight (jq, uv, Linux, the installed guard and its settings
@@ -157,6 +163,8 @@ def run(
             argv,
             capture_output=True,
             text=True,
+            encoding="utf-8",
+            errors="replace",
             timeout=_timeout(timeout),
             check=False,
             cwd=cwd,
@@ -1033,6 +1041,7 @@ GUARD_COMMAND = "~/.claude/hooks/launch-level-guard.sh"
 IDENTITY_COMMAND = "~/.claude/hooks/launch-job-identity.sh"
 GUARD_VERSION_LINE = "# launch-level-guard-version: 9"
 L2_VERSION_LINE = "# launch-level-pre-push-version: 6"
+L2_BRANCHES = "main master integration staging".split()  # identity-floor
 GOVERNED_TOOLS = (
     "Bash",
     "Skill",
@@ -1244,7 +1253,7 @@ def l2_status(wt: str) -> tuple[str, str]:
     """IR-6, source §3.4: the L2 pre-push state of ``wt`` as (state, reason).
 
     ``owned`` (empty reason) only when the entry at the common hooks directory
-    is the packaged version-1 hook and its data file matches; else ``absent``,
+    is the packaged hook and its data file matches; else ``absent``,
     ``conflict`` or ``unsupported`` with the reason. Read only: it never
     writes, never creates the hooks directory and never runs the hook or the
     selector (FR-042). ``install_l2`` reports its own precondition and
@@ -1518,7 +1527,7 @@ def _l2_selftest(wt: str, staged: Path, data_copy: Path, env: Mapping[str, str])
     if not hook(push("refs/heads/main")).ok:
         return "main-push"
     data_copy.unlink()
-    for name in "main master integration staging".split():  # identity-floor
+    for name in L2_BRANCHES:
         ref = f"refs/heads/{name}"
         res = hook(push(ref))
         if res.rc != 1 or "L2-UNKNOWN" not in res.err:
@@ -1794,8 +1803,9 @@ def session_report(
             f"L2 pre-push: installed, may refuse this session's pushes ({reason})",
         ]
     l2_line = (
-        "L2 pre-push: owned (the launch-level pre-push hook, version 1, refuses "
-        "this session's pushes to main and master)"
+        "L2 pre-push: owned (the launch-level pre-push hook, version "
+        f"{L2_VERSION_LINE.rsplit(' ', 1)[1]}, refuses this session's pushes to "
+        f"{', '.join(L2_BRANCHES[:-1])} and {L2_BRANCHES[-1]})"
         if state == "owned"
         else f"L2 pre-push: {state} ({reason}; the limits are enforced by the "
         "L1 guard only)"
@@ -2178,6 +2188,11 @@ def cmd_enforce(args: argparse.Namespace) -> int:
         # The same stale-prompt and route floor refusals as launch (the handoff worker
         # reads these worktree copies), then the enforcement layers.
         refusal = start_refusal(Path(args.source), Path(wt), args.number)
+        if not refusal and args.level == "full-submit":
+            try:
+                issue_branch(wt, args.number)
+            except BranchError as exc:
+                refusal = f"cannot bind the push permission to a branch: {exc}"
         if refusal:
             refused, l2, l2_notes = (
                 launch_result("failed", [("W-LAUNCH-FAILED", refusal)]),
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py b/src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py
index 092fa11a3e..8cbabbeab1 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py
@@ -160,6 +160,8 @@ def read_origin() -> str:
             ["git", "remote", "get-url", "origin"],
             capture_output=True,
             text=True,
+            encoding="utf-8",
+            errors="replace",
             check=False,
         )
     except OSError as exc:
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index e42d8995fe..4c3c8b00de 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -3740,3 +3740,58 @@ def test_route_floor_the_verb_handoff_create_and_launch_agree_on_a_held_chain(
     assert created.exit_code == 0, created.output
     data = run_launch(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
     assert data["status"] == "launched"
+
+
+def test_enforce_full_submit_refuses_a_branch_that_is_not_the_issues(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    subprocess.run(
+        ["git", "-C", str(wt), "checkout", "-q", "-b", "someone/other"], check=True
+    )
+    data = run_enforce(fake_orca, git_repo, issue_dir, "full-submit")
+    assert (data["status"], data["warning"]) == ("failed", "W-LAUNCH-FAILED")
+    assert "is not a branch of issue" in data["detail"]
+    assert run_enforce(fake_orca, git_repo, issue_dir, "full")["status"] == "ok"
+
+
+def test_the_owned_l2_line_names_the_version_and_every_refused_branch() -> None:
+    code = (
+        "import sys; sys.path.insert(0, sys.argv[1]); import orca_worktree as o; "
+        "print(o.session_report('.', ('owned', ''))[1][1])"
+    )
+    scripts = REPO_ROOT / "src/superclaude/skills/sc-issue-protocol/scripts"
+    done = subprocess.run(
+        [sys.executable, "-B", "-c", code, str(scripts)],
+        capture_output=True,
+        text=True,
+        check=True,
+    )
+    line = done.stdout.strip()
+    assert line.startswith("L2 pre-push: owned ")
+    assert "version 6," in line
+    assert line.endswith("to main, master, integration and staging)")
+
+
+def test_a_byte_that_is_not_utf8_gives_a_result_not_a_traceback() -> None:
+    scripts = REPO_ROOT / "src/superclaude/skills/sc-issue-protocol/scripts"
+    for name in (
+        "find_related_comment",
+        "issue_criteria",
+        "jev_trial",
+        "orca_worktree",
+        "origin_repo",
+    ):
+        source = (scripts / f"{name}.py").read_text(encoding="utf-8")
+        assert source.count("text=True") == source.count('errors="replace",') >= 1, name
+    code = (
+        "import sys; sys.path.insert(0, sys.argv[1]); import orca_worktree as o; "
+        "r = o.run(['printf', r'\\377']); print(r.ok, r.out == chr(0xFFFD))"
+    )
+    done = subprocess.run(
+        [sys.executable, "-B", "-c", code, str(scripts)],
+        capture_output=True,
+        text=True,
+        check=True,
+    )
+    assert done.stdout.split() == ["True", "True"]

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
