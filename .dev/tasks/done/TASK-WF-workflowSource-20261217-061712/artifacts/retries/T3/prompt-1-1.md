38797b108ddbbd128daea835556915d300276b82
Review one task for spec compliance.

Task brief: 
## Task 3: Add the wave 5 text test

Depends on: Task 1

Edit `tests/skills/test_release_protocol.py` next to `test_skill_reads_the_ci_checks_before_the_merge_back_merge` (line 4322). Add one test that reads the wave 5 text with the existing helper `wave_text("5. **Merge-back**", "6. **Report.**")` and checks that it says to change back to the project folder, to run `open X.Y.Z --kind back` again before the merge, and to do so also when the merge-back pull request is already open. Run it against the unchanged SKILL.md and save the failing output to `./artifacts/t3-fail-first.log`.

Acceptance criteria:
- T3.AC1: The new test fails on the unchanged `SKILL.md` and its failing output is saved at `./artifacts/t3-fail-first.log`.
- T3.AC2: The existing wave 5 tests (lines 4037-4042, 4199-4202 and 4322-4327) are not edited.

Global constraints: 

- Edit only `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, `src/superclaude/skills/sc-release-protocol/SKILL.md` and `tests/skills/test_release_protocol.py`. The `.claude/` copies come from `make sync-dev` and are not edited by hand.
- Every fix gets a test that is written and run first, fails on the unchanged code, and is saved with its failing output under `./artifacts/`. New tests read only tracked files (the skill, the script and the scratch repository the test file builds), never a file under `.dev/`.
- `worktree_remove` stays unforced: no `--force` or `-f` on any `git worktree` call, and a dirty checkout stays in place.
- The existing pins stay true: the DONE row prefix `| `DONE` | wave 6, after the `gh release view` line` and the phrase `fails with `why=wrong_state` in `DONE`` (test lines 4026-4029 and 4216), the absence of `outside `TAGGED`` from the DONE row (4217), the wave 5 header text (4037-4042), the wave 5 phrases (4199-4202), the substring `not on `TAGGED`` of The go section (4274) and the wave 6 order (4330-4340).
- Another pull request (issue 1374) may change the result block of the same SKILL.md. Keep every SKILL.md edit small and local, and do not touch the result block, the Return contract section or `templates/result.md`.
- Staging: `.dev/tasks/` stays staged (this package and its `./artifacts/` included); `.dev/issues/` and `.dev/troubleshoot/` are never committed, and no `.claude/` path is staged.
- Decided, no change: the go prompt that printed `Checks: FAILURE` (the script re-reads the checks at the tag, `release.sh:920`) and the go typed before it was asked (SKILL.md lines 82 and 177 already say only the exact reply counts). These two are recorded in the pull request, not changed.

Start sha: 38797b108ddbbd128daea835556915d300276b82
Diff against the start snapshot: 
diff --git a/tests/skills/test_release_protocol.py b/tests/skills/test_release_protocol.py
index 03ec0a313..f6e0c45e6 100644
--- a/tests/skills/test_release_protocol.py
+++ b/tests/skills/test_release_protocol.py
@@ -4429,6 +4429,28 @@ def test_skill_reads_the_ci_checks_before_the_merge_back_merge() -> None:
     assert "stop `CHECKS` unless" in wave5 and "`clean`" in wave5 and "head" in wave5
 
 
+def test_skill_wave_5_runs_open_again_after_pr_submit_and_names_the_folder_key() -> (
+    None
+):
+    # Issue 1431: wave 5 said only "same two commands as wave 2", so the model never ran the
+    # second `open` that removes the merge-back checkout, and the next release stopped on it.
+    wave5 = wave_text("5. **Merge-back**", "6. **Report.**")
+    assert "change back to the project folder" in wave5
+    again = "run `release.sh open X.Y.Z --kind back` again before the merge"
+    assert again in wave5
+    assert "also when the merge-back pull request is already open" in wave5
+    assert wave5.index("change back to the project folder") < wave5.index(
+        "gh pr merge <m>"
+    )
+    # The stop line of a held branch names the holder, and `open` removes its own older leftover.
+    row = next(
+        x
+        for x in skill_section("Failed reads").splitlines()
+        if "`branch_checked_out_elsewhere`" in x
+    )
+    assert "`folder=`" in row and "older leftover" in row
+
+
 def test_skill_reads_the_parent_again_after_the_post_and_before_the_first_close() -> (
     None
 ):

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
