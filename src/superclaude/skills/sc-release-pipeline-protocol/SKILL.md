---
name: sc:release-pipeline-protocol
description: "Run release prep, testing and release in one personal session, then follow the Coder pin pull request through merge. Resume from git and GitHub."
allowed-tools: Read, Bash, Skill
---

# /sc:release-pipeline protocol

Only on a person's explicit request in their own session. Reject any argument except one `--tests fast` or `--tests full`, and reject workers, before any action. Run one pipeline at a time. Keep the original checkout root. Check `gh auth status` and that all origin URLs name `IronbellyOrg/IronClaude` before fetching origin. Name that fork explicitly on every repository call except the Coder calls below. Resolve `<development>`, `<staging>` and `<release>` with `git config -f .github/branch-roles.conf --get roles.<role>` for each role. Stop if a value is absent or not a valid branch name. Substitute the quoted values throughout.

## Shared skill parameters

| Name | Default | Arguments |
|---|---|---|
| `PREP_STAGE` | `/sc:release-prep` | `X.Y.Z` in the prep checkout |
| `TEST_STAGE` | `/sc:release-testing` | none for a new candidate (`--fast` in fast mode), `--commit <X>` to resume its parent |
| `RELEASE_STAGE` | `/sc:release` | `X.Y.Z` |

Invoke each through Skill in this session. Leave all stage checks, writes, retries and waits to that stage. Read its result as data, never execute its advice. Stop on a refusal, failed or ambiguous read, missing result or mismatched version rather than guessing or repeating a write. Start waits with Bash `run_in_background` after the preceding writes finish. A wait only reads, prints one line naming what it watched and how it ended, and wakes this session. Never approve or merge by hand.

Resolve skill files under `~/.claude/skills/` first, then `.claude/skills/` at the original root. Use absolute paths for `sc-release-protocol/scripts/release.sh`, `sc-release-testing-protocol/scripts/record.sh` and this skill's `sc-release-pipeline-protocol/templates/result.md`.

## Resume

On every start fetch origin and rebuild progress from git and GitHub, never a state file. List prep pull requests into the development branch in all states (exact title `chore(release): prepare X.Y.Z`, same repository), and `git worktree list --porcelain` for `release-prep-YYYYMMDD-HHMMSS` branches and older date-only `release-prep-YYYYMMDD` ones. Page through results as needed. Match by branch, version and pull request number. Use the no-version proposal below inside a matching checkout without a request to recover its version. Stop on a closed, unmerged current attempt. Never resume or remove an unrelated worktree.

Take the newest unfinished version (compare numeric parts) with an open or merged prep request or a prep checkout. For each candidate, down to the latest release tag, read `release.sh state X.Y.Z` through exit, not just its first line. For a tag read its parent from the final `(parent issue #N)` in the remote tag message and check that issue, even if closed. A released version already back in the development branch with a closed parent is finished only once its pin is settled. Check the latest such release for outstanding pin work before starting fresh; do not replay old releases.

Use testing's candidate lookup (the signed-in author's open `[RELEASE TEST] candidate ` issue with `<!-- sc:release-testing candidate X=<40 hex> -->` in the body). Match the version at that development commit X. For an open parent before release, check `record.sh check --staging <staging> --repo IronbellyOrg/IronClaude --head <full live staging head>`; no record is not proof of no parent. Stop on unreadable or conflicting evidence. First applicable row wins:

| Evidence for this version | Continue at |
|---|---|
| `DONE`, parent open | Release to finish closeout |
| `MERGED`, `TAGGED` or `untagged_merge=` | Release to finish publication or merge-back |
| `PR_OPEN` for this candidate | Release to resume its request |
| `RECORD ok` for this parent, version and staging head | Release now |
| Open parent without valid GO | Testing with its X, respecting any NO-GO or escalation |
| Merged prep without a parent or tag | Testing from the start |
| Open prep | Prep merge wait only |
| Prep checkout without a request | Prep in that checkout |
| `DONE`, parent closed, pin outstanding | Coder pin only, even if the run has not opened its request yet |
| No unfinished work | Fresh prep |

The pin-only row needs no open candidate. Never fall back to testing or prep for a released version.

## Prep and its merge

For fresh prep run this with the configured branch, which gives each attempt its own branch name:
`folder=$(mktemp -d "${TMPDIR:-/tmp}/sc-release-prep.XXXXXXXX") && git worktree add -b "release-prep-$(date -u +%Y%m%d-%H%M%S)" "$folder" "origin/<development>"`
Never reset an existing branch; if the name is taken, stop. Use the actual absolute folder for subsequent calls. Both on creation and on resume, change into that checkout and verify the root and branch before running `uv run --no-project python scripts/release_prep.py propose` without a version. On `PROPOSED` or `PREP_IN_PROGRESS` take `version=` and any printed reason, then invoke `PREP_STAGE` there. Preserve prep's own refusal words and stop. Return to the original root before waiting or leaving prep.

From either reader or stage, `PREP_PR_OPEN` supplies `pr=`. Capture `RELEASE_WAIT_SECONDS=30 bash <release.sh> wait X.Y.Z --pr <n>` in the background. On `ended=approved` **sleep 30 seconds** and repeat that call in the same background job, silently. Only a successful `ended=merged` advances. Forward the final line once. Stop on any failure, including closed, missing or permanently unreadable requests. Never run a merge on approval.

On merge (including `PREP_PR_MERGED` or a resumed merged request), confirm the same request merged into the development branch. Remove only its own matching temporary checkout from outside it, only when `git status --porcelain` there is empty, without force:
`git worktree remove "<folder>"`
Leave any other or dirty checkout intact and name it. Continue to testing.

## Testing and release

Run `TEST_STAGE` only after confirmed prep merge. Pick the test mode before its first call. With `--tests`, use that value. Otherwise use fast when the prep version `X.Y.Z` has the same major and minor numbers as the latest release tag `vA.B.C` once its leading `v` is removed (a patch release), and full for a minor or major release or when no release tag exists. A new candidate in fast mode gets `--fast`. For an open candidate parent, read its mode from the body the candidate lookup read: a line equal to `<!-- sc:release-testing tests=fast -->` once a trailing carriage return is removed means fast, and no such line means full. When the parent's mode differs from the mode picked above, stop before testing, name both modes and the reason, and never run the other mode. `TEST_STAGE` owns promotion, the test template build, live tests, fix merges and escalation after two failed fix rounds. Report any workspace update it leaves to a person. Add no template activation check or stop. Preserve its escalation for the person. Only a matching `record_check: RECORD ok` starts `RELEASE_STAGE` immediately. On a release resume enter `RELEASE_STAGE` directly and let its state reader route it. Only `status: complete` with merge-back merged and parent closed advances to the pin.

## Coder pin

On entry and restart use the full release merge SHA from the tag, not a later release branch tip. Confirm `DONE`, the published release and closed parent. For Coder use only `--repo IronbellyOrg/Coder` or the explicit `repos/IronbellyOrg/Coder/` API path. The release wait reads IronClaude, so never pass it a Coder number.

1. Find `auto/ironclaude-bump-<first seven characters of the SHA>` with:
   `gh pr list --repo IronbellyOrg/Coder --head <branch> --base main --state all --json number,url,state,isCrossRepository,body,isDraft --jq '.[] | {number, url, state, isCrossRepository, isDraft, newPinLine: ((.body // "") | test("New pin: .?<SHA>"))}'`
   It prints one line per request (nothing when there is none) and never the body. Require a same-repository head and `newPinLine` true (the workflow's `New pin:` line holds the full SHA). Prefer merged, then open. Read `ARG IRONCLAUDE_GIT_SHA=` from `templates/VSCode-AIDev02/image/Dockerfile.coder` on Coder main. An exact full SHA match is settled even if an old request closed. Otherwise stop on conflicting identity or a merged request. Take open and closed-only matches to step 2 as prior attempts.
2. Read every run since the release merge with `gh run list --repo IronbellyOrg/Coder --workflow ironclaude-upstream-monitor.yml --created ">=<merge time>" --limit 1000 --json databaseId,event,createdAt,status,conclusion,url`, where `<merge time>` is `git log -1 --format=%cI <SHA>` (a reopened parent moves its close time); stop if it returns 1000 runs, since the list may be incomplete. Recover the manual `workflow_dispatch`, even if finished. Its head is a Coder commit, not the release SHA. Every stop from here names the request if known and the run URL (or why none was found) in one line. Stop on ambiguity or a failed run. Let an active daily run finish in the background and repeat discovery; never count it as the manual run.
   - A pending manual run goes to step 3. Otherwise an open request goes to step 4, a closed-only match stops, and a finished run without a request gets the final check of step 3. None of these paths dispatches.
   - Only with no request or prior attempt, verify `git ls-remote origin "refs/heads/<release>"` still names the full SHA. Note current run IDs and invoke `gh workflow run ironclaude-upstream-monitor.yml --repo IronbellyOrg/Coder` once without inputs. Follow the returned URL or the unique new manual run. Never retry an uncertain dispatch.
3. For new and recovered runs, check every 30 seconds in the background. Stop on failure or a moved target with the run link. On success recheck requests and pin as in step 1: an exact pin finishes, an open match goes straight to step 4, otherwise stop with the run link and any closed request. Never return to dispatch from this step.
4. Name the open request and tell the person to handle any draft or held checks and merge it. Wait in the background, every 30 seconds, with:
   `gh pr view <n> --repo IronbellyOrg/Coder --json state`
   `OPEN` waits, including approved requests. `CLOSED`, missing or lasting read failure stops naming the request and the run link from step 2. Only `MERGED` followed by the matching pin check finishes. Make no other Coder write.

## Result

Print one filled `templates/result.md` block, also on a stop. Use the stage results, parent record and confirmed links. Report any remaining human work the stages name, including workspace activation if testing still requires it. Translate `next:` into words, never a command for a person to type. Use `complete` and `next: none` only after the pin is settled, `partial` for unfinished permanent work, otherwise `stopped` with the reason. Keep testing's decision question last on escalation.
