---
name: sc:release-testing-protocol
description: "Behavioral protocol for /sc:release-testing: put a chosen development commit on the staging branch through a pull request pinned to that commit, file one parent issue and one issue per catalogue test, run the tests and post their evidence, loop fixes (at most 2 cycles), then build the Release Candidate Record, ask the owner for go or no-go and post it for /sc:release."
allowed-tools: Read, Write, Edit, Bash, Skill
---

<!-- Extended metadata (for documentation, not parsed):
category: workflow
complexity: advanced
mcp-servers: []
-->

# /sc:release-testing protocol

The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>` and `--team <path>`, `--coder-repo <owner/repo>` and `--coder-workflow <file>`. Running it is the owner's "promote now"; the one question before filing is who each issue is assigned to. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.

`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of Wave 0; every script command takes them except `scripts/build-template.sh` (no role flag) and `scripts/run-test.sh` (only `--staging`).

## Files of this skill

| Path (skill-relative) | Loaded or used |
|---|---|
| `refs/promote.md` | wave 1 and dropping a candidate: the six refusals of `check`, the run reactions, the drop commands, flow-back |
| `refs/run.md` | waves 2 to 4: who runs a row, evidence and grading, the fix loop and its cap, waivers, the record, `check` |
| `refs/helpers.md` | wave 2: how a helper agent is briefed and checked, and how a live Tier C session is started and driven |
| `refs/fix.md` | wave 3: who authors a fix (an agent in an Orca worktree cut from the staging branch), the fix brief, where the changelog line goes and the doc edit rule |
| `refs/result.md` | wave 4: one row per key of the result block: the script line its value comes from, its allowed values, its value when nothing is known |
| `refs/record.md` | wave 4 (wave 3 points at its rerun rule): what a valid result is, the refusals of `result`, which result counts, the rerun rule, waivers, the verdict and when it is `ESCALATE` |
| `templates/catalogue.md` | data: the rows (ids G01 to G18, C1, B1, U1 to U3, A1 to A6, P1, R1); wave 1 uses its row ids for the assignee table |
| `templates/parent-body.md` | template of the candidate parent issue body; never filled by hand |
| `templates/test-body.md` | template of the body of one test issue; never filled by hand |
| `templates/record.md` | template of the Release Candidate Record; never filled by hand |
| `templates/result.md` | wave 4: the fixed shape of the result block |
| `templates/evidence.md` | stub for wave 2: the evidence file of one row, in the form the post step of `record.sh` accepts; copy it into the private folder |
| `templates/assignees.md` | stub for wave 1: the assignee table file of step (b), in the form the open step of `file-tests.sh` takes |
| `templates/waiver.md` | stub for waves 2 to 4: the body of the one `WAIVE` comment of `refs/run.md` |
| `scripts/promote.sh` | wave 1 and wave 3: `check`, `run`, `merge` |
| `scripts/file-tests.sh` | wave 1 and wave 2: `propose`, `open`, `rows` |
| `scripts/record.sh` | waves 2 to 4: `result`, `build`, `post`, `check` |
| `scripts/build-template.sh` | wave 1 and wave 3: `run` |
| `scripts/run-test.sh` | wave 2: `plan`, `run` |
| `scripts/common.sh` | the helpers the scripts share (flags, refusals, origin, the row expansion); each script loads it from its own folder, nothing runs it by hand |

## Repository and GitHub call rules

- `<R>` is the owner/repo in the URL of `origin`, and nothing else is consulted: not `gh repo set-default`, not the fork-parent default. Every `gh` call carries `--repo <R>`; a `gh api` path is `user` or starts with `repos/<R>/`. Nothing is pushed to, fetched from or opened against any repo other than `origin`, and the upstream is never touched.
- The one exception is `scripts/build-template.sh`: it starts one run of one workflow in the repository named by `CODER_REPO` and reads that run back, with `--repo <coder-repo>` on every call.
- This session merges nothing by hand and approves no pull request: merges go through `promote.sh run` and `promote.sh merge`, with no bypass of any rule. A reviewer or the owner approves or merges by hand.
- Every pull request is opened with `/sc:pr-submit --monitor 3`; the promotion pull request adds `--frozen-head`, because its head must stay exactly `X`. Post results only with `record.sh result`; the one comment written by hand is the `WAIVE` comment of `refs/run.md`.
- Read-only, in the words of the script headers: propose is read-only; check changes no remote and no ref; build writes NOTHING on GitHub (reads only; it fetches origin into this checkout).
- A test row gets no trigger label, no `Approved` value and no Pipeline: the issue watcher must never claim it. Never write to the Coder repo except through that one dispatch, run a `human` row, or show or post a secret.
- Plain English, no em or en dashes. Questions to the owner are asked in plain chat, never with the pop-up tool.

## Shared skill parameters

| Name | Default | Meaning |
|---|---|---|
| `DOCS_DRIFT` | `/sc:post-release drift --manifest docs/testing/vX.Y.Z/post-release-manifest.json --head <40-hex>` | The read-only command that Wave 4 runs through the Skill tool before the go question. `<40-hex>` and `X.Y.Z` come from the `head=` and `version=` of the `BUILD` line of `record.sh build`. |
| `CODER_REPO` | `IronbellyOrg/Coder` | The Coder repository that holds the staging template workflow. The command option `--coder-repo` replaces it for one run. |
| `CODER_WORKFLOW` | `coder-staging-template.yml` | The workflow file of `CODER_REPO` that builds the Coder test template. The command option `--coder-workflow` replaces it for one run. |
| `CODER_REF` | `main` | The branch of `CODER_REPO` that the workflow runs from. It has no command option. |

## Waves

Run the waves in order. A wave is over only when its Ends when cell is true. A script named in the Commands column is a file of `scripts/`; the full command lines are in the steps that follow the table.

| Wave | Ref | Commands | Template | Ends when |
|---|---|---|---|---|
| 0 | none | `git remote get-url origin`, then `git config -f .github/branch-roles.conf --get roles.<role>` for `development`, `staging` and `release`, then `gh auth status` and `command -v jq`, then `WORK=$(mktemp -d)` | none | the three role values are known and no stop fired; a stop is `no_origin` (no GitHub owner/repo origin), `upstream_origin` (origin is `superclaude-org/superclaude_framework` in any letter case), `E-NO-ROLE`, `E-GH-AUTH` or `E-NO-JQ` |
| 1 | `refs/promote.md` | `release_prep.py propose` and `check --pr` (step 0), `file-tests.sh propose`, `file-tests.sh open`, `promote.sh run`, `build-template.sh run` | `templates/catalogue.md`, `templates/parent-body.md`, `templates/assignees.md` | the `PROMOTED` line is shown: the staging branch holds exactly `X` and the parent `<P>` is open, and the Coder build of step (e) is launched in the background |
| 2 | `refs/run.md`, `refs/helpers.md` | `file-tests.sh rows`, `record.sh result` | `templates/test-body.md`, `templates/evidence.md`, `templates/waiver.md` | every `agent` and `live` row has a posted result on the live staging head, or an owner waiver, and the open `human` rows are listed |
| 3 | `refs/fix.md` | `/sc:issue --create --mode bug`, `/sc:pr-submit --monitor 3`, `promote.sh merge`, `/sc:closeout` | none | no row is left in `FAIL`, or the loop stopped at `ESCALATE` or at the cap of 2 fix cycles (3 passes); skipped when no row failed |
| 4 | `refs/result.md`, `refs/record.md` | `record.sh build`, `DOCS_DRIFT`, `record.sh post`, `record.sh check` | `templates/record.md`, `templates/result.md` | the owner has been asked go or no-go once, the decision is posted, the `RECORD ok` or `RECORD refuse` line is read and the result block is the last thing shown; while `human` rows are open `status` stays `partial` until they are posted or waived |

Steps of each wave:

- **Wave 0, intake.** Run the commands of its row in that order. No `origin`, or a URL that is not a GitHub owner/repo, stops before any `gh` call, and so does the upstream, which is never touched. A missing file or role key, or a role value that is not a plain branch name (only letters, digits, `.`, `_`, `-` and `/`, no leading `-` and no `..`: the rule the scripts apply to `--staging`, and the reason no role value reaches a shell command line, a double-quoted prompt included, with a `$`, a backtick or a quote in it), is STOP `E-NO-ROLE` (say what to add; never guess a branch name), a failing `gh auth status` is STOP `E-GH-AUTH`, a missing `jq` is STOP `E-NO-JQ`. Then make the private working folder with `WORK=$(mktemp -d)` and print its path with `echo "$WORK"`: it is under the system temporary folder, outside the checkout. A shell variable does not last from one command to the next, so write the path that `echo` shows in full wherever a later step says `$WORK`. Every file this session makes during the run (the assignee file, each evidence file, the waiver body, a helper's result file) is made in `$WORK` from its stub in `templates/`, and none is ever made inside the checkout. A STOP or a refusal here does nothing else and ends with the result block, `status: stopped`, with the code or token in `stop`. Only this wave runs the identity-file line; every script command below except `scripts/build-template.sh` takes the three values as `ROLES`.
- **Wave 1, promote.** Load `refs/promote.md`. `C` is the owner's `--commit`, else the `commit=` of the prep check (0).
   - (0) The prep check, once, before anything else of this wave: the commit to test is the merge commit of the merged prep pull request. Run `git fetch --no-tags origin`, then read `V` from the `version = "..."` line of `pyproject.toml` at the owner's `--commit`, else at `origin/<development>` (`git show <ref>:pyproject.toml`). From the repo root run `uv run --no-project python scripts/release_prep.py propose V`. On `PREP_PR_MERGED` take its `pr=<n>` and run `uv run --no-project python scripts/release_prep.py check V --pr <n>` (with `--commit`, `release_prep.py check V --pr <n>` for the `n` of the next bullet). On `PREP_MERGED` the merged pull request holds only the allowed release and docs files, and its `commit=` is the commit to test; when the owner typed a different `--commit`, say so in one line and keep the owner's. Any other result (`PREP_PR_OPEN`, `REFUSED`, `CHECK_FAILED`, or no `RELEASE_PREP` line) stops the run (error table). Both commands are read-only.
     - When the owner typed `--commit`, take `n` from the merged pull request whose merge commit it is (`gh api repos/<R>/commits/<C>/pulls`, the one merged into `<development>`), so that a merged fix pull request is checked and not only the first prep pull request, and run `release_prep.py propose V --pr <n>` first; with `--commit`, skip the plain `propose V` call.
   - (a) `scripts/file-tests.sh propose --commit <C> [--team <file>] ROLES`
   - (b) Skip on `ASSIGNEES confirmed`. Otherwise ask the owner the ONE question: a table of group or row, proposed person and why, one line on where the proposals came from, and three answers (Yes: file as shown; Change: the owner names rows and people; Unassigned: a row with no person is filed unassigned and listed). End that message with a last line `DECISION NEEDED:` and the question. Write the confirmed answer to a file in `$WORK`, from `templates/assignees.md`, of lines `parent <login>` and `<row> <login|->`.
   - (c) `scripts/file-tests.sh open [--commit <C>] [--assignees <file>] ROLES`. Pass `--commit` when the owner typed it, or when no `ASSIGNEES confirmed` line appeared; pass `--assignees` only when (b) was asked.
   - (d) `scripts/promote.sh run --parent <P> --commit <X> ROLES`, with `P` and `X` taken only from the last `PARENT <P> X=<X> state=new|open` line of (c).
   - (e) Only on the `PROMOTED` line: run `scripts/build-template.sh run --commit <M> --coder-repo <CODER_REPO> --coder-workflow <CODER_WORKFLOW> --coder-ref <CODER_REF>` in the background, `<M>` being the `commit=` value of that line (never `source=`), and `CODER_REPO` and `CODER_WORKFLOW` being the command's `--coder-repo` and `--coder-workflow` when the owner typed them. Do not wait for it: Wave 1 is over once it is launched, whatever it later prints. No other line starts it: not `REFUSE`, not `WAITING needs_approval`, not `NEXT open_pr`. It never changes the promotion and is never run by hand by a person.
- **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md` and `refs/helpers.md` (a helper agent is briefed, and a live session is driven, as the second says): run every `agent` and `live` row by its step file, make each evidence file in `$WORK` from `templates/evidence.md`, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`), and list the open `human` rows in the result block. Before the first `live` row, read the line that ends the build script: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` (the progress line `TEMPLATE_BUILD dispatched` is not the end, and the script always ends within its own bounds), and say it to the owner in one plain line as the reactions table says; rows of the other runners do not wait for it.
- **Wave 3, fix loop.** Load `refs/fix.md`. A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch, authored by a fix agent in an Orca worktree cut from `origin/<staging>` (`refs/fix.md`). Merge it with `scripts/promote.sh merge --pr <n> ROLES`, then settle the bug issue with `/sc:closeout <fix PR> --issue <n>`. Rows rerun by the rule of `refs/record.md`; at most 2 fix cycles (3 passes), never a fourth pass. Start the build once per fix cycle, for the `commit=` of the last `MERGED` or `already_final merge` line that the merge step printed before the rows rerun (several fix pull requests merged before one rerun are one cycle), as step (e) does, started after an earlier session-started build has ended: if a build this session started earlier is still running, read its ending line first, then start the next one. The `live` rows that rerun on the new head read its ending line first.
- **Wave 4, record.** Load `refs/result.md` and `refs/record.md`. `scripts/record.sh build ROLES` (Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE: read its lines on each of the three). Then run `DOCS_DRIFT` once through the Skill tool, with `<40-hex>` and `X.Y.Z` taken from the `head=` and `version=` of the `BUILD` line (`record.sh build` has already fetched the staging branch). It is read-only and writes nothing. Show its lines in the go message under the heading "Files changed since the docs update", grouped as the command printed them, with the plain sentence "this is a prompt for you, not a gate". It never stops the run, never changes the verdict (the verdict comes from the rows only), and is run again only after an `ESCALATE`. When the command is missing, prints `DRIFT_UNKNOWN`, or the head is not local, say so in one line and ask the go as usual. Go or no-go is asked once, on the first `VERDICT`; open `human` rows do not add a second question, and `status` stays `partial` until they are posted or waived. After the owner's answer: `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO only over `VERDICT PASS`; NO-GO is always allowed). Then follow the rows `POSTED record`, `RECORD ok` and `RECORD refuse` below. Before any drop of the candidate, when fixes were merged into staging, open the pull request from staging into development (flow-back in `refs/promote.md`).

## Reactions to a script line

Run the command, then look at its lines. Each row is a command to this session, never a claim about the script.

Each time this session waits on the owner (the assignee table, a pull request approval, `ESCALATE`, the follow-up question, go or no-go), it ends that message with a last line that starts exactly `DECISION NEEDED:` and holds the question, in plain text and not inside a code block. `/sc:sweep` finds a waiting session only by that line. When the message also carries the result block of the Return contract, the block comes first and this line follows it as the very last line. The rows below say where it goes.

Which rule wins: a reaction of `refs/run.md` or `refs/promote.md` for a token wins over the generic `REFUSE <token>` row, and a refusal stops the run only when no ref says to correct and post again. The error table below gives every refusal token its own row and says whether the run stops.

| On the line | Do |
|---|---|
| `REFUSE <token>` | Find the token in the error table. Unless its row says to correct and post again or to ask again, stop: show the advice in plain words, `status: stopped`, the token in `stop`. On `candidate_open P=<P> X=<X>` tell the owner that parent `<P>` holds `<X>`: to resume it, run the same script again with `--commit <X>`, or drop it (`refs/promote.md`). On `assignee_refused` ask the owner again (end with `DECISION NEEDED:` and the question), naming only the logins of the line, rewrite the file and rerun `open` |
| `ASSIGNEES confirmed` | Ask no question; run `open` with no `--assignees` |
| `TEAM ok` | Use the `ASSIGN` lines as the table: write `none` as `-`, and give the `parent` line a login (ask the owner when its line says `none`, in the one message of (b), which ends with `DECISION NEEDED:` and the question) |
| `TEAM missing` or `TEAM invalid` | Ask the owner to name a person for each group, or one person for all, and offer the `COLLAB` logins (end with `DECISION NEEDED:` and the question); write one line per row id of `templates/catalogue.md`, and a `parent <login>` line that names a person (the parent line is never `-`) |
| `UNSET` or `orphan` | Stop: report every such line; rerun only after a person has fixed it |
| `NEXT open_pr` | Run the `/sc:pr-submit` line that follows it (its `--worktree` value is the temporary checkout, so stay where you are), then run (d) again. Under `--worktree` pr-submit skips graph context and the oversized-PR fallback review, so row R1 covers neither |
| `WAITING needs_approval` | Name the pull request to the owner (a person approves or merges it by hand) and end with `DECISION NEEDED:` and the question; when the owner answers, run the same command again |
| `PROMOTED` | Run step (e) of Wave 1, then go to Wave 2 |
| `TEMPLATE_BUILD` | `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed`: say in one plain line that the Coder test template version `<version>` was built from `<commit>` (run link `<url>`), that it is inactive, and that a person with template admin rights makes it the active version and updates the test workspace; this session does neither and prints no command for it. `TEMPLATE_BUILD dispatched`: say nothing yet. `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` and `TEMPLATE_BUILD uncertain`: say in one plain line which of them it is and its reason (for `TEMPLATE_BUILD uncertain`, the `why=` in plain words; for `TEMPLATE_BUILD failed`, the conclusion), that no version is claimed, and that release testing goes on; the live rows wait for that ending line for as long as the script's own bounds allow (its header lists them; this text states no number), then run on the stand-in as `refs/helpers.md` says, or stay `MISSING` for the owner's waiver. Never start a second run in the same message. To check again later, run the same script command once more: it reports a finished build it can prove, and reports `TEMPLATE_BUILD uncertain` while an earlier start is still running; after a `TEMPLATE_BUILD failed` build it starts a new build. |
| `ROWS` | When `orphan` or `unset` is not 0, stop as for `UNSET`; otherwise run the rows |
| `ESCALATE` | Stop the loop and show the open Blocking findings: the owner drops the candidate (`refs/promote.md`) or waives non-safety rows one by one (`refs/run.md`); end with `DECISION NEEDED:` and that question |
| `QUESTION follow_up:` | Ask the owner once the follow-up question of `refs/run.md`, before go or no-go, ending the message with `DECISION NEEDED:` and the question; ask it on no other line |
| `VERDICT` | Show the record in plain words, every Blocking, waived and Medium item first, then the lines of `DOCS_DRIFT` as Wave 4 says; ask the owner for go or no-go in chat once, on the first `VERDICT` (Wave 4), ending the message with `DECISION NEEDED:` and the question |
| `POSTED record` | Run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>`; `<40-hex>` is the commit that ends that line (on `already_final record`, its `commit=` value) |
| `RECORD ok` | `record_check` is that line; `next` is `/sc:release X.Y.Z` with its `version=` value |
| `RECORD refuse` | `next` is `none`; say its `why=` value in plain words |

## Return contract

Print the block of `templates/result.md` last, also after a stop (on a wait, only the `DECISION NEEDED:` line comes after it); every key stays, none is added, and `next` is the last. `refs/result.md` says what each key holds.

## Error handling

A refusal is not a STOP code: it has a token, and the token has its own row below. Only the three STOP codes of Wave 0 are codes. Every row says whether the run stops; a stop ends with the result block, `status: stopped`, and the code or token in `stop`.

| Scenario | Behavior | Stops? |
|---|---|---|
| Identity file or role key missing, or a role value that is not a plain branch name | STOP `E-NO-ROLE` (Wave 0); say what to add or which value to correct; nothing else is done | Yes |
| `gh auth status` fails | STOP `E-GH-AUTH`; it runs before any other `gh` call (the origin check and the role lookups of Wave 0 come first) | Yes |
| `jq` missing | STOP `E-NO-JQ` | Yes |
| The prep check (Wave 1 step 0) does not end with `PREP_MERGED`: `PREP_PR_OPEN`, `REFUSED`, `CHECK_FAILED`, or no `RELEASE_PREP` line | Show the line and its `next:` text in plain words; nothing is promoted; the owner merges the prep pull request, or fixes the leg the line names in a fix pull request into the development branch, then runs this command again with `--commit` set to the merge commit of the fix pull request; `status: stopped`, `stop: none` | Yes |
| A ref, template or script of the skill cannot be read when its wave needs it | Stop at that wave, name the file, and print the result block with `status: stopped` and `stop` set to `none` (no code names this stop); the owner installs the skill again | Yes |
| `REFUSE no_origin`: `origin` is missing, or is not a GitHub owner/repo | Ask the owner to point `origin` at their own repository; no `gh` call is made | Yes |
| `REFUSE upstream_origin`: `origin` is the public upstream project | Nothing is read from or written to the upstream; the owner points `origin` at their own fork | Yes |
| `REFUSE gh_failed`: a GitHub call, a git call or the read of a file failed | Show the reason of the line; change nothing by hand; once the cause is gone, run the same command again (a script looks at GitHub first and changes it once) | Yes |
| `REFUSE git_old`: git is too old for `git merge-tree --write-tree` | The owner updates git, then runs again | Yes |
| `REFUSE candidate_open`: a candidate parent is already open | Tell the owner which parent holds which commit, as the reactions table says; a person closes the extra one when two are open | Yes |
| `REFUSE no_assignees`: the assignee table is missing, badly formed or lacks a line | Show the line; the next run asks the question of (b) again, or a person adds the missing block to the parent | Yes |
| `REFUSE assignee_refused`: a named person is not a collaborator with push permission | Ask the owner again, as the reactions table says, naming only the logins of the line; rewrite the file and run `open` again | No: ask again |
| `REFUSE no_parent`: the issue is not the open candidate parent | Run `open` first (Wave 1 (c)) and take `P` only from its last `PARENT` line | Yes |
| `REFUSE no_steps`: the step file of a row is missing at the candidate commit | Nothing was created; the owner fetches the commit or adds the step file | Yes |
| `REFUSE bad_catalogue`: the catalogue names a file that is not a step file, or a row has no valid safety or complexity | Nothing was created; a person fixes the catalogue | Yes |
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
| `REFUSE checks_not_green`: the checks of the pull request are not green | Tell the owner; run the same command again when they are (`refs/promote.md`) | Yes |
| `REFUSE pr_head_moved`: a push moved a head | Tell the owner; remove the cause the line names, then run the same command again (`refs/promote.md`) | Yes |
| `REFUSE tree_differs`: the merged tree is not the tree of the commit | Do not release; the owner decides (`refs/promote.md`) | Yes |
| A `REFUSE <token>` line with a token no row above names | Show the line; change nothing by hand | Yes |
| `RECORD refuse why=<token>` | `next` is `none`; the tokens are `none`, `head_moved`, `not_go` and `unreadable` | No: the record is posted |
| `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain` | Say it in one plain line; the tests go on; no version is claimed | No |
| `DRIFT_UNKNOWN`, or the drift command cannot run | Say so in one line; the go is asked as usual | No |

## Will Do

- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/build-template.sh`.
- Read GitHub before every write; rerun safely after an interruption.
- Ask the owner who each issue is assigned to, once, and go or no-go once.
- Run the `agent` and `live` rows, grade each finding by its consequence, post each result with its commands and exit codes.
- Run `DOCS_DRIFT` once before go or no-go and show its list.
- Print the result block last, also after a stop; on a wait, only the `DECISION NEEDED:` line follows it.
- Start the Coder test template build for the promoted commit, read it back and report its version; a build that fails or cannot be proven is reported and the tests go on.

## Will Not Do

- Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
- Type a branch name of the origin repository, or use the identity file anywhere but Wave 0.
- Run a `human` row, waive a `safety` row, waive any row without the owner's own quoted words, or record a `PASS` over an open Blocking finding.
- Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
- Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
- Edit product source in the owner's checkout: a fix is authored by an agent in its own worktree.
- Start a fourth pass on one candidate, or write to the Coder repo other than the one dispatch of `scripts/build-template.sh`.
- Run a docs update, or print a command for a person to run one.
- Show or post a secret.
