### Variant 2 Advocate (haiku class), Round 2 rebuttal

**Responses**
- Variant 1 F1 remains Medium, not Blocking. Task 1 permits the help command to carry the required environment prefix; it adopts source facts, not verbatim prose; and it does not require O5's label and live read on one line. Also, "Observation" does not contain "serve" (the substring claim in variant 1 F1 is wrong for "Observation"; "observe" would contain it). Prose containing "orca serve exits 3" can trigger the checker, but no required wording makes failure unavoidable (plan:29-42, :60).
- Variant 2 F1 remains Blocking (Missing). Task 1 specifies the guard commands at plan:34, but plan:40 does not enumerate either command among the checked literals. Delivering a correct procedure does not deliver the separately required regression check. Source deliverable 3 requires checking the guard step; an empty heading passes the planned assertions (source.md:29,60; plan:40-41,60,82). The same reasoning makes variant 1 F4 Blocking (Missing).
- Variant 1 F2 needs a stronger grade than the earlier Medium. The plan requires the guard before every mutating step, classifies startup as mutating, and requires a running isolated runtime for the guard. Resolving this requires changing the named ordering rule to allow isolated startup before the guard, not merely polishing prose (plan:32-35,60).
- The exclusions restatement gap is a Note. The source still prohibits publication actions; the plan identifies that source and adds no publication step. Copying the exclusions into Constraints would clarify the governing restriction, not change an instructed action (source.md:67; plan:14-23).

**Concessions.** Variant 2 F2 is a Medium warning about incomplete review evidence, not an implementation-plan deviation. I retract any implication that its embedded exclusions observation independently establishes a substantive plan defect. Variant 1 F5 remains Note at most because one verdict header satisfies both requirements; the alleged contradiction should be withdrawn.

**Final positions**
- variant 2 F1: Blocking (Missing), retain; confidence 98
- variant 2 F2: Medium, review-quality warning only; confidence 96
- variant 1 F1: Medium, narrow to possible prose false positives; confidence 96
- variant 1 F4: Blocking (Missing), retain; confidence 98
- variant 1 F2: Blocking (Decision: startup/guard ordering), retain; confidence 91
- variant 1 F3: Medium, incomplete checker rather than instructed live mutation; confidence 95
- variant 1 F5: Note at most, withdraw contradiction claim; confidence 97
- plan-level exclusions gap: Note, restatement only; confidence 95
