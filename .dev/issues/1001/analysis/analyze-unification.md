# Analysis for #1001: unification plan inputs (deep, architecture focus)

Codegraph: index_state=unavailable (no codegraph tool in this worker; degraded: used git show, git grep and Read against `origin/integration` at ef96fe409, 2026-12-02). Read-only; no code was changed.

## Scope

The plan is a document, so the analysis checks the code facts it must record and the gaps left by out-of-date body text.

## Findings

1. **Input state (info).** All blocking owner cards are answered on #992 (D1, D4, D5, D11 and the other eight). RP-1 (PR #1055) and RP-2 (PR #1058) are merged. RP-3 (PR #1064) is open, its inventory file is on `origin/ironbelly/issue-1000` only. The plan can cite RP-3 only as pending, and must record a durable path for the inventory.
2. **Two finding models (medium).** `findings_v2.py` imports v1's private helpers (`_HEAD_FINDINGS`, `_ID`, `CATEGORIES`, `SEVERITIES`, `_blocks_after`, `_check_flat`, lines 15-22) and adds 7 fields. `self_confidence` is parsed at line 178 and `channel_of` defined at line 190; neither has a reader outside v2 and its tests (fixtures only carry `self_confidence` as data). The Convergence section needs a fate for each of the 7 fields: `citations`, `lens`, `deviation_class`, `reflect_category`, `coverage_rows`, `self_confidence`, `channel`. The 4 rule differences (anchor optional with citations; prior lines refused; empty block needs coverage proof; `reflect_category` forces MAJOR to blocking) go to RP-5 (#1002).
3. **Path-blind ledger (medium).** `ledger.py` rows carry `span` and `span2` (lines 196-197) with no file; the plan names `ledger/2` and owner #1040. Parser consolidation owner is #1043.
4. **Stoprule mapping (medium).** The #940 port list marks 11 contracts "pending Clay's approval"; stoprule's ledger maps to `review-ledger/1` only "in part" (`findings.md:554`). OQ-7 (`findings.md:117`, owner "the #549 plan owner") has no owner because #549 is closed as not planned (row S10); RP-4 must name one and a date, and must not write an agent pick in place of an answer.
5. **Stoprule fixture (low, resolved in part).** Stoprule is committed (issue 1035). Fixtures exist at `tests/skills/fixtures/stoprule/ctl-r1/` and `tests/review/fixtures/reflect_cards/synthetic-stoprule.yaml`; the plan should choose one for RP-5 and say why. No recorded stoprule report was found under `.dev/research/spec-panel-variants-877/`.
6. **Default pin (medium).** `tests/review/test_review_default_template.py:41` pins `wonsol`; D5-a requires the plan to record a change so it asserts only that the pointer resolves. The default itself does not change.
7. **Engine cutover (info).** `SKILL.md:309-328`: legacy default, panel code never called under legacy, `panel` rejected today; `_REFLECT_MAX_REVIEWERS = 3` (`panel.py:73`). D3-b and D7 or D8 gate RP-10's flip.
8. **Gate input drift (low).** PR #953 and #951 are open; RP-1's baseline ran at `0a1a8f8de`, integration is now ef96fe409, and issue 1048 changed spec-panel's review-loop wording (`f0dc30801`). Re-run G-A at claim time.

## Recommendations

- Rewrite the body's Pick-up note: drop "#1000 closed and PR merged" and the "D11 may be provisional" wording; replace F4, F5 and the "Not verified" list.
- Cite RP-1's record and RP-2's `docs/reference/review-panel-callers.md` as inputs.
- Plan size stays about 500 changed lines or fewer; risk is wrong quoting of owner words, so quote from the #992 card text, not from memory.
