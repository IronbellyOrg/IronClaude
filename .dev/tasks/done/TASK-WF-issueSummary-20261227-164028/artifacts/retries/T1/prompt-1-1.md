4011617f7ebbe1e3dd495eb7207b83e193463385
Review one task for spec compliance.

Task brief: ## Task 1: Keep the candidate list and index parts when the issue read fails

In `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py`, `main` (line 180 onward) turns a failed `read_issues` into an empty list, writes it over `candidates.json` and deletes the `index-*.txt` parts. On a failed read, print the line `check did not run: the issues could not be read`, write and delete nothing, and return 1. Update the test at `tests/skills/test_issue_fetch_candidates.py` lines 193-200, which asserts the defect.

Covers: REQ-1777002

Acceptance criteria:
- With an earlier `candidates.json` and `index-1.txt` in the output folder, a failed read (error exit, unreadable JSON, wrong JSON shape) leaves both byte-identical and exits 1; this test fails without the fix.
- With an empty output folder, a failed read creates no `candidates.json` and no index part.
- A repository with no issue still writes an empty list, prints the three counts and exits 0.
- The exit 1 line stays exactly as `refs/create.md` (line 22) and the `SKILL.md` stop row quote it.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:180
- `uv run pytest tests/skills/test_issue_fetch_candidates.py tests/skills/test_screen_injection_fixture.py -q` passes.


AC ids in order:
T1.AC1: With an earlier `candidates.json` and `index-1.txt` in the output folder, a failed read (error exit, unreadable JSON, wrong JSON shape) leaves both byte-identical and exits 1; this test fails without the fix.
T1.AC2: With an empty output folder, a failed read creates no `candidates.json` and no index part.
T1.AC3: A repository with no issue still writes an empty list, prints the three counts and exits 0.
T1.AC4: The exit 1 line stays exactly as `refs/create.md` (line 22) and the `SKILL.md` stop row quote it.
T1.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:180
T1.AC6: `uv run pytest tests/skills/test_issue_fetch_candidates.py tests/skills/test_screen_injection_fixture.py -q` passes.
Global constraints: 

- This plan is Part 1 of 4 inside issue 1777, one pull request per part. The other parts are not implemented here and no follow-up issue is filed for them.
- Part 2, input checks: C-0797, C-0798, C-0799, C-0800, C-0801, C-0806, C-0813, C-0815.
- Part 3, per-script correctness: C-0802, C-0803, C-0804, C-0805, C-0807, C-0808, C-0809, C-0810, C-0812, C-0814, C-0816, C-0817, C-0818.
- Part 4, cross-script cleanup: C-0856, C-0857, C-0858, C-0859, C-0860.
- C-0811 is already fixed by PR 1835 (commit 19739c3ac8).
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Open pull request 2025 also edits `orca_worktree.py` near line 1019; keep the change there small.


Start sha: 4011617f7ebbe1e3dd495eb7207b83e193463385
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py b/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py
index 2d42efe456..30a6376982 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py
@@ -21,10 +21,11 @@ hoping a keyword search returns it. It writes:
   <files and commands it names>``. Every issue is in exactly one part, and a line
   never holds a line break, so a title cannot add a line of its own.
 
-The output is integers only (issues read, pull requests skipped, index parts), plus
-the line ``check did not run: the issues could not be read`` when the read failed,
-and then exits 1: a failed read is never an empty list of issues, so the caller must
-stop before it posts. It never prints a title, a body or an error text of GitHub.
+The output is integers only (issues read, pull requests skipped, index parts). When
+the read failed it prints only ``check did not run: the issues could not be read``,
+writes and deletes nothing, and exits 1: a failed read is never an empty list of
+issues, so the caller must stop before it posts. It never prints a title, a body or
+an error text of GitHub.
 Exit 2 with a one-line message on bad arguments or a directory that cannot be written.
 
 shortcut: the index line holds the first 500 characters of the cleaned body; the
@@ -178,7 +179,11 @@ def main(argv: list[str] | None = None) -> int:
     except OSError as err:
         _fail(f"cannot create {args.out}: {err.strerror or err}")
     result = read_issues(args.repo)
-    records, skipped = result if result is not None else ([], 0)
+    if result is None:
+        # A failed read writes and deletes nothing: earlier files stay as they were.
+        print("check did not run: the issues could not be read")
+        return 1
+    records, skipped = result
     try:
         (out_dir / "candidates.json").write_text(json.dumps(records), encoding="utf-8")
         parts = write_parts(records, out_dir)
@@ -187,9 +192,6 @@ def main(argv: list[str] | None = None) -> int:
     print(f"issues read: {len(records)}")
     print(f"pull requests skipped: {skipped}")
     print(f"index parts: {parts}")
-    if result is None:
-        print("check did not run: the issues could not be read")
-        return 1
     return 0
 
 
diff --git a/tests/skills/test_issue_fetch_candidates.py b/tests/skills/test_issue_fetch_candidates.py
index e378438a2e..c5a75eb5bf 100644
--- a/tests/skills/test_issue_fetch_candidates.py
+++ b/tests/skills/test_issue_fetch_candidates.py
@@ -195,9 +195,22 @@ def test_a_failed_read_says_the_check_did_not_run_and_exits_1(
 ):
     code, out, _ = _run(tmp_path, capsys, monkeypatch, gh=gh)
     assert code == 1
-    assert out.out.splitlines()[-1] == "check did not run: the issues could not be read"
-    assert "issues read: 0" in out.out and _records(tmp_path) == []
-    assert _parts(tmp_path) == []
+    assert out.out.splitlines() == ["check did not run: the issues could not be read"]
+    assert not (tmp_path / "candidates.json").exists() and _parts(tmp_path) == []
+
+
+@pytest.mark.parametrize(
+    "gh", [FakeGh(code=1), FakeGh(raw="not json\n"), FakeGh(raw="[1, 2]\n")]
+)
+def test_a_failed_read_leaves_the_files_of_an_earlier_read(
+    gh, tmp_path, capsys, monkeypatch
+):
+    (tmp_path / "candidates.json").write_bytes(b'[{"number": 1}]')
+    (tmp_path / "index-1.txt").write_bytes(b"#1 earlier\n")
+    code, _, _ = _run(tmp_path, capsys, monkeypatch, gh=gh)
+    assert code == 1
+    assert (tmp_path / "candidates.json").read_bytes() == b'[{"number": 1}]'
+    assert (tmp_path / "index-1.txt").read_bytes() == b"#1 earlier\n"
 
 
 def test_a_repo_with_no_issue_is_a_successful_read_not_a_failed_one(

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
