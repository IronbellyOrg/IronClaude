## Round 2.5: Invariant Probe (reference)

A single independent fault-finder (sonnet class, neither advocate) probed the emerging consensus in six categories; the full table is `invariant-probe.md` (25 findings: 22 UNADDRESSED, 3 ADDRESSED; HIGH UNADDRESSED: INV-001, INV-008, INV-021, INV-022). The orchestrator re-Read the repository text behind the four HIGH items before relying on them: tests/skills/test_implement_commit_rules.py:119-120 (`hint.endswith("[--commit-tasks]")`), tests/skills/test_implement_severity_static.py:21-27 and :439-453 (every halt/Ruling site line of five protocol files must match exactly one `_ALLOW` entry), src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1644-1660 and :260-285 (with `--spec` and a matching spec hash, `check` re-reads each evidence file from disk against `--root`, default the current directory), and the plan lines the probe cites for `tasks_total`.

## Forced Round (taxonomy level L1, AC-AD5-1)

Level L1 had zero coverage after Round 2 (S-003 and S-004 were not debated). A forced round was dispatched to both advocates.

### Variant A Advocate (forced round)

Variant B's repository-relative citations stay readable when the review moves between checkouts; its explicit file ranges and specification spans give later readers and the evidence validator clearer boundaries for what was examined.

S-003: prefer Variant B's consistent repository-relative form (confidence 98%). The stated contrast is not supported by the saved card: variant-1-original.md line 38 begins its plan citation with `.dev/tasks/to-do/`, not an absolute path; A cannot claim an absolute-path advantage the saved text does not show.

S-004: prefer Variant B's explicit ranges (confidence 96%). variant-2-original.md line 14 states "(236-244) and every Test plan bullet (250-275)." Variant A's category paragraph is easier to skim, but categories alone give the validator less precise reading boundaries. Only these two presentation choices were assessed.

### Variant B Advocate (forced round)

Steelman of A: A's scope paragraph is short, easy to read and names areas B never lists (the plugin build script, the user guide, the development sync rules); line ranges in a scope statement can look more precise than they are, and the validator checks citations, not scope text.

S-003: B's approach is better (confidence 65%): every path relative to the repository root resolves in any checkout. The point is mostly moot: in the stored card A's citations are already repo-relative (variant-1 line 38); the absolute path described by diff row S-003 does not appear in either saved card (the orchestrator normalized paths when it saved the cards).

S-004: B's approach is better (confidence 75%): explicit ranges let a later reader test what "read" means (variant-2 line 16). Concessions: B mixes conclusions into its scope (line 28), some entries have no ranges, and it covers fewer areas than A.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | Variant B | 80% | B's matrix_gaps audit is the only spec-body-versus-matrix check; A concedes it survives the merge (round 2, concessions) |
| S-002 | Variant B | 85% | Graded Blocking/Medium/Note tiers follow the severity rule; A concedes its all-Blocking card gives no lower tier (round 2, response 4) |
| S-003 | Variant B | 65% | Both advocates prefer repository-relative paths in the forced round; the difference is moot in the saved cards |
| S-004 | Variant B | 85% | Both advocates prefer explicit ranges (A 96%, B 75%) |
| C-001 | Both (shared) | 95% | Same finding, same grade; merged into one (R1-2 = R2-F1) |
| C-002 | Variant A | 85% | Both advocates support Blocking: plan:66 requires `tasks_total` from the ledger while preflight forbids a ledger (plan:95-100); B concedes the under-grade |
| C-003 | Variant B | 90% | No input carries the executor's blocked text (plan:66, :88; qa.md:254); A concedes and keeps it Blocking |
| C-004 | Variant A | 95% | test_implement_commit_option.py:136-138 byte-compares plugin and source copies; Tasks 7 to 10 fail their own checks; B widens it to Tasks 9 and 10 |
| C-005 | Variant A | 92% | Guard case 1 (WORKER-CONTRACT.md:16-22) refuses the flag-free resume line; repair via the worker-session recording step (line 64, 349-351); both agree no owner decision (after round 2) |
| C-006 | Variant B | 80% | index.lock has no input token; the lock path and age must be passed in (WORKER-CONTRACT.md:46); A keeps it Medium |
| C-007 | Variant B | 80% | The ledger grammar-example test is required by source.md:256 and planned only as an object-identity check (plan:69) |
| C-008 | Variant B | 75% | Model-run acceptance proved only by text pins; Note |
| C-009 | Variant B | 85% | Banned `=` prefix forms missing from parse; Note |
| C-010 | Variant B | 80% | The matrix audit survives the merge without duplicating covered rows |
| X-001 | Variant A | 85% | Blocking grade for the missing plan input stands |
| X-002 | Variant A | 95% | B never read the implement tests; the intermediate checks fail |
| X-003 | Variant A | 92% | The resume line conflicts with the guard once the section exists |
| A-001 | Agreed (accept, qualified) | 80% | UNATTENDED_EXPECT and EXPECTED_NESTING live only in test_worker_contract.py; other test files pin the implement files |
| A-002 | Agreed (qualified) | 80% | Findings are plan-level repairs; the resume repair needs no new owner decision (round 2) |
| A-003 | Agreed | 80% | The helper must receive executor text and treat it as data, never parse it for status |

Points won: Variant A 6 (C-002, C-004, C-005, X-001, X-002, X-003); Variant B 10 (S-001 to S-004, C-003, C-006 to C-010); shared or agreed 4 (C-001, A-001, A-002, A-003).

## Convergence Assessment
- Points resolved: 20 of 20
- Alignment: 100% of diff points
- Threshold: 80%
- Taxonomy coverage gate: L1 covered by the forced round, L2 and L3 covered in Rounds 1 and 2
- Invariant probe gate: BLOCKED. 4 HIGH-severity UNADDRESSED invariants (INV-001, INV-008, INV-021, INV-022); MEDIUM UNADDRESSED items are warnings (see `invariant-probe.md`)
- Status: BLOCKED_BY_INVARIANTS (agreement 100% at or above the threshold, taxonomy covered, HIGH invariants unaddressed). Standard depth has no Round 3; the four items are carried into the merged verdict as findings (see `refactor-plan.md`) and listed in `unaddressed_invariants` of the return contract
- Unresolved points: none among the 20 diff points; unaddressed invariants INV-001, INV-008, INV-021, INV-022
