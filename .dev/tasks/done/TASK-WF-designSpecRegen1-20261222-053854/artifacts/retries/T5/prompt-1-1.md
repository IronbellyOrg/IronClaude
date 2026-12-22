f408c80b84366c622a8b18b88206c78da18e0c87
Review one task for spec compliance.

Task brief: ## Task 5: Add the decide grouping tests T4 and T4b to the cluster test file

Depends on: Task 3

Covers: REQ-1041002

Edit only `tests/review/test_review_cluster.py`. The code under test is `annotate` and `PRIMARY_ROLES` in `src/superclaude/cli/review/cluster.py` (lines 67 and 126-147), which already uses the first citation when the lens has no preferred role. Add `test_decide_finding_uses_first_citation_as_primary`, a characterization test that also passes on the untouched source, with three parameters: a resolved first citation (roles `source` then `spec`) gives primary index 0 and a non-empty fingerprint; an unresolved first citation gives `fp is None`; an anchor-only finding gives no primary citation. It also asserts `"decide" not in cl.PRIMARY_ROLES` and that two decide findings on `src/a.py` lines 10 and 12 with equal refs share one cluster. Add `test_parsed_decide_block_clusters_by_first_citation`: build a real findings-v2 report with lens `decide`, parse it with `parse_block` and then cluster the parsed findings, for a resolved first citation, an unresolved first citation followed by a resolved one, and an anchor-only finding; a block with lens `decide` over lines that carry no lens clusters identically to lines that carry `decide`. Never build a parsed block by hand to skip the validator. Use the existing tests at lines 233 and 274 as the style guide.

Run the file against the clean copy of `./artifacts/base-copy.md` and save summary and failure lines to `./artifacts/t5-base-fail.md`.

Acceptance criteria:
- `uv run pytest tests/review/test_review_cluster.py -q` passes with both new tests included; `cluster.py` is unchanged.
- `./artifacts/t5-base-fail.md` shows the parsed-block test failing on the untouched source at parsing and the characterization test passing there, each labelled.
- The fingerprint rule and `PRIMARY_ROLES` are not changed.
- `uv run ruff check tests/review/test_review_cluster.py` is clean.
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
Start sha: f408c80b84366c622a8b18b88206c78da18e0c87
Diff against the start snapshot: git diff <start tree> -- tests/review/test_review_cluster.py
diff --git a/tests/review/test_review_cluster.py b/tests/review/test_review_cluster.py
index 6bf14c382..7bf232bd7 100644
--- a/tests/review/test_review_cluster.py
+++ b/tests/review/test_review_cluster.py
@@ -15,6 +15,7 @@ import pytest
 from test_review_cli import A_S1, A_S3, SEEDED, finding, report
 
 from superclaude.cli.review import cluster as cl
+from superclaude.cli.review import findings_v2 as v2
 
 SNAP = ["src/a.py", "src/b.py", "plan.md", "spec.md"]
 MODULE = Path(cl.__file__)
@@ -293,6 +294,88 @@ def test_finding_without_citations_has_no_primary_and_stays_alone():
     assert out["clusters"][0]["members"][0]["primary_citation"] is None
 
 
+def _decide(fid, cits, refs=("REQ-1",)):
+    if cits is None:  # an anchor-only finding
+        return {
+            "id": fid,
+            "severity": "MAJOR",
+            "blocking": True,
+            "category": "other",
+            "anchor": "an anchor quote of enough length",
+            "claim": "x",
+            "refs": list(refs),
+            "lens": "decide",
+        }
+    return fnd(fid, *cits, refs=refs, lens="decide")
+
+
+@pytest.mark.parametrize(
+    "cits, index, has_fp",
+    [
+        pytest.param(
+            [cit("src/a.py", 10, role="source"), cit("spec.md", 1, role="spec")],
+            0,
+            True,
+            id="resolved-first",
+        ),
+        pytest.param(
+            [cit("src/gone.py", 10, role="source"), cit("spec.md", 1, role="spec")],
+            0,
+            False,
+            id="unresolved-first",
+        ),
+        pytest.param(None, None, False, id="anchor-only"),
+    ],
+)
+def test_decide_finding_uses_first_citation_as_primary(cits, index, has_fp):
+    """Characterization: passes before and after the decide lens is accepted; no PRIMARY_ROLES entry is needed."""
+    assert "decide" not in cl.PRIMARY_ROLES
+    view = cl.annotate(_decide("A", cits), set(SNAP))
+    if index is None:
+        assert view["primary_citation"] is None
+    else:
+        assert view["primary_citation"]["index"] == index
+    assert bool(view["fp"]) is has_fp
+    assert (view["fp"] is None) is (not has_fp)
+    out = cl.cluster_v2(
+        [
+            rec("r1", 1, fnd("A", cit("src/a.py", 10), refs=["REQ-1"], lens="decide")),
+            rec("r2", 2, fnd("B", cit("src/a.py", 12), refs=["REQ-1"], lens="decide")),
+        ],
+        SNAP,
+    )
+    assert ids(out) == [[("r1", "A"), ("r2", "B")]]
+
+
+def _v2_text(*lines):
+    body = "\n".join(json.dumps(x) for x in lines)
+    return f"review: 1 of 1\n\n## Findings block\n\n```findings-v2\n{body}\n```\n"
+
+
+def test_parsed_decide_block_clusters_by_first_citation():
+    lines = [
+        _decide("A", [cit("src/a.py", 10)]),
+        _decide("B", [cit("src/gone.py", 10), cit("src/a.py", 10)]),
+        _decide("C", None),
+    ]
+    parsed = v2.parse_block(_v2_text(*lines))
+    assert parsed["state"] == "complete", parsed["errors"]
+    views = {f["id"]: cl.annotate(f, set(SNAP)) for f in parsed["findings"]}
+    assert views["A"]["primary_citation"]["index"] == 0 and views["A"]["fp"]
+    assert views["B"]["primary_citation"]["index"] == 0 and views["B"]["fp"] is None
+    assert views["C"]["primary_citation"] is None and views["C"]["fp"] is None
+    # a block lens over lines that carry no lens of their own clusters the same way
+    bare = [{k: v for k, v in f.items() if k != "lens"} for f in lines]
+    inherited = v2.parse_block(_v2_text(*bare), lens="decide")
+    assert inherited["state"] == "complete", inherited["errors"]
+
+    def shape(block):
+        out = cl.cluster_v2([("r1", 1, block, None)], SNAP)
+        return [(m["id"], m["fp"]) for c in out["clusters"] for m in c["members"]]
+
+    assert shape(inherited) == shape(parsed)
+
+
 # ------------------------------------------------------------ cluster_agreement, support, representative
 
 

git status --short -- src tests docs (earlier tasks edited findings_v2.py, test_review_manifest.py and test_review_findings_v2.py):
 M src/superclaude/cli/review/findings_v2.py
 M tests/review/test_review_cluster.py
 M tests/review/test_review_findings_v2.py
 M tests/review/test_review_manifest.py

=== new file (evidence): .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/t5-base-fail.md
# Task 5: the new tests on the untouched source

Run on the clean copy of the branch head (`./base-copy.md`) with only `tests/review/test_review_cluster.py` replaced by the edited file (restored to the head content afterwards):

`PYTHONPATH=/tmp/sc-1041-base/src uv run --project <repo> --no-sync pytest tests/review/test_review_cluster.py -q -p no:cacheprovider -v`

Result: `1 failed, 116 passed in 2.99s`.

Characterization test (passes on the untouched source, as intended; three parameters):
- `test_decide_finding_uses_first_citation_as_primary[resolved-first] PASSED`
- `test_decide_finding_uses_first_citation_as_primary[unresolved-first] PASSED`
- `test_decide_finding_uses_first_citation_as_primary[anchor-only] PASSED`

Parsed-block test (fails on the untouched source, at parsing, because the lens is refused):
- `FAILED tests/review/test_review_cluster.py::test_parsed_decide_block_clusters_by_first_citation`: `assert 'invalid' == 'complete'`, with parse errors `{'line': 6, 'msg': 'lens must be spec, reflect-pre or reflect-post'}` for every decide line.

On the edited tree: `uv run pytest tests/review/test_review_cluster.py -q` gives `117 passed in 2.61s`; `uv run ruff check` gives `All checks passed!`; `ruff format --check` gives `1 file already formatted`. `cluster.py` is unchanged (`git status` lists it as untouched).

Code under test: src/superclaude/cli/review/cluster.py lines 67-71 (PRIMARY_ROLES) and 126-154 (annotate), unchanged; src/superclaude/cli/review/findings_v2.py lines 39 and 104-109 (read from disk).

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
