# Deep analysis: docs/designs/issue-watcher-setup.md (issue 823)

Codegraph: index_state=not used (the target is a Markdown runbook; Grep, Read and `git show origin/integration:<path>` were used), checked_at=2026-12-03; degraded: graph:skipped

Scope: the runbook `docs/designs/issue-watcher-setup.md` and the live-test record `docs/designs/issue-watcher-live-test.md`, read at `origin/integration` d06928211. Domain: architecture and documentation quality. Read-only.

## Findings

| # | Severity | Finding | Evidence |
|---|---|---|---|
| 1 | High | The runbook holds two gates for `enabled: true` that contradict each other. Sections 0, 8.5, 8.6, 14.1 and 16 say `enabled` stays `false` until the live test has passed and its record is committed. Section 17 says the automatic path sets `enabled` to `true` after the first-run check, without reading the live-test record. Section 14.2 admits it and says the runbook "neither accepts nor fixes it". | setup doc lines 5, 382 to 398, 760, 838, 896 to 909, 917; owner decision 2026-11-18 in `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` lines 106 and 107. |
| 2 | High | The rewrite cannot finish before the live test: the live-test record says the test "has NOT been run", most permission-mode rows are `unobserved`, and U5, U9 and U11 need the Orca restart that the owner scheduled for the end of all work. U2 now has a PASS (Part B, line 132) and U1, U7, U8, U12, B1, B3, B5 pass. | live-test record lines 3, 112 to 114, 132, 134; PR #1116. |
| 3 | Medium | The structure is organised around the hand path (sections 1 to 16) with the automatic path (section 17) appended as a "replaces" section. The unified design as run puts section 17 first. A rewrite has to reorder, not patch. | setup doc headings (17 sections; section 17 at line 912). |
| 4 | Medium | The checklist in section 16 is the hand path only and ends at "set `enabled`" then cron; it does not mention `run-all`, the first-run check or `first-run.txt`. | setup doc lines 896 to 909. |
| 5 | Medium | Many sections carry "tracked as item W15 of issue 717" and "open decision of the owner" notes (lines 760, 838). They have to be removed or settled by the rewrite. | setup doc lines 760, 838. |
| 6 | Medium | Overlap with issue #774 (open, docs refresh): both change the section 14.1 versus 17 lines. | issue #823 body, "Related issues". |
| 7 | Low | "The issue 442 runbook" has no file. 442 is a closed test-gap issue. | no path with "442" in `docs/designs` on `origin/integration`. |
| 8 | Low | The runbook references `docs/designs/issue-pipeline-fu1.md`, `issue-pipeline-guard-g2.md` and `sc-issue-launch-level-hook.md` section 19.8; their relevance to the rewrite was not checked. | setup doc lines 384, 386, 925. |

## Recommendations

1. Get the three owner decisions of the issue first (the 442 file, how to settle 14.1 versus 17, the "PR E" name). Without decision 2 the section 14 text cannot be written.
2. Settle the order of work with #774 so only one of them edits sections 14.1, 14.2 and 17.
3. After the Orca restart and the U5, U9 and U11 runs, update the live-test record, then rewrite the runbook from the record: the real captured steps, the permission-mode table results, and a `run-all`-first order.
4. In the PR, name the PR number in the live-test record, as the "Done when" line of W15 requires.

## Not checked

- Whether the orchestrator design amendment that gates "PR E" (SPEC.md:569) has merged.
- The twelve section files and the `debates/*/VERDICT.md` files of the plan.
