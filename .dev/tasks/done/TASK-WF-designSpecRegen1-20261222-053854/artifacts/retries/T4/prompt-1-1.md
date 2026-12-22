f4c57c8ae2fdf8a399f8578c20f1d4019d7fda74
Review one task for spec compliance.

Task brief: ## Task 4: Add the decide validation tests T1, T2 and T3 to the findings-v2 test file

Depends on: Task 3

Covers: REQ-1041001, REQ-1041002

Edit only `tests/review/test_review_findings_v2.py`; use its existing helpers (`err`, `base`, `line`, `v2report`, `v2.parse_block`). Add `test_decide_line_and_block_validate`: a line with lens `decide` validates; a block lens `decide` with a line that carries no lens validates; a null line lens under a decide block validates; `v2.parse_block(v2report(line(lens="decide")), lens="decide")` has state `complete`. Add `test_lens_tuple_and_refusal_text_are_pinned`: `v2.LENSES` equals the four-entry tuple written out literally, and `post`, `Decide` and a wrong-type lens such as `3` each give exactly the text of Task 3, each set on only one of the line and the block (a differing pair is refused first with the "differs" text). Add `test_decide_line_lens_must_match_block_lens`: a decide line under a spec block and a spec line under a decide block both give a message containing `differs`, and decide under decide gives `None`.

Run the new file against the clean copy described in `./artifacts/base-copy.md` and save the summary and failure lines to `./artifacts/t4-base-fail.md`.

Acceptance criteria:
- `uv run pytest tests/review/test_review_findings_v2.py -q` passes with the three tests included; a `decide` finding line validates and an unknown lens is still refused.
- `./artifacts/t4-base-fail.md` shows all three new tests failing on the untouched source for the stated reason (the lens is refused) and the rest of the file unchanged.
- Existing tests of the file are not edited.
- `uv run ruff check tests/review/test_review_findings_v2.py` is clean.
Global constraints: ## Constraints

- Source files that may change: `src/superclaude/cli/review/findings_v2.py` and `src/superclaude/cli/review/findings.py`. Test files that may change: `tests/review/test_review_findings_v2.py`, `tests/review/test_review_cluster.py`, `tests/review/test_review_verify_citations.py`, `tests/review/test_review_manifest.py`. Plan evidence goes under `./artifacts/` of this package. Nothing else is edited.
- Never edited: `src/superclaude/cli/review/verify_cmd.py`, `src/superclaude/cli/review/cluster.py`, `src/superclaude/cli/review/manifest.py`, the body of `check_citation_file` in `findings.py`, anything under `src/superclaude/cli/review/decide/`, anything under `.claude/` or `.dev/reflect/`, and no new module or fixture file is created.
- Advisory stays the default. `review verify-citations` gets no new option.
- File groups for later separate commits, so no task may edit a file outside its group: group A is `tests/review/test_review_manifest.py`; group B is `findings_v2.py`, `tests/review/test_review_findings_v2.py` and `tests/review/test_review_cluster.py`; group C is `findings.py` and `tests/review/test_review_verify_citations.py`. The default-output pin (Task 9) lives in group C because it shares a test file with the strict tests; the design put it in the first commit, and the pull request body records that move and offers the owner the choice.
- Base constants (digests and expected console bytes) are captured once, on the untouched tree, by Task 1 and only when its green-base condition holds. They are written into tests as literals and are never regenerated from changed code.
- New strict tests reach the exception class as `fnd.CitationCheckError` through the module object inside the test body and never by a module-level import, so a run on the untouched source fails inside each test and the other tests in the file still run.
- Evidence files keep only summary and failure lines of test runs, never a whole verbose log.
- The rebase onto `origin/integration`, the commits, the push and the pull request are outside these tasks: the run's submission steps do them after Task 10, using the file groups above. After the rebase those steps re-run the three pins G1, G2 and T9 on the rebased tip, and re-capture a constant only when a diff of its inputs (`manifest.py`, `verify_cmd.py`, the fixtures) between the capture base and the new base shows an upstream change, naming that commit.
- The allowed-files check of the submission steps runs on the staged set (`git diff --cached --name-only`, which must be non-empty) before each commit, and `git status --porcelain` lists untracked files; a list of unstaged changes alone is never accepted as that check.
Start sha: f4c57c8ae2fdf8a399f8578c20f1d4019d7fda74
Diff against the start snapshot: git diff <start tree> -- tests/review/test_review_findings_v2.py
diff --git a/tests/review/test_review_findings_v2.py b/tests/review/test_review_findings_v2.py
index 0b3c249db..0ec6bc6f0 100644
--- a/tests/review/test_review_findings_v2.py
+++ b/tests/review/test_review_findings_v2.py
@@ -410,6 +410,33 @@ def test_lens_argument_must_be_a_lens():
     assert "lens must be" in err(base(), lens="post")
 
 
+LENS_REFUSAL = "lens must be spec, reflect-pre, reflect-post or decide"
+
+
+def test_decide_line_and_block_validate():
+    assert err(base(lens="decide")) is None
+    assert err(base(), lens="decide") is None
+    assert err(base(lens=None), lens="decide") is None
+    res = v2.parse_block(v2report(line(lens="decide")), lens="decide")
+    assert res["state"] == "complete"
+    assert [f["lens"] for f in res["findings"]] == ["decide"]
+
+
+def test_lens_tuple_and_refusal_text_are_pinned():
+    assert v2.LENSES == ("spec", "reflect-pre", "reflect-post", "decide")
+    for bad in ("post", "Decide", 3):
+        assert err(base(lens=bad)) == LENS_REFUSAL  # set on the line only
+        assert err(base(), lens=bad) == LENS_REFUSAL  # set on the block only
+    # a differing pair is refused first, with the "differs" text
+    assert "differs" in err(base(lens="post"), lens="decide")
+
+
+def test_decide_line_lens_must_match_block_lens():
+    assert "differs" in err(base(lens="decide"), lens="spec")
+    assert "differs" in err(base(lens="spec"), lens="decide")
+    assert err(base(lens="decide"), lens="decide") is None
+
+
 def test_coverage_rows_outside_slice_and_without_slice():
     assert "not in the assigned" in err(
         base(coverage_rows=["R9"]), assigned_rows=["R1"]

git status --short -- src tests docs (T2 and T3 edited the manifest test and findings_v2.py earlier):
 M src/superclaude/cli/review/findings_v2.py
 M tests/review/test_review_findings_v2.py
 M tests/review/test_review_manifest.py

=== new file (evidence): .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/t4-base-fail.md
# Task 4: the new tests on the untouched source

Run on the clean copy of the branch head (`./base-copy.md`) with only `tests/review/test_review_findings_v2.py` replaced by the edited file:

`PYTHONPATH=/tmp/sc-1041-base/src uv run --project <repo> --no-sync pytest tests/review/test_review_findings_v2.py -q -p no:cacheprovider`

Result: `3 failed, 97 passed in 1.56s`. The 97 passed are the 97 tests that were in the file before the edit.

Failures (all three new tests, for the stated reason, the lens is refused or the tuple has three entries):
- `FAILED tests/review/test_review_findings_v2.py::test_decide_line_and_block_validate`: `assert 'lens must be spec, reflect-pre or reflect-post' is None` for `base(lens='decide')`
- `FAILED tests/review/test_review_findings_v2.py::test_lens_tuple_and_refusal_text_are_pinned`: `assert ('spec', 'reflect-pre', 'reflect-post') == ('spec', 'reflect-pre', 'reflect-post', 'decide')`
- `FAILED tests/review/test_review_findings_v2.py::test_decide_line_lens_must_match_block_lens`: `assert 'lens must be spec, reflect-pre or reflect-post' is None` for `base(lens='decide')` under a decide block

On the edited tree: `uv run pytest tests/review/test_review_findings_v2.py -q` gives `100 passed in 1.81s`; `uv run ruff check` gives `All checks passed!`; `ruff format --check` gives `1 file already formatted`.

Source under test, src/superclaude/cli/review/findings_v2.py lines 39 and 104-113 (read from disk).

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
