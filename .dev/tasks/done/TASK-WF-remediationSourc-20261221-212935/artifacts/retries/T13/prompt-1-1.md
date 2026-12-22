<!-- trimmed 2026-12-22 from 388 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-remediationSourc-20261221-212935/artifacts/retries/T13/prompt-1-1.md -->
91429a198b58ba03a08699735807a0d0dfffff8f
Review one task for spec compliance.

Task brief: 
## Task 13: Add the --skip option to archive and retire
[trimmed: 11 lines copied from .dev/tasks/done/TASK-WF-remediationSourc-20261221-212935/TASK-WF-remediationSourc-20261221-212935.md (lines 158-168)]

AC ids (in source order):
T13.AC1: Start state: none, reads no runtime id at start: scripts/worktree_cleanup.py:4612
T13.AC2: tests/worktree_cleanup/test_verbs.py: a parse test (beside lines 700 to 706) shows --skip is repeatable and lands in the namespace; list --skip x and prune --skip x exit 64 (beside lines 727 to 744); empty, ".", "./", "/", "..", "../x", an absolute path, ".dev/../README.md" and a path with NUL or newline exit 64; prune never passes skip (copy the helper at lines 1147 to 1151).
T13.AC3: test_a_skipped_secret_named_file_no_longer_stops_the_save: .dev/troubleshoot/gw-key.pem refuses without --skip with possible secret in that path and succeeds with --skip .dev/troubleshoot/, the file absent from saved-paths.txt and the clone; retire --skip clears it and removes the worktree; retire without --skip refuses before any close or clear.
T13.AC4: Skip is not remembered: after a skip archive, archive without --skip refuses again; a nested git folder named in --skip with a password in its remote URL still refuses unless the whole folder is skipped.
T13.AC5: A skip that matches no candidate refuses with nothing written in four cases: retire without --as for a worktree with no .dev files, retire --as with no .dev files, archive with no candidates, and retire with only filtered .dev files (gate logs); the same skip in a dry run exits 0.
Global constraints: [trimmed: 10 lines copied from .dev/tasks/done/TASK-WF-remediationSourc-20261221-212935/TASK-WF-remediationSourc-20261221-212935.md (lines 16-25)]
Start sha: 91429a198b58ba03a08699735807a0d0dfffff8f
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 644780e54..d2f0d9c37 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -4703,6 +4703,7 @@ def remove_worktree(
     log: Callable[[str], None] | None = None,
     reason: str | None = None,
     before_removal: Callable[[str, Mapping[str, str]], str | None] | None = None,
+    skip: Sequence[str] = (),
 ) -> RemovalResult:
     """Remove one removable worktree, step by step; every step fails closed (apply only).
 
@@ -4721,6 +4722,9 @@ def remove_worktree(
     paths and the local commit count with the save, and the tracked edits are restored
     (``git restore``) before the worktree is removed without ``--force``. They are put back
     from the saved patches when a later step fails.
+
+    ``skip`` is a person's --skip list (``retire`` only; ``prune`` never passes one), handed
+    to the save. With no save to run, any skip matches nothing and refuses before any step.
     """
     say = log or (lambda _m: None)
     steps: list[str] = []
@@ -4752,8 +4756,9 @@ def remove_worktree(
         ):  # the save reads the worktree with git, so it is registered
             runner.register_worktree(wt.path)
         saved = archive_worktree(
-            runner, facts, pr, evidence_dir, evidence_repo, log=say, reason=reason
-        )
+            runner, facts, pr, evidence_dir, evidence_repo, log=say, reason=reason,
+            skip=skip,
+        )  # fmt: skip
         if not saved.ok:
             return RemovalResult("failed", saved.reason, tuple(steps))
         runner.register_saved(wt.path, sorted(saved.saved_paths))
@@ -4771,6 +4776,13 @@ def remove_worktree(
                     tuple(steps),
                     verified=verified,
                 )
+    elif skip:
+        # no save runs, so a skip names no file to save: refuse as the save would
+        try:
+            why = f"--skip {normalize_skips(skip)[0]} matches no file to save"
+        except ValueError as exc:
+            why = str(exc)
+        return RemovalResult("failed", _fail(why).reason)
 
     # 2. close the Orca terminals, only now: every rule passed and the save is verified
     if orca is not None and orca.live_terminal_count > 0:
@@ -5127,6 +5139,14 @@ def parse_reason(text: str) -> str:
     )
 
 
+def parse_skip(text: str) -> str:
+    """argparse ``type`` for --skip: the canonical path, or a usage error (exit 64)."""
+    try:
+        return normalize_skips([text])[0]
+    except ValueError as exc:
+        raise argparse.ArgumentTypeError(str(exc)) from None
+
+
 class UsageParser(argparse.ArgumentParser):
     """Every usage error exits with EXIT_USAGE (64) instead of argparse's status 2."""
 
@@ -5179,6 +5199,16 @@ def parse_args(argv: list[str] | None) -> argparse.Namespace:
             + ", ".join(REASON_FIXED)
             + ", closed-pr<N> or landed-pr<N>",
         )
+        p.add_argument(
+            "--skip",
+            action="append",
+            type=parse_skip,
+            default=None,
+            metavar="PATH",
+            help="for a person only: leave this worktree-relative file or folder out of "
+            "the save (it is deleted at retire); repeat for more; a path that matches no "
+            "file to save refuses",
+        )
     sub.add_parser(
         "prune",
         help="run the same decision for every worktree (removes only with --apply)",
@@ -5554,10 +5584,12 @@ def _apply_removal(
     proc_root: str,
     note: Callable[[str], None],
     reason: str | None = None,
+    skip: Sequence[str] = (),
 ) -> tuple[str, str, str]:
     """(status, reason, saved copy cell) for one removable worktree under --apply.
 
-    ``reason`` is the --as label of ``retire``; ``prune`` never passes one.
+    ``reason`` is the --as label of ``retire`` and ``skip`` its --skip list; ``prune``
+    passes neither.
 
     A worktree whose ``.dev/decisions`` holds a ledger source first has it copied to its mirror
     in the Coordinator checkout (``superclaude asks retire-copy``); a nonzero exit fails the removal
@@ -5583,7 +5615,7 @@ def _apply_removal(
     try:
         done = remove_worktree(
             runner, entry.inp, entry.pr, str(cfg["evidence_dir"]),
-            str(cfg["evidence_repo"]), proc_root, note, reason, guard,
+            str(cfg["evidence_repo"]), proc_root, note, reason, guard, skip=skip,
         )  # fmt: skip
     except (OSError, RefusedCommand) as exc:
         return "failed", f"{type(exc).__name__} while removing", ""
@@ -5805,6 +5837,7 @@ def _one_worktree(
             saved = archive_worktree(
                 runner, entry.inp.facts, entry.pr, str(cfg["evidence_dir"]),
                 str(cfg["evidence_repo"]), log=log, reason=args.reason,
+                skip=args.skip or (),
             )  # fmt: skip
         except (OSError, RefusedCommand) as exc:
             print(f"error: saved copy failed: {type(exc).__name__}", file=sys.stderr)
@@ -5823,8 +5856,9 @@ def _one_worktree(
         print("dry run: nothing was removed; add --apply to remove it")
         return EXIT_OK
     status, why, _cell = _apply_removal(
-        runner, cfg, entry, locks, proc_root, log, reason=args.reason
-    )
+        runner, cfg, entry, locks, proc_root, log, reason=args.reason,
+        skip=args.skip or (),
+    )  # fmt: skip
     print(f"{status}: {why}")
     if status == "removed":
         return EXIT_OK
diff --git a/tests/worktree_cleanup/test_verbs.py b/tests/worktree_cleanup/test_verbs.py
index 234a1a114..b3a5cadfa 100644
--- a/tests/worktree_cleanup/test_verbs.py
+++ b/tests/worktree_cleanup/test_verbs.py
@@ -737,6 +737,24 @@ def test_as_is_parsed_and_carried_on_archive_and_retire(wc):
     assert wc.parse_args(["retire", "w", "--apply"]).reason is None
 
 
+def test_skip_is_repeatable_and_lands_in_the_namespace(wc):
+    a = wc.parse_args(["archive", "w", "--skip", ".dev/a/", "--skip", "./docs/x.md"])
+    assert a.skip == [".dev/a", "docs/x.md"]
+    r = wc.parse_args(["retire", "w", "--skip", ".dev/b", "--apply", "--as", "oneoff"])
+    assert (r.skip, r.reason, r.apply) == ([".dev/b"], "oneoff", True)
+    assert wc.parse_args(["archive", "w"]).skip is None
+    assert wc.parse_args(["retire", "w"]).skip is None
+
+
+@pytest.mark.parametrize("verb", ["archive", "retire"])
+def test_the_skip_help_says_it_is_for_a_person_only(wc, capsys, verb):
+    with pytest.raises(SystemExit) as exc:
+        wc.parse_args([verb, "--help"])
+    assert exc.value.code == 0
+    shown = " ".join(capsys.readouterr().out.split())
+    assert "--skip PATH" in shown and "for a person only" in shown
+
+
 @pytest.mark.parametrize(
     "label",
     ["oneoff", "abandoned", "cancelled", "detached", "closed-pr1", "landed-pr4096"],
@@ -775,6 +793,26 @@ def test_a_bad_or_misplaced_as_exits_64_with_the_usage_on_stderr(world, capsys,
     assert world.removal_commands() == []
 
 
+@pytest.mark.parametrize(
+    "argv",
+    [("list", "--skip", "x"), ("prune", "--skip", "x"), ("prune", "--skip", "x", "--apply")]
+    + [
+        (verb, "w", "--skip", bad)
+        for verb in ("archive", "retire")
+        for bad in ("", ".", "./", "/", "..", "../x", "/abs/x", ".dev/../README.md",
+                    "a\0b", "a\nb")
+    ],
+)  # fmt: skip
+def test_a_bad_or_misplaced_skip_exits_64_with_the_usage_on_stderr(world, capsys, argv):
+    world.add("w")
+    with pytest.raises(SystemExit) as exc:
+        world.run(*argv)
+    assert exc.value.code == 64
+    err = capsys.readouterr().err
+    assert "usage:" in err and "error:" in err
+    assert world.removal_commands() == [] and world.paths["w"].exists()
+
+
 def test_any_other_usage_error_also_exits_64_not_2(world, capsys):
     with pytest.raises(SystemExit) as exc:
         world.run("nonsense-verb")
@@ -1229,3 +1267,141 @@ def test_prune_never_passes_a_reason_and_removes_only_a_merged_worktree(
         world, "fetch", "--prune", "origin"
     )  # no fetch of a worktree's refs
     assert not any(v.startswith(("git restore", "git apply")) for v in world.verbs())
+
+
+def _skip_of(fn, *args, **kwargs):
+    """The ``skip`` a call to ``fn`` would bind, whether it was passed by position or name."""
+    bound = inspect.signature(fn).bind(*args, **kwargs)
+    bound.apply_defaults()
+    return bound.arguments["skip"]
+
+
+def test_prune_never_passes_a_skip(wc, world, monkeypatch):
+    world.add("done")
+    seen = []
+    real = wc.remove_worktree
+
+    def spy(*args, **kwargs):
+        seen.append(_skip_of(real, *args, **kwargs))
+        return real(*args, **kwargs)
+
+    monkeypatch.setattr(wc, "remove_worktree", spy)
+    assert world.run("prune", "--apply") == 0
+    assert seen == [()] and not world.paths["done"].exists()
+
+
+# -- --skip through main: a person leaves paths out of the save ---------------------------------------
+
+
+def saved_paths_on_remote(world):
+    """Every line of every saved-paths.txt on the evidence remote."""
+    lines = []
+    for name in saved_on_remote(world):
+        if name.endswith("/saved-paths.txt"):
+            lines += git_in(world.bare, "show", f"main:{name}").splitlines()
+    return lines
+
+
+def files_in_clone(world):
+    return {
+        n for dirpath, _dirs, names in os.walk(world.clone)
+        if ".git" not in Path(dirpath).relative_to(world.clone).parts for n in names
+    }  # fmt: skip
+
+
+def test_a_skipped_secret_named_file_no_longer_stops_the_save(world, capsys):
+    path = world.add("done")
+    write(path / ".dev" / "troubleshoot" / "gw-key.pem", "not a real key\n")
+    write(path / ".dev" / "troubleshoot" / "notes.md", "notes\n")
+    assert world.run("archive", "done") == 69
+    assert "possible secret in .dev/troubleshoot/gw-key.pem" in capsys.readouterr().err
+    assert world.run("archive", "done", "--skip", ".dev/troubleshoot/") == 0
+    capsys.readouterr()
+    saved = saved_paths_on_remote(world)
+    assert ".dev/tasks/note.md" in saved
+    assert not any("troubleshoot" in ln for ln in saved)
+    assert "gw-key.pem" not in files_in_clone(world)
+    assert not any(n.endswith("gw-key.pem") for n in saved_on_remote(world))
+    # retire without the skip refuses before any close or clear
+    assert world.run("retire", "done", "--apply") == 69
+    assert "possible secret in .dev/troubleshoot/gw-key.pem" in capsys.readouterr().out
+    key = path / ".dev" / "troubleshoot" / "gw-key.pem"
+    assert world.removal_commands() == [] and key.exists()
+    # retire with it clears the skipped file and removes the worktree
+    assert world.run("retire", "done", "--skip", ".dev/troubleshoot", "--apply") == 0
+    assert "removed:" in capsys.readouterr().out and not path.exists()
+    assert "gw-key.pem" not in files_in_clone(world)
+
+
+def test_a_skip_is_not_remembered_by_the_next_archive(world, capsys):
+    path = world.add("done")
+    write(path / ".dev" / "troubleshoot" / "gw-key.pem", "not a real key\n")
+    assert world.run("archive", "done", "--skip", ".dev/troubleshoot") == 0
+    capsys.readouterr()
+    assert world.run("archive", "done") == 69
+    assert "possible secret in .dev/troubleshoot/gw-key.pem" in capsys.readouterr().err
+
+
+def test_a_nested_folder_with_a_url_password_refuses_unless_the_whole_folder_is_skipped(
+    world, capsys
+):
+    path = world.add("done")
+    add_nested(path)
+    nested = path / ".dev" / "nested"
+    url = "https://someone:hunter2pass@example.invalid/r.git"
+    git_in(nested, "remote", "add", "origin", url)
+    conf = ".dev/nested/" + ".git" + "/config"
+    shown = []
+    for skip in ((), ("--skip", conf), ("--skip", ".dev/nested/a.txt")):
+        assert world.run("archive", "done", *skip) == 69
+        out = capsys.readouterr()
+        shown.append(out.out + out.err)
+    assert f"possible secret in {conf}" in shown[0]
+    assert f"--skip {conf} lies inside .dev/nested" in shown[1]
+    assert "--skip .dev/nested/a.txt lies inside .dev/nested" in shown[2]
+    assert evidence_writes(world) == []
+    assert world.run("archive", "done", "--skip", ".dev/nested") == 0
+    out = capsys.readouterr()
+    shown.append(out.out + out.err)
+    assert not any(ln.startswith(".dev/nested") for ln in saved_paths_on_remote(world))
+    assert "hunter2pass" not in " ".join(shown)
+
+
+NO_MATCH = "saved copy failed: --skip .dev/nope matches no file to save"
+
+
+@pytest.mark.parametrize("case", ["retire", "retire-as", "archive-as", "gate-logs"])
+def test_a_skip_that_matches_no_candidate_refuses_with_nothing_written(
+    world, capsys, case
+):
+    if case in ("retire-as", "archive-as"):
+        path = world.add("gone", state="", dev=False)  # no pull request: --as is needed
+        canned_git(world)
+        argv = (case.split("-")[0], "gone", "--as", "abandoned")
+    else:
+        path = world.add("done", dev=False)
+        if case == "gate-logs":
+            write(path / ".dev" / "issues" / "12" / "gate-a.log", "test output\n")
+        argv = ("retire", "done")
+    skip = ("--skip", ".dev/nope")
+    before = world.snapshot()
+    assert world.run(*argv, *skip) == 0  # a dry run checks only the value's shape
+    assert world.snapshot() == before
+    capsys.readouterr()
+    assert world.run(*argv, *skip, "--apply") == 69
+    out = capsys.readouterr()
+    assert NO_MATCH in out.out + out.err
+    assert evidence_writes(world) == [] and not Path(world.clone).exists()
+    assert world.removal_commands() == [] and world.snapshot() == before
+    assert not any(v.startswith(("git restore", "git apply")) for v in world.verbs())
+
+
+def test_a_plain_archive_with_no_candidates_refuses_a_skip_with_nothing_written(
+    world, capsys
+):
+    world.add("done", dev=False)
+    assert world.run("archive", "done") == 0  # nothing to save
+    capsys.readouterr()
+    assert world.run("archive", "done", "--skip", ".dev/nope") == 69
+    assert NO_MATCH in capsys.readouterr().err
+    assert evidence_writes(world) == [] and not Path(world.clone).exists()

Codegraph context
index_state: fresh
checked_at: 2026-12-21T21:34:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1342
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1342
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the dependents of changed symbols were not listed beyond the diff.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

[trimmed: 20 lines copied from src/superclaude/skills/sc-implement-protocol/refs/qa.md (lines 332-351)]
