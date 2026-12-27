edfb80d76a400ff0ba63fdfabddc6c12171f8df1
Review one task for spec compliance.

Task brief: ## Task 3: Keep the summary readable and the lookups from crashing

In `issue_criteria.py`: `_atomic_write` copies the mode of an existing target (C-0807), and `append` raises `CriteriaError` with `EXIT_INTEGRITY`, writing nothing, when `find_blocks` does not find the block in the result (C-0808). In `precedent_lookup.py`: `_atomic_write` copies the mode too (C-0807); `derive_entry` treats a `repository` that is not an object as no match and reports an entry that fails `validate_entry` as `bad_entry`, listed beside the other words (C-0817); `revert_program` and `revert_search` compare the body start without letter case (C-0818).

Acceptance criteria:
- A `0644` summary stays `0644` after each writer.
- `append` on a document with an unclosed code fence exits 3 with the file unchanged, with and without a handed-off record.
- `"repository": null` gives a word and exit 0; an invalid derived entry gives `bad_entry`; `Reverts owner/repo#3` in another letter case is found and `#34` still does not match `#3`.
- Tests in `tests/skills/test_issue_criteria.py` and the precedent tests fail without the fix.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1075
- `uv run pytest tests/skills -q -k "issue_criteria or precedent"` passes.


AC ids in order:
T3.AC1: A `0644` summary stays `0644` after each writer.
T3.AC2: `append` on a document with an unclosed code fence exits 3 with the file unchanged, with and without a handed-off record.
T3.AC3: `"repository": null` gives a word and exit 0; an invalid derived entry gives `bad_entry`; `Reverts owner/repo#3` in another letter case is found and `#34` still does not match `#3`.
T3.AC4: Tests in `tests/skills/test_issue_criteria.py` and the precedent tests fail without the fix.
T3.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1075
T3.AC6: `uv run pytest tests/skills -q -k "issue_criteria or precedent"` passes.

Coordinator instruction given during the build; it overrides the task text where they differ: "[coordinator] While you build part 3, from my review (not blocking): match the whole origin address as origin_repo.py:66-69 does and test a lookalike name such as IronClaude-x; check repo is text before lower-casing it in issue_prepare.py:528 so a malformed config does not crash; report the estimate helper copy finding as partly fixed."
Global constraints: 

- One pull request for this part; no follow-up issues. Part 4 is not touched.
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Do not run the formatter on `eval_allowed_files.py`; `pyproject.toml` freezes its formatting.
- Do not edit `refs/estimate.md`: the shipped estimate table holds a hash of its text.
- Change no stop code, output key or command line of a script unless its task says so.
- Scripts named below are under `src/superclaude/skills/sc-issue-protocol/scripts/`.


Start sha: edfb80d76a400ff0ba63fdfabddc6c12171f8df1
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
index 3396e7b549..7a241cd2c8 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py
@@ -48,6 +48,7 @@ import hashlib
 import json
 import os
 import re
+import shutil
 import subprocess
 import sys
 import tempfile
@@ -474,6 +475,8 @@ def _atomic_write(path: Path, text: str) -> None:
         try:
             with os.fdopen(handle, "w", encoding="utf-8", newline="") as stream:
                 stream.write(text)
+            if path.exists():  # mkstemp makes 0600: keep the mode the file had
+                shutil.copymode(path, temp)
             os.replace(temp, path)
         except BaseException:
             Path(temp).unlink(missing_ok=True)
@@ -589,6 +592,11 @@ def cmd_append(args: argparse.Namespace) -> int:
         if result and result[-1].strip():
             result.append("\n")
         result.extend(new_block)
+    if not find_blocks(result):
+        raise CriteriaError(
+            EXIT_INTEGRITY,
+            "the block would sit inside an unclosed code fence; nothing was written",
+        )
     record = _handed_off_lines(Path(args.criteria))
     if record:
         end = find_blocks(result)[0][1]
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
index 70e6ff03c9..a191e4091f 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py
@@ -42,6 +42,7 @@ import datetime
 import json
 import os
 import re
+import shutil
 import subprocess
 import sys
 import tempfile
@@ -666,6 +667,8 @@ def _atomic_write(path: Path, text: str) -> None:
         try:
             with os.fdopen(handle, "w", encoding="utf-8", newline="") as stream:
                 stream.write(text)
+            if path.exists():  # mkstemp makes 0600: keep the mode the file had
+                shutil.copymode(path, temp)
             os.replace(temp, path)
         except BaseException:
             Path(temp).unlink(missing_ok=True)
@@ -836,7 +839,7 @@ def derive_entry(reader: Reader, issue: int) -> tuple[dict | None, str]:
     """Build a read-only entry for a closed issue that exactly one merged pull request closes.
 
     Returns (entry, "") or (None, why) with why one of ``issue_state``, ``no_closing_pr``,
-    ``several_closing_prs``, ``bad_merge_commit``. The entry leaves kind, mode and area at
+    ``several_closing_prs``, ``bad_merge_commit``, ``bad_entry``. The entry leaves kind, mode and area at
     their unknown values (``uncategorized``, ``unknown``, ``other``), so no flag is filled
     from it; nothing is posted.
     """
@@ -870,8 +873,11 @@ def derive_entry(reader: Reader, issue: int) -> tuple[dict | None, str]:
         if not isinstance(refs, list) or not pr.get("mergedAt"):
             continue
         for ref in refs:
-            repo_of = ref.get("repository", {}) if isinstance(ref, dict) else {}
-            full = f"{(repo_of.get('owner') or {}).get('login', '')}/{repo_of.get('name', '')}"
+            repo_of = ref.get("repository") if isinstance(ref, dict) else None
+            repo_of = repo_of if isinstance(repo_of, dict) else {}
+            owner = repo_of.get("owner")
+            owner = owner if isinstance(owner, dict) else {}
+            full = f"{owner.get('login', '')}/{repo_of.get('name', '')}"
             if (
                 isinstance(ref, dict)
                 and ref.get("number") == issue
@@ -920,7 +926,7 @@ def derive_entry(reader: Reader, issue: int) -> tuple[dict | None, str]:
     try:
         validate_entry(entry, reader.repo)
     except EntryError:
-        return None, "bad_merge_commit"
+        return None, "bad_entry"
     return entry, ""
 
 
@@ -1075,7 +1081,8 @@ def revert_program(start: str) -> str:
     The number must end there: a body that starts ``Reverts <repo>#34`` does not revert #3.
     """
     return (
-        f'.items[] | select((.body // "") as $b | ($b | startswith("{start}")) and '
+        f'.items[] | select((.body // "" | ascii_downcase) as $b '
+        f'| ($b | startswith("{start.lower()}")) and '
         f'(($b[{len(start)}:{len(start) + 1}]) | test("[0-9]") | not)) | .number'
     )
 
@@ -1333,6 +1340,7 @@ def cmd_find(args: argparse.Namespace) -> int:
         "no_closing_pr",
         "several_closing_prs",
         "bad_merge_commit",
+        "bad_entry",
     ):
         print(f"no precedent for #{choice.issue} why={choice.why}")
     recorded = {e["pr"] for e in choice.entries}
diff --git a/tests/skills/test_issue_criteria.py b/tests/skills/test_issue_criteria.py
index 240fe4b0b1..d0160e3853 100644
--- a/tests/skills/test_issue_criteria.py
+++ b/tests/skills/test_issue_criteria.py
@@ -764,3 +764,29 @@ def test_script_has_no_repo_source_path_and_uses_only_the_standard_library():
     assert "src/superclaude" not in text
     modules = set(re.findall(r"^(?:import|from) ([A-Za-z_]+)", text, re.M))
     assert modules <= set(sys.stdlib_module_names)
+
+
+def test_append_keeps_the_mode_of_the_target(tmp_path):
+    crit = _block(tmp_path)
+    target = tmp_path / "summary.md"
+    target.write_text("# Summary\n", encoding="utf-8")
+    target.chmod(0o644)
+    assert run("append", "--criteria", crit, "--to", target).returncode == 0
+    assert target.stat().st_mode & 0o777 == 0o644
+
+
+@pytest.mark.parametrize("handed_off", [False, True])
+def test_append_refuses_a_target_that_ends_inside_a_code_fence(tmp_path, handed_off):
+    crit = _block(tmp_path)
+    if handed_off:
+        first = re.findall(r"^- (REQ-\d+):", crit.read_text(encoding="utf-8"), re.M)[0]
+        with crit.open("a", encoding="utf-8") as stream:
+            stream.write(
+                f"Handed off to Acme/other-repo: {first} (split file /w/s.md)\n"
+            )
+    target = tmp_path / "summary.md"
+    target.write_text("# Summary\n\n```\nnever closed\n", encoding="utf-8")
+    before = target.read_bytes()
+    done = run("append", "--criteria", crit, "--to", target)
+    assert done.returncode == 3, done.stdout + done.stderr
+    assert target.read_bytes() == before
diff --git a/tests/skills/test_issue_precedent.py b/tests/skills/test_issue_precedent.py
index 1c357c58b2..0f12213cfd 100644
--- a/tests/skills/test_issue_precedent.py
+++ b/tests/skills/test_issue_precedent.py
@@ -2531,3 +2531,39 @@ def test_each_requirement_has_a_named_test():
         "| R18 (004) | owner decision 1 | none in CI; the acceptance pair of section 7 |"
         in section
     )
+
+
+@pytest.mark.parametrize("repository", [None, "text", {"name": "widgets", "owner": 1}])
+def test_a_closing_reference_without_a_usable_repository_is_no_match(repository):
+    fake = derived_world()
+    fake.prs[947]["closingIssuesReferences"][0]["repository"] = repository
+    choice, _ = pl.find_precedent(fake_reader(fake), "like #926", None)
+    assert (choice.match, choice.why) == ("none", "no_closing_pr")
+
+
+def test_a_derived_entry_that_fails_validation_is_named_as_such():
+    fake = derived_world()
+    fake.prs[947]["number"] = "947"
+    entry, why = pl.derive_entry(fake_reader(fake), 926)
+    assert (entry, why) == (None, "bad_entry")
+
+
+def test_a_revert_written_in_another_letter_case_is_found():
+    body = {"items": [{"body": "Reverts Acme/Widgets#3\n", "number": 10}]}
+    body["items"].append({"body": "reverts acme/widgets#34", "number": 9})
+    done = subprocess.run(
+        ["jq", "-r", pl.revert_program("Reverts acme/widgets#3")],
+        input=json.dumps(body),
+        capture_output=True,
+        text=True,
+        check=True,
+    )
+    assert done.stdout.split() == ["10"]
+
+
+def test_the_precedent_writer_keeps_the_mode_of_the_target(tmp_path):
+    target = tmp_path / "summary.md"
+    target.write_text("x\n", encoding="utf-8")
+    target.chmod(0o644)
+    pl._atomic_write(target, "y\n")
+    assert target.read_text() == "y\n" and target.stat().st_mode & 0o777 == 0o644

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
