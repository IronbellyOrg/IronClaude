# Independent review of design.md (release-testing)

Status: complete. Sections A to E and the verdict are below.

Reviewed: design.md (329 lines), brief 02, shared context 00, merged-requirements.md (466 lines), identity design lines 98 to 133 and 244 to 251. Checked against the repo on 11 Dec 2026 (read only): closeout skill size (SKILL.md 127, command 99, 13 files, scripts 1338 + 237 lines), the cited lines in WORKER-CONTRACT.md:24, test_worker_contract.py:978, test_routing_refresh.py:37, HOW-WE-WORK.md:237, release-procedure.md:24, test_release_procedure.py:52, test.yml lines 5 and 7; `gh issue create --help` of gh 2.103.0 (has `--parent` and `--type`); the org issue types (Task, Bug, Feature, Test, Command exist); the fork is PUBLIC (`gh repo view`); the fork has 148 open issues. Nothing was posted anywhere.

Finding ids: BLK-n blocking, MED-n medium, NOTE-n note.

## A. Coverage of brief 02

Seven items of brief section 2:

| # | Brief item | Where design.md answers it | Result |
|---|---|---|---|
| 1 | Promote daily to staging: pause, PR locked to the commit, merge, resume; merge commit or fast-forward; where version bump and changelog land; one candidate; previous candidate | D3.1 (merge commit, `--match-head-commit`), D3.3 (bookmark instead of a pause, stated), D4.2 (lock), D3.6 and D3.7 (drop, flow-back), section 15 Q1 (version bump on daily) | Covered. The version-bump answer lives only in section 15 Q1 and handoff line 5 of section 9; acceptable. |
| 2 | Parent issue and one sub-issue per test; claimable by the issue pipeline | Section 4 (D4.1 to D4.4) | Covered. Flags `--parent` and `--type Test` exist (verified today); the link end to end stays UNVERIFIED until P6, as the design says. Row issue lifecycle is not stated: MED-4. |
| 3 | Catalogue: what, how, agent or human, where, evidence, blocks; which rows run when | Section 5 (D5.1, D5.2) | Covered except the per-row evidence column, dropped without a line in section 14: MED-7. The mapping from RB1 to RB17 and D01 to D16 is not in the design (it is in MR D4.4); NOTE-1. |
| 4 | Scorecard, pass mark, never-waived checks, missing evidence blocks | D6.3, D6.4 | Covered. Effective waiver cap differs from the Q6 recommendation: MED-2. |
| 5 | Fix loop: what reruns, when fixes flow back | Section 7, D6.4, D3.7 | Covered. Rows newly triggered by a fix are not selected: MED-3. |
| 6 | Coder test template as a separate item | Section 8 | Covered (five lines, no Coder internals). |
| 7 | Result: record in the form `release` reads; close issue 429's gate | D9.1, D9.2 and the HANDOFF block | Covered. Block is 15 lines, one block, as the owner asked. Source of some record fields is not stated: MED-6. |

Brief section 3, "Do not": no runner, dashboard, score database or plugin system is present; each test is an issue with a checklist. "Do not duplicate release or post-release": the catalogue row id `G1` reuses the name of release-procedure gate G1 with different content (NOTE-2); its checks of version places and release notes overlap release's G3 and G4, which MR D4.4 accepted ("checked here, written by release-prep").

Brief section 4, handoff: "Where the hand-test guides now written by post-release belong is a boundary to settle with brief 4." design.md has no such boundary. It says only that hand-test guides D and E stay cut (line 300), that H1 "replaces the hand-test guides" (line 140, a reason cell) and that post-release edits are "not in this PR" (line 234). MR section 9 had a six-point proposal (release-testing owns what must pass before the tag; post-release keeps workstreams A, B, C and stops writing D and E; the two guide templates are not moved; post-release does not call `check`). None of it reached the design.

**BLK-1 (Missing deliverable): the post-release boundary is absent.** Affected action: brief 4's reconciliation and post-release itself. Evidence: brief 02 section 4 sentence quoted above against design.md lines 140, 234, 300, which state no boundary. If the design is corrected, it gains a short block (about 6 lines) stating who owns D and E, what post-release keeps (A, B, C) and that post-release never calls `check`. Without it post-release keeps writing guides D and E and a release gets two test sets that disagree on pass criteria (MR section 9 point 6, which the design dropped). The brief says shared-context handoffs are "compared afterwards"; there is nothing to compare.

(Details of what else was checked are at the end of this section.)

Other brief items checked and present: smallest-design rules (section 0, 13, 14 "Cut or deferred"), size ceilings (SKILL.md at most 110 against 127, command at most 95, 3 scripts, 11 files), role words (grep of design.md for `integration`, `master`, `main`: only two hits, both quotes of facts, none inside a proposed skill text), the identity HANDOFF cited by line (lines 104 to 128; items 3 and 4 at 119 to 127; ID line 131 and line 248 re-read and true), registration list (section 11), the 12 open questions with flip effects (section 15), the one-block handoff to `release` (section 9). Brief 02 has no separate success-criteria list; the closest are the shared-context rules, which are covered.

## B. Cuts that may be unsafe (section 14, numbers 5, 9, 10, 11, 15, 16)

### B1. The lock and the author filter trust an issue any stranger can create

Cut 9 and D6.2 make the author filter the only defence against outsiders, and the fork is PUBLIC (verified today). The filter compares each comment with "the parent issue's author" (D6.2 line 150, D9.2 line 197). But the parent is found by `file-tests.sh open` (D4.2, line 109) from any open issue whose title starts `[RELEASE TEST] candidate` and whose body holds the marker. There is no author test on the parent itself. The marker text is public (it is in the skill and in every real parent), and anyone can open an issue.

Sequence of events (candidate case):
1. A stranger opens an issue titled `[RELEASE TEST] candidate abc1234` with the body `<!-- sc:release-testing candidate X=<40-hex of any commit that exists on a fork branch> -->`.
2. The owner runs `/sc:release-testing` ("promote now", no second confirmation, line 45). `open` finds one parent, no `--commit`, so it prints `PARENT <P> X=<stranger's sha> state=open` (line 111) and does not run `promote.sh check` (that happens only on the none-found path, line 112).
3. `promote.sh run --parent P --commit X` (D3.3) has no ancestor test, no merge-tree test and no daily test among its six steps. It pushes the bookmark, opens the PR into the staging branch, waits for `Tests`, and merges with the head pinned. The staging ruleset is assumed to need 0 approvals (P2, Q2). A commit that was never reviewed on the daily branch is now on the staging branch.
4. Release is still protected, because the owner's record is posted by the owner's login and `check` wants a record by the stranger (the parent's author), so it would print `RECORD refuse why=none`. The cost is a polluted staging branch, a flow-back that needs a daily review (`staging_differs` from then on), and a stuck candidate that only the three manual drop commands clear.

Sequence of events (forged gate case): when no real parent is open (testing skipped, or after a drop), the stranger opens the same kind of issue and posts a comment `<!-- sc:release-testing record commit=<head> decision=GO -->` with a block saying `verdict: PASS` and `owner_decision: GO`. They are "the parent's author", so `check` accepts it, and `release` merges an untested head (D9.2 does not recompute or re-read rows, by design). Two real open parents is the one case the text leaves unspecified for `check` ("the single open parent"); it should refuse.

Who would notice: the first case, the owner, but only after the merge (an unexpected `source=` in `PROMOTED`); the second, nobody until after the release.

**BLK-2 (Safety): the parent is not authenticated, so the one defence named for a public repository is anchored on a value an outsider controls.** Affected actions: Wave 1 `open` then `run` (merge into a protected branch of an unchecked commit), and `record.sh check` (the gate that issue 429 asks for). Evidence: lines 109 to 112, 150, 197 and the six steps of D3.3. Correction changes behaviour: `open` and `check` must accept a parent only when its author equals the login that is running (`gh api user -q .login`, one call, one comparison; today that prints `clayphi`), and `run` must repeat the three `check` lines before step 4 (merge) when the PR is not yet merged (reads only, the code already exists). Note this also changes the stated limit "agents and the owner share one login": the comparison is then with that shared login, not with whoever opened the issue.

### B2. Cut 5 (nine tokens): `wrong_remote`, `merge_commit_off`, `no_new_tree`, `version_mismatch`, `version_already_tagged`, `review_required`, `merge_unconfirmed`, `branch_moved`, and two check tokens merged

- `wrong_remote`: the repo rule says the clone has only `origin` and no remote for the upstream may exist, and closeout (SKILL.md line 61) also resolves `origin` and checks no more. The design's `<R>` comes from the remote role and every call names it. Cut is fine. NOTE-3: nothing compares `<R>` with the fork name, so a clone whose remote role points at the upstream would work on the upstream; the repo rule forbids that remote, so this is the same guard closeout has, not a new gap.
- `merge_commit_off`, `review_required`, `merge_unconfirmed`: gh refuses and prints why (`gh_failed`), or the verify step reads the PR state. The owner sees it at once. Cut is fine.
- `no_new_tree` (commit already on staging, or already in the release branch): an `X` equal to staging passes the merge-tree test but `gh pr create` fails with no commits between (`gh_failed`); an `X` already released and older than staging fails `staging_differs`. The text of that refusal ("staging holds changes daily lacks: open a pull request from staging into daily") would then be wrong for the second case (the content is already on daily, `X` is simply older than staging, and a flow-back PR would be empty). NOTE-4.
- `version_mismatch`, `version_already_tagged` moved into G1, which is `yes`, so the owner can waive it. A mismatch or an already-tagged version is now found after the promotion and after every agent row has run, and the way out is a fix PR into staging. The failure can happen; the owner sees it in the printed record (`G1 FAIL (yes)`) before saying go, and a waived already-tagged version only fails later at the tag step (tags are permanent, so creating the same tag is refused). Time lost, nothing lost or exposed. MED-1: one `git ls-remote --tags` line in `promote.sh check` would find it before anything is written, and the design already has the read.
- `branch_moved`: step 6 reads the bookmark tip before it deletes it and treats a mismatch as a warning. Fine.
- `no_pr_checks` plus `checks_failed` as one `checks_not_green`: fine. One related first-run effect in C5.

### B3. Cut 9: `check` neither recomputes nor re-reads row comments (and cuts `comment_id`, `result_sha256`, `row_changed`)

What it guarded in MR D8.4: a row's evidence changed after the record was posted, and a record whose written verdict differs from its rows.

- Can the failure happen? The record is posted by the skill's own script, which refuses GO unless the verdict is PASS (D9.1). So a record that disagrees with its rows cannot be made by the skill. It can be made by editing the comment afterwards. GitHub shows the author of a comment as its original author even when someone else with write access edited it (UNVERIFIED here: that write-access users can edit other people's issue comments; GitHub's moderation docs say they can). Then `check` reads `owner_decision: GO` from the edited body and prints `RECORD ok`. The old per-row hash did not stop that either (the record body itself was editable), but the recompute made a casual flip of one field fail.
- Who would notice: GitHub shows an "edited" label on the comment. No script looks.
- The cheapest repair is smaller than the cut machinery: the REST comment object has `created_at` and `updated_at`; `check` refuses when they differ (`unreadable` or a new `edited` token). One comparison, no hashes, nothing recomputed.
- Grade: the actor needs write access, the release PR still needs a person's approval (shared context item 6), and the limit "same login" is already stated. MED-5, not blocking.

### B4. Cut 10 (three verdict words to two) and cut 11 (waiver cap of 2 removed)

- Cut 10: PASS or NOT_PASS with one reason per cause carries the same information (`S2 MISSING (yes)`, `A1 FAIL (hard)`). `check` reads only PASS. No loss found.
- Cut 11, the arithmetic is right: with 37 total, one waived `yes` row gives 35/37 = 94.6 and two give 33/37 = 89.2 (3300 against 3330); light tier 28: 26/28 and 24/28 = 85.7. So the score caps waivers at one in both tiers.
- What changed: MR Q6 recommended "90 and a cap of 2". The design's working answer yields a cap of 1, and in the light tier the `yes` rows are only G1 and S1, so two waivers are the whole set. Section 15 row 6 states "the cap comes from the score (one waived `yes` row)" but does not say it is not the recommendation. The owner's rule is to take the recommendation as the working answer and list the effect of flipping. MED-2. Also the practical limit bites in the first weeks: S1, S2 and M2 run as stand-ins until the Coder template exists (section 8), so two stand-in `yes` rows that cannot run on one day mean NOT_PASS with no way forward except NO-GO. Whether that is wanted is the owner's call and the design should say so in one line.

### B5. Cut 15 and cut 16

- Cut 15 (blocked-by link from a failed row to its bug; the skill closing that bug; the `candidate #<parent>` line in fix PR bodies; the foreign-merge concept). A foreign merge into staging only moves the head, the `every` rows rerun, nothing untested is recorded: confirmed by D6.3 (PASS needs the evidence commit to be the head, or the paths rule). Nothing is lost there. What is lost is the bug issue's end: a closing keyword in a fix PR into a non-default branch does not close the issue (MR says UNVERIFIED), the skill no longer closes it, and nothing else does. See MED-4.
- Cut 16 (head-bound special rows, no-effect list, Coder-row exception, `coder_pin`): the `every` rows, including S1 (installed commit equals the staging head), rerun on every new head, so the Coder-pin question is covered by S1. One gap in the paths rule remains: MED-3.

## C. Walk-through

### C1. Happy path, `/sc:release-testing` to `RECORD ok`: works, with two gaps

Wave 0 reads the roles and checks `gh` and `jq`. Wave 1: `open` finds nothing, runs `check` (staging exists, X on daily, merge-tree gives the tree of X), creates the parent (marker holds X), then `run` pushes the bookmark, opens the PR, waits for `Tests`, merges with the head pinned and verifies `M^2 == X` and `tree(M) == tree(X)`. Wave 2: `rows` files the selected rows under the parent; the session runs each `agent` row and posts through `record.sh result` (the commit must be the live staging head `M`, which is what U1 installs). Wave 4: `build` prints the record, the owner says go, `post` writes the comment; `release` later runs `check` and gets `RECORD ok`. The order is consistent.

Gaps found while walking it:
- The skill never runs `check` itself after `post`, so "gate closed for this head by `RECORD ok`" (D9.1) is never shown to the owner. One extra read-only call at the end of Wave 4 would show it. NOTE-5 (this and the unspecified fields of `templates/result.md`, which the design describes only as "the fixed result block" with the open human rows listed).
- A selected `human` row (H1, `no`, for any change under `docs/user-guide/**`) can never be PASS inside one session: no row result means NOT_PASS (D6.3 part 3). The flow does resume (a person works the checklist, the owner pastes the evidence, the session posts it, the same command reruns), but the design never says that the first run of a docs-touching candidate ends unfinished by construction. NOTE-6.

### C2. Crash at each of the six steps of `promote.sh run`: resumes correctly in five, one edge breaks

The parent is created before the merge (D4.2 inside `open`, then D3.3), so a crash can never leave a merged promotion without a parent. Each rerun takes X from the open parent's marker.

| Step | Crash point | Rerun result |
|---|---|---|
| 1 Bookmark | before or after the push | reads `promote-<sha7>` at X: pushes or prints `already_final`. Works. |
| 2 Open PR | after create, before read-back | reads "a PR for that head (any state)", finds it, does the read-back. Works. **Breaks when that PR is closed**: see MED-8. |
| 3 Wait for CI | during the wait | waits again (up to 30 minutes), newest attempt decides, so a re-run of a flaky workflow works. Works. |
| 4 Merge | after the merge, before the print | reads PR state MERGED, goes to step 5. Works. |
| 5 Verify | mid-way | reads only. Works. A `tree_differs` leaves the PR merged, and D3.6 (three commands) starts with "close the promotion PR", which is already merged; no recovery path is written. NOTE-7. |
| 6 Clean up | before the delete | bookmark still at X: deletes it; a leftover bookmark is only a warning. Works. |

**MED-8: step 2 reads a PR "in any state".** Sequence: the owner drops candidate 1 with the D3.6 commands (promotion PR closed with a comment, bookmark deleted, parent closed), fixes the cause (for example P3, the `Tests` trigger on the staging branch, which is exactly the first-run problem in C5), and runs the command again with the same X. `open` makes a new parent, step 1 re-pushes the bookmark, step 2 finds the closed PR for that head, treats it as done, step 3 waits on a closed PR for 30 minutes and step 4 `gh pr merge` fails (`gh_failed`). The only exit is a different sha. Correction: read open or merged PRs only. Who notices: the owner, after 30 minutes.

**Planted or stale resume also skips `check`** (the part of BLK-2 not caused by an attacker): after a crash, a rerun the next day finds the parent and goes straight to `run`; if staging moved in between (section 7 explicitly allows a foreign merge into staging while a candidate is open), the merge goes ahead, `tree(M) != tree(X)` is found after the merge, and the candidate is stuck at step 5 (NOTE-7). Repeating the three `check` lines inside `run` before step 4 removes it.

### C3. A candidate with a failed row and a fix PR: works, with one gap

A1 posts `RESULT A1 <M> FAIL`; `build` prints NOT_PASS with `A1 FAIL (hard)`. The session files a bug (`/sc:issue --create --mode bug`) and a fix PR (`/sc:pr-submit --monitor 3 --base <staging>`, UNVERIFIED that it accepts the staging role), and merges it with `promote.sh merge --pr <n>` (newest `Tests` attempt on the PR head, head pinned). The head moves from `M` to `M2`.
- Which rows rerun (D6.4): all 10 `every` rows (U1 to U3, G1, A1 to A4, A6, S1), the failed row, and any `paths:` row whose evidence is not an ancestor of `M2` or whose globs match a changed file. Everything else prints `CURRENT`.
- What `build` prints: one line per row with `CURRENT` or `RERUN`, then `verdict: NOT_PASS` with one reason per row that has no current result, so right after the fix the reasons list reads `U1 MISSING (hard)` and so on for each rerun row. That is accurate but looks like ten failures; a one-line explanation in `refs/run.md` would help. NOTE-8.
- If a fix lands after the record was posted: `check` prints `RECORD refuse why=head_moved` (exit 1). The session runs `build` again for `M3`, asks again, posts a new record; `check` takes the newest record by the parent's author. Works.
- Gap: rows are selected once, from the diff of X (D5.2). A fix that touches paths no selected row covers runs no row for them: MED-3. Example: the candidate changes only docs (light tier), U1 fails on an installer defect in code the diff did not touch, the fix edits `src/superclaude/cli/install*`; S2 (hooks, `cli/install*`) was never filed, so nothing exercises the fix beyond the `every` rows. The reason in D5.2 for reading everything against X is the first-parent count; it does not apply to the diff, which is the same for X and for a staging head whose tree equals X.

### C4. A second `--commit <other>` while a candidate is open: works

`open` finds one parent with another X and prints `REFUSE candidate_open P=<P> X=<X>` before anything else is written. Two found (a race) refuse naming both. The way out is the three D3.6 commands, which `refs/promote.md` lists; the refusal line should print them or point at the ref. With BLK-2 fixed, a stranger's issue no longer counts here.

### C5. First ever run, only a staging branch cut from the release tip: works today

I ran the rule against the fork's two branches read only (after `git fetch origin`): `origin/master` is an ancestor of `origin/integration` and `git merge-tree --write-tree origin/master origin/integration` prints `3c4ad73a...`, which equals the tree of `origin/integration`. So a staging branch cut from the release tip would pass `staging_differs` today. If the release tip ever held a commit the daily branch lacks (the situation of the untagged `master` commit mentioned in the shared context), the refusal fires and its message is right. Remaining first-run effects, none blocking: (1) P3 missing means the parent, the bookmark and the PR are created and then step 3 waits 30 minutes before `checks_not_green`; a cheap read of the workflow's branch lists in `check` would refuse before writing (NOTE-9, and MED-8 follows when the owner retries with the same sha); (2) `gh issue create --type Test --parent` is unproven until P6, as the design says (the flags exist; the end-to-end link is the question); (3) `git merge-tree` writes tree objects into the local object store, so "read only" in D3.2 means no remote and no ref change (NOTE-10).

## D. Internal consistency

### D1. Numbers: all agree

Counted from the table in section 5: 15 rows; `hard` 9 (U1 to U3, A1 to A6), `yes` 4 (G1, S1, S2, M1), `no` 2 (M2, H1); `every` 10 (U1 to U3, G1, A1 to A4, A6, S1), `paths:` 5; weights 27 + 8 + 2 = 37 and 8 x 3 + 2 x 2 = 28 for the `every` rows. Files: 11 in the skill folder (SKILL.md, 2 refs, 5 templates, 3 scripts) plus the command; closeout has 13 (verified by listing). Subcommands: 3 + 2 + 4 = 9. Script lines 150 + 170 + 260 = 580 ("about 600"); closeout's 1,575 = 1,338 + 237 (verified; `deny-names.txt` has 12 more). Worked score cases of D6.3 recomputed: 3400 against 3330, 3300 against 3330, 91.9, 89.2, 94.6, 92.9, 85.7 all right. Refusal tokens: `no_staging`, `not_on_daily`, `staging_differs`, `checks_not_green`, `tree_differs`, `candidate_open` (6) plus `git_old`, `gh_failed`. Cut 12 removes 15 rows and the list of removed ids adds to 15. The cited lines in WORKER-CONTRACT.md:24, test_worker_contract.py:978, test_routing_refresh.py:37, HOW-WE-WORK.md:237, release-procedure.md:24 (the "merged as a merge commit" sentence is there), test_release_procedure.py:52 and test.yml lines 5 and 7 are true today. UNVERIFIED limit of D4.2 (fewer than 500 open issues): resolved today, the fork has 148.

### D2. Inconsistencies and gaps in the text

- **`check` before the merge**: D3.2 heads it "runs before anything is written", section 2 says `run` "never repeats the pre-merge check", and the Wave 1 row runs it only inside `open` on the none-found path. Whether `run` repeats it is not stated; see BLK-2 and C2. NOTE-12 also: `candidate_open` is counted in section 0 among the "promotion refusal tokens" but belongs to `file-tests.sh open`; the "3 rounds" of MR D6.3 became "3 merged fix PRs" (so three PRs merged together stop the run) and is not in the cut list.
- **MED-6, record fields with no stated source.** The parent "is the only state" (it holds X). The record needs `tier`, `promotion_pr`, `fixes[].pr` and `version`. `version` is read from `pyproject.toml`; `fixes` can come from the first-parent log after `M`; `promotion_pr` can come from `gh pr list --head promote-<sha7> --state merged`. `tier` is known only inside `rows` (it needs the release diff and the commit count) and nothing stores it: `build` would have to rerun the selection, or `rows` would have to edit the parent body, which is a write the design does not list. An implementer will invent a store. Correction: drop `tier` and `promotion_pr` from the record (the parent title and body already name the candidate), or state the source.
- **MED-7, the per-row evidence column was dropped without a line in section 14.** Brief 02 item 3 asks, for each test, for "the evidence". MR section 4 had an `evidence` column. The design's table has `what it checks and how`, `who`, `where`, `blocks`, `when`; the evidence of a row appears only inside some cells (U1 `REAL_HOME_CHANGED`, A4 "no output"), with the generic format in D6.1 and the row body. Not hidden harm, since each row's pass condition is in its cell, but the brief item is partly answered and the cut is not listed. Correction: one column back (it is data, one phrase per row), or a line in section 14.
- **MED-9, Q5 was `hard` in MR and is now inside G1, which is `yes`.** MR made the integrity of the tested head (staging head tree is the promoted tree, newest `Tests` attempt is `success` on it) a never-waivable row (MR D5.3, section 4 Q5). The design folds it into G1 as `yes` (cut 12: "Q3, Q4, Q5 into G1"). The tree half now lives in the `tree_differs` refusal, so the loss is the CI half: the owner can waive "CI is red on the staging head" and `check` still prints `RECORD ok`. `release` runs its own CI gate on the merge commit (release-procedure, gate G2, line 126 per MR), which limits the harm; the owner decides waivers in words. Still a change of a `blocks` value that cut 12 does not mention and the owner's list of never-waivable checks (issue 429) should be decided on purpose. Correction: say it in section 14 row 12, or split G1 so the CI part is `hard`.
- **MED-4, lifecycle of the row issues and of the bug issues.** Only the parent has an end (D4.2 line 114: `release` closes it with the tag link; D3.6 closes it as not planned on a drop). Nothing closes the 10 to 15 row issues of a candidate, and with cut 15 nothing closes the bug issue after its fix merged into the staging branch (a closing keyword acts only on the default branch, MR D3.5 "UNVERIFIED"). The rows carry `Acceptance Criteria` and `Test plan` on purpose so that `/sc:issue --claim` can read them (D4.4), so a row left open from an old candidate stays claimable by a worker, who would run it against an old head. Lock detection is unaffected (it looks at parents). Correction: one sentence naming who closes rows (the drop commands and `release` at the tag, or `post` for PASS rows) and who closes a fixed bug (the session, one `gh issue close`).
- **NOTE-13**: how the `WAIVE` comment is posted is not stated (not `record.sh result`, whose `bad_form` refusal wants a `RESULT` line; presumably plain `gh issue comment` on the row's issue). **NOTE-14**: `rows` creates a row, the link read-back fails, `orphan` is printed and the script exits 1; a rerun before a person attaches it reads the sub-issue list, does not see the row, and creates a duplicate row. Rare; P6 shows whether `--parent` is atomic.
- **NOTE-11**: cut 12 says S3 (routing surfaces: `/sc:help`, `/sc:recommend`, the routing table equals the shipped commands) went into S1, but S1's cell has no routing step. S3 was a `no` row and CI tests the routing table, so nothing important is lost; the claim in the cut list is wrong.
- **NOTE-2**: row id `G1` is also the name of release-procedure gate G1 (a different check); MR used `Q` ids to avoid this.
- Token names: all tokens used in one section are defined in another (`already_final`, `candidate_open`, `staging_differs`, `no_staging`, `not_on_daily`, `checks_not_green`, `tree_differs`, `git_old`, `gh_failed`, `bad_form`, `stale_head`, `secret_found`, `never_waived`, `not_pass`, `orphan`, `E-NO-ROLE`, `E-GH-AUTH`, `E-NO-JQ`, and `none`, `head_moved`, `not_go`, `unreadable`). `unreadable` is the old exit-2 case folded into exit 1, consistent with "4 plus 2 exit codes". The "two open parents" case for `check` is undefined (needs a refusal, covered by BLK-2).
- Record block against `build` and `check`: `check` reads `commit`, `verdict`, `owner_decision` and prints `version` and `parent`; `build` prints every other field. `schema: 1` and `scorecard: v1` are read by nothing now that the `scorecard_version` token is cut (section E).
- Section 0 table against the sections it summarises: every row matches (files, subcommands, flags, tokens, resume, rows, verdict words), with the one exception of the waiver cap noted in B4.

## E. Over-engineering that is left (owner's test: what failure does it prevent that nothing cheaper prevents)

The design is already lean; the cuts in section 14 are sound apart from the findings above. What still fails the test, at most five, none worth blocking on:

1. **`schema: 1` in the record.** Nothing reads it (the `scorecard_version` token that would have used a version was cut, and `release` never parses the record). It prevents no failure. Cheaper: delete the line; `scorecard: v1` stays because issue 429 asks for a versioned scorecard.
2. **Record fields `tier`, `promotion_pr`, `source_commit`, `parent_issue`.** `check` reads none of them, and `tier` has no stored source (MED-6). The parent issue, whose number and title already name the candidate, is the link. Cheaper: keep `commit`, `version`, `rows`, `score`, `waivers`, `fixes`, `verdict`, `owner_decision` (what brief 02 item 7 lists).
3. **The second `candidate_open` branch for "two parents found".** It prevents a duplicate parent from a race, but the design itself says no lock exists on GitHub and the same race can happen between `open` and `rows`. Once BLK-2 is fixed (author equals the running login) a single refusal sentence covers both; the separate two-parent text in D4.2 and in the tests adds a case with no extra protection. Marginal; keep if `check` needs it (it does need a defined result for two parents).
4. **A6 as a separate hard row.** Repo CLAUDE.md already makes the `--repo` rule a review rule, and several tests in `tests/skills/test_worker_contract.py` already assert it per skill (lines 4066 onward). Whether one existing test covers shipped scripts, commands and skills as a whole is UNVERIFIED; if one does, A6 is a second run of a check that CI already runs inside G1. Cheaper: point A6 at that test, or keep it only for the new scripts of this skill.
5. **`promote.sh merge` as a public subcommand.** It is justified in section 13 (steps 3 and 4 reused, no new rule). No cheaper option exists that keeps the pinned-head rule for fix PRs; listed only because it is one of the 9 subcommands. No change recommended.

Everything else checked against the test passes: the bookmark branch (a PR head must be a branch and daily keeps moving), the 30-minute wait, the head check inside `result`, the secret scan (cannot be taken back once posted), `record.sh post` as a separate step (the owner decision sits between `build` and `post`), the marker-based lock, and the single merge-tree rule.

## Findings summary

| Id | Grade | Where | One line |
|---|---|---|---|
| BLK-1 | BLOCKING (missing deliverable) | A | The post-release boundary (who owns hand-test guides D and E) required by brief 02 section 4 is absent. |
| BLK-2 | BLOCKING (safety) | B1, C2 | `open` and `check` trust any issue carrying the marker, the author filter is anchored on the parent's author, and `run` skips `check` on resume; on a public repo a stranger can steer a promotion or forge the gate. |
| MED-1 | MEDIUM | B2 | Version and already-tagged checks moved into the waivable G1 row, found only after promotion and all row runs. |
| MED-2 | MEDIUM | B4 | The design's effective waiver cap is 1, the Q6 recommendation was 2; not flagged as a departure. |
| MED-3 | MEDIUM | C3 | `paths:` rows are selected from the diff of X only, so a fix that touches uncovered paths runs no matching row. |
| MED-4 | MEDIUM | D2 | No one closes row issues or the bug issues; old rows stay claimable. |
| MED-5 | MEDIUM | B3 | `check` reads an editable record comment with no `updated_at` test. |
| MED-6 | MEDIUM | D2 | Record fields `tier` and `promotion_pr` have no stated source. |
| MED-7 | MEDIUM | D2 | The per-row evidence column from the brief was dropped without a line in section 14. |
| MED-8 | MEDIUM | C2 | Step 2 reuses a PR "in any state", so re-promoting the same sha after a drop breaks. |
| MED-9 | MEDIUM | D2 | Q5 (CI green on the staging head) went from `hard` to waivable inside G1 without a note in section 14. |
| NOTE-1 to NOTE-14 | NOTE | A to D | Wording, a wrong claim in the cut list (S3), the `G1` name clash, text of one refusal, unspecified result block, and similar. Details in the sections above. |

Verdict: FAIL
Blocking findings: BLK-1, BLK-2
Counts: 2 BLOCKING, 9 MEDIUM, 14 NOTE

## Second review (narrow), of design.md as changed by design-fixer (349 lines; log: review/log-fixes.md)

### Findings from the first review: all confirmed fixed

| Id | Result | Where it is now |
|---|---|---|
| BLK-1 | Fixed | New section 10 (lines 223 to 230): six points covering who owns hand-test guides D and E, what post-release keeps (A, B, C), the files it must stop writing (all five named files and the routing fixture exist, checked), and that post-release never calls `check`. |
| BLK-2 | Fixed | D4.2 (line 113): running login read with `gh api user -q .login`, a parent counts only when `author.login` equals it, two parents refuse `candidate_open`. D3.3 (line 77) and section 2 (line 55): `run` repeats `check` before the merge when the PR is not merged. D9.2 (line 202): same parent rule, two parents or none refuse, `edited` refusal. D6.2 (line 154) and section 13 tests (lines 255, 257) cover a parent and a record by another login. I re-walked the stranger case: a planted issue is ignored by `open`, so the real candidate proceeds and no unchecked commit reaches `run`. |
| MED-1 | Fixed | `check` lines 3 and 4 (lines 67 to 70): `already_on_staging`, `version_not_ready`; B1 lost the version and tag content. |
| MED-2 | Fixed | D6.3 (line 166) and section 16 row 6 (line 328) state the recommended cap of 2, the effective cap of 1, and mark it a departure the owner may flip. The 89 case recomputes right (3300 against 89 x 37 = 3293 passes; the light tier 24 of 28 = 85.7 still fails). |
| MED-3 | Fixed | D5.2 (line 148): `paths:` rows are selected from `<release>..<staging>`; the commit count stays on `X`; Wave 3 and D6.4 rerun `rows` before `build`. |
| MED-4 | Fixed | D3.6 (four commands), section 7 (line 172, bug issue closed by the session, UNVERIFIED keyword note), handoff item 5 (line 219, row issues closed with the parent). |
| MED-5 | Fixed | D9.2: `updated_at` against `created_at`, UNVERIFIED mark kept in D9.2 and section 17. |
| MED-6 | Fixed | D9.1 record block trimmed to what `check` and brief item 7 need; a source for each field; dropped fields are section 15 row 21. |
| MED-7 | Fixed | `evidence` column in D5.1 (8 columns), carried into the row body (D4.4). |
| MED-8 | Fixed | D3.3 step 2 reads OPEN or MERGED PRs only. |
| MED-9 | Fixed | Section 15 row 12 now says Q5 was `hard`, is the CI part of B1 (`yes`), names the release CI gate (line 126 of the procedure, G2, verified) and how to reverse. |

### Re-check after the renumbering and the new text

Counts agree: 15 rows; `hard` 9 (U1 to U3, A1 to A6), `yes` 4 (B1, S1, S2, M1), `no` 2 (M2, H1); `every` 10, `paths:` 5; weights 37 and 28; the six worked score cases and the 89 and 95 and 80 flips recompute right. Files 11 plus the command; subcommands 3 + 2 + 4 = 9. Refusal tokens: section 0 names 8 (`no_staging`, `not_on_daily`, `already_on_staging`, `version_not_ready`, `staging_differs`, `checks_not_green`, `tree_differs`, `candidate_open`) plus `git_old` and `gh_failed`; D3.2 has the five `check` refusals that `refs/promote.md` and section 14 name ("five"); section 13 tests every token. `check` tokens for `release`: `none`, `head_moved`, `not_go`, `unreadable`, equal in D9.2, the HANDOFF block, section 0 and section 13. All internal "section N" and "D3.x" references resolve to the right section after the renumbering (sections 0 to 17; the "section 3", "7", "8", "11", "13", "15", "16" references in sections 1 to 17 were each checked; "MR section N" references are to the requirements and are right). No `G1` remains, no em or en dash, no `integration` or `master` in the design. Line citations added by the fixer are true: release-procedure.md lines 99 and 181 (`--match-head-commit` merge lines), line 126 (G2), sc-issue-protocol SKILL.md line 92 ("Workers never write to either"), `src/superclaude/commands/README.md` line 9 (six parity-tested commands), test_routing_refresh.py line 662, CHANGELOG `[Unreleased]` heading at line 5.

**Blocking findings: none. Contradictions that block: none.**

Minor items, one line each (none needs another round):
- Line 61 heads `check` "runs before anything is written", but D3.3 (line 77) repeats it after the bookmark and PR exist; true only for `open`. Wording.
- Line 82 (D3.3 step 2): a stranger can open a PR from their own fork with a branch named `promote-<sha7>` (the name is predictable); `gh pr list --head` matches by branch name, step 2 would pick it, and step 4's head check then stops the run. The merge stays safe (pinned to `X`), so it is a nuisance stop only; filtering on a same-repository head closes it.
- Line 306 (section 15 row 12): "15 of the 30" rows cut is right by count only because MR S2 (absorbed into S1, per D5.1 line 126) is missing from the list and B1 is new; list MR S2 or reword.
- Line 101 (P6): add `gh api user -q .login` to what the rehearsal proves, since D4.2 and D9.2 now depend on it (it fails for some app tokens) and a failure stops the whole skill closed.
- Line 202: a `release` session under another login fails closed with `none` and no override; stated, accepted, and worth one line for brief 3's reconciliation.

Second review verdict: PASS (0 blocking, 5 minor notes)
