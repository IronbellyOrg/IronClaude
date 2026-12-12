# Requirements specification: the IronClaude iteration-planning skill

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (opus:architect) -->
<!-- Merge date: 2026-12-10 -->

Variant 1 | model: opus | persona: architect (maintainability and extension scaffolding, only where a real requirement needs it)

Brainstorm output only: requirements and a proposed shape. Nothing is built, installed, committed or written to GitHub. Times are US Central.

Source short names used below: **PR** = `procedure-review.md` (this folder, with section number); **M<n>** = gap n of PR section 9; **P** = `PROTOCOL-RELEASE-PLANNING.md` (427 lines); **PA** and **PB** = the PROCESS files of run A (Iteration 3) and run B (Iteration 4), with line number; **IC R<n>** = rule n of `ic-skill-rules-and-models.md`; **dA to dH** = the digests under `digests/`; **H R<n>** = Clay's ruling n in digest H; **SB** = this folder's `seed-brief.md`; **CC** = `enrichment/codebase-context.md`; **ID** = IronFlow `release-plan-20261208/briefs/01-identity-file.md`. A fact with none of these is marked UNVERIFIED.

**Design stance.** One thin command, one protocol skill, one Python driver with a verb per mechanical step, one config file, one run folder. Copy the shape of `sc-coordinator-protocol` (router SKILL.md, wave table, refs read one per wave, stub-first templates, error table, result block; IC section 3 Model 1) and the split of `sc-closeout-protocol` (scripts read, decide and write after a read; the model writes bounded judgment files only; IC section 3 Model 2), as Clay asked (H R76, R81; SB constraints). Extension scaffolding is limited to three places where a recorded defect demands it: one key module (the repository table was typed in nine places, PR 5.4), one rulings mechanism (16 hand-written override files, PR 5.2), and input hashes per wave (derived files went stale, PR 7.1 rank 8). The design rests on one finding of the procedure review: the 31 failed reviews were rule and live-state failures, never mis-rankings (PR 7.1), so the skill is built from rules, checks and gates, not from scores.

<!-- Source: Base (original, modified) - source key replaced per Change #2; founding finding appended per Change #1 --> <!-- Source: Variant 2 (sonnet:analyzer), Section front matter (citation key) - merged per Change #2 --> <!-- Source: Variant 2 (sonnet:analyzer), Section front matter (founding finding) - merged per Change #1 -->

## 1. Skill identity

### 1.1 Identity table

| Item | Requirement | Source |
|---|---|---|
| Command | `/sc:iteration-plan`, file `src/superclaude/commands/iteration-plan.md`, at most 100 lines: frontmatter, Triggers (explicit only), Usage, Outputs, Boundaries, `## Activation` naming `Skill sc:iteration-plan-protocol` with both the installed path `~/.claude/skills/sc-iteration-plan-protocol/SKILL.md` and the project `.claude/skills/...` copy, then `## STOP rules (checked after Activation)`, Related Commands | IC R1, R5, R7, R9; `commands/coordinator.md` lines 57 to 67 |
| Skill | `src/superclaude/skills/sc-iteration-plan-protocol/`, frontmatter `name: sc:iteration-plan-protocol`; `SKILL.md` at most 127 lines (the ceiling of `sc-closeout-protocol`), a router only; HOW lives in `refs/`, one per wave | IC R9, R10, R12; PR 12 item 1 |
| Name | `iteration-plan` is a proposal; alternatives are open question Q1 | SB open question 1 |
| `allowed-tools` | `Read, Write, Edit, Bash, Task` (Task only to start `rf-analyst` workers and `rf-qa` reviewers, as `sc-issue-protocol` adds Task) | IC R11; PR 12 item 1 |
| Start a run | `/sc:iteration-plan [--config <path>] [--iteration "<title>"]`. Default config path `~/.config/superclaude/iteration-plan.json` (precedent: `issue-watch-defaults.json` under `~/.config/superclaude`). Without `--iteration`, the driver picks the next iteration on the board by start date and records it; the approval gate covers the choice | CC table row 1; P section 2 ("read the dates from the Project") |
| Resume | `/sc:iteration-plan --resume <run-id>`: the driver recomputes each wave's input hash and continues at the first wave that is unfinished or stale. A crash, a lost session or an owner ruling all use this one path. A second session resumes only with `--take-over` (section 7.2). A person who wants an edited config in the running run uses `--resume <run-id> --amend-config` (section 4) | P section 9 ("all state is on disk"); PR 7.4 |
| Refresh | `/sc:iteration-plan --resume <run-id> --refresh`: runs the refresh wave R, then resumes | P section 6; PR 9 M22 |
| Status | `/sc:iteration-plan --status <run-id>`: read-only; writes one status report from live reads and prints the result block | PR 9 M24 |
| Who may run it | a person, or a coordinator session on the person's recorded authorization; never a worker. Started as a worker it stops with `E-ITER-NOT-A-PERSON-SESSION` and prints no block (coordinator precedent). It goes on the never-as-worker list of `WORKER-CONTRACT.md` and gets no `--unattended` mode and no `## Unattended mode` section. Approval is only the approver's line typed in the session that runs it (section 9.6). | IC R16, R17; PR 12 item 2 |
| Waits | every wait on the person ends with one line that starts exactly `DECISION NEEDED:`. There are four wait kinds only: **approval** (wave 10); **review cap**, which applies to every review target (the link synthesis review at wave 4, the plan and handoff review at wave 9, and a refresh review at wave R); **branch role** (wave 0, a role that resolves nowhere, section 4.6); and **publication hand-off** (wave 12). Nothing else waits on the owner; every other person-facing outcome is a stop with a code and a result block. | IC R18; H R16, R28 |
| Usage stops | any other flag, `--refresh` or `--status` without a run id, `--resume` with `--config`, `--take-over` without `--resume`, or `--amend-config` without `--resume`: print usage and stop with no write, no block | `commands/coordinator.md` line 67; closeout error table row 1 |

<!-- Source: Base (original, modified) - numbered heading per Change #3; Waits row per Change #4; Resume row per Changes #63 and #64 (invariant probe INV-005, INV-006); Who may run it row per Change #41; Usage stops row per Changes #63 and #64 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 9 opening rule - merged per Change #41 -->

### 1.2 Will Do and Will Not Do

Will Do and Will Not Do in SKILL.md equal the command's Boundaries word for word (IC R22). Proposed bullets:

- **Will:** read live GitHub for every repository the config names; plan epics, features and stories with scripts and checked worker files; record every owner ruling with its date and reason; run the producer self-checks and an independent review before showing a plan; show the plan and wait for the owner's approval (`DECISION NEEDED:`); after approval write only the approved board fields, read every value back and list what it could not write; build the handoff files and the owner messages; print one result block last, also after a stop.
- **Will Not:** write to GitHub before the recorded approval; close, comment on, label, edit the body of, or set the Priority of any issue; commit, push, stage, merge or open a pull request itself; create a worktree or a branch; run as a worker; take a time or capacity estimate as a reason; name a person, login, organization, repository, Project number, iteration title or branch name in its own text or scripts; pass an Orca link flag; print or store a secret; create an issue of any kind; write to ClickUp; start, supervise, stop, steer or hand over a story agent or a running session (a plan owner change is never an instruction to a running session).

<!-- Source: Base (original, modified) - numbered heading per Change #3; Will Not list widened per Change #5 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 1 Will Not Do - merged per Change #5 --> <!-- Source: Variant 3 (haiku:backend), Section 6 rule 2 - merged per Change #5 -->

## 2. The hierarchy it plans

### 2.1 Levels

| Level | What it is | File or GitHub object | Source |
|---|---|---|---|
| Iteration | one value of the Project's Iteration field, with dates read from the board, never typed | GitHub object (Project v2 iteration option) | P step 0; dB 2a (`project-ids.json` held iteration option ids) |
| Epic | one per owner (person) per iteration, with a goal; the lead's kickoff file | file only; no GitHub issue is made | P step 12a ("No GitHub issue is made for an epic or a feature"); dC section 1 (`EPIC-FILE-TEMPLATE-4`) |
| Feature | one theme (bucket) inside one epic; in Iteration 4 a published file layer (36 feature files) | file only | PR 13 contradiction 13; dC section 1 (`FEATURE-INDEX-TEMPLATE-4`) |
| Story | one open GitHub issue, in any repository the config names, with its repository, base branch role and resolved base branch, lane, start checks, gate, questions and route | GitHub issue (the work) plus one self-contained story file (the instruction) | P step 12b; PR 8 ("129 stories each with repository, base branch and start checks"); answers M1 |
| Umbrella | a parent issue with open sub-issues; tracked, never a story (section 11.2, contradiction 1) unless a ruling says it is real work | GitHub issue with sub-issue links | PR 6.1 row "Parent and sub-issue links" |
| Board item | the Project v2 item of a story's issue; carries the Iteration value | GitHub object | dB 2b items 1 to 4 |
| Blocked-by link | GitHub issue dependency; read as input in every run; written only if open question Q7 says so | GitHub object | dB 2e; PR 12 item 10 |

<!-- Source: Base (original, modified) - numbered heading per Change #3; Story row source traced to gap M1 per Change #2 -->

### 2.2 Identity of an issue across repositories

An issue's canonical identity is the pair (repository node id, issue number), with the issue's own node id stored beside it for writes; the repository's full name is kept as a display fact. The display key `<KEY>-<number>`, where `<KEY>` is the repository's key in the config (section 4), is an alias for people and file names only and never chooses an API target. One module (`lib/keys.py`) parses, formats and resolves keys and canonical identities; no other code splits or builds either. `check cards` and `build map` refuse a display key that maps to two issues, two keys for one issue, an unknown key, and an issue node id that belongs to a different repository than its pair says. Offset keys (offset plus number) are not supported: five-digit keys were read as plain numbers, and planning key 20013 was checked against the wrong repository after publication (PR 11 row "Stale outside facts"). Owner-facing text never shows a key or a number alone (Change 7). An issue is always `<repository> #<number> (<one-line title>)` and a pull request is always `<repository> PR <number> (<one-line title>)`; neither is ever a bare number (H R52, R68; PR 9 M25).

<!-- Source: Variant 3 (haiku:backend), Section 2 (canonical identity) - merged per Change #6 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 2 (pull request reference form) - merged per Change #7 -->

### 2.3 Every repository in scope

The story set is all open issues of the configured repositories that pass selection (section 5), plus carried-over and owner-added issues. A repository marked `in_scope: false` is read for references only (Iroborus in Iteration 4 was excluded by the owner, dB 3b).

<!-- Source: Base (original, modified) - numbered heading per Change #3 -->

### 2.4 Input issue types

Issue types and parent chains of the input issues are read in wave 1 as facts and shown in the epic and feature files. An existing epic or feature issue may be linked from the epic or feature file; the skill never creates one, and owner epics are planning groups, not GitHub issue types.

<!-- Source: Variant 3 (haiku:backend), Section 2 (input issue types) - merged per Change #8 -->

## 3. The wave table

`iterplan <verb>` below is short for `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>` (section 7.1). Each ref is read only when the session reaches its wave (IC R12). 'Quiet' means the file has not changed for 90 seconds, measured by `iterplan quiet` (section 7.10; P section 9 completion rule). Every wave ends by writing its status and input hash to `state.json`.

<!-- Source: Base (original, modified) - "Quiet" sentence replaced per Change #82 (shared assumption A-005); cross reference narrowed to section 7.1 per Change #3 -->

### 3.1 Wave table

| Wave | Name | Ref | Commands | Template | Ends when |
|---|---|---|---|---|---|
| 0 | Intake | `refs/intake.md` | `iterplan intake` | `templates/record.md` | the config passed validation; `gh auth status` passed; every repository is readable, owned by `organization` and not a fork parent; org issue fields, board iterations, milestones and each repository's branch roles are read and stored with their source; the run folder, `state.json` and the record stub exist; the writer's Project write capability is checked by a read that changes nothing and recorded in `facts.json` as `project_write: yes`, `no` or `unknown`, and neither `no` nor `unknown` is counted as a pass |
| 1 | Snapshot and state of work | `refs/snapshot.md` | `iterplan pull`, `iterplan carryover`, `iterplan ongoing` | none | the snapshot is stamped; per-repository counts equal a second live count; every board item of every Iteration is read; `carryover.tsv` and `ongoing.tsv` have one row per issue they cover; `keys.tsv` covers every issue and pull request number |
| 2 | Cards | `refs/cards.md` | `iterplan prepare`, start one `rf-analyst` per batch, `iterplan check cards` | `card-file.md`, `prompt-card.md` | every card file passes `check cards` and is quiet |
| 3 | Themes and dependencies | `refs/themes.md` | `iterplan prepare merge`, one `rf-analyst`, `iterplan check buckets` | `buckets.md`, `prompt-merge.md` | every issue is in exactly one theme; every dependency line parses in the grammar of `refs/dependencies.md`; no cycle |
| 4 | Cross-issue analysis | `refs/links.md` | `iterplan pairs`, one `rf-analyst` per slice, `iterplan check links`, `iterplan apply links`, one `rf-qa` synthesis review | `links-report.md`, `prompt-links.md`, `qa-report.md` | either `pairs` found no candidate pair and wrote one `no-pairs` line to `record.md` (no slice worker and no synthesis review run), or every slice report passes; adjustments are applied to plan files only; a second `apply links` changes no file; and the synthesis review passed or the review-cap wait of section 9.5 applies |
| 5 | Selection | `refs/select.md` | `iterplan select` | none | `selection.tsv` has one row per issue with a closed reason; in plus out equals all; no closed issue is in; hard-dependency closure holds |
| 6 | Assignment | `refs/assign.md` | `iterplan assign` | none | every selected story has one owner with write access to its repository; no story is a leaving person's; the light profile holds; proposed theme owners are listed for approval |
| 7 | Work map and producer self-check | `refs/map.md` | `iterplan build map`, `iterplan check map` | none | lanes come from a topological order of each owner's selected stories (section 5.5); every check of `check map` passes |
| 8 | Handoffs, owner files and regression check | `refs/handoffs.md` | `iterplan build handoffs`, `iterplan check handoffs` | `epic.md`, `feature.md`, `story.md`, `readme.md`, `overview.md`, `message.md`, `restricted-writes.md` | the generator stopped on no missing route or scope; the regression assertions pass on the new tree and still fail on the kept negative witnesses |
| 9 | Independent review | `refs/review.md` | `iterplan prepare qa`, one `rf-qa`, fixes through `iterplan ruling add` and a rebuild | `prompt-qa.md`, `qa-report.md`, `qa-checks/*.txt` | a PASS whose recorded hashes equal the current plan and handoff hashes, or the review-cap wait of section 9.5 applies: there is no fourth review, the open blocking findings head the approval brief with a `DECISION NEEDED:` line, only Decision-graded findings can be accepted (section 9.5a), and an accepted cap is `capped-accepted`, never PASS |
| 10 | Live check and approval | `refs/approve.md` | `iterplan live`, `iterplan plan-writes`, `iterplan brief`, `iterplan ruling approve` | `approval-brief.md` | the approver's approval line (section 9.6) is recorded in `approvals.tsv` with its time and the plan hash, or the owner's changes are recorded as rulings and the run resumes at the first stale wave |
| 11 | Apply to the board | `refs/apply.md` | `iterplan apply` (dry run), `iterplan apply --approved <id>` | `restricted-writes.md` | every writable row is written or skipped with a reason; the read-back has no mismatch; counts per iteration equal the approved list minus the listed skips; restricted rows are listed for the person who can write them |
| 12 | Publish brief and messages | `refs/publish.md` | `iterplan publish-prep` | `publish-brief.md`, `message.md` | the handoff tree and the publish brief exist; the person is asked who publishes (`DECISION NEEDED:`); one message per owner is written |
| 13 | Close and return | `refs/return-contract.md` | `iterplan status --final` | `record.md`, `result.md` | the record's first line is `Status: complete` and one result block is printed last |
| R | Refresh (entered by `--refresh`) | `refs/refresh.md` | `iterplan pull --refresh`, one `rf-analyst` re-check worker, `iterplan prs`, then resume; when the refresh added issues, wave 3 runs `iterplan prepare place`, one `rf-analyst` in place mode and `iterplan check buckets` before `pairs --new` in wave 4 | `prompt-recheck.md` | the drift report is written; changed issues are re-carded; every pull request a card names is read live; the driver resumes at the first stale wave |

<!-- Source: Base (original, modified) - numbered heading per Change #3; wave 0 Ends when per Change #78 and consistency rule 10; wave 4 Ends when per Change #9; wave 6 Ends when per Change #11 (write access); wave 7 Ends when per Change #73 (lanes per owner, consistency); wave 9 Ends when per consistency rules 7 and 8; wave 10 Commands per Change #56 and Ends when per consistency rules 15 and 17; wave 11 Ends when per Change #67; wave R Commands per Change #62 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 5 - merged per Change #9 -->

### 3.2 Where the Iteration 4 steps went

Per PR 4 rows 4b, 12c, 12d, 12e and R: cross-issue analysis is wave 4 (M6); carry-over and the ongoing-work check run in wave 1 and again inside `iterplan live` in waves 10 and 11 (M10, M12); the producer self-check is wave 7 plus the generator self-check of wave 8, both before any review (M14); the handoff regression check is wave 8 (M16); refresh is wave R with re-check and pull request reads built in (M22).

<!-- Source: Base (original, modified) - bold label turned into a numbered heading per Change #3 -->

### 3.3 Order change against P

P ran overlap (step 4) before buckets (step 5). Here themes come first because cross-issue slices are whole themes (PR 9 M6), and the overlap pass is folded into wave 4: one worker kind, one report format whose link types already include `duplicate`, `merge-scope` and `related` (dC section 1, `XLINK-PROMPT-TEMPLATE`). Run B ran both passes (74 overlap pairs and 231 cross-issue pairs) and the synthesis still found 8 contradictions (PR 4 rows 4 and 4b).

A refresh that adds issues runs a theme placement step before `pairs --new`. `prepare place` writes the stub `plan/theme-additions/<stamp>.md` (one block per new issue) and the prompt from `prompt-merge.md` in `place` mode; the worker puts each new issue into an existing theme or a new named theme and never changes an existing member. `check buckets` checks `plan/buckets.md` together with every `plan/theme-additions/*.md`: every open in-scope issue in exactly one theme, the dependency grammar, no cycle. On a refresh, `ends_3` needs that refresh's additions file to pass. `prepare merge --rebuild` is refused during a refresh, so theme-owner proposals the owner has seen are kept; a new theme gets its proposed owner from `assign` like any other, and re-theming the whole set needs a new run.

<!-- Source: Base (original, modified) - numbered heading per Change #3; refresh theme placement requirement appended per Change #62 (invariant probe INV-030) -->

### 3.4 Dropped from P

| Dropped | Why | Source |
|---|---|---|
| Two blind selection planners and the `/sc:adversarial` merge of their plans | 35 minutes to merge two plans that agreed on the same 21 issues, superseded the next day by tiers; run B dropped them; P itself says "run one planner or none" | P sections 11 and 12 (change 1); PR 4 row 5b |
| Step 7, the decisions agent (**decided: dropped**) | Run B skipped it under rule 15 and still finished; its useful part, a recommended answer per open question, moves into the card and cross-issue worker outputs (`questions.tsv`); the part rule 15 cannot cover (owner hold, permission, spend, removal) becomes gates (section 5) | PR 4 row 7; PR 13 contradictions 7 and 8; PR 9 M5, M7 |
| Step 9, `RECOMMENDATION.md` and its five build scripts | Run B had no recommendation file; the owner read per-owner tables and the map. Replaced by `PLAN.md` (the plan and decisions record) and the approval brief, both built by script | PR 3 row 1; PR 4 row 9 |
| Step 11, version and milestone check | Not done in run B; versions and release names belong to the release skills now in flight; branch facts are read in wave 0 | PR 4 row 11; PR 12 item 9 |
| Steps 13a and 13b (release, running the iteration, supervision) | The release belongs to the release skills; running and supervising story agents belongs to `/sc:coordinator` (its waves 2 to 8); this skill ends at publication and messages | PR 9 M23; `sc-coordinator-protocol` SKILL.md wave table |
| The HTML viewer and `protocol-fill.sh` | The viewer was hand-written and superseded on 6 Dec; the record is now a template, not assembled from parts | dA section 7; PR 5.3 |

<!-- Source: Base (original, modified) - numbered heading per Change #3; Step 9 row per Change #36 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 8.2 `plan-record.md` row - merged per Change #36 -->

## 4. The configuration file

One JSON file per team, read only by `scripts/lib/config.py`. The model is `cli/issue_watch/defaults.py` (closed key set, 64 KB cap, regular file only, a typed `ConfigError`; CC row 1) plus a `schema` field (CC row `ccsession-tag/models.py`). Two differences from that precedent, each with its reason: there are no built-in defaults (a planner with no team has nothing to plan, so a missing file is STOP `E-ITER-CONFIG-MISSING`), and wave 0 copies the file into the run folder as `config.lock.json` with its hash, so a resumed run plans with the config it started with. `--resume` reports a config file whose hash changed since the lock (one record line) and keeps the locked copy. A person who wants the edited file runs `--resume <run-id> --amend-config`, which runs `iterplan intake --amend`: it validates the file at the path recorded at intake, reruns the live wave 0 checks the changed keys need, records each changed key as a `config-change` ruling (session, citing the diff), writes the new `config.lock.json`, and marks stale only the waves the changed keys feed: `people`, `capability_tags` and `writer` mark wave 5 and every later wave; `areas` and `light_profile` mark wave 6 onward; `time_zone` marks wave 7 onward; `handoff` marks wave 8 onward; `writes` marks wave 10 onward. A change to `organization`, `project_number`, `iteration_field`, `repositories` or `run_root` is refused (`E-ITER-CONFIG-INVALID`; start a new run). Review loops and the approval follow the normal staleness rules, and the plan hash covers `config.lock.json`.

<!-- Source: Base (original, modified) - resume sentences replaced per Change #64 (invariant probe INV-006) -->

### 4.1 Who owns each part

The config is written by a person, never by the skill.

| Part | Owned and edited by | Why it lives there and not elsewhere |
|---|---|---|
| People, roles, status, load, share, write access, capabilities | the approver (the one person with `role: approver`) | facts about the team that hold across iterations; run B learned each one as a dated ruling (PR 6.3) and lost it at the end of the run |
| Areas (subjects one person owns) and capability tags | the approver | same; owner rulings R9, R41, R48 and R66 were each one area (dH 3.3) |
| Repository list and keys | the approver | typed in nine places in run B (PR 5.4) |
| Themes and theme owners | the run, not the config | themes are rebuilt from the cards every iteration (17 in Iteration 3, 20 in Iteration 4; PR 4 row 5); `iterplan assign` proposes theme owners and the owner approves them in wave 10, which closes P's open item "theme owners not confirmed" (P line 407) |
| Branch names | each repository's identity file (ID); until a repository has one, the `repositories[].branches` map of this config, which is refused for any repository whose identity file is found, so there is never a second source | a second source of branch names repeats the problem the identity-file work exists to solve (ID section 1; PR 12 item 9); section 4.6; section 7.4 `lib/branches.py` |
| Iteration titles and dates | the Project board | P section 2 ("read the dates from the Project, never from memory") |
| Capacity in days or issues per person | nowhere | rule 12 (P section 4); section 6 |

<!-- Source: Base (original, modified) - numbered heading per Change #3; People row "push access" became "write access" per Change #11; Branch names row per Change #14 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 4 "Branch roles and the identity file" - merged per Change #14 -->

### 4.2 Fields

Every key below is required unless a default is given; any other key at any level is `E-ITER-CONFIG-INVALID` naming its path.

| Field | Type | Rule | Source |
|---|---|---|---|
| `schema` | string | exactly `iteration-plan/1` | CC |
| `organization` | string, GitHub login | owner of the Project and of every configured repository; owner names are compared without regard to case. At wave 0 `intake` reads each configured repository's fork parent; a repository whose owner is not `organization`, or that equals the discovered fork parent of another configured repository, is `E-ITER-REPO-REFUSED`, which keeps a fork's public parent out by construction. | P section 2 row "Project number and owner" |
| `project_number` | integer | the Project v2 number under `organization` | dB 3b (a literal in seven scripts) |
| `iteration_field` | string | name of the Project's Iteration field; options and dates are read live | P section 2 row "Iteration" |
| `time_zone` | IANA zone name | every time a person reads is shown in it with its label; logs keep UTC | P rule 9; H R2; dB 3a (zone typed in 12 scripts) |
| `repositories[]` | list, 1 or more | one object per repository | M1 |
| `repositories[].key` | `^[A-Z][A-Z0-9]{1,7}$`, unique | prefix of every display key `<KEY>-<number>` (section 2.2); never digits, so a key cannot be read as an issue number | PR 11 row "Stale outside facts" (planning key 20013); answers M1 |
| `repositories[].repo` | `owner/name` | owner equals `organization` | answers M1 |
| `repositories[].in_scope` | boolean | `false`: read for references only, never a story | dB 3b (Iroborus excluded) |
| `repositories[].handoff_home` | boolean | exactly one `true`, and that repository is in scope; the handoff tree is published there | PR 12 item 7 |
| `repositories[].branches` | object, optional | role word to branch name; refused for a repository whose identity file exists | M30; X-011 |
| `people[]` | list, 1 or more | exactly one `role: approver`, and that person is `active` | M2 |
| `people[].id` | `^[a-z][a-z0-9-]{0,23}$`, unique | used in file names and rulings, never a login | |
| `people[].name` | string | the name owner-facing text uses | H R52 |
| `people[].login` | GitHub login (the issue-watch login pattern), unique | assignee and approval identity; checked live at wave 0 | dB 3c (logins typed in nine places); answers M2 |
| `people[].role` | `approver` or `member` | only the approver's own words approve a plan (section 9.6) | P section 1 |
| `people[].status` | `active`, `leaving` or `left`; `since` (date) required for the last two | `leaving` and `left` get no new story; their GitHub assignment is ignored by assignment rule 4; their removals are exact rows (section 6.7) | M4; H R63, R66 |
| `people[].load` | `normal` or `light`, default `normal` | `light` applies `light_profile` | M3; H R31, R43 |
| `people[].share` | integer 1 to 10, default 1 | relative split, used only to propose theme owners (section 6); never a time or a capacity | P section 2 row "People and shares"; H R7 |
| `people[].access` | object | one entry for every configured repository key, each `write`, `read` or `none`; a missing or unknown repository key is `E-ITER-CONFIG-INVALID` | M2; H R47, R49, R63 |
| `people[].capabilities` | list of tags from `capability_tags`, may be empty | the kinds of work this person may take | dE 2.1 ("needs host investigation", "only an organization owner can change rulesets"); H R67; answers M2 |
| `writer` | person id | the person whose login is the GitHub account that writes after approval; the account `gh` runs as is read at wave 0 and must equal that login, else `E-ITER-WRITER` (exit 4) before any other read | M2; dD 6 |
| `capability_tags[]` | list of `{tag, meaning}` | closed list; the card prompt pastes each tag with its one-line meaning, and a card may name only these | PR 6.3 row "Capability" (no data file existed); answers M2 |
| `areas[]` | list of `{id, owner, meaning, title_words}` | a subject one person owns whatever its theme or GitHub assignee; `owner` is an active person id; `title_words` (may be empty) is a mechanical cross-check of the card's judgment | P section 2 row "Owned areas"; dE 3.3 (#926 missed by title alone) |
| `light_profile` | object, required when any person is `light` | `sizes` (subset of XS to XL), `max_share_percent` (0 to 100, a ceiling and never a target), `max_stories` (integer or null), `exclude` (list from the closed set `architecture-change`, `dependency`, `shared-scope`, `security`, `permission`, `ruleset`, `worker-contract`, `design-shaping`, `owned-by-other`; an unknown tag is `E-ITER-CONFIG-INVALID`) | M3; `split4.sh` rule W (dB 3c); H R31, R43, R56, R67 |
| `minimum_stories` | integer or null, default null | the owner's minimum; reported against the count, never reached by relaxing a rule (section 5) | P rule 12 and step 6a |
| `handoff` | `{folder, pr_role, read_role}` | `folder` is a path in the handoff repository that contains `{iteration}` (the board title through `slug()`, section 7.4); `pr_role` is the branch role the publication pull request targets; `read_role` is the role owners read the handoff from | M21, M30 |
| `writes` | object, optional | one boolean per write kind of section 7.8 (`board-add`, `iteration`, `assignee-add`, `assignee-remove`, `blocked-by`, `blocked-by-remove`), each default `true`; a kind switched off is never planned, and the approval line can drop a kind for one run (section 9.6) | U-008; Q7 |
| `run_root` | path, default `~/.local/state/superclaude/iteration-plan/runs` | where run folders live; `~` is expanded | open question Q1 |

Not in the config on purpose: the card batch size (14), the links slice size (24), the number of shared title words that makes a candidate pair (`overlap_title_words`, 3), the quiet time (90 seconds) and the worker deadline (20 minutes, Change 76) live in `data/thresholds.json`, read by the scripts and pinned by a test, because they never changed between runs (dB 3d); a maintainer may change one with its reason written next to it. There is no capacity, no weight table (section 5) and no model setting (Q11).

<!-- Source: Base (original, modified) - numbered heading per Change #3; `organization` row per Change #10 (`allowed_owners` row deleted); `repositories[].key` and `.repo` rows per Changes #2, #6 and #10; `repositories[].branches` row per Change #14; `people[].status` row per Change #23; `people[].push` row replaced by `people[].access` per Change #11; `writer` row per Change #12; `light_profile` row per Change #13; `handoff` row per Change #66; `writes` row per Change #30; gap trace per Change #2; "Not in the config on purpose" per Change #16 --> <!-- Source: Variant 3 (haiku:backend), Section 4 - merged per Change #10 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 4 - merged per Changes #11, #12, #13, #14, #16 and #30 --> <!-- Source: Variant 3 (haiku:backend), Section 6 rule 6 - merged per Change #23 -->

### 4.3 Validation

`lib/config.py` is pure: it reads one file and runs no command (the issue-watch rule). It refuses, as `E-ITER-CONFIG-INVALID` with the key path: an unknown key, a wrong type, a file over 64 KB or not a regular file, a duplicate key, id or login, an `access` map that misses a repository or names an unknown one, a `handoff_home` key that names no repository, an area or capability that names nobody active, a leaving or left person who owns an area, and any value shaped like a GitHub token (`gh[pousr]_`, `github_pat_`), whose value is never echoed. `iterplan intake` then checks live: every login exists, every repository is readable and its owner is `organization`, the Project and its iteration field exist, and the authenticated account equals the configured `writer`'s login (`E-ITER-WRITER`, exit 4, otherwise). Repository full names are compared without regard to case, so two names that differ only in case are a duplicate (`E-ITER-CONFIG-INVALID`). `intake` reads each repository's node id at wave 0 and keys the repository by it (section 2). A configured full name that differs from the live name, because of a rename or a transfer, stops wave 0 with `E-ITER-REPO-RENAMED` naming both; `live` compares the node ids again before the brief and inside `apply` and stops the same way.

<!-- Source: Base (original, modified) - numbered heading per Change #3; `access` clause per Change #11; writer clause per Change #12; owner clause per consistency rule 10 (Change #10); repository identity checks appended per Change #70 (invariant probe INV-023) --> <!-- Source: Variant 2 (sonnet:analyzer), Section 4 `writer` and G1 - merged per Change #12 -->

### 4.4 No literal in the skill

The skill's own text, refs, templates and scripts name no person, login, organization, repository, Project number, iteration title or branch name (SB constraints). They use config fields, keys and branch roles. Branch names appear only in the external config, in identity files and in generated files. `tests/skills/test_iteration_plan_protocol.py::check_no_literals` (section 12.1) scans the skill folder for the values of a deny-list fixture that holds the current team's names, and for three patterns: a `--repo` argument that is not a variable, a run of five digits, and a backticked branch name or `origin/<name>` from the fixture.

<!-- Source: Base (original, modified) - numbered heading per Change #3; branch-name sentence per Change #14; cross reference narrowed to section 12.1 per Change #3 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 4 "Branch roles and the identity file" - merged per Change #14 -->

### 4.5 Shape example

A shape example with invented values (it lives in the user guide and the test fixtures, never in the skill):

```json
{
  "schema": "iteration-plan/1",
  "organization": "example-org",
  "project_number": 7,
  "iteration_field": "Iteration",
  "time_zone": "America/Chicago",
  "repositories": [
    {"key": "APP", "repo": "example-org/app", "in_scope": true, "handoff_home": true},
    {"key": "OPS", "repo": "example-org/ops", "in_scope": true, "handoff_home": false}
  ],
  "people": [
    {"id": "ana", "name": "Ana", "login": "ana-gh", "role": "approver", "status": "active",
     "share": 3, "access": {"APP": "write", "OPS": "write"}, "capabilities": ["design", "org-owner"]},
    {"id": "ben", "name": "Ben", "login": "ben-gh", "role": "member", "status": "active",
     "load": "light", "access": {"APP": "write", "OPS": "read"}, "capabilities": []}
  ],
  "writer": "ana",
  "capability_tags": [
    {"tag": "design", "meaning": "the story decides a design that other stories build on"},
    {"tag": "org-owner", "meaning": "needs organization owner rights, for example rulesets"}
  ],
  "areas": [{"id": "sessions", "owner": "ana", "meaning": "the session launcher", "title_words": ["session launcher"]}],
  "light_profile": {"sizes": ["XS", "S"], "max_share_percent": 10, "max_stories": null,
                    "exclude": ["dependency", "shared-scope", "design-shaping"]},
  "minimum_stories": null,
  "handoff": {"folder": ".dev/iterations/{iteration}/", "pr_role": "daily", "read_role": "release"}
}
```

The skill ships `templates/team.example.json` with placeholders only (`<org>`, `<login>`, `<repo>`). `lib/config.py` refuses any value that still holds a placeholder (`E-ITER-CONFIG-INVALID`), so the shipped file is refused as shipped. The default config path stays `~/.config/superclaude/iteration-plan.json`.

<!-- Source: Base (original, modified) - numbered heading per Change #3; `allowed_owners` line deleted per Change #10; `access` maps per Change #11; `writer` line per Change #12; `exclude` list per Change #13 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 4 and Section 8.2 `team.example.json` row - merged per Change #15 -->

### 4.6 Branch roles and the identity file

The skill's text, refs, templates and generated files use role words only (`daily`, `staging`, `release`, the vocabulary of ID; its file name and format are UNVERIFIED). `lib/branches.py` resolves each needed role of each repository in this order: (1) the repository's identity file, read as section 4.7 says (Change 80); (2) the config field `repositories[].branches`, an object from role word to branch name, allowed only while that repository has no identity file (`E-ITER-CONFIG-INVALID` when both exist); (3) an approver `branch-role` ruling recorded at the branch-role wait. A role that none of these resolves stops wave 0 with `E-ITER-ROLE-UNRESOLVED` (exit 5, the branch-role wait). The live default branch is never used as the `daily` role or any other role: it is recorded in `facts.json` as a fact and shown beside the resolved name when the two differ, because in IronClaude itself the default branch is `master` while daily work targets `integration` (R2-B New evidence 5). Every resolved name keeps its source (identity file and commit, config, or ruling id). Every story's base is its repository's `daily` role; the handoff read point is `handoff.read_role`.

The live default branch is never used for `daily` or any other role; a repository with no identity file and no `branches` map entry stops at wave 0 with `E-ITER-ROLE-UNRESOLVED` (exit 5, the branch-role wait) even when its default branch is readable. When the resolved `daily` branch differs from the default branch, `facts.json` and the approval brief show both.

<!-- Source: Variant 2 (sonnet:analyzer), Section 4 "Branch roles and the identity file" - merged per Change #14 --> <!-- Source: Base (original, modified) - closing paragraph per Change #59 (invariant probe INV-010) -->

### 4.7 Reading the identity file

The identity file is read without a checkout, through `lib/gh.py` and the contents API (read only), from the repository's live default branch, the only ref knowable before any role resolves; `facts.json` records the ref and the commit read. Reading the file from the default branch never makes that branch a role (section 4.6). The identity-file work must agree to this bootstrap; its file name and format are UNVERIFIED.

<!-- Source: Base (original, modified) - new sub-section per Change #80 (shared assumption A-003) -->

