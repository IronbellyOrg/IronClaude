c02d07f18c605fbf4c661703b820b01eb6a74169
Review one task for spec compliance.

Task brief: ## Task 6: Move the citation-list rule into one private helper

Depends on: Task 1

Edit only `src/superclaude/cli/review/findings.py`. `check_anchor_or_citations` (lines 149-161) tests inline that `citations` is a list with 1 to 8 entries and returns `citations must be a list of 1 to 8 citations`. Move that test and message into a private helper `_citation_list_error(citations)` that returns the same message or `None`, and have `check_anchor_or_citations` call it. Every string `check_anchor_or_citations` returns stays exactly as today, including the first member error at line 158. `check_citation_file` (lines 164-198) and `check_finding_citations` are not touched in this task.

Acceptance criteria:
- No behaviour change: the callers of `check_anchor_or_citations` still pass unedited, namely `check_finding` in `findings_v2.py`, `_check_finding` in `findings.py` (the findings-v1 path), and `test_grading_anchor` in `tests/review/test_review_findings_v2.py`; `uv run pytest tests/review/test_review_findings_v2.py tests/review/test_review_findings.py tests/review/test_review_cross_caller.py -q` passes.
- `git diff` shows the helper added and `check_anchor_or_citations` calling it, with the body of `check_citation_file` unchanged.
- `uv run ruff check src/superclaude/cli/review/findings.py` is clean.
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
Start sha: c02d07f18c605fbf4c661703b820b01eb6a74169
Diff against the start snapshot: git diff <start tree> -- src/superclaude/cli/review/findings.py
diff --git a/src/superclaude/cli/review/findings.py b/src/superclaude/cli/review/findings.py
index 9a9455c27..eb1389bd0 100644
--- a/src/superclaude/cli/review/findings.py
+++ b/src/superclaude/cli/review/findings.py
@@ -146,6 +146,13 @@ def check_citation_shape(c: Any) -> str | None:
     return None
 
 
+def _citation_list_error(citations: Any) -> str | None:
+    """The message when citations is not a list of 1 to 8 entries, else None."""
+    if not isinstance(citations, list) or not 1 <= len(citations) <= 8:
+        return "citations must be a list of 1 to 8 citations"
+    return None
+
+
 def check_anchor_or_citations(obj: dict) -> str | None:
     """Grading rule 1: a finding needs an anchor or citations; a missing anchor is allowed only with valid citations."""
     citations = obj.get("citations")
@@ -153,8 +160,9 @@ def check_anchor_or_citations(obj: dict) -> str | None:
         if obj.get("anchor") is None:
             return "a finding needs an anchor or citations"
         return _check_flat(obj["anchor"], "anchor", 12, 200)
-    if not isinstance(citations, list) or not 1 <= len(citations) <= 8:
-        return "citations must be a list of 1 to 8 citations"
+    err = _citation_list_error(citations)
+    if err:
+        return err
     err = next((e for e in map(check_citation_shape, citations) if e), None)
     if not err and obj.get("anchor") is not None:
         err = _check_flat(obj["anchor"], "anchor", 12, 200)

git status --short -- src tests docs (earlier tasks edited findings_v2.py and three test files; this task edits findings.py only):
 M src/superclaude/cli/review/findings.py
 M src/superclaude/cli/review/findings_v2.py
 M tests/review/test_review_cluster.py
 M tests/review/test_review_findings_v2.py
 M tests/review/test_review_manifest.py

Run results (this task, all green): uv run pytest tests/review/test_review_findings_v2.py tests/review/test_review_findings.py tests/review/test_review_cross_caller.py -q -> 139 passed in 1.97s; uv run ruff check src/superclaude/cli/review/findings.py -> All checks passed!; ruff format --check -> 1 file already formatted.
Callers of check_anchor_or_citations (codegraph and reading): check_finding (findings_v2.py:96), _check_finding (findings.py, the findings-v1 path), test_grading_anchor (tests/review/test_review_findings_v2.py:208). check_citation_file (findings.py) is unchanged. verify_cmd.py is unchanged.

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
