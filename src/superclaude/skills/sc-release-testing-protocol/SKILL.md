---
name: sc:release-testing-protocol
description: "Behavioral protocol for /sc:release-testing: put a chosen development commit on the staging branch through a pull request pinned to that commit, file one parent issue and one issue per catalogue test, run the tests and post their evidence, loop fixes (at most 2 cycles), then build the Release Candidate Record, ask the owner for go or no-go and post it for /sc:release."
allowed-tools: Read, Write, Edit, Bash, Skill
---

# /sc:release-testing protocol

The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>` and `--team <path>`. Running it is the owner's "promote now"; the one question before filing is who each issue is assigned to. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.

`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of Wave 0.

## Files of this skill

| Path (skill-relative) | Loaded or used |
|---|---|
| `refs/promote.md` | wave 1 and dropping a candidate: the six refusals of `check`, the run reactions, the drop commands, flow-back, where a fix's changelog line goes |
| `refs/run.md` | waves 2 to 4: who runs a row, evidence and grading, the rerun rule, the fix loop and its cap, waivers, the record, `check` |
| `templates/catalogue.md` | data: the rows (ids G01 to G18, C1, B1, U1 to U3, A1 to A6, P1, R1); wave 1 uses its row ids for the assignee table |
| `templates/parent-body.md` | template of the candidate parent issue body; never filled by hand |
| `templates/test-body.md` | template of the body of one test issue; never filled by hand |
| `templates/record.md` | template of the Release Candidate Record; never filled by hand |
| `templates/result.md` | wave 4: the fixed shape of the result block |
| `scripts/promote.sh` | wave 1 and wave 3: `check`, `run`, `merge` |
| `scripts/file-tests.sh` | wave 1 and wave 2: `propose`, `open`, `rows` |
| `scripts/record.sh` | waves 2 to 4: `result`, `build`, `post`, `check` |
| `scripts/common.sh` | the helpers the three scripts share (flags, refusals, origin, the row expansion); each script loads it from its own folder, nothing runs it by hand |

## Repository and GitHub call rules

- `<R>` is the owner/repo in the URL of `origin`, and nothing else is consulted: not `gh repo set-default`, not the fork-parent default. Every `gh` call carries `--repo <R>`; a `gh api` path is `user` or starts with `repos/<R>/`. Nothing is pushed to, fetched from or opened against any repo other than `origin`, and the upstream is never touched.
- This session merges nothing by hand and approves no pull request: merges go through `promote.sh run` and `promote.sh merge`, with no bypass of any rule. A reviewer or the owner approves or merges by hand.
- Every pull request is opened with `/sc:pr-submit --monitor 3`; the promotion pull request adds `--frozen-head`, because its head must stay exactly `X`. Post results only with `record.sh result`; the one comment written by hand is the `WAIVE` comment of `refs/run.md`.
- Read-only, in the words of the script headers: propose is read-only; check changes no remote and no ref; build writes NOTHING on GitHub (reads only; it fetches origin into this checkout).
- A test row gets no trigger label, no `Approved` value and no Pipeline: the issue watcher must never claim it. Never write to the Coder repo, run a `human` row, or show or post a secret.
- Plain English, no em or en dashes. Questions to the owner are asked in plain chat, never with the pop-up tool.

## Waves

- **Wave 0, intake.** Run `git config -f .github/branch-roles.conf --get roles.<role>` for `development`, `staging` and `release`, then `gh auth status`, `command -v jq` and `git remote get-url origin`. A missing file or role key is STOP `E-NO-ROLE` (say what to add; never guess a branch name), a failing `gh auth status` is STOP `E-GH-AUTH`, a missing `jq` is STOP `E-NO-JQ`. A STOP does nothing else and ends with the result block, `status: stopped`. Only this wave runs the identity-file line; every script command below takes the three values as `ROLES`.
- **Wave 1, promote.** Load `refs/promote.md`. `C` is the owner's `--commit`, else the full sha of `origin/<development>` after `git fetch --no-tags origin`.
   - (a) `scripts/file-tests.sh propose --commit <C> [--team <file>] ROLES`
   - (b) Skip on `ASSIGNEES confirmed`. Otherwise ask the owner the ONE question: a table of group or row, proposed person and why, one line on where the proposals came from, and three answers (Yes: file as shown; Change: the owner names rows and people; Unassigned: a row with no person is filed unassigned and listed). Write the confirmed answer to a file of lines `parent <login>` and `<row> <login|->`.
   - (c) `scripts/file-tests.sh open [--commit <C>] [--assignees <file>] ROLES`. Pass `--commit` when the owner typed it, or when no `ASSIGNEES confirmed` line appeared; pass `--assignees` only when (b) was asked.
   - (d) `scripts/promote.sh run --parent <P> --commit <X> ROLES`, with `P` and `X` taken only from the last `PARENT <P> X=<X> state=new|open` line of (c).
- **Wave 2, file and run.** `scripts/file-tests.sh rows --parent <P> --commit <X> ROLES`. Then follow `refs/run.md`: run every `agent` and `live` row by its step file, post each result with `scripts/record.sh result --row <id> --file <file> --commit <sha> ROLES` (`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`), and list the open `human` rows in the result block.
- **Wave 3, fix loop.** A `FAIL` row (a Blocking finding) becomes a bug issue (`/sc:issue --create --mode bug`) and a fix pull request into the staging branch (`/sc:pr-submit --monitor 3 --base <staging>`). Merge it with `scripts/promote.sh merge --pr <n> ROLES`, then settle the bug issue with `/sc:closeout <fix PR> --issue <n>`. Rows rerun by the rule of `refs/run.md`; at most 2 fix cycles (3 passes), never a fourth pass.
- **Wave 4, record.** `scripts/record.sh build ROLES` (Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE: read its lines on each of the three). After the owner's answer: `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO only over `VERDICT PASS`; NO-GO is always allowed). Then follow the rows `POSTED record`, `RECORD ok` and `RECORD refuse` below. Before any drop of the candidate, when fixes were merged into staging, open the pull request from staging into development (flow-back in `refs/promote.md`).

## Reactions to a script line

Run the command, then look at its lines. Each row is a command to this session, never a claim about the script.

| On the line | Do |
|---|---|
| `REFUSE <token>` | Stop: show the advice in plain words, `status: stopped`, the token in `stop`. On `candidate_open P=<P> X=<X>` tell the owner that parent `<P>` holds `<X>`: to resume it, run the same script again with `--commit <X>`, or drop it (`refs/promote.md`). On `assignee_refused` ask the owner again, naming only the logins of the line, rewrite the file and rerun `open` |
| `ASSIGNEES confirmed` | Ask no question; run `open` with no `--assignees` |
| `TEAM ok` | Use the `ASSIGN` lines as the table: write `none` as `-`, and give the `parent` line a login (ask the owner when its line says `none`) |
| `TEAM missing` or `TEAM invalid` | Ask the owner to name a person for each group, or one person for all, and offer the `COLLAB` logins; write one line per row id of `templates/catalogue.md`, and a `parent <login>` line that names a person (the parent line is never `-`) |
| `UNSET` or `orphan` | Stop: report every such line; rerun only after a person has fixed it |
| `NEXT open_pr` | Run the `/sc:pr-submit` line that follows it (its `--worktree` value is the temporary checkout, so stay where you are), then run (d) again. Under `--worktree` pr-submit skips graph context and the oversized-PR fallback review, so row R1 covers neither |
| `WAITING needs_approval` | Name the pull request to the owner (a person approves or merges it by hand), then run the same command again |
| `PROMOTED` | Go to Wave 2 |
| `ROWS` | When `orphan` or `unset` is not 0, stop as for `UNSET`; otherwise run the rows |
| `ESCALATE` | Stop the loop and show the open Blocking findings: the owner drops the candidate (`refs/promote.md`) or waives non-safety rows one by one (`refs/run.md`) |
| `QUESTION follow_up:` | Ask the owner once the follow-up question of `refs/run.md`, before go or no-go; ask it on no other line |
| `VERDICT` | Show the record in plain words, every Blocking, waived and Medium item first; ask the owner for go or no-go in chat, on every `VERDICT` |
| `POSTED record` | Run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>`; `<40-hex>` is the commit that ends that line (on `already_final record`, its `commit=` value) |
| `RECORD ok` | `record_check` is that line; `next` is `/sc:release X.Y.Z` with its `version=` value |
| `RECORD refuse` | `next` is `none`; say its `why=` value in plain words |

## Return contract

Print the block of `templates/result.md` last, also after a stop; every key stays, none is added, and `next` is the last. `status` is `complete` when a record was posted and `check` ran, `partial` when the run waits on a person (approval, open `human` rows, the owner's answer, `ESCALATE`), `stopped` when a STOP code or a refusal ended it (the code or token goes in `stop`, else `none`). `record_check` is the line of `record.sh check` (`RECORD ok` or `RECORD refuse`) or `not_run`. `next` is `/sc:release X.Y.Z` only after a line `RECORD ok`, otherwise `none`.

## Error handling

| Scenario | Behavior |
|---|---|
| Identity file or role key missing | STOP `E-NO-ROLE` (Wave 0); say what to add; nothing else is done |
| `gh auth status` fails | STOP `E-GH-AUTH`; it runs before any other `gh` call (the role lookups of Wave 0 come first) |
| `jq` missing | STOP `E-NO-JQ` |
| A `REFUSE <token>` line | Not a STOP code: end the wave as the table above says; do nothing by hand |
| Generic tokens | `gh_failed`, `no_origin`, `upstream_origin`, `git_old` |
| Tokens of the rows and the record | `candidate_open`, `no_assignees`, `assignee_refused`, `no_parent`, `no_steps`, `bad_catalogue`, `too_many_rows`, `bad_form`, `safety_floor`, `stale_head`, `secret_found`, `scan_failed`, `pass_cap`, `no_row`, `not_pass`, `no_staging` |
| Tokens of the promotion | `refs/promote.md` |
| `RECORD refuse why=<token>` | `next` is `none`; the tokens are `none`, `head_moved`, `not_go` and `unreadable` |
| `secret_found` | The scan is best effort, not proof. Never copy an environment value or a token into an evidence file; look at the file once before posting: a secret on a public issue cannot be taken back |

## Will Do

- Resolve `<R>` from `origin` only, and pass the three role values to every script.
- Read GitHub before every write; rerun safely after an interruption.
- Ask the owner who each issue is assigned to, once, and go or no-go once.
- Run the `agent` and `live` rows, grade each finding by its consequence, post each result with its commands and exit codes.
- Print the result block last, also after a stop.

## Will Not Do

- Merge anything by hand, approve a pull request, bypass a rule, or push anywhere but `origin`.
- Type a branch name, or use the identity file anywhere but Wave 0.
- Run a `human` row, waive a `safety` row, waive any row without the owner's own quoted words, or record a `PASS` over an open Blocking finding.
- Type the verdict, edit a posted record, or post GO over a `FAIL` verdict.
- Set the watcher's trigger label, `Approved` or Pipeline on a test issue.
- Start a fourth pass on one candidate, or write to the Coder repo.
- Show or post a secret.
