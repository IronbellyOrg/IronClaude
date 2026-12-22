2875f55927dfd071e9ca051a94211af2fd7889f9
Review one task for spec compliance.

Task brief: ## Task 7: Add CitationCheckError and the opt-in hard_fail switch to check_finding_citations

Depends on: Task 6

Covers: REQ-1041003

Edit only `src/superclaude/cli/review/findings.py`. Add `class CitationCheckError(ValueError)` with attribute `failures`, a list of `(number, citation, flag, reason)` tuples in citation order. `str(err)` is a first line `<k> citation(s) failed the strict check` followed by one line per failure, `citation <n>: <flag> (<reason>)`, and for number 0 `citation list: malformed-citation (<reason>)`; it is built from number, flag and reason only and never indexes into a citation, which may be `None` or not a dict.

Change `check_finding_citations(finding, snapshot, root, cache)` (lines 201-214) to `check_finding_citations(finding, snapshot, root, cache, *, hard_fail=False)`. With the default or `hard_fail=False` the function behaves exactly as today. With `hard_fail=True`: first test `finding.get("citations") is None` (not truthiness); absent or `None` returns `[]`. A present value that is not a list, or a list with fewer than 1 or more than 8 entries (including `[]`, `0`, `""`, `False`, `{}`, `"abc"`, `5`), is one failure row `(0, None, "malformed-citation", <message of _citation_list_error>)` with nothing read. For a list of 1 to 8 entries every member is walked: a malformed member (shape error from `check_citation_shape`) becomes a row `(n, member, "malformed-citation", <shape message>)` and is never read; a well-formed member gets its row from `check_citation_file` unchanged. Compute all rows first so the shared `cache` is filled exactly as a default call fills it, then raise one `CitationCheckError` carrying every row whose flag is not `None`; when none is flagged return the same list a default call returns. Do not call `check_anchor_or_citations` in the strict branch, because it returns only the first member error. Add to the docstring: what raises and what it carries, that the cache is keyed by path only so a strict retry after a fix needs a new dict, that `root` must be an absolute resolved path (a relative root reports every citation as `missing-file` with reason `outside-root`), and that an empty `snapshot` flags every citation. Do not edit `check_citation_file`.

Acceptance criteria:
- The switch is opt-in: a call without the keyword, and a call with `hard_fail=False`, return the same rows and fill the cache exactly as before; `verify_cmd.py` line 103 (four positional arguments) is unedited and `review verify-citations` still exits 0 with bad citations.
- `uv run pytest tests/review/test_review_verify_citations.py -q` still passes unedited, including `test_the_shared_check_flags_a_findings_v1_core_finding_with_a_bad_citation` (line 98) and the fixture runs of the command.
- The shared check fails hard when asked for every non-`None` flag (`missing-file` with its three reasons, `out-of-range`, `quote-not-found`) and for malformed citations and lists, and flags only by default.
- `git diff` shows `check_citation_file` unchanged; `uv run ruff check src/superclaude/cli/review/findings.py` is clean.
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
Start sha: 2875f55927dfd071e9ca051a94211af2fd7889f9
Diff against the start snapshot: git diff <start tree> -- src/superclaude/cli/review/findings.py (Task 7 only; Task 6 is already in the start tree)
diff --git a/src/superclaude/cli/review/findings.py b/src/superclaude/cli/review/findings.py
index eb1389bd0..7feb2aa9d 100644
--- a/src/superclaude/cli/review/findings.py
+++ b/src/superclaude/cli/review/findings.py
@@ -206,19 +206,71 @@ def check_citation_file(
     return None, None
 
 
+class CitationCheckError(ValueError):
+    """Raised by check_finding_citations(hard_fail=True) once every row is computed.
+
+    failures holds (number, citation, flag, reason) rows in citation order: every flagged citation,
+    every malformed member (flag malformed-citation) and, as number 0 with citation None, an invalid
+    citation list. The message is built from number, flag and reason only.
+    """
+
+    def __init__(self, failures: list[tuple[int, Any, str, str | None]]) -> None:
+        self.failures = list(failures)
+        lines = [f"{len(self.failures)} citation(s) failed the strict check"]
+        for number, _citation, flag, reason in self.failures:
+            who = "citation list" if number == 0 else f"citation {number}"
+            lines.append(f"{who}: {flag} ({reason})")
+        super().__init__("\n".join(lines))
+
+
 def check_finding_citations(
-    finding: dict, snapshot: set[str], root: Path, cache: dict
+    finding: dict,
+    snapshot: set[str],
+    root: Path,
+    cache: dict,
+    *,
+    hard_fail: bool = False,
 ) -> list[tuple[int, dict, str | None, str | None]]:
     """One (number from 1, citation, flag, reason) row per well-formed citation of the finding.
 
     A malformed citation is skipped but still counted: the block checker reports it.
+
+    With hard_fail=True the check is strict: absent or None citations return []; any other problem raises
+    one CitationCheckError after every row is computed and cache is filled as a default call fills it.
+    The problems are every non-None flag, a malformed member and an invalid list (not a list, or fewer
+    than 1 or more than 8 entries; number 0, nothing read). Without hard_fail nothing here changes.
+
+    cache is keyed by path only: a strict retry after a fix needs a new dict. root must be an absolute
+    resolved path (a relative root flags every citation missing-file, outside-root). An empty snapshot
+    flags every citation.
     """
+    if not hard_fail:
+        rows = []
+        for i, c in enumerate(finding.get("citations") or [], 1):
+            if check_citation_shape(c) is not None:
+                continue
+            flag, reason = check_citation_file(c, snapshot, root, cache)
+            rows.append((i, c, flag, reason))
+        return rows
+    citations = finding.get("citations")
+    if citations is None:
+        return []
+    list_error = _citation_list_error(citations)
+    if list_error:
+        raise CitationCheckError([(0, None, "malformed-citation", list_error)])
     rows = []
-    for i, c in enumerate(finding.get("citations") or [], 1):
-        if check_citation_shape(c) is not None:
+    failures: list[tuple[int, Any, str, str | None]] = []
+    for i, c in enumerate(citations, 1):
+        shape_error = check_citation_shape(c)
+        if shape_error is not None:
+            failures.append((i, c, "malformed-citation", shape_error))
             continue
         flag, reason = check_citation_file(c, snapshot, root, cache)
         rows.append((i, c, flag, reason))
+        if flag is not None:
+            failures.append((i, c, flag, reason))
+    if failures:
+        raise CitationCheckError(failures)
     return rows
 
 

git status --short -- src tests docs (verify_cmd.py, cluster.py, manifest.py and check_citation_file are unchanged):
 M src/superclaude/cli/review/findings.py
 M src/superclaude/cli/review/findings_v2.py
 M tests/review/test_review_cluster.py
 M tests/review/test_review_findings_v2.py
 M tests/review/test_review_manifest.py

Run results (this task, all green): uv run pytest tests/review/test_review_verify_citations.py tests/review/test_review_findings.py tests/review/test_review_findings_v2.py -q -> 135 passed in 1.96s; uv run ruff check src/superclaude/cli/review/findings.py -> All checks passed!; ruff format --check -> 1 file already formatted.
Smoke run of the new switch (throwaway script, not a shipped test; output recorded): clean strict call returned 2 rows; a finding with a missing path, a malformed member and an out-of-range line raised CitationCheckError with failure numbers [2, 3, 4], message '3 citation(s) failed the strict check' then one line per failure; the inputs [], 0, '', False, {}, 'abc', 5 and nine citations each raised with exactly one row (0, None, 'malformed-citation', 'citations must be a list of 1 to 8 citations'); absent and None citations returned []; a default call with nine valid citations returned 9 rows.
Callers (codegraph and reading): verify_cmd.command calls fnd.check_finding_citations(f, snap, base, cache) with four positional arguments at src/superclaude/cli/review/verify_cmd.py:103 (unedited); the only other caller is the test at tests/review/test_review_verify_citations.py:132,144.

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
