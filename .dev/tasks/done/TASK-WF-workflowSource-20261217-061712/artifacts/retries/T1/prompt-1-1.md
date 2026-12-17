6f6172f290f0ae592391bf4ace16020d67c24b7f
Review one task for spec compliance.

Task brief: 
## Task 1: Add the leftover-checkout tests and update the pinned stop line

Edit `tests/skills/test_release_protocol.py` in the open tests (next to `test_open_branch_checked_out_elsewhere` at line 2376). Use the existing helpers `scratch`, `run_open`, `folder_of`, `tagged_state`, `worktree_heads`, `assert_open_only_wrote_its_own_checkout` and `OPEN_WRITES`. Build each leftover as an older version's folder `ironclaude-release-back-<older version>` directly in `scratch.tmp`, made with `git worktree add` on the release branch after the main work tree has been switched off that branch (git allows a branch in one worktree only).

Write these tests, run them against the unchanged script, and save the failing output to `./artifacts/t1-fail-first.log`:
- a clean older own checkout holding the release branch: `open X --kind back` in the tagged state removes it and reaches `NEXT open_pr`, with no `worktree remove --force` call
- a dirty older own checkout: exit 1, the last line is `CHECK open fail why=checkout_failed folder=<that folder>`, the dirty file survives
- a checkout that is not the script's own (named without the `ironclaude-release-` prefix, directly in the temp root) holding the release branch: exit 1, the last line is `CHECK open fail why=branch_checked_out_elsewhere head=<head> folder=<its path>`, nothing is removed
- a checkout that carries the `ironclaude-release-` prefix but sits in a subfolder of the temp root (so its parent folder is not the temp root) holding the release branch: the same stop line naming that folder, nothing removed (this pins the parent-folder half of the ownership rule)
- the caller standing inside the older own checkout: exit 1, `inside_checkout` naming that folder, the folder still exists
- the `merge_back_done` skip (merge-back already done after a declined tag) removes this version's own leftover folder and prints `CHECK open skip why=merge_back_done`

Change `test_open_branch_checked_out_elsewhere` so its expected last line is `CHECK open fail why=branch_checked_out_elsewhere head=candidate folder=<the main work tree path>`.

Acceptance criteria:
- T1.AC1: Each new test, and the changed `test_open_branch_checked_out_elsewhere`, fails when run against the unchanged `release.sh`, and the failing output is saved at `./artifacts/t1-fail-first.log`.
- T1.AC2: Every new test that runs `open` also calls `assert_open_only_wrote_its_own_checkout`, so a `--force` on any worktree call or a git write verb fails it.
- T1.AC3: The file's other open tests (`test_open_checkout_failed_on_a_dirty_leftover`, `test_open_reuses_a_clean_current_leftover_checkout`, `test_open_with_an_open_pull_request_reports_it_and_removes_its_checkout`) are not edited and still pass on the unchanged script.

Global constraints: 

- Edit only `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, `src/superclaude/skills/sc-release-protocol/SKILL.md` and `tests/skills/test_release_protocol.py`. The `.claude/` copies come from `make sync-dev` and are not edited by hand.
- Every fix gets a test that is written and run first, fails on the unchanged code, and is saved with its failing output under `./artifacts/`. New tests read only tracked files (the skill, the script and the scratch repository the test file builds), never a file under `.dev/`.
- `worktree_remove` stays unforced: no `--force` or `-f` on any `git worktree` call, and a dirty checkout stays in place.
- The existing pins stay true: the DONE row prefix `| `DONE` | wave 6, after the `gh release view` line` and the phrase `fails with `why=wrong_state` in `DONE`` (test lines 4026-4029 and 4216), the absence of `outside `TAGGED`` from the DONE row (4217), the wave 5 header text (4037-4042), the wave 5 phrases (4199-4202), the substring `not on `TAGGED`` of The go section (4274) and the wave 6 order (4330-4340).
- Another pull request (issue 1374) may change the result block of the same SKILL.md. Keep every SKILL.md edit small and local, and do not touch the result block, the Return contract section or `templates/result.md`.
- Staging: `.dev/tasks/` stays staged (this package and its `./artifacts/` included); `.dev/issues/` and `.dev/troubleshoot/` are never committed, and no `.claude/` path is staged.
- Decided, no change: the go prompt that printed `Checks: FAILURE` (the script re-reads the checks at the tag, `release.sh:920`) and the go typed before it was asked (SKILL.md lines 82 and 177 already say only the exact reply counts). These two are recorded in the pull request, not changed.

Start sha: 6f6172f290f0ae592391bf4ace16020d67c24b7f
Diff against the start snapshot: 
diff --git a/tests/skills/test_release_protocol.py b/tests/skills/test_release_protocol.py
index 0f8b498af..e7f711ff7 100644
--- a/tests/skills/test_release_protocol.py
+++ b/tests/skills/test_release_protocol.py
@@ -2378,13 +2378,113 @@ def test_open_branch_checked_out_elsewhere(scratch: Scratch) -> None:
     scratch.git(scratch.work, "checkout", "-q", "candidate")
     res = run_open(scratch)
     assert res.code == 1
+    # The stop line names the checkout that holds the branch (here the main work tree).
     assert (
-        res.lines[-1]
-        == "CHECK open fail why=branch_checked_out_elsewhere head=candidate"
+        res.lines[-1] == "CHECK open fail why=branch_checked_out_elsewhere "
+        f"head=candidate folder={scratch.work.resolve()}"
     )
     assert not folder_of(scratch, "release").exists()
 
 
+def leftover_back_checkout(
+    scratch: Scratch, version: str = "1.2.2", name: str | None = None, parent=None
+) -> Path:
+    """A checkout of the release branch that an earlier run left behind (worktree add)."""
+    scratch.fetch_work()
+    base = (parent or scratch.tmp).resolve()
+    folder = base / (name or f"ironclaude-release-back-{version}")
+    folder.parent.mkdir(parents=True, exist_ok=True)
+    scratch.git(scratch.work, "worktree", "add", "-q", str(folder), "prod")
+    return folder
+
+
+def test_open_back_removes_an_older_releases_own_clean_checkout_that_holds_the_branch(
+    scratch: Scratch,
+) -> None:
+    # Issue 1431: the folder name carries the version, so a finished release's checkout was
+    # never found by the next release and `open` stopped on the held branch.
+    tagged_state(scratch)
+    old = leftover_back_checkout(scratch)
+    res = run_open(scratch, "back")
+    assert res.code == 1, res.stdout
+    assert "NEXT open_pr" in res.lines
+    assert not old.exists() and str(old) not in worktree_heads(scratch)
+    assert folder_of(scratch, "back").is_dir()
+    assert any(call[:2] == ["worktree", "remove"] for call in scratch.git_calls())
+    assert_open_only_wrote_its_own_checkout(scratch)
+
+
+def test_open_back_keeps_and_names_an_older_dirty_checkout(scratch: Scratch) -> None:
+    tagged_state(scratch)
+    old = leftover_back_checkout(scratch)
+    (old / "scratch-note.txt").write_text("uncommitted\n", encoding="utf-8")
+    res = run_open(scratch, "back")
+    assert res.code == 1
+    assert res.lines[-1] == f"CHECK open fail why=checkout_failed folder={old}"
+    assert (old / "scratch-note.txt").exists()  # never removed with --force
+    assert_open_only_wrote_its_own_checkout(scratch)
+
+
+def test_open_back_names_a_holder_that_is_not_its_own_and_removes_nothing(
+    scratch: Scratch,
+) -> None:
+    tagged_state(scratch)
+    foreign = leftover_back_checkout(scratch, name="held-by-someone-else")
+    res = run_open(scratch, "back")
+    assert res.code == 1
+    assert res.lines[-1] == (
+        f"CHECK open fail why=branch_checked_out_elsewhere head=prod folder={foreign}"
+    )
+    assert foreign.is_dir()
+    assert not any(call[:2] == ["worktree", "remove"] for call in scratch.git_calls())
+    assert_open_only_wrote_its_own_checkout(scratch)
+
+
+def test_open_back_treats_a_prefixed_folder_outside_the_temp_root_as_not_its_own(
+    scratch: Scratch,
+) -> None:
+    # The parent folder is half of the ownership rule: the prefix alone is not enough.
+    tagged_state(scratch)
+    elsewhere = leftover_back_checkout(
+        scratch, parent=scratch.tmp / "other-place", name="ironclaude-release-back-1.2.2"
+    )
+    res = run_open(scratch, "back")
+    assert res.code == 1
+    assert res.lines[-1] == (
+        f"CHECK open fail why=branch_checked_out_elsewhere head=prod folder={elsewhere}"
+    )
+    assert elsewhere.is_dir()
+    assert not any(call[:2] == ["worktree", "remove"] for call in scratch.git_calls())
+    assert_open_only_wrote_its_own_checkout(scratch)
+
+
+def test_open_back_stops_while_the_caller_stands_in_the_older_checkout(
+    scratch: Scratch,
+) -> None:
+    tagged_state(scratch)
+    old = leftover_back_checkout(scratch)
+    res = run_open(scratch, "back", cwd=old)
+    assert res.code == 1
+    assert res.lines[-1].startswith(f"CHECK open fail why=inside_checkout folder={old}")
+    assert old.is_dir()
+    assert not any(call[:2] == ["worktree", "remove"] for call in scratch.git_calls())
+    assert_open_only_wrote_its_own_checkout(scratch)
+
+
+def test_open_back_skip_removes_this_versions_own_leftover_checkout(
+    scratch: Scratch,
+) -> None:
+    tag_ready(scratch)
+    scratch.seed_merge("trunk", "prod")  # the merge-back is already done
+    old = leftover_back_checkout(scratch, version=VERSION)
+    assert old == folder_of(scratch, "back")
+    res = run_open(scratch, "back")
+    assert res.code == 0, res.stdout
+    assert res.lines[-1] == "CHECK open skip why=merge_back_done"
+    assert not old.exists() and str(old) not in worktree_heads(scratch)
+    assert_open_only_wrote_its_own_checkout(scratch)
+
+
 def test_open_checkout_failed_on_a_dirty_leftover(scratch: Scratch) -> None:
     scratch.set_prs()
     run_open(scratch)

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
