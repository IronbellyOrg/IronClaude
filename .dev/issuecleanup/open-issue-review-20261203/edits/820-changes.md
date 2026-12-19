- Removed the W13, W14 and W15 blocks (copied from #717) and added a "Related issues" line naming 821, 822, 823 | issues 821, 822, 823 are open with the same titles (gh issue view)
- Added a caller line for `slo_numbers` (status field or small command) | src/superclaude/cli/issue_watch/cycle.py:2094 and :2114 on origin/integration; no caller in src; manual snippet docs/designs/issue-watcher-setup.md:502-519
- Added reader constraints: reach audit.jsonl.2 to .4, budget above STATUS_TAIL_BYTES, handle-identity guard first (DC-1) | docs/designs/issue-watcher.md:770 (section 10.3) on origin/integration
- Replaced "plan files are local, not pushed" with the paths now on integration; kept the per-section analysis as local | git ls-tree origin/integration shows .dev/brainstorms/20261120-pr686-unify/spec/SPEC.md, DECISIONS.md, debates/*/VERDICT.md (27), spec/FOLLOW-UPS.md, techref/ISSUE-TO-WORK-PIPELINE-TECHNICAL-REFERENCE.md; sections/section-NN.md not present
- Added note that the techref `P/cycle.py` line numbers are plan-time and gave current locations | cycle.py:2094, :2114
- Stated that the review is recorded as an issue comment or ledger line, not a work-report entry; decision given in chat or dashboard, no file for the owner | issue 795 closed NOT_PLANNED (gh issue view)
- Added a watch-out on the first live enable date being unrecorded and the ship gate opened 2026-11-25 | PR 851, PR 1097, docs/designs/issue-watcher-live-test.md (per review; not re-read in full)
- Changed "text copied unchanged from #717" to say added lines are marked "Added 2026-12-03" | body edit
- Added the "Updated 2026-12-03" block at the top | edit brief
not applied:
- Retitle the issue to W12 only: the title already names W12 only, so no change is needed.
- "PR 1031 and PR 851 changed the starting point (status reads the audit tail)": mentioned PR 851 and PR 1097 only; the PR 1031 status behavior was not independently verified beyond the design text at docs/designs/issue-watcher.md:737, and it does not change W12 scope.
- "Drop the reference to a work-report entry": the body had no such reference; I only stated where the review is recorded.
open decisions:
- Who reads the numbers and posts them after 7 days (coordinator, scheduled agent, or owner by hand).
- Whether the reader is a new `status` field or a separate small command (design says no verb was specified).
- The first live enable date and who records it in the switch-on ledger entry.
title: keep
