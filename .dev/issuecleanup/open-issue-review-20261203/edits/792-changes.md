- Replaced "fields of a valid worker_done (outcome word, paths, PR number or branch, regression-gate result)" with the real fields: Orca's `--outcome`, `--report-path`, body first sentence naming `worker_status`, plus the return-contract.yaml fields | src/superclaude/core/WORKER-CONTRACT.md:33-42 (WC-4) and :62 (WC-5) on origin/integration
- Dropped "PR number or branch" and "regression-gate result" from the worker_done list; stated that `result.md` `outcome:` and `pull_request:` lines are read from that file, not from worker_done | WORKER-CONTRACT.md Post-merge finish duty; PR 1012
- Replaced "before wave 5 ends and before merge-gate or closeout" with "before the coordinator runs complete, closeout or any merge step that relies on the message" | wave numbering belonged to the unpushed local plan
- Reworded "a message sent twice" to the coordinator rule (second worker_done for the same dispatch is logged and ignored; Task or Dispatch ID mismatch is quarantined) and said the test targets the coordinator-side reading | WORKER-CONTRACT.md:129 and :131; docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:827 and :1674
- Replaced references to the unpushed plan files (SPEC.md, DECISIONS.md, debates, FOLLOW-UPS.md, section-01..14.md) with the pushed contract and technical reference, and stated those local files are not in the repository | git ls-tree origin/integration shows WORKER-CONTRACT.md and the technical reference; the plan paths were never pushed per the issue's own note
- Removed the UNVERIFIED shape notes; cited WC-4, WC-5 and the Post-merge finish duty instead | WORKER-CONTRACT.md
- Added "Where it lives" (module under src/superclaude/cli/issue_pipeline or sweep, table test under tests/issue_pipeline, fails open into the sweep report) | both directories and tests/issue_pipeline, tests/sweep exist on origin/integration; src/superclaude/cli/sweep/classify.py
- Added what already exists: sweep reads worker_status (read only), Post-merge finish duty reads result.md lines | PRs 948, 1036, 1012; src/superclaude/cli/sweep/classify.py
- Marked C9 as delivered | PRs 1017 and 1029 (both MERGED)
- Noted C14 (issue 795) is closed not planned, so nothing depends on a report entry | issue 795 CLOSED NOT_PLANNED
- Added Related issues line for #954 (same contract file, about keeping not checking) and #985 (separate settle bug); no merge or close decided | both OPEN
- Added "Open decisions for the owner" (checker vs prose rules; module home) | review `unverified` field
- Added the Updated 2026-12-03 block at the top
- Rewrote the "Done when" lead-in sentence (no longer "copied unchanged from #716"); kept the owner's "or the owner records in chat that it is dropped"; no template marker comment existed in the current body, so none was added

not applied:
- (none; all seven recommended changes applied). Note: the recommended mention of closeout's PR 1046 merge check was not added as a dependency line because it adds no requirement to this item.

open decisions:
- Code checker at all, or accept WC-4 and WC-5 prose as the definition? Options: build it; drop the item.
- Module home if built: sweep or issue_pipeline.

title: keep
