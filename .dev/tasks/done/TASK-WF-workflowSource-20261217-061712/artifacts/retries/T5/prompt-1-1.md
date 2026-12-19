715c09e27dc59ebdcc53a3962e087a5800744003
Review one task for spec compliance.

Task brief: 
## Task 5: Add the DONE go test

Depends on: Task 3

Edit `tests/skills/test_release_protocol.py` next to `test_skill_resume_rows_say_where_the_go_and_the_title_come_from` (line 4205), using the existing helpers `skill_text`, `skill_section` and `wave_text`. Add one test that checks: the DONE row says the run asks the go again and closes nothing without it; wave 6 (`wave_text("6. **Report.**", "## The go")`) holds the sentence "In `DONE` ask the go first" before its first `gh issue comment <parent>` and before `gh issue close`; the go section says `TAGGED` or `DONE` for the tag-message build; the Declined or unanswered go section has a bullet for `DONE` that says no issue is closed. Run it against the unchanged SKILL.md and save the failing output to `./artifacts/t5-fail-first.log`.

Acceptance criteria:
- T5.AC1: The new test fails on the unchanged `SKILL.md` and its failing output is saved at `./artifacts/t5-fail-first.log`.
- T5.AC2: The existing DONE tests (lines 4026-4029, 4216-4217, 4274 and 4330-4340) are not edited.

Global constraints: 

- Edit only `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, `src/superclaude/skills/sc-release-protocol/SKILL.md` and `tests/skills/test_release_protocol.py`. The `.claude/` copies come from `make sync-dev` and are not edited by hand.
- Every fix gets a test that is written and run first, fails on the unchanged code, and is saved with its failing output under `./artifacts/`. New tests read only tracked files (the skill, the script and the scratch repository the test file builds), never a file under `.dev/`.
- `worktree_remove` stays unforced: no `--force` or `-f` on any `git worktree` call, and a dirty checkout stays in place.
- The existing pins stay true: the DONE row prefix `| `DONE` | wave 6, after the `gh release view` line` and the phrase `fails with `why=wrong_state` in `DONE`` (test lines 4026-4029 and 4216), the absence of `outside `TAGGED`` from the DONE row (4217), the wave 5 header text (4037-4042), the wave 5 phrases (4199-4202), the substring `not on `TAGGED`` of The go section (4274) and the wave 6 order (4330-4340).
- Another pull request (issue 1374) may change the result block of the same SKILL.md. Keep every SKILL.md edit small and local, and do not touch the result block, the Return contract section or `templates/result.md`.
- Staging: `.dev/tasks/` stays staged (this package and its `./artifacts/` included); `.dev/issues/` and `.dev/troubleshoot/` are never committed, and no `.claude/` path is staged.
- Decided, no change: the go prompt that printed `Checks: FAILURE` (the script re-reads the checks at the tag, `release.sh:920`) and the go typed before it was asked (SKILL.md lines 82 and 177 already say only the exact reply counts). These two are recorded in the pull request, not changed.

Start sha: 715c09e27dc59ebdcc53a3962e087a5800744003
Diff against the start snapshot: 
diff --git a/tests/skills/test_release_protocol.py b/tests/skills/test_release_protocol.py
index f6e0c45e6..5044c0ff5 100644
--- a/tests/skills/test_release_protocol.py
+++ b/tests/skills/test_release_protocol.py
@@ -4451,6 +4451,29 @@ def test_skill_wave_5_runs_open_again_after_pr_submit_and_names_the_folder_key()
     assert "`folder=`" in row and "older leftover" in row
 
 
+def test_skill_asks_the_go_in_done_before_the_evidence_post_and_the_closes() -> None:
+    # Issue 1433: in `DONE` the run goes straight to wave 6; two real runs closed three issues
+    # without asking, one reading the earlier go as still valid and one calling closes "not permanent".
+    text = skill_text()
+    table = text[text.index("## Resume") : text.index("## Waves")]
+    rows = {
+        m.group(1): m.group(0)
+        for m in re.finditer(r"^\| `([A-Z_]+)` \|.*$", table, re.M)
+    }
+    assert "asks the go again" in rows["DONE"]
+    assert "closes nothing without it" in rows["DONE"]
+    wave6 = wave_text("6. **Report.**", "## The go")
+    ask = wave6.index("In `DONE` ask the go first")
+    first_write = min(
+        wave6.index("gh issue comment <parent>"), wave6.index("gh issue close")
+    )
+    assert ask < first_write
+    assert "close nothing" in wave6[ask:first_write]
+    assert "On `TAGGED` or `DONE` the go" in skill_section("The go")
+    declined = skill_section("Declined or unanswered go")
+    assert "`DONE`" in declined and "no issue is closed" in declined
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
