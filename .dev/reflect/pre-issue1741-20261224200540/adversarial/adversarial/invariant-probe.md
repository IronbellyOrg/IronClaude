# Invariant Probe Results

Method: throwaway prototype of plan:33-45 and 63-69 (my reading), made-up texts plus title+body of the saved issues (counts only), then deleted.

| ID | Category | Assumption (plan lines, fix) | Status | Severity | Evidence |
|---|---|---|---|---|---|
| INV-001 | guard_conditions | plan:35-36 assumes a quote or backtick after the joiner opens a value. It often closes a span opened before the name, so the prose up to the next mark is read as the value. Fix: when the same mark is already open before the name on that line and the mark is followed by a space or punctuation, read no quoted value; add quiet tests. | UNADDRESSED | HIGH | Old quiet, added check flags: ``set `token=` in `.env` first``; ``the `password:` line and the `user` line``; ``the `token:` field is read by `load` ``; `the "secret:" prefix and the "id" prefix`. Breaks REQ-1741001 (no more flags on ordinary prose). Not in plan:53/78 tests or plan:110 limits. No saved issue is newly held by it (0 of 687), so Task 3 does not catch it. |
| INV-002 | collection_boundaries | plan:39 and 45 strip closing marks and outer brackets and dots, but not leading asterisks or underscores, so a bolded list value is not read as names. Fix: strip leading emphasis marks in the list test. | UNADDRESSED | MEDIUM | `password: **a,bc**` newly flagged; `**token: ab,cd**` quiet, so the plan:53 "bold" test can pass while this form is refused. |
| INV-003 | sufficiency_challenge | plan:39 "closing brackets" may include `>`, which would cut `<name>` so plan:43 no longer sees a whole placeholder and the plan:78 quiet test fails. Fix: say `>` is not stripped. | UNADDRESSED | LOW | With `>` kept, the placeholder stays quiet in the prototype. A test-first implementer would notice. |
| INV-004 | sufficiency_challenge | plan:51 asterisk case passes only if the value holds a digit or symbol; a letters-only one is a list of names under plan:45. Fix: say so in plan:51. | UNADDRESSED | LOW | `password: ab,1cd*` is old quiet, added flags. A letters-only value of that shape is quiet by design. |
| INV-005 | interaction_effects | After the agreed repair of plan:53/78/80, every criterion of Tasks 1-4 can be met, provided the test texts follow the consensus notes and INV-003/004. | ADDRESSED | LOW | Traced plan:35-45 and 67-69 against each required shape; the only other clash is plan:97 against plan:110, already in the consensus. |
| INV-006 | state_variables | A quoted or underscore-joined name stays narrow for "is", later lines and list starts (plan:67-69), also when both shapes occur together. | ADDRESSED | LOW | plan:65-71, 78-80. |
| INV-007 | count_divergence | Task 3 counts (plan:89-97) can differ from "newly held" because the added check also flags texts already held; plan:91 and 96 count both. | ADDRESSED | LOW | Prototype: added check flags 8 saved texts, newly held 0 (title+body view only). |

Counts by status: UNADDRESSED 4, ADDRESSED 3. By severity: HIGH 1, MEDIUM 1, LOW 5.
Not checked: the line-by-line and index-line views; how the issue-1728 trial script calls the scanner.
