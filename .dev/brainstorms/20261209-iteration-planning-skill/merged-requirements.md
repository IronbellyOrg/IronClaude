---
brainstorm: iteration-planning-skill
adversarial_status: pass
convergence_score: 1.00
base_variant: variant-1-opus-architect (opus:architect)
merged_from: nested/adversarial-1/adversarial/merged-output.md
generated: 2026-12-10
note: "Convergence is 135 of 137 points unanimous after a sequential round 2; the invariant probe (38 findings) and the independent re-scan (26 findings, all blocking and medium fixed) are the checks against agreement without scrutiny."
---

Where design-spec.md (section 2, departures and errata) disagrees with this file, the design wins.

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

An issue's canonical identity is the pair (repository node id, issue number), with the issue's own node id stored beside it for writes; the repository's full name is kept as a display fact. The display key `<KEY>-<number>`, where `<KEY>` is the repository's key in the config (section 4), is an alias for people and file names only and never chooses an API target. One module (`lib/keys.py`) parses, formats and resolves keys and canonical identities; no other code splits or builds either. `check cards` and `build map` refuse a display key that maps to two issues, two keys for one issue, an unknown key, and an issue node id that belongs to a different repository than its pair says. Offset keys (offset plus number) are not supported: five-digit keys were read as plain numbers, and planning key 20013 was checked against the wrong repository after publication (PR 11 row "Stale outside facts"). Owner-facing text never shows a key or a number alone. An issue is always `<repository> #<number> (<one-line title>)` and a pull request is always `<repository> PR <number> (<one-line title>)`; neither is ever a bare number (H R52, R68; PR 9 M25).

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
| 8 | Handoffs, owner files and regression check | `refs/handoffs.md` | `iterplan build handoffs`, `iterplan check handoffs` | `epic.md`, `feature.md`, `story.md`, `readme.md`, `overview.md`, `message.md`, `restricted-writes.md` | the generator stopped on no missing route or scope; the regression assertions pass on the new tree and still fail on the kept negative witnesses; or the selection is empty (section 5.4), in which case no tree is required |
| 9 | Independent review | `refs/review.md` | `iterplan prepare qa`, one `rf-qa`, fixes through `iterplan ruling add` and a rebuild | `prompt-qa.md`, `qa-report.md`, `qa-checks/*.txt` | a PASS whose recorded hashes equal the current plan and handoff hashes, or the review-cap wait of section 9.5 applies: there is no fourth review of an open finding id whose subject did not change (section 9.3), the open blocking findings head the approval brief with a `DECISION NEEDED:` line, only Decision-graded findings can be accepted (section 9.5a), and an accepted cap is `capped-accepted`, never PASS |
| 10 | Live check and approval | `refs/approve.md` | `iterplan live`, `iterplan plan-writes`, `iterplan brief`, `iterplan ruling approve` | `approval-brief.md` | the approver's approval line (section 9.6) is recorded in `approvals.tsv` with its time and the plan hash, or the owner's changes are recorded as rulings and the run resumes at the first stale wave |
| 11 | Apply to the board | `refs/apply.md` | `iterplan apply` (dry run), `iterplan apply --approved <id>` | `restricted-writes.md` | every writable row is written or skipped with a reason; the read-back has no mismatch; counts per iteration equal the approved list minus the listed skips; restricted rows are listed for the person who can write them |
| 12 | Publish brief and messages | `refs/publish.md` | `iterplan publish-prep` | `publish-brief.md`, `message.md` | the handoff tree and the publish brief exist; the person is asked who publishes (`DECISION NEEDED:`); one message per owner is written; or the selection is empty (section 5.4), in which case no tree, brief or wait is required |
| 13 | Close and return | `refs/return-contract.md` | `iterplan status --final` | `record.md`, `result.md` | the record's first line is `Status: complete` and one result block is printed last |
| R | Refresh (entered by `--refresh`) | `refs/refresh.md` | `iterplan pull --refresh`, one `rf-analyst` re-check worker, `iterplan prs`, `iterplan prepare qa --target refresh`, one `rf-qa`, then resume; when the refresh added issues, wave 3 runs `iterplan prepare place`, one `rf-analyst` in place mode and `iterplan check buckets` before `pairs --new` in wave 4 | `prompt-recheck.md`, `prompt-qa.md`, `qa-report.md` | the drift report is written; changed issues are re-carded; every pull request a card names is read live; the refresh review passed on `qa-checks/refresh.txt`, or the review-cap wait of section 9.5 applies; the driver resumes at the first stale wave |

<!-- Source: Base (original, modified) - numbered heading per Change #3; wave 0 Ends when per Change #78 and consistency rule 10; wave 4 Ends when per Change #9; wave 6 Ends when per Change #11 (write access); wave 7 Ends when per Change #73 (lanes per owner, consistency); wave 9 Ends when per consistency rules 7 and 8; wave 10 Commands per Change #56 and Ends when per consistency rules 15 and 17; wave 11 Ends when per Change #67; wave R Commands per Change #62 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 5 - merged per Change #9 -->

### 3.2 Where the Iteration 4 steps went

Per PR 4 rows 4b, 12c, 12d, 12e and R: cross-issue analysis is wave 4 (M6); carry-over and the ongoing-work check run in wave 1 and again inside `iterplan live` in waves 10 and 11 (M10, M12); the producer self-check is wave 7 plus the generator self-check of wave 8, both before any review (M14); the handoff regression check is wave 8 (M16); refresh is wave R with re-check and pull request reads built in (M22).

<!-- Source: Base (original, modified) - bold label turned into a numbered heading per Change #3 -->

### 3.3 Order change against P

P ran overlap (step 4) before buckets (step 5). Here themes come first because cross-issue slices are whole themes (PR 9 M6), and the overlap pass is folded into wave 4: one worker kind, one report format whose link types already include `duplicate`, `merge-scope` and `related` (dC section 1, `XLINK-PROMPT-TEMPLATE`). Run B ran both passes (74 overlap pairs and 231 cross-issue pairs) and the synthesis still found 8 contradictions (PR 4 rows 4 and 4b).

A refresh that adds issues runs a theme placement step before `pairs --new`. `prepare place` writes the stub `plan/theme-additions/<stamp>.md` (one block per new issue) and the prompt `prompts/place-<stamp>.md` from `prompt-merge.md` in `place` mode; the worker puts each new issue into an existing theme or a new named theme and never changes an existing member. In place mode a new issue never joins a theme or part that already holds 24 issues; the worker uses an existing part with room or opens a new part `<theme>/<part>` of that theme (one theme for assignment, section 6.3). `check buckets` checks `plan/buckets.md` together with every `plan/theme-additions/*.md`: every open in-scope issue in exactly one theme, the dependency grammar, no cycle. On a refresh, `ends_3` needs that refresh's additions file to pass. `prepare merge --rebuild` is refused during a refresh, so theme-owner proposals the owner has seen are kept; a new theme gets its proposed owner from `assign` like any other, and re-theming the whole set needs a new run.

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

Not in the config on purpose: the card batch size (14), the links slice size (24), the number of shared title words that makes a candidate pair (`overlap_title_words`, 3), the quiet time (90 seconds) and the worker deadline (20 minutes) live in `data/thresholds.json`, read by the scripts and pinned by a test, because they never changed between runs (dB 3d); a maintainer may change one with its reason written next to it. There is no capacity, no weight table (section 5) and no model setting (Q11).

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

The skill's text, refs, templates and generated files use role words only (`daily`, `staging`, `release`, the vocabulary of ID; its file name and format are UNVERIFIED). `lib/branches.py` resolves each needed role of each repository in this order: (1) the repository's identity file, read as section 4.7 says; (2) the config field `repositories[].branches`, an object from role word to branch name, allowed only while that repository has no identity file (`E-ITER-CONFIG-INVALID` when both exist); (3) an approver `branch-role` ruling recorded at the branch-role wait. A role that none of these resolves stops wave 0 with `E-ITER-ROLE-UNRESOLVED` (exit 5, the branch-role wait). The live default branch is never used as the `daily` role or any other role: it is recorded in `facts.json` as a fact and shown beside the resolved name when the two differ, because in IronClaude itself the default branch is `master` while daily work targets `integration` (R2-B New evidence 5). Every resolved name keeps its source (identity file and commit, config, or ruling id). Every story's base is its repository's `daily` role; the handoff read point is `handoff.read_role`.

The live default branch is never used for `daily` or any other role; a repository with no identity file and no `branches` map entry stops at wave 0 with `E-ITER-ROLE-UNRESOLVED` (exit 5, the branch-role wait) even when its default branch is readable. When the resolved `daily` branch differs from the default branch, `facts.json` and the approval brief show both.

<!-- Source: Variant 2 (sonnet:analyzer), Section 4 "Branch roles and the identity file" - merged per Change #14 --> <!-- Source: Base (original, modified) - closing paragraph per Change #59 (invariant probe INV-010) -->

### 4.7 Reading the identity file

The identity file is read without a checkout, through `lib/gh.py` and the contents API (read only), from the repository's live default branch, the only ref knowable before any role resolves; `facts.json` records the ref and the commit read. Reading the file from the default branch never makes that branch a role (section 4.6). The identity-file work must agree to this bootstrap; its file name and format are UNVERIFIED.

<!-- Source: Base (original, modified) - new sub-section per Change #80 (shared assumption A-003) -->


## 5. Factor weighing

### 5.1 Weights or tier rules

**SB open question 2: tier rules and sort keys, no scoring table.** Weighing therefore has four kinds of action: **filter** (in or out, with a closed reason), **tier** (the in reasons `ready`, `after-dependency` and `answered-in-work`, which set ready order), **sort key** (order inside a feature) and **gate** (never overridden by a recommendation). No recorded defect was a mis-ranking (PR 7.1, ranks 1 to 8), so nothing here needs a score. Neither run had a numeric weight. Clay never typed one (dH 3.2; H R79 asks for "weighting" with no numbers), and every factor was applied as a tier rule, a wave rule, a split rule or a sort key written by the planning session (PR 6). The only numeric table (XS 0.25 to XL 8 working days) was the capacity cut Clay rejected twice (P rows 11 and 21; dE 3.1 row "Capacity guess"). This design keeps rules for four reasons: every result must carry a reason a reviewer can check against one rule (run B's 16 hand-written override files exist because every row needed a dated reason, PR 5.2); a weighted sum can trade a missing hard dependency against a high priority, which breaks dependency closure; a rule can be tested with one negative case, a weight cannot; and the owner's changes in both runs were rule changes ("leave out what is too complicated", "nothing waits on me", "whole themes"), never number changes (PR 7.3). Q2 in section 13 holds the research and the recommendation.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 5 - merged per Change #17 -->

### 5.2 What the cards carry

The card keeps P's 18 judgment fields (P section 7, card file format) with one change and three additions, each demanded by a recorded defect:

| Field | Change | Defect it answers |
|---|---|---|
| `gate` (was "hold or blocker") | closed kind `none`, `hold`, `permission`, `spend` or `removal`, then the text | run B needed 32 owner gates that P had no concept for; a worker's "decide inside the work" reached two of them (PB 49, 51; PR 13 contradiction 7; M7) |
| `area` (new) | one `areas[].id` from the config or `none` | ccsession work was found by title words only and #926 was missed (dE 3.3) |
| `needs` (new) | capability tags from the config, or `none` | capability was a case-by-case ruling: host access, organization owner, design-shaping (dE 2.1; H R67) |
| `open-questions` (new) | one line per open question: question, kind (`scope`, `design`, `safety` or `gate`), and one of: a recommended answer, `not-now`, `issue-owner-decides`, or `answered <link to the issue comment that answers it>` | the decisions step is dropped (section 3.4); P row 34 found rulings missing because `questions.tsv` was filled from notes, not from every card |

`check cards` refuses a `gate`-kind question that carries a recommended answer: an owner hold, permission, spend or removal is never decided inside the work (PB 51, rule added for the protocol).

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 4 - merged per Change #21 -->

### 5.3 Each factor

What the two runs did, and what this design does:

| Factor | Iterations 3 and 4 | This design | Affects |
|---|---|---|---|
| Priority | organization field, orders rows inside a bucket and stories in the sort key; proposed changes shown, never written (PR 6.1, 6.2) | read live from the organization issue field (wave 0 and 1); sort key position 2; card proposals appear in the approval brief only; used only where the account can read it: no value sorts after the lowest value and the card is flagged `unset` (section 5.5) | order |
| Size | card XS to XL; orders easy first; limits questions answered in the work to XS, S, M for new issues (PB 72) | the same; never a capacity (rule 12) | select, order, light profile |
| Complexity | organization field Simple, Medium, Complex; sort key (PR 6.2) | the same; used only where the account can read it: no value sorts after the lowest value and the card is flagged `unset` (section 5.5) | order |
| Architecture change | `large` left out with everything waiting on it, never offered (P rule 14); run B also dropped it at tiers 1 and 2 | out with reason `too-large`; never offered to reach a count; an owner may add one only by an `include` ruling with the owner's quoted words | select |
| Dependencies | hard edges, greatest fixpoint (P step 6a); run B added partial, conditional, completion constraint and state-of-the-world waits (PR 8; M9) | one grammar, section 5.6 | select, order |
| Blockers and relationships | GitHub blocked-by links written in run A, none in run B (dB 2e); overlap verdicts and xlink link types (PR 4 rows 4, 4b) | live blocked-by links (wave 1) count as `hard` and win over the card; wave 4 link types: `duplicate` (a close shown as a proposal only), `merge-scope` (same lane), `same-owner` (section 6.2), `conflicts` ("between people" line or same lane), `related` (note) | select, order, assign |
| Parent links | umbrella not selected; P 2c and SA 3.9.8 disagreed; `parents.tsv` went stale and let two parents in (PR 6.1) | parents read live in wave 1 every run; umbrella out unless an `umbrella-real-work` ruling (contradiction 1); a link to one's own parent is no dependency unless a `dependency` ruling says so (P step 6) | select |
| Carry-over | all 24 open Iteration 3 issues joined Iteration 4, with or without a pull request; status note and route needed (PR 6.1; M10) | every open issue whose board value is the ending iteration is in with reason `carried-over`; wave 8 stops on one with no status note, or with merged code and no route or scope line | select, handoff |
| Claimed or in progress | "not planned again", continue the claim or the pull request (PR 6.1; `ongoing-check.py`) | `ongoing.tsv` (wave 1; in waves 10 and 11 its columns in `live/plan-facts.tsv`, section 7.5 `live`): picked up by an active configured person keeps that person and gets a Scope line naming the claim, pull request or branch; picked up by someone outside the config is out (`held-outside-team`); a leaving person's half-done work stays in with a Scope line to continue it (run B `scope-4.tsv` 313) | select, assign, handoff |
| Gates | 32 rows of hand text (dE 2.4) | card `gate`; `hold` is out; `permission`, `spend` and `removal` stay in and the gate text wins over any recommendation (PB 49) | select, handoff |
| Open questions | never gate work (P rule 15; H R16) | answered in the work; `not-now` keeps the issue out (P step 6a); with no recommended answer only XS, S and M stay in | select |
| Already elsewhere | closed, in another iteration, or in a release milestone with no iteration (dE 2.2 `excluded.tsv`) | out with `closed`, `other-iteration` or `release-milestone` | select |
| Owner minimum | "at least 50" reached by adding waiting issues (P step 6a) | P rule 15 already puts those issues in; a shortfall is reported in the brief with the largest out reasons, and no rule is relaxed to meet it | report only |

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; P rule 15 named per Change #20; unset field values per Change #79 (shared assumption A-002) --> <!-- Source: Variant 3 (haiku:backend), Section 5 - merged per Change #18 -->

### 5.4 Selection rules

`iterplan select` applies them in this order; the first rule that fires gives the row its reason from the closed vocabulary in `data/vocabulary.json` (the single source the checker and the prompts read).

| Order | Rule | Row |
|---|---|---|
| 1 | closed in the newest snapshot or live read | out `closed` (P rule 13) |
| 2 | owner ruling `exclude` or `move` | out `owner-excluded` or `moved` |
| 3 | owner ruling `include` | in `owner-added` |
| 4 | board value is another iteration that is not the ending one | out `other-iteration` |
| 5 | board value is the ending iteration and the issue is open | in `carried-over` |
| 6 | in a milestone and with no iteration value | out `release-milestone` |
| 7 | `ongoing.tsv` (or, after a live read, the `picked-up` column of `live/plan-facts.tsv`) marks it `picked-up` and every login in that evidence (assignee, pull request author, branch login prefix) is outside the config, or the assignee set holds no active configured login and at least one login outside the config | out `held-outside-team` |
| 8 | parent with open sub-issues and no `umbrella-real-work` ruling | out `umbrella` |
| 9 | fit `close-candidate` or `stale`, or still-relevant `already-done` | out `close-candidate` or `stale` (shown as proposals; nothing is closed) |
| 10 | gate kind `hold` | out `hold` |
| 11 | architecture `large` or fit `too-large` | out `too-large` |
| 12 | a question answered `not-now` | out `not-now` |
| 13 | a question with no recommended answer and size L or XL | out `question-too-large` |
| 14 | everything else: fit `ready`, `needs-dependency` or `needs-decision` | in `ready`, `after-dependency` or `answered-in-work` |
| 15 | repeated over every in row, whatever its reason: no person passes the candidate filter of section 6.1 (active, `write` access, capabilities cover the card's `needs`) | out `no-writer`, with the missing access or capability per person in `detail` |
| 16 | repeated to a fixpoint: an in row with a `hard` dependency on an open issue that is out | out `behind-left-out` with the key it waits on |

Rows 5 and 3 come before the rules that would drop a carried-over or owner-added issue, because the owner's carry-over rule and an owner's ruling outrank a card judgment; a `hard` dependency of such a row on an issue that is out becomes an "after <key>" start line instead of a removal, and the approval brief lists it. `select` refuses to finish (exit 1) when in plus out does not equal every open in-scope issue, when a closed issue is in, or when the checks of rules 15 and 16 change anything on a second pass.

An empty selection is a valid outcome: `brief` shows 'No story selected' with the out reasons and counts; the approval covers only the rows that are not about stories (removals of `left` logins); `build handoffs` and `publish-prep` build nothing, and the publication hand-off wait does not happen; `complete` does not require a published folder when the story count is 0.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; rule 7 per Change #71 (INV-024); empty selection per Change #69 (INV-022) --> <!-- Source: Variant 2 (sonnet:analyzer), Section 6 rule A - merged per Change #20 -->

### 5.5 Order

`iterplan build map` fixes the order in code, from run B's `work-map.sh` (PR 6.2): inside a feature, a same-person prerequisite or merge-scope partner first, then a selected story before any later-iteration item the feature names for context, then Priority (Urgent to Low), then the card `kind` (gap, then enhancement, then bug; H R3; the card's `kind` values map `gap-closer` to gap, `enhancement` to enhancement and `bug-fix` to bug, and `docs`, `test`, `chore` and `decision` sort after bug in that order: this mapping is a design choice, UNVERIFIED against Clay's words), then the number of issues it unblocks (more first), then Complexity (Simple to Complex), then Size (XS to XL), then the key. Features inside an epic follow their best story. Lanes are computed per owner, from a topological order of that owner's selected stories over `hard`, `partial`, `planned-order` and `merge-scope` edges; lanes run in parallel and the stories in a lane run in sequence. A `hard`, `partial` or `merge-scope` edge between two owners' stories becomes a 'between people' start check on the dependent story, never a shared lane. Order never depends on an open question (P rule 15) or on a time figure (P rule 12). Organization issue fields (Priority, Complexity) are used only where the account can read them. An issue with no value sorts after the lowest value and its card is flagged `unset`; an `orgs/<org>/issue-fields` endpoint the account cannot read stops wave 0 with `E-ITER-GH-READ`. The key is the last tie-break, so the order is the same on every run.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; per-owner lanes per Change #73 (INV-032); unset field values per Change #79 (A-002) --> <!-- Source: Variant 2 (sonnet:analyzer), Section 5 - merged per Change #19 -->

### 5.6 Dependency grammar

`refs/dependencies.md` and `data/vocabulary.json` hold one grammar. Every edge is a record `{from, to, kind, scope, condition, evidence}`, and `evidence` is required on every edge (a card line, a link report row, a live blocked-by link or a ruling id). Kinds: `hard` (a whole-story launch prerequisite; the only kind closure runs over); `partial` (`scope` names the exact part that waits; the story joins the lane with 'only <part> waits' and never gets a whole-story launch check); `conditional` (`condition` states a testable condition; skipped for order and shown until resolved); `completion` (constrains finishing, not launching: the story may start, and its story file carries a 'Finish after <reference>' line); `after-state` (a world-state wait, recorded as `{story, predicate, evidence, resolver}`, where `resolver` names the person or event that settles it; it sets the start line 'after ...'); and `planned-order` (an owner's sequencing). An unknown external prerequisite stays visible and is never marked complete without live evidence.

<!-- Source: Variant 3 (haiku:backend), Section 5 - merged per Change #18 -->

## 6. Assignment by ownership and capability

`iterplan assign` (wave 6) gives every selected story exactly one owner and writes `plan/assignment.tsv` (key, person id, rule, reason) and `plan/themes.tsv` (theme, proposed owner, basis). Every rule below was a run B split rule or a dated owner ruling (`split4.sh` rules 0, O, 1, T, W in dB 3c and dE 2.1; PR 6.3); what changes is that the data comes from the config and the rulings file instead of code and hand TSVs.

<!-- Source: Base (original) -->

### 6.1 Who may take a story

Before any rule, a person is a candidate for a story only when all four hold:

1. `status` is `active` (a leaving or left person is never a candidate; H R63, R66).
2. They have `write` access to the story's repository. Access is read live at wave 0: for the writer account by `gh api repos/<owner>/<name>` (`.permissions.push`, the read that explained Ironeye#13 on 2 Dec, dD 6), for the others by the collaborator permission endpoint `gh api repos/<owner>/<name>/collaborators/<login>/permission`. The stricter of the config value and the live value binds, and every disagreement is listed in the approval brief under 'Access mismatches' (H R47: access changes during a run). When the live read fails, item 2a applies.
2a. When the live access read fails for a person and a repository, access is `unknown`. `unknown` counts as eligible from the config for assignment only; the approval brief lists the pair under 'Access not verified', and every `assignee-add` row for that pair is listed there by name. A live `none` or `read` always wins over the config.
3. Their `capabilities` cover every tag in the card's `needs` (the "host investigation", "organization owner" and "not design-shaping" rulings of dE 2.1 and H R67, now data).
4. For a `light` person, the light profile passes (section 6.6).

A story with no candidate never reaches `assign`: `select` rule 15 puts it out as `no-writer`, and the approval brief lists it with the missing access or capability, so the owner can grant access instead (H R47). If `assign` still finds a selected story with no candidate (an input changed after `select`), it exits 1 with `E-ITER-NO-OWNER` and the run resumes at wave 5.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; item 2a per Change #65 (INV-011) --> <!-- Source: Variant 2 (sonnet:analyzer), Section 6 rule A - merged per Change #11 and Change #20 -->

### 6.2 Rules, first match wins

| # | Rule | Run B form | Source |
|---|---|---|---|
| 1 | an owner `person` ruling | `person-overrides.tsv` (63 rows) | PR 5.2 |
| 2 | work already picked up by an eligible configured person stays with them (`ongoing.tsv`) | run A `person-overrides.tsv` #442; `excluded.tsv` "continue that claim" | dE 2.1, 3.3 |
| 3 | the card's `area` goes to the area owner when eligible; when not, the conflict is listed in the brief and the next rule decides | split rule 0 (ccsession, IronOps, InfraDocs, Ironeye) | P section 2 row "Owned areas"; H R9, R41, R48, R66 |
| 4 | an issue assigned on GitHub to an eligible active configured person keeps that person | split rule 1 | P step 8; P row 27 |
| 5 | a `same-owner` pair from wave 4 takes the owner of the member placed by the higher rule; when rules 1 to 4 already placed the two members with different people, nothing moves and both owners' files name the pair under "between people" | `xlink-same-owner.tsv` (25 rows) applied as overrides | dE 2.4; P step 12a ("names both and says they settle it together") |
| 6 | the theme's approved owner | rule T, `theme-owner.tsv` | H R11; P rule 14 |
| 7 | the light rule (section 6.6) | rule W, `WILLIAM_SHARE` | PB 60; H R31, R43, R63; answers M3 |

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; gap trace added per Change #2 -->

### 6.3 Whole themes to one person

Rule 6 gives a whole theme to its owner (H R11; P row 25). A theme is split only by rules 1 to 5 and 7, or because its owner cannot take a story (no write access or no capability); each split story names its rule in `assignment.tsv` and the brief lists every split. A story of a theme that its owner cannot take goes to the eligible person with the lowest ratio of stories held to `share`, as run B moved IronOps and InfraDocs stories to the one account that could push there (PR 6.3 row "Repository access"). A theme split into parts for slicing stays one theme for assignment: rule 6 and the theme-owner proposal treat a theme and its parts as one whole.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; write access per Change #11; theme parts per Change #68 (INV-017) -->

### 6.4 Theme owner proposals

For each theme, `assign` proposes the eligible person who already holds the most of its stories through rules 1 to 4; with no such holder, or a tie, the person with the lowest ratio of stories held to `share`. A light person is proposed for a theme only when every story of that theme passes the light profile (run B gave William two whole themes, buckets 6 and 9; dE 2.1). The proposals are part of the plan the owner approves in wave 10; a change is a `theme-owner` ruling, after which the run resumes at wave 6.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 -->

### 6.5 Capacity and split

There is no capacity field and no balancing pass. Run A's balance rule (move the smallest issues to the person furthest below a target share, `split.sh` rule 4) is dropped, because balancing after bucketing is what split themes across people (P row 25). `share` only breaks ties in the theme proposals above. The approval brief shows, per person, the count of stories by size and the number of lanes that start now; it never shows days, hours or a weighted load (PB 61 reported "Ryan 49, Clay 39.5, Leandro 33.25" in day weights although rule 12 bans them; PR 6.3 row "Balance").

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 -->

### 6.6 A lighter load for newer people

The light rule runs after rules 1 to 6 and only moves stories that rule 6 placed (never one held by rules 1 to 5). A story passes the light profile when its size is in `sizes` and it matches no tag in `exclude`. Each tag is matched from data and defined once in `data/vocabulary.json`: `architecture-change` when the card's architecture change is not `none`; `dependency` when the story has an unmet dependency; `shared-scope` when it is in a `merge-scope` or `same-owner` pair; `permission` when its gate kind is `permission`; `owned-by-other` when its card `area` is owned by another person; `design-shaping`, `security`, `ruleset` and `worker-contract` when the card's `needs` holds a capability tag of that name (UNVERIFIED that Iteration 4's cards would have carried those tags; a team that uses one of these four declares it in `capability_tags`). A story that carries a gate of any kind (`hold`, `permission`, `spend` or `removal`) is never given to a light person, whatever `exclude` holds (the base rule, kept after the merge). It takes whole themes first, then stories of one theme together (bundles of similar work, H R63), smallest first, up to the ceiling. The ceiling is the lower of `max_share_percent` of the selected set, rounded down, and `max_stories` when it is not null; a ceiling of 0 gives the light person no story through this rule. It stops early rather than padding: the ceiling is never a target (PB 60, "a small fourth person is not padded to a quota"). Run B held the light person at four hand-picked stories with `WILLIAM_SHARE=0` (PR 6.3); the same outcome is a `max_stories` value or `person` rulings, not a code edit.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 4 and rule W - merged per Change #13 -->

### 6.7 The leaving person

A `leaving` or `left` person is never a candidate, and their GitHub assignment is ignored by rule 4 (`split4.sh` ignored the `IB-Lea` assignee; dB 3c). Their stories fall through rules 1 to 7 like any other, which sends them by theme to people with write access (H R63: "in bundles of similar work and only to someone who can push"); a half-done story carries a Scope line that names their pull request or branch to continue (run B `scope-4.tsv` 313, dC 6). Removals are exact: `apply-plan.tsv` holds one `assignee-remove` row per issue and login, each listed by name in the approval brief, never a sweep. A `leaving` person's login is removed only from the stories this plan gives to someone else. A `left` person's login gets one proposed row for every open issue in every configured repository still assigned to it; the approver drops any one row with an `assignee-keep` ruling before approving (H R66, R68; 19 removals in run B, dD 6). Each removal the writer account cannot make goes to `restricted-writes.md` with the person who can make it, as run B could not remove one on a repository where the writer had only read access (dD 6, 6 Dec row). `check map` fails when any story or any "between people" line names a leaving or left person as an actor.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; write access per Change #11 --> <!-- Source: Variant 3 (haiku:backend), Section 6 rule 6 - merged per Change #23 -->

### 6.8 Rule 12 against R39 and R42

**SB open question 3.** Rule 12 stays the planning rule: no time or capacity figure selects, orders, splits or explains anything (P rule 12; H R6, R10), and `check map` fails on a reason, note or route that states a time figure as a reason, the defect of P row 23 ("used 12 days left as a reason"). R39 and R42 were said about issue 721, a separate time-estimating tool, and ask that time projections come from the team's own completed issues and include human response time (dH 3.7: "This is about issue 721"). They do not ask the planner to cut by time, so they do not conflict with rule 12 once each is held to its own job. This version shows no time figure and builds no projection: an evidence-based projection (R39, R42, issue 721) is a deliberate non-goal of this skill, and `check map` refuses a time figure as a reason. IronClaude already estimates hours per piece at claim time (`src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`, checked in this worktree), so every story file says 'the claim produces the estimate' and gives no number. Whether that table comes from the team's own completed issues, as R39 asks, is UNVERIFIED. Q3 in section 13 holds the full item.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 5 Time - merged per Change #22 -->

### 6.9 Clearing the way for the planned owner

Every selected story whose planned owner is not its only assignee gets, for each other assignee who is a configured person, either an exact `assignee-remove` row with reason `reassign`, listed by name in the approval brief under 'Assignees removed', or, when the approver keeps that assignee with an `assignee-keep` ruling or the writer cannot remove them, a start check in the story file: 'The claim stops while <login> is assigned (`/sc:issue --claim`, `refs/claim.md` line 44); <named person> removes them first.' An assignee outside the config gets that start check and never a removal row. A removal the writer account cannot make is listed in `restricted-writes.md` with the person who can make it. For every `left` login, `build map` plans and `plan-writes` writes one `assignee-remove` row (reason `left`) for every open issue in every configured repository still assigned to it, each listed by name in the brief; the approver drops any one with an `assignee-keep` ruling. Nothing is removed without its own row. `build map` computes every write intent (assignee adds, `reassign` and `left` removals, `assignee-keep` drops, blocked-by adds and removals, and which are restricted by the wave 0 permissions) into `plan/map.json`; `build handoffs` and `plan-writes` read that list; `plan-writes` only adds the observed values and the action ids.

<!-- Source: Base (original, modified) - invariant probe INV-027 and INV-025 per Change #60 -->

## 7. Scripts

### 7.1 One driver

Python only. `scripts/iterplan.py` parses the verb and calls one function per verb; the rules live in `scripts/lib/`. Python standard library only, run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb>` (the `sc-issue-protocol` form, PR 12 item 3; a workspace hook blocks bare `python`, PR 12 item 8). No bash: run B's shell defects were quoting, whitespace separators, awk comments and shared `/tmp` names (PR 7.2), and none of them can recur in this form. The installed copy is run, never a checkout's own copy (PR 12 item 3, coordinator wave 0). Replaced: the 84 scripts of both runs (PR 1 item 3).

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 -->

### 7.2 Rules every verb follows

- Every verb except `intake` takes `--run <run dir>`, holds `<run>/run.lock`, an exclusive lock created atomically, and refuses with `E-ITER-RUN-LOCKED` (exit 4) while another holder exists. The lock records the session id and host only. It is never removed automatically: it moves only by `--take-over` and is released by `status --final`; a lock is never removed because it is old or because a process is gone. The lock covers the run, not one verb: `intake` creates `run.lock` with the session id, and every verb of that session keeps it. Before it starts a worker, the session runs `iterplan worker --stub <file> --id <worker id>`, which appends the stub, the worker id and the session id to `workers.tsv`. A `--resume` from another session is refused with `E-ITER-RUN-LOCKED` until the person runs `--resume <run-id> --take-over`, which runs `iterplan worker --take-over`: every stub a worker started that has not passed its checker is marked abandoned in `workers.tsv`, copied to `backup/` and stubbed again, and the lock moves to the new session. Recovery never relies on age or on a process id. Temporary files go to `<run>/tmp/`, never to a fixed `/tmp` name (PR 7.2: `/tmp/cardfacts.tsv`, `/tmp/cur-open.txt`).
- Every file in the run folder has exactly one writer verb, named in `refs/` and pinned by a test. This settles contradiction 9: `mapinputs.sh` emptied `questions.tsv` that `apply-xlink.sh` filled (PR 13 item 9), which cannot happen when only one verb writes the file.
- A verb that builds a worker file refuses to overwrite one a worker has started (`E-ITER-OVERWRITE-REFUSED`, exit 4) unless run with `--rebuild`, which first copies the existing output to `backup/before-<verb>-<n>/` and logs the copy in `record.md` (the `prepare-xlink.sh` guard, dB 1d; run B lost four chunk reports to a re-run in the wrong mode, PR 7.2).
- Every verb prints its last line as `ITERPLAN <verb> <status> key=value ...` (one line per step, the closeout style, IC section 3 Model 2) and appends one line to `record.md`.
- **Wave end checks.** Each "Ends when" cell of the wave table in section 3.1 is one function `ends_<wave>()` in `lib/state.py`. The first verb of a wave runs the previous wave's function and records the wave's status, input hash and output hash in `state.json`; `status` runs all of them. A recorded input hash that no longer matches marks the wave and every later wave stale, which makes "no review starts until the last change" mechanical (PR 7.1 rank 8). Each verb stores its result as a receipt `receipts/<stamp>-<verb>.json` holding `verb`, `generation`, `input_hashes`, `output_hashes`, `status` and `errors`, written by that verb only; `lib/state.py` rebuilds `state.json` from the receipts at the start of every verb, so no verb edits another verb's file. A **generation** is a counter that `build map` increments each time it writes a `plan/map.json` whose bytes differ from the last one; reviews, findings and approvals name the generation they saw.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; run lock per Change #63 (INV-005) --> <!-- Source: Variant 3 (haiku:backend), Section 7 - merged per Change #25 and Change #27 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 7 - merged per Change #28 -->

### 7.3 Exit codes

Exit codes are the same for every verb.

| Code | Meaning | What the session does |
|---|---|---|
| 0 | done, every check passed | next step |
| 1 | a check failed or a write did not read back; one violation per line | fix the source (worker file, ruling) and rerun; never edit a generated file |
| 2 | usage, config or run-folder error | stop with the code |
| 3 | a GitHub read failed after three tries | stop with `E-ITER-GH-READ`; nothing was written |
| 4 | refused by a guard (approval, owner, lock, stale hash) | stop with the code |
| 5 | needs a person | end the message with one `DECISION NEEDED:` line (one of the four wait kinds of section 1) |

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; wait kinds per Change #4 -->

### 7.4 Library modules

Each module carries one rule that a recorded defect demands.

| Module | Owns | Rule it carries |
|---|---|---|
| `lib/config.py` | load and validate the config (section 4) | pure: reads one file, runs no command |
| `lib/keys.py` | parse, format and resolve display keys `<KEY>-<number>` and canonical identities | no other code splits or builds a key or a canonical identity; a node id must belong to its repository (section 2.2; the offset table typed in nine places, PR 5.4) |
| `lib/gh.py` | every GitHub call | builds `--repo <owner>/<name>` or a `repos/<owner>/<name>/...` path from the config, never the `{owner}/{repo}` form; refuses an owner other than `organization`; three tries on a read, none on a write (`apply` owns its retry); never prints a token; no Orca call; a fake transport for tests |
| `lib/state.py` | run folder, lock, hashes, `ends_<wave>()` | section 3.1's "Ends when" column, one function per row; one function `slug()` makes every path part from remote text: lower case, ASCII letters, digits and hyphens only, every other character replaced by a hyphen, runs of hyphens collapsed, leading and trailing hyphens removed, at most 64 characters, never empty (an empty result becomes `iteration`); every path built from it is resolved and checked to stay under `run_root` or under the handoff folder, and a path outside both is refused (exit 2) |
| `lib/rulings.py` | `rulings.tsv` | append-only; a correction is a new row that names the one it supersedes (the `PROCESS.md` rule, dG 6.1) |
| `lib/render.py` | every owner-facing name, time and table | an issue is always `<repository> #<number> (<one-line title>)` and a pull request is always `<repository> PR <number> (<one-line title>)`; neither is ever a bare number; times in `time_zone` with its label (H R2, R52, R68; M25) |
| `lib/branches.py` | branch role resolution | identity file first (format UNVERIFIED), then the config `branches` map (refused when an identity file exists), then a `branch-role` ruling; never the live default branch; every resolved name keeps its source |
| `lib/tables.py` | read and write every run-folder TSV | only through `data/tsv-schemas.json`; no other code opens a TSV (run B's TSVs had no header row, dC 6) |
| `data/vocabulary.json` | every closed value list | the one source that checkers and prompt builders both read |

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; `lib/gh.py` per Change #10; `slug()` per Change #66 (INV-012) --> <!-- Source: Variant 3 (haiku:backend), Section 2 - merged per Change #6 --> <!-- Source: Variant 2 (sonnet:analyzer), Sections 2, 4 and 8.4 - merged per Change #7, Change #14 and Change #32 -->

### 7.5 Verbs

| Verb | Wave | Reads | Writes | Checks, refuses, exit codes |
|---|---|---|---|---|
| `intake [--config P] [--iteration "T"]`, `intake --amend` | 0 (`--amend` at a resume) | config; `gh auth status`; per repository `gh api repos/<o>/<n>` (readable, owner, fork parent, writer permissions, default branch); identity files; organization issue fields `gh api orgs/<org>/issue-fields` (P step 0, P row 1); the Project's iteration options and dates by GraphQL; milestones; each login; people's write access (section 6.1) | the run folder `<run_root>/<slug(iteration title)>-<yyyymmdd-hhmm>/`, `config.lock.json`, `facts.json` (each fact with its source and read time), `state.json`, `record.md` stub; `facts.json` records the target iteration's board title and its resolved option id; every later verb, `apply` included, uses that id, never the title | config (exit 2, `E-ITER-CONFIG-MISSING` or `E-ITER-CONFIG-INVALID`); auth (exit 4, `E-ITER-GH-AUTH`, before any other call); `gh` account not the configured `writer` (exit 4, `E-ITER-WRITER`); owner not `organization`, or a fork parent (exit 4, `E-ITER-REPO-REFUSED`); repository unreadable (exit 3, `E-ITER-REPO-UNREADABLE`); `--iteration` title not on the board, or no later iteration by start date (exit 2, `E-ITER-NO-ITERATION`); a branch role that `lib/branches.py` cannot resolve (exit 5, `E-ITER-ROLE-UNRESOLVED`, the branch-role wait of section 4.6). Without `--iteration` it takes the next iteration by start date and records it; the iteration whose dates hold today is the ending one. `--amend` (run by `--resume <run-id> --amend-config`) validates the file at the path recorded at intake, reruns the live wave 0 checks the changed keys need, records each changed key as a `config-change` ruling (session, citing the diff), writes the new `config.lock.json`, and marks stale only the waves the changed keys feed (section 4); a change to `organization`, `project_number`, `iteration_field`, `repositories` or `run_root` is refused (`E-ITER-CONFIG-INVALID`; start a new run). At wave 0 `intake` runs a check of the writer's Project write capability that changes nothing and records `project_write: yes`, `no` or `unknown` in `facts.json` (the exact API field for fine-grained tokens is UNVERIFIED; until it is settled the result is `unknown`). `no` makes every `board-add` and `iteration` row restricted, listed for a person who can make it. Neither is ever counted as a pass |
| `pull [--refresh]` | 1, R | paged: open issues of every configured repository, pull requests open or merged since the ending iteration began, board items of every iteration (no `--limit` ceiling, unlike `--limit 600` in `apply-approved.sh`, dB 2b), issue field values, parent and sub-issue links, blocked-by links of every open in-scope issue | `snapshot/<stamp>/*.json`, `snapshot/current`, `keys.tsv`, `issues.tsv`, `board.tsv`, `fields.tsv`, `parents.tsv`, `blocked-by.tsv`, `known.tsv` (every issue and pull request key, rebuilt each pull, P row 5) | a second count per repository must equal the snapshot, else one re-pull, then exit 1 `E-ITER-SNAPSHOT-COUNT` (PR 4 row 1: 42 issues appeared in an hour). Each pull writes a new `snapshot/<stamp>/`; `snapshot/current`, one line naming the stamp, is rewritten last and only when the second live count per repository equals the snapshot. A failed, partial or rate-limited pull leaves the previous complete snapshot current, and every later verb reads the snapshot that `snapshot/current` names. `--refresh` never drops a carried-over or owner-added key (PB 84), writes `drift/<stamp>.md` (P section 6 step 1), writes `cards/closed.tsv`, the keys of issues closed since their card was made, rebuilt on every refresh; a card is never moved or edited after its worker finished (P section 6 step 2 is met by the list, not by a move), makes one card batch for new issues (step 3) and the re-check stub and prompt for changed issues (step 4) |
| `carryover` | 1 (and inside `live`) | `board.tsv`, issues, pull requests | `carryover.tsv`: key, ending iteration, assignees, open pull request, merged pull request and the branch it merged into, needs status note, needs route; inside `live`, its column of `live/plan-facts.tsv` instead, and `carryover.tsv` is not rewritten | exit 1 when the board read is incomplete |
| `ongoing` | 1 (and inside `live`) | per open in-scope issue: assignees, `closedByPullRequestsReferences`, open and merged pull requests whose title, body or head branch names it, remote branches of the issue's own repository whose name holds `issue-<number>` followed by `-` or by the end of the name | `ongoing.tsv`: key, state, assignees, closing and naming pull requests, branches, `picked-up` or `none`, evidence; inside `live`, its columns of `live/plan-facts.tsv` instead, and `ongoing.tsv` is not rewritten | rows equal open in-scope issues and every row has the fixed column count (the `ongoing-check.py` assertion, dD 4). Remote branch names replace run B's read of local worktrees on one machine (dD 4); a worktree whose branch was never pushed is not seen, and the record says so |
| `prepare` | 2 | `issues.tsv`, snapshot, config | `inputs/<KEY>.md` (body, comments cut at 2,000 characters, P step 2), `manifest.tsv`, batches of at most 14 by repository and subject, card stubs with machine data, prompts from `prompt-card.md` with the vocabulary, capability tags and areas pasted | inputs equal manifest rows; unfilled markers equal issues times judgment fields; no `@@` token left (P step 2); exit 1 |
| `prepare merge` | 3 | cards | `plan/buckets.md` stub (themes and a Dependencies section), `prompts/merge.md` | refuses a started file |
| `prepare place` | R (as wave 3) | cards, `plan/buckets.md`, the issues the refresh added | the stub `plan/theme-additions/<stamp>.md` (one block per new issue) and the prompt `prompts/place-<stamp>.md` from `prompt-merge.md` in `place` mode | A refresh that adds issues runs a theme placement step before `pairs --new`. `prepare place` writes the stub `plan/theme-additions/<stamp>.md` (one block per new issue) and the prompt `prompts/place-<stamp>.md` from `prompt-merge.md` in `place` mode; the worker puts each new issue into an existing theme or a new named theme and never changes an existing member. In place mode a new issue never joins a theme or part that already holds 24 issues; the worker uses an existing part with room or opens a new part `<theme>/<part>` of that theme (one theme for assignment, section 6.3). `check buckets` checks `plan/buckets.md` together with every `plan/theme-additions/*.md`: every open in-scope issue in exactly one theme, the dependency grammar, no cycle. On a refresh, `ends_3` needs that refresh's additions file to pass. `prepare merge --rebuild` is refused during a refresh, so theme-owner proposals the owner has seen are kept; a new theme gets its proposed owner from `assign` like any other, and re-theming the whole set needs a new run. |
| `prepare qa --target plan\|handoffs\|refresh\|links` | 4, 9, R | plan and handoff hashes, `qa-checks/<target>.txt`, earlier rounds | `qa/<target>-r<n>.md` stub holding the hashes under review, `prompts/qa-<target>-r<n>.md`, `qa/counts.tsv` | a round is refused while an open blocking id has been reviewed 3 times (section 9.3) (exit 5, `E-ITER-REVIEW-CAP`), with the open blocking findings listed (section 9.5); `qa/counts.tsv` keeps one row per finding id with its review count, across generations; no ruling lifts the cap, and an id's count restarts only as section 9.3 says |
| `check cards` | 2, R | card files, `cards/closed.tsv`, manifest, `known.tsv`, config | violation lines `file key: message` | the nine checks of `check-cards.sh` (dD 4) on the extended fields; `<KEY>-<number>` form (run B needed `normalize-cards.sh` for bare keys, PR 4 row 3); `area` and `needs` from the config; a title holding an area's `title_words` with a different card `area` (dE 3.3, #926); a `gate`-kind question with a recommended answer (PB 51); a question marked `answered` without a link to a comment on that issue; exit 1 |
| `check buckets` | 3 | `plan/buckets.md`, every `plan/theme-additions/*.md`, cards, `parents.tsv` | violation lines | the seven checks of `check-buckets.sh` (dD 4); every dependency line parses as an edge record of section 5.6 and carries evidence; no cycle among `hard` edges; prerequisites outside the set listed apart (M9); exit 1 `E-ITER-CYCLE` on a cycle; a theme with more issues than the slice size (24, `data/thresholds.json`) fails with `E-ITER-THEME-TOO-LARGE`, and the merge worker splits it into named parts `<theme>/<part>`, each recording its parent theme; in place mode the place worker opens a new part instead and moves no existing member (section 3.3) |
| `pairs [--new]` | 4, R | cards, `inputs/`, `plan/buckets.md`, `keys.tsv` | `plan/pairs.tsv`, `plan/links/slices.tsv`, report stubs `plan/links/links-<nn>.md` (ISSUE and PAIR blocks), prompts | a pair is a candidate when any one signal holds: a card declares it, one issue references the other, the two share at least `overlap_title_words` (3, `data/thresholds.json`) meaningful title words, they name the same file path, or they name the same identifier; slices of whole themes of at most 24 issues; `--new` builds blocks only for new issues (`prepare-xlink-new.sh`); refuses a started report; with no candidate pair it writes `no-pairs` and no slice; `ends_4` then requires no report and no review |
| `check links` | 4 | link reports, `keys.tsv`, cards | violation lines | the `check-xlink.sh` checks (dD 4: link types `needs`, `blocks`, `merge-scope`, `settle-together`, `conflicts`, `duplicate`, `related`, `none`; adjustments only `none`, `confirmed:`, `add-dependency <A> needs <B> hard\|partial:`, `add-overlap <A> <B> merge-scope\|link-only:`, `same-owner <A> <B>:`; keys known) plus the authority check: no adjustment or decision decides a gate (M7); exit 1 |
| `apply links [--dry-run]` | 4 | checked link reports, cards' `open-questions` | `plan/link-dependencies.tsv`, `plan/overlaps.tsv`, `plan/same-owner.tsv`, `plan/questions.tsv`, `plan/connected.tsv`; nothing on GitHub. The dependency graph every later verb uses is computed in code as the union of the merge worker's Dependencies section, `plan/link-dependencies.tsv`, live blocked-by links and `dependency` rulings, so no file is appended to by a second writer (run B's `deps-sync.sh` appended after the Notes heading, dB 1e) | idempotent; `ends_4` reruns it with `--dry-run` and requires zero changed files (`check-workmap.py` check 12, dD 4) |
| `select` | 5 | cards, `cards/closed.tsv`, `plan/*`, `carryover.tsv`, `ongoing.tsv`, `board.tsv`, `live/plan-facts.tsv`, rulings, config and `facts.json` (live access) | `plan/selection.tsv`: key, in or out, reason, detail, fit, size, priority, theme, title | section 5.4 rules; in plus out equals every open in-scope issue; no closed issue in; a second closure pass changes nothing; exit 1 |
| `assign` | 6 | `plan/selection.tsv`, cards, config, live access facts, `ongoing.tsv`, `plan/same-owner.tsv`, rulings | `plan/assignment.tsv`, `plan/themes.tsv` | section 6; exit 1 `E-ITER-NO-OWNER` when a selected story has no candidate (inputs changed after `select`) |
| `build map` | 7 | selection, assignment, themes, dependencies, overlaps, questions, connected, gates, rulings, `issues.tsv` (assignee sets), config (`people`, `writes`), `facts.json` (wave 0 permissions), `apply-journal.tsv` when it exists (the links this run wrote) | `plan/map.json` (the one data source of every later file, with every write intent of section 6.9), `PLAN.md`, `plan/lanes.tsv`, `overview/<person id>.md` | lanes by topological order of each owner's selected stories (section 5.5); exit 1 `E-ITER-CYCLE`, or when a lane runs a prerequisite after its dependent (`work-map.sh` 106 to 110, dB 1g) |
| `check map` | 7 | `plan/map.json`, `PLAN.md`, overviews, plan files, live reads | numbered PASS or FAIL lines | the producer self-check of section 7.6; exit 1 |
| `build handoffs [--accept-overwrite <file>] [--prune]` | 8 | `plan/map.json`, rulings, the published copy of the handoff folder on the `pr_role` branch (read only) through `lib/gh.py`, with the commit read recorded, the claim route table at `~/.claude/skills/sc-issue-protocol/refs/chains.md`, else `.claude/skills/sc-issue-protocol/refs/chains.md` (IC R5; P step 12b: "never written from memory") | `handoff/` (README, epics, features, stories, `restricted-writes.md`), draft `messages/draft/<person id>.md` | the generator self-check of `epic-files4.py` (dB 1g): a carried-over story needs a status note, a story with no code change needs a route, a story with an open pull request needs a Scope line. It stops with exit 1 `E-ITER-ROUTE-MISSING` listing the keys and never writes that text itself; the session records `route`, `scope` or `note` rulings and reruns; before it replaces anything it runs the fence check of sections 10.4 and 10.4a (exit 4 `E-ITER-HAND-EDIT`, exit 3 `E-ITER-HAND-EDIT-UNVERIFIED`) |
| `check handoffs` | 8 | `handoff/`, `plan/map.json`, rulings, `data/witnesses/` | PASS or FAIL lines | section 7.7; then the same assertions on every kept negative witness, and a witness that passes is exit 1 (a checker that passes a known bad tree is broken; P section 9) |
| `ruling add --kind K --key KEY [--value V] --reason R --source S [--by ID]`, `ruling list` | any | `rulings.tsv`, config, live facts for validation | one appended row: id, time, kind, key, before, value, reason, source, by, supersedes; `before` is the value the ruling replaces, read from the plan when it is recorded, empty when there is none | the kind table of section 7.9; exit 2 on a bad kind or a missing reason or source; exit 4 when an approver-only kind lacks the approver's quoted words |
| `live` | 10, 11 | every selected key, every key listed in the brief and every open issue whose snapshot assignee set holds a `left` login: state, assignees, board value, milestone, `updatedAt`, naming and closing pull requests, open blockers; issues opened since the snapshot; `carryover` and `ongoing` again | `live` writes two outputs: the full read `live/<stamp>.tsv` and `.md`, which is never a wave input, and the plan projection `live/plan-facts.tsv`: one row per key it reads holding only its state, assignee set, board value, milestone, open blockers, and naming and closing pull requests, with no `updatedAt` and no stamp. `live` rewrites `live/plan-facts.tsv` only when its content changes. Inside `live`, `carryover` and `ongoing` write their columns into `live/plan-facts.tsv` (adding `carry`, `picked-up` and the evidence key, no stamps) and never rewrite the wave 1 files | exit 0 when nothing changes the plan; exit 1 with the drift listed (a listed issue closed, newly picked up, a new open blocker, a new issue), and the session resumes at the first stale wave, because `live/plan-facts.tsv` is an input of wave 5 (P rule 13); inside `apply --approved`, an approved issue that closed is a `skipped-closed` row instead and does not send the run back (section 9.2 G11). Wave 5's input hash covers `live/plan-facts.tsv`, never the full read. A live read that leaves the projection unchanged marks no wave stale and opens no review round |
| `plan-writes` | 10 | `plan/map.json`, assignment, rulings, `live/plan-facts.tsv`, config `writes`, `facts.json`, `issues.tsv` | `apply-plan.tsv`: one row per write intent of `plan/map.json` (section 6.9) with action id, kind, canonical issue, issue node id, the value observed now (`observed`; for assignees the observed set) and the desired value; only the kinds `writes` switches on | `plan-writes` rewrites `apply-plan.tsv` whenever one of its inputs changes (`map.json`, rulings, `live/plan-facts.tsv`, `writes`) until `apply-journal.tsv` holds an action of this generation; after that it refuses (exit 4). The rewrite changes the plan hash, so the owner sees the new rows |
| `brief` | 10 | map, selection, assignment, themes, rulings, newest `live/`, QA reports, `apply-plan.tsv` | `approval-brief.md` | exit 4 `E-ITER-REVIEW-STALE` unless wave 9 ended or the capped acceptance of section 9.5a applies; at the cap, `E-ITER-REVIEW-CAP` while a Missing or Safety finding is open (section 9.5a); `E-ITER-LIVE-STALE` (exit 4) unless the newest live read is newer than the last build, or its plan projection equals the one the build used; otherwise exit 5 (the approval wait) |
| `ruling approve --message M --at T --by ID` | 10 | `approval-brief.md`, current plan hash, `state.json` | one approval row in `approvals.tsv`: time, approver id, the message verbatim, plan hash, kinds approved, `no-publish`, accepted finding ids; outside the plan hash (section 9.6) | exit 4: `--by` is not the approver (`E-ITER-NOT-APPROVER`); no valid approval line, an unknown kind or an `accept-findings` the rule of section 9.5a forbids (`E-ITER-APPROVAL-REFUSED`); the plan code is not the current one (`E-ITER-APPROVAL-STALE`); wave 9 has not ended and no capped acceptance applies (`E-ITER-REVIEW-STALE`); exit 5 (`E-ITER-REVIEW-CAP`) while a Missing or Safety finding is open (section 9.5a) |
| `apply [--approved ID]` | 11 | `apply-plan.tsv`, `plan/map.json`, assignment, rulings, the approval row in `approvals.tsv`, live board and issues | `apply-dry.md` (dry run), `apply-journal.tsv`, `apply-log.md` (append-only; header with UTC time, approval id and the approver's line), `restricted-writes.md`; it reads `apply-plan.tsv` and never rewrites it | section 7.8; exit 0, 1, 4 or 5 (exit 5 is `E-ITER-REVIEW-CAP` while a Missing or Safety finding is open, section 9.5a) |
| `publish-prep` | 12 | `handoff/`, `record.md`, apply results | `publish/<handoff folder>/` (the reviewed tree), `publish-brief.md`, final `messages/<person id>.md` | refuses (exit 4) when the tree's hash differs from the hash the last review round recorded (PASS or `capped-accepted`) and the approval recorded; `E-ITER-REVIEW-CAP` (exit 5) while a Missing or Safety finding is open (section 9.5a); `publish-prep` re-verifies every fence hash against the approved tree before it writes `publish/`; otherwise exit 5 (who publishes) |
| `status [--final]` | `--status`, `--resume`, 13 | `state.json`, every `ends_<wave>()`, live board values of approved keys, restricted rows, the handoff folder on the `read_role` branch | `status/<stamp>.md` from `status.md`; with `--final` the record's first line flips to `Status: complete` only when every wave ended, and `result.md` is written and printed | prints `NEXT wave=<n> reason=unfinished\|stale:<input>` for `--resume`; read-only on GitHub; exit 0 |
| `prs` | R | every pull request key a card names | `prs.tsv`: key, state, merged time, base branch; card keys whose text disagrees, for the re-check worker | P section 6 step 5 (a pull request described as open had merged ten hours earlier, into a branch that was not the default, P row 16); exit 0 or 3 |
| `worker --stub <file> --id <worker id>`, `worker --take-over` | any wave that starts workers; `--take-over` at a resume | `workers.tsv`, `run.lock`, the stubs and their checkers | `workers.tsv`: the stub, the worker id and the session id; with `--take-over`, each started stub that has not passed its checker marked abandoned, copied to `backup/` and stubbed again, and `run.lock` moved to the new session | the session runs `--stub` before it starts a worker; `--take-over` runs only from `--resume <run-id> --take-over` (section 7.2) |
| `quiet <file>` | any wave that starts workers | the file's modification time, `data/thresholds.json` | nothing | exit 0 once the file has not changed for `quiet_seconds` (90), 1 while it is still changing; reports `deadline` when the file has not changed for `worker_deadline_minutes` (20) since the worker started (section 7.10) |

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; rows edited per Changes #11, #20, #31, #34, #36, #44, #54, #55, #57, #58, #61, #62, #63, #64, #66, #68, #72, #73, #77, #78 and consistency rules 1, 3 and 4 --> <!-- Source: Variant 2 (sonnet:analyzer), Sections 4, 6, 7, 9 and 13 - merged per Change #9, Change #12, Change #14, Change #21, Change #24 and Change #41 --> <!-- Source: Variant 3 (haiku:backend), Sections 4, 5 and 7 - merged per Change #10, Change #18, Change #26 and Change #56 -->

### 7.6 `check map`

The producer self-check: run B's 20 checks of `check-workmap.py` (dD 4) without their team literals, plus the defect classes of PR 7.1 that no script covered. Each reviewer finding that a script could have found becomes a new numbered check before the next build (PB 55, 59 to 69; M14).

| ID | Check | From |
|---|---|---|
| MAP-1 | Selected keys equal map stories equal assignment rows. | `check-workmap.py` 1 |
| MAP-2 | Every story is open now and in no other iteration; issues opened since the pull and not planned are listed. | `check-workmap.py` 2 |
| MAP-3 | `PLAN.md` sections 1 and 5 equal `map.json` (story id, link, start line, lane, gate). | `check-workmap.py` 3 |
| MAP-4 | Every in-set prerequisite is in the same lane before its dependent (`conditional` and `completion` skipped). | `check-workmap.py` 4 |
| MAP-5 | "Start now" only for the first of a lane with no open prerequisite; `after-state` rows say 'after ...' and name their resolver. | `check-workmap.py` 5 |
| MAP-6 | No text makes anyone but the story owner the actor of a verb. | `check-workmap.py` 6; M13 |
| MAP-7 | After an owner change since the last build, the old owner's name appears in the moved story only on a "between people" line (PB 53). | M13 (no run B script) |
| MAP-8 | Every key a links report names survives in its story (a normaliser lost 28 references, PR 7.1 rank 4). | `check-workmap.py` 7 |
| MAP-9 | Every gate is shown; no gate sits outside the plan. | `check-workmap.py` 8; M7 |
| MAP-10 | No recommendation contradicts its gate or start line. | `check-workmap.py` 17; M7 |
| MAP-11 | Owner statements ("same owner", "different owners", "<name>'s") are true. | `check-workmap.py` 15 |
| MAP-12 | every story's planned owner is in its observed assignee set or has a planned `assignee-add` in `plan/map.json`; every other assignee who is a configured person has a planned `reassign` removal or an `assignee-keep` ruling; every assignee outside the config is named in the story's planned start checks (section 6.9) | `check-workmap.py` 11 |
| MAP-13 | No leaving person owns a story; every owner has `write` access to the story's repository (stricter of config and live) and holds its `needs`. | `check-workmap.py` 10; M4 |
| MAP-14 | Area stories belong to the area owner unless a ruling says otherwise. | `check-workmap.py` 16, 19, 20 |
| MAP-15 | `apply links` changes nothing on a second run. | `check-workmap.py` 12 |
| MAP-16 | Overview counts equal recomputed counts. | `check-workmap.py` 14 |
| MAP-17 | No note is cut off; every story has repository, number and link. | `check-workmap.py` 18 |
| MAP-18 | No em or en dash in owner-facing files. | `check-workmap.py` 9; M25 |
| MAP-19 | No bare issue or pull request number in owner-facing text (H R52). | M25 |
| MAP-20 | Every time is in `time_zone` and labelled. | M25 |
| MAP-21 | No time figure as a reason (P row 23). | P rule 12 (no run B script) |
| MAP-22 | No branch name in a story outside its generated Branches line. | M30 |
| MAP-23 | every `rulings.tsv` row has a kind from the closed list, a reason, a source and a `by` that is a person id or `session`; an approver-only kind quotes the approver's words | V2 line 269 (P16) |
| MAP-24 | no lane holds stories of two owners | INV-032 |

Run B's check 13 (the `ITERATION-4.html` page script, dD 4) has no row: this skill builds no HTML page.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; check ids per Change #33; MAP-12 per Change #60 (INV-027); MAP-24 per Change #73 (INV-032) --> <!-- Source: Variant 2 (sonnet:analyzer), Sections 2, 6, 8.2 and 9 - merged per Change #7 (MAP-19), Change #11 (MAP-13), Change #33 (MAP-23) and Change #36 (MAP-3) --> <!-- Source: Variant 3 (haiku:backend), Section 5 - merged per Change #18 (MAP-4, MAP-5) -->

### 7.7 `check handoffs`

The nine assertions of `check-handoff-regressions.py` (dD 4 a to i) and the checks of `check-epic-files.sh` (dD 4), made general:

| ID | Check | From |
|---|---|---|
| HND-1 | A hard prerequisite is in the story's launch checks. | `check-handoff-regressions.py` a |
| HND-2 | A partial one is only on its "Partial-scope prerequisites" line. | `check-handoff-regressions.py` b |
| HND-3 | The lane predecessor is in the launch checks unless partial. | `check-handoff-regressions.py` c |
| HND-4 | The phrases "For a simple bug there is no plan" and "if `next-steps.md` differs, follow `next-steps.md`" are absent. | `check-handoff-regressions.py` d, e |
| HND-5 | "brainstorm and design remain mandatory" and "The planning step" are present (M17). | `check-handoff-regressions.py` f |
| HND-6 | Every epic file holds the blocker preflight before any worktree, the `dependencies/blocked_by` query and "an unreadable blocker query stays pending". | `check-handoff-regressions.py` i |
| HND-7 | Story records equal story files equal map stories. | `check-handoff-regressions.py` g; `check-epic-files.sh` 1 |
| HND-8 | One epic file per person with stories (not a fixed count: run B's checker expected exactly 3, dB 3c). | `check-handoff-regressions.py` i; `check-epic-files.sh` 1 |
| HND-9 | Every relative link resolves. | `check-handoff-regressions.py` h |
| HND-10 | Decided answers equal their rulings word for word. | `check-epic-files.sh` 4 |
| HND-11 | Every `gh` command in the text names `--repo`. | M1 |
| HND-12 | Message links resolve. | M27 |
| HND-13 | Every kept negative witness in `data/witnesses/` fails these checks. | M16 |
| HND-14 | each story's Branches line equals the role resolved for its repository in `facts.json`; no branch name appears that is not a resolved value | V2 line 279 (H6) |
| HND-15 | `README.md` states the run id, the read point and 'start only when the files are on the read point' | V2 line 285 (H12) |

HND checks pass on an empty selection with no tree (section 5.4). `data/witnesses/` keeps three small trees, one per Iteration 4 defect that Codex and Augment found (PR 11 rows "Gate and start-check logic wrong" and "Route precedence"), each of which must fail.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; check ids per Change #33 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 9 H6 and H12 - merged per Change #33 (HND-14, HND-15) -->

### 7.8 `apply`, row by row

`apply-plan.tsv` has one row per write, of six kinds: `board-add`, `iteration`, `assignee-add`, `assignee-remove`, `blocked-by` (a `hard` dependency between two approved stories; never `partial`, `conditional` or `completion`, never to an issue outside the plan) and `blocked-by-remove` (only a link this run wrote, its action id in this run's `apply-journal.tsv`). Each row names its requirement (Project write, or write or triage on the repository) and is `restricted` when the live permissions of the writer account lack it. Without `--approved` it is a dry run: it reads every current value and writes `would` lines only. With `--approved <id>` it refuses (exit 4) unless that approval exists and its plan hash equals the current one, runs `live` first and skips and lists any issue that closed; any other projection change stops `apply` before its first write (section 9.2 G11); then for each row, in the journal `apply-journal.tsv`: every row has an action id made from the generation, the canonical issue, the operation and the desired value. Before each network call `apply` appends an `intent` row; after it, the observed result. Statuses are closed: `intent`, `verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed`. `apply` reads the current value first: the desired value is `already-correct` and nothing is written; the value observed at plan time (the `observed` column of `apply-plan.tsv`) is written over and read back; any third value is `drift`, is never overwritten and is listed for the person. A call that times out is never repeated blindly: `apply` reads the value again and decides by the same three cases. On resume, every action whose last journal row is `intent` is settled the same way. Independent actions continue after a failure; nothing is reversed automatically. Assignees are a set everywhere. The journal records the observed set. `assignee-add` is `verified` when the login is in the set afterwards, whatever else is there; `assignee-remove` is `verified` when the login is absent afterwards. For assignees, `drift` is only a planned login removed by someone else or a planned removal re-added by someone else; any other change to the set is not drift. An assignee counts only when the login is in the response and in the read-back (`apply-iter4.sh` line 60, dB 2b). A mismatch is a failure in the exit code; `apply-approved.sh` and `apply-iter4.sh` logged mismatches and still exited 0 (dB 2c). After the rows, per iteration, the count of approved keys whose board value is the target iteration must equal the approved count minus the `skipped-closed` rows minus the `restricted` iteration rows, each subtraction listed by key in `apply-log.md`; any other difference is exit 1 with `E-ITER-WRITE-FAILED` (M32). A second run writes nothing and reads back the same (dD 6, "Repeat-safety"). It never writes Priority, a milestone, a label, a comment, a body or a state. The skill writes only links it can later remove: every `blocked-by` row's action id is in the journal. When a refresh or a `move` ruling takes a story out of the plan, `build map` lists every blocked-by link this run wrote with that story as the blocker and plans its removal (section 6.9), and `plan-writes` proposes it as a `blocked-by-remove` row, approved and read back like any other row. A link this run did not write is listed, never removed.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; six write kinds per Change #30; write access per Change #11; count per Change #67 (INV-015); set semantics per Change #71 (INV-024); link removal per Change #74 (INV-033) --> <!-- Source: Variant 3 (haiku:backend), Section 10 - merged per Change #29 -->

### 7.9 Rulings

Rulings live in `lib/rulings.py`; they replace the 16 hand-written override files (PR 5.2). The session records each one; "approver" means the row must carry the approver's quoted words as its source and the approver's id as `by`.

| Kind | Recorded with | Effect | Replaces |
|---|---|---|---|
| `include`, `exclude` | approver; `exclude` also `session` with a script line as the reason | select rules 2 and 3 | `in-set-additions.tsv`, `excluded.tsv` |
| `move` | approver, with `--to-iteration` (a board title read live) or `--to-person` | out `moved`; `apply` sets that issue's Iteration to the named board value; `build handoffs` writes an addendum (section 10.5) | one-off apply scripts, `addendum-files.py` (M11) |
| `person` | approver, or session citing a review finding id | assign rule 1; refused when the person is not a candidate (section 6.1) | `person-overrides.tsv` |
| `theme-owner` | approver | assign rule 6 | `theme-owner.tsv` |
| `umbrella-real-work` | approver, or session citing a finding | select rule 8 does not fire | `umbrella-exempt.tsv` |
| `dependency` | session citing a card, a link report or a finding | adds or removes one edge | `dependency-overrides.tsv` |
| `gate` | approver, or session citing the issue's own text | sets the gate kind and text | `gates.tsv` |
| `route`, `scope`, `note`, `start`, `goal` | session (`goal` is keyed by epic and shown in the approval brief) | text the generator cannot know; `build handoffs` stops when an epic has no goal, as it stops on a missing route | `route-overrides-4.tsv`, `scope-4.tsv`, `progress-notes.tsv`, `start-waits.tsv`, `epics.tsv` goals |
| `answer` | approver, or the issue owner's words quoted from the issue | a decided answer, word for word in the story | hand edits of decided answers (dG 6.2, `ccc5fffd7`) |
| `card` | session citing a review finding, or the approver at the review-cap wait (section 9.5) | one card field, old and new value, applied as an overlay whenever a verb reads the cards; no verb edits a card file | `card-set.sh`, `cards/corrections.md` |
| `branch-role` | approver | resolves one role of one repository for this run | none (the wave 0 wait) |
| `assignee-keep` | approver | drops one proposed `assignee-remove` row (issue and login) before approval | none (section 6.7) |
| `config-change` | session, citing the config diff | records one amended config key | none |
| approval (`ruling approve`) | the approver's typed line (section 9.6) | wave 10; written to `approvals.tsv`, never to `rulings.tsv` | the chat-only approvals of both runs (dD 5) |

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; `config-change` per Change #64 (INV-006); `card` overlay per Change #72 (INV-031) --> <!-- Source: Variant 3 (haiku:backend), Section 6; Variant 2 (sonnet:analyzer), Section 9 - merged per Change #31 -->

### 7.10 Workers

The session starts workers with the Task tool only (section 1.1): `rf-analyst` for cards, the merge, the link slices and the re-check (four prompt templates), and `rf-qa` for the link synthesis review and the plan, handoff and refresh reviews (one prompt template with a check list per target). No Agent call overrides the model. All independent workers of a wave start in one message. A worker's file is accepted when its checker passes and the file has been quiet for 90 seconds, never on its return message (P section 9). `iterplan quiet <file>` compares the file's modification time with now: it exits 0 once the file has not changed for `quiet_seconds` (90, `data/thresholds.json`), 1 while it is still changing, and reports `deadline`. The session runs it in a background until-loop where the installed skill may use background Bash (the session's Bash tool blocks a foreground `sleep`), else at its next turn; whether `allowed-tools: Bash` allows the background option for an installed skill is UNVERIFIED. No Monitor tool and no message tool are used, and no timed nudge is sent. A worker never changes the Status line; the checker verb flips it (section 8.1). A worker that returns with unfilled markers or a failing checker is replaced once on the same stub, which resumes from the markers still unfilled (P section 9, failure handling); a second failure records the blocker and stops the wave with `E-ITER-WORKER-STALLED`. No timed nudge ladder is kept: both ladders (P section 9 and SA lines 160 to 161) were built on a Monitor loop and message nudges, and this skill's tool list holds neither (contradiction 3). Each worker also has a deadline: `iterplan quiet <file>` reports `deadline` when the file has not changed for `worker_deadline_minutes` (20, `data/thresholds.json`) since the worker started, and the session then replaces the worker once on the same stub, as for a failing checker; a second deadline or failure stops the wave with `E-ITER-WORKER-STALLED`. If the installed skill cannot use background Bash under its `allowed-tools` (UNVERIFIED), the session runs `quiet` at its next turn instead of being woken, the quiet rule reads 'the checker passes and the worker has returned', and a worker that never returns is caught only when the session next runs `quiet`.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; deadline per Change #76 (INV-036); `iterplan quiet` per Change #82 (A-005) --> <!-- Source: Variant 2 (sonnet:analyzer), Section 8.1 - merged per Change #35 -->

## 8. Templates

### 8.1 Markers and template classes

Run A and B syntax (dC 1): `@@NAME@@` is filled by a script before a worker starts; `{{RF_PLACEHOLDER:name}}` is filled by a worker or the session with Edit; `{{NAME}}` is filled by the handoff generator. A template never holds its own marker outside a field (P row 4). Templates live in three folders, by who fills them. `templates/` holds class A, files a worker or the session fills in place: `record.md`, `card-file.md`, `buckets.md`, `theme-additions.md`, `links-report.md`, `qa-report.md`, `recheck-log.md`. `templates/prompts/` holds class P, worker prompts a script fills before a worker starts: `prompt-card.md`, `prompt-merge.md`, `prompt-links.md`, `prompt-qa.md`, `prompt-recheck.md`, and the check lists `qa-checks/*.txt`. `templates/build/` holds class B, files one verb builds whole in one pass: `epic.md`, `feature.md`, `story.md`, `readme.md`, `overview.md`, `message.md`, `restricted-writes.md`, `plan-record.md`, `approval-brief.md`, `publish-brief.md`, `status.md`, `drift.md`, `result.md`. A template uses only the marker of its class: `{{RF_PLACEHOLDER:name}}` and `<!-- fill -->` in class A, `@@NAME@@` in class P, `{{NAME}}` in class B. Only class A starts with `Status: incomplete`, is copied as a stub and filled in place; the flip to `Status: complete` is made by the checker verb with `--complete <file>`, only when its checker exits 0 and `iterplan quiet <file>` exits 0 (section 7.10), never by the worker. Class P and class B carry no Status line. The skill's protocol test applies the shape of the coordinator's `check_templates_stub_first` (`tests/skills/test_coordinator_protocol.py` lines 183 to 204: first line `Status: incomplete`, at least three `## ` headers each followed two lines later by `<!-- fill -->`, a last-line comment naming `Status: complete`, no dash, no absolute path) to this skill's `templates/*.md` only, and its own checks to the two sub-folders (class P: no `@@` left after filling; class B: no Status line, no unfilled `{{NAME}}`). Whether `card-file.md` and `links-report.md` fit the three-header rule is UNVERIFIED; if not, this skill's test keeps the first-line, last-line, dash and path rules for them and says why. Only `readme.md` and `record.md` carry a build time; every other generated file carries the run id only, so a one-rule rebuild no longer touches every file (63 and 169 changed files for one and three rule edits, PR 11 row "Churn").

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 8.1 T1 to T4 - merged per Change #35 -->

### 8.2 Inventory

| Template | Class | Written to | Wave | Output | Filled by | Checker |
|---|---|---|---|---|---|---|
| `record.md` | A | `record.md` | 0 to 13 | `record.md`: run facts (config hash, writer account, the models of the session and of every worker and reviewer it started (Q11), target and ending iteration), one line per wave and verb, rulings rendered, approvals word for word, apply results, failures with the rule each produced (P rule 11), open items (P section 10, "put every open question in a file") | driver lines; the session adds failure rows | `status --final` (`ends_13`): every wave has its line, every failure row names its rule, the first line flips last |
| `card-file.md` | A | `cards/batch-<nn>.md` | 2, R | `cards/batch-<nn>.md`, one block per issue: machine data (`@@`), 21 judgment fields (section 5.2) | `prepare`, then a worker | `check cards` |
| `prompt-card.md` | P | `prompts/card-<nn>.md` | 2 | `prompts/card-<nn>.md`: role and boundary, read first, what you cover, steps, output, rules, heartbeat, return (the run B skeleton, dC 2); "fill the first card before reading further"; the vocabulary, capability tags and areas pasted from their one source | `prepare` | `prepare` refuses a prompt with an `@@` left |
| `buckets.md` | A | `plan/buckets.md` | 3 | `plan/buckets.md`: themes with ranked rows, then a Dependencies section in the grammar of `refs/dependencies.md` | `prepare merge`, then the merge worker | `check buckets` |
| `prompt-merge.md` | P | `prompts/merge.md`, `prompts/place-<stamp>.md` | 3, R | `prompts/merge.md` by `prepare merge` and `prompts/place-<stamp>.md` by `prepare place` (adds "a theme is a category of work, not a repository", dC 1); two modes, `merge` (wave 3) and `place` (wave R), chosen by `@@MODE@@` | `prepare merge`, `prepare place` | no `@@` left |
| `theme-additions.md` | A | `plan/theme-additions/<stamp>.md` | R | `plan/theme-additions/<stamp>.md`, one block per new issue: key, theme or part (existing or new, with its name), reason | `prepare place`, then the place worker | `check buckets` |
| `links-report.md` | A | `plan/links/links-<nn>.md` | 4, R | `plan/links/links-<nn>.md`: one ISSUE block per issue, one PAIR block per candidate pair, the exact Formats block of run B's `XLINK-PROMPT-TEMPLATE` (dC 1) | `pairs`, then a worker | `check links` |
| `prompt-links.md` | P | `prompts/links-<nn>.md` | 4, R | `prompts/links-<nn>.md`, with the "why this check exists" paragraph (dC 1) and the authority rule (M7) | `pairs` | no `@@` left |
| `qa-report.md` | A | `qa/<target>-r<n>.md` | 4, 9, R | `qa/<target>-r<n>.md`: verdict PASS or FAIL only, the hashes under review, what was checked, one row per check, findings graded blocking (decision, missing, safety) or minor, follow-up candidates; every blocking finding carries its id and its grade, Decision, Missing or Safety | `prepare qa`, then a reviewer | `ends_4`, `ends_9` and the wave R end check: a valid verdict, every check row filled, the recorded hashes equal the current ones, every blocking finding cites evidence, a zero-finding report says what it checked |
| `prompt-qa.md` and `qa-checks/links.txt`, `plan.txt`, `handoffs.txt`, `refresh.txt` | P | `prompts/qa-<target>-r<n>.md` | 4, 9, R | `prompts/qa-<target>-r<n>.md` with "You did not produce the work you review" and "recompute it yourself" (dC 3); every check line has an id `Q-<target>-<n>`; `qa-checks/plan.txt` holds the check line "For a sample of cards whose questions carry a recommended answer, read the issue's comments live and confirm the question was not already answered there; record the keys sampled." | `prepare qa` | no `@@` left; the protocol test refuses a check line that holds a key, a count or a name, because run B's four run-specific retests could not be reused (dC 3) |
| `prompt-recheck.md` | P | `prompts/recheck-<stamp>.md` | R | `prompts/recheck-<stamp>.md` (P section 6 step 4) | `pull --refresh` | no `@@` left |
| `recheck-log.md` | A | `cards/recheck-<stamp>.md` | R | `cards/recheck-<stamp>.md`: one block per changed field with key, field, old value, new value, evidence and time in `time_zone` | `pull --refresh`, then the re-check worker | `check cards`: every changed card has a block and every block's new value is valid |
| `drift.md` | B | `drift/<stamp>.md` | R | `drift/<stamp>.md`: closed, opened, edited since, changed Priority or Complexity, changed board value or milestone, changed default branch (P section 6 step 1) | `pull --refresh` | rows recount from the two snapshots |
| `overview.md` | B | `overview/<person id>.md` | 7 | `overview/<person id>.md`: table Epic, Feature (category), Story, Issue, What, Size, Starts (H R64), counts by size and lanes that start now | `build map` | MAP-16 |
| `plan-record.md` | B | `PLAN.md` | 7 | `PLAN.md` in the run folder, the plan and decisions record, 12 sections: 1 the plan in one table (story, owner, lane, start line, gate); 2 set in this iteration (order, owner, what is needed first, why in); 3 questions answered inside the work with their recommended answers; 4 assignment and the rule of each story; 5 dependencies and lanes; 6 themes and proposed theme owners; 7 duplicates and overlaps; 8 left out, by reason, with counts; 9 carried over from the ending iteration; 10 Priority changes shown, not written; 11 every ruling and gate; 12 not verified, changes since the snapshot, branch roles with source, what happens after approval | `build map` | MAP-3 and MAP-16 |
| `epic.md` | B | `handoff/epics/<epic id>-<person id>.md` | 8 | `handoff/epics/<epic id>-<person id>.md`: kickoff prompt, what the owner approves by starting it, goal, how the lead runs it (blocker preflight before any worktree), lanes, between people, stories in order with links | `build handoffs` | `check handoffs` |
| `feature.md` | B | `handoff/features/<epic id>.md`, `handoff/features/<epic id>-<feature id>.md` | 8 | `handoff/features/<epic id>.md` (index) and `<epic id>-<feature id>.md`, with run B's sentence that a feature index never overrides its story files (dC 5.2) | `build handoffs` | `check handoffs` (links resolve) |
| `story.md` | B | `handoff/stories/<KEY>-<number>.md` | 8 | `handoff/stories/<KEY>-<number>.md`, one naming rule for every repository (run B used `<number>.md` for one repository and `<repo>-<number>.md` for the rest, dC 5.1). Sections: this story (repository, a Branches line with role, resolved name and its source, epic and feature, size, lane, start when); start checks (launch checks, "Partial-scope prerequisites", the blocker query, a 'Finish after' line for each `completion` edge); gate, which overrides anything below; decided for this work; take into account; between people; scope; expected route (it says 'the claim produces the estimate' and gives no number); your steps; when you finish or stop (the three-line result contract, dC 2); the tail after `BUILT-END` | `build handoffs` | `check handoffs` |
| `readme.md` | B | `handoff/README.md` | 8 | `handoff/README.md`: how each owner starts, from the `read_role` branch after publication; owner table; what is in the folder; not automatic yet | `build handoffs` | `check handoffs` |
| `message.md` | B | `messages/draft/<person id>.md` (wave 8), `messages/<person id>.md` (wave 12) | 8, 12 | `messages/<person id>.md`, ready to paste (dC 7 pattern): opening with the iteration and its board dates, your part (goal, stories, lanes that start now), how to start (the README link on the `read_role` branch), what needs you along the way (gates that name you, between-people pairs, restricted writes you must make), links; every answer the person needs is in the message itself, never only in a linked file | `build handoffs` (draft), `publish-prep` (final, with apply results) | `check handoffs` (links, no bare number, time zone); `publish-prep` (its restricted rows equal `restricted-writes.md`); each 'what needs you' item carries its answer lines inline (HND-12) |
| `restricted-writes.md` | B | `handoff/restricted-writes.md`, `restricted-writes.md` | 8, 11 | `handoff/restricted-writes.md` (the planned restricted rows from `plan/map.json`, by `build handoffs`) and the run folder's `restricted-writes.md` (the final rows, by `apply`): why these remain; one row per write: the issue as `<repository> #<number> (<one-line title>)` with its link, the write kind, the capability it needs (Project write, or write or triage on the repository), the refusal observed (the live permission read or the API answer), the proposed person (the story's owner when their live access covers it, otherwise every person whose live access covers it) and the current read-back; no token and no bypass command; scope "board and assignment updates only" (run B `BOARD-ACTIONS-TEMPLATE-4`, dC 1) | two verbs, two different files | `apply`: rows equal the restricted apply rows |
| `approval-brief.md` | B | `approval-brief.md` | 10 | `approval-brief.md`: first line the plan code, the session's model and the reviewer's model; the target iteration's title with its resolved option id on the first lines; what yes does ('Project write not verified' first when the Project write check is `unknown`; every write by kind and repository, restricted rows, removals, blocked-by links); per-person tables; theme owners as proposed; settled without asking (every session ruling); decisions that need the owner, each with what it is, why, the recommendation and one line per answer (P step 12; H R15); left out by reason with counts; known defects (review mediums); a minimum shortfall, if any; review rounds and verdict; it ends with the exact approval line to type, built by `brief`. The shape is run B's `546-approval-brief.md` (PR 5.3; PR 9 M24: "what yes does, decisions with Yes and No lines, settled without asking, defects in the plan"; dC 8 item 7) | `brief` | `brief` recomputes every number from the plan files and refuses a decision without answer lines or a bare issue number |
| `publish-brief.md` | B | `publish-brief.md` | 12 | `publish-brief.md`: the handoff folder, the target branch role and resolved name, the exact `/sc:pr-submit --monitor 3` line (H R58), "merge only after the monitor reports every review comment handled" (PR 11 row "Process escape"), the read point, the repositories whose story text the folder carries, and one line per answer to "who publishes" | `publish-prep` | `publish-prep`: the tree hash equals the approved hash |
| `status.md` | B | `status/<stamp>.md` | `--status`, 13 | `status/<stamp>.md`: read time; per story state, pull request and ongoing work; board values against the approved list; restricted rows done or not; handoff present on the `read_role` branch or not; a "waiting on a person" table (item, what it is, what is needed, from whom, last word; the run B `waiting-on-ryan-20261203.md` shape, dC 7); a 'Checked at' line copied from the receipt of the live read this call made, never typed; the read time of each fact; the generation | `status` | `status`: rows equal approved stories; a new file per call, named by its read time (contradiction 11); the 'Checked at' line equals the receipt's read time |
| `result.md` | B | `result.md`, printed | 13, any stop | the printed result block (section 12.4) | `status --final`, or the session at a stop | `tests/skills/test_iteration_plan_return_contract.py` |
| `team.example.json` | config example | `templates/team.example.json` (shipped with the skill) | 0 | the example config, placeholders only (`<org>`, `<login>`, `<repo>`); `lib/config.py` refuses any value that still holds a placeholder (`E-ITER-CONFIG-INVALID`), so the shipped file is refused as shipped (section 4.5) | the person | `test_config.py` |

Four templates serve paths the wave table of section 3.1 does not show in its Template column: `drift.md`, `recheck-log.md` and `theme-additions.md` belong to wave R, and `status.md` to `--status`.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; rows edited per Changes #33, #34, #57, #62 and #78 --> <!-- Source: Variant 2 (sonnet:analyzer), Sections 1, 5, 8.2, 9, 10.3 and 13 - merged per Change #15, #21, #22, #35, #36, #39, #40, #41 and #45 --> <!-- Source: Variant 3 (haiku:backend), Sections 5, 8 and 10 - merged per Change #18, #37, #38 and #39 -->

### 8.3 What is repeated in every story file

What is repeated and what is not (M33). Run B pasted the 14-step workflow into every epic and again into every story, 1.67 MB for 129 stories (dC 8 item 15). A story file here holds only what differs per story: its facts, start checks, gate, decided answers, scope and route, and its steps for its own case (new work, continuing a pull request, no-code route), generated per case. The general claim, plan, implement, pull request and closeout steps live once in the claim skill's own `next-steps.md`, which the Expected route binds (route rows read from `chains.md`), and once in the epic file for the lead. The rule that every instruction an agent needs is in its own story file (P step 12a lesson) still holds: the case steps are in the story, including the continue-on-a-pull-request path that run A's third review found missing (P step 12a review record).

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 -->

### 8.4 Data file schemas

Every TSV of the run has a header row and a schema in `data/tsv-schemas.json` (column names, types, closed values). `lib/tables.py` reads and writes every TSV only through that schema and refuses a row with a wrong column count or an unknown closed value; `check map` and `check handoffs` therefore never parse a TSV by position.

<!-- Source: Variant 2 (sonnet:analyzer), Section 8.4 - merged per Change #32 -->

### 8.5 Owner-facing style

This answers M25. Every owner-facing template is rendered through `lib/render.py`: an issue or a pull request is never a bare number (H R52), every time is in `time_zone` with its label (H R2), the per-person tables use epic, feature (category) and story (H R64), and every question says what, why, the recommendation and one line per answer (H R15). MAP-18 to MAP-20 of `check map` and `check handoffs` enforce it.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; check ids per Change #33; pull request wording per consistency rule 20 (Change #7) -->

## 9. Gates

### 9.1 Kinds of gate

Three kinds of gate, and who may pass each, are fixed: a **script gate** passes only on the verb's exit 0 (the session never edits a generated file to make a checker pass; it fixes the worker file or records a ruling and rebuilds); a **review gate** passes only on a verdict written by a fresh `rf-qa` that did not produce the work (P rule 6; P section 3); a **person gate** passes only on the approver's own words, or on the named person's answer at a wait. A worker's "done", an idle notice or another agent's message passes nothing (P section 9).

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 -->

### 9.2 Gate table

| # | Gate | Wave | Passes when | Who may pass it | On failure |
|---|---|---|---|---|---|
| G1 | Config, access and branch roles | 0 | `intake` exit 0 | script; an unresolved branch role only by a `branch-role` ruling from the approver | stop with the code; exit 5 is the branch-role wait |
| G2 | Cards | 2, R | `check cards` exit 0 and the file quiet for 90 seconds | script | the worker fixes, or is replaced once on the same stub (section 7.10) |
| G3 | Themes and dependencies | 3 | `check buckets` exit 0 | script | the merge worker fixes |
| G4 | Links and repeat safety | 4 | `check links` exit 0 and `apply links --dry-run` changes no file | script | the link worker fixes |
| G5 | Link synthesis review | 4 | an `rf-qa` PASS on `qa-checks/links.txt` whose recorded hashes equal the current plan files | a fresh reviewer | rulings and a rebuild; at the cap, the review-cap wait of section 9.5. Run B's synthesis reviewer found 8 blocking contradictions after 24 link reports (PR 4 row 4b) |
| G6 | Selection accounting | 5 | `select` exit 0 | script | fix the input that broke the count |
| G7 | Owner per story | 6 | `assign` exit 0 | script | `E-ITER-NO-OWNER`: resume at wave 5 |
| G8 | Producer self-check | 7 | every check MAP-1 to MAP-24 passes, before any review starts | script ("a reviewer should find nothing a script can find", `check-workmap.py` header, dD 4) | fix at the source; a person change triggers MAP-6 and MAP-7 (PB 53) |
| G9 | Handoff regression | 8 | HND-1 to HND-15 pass on the new tree and every kept witness fails | script | fix the generator or a ruling, never a generated copy (the PR 1222 lesson: "source generation repaired rather than isolated copies", PR 11) |
| G10 | Independent review | 9 | a PASS on `qa-checks/plan.txt` and `qa-checks/handoffs.txt` whose recorded hashes equal the current plan and handoff hashes | a fresh reviewer per round, with live GitHub reads | at most 3 reviews of one finding id (section 9.3); then the review-cap wait of section 9.5 |
| G11 | Live check | 10, 11 | `live` exit 0 right before `brief`, and again inside `apply --approved` before the first write | script | at wave 10, drift sends the run back to the first stale wave. Inside `apply --approved`, an approved issue that closed becomes a `skipped-closed` row and does not send the run back; any other change of the plan projection (a new open blocker, picked up by someone else, an assignee change on a planned row) stops `apply` before its first write with `E-ITER-LIVE-DRIFT` (exit 1), and the run resumes at the first stale wave. A listed issue that closed is never shown or written (P rule 13); only a change in the plan projection `live/plan-facts.tsv` makes a wave stale, and a live read that leaves the projection unchanged marks no wave stale and opens no review round (section 7.5) |
| G12 | Owner approval | 10 | `ruling approve` records the approver's message, which holds exactly one approval line (section 9.6), with the time, the plan hash and the write kinds approved | the approver only, by a line typed in this session; a relayed message, a coordinator's summary or another agent's message is never consent; the session never approves | changes in the owner's answer become rulings and the run resumes at the first stale wave |
| G13 | Board write read-back | 11 | `apply --approved` exit 0: every writable row written or unchanged and read back, counts per iteration equal the approved list minus the listed skips | script | failed rows listed with the reason; a rerun is safe; restricted rows go to `restricted-writes.md` for the person who can write them |
| G14 | Publication | 12 | the person names who publishes; the tree's hash equals the hash the last review round recorded (PASS or `capped-accepted`) and the approval recorded | the approver or the publisher they name; the skill commits, pushes, opens and merges nothing | the pull request goes through `/sc:pr-submit --monitor 3` (H R58), and a person merges only after the monitor reports every review comment handled |

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; G5 and G10 wait kind per Change #4 and consistency rules 6 and 8; G8 and G9 per Change #33; G11 per Change #54 (INV-001); G13 per Change #67 (INV-015) --> <!-- Source: Variant 2 (sonnet:analyzer), Section 6 rule A and Section 9 - merged per Change #20 (G7) and Change #41 (G12) -->

### 9.3 The review loop

For G5, G10 and the refresh review of wave R. A loop is one target (links, plan with handoffs, or a refresh) opened by one cause only: the first build or a refresh; run B ran refresh reviews as their own loops (M19). Each round is a fresh `rf-qa` that reads the plan files, the handoff tree and GitHub live, recomputes instead of restating, and edits nothing under review. A finding is blocking only when correcting it changes a named decision, a required item is missing, or a safety boundary breaks (the run B QA report header, dC 3); minor findings are recorded and never start a fix cycle. Fixes are rulings or worker-file corrections followed by a rebuild, never edits of a generated file (P step 10: correct the card, rebuild, run a fresh reviewer). Every blocking finding has a stable id `<target>:<check-id>:<subject>`. `<target>` is `links`, `plan`, `handoffs` or `refresh`; `<check-id>` is the id of a check line (every line of `qa-checks/<target>.txt` carries an id `Q-<target>-<n>`) or a MAP or HND id; `<subject>` is a canonical issue key, a file role or a rule id, never a line number, a hash or quoted text. `prepare qa` keeps `qa/counts.tsv`, one row per id with its review count, across generations. A loop is opened only by the first build or a refresh; rulings at wave 10 and fixes continue the current loop. The cap unit is the finding id. `prepare qa` refuses a round (exit 5, `E-ITER-REVIEW-CAP`) while any open blocking id has been reviewed 3 times; there is no per-target or per-loop round count. An id's count restarts at 0 only when its subject inputs (the subject's card, rulings, plan projection row or file) change through a refresh or through an approver ruling recorded at the cap wait (answer (b) of section 9.5); session fixes and other rulings keep the count.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; finding ids and counts per Change #57 (INV-004, INV-016) --> <!-- Source: Variant 2 (sonnet:analyzer) and Variant 3 (haiku:backend), Section 9 - merged per Change #42 -->

### 9.4 No change after a PASS is exempt

A PASS names the hashes it reviewed. Any later change to the plan or the handoff tree, however small, makes the PASS stale (`ends_9`), so `brief` and `ruling approve` refuse until a new round passes or section 9.5a applies. Run B fixed minors after a PASS and checked them only with `check-workmap.py`, "not independently reviewed" (dD 8, 28 Nov, 1 Dec and 2 Dec); this design does not allow that (M19: "which changes are exempt from a review (none by default)").

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 -->

### 9.5 At the cap

When an open blocking id has been reviewed 3 times, `prepare qa` refuses the next round (exit 5, `E-ITER-REVIEW-CAP`; section 9.3). There is no fourth review of an id whose subject inputs did not change, by ruling or otherwise (`HOW-WE-WORK.md` line 60: stop after 2 fix cycles and decide with the open blocking findings). The review gate is not passed and is never recorded as PASS. The open blocking findings head the approval brief, each with its id (section 9.3), and the session ends its message with a `DECISION NEEDED:` line whose answers are: (a) approve with `accept-findings <id>[,<id>]`, allowed only under the rule of section 9.5a; or (b) change an input by an approver ruling, a card fix with an approver ruling, or `--refresh`, and rebuild; only the ids whose subject inputs changed restart. At a wave 4 or wave R cap the answers are (a) continue: the open Decision ids go forward and must be named by `accept-findings` at wave 10, and an open Missing or Safety id makes `brief` refuse (section 9.5a); or (b) change an input and rebuild. No one else can lift the cap (P rule 6).

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 --> <!-- Source: Variant 2 (sonnet:analyzer) and Variant 3 (haiku:backend), Section 9 - merged per Change #42 -->

### 9.5a Accepting open findings at the cap

At the cap, if every open blocking finding is graded Decision, `brief` runs with those findings at its head, and `ruling approve` accepts a line only when its `accept-findings` names every open blocking id. `ends_9` then records `capped-accepted`, never PASS, and the accepted ids are listed in `approvals.tsv`, in `PLAN.md` section 12 and in the result block's `escalations`. A finding graded Missing or Safety can never be accepted: while one is open, `brief`, `ruling approve`, `apply` and `publish-prep` refuse with `E-ITER-REVIEW-CAP` (exit 5), and the cap wait offers only answer (b) of section 9.5, a changed input and a rebuild. An approval line whose `accept-findings` names a non-Decision id or omits an open id is `E-ITER-APPROVAL-REFUSED` (exit 4); any of these verbs run while a Missing or Safety id is open is `E-ITER-REVIEW-CAP` (exit 5).

<!-- Source: Base (original, modified) - invariant probe INV-009 per Change #58 -->

### 9.6 Approval is bound to what was reviewed

The **plan hash** is SHA-256 over the sorted (path, bytes) pairs of exactly these inputs: `config.lock.json`, `rulings.tsv`, `keys.tsv`, every file under `cards/` and `plan/`, `apply-plan.tsv`, and the fenced bodies (the text between `BUILT-START` and `BUILT-END`) of every file under `handoff/`. The **plan code** is its first 12 hex characters. Build verbs are deterministic, so a rebuild from unchanged inputs keeps the hash. `ruling approve` writes the approval to `approvals.tsv` (time, approver id, the message verbatim, plan hash, kinds approved, `no-publish`, accepted finding ids), which is outside the hash. Any `ruling add` after approval changes `rulings.tsv` and so the hash, and `apply --approved` and `publish-prep` then refuse with `E-ITER-APPROVAL-STALE`. The approval line is `approved ap-<run id>-plan-<plan code>`, where the plan code is the first 12 hex characters of the plan hash, optionally followed, each after one space, by `without <kind>[,<kind>]` (write kinds of section 7.8 not to write in this run), `no-publish`, and `accept-findings <id>[,<id>]` (section 9.5). A bare 'yes', a bare 'approved' or a paraphrase is refused with `E-ITER-APPROVAL-REFUSED`, and the session prints the exact line to type. The form follows IronClaude's `cli/issue_pipeline/approval_line.py`, which a skill cannot import (package code is not installed with a skill), so `lib/rulings.py` holds its own grammar; it is not that file's regex and compares 12 of the 64 hex characters (INV-019, LOW). `apply --approved` and `publish-prep` refuse when the current hash differs (`E-ITER-APPROVAL-STALE`), so a change after the owner's yes always returns to the owner. Run B's 2 Dec board write was "Not reviewed independently" and its 7 Dec authority was a paraphrase (dD 5; PR 13 item 12); both are refused here.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; plan hash per Change #55 (INV-002) --> <!-- Source: Variant 2 (sonnet:analyzer), Section 9 G5 - merged per Change #41 -->

### 9.7 What the gates do not cover

Cards are worker judgments, so a wrong judgment that is consistent passes every script, and only the live reads of a review or the approver catch it (P section 8). The approval gate cannot prove who typed the approval line: a script cannot tell whether the approver or the session typed the words; the mitigations are the exact line, the plan code, `--by` checked against the config, and the brief telling the approver to type the line themselves. No gate watches running story agents (M23, section 11).

<!-- Source: Variant 2 (sonnet:analyzer), Section 9 - merged per Change #43 -->


## 10. Outputs

Outputs land in four places: the run folder (private, written by the driver and the workers), the Project board and the issues (written by `apply` only after approval), the handoff repository (written by a person's pull request, never by the skill), and the people themselves (messages a person pastes). Nothing else is written anywhere.

<!-- Source: Base (original) -->

### 10.1 The run folder

The run folder is `<run_root>/<slug(iteration title)>-<yyyymmdd-hhmm>/`, its name made by `slug()` (section 7.4). It sits outside every checkout because raw snapshots hold the bodies of every configured repository, whose readers differ (in run B the light person could not read one of the repositories, PR 6.3), because it is large (run B kept 975 snapshot files, sources list section 2), and because an installed skill runs in other projects (PR 12 item 7). Nothing in it is deleted by the skill. The table below is the single list of run-folder files; each file keeps exactly one writer verb.

| Path | Holds | Writer |
|---|---|---|
| `state.json`, `run.lock`, `config.lock.json`, `facts.json` | wave status and hashes, the lock, the frozen config, every fact read at wave 0 with its source | `intake`, `lib/state.py` |
| `receipts/` | one receipt per verb call | each verb its own file |
| `workers.tsv` | the stub, the worker id and the session id of every worker the session started, and the stubs a take-over marked abandoned (section 7.2) | `worker` |
| `record.md`, `result.md` | the run record (replaces `PROCESS.md`); the final result file | the driver, plus the session's failure rows |
| `PLAN.md` | the plan and decisions record, 12 sections (section 8.2) | `build map` |
| `snapshot/<stamp>/`, `snapshot/current`, `keys.tsv`, `issues.tsv`, `board.tsv`, `fields.tsv`, `parents.tsv`, `blocked-by.tsv`, `known.tsv`, `prs.tsv` | the snapshots, the one-line pointer to the current complete snapshot (section 7.5, `pull`), and the tables built from them; every TSV has a header row (run B's had none, dC 6) | `pull`, `prs` |
| `carryover.tsv`, `ongoing.tsv`, `live/<stamp>.tsv` and `.md`, `live/plan-facts.tsv` | state of work; the full live read, never a wave input, and its plan projection (section 7.5, `live`) | `carryover`, `ongoing`, `live` |
| `inputs/`, `manifest.tsv`, `batches/`, `cards/` (batch files, re-check files, `closed.tsv`), `prompts/`, `heartbeats/` | worker inputs, the cards, the keys of issues closed since their card was made, the filled prompts | `prepare`, `prepare merge`, `prepare place`, `pairs`, `prepare qa`, `pull --refresh` (`cards/closed.tsv`, the new-issue batch stubs `cards/batch-<nn>.md` with new numbers, `cards/recheck-<stamp>.md`, `prompts/recheck-<stamp>.md`), workers |
| `plan/` | `buckets.md`, `theme-additions/<stamp>.md`, `links/`, `pairs.tsv`, `link-dependencies.tsv`, `overlaps.tsv`, `same-owner.tsv`, `questions.tsv`, `connected.tsv`, `selection.tsv`, `assignment.tsv`, `themes.tsv`, `map.json`, `lanes.tsv` | one verb per file (section 7.5) |
| `rulings.tsv` | every ruling, append-only | `ruling add` |
| `approvals.tsv` | every approval line, append-only, outside the plan hash | `ruling approve` |
| `overview/<person id>.md`, `approval-brief.md` | what the owner reads before approving | `build map`, `brief` |
| `handoff/`, `messages/draft/<person id>.md` | the generated tree and the draft messages | `build handoffs` |
| `qa/` (with `qa/counts.tsv`) | every review report, kept after a later PASS; the review count of every finding id across generations (section 9.3) | `prepare qa`, reviewers |
| `apply-plan.tsv` | what yes writes: one row per write, written before the brief (section 7.5, `plan-writes`) | `plan-writes` |
| `apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md` | the dry run, the journal of intents and observed results (section 7.8), the append-only write and read-back log, the writes left for someone else | `apply` |
| `publish/`, `publish-brief.md`, `messages/<person id>.md` | what a person publishes and pastes | `publish-prep` |
| `backup/before-<verb>-<n>/` | outputs saved before a `--rebuild` | the rebuilding verb |
| `drift/`, `status/`, `tmp/` | refresh reports, status reports, the run's own temporary files | `pull --refresh`, `status`, any verb |

The plan hash (section 9.6) is SHA-256 over the sorted (path, bytes) pairs of exactly these inputs: `config.lock.json`, `rulings.tsv`, `keys.tsv`, every file under `cards/` and `plan/`, `apply-plan.tsv`, and the fenced bodies (the text between `BUILT-START` and `BUILT-END`) of every file under `handoff/`. `approvals.tsv` is outside it.

<!-- Source: Base (original, modified) - numbered heading per Change #3; rows per Changes #26, #27, #28, #29, #36, #45, #55, #56, #57, #63, #72; live rows per consistency rule 13 (Change #54); run folder name per Change #66; single list per consistency rule 13; plan hash file list per consistency rule 17 (Change #55) -->

### 10.2 Board writes and read-back

Only `apply --approved <id>` writes to GitHub, and only the six write kinds of section 7.8: `board-add` (add the issue to the Project), `iteration` (set its Iteration), `assignee-add` (add the planned assignee), `assignee-remove` (remove one login from one issue by its own approved row, reason `reassign` or `left`, sections 6.7 and 6.9), `blocked-by` (per Q7, a link for a `hard` dependency between two approved stories) and `blocked-by-remove` (only a link this run wrote, its action id in this run's `apply-journal.tsv`). Proof is four files: `apply-dry.md` (the dry run, read before the live run, as run B's final QA did, dD 6), `apply-journal.tsv` (an `intent` row before each call and the observed result after it, section 7.8), `apply-log.md` (one header per run with the UTC time, the approval id and the approver's approval line, one line per write and one per read-back, `READBACK <repository> #<number> OK|MISMATCH|SKIPPED` in run B's format, dD 6) and `restricted-writes.md` (each write the writer account could not make, with the capability, the refusal and the proposed person). The record gets one line with the counts (planned, written, unchanged, restricted, failed). Run B's 7 December apply is the model: 129 planned, 117 read back, 12 restricted and left for one account (dD 6).

<!-- Source: Base (original, modified) - numbered heading per Change #3; six write kinds per Change #30 and consistency rule 14; restricted-writes description per Change #37; journal file per Change #29; approval line per Change #41 --> <!-- Source: Variant 3 (haiku:backend), Section 10 (restricted writes) - merged per Change #37 -->

### 10.3 The published handoff

`publish-prep` puts the reviewed tree into `publish/<handoff folder>/`: `README.md`, `epics/`, `features/`, `stories/` and `restricted-writes.md`: the files story agents and owners read, and nothing else. `map.json`, `PLAN.md` and `record.md` stay in the run folder (run B published `stories.json` and `work-map.json`, two copies of the same facts with no named reader, dC 5.1). A person publishes it with a pull request to the handoff repository's `pr_role` branch through `/sc:pr-submit --monitor 3`, and merges only after the monitor has handled every review comment: pull request 1221 was merged with four review comments open, and Codex and Augment had found three instruction conflicts the run's own reviews missed (PR 11 rows "Process escape" and "Route precedence"). Owners start from the `read_role` branch, which may need a promotion first (M21; H R23; PR 7.3 item 5, "we cannot start if it is not on master"); `iterplan status` reports whether the folder is present there, so no message claims the handoff is readable before it is (run B's links on the release branch still returned 404 on 7 Dec, PR 4 row 13a). Each story's own base branch is its repository's `daily` role, resolved and shown with its source on the story's Branches line; the read point and the base are separate (dG 2.5 items 1 and 2). The publish brief lists every repository whose story text the folder carries, so the person can confirm the handoff repository's readers may see it (UNVERIFIED: no source checked whether every reader of the handoff repository could read each story's repository).

<!-- Source: Base (original, modified) - numbered heading per Change #3; published list replaced per Change #44 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 10.2 - merged per Change #44 -->

### 10.4 How hand edits survive a rebuild

Answers SB open question 9. Run B's generated files said "Do not edit by hand", and people edited them anyway: an epic's decided answers were rewritten, and two stories had decisions appended by their own implementing pull requests (dG 6.2); a rebuild would have lost all three. The design accepts that people edit: the tail after the fence is kept by every rebuild, and an edit inside the fence stops the rebuild until it becomes a ruling or is overwritten on purpose:

1. Every file of the handoff tree is `<!-- BUILT-START -->`, then the line "Generated by `/sc:iteration-plan` run <run id>. Change the text between the BUILT markers only by a ruling and a rebuild; text after BUILT-END is kept by every rebuild, is not reviewed, and never overrides the text above it.", then the built text, then `<!-- BUILT-END sha256:<64 hex> -->` (the hash of the text between the markers), then a tail that starts empty. The story steps tell agents to append decisions only in the tail.
2. A rebuild reads the published copy (section 10.4a), copies its tail forward unchanged and replaces only the fenced text.
3. Before it replaces anything, `build handoffs` recomputes the hash of the published fenced text. A mismatch means someone edited the built part: the verb stops with `E-ITER-HAND-EDIT` (exit 4), prints the difference and names the ruling kind that would hold the edit (`answer`, `route`, `scope`, `note`, `gate` or `goal`). The person either records that ruling and rebuilds, or accepts the loss with `build handoffs --accept-overwrite <file>`, which logs the file and the old hash in `record.md`.
4. A story whose issue left the plan is not deleted silently: its file stays until `build handoffs --prune`, and HND-7 fails until then.

<!-- Source: Base (original, modified) - numbered heading per Change #3, its source citation moved into the first sentence; lead sentence adjusted to the fence per Change #45 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 10.3 - merged per Change #45 (steps 1 to 4 replace the base notes-section steps) -->

### 10.4a Which copy the fence check reads, and what the hash covers

The fence check reads the published copy of each managed file from the handoff repository's `pr_role` branch through `lib/gh.py` (contents API, read only) and records the commit it read in `record.md`. The run folder's `handoff/` is never the comparison source. If the read fails for any file, the check is pending and `build handoffs` stops with `E-ITER-HAND-EDIT-UNVERIFIED` (exit 3); it never passes silently. When the handoff folder does not yet exist on `pr_role` (before the first publication), there is nothing to compare, and `record.md` gets a `first-build` line. The reviewed and approved hash covers the fenced bodies only; the tail after `BUILT-END` is outside it, is published unchanged, and the story template marks it as not reviewed. `publish-prep` re-verifies every fence hash against the approved tree before it writes `publish/`.

<!-- Source: Base (original, modified) - new sub-section 10.4a per Change #61 (invariant probe INV-028 and INV-029) -->

### 10.5 Moves into another iteration

Answers M11. A `move` ruling with `--to-iteration` takes the issue out of this plan (`moved`), adds an `iteration` row with that board value to the apply plan (written and read back after approval like any other row), and makes `build handoffs` write an addendum into that iteration's folder, `<that folder>/addenda/<run id>/` (its own README, one epic file per affected person, the story files), from the same templates. The other iteration's published files are not rebuilt. This is run A's practice (addenda E2B, E4B and E1B by three one-off scripts, PR 4 row 12e and dG 5.2 F) done by the one generator. The addendum's `iteration` row passes the same checks, approval line and apply journal as every other row, and the addendum files are built from the same templates and fenced like the rest of the handoff tree.

<!-- Source: Base (original, modified) - numbered heading per Change #3; addendum sentence appended per Change #46 --> <!-- Source: Variant 3 (haiku:backend), Section 7 `move` - merged per Change #46 -->

### 10.6 Messages

One file per person, built from `message.md`: a draft in `messages/draft/` by `build handoffs`, and the final file in `messages/`, ready to paste and finalized with the apply results, by `publish-prep`. The skill sends nothing; a person pastes them (run A kept them as files, run B delivered them in chat only, PR 9 M27).

<!-- Source: Base (original, modified) - numbered heading per Change #3 -->

### 10.7 Status reports

`--status <run-id>` writes a new `status/<stamp>.md` from live reads every time it is called, named by its read time, with the "waiting on a person" table (section 8.2). Run B's two status files were byte-identical under two dates (PR 13 item 11).

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3 -->

## 11. Coverage of gaps M1 to M34 and the 13 contradictions

Gap numbers and the "design must" of each are PR section 9; contradiction numbers are PR section 13. "Designed in" names the section that does it; "non-goal" gives the reason.

Result: 31 of the 34 gaps are designed in; 3 are deliberate non-goals (M23, M26, M28); all 13 contradictions are settled by a stated choice.

<!-- Source: Base (original, modified) - lead tally inserted per Change #47 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 11 lead - merged per Change #47 -->

### 11.1 The 34 gaps

| # | Gap | Verdict | Where, or why not |
|---|---|---|---|
| M1 | several repositories, one key per issue, `--repo` per call, default branch per repository | designed in | sections 2.2 (canonical identity and display keys), 4.2 (`repositories[]`), 7.4 (`lib/keys.py`, `lib/gh.py`, `lib/branches.py`), 7.5 (`intake` records each default branch as a fact; roles resolve by section 4.6) |
| M2 | people differ by login, access and capability; the writer may be read-only somewhere | designed in | sections 4.2 (people fields, `access`, `writer`), 6.1 (who may take a story), 7.8 (`apply` restricted rows), 10.2 (`restricted-writes.md`) |
| M3 | light-load person | designed in | sections 4.2 (`light_profile`), 6.6 (the light rule: a ceiling, never padded) |
| M4 | a person leaves | designed in | sections 4.2 (`status`), 6.7 (the leaving person), 6.9 (exact removal rows), 7.6 (MAP-13), 7.8 (`assignee-remove` rows) |
| M5 | the decisions step and `questions.tsv` | designed in | sections 3.4 (step dropped), 5.2 (card `open-questions`), 7.5 (`apply links` writes `plan/questions.tsv`), 8.2 (`PLAN.md` section 3) |
| M6 | cross-issue analysis as a wave with checker, apply step and synthesis review | designed in | sections 3.1 (wave 4), 7.5 (`pairs`, `check links`, `apply links`), 9.2 (G4, G5) |
| M7 | owner gates as first-class data; authority check | designed in | sections 5.2 (card `gate`), 7.5 (`check cards` and `check links` authority checks), 7.6 (MAP-9 and MAP-10), 8.2 (the gate section of `story.md`) |
| M8 | selection accounts for every issue with a closed reason | designed in | sections 5.4 (selection rules), 7.5 (`select` checks) |
| M9 | one dependency grammar with every kind | designed in | sections 5.6 (the grammar, `refs/dependencies.md`), 7.5 (`check buckets`) |
| M10 | carry-over from the ending iteration | designed in | sections 5.4 (rule 5), 7.5 (`carryover`; `pull --refresh` never drops a carried-over key; `build handoffs` stops without a status note) |
| M11 | moves between iterations or people | designed in | sections 7.9 (`move` ruling), 10.5 (addendum) |
| M12 | ongoing-work check before approval | designed in | sections 3.1 (waves 1, 10, 11), 5.3, 7.5 (`ongoing`, `live`), 8.2 (Scope line) |
| M13 | lanes from a topological order, build order as code, person-change regression, fix at the source | designed in | sections 5.5 (lanes per owner), 7.2 (`ends_<wave>()`, one writer per file), 7.5 (`build map`), 7.6 (MAP-6 and MAP-7), 9.2 (G8, G9) |
| M14 | producer self-check; each reviewer finding becomes a check | designed in | sections 7.6 (`check map`), 9.2 (G8) |
| M15 | handoff templates for several repositories | designed in | section 8.2 (`epic.md`, `feature.md`, `story.md`, `readme.md`, `restricted-writes.md`) |
| M16 | regression script as a gate, with negative witnesses | designed in | sections 7.7 (`check handoffs`, `data/witnesses/`), 9.2 (G9) |
| M17 | brainstorm and design never skipped | designed in | sections 7.5 (routes read from `chains.md`), 7.7 (`check handoffs` phrase checks), 12.1 (test) |
| M18 | board writes across repositories with a failing read-back | designed in | sections 7.8 (`apply` and its journal), 10.2 |
| M19 | the review cap and which changes are exempt | designed in | sections 9.3 to 9.5a (loops, a cap per finding id, no fourth review of an unchanged finding, a restart only when its subject inputs change, no exempt change) |
| M20 | model pin | designed in, as a record and not a pin; the departure from H R13 needs the person's yes (Q11) | sections 8.2 (`record.md`, first line of `approval-brief.md`), 13 (Q11) |
| M21 | merged is not delivered; the read point is a config value | designed in | sections 4.2 (`handoff.read_role`), 10.3 (`status` reports presence on that branch) |
| M22 | refresh with re-check and pull request reads built in | designed in | sections 3.1 (wave R), 7.5 (`pull --refresh`, `prs`, `prepare place`, `pairs --new`) |
| M23 | supervision of story agents | non-goal | running and supervising story agents belongs to `/sc:coordinator` (section 3.4, dropped steps 13a and 13b); this skill ends at publication and messages, and its `--status` is a read-only snapshot, not a supervisor, so the boundary is stated in one place and a second supervisor is not built. Not addressed here: the 22 hours lost over a weekend (PB 65) and H R40 ("something that makes you and the lead stay on top of things"); the handoff README says who leads, and nothing in this skill watches. |
| M24 | templates for the recurring status and chase documents | designed in | section 8.2 (`approval-brief.md`, `status.md` with the "waiting on a person" table). One-issue findings and cluster pages had no recurring shape (dC 8 item 7) and stay outside the skill |
| M25 | Clay's formatting rules | designed in | sections 7.4 (`lib/render.py`), 7.6 (MAP-18 to MAP-20), 8.5 (owner-facing style) |
| M26 | evidence-based time projections against rule 12 | non-goal | rule 12 governs planning; the per-story estimate belongs to the claim's estimator (section 6.8, Q3) |
| M27 | owner messages as a template | designed in | sections 8.2 (`message.md`), 10.6 |
| M28 | ClickUp | non-goal | no ClickUp writer existed in either run (the Iteration 3 receipt was made by hand, and the one ClickUp script found reads comments and chat only, dG 3); Clay's 28 Nov request is unrecorded and was for one-off tasks (H R35); a second outward system doubles the approval and read-back surface. If the owner asks, it becomes one more `apply` row kind with its own read-back, not a separate wave |
| M29 | hand edits of generated files | designed in | section 10.4 (fence, hash, kept tail, `E-ITER-HAND-EDIT`) |
| M30 | branch roles and one source that agrees with the identity file | designed in | sections 4.1 and 4.6 (identity file first, then the config `branches` map, refused once an identity file exists; the live default branch never resolves a role), 4.7 (reading the identity file), 7.4 (`lib/branches.py`), 13 (Q8) |
| M31 | one design document; contradictions settled | designed in | this specification; the contradiction table of section 11.2 |
| M32 | count check in the apply read-back | designed in | section 7.8 (`apply`: approved count per iteration, minus the listed skips, equals the board count read back). No milestone is written (Q7), so the check applies to the Iteration value |
| M33 | size of the generated files | designed in | section 8.3 ("What is repeated in every story file") |
| M34 | the skill ships with tests; no Iteration-N literal | designed in | sections 4.4 (`check_no_literals`), 12.1 (test list) |

<!-- Source: Base (original, modified) - numbered heading per Change #3; section numbers per consistency rule 1; M5 per Change #36; M19 per Change #42; M20 per Change #40; M23 per Change #47; M26 per Change #22; M29 per Change #45; M30 per consistency rule 19 (Change #14); M32 per Change #67 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 11.1 M23 and M26 - merged per Changes #47 and #22 -->

### 11.2 The 13 contradictions

| # | Contradiction | Settled as | Where |
|---|---|---|---|
| 1 | umbrella: in only if all real sub-issues are in (P 2c) against never selected (SA 3.9.8) | never selected, unless an `umbrella-real-work` ruling; run B enforced SA 3.9.8 twice (PB 37, 85), and P's rule needs a judgment of "real" sub-issues on every run | sections 5.4 (rule 8), 7.9 (rulings) |
| 2 | overlap threshold: three shared title words (P) against two (SA) | three shared title words, one constant `overlap_title_words` in `data/thresholds.json`, as one signal beside declared pairs, explicit references, shared paths and shared identifiers; no source gives the false-positive rate of two (UNVERIFIED which is better), and the person can lower it after a run | section 7.5 (`pairs`) |
| 3 | watchdog ladder: 15 then 10 minutes (P) against 60 seconds, 10, then 5 (SA) | neither timed ladder: a worker's file is judged by its checker and `iterplan quiet` (90 seconds), with one replacement on the same stub and a 20-minute deadline; both ladders assumed a Monitor loop and message nudges that this skill's tools do not hold. Partly settled if background Bash is not available to the installed skill (section 7.10). | section 7.10 (Workers) |
| 4 | large architecture changes: never without Clay's say-so (SA 3.2) against left out and never offered (P rule 14) | P rule 14, which Clay answered on 25 Nov (P section 12, "Answered by the owner"); the owner can still add one by an approver `include` ruling, which the skill never proposes | sections 5.4 (rule 11), 7.9 (rulings) |
| 5 | rule 12 against PB 61's day-weighted load and R39, R42 | rule 12 governs every planning decision; the day-weighted load is not repeated; R39 and R42 belong to the issue 721 estimator, and this skill shows no projection | section 6.8; Q3 |
| 6 | P says no skill reads blocked-by links, then that the claim enforces them | the claim reads them and stops with `E-BLOCKED` for every pipeline value (`src/superclaude/skills/sc-issue-protocol/refs/claim.md` line 46, read in this worktree); the skill reads them in wave 1 as `hard` dependencies and writes them per Q7 | sections 5.6, 7.8; Q7 |
| 7 | rule 15 against owner holds | rule 15 covers open questions; gates cover hold, permission, spend and removal, and a `gate`-kind question is never answered inside the work | sections 5.2, 7.5 (`check cards`, `check links`) |
| 8 | the decisions step: defined in P, skipped in run B | dropped; its useful part, a recommended answer per open question, lives in the card and the link reports | sections 3.4, 5.2 |
| 9 | build order: `apply-xlink.sh` before or after `mapinputs.sh` | no order to remember: every file has one writer verb and the wave order is code with an end check per wave | section 7.2 |
| 10 | P's counts of scripts and templates against its own lists | no count is typed: the protocol test checks the skill's file table against the folder | section 12.1 |
| 11 | two byte-identical status files under two dates | each status report is a new file named by its own read time | sections 8.2, 10.7 |
| 12 | authority "renewed" on 7 Dec with no typed message found | authority is only the approver's typed approval line, kept verbatim with the time, the plan code and the kinds; a paraphrase or a relay is refused | sections 9.2 (G12), 9.6 |
| 13 | published handoffs: epics, features and stories (brief) against epics and stories (P) | features are a published file layer, as in run B | sections 2.1, 8.2 (`feature.md`) |

<!-- Source: Base (original, modified) - numbered heading per Change #3; section numbers per consistency rule 1; row 2 per Change #24; row 3 per Changes #76 and #82; row 5 per Change #22; row 12 per Change #41 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 11.2 C2 and C12 - merged per Changes #24 and #41 -->

## 12. Test plan, error codes, result block, registration checklist

### 12.1 Tests

The skill ships with its own tests (M34), in the style of the coordinator and closeout tests: static checks of the primitive with paired negative tests ("break one thing and the check raises", IC section 3 Model 1 item 9), and unit tests of every verb against a fake `gh` transport, so no test reads or writes GitHub. Every rule of sections 5 to 10 has at least one case that must fail. Fixtures of GitHub responses (organization issue fields, Project v2 GraphQL, sub-issue links, issue dependencies, collaborator permissions) are scrubbed copies of recorded live responses, kept under `tests/skills/iteration_plan/fixtures/recorded/` with a note of when and from which endpoint each was recorded (the `tests/issue_pipeline/fixtures/recorded/` precedent). A hand-written fixture is marked as hand-written and proves logic only. The opt-in live smoke test (`test_live_smoke.py`) checks that the recorded shapes still hold.

| File | What it pins | Paired negative (break one thing, the test must raise) |
|---|---|---|
| `tests/commands/test_iteration_plan_command.py` | frontmatter delimiter; at most 100 lines; section order Triggers, Usage, Outputs, Boundaries, Activation, STOP rules, Related Commands, with STOP rules after Activation; Activation names `Skill sc:iteration-plan-protocol` with both the installed and the project path (IC R5, R7); Boundaries equal Will Do and Will Not Do word for word (IC R22); no `## Unattended mode` heading and no `--unattended` token (IC R17); each usage stop of section 1.1 | change one Boundaries bullet; add an Unattended heading; put STOP rules before Activation |
| `tests/skills/test_iteration_plan_protocol.py` | `SKILL.md` at most 127 lines; its error section names codes only, in at most 7 lines; every code has a row in `refs/errors.md`; `name: sc:iteration-plan-protocol`; `allowed-tools` exactly `Read, Write, Edit, Bash, Task`; the file table in `refs/files.md` equals the folder, both ways (contradiction 10); every wave row has Ref, Commands, Template and Ends when, every named ref and template exists, and every row has an `ends_<wave>()` function; the wave 10 row lists `plan-writes` before `brief`; every ref at most 60 lines (the coordinator's `MAX_BUILT_REF_LINES`, `tests/skills/test_coordinator_protocol.py` line 29, set in this skill's own test with its reason); class A templates in `templates/*.md` pass the stub-first shape and class P and class B pass their own checks (IC R19); every error code in the `SKILL.md` list is in `data/error-codes.json`, in the table of `refs/errors.md`, and in a script or ref, and the reverse (IC R20); no `orca` command anywhere in the folder (an empty allowed table and a deny list, IC R21); `check_no_literals` (section 4.4); no `src/superclaude/` path and no home-directory path (CLAUDE.md rule on installed primitives); no `gh` call outside `lib/gh.py`; one writer verb per run-folder file, and the one-writer table lists every `cards/` file; `DECISION NEEDED:` named only for the four wait kinds of section 1.1, pinned by kind, never by wave number; QA check lists hold no key, count or name; every file under `fixtures/recorded/` has its provenance note | delete a table row; add a ref of 61 lines; quote a marker in a template; add `integration` to a script; add an unlisted code |
| `tests/skills/test_iteration_plan_return_contract.py` | the root key and its exact nine keys; `complete` with a stop code or a non-zero `restricted` fails; fixtures `normal.md`, `partial.md` and `early_stop.md` (the coordinator's `test_coordinator_return_contract.py` pattern) | add a tenth key; `complete` with a stop code |
| `tests/skills/iteration_plan/test_config.py` | closed keys at every level; each invalid shape; a token-shaped value refused without being echoed; two approvers; a leaving person who owns an area; a `writer` that names no person is refused; `templates/team.example.json` refused as shipped, accepted after a fixture substitution; `org/App` and `org/app` are a duplicate | one case per refusal |
| `tests/skills/iteration_plan/test_keys.py` | parse and format; a bare number is refused; a key of one repository never resolves against another (the planning key 20013 defect, PR 11); a node id of another repository is refused; two keys for one issue are refused | let a display key resolve against the wrong repository |
| `tests/skills/iteration_plan/test_gh.py` | every built call names `--repo <owner>/<name>` or a `repos/<owner>/<name>/` path; an owner other than `organization` is refused; the `{owner}/{repo}` form never appears | a `gh` call without `--repo` |
| `tests/skills/iteration_plan/test_state.py` | a changed input marks its wave and every later wave stale; each `ends_<wave>()` with a passing and a failing run folder; the lock; a lock held by another session is kept whatever its age or process; a lock is never removed for age; `state.json` rebuilt from the receipts equals the recorded one; a started file is not overwritten without `--rebuild`; `--rebuild` keeps the old file in `backup/`; a TSV row with a wrong column count is refused; a resume from a second session is refused with `E-ITER-RUN-LOCKED`; `--take-over` marks a started, unaccepted stub abandoned and stubs it again, keeping the old file in `backup/`; an amended `people[].status` marks wave 5 onward stale and keeps waves 0 to 4; an amended `repositories` is refused; titles holding `/`, `..` and a newline give a safe slug; a built path outside `run_root` is refused; a stub unchanged for 20 minutes makes `quiet` report `deadline`; one changed inside that time does not; a file changed 10 seconds ago makes `quiet` exit 1; one unchanged for 91 seconds makes it exit 0 | change one input after its wave ended and leave the later waves marked done; remove a lock because it is old |
| `tests/skills/iteration_plan/test_rulings.py` | append-only; supersede; approver-only kinds refused without a quote; `person` refused for a non-candidate; `before` is filled from the plan; `review-extra` is an unknown kind; a bare yes, a wrong plan code, an unknown kind and a non-approver are each refused; recording an approval and then running `apply --approved` does not raise `E-ITER-APPROVAL-STALE`; a `note` ruling added after the approval does | each refusal |
| `tests/skills/iteration_plan/test_branches.py` | identity file, then config map, then a ruling; never the live default; a map plus an identity file is refused; an unresolved role exits 5; no branch name in the module; a repository with no identity file and no map entry stops at wave 0 even when its default branch is readable; the identity file is read from the default branch with its commit recorded, and the default branch still resolves no role | resolve `daily` from the live default branch |
| `tests/skills/iteration_plan/test_pull_and_refresh.py` | a refresh keeps carried-over and owner-added keys (PB 84); a count mismatch re-pulls once then exits 1; a closed issue's card stays in its batch file and its key is in `cards/closed.tsv`; a failed pull leaves `snapshot/current` unchanged; a refresh with one new issue gives it exactly one theme before any slice is built; `prepare merge --rebuild` during a refresh is refused | a refresh that drops a carried-over key |
| `tests/skills/iteration_plan/test_ongoing_live.py` | picked up by a closing pull request, a naming pull request or a branch name; fixed columns; a listed issue that closed makes `live` exit 1; two live reads that differ only in `updatedAt` leave `state.json` unchanged, and `brief` then exits 5 (the approval wait); a repository renamed after wave 0 stops `live` with `E-ITER-REPO-RENAMED`; `issue-12` does not match `issue-120-x` or `issue-1234`, and matches `login/issue-12-words`; an unreadable issue-fields endpoint stops wave 0 | match issue 12 to the branch `issue-120-x` |
| `tests/skills/iteration_plan/test_checks_cards_buckets_links.py` | each card check, including the #926 title-word case and a gate question with an answer; a dependency cycle; a path through other lines counts; umbrella and self edges exempt (P row 10's eleven false alarms as passing fixtures); each link adjustment form; the authority check; `apply links` changes nothing on a second run; no candidate pair gives `no-pairs` and `ends_4` passes without a review; an edge with no evidence is refused; a `completion` edge does not order a lane; an `answered` question with no comment link is refused; three shared title words alone make a pair; two do not; a theme of 25 issues fails with `E-ITER-THEME-TOO-LARGE`; split into two parts it passes | the fixtures are the negatives |
| `tests/skills/iteration_plan/test_select.py` | each selection rule; in plus out equals all; the fixpoint; a carried-over issue behind an out issue gets an "after" line instead of removal; a closed issue is never in; a story nobody can write is out `no-writer`, also when carried over or owner-added; every issue out gives an empty plan whose run can end `complete` with no published folder | drop one issue from both in and out |
| `tests/skills/iteration_plan/test_assign.py` | each assignment rule; whole themes; write access and capability filters; the light ceiling is not padded; each exclude tag with one story it removes; 10 percent of 8 stories gives a ceiling of 0; a leaving person's assignee is ignored and their stories move by theme bundle; `E-ITER-NO-OWNER` when an input changed after `select`; area rule 3 overriding a GitHub assignee produces a removal row or a start check, never neither; an outsider gets a start check, never a removal row; an unreadable access read with config `write` keeps the person eligible and lists the pair; a live `read` makes them ineligible; a split theme gets one proposed owner | pad the light person up to the ceiling |
| `tests/skills/iteration_plan/test_map.py` | lanes per owner from the topological order; a partial edge; a prerequisite after its dependent is refused (PR 7.1 rank 6); every MAP id with one fixture that fails it, including the person-change regression and "12 days left" as a reason (P row 23); a cross-owner `hard` edge gives a "between people" start check and no shared lane; a lane holding two owners fails MAP-24; an issue with no Priority sorts after Low and is flagged `unset` | the fixtures are the negatives |
| `tests/skills/iteration_plan/test_handoffs.py` | the generator stops on a missing route, scope, note or goal; an edit inside the fence stops the rebuild with `E-ITER-HAND-EDIT`; text after the fence is kept; `--accept-overwrite` logs the old hash; `--prune` removes a story that left the plan; a rebuild with unchanged inputs changes no byte; a fake transport whose published file has an edited fenced body stops the rebuild with `E-ITER-HAND-EDIT`; a failed read stops with `E-ITER-HAND-EDIT-UNVERIFIED`; a changed tail changes neither the plan hash nor the review state; no build time outside `README.md` and `record.md`; `check handoffs` passes a good tree and fails each of the three kept witnesses; every HND id with one fixture that fails it; every story route keeps "brainstorm and design remain mandatory" (M17) | edit the fenced text of a published fixture; a regenerated tree that keeps one old instruction set |
| `tests/skills/iteration_plan/test_apply.py` | a dry run writes nothing; refused without an approval and with a stale hash; a closed issue is skipped and listed; an assignee counts only when the login is in the response; a read-back mismatch exits 1 (the `apply-approved.sh` defect, dB 2c); restricted rows; the per-iteration count; a second run writes nothing; no Priority, milestone, label or comment call exists; no removal without its own row; a `left` login on an issue outside the plan gets its own row; an `assignee-keep` ruling drops one row; intent is written before the call; a timeout followed by a read of the desired value is `verified` with no second write; a third value is `drift` and is not overwritten; a journal cut after each call resumes safely (V3 line 290); a timeout after a successful add; an assignee removal keeps other assignees; `apply --approved` leaves `apply-plan.tsv` byte-identical; one closed-since-approval issue and one restricted row pass the count; one unexplained missing value fails it; an add into a set that also holds an outsider is `verified`; a removal that finds the login already gone is `already-correct`; a story moved out after its link was written gets a `blocked-by-remove` row; a link the run did not write gets none; a `no` result makes every `board-add` and `iteration` row restricted; `unknown` heads the brief's write list | a fake `gh` that returns a wrong read-back (the three silent-exit scripts of PR 9 M18) |
| `tests/skills/iteration_plan/test_render_status.py` | no bare issue number; the time-zone label; two status calls write two files | a bare issue number in a message fixture |
| `tests/skills/iteration_plan/test_replay_fixture.py` | a small run shaped like Iteration 4, run offline through waves 0 to 9 with stored worker outputs: 3 repositories (one the writer cannot write to), 4 people (one `light`, one `leaving`), about 30 issues including an umbrella, a large change, a picked-up story, a carry-over, an issue closed since the snapshot, a gate and a partial prerequisite; it asserts every reason and rule, every MAP and HND check passing, and byte-equal rebuilds | this is the end-to-end witness that the design is checkable (V2 line 411) |
| `tests/skills/iteration_plan/test_shared_code_import.py` | `scripts/iterplan.py` run with the exact `uv run --no-project python "<skill base>/scripts/iterplan.py"` form from another working directory finds `scripts/lib/` | move `lib/` and the test must raise (V2 line 412) |
| `tests/skills/iteration_plan/test_review_cap.py` | finding ids, review counts across rebuilds and refreshes, the acceptance rule at the cap; a fourth review of one open id is refused; `ends_9` is never PASS at the cap; a refresh that leaves a finding's subject unchanged keeps its count at 3 and `prepare qa` exits 5; a refresh that changes the subject's card restarts that id; a `goal` ruling at wave 10 opens no new loop; an open Safety finding refuses `brief` and the approval line; an accepted Decision finding lets `brief` run with the finding at its head and `ends_9` record `capped-accepted` | a refresh that leaves a finding's subject unchanged and resets its count |
| `tests/skills/iteration_plan/test_live_smoke.py` | an opt-in live smoke test, skipped unless the person names an authorized test config; no test contacts a real team by default (V3 line 280) | runs only when opted in |

Repository tests this change touches: `tests/skills/test_worker_contract.py` (the never-as-worker list), `tests/core/test_how_we_work_routing_table.py` and `tests/recommend/test_routing_refresh.py` (the routing row), and `tests/commands/test_frontmatter_delimiters.py` (runs over every command). Whether `tests/skills/test_turn_end_marker.py` needs an entry for a new person-facing command is UNVERIFIED.

<!-- Source: Base (original, modified) - numbered heading per Change #3; fixture provenance appended per Change #81 (shared assumption A-004); Paired negative column and four rows per Change #48; row edits per Changes #4, #6, #9, #10, #11, #12, #13, #14, #15, #18, #20, #21, #23, #24, #25, #26, #27, #28, #29, #31, #32, #33, #35, #41, #42, #45, #49, #50, #52, #54, #55, #56, #57, #58, #59, #60, #61, #62, #63, #64, #65, #66, #67, #68, #69, #70, #71, #72, #73, #74, #75, #76, #77, #78, #79, #80, #81, #82 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 12.1 - merged per Change #48 (Paired negative column, replay and import rows) --> <!-- Source: Variant 3 (haiku:backend), Section 12 - merged per Change #48 (opt-in live smoke test, journal interruption cases) -->

### 12.2 Defect class to check to test

From PR 7.1's eight ranks, so no recurring defect class is left without a failing fixture.

| Rank | Class | Check | Test fixture |
|---|---|---|---|
| 1 | live-state drift | `live` (G11), `ongoing`, MAP-2 | an issue closed since the snapshot; a pull request merged into a branch that is not the read point; a claimed issue |
| 2 | owner or person inconsistency | MAP-6, MAP-7, MAP-11, MAP-13, MAP-14 | a story moved to another owner with the old name left in its text; a title-word area mismatch (#926) |
| 3 | producer broke a planning rule | MAP-9, MAP-10, MAP-21, MAP-23 | "12 days left" as a reason; "waits on the owner"; a selected umbrella; a selected large change |
| 4 | text fixed at the wrong source, or a normaliser lost data | MAP-8, MAP-15, HND-10 | a normaliser that drops a reference; a route that omits a recorded `route` ruling |
| 5 | gate or safety bypass | the authority checks of `check cards` and `check links`, MAP-9, MAP-10 | a `hold` gate answered in the work |
| 6 | lane or start-condition error | MAP-4, MAP-5 | a prerequisite placed after its dependent; "start now" on a story with an open prerequisite |
| 7 | required item missing | HND-1, HND-6, HND-7 | a story file without start checks |
| 8 | count or derived file out of date | MAP-16, `ends_<wave>()` hashes | an overview count off by one; an input changed after a build |

<!-- Source: Variant 2 (sonnet:analyzer), Section 12.2 - merged per Change #48 (checks renamed to MAP and HND ids, fixtures adapted to this design) -->

### 12.3 Error codes

Every code is named in `SKILL.md`, and its row is in `refs/errors.md` and in `data/error-codes.json`, in both directions (IC R20). "Wait" means the session ends its message with one `DECISION NEEDED:` line and prints no block until the run ends.

| Code | Wave | When | Effect | Exit |
|---|---|---|---|---|
| (usage) | before 0 | a flag outside section 1.1, `--refresh` or `--status` without a run id, `--resume` with `--config`, `--take-over` or `--amend-config` without `--resume` | the command prints usage; no write, no block | |
| `E-ITER-NOT-A-PERSON-SESSION` | before 0 | started as a worker | stop; no block (section 1.1) | |
| `E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID` | 0 | no config file; a static validation failure | stop | 2 |
| `E-ITER-GH-AUTH` | 0 | `gh auth status` fails, before any other call | stop | 4 |
| `E-ITER-WRITER` | 0 | the `gh` account is not the configured `writer` | stop | 4 |
| `E-ITER-REPO-REFUSED` | 0 | a repository owner other than `organization`, or a discovered fork parent | stop | 4 |
| `E-ITER-REPO-UNREADABLE` | 0 | a configured repository cannot be read | stop | 3 |
| `E-ITER-REPO-RENAMED` | 0, 10, 11 | a configured repository's live full name or node id differs from the config or the run | stop; both names shown | 4 |
| `E-ITER-PROJECT-FIELD` | 0 | the Project or its iteration field is not found | stop | 2 |
| `E-ITER-NO-ITERATION` | 0 | the named or next iteration is not on the board | stop | 2 |
| `E-ITER-ROLE-UNRESOLVED` | 0 | a needed branch role has no identity file entry, no config `branches` entry and no ruling; the live default branch never resolves it (section 4.6) | wait (the branch-role wait, G1) | 5 |
| `E-ITER-RUN-NOT-FOUND` | before 0 | `--resume` or `--status` names no run folder | stop | 2 |
| `E-ITER-RUN-LOCKED` | any | another holder has the run lock; a resume from another session without `--take-over` | stop | 4 |
| `E-ITER-GH-READ` | any | a GitHub read failed after three tries | stop; nothing was written | 3 |
| `E-ITER-SNAPSHOT-COUNT` | 1, R | counts still differ after one re-pull | stop | 1 |
| `E-ITER-OVERWRITE-REFUSED` | 2 to 4, R | a verb would overwrite a started worker file without `--rebuild` | refuse | 4 |
| `E-ITER-WORKER-STALLED` | 2 to 4, 9, R | a replacement worker also failed, or passed its deadline, on the same stub | stop the wave; blocker recorded | |
| `E-ITER-RULING-INVALID` | any | `ruling add` refused: unknown kind, no reason or source, bad key, or an approver-only kind without quoted words | refuse; nothing written | 2 (4 for the missing quote) |
| `E-ITER-CYCLE` | 3, 7 | a cycle among `hard` edges, or a lane that runs a prerequisite after its dependent | not a stop: a `dependency` ruling with evidence, then rebuild | 1 |
| `E-ITER-THEME-TOO-LARGE` | 3, R | a theme holds more issues than one slice | not a stop: the merge worker splits it (wave 3); in place mode the place worker opens a new part instead (section 3.3) | 1 |
| `E-ITER-NO-OWNER` | 6 | a selected story has no candidate because an input changed after `select` | not a stop: resume at wave 5 | 1 |
| `E-ITER-ROUTE-MISSING` | 8 | the generator needs a route, scope, note or goal it cannot know | not a stop: rulings, then rebuild | 1 |
| `E-ITER-HAND-EDIT` | 8 | the published fenced text does not match its hash | stop; show the difference and the ruling kind | 4 |
| `E-ITER-HAND-EDIT-UNVERIFIED` | 8 | the published copy could not be read | stop | 3 |
| `E-ITER-LIVE-DRIFT` | 10, 11 | `live` finds a change that affects the plan; inside `apply --approved`, a change of the plan projection other than an approved issue that closed | at wave 10, not a stop: resume at the first stale wave. Inside `apply --approved`, an approved issue that closed becomes a `skipped-closed` row and does not raise this code; any other change (a new open blocker, picked up by someone else, an assignee change on a planned row) stops `apply` before its first write, and the run resumes at the first stale wave | 1 |
| `E-ITER-LIVE-STALE` | 10 | `brief` without a live read newer than the last build and without an equal plan projection | refuse; run `live` | 4 |
| `E-ITER-REVIEW-CAP` | 4, 9, R; 10 to 12 (section 9.5a) | an open blocking finding id of any review target has been reviewed 3 times | wait (the review-cap wait, section 9.5) | 5 |
| `E-ITER-REVIEW-STALE` | 10 | `brief` or `ruling approve` without an ended wave 9 for the current hashes | refuse | 4 |
| `E-ITER-NOT-APPROVER` | 10 | `ruling approve` by anyone but the approver | refuse | 4 |
| `E-ITER-APPROVAL-REFUSED` | 10 | no valid approval line, an unknown kind, or an `accept-findings` the cap rule forbids | refuse; print the exact line | 4 |
| `E-ITER-APPROVAL-STALE` | 10 to 12 | the plan hash changed after the approval, or the approval line names a plan code that is not the current one | refuse; back to wave 10 | 4 |
| `E-ITER-NOT-APPROVED` | 11, 12 | `apply --approved` or `publish-prep` with no recorded approval | refuse | 4 |
| `E-ITER-KIND-NOT-APPROVED` | 11 | a row of a write kind the approval line dropped or the config switched off | refuse that row | 4 |
| `E-ITER-WRITE-FAILED` | 11 | a write failed, did not read back, or the per-iteration count differs | not a stop: listed; outcome `partial` | 1 |
| `E-ITER-WRITE-DRIFT` | 11 | a third observed value | not a stop: listed; outcome `partial` | 1 |

<!-- Source: Base (original, modified) - numbered heading per Change #3; opening sentence per Change #75; Wave column, rename, new rows and changed rows per Change #49 (with Changes #10, #12, #14, #20, #29, #63, #67, #76); 35 codes in the order of consistency rule 4 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 12.3 - merged per Change #49 (Wave column, `E-ITER-WRITER`, `E-ITER-PROJECT-FIELD`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-HAND-EDIT`, `E-ITER-LIVE-STALE`, `E-ITER-APPROVAL-REFUSED`, `E-ITER-NOT-APPROVED`) -->

### 12.4 Result block

`refs/return-contract.md` and `templates/result.md` hold it; it is printed last, once, when the run ends and also after a stop, and not during a wait (the coordinator prints its block when the workflow ends or stops early, `sc-coordinator-protocol/refs/return-contract.md` line 12, and ends a wait with a `DECISION NEEDED:` line, `SKILL.md` line 104). `--status` prints it too. A usage stop and `E-ITER-NOT-A-PERSON-SESSION` print none (section 1.1).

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

`board` counts the apply journal: `written` is `verified`, `unchanged` is `already-correct`, `closed` is `skipped-closed`, `restricted` is `restricted`, `mismatches` is `failed` plus `drift`; all are 0 before wave 11. `published` is set only after `publish-prep` wrote the folder and HND checks passed; the block never says "delivered". `complete` means nothing waits on a person: every wave ended, `restricted` and `mismatches` are 0, and the handoff folder is present on the `read_role` branch (or the plan holds no story); `escalations` is `[]`, `stop` and `next` are `null`. `partial` means something still waits on a person (restricted writes, a failed or drifted write, an acceptance of open findings, publication not done); each has one sentence, and `next` names the one action. `stopped` means a stop code fired; `stop` holds it. The block is printed last, once, when the run ends and after a stop, and not during a wait; a usage stop and `E-ITER-NOT-A-PERSON-SESSION` print none. The block never names the agent or the model.

<!-- Source: Base (original, modified) - numbered heading per Change #3; YAML and the complete and partial paragraph replaced per Change #50; empty-plan case per Change #69 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 12.4 - merged per Change #50 --> <!-- Source: Variant 3 (haiku:backend), Section 12 result block `next` - merged per Change #50 -->

### 12.5 Registration checklist

The closeout feature commit `8b2ce556c` touched 27 files (PR 12 item 5); each item below is one of them or a rule from the project CLAUDE.md.

1. `src/superclaude/commands/iteration-plan.md` (section 1).
2. `src/superclaude/skills/sc-iteration-plan-protocol/`: `SKILL.md`, `refs/`, `scripts/` (`iterplan.py`, `lib/`), `templates/` in three folders (`templates/`, `templates/prompts/`, `templates/build/`) with `qa-checks/` under `templates/prompts/`, `data/` (`vocabulary.json`, `thresholds.json`, `error-codes.json`, `tsv-schemas.json`, `witnesses/`).
3. The test files above.
4. `src/superclaude/core/HOW-WE-WORK.md`: one row in the "Other commands" table, ending "For a person or a coordinator, never a worker." like the `/sc:closeout` row (line 297 in this worktree); then the byte copy to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. The level table does not change, so the level-table copy into `src/superclaude/core/CLAUDE.md` is not needed (project CLAUDE.md, "Key Documentation Files").
5. `src/superclaude/core/WORKER-CONTRACT.md`: add `/sc:iteration-plan` to the never-as-worker list (line 24) and its pin in `tests/skills/test_worker_contract.py`.
6. `CHANGELOG.md`.
7. `docs/user-guide/commands.md`.
8. `docs/designs/sc-iteration-plan.md`: this design, stating that it follows IronClaude skill rules R1 to R24 and models `sc-coordinator-protocol` and `sc-closeout-protocol` (SB constraints; H R76).
9. `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, the developer guide file the closeout commit touched (named by V2 line 486; which line it changed is UNVERIFIED).
10. Not touched: `NOTICE` (no adopted code); the `plugins/superclaude/` skill mirror (8 of 31 skills are mirrored, and whether a new skill needs one is UNVERIFIED, PR 12 item 4).
11. `make sync-dev` and `make verify-sync`; nothing under `.claude/` is staged except `.claude/settings.json`, which this change does not touch.
12. The path scan `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, every hit justified (project CLAUDE.md).
13. `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/commands/test_iteration_plan_command.py -v`, then `make test` and `make lint` green.
14. The pull request through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, from a branch based on `integration`, with the returned URL checked (project CLAUDE.md).
15. No `.gitignore` entry: run folders live outside every checkout (section 10.1).

<!-- Source: Base (original, modified) - numbered heading per Change #3, its parenthetical moved into the first sentence; item 2 per Change #35 and consistency rule 12; items 4 and 9 per Change #51 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 12.5 - merged per Change #51 (items 9, 12, 13, 14; item 15 from the dropped `.gitignore` row) -->

## 13. Open questions

Each of the twelve open questions of SB is one item: what the sources say (research), the choice in plain words (overview), and what this variant recommends.

<!-- Source: Base (original) -->

### Q1. Name, command shape, and where run records live

- **Research.** Clay called it a "release planning skill", "issue prioritization", "backlog / iteration planning" and last "sprint planning, but iteration planning", and fixed no name (dH section 5; PR 10). The release skills now in flight own the word "release" (ID; dG 2.3), and `/sc:workflow` already means an implementation plan (CLAUDE.md level 3). Both runs kept their run folder in IronFlow `.dev/research/release-planning-<date>/` (P section 7); whether IronClaude `.dev/iterations/` should hold run records is unverified (PR 13, unverified facts). Run B kept 975 snapshot files (sources list section 2) holding issue bodies of eleven repositories with different readers (PR 6.3).
- **Overview.** Names: `/sc:iteration-plan`, `/sc:plan-iteration`, `/sc:sprint-plan`. Shapes: one command with run modes, one command with `--wave <n>`, or one command per phase. Records: a tracked folder in IronClaude, an untracked folder in the handoff repository, or a state folder outside every checkout.
- **Recommendation.** `/sc:iteration-plan` with `sc-iteration-plan-protocol`: it is Clay's own last word, it does not collide with the release skills or `/sc:workflow`, and "sprint" is not the team's term. One command with `--resume`, `--refresh` and `--status` and no `--wave`, because a wave flag lets a person start past a gate, while `--resume` computes the start from the recorded hashes (section 1.1); a resume can add `--take-over` (section 7.2) or `--amend-config` (section 4). Run folders under the configured `run_root`, outside every checkout (section 10.1). Whether the default `~/.local/state/...` survives a workspace rebuild is UNVERIFIED, which is why `run_root` is a config field.

<!-- Source: Base (original, modified) - numbered heading per Change #3; `RECORD.md` clause deleted per Change #44; resume flags per Changes #63 and #64 -->

### Q2. Weights: tier rules and sort keys, or a declared scoring table

- **Research.** No weight exists in either run or in anything Clay typed (dH 3.2; PR 6); every factor was a tier rule (`tiers.sh`), a wave rule (`expand.sh`), a split rule (`split4.sh`) or a sort key (`work-map.sh`) (dE 3.1 to 3.3). The one numeric table, days per size, was the capacity cut Clay rejected twice (P rows 11, 21) and survived only in templates nobody used after 25 Nov (dE 3.3 row "Size weights").
- **Overview.** A scoring table in the config makes the order tunable but hides why an issue is in or out, lets a high priority outweigh a missing dependency, and adds a knob nobody asked for. Rules give one reason per row and one failing test per rule.
- **Recommendation.** Rules and sort keys in code, with a closed reason vocabulary (sections 5.1 and 5.4). An owner change of order is a code change with a test, or a ruling for one issue; no weight table.

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3 -->

### Q3. Capability and capacity fields, and whether rule 12 survives R39 and R42

- **Research.** Capability was a set of case-by-case rulings (host access, organization owner, not design-shaping; dE 2.1; H R67); access was a per-person, per-repository fact learned during the run (dH 3.5); capacity was never estimated after 24 Nov (P rule 12; H R6, R10). R39 and R42 (28 Nov) ask that time projections come from the team's own completed issues and include human response time; digest H reads both as being about issue 721, a separate estimator, and notes that Clay's later words are the newer ones (dH 3.7). IronClaude already estimates hours per piece at claim time (`sc-issue-protocol/data/estimate-table.json`, read in this worktree).
- **Overview.** Fields: `access`, `capabilities` with `capability_tags`, `areas`, `load` with `light_profile`, `share`, `status` (section 4.2); no capacity field. Rule 12 can stay a planning rule while R39 and R42 govern the estimator, or the planner can cut by evidence-based time.
- **Recommendation.** The fields of section 4.2, and rule 12 for every planning decision (section 6.8). Because Clay's R39 and R42 are newer than rule 12, ask him once, when this design is walked through, whether they were meant for the estimator only: yes keeps this design; no means a time projection becomes an input to selection, which this design does not have. An informational projection from the claim's estimator is a non-goal of this version (section 6.8); whether it is ever wanted is the person's decision (end of section 13).

<!-- Source: Base (original, modified) - numbered heading and cross references per Change #3; `push` became `access` per Change #11; projection sentence deleted per Change #22; non-goal sentence added to match Change #22 and item 5 of Change #53 -->

### Q4. Which shape of the cut survives: a decisions step (run A) or open points answered in the work (run B)

- **Research.** Run A's decisions agent wrote 46 decision blocks, 26 with a suggested answer, over two review rounds (P step 7; PR 8). Run B skipped the step under rule 15 and kept 189 open points in `questions.tsv` plus 32 owner gates (PR 8; PB 31); it admitted the decision-level check was not done (PB 44). Clay: "nothing waits on me" (H R16) and no stop for his approval unless there is ambiguity or conflict (H R28).
- **Overview.** A decisions step gives the owner one list to answer and makes work wait on it; open points answered in the work never wait, but need a guard against a worker deciding what only the owner may decide.
- **Recommendation.** Run B's shape, with the guard it lacked: card `open-questions` and `gate`, the authority checks of `check cards` and `check links`, and the gate rows of `check map` (sections 5.2, 7.5, 7.6). Run A's "already answered on GitHub" check is kept inside `check cards` (an `answered` question needs a link to the answering comment) and in the plan review's sampled live read (sections 5.2, 7.5, 8.2). The decisions step stays dropped (section 3.4).

<!-- Source: Base (original, modified) - numbered heading and cross references per Change #3; already-answered check named to match Change #21 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 4 - merged per Change #21 -->

### Q5. Cross-issue analysis: a mandatory wave or optional

- **Research.** Clay asked for it on 27 Nov after the first work-map review (PR 4 row 4b; H R32). It produced 24 reports, 625 adjustment rows (542 overlaps, 58 dependencies, 25 same-owner) and a synthesis review that found 8 blocking contradictions (PR 4 row 4b; dE 2.4). Rounds took 15 to 40 minutes (dD 8 item 6).
- **Overview.** Optional saves those minutes on a small iteration, but then dependencies, same-owner pairs and gate context vary with a flag, and the overlap pass would still be needed.
- **Recommendation.** Mandatory, as wave 4, with the overlap pass folded into it (section 3.3, "Order change against P"): one worker kind and one report format replace two passes. A small iteration gets one slice and one worker; an iteration with no candidate pair ends wave 4 with a logged `no-pairs`.

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3; last sentence replaced per Change #9 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 5 - merged per Change #9 -->

### Q6. How much stays an agent job, and how many worker kinds

- **Research.** P rule 4: numbers come from scripts, hand text only for judgment. P section 11: the steps worth their time were the cards, the decisions list and the review; the blind planners and their merge were not. Run B used card, overlap chunk and scan, merge, xlink, re-check and review agents (PR 4); issue 731's signed consensus says no new planner agent (P section 12).
- **Overview.** Agents for reading and judging; scripts for every count, selection, assignment, order, file build, check and write.
- **Recommendation.** Four `rf-analyst` prompt kinds (card, merge with modes `merge` and `place`, links, re-check) and one `rf-qa` prompt with four check lists (links, plan, handoffs, refresh); no new agent definition; no model override (section 7.10, Workers). Everything else is a verb of `iterplan`.

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3; merge prompt modes per consistency rule 21 (Change #62) -->

### Q7. What the skill writes: blocked-by links, ClickUp, Priority, milestones, or only Iteration and assignees

- **Research.** P's default was "show only" for Priority (P section 12). Run A wrote Iteration and milestone for 58 issues and 16 blocked-by links (dB 2e; dD 6). Run B wrote board adds, Iteration and assignee adds and removals, no milestone and no blocked-by link, because a link would have blocked a whole story that only partly waited (dB 2e, I4 PROCESS line 76). The claim stops on any open blocker for every pipeline value (`refs/claim.md` line 46). Clay on 25 Nov asked for blocked-by links and the claim change that reads them (PR 7.3 item 4). ClickUp was pushed once by hand (dG 3).
- **Overview.** Each write kind is one more outward action to approve and read back. Blocked-by links make the claim enforce hard order for anyone who claims outside the handoff; Priority and milestones belong to the owner and the release skills.
- **Recommendation.** Write the six kinds of section 7.8: board add, Iteration, assignee add, assignee removal by exact approved rows (sections 6.7 and 6.9), blocked-by links only for a `hard` dependency between two approved stories (never `partial`, `conditional` or `completion`, never to an issue outside the plan), and the removal of a blocked-by link this run wrote. Never Priority (proposals appear in the brief), never a milestone (the release skills own release names; run B wrote none), never ClickUp (section 11.1, M28). Whether GitHub accepts a blocked-by link whose blocker is in another repository is UNVERIFIED; if it does not, a cross-repository hard dependency stays a start check in the story file only. Each kind is a config switch and a word the approval line can drop, so the person opts in twice; whether `blocked-by` is on for the first run is the person's decision (closing list of section 13).

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3; write list made the six kinds per consistency rule 14 (Changes #23, #30, #60, #74); switch sentence appended per Change #30 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 4 `writes` and Section 10.1 - merged per Change #30 -->

### Q8. Branch and base-branch handling

- **Research.** The identity-file work will put branch names by role (daily, staging, release, remote name) in one file per repository and has not decided what a skill does when a repository has none (ID section 2 item 1). The release model now has three long-lived branches (dG 2.3). Run B's 129 stories had base `integration` in one repository and `main` in the rest (dG 2.4), each repository's daily branch; whether each was also the default branch is UNVERIFIED, and it is not true of IronClaude today (R2-B New evidence 5), and the handoff read point moved from the daily branch to the release branch between the two runs (dG 2.5 item 4). One issue's text named the wrong base (dG 2.5 item 3). `sc-post-release-protocol` resolves the default branch live and records the source (CC).
- **Overview.** Names in the config would be a second source beside the identity file; role words alone cannot build a checkout command; reading the identity file needs its format, which is not decided.
- **Recommendation.** No branch name in the skill; branch names appear only in the external config, in identity files and in generated files (section 4.4). `lib/branches.py` resolves each role from the identity file, else the config `branches` map (refused once an identity file exists), else a `branch-role` ruling from the approver at wave 0; the live default branch is recorded but never resolves a role (sections 4.6 and 4.7). Each story's base is its repository's `daily` role, shown on its Branches line with the resolved name and its source; an issue whose text names another base gets a `note` ruling shown on that line. The handoff's read point is `handoff.read_role`. Build the identity-file reader when that work fixes its format.

<!-- Source: Base (original, modified) - numbered heading per Change #3; Research and Recommendation clauses replaced per Change #14; opening sentence per consistency rule 19 (Change #14, section 4.4 text) --> <!-- Source: Variant 2 (sonnet:analyzer), Section 4 "Branch roles and the identity file" - merged per Change #14 -->

### Q9. Where handoffs are published and how hand edits survive a rebuild

- **Research.** Both runs published through a pull request to IronClaude's daily branch and read from the release branch after a promotion (dG 2.4). Hand edits happened despite "Do not edit by hand" (dG 6.2). A one-rule rebuild touched 63 and 169 files because of timestamps (PR 11 row "Churn"). Pull request 1221 was merged before its review comments were fixed (PR 11 row "Process escape").
- **Overview.** Forbid hand edits (they happen anyway), or keep them through the rebuild.
- **Recommendation.** Sections 10.3 and 10.4: a person publishes the reviewed tree to the `handoff_home` repository's `pr_role` branch with `/sc:pr-submit --monitor 3` and merges only after the monitor ends; owners read from `read_role`. Every built file is fenced and hashed; the tail after the fence is kept by every rebuild; an edit inside the fence stops the rebuild until it becomes a ruling or is overwritten on purpose. Only the README and the record carry a build time.

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3; hand-edit sentence replaced per Change #45 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 9 - merged per Change #45 -->

### Q10. Which of the 13 contradictions the design settles, and how

- **Research.** PR section 13 lists them; the design must not pick a side silently (PR 13 header).
- **Overview.** The four named in the question: the umbrella rule, large changes, the watchdog ladder and the overlap thresholds.
- **Recommendation.** All 13 are settled in section 11.2. The four named: an umbrella is never selected unless an `umbrella-real-work` ruling says it is real work (SA 3.9.8, run B's practice); a large change is left out and never offered, and only the approver can add one (P rule 14); neither timed watchdog ladder is kept, because completion is judged by the checker and a quiet file; three shared title words, as one signal among several, in one constant the person can lower.

<!-- Source: Base (original, modified) - numbered heading and cross reference per Change #3; title-word clause replaced per Change #24 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 10 - merged per Change #24 -->

### Q11. The model-tier pin: keep, drop, or make configurable

- **Research.** Clay on 25 Nov: the skill "must run on a tier 1a model" (H R13). P section 2 stops at step 0 on any other model. Run B ran on tier 1b and recorded a deviation (PB 23; M20). SB constraint: no design decision may rest on a rule that run B itself ignored. Run B's story routes typed model lines into every story (dB 3d).
- **Overview.** Keep the stop (run B shows it was not kept), drop it silently (loses Clay's ruling), make it a config knob (one more setting for one value), or record the model where the owner sees it.
- **Recommendation.** Record, do not stop: the models of the session and of every worker and reviewer it started go in `record.md`, and the session's and the reviewer's models are on the first line of the approval brief, so the owner approves knowing which models planned and reviewed. No config field. The generator types no model line into a story; a route's model comes only from the claim skill's own route table. If Clay says the pin is a hard rule, it becomes one STOP code at wave 0; nothing else changes. Dropping the pin departs from Clay's ruling H R13, so it needs the person's yes before the skill ships; it is first in the list of decisions that belong to the person (end of section 13).

<!-- Source: Base (original, modified) - numbered heading per Change #3; recorded models per Change #40 (section 8.2 `record.md` and `approval-brief.md` text); departure sentence appended per Change #40 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 13 item 11 - merged per Change #40 -->

### Q12. Size: one skill under the 127-line ceiling with refs, or a skill plus a small CLI package

- **Research.** The newest skills keep `SKILL.md` between 117 and 127 lines (CC); the release brief sets 127 as the ceiling (PR 12 item 1). `sc-sweep-protocol` is a 66-line skill over a tested `superclaude` CLI package (IC section 2); `sc-issue-protocol` keeps Python scripts in its own folder (PR 12 item 3). Package code is not installed to `~/.claude/`, and a primitive reaches it only through the `superclaude` CLI (project CLAUDE.md, installed-primitives rule).
- **Overview.** A CLI package gives a cleaner test import path but adds CLI registration and release coupling; scripts in the skill folder install with the skill.
- **Recommendation.** One skill, scripts in the skill folder (the issue and closeout precedent), `SKILL.md` as a router at most 127 lines. The router lists the error codes by name only, several codes to a line (35 codes in at most 7 lines); the full table (code, wave, when, effect, exit) lives in `refs/errors.md` and `data/error-codes.json`, with the two-way test of section 12.1, and the result block's keys live in `refs/return-contract.md`. The file table lives in `refs/files.md`, with the same two-way test against the folder (section 12.1), so `SKILL.md` does not carry it. `SKILL.md` stays at most 127 lines, pinned by this skill's own test (no existing test pins 127; the coordinator's caps a router below 200). The earlier estimate of about 126 lines counted 22 codes and no longer holds for 35. Move `lib/branches.py` to a shared package only when a second skill needs the same identity-file reader. Each ref holds the HOW of one wave in at most 60 lines; the long closed tables (selection rules, assignment rules, ruling kinds, vocabularies, thresholds, error codes) live in `data/` and are read by the scripts and the tests. The first build reports the line count of `SKILL.md` and of every ref.

<!-- Source: Base (original, modified) - numbered heading per Change #3; router budget sentence and over-budget sentence replaced per Change #75 (invariant probe INV-034); ref cap sentences appended per Change #52 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 12 opening and Section 13 item 12 - merged per Change #52 -->

### Decisions that belong to the person

In order of consequence: (1) the model pin: dropping it departs from H R13 (Q11); (2) whether Clay's R39 and R42 were meant for the issue 721 estimator only, asked once (Q3); (3) the command name (Q1); (4) whether `blocked-by` writing is on for the first run (Q7); (5) whether an informational projection from the claim's estimator is ever wanted (Q3).

<!-- Source: Variant 2 (sonnet:analyzer), Section 13 closing list - merged per Change #53 (bold run-in label made the rule 1 heading) -->
