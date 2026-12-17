# Issue 409 body rewrite: what changed and why

Basis: owner ruling of 2026-12-03 "409 all as recommended" (D1 to D10), the criteria sort in classify/409.md, and the decisions file. All headings and all original acceptance items are kept. The two HTML comment markers are unchanged.

## Removed or rewritten as stale
- Correction banner of 2026-11-13: removed, replaced by a one-paragraph italic note that the body was rewritten on 2026-12-03 (D8). The "Status and summary (updated 2026-11-13)" heading text is left as it was so every heading stays identical.
- Purpose: "No observer code exists yet" replaced by the list of merged observer PRs (503, 514, 577, 592, 598, 673, 708). Phase 1 of Orchestrator mode now "built and merged" (PR 539).
- Status table: rebuilt for 2026-12-03. Added observer row; PR 539 merged; issue 450 closed; PR 541, Phase 2, Coder#477, v2 and watcher live-run marked UNVERIFIED because they were not re-checked. Added row for 727/726. Closing sentence "the observer does not exist" removed.
- "Why one shared set of facts": proposal replaced by ruling D1.
- "What the report has today": added that later sweep changes were not re-checked (UNVERIFIED).
- "Requirements from reviewer feedback": "None of this is built" now points to D6 (moved to 727) and D2.
- Plan items 1, 3, 4, 5 updated to current state (D7 for "management server").
- Alignment items 2, 3, 5 extended with D4, D6, D10; "Still open" items 1, 4, 9, 10 now state the ruling and the work left (D1, D2, D3, D7). Item numbers kept.
- Out of Scope: replaced with the 2026-11-22 two-way ruling plus D5 (strictly read-only); the scheduler, fork and "no sending through sweep, watcher or listener" parts are kept.
- Components Affected, Related Issues/PRs, Feature Summary: PR 539 merged, 450 closed, branch merge ordered 2026-12-03 (landing UNVERIFIED); observer paths added (src/superclaude/cli/observe/, tests/observe/, guides); new "Where the moved and remaining work lives" list (706, 727, 604).

## Added
- "Owner rulings of 2026-12-03": D1 to D10, one line each.
- "What is still open": nine items (differences table, disclosure text, watcher-state line, scale-test grid plus burst-loss question, three guide fixes, move of items 2 to 4 of 706 to 727, two unassessed criteria, designs-branch landing, closing step per D10).

## Acceptance boxes
- Ticked with PRs: visual direction (PR 577); attention items and evidence (503, 514, 577, 592); verified vs activity and missing/stale/partial (503, 592, 673); lifecycle/report/approval separate (503, 592, 673); 160/116/80, NO_COLOR, ASCII (673, 708); sanitize ANSI/OSC (503, 598); deterministic bounded collection (503, 598).
- Left unticked with a note: scale tests (partly; D9); twenty designs (partly; branch merge ordered, landing UNVERIFIED); same facts as the sweep (D1, document differences); open a session (D2, disclose); tokens-not-progress and confirmed-source-contracts (not classified in the 2026-12-03 review, UNVERIFIED).
- Left unticked, marked moved to #727: plain-English summary with links; steps by name with colours (D6).
- Judgment calls to check: the sort grouped "missing, stale, partial" with "lifecycle separate" and "read-only, bounded, no polling" with "ANSI sanitising", so those ticks are applied to the matching original boxes; the truncation and filtered-count parts of the sanitize box were not separately classified and are noted UNVERIFIED.

## Not verified here
Nothing was checked against origin/integration in this pass beyond what the classify and decisions files state; every fact came from them or from the original body.
