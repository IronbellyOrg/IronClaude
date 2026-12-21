485028512500de6176b975542e41e43266e2c24b
Review one task for spec compliance.

Task brief: (Task 2 of the plan at .dev/tasks/to-do/TASK-WF-acceptTheIssuePi-20261219-202122/TASK-WF-acceptTheIssuePi-20261219-202122.md; AC ids T2.AC1 to T2.AC4 are its four Acceptance criteria bullets in order)
## Task 2: Make `COMMENTS_JQ` accept the same texts as the parser

Depends on: Task 1

Edit `src/superclaude/cli/issue_pipeline/reads.py` lines 44 to 59. In `COMMENTS_JQ` bind the trimmed body once, for example `($b | sub("\\A[ \\t\\r\\n]+"; "") | sub("[ \\t\\r\\n]+\\z"; "")) as $t` (the string is a raw f-string, so keep the backslash doubling the file already uses), and use `$t` in place of `$b` for `$long`, for the short test and for the `split(" ")[1]` and `split("=")[1]` captures of the record id and hash. Change `_LONG_LINE` (line 45) to start with `\\A(?i:approved) ` and keep `{_RECORD_ID}`, ` plan-sha256=[0-9a-f]{{64}}` and `\\z` as they are. Replace `$b == "approved"` at lines 53 and 54 with `($t | test("\\A(?i:approved)\\z"))`. Leave `_MARKER` and the plan-marker fields on `$b`, and leave `_comment_fact` unchanged: it re-validates `approval_record_id` with `_RECORD_ID_RE` and `approval_hash` with `_HASH_RE`, which are lower-case only, so the captured values stay exact. Update the module docstring (lines 1 to 16) only where it says the body matches "an approval form" if it implies exact text; the gojq note there still holds because `(?i:...)`, `\A` and `\z` work in both jq and gojq.

Update `tests/issue_pipeline/test_reads.py` `test_matches_approval_line_only_for_the_two_exact_forms` (lines 126 to 145): rename it to say "the two forms", and change the body list so that `"approved"`, `"Approved"`, `"APPROVED"`, `" approved\n"`, `"approved "`, `"\tApproved\r\n"` and `LONG` project as `approval_form` `"short"` or `"long"` with `matches_approval_line` true. Add `"Approved " + RID + " plan-sha256=" + H` and `"  " + LONG + "\n"` as long forms whose `approval_record_id` equals `RID` and `approval_hash` equals `H`. Keep false: `"> approved"`, `f"> {LONG}"`, `"I approved this"`, `LONG + " x"`, `"approved, thanks"`, `"not approved"`, the long form with `H.upper()` as the hash, the long form with `RID.upper()`, and `None`. Assert the position of every row explicitly, not by a count of `False`.

Reword `src/superclaude/cli/issue_pipeline/stage_predicates.py` docstring line 23 from "the whole comment is ``approved`` or the long form" to say the whole comment, after surrounding whitespace is trimmed, is ``approved`` in any letter case or the long form; change no code in that file.

Acceptance criteria:
- `project(["Approved"])`, `project(["APPROVED"])` and `project([" approved\n"])` each give `matches_approval_line` true and `approval_form` `"short"`; `project(["Approved " + RID + " plan-sha256=" + H])` and the same text with surrounding whitespace give `approval_form` `"long"` with the exact `RID` and `H`.
- `approved, thanks`, `not approved` and the long form with an upper-case hash give `matches_approval_line` false and `approval_form` null; the projection output still has no `body` key.
- `uv run pytest tests/issue_pipeline -v` passes (jq is installed at `/usr/bin/jq`), `make lint` passes, and after `make sync-dev` the command `make verify-sync` reports no difference.
- `git diff --stat` lists only `approval_line.py`, `reads.py`, `stage_predicates.py`, `tests/issue_pipeline/test_approval_line.py` and `tests/issue_pipeline/test_reads.py` outside `.dev/tasks`, and `git status` shows nothing staged under `.claude/`.

Global constraints:
## Constraints

- Only the word `approved` loses its letter-case rule, and only spaces, tabs, carriage returns and line breaks are trimmed from both ends. The record id (`ap-<issue>-plan-<12 lower-case hex>`) and the 64-hex plan hash still match exactly, so an upper-case hash does not count.
- The comment must still be the whole text after trimming: `approved, thanks` and `not approved` do not count.
- The approver, after-the-plan-reply and unedited rules in `src/superclaude/cli/issue_pipeline/stage_predicates.py` keep their logic; only its docstring line 23 is reworded.
- Do not change anything outside `src/superclaude/cli/issue_pipeline/approval_line.py`, `src/superclaude/cli/issue_pipeline/reads.py`, the one docstring line in `stage_predicates.py`, and the two test files `tests/issue_pipeline/test_approval_line.py` and `tests/issue_pipeline/test_reads.py`.


Start sha: 485028512500de6176b975542e41e43266e2c24b

Diff against the start snapshot:
```diff
diff --git a/src/superclaude/cli/issue_pipeline/reads.py b/src/superclaude/cli/issue_pipeline/reads.py
index e0e185676..3211f1d37 100644
--- a/src/superclaude/cli/issue_pipeline/reads.py
+++ b/src/superclaude/cli/issue_pipeline/reads.py
@@ -42,18 +42,26 @@ from superclaude.cli.issue_watch.runner import Runner
 from .stage_predicates import CommentFact, PlanMarker
 
 _RECORD_ID = r"ap-[1-9][0-9]*-plan-[0-9a-f]{12}"
-_LONG_LINE = rf"\\Aapproved {_RECORD_ID} plan-sha256=[0-9a-f]{{64}}\\z"
+# Spaces, tabs and line breaks at either end are ignored and the word `approved` is
+# matched in any letter case (the same rule as approval_line.parse); the record id
+# and the hash stay exact. These are raw strings: the doubled backslashes are the jq
+# string escapes of the program text.
+_TRIM_JQ = r'($b | sub("\\A[ \\t\\r\\n]+"; "") | sub("[ \\t\\r\\n]+\\z"; "")) as $t'
+_SHORT_LINE = r"\\A(?i:approved)\\z"
+_LONG_LINE = rf"\\A(?i:approved) {_RECORD_ID} plan-sha256=[0-9a-f]{{64}}\\z"
 _MARKER = rf"<!-- sc:stage:plan id={_RECORD_ID} plan=[0-9a-f]{{64}} -->"
 
 COMMENTS_JQ = (
     '[.[] | (.body // "") as $b'
-    f' | ($b | test("{_LONG_LINE}")) as $long'
+    f" | {_TRIM_JQ}"
+    f' | ($t | test("{_SHORT_LINE}")) as $short'
+    f' | ($t | test("{_LONG_LINE}")) as $long'
     f' | ([$b | scan("{_MARKER}")] | first) as $m'
     " | {id, login: .user.login, user_id: .user.id, user_type: .user.type, created_at,"
-    ' matches_approval_line: ($b == "approved" or $long),'
-    ' approval_form: (if $b == "approved" then "short" elif $long then "long" else null end),'
-    ' approval_record_id: (if $long then ($b | split(" ")[1]) else null end),'
-    ' approval_hash: (if $long then ($b | split("=")[1]) else null end),'
+    " matches_approval_line: ($short or $long),"
+    ' approval_form: (if $short then "short" elif $long then "long" else null end),'
+    ' approval_record_id: (if $long then ($t | split(" ")[1]) else null end),'
+    ' approval_hash: (if $long then ($t | split("=")[1]) else null end),'
     ' plan_marker_record_id: (if $m then ($m | split(" ")[2] | ltrimstr("id=")) else null end),'
     ' plan_marker_hash: (if $m then ($m | split(" ")[3] | ltrimstr("plan=")) else null end)}]'
 )
diff --git a/src/superclaude/cli/issue_pipeline/stage_predicates.py b/src/superclaude/cli/issue_pipeline/stage_predicates.py
index 4c99f4bf7..c850e6bda 100644
--- a/src/superclaude/cli/issue_pipeline/stage_predicates.py
+++ b/src/superclaude/cli/issue_pipeline/stage_predicates.py
@@ -20,7 +20,8 @@ Rules, written once:
 * Label channel (the approval, as the label-shaped value): applied after the plan reply,
   still applied, the actor is a ``User`` (not a bot) and is listed in the approvers file
   (by id); an assignee who is not listed does not approve.
-* Comment channel: the whole comment is ``approved`` or the long form; its author is a
+* Comment channel: the whole comment, once spaces, tabs and line breaks at its ends are
+  ignored, is ``approved`` in any letter case or the long form; its author is a
   listed approver (by id) and a ``User``; every other commenter is ignored (the
   repository is public); created after the latest plan reply; never edited; a long form
   carries the latest plan reply's record id and hash; the short form binds by position.
diff --git a/tests/issue_pipeline/test_reads.py b/tests/issue_pipeline/test_reads.py
index 68ba26b72..f91d4370b 100644
--- a/tests/issue_pipeline/test_reads.py
+++ b/tests/issue_pipeline/test_reads.py
@@ -123,26 +123,52 @@ def test_projection_over_the_recorded_comments_has_every_field_with_its_type() -
 # --- the exact forms -----------------------------------------------------------
 
 
-def test_matches_approval_line_only_for_the_two_exact_forms() -> None:
-    bodies = [
+def test_matches_approval_line_for_the_two_forms_in_any_case_and_trimmed() -> None:
+    short = [
         "approved",
-        LONG,
+        "Approved",
+        "APPROVED",
+        " approved\n",
         "approved\n",
         "approved ",
         " approved",
+        "\tApproved\r\n",
+    ]
+    long_ = [
+        LONG,
+        LONG.replace("approved", "Approved", 1),
+        LONG.replace("approved", "APPROVED", 1),
+        LONG + "\n",
+        "  " + LONG.replace("approved", "Approved", 1) + "\r\n",
+    ]
+    no = [
         "> approved",
         f"> {LONG}",
         "I approved this",
-        LONG + "\n",
+        "approved, thanks",
+        "not approved",
+        "approved\napproved",
         LONG + " x",
-        "Approved",
+        LONG.replace(H, H.upper()),  # the hash stays lower-case hex
+        LONG.replace(RID, RID.upper()),
+        LONG.replace("plan-sha256", "Plan-sha256"),
+        "",
+        "  \n",
         None,
     ]
-    rows = project(bodies)
-    assert [r["matches_approval_line"] for r in rows] == [True, True] + [False] * 10
-    assert rows[0]["approval_form"] == "short" and rows[1]["approval_form"] == "long"
-    assert rows[1]["approval_record_id"] == RID and rows[1]["approval_hash"] == H
-    assert all(r["approval_record_id"] is None for i, r in enumerate(rows) if i != 1)
+    rows = project(short + long_ + no)
+    n_short, n_long = len(short), len(long_)
+    assert all(r["matches_approval_line"] for r in rows[: n_short + n_long])
+    assert not any(r["matches_approval_line"] for r in rows[n_short + n_long :])
+    assert [r["approval_form"] for r in rows] == (
+        ["short"] * n_short + ["long"] * n_long + [None] * len(no)
+    )
+    for row in rows[n_short : n_short + n_long]:
+        assert row["approval_record_id"] == RID and row["approval_hash"] == H
+    assert all(
+        r["approval_record_id"] is None and r["approval_hash"] is None
+        for r in rows[:n_short] + rows[n_short + n_long :]
+    )
 
 
 def test_the_plan_marker_is_read_with_its_hash() -> None:
diff --git a/tests/issue_pipeline/test_stage_predicates.py b/tests/issue_pipeline/test_stage_predicates.py
index a9130f738..ea9b44a6c 100644
--- a/tests/issue_pipeline/test_stage_predicates.py
+++ b/tests/issue_pipeline/test_stage_predicates.py
@@ -541,21 +541,29 @@ def test_deleting_an_approving_comment_is_not_a_revocation() -> None:
 @pytest.mark.parametrize(
     "text",
     [
-        "approved ",
-        " approved",
-        "approved\n",
-        "Approved",
         "approved.",
         "> approved",
         "I approved",
+        "approved, thanks",
+        "not approved",
     ],
 )
-def test_comment_text_that_is_not_exactly_an_approval_form_never_approves(
+def test_comment_text_that_is_not_an_approval_form_never_approves(
     text: str,
 ) -> None:
     assert not run([plan_reply(10, 0), approving(11, 2, text)]).comment.accepted
 
 
+@pytest.mark.parametrize(
+    "text",
+    ["approved ", " approved", "approved\n", " approved\n", "Approved", "APPROVED"],
+)
+def test_the_short_form_in_any_case_with_surrounding_whitespace_approves(
+    text: str,
+) -> None:
+    assert run([plan_reply(10, 0), approving(11, 2, text)]).comment.accepted
+
+
 # --- Status move and host-login flags ------------------------------------------
 
 
```
Codegraph context: index_state: fresh, checked_at: 2026-12-19T20:24:21Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/approval-case, projectPath: /home/coder/workspaces/worktrees/IronClaude/approval-case. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: the symbols COMMENTS_JQ and argv_comments_projected have their dependents in reads.py (_comment_fact) and tests/issue_pipeline (checked on the Grep floor); approval_line.parse is used by tests/issue_pipeline/test_stage_predicates.py (approving helper), which this diff updates. Logs of the checks run for this task: ./artifacts/t2-test.log (1206 passed), ./artifacts/t2-lint.log, ./artifacts/t2-verify.log under .dev/tasks/to-do/TASK-WF-acceptTheIssuePi-20261219-202122.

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
