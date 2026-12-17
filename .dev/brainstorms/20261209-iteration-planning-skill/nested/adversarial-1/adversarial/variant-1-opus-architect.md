# Requirements specification: the IronClaude iteration-planning skill

Variant 1 | model: opus | persona: architect (maintainability and extension scaffolding, only where a real requirement needs it)

Brainstorm output only: requirements and a proposed shape. Nothing is built, installed, committed or written to GitHub. Times are US Central.

Source short names used below: **PR** = `procedure-review.md` (this folder, with section number); **P** = `PROTOCOL-RELEASE-PLANNING.md` (427 lines); **IC R<n>** = rule n of `ic-skill-rules-and-models.md`; **dA to dH** = the digests under `digests/`; **H R<n>** = Clay's ruling n in digest H; **SB** = this folder's `seed-brief.md`; **CC** = `enrichment/codebase-context.md`; **ID** = IronFlow `release-plan-20261208/briefs/01-identity-file.md`. A fact with none of these is marked UNVERIFIED.

**Design stance.** One thin command, one protocol skill, one Python driver with a verb per mechanical step, one config file, one run folder. Copy the shape of `sc-coordinator-protocol` (router SKILL.md, wave table, refs read one per wave, stub-first templates, error table, result block; IC section 3 Model 1) and the split of `sc-closeout-protocol` (scripts read, decide and write after a read; the model writes bounded judgment files only; IC section 3 Model 2), as Clay asked (H R76, R81; SB constraints). Extension scaffolding is limited to three places where a recorded defect demands it: one key module (the repository table was typed in nine places, PR 5.4), one rulings mechanism (16 hand-written override files, PR 5.2), and input hashes per wave (derived files went stale, PR 7.1 rank 8).

## 1. Skill identity

| Item | Requirement | Source |
|---|---|---|
| Command | `/sc:iteration-plan`, file `src/superclaude/commands/iteration-plan.md`, at most 100 lines: frontmatter, Triggers (explicit only), Usage, Outputs, Boundaries, `## Activation` naming `Skill sc:iteration-plan-protocol` with both the installed path `~/.claude/skills/sc-iteration-plan-protocol/SKILL.md` and the project `.claude/skills/...` copy, then `## STOP rules (checked after Activation)`, Related Commands | IC R1, R5, R7, R9; `commands/coordinator.md` lines 57 to 67 |
| Skill | `src/superclaude/skills/sc-iteration-plan-protocol/`, frontmatter `name: sc:iteration-plan-protocol`; `SKILL.md` at most 127 lines (the ceiling of `sc-closeout-protocol`), a router only; HOW lives in `refs/`, one per wave | IC R9, R10, R12; PR 12 item 1 |
| Name | `iteration-plan` is a proposal; alternatives are open question Q1 | SB open question 1 |
| `allowed-tools` | `Read, Write, Edit, Bash, Task` (Task only to start `rf-analyst` workers and `rf-qa` reviewers, as `sc-issue-protocol` adds Task) | IC R11; PR 12 item 1 |
| Start a run | `/sc:iteration-plan [--config <path>] [--iteration "<title>"]`. Default config path `~/.config/superclaude/iteration-plan.json` (precedent: `issue-watch-defaults.json` under `~/.config/superclaude`). Without `--iteration`, the driver picks the next iteration on the board by start date and records it; the approval gate covers the choice | CC table row 1; P section 2 ("read the dates from the Project") |
| Resume | `/sc:iteration-plan --resume <run-id>`: the driver recomputes each wave's input hash and continues at the first wave that is unfinished or stale. A crash, a lost session or an owner ruling all use this one path | P section 9 ("all state is on disk"); PR 7.4 |
| Refresh | `/sc:iteration-plan --resume <run-id> --refresh`: runs the refresh wave R, then resumes | P section 6; PR 9 M22 |
| Status | `/sc:iteration-plan --status <run-id>`: read-only; writes one status report from live reads and prints the result block | PR 9 M24 |
| Who may run it | a person, or a coordinator session on the person's recorded authorization; never a worker. Started as a worker it stops with `E-ITER-NOT-A-PERSON-SESSION` and prints no block (coordinator precedent). It goes on the never-as-worker list of `WORKER-CONTRACT.md` and gets no `--unattended` mode and no `## Unattended mode` section | IC R16, R17; PR 12 item 2 |
| Waits | every wait on the person ends with one line that starts exactly `DECISION NEEDED:`. There are four waits only: owner approval (wave 10), review cap reached (wave 9), a branch role that cannot be resolved (wave 0), and the publication hand-off (wave 12). Nothing else waits on the owner | IC R18; H R16, R28 |
| Usage stops | any other flag, `--refresh` or `--status` without a run id, or `--resume` with `--config`: print usage and stop with no write, no block | `commands/coordinator.md` line 67; closeout error table row 1 |

Will Do and Will Not Do in SKILL.md equal the command's Boundaries word for word (IC R22). Proposed bullets:

- **Will:** read live GitHub for every repository the config names; plan epics, features and stories with scripts and checked worker files; record every owner ruling with its date and reason; run the producer self-checks and an independent review before showing a plan; show the plan and wait for the owner's approval (`DECISION NEEDED:`); after approval write only the approved board fields, read every value back and list what it could not write; build the handoff files and the owner messages; print one result block last, also after a stop.
- **Will Not:** write to GitHub before the recorded approval; close, comment on, label, edit the body of, or set the Priority of any issue; commit, push, stage, merge or open a pull request itself; create a worktree or a branch; run as a worker; take a time or capacity estimate as a reason; name a person, login, organization, repository, Project number, iteration title or branch name in its own text or scripts; pass an Orca link flag; print or store a secret.

## 2. The hierarchy it plans

| Level | What it is | File or GitHub object | Source |
|---|---|---|---|
| Iteration | one value of the Project's Iteration field, with dates read from the board, never typed | GitHub object (Project v2 iteration option) | P step 0; dB 2a (`project-ids.json` held iteration option ids) |
| Epic | one per owner (person) per iteration, with a goal; the lead's kickoff file | file only; no GitHub issue is made | P step 12a ("No GitHub issue is made for an epic or a feature"); dC section 1 (`EPIC-FILE-TEMPLATE-4`) |
| Feature | one theme (bucket) inside one epic; in Iteration 4 a published file layer (36 feature files) | file only | PR 13 contradiction 13; dC section 1 (`FEATURE-INDEX-TEMPLATE-4`) |
| Story | one open GitHub issue, in any repository the config names, with its repository, base branch role and resolved base branch, lane, start checks, gate, questions and route | GitHub issue (the work) plus one self-contained story file (the instruction) | P step 12b; PR 8 ("129 stories each with repository, base branch and start checks") |
| Umbrella | a parent issue with open sub-issues; tracked, never a story (section 11, contradiction 1) unless a ruling says it is real work | GitHub issue with sub-issue links | PR 6.1 row "Parent and sub-issue links" |
| Board item | the Project v2 item of a story's issue; carries the Iteration value | GitHub object | dB 2b items 1 to 4 |
| Blocked-by link | GitHub issue dependency; read as input in every run; written only if open question Q7 says so | GitHub object | dB 2e; PR 12 item 10 |

**Identity of an issue across repositories.** Every issue has one key `<PREFIX>-<number>`, where `<PREFIX>` is the repository's key in the config (section 4). One module (`lib/keys.py`) parses, formats and resolves keys; no other code splits or builds a key. This replaces offset numbers (offset plus number), whose five-digit keys were read as plain numbers: planning key 20013 was checked against the wrong repository after publication (PR 11 row "Stale outside facts"). Owner-facing text never shows a key or a number alone: it always shows repository, number and a one-line title, through one rendering helper (H R52, R68; PR 9 M25).

**Every repository in scope.** The story set is all open issues of the configured repositories that pass selection (section 5), plus carried-over and owner-added issues. A repository marked `in_scope: false` is read for references only (Iroborus in Iteration 4 was excluded by the owner, dB 3b).

## 3. The wave table

`iterplan <verb>` below is short for `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>` (section 7). Each ref is read only when the session reaches its wave (IC R12). "Quiet" means the file has not changed for 90 seconds (P section 9 completion rule). Every wave ends by writing its status and input hash to `state.json`.

| Wave | Name | Ref | Commands | Template | Ends when |
|---|---|---|---|---|---|
| 0 | Intake | `refs/intake.md` | `iterplan intake` | `templates/record.md` | the config passed validation; `gh auth status` passed; every repository is readable, under an allowed owner and not a fork parent; org issue fields, board iterations, milestones and each repository's branch roles are read and stored with their source; the run folder, `state.json` and the record stub exist |
| 1 | Snapshot and state of work | `refs/snapshot.md` | `iterplan pull`, `iterplan carryover`, `iterplan ongoing` | none | the snapshot is stamped; per-repository counts equal a second live count; every board item of every Iteration is read; `carryover.tsv` and `ongoing.tsv` have one row per issue they cover; `keys.tsv` covers every issue and pull request number |
| 2 | Cards | `refs/cards.md` | `iterplan prepare`, start one `rf-analyst` per batch, `iterplan check cards` | `card-file.md`, `prompt-card.md` | every card file passes `check cards` and is quiet |
| 3 | Themes and dependencies | `refs/themes.md` | `iterplan prepare merge`, one `rf-analyst`, `iterplan check buckets` | `buckets.md`, `prompt-merge.md` | every issue is in exactly one theme; every dependency line parses in the grammar of `refs/dependencies.md`; no cycle |
| 4 | Cross-issue analysis | `refs/links.md` | `iterplan pairs`, one `rf-analyst` per slice, `iterplan check links`, `iterplan apply links`, one `rf-qa` synthesis review | `links-report.md`, `prompt-links.md`, `qa-report.md` | every slice report passes; adjustments are applied to plan files only; a second `apply links` changes no file; the synthesis review passed or the cap rule of wave 9 applied |
| 5 | Selection | `refs/select.md` | `iterplan select` | none | `selection.tsv` has one row per issue with a closed reason; in plus out equals all; no closed issue is in; hard-dependency closure holds |
| 6 | Assignment | `refs/assign.md` | `iterplan assign` | none | every selected story has one owner who can push to its repository; no story is a leaving person's; the light profile holds; proposed theme owners are listed for approval |
| 7 | Work map and producer self-check | `refs/map.md` | `iterplan build map`, `iterplan check map` | none | lanes come from a topological order of the selected set; every check of `check map` passes |
| 8 | Handoffs, owner files and regression check | `refs/handoffs.md` | `iterplan build handoffs`, `iterplan check handoffs` | `epic.md`, `feature.md`, `story.md`, `readme.md`, `overview.md`, `message.md`, `restricted-writes.md` | the generator stopped on no missing route or scope; the regression assertions pass on the new tree and still fail on the kept negative witnesses |
| 9 | Independent review | `refs/review.md` | `iterplan prepare qa`, one `rf-qa`, fixes through `iterplan ruling add` and a rebuild | `prompt-qa.md`, `qa-report.md`, `qa-checks/*.txt` | a PASS whose recorded hashes equal the current plan and handoff hashes, or the cap is reached and the open findings go to wave 10 with a `DECISION NEEDED:` line |
| 10 | Live check and approval | `refs/approve.md` | `iterplan live`, `iterplan brief`, `iterplan ruling approve` | `approval-brief.md` | the owner's own words and time are recorded with the plan hash, or the owner's changes are recorded as rulings and the run resumes at the first stale wave |
| 11 | Apply to the board | `refs/apply.md` | `iterplan apply` (dry run), `iterplan apply --approved <id>` | `restricted-writes.md` | every writable row is written or skipped with a reason; the read-back has no mismatch; counts per iteration equal the approved list; restricted rows are listed for the person who can write them |
| 12 | Publish brief and messages | `refs/publish.md` | `iterplan publish-prep` | `publish-brief.md`, `message.md` | the handoff tree and the publish brief exist; the person is asked who publishes (`DECISION NEEDED:`); one message per owner is written |
| 13 | Close and return | `refs/return-contract.md` | `iterplan status --final` | `record.md`, `result.md` | the record's first line is `Status: complete` and one result block is printed last |
| R | Refresh (entered by `--refresh`) | `refs/refresh.md` | `iterplan pull --refresh`, one `rf-analyst` re-check worker, `iterplan prs`, then resume | `prompt-recheck.md` | the drift report is written; changed issues are re-carded; every pull request a card names is read live; the driver resumes at the first stale wave |

**Where the Iteration 4 steps went** (PR 4 rows 4b, 12c, 12d, 12e and R): cross-issue analysis is wave 4 (M6); carry-over and the ongoing-work check run in wave 1 and again inside `iterplan live` in waves 10 and 11 (M10, M12); the producer self-check is wave 7 plus the generator self-check of wave 8, both before any review (M14); the handoff regression check is wave 8 (M16); refresh is wave R with re-check and pull request reads built in (M22).

**Order change against P.** P ran overlap (step 4) before buckets (step 5). Here themes come first because cross-issue slices are whole themes (PR 9 M6), and the overlap pass is folded into wave 4: one worker kind, one report format whose link types already include `duplicate`, `merge-scope` and `related` (dC section 1, `XLINK-PROMPT-TEMPLATE`). Run B ran both passes (74 overlap pairs and 231 cross-issue pairs) and the synthesis still found 8 contradictions (PR 4 rows 4 and 4b).

**Dropped from P, with the reason**

| Dropped | Why | Source |
|---|---|---|
| Two blind selection planners and the `/sc:adversarial` merge of their plans | 35 minutes to merge two plans that agreed on the same 21 issues, superseded the next day by tiers; run B dropped them; P itself says "run one planner or none" | P sections 11 and 12 (change 1); PR 4 row 5b |
| Step 7, the decisions agent (**decided: dropped**) | Run B skipped it under rule 15 and still finished; its useful part, a recommended answer per open question, moves into the card and cross-issue worker outputs (`questions.tsv`); the part rule 15 cannot cover (owner hold, permission, spend, removal) becomes gates (section 5) | PR 4 row 7; PR 13 contradictions 7 and 8; PR 9 M5, M7 |
| Step 9, `RECOMMENDATION.md` and its five build scripts | Run B had no recommendation file; the owner read per-owner tables and the map. Replaced by the approval brief built by script | PR 3 row 1; PR 4 row 9 |
| Step 11, version and milestone check | Not done in run B; versions and release names belong to the release skills now in flight; branch facts are read in wave 0 | PR 4 row 11; PR 12 item 9 |
| Steps 13a and 13b (release, running the iteration, supervision) | The release belongs to the release skills; running and supervising story agents belongs to `/sc:coordinator` (its waves 2 to 8); this skill ends at publication and messages | PR 9 M23; `sc-coordinator-protocol` SKILL.md wave table |
| The HTML viewer and `protocol-fill.sh` | The viewer was hand-written and superseded on 6 Dec; the record is now a template, not assembled from parts | dA section 7; PR 5.3 |

## 4. The configuration file

One JSON file per team, read only by `scripts/lib/config.py`. The model is `cli/issue_watch/defaults.py` (closed key set, 64 KB cap, regular file only, a typed `ConfigError`; CC row 1) plus a `schema` field (CC row `ccsession-tag/models.py`). Two differences from that precedent, each with its reason: there are no built-in defaults (a planner with no team has nothing to plan, so a missing file is STOP `E-ITER-CONFIG-MISSING`), and wave 0 copies the file into the run folder as `config.lock.json` with its hash, so a resumed run plans with the config it started with. `--resume` reports a config file whose hash changed since the lock (one record line) and keeps the locked copy; a person who wants the edited file starts a new run (section 1 makes `--resume` with `--config` a usage stop).

**Who owns each part.** The config is written by a person, never by the skill.

| Part | Owned and edited by | Why it lives there and not elsewhere |
|---|---|---|
| People, roles, status, load, share, push access, capabilities | the approver (the one person with `role: approver`) | facts about the team that hold across iterations; run B learned each one as a dated ruling (PR 6.3) and lost it at the end of the run |
| Areas (subjects one person owns) and capability tags | the approver | same; owner rulings R9, R41, R48 and R66 were each one area (dH 3.3) |
| Repository list and keys | the approver | typed in nine places in run B (PR 5.4) |
| Themes and theme owners | the run, not the config | themes are rebuilt from the cards every iteration (17 in Iteration 3, 20 in Iteration 4; PR 4 row 5); `iterplan assign` proposes theme owners and the owner approves them in wave 10, which closes P's open item "theme owners not confirmed" (P line 407) |
| Branch names | each repository's identity file (ID), else read live | a second source of branch names repeats the problem the identity-file work exists to solve (ID section 1; PR 12 item 9); section 7 `lib/branches.py` |
| Iteration titles and dates | the Project board | P section 2 ("read the dates from the Project, never from memory") |
| Capacity in days or issues per person | nowhere | rule 12 (P section 4); section 6 |

**Fields.** Every key below is required unless a default is given; any other key at any level is `E-ITER-CONFIG-INVALID` naming its path.

| Field | Type | Rule | Source |
|---|---|---|---|
| `schema` | string | exactly `iteration-plan/1` | CC |
| `organization` | string, GitHub login | owner of the Project | P section 2 row "Project number and owner" |
| `allowed_owners` | list of logins, 1 or more | every repository owner must be in it; any other owner is `E-ITER-REPO-REFUSED` at wave 0, which keeps a fork's public parent out by construction | PR 12 item 6; CLAUDE.md fork rule |
| `project_number` | integer | the Project v2 number under `organization` | dB 3b (a literal in seven scripts) |
| `iteration_field` | string | name of the Project's Iteration field; options and dates are read live | P section 2 row "Iteration" |
| `time_zone` | IANA zone name | every time a person reads is shown in it with its label; logs keep UTC | P rule 9; H R2; dB 3a (zone typed in 12 scripts) |
| `repositories[]` | list, 1 or more | one object per repository | M1 |
| `repositories[].key` | `^[A-Z][A-Z0-9]{1,7}$`, unique | prefix of every issue key `<KEY>-<number>` (section 2); never digits, so a key cannot be read as an issue number | PR 11 row "Stale outside facts" (planning key 20013) |
| `repositories[].repo` | `owner/name` | owner in `allowed_owners` | |
| `repositories[].in_scope` | boolean | `false`: read for references only, never a story | dB 3b (Iroborus excluded) |
| `repositories[].handoff_home` | boolean | exactly one `true`, and that repository is in scope; the handoff tree is published there | PR 12 item 7 |
| `people[]` | list, 1 or more | exactly one `role: approver`, and that person is `active` | M2 |
| `people[].id` | `^[a-z][a-z0-9-]{0,23}$`, unique | used in file names and rulings, never a login | |
| `people[].name` | string | the name owner-facing text uses | H R52 |
| `people[].login` | GitHub login (the issue-watch login pattern), unique | assignee and approval identity; checked live at wave 0 | dB 3c (logins typed in nine places) |
| `people[].role` | `approver` or `member` | only the approver's own words approve a plan (section 9) | P section 1 |
| `people[].status` | `active`, `leaving` or `left`; `since` (date) required for the last two | `leaving` and `left` get no new story; their GitHub assignment is ignored, and removed after approval (section 6) | M4; H R63, R66 |
| `people[].load` | `normal` or `light`, default `normal` | `light` applies `light_profile` | M3; H R31, R43 |
| `people[].share` | integer 1 to 10, default 1 | relative split, used only to propose theme owners (section 6); never a time or a capacity | P section 2 row "People and shares"; H R7 |
| `people[].push` | list of repository keys | repositories this person can push to; the live read wins where GitHub lets the writer read it (section 6) | M2; H R47, R49, R63 |
| `people[].capabilities` | list of tags from `capability_tags`, may be empty | the kinds of work this person may take | dE 2.1 ("needs host investigation", "only an organization owner can change rulesets"); H R67 |
| `capability_tags[]` | list of `{tag, meaning}` | closed list; the card prompt pastes each tag with its one-line meaning, and a card may name only these | PR 6.3 row "Capability" (no data file existed) |
| `areas[]` | list of `{id, owner, meaning, title_words}` | a subject one person owns whatever its theme or GitHub assignee; `owner` is an active person id; `title_words` (may be empty) is a mechanical cross-check of the card's judgment | P section 2 row "Owned areas"; dE 3.3 (#926 missed by title alone) |
| `light_profile` | object, required when any person is `light` | `sizes` (subset of XS to XL), `max_share_percent` (0 to 100, a ceiling and never a target), `max_stories` (integer or null), `allow_dependencies` (boolean), `allow_shared_scope` (boolean) | M3; `split4.sh` rule W (dB 3c) |
| `minimum_stories` | integer or null, default null | the owner's minimum; reported against the count, never reached by relaxing a rule (section 5) | P rule 12 and step 6a |
| `handoff` | `{folder, pr_role, read_role}` | `folder` is a path in the handoff repository that contains `{iteration}` (the board title, lower case, spaces as hyphens); `pr_role` is the branch role the publication pull request targets; `read_role` is the role owners read the handoff from | M21, M30 |
| `run_root` | path, default `~/.local/state/superclaude/iteration-plan/runs` | where run folders live; `~` is expanded | open question Q1 |

Not in the config on purpose: batch size (14), the links slice size (24) and the pair threshold (6) are constants in code with a test, because they never changed between runs (dB 3d); there is no capacity, no weight table (section 5) and no model setting (Q11).

**Validation.** `lib/config.py` is pure: it reads one file and runs no command (the issue-watch rule). It refuses, as `E-ITER-CONFIG-INVALID` with the key path: an unknown key, a wrong type, a file over 64 KB or not a regular file, a duplicate key, id or login, a `push` or `handoff_home` key that names no repository, an area or capability that names nobody active, a leaving or left person who owns an area, and any value shaped like a GitHub token (`gh[pousr]_`, `github_pat_`), whose value is never echoed. `iterplan intake` then checks live: every login exists, every repository is readable and its owner allowed, the Project and its iteration field exist, and the authenticated account is recorded as the writer for wave 11.

**No literal in the skill.** The skill's own text, refs, templates and scripts name no person, login, organization, repository, Project number, iteration title or branch name (SB constraints). They use config fields, keys and branch roles. `tests/skills/test_iteration_plan_protocol.py::check_no_literals` (section 12) scans the skill folder for the values of a deny-list fixture that holds the current team's names, and for three patterns: a `--repo` argument that is not a variable, a run of five digits, and a backticked branch name or `origin/<name>` from the fixture.

A shape example with invented values (it lives in the user guide and the test fixtures, never in the skill):

```json
{
  "schema": "iteration-plan/1",
  "organization": "example-org",
  "allowed_owners": ["example-org"],
  "project_number": 7,
  "iteration_field": "Iteration",
  "time_zone": "America/Chicago",
  "repositories": [
    {"key": "APP", "repo": "example-org/app", "in_scope": true, "handoff_home": true},
    {"key": "OPS", "repo": "example-org/ops", "in_scope": true, "handoff_home": false}
  ],
  "people": [
    {"id": "ana", "name": "Ana", "login": "ana-gh", "role": "approver", "status": "active",
     "share": 3, "push": ["APP", "OPS"], "capabilities": ["design", "org-owner"]},
    {"id": "ben", "name": "Ben", "login": "ben-gh", "role": "member", "status": "active",
     "load": "light", "push": ["APP"], "capabilities": []}
  ],
  "capability_tags": [
    {"tag": "design", "meaning": "the story decides a design that other stories build on"},
    {"tag": "org-owner", "meaning": "needs organization owner rights, for example rulesets"}
  ],
  "areas": [{"id": "sessions", "owner": "ana", "meaning": "the session launcher", "title_words": ["session launcher"]}],
  "light_profile": {"sizes": ["XS", "S"], "max_share_percent": 10, "max_stories": null,
                    "allow_dependencies": false, "allow_shared_scope": false},
  "minimum_stories": null,
  "handoff": {"folder": ".dev/iterations/{iteration}/", "pr_role": "daily", "read_role": "release"}
}
```

## 5. Factor weighing

**Weights or tier rules (SB open question 2): tier rules and sort keys, no scoring table.** Neither run had a numeric weight. Clay never typed one (dH 3.2; H R79 asks for "weighting" with no numbers), and every factor was applied as a tier rule, a wave rule, a split rule or a sort key written by the planning session (PR 6). The only numeric table (XS 0.25 to XL 8 working days) was the capacity cut Clay rejected twice (P rows 11 and 21; dE 3.1 row "Capacity guess"). This design keeps rules for four reasons: every result must carry a reason a reviewer can check against one rule (run B's 16 hand-written override files exist because every row needed a dated reason, PR 5.2); a weighted sum can trade a missing hard dependency against a high priority, which breaks dependency closure; a rule can be tested with one negative case, a weight cannot; and the owner's changes in both runs were rule changes ("leave out what is too complicated", "nothing waits on me", "whole themes"), never number changes (PR 7.3). Q2 in section 13 holds the research and the recommendation.

**What the cards carry.** The card keeps P's 18 judgment fields (P section 7, card file format) with one change and three additions, each demanded by a recorded defect:

| Field | Change | Defect it answers |
|---|---|---|
| `gate` (was "hold or blocker") | closed kind `none`, `hold`, `permission`, `spend` or `removal`, then the text | run B needed 32 owner gates that P had no concept for; a worker's "decide inside the work" reached two of them (PB 49, 51; PR 13 contradiction 7; M7) |
| `area` (new) | one `areas[].id` from the config or `none` | ccsession work was found by title words only and #926 was missed (dE 3.3) |
| `needs` (new) | capability tags from the config, or `none` | capability was a case-by-case ruling: host access, organization owner, design-shaping (dE 2.1; H R67) |
| `open-questions` (new) | one line per open question: question, kind (`scope`, `design`, `safety` or `gate`), and a recommended answer, `not-now` or `issue-owner-decides` | the decisions step is dropped (section 3); P row 34 found rulings missing because `questions.tsv` was filled from notes, not from every card |

`check cards` refuses a `gate`-kind question that carries a recommended answer: an owner hold, permission, spend or removal is never decided inside the work (PB 51, rule added for the protocol).

**Each factor, what the two runs did, and what this design does**

| Factor | Iterations 3 and 4 | This design | Affects |
|---|---|---|---|
| Priority | organization field, orders rows inside a bucket and stories in the sort key; proposed changes shown, never written (PR 6.1, 6.2) | read live from the organization issue field (wave 0 and 1); sort key position 2; card proposals appear in the approval brief only | order |
| Size | card XS to XL; orders easy first; limits questions answered in the work to XS, S, M for new issues (PB 72) | the same; never a capacity (rule 12) | select, order, light profile |
| Complexity | organization field Simple, Medium, Complex; sort key (PR 6.2) | the same | order |
| Architecture change | `large` left out with everything waiting on it, never offered (P rule 14); run B also dropped it at tiers 1 and 2 | out with reason `too-large`; never offered to reach a count; an owner may add one only by an `include` ruling with the owner's quoted words | select |
| Dependencies | hard edges, greatest fixpoint (P step 6a); run B added partial, conditional, completion constraint and state-of-the-world waits (PR 8; M9) | one grammar in `refs/dependencies.md` with the kinds `hard`, `partial`, `conditional`, `after-state` and `planned-order`; closure over `hard` only; `partial` joins the lane with "only <part> waits"; `conditional` is skipped for order; `after-state` sets the start line | select, order |
| Blockers and relationships | GitHub blocked-by links written in run A, none in run B (dB 2e); overlap verdicts and xlink link types (PR 4 rows 4, 4b) | live blocked-by links (wave 1) count as `hard` and win over the card; wave 4 link types: `duplicate` (a close shown as a proposal only), `merge-scope` (same lane), `same-owner` (section 6), `conflicts` ("between people" line or same lane), `related` (note) | select, order, assign |
| Parent links | umbrella not selected; P 2c and SA 3.9.8 disagreed; `parents.tsv` went stale and let two parents in (PR 6.1) | parents read live in wave 1 every run; umbrella out unless an `umbrella-real-work` ruling (contradiction 1); a link to one's own parent is no dependency unless a `dependency` ruling says so (P step 6) | select |
| Carry-over | all 24 open Iteration 3 issues joined Iteration 4, with or without a pull request; status note and route needed (PR 6.1; M10) | every open issue whose board value is the ending iteration is in with reason `carried-over`; wave 8 stops on one with no status note, or with merged code and no route or scope line | select, handoff |
| Claimed or in progress | "not planned again", continue the claim or the pull request (PR 6.1; `ongoing-check.py`) | `ongoing.tsv` (wave 1, again in waves 10 and 11): picked up by an active configured person keeps that person and gets a Scope line naming the claim, pull request or branch; picked up by someone outside the config is out (`held-outside-team`); a leaving person's half-done work stays in with a Scope line to continue it (run B `scope-4.tsv` 313) | select, assign, handoff |
| Gates | 32 rows of hand text (dE 2.4) | card `gate`; `hold` is out; `permission`, `spend` and `removal` stay in and the gate text wins over any recommendation (PB 49) | select, handoff |
| Open questions | never gate work (P rule 15; H R16) | answered in the work; `not-now` keeps the issue out (P step 6a); with no recommended answer only XS, S and M stay in | select |
| Already elsewhere | closed, in another iteration, or in a release milestone with no iteration (dE 2.2 `excluded.tsv`) | out with `closed`, `other-iteration` or `release-milestone` | select |
| Owner minimum | "at least 50" reached by adding waiting issues (P step 6a) | rule 15 already puts those issues in; a shortfall is reported in the brief with the largest out reasons, and no rule is relaxed to meet it | report only |

**Selection rules.** `iterplan select` applies them in this order; the first rule that fires gives the row its reason from the closed vocabulary in `data/vocabulary.json` (the single source the checker and the prompts read).

| Order | Rule | Row |
|---|---|---|
| 1 | closed in the newest snapshot or live read | out `closed` (P rule 13) |
| 2 | owner ruling `exclude` or `move` | out `owner-excluded` or `moved` |
| 3 | owner ruling `include` | in `owner-added` |
| 4 | board value is another iteration that is not the ending one | out `other-iteration` |
| 5 | board value is the ending iteration and the issue is open | in `carried-over` |
| 6 | in a milestone and with no iteration value | out `release-milestone` |
| 7 | held only by a login outside the config | out `held-outside-team` |
| 8 | parent with open sub-issues and no `umbrella-real-work` ruling | out `umbrella` |
| 9 | fit `close-candidate` or `stale`, or still-relevant `already-done` | out `close-candidate` or `stale` (shown as proposals; nothing is closed) |
| 10 | gate kind `hold` | out `hold` |
| 11 | architecture `large` or fit `too-large` | out `too-large` |
| 12 | a question answered `not-now` | out `not-now` |
| 13 | a question with no recommended answer and size L or XL | out `question-too-large` |
| 14 | everything else: fit `ready`, `needs-dependency` or `needs-decision` | in `ready`, `after-dependency` or `answered-in-work` |
| 15 | repeated to a fixpoint: an in row with a `hard` dependency on an open issue that is out | out `behind-left-out` with the key it waits on |

Rows 5 and 3 come before the rules that would drop a carried-over or owner-added issue, because the owner's carry-over rule and an owner's ruling outrank a card judgment; a `hard` dependency of such a row on an issue that is out becomes an "after <key>" start line instead of a removal, and the approval brief lists it. `select` refuses to finish (exit 1) when in plus out does not equal every open in-scope issue, when a closed issue is in, or when the closure check of rule 15 changes anything on a second pass.

**Order.** `iterplan build map` fixes the order in code, from run B's `work-map.sh` (PR 6.2): inside a feature, a same-person prerequisite or merge-scope partner first, then Priority (Urgent to Low), then the number of issues it unblocks (more first), then Complexity (Simple to Complex), then Size (XS to XL), then the key. Features inside an epic follow their best story. Lanes come from a topological order of the selected set over `hard`, `partial`, `planned-order` and `merge-scope` edges; lanes run in parallel and the stories in a lane run in sequence. Order never depends on an open question (P rule 15) or on a time figure (P rule 12).

## 6. Assignment by ownership and capability

`iterplan assign` (wave 6) gives every selected story exactly one owner and writes `plan/assignment.tsv` (key, person id, rule, reason) and `plan/themes.tsv` (theme, proposed owner, basis). Every rule below was a run B split rule or a dated owner ruling (`split4.sh` rules 0, O, 1, T, W in dB 3c and dE 2.1; PR 6.3); what changes is that the data comes from the config and the rulings file instead of code and hand TSVs.

**Who may take a story.** Before any rule, a person is a candidate for a story only when all four hold:

1. `status` is `active` (a leaving or left person is never a candidate; H R63, R66).
2. They can push to the story's repository. The config's `push` list is checked live at wave 0: for the writer account by `gh api repos/<owner>/<name>` (`.permissions.push`, the read that explained Ironeye#13 on 2 Dec, dD 6), for the others by the collaborator permission endpoint `gh api repos/<owner>/<name>/collaborators/<login>/permission`. Whether the writer account may read that endpoint on every repository is UNVERIFIED; where the read fails the config value stands and the record says `push source=config`; where the live read says no push, the live value wins and the record lists the disagreement (H R47: access changes during a run).
3. Their `capabilities` cover every tag in the card's `needs` (the "host investigation", "organization owner" and "not design-shaping" rulings of dE 2.1 and H R67, now data).
4. For a `light` person, the light profile passes (below).

A story with no candidate makes `assign` exit 1 with `E-ITER-NO-OWNER` and the missing access or capability per key. The session records an `exclude` ruling with `by: session` and the assign line as its reason, and the run resumes at wave 5; the approval brief shows every session-made ruling under "settled without asking", so the owner sees each one and can grant access instead (H R47).

**Rules, first match wins**

| # | Rule | Run B form | Source |
|---|---|---|---|
| 1 | an owner `person` ruling | `person-overrides.tsv` (63 rows) | PR 5.2 |
| 2 | work already picked up by an eligible configured person stays with them (`ongoing.tsv`) | run A `person-overrides.tsv` #442; `excluded.tsv` "continue that claim" | dE 2.1, 3.3 |
| 3 | the card's `area` goes to the area owner when eligible; when not, the conflict is listed in the brief and the next rule decides | split rule 0 (ccsession, IronOps, InfraDocs, Ironeye) | P section 2 row "Owned areas"; H R9, R41, R48, R66 |
| 4 | an issue assigned on GitHub to an eligible active configured person keeps that person | split rule 1 | P step 8; P row 27 |
| 5 | a `same-owner` pair from wave 4 takes the owner of the member placed by the higher rule; when rules 1 to 4 already placed the two members with different people, nothing moves and both owners' files name the pair under "between people" | `xlink-same-owner.tsv` (25 rows) applied as overrides | dE 2.4; P step 12a ("names both and says they settle it together") |
| 6 | the theme's approved owner | rule T, `theme-owner.tsv` | H R11; P rule 14 |
| 7 | the light rule (below) | rule W, `WILLIAM_SHARE` | PB 60; H R31, R43, R63 |

**Whole themes to one person.** Rule 6 gives a whole theme to its owner (H R11; P row 25). A theme is split only by rules 1 to 5 and 7, or because its owner cannot take a story (no push or no capability); each split story names its rule in `assignment.tsv` and the brief lists every split. A story of a theme that its owner cannot take goes to the eligible person with the lowest ratio of stories held to `share`, as run B moved IronOps and InfraDocs stories to the one account that could push there (PR 6.3 row "Repository access").

**Theme owner proposals.** For each theme, `assign` proposes the eligible person who already holds the most of its stories through rules 1 to 4; with no such holder, or a tie, the person with the lowest ratio of stories held to `share`. A light person is proposed for a theme only when every story of that theme passes the light profile (run B gave William two whole themes, buckets 6 and 9; dE 2.1). The proposals are part of the plan the owner approves in wave 10; a change is a `theme-owner` ruling, after which the run resumes at wave 6.

**Capacity and split.** There is no capacity field and no balancing pass. Run A's balance rule (move the smallest issues to the person furthest below a target share, `split.sh` rule 4) is dropped, because balancing after bucketing is what split themes across people (P row 25). `share` only breaks ties in the theme proposals above. The approval brief shows, per person, the count of stories by size and the number of lanes that start now; it never shows days, hours or a weighted load (PB 61 reported "Ryan 49, Clay 39.5, Leandro 33.25" in day weights although rule 12 bans them; PR 6.3 row "Balance").

**A lighter load for newer people.** The light rule runs after rules 1 to 6 and only moves stories that rule 6 placed (never one held by rules 1 to 5). A story passes the light profile when its size is in `sizes`, it has no gate, its card `needs` is covered by the light person's capabilities (so design-shaping work stays out unless the person holds the design tag; H R67, dE 2.1 #1150), it has no unmet dependency unless `allow_dependencies`, and it is in no merge-scope or same-owner pair unless `allow_shared_scope`. It takes whole themes first, then stories of one theme together (bundles of similar work, H R63), smallest first, until the lower of `max_share_percent` of the set and `max_stories`. It stops early rather than padding: the ceiling is never a target (PB 60, "a small fourth person is not padded to a quota"). Run B held the light person at four hand-picked stories with `WILLIAM_SHARE=0` (PR 6.3); the same outcome is a `max_stories` value or `person` rulings, not a code edit.

**The leaving person.** A `leaving` or `left` person is never a candidate, and their GitHub assignment is ignored by rule 4 (`split4.sh` ignored the `IB-Lea` assignee; dB 3c). Their stories fall through rules 1 to 7 like any other, which sends them by theme to people who can push (H R63: "in bundles of similar work and only to someone who can push"); a half-done story carries a Scope line that names their pull request or branch to continue (run B `scope-4.tsv` 313, dC 6). After approval, `apply` writes one `assignee-remove` row for every open issue in every configured repository still assigned to that login (H R66, R68; 19 removals in run B, dD 6) and lists each removal the writer account cannot make, as run B could not remove one on a repository where the writer had only pull access (dD 6, 6 Dec row). `check map` fails when any story or any "between people" line names a leaving or left person as an actor.

**Rule 12 against R39 and R42 (SB open question 3).** Rule 12 stays the planning rule: no time or capacity figure selects, orders, splits or explains anything (P rule 12; H R6, R10), and `check map` fails on a reason, note or route that states a time figure as a reason, the defect of P row 23 ("used 12 days left as a reason"). R39 and R42 were said about issue 721, a separate time-estimating tool, and ask that time projections come from the team's own completed issues and include human response time (dH 3.7: "This is about issue 721"). They do not ask the planner to cut by time, so they do not conflict with rule 12 once each is held to its own job. This version shows no time figure; when an evidence-based estimator exists, the approval brief may show its projection per person as information, labelled with its source and date, and `check map` still refuses it as a reason. IronClaude already estimates hours per piece at claim time (`src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`, checked in this worktree), which is where a per-issue estimate belongs; whether that table comes from the team's own completed issues, as R39 asks, is UNVERIFIED. Q3 in section 13 holds the full item.

## 7. Scripts

**One driver, Python only.** `scripts/iterplan.py` parses the verb and calls one function per verb; the rules live in `scripts/lib/`. Python standard library only, run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb>` (the `sc-issue-protocol` form, PR 12 item 3; a workspace hook blocks bare `python`, PR 12 item 8). No bash: run B's shell defects were quoting, whitespace separators, awk comments and shared `/tmp` names (PR 7.2), and none of them can recur in this form. The installed copy is run, never a checkout's own copy (PR 12 item 3, coordinator wave 0). Replaced: the 84 scripts of both runs (PR 1 item 3).

**Rules every verb follows**

- Every verb except `intake` takes `--run <run dir>`, holds `<run>/run.lock` (pid and start time) for its run, and refuses with `E-ITER-RUN-LOCKED` (exit 4) while another live process holds it. Temporary files go to `<run>/tmp/`, never to a fixed `/tmp` name (PR 7.2: `/tmp/cardfacts.tsv`, `/tmp/cur-open.txt`).
- Every file in the run folder has exactly one writer verb, named in `refs/` and pinned by a test. This settles contradiction 9: `mapinputs.sh` emptied `questions.tsv` that `apply-xlink.sh` filled (PR 13 item 9), which cannot happen when only one verb writes the file.
- A verb that builds a worker file refuses to overwrite one a worker has started (the `prepare-xlink.sh` guard, dB 1d); run B lost four chunk reports to a re-run in the wrong mode (PR 7.2).
- Every verb prints its last line as `ITERPLAN <verb> <status> key=value ...` (one line per step, the closeout style, IC section 3 Model 2) and appends one line to `record.md`.
- **Wave end checks.** Each "Ends when" cell of the wave table in section 3 is one function `ends_<wave>()` in `lib/state.py`. The first verb of a wave runs the previous wave's function and records the wave's status, input hash and output hash in `state.json`; `status` runs all of them. A recorded input hash that no longer matches marks the wave and every later wave stale, which makes "no review starts until the last change" mechanical (PR 7.1 rank 8).

**Exit codes, the same for every verb**

| Code | Meaning | What the session does |
|---|---|---|
| 0 | done, every check passed | next step |
| 1 | a check failed or a write did not read back; one violation per line | fix the source (worker file, ruling) and rerun; never edit a generated file |
| 2 | usage, config or run-folder error | stop with the code |
| 3 | a GitHub read failed after three tries | stop with `E-ITER-GH-READ`; nothing was written |
| 4 | refused by a guard (approval, owner, lock, stale hash) | stop with the code |
| 5 | needs a person | end the message with one `DECISION NEEDED:` line (one of the four waits of section 1) |

**Library modules** (each carries one rule that a recorded defect demands)

| Module | Owns | Rule it carries |
|---|---|---|
| `lib/config.py` | load and validate the config (section 4) | pure: reads one file, runs no command |
| `lib/keys.py` | parse, format and resolve `<KEY>-<number>` | no other code splits or builds a key (section 2; the offset table typed in nine places, PR 5.4) |
| `lib/gh.py` | every GitHub call | builds `--repo <owner>/<name>` or a `repos/<owner>/<name>/...` path from the config, never the `{owner}/{repo}` form; refuses an owner outside `allowed_owners`; three tries on a read, none on a write (`apply` owns its retry); never prints a token; no Orca call; a fake transport for tests |
| `lib/state.py` | run folder, lock, hashes, `ends_<wave>()` | section 3's "Ends when" column, one function per row |
| `lib/rulings.py` | `rulings.tsv` | append-only; a correction is a new row that names the one it supersedes (the `PROCESS.md` rule, dG 6.1) |
| `lib/render.py` | every owner-facing name, time and table | an issue is always `<repository> #<number> (<one-line title>)`; times in `time_zone` with its label (H R2, R52, R68; M25) |
| `lib/branches.py` | branch role resolution | identity file of the repository first (ID; format not decided yet, UNVERIFIED), then the live default branch for the `daily` role only, then a `branch-role` ruling; every resolved name keeps its source |
| `data/vocabulary.json` | every closed value list | the one source that checkers and prompt builders both read |

**Verbs**

| Verb | Wave | Reads | Writes | Checks, refuses, exit codes |
|---|---|---|---|---|
| `intake [--config P] [--iteration "T"]` | 0 | config; `gh auth status`; per repository `gh api repos/<o>/<n>` (readable, owner, writer permissions, default branch); identity files; organization issue fields `gh api orgs/<org>/issue-fields` (P step 0, P row 1); the Project's iteration options and dates by GraphQL; milestones; each login; people's push access (section 6) | the run folder `<run_root>/<iteration slug>-<yyyymmdd-hhmm>/`, `config.lock.json`, `facts.json` (each fact with its source and read time), `state.json`, `record.md` stub | config (exit 2, `E-ITER-CONFIG-MISSING` or `-INVALID`); auth (exit 4, `E-ITER-GH-AUTH`, before any other call); owner not allowed (exit 4, `E-ITER-REPO-REFUSED`); repository unreadable (exit 3, `E-ITER-REPO-UNREADABLE`); `--iteration` title not on the board, or no later iteration by start date (exit 2, `E-ITER-NO-ITERATION`); a branch role that `lib/branches.py` cannot resolve (exit 5, `E-ITER-BRANCH-UNRESOLVED`). Without `--iteration` it takes the next iteration by start date and records it; the iteration whose dates hold today is the ending one |
| `pull [--refresh]` | 1, R | paged: open issues of every configured repository, pull requests open or merged since the ending iteration began, board items of every iteration (no `--limit` ceiling, unlike `--limit 600` in `apply-approved.sh`, dB 2b), issue field values, parent and sub-issue links, blocked-by links of every open in-scope issue | `snapshot/<stamp>/*.json`, `keys.tsv`, `issues.tsv`, `board.tsv`, `fields.tsv`, `parents.tsv`, `blocked-by.tsv`, `known.tsv` (every issue and pull request key, rebuilt each pull, P row 5) | a second count per repository must equal the snapshot, else one re-pull, then exit 1 `E-ITER-SNAPSHOT-COUNT` (PR 4 row 1: 42 issues appeared in an hour). `--refresh` never drops a carried-over or owner-added key (PB 84), writes `drift/<stamp>.md` (P section 6 step 1), moves cards of closed issues to `cards/archive-closed.md` (never deleted, step 2), makes one card batch for new issues (step 3) and the re-check stub and prompt for changed issues (step 4) |
| `carryover` | 1 (and inside `live`) | `board.tsv`, issues, pull requests | `carryover.tsv`: key, ending iteration, assignees, open pull request, merged pull request and the branch it merged into, needs status note, needs route | exit 1 when the board read is incomplete |
| `ongoing` | 1 (and inside `live`) | per open in-scope issue: assignees, `closedByPullRequestsReferences`, open and merged pull requests whose title, body or head branch names it, remote branches whose name holds `issue-<number>` | `ongoing.tsv`: key, state, assignees, closing and naming pull requests, branches, `picked-up` or `none`, evidence | rows equal open in-scope issues and every row has the fixed column count (the `ongoing-check.py` assertion, dD 4). Remote branch names replace run B's read of local worktrees on one machine (dD 4); a worktree whose branch was never pushed is not seen, and the record says so |
| `prepare` | 2 | `issues.tsv`, snapshot, config | `inputs/<KEY>.md` (body, comments cut at 2,000 characters, P step 2), `manifest.tsv`, batches of at most 14 by repository and subject, card stubs with machine data, prompts from `prompt-card.md` with the vocabulary, capability tags and areas pasted | inputs equal manifest rows; unfilled markers equal issues times judgment fields; no `@@` token left (P step 2); exit 1 |
| `prepare merge` | 3 | cards | `plan/buckets.md` stub (themes and a Dependencies section), `prompts/merge.md` | refuses a started file |
| `prepare qa --target plan\|handoffs\|refresh\|links` | 4, 9, R | plan and handoff hashes, `qa-checks/<target>.txt`, earlier rounds | `qa/<target>-r<n>.md` stub holding the hashes under review, `prompts/qa-<target>-r<n>.md` | a fourth round of one target without a `review-extra` ruling is exit 5 `E-ITER-REVIEW-CAP` with the open blocking findings listed (section 9) |
| `check cards` | 2, R | card files, manifest, `known.tsv`, config | violation lines `file key: message` | the nine checks of `check-cards.sh` (dD 4) on the extended fields; `<KEY>-<number>` form (run B needed `normalize-cards.sh` for bare keys, PR 4 row 3); `area` and `needs` from the config; a title holding an area's `title_words` with a different card `area` (dE 3.3, #926); a `gate`-kind question with a recommended answer (PB 51); exit 1 |
| `check buckets` | 3 | `plan/buckets.md`, cards, `parents.tsv` | violation lines | the seven checks of `check-buckets.sh` (dD 4); every dependency line parses in the grammar of `refs/dependencies.md`; no cycle among `hard` edges; prerequisites outside the set listed apart (M9); exit 1 `E-ITER-CYCLE` on a cycle |
| `pairs [--new]` | 4, R | cards, `inputs/`, `plan/buckets.md`, `keys.tsv` | `plan/pairs.tsv`, `plan/links/slices.tsv`, report stubs `plan/links/links-<nn>.md` (ISSUE and PAIR blocks), prompts | every pair a card declares and every explicit reference, plus the run B score (shared path 3, identifier 2, title word 1, reference 5) at a threshold of 6 (`xlink-pairs.sh`, dB 1d); slices of whole themes of at most 24 issues; `--new` builds blocks only for new issues (`prepare-xlink-new.sh`); refuses a started report |
| `check links` | 4 | link reports, `keys.tsv`, cards | violation lines | the `check-xlink.sh` checks (dD 4: link types `needs`, `blocks`, `merge-scope`, `settle-together`, `conflicts`, `duplicate`, `related`, `none`; adjustments only `none`, `confirmed:`, `add-dependency <A> needs <B> hard\|partial:`, `add-overlap <A> <B> merge-scope\|link-only:`, `same-owner <A> <B>:`; keys known) plus the authority check: no adjustment or decision decides a gate (M7); exit 1 |
| `apply links [--dry-run]` | 4 | checked link reports, cards' `open-questions` | `plan/link-dependencies.tsv`, `plan/overlaps.tsv`, `plan/same-owner.tsv`, `plan/questions.tsv`, `plan/connected.tsv`; nothing on GitHub. The dependency graph every later verb uses is computed in code as the union of the merge worker's Dependencies section, `plan/link-dependencies.tsv`, live blocked-by links and `dependency` rulings, so no file is appended to by a second writer (run B's `deps-sync.sh` appended after the Notes heading, dB 1e) | idempotent; `ends_4` reruns it with `--dry-run` and requires zero changed files (`check-workmap.py` check 12, dD 4) |
| `select` | 5 | cards, `plan/*`, `carryover.tsv`, `ongoing.tsv`, `board.tsv`, newest `live/`, rulings | `plan/selection.tsv`: key, in or out, reason, detail, fit, size, priority, theme, title | section 5 rules; in plus out equals every open in-scope issue; no closed issue in; a second closure pass changes nothing; exit 1 |
| `assign` | 6 | `plan/selection.tsv`, cards, config, live push facts, `ongoing.tsv`, `plan/same-owner.tsv`, rulings | `plan/assignment.tsv`, `plan/themes.tsv` | section 6; exit 1 `E-ITER-NO-OWNER` per story with no candidate |
| `build map` | 7 | selection, assignment, themes, dependencies, overlaps, questions, connected, gates, rulings | `plan/map.json` (the one data source of every later file), `plan/map.md`, `plan/lanes.tsv`, `overview/<person id>.md` | lanes by topological order of the selected set; exit 1 `E-ITER-CYCLE`, or when a lane runs a prerequisite after its dependent (`work-map.sh` 106 to 110, dB 1g) |
| `check map` | 7 | `plan/map.json`, `plan/map.md`, overviews, plan files, live reads | numbered PASS or FAIL lines | the producer self-check listed below; exit 1 |
| `build handoffs` | 8 | `plan/map.json`, rulings, the published copy of the handoff folder on the `pr_role` branch (read only), the claim route table at `~/.claude/skills/sc-issue-protocol/refs/chains.md`, else `.claude/skills/sc-issue-protocol/refs/chains.md` (IC R5; P step 12b: "never written from memory") | `handoff/` (README, epics, features, stories, `map.json`), draft `messages/<person id>.md` | the generator self-check of `epic-files4.py` (dB 1g): a carried-over story needs a status note, a story with no code change needs a route, a story with an open pull request needs a Scope line. It stops with exit 1 `E-ITER-ROUTE-MISSING` listing the keys and never writes that text itself; the session records `route`, `scope` or `note` rulings and reruns |
| `check handoffs` | 8 | `handoff/`, `plan/map.json`, rulings, `data/witnesses/` | PASS or FAIL lines | listed below; then the same assertions on every kept negative witness, and a witness that passes is exit 1 (a checker that passes a known bad tree is broken; P section 9) |
| `ruling add --kind K --key KEY [--value V] --reason R --source S [--by ID]`, `ruling list` | any | `rulings.tsv`, config, live facts for validation | one appended row: id, time, kind, key, value, reason, source, by, supersedes | the kind table below; exit 2 on a bad kind or a missing reason or source; exit 4 when an approver-only kind lacks the approver's quoted words |
| `ruling approve --words W --at T --by ID [--source S]` | 10 | `approval-brief.md`, current plan hash, `state.json` | one approval row in `rulings.tsv` with the plan hash | exit 4: `--by` is not the approver (`E-ITER-NOT-APPROVER`), empty words, the plan hash differs from the brief's (`E-ITER-APPROVAL-STALE`), or wave 9 has not ended (`E-ITER-REVIEW-STALE`) |
| `live` | 10, 11 | every selected key and every key listed in the brief: state, assignees, board value, milestone, `updatedAt`, naming and closing pull requests, open blockers; issues opened since the snapshot; `carryover` and `ongoing` again | `live/<stamp>.tsv` and `.md` | exit 0 when nothing changes the plan; exit 1 with the drift listed (a listed issue closed, newly picked up, a new open blocker, a new issue), and the session resumes at the first stale wave, because the newest live file is an input of wave 5 (P rule 13) |
| `brief` | 10 | map, selection, assignment, themes, rulings, newest `live/`, QA reports, apply plan (dry) | `approval-brief.md` | exit 4 `E-ITER-REVIEW-STALE` unless wave 9 ended; exit 4 unless a `live` read is newer than the last build; otherwise exit 5 (the approval wait) |
| `apply [--approved ID]` | 11 | `plan/map.json`, assignment, rulings, the approval row, live board and issues | `apply-plan.tsv`, `apply-dry.md` (dry run), `apply-log.md` (append-only; header with UTC time, approval id and the approver's words), `restricted-writes.md` | listed below; exit 0, 1 or 4 |
| `publish-prep` | 12 | `handoff/`, `record.md`, apply results | `publish/<handoff folder>/` (the reviewed tree plus `RECORD.md`, the record without raw facts), `publish-brief.md`, final `messages/<person id>.md` | refuses (exit 4) when the tree's hash differs from the hash the wave 9 PASS and the approval recorded; otherwise exit 5 (who publishes) |
| `status [--final]` | `--status`, `--resume`, 13 | `state.json`, every `ends_<wave>()`, live board values of approved keys, restricted rows, the handoff folder on the `read_role` branch | `status/<stamp>.md` from `status.md`; with `--final` the record's first line flips to `Status: complete` only when every wave ended, and `result.md` is written and printed | prints `NEXT wave=<n> reason=unfinished\|stale:<input>` for `--resume`; read-only on GitHub; exit 0 |
| `prs` | R | every pull request key a card names | `prs.tsv`: key, state, merged time, base branch; card keys whose text disagrees, for the re-check worker | P section 6 step 5 (a pull request described as open had merged ten hours earlier, into a branch that was not the default, P row 16); exit 0 or 3 |

**`check map`, the producer self-check** (run B's 20 checks of `check-workmap.py`, dD 4, without their team literals, plus the defect classes of PR 7.1 that no script covered). Each reviewer finding that a script could have found becomes a new numbered check before the next build (PB 55, 59 to 69; M14).

1. Selected keys equal map stories equal assignment rows. 2. Every story is open now and in no other iteration; issues opened since the pull and not planned are listed. 3. `map.md` equals `map.json` (story id, link, start line, lane, gate). 4. Every in-set prerequisite is in the same lane before its dependent (`conditional` skipped). 5. "Start now" only for the first of a lane with no open prerequisite; `after-state` rows say "after ...". 6. No text makes anyone but the story owner the actor of a verb. 7. After an owner change since the last build, the old owner's name appears in the moved story only on a "between people" line (PB 53). 8. Every key a links report names survives in its story (a normaliser lost 28 references, PR 7.1 rank 4). 9. Every gate is shown; no gate sits outside the plan. 10. No recommendation contradicts its gate or start line. 11. Owner statements ("same owner", "different owners", "<name>'s") are true. 12. GitHub assignees equal the plan or are an apply row. 13. No leaving person owns a story; every owner can push to the story's repository and holds its `needs`. 14. Area stories belong to the area owner unless a ruling says otherwise. 15. `apply links` changes nothing on a second run. 16. Overview counts equal recomputed counts. 17. No note is cut off; every story has repository, number and link. 18. No em or en dash in owner-facing files. 19. No bare issue number in owner-facing text (H R52). 20. Every time is in `time_zone` and labelled. 21. No time figure as a reason (P row 23). 22. No branch name in a story outside its generated Branches line.

**`check handoffs`** (the nine assertions of `check-handoff-regressions.py`, dD 4 a to i, and the checks of `check-epic-files.sh`, dD 4, made general): a hard prerequisite is in the story's launch checks; a partial one is only on its "Partial-scope prerequisites" line; the lane predecessor is in the launch checks unless partial; the phrases "For a simple bug there is no plan" and "if `next-steps.md` differs, follow `next-steps.md`" are absent; "brainstorm and design remain mandatory" and "The planning step" are present (M17); every epic file holds the blocker preflight before any worktree, the `dependencies/blocked_by` query and "an unreadable blocker query stays pending"; story records equal story files equal map stories; one epic file per person with stories (not a fixed count: run B's checker expected exactly 3, dB 3c); every relative link resolves; decided answers equal their rulings word for word; every `gh` command in the text names `--repo`; message links resolve. `data/witnesses/` keeps three small trees, one per Iteration 4 defect that Codex and Augment found (PR 11 rows "Gate and start-check logic wrong" and "Route precedence"), each of which must fail.

**`apply`, row by row.** `apply-plan.tsv` has one row per write: `board-add`, `iteration`, `assignee-add`, `assignee-remove` (leaving people only, section 6) and, if Q7's recommendation stands, `blocked-by` (a `hard` dependency between two approved stories). Each row names its requirement (Project write, or push or triage on the repository) and is `restricted` when the live permissions of the writer account lack it. Without `--approved` it is a dry run: it reads every current value and writes `would` lines only. With `--approved <id>` it refuses (exit 4) unless that approval exists and its plan hash equals the current one, runs `live` first and skips and lists any issue that closed, then for each row: reads the current value, writes only when it differs, retries once, reads it back. An assignee counts only when the login is in the response and in the read-back (`apply-iter4.sh` line 60, dB 2b). A mismatch is a failure in the exit code; `apply-approved.sh` and `apply-iter4.sh` logged mismatches and still exited 0 (dB 2c). After the rows, the count of approved keys whose board value is the target iteration must equal the approved count per iteration (M32). A second run writes nothing and reads back the same (dD 6, "Repeat-safety"). It never writes Priority, a milestone, a label, a comment, a body or a state.

**Rulings** (`lib/rulings.py`; they replace the 16 hand-written override files, PR 5.2). The session records each one; "approver" means the row must carry the approver's quoted words as its source and the approver's id as `by`.

| Kind | Recorded with | Effect | Replaces |
|---|---|---|---|
| `include`, `exclude` | approver; `exclude` also `session` with a script line as the reason | select rules 2 and 3 | `in-set-additions.tsv`, `excluded.tsv` |
| `move` | approver, with `--to-iteration` (a board title read live) or `--to-person` | out `moved`; `apply` sets that issue's Iteration to the named board value; `build handoffs` writes an addendum (section 10) | one-off apply scripts, `addendum-files.py` (M11) |
| `person` | approver, or session citing a review finding id | assign rule 1; refused when the person is not a candidate (section 6) | `person-overrides.tsv` |
| `theme-owner` | approver | assign rule 6 | `theme-owner.tsv` |
| `umbrella-real-work` | approver, or session citing a finding | select rule 8 does not fire | `umbrella-exempt.tsv` |
| `dependency` | session citing a card, a link report or a finding | adds or removes one edge | `dependency-overrides.tsv` |
| `gate` | approver, or session citing the issue's own text | sets the gate kind and text | `gates.tsv` |
| `route`, `scope`, `note`, `start`, `goal` | session (`goal` is keyed by epic and shown in the approval brief) | text the generator cannot know; `build handoffs` stops when an epic has no goal, as it stops on a missing route | `route-overrides-4.tsv`, `scope-4.tsv`, `progress-notes.tsv`, `start-waits.tsv`, `epics.tsv` goals |
| `answer` | approver, or the issue owner's words quoted from the issue | a decided answer, word for word in the story | hand edits of decided answers (dG 6.2, `ccc5fffd7`) |
| `card` | session citing a review finding | one card field, old and new value | `card-set.sh`, `cards/corrections.md` |
| `branch-role` | approver | resolves one role of one repository for this run | none (the wave 0 wait) |
| `review-extra` | approver | allows one review beyond the cap of one target | PB 55 (fourth review on 27 Nov) |
| approval (`ruling approve`) | approver | wave 10 | the chat-only approvals of both runs (dD 5) |

**Workers.** The session starts workers with the Task tool only (section 1): `rf-analyst` for cards, the merge, the link slices and the re-check (four prompt templates), and `rf-qa` for the link synthesis review and the plan, handoff and refresh reviews (one prompt template with a check list per target). No Agent call overrides the model. All independent workers of a wave start in one message. A worker's file is accepted when its checker passes and the file has been quiet for 90 seconds, never on its return message (P section 9). A worker that returns with unfilled markers or a failing checker is replaced once on the same stub, which resumes from the markers still unfilled (P section 9, failure handling); a second failure records the blocker and stops the wave with `E-ITER-WORKER-STALLED`. No timed nudge ladder is kept: both ladders (P section 9 and SA lines 160 to 161) were built on a Monitor loop and message nudges, and this skill's tool list holds neither (contradiction 3).

## 8. Templates

**Markers** (run A and B syntax, dC 1): `@@NAME@@` is filled by a script before a worker starts; `{{RF_PLACEHOLDER:name}}` is filled by a worker or the session with Edit; `{{NAME}}` is filled by the handoff generator. A template never holds its own marker outside a field (P row 4). Every template for a file that a worker or the session fills starts with `Status: incomplete`, is copied as a stub and filled in place, and flips to `complete` last (IC R19). The handoff templates (`epic.md`, `feature.md`, `story.md`, `readme.md`) are filled whole by one verb in one pass, carry no Status line, and are the only exemption the protocol test allows. Only `readme.md` and `record.md` carry a build time; every other generated file carries the run id only, so a one-rule rebuild no longer touches every file (63 and 169 changed files for one and three rule edits, PR 11 row "Churn").

| Template | Wave | Output | Filled by | Checker |
|---|---|---|---|---|
| `record.md` | 0 to 13 | `record.md`: run facts (config hash, writer account, the session's model per Q11, target and ending iteration), one line per wave and verb, rulings rendered, approvals word for word, apply results, failures with the rule each produced (P rule 11), open items (P section 10, "put every open question in a file") | driver lines; the session adds failure rows | `status --final` (`ends_13`): every wave has its line, every failure row names its rule, the first line flips last |
| `card-file.md` | 2, R | `cards/batch-<nn>.md`, one block per issue: machine data (`@@`), 21 judgment fields (section 5) | `prepare`, then a worker | `check cards` |
| `prompt-card.md` | 2 | `prompts/card-<nn>.md`: role and boundary, read first, what you cover, steps, output, rules, heartbeat, return (the run B skeleton, dC 2); "fill the first card before reading further"; the vocabulary, capability tags and areas pasted from their one source | `prepare` | `prepare` refuses a prompt with an `@@` left |
| `buckets.md` | 3 | `plan/buckets.md`: themes with ranked rows, then a Dependencies section in the grammar of `refs/dependencies.md` | `prepare merge`, then the merge worker | `check buckets` |
| `prompt-merge.md` | 3 | `prompts/merge.md` (adds "a theme is a category of work, not a repository", dC 1) | `prepare merge` | no `@@` left |
| `links-report.md` | 4, R | `plan/links/links-<nn>.md`: one ISSUE block per issue, one PAIR block per candidate pair, the exact Formats block of run B's `XLINK-PROMPT-TEMPLATE` (dC 1) | `pairs`, then a worker | `check links` |
| `prompt-links.md` | 4, R | `prompts/links-<nn>.md`, with the "why this check exists" paragraph (dC 1) and the authority rule (M7) | `pairs` | no `@@` left |
| `qa-report.md` | 4, 9, R | `qa/<target>-r<n>.md`: verdict PASS or FAIL only, the hashes under review, what was checked, one row per check, findings graded blocking (decision, missing, safety) or minor, follow-up candidates | `prepare qa`, then a reviewer | `ends_4` and `ends_9`: a valid verdict, every check row filled, the recorded hashes equal the current ones, every blocking finding cites evidence, a zero-finding report says what it checked |
| `prompt-qa.md` and `qa-checks/links.txt`, `plan.txt`, `handoffs.txt`, `refresh.txt` | 4, 9, R | `prompts/qa-<target>-r<n>.md` with "You did not produce the work you review" and "recompute it yourself" (dC 3) | `prepare qa` | no `@@` left; the protocol test refuses a check line that holds a key, a count or a name, because run B's four run-specific retests could not be reused (dC 3) |
| `prompt-recheck.md` | R | `prompts/recheck-<stamp>.md` (P section 6 step 4) | `pull --refresh` | no `@@` left |
| `recheck-log.md` | R | `cards/recheck-<stamp>.md`: one block per changed field with key, field, old value, new value, evidence and time in `time_zone` | `pull --refresh`, then the re-check worker | `check cards`: every changed card has a block and every block's new value is valid |
| `drift.md` | R | `drift/<stamp>.md`: closed, opened, edited since, changed Priority or Complexity, changed board value or milestone, changed default branch (P section 6 step 1) | `pull --refresh` | rows recount from the two snapshots |
| `overview.md` | 7 | `overview/<person id>.md`: table Epic, Feature (category), Story, Issue, What, Size, Starts (H R64), counts by size and lanes that start now | `build map` | `check map` check 16 |
| `epic.md` | 8 | `handoff/epics/<epic id>-<person id>.md`: kickoff prompt, what the owner approves by starting it, goal, how the lead runs it (blocker preflight before any worktree), lanes, between people, stories in order with links | `build handoffs` | `check handoffs` |
| `feature.md` | 8 | `handoff/features/<epic id>.md` (index) and `<epic id>-<feature id>.md`, with run B's sentence that a feature index never overrides its story files (dC 5.2) | `build handoffs` | `check handoffs` (links resolve) |
| `story.md` | 8 | `handoff/stories/<KEY>-<number>.md`, one naming rule for every repository (run B used `<number>.md` for one repository and `<repo>-<number>.md` for the rest, dC 5.1). Sections: this story (repository, a Branches line with role, resolved name and its source, epic and feature, size, lane, start when); start checks (launch checks, "Partial-scope prerequisites", the blocker query); gate, which overrides anything below; decided for this work; take into account; between people; scope; expected route; your steps; when you finish or stop (the three-line result contract, dC 2); notes added after publication | `build handoffs` | `check handoffs` |
| `readme.md` | 8 | `handoff/README.md`: how each owner starts, from the `read_role` branch after publication; owner table; what is in the folder; not automatic yet | `build handoffs` | `check handoffs` |
| `message.md` | 8, 12 | `messages/<person id>.md`, ready to paste (dC 7 pattern): opening with the iteration and its board dates, your part (goal, stories, lanes that start now), how to start (the README link on the `read_role` branch), what needs you along the way (gates that name you, between-people pairs, restricted writes you must make), links | `build handoffs` (draft), `publish-prep` (final, with apply results) | `check handoffs` (links, no bare number, time zone); `publish-prep` (its restricted rows equal `restricted-writes.md`) |
| `restricted-writes.md` | 8, 11 | `handoff/restricted-writes.md` (the planned rows, by `build handoffs`) and the run folder's `restricted-writes.md` (the final rows, by `apply`): why these remain, one row per write with the person whose access can make it, scope "board and assignment updates only" (run B `BOARD-ACTIONS-TEMPLATE-4`, dC 1) | two verbs, two different files | `apply`: rows equal the restricted apply rows |
| `approval-brief.md` | 10 | `approval-brief.md`: first line the plan hash and the session's model; what yes does (every write by kind and repository, restricted rows, removals, blocked-by links); per-person tables; theme owners as proposed; settled without asking (every session ruling); decisions that need the owner, each with what it is, why, the recommendation and one line per answer (P step 12; H R15); left out by reason with counts; known defects (review mediums); a minimum shortfall, if any; review rounds and verdict. The shape is run B's `546-approval-brief.md` (PR 5.3; PR 9 M24: "what yes does, decisions with Yes and No lines, settled without asking, defects in the plan"; dC 8 item 7) | `brief` | `brief` recomputes every number from the plan files and refuses a decision without answer lines or a bare issue number |
| `publish-brief.md` | 12 | `publish-brief.md`: the handoff folder, the target branch role and resolved name, the exact `/sc:pr-submit --monitor 3` line (H R58), "merge only after the monitor reports every review comment handled" (PR 11 row "Process escape"), the read point, the repositories whose story text the folder carries, and one line per answer to "who publishes" | `publish-prep` | `publish-prep`: the tree hash equals the approved hash |
| `status.md` | `--status`, 13 | `status/<stamp>.md`: read time; per story state, pull request and ongoing work; board values against the approved list; restricted rows done or not; handoff present on the `read_role` branch or not; a "waiting on a person" table (item, what it is, what is needed, from whom, last word; the run B `waiting-on-ryan-20261203.md` shape, dC 7) | `status` | `status`: rows equal approved stories; a new file per call, named by its read time (contradiction 11) |
| `result.md` | 13, any stop | the printed result block (section 12) | `status --final`, or the session at a stop | `tests/skills/test_iteration_plan_return_contract.py` |

Three templates serve paths the wave table of section 3 does not show in its Template column: `drift.md` and `recheck-log.md` belong to wave R, and `status.md` to `--status`.

**What is repeated in every story file and what is not (M33).** Run B pasted the 14-step workflow into every epic and again into every story, 1.67 MB for 129 stories (dC 8 item 15). A story file here holds only what differs per story: its facts, start checks, gate, decided answers, scope and route, and its steps for its own case (new work, continuing a pull request, no-code route), generated per case. The general claim, plan, implement, pull request and closeout steps live once in the claim skill's own `next-steps.md`, which the Expected route binds (route rows read from `chains.md`), and once in the epic file for the lead. The rule that every instruction an agent needs is in its own story file (P step 12a lesson) still holds: the case steps are in the story, including the continue-on-a-pull-request path that run A's third review found missing (P step 12a review record).

**Owner-facing style (M25).** Every owner-facing template is rendered through `lib/render.py`: an issue is never a bare number (H R52), every time is in `time_zone` with its label (H R2), the per-person tables use epic, feature (category) and story (H R64), and every question says what, why, the recommendation and one line per answer (H R15). `check map` checks 18 to 20 and `check handoffs` enforce it.

## 9. Gates

Three kinds of gate, and who may pass each, are fixed: a **script gate** passes only on the verb's exit 0 (the session never edits a generated file to make a checker pass; it fixes the worker file or records a ruling and rebuilds); a **review gate** passes only on a verdict written by a fresh `rf-qa` that did not produce the work (P rule 6; P section 3); a **person gate** passes only on the approver's own words, or on the named person's answer at a wait. A worker's "done", an idle notice or another agent's message passes nothing (P section 9).

| # | Gate | Wave | Passes when | Who may pass it | On failure |
|---|---|---|---|---|---|
| G1 | Config, access and branch roles | 0 | `intake` exit 0 | script; an unresolved branch role only by a `branch-role` ruling from the approver | stop with the code; exit 5 is the branch-role wait |
| G2 | Cards | 2, R | `check cards` exit 0 and the file quiet for 90 seconds | script | the worker fixes, or is replaced once on the same stub (section 7, Workers) |
| G3 | Themes and dependencies | 3 | `check buckets` exit 0 | script | the merge worker fixes |
| G4 | Links and repeat safety | 4 | `check links` exit 0 and `apply links --dry-run` changes no file | script | the link worker fixes |
| G5 | Link synthesis review | 4 | an `rf-qa` PASS on `qa-checks/links.txt` whose recorded hashes equal the current plan files | a fresh reviewer | rulings and a rebuild; the cap rule of G10. Run B's synthesis reviewer found 8 blocking contradictions after 24 link reports (PR 4 row 4b) |
| G6 | Selection accounting | 5 | `select` exit 0 | script | fix the input that broke the count |
| G7 | Owner per story | 6 | `assign` exit 0 | script | `E-ITER-NO-OWNER`: a session `exclude` ruling, shown to the owner in the brief |
| G8 | Producer self-check | 7 | every numbered check of `check map` passes, before any review starts | script ("a reviewer should find nothing a script can find", `check-workmap.py` header, dD 4) | fix at the source; a person change triggers checks 6 and 7 (PB 53) |
| G9 | Handoff regression | 8 | `check handoffs` passes on the new tree and every kept witness fails | script | fix the generator or a ruling, never a generated copy (the PR 1222 lesson: "source generation repaired rather than isolated copies", PR 11) |
| G10 | Independent review | 9 | a PASS on `qa-checks/plan.txt` and `qa-checks/handoffs.txt` whose recorded hashes equal the current plan and handoff hashes | a fresh reviewer per round, with live GitHub reads | at most 2 fix cycles (3 reviews) per loop; then the cap rule below |
| G11 | Live check | 10, 11 | `live` exit 0 right before `brief`, and again inside `apply --approved` before the first write | script | drift sends the run back to the first stale wave; a listed issue that closed is never shown or written (P rule 13) |
| G12 | Owner approval | 10 | `ruling approve` records the approver's words verbatim, the time and the plan hash | the approver only; a coordinator may relay the approver's words with their source (section 1 row "Who may run it"); the session never approves | changes in the owner's answer become rulings and the run resumes at the first stale wave |
| G13 | Board write read-back | 11 | `apply --approved` exit 0: every writable row written or unchanged and read back, counts per iteration equal the approved list | script | failed rows listed with the reason; a rerun is safe; restricted rows go to `restricted-writes.md` for the person who can write them |
| G14 | Publication | 12 | the person names who publishes; the tree's hash equals the reviewed and approved hash | the approver or the publisher they name; the skill commits, pushes, opens and merges nothing | the pull request goes through `/sc:pr-submit --monitor 3` (H R58), and a person merges only after the monitor reports every review comment handled |

**The review loop (G5 and G10).** A loop is one target (links, plan with handoffs, or a refresh) opened by one cause (the first build, a refresh, or the owner's rulings at wave 10); run B ran refresh reviews as their own loops (M19). Each round is a fresh `rf-qa` that reads the plan files, the handoff tree and GitHub live, recomputes instead of restating, and edits nothing under review. A finding is blocking only when correcting it changes a named decision, a required item is missing, or a safety boundary breaks (the run B QA report header, dC 3); minor findings are recorded and never start a fix cycle. Fixes are rulings or worker-file corrections followed by a rebuild, never edits of a generated file (P step 10: correct the card, rebuild, run a fresh reviewer).

**No change after a PASS is exempt.** A PASS names the hashes it reviewed. Any later change to the plan or the handoff tree, however small, makes the PASS stale (`ends_9`), so `brief` and `ruling approve` refuse until a new round passes. Run B fixed minors after a PASS and checked them only with `check-workmap.py`, "not independently reviewed" (dD 8, 28 Nov, 1 Dec and 2 Dec); this design does not allow that (M19: "which changes are exempt from a review (none by default)").

**At the cap.** After the third review of a loop with blocking findings still open, `prepare qa` refuses a fourth round (exit 5, `E-ITER-REVIEW-CAP`). The gate is not passed. The open blocking findings head the approval brief, and the session ends its message with a `DECISION NEEDED:` line whose answers are: one more review (the approver records a `review-extra` ruling; run B's fourth review on 27 Nov was authorised this way, dD 8), or approval that names the open findings in the approver's own words (run A's work map and work files ended at the cap and "the decision on accepting the fixes goes to Clay", dD 8). No one else can lift the cap (P rule 6, "then escalate to the owner").

**Approval is bound to what was reviewed.** `ruling approve` stores the plan hash over `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv`, `plan/map.json`, the handoff tree and `apply-plan.tsv`. `apply --approved` and `publish-prep` refuse when the current hash differs (`E-ITER-APPROVAL-STALE`), so a change after the owner's yes always returns to the owner. Run B's 2 Dec board write was "Not reviewed independently" and its 7 Dec authority was a paraphrase (dD 5; PR 13 item 12); both are refused here.

## 10. Outputs

Outputs land in four places: the run folder (private, written by the driver and the workers), the Project board and the issues (written by `apply` only after approval), the handoff repository (written by a person's pull request, never by the skill), and the people themselves (messages a person pastes). Nothing else is written anywhere.

**The run folder** `<run_root>/<iteration slug>-<yyyymmdd-hhmm>/`. It sits outside every checkout because raw snapshots hold the bodies of every configured repository, whose readers differ (in run B the light person could not read one of the repositories, PR 6.3), because it is large (run B kept 975 snapshot files, sources list section 2), and because an installed skill runs in other projects (PR 12 item 7). Nothing in it is deleted by the skill.

| Path | Holds | Writer |
|---|---|---|
| `state.json`, `run.lock`, `config.lock.json`, `facts.json` | wave status and hashes, the lock, the frozen config, every fact read at wave 0 with its source | `intake`, `lib/state.py` |
| `record.md` | the run record (replaces `PROCESS.md`) | the driver, plus the session's failure rows |
| `snapshot/<stamp>/`, `keys.tsv`, `issues.tsv`, `board.tsv`, `fields.tsv`, `parents.tsv`, `blocked-by.tsv`, `known.tsv`, `prs.tsv` | the snapshots and the tables built from them; every TSV has a header row (run B's had none, dC 6) | `pull`, `prs` |
| `carryover.tsv`, `ongoing.tsv`, `live/<stamp>.*` | state of work | `carryover`, `ongoing`, `live` |
| `inputs/`, `manifest.tsv`, `batches/`, `cards/`, `prompts/`, `heartbeats/` | worker inputs, the cards, the filled prompts | `prepare`, `pairs`, `prepare qa`, workers |
| `plan/` | `buckets.md`, `links/`, `link-dependencies.tsv`, `overlaps.tsv`, `same-owner.tsv`, `questions.tsv`, `connected.tsv`, `selection.tsv`, `assignment.tsv`, `themes.tsv`, `map.json`, `map.md`, `lanes.tsv` | one verb per file (section 7) |
| `rulings.tsv` | every ruling and approval, append-only | `ruling` |
| `overview/<person id>.md`, `approval-brief.md` | what the owner reads before approving | `build map`, `brief` |
| `handoff/`, `handoff.prev/` | the generated tree, and the tree of the previous build (for the hand-edit check below) | `build handoffs` |
| `qa/` | every review report, kept after a later PASS | `prepare qa`, reviewers |
| `apply-plan.tsv`, `apply-dry.md`, `apply-log.md`, `restricted-writes.md` | what yes writes, the dry run, the append-only write and read-back log, the writes left for someone else | `apply` |
| `publish/`, `publish-brief.md`, `messages/<person id>.md` | what a person publishes and pastes | `publish-prep` |
| `drift/`, `status/`, `tmp/` | refresh reports, status reports, the run's own temporary files | `pull --refresh`, `status`, any verb |

**Board writes and read-back.** Only `apply --approved <id>` writes to GitHub, and only the row kinds of section 7: add the issue to the Project, set its Iteration, add the planned assignee, remove a leaving person's assignee, and (per Q7) add a blocked-by link for a `hard` dependency between two approved stories. Proof is three files: `apply-dry.md` (the dry run, read before the live run, as run B's final QA did, dD 6), `apply-log.md` (one header per run with the UTC time, the approval id and the approver's words, one line per write and one per read-back, `READBACK <repository> #<number> OK|MISMATCH|SKIPPED` in run B's format, dD 6) and `restricted-writes.md` (each write the writer account could not make, with the person whose access can). The record gets one line with the counts (planned, written, unchanged, restricted, failed). Run B's 7 December apply is the model: 129 planned, 117 read back, 12 restricted and left for one account (dD 6).

**The published handoff.** `publish-prep` puts the reviewed tree into `publish/<handoff folder>/`: `README.md`, `epics/`, `features/`, `stories/`, one `map.json` (run B published `stories.json` and `work-map.json`, two copies of the same facts, dC 5.1), `restricted-writes.md` and `RECORD.md` (the record without raw facts, quotes or snapshots). A person publishes it with a pull request to the handoff repository's `pr_role` branch through `/sc:pr-submit --monitor 3`, and merges only after the monitor has handled every review comment: pull request 1221 was merged with four review comments open, and Codex and Augment had found three instruction conflicts the run's own reviews missed (PR 11 rows "Process escape" and "Route precedence"). Owners start from the `read_role` branch, which may need a promotion first (M21; H R23; PR 7.3 item 5, "we cannot start if it is not on master"); `iterplan status` reports whether the folder is present there, so no message claims the handoff is readable before it is (run B's links on the release branch still returned 404 on 7 Dec, PR 4 row 13a). Each story's own base branch is its repository's `daily` role, resolved and shown with its source on the story's Branches line; the read point and the base are separate (dG 2.5 items 1 and 2). The publish brief lists every repository whose story text the folder carries, so the person can confirm the handoff repository's readers may see it (UNVERIFIED: no source checked whether every reader of the handoff repository could read each story's repository).

**How hand edits survive a rebuild (SB open question 9).** Run B's generated files said "Do not edit by hand", and people edited them anyway: an epic's decided answers were rewritten, and two stories had decisions appended by their own implementing pull requests (dG 6.2); a rebuild would have lost all three. The design accepts that people edit and makes the rebuild keep it:

1. Every generated file starts with one line: "Generated by `/sc:iteration-plan` run <run id>. Change it by a ruling and a rebuild; text under 'Notes added after publication' is kept by every rebuild." Every story file ends with that section, and the story steps tell agents to append decisions only there.
2. When `build handoffs` runs after a publication, it reads the published copy of each file from the `pr_role` branch (read only) and compares it with the same file in `handoff.prev/`. The notes section is copied into the new file verbatim.
3. A difference outside the notes section is a hand edit. The generator keeps it, copying the published lines into the new file's notes section under "Edited by hand after publication, kept by rebuild <n>", and lists the file in `record.md` and in the next review's check list. When a kept edit changes a decided answer, a route or a gate, the session records the matching `answer`, `route` or `gate` ruling, so the next build places the text in its proper section and the kept copy drops out because it now matches. No edit is lost and none silently overrides the plan.

**Moves into another iteration (M11).** A `move` ruling with `--to-iteration` takes the issue out of this plan (`moved`), adds an `iteration` row with that board value to the apply plan (written and read back after approval like any other row), and makes `build handoffs` write an addendum into that iteration's folder, `<that folder>/addenda/<run id>/` (its own README, one epic file per affected person, the story files), from the same templates. The other iteration's published files are not rebuilt. This is run A's practice (addenda E2B, E4B and E1B by three one-off scripts, PR 4 row 12e and dG 5.2 F) done by the one generator.

**Messages.** One file per person in `messages/`, built from `message.md`, ready to paste, finalized with the apply results by `publish-prep`. The skill sends nothing; a person pastes them (run A kept them as files, run B delivered them in chat only, PR 9 M27).

**Status reports.** `--status <run-id>` writes a new `status/<stamp>.md` from live reads every time it is called, named by its read time, with the "waiting on a person" table (section 8). Run B's two status files were byte-identical under two dates (PR 13 item 11).

## 11. Coverage of gaps M1 to M34 and the 13 contradictions

Gap numbers and the "design must" of each are PR section 9; contradiction numbers are PR section 13. "Designed in" names the section that does it; "non-goal" gives the reason.

**The 34 Iteration 4 changes the protocol lacks**

| # | Gap | Verdict | Where, or why not |
|---|---|---|---|
| M1 | several repositories, one key per issue, `--repo` per call, default branch per repository | designed in | section 2 (keys), 4 (`repositories[]`), 7 (`lib/keys.py`, `lib/gh.py`, `intake` reads each default branch, `lib/branches.py`) |
| M2 | people differ by login, access and capability; the writer may be read-only somewhere | designed in | sections 4 (people fields), 6 (who may take a story), 7 (`apply` restricted rows), 10 (`restricted-writes.md`) |
| M3 | light-load person | designed in | sections 4 (`light_profile`), 6 (the light rule: a ceiling, never padded) |
| M4 | a person leaves | designed in | sections 4 (`status`), 6 (the leaving person), 7 (`assignee-remove` rows; `check map` check 13) |
| M5 | the decisions step and `questions.tsv` | designed in | section 3 (step dropped), 5 (card `open-questions`), 7 (`apply links` writes `plan/questions.tsv`) |
| M6 | cross-issue analysis as a wave with checker, apply step and synthesis review | designed in | section 3 (wave 4), 7 (`pairs`, `check links`, `apply links`), 9 (G4, G5) |
| M7 | owner gates as first-class data; authority check | designed in | sections 5 (card `gate`), 7 (`check cards` and `check links` authority checks; `check map` checks 9 and 10), 8 (story gate section) |
| M8 | selection accounts for every issue with a closed reason | designed in | sections 5 (selection rules), 7 (`select` checks) |
| M9 | one dependency grammar with every kind | designed in | sections 5, 7 (`check buckets`; `refs/dependencies.md`) |
| M10 | carry-over from the ending iteration | designed in | sections 5 (rule 5), 7 (`carryover`; `pull --refresh` never drops a carried-over key; `build handoffs` stops without a status note) |
| M11 | moves between iterations or people | designed in | sections 7 (`move` ruling), 10 (addendum) |
| M12 | ongoing-work check before approval | designed in | sections 3 (waves 1, 10, 11), 5, 7 (`ongoing`, `live`), 8 (Scope line) |
| M13 | lanes from a topological order, build order as code, person-change regression, fix at the source | designed in | section 7 (`build map`, `ends_<wave>()`, one writer per file, `check map` checks 6 and 7), 9 (G8, G9) |
| M14 | producer self-check; each reviewer finding becomes a check | designed in | sections 7 (`check map`), 9 (G8) |
| M15 | handoff templates for several repositories | designed in | section 8 (`epic.md`, `feature.md`, `story.md`, `readme.md`, `restricted-writes.md`) |
| M16 | regression script as a gate, with negative witnesses | designed in | sections 7 (`check handoffs`, `data/witnesses/`), 9 (G9) |
| M17 | brainstorm and design never skipped | designed in | sections 7 (routes read from `chains.md`; `check handoffs` phrase checks), 12 (test) |
| M18 | board writes across repositories with a failing read-back | designed in | sections 7 (`apply`), 10 |
| M19 | the review cap and which changes are exempt | designed in | section 9 (loops, cap, no exempt change) |
| M20 | model pin | designed in, as a record and not a pin | sections 8 (`record.md`, first line of `approval-brief.md`), 13 (Q11) |
| M21 | merged is not delivered; the read point is a config value | designed in | sections 4 (`handoff.read_role`), 10 (`status` reports presence on that branch) |
| M22 | refresh with re-check and pull request reads built in | designed in | sections 3 (wave R), 7 (`pull --refresh`, `prs`, `pairs --new`) |
| M23 | supervision of story agents | non-goal | running and supervising story agents belongs to `/sc:coordinator` (section 3, dropped steps 13a and 13b); this skill ends at publication and messages, and its `--status` is a read-only snapshot, not a supervisor, so the boundary is stated in one place and a second supervisor is not built |
| M24 | templates for the recurring status and chase documents | designed in | section 8 (`approval-brief.md`, `status.md` with the "waiting on a person" table). One-issue findings and cluster pages had no recurring shape (dC 8 item 7) and stay outside the skill |
| M25 | Clay's formatting rules | designed in | sections 7 (`lib/render.py`; `check map` checks 18 to 20), 8 (owner-facing style) |
| M26 | evidence-based time projections against rule 12 | designed in | sections 6 (rule 12 against R39 and R42), 13 (Q3) |
| M27 | owner messages as a template | designed in | sections 8 (`message.md`), 10 |
| M28 | ClickUp | non-goal | no ClickUp writer existed in either run (the Iteration 3 receipt was made by hand, and the one ClickUp script found reads comments and chat only, dG 3); Clay's 28 Nov request is unrecorded and was for one-off tasks (H R35); a second outward system doubles the approval and read-back surface. If the owner asks, it becomes one more `apply` row kind with its own read-back, not a separate wave |
| M29 | hand edits of generated files | designed in | section 10 (notes section, hand-edit check, kept edits) |
| M30 | branch roles and one source that agrees with the identity file | designed in | sections 4 (no names in the config), 7 (`lib/branches.py`), 13 (Q8) |
| M31 | one design document; contradictions settled | designed in | this specification; the contradiction table below |
| M32 | count check in the apply read-back | designed in | section 7 (`apply`: approved count per iteration equals the board count read back). No milestone is written (Q7), so the check applies to the Iteration value |
| M33 | size of the generated files | designed in | section 8 ("What is repeated in every story file") |
| M34 | the skill ships with tests; no Iteration-N literal | designed in | sections 4 (`check_no_literals`), 12 (test list) |

**The 13 contradictions between the sources**

| # | Contradiction | Settled as | Where |
|---|---|---|---|
| 1 | umbrella: in only if all real sub-issues are in (P 2c) against never selected (SA 3.9.8) | never selected, unless an `umbrella-real-work` ruling; run B enforced SA 3.9.8 twice (PB 37, 85), and P's rule needs a judgment of "real" sub-issues on every run | sections 5 (rule 8), 7 (rulings) |
| 2 | overlap threshold: three shared title words (P) against two (SA) | neither: the scored pair rule of wave 4, where a title word is 1 point at a threshold of 6, plus every pair a card declares and every explicit reference; run B's 231 scored pairs fed the pass that found 8 contradictions (PR 4 row 4b) | section 7 (`pairs`) |
| 3 | watchdog ladder: 15 then 10 minutes (P) against 60 seconds, 10, then 5 (SA) | neither timed ladder: a worker's file is judged by its checker and 90 quiet seconds, with one replacement on the same stub; both ladders assumed a Monitor loop and message nudges that this skill's tools do not hold | section 7 (Workers) |
| 4 | large architecture changes: never without Clay's say-so (SA 3.2) against left out and never offered (P rule 14) | P rule 14, which Clay answered on 25 Nov (P section 12, "Answered by the owner"); the owner can still add one by an approver `include` ruling, which the skill never proposes | sections 5 (rule 11), 7 (rulings) |
| 5 | rule 12 against PB 61's day-weighted load and R39, R42 | rule 12 governs every planning decision; the day-weighted load is not repeated; R39 and R42 belong to the issue 721 estimator, whose projection may be shown as labelled information only | section 6; Q3 |
| 6 | P says no skill reads blocked-by links, then that the claim enforces them | the claim reads them and stops with `E-BLOCKED` for every pipeline value (`src/superclaude/skills/sc-issue-protocol/refs/claim.md` line 46, read in this worktree); the skill reads them in wave 1 as `hard` dependencies and writes them per Q7 | sections 5, 7; Q7 |
| 7 | rule 15 against owner holds | rule 15 covers open questions; gates cover hold, permission, spend and removal, and a `gate`-kind question is never answered inside the work | sections 5, 7 (`check cards`, `check links`) |
| 8 | the decisions step: defined in P, skipped in run B | dropped; its useful part, a recommended answer per open question, lives in the card and the link reports | sections 3, 5 |
| 9 | build order: `apply-xlink.sh` before or after `mapinputs.sh` | no order to remember: every file has one writer verb and the wave order is code with an end check per wave | section 7 |
| 10 | P's counts of scripts and templates against its own lists | no count is typed: the protocol test checks the skill's file table against the folder | section 12 |
| 11 | two byte-identical status files under two dates | each status report is a new file named by its own read time | sections 8, 10 |
| 12 | authority "renewed" on 7 Dec with no typed message found | authority is only the approver's verbatim words with time and source, recorded by `ruling approve`; a paraphrase is not accepted | section 9 (G12) |
| 13 | published handoffs: epics, features and stories (brief) against epics and stories (P) | features are a published file layer, as in run B | sections 2, 8 (`feature.md`) |

## 12. Test plan, error codes, result block, registration checklist

**Tests.** The skill ships with its own tests (M34), in the style of the coordinator and closeout tests: static checks of the primitive with paired negative tests ("break one thing and the check raises", IC section 3 Model 1 item 9), and unit tests of every verb against a fake `gh` transport, so no test reads or writes GitHub. Every rule of sections 5 to 10 has at least one case that must fail.

| File | What it pins |
|---|---|
| `tests/commands/test_iteration_plan_command.py` | frontmatter delimiter; at most 100 lines; section order Triggers, Usage, Outputs, Boundaries, Activation, STOP rules, Related Commands, with STOP rules after Activation; Activation names `Skill sc:iteration-plan-protocol` with both the installed and the project path (IC R5, R7); Boundaries equal Will Do and Will Not Do word for word (IC R22); no `## Unattended mode` heading and no `--unattended` token (IC R17); each usage stop of section 1 |
| `tests/skills/test_iteration_plan_protocol.py` | `SKILL.md` at most 127 lines; `name: sc:iteration-plan-protocol`; `allowed-tools` exactly `Read, Write, Edit, Bash, Task`; the file table equals the folder (contradiction 10); every wave row has Ref, Commands, Template and Ends when, every named ref and template exists, and every row has an `ends_<wave>()` function; the ref length cap (the coordinator's `check_refs`); stub-first templates with only the four handoff exemptions (IC R19); every error code in the table and the reverse (IC R20); no `orca` command anywhere in the folder (an empty allowed table and a deny list, IC R21); `check_no_literals` (section 4); no `src/superclaude/` path and no home-directory path (CLAUDE.md rule on installed primitives); no `gh` call outside `lib/gh.py`; one writer verb per run-folder file; `DECISION NEEDED:` named only for the four waits of section 1; QA check lists hold no key, count or name |
| `tests/skills/test_iteration_plan_return_contract.py` | the root key and its exact six keys; fixtures `normal.md`, `partial.md` and `early_stop.md` (the coordinator's `test_coordinator_return_contract.py` pattern) |
| `tests/skills/iteration_plan/test_config.py` | closed keys at every level; each invalid shape; a token-shaped value refused without being echoed; two approvers; a leaving person who owns an area |
| `tests/skills/iteration_plan/test_keys.py` | parse and format; a bare number is refused; a key of one repository never resolves against another (the planning key 20013 defect, PR 11) |
| `tests/skills/iteration_plan/test_gh.py` | every built call names `--repo <owner>/<name>` or a `repos/<owner>/<name>/` path; an owner outside `allowed_owners` is refused; the `{owner}/{repo}` form never appears |
| `tests/skills/iteration_plan/test_state.py` | a changed input marks its wave and every later wave stale; each `ends_<wave>()` with a passing and a failing run folder; the lock |
| `tests/skills/iteration_plan/test_rulings.py` | append-only; supersede; approver-only kinds refused without a quote; `person` refused for a non-candidate |
| `tests/skills/iteration_plan/test_branches.py` | identity file, then live default for `daily` only, then a ruling; an unresolved role exits 5; no branch name in the module |
| `tests/skills/iteration_plan/test_pull_and_refresh.py` | a refresh keeps carried-over and owner-added keys (PB 84); a count mismatch re-pulls once then exits 1; closed cards are archived, never deleted |
| `tests/skills/iteration_plan/test_ongoing_live.py` | picked up by a closing pull request, a naming pull request or a branch name; fixed columns; a listed issue that closed makes `live` exit 1 |
| `tests/skills/iteration_plan/test_checks_cards_buckets_links.py` | each card check, including the #926 title-word case and a gate question with an answer; a dependency cycle; a path through other lines counts; umbrella and self edges exempt (P row 10's eleven false alarms as passing fixtures); each link adjustment form; the authority check; `apply links` changes nothing on a second run |
| `tests/skills/iteration_plan/test_select.py` | each selection rule; in plus out equals all; the fixpoint; a carried-over issue behind an out issue gets an "after" line instead of removal; a closed issue is never in |
| `tests/skills/iteration_plan/test_assign.py` | each assignment rule; whole themes; push and capability filters; the light ceiling is not padded; a leaving person's assignee is ignored; `E-ITER-NO-OWNER` |
| `tests/skills/iteration_plan/test_map.py` | lanes from the topological order; a partial edge; a prerequisite after its dependent is refused (PR 7.1 rank 6); every numbered `check map` check with one fixture that fails it, including the person-change regression and "12 days left" as a reason (P row 23) |
| `tests/skills/iteration_plan/test_handoffs.py` | the generator stops on a missing route, scope, note or goal; the notes section is copied verbatim; a hand edit outside it is kept and listed; no build time outside `README.md` and `record.md`; `check handoffs` passes a good tree and fails each of the three kept witnesses; every story route keeps "brainstorm and design remain mandatory" (M17) |
| `tests/skills/iteration_plan/test_apply.py` | a dry run writes nothing; refused without an approval and with a stale hash; a closed issue is skipped and listed; an assignee counts only when the login is in the response; a read-back mismatch exits 1 (the `apply-approved.sh` defect, dB 2c); restricted rows; the per-iteration count; a second run writes nothing; no Priority, milestone, label or comment call exists |
| `tests/skills/iteration_plan/test_render_status.py` | no bare issue number; the time-zone label; two status calls write two files |

Repository tests this change touches: `tests/skills/test_worker_contract.py` (the never-as-worker list), `tests/core/test_how_we_work_routing_table.py` and `tests/recommend/test_routing_refresh.py` (the routing row), and `tests/commands/test_frontmatter_delimiters.py` (runs over every command). Whether `tests/skills/test_turn_end_marker.py` needs an entry for a new person-facing command is UNVERIFIED.

**Error codes.** Every code is in the `SKILL.md` error table and the reverse (IC R20). "Wait" means the session ends its message with one `DECISION NEEDED:` line and prints no block until the run ends.

| Code | When | Effect | Exit |
|---|---|---|---|
| (usage) | a flag outside section 1, `--refresh` or `--status` without a run id, `--resume` with `--config` | the command prints usage; no write, no block | |
| `E-ITER-NOT-A-PERSON-SESSION` | started as a worker | stop; no block (section 1) | |
| `E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID` | no config file; a static validation failure | stop | 2 |
| `E-ITER-GH-AUTH` | `gh auth status` fails, before any other call | stop | 4 |
| `E-ITER-REPO-REFUSED` | a repository owner outside `allowed_owners` | stop | 4 |
| `E-ITER-REPO-UNREADABLE` | a configured repository cannot be read | stop | 3 |
| `E-ITER-NO-ITERATION` | the named or next iteration is not on the board | stop | 2 |
| `E-ITER-BRANCH-UNRESOLVED` | a needed branch role has no identity file entry and no ruling | wait (G1) | 5 |
| `E-ITER-RUN-NOT-FOUND` | `--resume` or `--status` names no run folder | stop | 2 |
| `E-ITER-RUN-LOCKED` | another live process holds the run lock | stop | 4 |
| `E-ITER-GH-READ` | a GitHub read failed after three tries | stop; nothing was written | 3 |
| `E-ITER-SNAPSHOT-COUNT` | counts still differ after one re-pull | stop | 1 |
| `E-ITER-WORKER-STALLED` | a replacement worker also failed on the same stub | stop the wave; blocker recorded | |
| `E-ITER-CYCLE` | a cycle among `hard` edges, or a lane that runs a prerequisite after its dependent | not a stop: a `dependency` ruling with evidence, then rebuild | 1 |
| `E-ITER-NO-OWNER` | a selected story has no candidate | not a stop: a session `exclude` ruling, shown in the brief | 1 |
| `E-ITER-ROUTE-MISSING` | the generator needs a route, scope, note or goal it cannot know | not a stop: rulings, then rebuild | 1 |
| `E-ITER-LIVE-DRIFT` | `live` finds a change that affects the plan | not a stop: resume at the first stale wave | 1 |
| `E-ITER-REVIEW-CAP` | a loop reached three reviews with blocking findings open | wait (section 9, at the cap) | 5 |
| `E-ITER-REVIEW-STALE` | `brief` or `ruling approve` without an ended wave 9 for the current hashes | refuse | 4 |
| `E-ITER-NOT-APPROVER` | `ruling approve` by anyone but the approver | refuse | 4 |
| `E-ITER-APPROVAL-STALE` | the plan hash changed after the approval | refuse; back to wave 10 | 4 |
| `E-ITER-WRITE-FAILED` | a write failed or did not read back | not a stop: listed; outcome `partial` | 1 |

**Result block.** `refs/return-contract.md` and `templates/result.md` hold it; it is printed last, once, when the run ends and also after a stop, and not during a wait (the coordinator prints its block when the workflow ends or stops early, `sc-coordinator-protocol/refs/return-contract.md` line 12, and ends a wait with a `DECISION NEEDED:` line, `SKILL.md` line 104). `--status` prints it too. A usage stop and `E-ITER-NOT-A-PERSON-SESSION` print none (section 1).

```yaml
iteration_plan_return:
  run: <run id or null>
  outcome: complete | partial | stopped
  stories: <number of approved stories or null>
  writes: "<written> written, <unchanged> unchanged, <restricted> restricted, <failed> failed"  # or null before wave 11
  escalations: ["<item>: <one sentence: why it waits on a person, and the one next step>"]
  stop: <E-ITER code or null>
```

`complete` means nothing waits on a person: every wave ended, every writable row is written or unchanged and read back, no restricted row is open, and the handoff folder is present on the `read_role` branch; `escalations` is `[]` and `stop` is `null`. `partial` means the plan is applied and something still waits on a person (restricted writes, a failed write, publication not done); each has one sentence. Run B's 7 December end state (12 writes left for one account, the release promotion still Clay's) would be `partial`, which is what it was (dG 4, tracker line 67). `stopped` means a stop code fired; `stop` holds it. The block never names the agent or the model.

**Registration checklist** (the closeout feature commit `8b2ce556c` touched 27 files, PR 12 item 5; each item below is one of them or a rule from the project CLAUDE.md)

1. `src/superclaude/commands/iteration-plan.md` (section 1).
2. `src/superclaude/skills/sc-iteration-plan-protocol/`: `SKILL.md`, `refs/`, `scripts/` (`iterplan.py`, `lib/`), `templates/` (with `qa-checks/`), `data/` (`vocabulary.json`, `witnesses/`).
3. The test files above.
4. `src/superclaude/core/HOW-WE-WORK.md`: one row in the "Other commands" table, ending "For a person or a coordinator, never a worker" like the closeout and worktrees rows (lines 294 to 305 in this worktree); then the byte copy to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. The level table does not change, so the level-table copy into `src/superclaude/core/CLAUDE.md` is not needed (project CLAUDE.md, "Key Documentation Files").
5. `src/superclaude/core/WORKER-CONTRACT.md`: add `/sc:iteration-plan` to the never-as-worker list (line 24) and its pin in `tests/skills/test_worker_contract.py`.
6. `CHANGELOG.md`.
7. `docs/user-guide/commands.md`.
8. `docs/designs/sc-iteration-plan.md`: this design, stating that it follows IronClaude skill rules R1 to R24 and models `sc-coordinator-protocol` and `sc-closeout-protocol` (SB constraints; H R76).
9. The developer guide entry the closeout commit added (PR 12 item 5); which developer guide file it was is UNVERIFIED.
10. Not touched: `NOTICE` (no adopted code); the `plugins/superclaude/` skill mirror (8 of 31 skills are mirrored, and whether a new skill needs one is UNVERIFIED, PR 12 item 4).
11. `make sync-dev` and `make verify-sync`; nothing under `.claude/` is staged except `.claude/settings.json`, which this change does not touch.

## 13. Open questions

Each of the twelve open questions of SB is one item: what the sources say (research), the choice in plain words (overview), and what this variant recommends.

**Q1. Name, command shape, and where run records live**

- **Research.** Clay called it a "release planning skill", "issue prioritization", "backlog / iteration planning" and last "sprint planning, but iteration planning", and fixed no name (dH section 5; PR 10). The release skills now in flight own the word "release" (ID; dG 2.3), and `/sc:workflow` already means an implementation plan (CLAUDE.md level 3). Both runs kept their run folder in IronFlow `.dev/research/release-planning-<date>/` (P section 7); whether IronClaude `.dev/iterations/` should hold run records is unverified (PR 13, unverified facts). Run B kept 975 snapshot files (sources list section 2) holding issue bodies of eleven repositories with different readers (PR 6.3).
- **Overview.** Names: `/sc:iteration-plan`, `/sc:plan-iteration`, `/sc:sprint-plan`. Shapes: one command with run modes, one command with `--wave <n>`, or one command per phase. Records: a tracked folder in IronClaude, an untracked folder in the handoff repository, or a state folder outside every checkout.
- **Recommendation.** `/sc:iteration-plan` with `sc-iteration-plan-protocol`: it is Clay's own last word, it does not collide with the release skills or `/sc:workflow`, and "sprint" is not the team's term. One command with `--resume`, `--refresh` and `--status` and no `--wave`, because a wave flag lets a person start past a gate, while `--resume` computes the start from the recorded hashes (section 1). Run folders under the configured `run_root`, outside every checkout (section 10), with the record's summary published as `RECORD.md` beside the handoff. Whether the default `~/.local/state/...` survives a workspace rebuild is UNVERIFIED, which is why `run_root` is a config field.

**Q2. Weights: tier rules and sort keys, or a declared scoring table**

- **Research.** No weight exists in either run or in anything Clay typed (dH 3.2; PR 6); every factor was a tier rule (`tiers.sh`), a wave rule (`expand.sh`), a split rule (`split4.sh`) or a sort key (`work-map.sh`) (dE 3.1 to 3.3). The one numeric table, days per size, was the capacity cut Clay rejected twice (P rows 11, 21) and survived only in templates nobody used after 25 Nov (dE 3.3 row "Size weights").
- **Overview.** A scoring table in the config makes the order tunable but hides why an issue is in or out, lets a high priority outweigh a missing dependency, and adds a knob nobody asked for. Rules give one reason per row and one failing test per rule.
- **Recommendation.** Rules and sort keys in code, with a closed reason vocabulary (section 5). An owner change of order is a code change with a test, or a ruling for one issue; no weight table.

**Q3. Capability and capacity fields, and whether rule 12 survives R39 and R42**

- **Research.** Capability was a set of case-by-case rulings (host access, organization owner, not design-shaping; dE 2.1; H R67); access was a per-person, per-repository fact learned during the run (dH 3.5); capacity was never estimated after 24 Nov (P rule 12; H R6, R10). R39 and R42 (28 Nov) ask that time projections come from the team's own completed issues and include human response time; digest H reads both as being about issue 721, a separate estimator, and notes that Clay's later words are the newer ones (dH 3.7). IronClaude already estimates hours per piece at claim time (`sc-issue-protocol/data/estimate-table.json`, read in this worktree).
- **Overview.** Fields: `push`, `capabilities` with `capability_tags`, `areas`, `load` with `light_profile`, `share`, `status` (section 4); no capacity field. Rule 12 can stay a planning rule while R39 and R42 govern the estimator, or the planner can cut by evidence-based time.
- **Recommendation.** The fields of section 4, and rule 12 for every planning decision (section 6). When the issue 721 estimator exists, the brief may show its projection as labelled information. Because Clay's R39 and R42 are newer than rule 12, ask him once, when this design is walked through, whether they were meant for the estimator only: yes keeps this design; no means a time projection becomes an input to selection, which this design does not have.

**Q4. Which shape of the cut survives: a decisions step (run A) or open points answered in the work (run B)**

- **Research.** Run A's decisions agent wrote 46 decision blocks, 26 with a suggested answer, over two review rounds (P step 7; PR 8). Run B skipped the step under rule 15 and kept 189 open points in `questions.tsv` plus 32 owner gates (PR 8; PB 31); it admitted the decision-level check was not done (PB 44). Clay: "nothing waits on me" (H R16) and no stop for his approval unless there is ambiguity or conflict (H R28).
- **Overview.** A decisions step gives the owner one list to answer and makes work wait on it; open points answered in the work never wait, but need a guard against a worker deciding what only the owner may decide.
- **Recommendation.** Run B's shape, with the guard it lacked: card `open-questions` and `gate`, the authority checks of `check cards` and `check links`, and the gate rows of `check map` (sections 5, 7). The decisions step stays dropped (section 3).

**Q5. Cross-issue analysis: a mandatory wave or optional**

- **Research.** Clay asked for it on 27 Nov after the first work-map review (PR 4 row 4b; H R32). It produced 24 reports, 625 adjustment rows (542 overlaps, 58 dependencies, 25 same-owner) and a synthesis review that found 8 blocking contradictions (PR 4 row 4b; dE 2.4). Rounds took 15 to 40 minutes (dD 8 item 6).
- **Overview.** Optional saves those minutes on a small iteration, but then dependencies, same-owner pairs and gate context vary with a flag, and the overlap pass would still be needed.
- **Recommendation.** Mandatory, as wave 4, with the overlap pass folded into it (section 3, "Order change against P"): one worker kind and one report format replace two passes. A small iteration simply gets one slice and one worker.

**Q6. How much stays an agent job, and how many worker kinds**

- **Research.** P rule 4: numbers come from scripts, hand text only for judgment. P section 11: the steps worth their time were the cards, the decisions list and the review; the blind planners and their merge were not. Run B used card, overlap chunk and scan, merge, xlink, re-check and review agents (PR 4); issue 731's signed consensus says no new planner agent (P section 12).
- **Overview.** Agents for reading and judging; scripts for every count, selection, assignment, order, file build, check and write.
- **Recommendation.** Four `rf-analyst` prompt kinds (card, merge, links, re-check) and one `rf-qa` prompt with four check lists (links, plan, handoffs, refresh); no new agent definition; no model override (section 7, Workers). Everything else is a verb of `iterplan`.

**Q7. What the skill writes: blocked-by links, ClickUp, Priority, milestones, or only Iteration and assignees**

- **Research.** P's default was "show only" for Priority (P section 12). Run A wrote Iteration and milestone for 58 issues and 16 blocked-by links (dB 2e; dD 6). Run B wrote board adds, Iteration and assignee adds and removals, no milestone and no blocked-by link, because a link would have blocked a whole story that only partly waited (dB 2e, I4 PROCESS line 76). The claim stops on any open blocker for every pipeline value (`refs/claim.md` line 46). Clay on 25 Nov asked for blocked-by links and the claim change that reads them (PR 7.3 item 4). ClickUp was pushed once by hand (dG 3).
- **Overview.** Each write kind is one more outward action to approve and read back. Blocked-by links make the claim enforce hard order for anyone who claims outside the handoff; Priority and milestones belong to the owner and the release skills.
- **Recommendation.** Write board add, Iteration, assignee add, the leaving person's assignee removal, and blocked-by links only for a `hard` dependency between two approved stories (never `partial` or `conditional`, never to an issue outside the plan). Never Priority (proposals appear in the brief), never a milestone (the release skills own release names; run B wrote none), never ClickUp (section 11, M28). Whether GitHub accepts a blocked-by link whose blocker is in another repository is UNVERIFIED; if it does not, a cross-repository hard dependency stays a start check in the story file only.

**Q8. Branch and base-branch handling**

- **Research.** The identity-file work will put branch names by role (daily, staging, release, remote name) in one file per repository and has not decided what a skill does when a repository has none (ID section 2 item 1). The release model now has three long-lived branches (dG 2.3). Run B's 129 stories had base `integration` in one repository and `main` in the rest, each repository's default branch (dG 2.4), and the handoff read point moved from the daily branch to the release branch between the two runs (dG 2.5 item 4). One issue's text named the wrong base (dG 2.5 item 3). `sc-post-release-protocol` resolves the default branch live and records the source (CC).
- **Overview.** Names in the config would be a second source beside the identity file; role words alone cannot build a checkout command; reading the identity file needs its format, which is not decided.
- **Recommendation.** No branch name in the config or the skill. `lib/branches.py` resolves each role from the identity file, else the live default branch for `daily` only, else a `branch-role` ruling from the approver at wave 0 (one wait per run until the identity file lands). Each story's base is its repository's `daily` role, shown on its Branches line with the resolved name and its source; an issue whose text names another base gets a `note` ruling shown on that line. The handoff's read point is `handoff.read_role`. Build the identity-file reader when that work fixes its format.

**Q9. Where handoffs are published and how hand edits survive a rebuild**

- **Research.** Both runs published through a pull request to IronClaude's daily branch and read from the release branch after a promotion (dG 2.4). Hand edits happened despite "Do not edit by hand" (dG 6.2). A one-rule rebuild touched 63 and 169 files because of timestamps (PR 11 row "Churn"). Pull request 1221 was merged before its review comments were fixed (PR 11 row "Process escape").
- **Overview.** Forbid hand edits (they happen anyway), or keep them through the rebuild.
- **Recommendation.** Section 10: a person publishes the reviewed tree to the `handoff_home` repository's `pr_role` branch with `/sc:pr-submit --monitor 3` and merges only after the monitor ends; owners read from `read_role`. Every story has a "Notes added after publication" section that rebuilds copy verbatim; any other hand edit is detected against the previous build and kept in that section, and a kept edit that changes a decision becomes a ruling. Only the README and the record carry a build time.

**Q10. Which of the 13 contradictions the design settles, and how**

- **Research.** PR section 13 lists them; the design must not pick a side silently (PR 13 header).
- **Overview.** The four named in the question: the umbrella rule, large changes, the watchdog ladder and the overlap thresholds.
- **Recommendation.** All 13 are settled in section 11. The four named: an umbrella is never selected unless an `umbrella-real-work` ruling says it is real work (SA 3.9.8, run B's practice); a large change is left out and never offered, and only the approver can add one (P rule 14); neither timed watchdog ladder is kept, because completion is judged by the checker and a quiet file; neither title-word threshold is kept, because the scored pair rule of wave 4 replaces both.

**Q11. The model-tier pin: keep, drop, or make configurable**

- **Research.** Clay on 25 Nov: the skill "must run on a tier 1a model" (H R13). P section 2 stops at step 0 on any other model. Run B ran on tier 1b and recorded a deviation (PB 23; M20). SB constraint: no design decision may rest on a rule that run B itself ignored. Run B's story routes typed model lines into every story (dB 3d).
- **Overview.** Keep the stop (run B shows it was not kept), drop it silently (loses Clay's ruling), make it a config knob (one more setting for one value), or record the model where the owner sees it.
- **Recommendation.** Record, do not stop: the session's model goes in `record.md` and on the first line of the approval brief, so the owner approves knowing which model planned. No config field. The generator types no model line into a story; a route's model comes only from the claim skill's own route table. If Clay says the pin is a hard rule, it becomes one STOP code at wave 0; nothing else changes.

**Q12. Size: one skill under the 127-line ceiling with refs, or a skill plus a small CLI package**

- **Research.** The newest skills keep `SKILL.md` between 117 and 127 lines (CC); the release brief sets 127 as the ceiling (PR 12 item 1). `sc-sweep-protocol` is a 66-line skill over a tested `superclaude` CLI package (IC section 2); `sc-issue-protocol` keeps Python scripts in its own folder (PR 12 item 3). Package code is not installed to `~/.claude/`, and a primitive reaches it only through the `superclaude` CLI (project CLAUDE.md, installed-primitives rule).
- **Overview.** A CLI package gives a cleaner test import path but adds CLI registration and release coupling; scripts in the skill folder install with the skill. The `SKILL.md` budget is tight: an estimate of this design's router (frontmatter 5, purpose 5, file table about 22 with templates and library modules as one row each, rules 10, wave table 17, waits 5, error table 25, return contract 4, Will Do 8, Will Not Do 10, blank lines about 15) is about 126 lines; this is an estimate, not a count.
- **Recommendation.** One skill, scripts in the skill folder (the issue and closeout precedent), `SKILL.md` as a router at most 127 lines. If the router runs over, the error table's scenario text moves to `refs/errors.md` and `SKILL.md` keeps the list of codes, so IC R20's two-way check still holds. Move `lib/branches.py` to a shared package only when a second skill needs the same identity-file reader.
