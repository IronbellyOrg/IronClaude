# Analyze: paths touched by #1081

Scope: `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` and `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/`. Depth: deep reading of the end section and the scripts; the gap sections 13, 14, 16 and 17 were not re-read. Read through `git show origin/integration:<path>` at 0f8726e9bee5cc708e1b2d723127817a08355fe7. Codegraph and auggie were not used (no code symbols are involved); `git show`, `git grep` and `gh` only.

## Findings

1. Stale script paths (quality, low risk). `readtime-cover.sh` line 7 and `credit-lint.sh` line 9 point at `.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804`, which no longer exists; the package is under `.dev/tasks/done/`. Both lines 9 and 10 of those scripts read `.dev/issues/761/gap-coverage-761.draft.md`, which was never committed (document header, line 6). `census-tools/final-gate.sh:13` and `census-tools/mk_review.py:28` use the same draft path. None of the scripts can run from a clean checkout.
   - Cheapest correct answer: mark the package's scripts archived and not rerunnable (one README or header note), since they depend on an uncommitted draft, not only on the folder name. Making only `readtime-cover.sh` location-independent still leaves it reading a missing draft.
2. Document state moved. The document on integration is not the approved bytes. Commits 69057b607, 43b1bf794 and 6ee6da3d6 (PR #1106) added Clay's answers to S1 to S18 (P4 table, lines 2640 to 2657) and the P5-2 line; the header (line 5) says all 18 were answered. The P2 block still says "slots S1 to S18 (all open)", a record of the go moment. Any wording-fix PR must start from this later text and must not change the P4 answers or P2/P5 records.
3. Unreviewed sections. P2 says Tasks 2, 6, 7, 9, 10 and 11 were accepted with named open findings; the files `open-findings-t2.md`, `-t6.md`, `-t7.md`, `-t9.md`, `-t10.md`, `-t11.md` exist in the done package. A person has to read gaps 13, 14, 16 and 17 and the Task 6, 7 and 11 corrections against those files. The document is about 3,567 lines, with gap entries from line 400 to 2064.
4. Unregistered numbers and post-pin paths. The "146 numbers with no register row" figure was not found by that phrase; "146" in the file is a different count (line 255). The document states 100 commits after pin 2 (lines 11 and 310) and has 280 `UNVERIFIED` marks. Integration has moved well past that pin, so the list is older now. Registering the numbers is a read-and-register job over the issue and PR text, not a code change.
5. Risk. Edits to this document can change frozen lines (verdicts, states, owners, slots and their answers). Keep wording fixes in a separate change from any of those.

## Recommendation

Split the work in three: (a) archive note for the scripts, (b) a person's read of gaps 13, 14, 16, 17 and the three script-only corrections, (c) register or explicitly leave listed the unregistered numbers and the post-pin paths. (a) is small; (b) and (c) are the bulk of the hours.
