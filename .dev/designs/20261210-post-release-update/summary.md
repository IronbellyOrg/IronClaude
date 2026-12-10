# Post-release update: the plan in plain English

For the owner. Written 10 Dec 2026 and re-checked the same day against the closed designs of pieces 1 to 3 (identity file, release-testing, release). The full design is `design.md` in this folder (section numbers below point into it). Nothing has been built or posted.

In this note "the development branch" is where all work lands (today `integration`), "the staging branch" holds one release candidate while it is tested, and "the release branch" is the one that gets tagged (today `master`). A "manifest" is the JSON record each post-release run leaves in `docs/testing/<version>/`; the next run reads it to do only the changes since then. "Workstreams D and E" are the two kinds of hand-test guide the skill writes today (one for users, one for operators).

## 1. What it is

Not a new skill. `/sc:post-release` already exists, and this plan makes the smallest set of edits that keeps it correct now that there are three long-lived branches, a `release-testing` skill (before the tag) and a `release` skill (which tags). It adds no command, flag, script, agent or file. It is one pull request of 16 files: 14 edited and 2 deleted, mostly deletion. `SKILL.md` goes from 354 to about 350 lines.

## 2. What changes for someone running `/sc:post-release`, step by step

1. **You run it after `release` reports done.** The release skill has tagged `vX.Y.Z` and the merge-back into the development branch has landed. You cut a docs branch from the development branch and run `/sc:post-release v6.2.0` (with the `v`). The tag is the only thing it takes; the merge commit is the tag's own commit and the version is the tag name.
2. **It looks for that tag by exact name, in two places, without writing anything.** First your local tags, then origin (`git ls-remote`, read only). A partial name never matches, so `v1.4.1` can no longer be matched to `v1.4.10`.
3. **If there is no such tag it stops, with one sentence:** "No tag `<version>` found locally or on origin (tags are matched by exact name, with the leading `v`). The release step creates the tag and merges it back; run this after it." Two other stops have their own sentence: the tag exists only on your machine, and origin cannot be reached. The old "confirm a pre-tag run" route is gone. That route is what PR 1258 used on an untagged commit, and it had no rule for what to anchor to.
4. **It fetches, checks the tag is now local, and checks the tag is inside the default branch.** The default branch is the development branch, so this check now means "the merge-back landed". If it did not, you get a warning and the run goes on, anchored to the tag, because the docs are read from the tag and not from the branch.
5. **It chooses the starting point of the diff.** It reads the earlier manifests that name a tag, and takes the highest tag below this one. With today's history, the run for v6.2.0 starts from v6.0.0, so nothing from the never-post-released v6.1.0 is skipped. If no earlier manifest names a tag, it does a from-scratch pass.
6. **It does the rest as before:** user docs (A), technical docs (B), and the install run on the real tag (C). The report and manifest still go to `docs/testing/<version>/`. **It no longer writes hand-test guides.** `release-testing` owns what must pass before the tag, and its one human test replaces the guides.

## 3. What is deleted and what stays

- Deleted: workstreams D and E everywhere (skill text, playbook sections, two templates, manifest and report fields, command and routing-guide wording, the user-guide page).
- Stays, byte for byte: the long paragraph that resolves the default branch and checks the tag lineage, and the "never stage generated folders" line. Two tests read their exact text, and the branch model does not need them to change.
- Stays: workstream C, the install run on the tag.
- Stays untouched: the old guide folders under `docs/testing/v5.0.0/` and `v6.0.0/`. Release-testing's step files now point into them, so they must be kept.

## 4. What I cut, and why

The design's section 9 lists every cut with the reason and when to bring it back. The main ones:

- Reading the release-testing record from post-release, and shrinking the install run to one scenario. The skill is installed in other repos, the record script is not built yet, and only a run on the pushed tag proves the tag URL.
- A formal mode for untagged commits (a named commit and a label). The release skill tags every promotion, and the old route had no anchor.
- Stopping, or asking, when the merge-back has not landed. The docs are read from the tag, so a warning is enough.
- A version bump of the manifest format, a "retired" note for D and E, a rule that keeps SKILL line numbers stable, a check on the shape of the tag name, and several smaller items.
- A fifth test: the exact-tag test and the no-untagged-route test are one test. Four tests in all, plus one edit to the install-file list test.

## 5. The answers I assumed (you may flip any)

Your answers of 10 Dec are folded in: every promotion is tagged (answer 1); no second approver, you merge the release and merge-back pull requests by hand with your bypass (changes the reason for answer 2); the staging branch has the same rules and merge settings as the other two (changes nothing in this plan, because post-release opens no pull request into staging and merges nothing).

1. **Is every promotion into the release branch tagged from now on?** Yes, confirmed by you. Yes: post-release stops when there is no tag. No: the old route comes back (three small edits) and needs a rule for what commit to anchor to.
2. **If the merge-back has not landed, warn or stop?** Assumed warn. The merge-back is your hand merge, so it normally lands before post-release runs; the warning only covers someone who runs post-release early. Warn: the run continues and says to merge it back. Stop: the run ends until you have merged it, then you rerun it (one rerun, but three edits to lines that tests read by text).
3. **Delete D and E for every repo that installs the skill?** Assumed yes. Yes: a repo without `release-testing` loses guide writing (git history keeps the templates). No: a new flag keeps them for such repos, and a run can then write a second test set.
4. **Keep the install run (C) unchanged although `release-testing` installs the same tree?** Assumed yes. Yes: one more install run on the tag, only when the install surface changed. No: shrink it to one scenario, and the tag itself is no longer proven by a fresh run.
5. **Land this pull request after the other two pieces?** Assumed yes. Yes: no conflicts in the shared routing guide and changelog. No: whichever lands second re-copies the plugin file and rebases.

## 6. Where this design disagrees with the other pieces, and who edits which file (details in sections 7 and 7.1)

- **Release (piece 3):** its release script now has 5 commands, and its last step prints `next: /sc:post-release vX.Y.Z`, so the handoff is complete: the tag is annotated, pushed and proved, and its three asks (match the tag exactly, fix "the release gate tags the version", run after the merge-back) are done by this plan. Its command takes `6.2.0` without the `v`; this plan's stop message still tells a person who types the version by hand to include the `v`. One thing is open: its documentation page, Step 6, still says post-release writes "human-run test guides" and cites "SKILL.md line 74", and its plan for that page does not list Step 6. Both phrases become wrong when this lands, so piece 3 should add Step 6.
- **Release-testing (piece 2):** its list of files that mention D and E has 8 entries and this change touches 16, and its sentence about reading the record from the closed issue is not used here. It now tests every shipped command, so it will write a step entry for `/sc:post-release`; that entry has to match this plan (three workstreams, exact tag), and the safe test call is the command with no version, which stops before anything is written.
- **The boundary with release-testing:** after the tag, post-release still does user docs (A), technical docs (B) and the install run on the tag (C). Release-testing does everything before the tag, including its own grading (Blocking, Medium or Note, PASS or FAIL). This plan has no score or verdict and does not call release-testing's check. None of the 16 files is under release-testing's folder `docs/testing/release/`.
- **Files that more than one plan edits:** the routing guide (and its plugin copy), `docs/user-guide/commands.md` and `CHANGELOG.md`. The edits are in different rows or sections, so nothing conflicts in meaning, but git will show two text conflicts: the changelog (all three go at the top of "Unreleased") and the routing guide (release-testing's new row sits on the line right after the post-release row this plan edits). The last pull request to land resolves both by keeping everything, recopies the routing guide to its plugin copy and keeps all three changelog entries. Section 7.1 has the full table.
- **Identity file (piece 1):** no difference. Post-release reads nothing from it and types no branch name (its own test for typed names finds nothing here). One dependency is worth knowing: the check and the docs pull-request base follow whatever GitHub's default branch is, which is the development branch today.

## 7. What it needs

Nothing built first. Pieces 2 and 3 should land before it so the shared files (routing guide, plugin copy, changelog) are edited once. Because it touches far more than five places in many files, it goes through a written plan (`/sc:workflow` on the design, then `/sc:implement`).

**Every pull request goes through `/sc:pr-submit --monitor 3`, no exceptions (section 4.4).** That covers this update's own pull request and the docs pull request a post-release run offers at its end (the skill only offers it, and you confirm first; in this repo it is opened the same way, because the repo's rules name that command and the skill is generic and types none). Neither needs release-testing's new `--frozen-head` option: that option is for a pull request whose head must stay exactly the tested commit (the promotion, the release pull request and the merge-back). A docs branch is the opposite: a fix that pr-submit pushes to it is wanted. So this plan does not wait for that option. The first real run checks that the suggested next step names pr-submit and not a bare `gh pr create`, which lands on the public upstream.

## 8. What I could not check

Nothing in the real tree was run or edited. A separate reviewer applied the edits to a scratch copy and ran the sweep, the manifest check and the existing pinned tests on it; it found one blocking gap (a leftover "update guide" the sweep could not see) and eight small items, all fixed in the design (section 11). The four new tests do not exist yet, so the final state is predicted from the new wording (which I ran through the test patterns); the fixes made after the review were checked by me only. I did not check every tag form a repo might use against the tag-name check, or which files the CI "Generator-Constraint" check lists. The first real run after a release will show the tag lookup and the merge-back warning; the design lists five things to look at then (section 4.3).
