98f352b209065239535ef5b7e54f7a81eb3faca1
Review one task for spec compliance.

Task brief: Task 7: Add regression tests for the new wording and the documented step order. Edit `tests/skills/test_closeout_protocol.py`. Add the new tests directly after `test_not_merged_check_accepts_the_new_why_token`, before the issue 1083 section, and reuse the existing fake gh and fake Orca; add no new harness and no production code. Add these focused tests, each small, and start every new test name with `test_not_merged_` so the `-k` filter selects them:
- A text test that reads `refs/settle.md`, `SKILL.md`, the settle.sh header and `docs/designs/sc-closeout.md` (path `REPO_ROOT / "docs" / "designs" / "sc-closeout.md"`) and builds one logical line per file from a text anchor, not a line number: for `SKILL.md` the line holding "**Wave 2, settle.**"; for `refs/settle.md` the line starting "`--match differs` is checked first in every step"; for the design the line starting "`--match` carries"; for settle.sh the whole header comment with each leading `#` removed and whitespace collapsed, ending before `set -u -o pipefail`. It asserts that each logical line no longer holds its own old fragment ("Right after that check every step also refuses" for `SKILL.md`; "before any other read or write of the step" for `refs/settle.md`; "Right after that check each step reads" for the design; "Next, every step reads" for the settle.sh header) and does hold the new exception wording: `not_reached` in all four, and `evidence` also in the `SKILL.md`, `refs/settle.md` and design lines (the header already holds the word `evidence` in its usage lines).
- A text test that reads the `task_lookup_failed` row of refs/settle.md and of the design and asserts the two sentences are equal, that "Check that the pull request merged first" comes before "set the task by hand" in it, and that "set it by hand" occurs in neither.
- A text test that reads design section 5.4 (from the heading "### 5.4" to "### 5.5") and asserts the position of its pull request read step is before the position of "run-current".
- A behavior test using `not_merged_world(scratch)` that runs `task 34 --issue 12` without `--issue-done` and asserts `TASK escalated why=not_reached`, `scratch.gh_calls() == []` and no Orca call, so the early stop before the pull request read is pinned.
- A behavior test using `not_merged_world(scratch)` that runs `evidence 34 --issue 12` and asserts the first gh call is `issue view` and the second is `pr view` (so evidence reads the issue first), and calls `assert_nothing_changed(scratch)` (the evidence directory is removed).
Acceptance criteria:
T7.AC1: `uv run pytest tests/skills/test_closeout_protocol.py -k "not_merged"` passes with the five new tests, and the existing parametrized not_merged tests and `test_not_merged_check_accepts_the_new_why_token` still pass unchanged.
T7.AC2: Each new test fails when the matching text or order is reverted (check by temporarily restoring the old phrase in a scratch copy of one of the files, or reason it from the assertions), and no new test depends on a live gh, Orca or network call.
T7.AC3: The expected status tokens, exit codes and output lines of the existing tests are not edited.
Global constraints: Documentation and test wording only. Do not move, add or remove any code line of settle.sh; only its header comment (lines 1 to 39) may change. Execution order, status tokens, output lines and exit codes stay as they are. Leave the entry step untouched: its code in settle.sh, its tests, the design section 5.3 and the `entry_command_failed` and `surface_absent` sentences belong to issue 1088. Author every change under `src/`, `docs/` and `tests/`, then copy the three changed skill files to `plugins/superclaude/skills/sc-closeout-protocol/`; the project `.claude/` folder is generated and never edited by hand. Keep the escalation table format exact: `settle.sh check` reads rows shaped `| <item> | `<why>` | <sentence> |`, expects 18 tokens in refs/settle.md, and no sentence row may hold an em dash or an en dash. Preserve the later closeout changes (multi-commit and reopen handling, the credential-shaped-text refusal and the criteria-source rules). Plain English, no em or en dashes, no secret printed or written, in every text this plan adds.
Start sha: 98f352b209065239535ef5b7e54f7a81eb3faca1
Diff against the start snapshot: Only file changed: tests/skills/test_closeout_protocol.py (about 110 lines added after `test_not_merged_check_accepts_the_new_why_token`; no existing line changed). The text tests are one parametrized test (four cases: SKILL.md, refs/settle.md, design, settle.sh header) plus two single text tests; the behavior tests are two. The unified diff of the file follows.

Checks run after the change (logs in the package): `uv run pytest tests/skills/test_closeout_protocol.py -k "not_merged"` 40 passed (./artifacts/t7-test.log; the 32 existing not_merged tests plus the 8 new cases); `ruff check` printed "All checks passed!" and `ruff format --check` printed "1 file already formatted". To show the text tests catch a revert, the same helper code was run against the pre-change wording (the plugin copies of SKILL.md, refs/settle.md and settle.sh, which still hold the old text until Task 8, and the design file as it was before this run): all four wording cases, the sentence test and the section 5.4 test failed on the old text (./artifacts/t7-revert-check.log). The two behavior tests pin the code order of settle.sh (they pass on the current code and would go red only if the code order changed).

Codegraph context: index_state=fresh checked_at=2026-12-11T03:18:38Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1053 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1053. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the test file is Python and indexed, but the added code is new module-level names (MERGE_CHECK_WORDING, _one_line, _merge_check_line, _task_lookup_row) and new test functions; no existing symbol was changed, so no dependents outside the diff exist. The new code reads SKILL_MD, SPEC_FILE, REFS_DIR and SETTLE, defined earlier in the same file.

Diff:
diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index 851219941..d571a5a88 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -4711,6 +4711,113 @@ def test_not_merged_check_accepts_the_new_why_token() -> None:
     assert res.code == 0 and res.lines == ["CHECK ok"]
 
 
+# -- the wording of the merge check matches the order of the code (issue 1053) --
+
+MERGE_CHECK_WORDING = {
+    "SKILL.md": (
+        "Right after that check every step also refuses",
+        ("not_reached", "evidence"),
+    ),
+    "refs/settle.md": (
+        "before any other read or write of the step",
+        ("not_reached", "evidence"),
+    ),
+    "design": (
+        "Right after that check each step reads",
+        ("not_reached", "evidence"),
+    ),
+    "settle.sh header": ("Next, every step reads", ("not_reached",)),
+}
+
+
+def _one_line(text: str) -> str:
+    return " ".join(text.split())
+
+
+def _merge_check_line(name: str) -> str:
+    """One logical line per file, found by a text anchor and not a line number."""
+    if name == "settle.sh header":
+        header = SETTLE.read_text(encoding="utf-8").split("set -u -o pipefail", 1)[0]
+        comment = [ln.lstrip("#") for ln in header.splitlines() if ln.startswith("#")]
+        return _one_line(" ".join(comment))
+    path, anchor, starts = {
+        "SKILL.md": (SKILL_MD, "**Wave 2, settle.**", False),
+        "refs/settle.md": (
+            REFS_DIR / "settle.md",
+            "`--match differs` is checked first in every step",
+            True,
+        ),
+        "design": (SPEC_FILE, "`--match` carries", True),
+    }[name]
+    lines = path.read_text(encoding="utf-8").splitlines()
+    found = [ln for ln in lines if (ln.startswith(anchor) if starts else anchor in ln)]
+    assert len(found) == 1, (name, len(found))
+    return _one_line(found[0])
+
+
+@pytest.mark.parametrize("name", list(MERGE_CHECK_WORDING))
+def test_not_merged_wording_drops_the_old_order_claim(name: str) -> None:
+    if name == "design" and not SPEC_FILE.is_file():
+        pytest.skip("the design document is not present")
+    old, needed = MERGE_CHECK_WORDING[name]
+    line = _merge_check_line(name)
+    assert old not in line, name
+    for word in needed:
+        assert word in line, (name, word)
+
+
+def _task_lookup_row(path: Path) -> str:
+    rows = [
+        ln
+        for ln in path.read_text(encoding="utf-8").splitlines()
+        if ln.startswith("| task | `task_lookup_failed` |")
+    ]
+    assert len(rows) == 1, path
+    return rows[0]
+
+
+def test_not_merged_task_lookup_failed_says_to_check_the_merge_first() -> None:
+    rows = [_task_lookup_row(REFS_DIR / "settle.md")]
+    if SPEC_FILE.is_file():
+        rows.append(_task_lookup_row(SPEC_FILE))
+    assert len(set(rows)) == 1, "the two copies of the fixed sentence differ"
+    for row in rows:
+        first = row.index("Check that the pull request merged first")
+        assert first < row.index("set the task by hand")
+        assert "set it by hand" not in row
+
+
+def test_not_merged_design_5_4_reads_the_pull_request_before_orca() -> None:
+    if not SPEC_FILE.is_file():
+        pytest.skip("the design document is not present")
+    text = SPEC_FILE.read_text(encoding="utf-8")
+    section = text.split("### 5.4", 1)[1].split("### 5.5", 1)[0]
+    for marker in ("gh pr view", "not_merged", "not_reached", "run-current"):
+        assert marker in section, marker
+    assert section.index("gh pr view") < section.index("run-current")
+
+
+def test_not_merged_task_without_issue_done_stops_before_the_pull_request(
+    scratch: Scratch,
+) -> None:
+    not_merged_world(scratch)
+    res = scratch.run(SETTLE, "task", "34", "--issue", "12")
+    assert res.code == 1 and res.lines == ["TASK escalated why=not_reached"]
+    assert scratch.gh_calls() == []
+    assert scratch.orca_calls_list() == []
+
+
+def test_not_merged_evidence_reads_the_issue_before_the_pull_request(
+    scratch: Scratch,
+) -> None:
+    not_merged_world(scratch)
+    res = scratch.run(SETTLE, "evidence", "34", "--issue", "12")
+    assert res.code == 1 and res.lines == ["EVIDENCE escalated why=not_merged"]
+    order = [tuple(call[:2]) for call in scratch.gh_calls()]
+    assert order == [("issue", "view"), ("pr", "view")]
+    assert_nothing_changed(scratch)
+
+
 # ---------------------------------------------------------------------------
 # Closeout judges done by the criteria, not by the Fix approach (issue 1083)
 # ---------------------------------------------------------------------------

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
