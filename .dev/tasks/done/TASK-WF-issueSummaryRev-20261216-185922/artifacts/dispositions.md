# Disposition index: every reader note of issue 1416 and where it was settled

Date: 2026-12-16 (US Central). Base commit: `35c13f457b947d1e3dd6d6b90abe7381bcc41261`, the `origin/integration` commit that the branch `clayphi/fix-ledger-gaps` was cut from (`origin/integration` has since moved to `34ce1fded507c748852762c852fe1dc342e52276`). Work for issue 1416 (https://github.com/IronbellyOrg/IronClaude/issues/1416).

Nothing owner-gated was performed. No rehearsal was run, no admin step was taken, the `CLAUDE.md` patch was not applied, no design file and no issue body was edited, and nothing was created on GitHub for the owners. Every GitHub and remote read made by the 13 tasks was read-only (`gh api` and `gh issue view` reads, `git ls-remote` and `git fetch`): see `./artifacts/t12-live-reads.log`, `./artifacts/t10-reads.log` and `./artifacts/t9-citations.log`. The tasks created, edited or closed nothing on GitHub.

How to read this file alone. Five independent readers each checked one unit's findings ledger against the merged code. Their reports live outside this repository, so each note is stated here in plain words. The disposition of a note is one of: "closed by Task N" (a test or a text was added in this work), "no change" with the reason, or "owner-gated" with who must act. The entry itself always lives in the ledger of the unit the note is about; the Evidence column names that ledger row (file and line) or the test. The tasks are the 13 tasks of this plan, `.dev/tasks/done/TASK-WF-issueSummaryRev-20261216-185922/TASK-WF-issueSummaryRev-20261216-185922.md` after it is archived. The proof and check logs named with a leading `./artifacts/` are files in this package's `artifacts` folder.

Ledgers named below, by short name:
- release-testing ledger: `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/findings-ledger-snapshot.md`
- release ledger: `.dev/issues/1385/findings-ledger.md`
- post-release ledger: `.dev/tasks/done/TASK-WF-review-20261215-062601/artifacts/issue-1386/findings-ledger.md`
- release-prep ledger: `.dev/tasks/done/TASK-WF-fixEveryFindingO-20261215-055052/artifacts/findings-ledger.md`
- frozen-head ledger: `.dev/issues/1388/findings-ledger.md`

## Release-testing reader (issue 1384)

| Reader report | Note | Disposition | Evidence |
|---|---|---|---|
| release-testing | R-01: the rehearsal was not run | Owner-gated, status unchanged. Task 8 added a dated sentence saying `staging` and a `protect-staging` ruleset now exist. The same sentence first said the scratch repository and the rehearsal were not done; the final independent reader found that wrong (another worker recorded a scratch-repository rehearsal on issue 1267 on 16 Dec 2026), so the row was corrected after the first push of this pull request. The real-repository steps and the rest of the rehearsal stay with the owner | release-testing ledger line 14; branch and ruleset read in `./artifacts/t12-live-reads.log`; https://github.com/IronbellyOrg/IronClaude/issues/1267#issuecomment-7782654612 |
| release-testing | R-02: the choice between the Orca route and a base override for the fix agent, and a design line about `/sc:issue --claim` | Closed by Task 8 as a statement: the builder took the first route; the design line belongs to the design owner, who may confirm it; nothing here edits the design. The fact behind that design line was since answered by the rehearsal on issue 1267 (the claim starts from the default branch, not staging) and the row says so | release-testing ledger line 15 |
| release-testing | R-03: the `pass_cap` row carries the marker but is outside the test table | No change: the row already says so; Task 8 added one dated line | release-testing ledger line 16 |
| release-testing | R-04: stale citation lines, and Part 3 of the test plan was never run live | Closed by Task 8 (citations re-read and rewritten); the live run stays undone and the row says so | release-testing ledger line 17; `./artifacts/t8-citations.log` |
| release-testing | R-09: a historical account read as current state | Closed by Task 8: the account is labelled "Historical account, written while pull request 1381 was open" | release-testing ledger line 22 |
| release-testing | R-25: a historical account read as current state | Closed by Task 8: the same label | release-testing ledger line 38 |
| release-testing | R-10: a stale builder note about a docstring | Closed by Task 8: the note is withdrawn with the date | release-testing ledger line 23 |
| release-testing | R-14: the shared Unreleased-counting lines had moved | Closed by Task 8: the two lines were read again and rewritten | release-testing ledger line 27; `./artifacts/t8-citations.log` |
| release-testing | R-16: builder notes about the file table and the waiver wording | No change: both notes are text outside the list of issue 1416 and stay as they are; Task 8 added one dated line | release-testing ledger line 29 |
| release-testing | R-19: the runtime effect under `--worktree` is unverified | No change to the status. Task 8 added one dated line; after the final independent read it was corrected to say the `--worktree` run was done in the scratch-repository rehearsal recorded on issue 1267 (PASS with one prerequisite) | release-testing ledger line 32 |
| release-testing | R-20: the owner hand-off for the `CLAUDE.md` patch had no pin | Closed by Task 6 as a hand-off: the new owner-step file names the pin test, its new hash and the size ceiling; applying the patch stays owner-gated | release-testing ledger line 33; `.dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/claudemd-promote.owner-step.md`; `./artifacts/t6-hashes.log` |
| release-testing | R-23: the answer is a comment on issue 1267, not an edit of its body | No change: Task 8 added one dated line saying so | release-testing ledger line 36 |
| release-testing | R-26: the same comment on issue 1267 | No change: the same dated line | release-testing ledger line 39 |
| release-testing | A-01: no tracked text says three fix cycles for this unit's own loop | Closed by Task 7 as a disposition: no change to code, the status stays FIXED, and the owner decides whether the unit's loop moves to three | release-testing ledger line 41; `./artifacts/t7-search.log` |
| release-testing | A-02: the installed output style versus the source copy | No change: the row is about step file G03; Task 7 added a dated line pointing to A-01 | release-testing ledger line 42 |
| release-testing | Review, accuracy-check and progress files named in the ledger are untracked | Closed by Task 8 for the three places that name one of the untracked issue 1384 record files by its full path: each is marked "local-only, not on integration". Not closed: two plain mentions of the builder's progress notes ("Answered by the builder") in the rows R-11 and R-15 carry no marker and were left as they are | release-testing ledger lines 3, 41 and 42 (marked); lines 24 and 28 (not marked) |
| release-testing | Stale test and text line citations across the ledger | Closed by Task 8: all 71 named test citations and the text citations were re-read against the live files | `./artifacts/t8-citations.log`; release-testing ledger lines 14 to 42 |

## Release reader (issue 1385)

| Reader report | Note | Disposition | Evidence |
|---|---|---|---|
| release | B1: the runbook and the ledger row cite a design file that is not tracked | Closed by Task 10: the runbook lists its own five cycles and names the design only as history; the B1 row points at that list and stays OWNER-GATED. A dated line was added after the first push: a rehearsal of the five cycles on a scratch repository was recorded on issue 1269 on 16 Dec 2026 (all five passed) | `.dev/issues/1385/artifacts/rehearsal-runbook-B1.md` line 7; release ledger line 9 |
| release | B2 and B3: the design text and the body of issue 1269 still disagree with the choices taken | Owner-gated: the design owner for the design passages (rows `OG-1`) and the owner of issue 1269 for its line 24 (row `OG-2`); nothing in this repository can edit them and none was edited | release ledger lines 32 and 33 |
| release | M3: the parity test versus the helper self-check | Closed by Task 10: the M3 row now says line 1830 is the real shell-and-Python parity test and line 1842 only checks the `disagreements` helper | release ledger line 15; `tests/skills/test_release_protocol.py:1830` and `:1842` |
| release | M7: what no test executes | Closed by Task 10: the M7 row states the residual (the marker gate, the read-back decision and the no-second-post rule are model decisions pinned as text, so "accepted but not stored, then restart" is run by no test) | release ledger line 19; `tests/skills/test_release_protocol.py:4343` |
| release | M11: nothing shows the poller owner was told | Closed by Task 10 as a statement: the row says the note file is for the poller owner and that nothing shows the owner was notified; telling the owner stays open and is not done here | release ledger line 23 |
| release | M12: the cited test line was stale | Closed by Task 10: the cite is `tests/skills/test_release_protocol.py:3946`, commit `2bb70aefa` kept | release ledger line 24 |
| release | N4: the cited `release.sh` line was stale, and the `promote.sh` wording was incomplete | Closed by Task 10: `release.sh:708`, and `promote.sh` reuses the local branch at `:478` and uses `-b` at `:481` only for a new branch; status stays NO-CHANGE | release ledger line 28 |
| release | The ledger's line-citation test checks only that a line is in range | No change: one dated line in the N4 row says why (a text check would fail on every later edit of `release.sh`) | release ledger line 28; `tests/skills/test_release_protocol.py:1894` |
| release | The Counts line did not list the two owner-gated rows | Closed by Task 10: `OG-1` and `OG-2` are listed apart from the 23 review rows | release ledger line 35 |
| release | Result block "printed last" against the `DECISION NEEDED:` line after it | Closed by Task 11: the five texts now say the block is printed after everything else the run prints, and only the one `DECISION NEEDED:` line follows it; four new tests, each shown to fail with its clause removed | `./artifacts/t11-proof.log`; `tests/skills/test_release_protocol.py:4420`; `tests/commands/test_release_command.py:213`, `:221` and `:230` |

## Post-release reader (issue 1386)

| Reader report | Note | Disposition | Evidence |
|---|---|---|---|
| post-release | B1: the never-as-worker list is copied in two documentation pages and neither copy was tested on its own | Closed by Task 3 (two tests, one per page) and Task 9 (the ledger row refreshed) | `tests/docs/test_post_release_docs.py:101` and `:109`; post-release ledger line 15; `./artifacts/t3-proof.log` |
| post-release | M1: a stale local branch, and the order of the report write and the manifest | Closed by Tasks 4 and 5 (a test that the lineage check compares with the remote branch, a test that `finish` writes the report before the manifest is complete) and by Task 9 (the row names both) | `tests/skills/test_post_release_resolve.py:253`; `tests/skills/test_post_release_manifest.py:518`; post-release ledger line 16; `./artifacts/t4-proof.log` and `./artifacts/t5-proof.log` |
| post-release | M7: scanners run inline in a checkout that has project agents | No change: Task 9 added a dated reader note | post-release ledger line 22 |
| post-release | M8: one long line of about 1,800 characters near `SKILL.md` line 134 | No change: Task 9 states the count (1,814 characters, 1,820 bytes) and the line | post-release ledger line 23 |
| post-release | N2: the wiring file was not run again, and the Will list is interface only | No change: Task 9 added a dated reader note | post-release ledger line 26 |
| post-release | N7: the design is readable only on a branch | Closed by Task 9: the row names `origin/clayphi/release-post-release-update` and its commit | post-release ledger line 31 |
| post-release | Stale citations, and tests that guard rather than fix | Closed by Task 9: every moved citation was re-read, and the guard marks were added | post-release ledger lines 11 to 31; `./artifacts/t9-citations.log` |

## Release-prep reader (issue 1387)

The ledger of this unit is the release-prep ledger, edited in this work with one dated line "Reader check 2026-12-16 (issue 1416)" in each of the rows R-01, R-04, R-06, R-08, R-10, N-06 and N-07. Every status and count in that file is unchanged.

| Reader report | Note | Disposition | Evidence |
|---|---|---|---|
| release-prep | R-04: the recheck of the index after staging was held only by the pinned stage and commit lines | Closed by Task 1: a test requires the recheck line between the stage line and the commit line | `tests/skills/test_release_prep_protocol.py:81`; release-prep ledger line 10; `./artifacts/t1-proof.log` |
| release-prep | R-06: the no-version sentences, and the Will Not Do sentences, were held only by the equality of skill and command | Closed by Task 2, Part A: each sentence is pinned in the skill and in the command on its own | `tests/skills/test_release_prep_protocol.py:100`, `:116` and `:122`; `tests/commands/test_release_prep_command.py:95`; release-prep ledger line 12; `./artifacts/t2-proof.log` |
| release-prep | N-06: the Will Not Do line was held only by the equality of skill and command | Closed by Task 2, Part A: the same two tests | `tests/skills/test_release_prep_protocol.py:122`; `tests/commands/test_release_prep_command.py:95`; release-prep ledger line 25 |
| release-prep | R-01: the repair lines of six of the nine legs were pinned by heading only | Closed by Task 2, Part B: one parametrized test keeps each of the six sentences | `tests/skills/test_release_prep_recovery.py:391` and `:369`; release-prep ledger line 7; `./artifacts/t2-proof.log` |
| release-prep | R-01: the `scope` leg stays held only by the pathspec tests | No change (kept as the plan decided): the row says so | `tests/skills/test_release_prep_recovery.py:310`; release-prep ledger line 7 |
| release-prep | R-08: a failed `git show` is read as an absent file in three helpers | No change: unrelated script behaviour; the gap is disclosed in the R-08 row and is not permission to repair it | release-prep ledger line 14; `scripts/release_prep.py:263` |
| release-prep | N-07: running pr-submit through the Skill tool is unrehearsed, and whether an attended run works is uncertain | Owner-gated: a person must do one attended `/sc:release-prep X.Y.Z` run; the row says so and stays OWNER-GATED | release-prep ledger line 26 |
| release-prep | The unit's own issue-records folder is untracked, so a test that reads it would fail on a clean checkout | No change needed: no test added in this work reads that folder, and the ledger edited here is the tracked copy under `.dev/tasks/done/` (`git ls-files --error-unmatch` succeeds, see `./artifacts/t13-paths.log`) | release-prep ledger (the seven dated lines); `./artifacts/t13-paths.log` |
| release-prep | R-10: the new tests skip when git, bash or jq is missing | No change: the promote script cannot run without all three | `tests/release_prep/test_promote_line4.py:41`; release-prep ledger line 16 |

## Frozen-head reader (issue 1388)

| Reader report | Note | Disposition | Evidence |
|---|---|---|---|
| frozen-head | OI-1: the open item said an admin must create `staging`, and the branch now exists | Closed by Task 12 as a correction; the item stays OWNER-GATED. The branch exists at `35c13f457b947d1e3dd6d6b90abe7381bcc41261` (created by `clayphi` on 16 Dec 2026, push access was enough), a `protect-staging` ruleset is active, and the read-back, parity runs, installs, proof pull request and app-owner steps are still pending. The branch existing does not make staging ready | frozen-head ledger line 23; `.dev/tasks/done/TASK-WF-reviewRev1-20261215-083201/artifacts/owner-handoff.md` section 5; `./artifacts/t12-live-reads.log` |
| frozen-head | CR-10: design D19.2 still says level 1 waits for CI without the arming condition | Owner-gated: the design owner applies the patch in part 3 of the owner hand-off; Task 12 added a dated line | frozen-head ledger line 16; `docs/designs/sc-release-testing.md:539` |
| frozen-head | CR-02: the freeze rule is prose the model follows | No change: a stated limit, with the log fold and the reference model named; Task 12 added a dated line | frozen-head ledger line 8; `src/superclaude/pr_submit/fsm.py:1027` |
| frozen-head | CR-08: the tests passed before and after the fix | No change: the mutation log is the proof that they can fail; Task 12 added a dated line | frozen-head ledger line 14 |
| frozen-head | CR-09: the tests passed before and after the fix | No change: the equality guard pins the two patterns and the self-check only shows the comparison can fail; Task 12 added a dated line | frozen-head ledger line 15; `tests/identity/test_roles_file.py:146` and `:151` |
