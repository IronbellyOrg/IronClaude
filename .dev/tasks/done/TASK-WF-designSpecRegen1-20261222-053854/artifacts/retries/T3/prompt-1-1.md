e56a655441254f1886650d0ef088456df3edef26
Review one task for spec compliance.

Task brief: ## Task 3: Add decide to the accepted kinds and build the refusal text from the tuple

Depends on: Task 1

Covers: REQ-1041001

Edit only `src/superclaude/cli/review/findings_v2.py`. Make `LENSES` (line 39) `("spec", "reflect-pre", "reflect-post", "decide")`, appending so the order and meaning of the three existing values do not change. Replace the literal refusal text at line 109 (`lens must be spec, reflect-pre or reflect-post`) by a string built from the tuple, `"lens must be " + ", ".join(LENSES[:-1]) + " or " + LENSES[-1]`, so the exact text becomes `lens must be spec, reflect-pre, reflect-post or decide`. Leave the mismatch rule (lines 104-106), the `deviation_class` rule (required only for `reflect-post`, lines 111-113) and `_one_of` matching untouched. Do not edit `src/superclaude/cli/review/cluster.py`: `PRIMARY_ROLES` gets no `decide` key because `annotate` falls back to the first citation.

Acceptance criteria:
- A findings-v2 line with lens `decide` validates, and an unknown lens (`post`, `Decide`, a non-string) is still refused with exactly `lens must be spec, reflect-pre, reflect-post or decide`.
- A line lens that differs from the block lens is still refused first with the "differs" text.
- The dependents of `check_finding` still pass unedited: `uv run pytest tests/review/test_review_findings_v2.py tests/review/test_review_card_convert.py tests/review/test_review_cross_caller.py tests/review/test_review_findings.py tests/cli/reflect/test_shadow_skill_contract.py -q`, including `test_lens_argument_must_be_a_lens` and `test_table_row` (the `lens` row) of the findings-v2 test file.
- `git diff` of this task touches only `findings_v2.py`; `uv run ruff check src/superclaude/cli/review/findings_v2.py` is clean.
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
Start sha: e56a655441254f1886650d0ef088456df3edef26
Diff against the start snapshot: git diff <start tree> -- src/superclaude/cli/review/findings_v2.py
diff --git a/src/superclaude/cli/review/findings_v2.py b/src/superclaude/cli/review/findings_v2.py
index 96eb73f06..e779c4fb8 100644
--- a/src/superclaude/cli/review/findings_v2.py
+++ b/src/superclaude/cli/review/findings_v2.py
@@ -36,7 +36,7 @@ V1_FIELDS = (
     "refs",
     "claim",
 )
-LENSES = ("spec", "reflect-pre", "reflect-post")
+LENSES = ("spec", "reflect-pre", "reflect-post", "decide")
 CHANNELS = ("defect", "grounding-gap", "advisory")
 DEVIATION_CLASSES = ("authorized", "necessary", "drift", "regression", "none")
 # parse_block returns complete, truncated or invalid; failed and timed_out are for callers.
@@ -106,7 +106,7 @@ def check_finding(
         return f"the line's lens {line_lens!r} differs from the block lens {lens!r}"
     effective = line_lens if line_lens is not None else lens
     if effective is not None and not _one_of(effective, LENSES):
-        return "lens must be spec, reflect-pre or reflect-post"
+        return "lens must be " + ", ".join(LENSES[:-1]) + " or " + LENSES[-1]
 
     dclass = obj.get("deviation_class")
     if dclass is None and effective == "reflect-post":

git status --short -- src tests docs (tracked paths changed since the start of Task 3 are only the files named in this task; Task 2 earlier edited tests/review/test_review_manifest.py):
 M src/superclaude/cli/review/findings_v2.py
 M tests/review/test_review_manifest.py

Run results (this task, all green): uv run pytest tests/review/test_review_findings_v2.py tests/review/test_review_card_convert.py tests/review/test_review_cross_caller.py tests/review/test_review_findings.py tests/cli/reflect/test_shadow_skill_contract.py -q -> 266 passed in 104.14s; test_lens_argument_must_be_a_lens and all test_table_row cases (including the lens row) PASSED; uv run ruff check src/superclaude/cli/review/findings_v2.py -> All checks passed!; ruff format --check -> 1 file already formatted.
Dependents of check_finding read (codegraph callers): parse_block (findings_v2.py:179), card_convert._convert (card_convert.py:179), and tests in test_review_findings_v2.py, test_review_card_convert.py, test_review_findings.py. The old refusal text appears nowhere else in src, tests, docs, scripts or plugins (grep).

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
