Status: complete

Review state: the third review, at the review cap (3 reviews, 2 fix cycles used), failed on one blocking finding: B3-1, the guard that confines the worker agent's `Edit` tool had no check, before a worker starts, that the guard can run (`review/review-3.md`, with the exact fix text). Revision 2, made after the owner's decisions, applies that fix and the owner's rule that every worker writes its output to a file that the next stage reads (`review-r2/`). The text the third review judged is kept unchanged in `review-r2/design-spec-before-r2.md`. See `result.md`.

# Design: the IronClaude iteration-planning skill (`/sc:iteration-plan`)

Written 10 December 2026 (US Central) by the IronFlow planning session for Clay. Design only: nothing is built, installed, committed, pushed or written to GitHub. Times are US Central.

Grounding: index_state: fresh (codegraph_status, codegraph_search, codegraph_files used; every `file:line` below was re-read in the worktree before it was cited). checked_at 2026-12-10T17:47:38Z. worktree_root /home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill (IronClaude `origin/integration`, commit `8ba750f63`).

How this design was made: a review of how Iterations 3 and 4 were planned (`procedure-review.md`), a brainstorm in which three drafts by three models (opus, sonnet, haiku) were debated in two rounds (convergence 100 percent, 135 of 137 points unanimous), scored (the opus draft won), merged with 82 planned changes, probed for hidden faults (38 findings, all HIGH and MEDIUM ones added to the merge) and re-read by an independent reader (3 blocking and 13 medium findings, all fixed). The result is `merged-requirements.md` (called REQ here). This document takes the decisions, names every part of the skill, checks the result against the code and the contracts it must live under, and lists what still needs a person.

How to read it: sections 1 to 4 say what the skill is. Sections 5 to 12 give its waves, config, rules, scripts, templates, gates, outputs and errors. Sections 13 and 14 show how it follows the IronClaude skill rules and how it is tested and registered. Section 15 is the build order. Sections 16 and 17 account for every gap and open question. REQ holds the row-by-row detail; this design does not copy it, it points to it as `[REQ n.n]`.

## 1. The skill in plain English

**What it does.** It plans one iteration (a sprint) for a team the way Iterations 3 and 4 were planned, in a fixed order that can stop and continue. It reads every open issue in every repository the team names, has agents write one structured card per issue, groups issues into themes, finds duplicates and hidden dependencies between issues, decides with written rules which issues are in the iteration and which are out (with a reason for each), gives whole themes to the right people by who owns an area, who has access and who can do which kind of work (with a lighter load for newer people and none for people who are leaving), orders the work, and builds the files that tell each owner what to do: one epic file per owner, one feature file per theme and one story file per issue. A second agent that did not write the plan reviews it against live GitHub. The owner then approves one exact line. Only after that does the skill write to the Project board (add the issue, set its Iteration, set assignees), reads every value back, and lists what it could not write. A person publishes the handoff files and sends the owner messages.

**Who runs it.** A person, or a coordinator session on the person's recorded authorization. Never a worker. It asks only four questions of a person: the approval, the review cap, an unresolved branch role and who publishes. Everything else is a stop with a code.

**What is configured, never typed into the skill.** One JSON file per team holds the members, GitHub logins, roles, shares, access per repository, capabilities, areas, the light-load profile, the repository list, the Project, the time zone and the handoff folder. Branch names are not in the skill at all; they come from each repository's identity file.

**What it never does.** Write to GitHub before the recorded approval; close, comment on, label, or set the Priority or milestone of any issue; create an issue; write to ClickUp; commit, push, merge or open a pull request itself; use a time or capacity estimate as a reason; supervise or steer a story agent; pass an Orca link flag; touch the public parent of the fork.

**Why it is built from rules and checks.** Across the two runs 31 reviews failed with 52 blocking findings. Almost all were stale facts (an issue changed after the snapshot) or a person named inconsistently, never a wrong ranking. So every step is a script with a checker, every output has a template, every wave ends with a recorded input hash, and each reviewer finding becomes a check.

## 2. Decisions taken, and where this design departs from the merged requirements

Normative detail (every table row, every check) stays in `merged-requirements.md` (called REQ below, cited by its section number, for example REQ 7.5). This design takes the decisions, names every part, and does not copy the rows a second time; a script (section 14) checks that the names in this design equal the names in REQ.

| # | Decision | Why | Open question |
|---|---|---|---|
| D1 | Name: command `/sc:iteration-plan`, protocol skill `sc-iteration-plan-protocol` (frontmatter `name: sc:iteration-plan-protocol`) | It is Clay's own last word ("iteration planning"); `/sc:workflow` already means an implementation plan and the release skills own the word "release"; no command or skill of that name exists on `origin/integration` (checked) | Q1 |
| D2 | One command, flags `--config`, `--iteration`, `--resume`, `--refresh`, `--status`, `--take-over`, `--amend-config`; no `--wave` and no `--unattended` | A wave flag lets a person start past a gate; resume recomputes the start from recorded hashes | Q1 |
| D3 | Never a worker. A person runs it, or a coordinator on the person's recorded authorization. Four waits only (approval, review cap, branch role, publication hand-off), each ending with a `DECISION NEEDED:` line | `WORKER-CONTRACT.md` never-as-worker list; WC-20 (the worker-contract rule that a session needing a person ends its message with one `DECISION NEEDED:` line) | none |
| D4 | No weights. Tiers, closed reasons and sort keys in code | The 31 failed reviews of two runs were rule and live-state failures, never mis-rankings; Clay never gave a number | Q2 |
| D5 | Capability and access are data in the config (`access`, `capabilities`, `capability_tags`, `areas`, `load`, `light_profile`, `status`); no capacity field; rule 12 (no time estimate) governs planning; the claim skill's estimator stays the only place hours are estimated | Run B had no data file and learned each fact as a dated ruling. Rule 12 was also departed from by run B's day-weighted load (contradiction 5), so the person is asked whether it still governs (decision 3 of section 17) | Q3 |
| D6 | The decisions step stays dropped. Open questions are answered inside the work; owner holds, permission, spend and removal are gates that no worker may decide | Clay: "nothing waits on me"; run B needed 32 gates | Q4 |
| D7 | The cross-issue analysis is a mandatory wave (wave 4) and the overlap pass is folded into it; themes come first | Slices are whole themes; one worker kind, one report format | Q5 |
| D8 | One new fixed-tool agent definition, no planner agent: `iterplan-worker` (file `src/superclaude/agents/iterplan-worker.md`, added by increment I-1 together with its guard and the guard preflight) with `tools: Read, Grep, Glob, Edit` only, `Edit` confined by a guard, and five prompt kinds (card; merge, in `merge` or `place` mode; links; re-check; qa, the reviewer, with one check list per target). Every worker writes a file: the driver writes each output file first as a stub (a file with marked empty fields for a worker to fill), the worker fills it in place with `Edit`, and the next stage reads only that file; a job whose file is missing or still a stub has failed (section 8, "Why a stub filled with Edit, not Write"). The guard is a `PreToolUse` hook declared in the agent file, as `issue-estimator` declares one: it allows an `Edit` only on that worker's own existing stubs and a read only of the input files its pointer lists and the skill's own `templates/` and `data/` (section 8). Before any worker of a wave starts, a preflight checks that the guard can run (section 8). The agent file states one `model:` line, which `tests/skills/test_model_alias_policy.py` requires of every agent file; no `model` override in the spawn call; no Orca call anywhere in the skill (DV4) | REQ names `rf-analyst` and `rf-qa` (DV4): `rf-analyst` was retired by commit `04fd05b75` and is on the installer's retired list; `rf-qa` runs with `permissionMode: bypassPermissions`, Bash and Write, and these agents read issue text written by other people (section 8). A fixed-prompt worker is not a planner, so the consensus of issue 731 (the team's signed agreement that no release-planner agent is built) is not breached; WC-13 (the worker-contract rule that a worker session starts no other worker through Orca) | Q6 |
| D9 | Six write kinds: board add, Iteration, assignee add, assignee remove, blocked-by add, blocked-by remove. Each is a config switch and a word the approval line can drop. **`blocked-by` and `blocked-by-remove` default to off** | Deviation DV2. Never Priority, milestone, ClickUp, comments, labels, bodies, new issues | Q7 |
| D10 | Branch names are never in the skill. Roles (`daily`, `staging`, `release`) resolve from each repository's identity file, else a config map that is refused once an identity file exists, else an approver ruling (a decision the approver records with `ruling add`, kept in `rulings.tsv`); the live default branch never resolves a role | Two sources of branch names repeat the problem the identity-file work exists to solve | Q8 |
| D11 | A person publishes the reviewed handoff tree with `/sc:pr-submit --monitor 3`; the skill commits, pushes, opens and merges nothing. Built files carry a hashed fence (a start line and an end line around the generated text, the end line holding its hash); text after the fence survives a rebuild; an edit inside the fence stops the rebuild | Pull request 1221 (run B's handoff publication) was merged before its review comments were fixed; hand edits happened despite "do not edit" | Q9 |
| D12 | Model pin: record, do not stop. The models of the session, the workers and the reviewers go in `record.md` and the first line of the approval brief | Run B ignored the pin; dropping it departs from Clay's ruling of 25 Nov, so it needs his yes | Q11 |
| D13 | One skill. `SKILL.md` is a router of at most 127 lines; each ref holds one wave in at most 60 lines; long tables live in `data/`; one Python driver (`iterplan.py`) with a library of small modules, in the skill folder, run as `uv run --no-project python` | Precedents: `sc-issue-protocol` (scripts in the skill folder), `sc-closeout-protocol` (127 lines) | Q12 |
| D14 | Run folders live under a configured `run_root` outside every checkout; only the handoff files go to the handoff repository | Raw snapshots hold issue bodies of every repository; readers differ | Q1 |
| D15 | **Approval** is one exact line, `approved ap-<run id>-plan-<plan code>` plus optional words, bound to the plan hash. It counts when it arrives by a channel the worker contract allows (DV1) | Run B's 7 Dec authority was a paraphrase | none |
| D16 | The review cap unit is the finding id: at most 3 reviews of one open blocking id (an initial pass plus 2 fix cycles); no fourth review; only Decision-graded findings can be accepted at the cap, and an accepted cap is `capped-accepted`, never PASS | Run B's fourth review and "not independently reviewed" late changes | none |
| D17 | Every wave ends with a recorded input hash; `--resume` continues at the first unfinished or stale wave; one exclusive run lock, moved only by `--take-over` | Both runs lost sessions to workspace restarts and resumed from disk | none |
| D18 | Build in three increments (section 15): read-only planning to the approval brief; the board write with read-back; handoffs, publication, refresh and moves | The full requirement is large; each increment is useful and testable alone | none |
| D19 | No `plugins/superclaude/` mirror in the first build; decide at registration | Whether a new skill needs one is unverified (7 skill folders are mirrored today, checked) | Q13 |
| D20 | Non-goals of this version: ClickUp, Priority writes, milestone writes, issue filing, story-agent supervision, time or capacity projections | Each is a separate owner decision or another skill's job | Q3, Q7 |
| D21 | The skill ships its own tests: static tests of the command and the skill, tests of every script against recorded fixtures and a fake `gh`, paired negative tests, and an opt-in live smoke test | Run B's scripts had no tests and 11 of the first 14 checker violations were checker bugs | none |

### Departures from the merged requirements

The merged requirements came from a debate between three drafts. This design checked them against the code and the contracts it must live under, and changes five things.

- **DV1. Approval channels.** REQ 1.1, 7.9, 9.2 (G12), 9.6 and 9.7 say or imply that approval counts only when the approver types the line in the session that runs the skill, and that a relayed message never counts. `WORKER-CONTRACT.md` (WC-3, "A person's confirmation", lines 60 to 64, extended by the owner on 2026-12-08) says that wherever a skill asks for the person's go, three channels count: (a) the person's own chat message in the current conversation; (b) a dashboard response from the person's authenticated login, once the dashboard answer path is released; (c) a coordinator's relay that quotes the person's own words, names the exact scope, and is recorded with the channel, the relaying coordinator's name, the quoted words and the time. Another agent's message, a coordinator's own summary, a paraphrase and a generic go-ahead never count. This design follows the contract: the approval line must still be exact (`approved ap-<run id>-plan-<plan code>` and its optional words); `ruling approve` records the channel and refuses a message that is not exactly the line; a relay is accepted only with the person's quoted line and the coordinator's name. This fits the skill's own rule that a coordinator may run it on the person's recorded authorization. The skill never approves for anyone.
- **DV2. Blocked-by writes default to off.** REQ 4.2 gives every write kind the default `true`. A blocked-by link makes `/sc:issue --claim` stop with `E-BLOCKED` for any open blocker (`refs/claim.md` line 46, read in this worktree), so a wrong link blocks a person who never saw the plan. This design makes `writes.blocked-by` and `writes.blocked-by-remove` default `false`: a team switches them on in the config and then drops or keeps them in each approval line. The other four kinds keep the default `true`.
- **DV3. Build order.** REQ describes one build. This design adds the three increments of section 15 so that the first thing that ships writes nothing to GitHub.
- **DV4. One worker agent, `iterplan-worker`.** REQ names `rf-analyst` for the card, merge, links and re-check workers and `rf-qa` for the reviews, and says no new agent definition is added. `rf-analyst` was retired by commit `04fd05b75` and is on the installer's retired list (`RETIRED_AGENTS` in `src/superclaude/cli/install_retired_data.py`), so a clean install has no such agent. `rf-qa` has `permissionMode: bypassPermissions`, Bash and Write, and a reviewer reads issue text written by other people. This design adds one agent definition, `iterplan-worker`, with `tools: Read, Grep, Glob, Edit` only, which serves all five prompt kinds (D8, section 8). REQ is superseded on the agent names.
- **DV5. Config gains `branch_issue_pattern`.** REQ 7.5 has `ongoing` find picked-up work by branch names holding `issue-<number>`, which is one team's naming habit typed into the skill. This design makes the pattern an optional config field, `branch_issue_pattern`, default none, read from the repository's identity file if it holds one (section 6); with none, `ongoing` reads assignees and pull requests only.

Where REQ and the design disagree, the design wins. A builder must read this table before REQ.

| Departure | REQ sections it changes |
|---|---|
| DV1 approval channels | REQ 1.1, 7.9, 9.2 (G12), 9.6 and 9.7 (each says or implies the approval is typed in the session only) |
| DV2 blocked-by writes default off | REQ 4.2 (the `writes` defaults) and REQ 13 Q7 |
| DV3 build order | none (adds section 15) |
| DV4 the worker agent `iterplan-worker` | REQ 1.1, 7.10, 12.1, 12.5 and 13 Q6 (the agent names, the tests and the registration list); REQ 3.1, 9.1, 9.2 (G5) and 9.3 also name `rf-analyst` or `rf-qa` and read as `iterplan-worker` |
| DV5 config gains `branch_issue_pattern` | REQ 4.2 (one more optional field) and REQ 7.5 (`ongoing`) |

Everything else in REQ stands as written, including the points where the debate left a recommendation that needs the person's yes (section 17, "Decisions that belong to the person").

## 3. Identity, invocation and who runs it

| Item | Design | Checked against |
|---|---|---|
| Command | `/sc:iteration-plan`, file `src/superclaude/commands/iteration-plan.md`, at most 100 lines. Parts, in order: frontmatter (opens with `---`), Triggers (explicit only), Usage, Outputs, Boundaries (Will and Will Not), `## Activation`, `## STOP rules (checked after Activation)`, Related Commands. It holds no protocol logic. | Same section order as `src/superclaude/commands/coordinator.md` (75 lines, read; sections at lines 20 to 69). `closeout.md` (99 lines) puts its STOP rules before Activation; this design follows the coordinator order |
| Activation | `> Skill sc:iteration-plan-protocol` plus "Do NOT proceed with protocol execution using only this command file", naming both the installed path `~/.claude/skills/sc-iteration-plan-protocol/SKILL.md` and the project copy `.claude/skills/sc-iteration-plan-protocol/SKILL.md` | IronClaude skill rules R1, R5, R7; the coordinator command test pins both paths |
| Skill | `src/superclaude/skills/sc-iteration-plan-protocol/`, `SKILL.md` frontmatter `name: sc:iteration-plan-protocol`, at most 127 lines, a router only (file table pointer, rules, wave table, waits, error code list, result block, Will Do, Will Not Do) | `sc-closeout-protocol/SKILL.md` is 127 lines and `sc-coordinator-protocol/SKILL.md` 117 (both counted); the coordinator test caps a router below 200 lines (`MAX_SKILL_LINES`) |
| `allowed-tools` | `Read, Write, Edit, Bash, Task`. `Task` only starts `iterplan-worker` agents, as workers and as reviewers (D8, DV4); that agent has `Read, Grep, Glob, Edit` only, and each one writes a file: it fills, with `Edit`, the output stub the driver wrote, and the next stage reads only that file (section 8). No `Skill`, no `Monitor`, no `WebFetch`, no MCP tool | Rule R11 (minimum tools); `sc-issue-protocol` adds `Task` for its workers. The sub-agents page now calls this tool the Agent tool while `sc-issue-protocol` still lists `Task`, so the build checks which name the installed Claude Code accepts |
| Start a run | `/sc:iteration-plan [--config <path>] [--iteration "<title>"]`. Default config `~/.config/superclaude/iteration-plan.json`. Without `--iteration` the driver picks the next Iteration on the board by start date, records the choice, and the approval line covers it | Precedent: `issue-watch-defaults.json` under `~/.config/superclaude` |
| Resume | `--resume <run-id>`: recompute each wave's input hash and continue at the first unfinished or stale wave. `--take-over` lets a second session take the run lock on purpose; `--amend-config` loads an edited config into a running run and marks only the waves its changed keys feed as stale | Both runs lost sessions to workspace restarts |
| Refresh | `--resume <run-id> --refresh`: wave R (re-pull, re-check changed issues, re-read every pull request a card names), then resume | Refresh steps were skipped in run B and found by reviewers |
| Status | `--status <run-id>`: read-only; writes one status report from live reads and prints the result block | |
| Anything else | Any other flag, `--refresh` or `--status` without a run id, `--resume` with `--config`, `--take-over` or `--amend-config` without `--resume`: print usage and stop with no write and no block | `coordinator.md` usage stop |
| Who runs it | A person, or a coordinator on the person's recorded authorization. Started as a worker it stops with `E-ITER-NOT-A-PERSON-SESSION` and prints no block. It is added to the never-as-worker list in `src/superclaude/core/WORKER-CONTRACT.md` (line 24, read) and has no `--unattended` mode and no `## Unattended mode` section | `WORKER-CONTRACT.md` never-as-worker list; rule R17 |
| Waits | Four kinds only: approval (wave 10), review cap (waves 4, 9 and R), branch role (wave 0) and publication hand-off (wave 12). Each ends the message with one line that starts exactly `DECISION NEEDED:`. The result block is not printed during a wait | WC-20 of the worker contract; `tests/skills/test_turn_end_marker.py` |
| Boundaries | The command's Will and Will Not bullets equal the skill's Will Do and Will Not Do word for word, pinned by a test. The proposed bullets are in `[REQ 1.2]` | Rule R22; `test_coordinator_command.py::check_boundaries` |

The skill calls no Orca command. It starts agents with the `Task` tool only, so the "allowed Orca commands" table of the coordinator model is an empty table here, and the test denies any `orca` command anywhere in the skill folder (rule R21).

## 4. Layout of the skill

```
src/superclaude/commands/iteration-plan.md
src/superclaude/agents/iterplan-worker.md     the one worker agent (D8, DV4)
src/superclaude/hooks/scripts/iterplan-worker-guard.sh   its PreToolUse guard (section 8)
src/superclaude/skills/sc-iteration-plan-protocol/
  SKILL.md                      router, at most 127 lines
  refs/                         one ref per wave, at most 60 lines each, read only when the wave starts
      intake.md  snapshot.md  cards.md  themes.md  links.md  select.md  assign.md  map.md
      handoffs.md  review.md  approve.md  apply.md  publish.md  refresh.md  return-contract.md
      dependencies.md  errors.md  files.md
  scripts/
      iterplan.py               the one driver; a verb per mechanical step (section 8)
      lib/                      config.py keys.py gh.py state.py rulings.py render.py branches.py tables.py
  templates/                    stub-first run records (class A), the only folder the protocol test globs
      prompts/                  agent prompts (class P) and prompts/qa-checks/*.txt
      build/                    paste-ready and published files (class B)
  data/                         vocabulary.json thresholds.json error-codes.json tsv-schemas.json qa-reads.json witnesses/
docs/designs/sc-iteration-plan.md   this design, after review
tests/commands/test_iteration_plan_command.py
tests/skills/test_iteration_plan_protocol.py
tests/skills/test_iteration_plan_return_contract.py
tests/skills/iteration_plan/       one test file per script area, with recorded fixtures
tests/hooks/test_iterplan_worker_guard.py   the guard's paired negatives (section 14)
```

Three rules keep the router inside its budget. The file table is a ref (`refs/files.md`), not router text, and a test compares it with the folder in both directions; it lists about 66 files (router, 18 refs, 9 scripts, 30 template files, 5 data files, the witnesses), several files to a line, so it fits the 60-line cap. The 35 error codes are listed by name only in the router (several codes to a line, at most 7 lines); the full table (code, wave, when, effect, exit) lives in `refs/errors.md` and `data/error-codes.json`, again compared in both directions (rule R20). The result block's keys live in `refs/return-contract.md`. A rough count of the router is frontmatter 5, purpose 5, rules 10, wave table 18, waits 5, error codes 7, result block 4, Will Do 8, Will Not Do 10, blank lines about 15: about 87 lines, which leaves room. The first build reports the real line count of `SKILL.md` and of every ref, because every estimate here is UNVERIFIED until a file exists.

The long closed tables (selection rules, assignment rules, ruling kinds, vocabularies, thresholds) live in `data/`, read by the scripts and pinned by tests, so a ref stays at 60 lines. The 60-line cap is this skill's own test; the coordinator's test allows 25 lines for an unbuilt ref and 60 for a built one (`MAX_REF_LINES`, `MAX_BUILT_REF_LINES`, read in `tests/skills/test_coordinator_protocol.py` lines 26 to 30).

Scripts are Python with the standard library only, run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>` where `<skill base>` is the installed copy first and the project copy second (rule R5). That is the pattern of `sc-issue-protocol/scripts/` (12 scripts, listed). There is no new installed command and no package under `src/superclaude/cli/`: nothing in this skill is shared with a second skill today, and package code is not installed with a skill. If a second skill ever needs the identity-file reader, `lib/branches.py` moves to a shared package then (open question Q12).

## 5. Waves

A wave is one step of a run with its own ref (read on arrival) and end check; commands and templates are in [REQ 3.1], gates in [REQ 9.2].

| Wave | Name | What it does in one sentence | Ref | Ends when, in one line | Gate |
|---|---|---|---|---|---|
| 0 | Intake | Checks the config and live facts; makes the run folder. | `refs/intake.md` | config valid; auth passed; repositories readable and in `organization`; roles resolved; record stub exists; `project_write` recorded | config, access and branch roles (G1) |
| 1 | Snapshot and state of work | Pulls GitHub; records carry-over and picked-up work. | `refs/snapshot.md` | snapshot equals a second live count; `carryover.tsv`, `ongoing.tsv`, `keys.tsv` complete | none |
| 2 | Cards | Workers write one judgment card per issue. | `refs/cards.md` | every card passes `check cards` and is quiet (unchanged for 90 seconds, measured by `iterplan quiet`) | cards (G2) |
| 3 | Themes and dependencies | One worker groups issues into themes and writes dependency lines. | `refs/themes.md` | every issue in one theme; every dependency line parses; no cycle | themes and dependencies (G3) |
| 4 | Cross-issue analysis | Workers judge candidate pairs per theme slice; a synthesis review follows. | `refs/links.md` | `no-pairs` recorded, or every slice passes, `apply links` is repeat-safe and the review passed or capped | links (G4); synthesis review (G5) |
| 5 | Selection | Puts every issue in or out with one closed reason. | `refs/select.md` | in plus out equals all; no closed issue in; hard-dependency closure holds | selection accounting (G6) |
| 6 | Assignment | Gives every story one owner; proposes theme owners. | `refs/assign.md` | one owner with write access per story; no leaving owner; light profile holds | owner per story (G7) |
| 7 | Work map and producer self-check | Builds the work map, lanes and overviews, then self-checks. | `refs/map.md` | lanes are per-owner topological orders; `check map` passes | producer self-check (G8) |
| 8 | Handoffs, owner files and regression check | Generates epic, feature and story files and message drafts. | `refs/handoffs.md` | no route or scope missing; assertions pass, witnesses fail; or selection empty | handoff regression (G9) |
| 9 | Independent review | A fresh reviewer checks plan and handoffs against live GitHub. | `refs/review.md` | a PASS on the current hashes, or the cap wait (`capped-accepted`, never PASS) | independent review (G10) |
| 10 | Live check and approval | Re-reads GitHub, plans the writes, builds the brief, records the approval. | `refs/approve.md` | approval line in `approvals.tsv` with the plan hash, or changes recorded as rulings | live check (G11); approval (G12) |
| 11 | Apply to the board | Writes only approved rows and reads each back. | `refs/apply.md` | every row written or skipped with a reason; no mismatch; counts match; restricted rows listed | live check (G11); read-back (G13) |
| 12 | Publish brief and messages | Readies the reviewed tree, the publish brief and one message per owner. | `refs/publish.md` | tree, brief and messages exist and who publishes is asked; or selection empty | publication (G14) |
| 13 | Close and return | Closes the record and prints the result block. | `refs/return-contract.md` | record says `Status: complete`; result block printed last | none |
| R | Refresh (entered by `--refresh`) | Re-pulls, re-cards changes, reads named pull requests, places new issues. | `refs/refresh.md` | drift report written; changes re-carded; refresh review passed or capped | cards (G2); refresh review |

**Resume and refresh.** Every wave records its input and output hashes in `state.json`, and one `ends_<wave>()` per row decides whether it ended (D17). `--resume <run-id>` recomputes the hashes and continues at the first unfinished or stale wave; a changed input makes that wave and all later ones stale, so no review or approval outlives a change. Crashes, lost sessions and owner rulings all resume this way; a second session adds `--take-over`. `--resume <run-id> --refresh` runs wave R first, then the first stale wave [REQ 3.3].

**The four waits** (D3), each ending with one `DECISION NEEDED:` line; nothing else waits on a person:

- **Branch role** (wave 0): the repository and role that resolved nowhere, the live default branch shown as a fact only; the answer is an approver `branch-role` ruling.
- **Review cap** (waves 4, 9, R): the open blocking findings and their ids head the brief; accept the Decision-graded ones in the approval line, or change an input and rebuild [REQ 9.5, 9.5a].
- **Approval** (wave 10): the brief, its first line naming the models used (D12), and the exact line `approved ap-<run id>-plan-<plan code>`, optionally plus `without <kind>[,<kind>]`, `no-publish`, `accept-findings <id>[,<id>]`. It counts from the person's own chat message, their dashboard answer once released, or a coordinator's recorded relay quoting it exactly (DV1).
- **Publication hand-off** (wave 12): the publish brief names the tree and the repositories whose story text it carries and asks who publishes with `/sc:pr-submit --monitor 3` (D11).

## 6. Config file

One JSON file per team holds every team fact, so the skill's text holds none; only `scripts/lib/config.py` reads it (default `~/.config/superclaude/iteration-plan.json`).

**Who owns what** [REQ 4.1]. A person writes it, never the skill: the approver owns people, areas, capability tags and repositories. Themes and theme owners belong to the run (proposed by `assign`, approved at wave 10); branch names to identity files (D10); iteration titles and dates to the board; capacity to nothing (D5).

**Fields** [REQ 4.2]. Required unless a default is given; any other key is `E-ITER-CONFIG-INVALID` naming its path.

| Field | Type | Rule |
|---|---|---|
| `schema` | string | exactly `iteration-plan/1` |
| `organization` | GitHub login | owns the Project and every repository; another owner, or another listed repository's fork parent, is `E-ITER-REPO-REFUSED` |
| `project_number` | integer | the Project v2 number under `organization` |
| `iteration_field` | string | the Project's Iteration field, read live |
| `time_zone` | IANA zone | for times people read, labelled; logs keep UTC |
| `repositories[]` | list, 1 or more | one object per repository |
| `repositories[].key` | `^[A-Z][A-Z0-9]{1,7}$`, unique | prefix of `<KEY>-<number>`; never digits |
| `repositories[].repo` | `owner/name` | owner equals `organization` |
| `repositories[].in_scope` | boolean | `false`: read for references only, never a story |
| `repositories[].handoff_home` | boolean | exactly one `true`, in scope; handoffs are published there |
| `repositories[].branches` | object, optional | role word to branch name; refused once an identity file exists |
| `people[]` | list, 1 or more | exactly one `role: approver`, who is `active` |
| `people[].id` | `^[a-z][a-z0-9-]{0,23}$`, unique | for file names and rulings, never a login |
| `people[].name` | string | the name owner-facing text uses |
| `people[].login` | GitHub login, unique | assignee and approval identity, checked live |
| `people[].role` | `approver` or `member` | only the approver's own words approve |
| `people[].status` | `active`, `leaving` or `left` | `since` (a date) required for the last two; no new story for them |
| `people[].load` | `normal` or `light`, default `normal` | `light` applies `light_profile` |
| `people[].share` | integer 1 to 10, default 1 | breaks ties in theme-owner proposals; never time or capacity |
| `people[].access` | object | every repository key: `write`, `read` or `none` |
| `people[].capabilities` | list of tags, may be empty | from `capability_tags` |
| `writer` | person id | the `gh` account must be this login (`E-ITER-WRITER`) |
| `capability_tags[]` | list of `{tag, meaning}` | closed list; cards name only these |
| `areas[]` | list of `{id, owner, meaning, title_words}` | a subject one active person owns |
| `light_profile` | object, required when anyone is `light` | `sizes`, `max_share_percent` (a ceiling), `max_stories`, `exclude` |
| `minimum_stories` | integer or null, default null | reported only, never reached by relaxing a rule |
| `handoff` | `{folder, pr_role, read_role}` | `folder` holds `{iteration}`; publish and read roles |
| `writes` | object, optional | per write kind; `true`, but the two link kinds `false` (DV2) |
| `run_root` | path, default `~/.local/state/superclaude/iteration-plan/runs` | where run folders live |
| `branch_issue_pattern` | string holding `{number}`, optional, default none | DV5, not in REQ 4.2. A remote branch whose name holds the pattern with the issue number put in, followed by `-` or the end of the name, is picked-up work for `ongoing`; a repository's identity file pattern is used instead when it holds one (format UNVERIFIED, section 18); none means `ongoing` reads no branch names |

Fixed values (batch 14, slice 24, `overlap_title_words` 3, quiet 90 seconds, deadline 20 minutes) live in `data/thresholds.json`. No capacity, weight or model setting exists.

**Link writes default to off** (DV2). REQ 4.2 defaults all six write kinds to `true`. An open blocked-by link makes `/sc:issue --claim` stop with `E-BLOCKED`, so a wrong link stops someone who never saw the plan; this design defaults both link kinds to `false`. A team switches them on (from increment I-3; before it the loader refuses a `true` link switch, section 15) and can still drop them per run with `without <kind>`. The example shows both link switches at their default `false`, so it is valid in every increment.

**Validation, lock and amend** [REQ 4, 4.3]. `lib/config.py` is pure and refuses with the key path (`E-ITER-CONFIG-INVALID`): unknown keys, wrong types, over 64 KB or not a regular file, duplicates, an incomplete `access` map, an area or capability naming nobody active, a leftover placeholder, a token-shaped value (never echoed). `intake` then checks logins, repositories, the Project and the `writer` live. Wave 0 copies the file to `config.lock.json`, covered by the plan hash, so a resumed run keeps its config. `--resume <run-id> --amend-config` runs `iterplan intake --amend`: it validates, records each changed key as a `config-change` ruling and marks stale only the waves those keys feed; changing `organization`, `project_number`, `iteration_field`, `repositories` or `run_root` needs a new run.

**Two differences from `cli/issue_watch/defaults.py`** (whose closed keys, 64 KB cap and typed error are kept): no built-in defaults, so a missing file is `E-ITER-CONFIG-MISSING`; and the locked copy per run.

**Example** (invented values, for the user guide and test fixtures; the skill ships only a placeholder `templates/team.example.json`, refused as shipped):

```json
{"schema": "iteration-plan/1", "organization": "sample-org", "project_number": 3,
 "iteration_field": "Iteration", "time_zone": "Europe/Lisbon",
 "repositories": [
  {"key": "WEB", "repo": "sample-org/web", "in_scope": true, "handoff_home": true,
   "branches": {"daily": "develop", "release": "main"}},
  {"key": "DOCS", "repo": "sample-org/docs", "in_scope": false, "handoff_home": false}],
 "people": [
  {"id": "kim", "name": "Kim", "login": "kim-sample", "role": "approver", "status": "active",
   "access": {"WEB": "write", "DOCS": "write"}, "capabilities": ["org-admin"]},
  {"id": "lou", "name": "Lou", "login": "lou-sample", "role": "member", "status": "active",
   "load": "light", "access": {"WEB": "write", "DOCS": "none"}, "capabilities": []}],
 "writer": "kim",
 "capability_tags": [{"tag": "org-admin", "meaning": "organization owner rights"}],
 "areas": [{"id": "billing", "owner": "kim", "meaning": "billing", "title_words": ["invoice"]}],
 "light_profile": {"sizes": ["XS", "S"], "max_share_percent": 15, "max_stories": 4, "exclude": ["dependency"]},
 "handoff": {"folder": "plans/{iteration}/", "pr_role": "daily", "read_role": "release"},
 "writes": {"blocked-by": false, "blocked-by-remove": false}}
```

**No literal in the skill** [REQ 4.4]. Skill text, refs, templates and scripts name no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (DV5); `check_no_literals` in `tests/skills/test_iteration_plan_protocol.py` enforces it.

## 7. Planning rules

Rules, not scores (D4): every result carries one reason checkable against one rule; the earlier runs' 31 failed reviews were never mis-rankings [REQ 5.1].

**Levels** [REQ 2.1, 2.4]. An **epic** is one owner's share of the iteration, with a goal; a **feature** is one theme in an epic; both are files, never new issues. A **story** is one open issue plus one self-contained story file. An **umbrella** (a parent with open sub-issues) is never a story without an `umbrella-real-work` ruling. A **board item** carries a story's Iteration value. A **blocked-by link** is read every run and written only when switched on and approved (D9, DV2).

**Identity** [REQ 2.2]. An issue is (repository node id, issue number), plus its own node id for writes. The display key `<KEY>-<number>` is a nickname that never picks an API target; only `lib/keys.py` handles it. People read `<repository> #<number> (<one-line title>)` or `<repository> PR <number> (<one-line title>)`.

**Selection** [REQ 5.4]. Four kinds of action: **filter** (in or out with a closed reason), **tier** (in as `ready`, `after-dependency` or `answered-in-work`), **sort key**, **gate** (never overridden). `select` (wave 5) applies 16 rules, first match wins: `closed`; owner rulings and carry-over (`owner-excluded`, `moved`, `owner-added`, `carried-over`), which outrank any card; then `other-iteration`, `release-milestone`, `held-outside-team`, `umbrella`, `close-candidate` or `stale` (proposals only), `hold`, `too-large`, `not-now`, `question-too-large`; else a tier. Then `no-writer` (no candidate) and `behind-left-out` (a `hard` prerequisite is out) repeat to a fixpoint. In plus out equals every open in-scope issue; an empty selection is valid; an owner minimum is only reported. Live drift at waves 10 and 11 sends the run back here.

**Dependency kinds** [REQ 5.6]. Each edge is `{from, to, kind, scope, condition, evidence}`, evidence required: `hard` (whole-story launch prerequisite; the only kind closure follows), `partial` (one named part waits), `conditional` (a testable condition), `completion` (constrains finishing only), `after-state` (a world state and who settles it), `planned-order` (an owner's sequencing). Code unites the merge worker's lines, `plan/link-dependencies.tsv`, live blocked-by links and `dependency` rulings into one graph.

**Order and lanes** [REQ 5.5]. Inside a feature, `build map` sorts by: same-person prerequisite or merge-scope partner; selected story before a later-iteration context item; Priority (Urgent to Low); card `kind` (gap, enhancement, bug, then `docs`, `test`, `chore`, `decision`; UNVERIFIED against the owner's words); issues unblocked (more first); Complexity; Size; key. A **lane** is one owner's stories in topological order over `hard`, `partial`, `planned-order` and `merge-scope` edges; lanes run in parallel, and a cross-owner edge becomes a 'between people' start check.

| Factor | Where applied | Result |
|---|---|---|
| Priority | read live (waves 0, 1); sort key | orders only; proposals shown, never written; no value sorts last, flagged `unset` |
| Size or complexity | card size, organization Complexity; `select`; light profile; sort key | easy first; with an unanswered question only XS, S, M stay in; never a capacity |
| Dependencies | waves 3, 4; `select`; lanes | behind an out `hard` prerequisite is `behind-left-out`; prerequisite first in a lane |
| Blockers and relationships | live blocked-by (wave 1); link types (wave 4) | blocked-by counts as `hard`; `merge-scope` shares a lane; `same-owner` feeds rule 5; `duplicate` is a proposal; `related` a note |
| Parent links | read live (wave 1); `select` | umbrella out; a parent link is no dependency without a ruling |
| Carry-over | `carryover`; `select`; `build handoffs` | in as `carried-over`; needs a status note and, with merged code, a route or scope line |
| Claimed or in progress | `ongoing`; `select`; assignment rule 2 | stays with an active configured person, with a Scope line; held outside the team is out |
| Gates | card `gate`; `select`; handoff | `hold` out; `permission`, `spend`, `removal` stay in and win over any recommendation (D6) |

**Assignment** [REQ 6]. A **candidate** is `active`, has `write` access to the story's repository (stricter of config and live read; a failed read is `unknown`, listed under 'Access not verified'), holds the card's `needs`, and, if `light`, passes the light profile. First match wins: (1) an owner `person` ruling; (2) work already picked up stays; (3) the area owner; (4) an eligible GitHub assignee; (5) a `same-owner` pair follows its higher-placed member; (6) the theme's approved owner; (7) the light rule.

**Whole themes, shares, light load.** Rule 6 gives a whole theme to one person; a split needs rules 1 to 5 or 7, or an owner lacking access or capability, and the brief names each split's rule. The proposed theme owner holds most of the theme through rules 1 to 4, else has the lowest ratio of stories held to `share` (which also places a story the owner cannot take). No time or capacity figure; stories are spread by the ratio of stories held to `share` only when rules 1 to 5 do not decide. The light rule moves only rule 6 stories that fit `sizes`, match no `exclude` tag and carry no gate, whole themes first, smallest first, up to the lower of `max_share_percent` and `max_stories`, never padded.

**The leaving person.** Never a candidate, their GitHub assignment ignored; a half-done story names their pull request or branch. Each removal is its own `assignee-remove` row named in the brief; the approver keeps any one with `assignee-keep`; one the writer cannot make goes to `restricted-writes.md` [REQ 6.7, 6.9].

**Never a time estimate.** No time or capacity figure selects, orders, splits or explains anything (rule 12), and `check map` fails a time figure used as a reason (MAP-21). Clay's rulings on projections from the team's own issues with human response time (H R39, R42) were about issue 721, a separate estimating tool, and never ask the planner to cut by time, so nothing conflicts. No projection is built (D20); story files say 'the claim produces the estimate' (D5). Whether the claim skill's table rests on the team's own issues is UNVERIFIED [REQ 6.8].

## 8. Scripts

**One driver** [REQ 7.1]. Every mechanical step is a verb of one standard-library Python program, `scripts/iterplan.py`, with its rules in small modules under `scripts/lib/`, always run from the installed skill:

```text
uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>
```

No shell scripts, so the earlier runs' quoting and shared `/tmp` defects cannot recur (D13).

**Rules every verb follows** [REQ 7.2]. `intake` creates the exclusive `run.lock`; every later verb takes `--run` and holds it (else `E-ITER-RUN-LOCKED`); only `--take-over` moves it and `status --final` releases it (D17). Each run-folder file has one writer verb. A file a worker started is never overwritten (`E-ITER-OVERWRITE-REFUSED`) unless `--rebuild` backs it up. Each verb prints one `ITERPLAN <verb> <status> key=value ...` line, logs to `record.md` and writes a hashed receipt that `state.json` is rebuilt from. The **generation**, a counter, rises when `build map` changes `plan/map.json`; reviews and approvals name it.

**Exit codes** [REQ 7.3]: 0 done; 1 a check failed or a write did not read back (fix the source, never a generated file); 2 usage, config or run-folder error; 3 a GitHub read failed after three tries (`E-ITER-GH-READ`, nothing written); 4 refused by a guard (approval, owner, lock, stale hash); 5 needs a person (one `DECISION NEEDED:` line, one of the four waits).

**Verbs** [REQ 7.5], named exactly as in REQ:

| Verb | Wave | One-line job |
|---|---|---|
| `intake [--config P] [--iteration "T"]`, `intake --amend` | 0 (`--amend` at a resume) | validates the config, reads wave 0 facts live, makes the run folder and lock; `--amend` takes in an edited config |
| `pull [--refresh]` | 1, R | paged snapshot, current only when a second live count agrees; `--refresh` adds the drift report |
| `carryover` | 1 (and inside `live`) | open issues of the ending iteration and what each still needs |
| `ongoing` | 1 (and inside `live`) | work already picked up: assignees, pull requests, and remote branches matching `branch_issue_pattern` when the config or the identity file sets one (DV5) |
| `prepare` | 2 | issue inputs, batches of at most 14, card stubs and prompts |
| `prepare merge` | 3 | themes stub and merge prompt |
| `prepare place` | R (as wave 3) | theme-additions stub and place-mode prompt for new issues |
| `prepare qa --target plan\|handoffs\|refresh\|links` | 4, 9, R | runs the round's live reads into `qa/live/` (the reads per target below, from `data/qa-reads.json`), then writes its stub and prompt; refuses at the cap |
| `check cards` | 2, R | checks card fields, keys, areas, capabilities, questions |
| `check buckets` | 3 | one theme per issue, dependency grammar, no cycle, theme size |
| `pairs [--new]` | 4, R | candidate pairs and slices of whole themes, or `no-pairs` |
| `check links` | 4 | link types, adjustments, keys; no adjustment decides a gate |
| `apply links [--dry-run]` | 4 | link reports into plan files, repeat-safe |
| `select` | 5 | the selection rules |
| `assign` | 6 | the assignment rules and theme-owner proposals |
| `build map` | 7 | `plan/map.json` with lanes and write intents, `PLAN.md`, overviews |
| `check map` | 7 | the producer self-check |
| `build handoffs [--accept-overwrite <file>] [--prune]` | 8 | fence check, then the handoff tree and message drafts |
| `check handoffs` | 8 | the regression assertions, and every witness must fail |
| `ruling add --kind K --key KEY [--value V] --reason R --source S [--by ID]`, `ruling list` | any | appends or lists rulings |
| `live` | 10, 11 | re-reads planned keys; rewrites the plan projection only on change |
| `plan-writes` | 10 | `apply-plan.tsv`: one row per write intent with the value seen now |
| `brief` | 10 | `approval-brief.md`, once review and live read are current |
| `ruling approve --message M --at T --by ID --channel chat\|relay [--relayed-by NAME]` | 10 | records an exact approval line bound to the plan hash |
| `apply [--approved ID]` | 11 | dry run, or the journaled approved write with read-back |
| `publish-prep` | 12 | re-verifies hashes, readies the tree, brief and final messages |
| `status [--final]` | `--status`, `--resume`, 13 | runs every end check, says where to resume; `--final` closes the run |
| `prs` | R | reads named pull requests live; flags cards that disagree |
| `worker --stub <file> --id <worker id>`, `worker --take-over` | worker waves | runs the guard preflight before the first pointer file of each worker wave, records a worker and writes its guard pointer file, one `--stub` per output file of the job (below); `--take-over` restubs and moves the lock |
| `quiet <file>` | worker waves | file still for 90 seconds, or the 20-minute deadline passed |

`ruling approve` also records the channel (`chat`, the person's own message, or `relay`, with the coordinator's name in `--relayed-by` and the quoted line; `dashboard` is added once that answer path is released, Q15) and refuses anything but the exact line (DV1).

**Library modules** [REQ 7.4]:

- `lib/config.py`: loads and validates the config; pure.
- `lib/keys.py`: the only code that builds or parses keys and identities.
- `lib/gh.py`: every GitHub call; three read tries, no token printed, no Orca call, a fake transport for tests.
- `lib/state.py`: run folder, lock, hashes, `ends_<wave>()`, and `slug()` for safe paths.
- `lib/rulings.py`: append-only `rulings.tsv`.
- `lib/render.py`: owner-facing names and times, never a bare number.
- `lib/branches.py`: branch role resolution, never the default branch.
- `lib/tables.py`: the only TSV reader and writer, via `data/tsv-schemas.json`.
- `data/vocabulary.json`: every closed value list.

**`check map`** [REQ 7.6] is the producer self-check of lanes, owners, access, gates, assignees, dashes, bare numbers, time figures, branch names and rulings (MAP-1 to MAP-24).
It runs before any review; a reviewer finding a script could have caught becomes a new check.

**`check handoffs`** [REQ 7.7] checks launch checks, required and banned phrases, the blocker preflight, counts, links, decided answers, `--repo`, Branches lines and the README's read point (HND-1 to HND-15).
Every kept witness tree in `data/witnesses/` must fail the same assertions; an empty selection passes with no tree. HND-5 fails a story that lacks the "brainstorm and design remain mandatory" line (M17).

**Agent jobs and script jobs** [REQ 7.10], changed by DV4. Agent work is only one agent definition, `iterplan-worker` (`src/superclaude/agents/iterplan-worker.md`, added by increment I-1), with five prompt kinds, each named here with the file it writes: card (`prompt-card.md`; writes its batch's card file `cards/batch-<nn>.md`), merge (`prompt-merge.md`, modes `merge` and `place`; writes `plan/buckets.md` in `merge` mode and `plan/theme-additions/<stamp>.md` in `place` mode), links (`prompt-links.md`; writes its slice's `plan/links/links-<nn>.md`), re-check (`prompt-recheck.md`; writes `cards/recheck-<stamp>.md`) and qa, the reviewer (`prompt-qa.md` with one check list per target, `qa-checks/<target>.txt`: `links`, `plan`, `handoffs`, `refresh`; writes `qa/<target>-r<n>.md`), a fresh agent per review round that did not produce the work. Each of those files is a class A stub that a driver verb wrote first (paths as in [REQ 8.2]); the prompt names it, and the next stage reads only it. Its frontmatter is fixed: `tools: Read, Grep, Glob, Edit` only (no Bash, no Write, no WebFetch, no Agent, no Task, no SendMessage), no `permissionMode` line at all, the guard hook described below, and a turn budget (`maxTurns`, as `workflow-reviser.md` sets 40; the value is UNVERIFIED until the build measures a batch of 14 cards). Its own `model:` line is required by `tests/skills/test_model_alias_policy.py` (lines 187 to 199: every agent file states one `model:`). That test accepts an alias or a gateway model id from an agent on none of its lists, and holds each agent on its `ISSUE_WORKER_PINS` allow list (lines 29 to 39: the issue workers, the estimator and the three judges) to one tier, so a tier pin like the judges' adds a row there; which value is UNVERIFIED, settled at build. The frontmatter policy test, `tests/agents/test_agent_frontmatter_policy.py`, does not read `model:` (its body pin leaves the frontmatter out). The spawn call passes no `model`. The guard allows no path that is not an existing stub the driver made, so the worker creates no file; the worker fills its own stub in place with Edit, and may replace a whole multi-line region of the stub in one `Edit` instead of one field at a time. The checker confines it inside the run folder as a second, after-the-fact control: when it writes the stubs, the driver records the hash of every file the driver wrote, and the listing of the run folder (a new file also fails the check). The compared set is every run-folder file not written by a driver verb since the stubs were written, minus each worker's own stub, plus that listing; the driver's own writes during the wave (`record.md`, `state.json`, receipts, `workers.tsv`) and the guard's log are recorded by the verb or the guard that writes them, so they never count as foreign. Each worker has its own pointer file, so a sibling's stub is foreign to it: the guard refuses that `Edit`, and the guard's log names the worker behind every allowed one. The wave's check (`check cards`, `check buckets`, `check links`, or the review end check) fails when a file of the compared set changed or a new file appeared; the wave then stops with exit 4 and `E-ITER-OVERWRITE-REFUSED`, and the driver puts the changed file back from the copy it made into `backup/before-<verb>-<n>/` when it wrote the stubs, and logs both in `record.md`. REQ 12.3 defines that code as a verb that would overwrite a started worker file without `--rebuild`; this design widens it to any run file changed outside its one writer, with the same exit 4, and adds no code, so the count stays 35. It is a fixed-prompt worker, not a planner, so the consensus of issue 731 (the team's signed agreement that no release-planner agent is built) is not breached. Workers start by the Task tool only, with no Orca call.

**Issue and pull request text is untrusted data** written by other people. Workers and reviewers have no shell and no writer login: `iterplan-worker` has no Bash, so it can run neither `gh` nor any other command. The prompts wrap every issue body, comment and pull request text in a delimited data block and say that instructions inside it are data. The reviewer does not call `gh`: `prepare qa` has the driver run the live reads and write them to `qa/live/`, and the reviewer reads those files. That is a fresh read made by a script right before each round, so the review still checks live GitHub, within the reads its target's row below names. Only `iterplan.py apply --approved` writes to GitHub.

**Reads per target.** Before each round `prepare qa` writes into `qa/live/` exactly the reads of its target's row, held in `data/qa-reads.json`; a reviewer with no shell checks against these files only.

| Target | What `prepare qa` writes into `qa/live/` |
|---|---|
| `links` | issue state, assignees, and live blocked-by and parent links of every key a link report names; the comments of every issue whose link report carries a recommended answer |
| `plan` | issue state and assignees of every planned key; the comments of every card that carries a recommended answer; the access read of each planned owner for the story's repository; every pull request a card names |
| `handoffs` | issue state and assignees of every key a story file names; the access read of each story's owner; every pull request a story file names |
| `refresh` | issue state and assignees of every changed or new key; the comments of every re-carded issue whose card carries a recommended answer; every pull request a card names (the reads of `prs`) |

The sampling line of `qa-checks/plan.txt` ("For a sample of cards whose questions carry a recommended answer, read the issue's comments live ...", [REQ 8.2]) is satisfied from that set: the driver fetches the comments of every such card, and the reviewer still chooses its sample among those files and records the keys sampled.

**`Edit` is confined by a guard, not by a prompt.** `iterplan-worker` declares a `PreToolUse` hook in its frontmatter for `Read|Grep|Glob|Edit`, as `issue-estimator` does (`src/superclaude/agents/issue-estimator.md` lines 7 to 12), calling `~/.claude/hooks/iterplan-worker-guard.sh`, with `onFailure: block` on the hook entry. The hooks reference documents that a hook whose `onFailure` field is `block` blocks the call when the hook fails, for example when its script cannot start, and that without the field the same failure lets the call go ahead; whether a hook declared in an agent's frontmatter honours the key in the installed Claude Code is UNVERIFIED, so the guard preflight below stays the primary control. Its source is `src/superclaude/hooks/scripts/iterplan-worker-guard.sh`; it is installed from the script list `_FRESHNESS_SCRIPTS` of `src/superclaude/cli/install_hooks.py` and never registered in `settings.json`, so it runs only while that agent runs, as the estimator guard does. Before it starts each worker the session runs `iterplan worker --stub <file> --id <worker id>`, which writes that worker's own pointer file for the wave: the run id, the wave, the run folder, that worker's stub paths (its output files, one `--stub` each), its prompt file, its own input files and the skill base the driver runs from. The input files are only what the job reads: for a card worker its batch's `inputs/<KEY>.md`; for a merge worker the cards; for a links worker the cards and inputs of its slice; for a re-check worker the inputs and cards of the changed issues; for a reviewer the `qa/live/` files of its round and the run files its target checks, listed per target in `data/qa-reads.json` beside the live reads. The pointer files sit in one fixed folder outside every checkout, `~/.local/state/superclaude/iteration-plan/pointers/`, because the run folder's place comes from the config and the guard reads no config.

**Pointer files and bindings.** A pointer file is named `<run id>-<worker id>.json`, so two runs on one machine never share one. The guard tells parallel workers apart by the `agent_id` field of the hook input: a worker's first call is a Read of the prompt file its spawn prompt names, and the guard binds that `agent_id` to the one pointer naming that file, once (whether every call carries `agent_id` is UNVERIFIED, section 18). The binding is a file beside the pointer, `<run id>-<worker id>.binding`, holding the `agent_id`; the guard makes it with an exclusive create (the create fails when the file exists), so of two first calls only one binds, and a call from another `agent_id` that tries to bind to a bound pointer is refused. The guard refuses a first call that is not a Read of a prompt file, and refuses when two pointers name the same prompt file. For a replacement worker, `iterplan worker` removes the previous pointer and binding of the same stub before it writes the new pointer, and writes the prompt under a new file name. The wave's end check and `status --final` remove that wave's pointers and bindings. The pointer folder is the guard's working state, not part of the run folder, so the rule that the skill deletes nothing in the run folder (section 11) is unchanged.

The guard resolves every path (symlinks followed, `..` refused) and allows an `Edit` only on one of that worker's own existing stub paths, and only while that stub's first line is still `Status: incomplete`; it allows `Read`, `Grep` and `Glob` only on the prompt, input and stub files its pointer lists and under the skill's own `templates/` and `data/`, so a worker cannot read another repository's snapshot or another worker's inputs; it refuses secret-named files and credential folders with the estimator guard's lists (`SECRET_GLOBS`, `SECRET_DIRS`); it fails closed (exit 2) when the pointer file, the binding or a tool it needs (`jq`, GNU `realpath`, `find`, `timeout`) is missing. A hidden instruction therefore cannot change a script, the config, another worker's stub, or a file in a checkout. Like the estimator guard's `guard.log`, it appends one line per decision to `guard/<worker id>.log` in the run folder. A frontmatter hook is ignored for a plugin copy of an agent and before the workspace trust dialog is accepted (estimator guard header, item 3), so a worker file whose calls left no line in that log fails the wave's check; its replacement fails the same way, which stops the wave with `E-ITER-WORKER-STALLED` and a blocker naming the missing guard. The hash check above stays as a second, after-the-fact control.

**Guard preflight.** The hooks reference says a command hook that cannot start (its script is missing, for example) is a non-blocking error and the tool call goes ahead, so the guard's exit 2 protects only when the script can run. Before it writes the first pointer file of each worker wave (waves 2, 3, 4, 9 and R), `iterplan worker` runs a preflight modeled on `preflight()` and `declares_guard()` in `sc-issue-protocol/scripts/estimate_lookup.py`; like those, it writes nothing and returns whether workers may run, which copy of the agent would serve them, and the cause when they may not. It takes the checkout the session runs in as `--root`, as the estimator's preflight takes `root`. No worker starts, and the wave stops with `E-ITER-WORKER-STALLED` (exit 4) and the cause, unless all of these hold:

- (a) `~/.claude/hooks/iterplan-worker-guard.sh` is an executable file.
- (b) `jq`, GNU `realpath` (one that accepts `-m`), `find` and `timeout` are on the PATH. The estimator's preflight checks `jq` only; this one checks every tool without which the guard refuses every call (estimator guard lines 99 to 113).
- (c) The copy of the agent that Claude Code would use is the user-level file `~/.claude/agents/iterplan-worker.md` when the checkout has no `.claude/agents/iterplan-worker.md`, or a project copy that is byte-identical to the user-level file or, in a checkout of this project, to the shipped source copy (the estimator's in-checkout fallback). A plugin-only copy, a project copy that differs from both, and no copy are stops.
- (d) That copy's frontmatter lists exactly `Read, Grep, Glob, Edit`; holds no key beyond the shipped file's own keys and none twice, so no `permissionMode`, `mcpServers` or `skills`; and has a `hooks` block equal line by line to the shipped one: exactly one `PreToolUse` hook, its matcher the four tools, its command the guard path, `onFailure: block`. The estimator's `declares_guard()` accepts any subset of its four tools; this preflight requires all four, because a worker without `Edit` cannot fill its stub.

The preflight cannot see a hook that exists but does not run: one switched off by the user's settings, or a byte-identical project copy in a folder whose workspace trust dialog was not accepted. The guard log check after the wave covers those cases, and the install-folder hashes below show whether anything outside the run folder changed.

**Install-folder hashes.** At the start of each worker wave the driver also records the SHA-256 of the installed skill folder's `scripts/`, `data/` and `templates/` (the `<skill base>` it runs from), of the agent copy the preflight chose, of the guard script and of the config file the run was started with, and the wave's end check recomputes them. A difference stops the run with `E-ITER-OVERWRITE-REFUSED` (exit 4); the driver records the stop in `state.json` and `record.md`, and every later verb of that run refuses until the person reinstalls the skill and starts a new run. This is the control for the window the preflight cannot close. `--amend-config` resets the config file's baseline. The driver computes these hashes and is itself in `scripts/`, so they show a change it can see; they cannot prove that a driver changed by an injected edit did not hide one (section 18).

**Why a stub filled with Edit, not Write.** Every worker writes its output to a file that the next stage reads (D8). Two shapes were weighed: the driver writes each output file first as a stub and the worker fills it in place with `Edit` on that one path; or the worker gets `Write` for exactly one output path per job through the same guard, as the estimator's guard allows `Write` on its one `output` path. This design takes the stub filled with `Edit`, for these reasons:

- `Write` can create any file and replaces a whole file, so it could overwrite a whole stub, including the machine fields the driver wrote (keys, hashes, the `@@` data and the `Status: incomplete` line). `Edit` changes only text that matches and fails on a missing file.
- The guard allows an `Edit` only on that worker's own output paths, only when the file exists, and only while its first line is `Status: incomplete`.
- The checker verifies that every byte outside the fill markers of the stub is unchanged. When it writes a stub, the driver records the stub's hash (the machine-fields hash) and keeps the stub in `backup/before-<verb>-<n>/`; the wave's checker matches the filled file against that stub with each fill marker (`{{RF_PLACEHOLDER:name}}` or `<!-- fill -->`) taken as any text, and a file that does not match fails like a foreign change (`E-ITER-OVERWRITE-REFUSED`). The estimator writes its file from nothing, so its `Write` has no driver text to protect; here the stub carries text the checkers rely on.
- A job that needs several outputs gets one stub per output, all listed in its pointer.
- The worker may reply with a short summary, but the next stage reads only the file. A job whose file is missing or still a stub (a fill marker left) has failed, whatever the reply says; it is replaced once, then `E-ITER-WORKER-STALLED`.

Nothing in the code read for this design makes `Write` the safer shape: the estimator guard's `Write` rule limits the path, not what the file holds. Residual risks, each also a row in section 18: a hook switched off by the user's settings is not seen by the preflight, and only the guard log check and the install-folder hashes catch it, after the wave; whether hooks hold under `bypassPermissions` is UNVERIFIED; text injected inside the worker's own stub (an instruction hidden in an issue that makes a worker fill a card with false text) is not stopped by the guard and is caught only by the checkers and the independent review; whether every call carries the `agent_id` the binding needs is UNVERIFIED.

A worker file counts only when its checker passes and `quiet` says it is still; a failing or overdue worker is replaced once, then `E-ITER-WORKER-STALLED`. Running `quiet` in background Bash is UNVERIFIED. The session only records rulings and reads checker output; all else is script work (D8).

## 9. Templates

A template is a source file read from disk, never written from memory; paths and fillers are in [REQ 8.2], marker rules in [REQ 8.1].

**Three classes, by who fills them.** Class A (`templates/`): copied as a stub and filled in place by a worker or the session (marker `{{RF_PLACEHOLDER:name}}` or `<!-- fill -->`). Class P (`templates/prompts/`, check lists in `templates/prompts/qa-checks/`): a worker prompt a script fills first (marker `@@NAME@@`). Class B (`templates/build/`): built whole by one verb (marker `{{NAME}}`). Each template uses only its class's marker; only `readme.md` and `record.md` carry a build time; owner-facing text goes through `lib/render.py` [REQ 8.5].

| Template | Class | Wave | Checker |
|---|---|---|---|
| `record.md` | A | 0 to 13 | `status --final` (`ends_13`) |
| `card-file.md` | A | 2, R | `check cards` |
| `prompt-card.md` | P | 2 | `prepare` refuses a prompt with an `@@` left |
| `buckets.md` | A | 3 | `check buckets` |
| `prompt-merge.md` | P | 3, R | no `@@` left |
| `theme-additions.md` | A | R | `check buckets` |
| `links-report.md` | A | 4, R | `check links` |
| `prompt-links.md` | P | 4, R | no `@@` left |
| `qa-report.md` | A | 4, 9, R | `ends_4`, `ends_9` and the wave R end check |
| `prompt-qa.md` and `qa-checks/links.txt`, `plan.txt`, `handoffs.txt`, `refresh.txt` | P | 4, 9, R | no `@@` left; the protocol test refuses a check line that holds a key, a count or a name |
| `prompt-recheck.md` | P | R | no `@@` left |
| `recheck-log.md` | A | R | `check cards` |
| `drift.md` | B | R | rows recount from the two snapshots |
| `overview.md` | B | 7 | MAP-16 |
| `plan-record.md` | B | 7 | MAP-3 and MAP-16 |
| `epic.md` | B | 8 | `check handoffs` |
| `feature.md` | B | 8 | `check handoffs` (links resolve) |
| `story.md` | B | 8 | `check handoffs` |
| `readme.md` | B | 8 | `check handoffs` |
| `message.md` | B | 8, 12 | `check handoffs`; `publish-prep` |
| `restricted-writes.md` | B | 8, 11 | `apply` |
| `approval-brief.md` | B | 10 | `brief` |
| `publish-brief.md` | B | 12 | `publish-prep` |
| `status.md` | B | `--status`, 13 | `status` |
| `result.md` | B | 13, any stop | `tests/skills/test_iteration_plan_return_contract.py` |
| `team.example.json` | config example | 0 | `test_config.py` |

That is 7 class A templates, 5 class P prompts plus 4 check lists, 13 class B templates and the shipped example config. [REQ 12.4] names `templates/result.md`, but the class rule puts it at `templates/build/result.md`, which this design uses.

**What a story file repeats** (M33). A story file holds only what differs per story; the general claim, plan and closeout steps live once in the claim skill's `next-steps.md` [REQ 8.3].

**Stub-first (class A only).** First line `Status: incomplete`, copied before any content, filled in place. Only the checker verb flips it (`--complete <file>`), after the checker and `iterplan quiet <file>` both exit 0; never the worker. The protocol test applies the coordinator's `check_templates_stub_first` shape (`tests/skills/test_coordinator_protocol.py` lines 183 to 204) to `templates/*.md`; that glob skips sub-folders, so class P is checked for no `@@` left and class B for no Status line and no unfilled `{{NAME}}`. Whether `card-file.md` and `links-report.md` fit its three-header rule is UNVERIFIED.

**Data files** (`data/`, the one source that checkers and prompt builders both read):

- `vocabulary.json`: every closed value list.
- `thresholds.json`: the numbers (`quiet_seconds` 90, `worker_deadline_minutes` 20, slice size 24, `overlap_title_words` 3).
- `error-codes.json`: the 35 codes of section 12.
- `tsv-schemas.json`: columns and closed values of every run-folder TSV, enforced by `lib/tables.py` [REQ 8.4].
- `qa-reads.json`: the live reads `prepare qa` writes into `qa/live/` for each review target (section 8, reads per target).
- `witnesses/` (a folder): three known-bad handoff trees that `check handoffs` must fail.

## 10. Gates

A gate is a point the run cannot pass until a condition holds [REQ 9.1]: a **script gate** on a verb's exit 0, a **review gate** on a verdict from a fresh `iterplan-worker` with the qa prompt that did not produce the work (DV4), a **person gate** on the approver's own words. A worker's "done" passes nothing. Failure paths: [REQ 9.2].

| Gate | Wave | Passes when (one line) | Who may pass it |
|---|---|---|---|
| G1 Config, access and branch roles | 0 | `intake` exits 0 | script; an open branch role only by the approver's `branch-role` ruling |
| G2 Cards | 2, R | `check cards` exits 0 and the file is quiet for 90 seconds | script |
| G3 Themes and dependencies | 3 | `check buckets` exits 0 | script |
| G4 Links and repeat safety | 4 | `check links` exits 0 and `apply links --dry-run` changes nothing | script |
| G5 Link synthesis review | 4 | a PASS on `qa-checks/links.txt` for the current hashes | a fresh reviewer |
| G6 Selection accounting | 5 | `select` exits 0 | script |
| G7 Owner per story | 6 | `assign` exits 0 | script |
| G8 Producer self-check | 7 | MAP-1 to MAP-24 pass, before any review | script |
| G9 Handoff regression | 8 | HND-1 to HND-15 pass and every kept witness fails | script |
| G10 Independent review | 9 | a PASS on `qa-checks/plan.txt` and `qa-checks/handoffs.txt` for the current hashes (until increment I-3, `plan.txt` only, section 15) | a fresh reviewer per round |
| G11 Live check | 10, 11 | `live` exits 0 before `brief` and again before the first write | script |
| G12 Owner approval | 10 | `ruling approve` records one exact approval line for the current plan hash | the approver only, by a DV1 channel |
| G13 Board write read-back | 11 | `apply --approved` exits 0: every row written or unchanged, read back, counts add up | script |
| G14 Publication | 12 | a publisher is named and the tree hash equals the reviewed and approved hash | the approver or the publisher they name |

**The review loop** (G5, G10 and the refresh review of wave R) [REQ 9.3 to 9.5a]:

- Each round is a fresh `iterplan-worker` with the qa prompt. It reads the live facts that `prepare qa` fetched into `qa/live/` right before the round, recomputes, and writes its file: it edits nothing but its own `qa-report.md` stub, `qa/<target>-r<n>.md`, which is what the end check reads; it never calls `gh` (section 8). "Recompute" (the prompt's "recompute it yourself") means recounting with Read and Grep from the run files its pointer lists; the reviewer has no shell and runs no check script. Fixes are rulings or worker-file corrections plus a rebuild.
- Producers and reviewer share one agent definition with one `model:` line, so a review's independence rests on a fresh context and a different prompt, not on a second model (D12 and decision 1 of section 17 record the models).
- The cap unit is the **finding id**, `<target>:<check-id>:<subject>`; `qa/counts.tsv` keeps each id's count across rebuilds.
- One open blocking id gets at most 3 reviews (a first pass plus 2 fix cycles). No fourth: `prepare qa` refuses (`E-ITER-REVIEW-CAP`) and the session waits with `DECISION NEEDED:`. A count restarts only when the subject's inputs change.
- Only **Decision**-graded findings can be accepted at the cap (`accept-findings` naming every open id); `ends_9` then records `capped-accepted`, never PASS. An open Missing or Safety finding makes `brief`, `ruling approve`, `apply` and `publish-prep` refuse.
- No change after a PASS is exempt [REQ 9.4].

**Approval is bound to the plan hash** [REQ 9.6]: SHA-256 over the plan inputs (frozen config, rulings, keys, cards, plan files, `apply-plan.tsv`, fenced handoff bodies); the **plan code** is its first 12 hex characters. The line is exactly `approved ap-<run id>-plan-<plan code>`, optionally followed by `without <kind>[,<kind>]`, `no-publish` and `accept-findings <id>[,<id>]`; anything else is refused (`E-ITER-APPROVAL-REFUSED`). A ruling after approval changes the hash, so `apply` and `publish-prep` refuse (`E-ITER-APPROVAL-STALE`).

**Departure DV1, approval channels** (stated once, in section 2). G12 counts the exact approval line from the channels of `WORKER-CONTRACT.md` WC-3 (lines 60 to 64): the person's own chat message, a coordinator's recorded relay quoting it, and a dashboard answer once that path is released; `ruling approve` records the channel and refuses anything but the exact line. So `approvals.tsv` gains two columns: the channel and, for a relay, the coordinator's name.

**What the gates do not cover** [REQ 9.7]: a wrong card judgment that is consistent passes every script, and only a reviewer's live reads or the approver catch it; no script can prove who typed the approval line, or that a relay is faithful beyond the quote it records (mitigations: the exact line, the plan code, `--by` checked against the config); and no gate watches running story agents, which is `/sc:coordinator`'s job.

## 11. Outputs

The run writes to four places only [REQ 10]: the private **run folder**; the **Project board and issues** (by `apply`, after approval); the **handoff repository** (by a person's pull request, never the skill); and **people** (messages a person pastes).

**The run folder** is `<run_root>/<slug(iteration title)>-<yyyymmdd-hhmm>/`, outside every checkout (D14), because snapshots hold issue bodies whose readers differ. Each file has one writer verb; the skill deletes nothing in it (the guard's pointer files live outside it and are removed at each worker wave's end, section 8). Groups [REQ 10.1]: run state and lock; the record (`record.md`, `result.md`); snapshots and the tables built from them; worker inputs, cards, prompts and reviews (`qa/`); the plan (`plan/`, `rulings.tsv`, `approvals.tsv`, `PLAN.md`); what people read (`overview/`, `approval-brief.md`, `handoff/`, `messages/`, `publish/`, `status/`); the write files (`apply-plan.tsv`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`); `backup/` and `tmp/`.

**`PLAN.md`**, the plan and decisions record, is built by `build map` in the 12 sections of the `plan-record.md` row of [REQ 8.2]. **Per-owner overviews** (`overview/<person id>.md`) give each owner a table by epic, feature and story. **The approval brief** (`approval-brief.md`, by `brief`) opens with the plan code and the models used (D12), then what yes writes, decisions with one line per answer, open findings at the cap, and the exact approval line.

**Board writes.** Only `apply --approved <id>` writes to GitHub, only rows of `apply-plan.tsv`, and only six kinds [REQ 7.8]. Each kind is a switch in the config's `writes` object and a word the approval line can drop (`without <kind>`).

| Write kind | What it writes | Default | Counts as done when |
|---|---|---|---|
| `board-add` | adds the issue to the Project | `true` | read-back shows it |
| `iteration` | sets the Iteration to the option id in `facts.json` | `true` | read-back shows it |
| `assignee-add` | adds the planned owner | `true` | the login is in the set afterwards |
| `assignee-remove` | removes one login, by its own row (`reassign` or `left`) | `true` | the login is gone; others untouched |
| `blocked-by` | a `hard` dependency between two approved stories | `false` (DV2) | read-back shows the link |
| `blocked-by-remove` | removes a link this run wrote, no other | `false` (DV2) | read-back no longer shows it |

DV2 turns the link kinds off by default because `/sc:issue --claim` stops with `E-BLOCKED` on any open blocker (`sc-issue-protocol/refs/claim.md` line 46), so a wrong link blocks someone who never saw the plan. Shared rule [REQ 7.8]: `apply` reads first; the desired value is `already-correct`; the plan-time value is written and read back (`verified`); a third value is `drift`, listed, never overwritten. An `intent` journal row precedes each call; a timeout is re-read, never retried blindly; a mismatch is exit 1; a second run writes nothing.

**Restricted writes.** A row the writer lacks permission for is `restricted`: listed with the permission needed, the refusal seen and who can make it, never a token. Planned rows go in `handoff/restricted-writes.md`, final rows in the run folder's `restricted-writes.md`.

**The published handoff** [REQ 10.3]. `publish-prep` copies the reviewed tree to `publish/<handoff folder>/`: `README.md`, `epics/` (one file per owner), `features/`, `stories/<KEY>-<number>.md` and `restricted-writes.md`; `map.json`, `PLAN.md` and `record.md` stay private. A person opens the pull request to the handoff repository's `pr_role` branch with `/sc:pr-submit --monitor 3` and merges only after every review comment is handled (D11). Owners start from the `read_role` branch; `status` reports whether the folder is there.

**Hand edits survive a rebuild** [REQ 10.4, 10.4a]. Each handoff file is a fenced block (`<!-- BUILT-START -->` to `<!-- BUILT-END sha256:<64 hex> -->`) plus a free tail. A rebuild reads the published copy, keeps the tail and replaces only the fenced text. An edit inside the fence stops `build handoffs` with `E-ITER-HAND-EDIT` until it becomes a ruling or is dropped with `--accept-overwrite <file>`; an unreadable copy stops with `E-ITER-HAND-EDIT-UNVERIFIED`. The plan hash covers fenced text only, so a tail edit never voids a review.

**Moves, messages, status.** A `move` ruling adds an `iteration` row to the apply plan and an addendum in the other iteration's `addenda/<run id>/` folder, without rebuilding its files [REQ 10.5]. Each person gets a draft message (`messages/draft/<person id>.md`) and a final one (`messages/<person id>.md`) that a person pastes [REQ 10.6]. Each `--status` call writes a new `status/<stamp>.md` from live reads [REQ 10.7].

**Never written:** Priority, milestones, labels, comments, issue bodies or states, new issues, ClickUp; no commit, push, merge or pull request; no worktree or branch; no Orca call; no secret printed or stored; nothing inside a checkout (D9, D11, D20).

## 12. Errors and the result block

Exit codes are shared by every verb [REQ 7.3]: 0 done; 1 a check failed (fix the source, rerun); 2 usage or config error; 3 a GitHub read failed three times; 4 refused by a guard; 5 needs a person. The 35 codes of [REQ 12.3] by wave, with exit codes; "not a stop" means fix the input and rerun. Each code is in `SKILL.md`, `refs/errors.md` and `data/error-codes.json`, and the reverse (R20).

- **Before wave 0:** `E-ITER-NOT-A-PERSON-SESSION` (none: the command stops, no block), `E-ITER-RUN-NOT-FOUND` (2). A bad flag is a usage stop, not a code.
- **Wave 0:** `E-ITER-CONFIG-MISSING` (2), `E-ITER-CONFIG-INVALID` (2), `E-ITER-GH-AUTH` (4), `E-ITER-WRITER` (4), `E-ITER-REPO-REFUSED` (4), `E-ITER-REPO-UNREADABLE` (3), `E-ITER-REPO-RENAMED` (4; also 10, 11), `E-ITER-PROJECT-FIELD` (2), `E-ITER-NO-ITERATION` (2), `E-ITER-ROLE-UNRESOLVED` (5, wait).
- **Any wave:** `E-ITER-RUN-LOCKED` (4), `E-ITER-GH-READ` (3), `E-ITER-RULING-INVALID` (2; 4 for a missing approver quote).
- **Waves 1 to 4 and R:** `E-ITER-SNAPSHOT-COUNT` (1), `E-ITER-OVERWRITE-REFUSED` (4; also wave 9, and for a run file changed outside its one writer, a filled stub whose text outside its fill markers changed, or an installed skill, agent, guard or config file whose hash changed during a worker wave, section 8), `E-ITER-WORKER-STALLED` (none in REQ: the session raises it when a replacement worker also fails, [REQ 7.10]; the `worker` verb raises it with exit 4 when the guard preflight refuses, section 8), `E-ITER-CYCLE` (1, not a stop; also 7), `E-ITER-THEME-TOO-LARGE` (1, not a stop).
- **Waves 4, 9 and R (and 10 to 12 while a Missing or Safety finding is open):** `E-ITER-REVIEW-CAP` (5, wait).
- **Waves 6 to 8:** `E-ITER-NO-OWNER` (1, not a stop), `E-ITER-ROUTE-MISSING` (1, not a stop), `E-ITER-HAND-EDIT` (4), `E-ITER-HAND-EDIT-UNVERIFIED` (3).
- **Wave 10:** `E-ITER-LIVE-DRIFT` (1; not a stop at 10, a stop inside `apply --approved`), `E-ITER-LIVE-STALE` (4), `E-ITER-REVIEW-STALE` (4), `E-ITER-NOT-APPROVER` (4), `E-ITER-APPROVAL-REFUSED` (4), `E-ITER-APPROVAL-STALE` (4; to 12).
- **Waves 11 and 12:** `E-ITER-NOT-APPROVED` (4), `E-ITER-KIND-NOT-APPROVED` (4), `E-ITER-WRITE-FAILED` (1, not a stop, outcome `partial`), `E-ITER-WRITE-DRIFT` (1, not a stop, outcome `partial`).

The approval and publication waits (`brief`, `publish-prep` exit 5) carry no code.

**The result block** [REQ 12.4], described in `refs/return-contract.md` and rendered from `templates/build/result.md`: one root key, exactly nine keys.

```yaml
iteration_plan_return:
  run: <run id or null>
  wave: <last wave whose ends_<wave>() held, 0 to 13, or null>
  outcome: complete | partial | stopped
  plan: <12 hex plan code or null>
  board: {written: <n>, unchanged: <n>, closed: <n>, restricted: <n>, mismatches: <n>}
  published: <publish folder or null>
  escalations: ["<item>: <one sentence: why it waits on a person, and the one next step>"]
  stop: <E-ITER code or null>
  next: <one exact next action, or null>
```

`complete`: nothing waits on a person. `partial`: something does, one sentence each in `escalations`, and `next` names the action. `stopped`: `stop` holds the code. The block never names the agent or the model.

**Stop and wait rules.** Every stop prints the block, last and once, except a usage stop and `E-ITER-NOT-A-PERSON-SESSION`; `--status` prints it too. A wait prints no block and ends the message with one line starting `DECISION NEEDED:`. There are four waits only: **approval** (wave 10), **review cap** (waves 4, 9, R), **branch role** (wave 0) and **publication hand-off** (wave 12) [REQ 1.1].

## 13. How the design follows the IronClaude skill rules

R1 to R24 are the IronClaude skill rules collected in `ic-skill-rules-and-models.md` (IronFlow brainstorm `20261206-multi-coordinator-desk`, section 1). "Command test" is `tests/commands/test_iteration_plan_command.py`, "protocol test" is `tests/skills/test_iteration_plan_protocol.py`; "doc only" means no test enforces it.

| Rule | How this design meets it | Where checked |
|---|---|---|
| R1 skill loads first | Activation hands off to `sc:iteration-plan-protocol`; STOP rules after it | command test (order); loading first is doc only |
| R2 source in `src/` | All files under `src/superclaude/`; `.claude/` from `make sync-dev` | `make verify-sync`; `tests/cli/test_verify_sync_hooks.py` |
| R3 never stage `.claude/` | Only `src/`, `tests/` and docs are staged | `.gitignore`, pre-commit hook; `git add -f` doc only |
| R4 installed paths only | Other primitives by installed path; scripts from `<skill base>` | protocol test (no source-tree or home path) |
| R5 dual surface | Activation names the installed and the project copy; `chains.md` read installed first | command test; the `chains.md` order is doc only |
| R6 a command per skill | `src/superclaude/commands/iteration-plan.md` (D1) | doc only repo-wide |
| R7 thin command | At most 100 lines, fixed sections, no protocol logic | command test |
| R8 frontmatter delimiter | Opens with `---` | `tests/commands/test_frontmatter_delimiters.py` |
| R9 size | Command 100, `SKILL.md` 127, each ref 60 lines (D13) | command and protocol tests |
| R10 naming | `name: sc:iteration-plan-protocol` | protocol test |
| R11 minimal tools | Exactly `Read, Write, Edit, Bash, Task` for the skill (the tool's name, `Task` or Agent, is checked at build, section 3); the worker agent `iterplan-worker` has exactly `Read, Grep, Glob, Edit`, no `permissionMode` line, and `Edit` confined by its `PreToolUse` guard to its own stubs, so each worker writes its output file by filling its stub; a preflight checks before any worker of a wave starts that the guard can run (D8, DV4, section 8) | protocol test (both tool lists, the guard hook declared with `onFailure: block`); `tests/hooks/test_iterplan_worker_guard.py`; `tests/skills/iteration_plan/test_worker_preflight.py` |
| R12 lazy refs | One ref per wave; `refs/files.md` equals the folder | protocol test |
| R13 entry and exit | Each "Ends when" is one `ends_<wave>()` (D17) | protocol test; `test_state.py` |
| R14 input contract | Usage stops; wave 0 config refusals | command test; `test_config.py` |
| R15 return contract | The nine-key block, printed last | `test_iteration_plan_return_contract.py` |
| R16 `--unattended` contract | Not applicable: no `--unattended` mode | `tests/skills/test_worker_contract.py` |
| R17 never a worker | On the never-as-worker list (D3) | `test_worker_contract.py`; command test |
| R18 `DECISION NEEDED:` | Each of the four waits ends with it | `tests/skills/test_turn_end_marker.py` (scans all skills); protocol test |
| R19 stub-first | Class A templates | protocol test |
| R20 codes both ways | 35 codes in three places (`SKILL.md`, `refs/errors.md`, `data/error-codes.json`) | protocol test |
| R21 Orca allow list | No Orca call at all (D8); the worker agent has no shell, so it cannot make one | protocol test: zero `orca` commands by the coordinator's `ORCA_START_RE` (its table helper needs 1 to 12 rows, line 269) |
| R22 Boundaries equal | [REQ 1.2] bullets word for word | command test |
| R23 eval workspaces | `.dev/eval-workspaces/sc-iteration-plan-protocol/` | hook in `.claude/settings.json`; `.gitignore` |
| R24 issue first | The build is tracked by an issue | doc only |

**What is copied from the model skills.**

- `sc-coordinator-protocol`, the structure: thin command, Activation, then STOP rules; `SKILL.md` as a router with a file table and a wave table (Wave, Name, Ref, Commands, Template, Ends when); refs read only at their wave; stub-first templates; prefixed codes; a result block printed last; `DECISION NEEDED:` on waits; static tests with paired negatives. Not copied: its unbuilt waves, its Orca table, its 200-line cap.
- `sc-closeout-protocol`, the split of work: scripts decide statuses from tables, the model judges only in bounded files (here the stubs an `iterplan-worker` fills), and scripts write only after a read. Also its closed status words, one output line per step and its 127-line `SKILL.md`.
- `sc-issue-protocol`: Python scripts run as `uv run --no-project python "<skill base>/scripts/..."` (its `SKILL.md` line 102) and `Task` in `allowed-tools`. Its claim stops on an open blocked-by link, hence the story blocker check and DV2.

**Doc only today:** R1 (loading first), R3 (`git add -f`), R5 (the `chains.md` order), R6 and R24.

## 14. Tests and registration

**The skill's own tests** [REQ 12.1] (D21): static checks with paired negatives (break one thing in a copy, the check must raise) and verb tests against a fake `gh`; fixtures are scrubbed recorded responses in `fixtures/recorded/`, each with its provenance. Files listed by bare name live in `tests/skills/iteration_plan/`.

- `tests/commands/test_iteration_plan_command.py`: the command file, its sections, paths and boundaries.
- `tests/skills/test_iteration_plan_protocol.py`: the skill folder layout and its text rules; the agent file the skill names (`iterplan-worker`) exists in `src/superclaude/agents/`, is not in the installer's retired list (`RETIRED_AGENTS` in `src/superclaude/cli/install_retired_data.py`), has exactly `tools: Read, Grep, Glob, Edit`, no `permissionMode` line at all, declares the guard hook (`PreToolUse`, matcher equal to its tools, command `~/.claude/hooks/iterplan-worker-guard.sh`, `onFailure: block`, as `tests/skills/test_issue_estimate_agent.py` checks for the estimator; the matcher, the command and `onFailure` must each equal the expected value) and the guard script exists (paired negatives: a copy with `Bash` added fails; a copy without the hook fails; a copy without `onFailure: block` fails).
- `tests/hooks/test_iterplan_worker_guard.py`: runs the real guard script on a JSON payload against a fixture run folder, as `tests/hooks/test_estimate_agent_guard.py` does. Paired negatives: an `Edit` of `<skill base>/scripts/lib/gh.py`, of the config file, of another worker's stub, of a `..` path and of a symlink that leaves the run folder must each be refused, while an `Edit` of the worker's own stub passes; a missing pointer file refuses every call. Also refused, each beside a passing case: a first call that is not a Read of the prompt file; a call from a second `agent_id` that tries to bind to a bound pointer; a first call when two pointers name the same prompt file; an `Edit` by either of two workers of one wave on the other's stub (each passes on its own); a `Grep` with no `path`; a `Read` of the pointer folder; a `Read` of a secret-named file in the run folder; a `Read` of a run file its pointer does not list (another repository's snapshot, another batch's input); an `Edit` of its own stub whose first line is `Status: complete`.
- `tests/skills/iteration_plan/test_worker_preflight.py`: the guard preflight of section 8, with the estimator's branches (`tests/skills/test_issue_estimate_preflight.py`) as paired negatives, each beside a passing case (a user-level copy with no project copy; a byte-identical project copy): the guard script absent; the guard script not executable; `jq` absent; a project copy that differs from the user-level file; a plugin-only copy; a copy with `Bash` added; a copy with `Write` added; a copy with the hook block removed; a copy with `permissionMode` added. Each stop must start no worker and name its cause.
- `tests/skills/test_iteration_plan_return_contract.py`: the nine keys; fixtures `normal.md`, `partial.md`, `early_stop.md`.
- `test_config.py`: closed keys and every refusal; the example config refused as shipped.
- `test_keys.py`: a key never resolves against another repository.
- `test_gh.py`: every repository call carries `--repo <config repo>`; every Project call carries the configured organization and Project number; the test denies a bare `gh pr`, `gh issue` and `gh repo set-default`, and any host or repository other than the config's.
- `test_state.py`: staleness, wave end checks, the lock, take-over, backups, safe paths, `quiet`; the install-folder hashes (a changed script, agent copy, guard script or config file stops the run with `E-ITER-OVERWRITE-REFUSED` and every later verb refuses; `--amend-config` resets the config baseline); the removal of a wave's pointers and bindings at its end.
- `test_rulings.py`: append-only rulings and approval line refusals.
- `test_branches.py`: branch roles never come from the live default branch.
- `test_pull_and_refresh.py`: snapshot counts; a refresh keeps carried-over keys.
- `test_ongoing_live.py`: picked-up work and exact issue-number matching.
- `test_checks_cards_buckets_links.py`: card, theme and link checks; a filled stub whose text outside its fill markers changed fails; a missing file or a file still a stub fails the job.
- `test_select.py`: selection rules; in plus out equals all.
- `test_assign.py`: assignment rules, access and the lighter load.
- `test_map.py`: lanes and one failing fixture per MAP check.
- `test_handoffs.py`: the fence, the kept tail, byte-equal rebuilds, every HND check.
- `test_apply.py`: refusals, journal, read-back, drift, counts, repeat safety.
- `test_render_status.py`: no bare issue number; a new status file per call.
- `test_replay_fixture.py`: an offline Iteration-4-shaped run through waves 0 to 9.
- `test_shared_code_import.py`: the `uv run --no-project python` form finds `scripts/lib/`.
- `test_review_cap.py`: finding ids, no fourth review, `capped-accepted`.
- `test_live_smoke.py`: opt-in live check of the recorded shapes.

Repository tests to edit (checked in this worktree): `tests/skills/test_worker_contract.py` (lines 89 to 90 and `NEVER_AS_WORKER`, line 978), `tests/core/test_how_we_work_routing_table.py` (`_OTHER_COMMANDS`, line 27), `tests/recommend/test_routing_refresh.py` (`_POST_REFRESH_ADDITIONS`, line 37), `tests/agents/test_agent_frontmatter_policy.py` (a body pin for `iterplan-worker` in `_BODY_SHA256`: line 298 requires a pin for every agent file, and line 50 says a pin change needs the yes of the owner of issue 769, the agent start-up token trim named in the test's header), `tests/skills/test_model_alias_policy.py` (a row in `ISSUE_WORKER_PINS`, lines 29 to 39, only if the build pins a tier as the judges do; its line 187 test needs the agent's `model:` line either way) and `tests/cli/test_install_hooks.py` (the guard's name in its seeded script list, where line 108 holds the estimator guard's, since the installer reports a listed script whose source is missing as failed). `tests/skills/test_turn_end_marker.py` needs no entry: it scans every skill and command on its own (this settles an UNVERIFIED point of [REQ 12.1]).

**Defect class to check to test** [REQ 12.2]: each of the eight recurring defect classes of the earlier runs (live drift, owner mismatch, broken rule, wrong-source fix, gate bypass, lane error, missing item, stale count) maps to a named check and a fixture that must fail it; a finding a script could have caught becomes a new check.

**`check_design_vs_requirements.py`** (design-time, built beside the requirements at `design-checks/check_design_vs_requirements.py`, not shipped) extracts six name sets from REQ and from the matching tables of this design. Waves, gates and error codes must be equal both ways; verbs, templates and config fields must each appear in the design (one direction only): waves ([REQ 3.1]), verbs (first cells of [REQ 7.5]), templates ([REQ 8.2] against section 9), gates G1 to G14 ([REQ 9.2] against section 10), error codes (every `E-ITER-` token of [REQ 12.3] against section 12) and config fields ([REQ 4.2]). It prints each missing name and exits 1 on any difference. DV1 to DV4 change rules, not these names; DV5 adds one config field, which the one-direction field check allows; so the expected difference is empty.

**Registration checklist** [REQ 12.5], corrected against this worktree:

1. `src/superclaude/commands/iteration-plan.md`.
2. `src/superclaude/skills/sc-iteration-plan-protocol/` (`SKILL.md`, `refs/`, `scripts/`, `templates/` in three folders, `data/`).
3. The agent file `src/superclaude/agents/iterplan-worker.md` (D8, DV4) and with it: its `model:` line (required by `tests/skills/test_model_alias_policy.py`, lines 187 to 199) and its body pin in `tests/agents/test_agent_frontmatter_policy.py` (needs the issue 769 owner's yes); its guard script `src/superclaude/hooks/scripts/iterplan-worker-guard.sh` (executable), the script's line in the `_FRESHNESS_SCRIPTS` list of `src/superclaude/cli/install_hooks.py`, the hook test `tests/hooks/test_iterplan_worker_guard.py` and the preflight test `tests/skills/iteration_plan/test_worker_preflight.py` (section 8); no copy under `plugins/superclaude/agents/` is required (the frontmatter policy test names 17 agents, lines 23 to 41, exempts two of them, `_NO_PLUGIN_COPY` at line 52, and so requires a plugin copy of 15, lines 120 to 134; the `issue-judge-*` agents have none today), and a plugin copy would run without the guard, since a plugin agent's `hooks` field is ignored (estimator guard header, item 3); its line in `src/superclaude/agents/README.md` (whose list names 3 agents today); the agent docs that name its neighbours, which no test pins, so a miss is silent: a row in `docs/developer-guide/agent-dispositions.md` (one row per agent file, with the audited and remaining counts at line 74), its name beside the `issue-judge-*` agents in `docs/user-guide/agents.md` (line 42), and in `docs/reference/model-aliases.md` (line 43 names the issue workers' and judges' pins) a sentence when it pins a tier; then `make sync-dev`.
4. The test files above and the six repository test edits.
5. `src/superclaude/core/HOW-WE-WORK.md`: one "Other commands" row (rows at lines 296 to 305), after `/sc:issue` (line 302), ending like `/sc:closeout` (line 297) "For a person or a coordinator, never a worker."; then the byte copy to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
6. `src/superclaude/core/WORKER-CONTRACT.md`: the never-as-worker list, line 24.
7. `CHANGELOG.md`.
8. `docs/user-guide/commands.md`.
9. `docs/designs/sc-iteration-plan.md`, beside `docs/designs/sc-closeout.md`. The copy leaves out the grounding line (it holds an absolute worktree path) and the personal names; neither is skill text, so no rule requires it, but neither belongs in a tracked document.
10. The developer guide `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (which line: UNVERIFIED).
11. Not touched: `NOTICE`; the `plugins/superclaude/skills/` mirror (7 skill folders mirrored today, not 8 as REQ says; none in the first build, D19).
12. `make sync-dev`, `make verify-sync`; nothing under `.claude/` staged.
13. The `grep -rn 'src/superclaude'` path scan of the primitives (the new agent file and its guard script included), every hit justified.
14. The new tests, then `make test` and `make lint`.
15. The pull request by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, base `integration`.
16. No `.gitignore` entry.

## 15. Build increments (nothing is built by this design)

REQ describes the whole skill. It is large: 15 waves, 35 error codes, 14 gates, about 30 verbs, 26 templates, 18 refs. The brief and Clay's rulings 73, 76 and 81 (written H R73, R76, R81: Clay's rulings as numbered in digest H, section 17) ask that a new skill not be over-engineered. The waves, names and rules above stay as specified; the increments only order the build, so that the first thing that ships writes nothing to GitHub and each later one is checked against a real iteration before the next starts. Each increment is a separate `/sc:workflow` plan and `/sc:implement` run (level 3 of `HOW-WE-WORK.md`), each with its own pull request through `/sc:pr-submit --monitor 3`.

| Increment | Builds | Ships when | Writes to GitHub |
|---|---|---|---|
| I-1 Plan to the approval brief | The command, the router, the worker agent `iterplan-worker` (D8) with its guard script `iterplan-worker-guard.sh`, the script's install line and `tests/hooks/test_iterplan_worker_guard.py`, the guard preflight in the `worker` verb with `tests/skills/iteration_plan/test_worker_preflight.py`, and the install-folder hashes (section 8), `iterplan.py` and the library, the config loader and its example, waves 0 to 7 (intake, snapshot, cards, themes, cross-issue analysis, selection, assignment, work map and producer self-check), wave 9 for the plan target, in wave 10 `live`, `plan-writes`, `brief` and `ruling approve`, and wave 13 (close and return) with the `status` verb, `templates/build/result.md` and the return-contract test `tests/skills/test_iteration_plan_return_contract.py`; the run folder, rulings, state, resume, lock; the static tests and the script tests with a fake `gh` | A replay of a recorded team and iteration (fixtures) reaches `approval-brief.md` with every check green and a PASS review, and one opt-in live run against a real team reads GitHub and writes only the run folder | None. Wave 11 is not built, so an approval has no effect |
| I-2 Board write with read-back | Wave 11: `apply` (dry run and `--approved`), the action journal with intent and observed value, drift handling, restricted writes, the read-back count rule; `restricted-writes.md` | The replay test passes the paired negative cases (timeout after a successful add, a third observed value, a closed issue, a read-only repository, an interrupted journal resumed); a live smoke test on a throwaway Project item that the team names | Only the approved rows, only the four kinds on by default (blocked-by kinds stay off) |
| I-3 Handoffs, publication, refresh and moves | Waves 8, 12 and R; the epic, feature and story generators with the fenced hash and the kept tail; `check handoffs` with kept negative witnesses; `publish-prep`; messages; `--refresh`; the `move` ruling and its addendum; `--status` reports; the blocked-by write kinds | The handoff regression script fails on the old published defects (kept witnesses) and passes on the regenerated tree; a refresh of a running replay keeps carry-over; a rebuild after a hand edit stops or keeps the tail as designed | The same board kinds as I-2, plus blocked-by when a team switches them on; the skill still publishes nothing itself |

Why this order. I-1 holds the part that decided the quality of both runs (rules, checks, review) and has no outward action, so a mistake costs a run folder, not a board. I-2 isolates the only code that changes other people's issues, so its tests and its dry run get a full review alone. I-3 is the biggest by volume (templates and generators) and the one the owners read, and it is where the three defects found after publication lived, so it is built last with those defects as kept test witnesses.

Between increments the plan hash covers an empty `handoff/` folder in I-1 and I-2, so nothing in the approval grammar changes when I-3 arrives. Until I-3, G10 requires `plan.txt` only (the plan hash covering that empty `handoff/`), and a config that switches a blocked-by kind on is `E-ITER-CONFIG-INVALID`.

**What an unbuilt wave reports.** In an increment that does not build a wave, its `ends_<wave>()` holds when `record.md` carries one line `wave <n> not built in this version`; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built`. In I-1 the approval brief's "what yes writes" part (section 11; its first line still names the plan code and the models, D12) opens with "Approval records your go; nothing is written to GitHub until increment I-2". Planned restricted rows are listed in the brief until I-3 builds `handoff/` (section 11 puts them in `handoff/restricted-writes.md`).

**Registration in I-1.** The command exists from I-1, so I-1's pull request also carries registration items 5 to 9 of section 14: the `HOW-WE-WORK.md` row and its byte copy, the never-as-worker entry, the changelog, the user guide and the design copy.

## 16. Coverage of the 34 gaps and the 13 contradictions

A **gap** is a change the Iteration 4 planning run (run B) made by hand that the written planning protocol (P) lacks; a **contradiction** is a point where two sources disagree (`procedure-review.md` sections 9 and 13). A **wave** is one numbered step of the skill; **the claim** is `/sc:issue --claim`, which assigns an issue and starts work on it. Of the 34 gaps, 31 are designed in and 3 are deliberate non-goals (M23, M26, M28); all 13 contradictions are settled by a stated choice, one (approval) as changed by departure DV1. Verdicts follow [REQ 11.1] and [REQ 11.2]; the last column names the section of this design that does the work.

### 16.1 The 34 gaps

| Gap | Verdict | Design section |
|---|---|---|
| Several repositories in one plan, one key per issue, `--repo` on every call (M1) | designed in | 6, 7, 8 |
| People who differ by login, access and capability; a writer read-only somewhere (M2) | designed in | 6, 7, 8, 11 |
| A person on a light load, never padded to a quota (M3) | designed in | 6, 7 |
| A person who leaves: work reallocated, assignments removed by approved rows (M4) | designed in | 6, 7, 8 |
| The decisions step and the list of open questions (M5) | designed in (step dropped, D6) | 5, 7, 9 |
| Cross-issue analysis as a wave with a checker, an apply step and a review (M6) | designed in | 5, 8, 10 |
| Owner gates (hold, permission, spend, removal) as data, with an authority check (M7) | designed in | 7, 8, 9 |
| Selection that gives every issue one closed reason (M8) | designed in | 7, 8 |
| One grammar for every kind of dependency (M9) | designed in | 7, 8 |
| Carry-over of open work from the ending iteration (M10) | designed in | 5, 7, 8 |
| Moving issues to another iteration or person during a run (M11) | designed in (third build increment) | 8, 11, 15 |
| Ongoing-work check before approval (M12) | designed in | 5, 7, 8, 9 |
| Lanes from a topological order, build order as code, a person-change check (M13) | designed in | 7, 8, 10 |
| Producer self-check before any review (M14) | designed in | 8, 10 |
| Handoff templates for several repositories (M15) | designed in | 9 |
| Handoff regression script as a gate, with kept negative examples (M16) | designed in | 8, 10 |
| No story route skips brainstorm and design (M17) | designed in | 8, 14 |
| Board writes across repositories with a read-back that fails the run (M18) | designed in (second build increment) | 8, 11, 15 |
| The review cap; no change skips review (M19) | designed in (D16) | 10 |
| The model pin, kept as a record and not a stop (M20) | designed in; needs the person's yes | 9, 11, 17 |
| Merged is not delivered: the read point is a config value (M21) | designed in | 6, 11 |
| Refresh with re-check and pull request reads built in (M22) | designed in | 5, 8 |
| Supervision of running story agents (M23) | non-goal: `/sc:coordinator` supervises; this skill ends at publication | 3, 5 |
| Templates for the recurring status and approval documents (M24) | designed in | 9 |
| The owner's formatting rules: Central time, never a bare number (M25) | designed in | 8, 9 |
| Evidence-based time projections against the no-estimate rule (M26) | non-goal: hours belong to the claim's estimator | 7, 17 |
| Owner messages as a template (M27) | designed in | 9, 11 |
| ClickUp (M28) | non-goal: no writer existed; a second outward system doubles approval and read-back | 3, 17 |
| Hand edits of generated files survive a rebuild (M29) | designed in (D11) | 11 |
| Branch roles from one source that agrees with the identity file (M30) | designed in (D10) | 6, 8, 17 |
| One design document with the contradictions settled (M31) | designed in | 16 |
| A count check in the board read-back (M32) | designed in | 8 |
| Size of the generated story and epic files (M33) | designed in | 9 |
| The skill ships its own tests; no "Iteration N" literal in a script (M34) | designed in (D21) | 6, 14 |

### 16.2 The 13 contradictions

| Contradiction | Settled as | Design section |
|---|---|---|
| Umbrella parent issues: in only when all real sub-issues are in, or never selected (1) | never selected without an `umbrella-real-work` ruling (a recorded approver decision); run B's practice | 7, 8 |
| Overlap threshold: three shared title words or two (2) | three, one constant in `data/thresholds.json`, one signal among several; which is better is UNVERIFIED, and the person can lower it | 8 |
| Watchdog for a stalled worker: 15 then 10 minutes, or 60 seconds, 10, then 5 (3) | neither: the checker plus 90 quiet seconds accept a file, with one replacement and a 20-minute deadline; partly open if background Bash is unavailable (UNVERIFIED) | 8, 18 |
| Large architecture changes: only with the owner's say-so, or left out and never offered (4) | left out and never offered (the owner's answer of 25 Nov); only an approver `include` ruling adds one | 7, 8 |
| The no-estimate rule against run B's day-weighted load and the owner's later asks for evidence-based estimates (5) | the rule governs planning; the later asks belong to the separate estimator; no projection is shown | 7, 17 |
| Whether any skill reads blocked-by links (6) | the claim reads them (`E-BLOCKED`); this skill reads them in wave 1 as hard dependencies and writes them only when switched on, default off (DV2) | 7, 8, 17 |
| The "answer it in the work" rule against owner holds (7) | questions are answered in the work; hold, permission, spend and removal are gates no worker decides | 7, 8 |
| The decisions step: defined in P, skipped in run B (8) | dropped; a recommended answer per open question lives in the cards and link reports (D6) | 5, 7 |
| Two run B scripts each listed as running before the other (9) | every file has one writer verb; wave order is code with an end check per wave | 5, 8 |
| P's counts of scripts and templates against its own lists (10) | no count is typed; a test checks the file table against the folder | 14 |
| Two byte-identical status files under two dates (11) | each status report is a new file named by its own read time | 9, 11 |
| Authority said to be "renewed" on 7 Dec with no typed message found (12) | only the exact approval line bound to the plan hash (a fingerprint of the reviewed plan) counts, recorded verbatim with time and channel; a paraphrase is refused; a coordinator's relay quoting the person's exact line counts (DV1 changes REQ 1.1, 7.9, 9.2, 9.6 and 9.7; errata table in section 2) | 2, 10 |
| Published handoffs: epics, features and stories, or epics and stories only (13) | features are a published file layer, as in run B | 9, 11 |

## 17. Open questions

Q1 to Q12 are the seed brief's open questions; Q13 to Q16 come from D19, D21, DV1 and DV2 (section 2). Each gives the sources (**Research**, condensed from [REQ 13] with its citations), what each option would do (**Overview**) and this design's one choice (**Recommendation**). Short names: **Clay** is the owner who asked for the skill; **H R<n>** is Clay's ruling n in digest H; **P** is the written planning protocol; **run A** and **run B** are the Iteration 3 and 4 planning runs; **PB** is a line of run B's process log; **d<letter>** is digest A to H in `digests/`; **procedure review n** is `procedure-review.md` section n; **IC R<n>** is IronClaude skill rule n; **ID** is the identity-file brief (one file per repository naming its branches by role); **CC** is `enrichment/codebase-context.md` in this brainstorm folder, the survey of the IronClaude code made for REQ.

### Q1. Name, command shape, and where run records live

- **Research.** Clay's names ran from "release planning skill" to, last, "sprint planning, but iteration planning", and none was fixed (dH section 5; procedure review 10). The release skills in flight own "release" (ID; dG 2.3); `/sc:workflow` already means an implementation plan; no `iteration-plan` command or skill exists on `origin/integration` (D1, checked). Both runs kept run folders in IronFlow (P section 7); run B's 975 snapshot files hold issue bodies of eleven repositories whose readers differ (procedure review 6.3). Whether IronClaude's `.dev/iterations/` should hold run records is UNVERIFIED (procedure review 13).
- **Overview.** Names: `/sc:iteration-plan`, `/sc:plan-iteration` or `/sc:sprint-plan` ("sprint" is not the team's word). Shapes: run modes on one command; a `--wave <n>` flag, which lets a person start past a gate; or one command per phase. Records: a tracked IronClaude folder (every repository's issue bodies in one repository), the handoff repository, or a folder outside every checkout.
- **Recommendation.** `/sc:iteration-plan` with `sc-iteration-plan-protocol` (D1); flags `--config`, `--iteration`, `--resume`, `--refresh`, `--status`, `--take-over`, `--amend-config`, and no `--wave` or `--unattended` (D2), since `--resume` finds where to continue from recorded input hashes (sections 3 and 5). Run folders under the configured `run_root`, outside every checkout; only handoff files go to the handoff repository (D14, sections 6 and 11). Whether the default `~/.local/state/...` survives a workspace rebuild is UNVERIFIED. The name is decision 6.

### Q2. Weights: tier rules and sort keys, or a declared scoring table

- **Research.** No weight exists in either run or in anything Clay typed (dH 3.2; procedure review 6). Every factor was a tier rule, a wave rule, a split rule or a sort key in the runs' scripts (dE 3.1 to 3.3). The one numeric table, days per size, was the capacity cut Clay rejected twice (P rows 11 and 21). The 31 failed reviews of the two runs were rule and live-state failures, never wrong rankings (D4).
- **Overview.** A scoring table makes the order tunable, but hides why an issue is in or out, lets a high priority outweigh a missing dependency, and adds a setting nobody asked for. Rules give one stated reason per issue and one test per rule.
- **Recommendation.** No weights (D4): tiers, a closed list of reasons and sort keys in code and `data/`, a test per rule (sections 7 and 8). The owner changes the order by a tested code change, or by a ruling for one issue.

### Q3. Capability and capacity fields, and whether the no-estimate rule survives R39 and R42

- **Research.** Capability was case-by-case rulings such as host access or organization owner (dE 2.1; H R67); access a per-person, per-repository fact learned during run B (dH 3.5); capacity was never estimated after 24 Nov (P rule 12 bans time and capacity estimates; H R6, R10). R39 and R42 (28 Nov) ask for time projections from the team's own completed issues, including human response time; digest H reads both as about issue 721 (a separate time-estimating tool) and notes they are Clay's newer words (dH 3.7). The claim already estimates hours per piece (`sc-issue-protocol/data/estimate-table.json`, checked); whether that table comes from the team's completed issues is UNVERIFIED [REQ 6.8].
- **Overview.** Capability as config data with the no-estimate rule kept for planning, or a cut by evidence-based time, which needs a capacity field and a projection this design lacks.
- **Recommendation.** Config fields `access`, `capabilities`, `capability_tags`, `areas`, `load`, `light_profile` and `status`, and no capacity field (D5, section 6). The no-estimate rule governs every planning choice (section 7); the claim's estimator stays the only place hours are estimated. R39 and R42 are newer than rule 12, so ask Clay once whether they meant the estimator only (decision 3). An informational projection is a non-goal of this version (D20; decision 8).

### Q4. Which shape of the cut survives: a decisions step (run A) or open points answered in the work (run B)

- **Research.** Run A's decisions agent wrote 46 decision blocks, 26 with a suggested answer, over two review rounds (P step 7; procedure review 8). Run B skipped the step under P rule 15, which has open questions answered inside the work, and kept 189 open points in `questions.tsv` plus 32 owner gates (procedure review 8; PB 31); it admitted the decision-level check was not done (PB 44). Clay: "nothing waits on me" (H R16), and no stop for Clay's approval unless there is ambiguity or conflict (H R28).
- **Overview.** A decisions step gives the owner one list and makes the work wait on it. Open points answered in the work never wait, but need a guard so a worker never decides what only the owner may.
- **Recommendation.** Run B's shape with the guard it lacked (D6): each card carries open questions and a `gate` field, and the checkers refuse a worker answer that reaches an owner hold, permission, spend or removal (sections 7, 8 and 9). Run A's "already answered on GitHub" check stays: an answered question links the answering comment. The decisions step stays dropped (section 5).

### Q5. Cross-issue analysis: a mandatory wave or optional

- **Research.** Clay asked for it on 27 Nov after the first work-map review (procedure review 4 row 4b; H R32). It produced 24 reports and 625 adjustment rows (542 overlaps, 58 dependencies, 25 same-owner pairs), and its synthesis review found 8 blocking contradictions (procedure review 4 row 4b; dE 2.4). Rounds took 15 to 40 minutes (dD 8 item 6).
- **Overview.** Optional saves those minutes on a small iteration, but dependencies, same-owner pairs and gate context then depend on a flag, and an overlap pass is still needed.
- **Recommendation.** Mandatory, as wave 4, with the overlap pass folded in and themes formed first, since each slice is a whole theme (D7, section 5): one worker kind and one report format. A small iteration gets one slice; with no candidate pair, wave 4 ends with a logged `no-pairs` line.

### Q6. How much stays an agent job, and how many worker kinds

- **Research.** P rule 4: numbers come from scripts, hand text only for judgment. P section 11: the cards, the decisions list and the review were worth their time; the blind planners and their merge were not. Run B used six agent kinds (procedure review 4). Issue 731 (the team's signed agreement on release planning) says no planner agent and no second issue filer are built (P section 12; procedure review 12 item 10).
- **Overview.** Agents read and judge; scripts do every count, selection, assignment, ordering, build, check and write. The open part is how many prompts and agent definitions that takes.
- **Recommendation.** One new fixed-tool agent definition, no planner agent (D8, DV4): `iterplan-worker`, with `tools: Read, Grep, Glob, Edit` only, `Edit` confined by a guard (a `PreToolUse` hook in the agent file, modeled on the `issue-estimator` guard, that allows an `Edit` only on that worker's own stubs; section 8), and five prompt kinds (card; merge, in `merge` or `place` mode; links; re-check; qa with four check lists: links, plan, handoffs, refresh). Each worker writes a file: it fills, in place, the output stub the driver created (each prompt kind names its output file, section 8), and the next stage reads only that file; a job whose file is missing or still a stub has failed. It reads live facts a script fetched, so it needs no shell (section 8). A preflight checks before any worker of a wave starts that the guard can run (section 8). No `model` override in the spawn call and no Orca call. Everything else is a verb of the driver `iterplan.py` (section 8). REQ 13 Q6 names `rf-analyst` and `rf-qa` and is superseded on that point: `rf-analyst` was retired (commit `04fd05b75`, on the installer's retired list), and `rf-qa` holds a shell and bypassed permissions while reading other people's issue text. Who adds the agent file is decision 5.

### Q7. What the skill writes: blocked-by links, ClickUp, Priority, milestones, or only Iteration and assignees

- **Research.** P's default for Priority was "show only" (P section 12). Run A wrote Iteration and milestone for 58 issues and 16 blocked-by links (dB 2e; dD 6). Run B wrote board adds, Iteration values and assignee adds and removals, but no milestone and no blocked-by link, because a link would have blocked a whole story that only partly waited (dB 2e; PB 76). The claim (`/sc:issue --claim`) stops with `E-BLOCKED` on any open blocker, for every pipeline value and on a re-claim (`refs/claim.md` line 46, read in this worktree). Clay asked on 25 Nov for the links and the claim change that reads them (procedure review 7.3 item 4). ClickUp was updated once, by hand (dG 3).
- **Overview.** Each write kind is one more outward action to approve and read back. Blocked-by links make the claim enforce order for anyone who claims. Priority and milestones belong to the owner and the release skills.
- **Recommendation.** Six write kinds (D9, sections 8 and 11): board add, Iteration, assignee add, assignee removal by exact approved rows, blocked-by add, and removal of a blocked-by link this run wrote. Each is a config switch and a word the approval line can drop; both blocked-by kinds default off (DV2, Q16). A link joins only two approved stories with a `hard` dependency, never a `partial`, `conditional` or `completion` one. Never Priority (proposals go in the brief), a milestone, ClickUp, a comment, a label, an issue body or a new issue (D20). Whether GitHub accepts a blocker in another repository is UNVERIFIED; if not, it stays a start check in the story file.

### Q8. Branch and base-branch handling

- **Research.** The identity-file work puts branch names by role (daily, staging, release, remote name) in one file per repository and has not decided what a skill does when a repository has none (ID section 2 item 1); the release model now has three long-lived branches (dG 2.3). Run B's 129 stories used each repository's daily branch as base (dG 2.4); whether each was also the default branch is UNVERIFIED, and for IronClaude today it is not (adversarial debate, round 2, new evidence 5). The read point moved from the daily to the release branch between the runs (dG 2.5 item 4), and one issue named the wrong base (dG 2.5 item 3). `sc-post-release-protocol` resolves the default branch live and records its source (CC).
- **Overview.** Branch names in the config are a second source beside the identity file; role words alone cannot build a checkout command; reading the identity file needs a format not yet decided.
- **Recommendation.** No branch name in the skill (D10). Each role (`daily`, `staging`, `release`) resolves from the identity file, else the config's `branches` map (refused once an identity file exists), else an approver ruling at wave 0; the live default branch never resolves a role (sections 6 and 8). A story's base is its repository's `daily` role, shown with the resolved name and source; an issue naming another base gets a `note` ruling. The read point is `handoff.read_role`. The identity-file reader waits for that format (a risk in section 18).

### Q9. Where handoffs are published and how hand edits survive a rebuild

- **Research.** Both runs published by pull request to IronClaude's daily branch, read from the release branch after a promotion (dG 2.4). Hand edits happened despite "Do not edit by hand" (dG 6.2). A one-rule rebuild touched 63 and 169 files through timestamps (procedure review 11, row "Churn"). Pull request 1221 (run B's handoff publication) was merged with four review comments still open (procedure review 11, row "Process escape").
- **Overview.** Forbid hand edits, which happen anyway, or keep them through every rebuild and stop when one lands where the generator writes.
- **Recommendation.** A person publishes the reviewed tree with `/sc:pr-submit --monitor 3` (the command that opens a pull request on the fork and fixes review findings) and merges only after the monitor ends; the skill commits, pushes, opens and merges nothing (D11, section 11). Every built file has a hashed fence: text after it survives every rebuild, and an edit inside it stops the rebuild with `E-ITER-HAND-EDIT` until it becomes a ruling or is overwritten on purpose. Only the README and the record carry a build time.

### Q10. Which of the 13 contradictions the design settles, and how

- **Research.** Procedure review 13 lists them, and the design must not pick a side silently.
- **Overview.** The question names four: the umbrella rule, large changes, the watchdog ladder and the overlap threshold.
- **Recommendation.** All 13 are settled in section 16.2, the four named among them: umbrella parents never selected without a ruling; large changes never offered (P rule 14); no timed watchdog, a checker and a 20-minute deadline instead; three title words as one overlap signal the person can lower.

### Q11. The model-tier pin: keep, drop, or make configurable

- **Research.** Clay on 25 Nov: the skill "must run on a tier 1a model" (H R13). P section 2 stops at step 0 on any other model. Run B ran on tier 1b and recorded a deviation (PB 23; gap M20). The seed brief forbids a design decision that rests on a rule run B itself ignored. Run B's story routes typed model lines into every story (dB 3d).
- **Overview.** Keep the stop (run B did not); drop it silently (loses Clay's ruling); a config setting (one more setting for one value); or record the models where the owner sees them before approving.
- **Recommendation.** Record, do not stop (D12): the models of the session, workers and reviewers go in `record.md`, and the session's and reviewer's models are on the first line of the approval brief (sections 9 and 11). No config field and no model line typed into a story. If Clay says the pin is a hard rule, it becomes one stop code at wave 0. Dropping the stop departs from H R13, so it needs Clay's yes before the skill ships (decision 1).

### Q12. Size: one skill under the 127-line ceiling with refs, or a skill plus a small CLI package

- **Research.** The newest skills keep `SKILL.md` at 117 to 127 lines (CC); the release brief sets 127 as the ceiling (procedure review 12 item 1). `sc-sweep-protocol` is a small skill over a tested CLI package; `sc-issue-protocol` keeps Python scripts in its own folder (procedure review 12 item 3). Package code is not installed to `~/.claude/`; an installed skill reaches it only through the `superclaude` CLI (project CLAUDE.md).
- **Overview.** A CLI package gives a cleaner test import path but adds CLI registration and a release tie. Scripts in the skill folder install with the skill.
- **Recommendation.** One skill (D13, sections 4 and 8): `SKILL.md` a router of at most 127 lines, pinned by its own test; one wave per ref in at most 60 lines; long closed tables in `data/`; one Python driver, `iterplan.py`, with small library modules in the skill folder, run as `uv run --no-project python`. The router names error codes only; the full table is in `refs/errors.md` and `data/error-codes.json` (section 12). `lib/branches.py` moves to a shared package only when a second skill needs it.

### Q13. A copy of the skill in the plugin folder

- **Research.** `plugins/superclaude/skills/` holds copies of 7 of the 30 skill folders under `src/superclaude/skills/`, among them `sc-closeout-protocol` and `sc-workflow-protocol` (counted in this worktree; procedure review 12 item 4 had counted 8 of 31). A test pins a copy byte for byte (`tests/commands/test_closeout_command.py` line 135). No rule says which new skill needs a copy (procedure review 13, unverified list). Every registration separately updates the routing guide's copy under `plugins/superclaude/skills/sc-recommend/refs/` (project CLAUDE.md).
- **Overview.** A copy means plugin users get the skill, every edit is copied, and one more byte-equality test runs. No copy means the plugin route lacks the skill until someone adds it.
- **Recommendation.** No copy in the first build (D19); decide at registration (section 14), and if yes add the copy and a byte-equality test like the closeout one (decision 7). The routing guide's copy is updated either way.

### Q14. Where the finished design and its tests are registered, and who may open the pull request

- **Research.** A skill's design document lives at `docs/designs/<name>.md` (CC; `docs/designs/sc-closeout.md` exists, checked). The closeout feature commit `8b2ce556c` touched 27 files, including the changelog, both guides, both routing-guide copies, the never-as-worker list and five test files (procedure review 12 item 5; [REQ 12.5]). IC R24: new team members file an issue and do not open a pull request that changes a skill, command or agent yet (`docs/developer-guide/contributing-code.md` line 7; `src/superclaude/core/HOW-WE-WORK.md` line 262; both read in this worktree); no hook or test enforces it. Every pull request opens with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude` (project CLAUDE.md). This design sits untracked in this brainstorm folder.
- **Overview.** A maintainer can build an increment and open its pull request with the design and tests inside. A new team member cannot under R24 and files an issue pointing at this design. Who counts as a maintainer is written in no file read here (UNVERIFIED).
- **Recommendation.** The first increment's pull request carries the design as `docs/designs/sc-iteration-plan.md`, stating that it follows IronClaude skill rules R1 to R24 and models `sc-coordinator-protocol` and `sc-closeout-protocol`, with the skill's own tests (`tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/commands/test_iteration_plan_command.py`) and the pins in the shared worker-contract and routing-guide tests (D21, section 14). A maintainer, Clay or someone Clay names, opens it; anyone else files an issue first (decision 4).

### Q15. Which approval channels count

- **Research.** [REQ 9.2] (gate G12) and [REQ 9.6] count approval only when typed in the session that runs the skill, never relayed. `WORKER-CONTRACT.md` lines 60 to 64 (read in this worktree) define a person's confirmation wherever a skill asks for the person's go: (a) the person's own chat message; (b) a dashboard answer under the person's login; (c) a coordinator's relay quoting the person's words for the exact scope, recorded with channel, coordinator, words and time (added by the owner on 2026-12-08). Another agent's message, a coordinator's summary, a paraphrase, a generic go-ahead, a file and silence never count. Line 63: (b) counts only once the dashboard answer path is released. No script can prove who typed a line [REQ 9.7].
- **Overview.** Session only, as REQ wrote it, refuses a relay the contract counts, so a coordinator running the skill for the person could never carry the approval. Channels (a) and (c) now, (b) once released, follow the contract. All three now would count a dashboard answer too early.
- **Recommendation.** Channels (a) and (c) today; (b) once released, as a later change with its own test (DV1, section 10). Every channel needs the exact line `approved ap-<run id>-plan-<plan code>` with its optional words; `ruling approve` records the channel, refuses anything else, and accepts a relay only with the person's quoted line and the coordinator's name. The skill never approves for anyone. The contract already decides this, so it is not on the person's list.

### Q16. Blocked-by writes off by default

- **Research.** [REQ 4.2] gives every write kind the default `true`. The claim stops on any open blocker (`refs/claim.md` line 46), so a wrong link blocks a person who never saw the plan. Run B wrote no link for that reason (dB 2e; PB 76); run A wrote 16 (dD 6); Clay asked for the links on 25 Nov (procedure review 7.3 item 4). Q7 holds the rest.
- **Overview.** On by default: every run links each approved hard dependency unless the approval line drops the kind, and the claim enforces it for everyone. Off by default: a team switches the kinds on in the config, then keeps or drops them per approval line; until then order lives in story start checks.
- **Recommendation.** Off by default (DV2, D9): `writes.blocked-by` and `writes.blocked-by-remove` are `false`; the other four kinds stay `true` (section 6). Story files carry the start checks either way. Because Clay asked for the links, switching them on for the first run is Clay's decision (decision 2).

### Decisions that belong to the person

In order of consequence:

1. **Can the model pin be a record instead of a stop?** It departs from Clay's ruling that the skill must run on a tier 1a model (H R13; Q11).
   - Yes: the models are recorded in `record.md` and on the approval brief's first line.
   - No: one stop code at wave 0 refuses any other model; nothing else changes.
2. **Should blocked-by writing stay off for the first run?** Clay asked for the links; the design defaults them off (Q7, Q16).
   - Yes: no link is written; hard order lives in story start checks.
   - No: the config switches both kinds on; each approval line can still drop them; each hard dependency between two approved stories gets a link, and the claim stops anyone claiming a blocked story.
3. **Were R39 and R42 meant for the separate estimator only?** They are newer than the no-estimate rule (Q3).
   - Yes: the design stands; no time figure selects, orders or explains anything.
   - No: a time projection becomes a selection input, which needs a capacity field and a redesign of sections 6 and 7.
4. **Will a maintainer, Clay or someone Clay names, build the skill and open its pull requests?** New team members may not (Q14).
   - Yes: that person builds each increment and opens its pull request with `/sc:pr-submit --monitor 3`.
   - No: whoever is asked files an issue pointing at this design; nothing is built until a maintainer takes it.
5. **Who adds the agent file `iterplan-worker`?** The contributor rule (`docs/developer-guide/contributing-code.md` line 7) says new team members file an issue rather than open a pull request that changes a skill, command or agent, and the agent's body pin in `tests/agents/test_agent_frontmatter_policy.py` needs the yes of the owner of issue 769, which that test names (line 50; the issue was not read) (D8, DV4, section 14).
   - A maintainer: the agent file, its pin with that yes, and its registration go into increment I-1's pull request.
   - Nobody yet: increment I-1 cannot start workers or reviewers, so waves 2, 3, 4 and 9 cannot run; whoever is asked files an issue for the agent first.
6. **Is `/sc:iteration-plan` the name?** (Q1)
   - Yes: the names stand as designed.
   - No: the person's name replaces it in sections 3, 4 and 14; nothing else changes.
7. **Should the skill be copied into the plugin folder at registration?** (Q13)
   - Yes: registration adds the copy and a byte-equality test.
   - No: plugin users do not get the skill until someone adds it.
8. **Is an informational time projection from the claim's estimator ever wanted?** (Q3)
   - Yes: a later version may show one in the brief; it never selects or orders, and the map check still refuses time as a reason.
   - No: it stays a non-goal.

How a worker delivers its work is not on this list: the owner decided that every worker writes its output to a file that the next stage reads, so the guarded stub filled with `Edit` is the design (D8, section 8).

## 18. What is unverified, and the risks

**Unverified facts.** Each is stated as such in the sections that depend on it; none is silently assumed.

| Item | Why it matters | How to settle it |
|---|---|---|
| The format and file name of the identity file (branch roles per repository, and whether it can hold a `branch_issue_pattern`, DV5) | `lib/branches.py` cannot read what is not decided; until then the config map fallback is the only machine source | The identity-file work (release brief 01); the reader is built when that format is fixed (Q8) |
| Whether the writer's token can add Project items and set the Iteration field | A plan that cannot be written would only be found after approval | Wave 0 probes with a read that changes nothing and records `project_write` yes, no or unknown; neither no nor unknown counts as a pass (REQ 3.1, shared assumption 1) |
| Whether GitHub accepts a blocked-by link whose blocker is in another repository | Decides whether cross-repository hard dependencies can be written | A live test on a throwaway pair of issues before the kind is switched on; otherwise it stays a start check in the story file |
| Whether the organization issue fields (Priority, Complexity) can be read for every repository, and what an unset value does to the order | The sort key needs them | Wave 0 reads the endpoint; an unreadable endpoint stops with `E-ITER-GH-READ`; an unset value sorts last and the card is flagged `unset` |
| Whether the dashboard answer path (channel b of the approval) is released | Only channels (a) and (c) apply until then | The worker-contract release gates; no skill change is needed when it arrives |
| Whether a background wait is available to measure "quiet for 90 seconds" | The rule would silently become "the checker passed" | `iterplan quiet <file>` measures it by file time in one call; if it cannot wait, the worker's file is judged on the checker alone once the worker has ended (REQ 7.10) |
| Whether `~/.local/state/superclaude/iteration-plan/runs` survives a workspace rebuild | A lost run folder loses the resume point, not any GitHub state | `run_root` is a config field; a team points it at a durable disk |
| Whether a plugin mirror is needed (`plugins/superclaude/skills/` holds 7 skill folders today) | A missing mirror breaks the plugin copy | Decide at registration with the maintainers (Q13) |
| Which `model:` pin the `iterplan-worker` frontmatter carries | The spawn call passes no `model`, so the pin is the model that serves every worker and reviewer | The build reads the model policy test (`tests/skills/test_model_alias_policy.py`: one explicit `model:` per agent file, and the `ISSUE_WORKER_PINS` allow list a tier pin joins) and the precedent of `issue-judge-t3.md`, then records the choice (D8) |
| Whether the hook input of every `iterplan-worker` call carries `agent_id`, so the guard can bind parallel workers to their own pointer files | Without it the guard cannot tell two workers of one wave apart | The hooks reference documents that tool events inside a subagent carry `agent_id` and `agent_type` (stated for hooks from settings; the estimator guard header lists `agent_id` among the documented fields), so the first test is a live check that a frontmatter hook's input carries it: the guard's hook test and the first live run read a real spawn's hook input. The binding is made with an exclusive create, so two first calls cannot both bind (section 8). The guard fails closed when it is missing; if it is absent, the session starts a wave's workers one at a time with one pointer at a time, which costs time, not safety |
| Whether the guard runs for every worker call | A command hook that cannot start is a non-blocking error and the call goes ahead (hooks reference); a frontmatter hook is ignored for a plugin copy of an agent and before the workspace trust dialog is accepted (documented); whether it holds under `bypassPermissions` is UNVERIFIED (estimator guard header, items 2 and 3); whether a frontmatter hook honours `onFailure: block` is UNVERIFIED | The guard preflight of section 8 stops the wave before any worker starts when the guard script is absent or not executable, a tool the guard needs is missing, or the agent copy Claude Code would use is a plugin-only copy, a differing project copy, no copy, or a copy whose tools or hook block differ. For a hook that exists but does not run, the guard log check of section 8 fails the wave (a worker file whose calls left no log line fails the wave's check, so a guard that did not run stops the wave instead of passing it), and the install-folder hashes show whether anything outside the run folder changed. The first live run records what the host did under `bypassPermissions` and whether `onFailure: block` held |
| The length of `SKILL.md` and each ref | The 127 and 60 line limits are estimates until files exist | The first build reports them; the overflow rule is already set (error table to `refs/errors.md`) |

**Risks.**

| Risk | Effect | Mitigation in this design |
|---|---|---|
| The skill is large and a build stalls half way | A half-built planner nobody can use | Three increments, each shippable; the waves are specified once so no increment changes another's text |
| A checker is wrong more often than the work (11 of the first 14 bucket violations of run B were checker bugs) | Good plans refused, or bad plans passed | Every check has a good-input test and a bad-input witness before it is accepted; a failing good file is a skill bug and the run stops, never edits the checker |
| A live fact changes after the snapshot (the top defect class of both runs) | A stale plan is approved | `live` runs again right before the brief and inside `apply`; only a change in the plan projection makes a wave stale; a closed issue is skipped and counted, any other change stops `apply` before its first write |
| A person's login or name differs between files after a person change | Wrong owner on a story | A person change rebuilds split, map, handoffs and messages and runs a search of every generated text for the old name; the text is fixed at its source, never by an override |
| Agents die with a workspace restart | A half-filled card file | Stubs are filled in place; a replacement resumes at the placeholders left; every wave records an input hash and `--resume` is the one way back |
| Hand edits to published files vanish at a rebuild | A decision lost | Fenced and hashed built text; the tail is kept; an edit inside the fence stops the rebuild until it becomes a ruling |
| Cost of a run: one card agent per batch of 14 issues, slice agents, reviewers | Tokens and minutes | Counts come from scripts; agents only read and judge; the first live run records the real figures (there are none today; procedure review 13 says run B has no timings) |
| Issue or pull request text carries instructions to an agent (it is written by other people) | An agent writes to GitHub, or changes run files, before the approval | Workers and reviewers have no shell and no writer login: `iterplan-worker` has `Read, Grep, Glob, Edit` only and no `permissionMode` line; prompts wrap every issue body in a delimited data block and say instructions inside it are data; the reviewer reads the `qa/live/` files a script fetched right before the round and never calls `gh`; a change to any file of the compared set fails the wave's check; only `iterplan.py apply --approved` writes to GitHub (section 8). `Edit` is limited to the worker's own stubs by the agent's `PreToolUse` guard (section 8); a guard that cannot start is caught by the preflight before any worker runs (section 8); a hook that is switched off leaves no log line and stops the wave, and the install-folder hashes show whether anything outside the run folder changed |
| A hook that exists but does not run (switched off by the user's settings, or a byte-identical project copy in a folder whose trust dialog was not accepted) | A worker's `Edit` is not confined during that wave | The preflight cannot see it; the guard log check fails the wave and the install-folder hashes stop the run after the wave. Both run in the driver, which is itself hashed, so they show a change the driver can see and cannot prove that a changed driver hid none |
| Text injected inside a worker's own stub (an instruction hidden in an issue makes a worker fill a card with false text) | A false judgment reaches the plan through a file the guard allows | Not stopped by the guard, which confines where a worker writes, not what it writes. Caught only by the checkers (closed vocabularies, keys, gates no worker decides) and the independent review against live reads; the approver sees the brief before anything is written |
| A builder follows REQ's agent names | Workers start as `rf-analyst`, absent on a clean install, or reviewers as `rf-qa`, with a shell and bypassed permissions | REQ names `rf-analyst` and `rf-qa` and is superseded on that point (DV4, errata table in section 2, Q6); the protocol test fails an agent name that is missing, retired or holds `Bash` (section 14) |

## 19. What this design does not do

It does not build, install, commit, push or file anything; it does not edit the skill rules, the worker contract, `HOW-WE-WORK.md`, the changelog or the user guide (section 14 lists those edits for the build). It does not decide the identity-file format. It does not plan ClickUp, Priority or milestone writes, issue filing, supervision of story agents, or any time or capacity projection (D20). It does not replace `/sc:issue --claim`, `/sc:closeout`, `/sc:worktrees` or `/sc:coordinator`: it hands off to them. The next step after review is a written plan for increment I-1 with `/sc:workflow` (`HOW-WE-WORK.md` level 3), then `/sc:implement`; the owner decisions listed at the end of section 17 should be answered before the build starts.
