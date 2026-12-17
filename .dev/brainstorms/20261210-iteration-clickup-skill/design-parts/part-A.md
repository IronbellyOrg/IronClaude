## 1. The skill in plain English

**First lines of the assembled file.** The assembly puts this block above section 1 in place of this paragraph; the Grounding line after it stays at the top of section 1 (the design check script, `design-checks/check_design_vs_requirements.py`, requires the first line `Status: complete` and a line that starts `Grounding:`).

```text
Status: complete

Review state: written in four parts at the same time on 11 December 2026 and assembled; no review has judged it yet.

# Design: the IronClaude iteration ClickUp skill (`/sc:iteration-clickup`)

Written 11 December 2026 for `.dev/brainstorms/20261210-iteration-clickup-skill/`. Design only: nothing is built, installed, committed, pushed, written to GitHub or sent to ClickUp. Times are UTC unless a line says otherwise.

How this design was made: the owner's seed brief (`seed-brief.md`, eight questions), a brainstorm in which three drafts by three models (opus as architect, sonnet as analyzer, haiku as backend) were debated, scored and merged, a probe for hidden faults whose one HIGH finding (INV-001: duplicate safety rested on a state folder that may be empty) was cleared by amendment R-INV-001 (`brainstorm/nested/adversarial-1/adversarial/invariant-resolution.md`), and a re-scan of the merge (`merge-rescan.md` and `merge-fix-log.md` beside it). The result is `brainstorm/merged-requirements.md` (called REQ). This design takes REQ's decisions, restates every rule a builder needs so that it stands alone (REQ is a brainstorm record), checks every name, path and line against the files, and says where it departs from REQ (section 2).

How to read it: sections 1 to 5 say what the skill is, how it is called and what it keeps on disk. Sections 6 to 9 give its steps, its duplicate safety, the rollover review and hand-made tasks. Sections 10 to 13 give approvals, failures, the planning skill's call and the config. Sections 14 to 16 give the scripts, the text worker and the tests. Section 17 shows how it follows the IronClaude skill rules, section 18 the build order and section 19 the open questions, risks and non-goals.
```

Grounding: index_state: fresh; checked_at 2026-12-11T01:24:42Z; tools: codegraph_status, codegraph_search, codegraph_node (symbols only); every file:line cited was read.

**What it does.** It takes one approved iteration plan made by the planning skill `/sc:iteration-plan` (design `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, revision 3e, called PLAN-DESIGN) and turns it into ClickUp items of the fixed two-level shape of PLAN-DESIGN section 11.3: one feature item per feature, one task item per person and feature, one assignee per task item, time logged on the task item, one due date for the whole iteration. In the same run it reviews the previous iteration's ClickUp items against the new plan and GitHub: for each story it decides by fixed rules whether it is done, cancelled, rolled over to the same or another person, dropped, newly planned or handled some other way, and it proposes to close, comment on, or (only on the approver's ruling) reassign each old item. It lists every task that people made by hand. Everything goes first into a plain-English preview; nothing is written to ClickUp until the approver answers with an exact line, and every write is read back. A write-ahead journal per iteration, kept in a folder the whole team shares, makes a half-finished push resumable without creating anything twice.

**Who runs it.** A person; a coordinator session that carries the person's quoted words under `~/.claude/WORKER-CONTRACT.md` WC-3 clause (c) (line 60, "A person's confirmation"); or the planning skill's wave 13, which calls it through the Skill tool inside the person's own planning session with `--plan-run` and `--iteration` only (PLAN-DESIGN line 752). Never a worker (section 3).

**What it never does.** Delete a ClickUp task, comment, list or time entry (the transport has no DELETE method and no time-entry path); write to ClickUp during a `--plan-run` start, or under `--resume` before the matching approval line is recorded; change a hand-made task without a named approval; write to GitHub, commit, push or open a pull request; print, log, store or put `CLICKUP_API_TOKEN` in a prompt; create a ClickUp list, status, tag, custom field or option; touch any list but the target list and the lists the team's mapping files name; move or re-parent an item; call Orca; write inside the planning run folder except its one file `<planning run dir>/clickup/return-contract.yaml`; resend a create whose outcome is unknown, except after the approver's `recreate` ruling.

**The run in one paragraph.** S0 intake checks the flags, the team file, the planning run and the shared state folder, and makes the run folder; S1 read lists every task of the target list and of every list a mapping names, and reads GitHub; S2 derive builds the wanted items, reconciles them with the journal and live ClickUp, decides every story's rollover outcome and lists hand-made tasks; S3 texts has one guarded worker write two short fields per item, which scripts then check; S4 preview writes the owner's files and the three approval codes; S5 approve records an exact approval line; S6 push creates the approved items; S7 rollover writes the approved changes to existing items; S8 hand-made applies only the named hand-made actions; S9 finish scans for duplicates, writes the receipt and prints the result block. A `--plan-run` start runs S0 to S4 and S9 and writes nothing to ClickUp; only `--resume` reaches S5 to S8. Section 6 gives every step's files and checks.

**Why it is built from a journal, rules and checks.** Iterations 3 and 4 were pushed by throwaway scripts (`/tmp/it4-clickup-build.py` and `/tmp/it4-clickup-push.py`, read on 11 December 2026). Iteration 4 was pushed by hand on 10 December 2026 as 5 feature items and 12 task items, 17 in all (ids `1dfj1yrzvp2` and following, list `901715162567`, receipt `ironclaude-iteration-4-20261210-push-receipt.json`). Each rule of this design answers one defect seen there:

| # | Defect seen | Evidence (read) | Rule that removes it |
|---|---|---|---|
| RC1 | A half-finished push cannot be resumed: the script refuses when its receipt exists and writes the receipt in a `finally` block | `/tmp/it4-clickup-push.py` lines 10 and 11, 35 to 37 | a write-ahead journal per iteration under a shared `state_root`; the mapping and the receipt are rebuilt from it; a re-run resumes (sections 5 and 7) |
| RC2 | A lost answer after a successful create gives a duplicate on re-run, unseen | same script line 23: `urlopen` with no timeout, no 429 handling, no lookup | a create without a 2xx and an id is `unknown`, never resent by itself, and settled by the item's recovery line (section 7) |
| RC3 | Facts typed into code: user ids, list, field and option ids, due time, the theme-to-feature regex | `/tmp/it4-clickup-build.py` lines 8 to 12 and 99 to 104; push script lines 8 and 17 | one team file; no literal in the skill or its scripts (section 13) |
| RC4 | The Iteration 3 receipt keeps bare issue numbers and no repository | `ironclaude-iteration-3-20261128-push-receipt.json` lines 19 and 28 | every story is `Owner/Repo#N`; a bare number gets a repository only from a receipt import's `default_repo` (section 7) |
| RC5 | One person is named several ways (`Leandro Machado` and `Leandro`, `William Surmak` and `swill-ib`) | the receipts against the `owner` values of both `stories.json` files | people are compared by ClickUp user id and planning person id, never by name (section 8) |
| RC6 | One list holds both iterations and other work, and its name "Sprint 4 (7/13 - 7/31)" does not match the 20 December due date | line 2 of both receipts; `target.list_name` of `ironclaude-iteration-4-20261210-preview.json` | the list is bound by id and folder; the preview prints id, name and due date side by side; "hand-made" is judged against every mapping of the team (sections 9 and 10) |
| RC7 | Text was typed by hand per item and nothing checks it | build script lines 19 to 93 | one shell-less guarded worker fills two fields per item; scripts write the rest and check the worker's text (section 15) |

**Will** (these bullets are the command's Will bullets and the skill's Will Do bullets, word for word, section 3):

- Read one approved planning run, the previous iteration's records and live ClickUp and GitHub, and write a plain-English preview of every item to create, every old item to close, comment on or reassign, and every hand-made task it can see.
- Write to ClickUp only under `--resume`, only what the approver's exact line for that part approved, and read every write back.
- Record each write in the iteration's journal under the team's shared `state_root` before sending it, so a half-finished push resumes without creating anything twice.
- Refuse every create while a task in ClickUp looks like one of its items but no mapping or imported receipt holds it.
- Close an old item only by a verified comment that states each story's outcome, then the closed status.
- Write one return contract in the planning run folder on every `--plan-run` start, and print one result block at the end of every run.

**Will not** (the command's Will Not bullets and the skill's Will Not Do bullets, word for word):

- Delete anything in ClickUp, or touch logged time.
- Write to ClickUp during a `--plan-run` start, or before the matching approval line is recorded.
- Change a hand-made task without a named approval, or remove an assignee another tool added.
- Create a ClickUp list, status, tag, custom field or option, or move or re-parent an item.
- Write to GitHub, commit, push, open a pull request or call Orca.
- Print, log, store or put the ClickUp token in a prompt.
- Write inside the planning run folder except its one return contract, or inside any checkout.
- Resend a create whose outcome is unknown, except after the approver's `recreate` ruling.
- Run as a worker.

## 2. Decisions taken

Each decision below is binding on the build. The last column names the question it closes: one of the eight questions of the owner's seed brief (`seed-brief.md`, "What the design must answer", mapped in section 19), a precondition of PLAN-DESIGN Q21 (the owner's four conditions for a ClickUp push: (a) a preview the owner approves, (b) a separate push line, (c) a receipt after the push, (d) a re-run creates nothing already there), or none. Where the owner's yes is still needed, section 19 asks it.

| # | Decision | Why | Question it closes |
|---|---|---|---|
| D1 | Name: command `/sc:iteration-clickup` (file `src/superclaude/commands/iteration-clickup.md`), protocol skill `sc-iteration-clickup-protocol` (frontmatter `name: sc:iteration-clickup-protocol`) | It pairs with `/sc:iteration-plan` (PLAN-DESIGN D1), equals the default of the planning config field `clickup_skill` (PLAN-DESIGN line 225), and names the one outside system it writes. No command or skill whose name holds "iter" exists in `src/superclaude/commands/` or `src/superclaude/skills/` (listed 11 December 2026). Rejected: `iteration-sync` (does not say where to), `iteration-tracker` (promises a second tracker) | seed brief, the ask ("the design may change the name"): kept |
| D2 | One thin command and one protocol skill: a router `SKILL.md` of at most 127 lines, one ref per step group of at most 60 lines, one standard-library driver `scripts/iterclick.py` with modules in `scripts/lib/`, run as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> --run <run dir>` (installed copy first, project copy second) | The pattern of PLAN-DESIGN D13 and of `sc-issue-protocol` (`SKILL.md` line 102, read); `sc-closeout-protocol/SKILL.md` is a working router of 127 lines (counted) | seed brief question 1 |
| D3 | Nested call by parameter: the planning skill's wave 13 calls `/sc:<clickup_skill>` through the Skill tool with `--plan-run <dir> --iteration <id>` only (`none` calls nothing), and reads back only `<planning run dir>/clickup/return-contract.yaml`. That call is a `--plan-run` start like any other: it never writes ClickUp and never waits inside the planning run | PLAN-DESIGN line 225 (the field), line 93 (`Skill` in its tools, for this one call; the owner accepted it, with a planning-side test that fails on any other `Skill` call), line 157 (wave 13) and lines 749 to 758 (the call) | seed brief question 7 |
| D4 | The call comes before the planning record flips: wave 13 calls once waves 0 to 12 ended and before `status --final` writes `Status: complete`. The intake test (section 6) checks the wave end records and the plan approval, never the record's first line | PLAN-DESIGN line 751: the record's first line still flips last; closing the planning record before the call would break that | seed brief question 7 |
| D5 | A ClickUp wait is one planning escalation: when this skill waits on the owner, the planning run gets one `escalations` entry and its outcome is `partial`; when the call is skipped or fails, the planning run records one "not called" line and nothing else changes | PLAN-DESIGN lines 754 and 755; the owner accepted the `partial` outcome | seed brief question 7 |
| D6 | A shared state root and a write-ahead journal: `state_root` is a required team-file path with no default, outside every checkout, reached by every writer of the team. Per iteration, `journal.jsonl` (append-only, each `intent` flushed before its call) is the truth and `mapping.json` a view rebuilt from it; one `writer.lock` serializes the team's writers | RC1 and RC2 (section 1); a per-home default would look empty after a workspace rebuild resets the home folder (PLAN-DESIGN DV8, line 67) | seed brief question 2; PLAN-DESIGN Q21 (c), (d) |
| D7 | Duplicate safety never rests on a state folder that may be empty (amendment R-INV-001): before any create, the complete listing of the search scope is searched for this team's recovery line and for each planned name under its planned parent, and any match that no mapping and no imported receipt holds refuses the whole push (`E-CLK-UNMAPPED-MATCH`); `test_inv001_fresh_state_root.py` pins it | An empty, lost or copied `state_root` would otherwise read as "nothing created yet" and every item would be created again | seed brief question 2; PLAN-DESIGN Q21 (d) |
| D8 | No DELETE and no time path: the transport's method set is `GET`, `POST` and `PUT`; a `DELETE` or a time-entry path raises before any socket opens; each write step hands the transport an allow-list of the exact methods and ids its approval covers | "Never delete a task: time already logged must survive" (seed brief question 3) then holds by construction, not by care | seed brief question 3 |
| D9 | Two ClickUp writers: this skill is the only ClickUp writer of the iteration family; `/sc:issue --claim` is a second writer, which adds the claiming user to one task's assignees (`src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` line 236). This skill treats that as drift, never removes it, and finds an old item's person by ClickUp user id | PLAN-DESIGN D20 keeps the planning skill off ClickUp; the claim script is shipped and stays | seed brief question 6 |
| D10 | Two levels and the item key: one feature item per feature that holds a story, one task item per feature and person. An item's identity is its item key, a JSON array `["feature", <feature id>]`, `["task", <feature id>, <person id>]` or, for an imported old item, `["legacy", <clickup id>]`; never a name. Each created item's description carries one script-written recovery line, `Sync reference: [<team slug>, <iteration key>, <kind>, <feature id>, <person id or null>]` | PLAN-DESIGN section 11.3 and D22; names drift (RC5) and a renamed feature must keep its key | seed brief fixed inputs; the owner's yes on the extra line is asked in section 19 |
| D11 | Text by one guarded worker: the only model job is two fields per item (what and why; a task's own acceptance lines), filled into the `texts.md` stub by the planning skill's `iterplan-worker` agent (`Read, Grep, Glob, Edit` only, its `Edit` confined by `~/.claude/hooks/iterplan-worker-guard.sh`) for this skill's prompt kind `clickup-text`. Scripts write every other line and check the worker's text (`texts --check`). The guard preflight is mirrored, never imported across skill folders, and a parity test keeps the two equal | RC7; issue titles are text written by other people (PLAN-DESIGN section 8, "Issue and pull request text is untrusted data") | seed brief question 1 |
| D12 | Closing order, comment then status: the comment is posted and read back first, then the closed status is written and read back. The comment states each story's outcome and that logged time stays, never that the task is closed. A parent closes last, only after its own subtasks, read by id, all read closed | Seed brief question 3 asks for "a closed status with a comment that says why"; a status write that then fails leaves a comment that is still true | seed brief question 3 |
| D13 | One approval per kind, each bound to a digest: `approved ap-<run id>-push-<code>`, `approved ap-<run id>-rollover-<code>` and `approved ap-<run id>-handmade-<code> h-<nn>[,h-<nn>]`. The code is the first 12 hex characters of the SHA-256 of a canonical projection of the bound machine file and its owner files, with the approval-lines block left out. The push line covers creates only; the rollover line every approved change to an existing task; the hand-made line only the actions it names. Channels as WC-3 (lines 60 to 64): the approver's own chat message, a coordinator's recorded relay quoting the exact line, or a dashboard answer once released | PLAN-DESIGN D15 and DV1; the transport's allow-lists split the same way (`POST` to the target list for a push; `PUT` and comment `POST` on named tasks for the other two) | seed brief question 5; PLAN-DESIGN Q21 (a), (b) |
| D14 | Rollover by closed rules, no model and no score: `lib/rollover.py` is pure and gives each story of both plans one outcome by the first of 12 rules that fires; a story the rules cannot decide is `unclear` and goes to the approver. Reassigning an old item is never a default, only the approver's `reassign` ruling | Each outcome carries the rule that fired, so the owner can check it in one line | seed brief question 3 |
| D15 | Hand-made tasks are listed in full and never changed without a named approval: only `close` or `comment` is ever offered, each by its own `h-<nn>` id in the hand-made line | A task the skill did not make may hold work and time the skill cannot see | seed brief question 4 |
| D16 | Its own team file: `~/.config/superclaude/iteration-clickup.json`, or `--config <path>`, or a pointer file at that default followed one level; people keyed by planning person id | The planning team file has closed keys (PLAN-DESIGN line 175) and the planning skill reads no ClickUp facts; the pointer exists for the reason of PLAN-DESIGN DV8 | seed brief question 7 (the planning skill passes no ClickUp fact) |
| D17 | Never a worker: on the never-as-worker list (`~/.claude/WORKER-CONTRACT.md` line 24), with no `--unattended` mode and no `## Unattended mode` section; started as a worker it stops with `E-CLK-NOT-A-PERSON-SESSION` and prints no block | Every write needs the approver's exact line by a WC-3 channel. The planning skill's call is not a worker run: it is made through the Skill tool inside the person's own session, which the brief guard never checks (line 22) | none |
| D18 | The session reads no owner file: it relays the paths of `preview.md`, `rollover.md` and `handmade.md` and reads only the driver's one-line outputs; its `allowed-tools` are `Read`, `Bash` limited to the driver, `Task` and `Agent` (section 4) | The session has Bash and `CLICKUP_API_TOKEN` in its environment, so it is the one place an instruction hidden in an issue title could reach the token | none |
| D19 | Build in increments, reads before writes: C-0 records the ClickUp API facts, C-1 is read only, C-2 adds creates, C-3 closes and comments, C-4 the nested call and same-iteration updates (section 18) | Most ClickUp calls beyond a create and `assignees.add` are UNVERIFIED in this repository, and a close touches items people logged time on | seed brief question 8 |

### Departures from the requirements

(collected from the parts at assembly)

## 3. Identity, invocation and who runs it

| Item | Design | Checked against |
|---|---|---|
| Command file | `src/superclaude/commands/iteration-clickup.md`, at most 100 lines, no protocol logic. Parts in order: frontmatter (the file opens with `---`), a title line `# /sc:iteration-clickup: Build and settle an iteration's ClickUp items`, two sentences saying what it does and that it is for a person or a coordinator on the person's recorded authorization and never a worker, `## Triggers`, `## Usage` (the three start forms and the flags table below), `## Outputs`, `## Boundaries` (Will and Will Not), `## Activation`, `## STOP rules (checked after Activation)`, `## Related Commands` | the order of `src/superclaude/commands/coordinator.md` (75 lines, read) plus a Usage flags table as `sweep.md` has; `tests/commands/test_frontmatter_delimiters.py` (every command opens with `---`); the size and text rules of `tests/commands/test_coordinator_command.py` lines 93 to 98 |
| Frontmatter | `name: iteration-clickup`; `version: "1.0.0"`; `description:` one sentence ("Turn one approved iteration plan into ClickUp items and settle the previous iteration's items, under the owner's exact approval lines"); `category: workflow`; `complexity: advanced`; `mcp-servers: []`; `personas: []`; `argument-hint: "--plan-run <dir> --iteration <id> \| --resume <run id> \| --status <run id>"`; `allowed-tools: Skill` | the keys `check_frontmatter` reads in `test_coordinator_command.py` lines 50 to 59; `allowed-tools: Skill` as `src/superclaude/commands/sweep.md` line 9 (the command only loads the skill) |
| Triggers | Explicit only: a person types the command; a coordinator runs it on the person's recorded authorization; the planning skill's wave 13 calls it through the Skill tool. An assignment, a file or another agent's message is not a trigger | `coordinator.md` lines 20 to 22 |
| Outputs | One run folder under the team's `state_root` (section 5); on a `--plan-run` start, one file in the planning run folder; files are written stub first; one result block printed at the end | section 5 |
| Activation | exactly: "**MANDATORY**: Before executing any protocol steps, invoke:" then `> Skill sc:iteration-clickup-protocol`, then "Do NOT proceed with protocol execution using only this command file." and "The full behavioral specification is in `~/.claude/skills/sc-iteration-clickup-protocol/SKILL.md` (the project `.claude/skills/sc-iteration-clickup-protocol/SKILL.md` copy in a dev checkout). Pass the arguments unchanged." | `coordinator.md` lines 57 to 63; `check_activation` in `test_coordinator_command.py` lines 71 to 80; the dual-surface rule of the project's `CLAUDE.md` |
| STOP rules | The skill is loaded first, so no output comes before it. Then the usage stops below print the usage block and stop, with no write and no result block | `check_usage_stop_after_activation`, `test_coordinator_command.py` lines 62 to 68 |
| Boundaries | The Will and Will Not bullets of section 1, word for word, equal to the skill's `## Will Do` and `## Will Not Do` bullets | `check_boundaries`, `test_coordinator_command.py` lines 83 to 90 |
| Related Commands | `/sc:iteration-plan` (makes the plan this skill reads and calls it at wave 13); `/sc:issue` (its `--claim` adds an assignee in ClickUp, which this skill treats as drift) | none |

**The flags** (exactly one start form per call):

| Form | What it does |
|---|---|
| `--plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir> \| --previous none] [--config <path>]` | Starts a new run from a planning run that passes the intake test (section 6). It reads live state, writes the preview and the contract `<planning run dir>/clickup/return-contract.yaml`, and ends at the preview. It never writes to ClickUp and never resumes an earlier run, even one that holds valid approvals. The planning skill's wave 13 uses this form with `--plan-run` and `--iteration` only. The one ruling a `--plan-run` start accepts is `iteration-key <iteration id> <key>`, given in the same message by a channel of section 10; S0 records it in `iterations.jsonl` under `writer.lock`, with the quoted words, before it computes the key |
| `--resume <run id> [--config <path>] [--refresh] [--take-over]` | Continues a run at its first unfinished or stale step; an approval line or a ruling given in the same message is recorded first (S5). The only form that writes to ClickUp. `--refresh` takes fresh live snapshots and builds a new preview generation (new codes) before anything else. `--take-over` takes the run's `run.lock` and the team's `writer.lock` from a session that ended without releasing them, recorded in `record.md` with the person's quoted words |
| `--status <run id> [--config <path>]` | Read only toward ClickUp and GitHub: rereads live state, writes `status/<stamp>.md`, prints the result block |

`--config` names the team file; on `--resume` and `--status` it must name the team file the run started with when that was not the default file, because those forms read only its `state_root` to find the run folder and then use the run's own `config.lock.json`. S0 records the team file's path and SHA-256 in `facts.json`; a team file whose `state_root` holds no run folder of that id gives `E-CLK-RUN-NOT-FOUND`. `--previous` names the previous iteration's published handoff folder, or says there is none; without it the previous iteration is found in the team's index `iterations.jsonl`. Receipts made by hand are imported through the team file's `receipt_imports`, not by a flag.

**Usage stops** (print the usage block, stop, write nothing, print no result block): any flag not in the table (including `--unattended`, `--import-receipt`, `--default-repo`, `--due`, `--list`, `--caller` and `--output-dir`); no start form or two of them; `--plan-run` without `--iteration`, or `--iteration` or `--previous` without `--plan-run`; `--refresh` or `--take-over` without `--resume`; a relative `--plan-run` or `--previous` path. There is no nested-mode flag and no step flag: `--resume` recomputes where to start from recorded hashes (PLAN-DESIGN D2, D17). This is the usage stop PLAN-DESIGN section 3 copies from `coordinator.md` (line 67).

**The shared skill parameter.** The planning team file carries `clickup_skill` (PLAN-DESIGN section 6, line 225): a string, default `iteration-clickup`, `none` or `^[a-z][a-z0-9-]{0,63}$`; a change to it with `--amend-config` marks only wave 13 stale (line 233). Unless it is `none`, the planning session checks that `~/.claude/commands/sc/<value>.md` exists, else `.claude/commands/sc/<value>.md`, and calls `/sc:<value>` with the Skill tool (line 752), passing exactly `--plan-run <absolute planning run dir> --iteration <iteration id from facts.json>`. So this skill's command file must be named `iteration-clickup.md`, the default value. The planning skill's steps never name `iteration-clickup`; only the config value does. Section 12 gives the whole call and what the planning skill reads back.

**Who may run it.**

| Caller | Allowed | How |
|---|---|---|
| A person in their own session | yes, every form | types the command; answers each wait with an exact line in the same session or later |
| A coordinator session | yes, on the person's recorded authorization | it may start and resume runs; every approval and ruling still needs the approver's exact words by a WC-3 channel, relayed under clause (c) with the coordinator's name (section 10) |
| The planning skill's wave 13 | yes, `--plan-run` start only | through the Skill tool inside the person's planning session (PLAN-DESIGN line 752); "a command invoked by another command, through the Skill tool or the Agent tool, is never checked" by the brief guard (`~/.claude/WORKER-CONTRACT.md` line 22) |
| An Orca worker | never | the brief guard refuses it before it runs (case 3, line 20); a session whose prompt carries a live Orca preamble with Task and Dispatch IDs (a "worker run", line 11) that reaches the skill stops at once with `E-CLK-NOT-A-PERSON-SESSION`, writes nothing and prints no block |

`/sc:iteration-clickup` joins the never-as-worker list of `~/.claude/WORKER-CONTRACT.md` line 24 (source `src/superclaude/core/WORKER-CONTRACT.md` line 24, read) and the tuple `NEVER_AS_WORKER` of `tests/skills/test_worker_contract.py` (line 978), as PLAN-DESIGN D3 adds `/sc:iteration-plan`. It has no `--unattended` mode and no `## Unattended mode` section.

**Waits and how a message ends.** Three things wait on a person, each named in `data/error-codes.json` or the preview: the approval of a preview part (outcome `awaiting-approval`), an ambiguity the reconcile cannot settle (`E-CLK-AMBIGUOUS`, exit 5, under `--resume`), and a second key for one iteration (`E-CLK-ITERATION-KEY`, exit 5). In a person's or a coordinator's session the result block is printed and the message then ends with one line that starts exactly `DECISION NEEDED:`, naming the file to read (`preview.md`, or the record) and the exact command to send with the answer (WC-20 of `~/.claude/WORKER-CONTRACT.md`, line 73). The router writes the `DECISION NEEDED:` instruction in the same block as each wait, because `tests/skills/test_turn_end_marker.py` fails a pause phrase with no marker within the next 8 non-blank lines (`WINDOW_AFTER`, line 26). When the skill was invoked through the Skill tool from the planning skill's wave 13, it prints the result block and returns to that step with no `DECISION NEEDED:` line: the wait travels in the contract, and the planning run turns it into one `escalations` entry (section 12). Every stop prints the result block, except a usage stop and `E-CLK-NOT-A-PERSON-SESSION`.

**The result block of the command**, printed at the end of every run (rendered from `templates/build/result.md`; on a `--plan-run` start the same values, plus the worker fields of `~/.claude/WORKER-CONTRACT.md` WC-4 line 34, are written to the contract file; section 12 gives the outcome table and the meaning of each value):

```yaml
iteration_clickup_return:
  run: <run id or null>
  step: <last step whose end check held, S0 to S9, or null>
  outcome: awaiting-approval      # awaiting-approval | complete | partial | skipped | stopped
  preview: <absolute preview.md or null>
  codes: {push: <12 hex or null>, rollover: <12 hex or null>, handmade: <12 hex or null>}
  counts: {create: 0, unchanged: 0, close: 0, comment: 0, reassign: 0, leave: 0, handmade: 0, unknown: 0}
  waits: ["preview approval"]     # closed list: preview approval | push approval | rollover approval | hand-made approval
  escalations: ["<one sentence per item that waits on a person>"]
  stop: <E-CLK code or null>
  next: "/sc:iteration-clickup --resume <run id> (read <preview path> first)"
```

The block never names the agent or the model and never holds the token.

## 4. Layout of the skill

Nothing below exists yet. A search of `src/superclaude/commands/`, `src/superclaude/skills/`, `src/superclaude/agents/` and `~/.claude/agents/` on 11 December 2026 found no file whose name holds `iteration` or `iterplan`; the planning skill and its `iterplan-worker` agent are also unbuilt (PLAN-DESIGN increment I-1).

```text
src/superclaude/commands/iteration-clickup.md      thin command, at most 100 lines (section 3)
src/superclaude/skills/sc-iteration-clickup-protocol/
  SKILL.md                     router, at most 127 lines
  refs/                        one ref per step group, at most 60 lines each, read only when its step starts
    intake.md  import.md  read.md  derive.md  rollover.md  handmade.md  texts.md
    preview.md  approve.md  apply.md  return-contract.md  errors.md  files.md
  scripts/
    iterclick.py               the one driver; one verb per mechanical step (section 14)
    lib/                       clickup_api.py  gh_read.py  inputs.py  journal.py  rollover.py
                               texts.py  approvals.py  config.py  state.py
  templates/                   class A stubs: record.md  texts.md
    prompts/                   class P: prompt-clickup-text.md
    build/                     class B: preview.md  rollover.md  handmade.md  close-comment.md
                               parent-close-comment.md  receipt.json  result.md  status.md
  data/                        vocabulary.json  jargon.json  error-codes.json  api-surface.json
docs/designs/sc-iteration-clickup.md               this design, after review
tests/commands/test_iteration_clickup_command.py
tests/skills/test_iteration_clickup_protocol.py
tests/skills/test_iteration_clickup_return_contract.py
tests/skills/iteration_clickup/                    one test file per library module, plus the cross-cutting tests (section 16)
```

Not added: no agent file (the text worker is the planning skill's `iterplan-worker`, D11), no hook script (its guard is the planning skill's `iterplan-worker-guard.sh`), no package under `src/superclaude/cli/` (package code is not installed with a skill, and nothing here is shared with a second skill), no tracker interface (there is one tracker; a generic board layer, a second tracker and a sync daemon are skipped on purpose). Whether a copy goes into the plugin folder `plugins/superclaude/` is settled at registration (section 16).

**Size limits.** The command at most 100 lines (as `test_coordinator_command.py` line 94 holds the coordinator's); `SKILL.md` at most 127 lines (`sc-closeout-protocol/SKILL.md` is 127, counted; the coordinator test caps a router below 200, `MAX_SKILL_LINES`, `tests/skills/test_coordinator_protocol.py` line 30); every ref at most 60 lines (the coordinator test's cap for a built ref, `MAX_BUILT_REF_LINES`, line 29); the team file at most 64 KB (section 13). Long closed tables live in `data/`, so a ref stays short. Every count here is UNVERIFIED until the files exist; the first build reports the real line counts, and `test_iteration_clickup_protocol.py` enforces them.

**`allowed-tools`.**

| File | Tools | Why each, and why nothing more |
|---|---|---|
| command `iteration-clickup.md` | `Skill` | its only job is to load `sc:iteration-clickup-protocol` (as `sweep.md` line 9) |
| skill `SKILL.md` | `Read`, `Bash(uv run --no-project python *)`, `Task`, `Agent` | `Read`: the router reads one ref when its step starts. `Bash`, limited to that form: the session runs only driver verbs and reads their one-line `ITERCLICK` outputs, counts and paths. `Task` and `Agent`: the one tool that starts the `iterplan-worker` for the texts step, under the name the installed Claude Code accepts (both names are listed, as `sc-workflow-protocol/SKILL.md` line 4 lists both; PLAN-DESIGN line 93 notes the rename). No `Write` and no `Edit`: every file is written by a driver verb, and the worker fills its stub with its own `Edit`. No `Skill`: this skill calls no other skill. No `AskUserQuestion`: a wait ends with a `DECISION NEEDED:` line. No MCP tool, no `WebFetch`, no `Monitor` |

Whether a skill's `allowed-tools` limits the session's tools or only spares the permission prompt for the listed ones is UNVERIFIED (verify in the Claude Code skills documentation at build). The design rests on neither reading: the protective rules are that the session never reads an owner file (D18) and that the token is read only inside `lib/clickup_api.py`. A hook that limits the session's Bash to the driver's verbs while this skill runs is named and not built (section 18).

**The router** (`SKILL.md`) holds, in order: frontmatter (`name: sc:iteration-clickup-protocol`, the description, `allowed-tools` above); purpose in five lines; the rules (check first for a worker run and stop with `E-CLK-NOT-A-PERSON-SESSION`; run only driver verbs; read a ref only when its step starts; never Read `preview.md`, `rollover.md` or `handmade.md`, relay their paths; never print, store or pass the token; start the worker only after `texts --prepare` passed its preflight; every class A file is a stub before any content); a pointer to `refs/files.md`; the step table S0 to S9 (step, verb, ref, one line); the waits, each with its `DECISION NEEDED:` line in the same block; the 31 error codes by name only, several to a line; the result block's pointer to `refs/return-contract.md`; `## Will Do`; `## Will Not Do`. A rough count (frontmatter 5, purpose 5, rules 12, step table 13, waits 8, codes 6, result 3, Will Do 7, Will Not Do 10, blank lines about 15) gives about 84 lines. The 31 codes appear in three places, `SKILL.md`, `refs/errors.md` and `data/error-codes.json`, and a test compares them in both directions (PLAN-DESIGN rule R20).

**One ref per step group**, each read only when its step starts:

| Ref | Read at | Holds |
|---|---|---|
| `refs/intake.md` | S0 | the flag checks, the intake test, the state root and the iteration key, the previous-iteration lookup, the live checks of S0 (token user, list, writer, roster) |
| `refs/import.md` | S0, when a `receipt_imports` entry is not yet imported | how a hand-made receipt is imported: join by ClickUp id and issue set, `legacy` items, `default_repo`, `E-CLK-IMPORT-UNMATCHED` |
| `refs/read.md` | S1 | the search scope, paging to an empty page, direct reads of mapped ids, the GitHub reads |
| `refs/derive.md` | S2 | the wanted items, the reconcile and the unmapped-match check, the counts that must add up |
| `refs/rollover.md` | S2 (outcomes), S7 (writes) | the outcome rules, each old item's action, the closing order, `keep` and `reassign` |
| `refs/handmade.md` | S2 (finding), S8 (writes) | which tasks are hand-made and related, the two offered actions, the named approval |
| `refs/texts.md` | S3 | the prompt, the stub, the pointer file and preflight, starting the worker, `texts --check`, one replacement |
| `refs/preview.md` | S4 | the parts of `preview.md`, the codes, the wait |
| `refs/approve.md` | S5 | the three lines, the ruling kinds, the channels, how a line is recorded |
| `refs/apply.md` | S6, S7, S8 | the allow-list, the read, compare, intent, write and read-back order, the create order, what a resume does |
| `refs/return-contract.md` | S9 and every stop of a `--plan-run` start | the result block, the contract file and its outcome table, what the planning skill reads |
| `refs/errors.md` | any stop | the full table of the 31 codes (code, step, exit, stop, wait or finding, what the person is told) |
| `refs/files.md` | S0 and `--status` | the skill folder's file table (compared with the folder both ways by `test_iteration_clickup_protocol.py`) and the run and state file table of section 5 |

**Templates by class** (PLAN-DESIGN section 9, line 502: class A is copied as a stub and filled in place, marker `{{RF_PLACEHOLDER:name}}`; class P is a worker prompt a script fills first, marker `@@NAME@@`; class B is built whole by one verb, marker `{{NAME}}`):

| Template | Class | Written by | Checked by |
|---|---|---|---|
| `templates/record.md` | A | copied by `intake` with first line `Status: incomplete`, then appended by every verb | `finish` sets the first line to `Status: complete` only when the run's outcome is `complete`; otherwise its last part says what waits |
| `templates/texts.md` | A | copied by `texts --prepare`, one block per item key with two fill markers; filled by the worker with `Edit` | `texts --check`, which alone flips its first line |
| `templates/prompts/prompt-clickup-text.md` | P | filled by `texts --prepare` into the run's `prompts/clickup-text.md`; every issue title inside a delimited data block | `texts --prepare` refuses a prompt with an `@@` left |
| `templates/build/preview.md`, `rollover.md`, `handmade.md` | B | `preview` | `test_approvals.py`: every code and exact line only inside the closing approval-lines block |
| `templates/build/close-comment.md` | B | `preview` for `changes.json`, `derive` for `handmade.json` | `test_rollover_rules.py`, `test_no_delete_no_time.py` |
| `templates/build/parent-close-comment.md` | B | `preview` | `test_rollover_rules.py` |
| `templates/build/receipt.json` | B | `finish` | `test_import_receipt.py` (a receipt this skill wrote imports cleanly) |
| `templates/build/result.md` | B | `finish`, and the verb that stops a run | `test_iteration_clickup_return_contract.py` |
| `templates/build/status.md` | B | `status` | `test_iteration_clickup_return_contract.py` |

The protocol test applies the coordinator's stub-first check (`check_templates_stub_first`, `tests/skills/test_coordinator_protocol.py` line 183) to `templates/*.md` only (it does not enter sub-folders), so class P is checked for no `@@` left and class B for no Status line and no unfilled `{{NAME}}`.

**Data files** (the one source that scripts and tests both read):

| File | Holds |
|---|---|
| `data/vocabulary.json` | every closed word list: story outcomes and the unresolved states `unclear` and `unknown`; the `how` words of `handled-elsewhere`; old-item actions (`close`, `comment`, `reassign`, `leave`, `close-duplicate`); journal events; item states; `op` words; approval kinds; ruling kinds; channels; `outcome` and `waits` values; write kinds of the team file's `writes` |
| `data/jargon.json` | the word lists and shapes `texts --check` refuses (section 15) |
| `data/error-codes.json` | the 31 codes, each with its step, exit code, kind (stop, wait or finding) and the sentence the person is told |
| `data/api-surface.json` | every ClickUp call the transport may make: method, path pattern, the verbs that use it, and whether it is recorded by the API-facts gate (with its fixture name) or still UNVERIFIED; the transport refuses a call that has no row, and `test_api_facts.py` fails while a call a built verb uses is UNVERIFIED |

**Library modules, one owner per outside system.** Each module is the only code that touches its system or format, so a change in ClickUp, GitHub or a planning file shape is a change in one file plus its contract test. Section 14 gives the public functions.

| Module | The only code that | Owns | Seam for tests and later builds |
|---|---|---|---|
| `lib/clickup_api.py` | sends an HTTP request to ClickUp; reads the token's value at the moment of a request; maps HTTP answers to closed reasons; enforces the method set and the step's allow-list; paces writes | ClickUp | a fake transport in every test; a new call is one function plus one row of `data/api-surface.json` |
| `lib/gh_read.py` | runs `gh api` GET calls with paths spelled `repos/<owner>/<name>/...` | GitHub | a fake `gh` |
| `lib/inputs.py` | knows outside file shapes: the planning run folder (through its read contract, section 12), a published handoff folder and a receipt | planning and handoff files, receipts | one adapter per source, each with a contract test on a recorded fixture |
| `lib/journal.py` | appends journal events, rebuilds `mapping.json`, runs the reconcile, builds and parses the recovery line | each iteration's `journal.jsonl` and `mapping.json` | schema `iteration-clickup-map/1`; a later schema gets a reader for both |
| `lib/rollover.py` | decides each story's outcome and each old item's action; pure, no I/O | the rollover rules | one rule, one vocabulary row, one test per new outcome |
| `lib/texts.py` | renders every item text and comment; checks the worker's text; writes the worker's pointer file and runs the mirrored guard preflight | the text worker's job | `test_texts.py`, `test_worker_preflight_parity.py` |
| `lib/approvals.py` | builds and parses approval lines, computes digests, writes `approvals.tsv` | approvals | `test_approvals.py` |
| `lib/config.py` | loads and validates the team file and its pointer; pure | the team file | `test_config.py` |
| `lib/state.py` | makes the run folder; takes and releases `run.lock` and `writer.lock`; records hashes and step ends in `state.json`; appends `iterations.jsonl` and `rulings.tsv` (in the pattern of PLAN-DESIGN's `lib/rulings.py`); writes the contract file in the planning run folder | the run folder, the team index, the one file in the planning run folder | `test_state_root.py` |

`scripts/iterclick.py` holds no rule of its own: it parses a verb's flags, calls the modules, prints one `ITERCLICK <verb> <status> key=value ...` line, and catches every exception at its edge so no traceback reaches output (the rule of `clickup_claim.py` lines 239 to 242). This skill imports nothing from another skill's folder: no file shows that one skill is always installed with another, so where it must behave like `clickup_claim.py` or the planning skill's worker code it mirrors that code, and a parity test keeps the two equal (`test_request_parity.py`, `test_worker_preflight_parity.py`).

## 5. Run and state folders and every file

Two kinds of state are kept apart on purpose: the per-iteration proof of what exists in ClickUp, which must outlive every run and every workspace, and the per-run working files. Both live under the team's `state_root`; nothing is written inside any checkout, and the skill deletes nothing in either kind (a temporary file is renamed over its target, never left).

### 5.1 The state root, the run folder and the locks

```text
<state_root>/                                 required, absolute, outside every checkout, shared by every writer of the team
  writer.lock                                 one writing verb at a time for the whole team
  iterations.jsonl                            append-only index: iteration id, title, dates, key, handoff folder
  <iteration key>/                            one per iteration; key = <team slug>-<slug(iteration title)>, fixed once
    journal.jsonl                             append-only events, the write-ahead record of every item of this iteration
    mapping.json                              rebuilt whole from journal.jsonl: GitHub issue to ClickUp item
    rulings.tsv                               append-only rulings given for this iteration, each with its run id
    runs/<run id>/                            run id = icu-<iteration key>-<yyyymmdd-hhmm>, the start time in UTC
      run.lock  state.json  record.md  config.lock.json  facts.json
      inputs/plan-projection.json  inputs/previous-projection.json
      live/clickup-<n>.json  live/github-<n>.json
      desired.json  rollover.json  handmade.json
      prompts/clickup-text.md  texts.md
      preview.md  preview.json  changes.json  rollover.md  handmade.md
      approvals.tsv  apply-log.md  receipt.json  status/<stamp>.md  result.md
<planning run dir>/clickup/return-contract.yaml   the one file this skill writes in the planning run folder (5.3)
~/.local/state/superclaude/iteration-plan/pointers/<run id>-<worker id>.json   the text worker's pointer, in the guard's folder
```

`state_root` is a required team-file field with no default (section 13): an absolute path outside every checkout that every person who runs this skill for the team reaches, for example a folder on a durable shared disk or one the team syncs. The loader refuses a team file without it (`E-CLK-CONFIG-INVALID`); S0 stops with `E-CLK-STATE-INVALID` when it does not exist or cannot be written, because an unreachable record means no writes. When one iteration's `mapping.json` or `journal.jsonl` cannot be read, or two of its journal events disagree (5.4), every write for that iteration stops with `E-CLK-STATE-INVALID`; other iterations are not affected, which is why the records are kept per iteration. The second guard, for the case the skill cannot see (two copies of the folder, or a new empty one), is the pre-create search of section 7 (R-INV-001).

**Names.** `slug()` (in `lib/state.py`) lowercases a title, turns every run of characters other than ASCII letters and digits into one hyphen, trims hyphens at both ends and cuts at 48 characters. The iteration key is assigned once per iteration id, at S0, in `iterations.jsonl` (section 6 gives the rule and the `iteration-key` ruling); every folder name and recovery line uses the key, never the title or the board id. The run id is `icu-<iteration key>-<yyyymmdd-hhmm>`; when a run folder of that id already exists, S0 adds `-2`, `-3` and so on, the lowest free number (DV-A1). `<stamp>` in `status/<stamp>.md` is `yyyymmdd-hhmmss` in UTC; `<n>` in `live/` counts the run's live reads from 1.

**`writer.lock`** serializes this skill's writers across the team: every verb that writes a journal, a mapping, a rulings file or the index (`intake` for the index and the receipt imports, `import`, `derive` for the reconcile, `apply`, `ruling add`) takes `<state_root>/writer.lock` by an exclusive create for its step and releases it at the step's end, also after a failure. A verb releases only a lock it took (same `host` and `started`). A held lock gives `E-CLK-RUN-LOCKED`; a lock is never removed because it is old. A lock left by a process that ended is taken only by `--resume <run id> --take-over`, recorded in `record.md` with the person's quoted words. The lock serializes this skill's runs; it cannot stop a person or another tool editing ClickUp.

**`run.lock`** keeps one invocation at a time on a run: the first verb of an invocation (`intake` for a start, the first verb of a `--resume` or `--status`) takes it by an exclusive create, and `finish`, or the verb that stops the invocation, releases it. No lock is held while a run waits on a person, so the person can resume from any session. A `run.lock` found at the start of an invocation means another invocation is running or ended without releasing it: `E-CLK-RUN-LOCKED`, and only `--take-over` moves it (DV-A3).

### 5.2 Every file

| File | Writer | Format | Read by |
|---|---|---|---|
| `<state_root>/writer.lock` | each writing verb, for its step | JSON (5.4) | every writing verb; `--take-over` |
| `<state_root>/iterations.jsonl` | `intake`, under `writer.lock`: a new iteration, an `iteration-key` ruling given with a `--plan-run` start, and the iteration of a receipt import | JSON lines (5.4) | `intake` (the key; the previous iteration) |
| `<iteration key>/journal.jsonl` | `apply`, `import` (run by `intake` for `receipt_imports`) and the reconcile run by `derive` and `apply --push`, only through `lib/journal.py`, under `writer.lock` | JSON lines, append-only; each event flushed to disk before the call it announces | `lib/journal.py` (rebuilds `mapping.json`); every later run |
| `<iteration key>/mapping.json` | `lib/journal.py` only, rebuilt whole from the journal (temporary file, then rename) | JSON, schema `iteration-clickup-map/1` (5.4) | every later run of this and the next iteration |
| `<iteration key>/rulings.tsv` | `ruling add` only, append-only, under `writer.lock` | TSV (5.4) | `derive` and the reconcile of every later run of the iteration |
| `run.lock` | the first verb of each invocation; released by `finish` or the stopping verb | JSON (5.4) | every verb; `--take-over` |
| `state.json` | every verb (its hashes and step ends) | JSON (5.4) | every verb; `--resume`; `--status` |
| `record.md` | stub by `intake`, appended by every verb | class A markdown, first line `Status: incomplete` (section 4) | the person; `finish` |
| `config.lock.json` | `intake` | JSON copy of the team file, never of the pointer | every later verb; its values reach an approval only through the bound machine files |
| `facts.json` | `intake` | JSON (5.4) | every later verb |
| `inputs/plan-projection.json` | `intake`, through `lib/inputs.py` | JSON: features, tasks, stories (`Owner/Repo#N`, cleaned title, URL), people, iteration dates, plan hash | `derive`, `preview` |
| `inputs/previous-projection.json` | `intake`, through `lib/inputs.py` | JSON: each previous story with its previous owner and its previous ClickUp item | `derive` |
| `live/clickup-<n>.json` | `read`; `apply --push` and `finish` add the next `<n>` for their fresh listings | JSON per task: id, name, parent, list, status and status type, assignee ids, tags, url, description SHA-256, the GitHub issue links and the recovery line found in the description, the creator id once the API-facts gate (section 18, C-0) records that field; never the token, never the text of a hand-made task | `derive`; `apply` and `finish` compare with it |
| `live/github-<n>.json` | `read` | JSON per issue: state, state reason, repository as returned, assignees | `derive` |
| `desired.json` | `derive` | JSON: every item that should exist, with its item key, fields, fixed text lines and issue list | `texts`, `preview` |
| `rollover.json` | `derive` | JSON: one row per story of both plans (outcome and the rule that fired), one row per old item (action) | `preview` |
| `handmade.json` | `derive` | JSON (5.4) | `preview`, `apply --handmade`; bound by the hand-made line's digest |
| `prompts/clickup-text.md` | `texts --prepare` | class P, filled | the worker |
| `texts.md` | stub by `texts --prepare`; filled by the worker with `Edit` | class A, one block per item key with two fill markers | `texts --check`, `preview` |
| the pointer file `<run id>-<worker id>.json` and the guard's binding `<run id>-<worker id>.binding`, in `~/.local/state/superclaude/iteration-plan/pointers/` | `texts --prepare` writes the pointer; the guard makes the binding; `texts --check` removes both when the step ends | JSON in the guard's pointer shape (PLAN-DESIGN section 8, lines 469 to 471; UNVERIFIED until the guard is built) | `~/.claude/hooks/iterplan-worker-guard.sh` |
| `preview.md` | `preview` | plain English, parts 0 to 4, then the one approval-lines block (section 10) | the owner (the session only relays its path) |
| `preview.json` | `preview` | JSON (5.4) | `apply --push`; bound by the push line's digest |
| `changes.json` | `preview` | JSON (5.4) | `apply --rollover`; bound by the rollover line's digest |
| `rollover.md`, `handmade.md` | `preview` | plain English: one line per story and per old item; one line per hand-made task | the owner |
| `approvals.tsv` | `ruling approve` only | TSV (5.4) | `apply`; `--status` |
| `apply-log.md` | `apply` | one plain line per call: item, action, result | the person |
| `receipt.json` | `finish` | JSON (5.4) | the person; a later `receipt_imports` entry |
| `status/<stamp>.md` | `status` | class B | the person |
| `result.md` | `finish`, or the verb that stops the run | class B: the result block of section 3 | the person; `test_iteration_clickup_return_contract.py` |
| `<planning run dir>/clickup/return-contract.yaml` | `finish` of every `--plan-run` start, or the verb that stops such a start after S0 has read the planning run path | YAML: the WC-4 worker fields and `iteration_clickup_return` (section 12) | the planning skill's wave 13 (PLAN-DESIGN line 753); a coordinator |

Each file has exactly one writer verb, except `record.md` and `state.json`, which every verb appends or updates through `lib/state.py`. A file that is missing, or a class A file whose first line is still `Status: incomplete` after its step, means that step has not ended.

### 5.3 The one file in the planning run folder

The planning run folder (PLAN-DESIGN section 11, line 591: `<run_root>/<slug(iteration title)>-<yyyymmdd-hhmm>/`, outside every checkout) is read only through `lib/inputs.py`, and only the files its read contract names (section 12). This skill writes exactly one file there, `<planning run dir>/clickup/return-contract.yaml`: it makes the folder `clickup/` when absent, writes `clickup/return-contract.yaml.tmp` and renames it over the contract, so the folder holds only the contract after each write. A `--plan-run` start writes it on every outcome once S0 has read the planning run path; a `--resume` never writes it (it prints the same values in its result block). It never writes, edits or locks any other planning file, and never waits for the planning record's first line.

### 5.4 Schemas

Every JSON file this skill writes opens with `"v": 1` (the journal's version key), except four: `mapping.json` carries `"schema": "iteration-clickup-map/1"`, `config.lock.json` is a byte copy of the team file, `receipt.json` keeps the receipt shape, and the two locks are small records read only by the lock code. Times are UTC in the form `2026-12-14T09:30:12Z`; dates are `yyyy-mm-dd`. Item keys are JSON arrays, never joined strings. In the examples, the ClickUp, list, folder, workspace, user and field ids, names, receipt hashes and the due value come from the Iteration 3 and 4 receipts and the Iteration 4 preview, and Iteration 4's dates from `.dev/iterations/iteration-4/README.md` line 3 (7 to 20 December 2026); the feature id `coordinators`, the person ids `william` and `clay`, the board iteration ids, the hand-made task, the state root and planning run paths, the host name and the run times are invented, because the planning config and the runs that would fix them do not exist; every other SHA-256 value is illustrative.

**`writer.lock` and `run.lock`.** `run` (run id, or null while S0 has not fixed the iteration key), `verb`, `host`, `started` (when the lock was taken); `run.lock` adds `form` (`plan-run`, `resume` or `status`).

```json
{"run": "icu-ironclaude-iteration-4-20261214-0930", "verb": "intake", "form": "plan-run", "host": "coder-ws-1", "started": "2026-12-14T09:30:12Z"}
```

**`iterations.jsonl`**, one object per line: `v`; `ev`, one of `new` (a new iteration met by a `--plan-run` start), `iteration-key` (the approver's ruling binding an iteration id to an existing key) or `imported` (an iteration a receipt import added); `iteration_id` (the board's iteration id); `title`; `start`; `end`; `key`; `handoff` (absolute published handoff folder, or null); `at`; `run` (or null); for `iteration-key` also `quoted`, `channel`, `relayed_by` and `by`; for `imported` also `receipt_sha256`. The last line of an iteration id gives its key; the previous iteration is the entry with the latest `end` before this iteration's `start`.

```json
{"v": 1, "ev": "imported", "iteration_id": "5f0c2a91", "title": "Iteration 4", "start": "2026-12-07", "end": "2026-12-20", "key": "ironclaude-iteration-4", "handoff": "/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/iterations/iteration-4", "at": "2026-12-14T09:30:15Z", "run": null, "receipt_sha256": "022df7421c61a148d20f0acf9275167f16365b765b79666a62e0f3542b7d0357"}
```

**`journal.jsonl`**, one event per line. Every event has `v`, `ev`, `run`, `action`, `item_key` and `at`. `action` names what caused the event: `<gen>:<row id>` for a row of an approved file (`p-<nn>` in `preview.json`, `r-<nn>` in `changes.json`, `h-<nn>` in `handmade.json`; `<gen>` is the preview generation of `state.json`), `ruling:<n>` for an event a ruling caused (`<n>` is the ruling's line in `rulings.tsv`, header not counted), and `import:<first 12 hex of the receipt's SHA-256>` for an import. The events, with REQ's meaning restated:

| Event | Written | Extra keys |
|---|---|---|
| `intent` | before any POST or PUT, flushed to disk first | `op` (`create`, `close`, `comment`, `reassign`, `update-text`), `list`, `parent_clickup_id`, `name`, `sent_sha256` (of the canonical body sent, or of the rendered comment text), `text` (the rendered comment, for a comment), `attempt` (1, or 2 after a `recreate` ruling) |
| `created` | after a 2xx create, or when the reconcile finds the item | `clickup_id`, `url`, `found_by` (`response`, `recovery-line` or `adopt`) |
| `verified` | after the read-back equals what was sent | `live_name_sha256`, `live_desc_sha256`, `status`, `assignee_ids` |
| `already-correct` | the read before a change shows the wanted value | `read` (the value read) |
| `drift` | the read before a change shows a value that is neither the one seen at preview nor the wanted one | `seen`, `read`, `reason` (`hand-edited` for a description) |
| `failed` | ClickUp refused the call with a 4xx other than 401, 403 or 429; the request never left the process (`reason: not-sent`); or a 429 on a create or comment once the API-facts gate records that a 429 there has no effect (`reason: rate_limited`); a row not attempted for an unmet dependency (`reason: requires <action>`) | `reason` |
| `unknown` | a timeout, connection loss or 5xx after the request was sent; a 429 on a create or comment while the gate has not recorded that it had no effect; on resume, an `intent` with no later event | `reason` |
| `missing`, `inaccessible` | a direct read of a mapped id returns not found; or is refused, or the id is not visible to the token's user | `answer` (the answer word) |
| `adopted`, `imported` | a person's `adopt` ruling; a receipt import | `quoted`; `receipt_sha256` |
| `released` | a `recreate` ruling counted by the reconcile | `quoted`, `search` (scope, time, matches 0, candidates 0) |
| `duplicate` | after an `adopt` ruling, for each other task carrying the same recovery line | `duplicate_id`, `quoted` |

An event with a `duplicate_id` is about that other task, not the item: the `duplicate` event and every event of a `close-duplicate` action carry it, and an item's state reads only its events without it. The state is set by the item's last such event: `intent` and `released` give `intent`; `created` and `adopted` give `created`; `verified`, `imported` and `already-correct` give `verified`, except that a `verified` after an `op: close` intent gives `closed`; `unknown`, `missing` and `inaccessible` give themselves; `drift` and `failed` leave the state as it was. Two events disagree, which is `E-CLK-STATE-INVALID` for the iteration, when for one item key they name two different `clickup_id` values with no `released` or `duplicate` event between them, or when a `verified` follows no `intent`, `created`, `adopted` or `imported` event of that item. Example, the first call of the close of William's Iteration 3 subtask (the old item's iteration journal, `ironclaude-iteration-3/journal.jsonl`):

```json
{"v": 1, "ev": "intent", "run": "icu-ironclaude-iteration-4-20261214-0930", "action": "1:r-02", "item_key": ["legacy", "1dfj1yrxh1f"], "at": "2026-12-14T10:05:31Z", "op": "comment", "list": "901715162567", "parent_clickup_id": "1dfj1yrxh1d", "name": "William Surmak: iteration 3 epic E4, swarm fixes (2 stories)", "sent_sha256": "f1584bbc02dcdc6a83a571291d3e3c4c4bb06a5bee7def7498919639f8188dcc", "text": "IronbellyOrg/IronClaude #540: done (closed on GitHub).\nIronbellyOrg/IronClaude #555: done (closed on GitHub).\nTime logged on this task stays here.\nSync record: ironclaude-iteration-4 close 1dfj1yrxh1f", "attempt": 1}
```

**`mapping.json`**, schema `iteration-clickup-map/1`: `schema`; `iteration` (`key`, `id`, `title`, `start`, `end`); `list` (`id`, `workspace_id` at creation); `origin` (`skill` or `imported`) and `imported_from` (`path`, `sha256`, or null); `items[]`, each with `item_key` (unique in the file), `kind` (`feature`, `task`, `legacy-parent` or `legacy-task`), `parent_key`, `state` (`intent`, `created`, `verified`, `unknown`, `missing`, `inaccessible` or `closed`), `clickup_id`, `url`, `name`, `parent_clickup_id`, `person_id`, `assignee_ids`, `issues` (every story as `Owner/Repo#N`, never a bare number), `due_ms`, `sent_sha256` (of the canonical body sent: name, description, status, priority, tags, due, assignees, Department, parent; null for an imported item), `live_name_sha256` and `live_desc_sha256` (read back after the write, the base for finding a hand edit, because ClickUp may change markdown), `recovery_line` (exactly as sent; null for an imported item), `duplicates` (other tasks carrying this item's recovery line that the approver did not adopt, each with its ruling and, after its `close-duplicate` action, its close time; the pre-create search and the hand-made test count them as mapped), `last_action`, `run`, `closed` (time, reason word and run, or null); and `issue_index`, per story `Owner/Repo#N`, the one item key of this iteration that holds it and its earlier memberships (`earlier`: iteration key, item key, outcome). `derive` refuses a plan that puts one story on two wanted tasks (`E-CLK-PLAN-SHAPE`). Example, Iteration 4 imported from its receipt, shortened to one feature item and one task item:

```json
{"schema": "iteration-clickup-map/1", "iteration": {"key": "ironclaude-iteration-4", "id": "5f0c2a91", "title": "Iteration 4", "start": "2026-12-07", "end": "2026-12-20"}, "list": {"id": "901715162567", "workspace_id": "14226392"}, "origin": "imported", "imported_from": {"path": "/home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/ironclaude-iteration-4-20261210-push-receipt.json", "sha256": "022df7421c61a148d20f0acf9275167f16365b765b79666a62e0f3542b7d0357"}, "items": [{"item_key": ["feature", "coordinators"], "kind": "feature", "parent_key": null, "state": "verified", "clickup_id": "1dfj1yrzvp2", "url": "https://app.clickup.com/t/1dfj1yrzvp2", "name": "IronClaude iteration 4: Coordinators and watchers", "parent_clickup_id": null, "person_id": null, "assignee_ids": [], "issues": [], "due_ms": 1797760800000, "sent_sha256": null, "live_name_sha256": "b9d54f521038be74b5f3ddc9d26d993be6cf86d0533f352207f81ca2bc765192", "live_desc_sha256": "1c550bb8470025aa824708dfd76bfbb710c0c0d1a2248df07af71fa6c8ce17fa", "recovery_line": null, "duplicates": [], "last_action": "import:022df7421c61", "run": "icu-ironclaude-iteration-4-20261214-0930", "closed": null}, {"item_key": ["task", "coordinators", "william"], "kind": "task", "parent_key": ["feature", "coordinators"], "state": "verified", "clickup_id": "1dfj1yrzvp5", "url": "https://app.clickup.com/t/1dfj1yrzvp5", "name": "William: iteration 4, Coordinators and watchers (6 issues)", "parent_clickup_id": "1dfj1yrzvp2", "person_id": "william", "assignee_ids": [95355439], "issues": ["IronbellyOrg/IronClaude#939", "IronbellyOrg/IronClaude#1141", "IronbellyOrg/IronClaude#993", "IronbellyOrg/IronClaude#994", "IronbellyOrg/IronClaude#971", "IronbellyOrg/IronClaude#995"], "due_ms": 1797760800000, "sent_sha256": null, "live_name_sha256": "b6b1a073f93912e851533fdaf75bf4aa31779196eaf52b9a54a2ff23468dde13", "live_desc_sha256": "6fb07d8026a833c161ad40a1b30fc5903c0bc13b0d4169e574abb9df0e9323ff", "recovery_line": null, "duplicates": [], "last_action": "import:022df7421c61", "run": "icu-ironclaude-iteration-4-20261214-0930", "closed": null}], "issue_index": {"IronbellyOrg/IronClaude#939": {"item_key": ["task", "coordinators", "william"], "earlier": []}}}
```

**`rulings.tsv`**, a header line and one row per ruling: `at`, `run`, `kind` (`adopt`, `handled`, `decided`, `recreate` or `reassign`), `key` (an item key, `Owner/Repo#N` or a ClickUp id), `value`, `quoted` (the approver's words), `channel` (`chat` or `relay`; `dashboard` once released), `relayed_by` (the coordinator's name, or empty), `by` (the approver's person id). A tab, a line break or a backslash inside a value is written `\t`, `\n` or `\\`. Example row (tabs shown as `|`): `2026-12-14T10:12:40Z | icu-ironclaude-iteration-4-20261214-0930 | adopt | ["task", "coordinators", "william"] | 1dfj1yrzvp5 | adopt ["task", "coordinators", "william"] 1dfj1yrzvp5 | chat |  | clay`.

**`approvals.tsv`**, a header line and one row per recorded line: `at`, `kind` (`push`, `rollover` or `handmade`), `line` (the exact line, optional words included), `digest` (the full SHA-256 of its projection, section 10), `channel`, `relayed_by`, `quoted`, `by`, `confirmed_with` (a person id, or empty). Example row: `2026-12-14T10:20:03Z | rollover | approved ap-icu-ironclaude-iteration-4-20261214-0930-rollover-9d484e60b603 | 9d484e60b603a80ddda837d813e873927e41bff04008879ad29c867777e376fa | chat |  | approved ap-icu-ironclaude-iteration-4-20261214-0930-rollover-9d484e60b603 | clay | `.

**`preview.json`**, the exact creates the push line binds: `v`, `run`, `gen`, `list_id`, `due_ms`, `unchanged` (item keys already `verified` with the same body, shown as done history), and `rows[]`, each with `action` (`p-<nn>`), `item_key`, `kind`, `parent_key`, `requires` (a task row names its parent's row when the parent is itself a create), `issues`, `recovery_line`, and `body`, the ClickUp create body without `parent`: `name`, `markdown_description`, `status`, `priority`, `tags`, `due_date`, `assignees`, `custom_fields` (the keys of `/tmp/it4-clickup-push.py` lines 17 to 19). `apply --push` adds `parent` from the mapping (the parent's `clickup_id`, which must be `verified`), so the digest never depends on an id that does not exist yet. Example, the row this skill would have built for William's Iteration 4 task (description cut short here):

```json
{"action": "p-03", "item_key": ["task", "coordinators", "william"], "kind": "task", "parent_key": ["feature", "coordinators"], "requires": ["p-01"], "issues": ["IronbellyOrg/IronClaude#939", "IronbellyOrg/IronClaude#1141", "IronbellyOrg/IronClaude#993", "IronbellyOrg/IronClaude#994", "IronbellyOrg/IronClaude#971", "IronbellyOrg/IronClaude#995"], "recovery_line": "Sync reference: [\"ironclaude\", \"ironclaude-iteration-4\", \"task\", \"coordinators\", \"william\"]", "body": {"name": "William: iteration 4, Coordinators and watchers (6 issues)", "markdown_description": "(two or three sentences) ... All instructions, results and discussion are on the GitHub issues linked below. ...", "status": "to do", "priority": 2, "tags": ["ai", "internal", "subtask"], "due_date": 1797760800000, "assignees": [95355439], "custom_fields": [{"id": "43bdc469-92f0-47b0-b4e0-b6f436734609", "value": "38f311fa-5331-415d-9839-e8028198f19b"}]}}
```

**`changes.json`**, every change to an existing task that the rollover line binds: the old items' actions, each `close-duplicate`, and the same-iteration rows of a re-run (`update-text` for a new name or description, `reassign`, and a close for an item no longer wanted), because each is a `PUT` or a comment `POST` on a named task, the rollover step's allow-list. Keys: `v`, `run`, `gen`, and `rows[]`, each with `action` (`r-<nn>`), `task_id`, `item_key`, `iteration_key` (whose journal records it), `kind` (`close`, `comment`, `reassign`, `close-duplicate` or `update-text`), `list` (for the live check of the closed status word), `seen` (`status`, `assignee_ids`, `name`, `parent_clickup_id`, `desc_sha256`, as read for the preview), `new` (the wanted `status`, `assignees` as `add` and `rem`, or `name` and `markdown_description`), `comment` (`text`, `sha256`, `marker`, or null) and `requires`. A rolled-over story's line names its new task by item key, as the token `<link of ["task", ...]>`; `apply --rollover` replaces it with that item's `url` from the mapping and records the rendered text and its SHA-256 in the `intent`. A `leave` writes nothing and has no row. Example (`done` stands for the team file's `status_closed`, whose real value for list `901715162567` is UNVERIFIED):

```json
{"action": "r-02", "task_id": "1dfj1yrxh1f", "item_key": ["legacy", "1dfj1yrxh1f"], "iteration_key": "ironclaude-iteration-3", "kind": "close", "list": "901715162567", "seen": {"status": "to do", "assignee_ids": [95355439], "name": "William Surmak: iteration 3 epic E4, swarm fixes (2 stories)", "parent_clickup_id": "1dfj1yrxh1d", "desc_sha256": "fb39efe9e995c8e9047e5648f59ba2199bb9b88ab833aa75014edb54a2029630"}, "new": {"status": "done"}, "comment": {"text": "IronbellyOrg/IronClaude #540: done (closed on GitHub).\nIronbellyOrg/IronClaude #555: done (closed on GitHub).\nTime logged on this task stays here.\nSync record: ironclaude-iteration-4 close 1dfj1yrxh1f", "sha256": "f1584bbc02dcdc6a83a571291d3e3c4c4bb06a5bee7def7498919639f8188dcc", "marker": "Sync record: ironclaude-iteration-4 close 1dfj1yrxh1f"}, "requires": []}
```

**`handmade.json`**, every hand-made task the run can see: `v`, `run`, `gen`, and `tasks[]`, each with `task_id`, `name`, `url`, `parent_clickup_id`, `list`, `status`, `assignee_ids`, `creator_id` (null until the API-facts gate records that field), `desc_sha256`, `issues` (the GitHub links found in it), `related` (`parent`, `link`, `assignee`, or null for a task listed under "other tasks in these lists, left alone"), and `offers` (for a related task only: `close` and `comment`, each with its `action` id `h-<nn>` and its `comment` object). Never the task's description text. Example (the task's id and name are invented, because the ids of the "[Placeholder] William Surmak ..." subtasks are UNVERIFIED; the comment wording is illustrative, and section 9 gives the wording of each hand-made comment):

```json
{"task_id": "1dfj1yzzzz1", "name": "[Placeholder] William Surmak swarm follow-up", "url": "https://app.clickup.com/t/1dfj1yzzzz1", "parent_clickup_id": "1dfj1yrxh1d", "list": "901715162567", "status": "to do", "assignee_ids": [95355439], "creator_id": null, "desc_sha256": "99e5a9ad6cdd2290b4ee081a43cdbaf4426cf67dcbc49537023b5e7944e6cd6b", "issues": [], "related": "parent", "offers": [{"action": "h-01", "kind": "close", "comment": {"text": "Iteration 3 ended; this task was not made by the iteration sync and is closed on the owner's named approval.\nTime logged on this task stays here.\nSync record: ironclaude-iteration-4 close 1dfj1yzzzz1", "sha256": "8855f254d0f9abf483f40ff538c84eba871100598579a9dec76524f7f7b15509", "marker": "Sync record: ironclaude-iteration-4 close 1dfj1yzzzz1"}}, {"action": "h-02", "kind": "comment", "comment": {"text": "Iteration 3 ended; this task was not made by the iteration sync and stays open.\nTime logged on this task stays here.\nSync record: ironclaude-iteration-4 comment 1dfj1yzzzz1", "sha256": "3b8b0e210a06d1eb6ad1a155afe6de1c662258dc0cecda51b416364c541c8095", "marker": "Sync record: ironclaude-iteration-4 comment 1dfj1yzzzz1"}}]}
```

**`facts.json`**, what S0 found live and from the flags: `v`, `run`, `at`; `flags` (`plan_run`, `iteration`, `previous`, `config`); `team_file` (`path`, `pointer` (the pointer file's path, or null), `sha256`); `state_root`; `token_user_id`; `list` (`id`, `name`, `folder_id`, `statuses`, `department_on_list`: true, false or null while that read is UNVERIFIED); `roster` (null until the API-facts gate records that read); `plan` (`run_dir`, `plan_hash`, `record_first_line`); `iteration` (`id`, `key`, `title`, `start`, `end`, `time_zone`, `due_ms`); `previous` (`iteration_id`, `key`, `from`: `flag`, `index` or `none`); `env_differs` (names of the claim script's variables `CLICKUP_WORKSPACE_ID`, `CLICKUP_LIST_IDS`, `CLICKUP_MAX_PAGES` that are set and differ from the team file). The statuses below are illustrative (read live; UNVERIFIED):

```json
{"v": 1, "run": "icu-ironclaude-iteration-4-20261214-0930", "at": "2026-12-14T09:30:20Z", "flags": {"plan_run": "/home/coder/.local/state/superclaude/iteration-plan/runs/iteration-4-20261206-1100", "iteration": "5f0c2a91", "previous": null, "config": null}, "team_file": {"path": "/home/coder/.config/superclaude/iteration-clickup.json", "pointer": null, "sha256": "34b691be07a9dbd981bf12325711b1552fc83c45dfc16f878995099cd685d782"}, "state_root": "/mnt/team-state/iteration-clickup", "token_user_id": 89277286, "list": {"id": "901715162567", "name": "Sprint 4 (7/13 - 7/31)", "folder_id": "90174360968", "statuses": ["to do", "done"], "department_on_list": null}, "roster": null, "plan": {"run_dir": "/home/coder/.local/state/superclaude/iteration-plan/runs/iteration-4-20261206-1100", "plan_hash": "8d4e21e3784f853d765bb099f57e64d0e1369c14828896dddf7d12ac34704bac", "record_first_line": "Status: incomplete"}, "iteration": {"id": "5f0c2a91", "key": "ironclaude-iteration-4", "title": "Iteration 4", "start": "2026-12-07", "end": "2026-12-20", "time_zone": "UTC", "due_ms": 1797760800000}, "previous": {"iteration_id": "3a7d10e4", "key": "ironclaude-iteration-3", "from": "index"}, "env_differs": []}
```

**`state.json`**, rebuilt by every verb: `v`, `run`, `iteration_key`, `form`, `plan_hash` (read at S0; every `--resume` compares it with the planning run's current plan hash and refuses with `E-CLK-PLAN-NOT-READY` when it changed), `gen` (the preview generation, from 1, raised by `--refresh` and by a ruling that rebuilds the preview), `steps` (per step `S0` to `S9`: `ended`, `at`, `inputs` and `outputs` as path to SHA-256), `codes` (per approval kind `push`, `rollover`, `handmade`: `code` and the full `digest`, or null), and `stop` (`code`, `step`, `retry_after` for a rate-limit stop, or null). The example shows one step and no push code, because in this run every Iteration 4 item is already present through the import and nothing waits on a push line:

```json
{"v": 1, "run": "icu-ironclaude-iteration-4-20261214-0930", "iteration_key": "ironclaude-iteration-4", "form": "plan-run", "plan_hash": "8d4e21e3784f853d765bb099f57e64d0e1369c14828896dddf7d12ac34704bac", "gen": 1, "steps": {"S4": {"ended": true, "at": "2026-12-14T09:52:08Z", "inputs": {"desired.json": "de4be2e96c1781b610f2655e361a01c47ed4dfdf1f029efe1419b9c8c87c9d5d"}, "outputs": {"preview.json": "4fe20cbb09c643b7bf63312dd530e7f9fdf66f705e9151b52bc8701c887c5e1e"}}}, "codes": {"push": null, "rollover": {"code": "9d484e60b603", "digest": "9d484e60b603a80ddda837d813e873927e41bff04008879ad29c867777e376fa"}, "handmade": null}, "stop": null}
```

**`receipt.json`**, the shape of the Iteration 4 push receipt (`list_id`, `source`, `due`, `status`, `created[]` with `clickup_id`, `url`, `name`, `parent`, `assignees` (names), `issues` as `Owner/Repo#N`, `type` `story` or `subtask`) so that `receipt_imports` reads both kinds, plus `run`, and in each `created[]` entry `item_key` and `assignee_ids`; plus `closed[]` (`clickup_id`, `url`, `name`, `iteration_key`, `at`), `changed[]` (`clickup_id`, `url`, `kind`, `at`) and `duplicates[]` (`item_key`, and per task `clickup_id`, `url`, `created_at`), which the duplicate scan of S9 fills. Here `source` is `{"plan_run": <dir>, "plan_hash": <hash>}`.

```json
{"list_id": "901715162567", "source": {"plan_run": "/home/coder/.local/state/superclaude/iteration-plan/runs/iteration-4-20261206-1100", "plan_hash": "8d4e21e3784f853d765bb099f57e64d0e1369c14828896dddf7d12ac34704bac"}, "run": "icu-ironclaude-iteration-4-20261214-0930", "due": "2026-12-20", "status": "to do", "created": [], "closed": [{"clickup_id": "1dfj1yrxh1f", "url": "https://app.clickup.com/t/1dfj1yrxh1f", "name": "William Surmak: iteration 3 epic E4, swarm fixes (2 stories)", "iteration_key": "ironclaude-iteration-3", "at": "2026-12-14T10:05:40Z"}], "changed": [], "duplicates": []}
```

### Names added by this part

Names of the kinds the design check script compares (its `added-by-design.json` labels), one bullet per name. This part adds no error code, library module, data file or flag.

- `test_frontmatter_delimiters` (test_files): the existing repository test `tests/commands/test_frontmatter_delimiters.py`, every command opens with `---`; cited as a constraint on the command file.
- `test_coordinator_command` (test_files): the existing `tests/commands/test_coordinator_command.py`, whose checks of frontmatter, Activation, the usage stop, Boundaries and size the command test copies.
- `test_turn_end_marker` (test_files): the existing `tests/skills/test_turn_end_marker.py`, which fails a pause phrase with no `DECISION NEEDED:` line within 8 non-blank lines.
- `test_coordinator_protocol` (test_files): the existing `tests/skills/test_coordinator_protocol.py`, source of the 60-line ref cap, the router cap and the stub-first template check.

Other names this part adds (the script does not compare these). Files, templates and identifiers, one bullet per name:

- `templates/build/status.md`: the class B template of `status/<stamp>.md` (REQ names the file as class B but no template for it).
- `clickup/return-contract.yaml.tmp`: the temporary file renamed over the contract in the planning run folder.
- `<run id>-<worker id>.binding`: the guard's binding file beside the pointer (PLAN-DESIGN line 471), removed by `texts --check`.
- `slug()`: the title-to-key function of `lib/state.py` (rule in 5.1).
- `-2`, `-3` run id suffix: the free number added when a run folder of the computed id exists (DV-A1).
- `p-<nn>`: a row id of `preview.json`.
- `r-<nn>`: a row id of `changes.json`.
- `<gen>:<row id>`: a journal `action` for a row of an approved file.
- `ruling:<n>`: a journal `action` for an event a ruling caused.
- `import:<12 hex>`: a journal `action` for an import.
- `gen`: the preview generation counter of `state.json`, `preview.json`, `changes.json` and `handmade.json`.
- `new`: the `ev` word of `iterations.jsonl` for an iteration a `--plan-run` start meets first.
- `<link of [...]>`: the token in a `changes.json` comment that `apply --rollover` replaces with the new task's link.
- `form` values `plan-run`, `resume`, `status`: which invocation holds `run.lock`.
- `from` values `flag`, `index`, `none`: how `facts.json` found the previous iteration.
- `related` values `parent`, `link`, `assignee`: why a hand-made task relates to the iteration.

Schema keys this part adds, one bullet per file with each key named (REQ describes these files in words but gives no key names):

- locks: `verb`, `host`, `started`, `form`.
- `iterations.jsonl`: `iteration_id`, `title`, `start`, `end`, `key`, `handoff`, `quoted`, `channel`, `relayed_by`, `by`, `receipt_sha256`.
- `journal.jsonl`: `text`, `read`, `seen`, `answer`, `quoted`, `search`.
- `mapping.json`: `iteration.key`, `iteration.id`, `iteration.title`, `iteration.start`, `iteration.end`, `list.id`, `list.workspace_id`, `imported_from.path`, `imported_from.sha256`, `issue_index.<story>.item_key`, `issue_index.<story>.earlier`.
- `rulings.tsv`: columns `at`, `run`, `kind`, `key`, `value`, `quoted`, `channel`, `relayed_by`, `by`.
- `approvals.tsv`: columns `at`, `kind`, `line`, `digest`, `channel`, `relayed_by`, `quoted`, `by`, `confirmed_with`.
- `preview.json`: `gen`, `list_id`, `due_ms`, `unchanged`, `rows`, `action`, `requires`, `body`.
- `changes.json`: `task_id`, `iteration_key`, `list`, `seen`, `new`, `comment.text`, `comment.sha256`, `comment.marker`, `desc_sha256`, `requires`.
- `handmade.json`: `tasks`, `task_id`, `creator_id`, `desc_sha256`, `issues`, `related`, `offers`.
- `facts.json`: `flags.plan_run`, `flags.iteration`, `flags.previous`, `flags.config`, `team_file.path`, `team_file.pointer`, `team_file.sha256`, `token_user_id`, `list.id`, `list.name`, `list.folder_id`, `list.statuses`, `list.department_on_list`, `roster`, `plan.run_dir`, `plan.plan_hash`, `plan.record_first_line`, `iteration.time_zone`, `iteration.due_ms`, `previous.iteration_id`, `previous.key`, `previous.from`, `env_differs`.
- `state.json`: `iteration_key`, `form`, `plan_hash`, `gen`, `steps`, `ended`, `inputs`, `outputs`, `codes.<kind>.code`, `codes.<kind>.digest`, `stop.code`, `stop.step`, `stop.retry_after`.
- `receipt.json`: `run`, `source.plan_run`, `source.plan_hash`, `created[].item_key`, `created[].assignee_ids`, `closed[].iteration_key`, `closed[].at`, `changed[].kind`, `changed[].at`, `duplicates[].item_key`, `duplicates[].created_at`.

### Departures from the requirements found in this part

- **DV-A1. A run id that already exists gets a number.** REQ 2 says the run id is `icu-<iteration key>-<yyyymmdd-hhmm>`; this design adds `-2`, `-3` and so on, the lowest free number, when a run folder of that id already exists, and fixes the time as UTC. Why: two starts in one minute (for example a planning resume that runs wave 13 again right after a stop) would otherwise share one run folder and break the rule that each file has one writer (5.2).
- **DV-A2. The run record flips only when the run is complete.** REQ 2 says `record.md` keeps the first line `Status: incomplete` "until `finish`"; this design has `finish` set `Status: complete` only when the run's outcome is `complete`, and otherwise leave it and say in the record's last part what waits. Why: a run that ends at the preview wait is resumed and appended to later; a first line saying complete would claim a finished run while approved writes are still to come.
- **DV-A3. `run.lock` is released at the end of each invocation.** REQ 1 and 2 name `run.lock` and `--take-over` but not when the lock is released, and PLAN-DESIGN holds its own run lock until `status --final` (line 393); this design has the first verb of each invocation take it and `finish`, or the stopping verb, release it. Why: this skill's normal path ends at a wait and resumes later, often from another session; a lock held across the wait would make every resume need `--take-over`.
- **DV-A4. Only `preview` reads `rollover.json`.** REQ 2's file table lists `preview` and `apply` as readers of `rollover.json` and `handmade.json`; this design keeps `apply` off `rollover.json`: `apply --rollover` reads only the bound `changes.json`, and `apply --handmade` reads `handmade.json` because that file is the hand-made line's bound file. Why: REQ 3's S7 row names `changes.json` as its input, and a write must follow only a file the approval's digest covers (REQ 7).
- **DV-A5. The rollover line binds every change to an existing task.** REQ 7 describes the rollover line as covering the old items' actions and `close-duplicate` rows, and REQ 4 ("A re-run for the same iteration") leaves open which line approves a re-run's update, same-iteration reassign and close rows; this design puts all of them in `changes.json` under the rollover line, and the push line covers creates only (D13, 5.4). Why: REQ 10 splits the transport's allow-lists the same way (the push step may `POST` only to the target list; the rollover step may `PUT` and comment `POST` only on the task ids of `changes.json`). Section 10's answer sentence for the rollover line names these rows too.
