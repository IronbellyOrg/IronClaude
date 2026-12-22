12b99865f5b18c15315fba1513cc3fd0aa2ffb9e
Review one task for spec compliance.

Task brief: 
## Task 2: Add the validator binding tests to the post-guard test file

Covers: REQ-1051003

Depends on: Task 1

In `tests/skills/test_issue_post_guards.py` change the helper `_reply` (line 377, signature `_reply(rows, dependencies="None")`) to take an optional `recommendation="None"` argument and write it under `## Recommendation` in place of the fixed `None` line; every existing caller keeps its behaviour. Add the tests below after the dependency tests that end at line 441, using `_row` (line 395) and `_reasons` (line 399).

Acceptance criteria:
- T2.AC1: A test shows a comment on a ruled Overlap of the same reply is accepted, with and without `members`, for the shapes bare, trailing reason, bullet, backtick and bold.
- T2.AC2: A parametrised test shows a comment on an issue ruled Related, Blocks, Blocked by, Duplicate or None, and on an issue the reply does not rule, is refused with `["the comment recommendation has no completed Overlap ruling for that issue"]`, with and without `members`.
- T2.AC3: A test shows two unbound comment lines in one reply give two reasons, and one bound plus one unbound line give one reason.
- T2.AC4: A test shows the ignored lines (`None`, `post with the overlap stated`, `Comment on #702 instead`, `comment on #<M> instead`, `do not comment on #702 instead` and an empty Recommendation section) give no reason, and that `comment on #7020 instead` binds to #7020.
- T2.AC5: A test shows a `comment on #702 instead` line under a `### x` heading, with #702 not ruled Overlap, gives no reason (R2:M3).
- T2.AC6: A command-line test writes a reply file, a group file and a description file into `tmp_path`, calls `check.main([...])` with `--file`, `--group` and `--description` (as the existing test at line 282 does), and asserts exit code 1 and the printed line `line <n>: the comment recommendation has no completed Overlap ruling for that issue` for an unbound reply, and exit code 0 for a bound one; the printed output holds no file text.
- T2.AC7: A test of one whole reply, built with `_reply` and `_row`, rules #2 Overlap, #3 Related and #5 Blocks, has the recommendation `comment on #2 instead`, the dependency line `Blocks #5` and a trailing `None`-style comment, and gives no problem (exit 0); the same reply with the recommendation `comment on #3 instead` gives exit 1 with exactly one reason, `the comment recommendation has no completed Overlap ruling for that issue` (M2).
- T2.AC8: Each new refusal test fails when the check of Task 1 is removed, and `uv run pytest tests/skills/test_issue_post_guards.py` passes.

Global constraints: 
- Change only these files: `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py`, `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `tests/skills/test_issue_build_shortlist.py` and `tests/skills/test_issue_post_guards.py`. Do not touch `src/superclaude/skills/sc-issue-protocol/templates/related-issues.md`, `src/superclaude/agents/issue-judge-t2.md`, `tests/skills/test_worker_contract.py` or any quote-retention behaviour (that is issue 1080).
- Owner ruling (issue 1051, 2026-12-20): two comment recommendations that name one existing issue count once, lead to one comment there, and the second agreement is recorded. The merge keeps its refusal of two identical complete replies and never rejects a comment target that another reply ruled; only the validator binds a comment line to its own reply.
- In `src/superclaude/skills/sc-issue-protocol/refs/create.md` edit only line 34 (Wave 1b paragraph) and line 109 (Contradiction prompt rule paragraph). Leave byte-identical every paragraph that contains the text `gh api` (lines 9, 20, 22, 115, 121 and 122): `tests/skills/test_worker_contract.py` pins such paragraphs by exact text.
- The annotation text is plain ASCII with no dash character: `(recommended by <N> replies)`, written only when N is above 1 on a `comment on #<M> instead` line. A single reply keeps the bare phrase, and `post with the overlap stated` stays bare and deduplicated, so the single-reply assertions of the existing tests keep passing.
- Never stage or commit anything under `.claude/`; run `make sync-dev` before `make verify-sync` and edit only the `src/` side.

Start sha: 12b99865f5b18c15315fba1513cc3fd0aa2ffb9e
Diff against the start snapshot: 
diff --git a/tests/skills/test_issue_post_guards.py b/tests/skills/test_issue_post_guards.py
index 26293eca0..aedace197 100644
--- a/tests/skills/test_issue_post_guards.py
+++ b/tests/skills/test_issue_post_guards.py
@@ -374,7 +374,7 @@ def test_a_scanner_with_no_patterns_would_pass_a_secret(tmp_path, capsys, monkey
 # --- the dependency section and repeated rulings -------------------------------------
 
 
-def _reply(rows: str, dependencies: str = "None") -> str:
+def _reply(rows: str, dependencies: str = "None", recommendation: str = "None") -> str:
     return f"""# Related issues
 
 ## Rulings
@@ -384,7 +384,7 @@ def _reply(rows: str, dependencies: str = "None") -> str:
 {rows}
 ## Recommendation
 
-None
+{recommendation}
 
 ## Dependencies
 
@@ -439,3 +439,163 @@ def test_a_second_ruling_for_the_same_issue_is_refused():
     assert _reasons(text, {702, 5}) == ["a second ruling about the same issue"]
     rows = _row(1) + _row(1) + _row(1) + "".join(_row(n) for n in range(2, 6))
     assert _reasons(_reply(rows)) == ["a second ruling about the same issue"] * 2
+
+
+# --- a comment recommendation binds to a ruling of the same reply (issue 1051) ---------
+
+UNBOUND = "the comment recommendation has no completed Overlap ruling for that issue"
+
+
+def _none_row(number):
+    return _row(number, "None", "", "")
+
+
+@pytest.mark.parametrize(
+    "line",
+    [
+        "comment on #702 instead",
+        "comment on #702 instead, because the rules are the same",
+        "- comment on #702 instead",
+        "`comment on #702 instead`",
+        "**comment on #702 instead**",
+    ],
+)
+def test_a_comment_on_an_overlap_ruled_by_the_same_reply_is_accepted(line):
+    text = _reply(_row(702, "Overlap"), recommendation=line)
+    assert _reasons(text) == []
+    assert _reasons(text, {702}) == []
+
+
+@pytest.mark.parametrize(
+    "kind", ["Related", "Blocks", "Blocked by", "Duplicate", "None"]
+)
+def test_a_comment_on_an_issue_ruled_otherwise_is_refused(kind):
+    row = _none_row(702) if kind == "None" else _row(702, kind)
+    text = _reply(row, recommendation="comment on #702 instead")
+    line = text.splitlines().index("comment on #702 instead") + 1
+    assert check.problems_of(text) == [(line, UNBOUND)]
+    assert _reasons(text, {702}) == [UNBOUND]
+
+
+def test_a_comment_on_an_issue_the_reply_does_not_rule_is_refused():
+    text = _reply(_row(703, "Overlap"), recommendation="comment on #702 instead")
+    assert _reasons(text) == [UNBOUND]
+    assert _reasons(text, {703}) == [UNBOUND]
+
+
+def test_each_unbound_comment_line_is_one_reason():
+    two = _reply(
+        _row(702, "Related"),
+        recommendation="comment on #702 instead\ncomment on #703 instead",
+    )
+    assert _reasons(two) == [UNBOUND, UNBOUND]
+    one = _reply(
+        _row(702, "Overlap"),
+        recommendation="comment on #702 instead\ncomment on #703 instead",
+    )
+    assert _reasons(one) == [UNBOUND]
+
+
+@pytest.mark.parametrize(
+    "line",
+    [
+        "None",
+        "post with the overlap stated",
+        "post with the overlap stated, because only the tag rules are new",
+        "Comment on #702 instead",
+        "comment on #<M> instead",
+        "do not comment on #702 instead",
+        "",
+    ],
+)
+def test_a_recommendation_line_the_merge_ignores_is_ignored(line):
+    text = _reply(_row(702, "Related"), recommendation=line)
+    assert _reasons(text) == []
+    assert _reasons(text, {702}) == []
+
+
+def test_a_comment_target_is_the_whole_number():
+    assert (
+        _reasons(
+            _reply(_row(7020, "Overlap"), recommendation="comment on #7020 instead")
+        )
+        == []
+    )
+    assert _reasons(
+        _reply(_row(702, "Overlap"), recommendation="comment on #7020 instead")
+    ) == [UNBOUND]
+    assert _reasons(
+        _reply(_row(7020, "Overlap"), recommendation="comment on #702 instead")
+    ) == [UNBOUND]
+
+
+def test_a_comment_line_under_an_unknown_heading_is_ignored_like_the_merge_does():
+    """R2:M3: the merge ends the recommendation section at any line that starts with #."""
+    under = _reply(
+        _row(702, "Related"), recommendation="### x\ncomment on #702 instead"
+    )
+    assert _reasons(under) == []
+    before = _reply(
+        _row(702, "Related"),
+        recommendation="comment on #702 instead\n### x\ncomment on #703 instead",
+    )
+    assert _reasons(before) == [UNBOUND]
+
+
+WHOLE_ROWS = _row(2, "Overlap") + _row(3) + _row(5, "Blocks")
+WHOLE_TAIL = "\nNone\n<!-- a trailing comment -->"
+
+
+def test_a_whole_reply_with_three_kinds_binds_the_comment_to_its_own_overlap(
+    tmp_path, capsys
+):
+    """The pair of the hardening proof: a bound comment passes, the same reply with the
+    comment on the Related issue gives exit 1 with exactly one reason."""
+    good = _reply(WHOLE_ROWS, "Blocks #5", "comment on #2 instead" + WHOLE_TAIL)
+    assert _reasons(good) == [] and _reasons(good, {2, 3, 5}) == []
+    assert _run(tmp_path, capsys, good) == (0, "related-issues check: ok\n")
+    bad = _reply(WHOLE_ROWS, "Blocks #5", "comment on #3 instead" + WHOLE_TAIL)
+    assert _reasons(bad) == [UNBOUND] and _reasons(bad, {2, 3, 5}) == [UNBOUND]
+    line = bad.splitlines().index("comment on #3 instead") + 1
+    assert _run(tmp_path, capsys, bad) == (
+        1,
+        f"related-issues check: 1 problem(s)\nline {line}: {UNBOUND}\n",
+    )
+
+
+def test_the_command_line_refuses_an_unbound_comment_and_prints_no_file_text(
+    tmp_path, capsys
+):
+    desc = tmp_path / "description.md"
+    desc.write_text(DESCRIPTION, encoding="utf-8")
+    group = tmp_path / "group-1.json"
+    group.write_text(
+        json.dumps(
+            [
+                {"number": n, "title": text.split("\n")[0], "body": text.split("\n")[1]}
+                for n, text in CANDIDATES.items()
+            ]
+        ),
+        encoding="utf-8",
+    )
+    sentence = "post with the overlap stated, because only the tag rules are new"
+    for line, code in (
+        ("comment on #438 instead, ZZMARK-secret-words", 1),
+        ("comment on #702 instead", 0),
+    ):
+        text = GOOD.replace(sentence, line)
+        full = [
+            "--file",
+            str(_file(tmp_path, text)),
+            "--group",
+            str(group),
+            "--description",
+            str(desc),
+        ]
+        assert check.main(full) == code
+        out = capsys.readouterr().out
+        if code:
+            n = text.splitlines().index(line) + 1
+            assert out == f"related-issues check: 1 problem(s)\nline {n}: {UNBOUND}\n"
+        else:
+            assert out == "related-issues check: ok\n"

Codegraph context:
index_state: fresh
checked_at: 2026-12-21T01:09:20Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1051
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1051
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the helper `_reply` of tests/skills/test_issue_post_guards.py gained a third optional parameter `recommendation="None"`; its callers (Grep floor) are all inside the same file (the dependency tests at lines 403 to 441 and the new tests), and a caller that passes two positional arguments keeps its behaviour. The mutation run against the validator as it stood at HEAD (the check removed) made 11 of the new tests fail, as Task 1's check is meant to be proved by them.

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
