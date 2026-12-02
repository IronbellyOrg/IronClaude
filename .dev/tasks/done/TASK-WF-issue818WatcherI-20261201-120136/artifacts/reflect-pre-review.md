# Pre-execution review of the issue 818 plan (advisory)

- Mode: UC-1 (pre), run 2026-12-01 about 12:04 UTC
- Reviewer: one fresh-context `reflect-reviewer` agent, read-only, Grep and Read only (codegraph state `graph:stale`)
- NOT the full `/sc:reflect-protocol` run: no Tier 2 panel, no blind calibration, no evidence-validator pass, no adversarial merge. The spec is an inline prompt with no requirement ids, which the protocol would route to Tier 2; that was not run. Treat this as a single-reviewer check, not a verdict of the full protocol.
- reflect_status: partial

## Findings (7): 2 Blocking, 3 Medium, 2 Note

- Blocking 1: Task 4's check `grep -in "second approver"` over the runbook could not pass, because the FU-6 row (`Before a second approver`, runbook line 674) was only re-keyed later in Task 6. Repaired: Task 4 now checks `Do not add a second approver`; the full-file grep moved to Task 6.
- Blocking 2: Task 7 applied the FU-6 edit (E14, `issue-watcher.md` line 865), which is part of DROP, with no owner gate. Repaired: E14 moved to new gated Task 8; Task 7 keeps only ungated edits.
- Medium 3: the FU-1 half of E10 and E13 and the R13 and R18 rewrites were gated or left dangling by the DROP gate. Repaired: the FU-1 edit in the runbook moved into Task 3, the FU-1 edit in the design stays in Task 7, and Task 5's gate now covers only the heading, the acceptance sentence and the R19 row.
- Medium 4: spec AC-5 (fu1 half) is met through its second arm. Repaired: Task 9 says the `/proc/<pid>/environ` grep still prints line 83 by design.
- Medium 5: the Goal read as if DROP were settled. Repaired: the Goal is conditional on the owner's yes, and Constraints say what happens on a block or flag answer.
- Note 6: leftover owner-writes wording at 8.5 `must be committed`, 14.1 `committed its record`, 14.1.1 `owner-run`. Repaired in Task 2.
- Note 7: Task 9's whole-change checks labelled "final checks, after all non-skipped tasks". Done.

## What was checked and held

Every requirement R-1 to R-16 and edit E1 to E15 lands in a task; every quoted anchor line exists in the three docs today; no unrelated doc uses the phrases the plan edits; R19 is only used elsewhere in `docs/designs/issue-watcher-status-pipelines.md` lines 68 and 70.

## Repair note

The repairs were made by the orchestrator directly on the unplaced draft, not through the Wave 4R reviser, copy and placement steps. No re-review was run after the repairs. The format gate checks were re-run and pass (9 tasks, 9 acceptance blocks, no numbered or checkbox lines).
