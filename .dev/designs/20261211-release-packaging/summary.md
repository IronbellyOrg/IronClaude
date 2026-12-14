# Summary for Clay: how the four release phases are packaged (design of 11 Dec 2026)

Full design: `.dev/designs/20261211-release-packaging/design.md` (same folder). Draft body of the new issue: `issue-body.md`. Nothing here was filed, committed or posted to GitHub.

## 1. What this is

A release has four phases: prep (choose the version, bump it, cut the changelog, write the release notes, regenerate the retire data, open the prep pull request), test (`/sc:release-testing`, issue 1267), release (`/sc:release`, issue 1269) and post-release (`/sc:post-release`, issue 1270). A pull request (PR) is a proposed change on GitHub. The "retire data" is the generated list that lets the installer remove files an older release shipped and this one does not.

The brainstorm decided the packaging, and this design keeps it: the three later phases stay three separate commands, with no pipeline command that runs them all and no nesting of release-testing inside another skill. Your order of 11 Dec changes one thing: prep is a skill, not page text plus a script. So the design adds `/sc:release-prep [X.Y.Z] [--pr <n>]`, a thin command (at most 70 lines) with a one-file skill `sc-release-prep-protocol` (at most 80 lines), built around one read-only script, `scripts/release_prep.py`. "Read-only" means the script only looks at git and GitHub; the model makes the edits.

## 2. Why separate commands and no pipeline (the brainstorm's reasons, still true)

- You act at every boundary: merge the prep PR, say when to promote, give go or no-go, give the typed go, merge the release and merge-back PRs by hand. A pipeline would not remove one of those acts. Typing the next command saves about one line.
- A pipeline would need to read four different kinds of state and be edited whenever any of them changes.
- Release-testing runs 7 to 15 hours with helper agents. Nesting it would put the longest run and the permanent tag step in one session.
- One skill with modes breaks the size limits (127 lines for a skill file, about 100 for a command) and puts the permanent tag one word away from a test run.

## 3. Its own command, or a mode of `/sc:release`? Its own command

You named both. I judged them again, for a mode that only edits files and opens a normal PR.
- **Pinned rules of the release design:** `release.sh` "never writes a file in the checkout"; its skill folder is capped at 3 files and 127 lines; its skill and command may name no write verb. A prep mode edits five files and runs `git add` and `git commit`: it breaks all three.
- **Size:** `/sc:release` is planned at 115 lines (limit 127). Prep adds about 60, so it would need extra reference files.
- **When it can be built:** `/sc:release` waits for the identity file, release-testing's record script and `--frozen-head` (issue 1276). Prep needs only the identity file, which already exists, and an ordinary PR. The next release's prep could be the first real use of the chain.
- **Safety:** only `/sc:release` merges and tags. A file-editing flag next to it is one word from the permanent act.
- **The one point for a mode:** `/sc:release 6.2.0 --prep` reads naturally. That is a naming gain, not a safety or size gain.

## 4. The whole release, step by step (example: 6.2.0)

OWNER means only you can do it. Every stop resumes by typing the same command again. Nothing is kept in chat or in a state file.

1. OWNER (or a coordinator at your word) makes a prep worktree with an agent in it, cut from the development tip: `orca worktree create --name issue-<N>-relprep --base-branch origin/<development> --agent claude --prompt "<task>"` (N is the number of the issue for this release's prep, not the one-time issue that builds the command).
2. OWNER, in that session: `/sc:release-prep`. It only reads. It prints the facts (current version, newest tag, how many `Breaking` and `New` headings the changelog has) and three candidate versions, picks none, and the model names one with its reason. It ends `next: /sc:release-prep 6.2.0`. Skip this when you already know the version.
3. OWNER: `/sc:release-prep 6.2.0`. Typing the version is your confirmation. The skill reads the state, runs the prep items of the release page in order (two version lines, the changelog heading, the notes file, the retire-data lines), runs the early check, stages and commits the five files, and opens the prep PR with `/sc:pr-submit --monitor 3`. It stops: "merge this PR".
4. OWNER merges the prep PR by hand in GitHub. Prep stops here.
5. OWNER: `/sc:release-prep 6.2.0` again. It finds the merged PR, runs the eight checks on the merge commit and prints `next: /sc:release-testing --commit <sha>`.
6. OWNER: `/sc:release-testing --commit <sha>`. The agent promotes the commit to staging through a PR and asks one question (who is each test issue assigned to). It stops and waits for the promotion PR to be merged.
7. OWNER merges the promotion PR, then types `/sc:release-testing --commit <sha>` again. The agent files up to 49 test issues, runs them, fixes what fails (each fix PR also waits for you) and builds the record.
8. OWNER gives go or no-go in chat. The agent posts the record and prints `next: /sc:release 6.2.0`.
9. OWNER: `/sc:release 6.2.0`. It opens the release PR (staging into release) and stops.
10. OWNER merges the release PR by hand, then types `/sc:release 6.2.0`. It shows the go prompt.
11. OWNER types `go release 6.2.0 at <sha8>`. The agent tags, pushes, creates the GitHub release and opens the merge-back PR. It stops.
12. OWNER merges the merge-back PR by hand, then types `/sc:release 6.2.0`. It posts the evidence, closes the test issues and prints `next: /sc:post-release v6.2.0`.
13. OWNER or an agent, in a worktree cut from development: `/sc:post-release v6.2.0`. It writes the report and opens a docs PR.
14. OWNER merges the post-release docs PR by hand.

You type 8 slash lines (9 with the proposal run) and do 8 other acts. The brainstorm counted 6 slash lines because prep had no command.

## 5. What the prep skill does

Five short waves. (0) Intake: the script exists in this checkout, `origin` is GitHub, `gh` is signed in. (1) State: the script reads the PR first, then the working tree, then the tags, and prints one word: `REFUSED`, `PROPOSED`, `PREP_IN_PROGRESS`, `PREP_PR_OPEN` or `PREP_PR_MERGED`. (2) Edit: the model runs the release page's prep items in order, then `check`, repairs at most twice, then stages and commits. (3) PR: the prep PR through pr-submit (not frozen, because review fixes are wanted there). (4) After the merge: `check` on the merge commit, then the `next:` line.

The script's `check` has eight named legs: version format and above the newest tag; the version files and newest changelog section agree; `[Unreleased]` is empty; exactly one non-empty section for the new version; no changelog entry was lost in the cut; the tag is absent (a tag list that cannot be read is a stop, not "absent"); the retire list names the newest tag; the notes file has no template text left. It has 14 refusal tokens, each with a test (one of them refuses a run on the development, staging or release branch itself, so the skill never commits there). If `check` fails after the prep PR has merged, nothing can be repaired on that PR: the line tells you to fix on a fresh branch, merge the fix PR, and rerun with `--pr <that number>`. It reads the branch roles from `.github/branch-roles.conf` itself (as `scripts/staging_parity.py` does) and types no branch name.

Two guards worth knowing. The prep stop line is named by a sentence ("Prep stops here: merge the PR, then run the next: line"), never "Steps 1 and 2" alone, because today's Step 2 also holds the release-PR steps. And the merge sha is always passed as `--commit <sha>`: the development tip may hold newer changelog entries by then and release-testing would refuse it.

## 6. What it needs first

The identity file exists on the development branch (read 11 Dec). Nothing else blocks the prep skill. Landing order: the prep pull request (the "PR D" of the design) before the release design's page pull request ("PR A"), because the page will name `/sc:release-prep` and PR A waits for issue 1276. Release-testing's and the release skill's PRs edit the same shared files (never-as-worker list, routing rows, changelog, `commands.md`); the last to land keeps all the additions.

## 7. What changes in the closed designs and issues (listed, not made)

- **Release-testing design:** the `version_not_ready` refusal text names `/sc:release-prep V` and `--commit <sha>`; the result block gains a `next:` key; HANDOFF item 5 names the command; its registration list gains a note about shared files.
- **Release design:** cut 13 and the "does not prepare the release" sentence name `/sc:release-prep`; the `PREP` check gains a leg for left-over template text in the notes file (so a skipped early check still stops before the merge and the tag); the page's prep step gains "Prep stops here" and the command name; the page gains the stage and commit lines and two by-hand script lines; a new "PR D" (the prep pull request: command, skill, script, tests, registration) that lands before "PR A" (the release design's own pull request for the page); its registration lists prep as a fourth editor; Q8 says the command prints the sha.
- **Post-release design:** its conflict table gains prep as an editor of the shared files; no behaviour change.
- **Identity-file design:** none.
- **Issues:** 1267 gets two acceptance lines and a corrected Out of Scope bullet; 1269 gets one acceptance line and a corrected Out of Scope bullet; 1270 none; one new feature issue (`issue-body.md`, not filed).

## 8. What it costs

16 files: 6 new (command, skill, script, three test files) and 10 edited (nine of them also edited by the release-testing and release PRs). The brainstorm's form touched about 6. The flip costs 10 more files and about 150 lines of prose. What it buys: prep is a named command with a fixed order, and the early check runs because the skill runs it.

## 9. What it leaves out (each can be brought back)

A mode of `/sc:release`; a pipeline or router command; nesting of release-testing; a `refs/` folder or templates in the skill; a copy of the page's typed lines inside the skill; `--merged`; a script that writes the files; a `state` subcommand; a scan for files that restate the version; a heading rule that picks the version (6.1.0 had a Breaking heading and shipped as a minor release); `--unattended`; a frozen head for the prep PR; a plugin copy.

## 10. Assumed answers (recommendation first, then what flipping does)

You may flip any. I asked nobody.

1. **Own command, not a mode of `/sc:release`.** Flip to a mode: the release skill grows past its size limit, loses its 3-file and no-write-verb rules, issue 1269 takes on prep and its blockers, and prep cannot be used before the record script and `--frozen-head` exist. A mode still needs the script and its tests, so it saves only 4 new files and 5 of the 10 edits.
2. **The script lives in `scripts/` (your order).** Flip to the skill folder: the installed path and project path must both be named in the skill, and it is installed into every project.
3. **The release page owns the prep steps it already has; the skill owns the gates and two lines the page lacks (stage the five files, commit).** An independent reviewer found the page has no stage or commit line today, so the design adds them to the page as a by-hand copy with one test that the two copies agree. Flip to a reference file inside the skill that holds every line: the skill is self-contained, but the page then needs its own full copy and a test that both agree.
4. **The script reads the roles itself.** Flip to the skill reading them: tests need no config fixture, but the one-line read lives in two places.
5. **`/sc:release-prep` with no version is a read-only proposal.** Flip to requiring a version: you pick the version unaided.
6. **The prep merge sha is always passed as `--commit <sha>`.** Flip to only after a refusal: saves one read, but testing may start on a newer tip and fail.
7. **A skipped early check is caught by the release design's `PREP` check (new notes leg).** Flip to moving the retire-list leg into release-testing's check: one more closed design changes.
8. **One new feature issue for this work.** Flip to none: the work has no issue number and no branch name under the repo rule.
9. **The row goes in the "Other commands" table.** Flip to a routing-table row: stricter checks, no `_OTHER_COMMANDS` edit.
10. **`--pr <n>` exists.** Flip to title only: a prep PR opened by hand needs its title fixed.
11. **At most 2 repairs after a failed check, then stop.** Flip to no cap (a loop) or 1.
12. **The "no entry lost" leg stays.** Flip to dropping it: about 10 fewer script lines, but a dropped entry is caught only by a reader.
13. **The prep PR is not frozen.** Flip to frozen: no review fix can be pushed to it.
14. **Landing order: prep PR before the page PR.** The prep skill needs from the page only the steps that exist today, and owns its own stop; the page PR names the new command and waits for `--frozen-head` (issue 1276). Flip to page first: the page names a command that does not exist yet, and waits for 1276.
15. **Never-as-worker.** Flip to worker-eligible: needs an unattended mode and a worker contract for a command that commits and opens a PR.

## 11. Not checked, and the main risk

Nothing is built: the script size (130 to 160 lines), its GitHub reads and the 14 tokens are design claims. The identity-file design file is not on disk (its rule is read through two other designs). Not verified: whether pr-submit accepts the branch of an Orca-made worktree, whether Orca can name a prep worktree before the issue number exists, whether the release-testing result template already has a `next:` key, and whether any open issue already covers prep (only 1267 to 1270 and 1276 were read). Timing figures are quoted from the closed designs. The main risk: the three PRs (release-testing, release, prep) all edit the never-as-worker sentence and the routing rows, so whichever lands last must merge carefully.
