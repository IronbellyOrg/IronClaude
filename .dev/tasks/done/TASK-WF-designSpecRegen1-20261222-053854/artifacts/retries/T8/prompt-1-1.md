58f08e88d13e36da4cc825070d7a01c8c510816d
Review one task for spec compliance.

Task brief: ## Task 8: Add the strict-mode tests T5, T5b, T6, T7, T8, T10 and T11 to the verify-citations test file

Depends on: Task 7

Covers: REQ-1041002, REQ-1041003

Edit only `tests/review/test_review_verify_citations.py`, reusing its fixture `repo` and helpers (`_line`, `_card`, `_run`, `_result`). Reach the class as `fnd.CitationCheckError` through `from superclaude.cli.review import findings as fnd` inside each test body. Every strict call passes `root.resolve()`. Add:
- `test_hard_fail_raises_for_each_defined_problem`, parametrized: not-in-snapshot, outside-root (fixture file `src/link.txt`), not-readable (listed in the snapshot but absent on disk), out-of-range, an empty file (reason `file has 0 lines`), last line plus one, quote-not-found, and a malformed member; each raises and its `failures` row has the expected flag and reason.
- `test_hard_fail_rejects_an_invalid_citation_list`: `[]`, `0`, `""`, `False`, `{}`, `"abc"`, `5` and nine valid citations each give exactly one row `(0, None, "malformed-citation", "citations must be a list of 1 to 8 citations")` in a strict call; eight valid citations pass; absent and `None` return `[]`. In a default call the inputs `[]`, `0`, `""`, `False`, `{}` and `"abc"` return `[]`; `5` raises `TypeError` today and is pinned as such with a comment, not fixed; nine valid citations in a default call return nine rows, one per citation and never `[]`, because the checker has no cap on the list length (`findings.py:208-214`).
- `test_hard_fail_reports_all_failures_and_fills_the_cache`: three bad citations and one good give failure numbers `[1, 2, 3]` in order, the cache equals the cache after a default call, and two malformed members plus one missing file give three rows with the malformed members never read.
- `test_hard_fail_passes_a_clean_finding_unchanged`: a clean finding returns the default call's rows; a citation on the last line and a quote that spans two lines with different whitespace pass in strict mode.
- `test_default_and_explicit_false_only_flag`: default and `hard_fail=False` return the same flagged rows without raising.
- `test_hard_fail_retry_needs_a_fresh_cache`: a strict call on an absent file raises; after the file is written a call with a new dict passes and a call with the old dict still raises.
- `test_unresolved_root_reports_outside_root`, a characterization test (this is the one characterization test this task adds by name): a relative root such as `Path(".")` flags `outside-root`.

Run the file against the clean copy of `./artifacts/base-copy.md` and save summary and failure lines to `./artifacts/t8-base-fail.md`.

Acceptance criteria:
- `uv run pytest tests/review/test_review_verify_citations.py -q` passes with all new tests included; the shared check fails hard when asked and only flags by default.
- `./artifacts/t8-base-fail.md` shows the strict tests failing inside their own bodies on the untouched source (`AttributeError` or `TypeError`) while the other tests of the file still ran, and the characterization test `test_unresolved_root_reports_outside_root` passing there.
- A test written for nine valid citations in a default call expects nine rows, so it passes on the untouched source and on the edited tree.
- Existing tests of the file are not edited.
- `uv run ruff check tests/review/test_review_verify_citations.py` is clean.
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
Start sha: 58f08e88d13e36da4cc825070d7a01c8c510816d
Diff against the start snapshot: git diff <start tree> -- tests/review/test_review_verify_citations.py
diff --git a/tests/review/test_review_verify_citations.py b/tests/review/test_review_verify_citations.py
index 71ea4132e..5cd567415 100644
--- a/tests/review/test_review_verify_citations.py
+++ b/tests/review/test_review_verify_citations.py
@@ -3,6 +3,7 @@
 from __future__ import annotations
 
 import json
+from pathlib import Path
 
 import pytest
 from click.testing import CliRunner
@@ -248,3 +249,202 @@ def test_empty_cards_dir_is_an_error(repo):
 def test_review_help_lists_verify_citations():
     res = CliRunner().invoke(main, ["review", "--help"])
     assert res.exit_code == 0 and "verify-citations" in res.output
+
+
+# ------------------------------------------------------------ opt-in strict mode of the shared check (issue 1041)
+# The class is reached as fnd.CitationCheckError inside each test body, never by a module-level import, so a
+# run on source without the change fails inside each test and the other tests of this file still run.
+
+LIST_MESSAGE = "citations must be a list of 1 to 8 citations"
+SHAPE_MESSAGE = "citation role must be plan, spec, source, test, diff or artifact"
+
+
+def _cit(path, start=1, end=1, quote=None):
+    c = {"role": "source", "path": path, "line_start": start, "line_end": end}
+    if quote:
+        c["quote"] = quote
+    return c
+
+
+STRICT_CASES = [
+    pytest.param(
+        _cit("src/other.py"), "missing-file", "not-in-snapshot", id="not-in-snapshot"
+    ),
+    pytest.param(
+        _cit("src/link.txt"), "missing-file", "outside-root", id="outside-root"
+    ),
+    pytest.param(
+        _cit("src/absent.py"), "missing-file", "not-readable", id="not-readable"
+    ),
+    pytest.param(
+        _cit("src/a.py", 2, 9), "out-of-range", "file has 3 lines", id="out-of-range"
+    ),
+    pytest.param(
+        _cit("src/empty.py"), "out-of-range", "file has 0 lines", id="empty-file"
+    ),
+    pytest.param(
+        _cit("src/a.py", 4, 4), "out-of-range", "file has 3 lines", id="last-plus-one"
+    ),
+    pytest.param(
+        _cit("src/a.py", 1, 1, "words that are not in the file"),
+        "quote-not-found",
+        "quote is not in the cited lines",
+        id="quote-not-found",
+    ),
+    pytest.param(
+        {"role": "x"}, "malformed-citation", SHAPE_MESSAGE, id="malformed-member"
+    ),
+]
+STRICT_SNAPSHOT = {"src/a.py", "src/link.txt", "src/absent.py", "src/empty.py"}
+
+
+@pytest.mark.parametrize(("citation", "flag", "reason"), STRICT_CASES)
+def test_hard_fail_raises_for_each_defined_problem(repo, citation, flag, reason):
+    from superclaude.cli.review import findings as fnd
+
+    _tmp, root = repo
+    (root / "src/empty.py").write_text("")
+    with pytest.raises(fnd.CitationCheckError) as info:
+        fnd.check_finding_citations(
+            {"citations": [citation]},
+            STRICT_SNAPSHOT,
+            root.resolve(),
+            {},
+            hard_fail=True,
+        )
+    assert info.value.failures == [(1, citation, flag, reason)]
+    assert str(info.value).splitlines() == [
+        "1 citation(s) failed the strict check",
+        f"citation 1: {flag} ({reason})",
+    ]
+
+
+def test_hard_fail_rejects_an_invalid_citation_list(repo):
+    from superclaude.cli.review import findings as fnd
+
+    _tmp, root = repo
+    root = root.resolve()
+    snap = {"src/a.py"}
+    good = _cit("src/a.py")
+
+    def strict(finding):
+        return fnd.check_finding_citations(finding, snap, root, {}, hard_fail=True)
+
+    def default(finding):
+        return fnd.check_finding_citations(finding, snap, root, {})
+
+    for bad in ([], 0, "", False, {}, "abc", 5, [good] * 9):
+        with pytest.raises(fnd.CitationCheckError) as info:
+            strict({"citations": bad})
+        assert info.value.failures == [(0, None, "malformed-citation", LIST_MESSAGE)]
+        assert str(info.value).splitlines()[1] == (
+            f"citation list: malformed-citation ({LIST_MESSAGE})"
+        )
+    assert len(strict({"citations": [good] * 8})) == 8
+    assert strict({}) == [] and strict({"citations": None}) == []
+    # a default call stays as it is today
+    for value in ([], 0, "", False, {}, "abc"):
+        assert default({"citations": value}) == []
+    with pytest.raises(
+        TypeError
+    ):  # today's behaviour for an int, pinned and not fixed here
+        default({"citations": 5})
+    assert (
+        len(default({"citations": [good] * 9})) == 9
+    )  # one row per citation, never []
+
+
+def test_hard_fail_reports_all_failures_and_fills_the_cache(repo):
+    from superclaude.cli.review import findings as fnd
+
+    _tmp, root = repo
+    root = root.resolve()
+    snap = {"src/a.py", "src/nope.py"}
+    finding = {
+        "citations": [
+            _cit("src/nope.py"),
+            _cit("src/a.py", 2, 9),
+            _cit("src/a.py", 1, 1, "words that are not in the file"),
+            _cit("src/a.py", 1, 2, "alpha beta gamma delta"),
+        ]
+    }
+    default_cache: dict = {}
+    fnd.check_finding_citations(finding, snap, root, default_cache)
+    strict_cache: dict = {}
+    with pytest.raises(fnd.CitationCheckError) as info:
+        fnd.check_finding_citations(finding, snap, root, strict_cache, hard_fail=True)
+    assert [f[0] for f in info.value.failures] == [1, 2, 3]
+    assert strict_cache == default_cache
+    assert str(info.value).splitlines()[0] == "3 citation(s) failed the strict check"
+    # two malformed members and one missing file give three rows; the malformed ones are never read
+    mixed = {"citations": [{"role": "x"}, _cit("src/nope.py"), "not a dict"]}
+    cache: dict = {}
+    with pytest.raises(fnd.CitationCheckError) as info:
+        fnd.check_finding_citations(mixed, snap, root, cache, hard_fail=True)
+    assert [(f[0], f[2]) for f in info.value.failures] == [
+        (1, "malformed-citation"),
+        (2, "missing-file"),
+        (3, "malformed-citation"),
+    ]
+    assert set(cache) == {"src/nope.py"}
+
+
+def test_hard_fail_passes_a_clean_finding_unchanged(repo):
+    from superclaude.cli.review import findings as fnd
+
+    _tmp, root = repo
+    root = root.resolve()
+    snap = {"src/a.py"}
+    finding = {
+        "citations": [
+            _cit("src/a.py", 1, 2, "alpha beta gamma delta"),
+            _cit("src/a.py", 3, 3),  # the last line of the file
+            _cit(
+                "src/a.py", 2, 3, "second   line here\nthird line"
+            ),  # two lines, other spacing
+        ]
+    }
+    rows = fnd.check_finding_citations(finding, snap, root, {})
+    assert [r[2] for r in rows] == [None, None, None]
+    strict = fnd.check_finding_citations(finding, snap, root, {}, hard_fail=True)
+    assert strict == rows
+
+
+def test_default_and_explicit_false_only_flag(repo):
+    from superclaude.cli.review import findings as fnd
+
+    _tmp, root = repo
+    root = root.resolve()
+    snap = {"src/a.py"}
+    finding = {"citations": [_cit("src/nope.py"), _cit("src/a.py", 2, 9)]}
+    default = fnd.check_finding_citations(finding, snap, root, {})
+    explicit = fnd.check_finding_citations(finding, snap, root, {}, hard_fail=False)
+    assert default == explicit
+    assert [r[2] for r in default] == ["missing-file", "out-of-range"]
+
+
+def test_hard_fail_retry_needs_a_fresh_cache(repo):
+    from superclaude.cli.review import findings as fnd
+
+    _tmp, root = repo
+    root = root.resolve()
+    snap = {"src/late.py"}
+    finding = {"citations": [_cit("src/late.py")]}
+    old: dict = {}
+    with pytest.raises(fnd.CitationCheckError):
+        fnd.check_finding_citations(finding, snap, root, old, hard_fail=True)
+    (root / "src/late.py").write_text("now there\n")
+    rows = fnd.check_finding_citations(finding, snap, root, {}, hard_fail=True)
+    assert [r[2] for r in rows] == [None]
+    with pytest.raises(fnd.CitationCheckError):  # the old cache keeps the stale flag
+        fnd.check_finding_citations(finding, snap, root, old, hard_fail=True)
+
+
+def test_unresolved_root_reports_outside_root(repo):
+    """Characterization: a relative root flags every citation, which is why strict callers pass root.resolve()."""
+    from superclaude.cli.review import findings as fnd
+
+    rows = fnd.check_finding_citations(
+        {"citations": [_cit("src/a.py")]}, {"src/a.py"}, Path("."), {}
+    )
+    assert [(r[2], r[3]) for r in rows] == [("missing-file", "outside-root")]

git status --short -- src tests docs (earlier tasks edited findings.py, findings_v2.py and three other test files):
 M src/superclaude/cli/review/findings.py
 M src/superclaude/cli/review/findings_v2.py
 M tests/review/test_review_cluster.py
 M tests/review/test_review_findings_v2.py
 M tests/review/test_review_manifest.py
 M tests/review/test_review_verify_citations.py

=== new file (evidence): .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/t8-base-fail.md
# Task 8: the new tests on the untouched source

Run on the clean copy of the branch head (`./base-copy.md`) with only `tests/review/test_review_verify_citations.py` replaced by the edited file (restored to the head content afterwards):

`PYTHONPATH=/tmp/sc-1041-base/src uv run --project <repo> --no-sync pytest tests/review/test_review_verify_citations.py -q -p no:cacheprovider`

Result: `13 failed, 10 passed in 1.41s`. The 10 passed are the 9 tests that were in the file before the edit plus the new characterization test, so the other tests of the file still ran.

Failures (the strict tests fail inside their own bodies, none is a collection error):
- 11 tests: `AttributeError: module 'superclaude.cli.review.findings' has no attribute 'CitationCheckError'` (the 8 parameters of `test_hard_fail_raises_for_each_defined_problem`, `test_hard_fail_rejects_an_invalid_citation_list`, `test_hard_fail_reports_all_failures_and_fills_the_cache`, `test_hard_fail_retry_needs_a_fresh_cache`)
- 2 tests: `TypeError: check_finding_citations() got an unexpected keyword argument 'hard_fail'` (`test_hard_fail_passes_a_clean_finding_unchanged`, `test_default_and_explicit_false_only_flag`)

Characterization test (passes on the untouched source, as intended): `test_unresolved_root_reports_outside_root PASSED`.

On the edited tree: `uv run pytest tests/review/test_review_verify_citations.py -q` gives `23 passed in 1.86s`; `uv run ruff check` gives `All checks passed!`; `ruff format` leaves the file unchanged. Existing tests of the file are not edited (the diff only adds an import and new tests at the end).

Code under test: src/superclaude/cli/review/findings.py lines 123-146 (check_citation_shape), 149-169, 172-206 (check_citation_file), 209-274 (CitationCheckError and check_finding_citations); read from disk.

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
