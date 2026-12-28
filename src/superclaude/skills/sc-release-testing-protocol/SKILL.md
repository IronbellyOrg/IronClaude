---
name: sc:release-testing-protocol
description: "Behavioral protocol for /sc:release-testing: put a chosen development commit on the staging branch through a pull request pinned to that commit, file one unassigned parent issue and one issue per catalogue test, run the tests and post their evidence, loop fixes (at most 2 cycles), then build the Release Candidate Record and post GO when the verdict is PASS, for /sc:release."
allowed-tools: Read, Write, Edit, Bash, Skill
---

<!-- Extended metadata (for documentation, not parsed):
category: workflow
complexity: advanced
mcp-servers: []
-->

# /sc:release-testing protocol

The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>`, `--fast` (file and run only the catalogue rows whose safety column is yes), `--coder-repo <owner/repo>` and `--coder-workflow <file>`. Running it is the owner's "promote now", and nothing is asked before anything is filed: every issue is filed unassigned. The session waits for pull requests instead of stopping, files an issue for each Medium finding, and posts GO itself on a PASS verdict. The one stop for the owner is the escalation after two failed fix rounds. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.

`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of the `PREFLIGHT` line; every script command takes them except `scripts/preflight.sh`, `scripts/build-template.sh` and `scripts/live-session.sh` (no role flag) and `scripts/run-test.sh` and `scripts/record.sh check` (only `--staging`).

## Files of this skill

| Path (skill-relative) | Loaded or used |
|---|---|
| `refs/promote.md` | wave 1 and dropping a candidate: the six refusals of `check`, the waits and reactions of `run` and `merge`, the drop commands, flow-back |
| `refs/run.md` | waves 2 to 4: who runs a row, evidence and grading, the fix loop and its cap, waivers, Medium findings, the record, `check` |
| `refs/helpers.md` | wave 2: how a helper agent is briefed and how live sessions are driven |
| `refs/fix.md` | wave 3: who authors a fix (an agent in an Orca worktree cut from the staging branch), the fix brief, how its pull request is found, where the changelog line goes and the doc edit rule |
| `refs/result.md` | wave 4: one row per key of the result block: the script line its value comes from, its allowed values, its value when nothing is known |
| `refs/record.md` | wave 4 (wave 3 points at its rerun rule): what a valid result is, the refusals of `result`, which result counts, the rerun rule, waivers, the verdict and when it is `ESCALATE` |
| `templates/catalogue.md` | data: the rows (ids G01 to G18, C1, B1, U1 to U3, A1 to A6, P1, R1) |
| `templates/parent-body.md` | template of the candidate parent issue body; never filled by hand |
| `templates/test-body.md` | template of the body of one test issue; never filled by hand |
| `templates/record.md` | template of the Release Candidate Record; never filled by hand |
| `templates/result.md` | wave 4: the fixed shape of the result block |
| `templates/evidence.md` | stub for wave 2: the evidence file of one row, in the form the post step of `record.sh` accepts; copy it into the private folder |
| `templates/waiver.md` | stub for waves 2 to 4: the body of the one `WAIVE` comment of `refs/run.md` |
| `scripts/preflight.sh` | wave 0: origin, the three roles, `gh`, `jq`, the version, the merged prep pull request, the private folder |
| `scripts/promote.sh` | wave 1 and wave 3: `check`, `run`, `merge` |
| `scripts/file-tests.sh` | wave 1 and wave 2: `open`, `rows` |
| `scripts/record.sh` | waves 2 to 4: `result`, `build`, `post`, `check` |
| `scripts/build-template.sh` | wave 1 and wave 3: `run` |
| `scripts/run-test.sh` | wave 2: `plan`, `run` |
| `scripts/live-session.sh` | waves 2 and 3: `ready`, `setup`, `check`, `open`, `send`, `close` (the Coder test workspace and its live sessions) |
| `scripts/common.sh` | the helpers the scripts share (flags, refusals, origin, the row expansion, the prep checkout); each script loads it from its own folder, nothing runs it by hand |

## Repository and GitHub call rules

- `<R>` is the owner/repo in the URL of `origin`, and nothing else is consulted: not `gh repo set-default`, not the fork-parent default. Every `gh` call carries `--repo <R>`; a `gh api` path is `user` or starts with `repos/<R>/`. Nothing is pushed to, fetched from or opened against any repo other than `origin`, and the upstream is never touched.
- The one exception is `scripts/build-template.sh`: it starts one run of one workflow in the repository named by `CODER_REPO` and reads that run back, with `--repo <coder-repo>` on every call.
- This session merges nothing by hand and approves no pull request: merges go through `promote.sh run` and `promote.sh merge`, with no bypass of any rule. A reviewer or the owner approves or merges by hand; the session waits for that (`refs/promote.md`, "Waiting for a pull request").
- Every pull request is opened with `/sc:pr-submit --monitor 3`; the promotion pull request adds `--frozen-head`, because its head must stay exactly `X`. Post results only with `record.sh result`; the one comment written by hand is the `WAIVE` comment of `refs/run.md`.
- Read-only, in the words of the script headers: check changes no remote and no ref; build writes NOTHING on GitHub (reads only; it fetches origin into this checkout).
- A test row gets no trigger label, no `Approved` value and no Pipeline: the issue watcher must never claim it. Never write to the Coder repo except through that one dispatch, run a `human` row, or show or post a secret.
- Plain English, no em or en dashes. Questions to the owner are asked in plain chat, never with the pop-up tool.

## Shared skill parameters

| Name | Default | Meaning |
|---|---|---|
| `DOCS_DRIFT` | `/sc:post-release drift --manifest docs/testing/vX.Y.Z/post-release-manifest.json --head <40-hex>` | The read-only command that Wave 4 runs through the Skill tool before it posts the record. `<40-hex>` and `X.Y.Z` come from the `head=` and `version=` of the `BUILD` line of `record.sh build`. |
| `CODER_REPO` | `IronbellyOrg/Coder` | The Coder repository that holds the staging template workflow. The command option `--coder-repo` replaces it for one run. |
| `CODER_WORKFLOW` | `coder-staging-template.yml` | The workflow file of `CODER_REPO` that builds the Coder test template. The command option `--coder-workflow` replaces it for one run. |
| `CODER_REF` | `main` | The branch of `CODER_REPO` that the workflow runs from. It has no command option. |
| `TEST_WORKSPACE` | `clay/rt-staging-1478` | The Coder test workspace the live parts run on. It has no command option. |
| `TEST_ENVIRONMENT` | `rt-staging-1478` | The saved Orca environment (the paired Orca server of `TEST_WORKSPACE`). It has no command option. |

## Waves

Run the waves in order. A wave is over only when its Ends when cell is true. A script named in the Commands column is a file of `scripts/`; the full command lines are in the steps that follow the table.

| Wave | Ref | Commands | Template | Ends when |
|---|---|---|---|---|
| 0 | none | `preflight.sh` | none | the `PREFLIGHT` line is read, or a `REFUSE` line stopped the run |
| 1 | `refs/promote.md` | `file-tests.sh open`, `promote.sh run`, `build-template.sh run` | `templates/catalogue.md`, `templates/parent-body.md` | the `PROMOTED` line is shown: the staging branch holds exactly `X` and the parent `<P>` is open, and the Coder build of step (c) is launched in the background |
| 2 | `refs/run.md`, `refs/helpers.md` | `file-tests.sh rows`, `record.sh result` | `templates/test-body.md`, `templates/evidence.md`, `templates/waiver.md` | every `agent` and `live` row has a posted result on the live staging head, or an owner waiver, and the open `human` rows are listed |
| 3 | `refs/fix.md` | `/sc:issue --create --mode bug`, `/sc:pr-submit --monitor 3`, `promote.sh merge`, `/sc:closeout` | none | no row is left in `FAIL`, or the loop stopped at `ESCALATE` or at the cap of 2 fix cycles (3 passes); skipped when no row failed |
| 4 | `refs/result.md`, `refs/record.md` | `record.sh build`, `DOCS_DRIFT`, `/sc:issue --create`, `record.sh post`, `record.sh check` | `templates/record.md`, `templates/result.md` | on PASS the GO is posted and the `RECORD ok` or `RECORD refuse` line is read; on FAIL or `ESCALATE` the run is back in the fix loop or stopped for the owner; the result block is the last thing shown; while `human` rows are open `status` stays `partial` until they are posted or waived |

Steps of each wave:

- **Wave 0, intake.** Run `scripts/preflight.sh [--commit <sha>]` from the repo root, with the owner's `--commit` when typed. It makes every check of the start (origin and the public upstream, the three role values, `gh auth status`, `jq`, the version, the merged prep pull request and the commit to test) and makes the private working folder. Read only its one line: `PREFLIGHT repo=<R> development=<d> staging=<s> release=<r> version=<V> commit=<C> work=<dir>`. `ROLES` is the three role values of the line, `C` is its commit, and `$WORK` is its `work=` folder: write the path in full wherever a later step says `$WORK`, because a shell variable does not last from one command to the next. Every file this session makes during the run (each evidence file, the waiver body, a helper's result file) is made in `$WORK` from its stub in `templates/`, and none is ever made inside the checkout. A `REFUSE` line ends the run: show its advice in plain words, with the result block, `status: stopped` and the token in `stop`. For `prep`, the owner merges the prep pull request, or fixes the leg its line names in a fix pull request into the development branch, then runs this command with `--commit` set to the merge commit of that pull request.
- **Wave 1, promote.** Load `refs/promote.md`.
   - (a) `scripts/file-tests.sh open --commit <C> ROLES`, with `--tests fast` added only when the owner typed `--fast`. The mode is written on the parent: a resumed run, `rows` and `build` read it from there, so the same rows are filed, run and counted, and `--fast` against an open full parent stops on `REFUSE mode_conflict`.
   - (b) `scripts/promote.sh run --parent <P> --commit <X> ROLES`, with `P` and `X` taken only from the last `PARENT <P> X=<X> state=new|open` line of (a). When it prints `WAITING needs_approval pr=<n>`, or refuses `checks_pending`, wait as `refs/promote.md` says and run the same command again.
   - (c) Only on the `PROMOTED` line: run `scripts/build-template.sh run --commit <M> --coder-repo <CODER_REPO> --coder-workflow <CODER_WORKFLOW> --coder-ref <CODER_REF>` in the background, `<M>` being the `commit=` value of that line (never `source=`), and `CODER_REPO` and `CODER_WORKFLOW` being the command's `--coder-repo` and `--coder-workflow` when the owner typed them. Do not wait for it: Wave 1 is over once it is launched, whatever it later prints. No other line starts it: not `REFUSE`, not `WAITING needs_approval`, not `NEXT open_pr`. It never changes the promotion and is never run by hand by a person.
- **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md` and `refs/helpers.md` (a helper agent is briefed, and a live session is driven, as the second says): run every `agent` and `live` row by its step file, make each evidence file in `$WORK` from `templates/evidence.md`, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`), and list the open `human` rows in the result block. Before the first `live` row, read the line that ends the build script: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` (the progress line `TEMPLATE_BUILD dispatched` is not the end, and the script always ends within its own bounds), and say it to the owner in one plain line as the reactions table says; rows of the other runners do not wait for it. On `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed`, before the first live part, run `scripts/live-session.sh ready --workspace <TEST_WORKSPACE> --environment <TEST_ENVIRONMENT> --head <40-hex> --version <version>`, with the live staging head and the `version=` value of that line: it moves the test workspace to that template version when its installed commit differs, and the template's active version is never changed.
- **Wave 3, fix loop.** Load `refs/fix.md`. A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch, authored by a fix agent in an Orca worktree cut from `origin/<staging>` (`refs/fix.md`). The session finds that pull request, waits for it as `refs/promote.md` says, and merges it with `scripts/promote.sh merge --pr <n> ROLES`, then settles the bug issue with `/sc:closeout <fix PR> --issue <n>`. A fix agent that ends with no pull request, or a fix pull request closed without a merge, is a failed fix round. Rows rerun by the rule of `refs/record.md`; at most 2 fix cycles (3 passes), never a fourth pass. Start the build once per fix cycle, for the `commit=` of the last `MERGED` or `already_final merge` line that the merge step printed before the rows rerun (several fix pull requests merged before one rerun are one cycle), as step (c) does, started after an earlier session-started build has ended: if a build this session started earlier is still running, read its ending line first, then start the next one. The `live` rows that rerun on the new head read its ending line first, and then run `scripts/live-session.sh ready` again with that build's version, only after every live session of the previous pass is closed.
- **Wave 4, record.** Load `refs/result.md` and `refs/record.md`. `scripts/record.sh build ROLES` (Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE: read its lines on each of the three).
   - On `VERDICT PASS`: file one issue for each Medium finding with `/sc:issue --create`, without asking (two findings with one cause are one issue; `refs/run.md`). Then run `DOCS_DRIFT` once through the Skill tool, with `<40-hex>` and `X.Y.Z` taken from the `head=` and `version=` of the `BUILD` line (`record.sh build` has already fetched the staging branch). It is read-only and writes nothing; show its lines under the heading "Files changed since the docs update", grouped as the command printed them, with the plain sentence "this is a prompt for you, not a gate". It never stops the run and never changes the verdict (the verdict comes from the rows only). When the command is missing, prints `DRIFT_UNKNOWN`, or the head is not local, say so in one line and go on. Then post `scripts/record.sh post --decision GO [--follow-up <urls>] ROLES` (`<urls>` are the filed issues, separated by commas; `post` refuses GO over anything but PASS) and follow the rows `POSTED record`, `RECORD ok` and `RECORD refuse` below. Nothing is asked.
   - On `VERDICT FAIL` while a `ROW` is `FAIL`: go back to the fix loop of Wave 3. A row named by `ROW <id> MISSING RERUN` is run again first (`refs/run.md`), then `record.sh build` again. When no row is `FAIL`, none is `MISSING RERUN` and only required rows are `MISSING` (a safety row that has no interactive session, or an open `human` row), Wave 3 has nothing to fix: show the missing rows and stop for the owner with a last line `DECISION NEEDED:` (the question: post the missing evidence, waive the non-safety rows one by one, or drop the candidate). After the second failed fix round, or on `ESCALATE`, the run stops for the owner with the open Blocking findings and a last line `DECISION NEEDED:` (the question: drop the candidate, or waive non-safety rows one by one): this is the one decision stop of the skill. A NO-GO is posted only on the owner's word (`scripts/record.sh post --decision NO-GO ROLES`). Before any drop of the candidate, when fixes were merged into staging, open the pull request from staging into development (flow-back in `refs/promote.md`).

## Reactions to a script line

Run the command, then look at its lines. Each row is a command to this session, never a claim about the script.

The session waits on the owner in one place only, the escalation: `ESCALATE`, a stop after two failed fix rounds, `REFUSE pass_cap`, and a waiver that needs the owner's own words. It then ends that message with a last line that starts exactly `DECISION NEEDED:` and holds the question, in plain text and not inside a code block. `/sc:sweep` finds a waiting session only by that line. When the message also carries the result block of the Return contract, the block comes first and this line follows it as the very last line. On a parent filed with `--fast` every catalogue row is a safety row, which is never waived, so each of these questions offers new evidence or dropping the candidate instead of waiving non-safety rows.

Which rule wins: a reaction of `refs/run.md` or `refs/promote.md` for a token wins over the generic `REFUSE <token>` row, and a refusal stops the run only when no ref says to correct and post again. The error table below gives every refusal token its own row and says whether the run stops.

| On the line | Do |
|---|---|
| `REFUSE <token>` | Find the token in the error table. Unless its row says to correct and post again or to wait, stop: show the advice in plain words, `status: stopped`, the token in `stop`. On `candidate_open P=<P> X=<X>` tell the owner that parent `<P>` holds `<X>`: to resume it, run this command again with `--commit <X>`, or drop it (`refs/promote.md`) |
| `UNSET` or `orphan` | Stop: report every such line; rerun only after a person has fixed it |
| `NEXT open_pr` | Run the `/sc:pr-submit` line that follows it (its `--worktree` value is the temporary checkout, so stay where you are), then run (b) again. Under `--worktree` pr-submit skips graph context and the oversized-PR fallback review, so row R1 covers neither |
| `WAITING needs_approval` | Wait for the pull request as `refs/promote.md` says (in the background), then run the same command again. Nothing is asked of the owner |
| `REFUSE checks_pending` | The checks had not finished within the bound: run the same command again (safe to repeat) |
| `PROMOTED` | Run step (c) of Wave 1, then go to Wave 2 |
| `TEMPLATE_BUILD` | `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed`: say in one plain line that the Coder test template version `<version>` was built from `<commit>` (run link `<url>`), then run `scripts/live-session.sh ready` with the `version=` value (Wave 2). `TEMPLATE_BUILD dispatched`: say nothing yet. `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain`: say in one plain line which of them it is and its reason (for `TEMPLATE_BUILD uncertain`, the `why=` in plain words; for `TEMPLATE_BUILD failed`, the conclusion), that no version is claimed, and that release testing goes on; the live rows wait for that ending line for as long as the script's own bounds allow (its header lists them; this text states no number), and then the live parts cannot run, as for `LIVE not_ready`. Never start a second run in the same message. To check again later, run the same script command once more: it reports a finished build it can prove, and reports `TEMPLATE_BUILD uncertain` while an earlier start is still running; after a `TEMPLATE_BUILD failed` build it starts a new build. |
| `LIVE` | `LIVE ready`: run the live parts as `refs/helpers.md` says. `LIVE not_ready`: the live parts cannot run: each group row with a Tier C step posts SKIP with the reason and keeps its Tier A and B results in its evidence, row A5 stays `MISSING`, and Wave 4 stops for the owner as it does for missing rows |
| `ROWS` | When `orphan` or `unset` is not 0, stop as for `UNSET`; otherwise run the rows |
| `ESCALATE` | Stop the loop and show the open Blocking findings: the owner drops the candidate (`refs/promote.md`) or waives non-safety rows one by one (`refs/run.md`); end with `DECISION NEEDED:` and that question |
| `MEDIUM` | File the issues of `refs/run.md` ("Medium findings are issues") before the GO; ask nothing |
| `VERDICT` | `VERDICT PASS`: post the GO (Wave 4). `VERDICT FAIL`: the fix loop (Wave 3) when a row is `FAIL`; when only required rows are `MISSING` (none `MISSING RERUN`), stop for the owner as Wave 4 says |
| `POSTED record` | Run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>`; `<40-hex>` is the commit that ends that line (on `already_final record`, its `commit=` value) |
| `RECORD ok` | `record_check` is that line; `next` says in words that the release stage is next, and names no command to type |
| `RECORD refuse` | `next` is `none`; say its `why=` value in plain words |

## Return contract

Print the block of `templates/result.md` last, also after a stop (on an escalation wait, only the `DECISION NEEDED:` line comes after it); every key stays, none is added, and `next` is the last. `refs/result.md` says what each key holds.

## Error handling

A refusal is not a STOP code: it has a token, and the token has its own row below. Every row says whether the run stops; a stop ends with the result block, `status: stopped`, and the token in `stop`.

| Scenario | Behavior | Stops? |
|---|---|---|
| `REFUSE no_role`, `gh_auth`, `no_jq` (preflight) | Say what to add or fix, in the words of the line; nothing else is done | Yes |
| `REFUSE prep` (preflight): the merged prep pull request is not ready: `PREP_PR_OPEN`, `REFUSED`, `CHECK_FAILED`, or no `RELEASE_PREP` line | Show the line and its `next:` text in plain words; nothing is promoted | Yes |
| A ref, template or script of the skill cannot be read when its wave needs it | Stop at that wave, name the file, and print the result block with `status: stopped` and `stop` set to `none`; the owner installs the skill again | Yes |
| `REFUSE no_origin`: `origin` is missing, or is not a GitHub owner/repo | Ask the owner to point `origin` at their own repository; no `gh` call is made | Yes |
| `REFUSE upstream_origin`: `origin` is the public upstream project | Nothing is read from or written to the upstream; the owner points `origin` at their own fork | Yes |
| `REFUSE gh_failed`: a GitHub call, a git call or the read of a file failed | Show the reason of the line; change nothing by hand; once the cause is gone, run the same command again (a script looks at GitHub first and changes it once) | Yes |
| `REFUSE git_old`: git is too old for `git merge-tree --write-tree` | The owner updates git, then runs again | Yes |
| `REFUSE candidate_open`: a candidate parent is already open | Tell the owner which parent holds which commit, as the reactions table says; a person closes the extra one when two are open | Yes |
| `REFUSE no_parent`: the issue is not the open candidate parent | Run `open` first (Wave 1 (a)) and take `P` only from its last `PARENT` line | Yes |
| `REFUSE no_steps`: the step file of a row is missing at the candidate commit | Nothing was created; the owner fetches the commit or adds the step file | Yes |
| `REFUSE bad_catalogue`: the catalogue names a file that is not a step file, or a row has no valid safety or complexity | Nothing was created; a person fixes the catalogue | Yes |
| `REFUSE mode_conflict`: the parent's test mode differs from the one asked for, or a fast parent holds an issue for a row whose safety is not yes | Nothing was written. Mode differs: the owner runs again with the matching option or with none. A fast parent holds a non-safety row: running again and closing the stray issue do not clear it, so the owner drops the candidate (`refs/promote.md`) or detaches the stray sub-issue; `record.sh post --decision NO-GO` is refused the same way | Yes |
| `REFUSE too_many_rows`: the catalogue expands to more rows than one parent can hold | Nothing was created; a person shortens the catalogue (the limit is the one GitHub sets for sub-issues of a parent) | Yes |
| `REFUSE bad_form`: the result file is not in the required form | Correct the file to the form of `refs/run.md` and post again | No: correct and post again |
| `REFUSE safety_floor`: a failed safety row has a finding that is not Blocking | Grade every finding of that row Blocking, then post again | No: correct and post again |
| `REFUSE stale_head`: the staging head moved after the result was made | Run the row again on the live head and post that | No: correct and post again |
| `REFUSE secret_found`: the comment holds secret-like text | Remove it from the file and post again. The scan is best effort, not proof: never copy an environment value or a token into an evidence file, and look at the file once before posting, because a secret on a public issue cannot be taken back | No: correct and post again |
| `REFUSE scan_failed`: the secret scan could not run | Nothing was posted; tell the owner and post by no other route | Yes |
| `REFUSE pass_cap`: the result is for a fourth staging head | Do not run the row; tell the owner (the cap of `refs/run.md`) and end with `DECISION NEEDED:` and the question whether to drop the candidate or waive non-safety rows | Yes |
| `REFUSE no_row`: the parent has no issue for that row | Nothing was posted; run `rows` (Wave 2), then post | Yes |
| `REFUSE not_pass`: GO was asked over a verdict that is not PASS | Nothing was posted; NO-GO is still allowed | Yes |
| `REFUSE no_staging`: `origin` has no staging branch | The staging branch is a prerequisite of this skill: the owner creates it, then runs again | Yes |
| `REFUSE not_on_development`: the commit is not on the development branch of `origin` | Ask the owner for a commit the development branch holds | Yes |
| `REFUSE already_on_staging`: the commit is already on the staging branch | Say that there is nothing to promote | Yes |
| `REFUSE version_not_ready`: release prep is not ready on the commit | Show the `/sc:release-prep` command the line names | Yes |
| `REFUSE staging_differs`: staging holds changes development lacks | Flow-back first (`refs/promote.md`): a person merges staging into development | Yes |
| `REFUSE release_not_contained`: the release branch holds changes the commit lacks | The owner merges the release branch into development, then picks a newer commit | Yes |
| `REFUSE checks_not_green`: a check of the pull request is red | Tell the owner; run the same command again when the cause is fixed (`refs/promote.md`) | Yes |
| `REFUSE checks_pending`: the checks had not finished within the bound | Run the same command again (the reactions table) | No: wait and run again |
| `REFUSE pr_head_moved`: a push moved a head | Tell the owner; remove the cause the line names, then run the same command again (`refs/promote.md`) | Yes |
| `REFUSE tree_differs`: the merged tree is not the tree of the commit | Do not release; the owner decides (`refs/promote.md`) | Yes |
| A pull request closed without a merge, or gone (the wait of `refs/promote.md`) | Stop the stage with one line naming the pull request; for a fix pull request that round is failed | Yes |
| A `REFUSE <token>` line with a token no row above names | Show the line; change nothing by hand | Yes |
| `RECORD refuse why=<token>` | `next` is `none`; the tokens are `none`, `head_moved`, `not_go` and `unreadable` | No: the record is posted |
| `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` | Say it in one plain line; the tests go on; no version is claimed | No |
| `DRIFT_UNKNOWN`, or the drift command cannot run | Say so in one line; the GO is posted as usual | No |
| `LIVE not_ready why=<reason>`: the test workspace is not on the staging head, or its Orca server does not answer | Say the reason in one plain line; the live parts cannot run, as the reactions table says | No |
| `LIVE refuse <token>`: `sessions_open`, `not_scratch`, `ssh_failed`, `not_opened` or `orca_failed` | Fix what the text names (close the open sessions before `ready`, a block that must end in a folder under `/tmp/`, a handle this run opened, the connection). A refused `setup` may already have run its block, and a refused `open` or `send` may already have started the session or typed the line: run a new `setup` for a new folder, and read the screen before an `open` or `send` is run again | No |

## Will Do

- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/preflight.sh`, `scripts/build-template.sh` and `scripts/live-session.sh` (no role flag) and `scripts/run-test.sh` and `scripts/record.sh check` (only `--staging`).
- Read GitHub before every write; rerun safely after an interruption.
- File every issue unassigned, and ask the owner nothing before filing.
- Wait for pull requests in the background instead of stopping, and run the same command again when one lands.
- Run the `agent` and `live` rows, grade each finding by its consequence, post each result with its commands and exit codes.
- File one issue for each Medium cause, and post GO on a PASS verdict.
- Run `DOCS_DRIFT` once before posting the record and show its list as information.
- Print the result block last, also after a stop; on an escalation wait, only the `DECISION NEEDED:` line follows it.
- Start the Coder test template build for the promoted commit, read it back and report its version; a build that fails or cannot be proven is reported and the tests go on.

## Will Not Do

- Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
- Type a branch name of the origin repository, or read the identity file anywhere but in `scripts/preflight.sh`.
- Run a `human` row, waive a `safety` row, waive any row without the owner's own quoted words, or record a `PASS` over an open Blocking finding.
- Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
- Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
- Edit product source in the owner's checkout: a fix is authored by an agent in its own worktree.
- Start a fourth pass on one candidate, or write to the Coder repo other than the one dispatch of `scripts/build-template.sh`.
- Run a docs update, or print a command for a person to run one.
- Show or post a secret.
