# Overview: release testing starts the Coder test template build itself

Issue: https://github.com/IronbellyOrg/IronClaude/issues/1432 (the request that `/sc:release-testing` start the build of the Coder test template after it promotes a commit).

## What is wrong today

`/sc:release-testing` puts a commit on the staging branch (this is called promoting). The Coder test template, which the live test sessions use, is built from that commit by a workflow in the Coder repository (IronbellyOrg/Coder, workflow file `coder-staging-template.yml`). That workflow starts only on a GitHub timer. The workflow file asks for a run every 15 minutes, but GitHub has been starting it only every 7 to 15 hours (this is the user's evidence on Coder issue 628, check C15). So the test template can be hours behind the commit under test, and release testing never starts the build or says which version it is.

## What changes

Right after release testing reports that a commit was promoted, it starts that build itself, from the owner's own GitHub login (no token is stored anywhere in IronClaude). It then watches that one run, and tells the owner which template version the build made (a name like `stg-<first 12 characters of the commit>-<run id>-<attempt>`). The timer stays as a backstop; nothing in the Coder repository changes.

The same thing happens once per fix cycle, for the last fix pull request merged into staging before the tests are rerun, because a merge moves the staging commit too.

## Where in release testing

- Wave 1 (promotion), new last step: after the `PROMOTED` line, the session starts the build in the background and does not wait for it. The promoted commit it uses is the `commit=` value of that line (the merge commit on staging), never the `source=` value.
- Wave 2 (running the tests): the session reads the build result before it runs the first live test (the live tests are the ones that use the Coder template). Tests that do not use the template run without waiting for it.
- The fix loop (Wave 3): after the last `promote.sh merge` of a cycle, the same build is started once for that merge commit.

## What you see

One plain line per outcome, for example:

- Built: "The Coder test template version `stg-3f2a9c1e44b0-51234567890-1` was built from commit 3f2a9c1e44b0... (run link). It is inactive: a person with template admin rights makes it the active version and updates the test workspace. This session does neither."
- Already built: the same line, marked as found, with no second build started.
- Not started, failed, timed out or not provable: one line with the reason in plain words (for example "GitHub refused the start", "the build failed", "the build is still running after the wait limit", "another start is still running and it cannot be told whether it is for this commit"). It never shows a guessed version, and it never prints a command for a person to run.

A failed or unprovable Coder build never stops release testing. It is reported, the tests go on, and the live tests use the stand-in session as they did before. Running the command again later finds a build that finished and reports it, instead of starting a second one; after a red or cancelled build it starts a new one, and while an earlier start is still running it reports that and starts nothing.

## Settings

The Coder repository, the workflow file and the branch it runs from are settings with defaults in one place (the skill's parameter table): `IronbellyOrg/Coder`, `coder-staging-template.yml`, `main`. The command takes `--coder-repo <owner/repo>` and `--coder-workflow <file>` to replace the first two. A bad value is refused before anything is started.

## What does not change

`promote.sh` (promotion, approval, merge, check, cleanup) is untouched. The Coder repository, its schedule and its workspaces are untouched. No workspace is updated and no pin pull request is merged by this skill. No live build is run while building or testing this change: every test uses fake GitHub answers.
