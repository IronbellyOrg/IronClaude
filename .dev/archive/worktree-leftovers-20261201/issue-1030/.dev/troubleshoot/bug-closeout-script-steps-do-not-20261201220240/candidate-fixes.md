# Candidate fixes

Verdict: **competing placements, one diagnosis** (corrected after validation: the first version of this file said consensus and skipped the adversarial debate; the evidence validator's rule A5 fired and the parent agreed that the placement differences were a real disagreement on mechanism, so Wave 4 was run).

The four cards (Tier 1, root-cause-analyst, refactoring-expert, quality-engineer) agree on the diagnosis (no step of `settle.sh` tests merge state) and on the token (`not_merged`). They differ on where each gate goes. Three standalone proposals were written under `fix-proposals/` and debated with the adversarial protocol (quick depth, three advocates, dual-pass rubric scoring).

| # | Fix | Cards behind it | Combined score |
|---|---|---|---|
| F1 | One shared `require_merged` function, extra evidence read before `mktemp`, task gate before `not_reached`, `entry --pr` required at parse | Tier 1, root-cause-analyst | 0.831 |
| F2 | Inline predicate in `load_pr`, evidence read moved above `mktemp`, task gate before `not_reached`, `entry --pr` required at parse | refactoring-expert | 0.829 |
| F3 | Inline predicate in `load_pr`, evidence gate on the existing `tpr` read, task gate after `not_reached`, `entry --pr` optional at parse and required after the `--match differs` check | quality-engineer | 0.866 (chosen) |

Outcome: Variant 3 won the base by the tiebreaker (8 diff points won against 1 and 0). All three advocates verified that only Variant 3 keeps `calls[:5] == EXPECTED_EVIDENCE_CALLS` (`tests/skills/test_closeout_protocol.py:2607`), the task `not_reached` test (`:3013-3019`) and the entry `--match differs` tests (`:2905`, `:3134`); the other two conceded. Merged output: `adversarial/merged-output.md` (Variant 3 plus ten planned changes from the debate).

Verdict labels per cluster: F3 consensus winner after debate; F1 and F2 outliers on placement. Split-pending clusters: none.
