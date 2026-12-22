e5e5abb5747b5a12af7f1c156b84d8a5259ebd63
Review one task for spec compliance.

Task brief: 
## Task 4: Add the two-reply regression and the merge cases to the shortlist test file

Covers: REQ-1051002

Depends on: Task 1, Task 3

In `tests/skills/test_issue_build_shortlist.py` add, after the dropped-recommendation test that ends at line 299, tests using the helpers `_part` (line 211) and `_row` (line 218); the file already loads both `merge` and `check`.

Acceptance criteria:
- T4.AC1: The two-reply regression (REQ-1051002) merges reply 1 (rules #2 Overlap) and reply 2 (rules #3 Related), both recommending `comment on #2 instead`, and asserts that the merge's own problem list is empty, exactly one recommendation line, and that the line is `comment on #2 instead (recommended by 2 replies)`, without calling `check.problems_of` (M1); it fails against the code before Task 3.
- T4.AC2: A test with three replies asserts `(recommended by 3 replies)`; a test with one reply repeating its line asserts the bare line; a test with two Overlaps that each recommend their own comment asserts two bare lines; a test with `post with the overlap stated` from two replies asserts one bare line.
- T4.AC3: A parametrised test over the shapes bare, `- `, backtick, bold and trailing reason asserts the merge counts them as one phrase across two replies, and that the validator refuses the same line exactly when the reply rules the target as Related (the parity of the two scripts).
- T4.AC4: A test asserts two identical complete replies that carry a recommendation still give `merge: issue #2 has two rulings` and empty text.
- T4.AC5: A test asserts a comment target ruled Overlap in another reply is counted and not rejected by the merge, and that `check.problems_of` refuses the unbound reply for its own group.
- T4.AC6: A command-line test writes a shortlist file and the two reply files of the annotated-line fixture (M1) into `tmp_path`, calls `merge.main([...])` with `--shortlist`, `--out` and the two parts, asserts exit code 0, that the written file holds the annotated line, and that `check.problems_of` of the written text returns no problem.
- T4.AC7: `uv run pytest tests/skills/test_issue_build_shortlist.py` passes and `make lint` passes.

Global constraints: 
- Change only these files: `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `tests/skills/test_issue_build_shortlist.py` and `tests/skills/test_issue_post_guards.py`. Do not touch `src/superclaude/skills/sc-issue-protocol/templates/related-issues.md`, `src/superclaude/agents/issue-judge-t2.md`, `tests/skills/test_worker_contract.py` or any quote-retention behaviour (that is issue 1080).
- Owner ruling (issue 1051, 2026-12-20): two comment recommendations that name one existing issue count once, lead to one comment there, and the second agreement is recorded. The merge keeps its refusal of two identical complete replies and never rejects a comment target that another reply ruled; only the validator binds a comment line to its own reply.
- In `src/superclaude/skills/sc-issue-protocol/refs/create.md` edit only line 34 (Wave 1b paragraph) and line 109 (Contradiction prompt rule paragraph). Leave byte-identical every paragraph that contains the text `gh api` (lines 9, 20, 22, 115, 121 and 122): `tests/skills/test_worker_contract.py` pins such paragraphs by exact text.
- The annotation text is plain ASCII with no dash character: `(recommended by <N> replies)`, written only when N is above 1 on a `comment on #<M> instead` line. A single reply keeps the bare phrase, and `post with the overlap stated` stays bare and deduplicated, so the single-reply assertions of the existing tests keep passing.
- Never stage or commit anything under `.claude/`; run `make sync-dev` before `make verify-sync` and edit only the `src/` side.

Start sha: e5e5abb5747b5a12af7f1c156b84d8a5259ebd63
Diff against the start snapshot: 
diff --git a/tests/skills/test_issue_build_shortlist.py b/tests/skills/test_issue_build_shortlist.py
index 854cdaa76..1982882ad 100644
--- a/tests/skills/test_issue_build_shortlist.py
+++ b/tests/skills/test_issue_build_shortlist.py
@@ -299,6 +299,128 @@ def test_a_recommendation_outside_the_two_phrases_is_dropped(recommendation):
     ]
 
 
+# --- a repeated comment recommendation is counted, not collapsed (issue 1051) ----------
+
+UNBOUND = "the comment recommendation has no completed Overlap ruling for that issue"
+COMMENT = "comment on #2 instead"
+
+
+def _recommendation_lines(text):
+    section = text.split("## Recommendation")[1].split("## Dependencies")[0]
+    return [line for line in section.splitlines() if line.strip()]
+
+
+def test_two_replies_that_name_one_comment_target_are_one_counted_recommendation():
+    """The two-reply regression: reply 1 rules #2 Overlap, reply 2 rules #3 Related and
+    both recommend a comment on #2. The merge keeps one line and records both replies.
+    The merged text of this Related fixture is not re-validated here: the merge drops a
+    Related quote and the validator wants one (issue 1080)."""
+    parts = [_part(_row(2, "Overlap"), COMMENT), _part(_row(3), COMMENT)]
+    problems, text = merge.merge([2, 3], parts)
+    assert problems == []
+    assert _recommendation_lines(text) == [f"{COMMENT} (recommended by 2 replies)"]
+
+
+def test_the_number_of_replies_counts_each_reply_once_and_each_target_apart():
+    three = [
+        _part(_row(2, "Overlap"), COMMENT),
+        _part(_row(3), COMMENT),
+        _part(_row(4), COMMENT),
+    ]
+    assert _recommendation_lines(merge.merge([2, 3, 4], three)[1]) == [
+        f"{COMMENT} (recommended by 3 replies)"
+    ]
+    repeated = _part(_row(2, "Overlap"), f"{COMMENT}\n{COMMENT}, because x")
+    assert _recommendation_lines(merge.merge([2], [repeated])[1]) == [COMMENT]
+    own = [
+        _part(_row(2, "Overlap"), COMMENT),
+        _part(_row(3, "Overlap"), "comment on #3 instead"),
+    ]
+    assert _recommendation_lines(merge.merge([2, 3], own)[1]) == [
+        COMMENT,
+        "comment on #3 instead",
+    ]
+    post = "post with the overlap stated, because x"
+    twice = [_part(_row(2, "Overlap"), post), _part(_row(3, "Overlap"), post)]
+    assert _recommendation_lines(merge.merge([2, 3], twice)[1]) == [
+        "post with the overlap stated"
+    ]
+
+
+@pytest.mark.parametrize(
+    "shape",
+    [
+        COMMENT,
+        f"{COMMENT}, because the rules are the same",
+        f"- {COMMENT}",
+        f"`{COMMENT}`",
+        f"**{COMMENT}**",
+    ],
+)
+def test_every_line_shape_counts_as_one_phrase_and_the_validator_agrees(shape):
+    """The parity of the two scripts: the merge counts the shape across two replies, and
+    the validator refuses it exactly in the reply that does not rule #2 Overlap."""
+    ruled, unruled = _part(_row(2, "Overlap"), shape), _part(_row(3), shape)
+    problems, text = merge.merge([2, 3], [ruled, unruled])
+    assert problems == []
+    assert _recommendation_lines(text) == [f"{COMMENT} (recommended by 2 replies)"]
+    assert check.problems_of(ruled) == []
+    assert [reason for _, reason in check.problems_of(unruled)] == [UNBOUND]
+
+
+@pytest.mark.parametrize(
+    "line",
+    [
+        "Comment on #2 instead",
+        "do not comment on #2 instead",
+        "comment on #<M> instead",
+    ],
+)
+def test_a_line_the_merge_drops_is_not_refused_by_the_validator(line):
+    parts = [_part(_row(2, "Overlap")), _part(_row(3), line)]
+    problems, text = merge.merge([2, 3], parts)
+    assert problems == [] and _recommendation_lines(text) == ["None"]
+    assert check.problems_of(parts[1]) == []
+
+
+def test_two_identical_complete_replies_with_a_recommendation_are_still_refused():
+    reply = _part(_row(2, "Overlap"), COMMENT)
+    problems, text = merge.merge([2], [reply, reply])
+    assert problems == ["merge: issue #2 has two rulings"] and text == ""
+
+
+def test_a_comment_target_ruled_in_another_reply_is_not_rejected_by_the_merge():
+    """Only the validator binds a comment to a ruling of its own reply."""
+    unbound, ruled = _part(_row(3), COMMENT), _part(_row(2, "Overlap"))
+    problems, text = merge.merge([2, 3], [unbound, ruled])
+    assert problems == [] and _recommendation_lines(text) == [COMMENT]
+    assert [reason for _, reason in check.problems_of(unbound, {3})] == [UNBOUND]
+    assert [reason for _, reason in check.problems_of(unbound)] == [UNBOUND]
+
+
+def test_the_merge_command_line_writes_the_annotated_line_and_it_revalidates(tmp_path):
+    """The annotated-line fixture: reply 2 rules #3 Duplicate, which keeps its quotes, so
+    the written file passes the validator."""
+    records = [{"number": 2, "id": 1, "state": "OPEN"}]
+    records.append({"number": 3, "id": 2, "state": "OPEN"})
+    (tmp_path / "shortlist.json").write_text(json.dumps(records), encoding="utf-8")
+    replies = [
+        _part(_row(2, "Overlap"), COMMENT),
+        _part(_row(3, "Duplicate"), COMMENT),
+    ]
+    paths = []
+    for k, reply in enumerate(replies, 1):
+        path = tmp_path / f"related-{k}.md"
+        path.write_text(reply, encoding="utf-8")
+        paths.append(str(path))
+    out = tmp_path / "related-issues.md"
+    args = ["--shortlist", str(tmp_path / "shortlist.json"), "--out", str(out), *paths]
+    assert merge.main(args) == 0
+    text = out.read_text(encoding="utf-8")
+    assert _recommendation_lines(text) == [f"{COMMENT} (recommended by 2 replies)"]
+    assert check.problems_of(text) == []
+
+
 @pytest.mark.parametrize(
     "dependency",
     [

Codegraph context:
index_state: fresh
checked_at: 2026-12-21T01:09:20Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1051
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1051
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: this task adds tests only and changes no definition. The new tests exercise `merge` (src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py, Task 3) and `problems_of` and `main` of validate_related_issues.py (Task 1); the helpers `_part` and `_row` of the test file are unchanged. Saved check outputs by the implementer, for AC checks that name a result: ./artifacts/t4-test.log (the file passes) and ./artifacts/t4-mutation.log (the same tests run against the merge script as it was at HEAD, before Task 3: 8 failed); verify against the test code, do not trust them.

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
