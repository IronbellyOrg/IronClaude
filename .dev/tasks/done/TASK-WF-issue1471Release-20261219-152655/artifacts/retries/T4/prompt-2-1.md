<!-- trimmed 2026-12-22 from 1795 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-issue1471Release-20261219-152655/artifacts/retries/T4/prompt-2-1.md -->
3095cfc8e6c3e38b803ec9542bf026fe5587bd03
Review one task for spec compliance.

Task brief: (the task text below; its acceptance criteria are the bullets under 'Acceptance criteria:', numbered T4.AC1, T4.AC2 ... in order; the plan is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/TASK-WF-issue1471Release-20261219-152655.md and the spec it answers is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/source.md)
## Task 4: Delete the tests of the removed assignment behaviour and keep one for the new

Depends on: Task 3

In `tests/skills/test_release_testing_file_tests.py` delete every test of `propose`, the team file, the assignee block (reader, writer, `ASSIGNEES confirmed`), `no_assignees` and `assignee_refused`, and drop `--assignees` and the assignee block from the setup of the tests that stay. Keep or add exactly one test that `open` and `rows` file the parent and the rows without an assignee table, with `--no-assign` on each settings call, and that the parent is still found by title, marker and author (a lookalike issue of another author is not taken). Fix `tests/skills/release_testing_fakes.py`, `tests/skills/test_release_testing_templates.py`, `tests/skills/test_release_testing_record.py` and `tests/skills/test_release_testing_build_template.py` only where they name `templates/assignees.md`, the `{{ASSIGNEES}}` slot or an assignee block, and delete a test of those files that only pinned that.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_templates.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_build_template.py -q` passes.
- The word `assignee` appears in those files only in the `--no-assign` flag and in the one new test.
- The line count of `tests/skills/test_release_testing_file_tests.py` is lower than before this task.

Global constraints:
## Constraints

- Build small (issue order of Clay, 18 Dec). Delete first. Reuse `common.sh`, `promote.sh`, `record.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` and the issue settings helper's `--no-assign`; write no new wait script. The only new script is `scripts/preflight.sh`.
- One small test per behaviour the issue names, added to an existing test file; a section that is removed takes its tests with it. No test pins the wording of skill or command prose, no test per error code, no matrix of edge cases. `/sc:iteration-plan` and `/sc:iteration-clickup` are not models for anything here; the models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Skill text says the steps and what to tell the person; it does not restate a script verb by verb, and it adds no new rule about how skills are designed.
- Every changed text is plain English with no em or en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Edit `src/superclaude/` only, never the gitignored `.claude/` copies. Not changed: `refs/helpers.md` (it names no removed rule), `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` (history).
- All skill paths below are relative to `src/superclaude/skills/sc-release-testing-protocol/` and written `<skill>/...`.

Start sha: 3095cfc8e6c3e38b803ec9542bf026fe5587bd03
Diff against the start snapshot:
```diff
diff --git a/tests/skills/release_testing_fakes.py b/tests/skills/release_testing_fakes.py
index 28d7f2654..a3da887e6 100644
--- a/tests/skills/release_testing_fakes.py
+++ b/tests/skills/release_testing_fakes.py
@@ -323,7 +323,6 @@ sys.exit(0 if " CHECKED_OK " in line else 1)
 """
 
 PREPARE_COMPLETE = (
-    "prepared: assignee @kim-login\n"
     "prepared: field Complexity Complex\n"
     "prepared: field Priority High\n"
     "prepared: Status Backlog\n"
diff --git a/tests/skills/test_release_testing_file_tests.py b/tests/skills/test_release_testing_file_tests.py
index c9709dc74..9ee7628f2 100644
[trimmed: 1058 lines copied from .dev/tasks/done/TASK-WF-issue1471Release-20261219-152655/artifacts/retries/T4/prompt-1-1.md lines 31-1088]
+    assert "--no-assign" in call and [a for a in call if a.startswith("--ass")] == []
     assert_open_writes_at_most_the_parent(repo, 0)
     flat = [" ".join(c) for c in repo.gh.calls()]
     assert not any("git/ref/heads" in c for c in flat)  # check not run
-    assert not any("collaborators" in c for c in flat)
+    assert not any("collaborators" in c for c in flat)  # no collaborator is looked up
 
 
 def test_open_finishes_a_parent_whose_first_settings_pass_failed(
@@ -1255,7 +378,7 @@ def test_open_finishes_a_parent_whose_first_settings_pass_failed(
 ) -> None:
     arm(repo)
     prep.reply(
-        "prepared: assignee @kim-login\n"
+        "prepared: Status Backlog\n"
         "not set: Iteration current: no iteration covers today\n"
         "prepare: partial\n"
     )
[trimmed: 135 lines copied from .dev/tasks/done/TASK-WF-issue1471Release-20261219-152655/artifacts/retries/T4/prompt-1-1.md lines 1098-1232]
@@ -1477,7 +530,7 @@ def test_an_installed_helper_without_the_new_flags_is_an_unset(
     prep.reply(
         "",
         "usage: issue_prepare.py [-h] --repo REPO\n"
-        "issue_prepare.py: error: unrecognized arguments: --assignee kim-login\n",
+        "issue_prepare.py: error: unrecognized arguments: --iteration current\n",
         2,
     )
     res = run_open(repo)
@@ -1494,23 +547,23 @@ def test_an_installed_helper_without_the_new_flags_is_an_unset(
     [
         # a not set line is an UNSET even when the helper ends complete and exits 0
         (
-            "prepared: assignee @kim-login\nnot set: field Priority: write denied\n"
+            "prepared: Status Backlog\nnot set: field Priority: write denied\n"
             "prepare: complete\n",
             0,
             ["UNSET parent field Priority: write denied"],
         ),
         # partial with the lines that say what failed: one UNSET each, no extra line
         (
-            "not set: Project: project not resolved\nnot set: assignee: assignee_refused\n"
+            "not set: Project: project not resolved\nnot set: Status: status_refused\n"
             "prepare: partial\n",
             0,
             [
                 "UNSET parent Project: project not resolved",
-                "UNSET parent assignee: assignee_refused",
+                "UNSET parent Status: status_refused",
             ],
         ),
         # partial with no not set line: still an UNSET
-        ("prepared: assignee @kim-login\nprepare: partial\n", 0, ["settings"]),
+        ("prepared: Status Backlog\nprepare: partial\n", 0, ["settings"]),
         ("prepare: failed\n", 1, ["settings"]),
         ("", 0, ["settings"]),
         ("prepare: complete\nnote: something\n", 0, ["settings"]),  # not the last line
@@ -1552,7 +605,7 @@ def test_helper_text_never_forges_a_line_or_carries_a_control_character(
 ) -> None:
     arm(repo)
     prep.reply(
-        "not set: assignee: a\x1b[31mb\rPARENT 1 X=zz state=open\n"
+        "not set: Status: a\x1b[31mb\rPARENT 1 X=zz state=open\n"
         "prepare: partial\n"
         "x" * 500,
         "",
[trimmed: 150 lines copied from .dev/tasks/done/TASK-WF-issue1471Release-20261219-152655/artifacts/retries/T4/prompt-1-1.md lines 1233-1382]
@@ -2391,7 +1393,7 @@ issue = args[args.index("--issue") + 1]
 with open(os.environ["SEL_CALLS"], "a", encoding="utf-8") as fh:
     fh.write(issue + "\n")
 out, code, err = json.loads(os.environ["SEL_BAD"]).get(
-    issue, ["prepared: assignee @x\nprepare: complete\n", 0, ""]
+    issue, ["prepared: Status Backlog\nprepare: complete\n", 0, ""]
 )
 sys.stdout.write(out)
 sys.stderr.write(err)
@@ -2420,7 +1422,7 @@ def selective_prepare(repo: ScratchRepo, bad: dict[int, tuple[str, int, str]]) -
     [
         (
             (
-                "prepared: assignee @x\n"
+                "prepared: Status Backlog\n"
                 "not set: Iteration current: no iteration covers today\n"
                 "prepare: partial\n",
                 0,
@@ -2430,7 +1432,7 @@ def selective_prepare(repo: ScratchRepo, bad: dict[int, tuple[str, int, str]]) -
         ),
         (("prepare: partial\n", 0, ""), "UNSET G02 #103 settings: "),
         (
-            ("", 2, "unrecognized arguments: --assignee x\n"),
+            ("", 2, "unrecognized arguments: --iteration x\n"),
             "UNSET G02 #103 settings: ",
         ),
     ],
@@ -2531,45 +1533,7 @@ def test_rows_a_failed_view_is_an_unset_for_type_label_and_body(
     assert len(row_lines(res, "SET")) == 4
 
 
-# -- no_assignees, human rows, safety ---------------------------------------------------------
-
-
[trimmed: 36 lines copied from .dev/tasks/done/TASK-WF-issue1471Release-20261219-152655/artifacts/retries/T4/prompt-1-1.md lines 1387-1422]
+# -- human rows, safety ---------------------------------------------------------
 
 
 HUMAN_STEPS = """covers: cmd:person
[trimmed: 98 lines copied from .dev/tasks/done/TASK-WF-issue1471Release-20261219-152655/artifacts/retries/T4/prompt-1-1.md lines 1428-1525]
@@ -3034,7 +1930,7 @@ def test_rows_helper_and_gh_text_never_forge_a_line(
         repo,
         {
             nums["G01"]: (
-                "not set: assignee: a\x1b[31mb\rFILED G09 #1\n"
+                "not set: Status: a\x1b[31mb\rFILED G09 #1\n"
                 "ROWS filed=0 exists=0 orphan=0 unset=0\n" + "x" * 500,
                 0,
                 "",
[trimmed: 100 lines copied from .dev/tasks/done/TASK-WF-issue1471Release-20261219-152655/artifacts/retries/T4/prompt-1-1.md lines 1526-1625]
index d890af3c0..6fbd21ae2 100644
--- a/tests/skills/test_release_testing_templates.py
+++ b/tests/skills/test_release_testing_templates.py
@@ -190,7 +190,7 @@ def test_key_check_fails_when_next_is_removed_or_not_last(damage, tmp_path):
 
 
 # ---------------------------------------------------------------------------
-# The stubs of the files the session writes: evidence, assignees, waiver
+# The stubs of the files the session writes: evidence, waiver
 # ---------------------------------------------------------------------------
 
 from tests.skills.release_testing_fakes import BASH, GIT, JQ  # noqa: E402
@@ -202,7 +202,7 @@ from tests.skills.test_release_testing_record import (  # noqa: E402,F401
 )
 
 RECORD_SH = TEMPLATES.parent / "scripts" / "record.sh"
-STUBS = ("evidence.md", "assignees.md", "waiver.md")
+STUBS = ("evidence.md", "waiver.md")
 SLOT = re.compile(r"\{\{(\w+)\}\}")
 # Waiver first line, as the jq capture of record.sh (read_waivers) reads it.
 WAIVE_LINE = re.compile(
@@ -299,14 +299,7 @@ def test_record_result_refuses_the_evidence_stub_with_its_slots_unfilled(repo):
     assert res.code == 1 and res.line.startswith("REFUSE bad_form: "), res.stdout
 
 
-def test_the_assignees_and_waiver_stubs_fill_to_the_lines_the_scripts_read():
-    lines = fill(
-        stub_block("assignees.md"),
-        {"LOGIN": "relu", "ROW_ID": "G01", "LOGIN_OR_DASH": "-"},
-    )
-    assert re.fullmatch(r"parent [^ -]\S*", lines[0]) and re.fullmatch(
-        r"[A-Z][0-9A-Za-z]* \S+", lines[1]
-    )
+def test_the_waiver_stub_fills_to_the_line_the_scripts_read():
     values = {
         "ROW_IDS": "G03,G05",
         "HEAD": H1,
```

Delta diff from the previous reviewed tree (empty on the first review): the fix only reworded the stray uses of the word and one comment; the full diff above already holds them
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B1 ac=T4.AC2 at=tests/skills/test_release_testing_file_tests.py:381 anchor="The word `assignee` appears in those files only in the `--no-assign` flag and in the one new test." chk=y,n,n,n family=assignee-word-left fix=reword the stray uses first=start origin=new: the word is still present in about 14 places
F1.2 sev=blocking trigger=B1 ac=T4.AC2 at=tests/skills/test_release_testing_templates.py:193 anchor="# The stubs of the files the session writes: evidence, assignees, waiver" chk=y,n,n,n family=assignee-word-left fix=change the comment first=start origin=new: stale comment
Saved-probe re-check hit locations (may be empty): the probe 'grep -n -i -e assignee' over the three test files and the fakes now hits only tests/skills/test_release_testing_file_tests.py:808 (the one new test)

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
