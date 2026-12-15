R1 grade=Note at=5 code=scripts/lib/selection.py:373 disagreement=The text lists "the link tables" among the facts `select` reads. The code reads only `plan/link-dependencies.tsv` (and the Dependencies section of `buckets.md`). Wave 5 in `state.py:398-417` also lists `overlaps.tsv`, `same-owner.tsv`, `questions.tsv`, `connected.tsv` and `carryover.tsv`, and `load_inputs` never opens them. A change to any of those marks wave 5 stale without changing the selection.
R2 grade=Note at=55 code=scripts/iterplan.py:392 disagreement=The Stops list gives only the E-ITER-RUN-LOCKED, E-ITER-RUN-NOT-FOUND and E-ITER-OVERWRITE-REFUSED codes. A call without `--run`, or with a bad argument, ends with E-ITER-USAGE and exit 2 before `_select` runs, and the text omits that.

checked: Every row of the table (rules 1-16, in order) against `first_rules`, `decide`, `writers`, `effective_access` and `evidence_logins`. I also checked the reason words and ids against `select_reasons_in` and `select_reasons_out` in `vocabulary.json`. All 15 out reasons and 5 in reasons are present and match in value and order, and rule 14's three reasons map in the order of `FIT_TIER`. I also checked the following:
- the live overlay paragraph against `_overlay_live`, `_snapshot_values` and `live_delta`, plus the stale rule in `state.py` (`@live-overlay`, and the `@rulings:5` kinds list);
- the card and gate ruling paragraph against `apply_card_rulings`;
- the hard-prerequisite sources against `load_inputs`, including the `KEY` regex;
- the four "verb guarantees" bullets against `check` and `decide`;
- the "Rulings that change it" paragraph against `rulings.add`, `_check_value` and `effective`. This covered the approver-only and approver-or-cited kinds, the exit 4 rule for a missing quote, the `person` ruling (wave 6 only), and `answer` (stale, never read);
- the `_select` verb for wave 4 gating, the missing-card refusal, the exit-1 accounting failure with `problems`, `first` and `errors`, and the fact that `selection.tsv` is written only on success;
- `_main`, `open_run`, `hold`, `refuse_if_stopped`, `ends_5`, `_facts` and `Ctx.config` for the Stops list, exits and codes.

I found no disagreement in any rule number, condition, outcome, reason word or exit code.
