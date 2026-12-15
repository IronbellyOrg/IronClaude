# Progress: issue 1374 (release-prep nests post-release, no tag needed)

Worker: brief 07, worktree `release-prep-docs-sync`, branch `clayphi/release-prep-docs-sync`. Times are US Central.

## Milestones

- 2026-12-14 4:39 PM: read the common relaunch rules and brief 07; worktree clean at `origin/integration` (7543a9b52); no earlier progress file, no earlier outputs on disk.
- 2026-12-14 4:49 PM: issue 1374 filed through `/sc:issue --create` (feature, type skill, standard depth). Issue type Feature, label enhancement, Complexity Medium read back. The related-issue check found no Duplicate and no Overlap: 571 is Related (closed 6.0.0 plan), 1150 is None. Body names 1321, 1270, 1269, 1267 and 429.
- 2026-12-14 4:53 PM: `/sc:issue --claim 1374 --pipeline none` ran: assigned to `clayphi`; ClickUp skipped (no workspace configured); accuracy check `current`; estimate 6.74 hours, complexity complex; two comments posted (accuracy check and claim). Route floor held. No worktree and no agent (level none).
- 2026-12-14 5:00 PM: `/sc:brainstorm` standard depth, research none started; output `.dev/brainstorms/20261214-prep-nests-post-release/`. Seed brief and codebase enrichment (primary tier) written.
- 2026-12-14 5:20 PM: three adversarial variants written (architect on opus, analyzer on sonnet, backend on haiku); the debate orchestrator is running steps 1 to 5.
- 2026-12-14 5:51 PM: coordinator correction received (Clay, 5:50 PM): there is no size limit on skills, commands or scripts; the 127, 100 and 80 line figures were only another skill's line counts. Struck from the seed brief (constraints, known context, open question 5, enrichment). The debate orchestrator was told to re-score without any size factor, say so in `diff-analysis.md`, `base-selection.md` and `debate-transcript.md`, and drop the 350 to 127 plan from the merged output. The three variants were written before the correction and still carry size arguments; they are inputs and stay untouched.

- 2026-12-14 6:35 PM: adversarial steps 1 to 5 finished (convergence 1.0 on 42 points, status partial because the Round 2.5 invariant probe left 3 HIGH items: INV-004, INV-015, INV-016; the merge carries a fix for each, undebated). After the 5:50 PM correction the orchestrator re-scored without size: no score changed, the base changed from variant 1 to variant 2 on the debate-credit tiebreaker (19.0 against 16.5). Brainstorm output: `merged-requirements.md` and `return-contract.yaml` in `.dev/brainstorms/20261214-prep-nests-post-release/`.
- 2026-12-14 6:36 PM: `/sc:design` started (codegraph index fresh, MCP; `_dirty` has one caller, `_tree_step`).
- 2026-12-14 6:40 PM: design written: `design-spec.md` (brainstorm folder, with the acceptance-criteria block appended), published as `.dev/designs/20261214-prep-nests-post-release/design.md` and `summary.md`. One reviewer (mechanical diff check) started.
- 2026-12-14 6:55 PM: review finished, `.dev/designs/20261214-prep-nests-post-release/review.md`: PASS, no blocking finding, 2 MEDIUM (wrong rebase mechanism in section 8; stale user-guide and page lines missing from the change list) and 13 NOTE. The design was corrected for both MEDIUM findings and the notes that were facts (test pins, worker-contract row count, Related Commands row, Will Not wording, eval case names, flip row F5), and `design.md` was republished from `design-spec.md` (identical).
- 2026-12-14 7:00 PM: re-score statement for the size correction is in `adversarial/adversarial/diff-analysis.md`, `base-selection.md` and `debate-transcript.md` ("Size limits struck by owner correction; re-scored without them"): no quantitative or qualitative score changed, the base changed on the tiebreaker.

## Answered by the builder

Every open point is answered in section 15 of the design (flip table F1 to F18, each with what flipping it changes). The answers, in short:

1. Anchor: the prep commit, found by its subject, passed as an explicit `--anchor <sha>`; a bare `/sc:post-release vX.Y.Z` keeps the tag stop (F1).
2. Version at an untagged anchor is not the release version: STOP on the `--anchor` route; the tagged route keeps its warning (F2).
3. Where the docs land: second commit of the same prep pull request into `integration` (F3).
4. Install proof: `/sc:release-testing` and `e2e-install.sh` own it; workstream C keeps only its own throwaway smoke; no second install script (F4).
5. `scripts/release_prep.py`: no change; no bounded `_dirty` rule, no ninth leg (F5, F6). Guard: a byte diff of the five prep paths plus `--protect` for the sync (F10).
6. `/sc:post-release` stays standalone as the repair path and the default engine; nothing is required after the tag; `/sc:release` ends `next: none` plus a repair sentence (F7, F8).
7. Only the sync becomes a parameter (`DOCS_SYNC`); `/sc:pr-submit --monitor 3` stays a fixed name in prep (F9).
8. Docs commit stages every path newly listed by `git status` after the sync; a rerun skips the sync when the docs commit exists; a `partial` sync proceeds, `failed` or no result stops (`E-SYNC`) (F11, F12, F14).
9. Baseline for the next release: the prior manifest's `anchor_commit`, else its tag (F13).
10. Release page Step 6 stays as a repair path with its two pinned commands (F15). `/sc:release-testing` gets one fix-rule line (F16).
11. Nested agents: prove once in a dry run at build time; no `Task` added to prep now (F17).
12. The two prep size-assertion tests are removed, because the owner struck the size rule (F18).
13. The issue body on GitHub still carries the struck size limit; I did not edit it. Recommendation: the owner or coordinator edits the acceptance bullet.
14. Branch for the design folders: commit `.dev/brainstorms/20261214-prep-nests-post-release`, `.dev/designs/20261214-prep-nests-post-release`, `.dev/tasks` and `.dev/issues`; push; no pull request.

## Notes

- SUPERSEDED by the 5:51 PM correction: the earlier note here (350 lines against a 127 limit) no longer applies; there is no size limit.
- Size facts that remain true and matter to the design: two existing tests assert the prep caps (`tests/skills/test_release_prep_protocol.py:56-57` at most 80 lines, `tests/commands/test_release_prep_command.py:66-67` at most 70 lines), so a nested call that adds text makes them fail. The design must say these two assertions are removed or relaxed (a test edit). No test asserts 127 for post-release or 100 for its command.
- Issue 1374 itself still carries the struck limit: the acceptance bullet in the body (`.dev/issues/1374/issue-body.md:39`), REQ-1374006 in the claim summary (`criteria.md:8`) and the `Fix approach` text. I did not edit the issue on GitHub (an outward change nobody asked for). Recommendation: the owner or coordinator edits the body to drop the size bullet, or lets the design's summary say it is superseded.
- The estimate-run pointer `.dev/estimate-active-run.json` was left in place because the relaunch rules forbid `rm`; the next claim run in this checkout replaces it.
- The route floor refused the first next-steps file because the design output was `.dev/designs/.../design.md`; the floor only accepts `design-spec.md` under the brainstorm folder. The design is therefore drafted as `design-spec.md` in the brainstorm folder and published to `.dev/designs/20261214-prep-nests-post-release/design.md` as the brief asks.
