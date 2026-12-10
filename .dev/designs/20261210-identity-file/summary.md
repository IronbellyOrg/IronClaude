# Summary: the branch identity file (piece 1 of the release work)

For Clay. Written 2026-12-10. The full design, with line numbers and checks, is `.dev/designs/20261210-identity-file/design.md` in the same worktree (the folder of the identity-file brainstorm and this design).

## What it is

Today the names of the three long-lived branches are typed into about 90 files, and a rename means hunting them all down. The design puts the names in one small file per repo, `.github/branch-roles.conf`, with three lines: the development branch (today `integration`), the staging branch (new, `staging`) and the release branch (today `master`). A role is a place, not a branch. The remote name `origin` is typed, not read. Everything else says "the development branch", "the staging branch", "the release branch", and where a real name is needed it reads that file with one command:

`git config -f .github/branch-roles.conf --get roles.<role>`

It is not a skill and not a command. It is one data file, one 12-line Python reader, one copy of a GitHub ruleset for `staging`, one read-only checking script for the staging set-up, four small tests, and edits to files that already exist.

Every pull request of this work, including the throwaway proof one, is opened with `/sc:pr-submit --monitor 3`. Nothing is merged by the agent.

## What gets built, step by step

1. **Slice 1a (the file).** Add the conf file, the Python reader and the first test. Nothing behaves differently yet. Once it is merged, the other pieces (release-testing, release) can point at it. They can start now using the one text block in section 4 of the design.
2. **Slice 1b (what GitHub reads).** Add the ruleset file for `staging` (a copy of the other two), add `staging` to the branch lists of the three automated test workflows, and make the two scripts that hard-code names (the ruleset applier and the pull-request classifier) read the file. Add a test that fails when the ruleset files or workflow lists do not match the file.
3. **Slice 1c (the safety checks).** Add `staging` to the five places that refuse risky pushes: the two push-guard scripts, the git-protocol rules script, the worker self-test and the safety page. These do not read the file, on purpose: the agent they restrain could edit it. Instead each is marked `identity-floor` and the same test fails when a role is missing from one. Both hooks get a new version number, and the installed copies must be refreshed.
4. **Slice 2 (stop typing names).** Replace typed names in the installed text (five skill and command files, `CLAUDE.md`, the pr-submit default-base row) and make the reflect command's default read the file. Add a test that fails when a new skill, command or script types a branch name again.
5. **Slice 3 (docs).** Optional, no issue. Whoever next edits a doc converts its names.
6. **Slice 4 (set up `staging` completely).** The last slice, one issue and one pull request (the checking script, its test and a how-to section), followed by run steps. See the next section.

Slice 1 is one issue with three pull requests. Slice 2 is a second issue. Slice 4 is a third. The slices after 1a do not wait for each other, except that `staging` must not exist until 1b, 1c and slice 4's pull request are in and `superclaude install` has run.

## What `staging` gets, who does it, and how we know it is complete

**What it gets.** Everything the development branch (today `integration`) and the release branch (today `master`) have. I read the live GitHub settings and the repo today (read-only) and listed 21 items in section 13 of the design. In plain terms:
- **Branch rules:** a copy of the rules the other two have (no deleting, no force pushes, a pull request with one approving review from the code owner). Neither of the other two has required checks today, so `staging` gets none either.
- **Tests (CI):** the three test workflows already run for pull requests into the other two. Slice 1b adds `staging` to their lists, and the new branch comes with the workflow files because it is cut from the development tip.
- **Code owners, labels, merge settings, the project board, the issue watcher, the Coder monitor, apps and the two review bots (Augment and Codex):** these are repository-wide or follow the files, so `staging` inherits them. Nothing needs copying. The bots are the one thing I cannot prove by reading, so the proof pull request shows them.
- **Safety checks on pushes:** slice 1c.

**Who does what.** The agent does every read, the checking script and the proof pull request. The agent's token (account `clayphi`, role `maintain`) is not an admin, and a launched agent session cannot make `gh api` writes (it can still open and close a pull request). So these need Clay, with exact commands in the design: creating the `staging` branch from the development tip, applying its ruleset (needs admin), and running the checking script with Clay's admin account and admin scopes (it reads things only an admin can see: ruleset bypass lists, Actions settings, webhooks, deploy keys, installed apps), then taking those scopes off again.

**How we know it is complete.** Two things, and the work is not finished until both hold:
1. The checking script (`scripts/staging_parity.py`, read-only) compares the development branch, the release branch and `staging` on 21 checks that cover the 21 listed things (two local ones, Orca and pre-commit, are checked by one command each, which must also give the stated result) and prints PASS or FAIL for each. It never prints PASS for something it could not read: that prints NEEDS-ADMIN and counts as not passed. The last line must read `PARITY_OK items=21`.
2. A throwaway pull request into `staging`, opened with `/sc:pr-submit --monitor 3`, must show the tests running (the same checks as a pull request into the development branch), the two path-filtered workflows running, and both review bots reviewing. It is then closed without merging and its branch deleted.

**Order inside the build.** After 1a, 1b, 1c and slice 4's pull request are merged and `superclaude install` has run: create `staging` from the development tip, apply the ruleset, enable anything else the list names (today nothing else), run the checking script, run the proof pull request, run the script again with the proof's number, clean up.

## What it needs

- Clay, with admin rights, for the run steps of slice 4: create `staging`, apply its ruleset, sign the command line in as his admin account (not `clayphi`) with the extra scopes (`gh auth refresh -h github.com -s admin:org -s admin:repo_hook`), run the checking script, and remove the scopes afterwards. The exact commands are in section 13 of the design. If a review bot stays silent on the proof pull request, Clay also changes that bot's repository setting in its own dashboard.
- `superclaude install` run on each machine that runs agents, so the new push guards are live there.
- Your answers to the assumed questions below, if you want any flipped.
- A separate small pull request in the Coder repo for its 2-line file, if you want the release skills to work there. This work does not touch Coder.

## What was cut, and why

Each part had to name a failure that nothing cheaper prevents. These did not:

- **The list of 35 files with per-file counts that the "name typed again" test was going to compare against.** Replaced by a plain list of 6 allowed files inside the test. The counts only caught a second typed name in a file already known to be allowed, and the safety files are guarded by the other test.
- **A separate test that the hooks stay closed when the file is missing.** The hooks never read the file, and their existing tests already run in folders without it. Adding `staging` to those tests covers it.
- **Scanning the docs for typed names, and converting the docs, as scheduled work.** It prevents stale prose only. Nothing breaks.
- **The slice for the other 32 test files.** A rename makes the real-name ones fail on their own.
- **A generated reference page, a generator for rulesets or workflows, an install-time fill, hooks that read the file, a loader library, an environment variable, a file per role.** Each adds a second copy of the names or a second parser. The conf file itself is the reference page.

## Two corrections to the earlier brainstorm

1. **The guard hook also needs a new version number.** The brainstorm bumped only the pre-push hook. The guard hook has its own version line that the claim step checks, so without a bump a machine with the old guard would still pass the check and not protect `staging`.
2. **The pr-submit default base does not change in this repo.** The brainstorm said it did, because the local `origin/HEAD` points to `master`. That local pointer is stale: GitHub's default branch is `integration` (checked today with `gh repo view`). So the "default base" problem is smaller than stated; only the reflect command's default needs fixing.

## Assumed answers (you can flip any of them)

I did not ask you anything. Each open question took the recommendation.

1. **Is the staging ruleset a copy of the other two, and is promotion into staging a pull request?** Assumed yes.
   - Yes: the ruleset is a straight copy and the tests stay simple.
   - Promotion by direct push: the copied rules block it, so staging needs its own ruleset and the tests grow by one case.
   - Promotion by admin bypass: the copy works, but every promotion depends on one person's bypass.
2. **Does pr-submit's default base become "the development branch from the file, else the repo default"?** Assumed yes.
   - Yes: one sentence changes in the pr-submit command; no behaviour change here today.
   - No: pr-submit keeps using the GitHub default and does not read the file.
3. **Does Coder get a 2-line file (`development = main`, `release = main`; no staging, no remote) in a separate pull request there?** Assumed yes.
   - Yes: the release skills work in Coder.
   - No: they stop there with "add this key"; pr-submit still works.
4. **Is the path `.github/branch-roles.conf`, with the file itself as the reference page (no generated page)?** Assumed yes.
   - Yes: no second copy of the names to keep in step.
   - Repo root instead: easier to find, but a new root file in every repo.
   - Generated page: needs a generator and a test, to save one `cat` of an 8-line file.
5. **Bump the hook versions and re-install before `staging` exists?** Assumed yes.
   - Yes: machines in use get the new guards, and a stale guard is refused at claim.
   - No: a push to `staging` stays unrefused on any machine not re-installed.
6. **Keep a `remote` key?** Dropped on your answer of 10 Dec: the file has three keys and `origin` is typed, not read. Nothing to flip.
7. **Add `staging` to all three workflow lists?** Assumed yes.
   - Yes: fix pull requests into staging pass the same gates as the development branch, at some extra test minutes.
   - Only the main test workflow: cheaper, but two gates are skipped on exactly the fixes for release problems.
8. **Are the three history-looking docs exempt by path?** Assumed exempt. It no longer matters: the new test does not scan docs.
   - Exempt or kept with a reason: same result today.
9. **Does `staging` get required status checks?** Assumed no. Neither the development nor the release branch has one (read live today), so `staging` matches them.
   - No: `staging` is the same as the other two. The proof shows the tests run; they are not required.
   - Yes, on `staging` only: stricter than the release branch it feeds. Yes on all three: a separate decision with three ruleset edits.
10. **Is the checking of `staging` a script, kept in the repo and not in CI?** Assumed yes.
   - Yes: one read-only script, run at set-up and again after a rename.
   - A written command list instead: nothing to review as code, but about 20 items by hand and one is easy to skip.
   - In CI: needs an admin token stored as a secret.
11. **Does Clay create `staging` and apply its ruleset, with the agent doing the reads, the script and the proof?** Assumed yes, because the agent's token is not an admin and a launched session cannot make `gh api` writes.
   - Yes: Clay runs the 3 or 4 printed commands.
   - The agent does them: Clay must give it an admin token in a session that is not launched under the guard.

## What I did not check

Read live today (read-only): the rulesets, branch protection, repository settings, workflows, CODEOWNERS, check runs and bots on a recent pull request, the project board and the Coder monitor. Not readable with the agent's token, so left for the admin run of the script: ruleset bypass lists, Actions settings, webhooks, deploy keys, installed apps and org settings. Not checkable by reading: whether the Augment and Codex apps review a pull request into `staging` (the proof shows it), how GitHub filters CI runs, and whether it retargets open pull requests when a branch is renamed (from memory). The design lists every unchecked item in section 12. A fresh agent that did not write the 10 Dec changes reviewed them; the result is in the commit message.
