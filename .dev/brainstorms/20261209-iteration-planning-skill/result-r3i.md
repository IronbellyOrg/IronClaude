Status: complete

# Result: the last open problem in the planning design (H-8) is fixed and reviewed

Written 11 December 2026, 3:30 PM Central. Design only: nothing built, committed, pushed, or written to GitHub or ClickUp. Files are in `.dev/brainstorms/20261209-iteration-planning-skill/`; the reports are in `review-r3h/`.

| Status | Result |
|---|---|
| DONE | The fix for the last open problem (H-8) is applied, as Clay allowed past the review limit. The name check prints PASS. |
| DONE | One more fresh independent review of the review-loop passages: **PASS, no blocking finding** (`review-r3h/review-r3i-1.md`). |
| NEXT | Nothing is needed from Clay for this. Revisions 3f and 3g are now reviewed and accepted. |

## 1. What the problem was

The design says a finding about safety, data loss or a missing requirement can never be accepted when the review limit is reached; only a judgment-call finding can. It checked that by reading the category of the engine's finding row. The engine takes that category from the first finding in the row and never changes it when a second finding joins. So a safety finding that joined a judgment-call row would have looked like a judgment call, and the approver could have accepted it and let the board write go ahead.

## 2. What changed

A row now counts at the category of its strictest member: the driver reads the category of every finding in the row from that finding's own report, and a row with any safety, data-loss or missing-requirement member counts as that. The four places that read a row's category use this rule: the approval check, "accepting at the cap", "what blocks later steps" and the cap brief shown to the approver. Two test files got the case that fails on the old behavior (a row that holds a judgment-call finding and a safety finding is refused before any acceptance and blocks the approval brief and the board write), and the engine fact is recorded in the design's list of verified facts. Nothing else changed: the two leftover small items (the durable carry-over option and one over-broad sentence) stay recorded follow-ups.

## 3. The review

The reviewer did not write the work. It read the engine code, ran a small trial on the real engine (one `other` finding and one `safety` finding anchored three lines apart join one row, the row keeps category `other`, and reading the members' reports finds the safety finding), checked every place that mentions the category or the cap rule, and checked ten citations. It found H-8 fixed and no other blocking problem.

Things it noted that fail safe and are not fixed (recorded for later): a row keeps its safety grade even after the safety part is fixed, so it can hold up the approval brief until a refresh starts a new ledger; the design does not say what the driver does if a report file cannot be read; a new ledger after a refresh does not carry over the old ledger's open safety rows; two test cases name only two of the four steps they block; and one refusal case has no build step that owns it. None can let an unreviewed safety finding through.

## 4. Where this leaves the planning design

Every review of revisions 3 to 3g has ended with PASS: the levels, the nested ClickUp call, the shared review engine, the never-overwrite rule and the publish setting. Two of Clay's choices on the never-overwrite rule are still working assumptions that Clay has not ruled on (the approver's `move` ruling stays, and any already-set Status other than empty, Backlog or the planned word blocks `Approved`); the design marks them so.
