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
| Claimed or in progress | "not planned again", continue the claim or the pull request (PR 6.1; `ongoing-check.py`) | `ongoing.tsv` (wave 1, again in waves 10 and 11): picked up by an active configured person keeps that person and gets a Scope line naming the claim, pull request or branch; picked up by someone outside the config is out (`held-outside-team`); a leaving person's half-done work stays in with a Scope line to continue it (run B `scope-4.tsv` 313) | select, assign, handoff |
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
| 7 | the assignee set holds no active configured login and at least one login outside the config | out `held-outside-team` |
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

`iterplan build map` fixes the order in code, from run B's `work-map.sh` (PR 6.2): inside a feature, a same-person prerequisite or merge-scope partner first, then a selected story before any later-iteration item the feature names for context, then Priority (Urgent to Low), then the card `kind` (gap, then enhancement, then bug; H R3), then the number of issues it unblocks (more first), then Complexity (Simple to Complex), then Size (XS to XL), then the key. Features inside an epic follow their best story. Lanes are computed per owner, from a topological order of that owner's selected stories over `hard`, `partial`, `planned-order` and `merge-scope` edges; lanes run in parallel and the stories in a lane run in sequence. A `hard`, `partial` or `merge-scope` edge between two owners' stories becomes a 'between people' start check on the dependent story, never a shared lane. Order never depends on an open question (P rule 15) or on a time figure (P rule 12). Organization issue fields (Priority, Complexity) are used only where the account can read them. An issue with no value sorts after the lowest value and its card is flagged `unset`; an `orgs/<org>/issue-fields` endpoint the account cannot read stops wave 0 with `E-ITER-GH-READ`. The key is the last tie-break, so the order is the same on every run.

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
2. They have `write` access to the story's repository. Access is read live at wave 0: for the writer account by `gh api repos/<owner>/<name>` (`.permissions.push`, the read that explained Ironeye#13 on 2 Dec, dD 6), for the others by the collaborator permission endpoint `gh api repos/<owner>/<name>/collaborators/<login>/permission`. The stricter of the config value and the live value binds, and every disagreement is listed in the approval brief under 'Access mismatches' (H R47: access changes during a run). When the live read fails, item 2a (Change 65) applies.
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

The light rule runs after rules 1 to 6 and only moves stories that rule 6 placed (never one held by rules 1 to 5). A story passes the light profile when its size is in `sizes` and it matches no tag in `exclude`. Each tag is matched from data and defined once in `data/vocabulary.json`: `architecture-change` when the card's architecture change is not `none`; `dependency` when the story has an unmet dependency; `shared-scope` when it is in a `merge-scope` or `same-owner` pair; `permission` when its gate kind is `permission`; `owned-by-other` when its card `area` is owned by another person; `design-shaping`, `security`, `ruleset` and `worker-contract` when the card's `needs` holds a capability tag of that name (UNVERIFIED that Iteration 4's cards would have carried those tags; a team that uses one of these four declares it in `capability_tags`). It takes whole themes first, then stories of one theme together (bundles of similar work, H R63), smallest first, up to the ceiling. The ceiling is the lower of `max_share_percent` of the selected set, rounded down, and `max_stories` when it is not null; a ceiling of 0 gives the light person no story through this rule. It stops early rather than padding: the ceiling is never a target (PB 60, "a small fourth person is not padded to a quota"). Run B held the light person at four hand-picked stories with `WILLIAM_SHARE=0` (PR 6.3); the same outcome is a `max_stories` value or `person` rulings, not a code edit.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 4 and rule W - merged per Change #13 -->

### 6.7 The leaving person

A `leaving` or `left` person is never a candidate, and their GitHub assignment is ignored by rule 4 (`split4.sh` ignored the `IB-Lea` assignee; dB 3c). Their stories fall through rules 1 to 7 like any other, which sends them by theme to people with write access (H R63: "in bundles of similar work and only to someone who can push"); a half-done story carries a Scope line that names their pull request or branch to continue (run B `scope-4.tsv` 313, dC 6). Removals are exact: `apply-plan.tsv` holds one `assignee-remove` row per issue and login, each listed by name in the approval brief, never a sweep. A `leaving` person's login is removed only from the stories this plan gives to someone else (Change 60). A `left` person's login gets one proposed row for every open issue in every configured repository still assigned to it (Change 60); the approver drops any one row with an `assignee-keep` ruling before approving (H R66, R68; 19 removals in run B, dD 6). Each removal the writer account cannot make goes to `restricted-writes.md` with the person who can make it, as run B could not remove one on a repository where the writer had only read access (dD 6, 6 Dec row). `check map` fails when any story or any "between people" line names a leaving or left person as an actor.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; write access per Change #11 --> <!-- Source: Variant 3 (haiku:backend), Section 6 rule 6 - merged per Change #23 -->

### 6.8 Rule 12 against R39 and R42

**SB open question 3.** Rule 12 stays the planning rule: no time or capacity figure selects, orders, splits or explains anything (P rule 12; H R6, R10), and `check map` fails on a reason, note or route that states a time figure as a reason, the defect of P row 23 ("used 12 days left as a reason"). R39 and R42 were said about issue 721, a separate time-estimating tool, and ask that time projections come from the team's own completed issues and include human response time (dH 3.7: "This is about issue 721"). They do not ask the planner to cut by time, so they do not conflict with rule 12 once each is held to its own job. This version shows no time figure and builds no projection: an evidence-based projection (R39, R42, issue 721) is a deliberate non-goal of this skill, and `check map` refuses a time figure as a reason. IronClaude already estimates hours per piece at claim time (`src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`, checked in this worktree), so every story file says 'the claim produces the estimate' and gives no number. Whether that table comes from the team's own completed issues, as R39 asks, is UNVERIFIED. Q3 in section 13 holds the full item.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 5 Time - merged per Change #22 -->

### 6.9 Clearing the way for the planned owner

Every selected story whose planned owner is not its only assignee gets, for each other assignee who is a configured person, either an exact `assignee-remove` row with reason `reassign`, listed by name in the approval brief under 'Assignees removed', or, when the approver keeps that assignee with an `assignee-keep` ruling or the writer cannot remove them, a start check in the story file: 'The claim stops while <login> is assigned (`/sc:issue --claim`, `refs/claim.md` line 44); <named person> removes them first.' An assignee outside the config gets that start check and never a removal row. A removal the writer account cannot make is listed in `restricted-writes.md` with the person who can make it. For every `left` login, `plan-writes` proposes one `assignee-remove` row (reason `left`) for every open issue in every configured repository still assigned to it, each listed by name in the brief; the approver drops any one with an `assignee-keep` ruling. Nothing is removed without its own row.

<!-- Source: Base (original, modified) - invariant probe INV-027 and INV-025 per Change #60 -->

## 7. Scripts

### 7.1 One driver

Python only. `scripts/iterplan.py` parses the verb and calls one function per verb; the rules live in `scripts/lib/`. Python standard library only, run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb>` (the `sc-issue-protocol` form, PR 12 item 3; a workspace hook blocks bare `python`, PR 12 item 8). No bash: run B's shell defects were quoting, whitespace separators, awk comments and shared `/tmp` names (PR 7.2), and none of them can recur in this form. The installed copy is run, never a checkout's own copy (PR 12 item 3, coordinator wave 0). Replaced: the 84 scripts of both runs (PR 1 item 3).

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 -->

### 7.2 Rules every verb follows

- Every verb except `intake` takes `--run <run dir>`, holds `<run>/run.lock`, an exclusive lock created atomically that records the session id, the process id, the host and the start time, and refuses with `E-ITER-RUN-LOCKED` (exit 4) while another holder exists. A stale lock is removed only when the run can prove no writer remains (the recorded process is gone on the recorded host and every worker that session started is accounted for, Change 63); a lock is never removed because it is old. The lock covers the run, not one verb: `intake` creates `run.lock` with the session id, and every verb of that session keeps it. Before it starts a worker, the session runs `iterplan worker --stub <file> --id <worker id>`, which appends the stub, the worker id and the session id to `workers.tsv`. A `--resume` from another session is refused with `E-ITER-RUN-LOCKED` until the person runs `--resume <run-id> --take-over`, which runs `iterplan worker --take-over`: every stub a worker started that has not passed its checker is marked abandoned in `workers.tsv`, copied to `backup/` and stubbed again, and the lock moves to the new session. Stale recovery never relies on age (Change 25). Temporary files go to `<run>/tmp/`, never to a fixed `/tmp` name (PR 7.2: `/tmp/cardfacts.tsv`, `/tmp/cur-open.txt`).
- Every file in the run folder has exactly one writer verb, named in `refs/` and pinned by a test. This settles contradiction 9: `mapinputs.sh` emptied `questions.tsv` that `apply-xlink.sh` filled (PR 13 item 9), which cannot happen when only one verb writes the file.
- A verb that builds a worker file refuses to overwrite one a worker has started (`E-ITER-OVERWRITE-REFUSED`, exit 4) unless run with `--rebuild`, which first copies the existing output to `backup/before-<verb>-<n>/` and logs the copy in `record.md` (the `prepare-xlink.sh` guard, dB 1d; run B lost four chunk reports to a re-run in the wrong mode, PR 7.2).
- Every verb prints its last line as `ITERPLAN <verb> <status> key=value ...` (one line per step, the closeout style, IC section 3 Model 2) and appends one line to `record.md`.
- **Wave end checks.** Each "Ends when" cell of the wave table in section 3.1 is one function `ends_<wave>()` in `lib/state.py`. The first verb of a wave runs the previous wave's function and records the wave's status, input hash and output hash in `state.json`; `status` runs all of them. A recorded input hash that no longer matches marks the wave and every later wave stale, which makes "no review starts until the last change" mechanical (PR 7.1 rank 8). Each verb stores its result as a receipt `receipts/<stamp>-<verb>.json` holding `verb`, `generation`, `input_hashes`, `output_hashes`, `status` and `errors`, written by that verb only; `lib/state.py` rebuilds `state.json` from the receipts at the start of every verb, so no verb edits another verb's file. A **generation** is a counter that `build map` increments each time it writes a `plan/map.json` whose bytes differ from the last one; reviews, findings (Change 57) and approvals name the generation they saw.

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
| `carryover` | 1 (and inside `live`) | `board.tsv`, issues, pull requests | `carryover.tsv`: key, ending iteration, assignees, open pull request, merged pull request and the branch it merged into, needs status note, needs route | exit 1 when the board read is incomplete |
| `ongoing` | 1 (and inside `live`) | per open in-scope issue: assignees, `closedByPullRequestsReferences`, open and merged pull requests whose title, body or head branch names it, remote branches of the issue's own repository whose name holds `issue-<number>` followed by `-` or by the end of the name | `ongoing.tsv`: key, state, assignees, closing and naming pull requests, branches, `picked-up` or `none`, evidence | rows equal open in-scope issues and every row has the fixed column count (the `ongoing-check.py` assertion, dD 4). Remote branch names replace run B's read of local worktrees on one machine (dD 4); a worktree whose branch was never pushed is not seen, and the record says so |
| `prepare` | 2 | `issues.tsv`, snapshot, config | `inputs/<KEY>.md` (body, comments cut at 2,000 characters, P step 2), `manifest.tsv`, batches of at most 14 by repository and subject, card stubs with machine data, prompts from `prompt-card.md` with the vocabulary, capability tags and areas pasted | inputs equal manifest rows; unfilled markers equal issues times judgment fields; no `@@` token left (P step 2); exit 1 |
| `prepare merge` | 3 | cards | `plan/buckets.md` stub (themes and a Dependencies section), `prompts/merge.md` | refuses a started file |
| `prepare place` | R (as wave 3) | cards, `plan/buckets.md`, the issues the refresh added | the stub `plan/theme-additions/<stamp>.md` (one block per new issue) and the prompt from `prompt-merge.md` in `place` mode | A refresh that adds issues runs a theme placement step before `pairs --new`. `prepare place` writes the stub `plan/theme-additions/<stamp>.md` (one block per new issue) and the prompt from `prompt-merge.md` in `place` mode; the worker puts each new issue into an existing theme or a new named theme and never changes an existing member. `check buckets` checks `plan/buckets.md` together with every `plan/theme-additions/*.md`: every open in-scope issue in exactly one theme, the dependency grammar, no cycle. On a refresh, `ends_3` needs that refresh's additions file to pass. `prepare merge --rebuild` is refused during a refresh, so theme-owner proposals the owner has seen are kept; a new theme gets its proposed owner from `assign` like any other, and re-theming the whole set needs a new run. |
| `prepare qa --target plan\|handoffs\|refresh\|links` | 4, 9, R | plan and handoff hashes, `qa-checks/<target>.txt`, earlier rounds | `qa/<target>-r<n>.md` stub holding the hashes under review, `prompts/qa-<target>-r<n>.md`, `qa/counts.tsv` | a fourth round of one target is refused (exit 5, `E-ITER-REVIEW-CAP`) with the open blocking findings listed (section 9.5); no ruling lifts the cap; `qa/counts.tsv` keeps one row per finding id with its review count, across generations, and the next round is refused when an open blocking id has been reviewed 3 times (section 9.3) |
| `check cards` | 2, R | card files, `cards/closed.tsv`, manifest, `known.tsv`, config | violation lines `file key: message` | the nine checks of `check-cards.sh` (dD 4) on the extended fields; `<KEY>-<number>` form (run B needed `normalize-cards.sh` for bare keys, PR 4 row 3); `area` and `needs` from the config; a title holding an area's `title_words` with a different card `area` (dE 3.3, #926); a `gate`-kind question with a recommended answer (PB 51); a question marked `answered` without a link to a comment on that issue; exit 1 |
| `check buckets` | 3 | `plan/buckets.md`, every `plan/theme-additions/*.md`, cards, `parents.tsv` | violation lines | the seven checks of `check-buckets.sh` (dD 4); every dependency line parses as an edge record of section 5.6 and carries evidence; no cycle among `hard` edges; prerequisites outside the set listed apart (M9); exit 1 `E-ITER-CYCLE` on a cycle; a theme with more issues than the slice size (24, `data/thresholds.json`) fails with `E-ITER-THEME-TOO-LARGE`, and the merge worker splits it into named parts `<theme>/<part>`, each recording its parent theme |
| `pairs [--new]` | 4, R | cards, `inputs/`, `plan/buckets.md`, `keys.tsv` | `plan/pairs.tsv`, `plan/links/slices.tsv`, report stubs `plan/links/links-<nn>.md` (ISSUE and PAIR blocks), prompts | a pair is a candidate when any one signal holds: a card declares it, one issue references the other, the two share at least `overlap_title_words` (3, `data/thresholds.json`) meaningful title words, they name the same file path, or they name the same identifier; slices of whole themes of at most 24 issues; `--new` builds blocks only for new issues (`prepare-xlink-new.sh`); refuses a started report; with no candidate pair it writes `no-pairs` and no slice; `ends_4` then requires no report and no review |
| `check links` | 4 | link reports, `keys.tsv`, cards | violation lines | the `check-xlink.sh` checks (dD 4: link types `needs`, `blocks`, `merge-scope`, `settle-together`, `conflicts`, `duplicate`, `related`, `none`; adjustments only `none`, `confirmed:`, `add-dependency <A> needs <B> hard\|partial:`, `add-overlap <A> <B> merge-scope\|link-only:`, `same-owner <A> <B>:`; keys known) plus the authority check: no adjustment or decision decides a gate (M7); exit 1 |
| `apply links [--dry-run]` | 4 | checked link reports, cards' `open-questions` | `plan/link-dependencies.tsv`, `plan/overlaps.tsv`, `plan/same-owner.tsv`, `plan/questions.tsv`, `plan/connected.tsv`; nothing on GitHub. The dependency graph every later verb uses is computed in code as the union of the merge worker's Dependencies section, `plan/link-dependencies.tsv`, live blocked-by links and `dependency` rulings, so no file is appended to by a second writer (run B's `deps-sync.sh` appended after the Notes heading, dB 1e) | idempotent; `ends_4` reruns it with `--dry-run` and requires zero changed files (`check-workmap.py` check 12, dD 4) |
| `select` | 5 | cards, `cards/closed.tsv`, `plan/*`, `carryover.tsv`, `ongoing.tsv`, `board.tsv`, `live/plan-facts.tsv`, rulings, config and `facts.json` (live access) | `plan/selection.tsv`: key, in or out, reason, detail, fit, size, priority, theme, title | section 5.4 rules; in plus out equals every open in-scope issue; no closed issue in; a second closure pass changes nothing; exit 1 |
| `assign` | 6 | `plan/selection.tsv`, cards, config, live access facts, `ongoing.tsv`, `plan/same-owner.tsv`, rulings | `plan/assignment.tsv`, `plan/themes.tsv` | section 6; exit 1 `E-ITER-NO-OWNER` when a selected story has no candidate (inputs changed after `select`) |
| `build map` | 7 | selection, assignment, themes, dependencies, overlaps, questions, connected, gates, rulings | `plan/map.json` (the one data source of every later file), `PLAN.md`, `plan/lanes.tsv`, `overview/<person id>.md` | lanes by topological order of each owner's selected stories (section 5.5); exit 1 `E-ITER-CYCLE`, or when a lane runs a prerequisite after its dependent (`work-map.sh` 106 to 110, dB 1g) |
| `check map` | 7 | `plan/map.json`, `PLAN.md`, overviews, plan files, live reads | numbered PASS or FAIL lines | the producer self-check of section 7.6; exit 1 |
| `build handoffs [--accept-overwrite <file>] [--prune]` | 8 | `plan/map.json`, rulings, the published copy of the handoff folder on the `pr_role` branch (read only) through `lib/gh.py`, with the commit read recorded, the claim route table at `~/.claude/skills/sc-issue-protocol/refs/chains.md`, else `.claude/skills/sc-issue-protocol/refs/chains.md` (IC R5; P step 12b: "never written from memory") | `handoff/` (README, epics, features, stories, `restricted-writes.md`), draft `messages/<person id>.md` | the generator self-check of `epic-files4.py` (dB 1g): a carried-over story needs a status note, a story with no code change needs a route, a story with an open pull request needs a Scope line. It stops with exit 1 `E-ITER-ROUTE-MISSING` listing the keys and never writes that text itself; the session records `route`, `scope` or `note` rulings and reruns; before it replaces anything it runs the fence check of sections 10.4 and 10.4a (exit 4 `E-ITER-HAND-EDIT`, exit 3 `E-ITER-HAND-EDIT-UNVERIFIED`) |
| `check handoffs` | 8 | `handoff/`, `plan/map.json`, rulings, `data/witnesses/` | PASS or FAIL lines | section 7.7; then the same assertions on every kept negative witness, and a witness that passes is exit 1 (a checker that passes a known bad tree is broken; P section 9) |
| `ruling add --kind K --key KEY [--value V] --reason R --source S [--by ID]`, `ruling list` | any | `rulings.tsv`, config, live facts for validation | one appended row: id, time, kind, key, before, value, reason, source, by, supersedes; `before` is the value the ruling replaces, read from the plan when it is recorded, empty when there is none | the kind table of section 7.9; exit 2 on a bad kind or a missing reason or source; exit 4 when an approver-only kind lacks the approver's quoted words |
| `ruling approve --message M --at T --by ID` | 10 | `approval-brief.md`, current plan hash, `state.json` | one approval row in `approvals.tsv`: time, approver id, the message verbatim, plan hash, kinds approved, `no-publish`, accepted finding ids; outside the plan hash (section 9.6) | exit 4: `--by` is not the approver (`E-ITER-NOT-APPROVER`); no valid approval line, an unknown kind or an `accept-findings` the rule of section 9.5a forbids (`E-ITER-APPROVAL-REFUSED`); the plan code is not the current one (`E-ITER-APPROVAL-STALE`); wave 9 has not ended and no capped acceptance applies (`E-ITER-REVIEW-STALE`) |
| `live` | 10, 11 | every selected key and every key listed in the brief: state, assignees, board value, milestone, `updatedAt`, naming and closing pull requests, open blockers; issues opened since the snapshot; `carryover` and `ongoing` again | `live` writes two outputs: the full read `live/<stamp>.tsv` and `.md`, which is never a wave input, and the plan projection `live/plan-facts.tsv`: one row per selected or listed key holding only its state, assignee set, board value, milestone, open blockers, and naming and closing pull requests, with no `updatedAt` and no stamp. `live` rewrites `live/plan-facts.tsv` only when its content changes | exit 0 when nothing changes the plan; exit 1 with the drift listed (a listed issue closed, newly picked up, a new open blocker, a new issue), and the session resumes at the first stale wave, because `live/plan-facts.tsv` is an input of wave 5 (P rule 13). Wave 5's input hash covers `live/plan-facts.tsv`, never the full read. A live read that leaves the projection unchanged marks no wave stale and opens no review round |
| `plan-writes` | 10 | `plan/map.json`, assignment, rulings, `live/plan-facts.tsv`, config `writes`, `facts.json` | `apply-plan.tsv`: one row per write with action id, kind, canonical issue, issue node id, the value observed now (`observed`; for assignees the observed set) and the desired value; only the kinds `writes` switches on | written once per generation; refuses (exit 4) when `apply-journal.tsv` already holds an action of this generation |
| `brief` | 10 | map, selection, assignment, themes, rulings, newest `live/`, QA reports, `apply-plan.tsv` | `approval-brief.md` | exit 4 `E-ITER-REVIEW-STALE` unless wave 9 ended or the capped acceptance of section 9.5a applies; at the cap, `E-ITER-REVIEW-CAP` while a Missing or Safety finding is open (section 9.5a); `E-ITER-LIVE-STALE` (exit 4) unless the newest live read is newer than the last build, or its plan projection equals the one the build used; otherwise exit 5 (the approval wait) |
| `apply [--approved ID]` | 11 | `apply-plan.tsv`, `plan/map.json`, assignment, rulings, the approval row in `approvals.tsv`, live board and issues | `apply-dry.md` (dry run), `apply-journal.tsv`, `apply-log.md` (append-only; header with UTC time, approval id and the approver's line), `restricted-writes.md`; it reads `apply-plan.tsv` and never rewrites it | section 7.8; exit 0, 1 or 4 |
| `publish-prep` | 12 | `handoff/`, `record.md`, apply results | `publish/<handoff folder>/` (the reviewed tree), `publish-brief.md`, final `messages/<person id>.md` | refuses (exit 4) when the tree's hash differs from the hash the wave 9 PASS and the approval recorded; `publish-prep` re-verifies every fence hash against the approved tree before it writes `publish/`; otherwise exit 5 (who publishes) |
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
| MAP-12 | the planned owner is in each story's assignee set; every other assignee has an `assignee-remove` row or the claim start check of section 6.9 | `check-workmap.py` 11 |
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

`data/witnesses/` keeps three small trees, one per Iteration 4 defect that Codex and Augment found (PR 11 rows "Gate and start-check logic wrong" and "Route precedence"), each of which must fail.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; check ids per Change #33 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 9 H6 and H12 - merged per Change #33 (HND-14, HND-15) -->

### 7.8 `apply`, row by row

`apply-plan.tsv` has one row per write, of six kinds: `board-add`, `iteration`, `assignee-add`, `assignee-remove`, `blocked-by` (a `hard` dependency between two approved stories; never `partial`, `conditional` or `completion`, never to an issue outside the plan) and `blocked-by-remove` (only a link this skill wrote, Change 74). Each row names its requirement (Project write, or write or triage on the repository) and is `restricted` when the live permissions of the writer account lack it. Without `--approved` it is a dry run: it reads every current value and writes `would` lines only. With `--approved <id>` it refuses (exit 4) unless that approval exists and its plan hash equals the current one, runs `live` first and skips and lists any issue that closed, then for each row, in the journal `apply-journal.tsv`: every row has an action id made from the generation, the canonical issue, the operation and the desired value. Before each network call `apply` appends an `intent` row; after it, the observed result. Statuses are closed: `intent`, `verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed`. `apply` reads the current value first: the desired value is `already-correct` and nothing is written; the value observed at plan time (the `observed` column of `apply-plan.tsv`) is written over and read back; any third value is `drift`, is never overwritten and is listed for the person. A call that times out is never repeated blindly: `apply` reads the value again and decides by the same three cases. On resume, every action whose last journal row is `intent` is settled the same way. Independent actions continue after a failure; nothing is reversed automatically. Assignees are a set everywhere. The journal records the observed set. `assignee-add` is `verified` when the login is in the set afterwards, whatever else is there; `assignee-remove` is `verified` when the login is absent afterwards. For assignees, `drift` is only a planned login removed by someone else or a planned removal re-added by someone else; any other change to the set is not drift. An assignee counts only when the login is in the response and in the read-back (`apply-iter4.sh` line 60, dB 2b). A mismatch is a failure in the exit code; `apply-approved.sh` and `apply-iter4.sh` logged mismatches and still exited 0 (dB 2c). After the rows, per iteration, the count of approved keys whose board value is the target iteration must equal the approved count minus the `skipped-closed` rows minus the `restricted` iteration rows, each subtraction listed by key in `apply-log.md`; any other difference is exit 1 with `E-ITER-WRITE-FAILED` (M32). A second run writes nothing and reads back the same (dD 6, "Repeat-safety"). It never writes Priority, a milestone, a label, a comment, a body or a state. The skill writes only links it can later remove: every `blocked-by` row's action id is in the journal. When a refresh or a `move` ruling takes a story out of the plan, `plan-writes` lists every blocked-by link this run wrote with that story as the blocker and proposes its removal as a `blocked-by-remove` row, approved and read back like any other row. A link this run did not write is listed, never removed.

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
| `card` | session citing a review finding | one card field, old and new value, applied as an overlay whenever a verb reads the cards; no verb edits a card file | `card-set.sh`, `cards/corrections.md` |
| `branch-role` | approver | resolves one role of one repository for this run | none (the wave 0 wait) |
| `assignee-keep` | approver | drops one proposed `assignee-remove` row (issue and login) before approval | none (section 6.7) |
| `config-change` | session, citing the config diff | records one amended config key | none |
| approval (`ruling approve`) | the approver's typed line (section 9.6) | wave 10; written to `approvals.tsv`, never to `rulings.tsv` (Change 55) | the chat-only approvals of both runs (dD 5) |

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; `config-change` per Change #64 (INV-006); `card` overlay per Change #72 (INV-031) --> <!-- Source: Variant 3 (haiku:backend), Section 6; Variant 2 (sonnet:analyzer), Section 9 - merged per Change #31 -->

### 7.10 Workers

The session starts workers with the Task tool only (section 1.1): `rf-analyst` for cards, the merge, the link slices and the re-check (four prompt templates), and `rf-qa` for the link synthesis review and the plan, handoff and refresh reviews (one prompt template with a check list per target). No Agent call overrides the model. All independent workers of a wave start in one message. A worker's file is accepted when its checker passes and the file has been quiet for 90 seconds, never on its return message (P section 9). `iterplan quiet <file>` compares the file's modification time with now: it exits 0 once the file has not changed for `quiet_seconds` (90, `data/thresholds.json`), 1 while it is still changing, and reports `deadline` as Change 76 says. The session runs it in a background until-loop where the installed skill may use background Bash (the session's Bash tool blocks a foreground `sleep`), else at its next turn; whether `allowed-tools: Bash` allows the background option for an installed skill is UNVERIFIED. No Monitor tool and no message tool are used, and no timed nudge is sent. A worker never changes the Status line; the checker verb flips it (section 8.1). A worker that returns with unfilled markers or a failing checker is replaced once on the same stub, which resumes from the markers still unfilled (P section 9, failure handling); a second failure records the blocker and stops the wave with `E-ITER-WORKER-STALLED`. No timed nudge ladder is kept: both ladders (P section 9 and SA lines 160 to 161) were built on a Monitor loop and message nudges, and this skill's tool list holds neither (contradiction 3). Each worker also has a deadline: `iterplan quiet <file>` reports `deadline` when the file has not changed for `worker_deadline_minutes` (20, `data/thresholds.json`) since the worker started, and the session then replaces the worker once on the same stub, as for a failing checker; a second deadline or failure stops the wave with `E-ITER-WORKER-STALLED`. If the installed skill cannot use background Bash under its `allowed-tools` (UNVERIFIED), the session runs `quiet` at its next turn instead of being woken, the quiet rule reads 'the checker passes and the worker has returned', and a worker that never returns is caught only when the session next runs `quiet`.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; deadline per Change #76 (INV-036); `iterplan quiet` per Change #82 (A-005) --> <!-- Source: Variant 2 (sonnet:analyzer), Section 8.1 - merged per Change #35 -->

## 8. Templates

### 8.1 Markers and template classes

Run A and B syntax (dC 1): `@@NAME@@` is filled by a script before a worker starts; `{{RF_PLACEHOLDER:name}}` is filled by a worker or the session with Edit; `{{NAME}}` is filled by the handoff generator. A template never holds its own marker outside a field (P row 4). Templates live in three folders, by who fills them. `templates/` holds class A, files a worker or the session fills in place: `record.md`, `card-file.md`, `buckets.md`, `theme-additions.md` (Change 62), `links-report.md`, `qa-report.md`, `recheck-log.md`. `templates/prompts/` holds class P, worker prompts a script fills before a worker starts: `prompt-card.md`, `prompt-merge.md`, `prompt-links.md`, `prompt-qa.md`, `prompt-recheck.md`, and the check lists `qa-checks/*.txt`. `templates/build/` holds class B, files one verb builds whole in one pass: `epic.md`, `feature.md`, `story.md`, `readme.md`, `overview.md`, `message.md`, `restricted-writes.md`, `plan-record.md`, `approval-brief.md`, `publish-brief.md`, `status.md`, `drift.md`, `result.md`. A template uses only the marker of its class: `{{RF_PLACEHOLDER:name}}` and `<!-- fill -->` in class A, `@@NAME@@` in class P, `{{NAME}}` in class B. Only class A starts with `Status: incomplete`, is copied as a stub and filled in place; the flip to `Status: complete` is made by the checker verb with `--complete <file>`, only when its checker exits 0 and `iterplan quiet <file>` exits 0 (section 7.10), never by the worker. Class P and class B carry no Status line. The skill's protocol test applies the shape of the coordinator's `check_templates_stub_first` (`tests/skills/test_coordinator_protocol.py` lines 183 to 204: first line `Status: incomplete`, at least three `## ` headers each followed two lines later by `<!-- fill -->`, a last-line comment naming `Status: complete`, no dash, no absolute path) to this skill's `templates/*.md` only, and its own checks to the two sub-folders (class P: no `@@` left after filling; class B: no Status line, no unfilled `{{NAME}}`). Whether `card-file.md` and `links-report.md` fit the three-header rule is UNVERIFIED; if not, this skill's test keeps the first-line, last-line, dash and path rules for them and says why. Only `readme.md` and `record.md` carry a build time; every other generated file carries the run id only, so a one-rule rebuild no longer touches every file (63 and 169 changed files for one and three rule edits, PR 11 row "Churn").

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 --> <!-- Source: Variant 2 (sonnet:analyzer), Section 8.1 T1 to T4 - merged per Change #35 -->

### 8.2 Inventory

| Template | Class | Written to | Wave | Output | Filled by | Checker |
|---|---|---|---|---|---|---|
| `record.md` | A | `record.md` | 0 to 13 | `record.md`: run facts (config hash, writer account, the models of the session and of every worker and reviewer it started (Q11), target and ending iteration), one line per wave and verb, rulings rendered, approvals word for word, apply results, failures with the rule each produced (P rule 11), open items (P section 10, "put every open question in a file") | driver lines; the session adds failure rows | `status --final` (`ends_13`): every wave has its line, every failure row names its rule, the first line flips last |
| `card-file.md` | A | `cards/batch-<nn>.md` | 2, R | `cards/batch-<nn>.md`, one block per issue: machine data (`@@`), 21 judgment fields (section 5.2) | `prepare`, then a worker | `check cards` |
| `prompt-card.md` | P | `prompts/card-<nn>.md` | 2 | `prompts/card-<nn>.md`: role and boundary, read first, what you cover, steps, output, rules, heartbeat, return (the run B skeleton, dC 2); "fill the first card before reading further"; the vocabulary, capability tags and areas pasted from their one source | `prepare` | `prepare` refuses a prompt with an `@@` left |
| `buckets.md` | A | `plan/buckets.md` | 3 | `plan/buckets.md`: themes with ranked rows, then a Dependencies section in the grammar of `refs/dependencies.md` | `prepare merge`, then the merge worker | `check buckets` |
| `prompt-merge.md` | P | `prompts/merge.md` | 3, R | `prompts/merge.md` (adds "a theme is a category of work, not a repository", dC 1); two modes, `merge` (wave 3) and `place` (wave R), chosen by `@@MODE@@` | `prepare merge`, `prepare place` | no `@@` left |
| `theme-additions.md` | A | `plan/theme-additions/<stamp>.md` | R | `plan/theme-additions/<stamp>.md`, one block per new issue: key, theme (existing or new, with its name), reason | `prepare place`, then the place worker | `check buckets` |
| `links-report.md` | A | `plan/links/links-<nn>.md` | 4, R | `plan/links/links-<nn>.md`: one ISSUE block per issue, one PAIR block per candidate pair, the exact Formats block of run B's `XLINK-PROMPT-TEMPLATE` (dC 1) | `pairs`, then a worker | `check links` |
| `prompt-links.md` | P | `prompts/links-<nn>.md` | 4, R | `prompts/links-<nn>.md`, with the "why this check exists" paragraph (dC 1) and the authority rule (M7) | `pairs` | no `@@` left |
| `qa-report.md` | A | `qa/<target>-r<n>.md` | 4, 9, R | `qa/<target>-r<n>.md`: verdict PASS or FAIL only, the hashes under review, what was checked, one row per check, findings graded blocking (decision, missing, safety) or minor, follow-up candidates; every blocking finding carries its id and its grade, Decision, Missing or Safety | `prepare qa`, then a reviewer | `ends_4` and `ends_9`: a valid verdict, every check row filled, the recorded hashes equal the current ones, every blocking finding cites evidence, a zero-finding report says what it checked |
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
| `message.md` | B | `messages/<person id>.md` | 8, 12 | `messages/<person id>.md`, ready to paste (dC 7 pattern): opening with the iteration and its board dates, your part (goal, stories, lanes that start now), how to start (the README link on the `read_role` branch), what needs you along the way (gates that name you, between-people pairs, restricted writes you must make), links; every answer the person needs is in the message itself, never only in a linked file | `build handoffs` (draft), `publish-prep` (final, with apply results) | `check handoffs` (links, no bare number, time zone); `publish-prep` (its restricted rows equal `restricted-writes.md`); each 'what needs you' item carries its answer lines inline (HND-12) |
| `restricted-writes.md` | B | `handoff/restricted-writes.md`, `restricted-writes.md` | 8, 11 | `handoff/restricted-writes.md` (the planned rows, by `build handoffs`) and the run folder's `restricted-writes.md` (the final rows, by `apply`): why these remain; one row per write: the issue as `<repository> #<number> (<one-line title>)` with its link, the write kind, the capability it needs (Project write, or write or triage on the repository), the refusal observed (the live permission read or the API answer), the proposed person (the story's owner when their live access covers it, otherwise every person whose live access covers it) and the current read-back; no token and no bypass command; scope "board and assignment updates only" (run B `BOARD-ACTIONS-TEMPLATE-4`, dC 1) | two verbs, two different files | `apply`: rows equal the restricted apply rows |
| `approval-brief.md` | B | `approval-brief.md` | 10 | `approval-brief.md`: first line the plan code, the session's model and the reviewer's model; the target iteration's title with its resolved option id on the first lines; what yes does ('Project write not verified' first when the Project write check is `unknown`; every write by kind and repository, restricted rows, removals, blocked-by links); per-person tables; theme owners as proposed; settled without asking (every session ruling); decisions that need the owner, each with what it is, why, the recommendation and one line per answer (P step 12; H R15); left out by reason with counts; known defects (review mediums); a minimum shortfall, if any; review rounds and verdict; it ends with the exact approval line to type, built by `brief`. The shape is run B's `546-approval-brief.md` (PR 5.3; PR 9 M24: "what yes does, decisions with Yes and No lines, settled without asking, defects in the plan"; dC 8 item 7) | `brief` | `brief` recomputes every number from the plan files and refuses a decision without answer lines or a bare issue number |
| `publish-brief.md` | B | `publish-brief.md` | 12 | `publish-brief.md`: the handoff folder, the target branch role and resolved name, the exact `/sc:pr-submit --monitor 3` line (H R58), "merge only after the monitor reports every review comment handled" (PR 11 row "Process escape"), the read point, the repositories whose story text the folder carries, and one line per answer to "who publishes" | `publish-prep` | `publish-prep`: the tree hash equals the approved hash |
| `status.md` | B | `status/<stamp>.md` | `--status`, 13 | `status/<stamp>.md`: read time; per story state, pull request and ongoing work; board values against the approved list; restricted rows done or not; handoff present on the `read_role` branch or not; a "waiting on a person" table (item, what it is, what is needed, from whom, last word; the run B `waiting-on-ryan-20261203.md` shape, dC 7); a 'Checked at' line copied from the receipt of the live read this call made, never typed; the read time of each fact; the generation | `status` | `status`: rows equal approved stories; a new file per call, named by its read time (contradiction 11); the 'Checked at' line equals the receipt's read time |
| `result.md` | B | `result.md`, printed | 13, any stop | the printed result block (section 12.4) | `status --final`, or the session at a stop | `tests/skills/test_iteration_plan_return_contract.py` |
| `team.example.json` | config example | `templates/team.example.json` (shipped with the skill) | 0 | the example config, placeholders only (`<org>`, `<login>`, `<repo>`); `lib/config.py` refuses any value that still holds a placeholder (`E-ITER-CONFIG-INVALID`), so the shipped file is refused as shipped (section 4.5) | the person | `test_config.py` |

Three templates serve paths the wave table of section 3.1 does not show in its Template column: `drift.md` and `recheck-log.md` belong to wave R, and `status.md` to `--status`.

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
| G10 | Independent review | 9 | a PASS on `qa-checks/plan.txt` and `qa-checks/handoffs.txt` whose recorded hashes equal the current plan and handoff hashes | a fresh reviewer per round, with live GitHub reads | at most 2 fix cycles (3 reviews of a finding id) per loop; then the review-cap wait of section 9.5 |
| G11 | Live check | 10, 11 | `live` exit 0 right before `brief`, and again inside `apply --approved` before the first write | script | drift sends the run back to the first stale wave; a listed issue that closed is never shown or written (P rule 13); only a change in the plan projection `live/plan-facts.tsv` makes a wave stale, and a live read that leaves the projection unchanged marks no wave stale and opens no review round (section 7.5) |
| G12 | Owner approval | 10 | `ruling approve` records the approver's message, which holds exactly one approval line (section 9.6), with the time, the plan hash and the write kinds approved | the approver only, by a line typed in this session; a relayed message, a coordinator's summary or another agent's message is never consent; the session never approves | changes in the owner's answer become rulings and the run resumes at the first stale wave |
| G13 | Board write read-back | 11 | `apply --approved` exit 0: every writable row written or unchanged and read back, counts per iteration equal the approved list minus the listed skips | script | failed rows listed with the reason; a rerun is safe; restricted rows go to `restricted-writes.md` for the person who can write them |
| G14 | Publication | 12 | the person names who publishes; the tree's hash equals the reviewed and approved hash | the approver or the publisher they name; the skill commits, pushes, opens and merges nothing | the pull request goes through `/sc:pr-submit --monitor 3` (H R58), and a person merges only after the monitor reports every review comment handled |

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; G5 and G10 wait kind per Change #4 and consistency rules 6 and 8; G8 and G9 per Change #33; G11 per Change #54 (INV-001); G13 per Change #67 (INV-015) --> <!-- Source: Variant 2 (sonnet:analyzer), Section 6 rule A and Section 9 - merged per Change #20 (G7) and Change #41 (G12) -->

### 9.3 The review loop

For G5 and G10. A loop is one target (links, plan with handoffs, or a refresh) opened by one cause only: the first build or a refresh (Change 57); run B ran refresh reviews as their own loops (M19). Each round is a fresh `rf-qa` that reads the plan files, the handoff tree and GitHub live, recomputes instead of restating, and edits nothing under review. A finding is blocking only when correcting it changes a named decision, a required item is missing, or a safety boundary breaks (the run B QA report header, dC 3); minor findings are recorded and never start a fix cycle. Fixes are rulings or worker-file corrections followed by a rebuild, never edits of a generated file (P step 10: correct the card, rebuild, run a fresh reviewer). Every blocking finding has a stable id `<target>:<check-id>:<subject>`. `<target>` is `links`, `plan`, `handoffs` or `refresh`; `<check-id>` is the id of a check line (every line of `qa-checks/<target>.txt` carries an id `Q-<target>-<n>`) or a MAP or HND id; `<subject>` is a canonical issue key, a file role or a rule id, never a line number, a hash or quoted text. `prepare qa` keeps `qa/counts.tsv`, one row per id with its review count, across generations. A loop is opened only by the first build or a refresh; rulings at wave 10 and fixes continue the current loop. A refresh restarts the count only of ids whose subject inputs changed (the subject's card, rulings, plan projection row or file); every other open id keeps its count. When an open blocking id has been reviewed 3 times, `prepare qa` refuses the next round (exit 5, `E-ITER-REVIEW-CAP`).

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; finding ids and counts per Change #57 (INV-004, INV-016) --> <!-- Source: Variant 2 (sonnet:analyzer) and Variant 3 (haiku:backend), Section 9 - merged per Change #42 -->

### 9.4 No change after a PASS is exempt

A PASS names the hashes it reviewed. Any later change to the plan or the handoff tree, however small, makes the PASS stale (`ends_9`), so `brief` and `ruling approve` refuse until a new round passes. Run B fixed minors after a PASS and checked them only with `check-workmap.py`, "not independently reviewed" (dD 8, 28 Nov, 1 Dec and 2 Dec); this design does not allow that (M19: "which changes are exempt from a review (none by default)").

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 -->

### 9.5 At the cap

After the third review of a loop with blocking findings still open, `prepare qa` refuses a fourth round (exit 5, `E-ITER-REVIEW-CAP`). There is no fourth review, by ruling or otherwise (`HOW-WE-WORK.md` line 60: stop after 2 fix cycles and decide with the open blocking findings). The review gate is not passed and is never recorded as PASS. The open blocking findings head the approval brief, each with its id (section 9.3), and the session ends its message with a `DECISION NEEDED:` line whose answers are: (a) approve with `accept-findings <id>[,<id>]`, allowed only under the rule of section 9.5a (Change 58); or (b) change an input (a ruling, a card fix or `--refresh`) and rebuild, which keeps each unchanged finding's review count (Change 57). No one else can lift the cap (P rule 6).

<!-- Source: Base (original, modified) - sub-section numbered per Change #3 --> <!-- Source: Variant 2 (sonnet:analyzer) and Variant 3 (haiku:backend), Section 9 - merged per Change #42 -->

### 9.5a Accepting open findings at the cap

At the cap, if every open blocking finding is graded Decision, `brief` runs with those findings at its head, and `ruling approve` accepts a line only when its `accept-findings` names every open blocking id. `ends_9` then records `capped-accepted`, never PASS, and the accepted ids are listed in `approvals.tsv`, in `PLAN.md` section 12 and in the result block's `escalations`. A finding graded Missing or Safety can never be accepted: while one is open, `brief`, `ruling approve`, `apply` and `publish-prep` refuse with `E-ITER-REVIEW-CAP`, and the cap wait offers only answer (b) of section 9.5, a changed input and a rebuild.

<!-- Source: Base (original, modified) - invariant probe INV-009 per Change #58 -->

### 9.6 Approval is bound to what was reviewed

The **plan hash** is SHA-256 over the sorted (path, bytes) pairs of exactly these inputs: `config.lock.json`, `rulings.tsv`, `keys.tsv`, every file under `cards/` and `plan/`, `apply-plan.tsv`, and the fenced bodies (the text between `BUILT-START` and `BUILT-END`) of every file under `handoff/`. The **plan code** is its first 12 hex characters. Build verbs are deterministic, so a rebuild from unchanged inputs keeps the hash. `ruling approve` writes the approval to `approvals.tsv` (time, approver id, the message verbatim, plan hash, kinds approved, `no-publish`, accepted finding ids), which is outside the hash. Any `ruling add` after approval changes `rulings.tsv` and so the hash, and `apply --approved` and `publish-prep` then refuse with `E-ITER-APPROVAL-STALE`. The approval line is `approved ap-<run id>-plan-<plan code>`, where the plan code is the first 12 hex characters of the plan hash (Change 55), optionally followed, each after one space, by `without <kind>[,<kind>]` (write kinds of section 7.8 not to write in this run), `no-publish`, and `accept-findings <id>[,<id>]` (section 9.5). A bare 'yes', a bare 'approved' or a paraphrase is refused with `E-ITER-APPROVAL-REFUSED`, and the session prints the exact line to type. The form follows IronClaude's `cli/issue_pipeline/approval_line.py`, which a skill cannot import (package code is not installed with a skill), so `lib/rulings.py` holds its own grammar; it is not that file's regex and compares 12 of the 64 hex characters (INV-019, LOW). `apply --approved` and `publish-prep` refuse when the current hash differs (`E-ITER-APPROVAL-STALE`), so a change after the owner's yes always returns to the owner. Run B's 2 Dec board write was "Not reviewed independently" and its 7 Dec authority was a paraphrase (dD 5; PR 13 item 12); both are refused here.

<!-- Source: Base (original, modified) - sub-section numbered per Change #3; plan hash per Change #55 (INV-002) --> <!-- Source: Variant 2 (sonnet:analyzer), Section 9 G5 - merged per Change #41 -->

### 9.7 What the gates do not cover

Cards are worker judgments, so a wrong judgment that is consistent passes every script, and only the live reads of a review or the approver catch it (P section 8). The approval gate cannot prove who typed the approval line: a script cannot tell whether the approver or the session typed the words; the mitigations are the exact line, the plan code, `--by` checked against the config, and the brief telling the approver to type the line themselves. No gate watches running story agents (M23, section 11).

<!-- Source: Variant 2 (sonnet:analyzer), Section 9 - merged per Change #43 -->

