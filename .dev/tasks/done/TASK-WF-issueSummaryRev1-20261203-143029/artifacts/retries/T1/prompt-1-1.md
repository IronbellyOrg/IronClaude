4b96ee4d0ae56d257b85efed1c4e499dda479f1e
Review one task for spec compliance.

Task brief: 
## Task 1: Write the checked branch into a full-submit launch record

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` add a helper `issue_branch(wt, number)` that runs `git -C <wt> symbolic-ref --short HEAD` and returns the branch, or raises when HEAD is detached, the lookup fails, the name does not match `[A-Za-z0-9_][A-Za-z0-9._/-]*`, or its last path component is not `issue-<number>` or `issue-<number>-...`. Change `publish_pending` (lines 1664-1688) to take an optional branch: for the word `full-submit` it requires a branch and writes `full-submit`, a newline, the branch and a newline (mode 0600); for `worktree` and `full` it writes the bare word as today and refuses a branch. In `cmd_launch` (line 1995) call `issue_branch(wt, number)` only when `args.submit` is set, before `publish_pending`; a refusal there is a failed launch with no record written and an unchanged result for the other levels. Extend the `pending` parser (lines 2125-2132) with `--number`, `--worktree` and `--branch`: for `--level full-submit` all three are required and `cmd_pending` (line 1691) writes the record with the branch that `issue_branch` reads from `--worktree`, refusing when it differs from `--branch` (the handoff record's value) or does not belong to `--number`; for the other levels the three flags are refused. `cmd_pending` prints the branch it wrote.

Acceptance criteria:
- `publish_pending("worktree")` and `publish_pending("full")` still write exactly the word; `publish_pending("full-submit", "x/issue-1")` writes `full-submit\nx/issue-1\n`; a full-submit call without a branch, and a branch with a space, a colon or a leading dash, raise and leave nothing in `pending/`.
- `issue_branch` returns `ironbelly/issue-1143` for number 1143 and refuses a detached HEAD, a branch `ironbelly/issue-11430`, a branch `attacker` and a branch `x/issue-1143/../y`.
- `pending --level full-submit --number 1143 --worktree <wt> --branch <b>` succeeds only when `<b>` equals the worktree's branch; `pending --level full --worktree <wt>` exits with a parser error; `pending --level full-submit` with a `--branch` that is not the worktree's branch is refused.
- A launch at `worktree` or `full` from a worktree on a detached HEAD still succeeds exactly as before (regression test); a launch with `--submit` from a detached HEAD fails with no record written.
- `tests/skills/test_issue_orca_worktree.py` gains these cases, and its existing launch and pending tests that build a `full-submit` record are updated to the two-line text and pass. The callers `cmd_pending` and `cmd_launch` are the only callers of `publish_pending`.

Global constraints: 

- Level records for `worktree` and `full` stay exactly one word; only a `full-submit` record gains a second line holding the branch. No lower level gains a permission or a new refusal, and a launch at `worktree` or `full` must behave exactly as today.
- Fail closed: a `full-submit` record whose second line is missing or invalid allows commits but refuses every push, in both layers.
- The branch is never taken from agent-typed text. It is read from the worktree with `git -C <worktree path> symbolic-ref --short HEAD` by the script that writes the record, and must be the issue's own branch: its last path component is `issue-<N>` or starts with `issue-<N>-`.
- Forced-add handling is the narrower option the issue allows (refuse the forced add at level full-submit). An approved-path list is not built; the limits of the refusal are declared in the design document.
- Each hook script under `src/superclaude/hooks/scripts/` has a byte-identical copy under `plugins/superclaude/hooks/scripts/`; every task that edits a script copies it over its mirror. Edit installed primitives under `src/superclaude/` only; run `make sync-dev` afterwards and stage nothing under `.claude/`.
- Posting to GitHub, including the reply on the PR 1125 thread, is the coordinator's step and is not done by the executor.

Start sha: 4b96ee4d0ae56d257b85efed1c4e499dda479f1e
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index ef731a67b..77f0c3873 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -6,7 +6,11 @@ Standard library only. Called by the claim flow as
 ``prompt``, ``launch``, ``pending``); the skill reads the one JSON object printed
 on stdout. ``pending --level worktree|full|full-submit`` writes one launch record
 (``publish_pending``) and prints ``{"ok": true, "nonce": "<32 hex>", "level": ...}``
-so a coordinator can bind the worker it starts to the launch-level guard.
+so a coordinator can bind the worker it starts to the launch-level guard. For
+``--level full-submit`` it also needs ``--number <N> --worktree <path> --branch <b>``:
+the script reads the branch of the worktree itself (``issue_branch``), refuses a
+``--branch`` that differs and a branch that is not the branch of issue ``<N>``, and
+writes ``full-submit``, a newline, the branch and a newline.
 
 Every runtime outcome exits 0 with a JSON object; exit code 2 is reserved for
 bad command-line arguments (argparse). Every subprocess runs without a shell,
@@ -58,7 +62,9 @@ pre-push hook (``install_l2``, advisory) and re-checks it read-only
 (``l2_status``); any state other than ``owned`` adds the warning
 ``W-L2-ABSENT`` with the reason, and the launch goes ahead (IR-7 stays a
 warning while ``IR7_REFUSE`` is False). It then publishes the launch record the enforcement hook reads
-(``$HOME/.claude/state/launch-level/pending/<nonce>``, one word), then runs
+(``$HOME/.claude/state/launch-level/pending/<nonce>``, one word; with ``--submit``
+the word ``full-submit``, a newline and the worktree's branch, which must be the
+branch of issue ``<N>``, else the launch fails with no record), then runs
 ``orca agent launch --surface terminal`` with a prompt that starts with
 ``[sc-launch:v1:<nonce>]``, checks for the ccsession shim (its screen text, which
 is visible for only 1 to 2 seconds, or the ``sc-launch-v1-...`` session name that
@@ -1661,8 +1667,55 @@ def session_report(
     return release, ["L1 guard: effective (the IR-4 preflight passed)", l2_line]
 
 
-def publish_pending(word: str) -> tuple[str, Path]:
-    """Write ``pending/<nonce>`` (mode 0600, directories 0700); return nonce, path."""
+class BranchError(ValueError):
+    """The branch of a full-submit record is missing, unchecked or not the issue's."""
+
+
+# The characters the launch-level guard accepts in a pushed branch name.
+BRANCH_RE = re.compile(r"[A-Za-z0-9_][A-Za-z0-9._/-]*")
+
+
+def valid_branch(branch: object) -> bool:
+    return (
+        isinstance(branch, str)
+        and BRANCH_RE.fullmatch(branch) is not None
+        and ".." not in branch
+        and "//" not in branch
+    )
+
+
+def issue_branch(wt: str | Path, number: int) -> str:
+    """Return the branch checked out in ``wt`` when it is the branch of issue ``number``.
+
+    Read by a script from the worktree, never typed by an agent. The last path
+    component must be ``issue-<number>`` or start with ``issue-<number>-``.
+    """
+    res = run(["git", "-C", str(wt), "symbolic-ref", "--short", "HEAD"])
+    branch = res.out.strip() if res.ok else ""
+    if not branch:
+        raise BranchError("the worktree has no checked-out branch (detached HEAD)")
+    if not valid_branch(branch):
+        raise BranchError(f"branch {branch!r} has characters the guard does not accept")
+    last = branch.rsplit("/", 1)[-1]
+    if not (last == f"issue-{number}" or last.startswith(f"issue-{number}-")):
+        raise BranchError(f"branch {branch!r} is not a branch of issue {number}")
+    return branch
+
+
+def publish_pending(word: str, branch: str | None = None) -> tuple[str, Path]:
+    """Write ``pending/<nonce>`` (mode 0600, directories 0700); return nonce, path.
+
+    The record is the level word; for ``full-submit`` it is the word, a newline,
+    the branch and a newline.
+    """
+    if word == "full-submit":
+        if not valid_branch(branch):
+            raise BranchError("a full-submit record needs a valid branch")
+        text = f"{word}\n{branch}\n"
+    elif branch is not None:
+        raise BranchError("only a full-submit record holds a branch")
+    else:
+        text = word
     base = home_dir()
     for part in PENDING_PARTS:
         base = base / part
@@ -1680,7 +1733,7 @@ def publish_pending(word: str) -> tuple[str, Path]:
     try:
         fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
         with os.fdopen(fd, "w") as handle:
-            handle.write(word)
+            handle.write(text)
         os.replace(tmp, base / nonce)
     except OSError:
         tmp.unlink(missing_ok=True)
@@ -1690,13 +1743,28 @@ def publish_pending(word: str) -> tuple[str, Path]:
 
 def cmd_pending(args: argparse.Namespace) -> int:
     """Write one ``pending/<nonce>`` record for a coordinator-started worker (G2)."""
+    branch = None
+    if args.level == "full-submit":
+        # The branch comes from the worktree, never from the agent; the value the
+        # coordinator copied from the handoff record is only a cross-check.
+        try:
+            branch = issue_branch(args.worktree, args.number)
+            if branch != args.branch:
+                raise BranchError(
+                    f"--branch {args.branch!r} differs from the worktree's branch {branch!r}"
+                )
+        except BranchError as exc:
+            return emit({"ok": False, "detail": f"no launch record written: {exc}"})
     try:
-        nonce, _path = publish_pending(args.level)
-    except OSError as exc:
+        nonce, _path = publish_pending(args.level, branch)
+    except (OSError, BranchError) as exc:
         return emit(
             {"ok": False, "detail": f"could not write the launch record: {exc}"}
         )
-    return emit({"ok": True, "nonce": nonce, "level": args.level})
+    result = {"ok": True, "nonce": nonce, "level": args.level}
+    if branch is not None:
+        result["branch"] = branch
+    return emit(result)
 
 
 def find_handle(node: object) -> str | None:
@@ -1993,8 +2061,21 @@ def cmd_launch(args: argparse.Namespace) -> int:
     hook = "installed"
     notes: list[tuple[str, str]] = []
     word = "full-submit" if args.submit else args.level
+    branch = None
+    if args.submit:
+        # Only the push permission of full-submit needs a branch; worktree and full
+        # launches never read one, so a detached HEAD still launches there.
+        try:
+            branch = issue_branch(wt, number)
+        except BranchError as exc:
+            return finish(
+                launch_result(
+                    "failed",
+                    [(failed, f"cannot bind the push permission to a branch: {exc}")],
+                )
+            )
     try:
-        nonce, pending = publish_pending(word)
+        nonce, pending = publish_pending(word, branch)
         # The guard keeps the bound session file as a hard link of this record, so
         # its inode number picks this launch's session file out of the sessions folder.
         try:
@@ -2129,6 +2210,16 @@ def build_parser() -> argparse.ArgumentParser:
     pe.add_argument(
         "--level", required=True, choices=["worktree", "full", "full-submit"]
     )
+    pe.add_argument(
+        "--number", type=issue_number, help="issue number; with --level full-submit"
+    )
+    pe.add_argument(
+        "--worktree", help="issue worktree path; with --level full-submit"
+    )
+    pe.add_argument(
+        "--branch",
+        help="branch of the handoff record, checked against the worktree; with --level full-submit",
+    )
     pe.set_defaults(func=cmd_pending)
     en = sub.add_parser(
         "enforce",
@@ -2148,6 +2239,12 @@ def main(argv: list[str] | None = None) -> int:
     args = parser.parse_args(argv)
     if args.command in ("prompt", "launch") and args.submit and args.level != "full":
         parser.error("--submit needs --level full")
+    if args.command == "pending":
+        given = [args.number, args.worktree, args.branch]
+        if args.level == "full-submit" and any(v is None for v in given):
+            parser.error("--level full-submit needs --number, --worktree and --branch")
+        if args.level != "full-submit" and any(v is not None for v in given):
+            parser.error("--number, --worktree and --branch only go with --level full-submit")
     return args.func(args)
 
 
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index ea143e668..795f592b5 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -1501,7 +1501,7 @@ def test_la1_launch_argument_list_is_exact(
     [
         ("worktree", False, "worktree"),
         ("full", False, "full"),
-        ("full", True, "full-submit"),
+        ("full", True, "full-submit\nironbelly/issue-302\n"),
     ],
 )
 def test_la2_launch_record_is_private_and_published_before_the_launch(
@@ -2835,6 +2835,123 @@ def test_pending_refuses_a_level_outside_the_guard_words(home: Path) -> None:
     assert not _pending_dir(home).exists()
 
 
+# --- full-submit record: the branch is read from the worktree (issue 1143) ---------
+
+
+def _module():
+    import importlib.util
+
+    spec = importlib.util.spec_from_file_location("orca_worktree_under_test", SCRIPT)
+    mod = importlib.util.module_from_spec(spec)
+    sys.modules[spec.name] = mod  # a dataclass in the script looks its module up
+    spec.loader.exec_module(mod)
+    return mod
+
+
+def test_publish_pending_writes_the_word_alone_and_full_submit_with_its_branch(
+    home: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    monkeypatch.setenv("HOME", str(home))
+    monkeypatch.delenv("CLAUDE_CONFIG_DIR", raising=False)
+    mod = _module()
+    for word in ("worktree", "full"):
+        _nonce, path = mod.publish_pending(word)
+        assert path.read_text() == word
+    _nonce, path = mod.publish_pending("full-submit", "x/issue-1")
+    assert path.read_text() == "full-submit\nx/issue-1\n"
+    assert stat.S_IMODE(path.stat().st_mode) == 0o600
+    before = sorted(p.name for p in _pending_dir(home).iterdir())
+    for bad in (None, "has space", "a:b", "-lead", "a..b", "a//b", ""):
+        with pytest.raises(mod.BranchError):
+            mod.publish_pending("full-submit", bad)
+    with pytest.raises(mod.BranchError):
+        mod.publish_pending("full", "x/issue-1")
+    assert sorted(p.name for p in _pending_dir(home).iterdir()) == before
+
+
+def test_issue_branch_accepts_only_the_branch_of_that_issue(
+    git_repo: Path,
+) -> None:
+    mod = _module()
+    ok = add_worktree(git_repo, "issue-1143", "ironbelly/issue-1143")
+    assert mod.issue_branch(ok, 1143) == "ironbelly/issue-1143"
+    with pytest.raises(mod.BranchError):
+        mod.issue_branch(ok, 114)  # another issue's number
+    longer = add_worktree(git_repo, "issue-11430", "ironbelly/issue-11430")
+    with pytest.raises(mod.BranchError):
+        mod.issue_branch(longer, 1143)  # issue-11430 is not issue-1143
+    named = add_worktree(git_repo, "issue-1143-words", "ironbelly/issue-1143-words")
+    assert mod.issue_branch(named, 1143) == "ironbelly/issue-1143-words"
+    other = add_worktree(git_repo, "attacker", "attacker")
+    with pytest.raises(mod.BranchError):
+        mod.issue_branch(other, 1143)
+    git(ok, "checkout", "--detach")
+    with pytest.raises(mod.BranchError):
+        mod.issue_branch(ok, 1143)
+
+
+def _pending_full_submit(home: Path, wt: Path, number: int, branch: str) -> dict:
+    env = dict(os.environ, HOME=str(home))
+    env.pop("CLAUDE_CONFIG_DIR", None)
+    return run_json(
+        "pending", "--level", "full-submit", "--number", str(number),
+        "--worktree", str(wt), "--branch", branch, env=env,
+    )  # fmt: skip
+
+
+def test_pending_full_submit_reads_the_branch_from_the_worktree(
+    home: Path, git_repo: Path
+) -> None:
+    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
+    data = _pending_full_submit(home, wt, 302, "ironbelly/issue-302")
+    assert data["ok"] is True and data["branch"] == "ironbelly/issue-302"
+    record = _pending_dir(home) / data["nonce"]
+    assert record.read_text() == "full-submit\nironbelly/issue-302\n"
+
+
+def test_pending_full_submit_refuses_a_branch_the_worktree_does_not_hold(
+    home: Path, git_repo: Path
+) -> None:
+    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
+    data = _pending_full_submit(home, wt, 302, "attacker")  # typed by an agent
+    assert data["ok"] is False and "differs" in data["detail"]
+    wrong_issue = _pending_full_submit(home, wt, 303, "ironbelly/issue-302")
+    assert wrong_issue["ok"] is False and "not a branch of issue 303" in wrong_issue["detail"]
+    assert not _pending_dir(home).exists() or not list(_pending_dir(home).iterdir())
+
+
+@pytest.mark.parametrize(
+    "args",
+    [
+        ["--level", "full-submit"],
+        ["--level", "full-submit", "--number", "1", "--worktree", "w"],
+        ["--level", "full", "--branch", "x/issue-1"],
+        ["--level", "worktree", "--number", "1"],
+        ["--level", "full", "--worktree", "w"],
+    ],
+)
+def test_pending_flags_go_with_full_submit_only(home: Path, args: list[str]) -> None:
+    proc = run_script("pending", *args, env=dict(os.environ, HOME=str(home)))
+    assert proc.returncode == 2
+    assert not _pending_dir(home).exists()
+
+
+def test_launch_from_a_detached_head_works_below_full_submit_and_fails_at_it(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    git(wt, "checkout", "--detach")
+    refused = run_launch(fake_orca, git_repo, issue_dir, "full", submit=True)
+    assert refused["status"] == "failed" and "detached HEAD" in refused["detail"]
+    assert launch_calls(fake_orca) == []
+    assert not pending_dir(fake_orca).exists() or not list(pending_dir(fake_orca).iterdir())
+    data = run_launch(fake_orca, git_repo, issue_dir, "full")
+    assert data["status"] == "launched"
+    (argv,) = launch_calls(fake_orca)
+    nonce = PROMPT_RE.match(argv[9]).group(1)
+    assert (pending_dir(fake_orca) / nonce).read_text() == "full"
+
+
 # --- worker settings (issue 942) -----------------------------------------------
 
 WS_FILE = ".claude/settings.local.json"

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
