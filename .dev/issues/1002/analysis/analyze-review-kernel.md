# Analysis (deep): review kernel for #1002 (RP-5)

Scope: `src/superclaude/cli/review/` on `origin/integration` at `ef96fe409`, plus the stoprule skill script and the RP-4 plan read from `origin/ironbelly/issue-1001`. Tools: git show, git grep, gh (read-only). codegraph and auggie were not used; Read/Grep only, and the checkout is older than integration, so every file was read with `git show`.

## 1. Structure of the shared model today

- `findings.py` is the v1 core. `_check_finding` (lines 90-121) enforces id, severity, `blocking` boolean, "a MINOR finding cannot be blocking", category, a flat `anchor` of 12 to 200 characters, optional `anchor2`, up to 8 `refs`, and a `claim` of up to 300. It has no `citations`. `parse_block` (lines 124 on) accepts `prior` lines (resolved, open, regressed) and returns `findings` and `priors`. An empty block is accepted.
- `findings_v2.py` imports six private helpers from v1 (`_HEAD_FINDINGS`, `_ID`, `CATEGORIES`, `SEVERITIES`, `_blocks_after`, `_check_flat`; lines 15-22). Its `check_finding` makes `anchor` optional when `citations` exist (122-126), ties `blocking` to severity when `reflect_category` is set (161-162), and `parse` refuses `prior` lines (279-282) and an empty block unless every assigned coverage row was observed.
- `ledger.py` consumes only the v1 parser: `merge_round` calls `fnd.parse_block`, `fnd.annotate` locates each finding's `anchor` in the document text, and rows store `anchor`, `span`, `refs`, `claim`. Refusal exists for a round with no valid block (`ledger.py:150-157`). The cap is `cap_reviews` (default 3) and the decision is at `ledger.py:93-96`.
- `verify_cmd._check` (42-73) checks a citation dict against a snapshot set and a root: not in snapshot, outside root, unreadable, out of range, quote not found. It returns `(flag, reason)`; `verify-citations` reports flags and does not fail (advisory).
- Readers of `citations` today: `cluster.py`, `card_convert.py`, `verify_cmd.py`, `findings_v2.py`. The ledger does not read them.

## 2. Findings that change the plan

1. **A core `citations` field reaches into the ledger, not only the parser.** `annotate` and the ledger row both depend on `anchor` being located in the document. G5 rule 1 (RP-4 C3: the core accepts a missing anchor only when a citation validates) means a finding without `anchor` must still get a `span`, a fingerprint and a clustering key. Today it cannot. RP-5 therefore edits `findings.py` (`_check_finding`, `annotate`, `same_defect` or its caller) and likely `ledger.py` row building. The issue's allowed-file note ("findings.py only if D1 changes the shared grading statement") is too narrow. Risk: medium-high, because the ledger's row identity and the re-find logic sit on this path.
2. **The citation check cannot be lifted unchanged.** `_check` needs a snapshot set and a root, which a core finding in a ledger run does not have today. The shared function needs a defined way to get them, or a mode without a snapshot. #1041 also wants a `hard_fail` parameter. To avoid a second copy, RP-5 should build the function with an explicit `hard_fail` default of flag-only and leave the parameter's use to #1041, or the two issues disagree on the signature. Settle the signature in the design step, before either is coded.
3. **The round-trip is wider than one test.** From RP-4 section 3: compare the derivable counts; one refusal test per case stoprule refuses that `ledger.py:150-157` does not cover (RP-5 must read `stoprule.py` to list them, RP-4 marks that UNVERIFIED); a shared-cap versus stoprule-cap agreement test (3 reviews, 2 fix cycles) that must not mix in reflect's `_REFLECT_MAX_REVIEWERS = 3`; and a map from stoprule's `prior` statuses to `open`, `resolved_check`, `resolved`, `regressed`, `deferred`. The fixture has all `prior: null`, so scaffolded prior records are needed, marked as scaffolding.
4. **The digest field is additive and must stay so.** `new_ledger` returns a fixed dict (`ledger.py:37-38`) and `load` must still read a ledger without the field. A later `ledger/2` (#1040) must not be blocked. Choosing what the digest covers is left to RP-5 (RP-4 row 4). Unmapped stoprule content (outside-scope count, rubric hash, model provenance) stays in stoprule per RP-4 rows 1, 3, 6.
5. **Round-trip may fail by design.** If a sealed stoprule ledger cannot be represented without losing the seal, N2 says card D1 is asked again on #992; no agent rewords 520 AC1b. The plan should state in advance which loss is acceptable (counts only) and which is not (verdict).
6. **One unlisted test edit.** `tests/review/test_review_default_template.py:41` asserts `template_id == name == "wonsol"`; RP-4 (D5-A) tells RP-5 to relax it, and to read three more tests that name `wonsol` (`:74`, `test_review_panel.py:360`, `test_review_panel_live7.py:44`). These files are outside the allowed list.
7. **G5 test placement.** The four rules are pinned in `test_review_findings.py` and `test_review_findings_v2.py`. Rule 4 (MAJOR blocking) is the one most likely to be mis-scoped: PR 582's consequence grading says a MAJOR may be non-blocking, v2 with `reflect_category` forbids that. RP-4 direction: consequence grading stays the core rule; reflect's stricter rule stays in the extension. Reflect code is off limits (N1), so the test must exercise `findings_v2` directly and not touch `src/superclaude/cli/reflect/`.
8. **Where the grading statement lives is unsettled.** No file in `src/superclaude/cli/review/` states it. Candidates: a docstring in `findings.py`, or a reference doc. The choice affects the allowed-file list and #1043 and RP-12 which read it.

## 3. Dependencies and gates

- RP-4 plan (PR 1067, open): needed for the fixture (6.4), the narrowing (C3) and the D5 test edit (6.5). The owner lifted the wait-for-close rule, but the plan text is read from a branch, so a change in review of PR 1067 can change this issue.
- RP-3 (PR 1064): RP-4 lists it as an unmerged input; no direct need here.
- #1041 reuses RP-5's check; #1043 follows after G5. Neither exists in code on integration (`verify_cmd.py` has no `hard_fail`).
- PR 953 and PR 951 (open) move gate inputs; rerun G-A if either merges.
- Reflect diff gate and contract gate: reflect files are referenced only by tests; the work needs no reflect edit, so both gates should print nothing on a branch cut from integration.

## 4. Size and effort

Four deliverables, roughly 600 to 1,000 changed lines with tests; the 800-line limit in the body is tight and the "Size M" is low. Estimate 24 hours: 6 for reading stoprule.py and settling the digest and status map, 6 for the core `citations` and anchor change with ledger fallout, 4 for the shared citation function and `verify-citations` regression, 4 for the four G5 tests and the grading statement, 4 for the G-A gate, review and PR. Complex under the rubric: more than 16 hours and more than one subsystem (parser, ledger, citation check, stoprule bridge).

## 5. Recommended handling

- Brainstorm then `/sc:design` before code, with RP-4 PR 1067 pinned at a commit.
- Ask the owner to widen the allowed files for: `tests/review/test_review_default_template.py` and the three other `wonsol` tests, a new fixture folder under `tests/review/fixtures/`, a new shared module under `src/superclaude/cli/review/` if the citation check needs one, and a larger line limit (suggest 1,200). This is an owner decision, not an agent one.
- State up front in the design which stoprule content is mapped (counts, statuses, digest) and which stays out, so the round-trip pass/fail line is fixed before it runs.

Not verified: exit codes and the full refusal list of `stoprule.py`; the exact digest scope; whether the fixture maps without loss.
