# Debate taxonomy: levels of the 29 convergence diff points

Source: `diff-analysis.md`. Rule: L3 (state mechanics: state, guard, boundary, invariant, validation rule, transition) outranks L2 (structural: architecture, component, module, interface, organization) outranks L1 (surface: naming, format, wording, layout). One level per point. Unique contributions (U-NNN) are not convergence points; they are debated only when an advocate needs them.

| Level | Diff points | Count |
|---|---|---|
| L1 surface | S-001, S-002, S-005, C-004, C-012, C-014 | 6 |
| L2 structural | S-003, S-004, C-001, C-005, C-006, C-007, C-009, C-010, C-011, X-001, X-004, X-005, X-006, A-001, A-002, A-004 | 16 |
| L3 state mechanics | C-002, C-003, C-008, C-013, X-002, X-003, A-003 | 7 |

Total 29 = 6 + 16 + 7. The coverage gate needs at least one point of each level debated in every completed round; a level with zero coverage blocks convergence and forces a round.

Why these L3 tags (auto-tag signals): C-002 and X-003 are a guard on the route word (valid, invalid, missing); C-003 and X-002 are a state transition on the failure path of `apply`; C-008 is a validation rule on the constants block; C-013 is an invariant (overhead is null exactly when the class is thin); A-003 is the state of the summary file after Step 4b (who reads or hashes it).
