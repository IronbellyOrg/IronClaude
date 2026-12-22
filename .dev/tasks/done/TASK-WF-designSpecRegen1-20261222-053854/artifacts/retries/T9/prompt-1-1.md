3f63517e3b946b7f0dd54dfdfbe23052ceefc81d
Review one task for spec compliance.

Task brief: ## Task 9: Pin the default verify-citations output with the base constants

Depends on: Task 1, Task 7

Covers: REQ-1041003

Edit only `tests/review/test_review_verify_citations.py`. Add `test_default_output_is_byte_identical`, a characterization test that passes on the untouched source. For the default run of the `repo` fixture and for the `--coverage` run of `test_a_coverage_linked_finding_is_checked_when_the_context_is_given` (card `r3`, output folder `out2`), assert that the sha256 of `panel/precheck.json` equals the literal captured in `./artifacts/base-constants.md`, that the console output equals the captured bytes with only the `written` path filled from the test's own output folder (`src/superclaude/cli/review/verify_cmd.py:139-144`), that the cards are unchanged, and that exactly one output file, `precheck.json`, is written. A comment names where the constants were captured. The test passes on the tree edited by Task 7 with literals captured before any edit, which shows the command output on its existing fixtures is unchanged.

Acceptance criteria:
- `uv run pytest tests/review/test_review_verify_citations.py -q` passes and `review verify-citations` output is unchanged on its existing fixtures, proved by literal digests and console bytes.
- The literals equal the values in `./artifacts/base-constants.md` and no value is regenerated from the edited code.
- The same test file run against the clean copy of `./artifacts/base-copy.md` passes this test too, with the summary line saved in `./artifacts/t9-base-pass.md`.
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
Start sha: 3f63517e3b946b7f0dd54dfdfbe23052ceefc81d
Diff against the start snapshot: git diff <start tree> -- tests/review/test_review_verify_citations.py (Task 9 only; Task 8 is already in the start tree)
diff --git a/tests/review/test_review_verify_citations.py b/tests/review/test_review_verify_citations.py
index 5cd567415..406e9b630 100644
--- a/tests/review/test_review_verify_citations.py
+++ b/tests/review/test_review_verify_citations.py
@@ -2,6 +2,7 @@
 
 from __future__ import annotations
 
+import hashlib
 import json
 from pathlib import Path
 
@@ -440,6 +441,50 @@ def test_hard_fail_retry_needs_a_fresh_cache(repo):
         fnd.check_finding_citations(finding, snap, root, old, hard_fail=True)
 
 
+# Captured once on the untouched base (branch head 7efa22639, base gate green) by capture_base_constants.py of
+# the plan package TASK-WF-designSpecRegen1-20261222-053854, before any edit; never regenerated from edited code.
+DEFAULT_RUN_PRECHECK_SHA256 = (
+    "cbab71368aed3b9757496fcef9be4391a5d52cb3adf3ad6ff8973a886614a2a3"
+)
+DEFAULT_RUN_CONSOLE = (
+    '{"checked": 6, "flagged": 5, "written": "<OUT>/panel/precheck.json"}\n'
+)
+COVERAGE_RUN_PRECHECK_SHA256 = (
+    "8f9a0c512e0371a516ad77ee0d14bb712cfc6375a7cb1d7043cde774045b4871"
+)
+COVERAGE_RUN_CONSOLE = (
+    '{"checked": 7, "flagged": 6, "written": "<OUT>/panel/precheck.json"}\n'
+)
+
+
+def test_default_output_is_byte_identical(repo):
+    """Characterization: `review verify-citations` output on its existing fixtures is pinned by base literals."""
+    tmp, root = repo
+    cards = {p.name: p.read_bytes() for p in (tmp / "cards").iterdir()}
+    res = _run(tmp, root)
+    assert res.exit_code == 0, res.output
+    out = tmp / "out"
+    precheck = (out / "panel/precheck.json").read_bytes()
+    assert hashlib.sha256(precheck).hexdigest() == DEFAULT_RUN_PRECHECK_SHA256
+    assert res.output == DEFAULT_RUN_CONSOLE.replace("<OUT>", str(out))
+    assert {p.name: p.read_bytes() for p in (tmp / "cards").iterdir()} == cards
+    assert [p.name for p in out.rglob("*") if p.is_file()] == ["precheck.json"]
+    # the --coverage run of test_a_coverage_linked_finding_is_checked_when_the_context_is_given
+    row = json.loads(_line("COV", "src/nope.py", 1, 1))
+    row["coverage_rows"] = ["R-1"]
+    (tmp / "cards/r3.md").write_text(_card(json.dumps(row)))
+    cover = tmp / "coverage.json"
+    entry = {"assigned": ["R-1"], "observed": ["R-1"]}
+    cover.write_text(json.dumps({"r1": {}, "r2": {}, "r3": entry}))
+    res = _run(tmp, root, "--coverage", str(cover), out="out2")
+    assert res.exit_code == 0, res.output
+    out2 = tmp / "out2"
+    precheck = (out2 / "panel/precheck.json").read_bytes()
+    assert hashlib.sha256(precheck).hexdigest() == COVERAGE_RUN_PRECHECK_SHA256
+    assert res.output == COVERAGE_RUN_CONSOLE.replace("<OUT>", str(out2))
+    assert [p.name for p in out2.rglob("*") if p.is_file()] == ["precheck.json"]
+
+
 def test_unresolved_root_reports_outside_root(repo):
     """Characterization: a relative root flags every citation, which is why strict callers pass root.resolve()."""
     from superclaude.cli.review import findings as fnd

git status --short -- src tests docs:
 M src/superclaude/cli/review/findings.py
 M src/superclaude/cli/review/findings_v2.py
 M tests/review/test_review_cluster.py
 M tests/review/test_review_findings_v2.py
 M tests/review/test_review_manifest.py
 M tests/review/test_review_verify_citations.py

=== new file (evidence): .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/t9-base-pass.md
# Task 9: the default-output pin on the untouched source

Run on the clean copy of the branch head (`./base-copy.md`) with only `tests/review/test_review_verify_citations.py` replaced by the edited file (restored to the head content afterwards):

`PYTHONPATH=/tmp/sc-1041-base/src uv run --project <repo> --no-sync pytest tests/review/test_review_verify_citations.py -q -p no:cacheprovider -k byte_identical -v`

Result: `2 passed, 22 deselected in 1.41s`, with `test_default_output_is_byte_identical PASSED` on the untouched source (it is a characterization test, so it is expected to pass there) and, on the edited tree, `uv run pytest tests/review/test_review_verify_citations.py -q` gives `24 passed in 1.72s`.

The literals in the test equal the values in `./base-constants.md`: `cbab71368aed3b9757496fcef9be4391a5d52cb3adf3ad6ff8973a886614a2a3` and `8f9a0c512e0371a516ad77ee0d14bb712cfc6375a7cb1d7043cde774045b4871`, with the console lines `{"checked": 6, "flagged": 5, ...}` and `{"checked": 7, "flagged": 6, ...}`. `uv run ruff check tests/review/test_review_verify_citations.py` gives `All checks passed!`.

Constants file read from disk: .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/base-constants.md (table rows with the two precheck digests, the two console lines and the manifest digest).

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
