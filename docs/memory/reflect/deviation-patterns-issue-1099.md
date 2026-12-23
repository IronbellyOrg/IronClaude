# Reflect deviation patterns: issue-1099

## pre-designSpec-20261222215123 (UC-1, plan for the progress bars and KPIs of issue 1099, 2026-12-22)
- Recurring pattern: a plan promises that existing callers or tests "pass unchanged" while adding a key to a payload that other tests pin exactly (here a 15-key set and a golden map); search the tests that pin the shape, not only the callers of the function.
- Recurring pattern: a spec step with a fallback (shrink a second list when the first cut is not enough) is dropped when the plan task states a stronger invariant ("only the new key differs"); read each task's invariant sentence against every spec step that must break it.
- Recurring pattern: a task's check needs data that the task's own declared input cannot hold (a ledger-only parser asked to count a task that has no ledger record), and an allow-list test forbids the reads that a later task needs; trace each check to the inputs its task declares.
- Process note: reviewer 1's findings block failed the first parse (claims over 300 characters) and needed the one re-ask; the two advocates agreed on 23 of 25 points, the invariant probe's HIGH items were all about how the repairs interact, and one citation in the report draft was dropped by the second validator pass.
- Full review: .dev/reflect/pre-designSpec-20261222215123/REPORT.md

## pre-designSpecR1-20261222230433 (UC-1, regenerated plan for issue 1099, second review, 2026-12-23)
- Recurring pattern: a repair written to fix a review finding adds a new check that cannot pass (a size fixture that the first cut step already empties, an AST test that no other module may assign a name that ten modules already assign); run each new check once against the repository or the spec before it enters the plan.
- Recurring pattern: a closed vocabulary (the `reason` enum) is closed in the data model while later tasks add new words to it; list every word the tasks use against the enum in the same pass.
- Recurring pattern: acceptance checks written from memory of the spec drift on one word (`running` against `blocked`, "known over discovered" against "active plus unknown"); quote the spec line next to the check.
- Process note: both findings blocks were valid on first parse; the advocates agreed on 17 of 20 points by the hybrid count (strict label equality 0.65); two blocking findings came from the invariant probe and were checked by the orchestrator against the repository.
- Full review: .dev/reflect/pre-designSpecR1-20261222230433/REPORT.md
