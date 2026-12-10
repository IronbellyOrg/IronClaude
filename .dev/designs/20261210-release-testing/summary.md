# Release testing: the plan in plain English

For the owner. Written 10 Dec 2026. The full design is `design.md` in this folder (section numbers below point into it). Nothing has been built, posted or committed.

## 1. What it is

A new command, `/sc:release-testing`, that an agent runs between "daily work is ready to release" and the `release` skill. It takes one commit from the development branch (where day-to-day work lands), puts it on the staging branch (where one release candidate is tested), files one GitHub issue per test, gets the tests run, scores them, and asks you for go or no-go. It writes down the answer in a fixed form that the `release` skill can check before it merges anything. It does not bump versions, tag, or write the hand-test guides; the version bump belongs to the development branch before promotion, the tag to `release`, and the user and technical docs to `post-release`.

The first plan for it (the merged requirements, 466 lines) had 30 tests, 10 script commands and 15 reasons for the promotion step to refuse. This design keeps everything the brief asks for and is about half the machinery: 16 tests, 9 script commands, 9 named refusals plus 2 generic ones, one flag. Section 15 of the design lists every cut with a one-line way to put it back.

Size, stated plainly: `design.md` is 355 lines, about 65 KB. The first draft was about 50 KB. It grew 15 KB because an independent review found two real gaps and nine smaller ones, and the fixes added text (a new section on the boundary with `post-release`, and the checks against forged issues), and then because of the later answers (approval wait, separate CI row, release checks). The skill itself stays small: 11 files, three scripts of about 600 lines in all, against `sc-closeout-protocol`'s 13 files and 1,575 script lines.

## 2. What it does, step by step

1. **Reads the branch names** from the identity file that piece 1 is building (the roles development, staging and release; the remote is the typed name `origin`, not a role). If the file or a name is missing it stops and says what to add. It never guesses a name. It also stops if `gh` is not logged in or `jq` is missing.
2. **Opens the candidate.** It first checks who is logged in to GitHub. If a candidate (an open parent issue made by that same login) already exists it carries on with that one. If you ask for a different commit while one is open it refuses and names the open one. If none is open it runs six read-only checks: staging exists, your commit is on development, your commit is not already on staging, the version files agree, the changelog's unreleased section is empty and the version is not yet tagged, the release branch is already inside your commit, and putting the commit on staging would give exactly that commit's content (so no fix is lost). Then it creates the **parent issue**, `[RELEASE TEST] candidate <sha>`. That open issue is the only lock and the only memory: it holds the full commit id, so a rerun after a crash finds its place. Only issues by the running login count, because the repository is public and a stranger could otherwise open a fake one.
3. **Promotes.** It pushes the commit to a short-lived branch called `promote-<sha>` (GitHub needs a branch to open a pull request from, and a branch stays put while development moves on). It opens a pull request into staging, waits up to 30 minutes for the `Tests` checks to pass, repeats the six checks if the pull request is not yet merged, and then needs an approval: staging has the same rule as development (one approving review, code-owner review, admins may bypass by pull request). The skill never approves its own pull request and never uses the admin flag, so it stops with a plain message naming the pull request that needs an approval or your bypass. A reviewer or you merge it by hand, and the same command carries on (it reads the merged state and checks that the merge has exactly the commit's content). Once approved it merges as a merge commit pinned to that exact commit, checks the result, and deletes the short-lived branch.
4. **Files the tests.** It picks the tests: the 11 that always run (the light set), plus any whose area the changes touched, or all 16 when the release is large (more than 50 commits) or a major or minor version step. Each becomes a sub-issue of the parent with a checklist. A test only a person can do is marked `(human)` and left unassigned.
5. **Runs the tests.** The agent session runs every test marked `agent` in a throwaway home folder (a scratch copy of the user's setup, so nothing real is touched) and posts one evidence comment per test. Before posting, a script checks the comment names the right commit and holds no secret. People do the human tests and the agent posts what they paste. A run that selects a human test ends unfinished by design and the same command resumes after the person has done it.
6. **Handles a failure.** A failed test becomes a bug issue and a fix pull request into staging. The fix pull request also needs an approval, so the fix loop waits on a person for each fix (the cost of copying development's rule to staging). The agent merges the fix only when its checks are green, the commit matches and it is approved; if a person merged it by hand it carries on from there. It then files any new tests the fix's files select, and reruns by a simple rule: the always-run tests rerun every time; the area tests rerun only if the fix touched their area. A fix's changelog line goes under the new version, not under unreleased. After 3 fixes merged it stops and asks you whether to go on.
7. **Scores it.** Each test has a weight from how serious it is: never-waivable 3, blocking 2, advisory 1. Score is the weight passed over the weight selected, as a percentage. Pass mark 90.
8. **Decides.** PASS needs all four: every never-waivable test passed; every blocking test passed or you waived it; every advisory test has a result (it may fail, it is then listed as a known issue); score at least 90. Otherwise NOT_PASS with one reason per cause. The agent shows you the record in plain words and asks for go or no-go in chat.
9. **Writes the record.** One comment on the parent issue, in a fixed form. It cannot write GO over a NOT_PASS.
10. **Hands over.** The `release` skill runs one read-only command before it merges. It prints either `RECORD ok commit=... version=... parent=...` or `RECORD refuse why=...` (reasons: none, head_moved, not_go, unreadable). It also refuses a record comment that was edited after it was written. Release must merge only the exact commit it asked about, so a fix landing in between stops the merge. `release` asks you for its own go as well, for the merge, tag and publish. Release then closes the parent and its open test issues (as "not planned": they are test evidence, not work left to do) with the tag link (design section 9, the block `release` cites).

If a no-go candidate has fixes on staging, the next promotion refuses until a pull request from staging into development has merged. A candidate with no fixes needs nothing. To drop a candidate you say so in chat and the agent runs four commands (close the pull request, delete the short-lived branch, close the test issues, close the parent). The same four commands apply if a merge into release is decided not to be tagged.

## 3. Where it stops and `post-release` starts (new, design section 10)

This skill owns "what must pass before the tag". That includes what the two hand-test guides (the user guide and the sysop guide, D and E) used to cover: their steps become the checklist of the human test, and the evidence comment is the proof. `post-release` stops writing those two guides. It keeps the user docs, the technical docs and the install run on the real tag. This is a proposal for the `post-release` design to accept or counter, and this design edits none of those files. If `post-release` keeps writing the guides, a release gets two test sets that can disagree.

## 4. What it needs first (the skill does none of these)

- **P1 to P3, staging itself:** the staging branch, a ruleset for it (a copy of development's: one approving review, code-owner review, admins may bypass by pull request), and the `Tests` workflow listing staging so pull requests into it get checks. Until the workflow lists staging, the first run waits the full 30 minutes and then refuses. Owner: piece 1 or one separate issue.
- **P4, the identity file** from piece 1.
- **P5, the Coder test template** (a second Coder workspace template pinned to a staging commit). A separate item for the Coder repo (design section 8). Until it exists, the live-session tests run as a stand-in by a person or agent in a logged-in session, with nothing waived.
- **P6, one rehearsal on a scratch repository.** It is the only way to prove two things nobody has run: that `gh issue create --parent` links the issue, and whether a worker can run a test. It is also needed before issue 429 (the request for a release gate) is closed.

## 5. The 16 tests

Never-waivable (10): CI green on the staging head (C1, split out of the build row on the owner's answer, so a red CI cannot be waived), fresh install (U1), upgrade over the baseline Coder pins (U2), the `update.sh` path (U3), a user's edited files survive (A1), foreign or broken config survives (A2), containment (A3), no secret leaks (A4), hostile text in untrusted input (A5, only when the issue or pr-submit skills changed), the fork-only scan (A6). Blocking (4): release build on the staging head (B1: `uv build` and the release notes file; CI already runs the full suite and lint and is C1), a real session works (S1), the eval suite (S2), codegraph index cost (M1). Advisory (2): codegraph token cost (M2), one person follows the user install steps (H1). Each row names what its evidence comment must show. Section 5 of the design says why each is there; most trace to a defect found in 5.0.0 or to what issue 429 asks for.

## 6. What was cut, and why (the biggest, all in design section 15)

- **The 8-row resume table, `--supersede`, `flowback`.** Every step reads first, the open parent holds the commit, and dropping a candidate is four commands you ask for in chat.
- **The "staging must be an ancestor" rule and its empty flow-back pull request.** One merge test says the same thing and needs nothing when no fix was made.
- **Half the refusal reasons.** Each was already caught by something cheaper: GitHub itself, or the version check inside the promotion check.
- **Re-checking evidence inside the record check** (per-comment hashes, recomputing the score). The record is written by this skill under one login and you read it before saying go. A stranger's comment on the public repo is ignored, and one comparison refuses an edited record.
- **The waiver cap of 2.** A waived test counts as zero, so the pass mark already allows two waived blocking tests in the full set and one in the light set.
- **14 of the 30 tests**: the full suite and lint rows (CI runs them), several merged into B1 and S1, and some with no defect history deferred.
- **A fourth script for install runs**, a third verdict word, five record fields that can be derived from the parent issue or the commit.

## 7. The 12 questions: the answer I assumed, and what flipping does

1. **Version bump and changelog:** on development before promotion. After the tests instead: the tested tree is not the shipped tree.
2. **Staging approvals (you answered 10 Dec):** the same as development's: one approving review, code-owner review, admin bypass by pull request. Every promotion and fix pull request waits for a reviewer or your bypass. Dropping the rule: the skill could merge its own pull requests, with nobody reviewing.
3. **Merge pause:** none. A notice is one line in the pull request.
4. **Fourth install script:** not yet. Yes: a 12th file and a 4th script.
5. **Closing issue 429:** after the negative cases and one rehearsal. At merge: the gate has never run.
6. **Pass mark 90, waivers, failed advisory tests:** 90; two waived blocking tests fit in the full set (36 of 40 is exactly 90.0) and one in the light set (29 of 31); a failed advisory test never blocks, a missing one does; a red CI is never waivable. **The light set is stricter than the recommendation** (90 and a cap of 2). Flip to 85 and three waived blocking tests pass in the full set, two in the light set; 95 or 80 move how many misses are allowed.
7. **Coder pin dispatch:** the skill prints the commands, a person runs them. Skill runs them: it needs a Coder token.
8. **Review of a flow-back pull request (and any pull request into staging):** your bypass by hand, because no second person exists; a reviewer may merge instead if one happens to exist. Flipping it, to require a named second person: a one-agent run waits until that person reviews.
9. **Coder tests before the template exists:** stand-in, no waiver. Block: nothing ships until the Coder item lands.
10. **Tier signals (the 50 commits):** keep. Changing them changes how often the full set runs.
11. **Human tests an agent could claim:** accept the limit. A project field would block it but changes the claim rules.
12. **Rehearsal first:** yes. No: the first real promotion is the rehearsal.

## 8. What it registers (design section 12)

The command and skill, one routing row in `HOW-WE-WORK.md` copied to the plugin copy, `"release-testing"` in `_POST_REFRESH_ADDITIONS`, the never-as-worker lists, tests copied from closeout's, the changelog and user-guide entries, then `make sync-dev` and `make verify-sync`.

## 9. How the scoring compares with the other skills (design section 18)

I read how `/sc:adversarial`, `/sc:reflect`, `/sc:troubleshoot`, `/sc:spec-panel-stoprule`, `/sc:cli-eval` and the review-grading rule of the output style score and grade things. The scoring mostly agrees with them, and it did not copy them blindly. Like the others, a serious failure is decided first and cannot be hidden by a good average: the never-waivable tests are checked before the score is read, a missing result never counts as a pass, and a script computes the verdict so nobody types it. Unlike them, it keeps weights and a pass mark of 90, because issue 429 asks for a scorecard with a minimum score; only `/sc:adversarial` uses weights, and for ranking, so the 90 is my judgment and nothing there confirms it. No other skill caps waivers; here the 90 does it. One thing changed: a waiver with no reason written is now ignored, as in the troubleshoot skill's hardening rule. There is no "skill-eval" score or grade anywhere in the repo, so nothing could be compared with it.

## 10. What I could not check

`gh issue create --parent` end to end; whether a worker can run a test; that `/sc:pr-submit` accepts staging as its base and never merges by itself; git 2.38 or newer on every machine; that the staging ruleset lets the script create and delete a `promote-*` branch; that `gh api user` works with the agents' token and that an edited comment's `updated_at` differs from its `created_at`; the numbers 90, 50 and 3 (judgment, there are three release tags of data); every Coder-repo fact. The full list is design section 17.
