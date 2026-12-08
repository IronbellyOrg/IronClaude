# Issue 773: live trial of `--prepare` (2026-12-08)

Test issue: https://github.com/IronbellyOrg/IronClaude/issues/1235, title "[TEST do not claim] issue 773 live trial of /sc:issue --prepare". Created and closed (not planned) by this trial. Raw files are in `.dev/issues/773/trial/`.

## How it was run

The issue was created with `gh issue create`, then the helper that `/sc:issue --create --prepare` calls was run directly, with the arguments create mode passes: `issue_prepare.py --repo IronbellyOrg/IronClaude --issue 1235 --status research --level worktree --membership-reads 3`. The full `/sc:issue --create` protocol (drafting workers, duplicate search) was not run, because it adds nothing to what is unverified: the GitHub writes. Run 2 was the same command with `--membership-reads 1`.

## Result

| Check | Result |
|---|---|
| Run 1 | `prepared:` assignee @ironbelly, label issue-watch:trigger, Status Research, Pipeline Worktree; `prepare: complete`, exit 0 (`trial/run1.stdout`) |
| Run 2 (repeat) | four `already:` lines, no write, `prepare: complete` (`trial/run2.stdout`) |
| Independent read-back (gh, not the helper) | assignee ironbelly; label issue-watch:trigger; Project item with Status Research and Pipeline Worktree (`trial/readback-issue.json`, `trial/readback-graphql.json`) |
| `Approved` | not set: the issue's field values list was empty (`issueFieldValues.nodes = []`) |
| Issue reached the Project by itself | Yes, within the helper's 3 reads (3-second waits, at most about 9 seconds). The helper did not add it; it only reports a missing item. So the Project auto-add exists and "report only" is enough |
| Denied writes | none; no `not set` line, no `fix:` line |
| Watcher | one watcher cycle ran after the setup (16:37:08Z, 13 issues discovered). It created no `dispatch.json` entry and no audit row for 1235, and nothing in `dispatch.json` names 1235. The file's checksum changed only because the cycle updated its own bookkeeping times. The `Approved` field was unset, and the watcher's own ship gate is closed |

## Login and roles (open question 3)

Login: `ironbelly`, token scopes gist, project, read:org, repo, workflow. Repository permissions: admin true, maintain, push, triage, pull.

**Open question 3 is NOT answered by this trial.** The login that ran it has admin rights, so it cannot show whether a login with less than admin rights can make the four writes. What the trial does show: the four writes work end to end on live GitHub with this token, read-back agrees, and a repeat makes no write. A trial under a non-admin login needs a second account and is left to the owner.

## Not covered

Create mode's own wiring around the helper, a denied-write path (nothing was denied), and the `Approved`-set refusal on a live approved issue (covered by fake-reply tests only).
