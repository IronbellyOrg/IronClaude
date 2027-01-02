## pre-compactSweep-20261230045019

Plan review of issue 939: FAIL, 6 blocking. Pattern: assertions assigned to a later task than the one that breaks them, and "exactly once" or "only" checks written without grepping the report for other places the same text prints.

## pre-compactSweep2-20261230053320

Second plan review of issue 939: FAIL, 1 blocking. Pattern: a repair that narrows one rule (which cells are cut) without checking the other places that state it.
