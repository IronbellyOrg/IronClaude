# Repeatable iteration planning: requirements specification
Variant: 3 | Model label: haiku | Persona: backend | Status: complete (checked 10 Dec 2026: sections 1 to 13 present, ends with its closing summary)

## 1. Skill identity
This is a proposed requirements specification, not implemented behavior. Every named script, flag, schema and error code below is proposed. Historical facts use these aliases:
- R: `procedure-review.md` beside `seed-brief.md`, especially sections 4, 6, 9, 12 and 13.
- P: `PROTOCOL-RELEASE-PLANNING.md`, the primary protocol supplied with this task.
- IC: `ic-skill-rules-and-models.md`, rules R1 to R24 and section 3.
- E: `enrichment/codebase-context.md` beside the seed brief.
These aliases identify the supplied sources, not additional authority. Unshown implementation details remain UNVERIFIED. Design choices are requirements, not claims about existing tools.

Proposed name: `/sc:iteration-plan`. Maintainer source: `src/superclaude/commands/iteration-plan.md` and `src/superclaude/skills/sc-iteration-plan-protocol/`. The command owns usage and boundaries only. Frontmatter name: `sc:iteration-plan-protocol`. Router at most 127 lines; command at most 100 lines. Read one ref per wave. Copy coordinator structure and closeout's read, judge, checked-write division, not coordinator's unbuilt bodies (R12.1 to R12.5; IC R6 to R15).

Proposed interface:
- Start: `/sc:iteration-plan --config <file> --iteration <board-option-id> [--output <directory>]`.
- Continue: `/sc:iteration-plan --resume <run-directory>`.
- Changed scope: `/sc:iteration-plan --resume <run-directory> --refresh`.
- Move: `/sc:iteration-plan --resume <run-directory> --move <request-file>`.
No `--wave`, arbitrary write flag, or `--unattended`. Scripts determine the next permitted wave. Refresh and move are mutually exclusive. Start refuses an existing nonempty output directory; resume refuses changed config until a recorded refresh resolves it.

Only a person, or a coordinator on recorded person authorization, may run this command. Never a worker. Analysis workers write only their assigned report and heartbeat. Every person wait ends with `DECISION NEEDED:` after the fixed result fields. Treat that marker as the fixed block's final line on waits, reconciling result-last with wait-last (R12.2; IC R15, R17, R18).

Installed execution uses `<skill base>`, resolved from the user-installed skill first and project `.claude/skills/` second. Installed text must never require a checkout source path. Development edits remain in the source tree; mirrors are never staged (IC R2 to R5). This brainstorm writes only its requested output file.

## 2. The hierarchy it plans
Plan existing open GitHub issues across every configured repository, not just the publication repository. This is backlog iteration planning, not a second top-down issue filer (P13; R12.10).

| Object | Local planning representation | GitHub representation |
|---|---|---|
| Epic | One owner goal and ordered feature list, one owner kickoff file | Optional reference to an existing epic issue; never create one |
| Feature | Theme/category, goal, lanes and ordered stories, one index file | Optional reference to an existing feature issue; never create one |
| Story | One executable work file for an existing issue, including route and sequencing | Existing issue with repository, number, URL and node id |
| Parent or umbrella | Context tree and membership, not executable duplicate work | Existing parent/sub-issue relation, read-only |
| Relationship | Typed edge with evidence, scope, gate and owners | Existing blocked-by or other link, read-only in this version |

Preserve actual epic/feature/story issue types and parent chains as input facts. Owner epics are planning groups, not invented GitHub types. A parent containing real independent work can be a story only through an evidenced exemption; a pure umbrella never is. Display hierarchy and links even when its parent is outside the selected set (R6.1, R9 M8, M15; P12a).

Canonical identity is `(repository full name, issue number)` plus immutable node id for writes. Configured display keys are aliases, not identifiers used to choose an API target. Every human reference includes repository, number, short title and link. The checker rejects a key mapping to two issues, two aliases for one issue, unknown keys or node-id/repository mismatches. Numeric-offset key schemes remain supported for migration, but cannot silently collide as issue numbers grow (R9 M1; R11 stale outside facts).

## 3. The wave table
All commands in this table are proposed verbs of one `iteration.py` driver. Each wave enters only with its predecessor's checked manifest. Templates begin incomplete; nothing accepts a worker's completion message as proof (P4; R4; R7.2).

| Wave | Ref read at entry | Commands and work | Template | Ends when |
|---|---|---|---|---|
| 0 Intake | `refs/intake.md` | `init`, `validate-config`, resolve identity roles, auth, fields, dates, branch/version policy, prior inputs | run record | Inputs and permitted scope recorded; missing authority stops |
| 1 Snapshot and continuation | `refs/snapshot.md` | `pull`, `key-map`, `carry-over`, `ongoing`; all repositories and all board Iterations | snapshot summary, status | Complete paginated snapshot, key map, carry-over and current-work facts checked |
| 2 Prepare and cards | `refs/cards.md` | `prepare cards`, parallel card workers, `check cards`; new batches at most 14 with large inputs isolated | cards, worker prompt | One checked card per scoped issue, evidence and all 18 judgments present |
| 3 Overlap and cross-issue | `refs/relationships.md` | `pairs`, workers, `check overlap`, `check xlink`, synthesis QA, `prepare-map-inputs`, `apply-xlink` | overlap, cross-issue, QA | Every pair accounted for; synthesis passes; owner gates preserved |
| 4 Cut and assignment | `refs/selection.md` | bucket judgment, `check buckets`, `tiers`, `select`, `split` | plan, decisions record, overrides | Every issue in or out once, dependency closure, valid owners, explained shortfall |
| 5 Build and producer check | `refs/handoffs.md` | `build-map`, `build-handoffs`, `check all`, `check handoff-regressions` | overview, epic, feature, story, README, messages | Routes, links, counts, lanes, scope, names and regression witnesses pass |
| 6 Independent review | `refs/review.md` | `prepare qa`, independent card/selection and map/handoff QA, capped fixes/rebuilds | QA prompt/report | PASS on frozen generation, or stopped at cap with findings |
| 7 Live approval package | `refs/approval.md` | `live-check`, `ongoing`, branch/version recheck, `plan-writes`, `check approval` | approval brief | Owner approves exact generation and write/publication scope; changes go back through checks |
| 8 Apply | `refs/apply.md` | `apply` dry run, approval verification, checked apply, `read-back` | apply receipt, restricted writes | Every action verified, already correct, skipped with reason, or failed explicitly |
| 9 Publish and hand off | `refs/publish.md` | `stage-publication` proposal, approved PR submission, read-point checks, `close-record` | README, owner messages, result | Approved files reachable at configured read point, messages ready, unresolved writes visible |
| R Refresh or move | `refs/refresh.md` | `refresh` or `move`, then re-enter affected waves 1 to 9 | change report, move/addendum, QA | Changed issues re-carded, every referenced PR re-read, approvals renewed where needed |

Drop blind planners and adversarial merging of selection plans: both selected nearly identical sets that tiers later replaced (P11, P12; R4 step 5b). Drop a separate decisions-agent wave: ordinary open questions stay in work with a recommended answer or named resolver. Keep a decisions record and authority classification in waves 3 to 7; removing decision QA altogether repeated a known gap (R9 M5, M7; R13.8).

Execution of story agents, release promotion, tagging and ongoing supervision are handoffs to existing skills and people, not extra planning waves. Planning analysis workers retain file-progress monitoring. This avoids importing the historical helper's merging powers into the planner (R4 steps 13a, 13b; R12.10).

## 4. The configuration file
One explicit team JSON file, schema version 1, size at most 64 KiB, closed keys and strict types. No credentials, executable strings, arbitrary command templates or implicit fallback team. This follows the validated central-file precedent, not its permissive missing-file fallback (E config precedents; R12.6 to R12.9).

| Field | Type and validation |
|---|---|
| `schema` | Integer, exactly 1 |
| `team_id`, `organization` | Nonempty stable strings; organization is the allowed GitHub owner |
| `approvers` | Nonempty list of unique member ids allowed to approve a generation |
| `timezone` | String, exactly `America/Chicago`; display timestamps include offset |
| `project` | Object: `owner` string, `number` positive integer, `iteration_field` string; resolve and record live node/field ids |
| `iteration` | Object: title template string and optional previous option id; dates always read live, target selected by exact id |
| `milestone` | Object: naming template string, optional repository version-policy references; reporting only, no milestone writes |
| `repositories` | Nonempty list of repository records below; distinct full names and key namespaces |
| `members` | Nonempty list of member records below; unique ids and logins |
| `themes` | List of `{id, description, preferred_owner}`; referenced owner must exist |
| `owned_areas` | List of `{area, evidence_selectors, owner}`; selectors are declarative path/tag/theme matches, not shell |
| `selection` | Object: optional nonnegative `minimum_stories`; fixed policy enums, no day budgets or numeric priority formula |
| `publication` | Object: repository id, relative directory, `read_role` branch-role enum; relative paths cannot escape root |
| `analysis` | Object: positive bounded concurrency, card batch at most 14, optional model policy string; no invented model default |

Repository record: `{id, full_name, key_scheme, identity_file, branch_roles}`. `full_name` must have the configured organization owner and not equal any discovered fork parent. `key_scheme` is `{kind: prefix, prefix: string}` or `{kind: offset, offset: nonnegative integer}`. Validate uniqueness against every issue and referenced PR in the pull. `branch_roles` selects roles (`daily`, `staging`, `release`, story base role), not names. `identity_file` is an input reference to the repository's branch identity data.

Member record: `{id, display_name, github_login, roles, status, capabilities, owned_areas, repository_access, can_be_assigned, capacity, light_load}`. Roles/capabilities are nonempty string lists with configured vocabulary. Status enum: `active`, `leaving`, `left`. Access maps every repository id to `none`, `read`, `push`, `admin`; absence is refused. Capacity is `{share: number 0..1, max_stories: optional nonnegative integer}`. Active assignable shares must sum to 1 within a declared rounding tolerance. Shares guide bundle assignment, never predict throughput. Light load is null or `{allowed_sizes, allowed_capabilities, forbidden_risks, max_stories}` with an explicit count ceiling.

Refuse missing members, unknown keys, duplicate logins, invalid shares, nonexistent references, unsafe paths, ambiguous board options, unverified access required for assignment and organization/fork-parent mismatch. Config access is an asserted eligibility rule; auth and live repository permission checks verify the writer separately. A configured push claim is not authorization to bypass a permission failure.

Branch names have ONE authority: the in-flight per-repository identity file. Team config references it and chooses roles. Do not duplicate literal names in team config. Until the identity schema is verified, stop branch-sensitive generation rather than invent a second schema. A temporary adapter may read an explicitly supplied role map, record its source and reject disagreement with any identity file; it must not silently fall back to a remembered branch. Identity-file shape is UNVERIFIED (R12.9; E16).

No shipped skill text or script contains a literal team member, login, organization, repository, Project number, iteration title or branch name. Those appear only in external config, discovered facts and generated outputs. Fixtures use synthetic values, never the historical team's identifiers (seed constraints; R9 M30, M34).

## 5. Factor weighing
Use deterministic tiers and sort keys, not a weighted score. No numeric weights existed in either run; the one day-based sizing table contradicted the owner's rule (R6). Numeric capacity shares and count ceilings are assignment constraints, not issue-value weights.

Selection precedence:
1. Exclude closed issues from every active owner-facing list. Preserve closed facts only in the audit archive. Pure umbrellas are context only; explicitly exempt independent parent work needs evidence.
2. Reconcile carry-over and claimed work first. Include every open ending-iteration issue unless an owner exclusion is recorded. Do not turn existing work into a fresh implementation task. If a carry-over conflicts with large-change or permission rules, retain it in the accounting with `blocked-carry-over`, and seek a scoped owner ruling rather than discard it.
3. Large architecture change is out of the normal iteration, including its hard dependents. Never add it to satisfy a minimum. A request to include it is a scope amendment requiring a new reviewed generation, not a hidden score adjustment.
4. Tier 1: ready with no unmet hard prerequisite. Tier 2: dependency-ready where every hard dependency is selected or verified complete; compute closure, not just the card's fit label. Tier 3: ordinary open questions; their presence does not lower priority or delay work. Tier 4: hold, stale, close candidate, excessive change or unmet prerequisite, with evidence.
5. Selection waves: base for tier 1; D for closed tier-2 chains; A for ordinary questions with safe recommendations; F for their dependent chains; Q for ordinary questions without recommendations, limited to XS/S/M and no large architecture change. Record larger unresolved scope as a size/policy exclusion, never as waiting for an answer. A shortfall is reported, never filled by weakening policy (R6.1; R9 M8).

Dependency record: `{from, to, kind, scope, condition, evidence}`. Kinds: `hard`, `partial`, `conditional`, `completion`, `relationship`, `umbrella`. Hard means whole-story launch prerequisite. Partial names the exact sub-scope that waits, not a whole-story start check. Conditional must state a testable condition; until resolved it is visible, not silently a hard edge. Completion constrains finishing, not launching. Relationship and umbrella edges do not order execution. A world-state wait has `{story, predicate, evidence, resolver}`. All unknown external prerequisites remain visible and cannot be declared complete without live evidence (R6.2; R9 M9, M16).

Lanes use selected stories only, ordered topologically by hard dependencies and confirmed shared-scope serialization. Cross-owner prerequisites name both owners. Same-file collision checks are required before concurrent launch; a generic relationship never serializes a theme by itself. Refuse cycles and contradictory start conditions.

Within a feature, prerequisites first, then selected work before later context, then Priority, number of selected issues unblocked (descending), complexity, size and stable canonical key. Kind order breaks otherwise equal priority: gap, enhancement, bug. Feature order follows the epic goal and recorded owner priorities, not issue count (R6.2; R10).

Priority proposals are evidence-backed reporting only. Parent links do not automatically imply content dependencies. Duplicates/overlaps propose scope settlement, not issue closure. All open questions get a recommendation or named resolver and remain in the work. Only owner holds, permissions, spend and removals are authority gates: they beat any recommendation and require explicit scoped authorization. A model cannot relabel one as an ordinary question (R9 M7; P4 rule 15 as corrected in R13.7).

## 6. Assignment by ownership and capability
Assignment is constrained matching of whole themes, not a claim that a person will finish a predicted amount. Capability data are owner assertions with evidence references, not scores inferred from someone's authorship or personality. The historical runs had no capability data file (R6.3).

Apply these rules in order, recording the winning rule per story:
1. Repository push access and required capability are mandatory. An existing assignee without either triggers a visible conflict, never permission bypass.
2. Preserve an active claim, running agent or continuing PR with its current owner; owned-area conflicts go to the approval brief. Never stop or transfer a live session automatically.
3. Apply dated explicit owner rulings, then owned-area assignments. Ordinary existing assignees stay unless a recorded departure/reallocation ruling supersedes them. An outside-team assignee is respected and listed as externally held, not counted toward team capacity.
4. Assign a whole theme to its configured owner when eligible, otherwise propose one eligible owner based on capability and share. Shared-scope/same-owner edges group work before assignment. Conflicts are explicit exceptions, not silently split themes.
5. Light-load people receive only their allowed size, risk and capability work, no dependency-heavy/shared-scope or design-shaping work by default. Never take another person's active work to fill their share. A ceiling is a ceiling, not a quota.
6. `left` members receive nothing. `leaving` members receive no new work; continuing work needs an explicit retain-or-transfer ruling. Reallocate coherent bundles to eligible owners and propose exact assignee removals. Do not blanket-remove unrelated assignments.
7. Compare count, size distribution, theme bundle and configured shares. Report imbalance; propose moving whole unclaimed themes only. Never split a theme or pad a light load merely to match percentages (R6.3; R9 M2 to M4).

One `overrides.json` holds judgments, instead of a new file for every ruling. Each row has `{id, kind, issue_or_theme, before, after, reason, evidence, approved_by, recorded_at, supersedes}`. Kinds cover selection, ownership, gate, dependency, route, scope and question. Times use US Central with offset. A script validates references and contradictory active rows. A producer cannot cite its own proposed override as owner approval. Superseded rows remain auditable.

Changing a person rebuilds split, map, handoffs, approval manifest and messages, then checks every rendered ownership field and free-text person reference. Fix the authoritative question/route source, not an isolated generated file. Existing claims are re-read before reassignment is approved (R9 M13; R7.1 owner inconsistency).

## 7. Scripts
Use Python standard-library scripts under the skill, invoked as `uv run --no-project python "<skill base>/scripts/iteration.py" <verb> --run <directory>`. One small driver dispatches fixed verbs and enforces their dependency order; it is not a new installed CLI package or a general workflow engine. Pure helper modules share validation and GitHub targeting. The model reads evidence and fills judgment fields; scripts do every count, normalization, build, check and write (R5, R12.3; IC model 2).

Common contract for every verb: schema-versioned JSON input, explicit run directory, bounded file sizes, checked keys and types, no shell evaluation. Output is named files plus a JSON receipt `{verb, generation, input_hashes, output_hashes, status, errors}`. A nonzero exit never commits a successful wave marker. Writes use run-local temporary files and atomic replacement. Worker-owned incomplete reports are never overwritten by prepare. Pure builds are byte-stable for unchanged content; generation timestamps live in manifests, not every output (R7.2; R11 churn).

| Script verb | Input contract | Output contract and rerun behavior |
|---|---|---|
| `init`, `validate-config` | Config, target option, explicit authority | Frozen config hash, resolved ids, run manifest; exact rerun checks identity, never creates a second run |
| `pull` | Config repo ids and previous snapshot id | Paginated issue/comment/field/parent/blocker/PR/branch/board snapshots with counts and source times; new immutable snapshot, publish current pointer only when complete |
| `key-map` | Complete snapshot, key schemes | Bijective key map including cross-repository references; deterministic, refuses collision |
| `carry-over`, `ongoing` | All board Iterations, current set, PR links, configured local workspace evidence | Status and continuation records, missing evidence marked UNVERIFIED; rerun replaces derived facts, never removes owner rulings |
| `prepare` | Manifest, templates, accepted reports | Input files, bounded batches, stubs, prompts for cards/overlap/xlink/recheck/QA; creates missing work only, input change creates a new revision |
| `pairs` | Cards, titles, paths, identifiers, references, prior pairs | Deduplicated candidate pairs and whole-bucket slices; never overwrites completed reports; uses two shared meaningful title words for recall |
| `prepare-map-inputs`, `apply-xlink` | Checked cards/buckets then checked adjustment rows | Derived dependency, owner and question inputs; apply after preparing inputs; replay replaces derivation, never appends duplicate rows |
| `check` | Target type, source manifest, output paths | Structured violations for every file, including placeholders/counts/references/evidence/gates/closure/lanes/ownership; read-only and repeatable |
| `tiers`, `select` | Cards, dependencies, carry-over, exclusions | One decision row per issue: tier, wave, in/out, reason enum and evidence; deterministic closure, explicit unmet minimum |
| `split` | Selected set, team capabilities/access/shares, overrides | Owner per story, rule won, conflicts and bundle balance; never generates a silent ownership exception |
| `build-map` | Checked selection, split, typed edges/questions/gates/routes | Canonical `work-map.json` and human plan/overview; validates every input hash and stable ordering |
| `build-handoffs` | Map, templates, branch-role resolution, local decision amendments | Epic/feature/story files, README/messages and action lists; refuses unimported hand edits to managed output |
| `live-check`, `plan-writes` | Exact generation, live issue/PR/board state | Drift report and finite before/after action list; no network mutations; rerun invalidates approval if action digest changes |
| `apply`, `read-back` | Approved action digest and current authorization | Per-action journal and verified receipt/restricted list; exact desired state is a no-op; uncertain results are read, never blindly repeated |
| `refresh` | Existing run, new pull, accepted judgments, overrides | Added/changed/closed delta, new cards/rechecks, refreshed PR facts and known keys; preserves carry-over and owner amendments |
| `move` | Checked request: issue keys, target iteration/person, reason, owner authorization | Proposed delta, snapshot and addendum; routes through selection, checks, approval, apply and publication, not a separate writer |
| `stage-publication`, `close-record` | Checked package plus approved destination | Publication diff manifest, delivery proof and final result; no direct merge, no completion while actions lack a final disposition |

Run layout proposed under `.dev/iterations/runs/<run-id>/`: `run.json`, `config.json`, `events.jsonl`, `snapshots/`, `inputs/`, `cards/`, `relationships/`, `overrides.json`, `plan/`, `qa/`, `approvals/`, `apply/`, `handoffs/`, `messages/`. Output override relocates the entire private run root. A separate configured publication directory receives only approved handoffs, not raw comments or private config. This is a design choice; existing run-home policy is UNVERIFIED (R13 unverified items).

`run.json` contains schema, run id, generation, current wave, config/identity/template hashes and checked receipts. `events.jsonl` records starts, failures, fixes, decisions and completion with Central timestamps. One process holds a run-local exclusive lock. Stale lock recovery first proves no writer remains; never delete a lock just because it is old. Independent runs use separate temporary directories, not shared fixed `/tmp` names.

Resume detects `started` without checked completion, missing outputs, digest mismatch, incomplete reports or `intent` without verified apply receipt. It rechecks those units, keeps accepted immutable inputs, invalidates downstream generations and never infers success from file age alone. After a crash, live drift is checked before proceeding. No batch-wide rollback: verified actions stay recorded and remaining actions resume safely. Rate-limit/auth/pagination failures leave the old complete snapshot current, not a partial replacement (R7.2 to R7.4).

## 8. Templates
One template per output type, with a checker, not a new template per iteration/person/repository. Every authored report begins `Status: incomplete`; workers fill sections in place and complete last. Templates cannot contain their own placeholder marker as an example. Structured data use schemas rather than prose templates (P4 rules 2 to 5; IC R19).

| Template | Required content |
|---|---|
| `run-record.md` | Inputs, scope, chronology, findings, fixes, authority and unresolved items |
| `card.md` | Machine issue facts plus P's 18 judgment fields; typed dependencies, questions and evidence links |
| `worker-prompt.md` | Role, write boundary, read-first list, assigned keys, ref definitions, steps, output, heartbeat and return path |
| `recheck.md` | Changed source facts, old/new judgment and evidence; unchanged fields retained |
| `overlap.md` | Canonical pair ids, verdict, scope settlement, owners and evidence |
| `cross-issue.md` | ISSUE/PAIR coverage, proposed `add-dependency`, `add-overlap`, `same-owner` adjustments, authority gates |
| `qa-prompt.md`, `qa-report.md` | Frozen generation, live checks, consequence grading, PASS/FAIL, evidence, findings and rerun scope |
| `plan.md` | Counts by scripts, full hierarchy, in/out reasons, dependencies, assignment rules, branch/version report, unresolved facts |
| `decisions.md` | Dated owner rulings and ordinary in-work questions, recommendation, resolver, impact, gate type |
| `owner-overview.md` | Owner, epic goal, feature (category), story title/link, priority/order/lane, current work, gates |
| `epic.md` | Owner kickoff, goal, feature links, cross-owner coordination, allowed actions and no-merge boundary |
| `feature.md` | Theme goal, ordered stories, lanes, shared scope and completion conditions |
| `story.md` | Repo/id/title/base role and resolved branch, start checks, partial-scope constraints, continuation route, scope, answers, workflow and result |
| `README.md` | Package revision, configured read point, delivery state, navigation, workflow ref and regeneration/edit instructions |
| `message.md` | Paste-ready owner message, links, setup/start steps, current facts, what needs that person |
| `approval-brief.md` | Exact generation/actions/publication, what yes changes, what no changes, recommendation, restricted writes, defects and omissions |
| `status.md` | Current issue/PR/delivery facts and evidence times, ongoing work, remaining work, chase list with requested action |
| `move-addendum.md` | Previous/target iteration/person, reason, affected files, renewed approval and delivery note |
| `apply-receipt.md`, `restricted-writes.md` | Per-action before/desired/observed values, disposition, writer capability, executable next action for an authorized person |

A shared published `workflow.md` holds the routing rules once. Every story still embeds its exact route, start checks and next actions, and explicitly instructs the agent to read that one version-pinned ref before execution. Do not make agents reconstruct their route from four documents. Routes come from the installed claim skill/routing guide and owner amendments; brainstorm and design remain mandatory for code work, and no generated next-steps file overrides owner scope. Publish the ref alongside stories and verify all links (R9 M16, M17, M33; R11).

All owner-facing text uses Central time, plain English, no bare issue numbers and no long dash characters. Questions give what, why, options and recommendation, one answer per line; answers must be in the message, not buried in a linked file. Never label merged work delivered without the configured read-point proof (R9 M21, M25, M27).

## 9. Gates
Required gates, in order:
1. Intake verifies scope, auth identity, repository targeting, branch-role source, board dates and field ids. Every repository-targeted `gh` command explicitly names that repository; organization/Project API targets explicitly name the configured owner. No parent-repository interactions or Orca link flags (R12.6).
2. Producer checks every output before review. Include the 20 work-map check families, reference preservation counts through normalizers, all-tier accounting, owner text consistency, route/scope completeness and handoff negative witnesses. Checker bugs require both a good-input test and a bad-input witness before acceptance (R7.1, R7.2; R9 M14, M34).
3. Cross-issue synthesis is independent. Its reviewer checks proposed edges and authority classification before the plan consumes them. Independent card/selection and map/handoff reviewers did not produce the reviewed generation; they receive frozen files and live read permission, no write authority. An independent reader must check judgment, not only consistency (P8; R9 M6).
4. Review at most an initial pass plus two fix cycles per target/generation. At the cap, stop with unresolved findings, no approval-ready claim, board write or publication. Owner may explicitly authorize another bounded review round; that does not itself accept a defect. No late-change exemption. Refresh opens a new scoped loop, not a way to reset the cap on the same unresolved finding (R9 M19).
5. Immediately before owner presentation and apply, re-read every selected issue, every PR named by any card, parent/sub-issue links, actual blocked-by links, board Iterations, assignees, related current work and branches. New/changed issues trigger refresh; closed issues leave active lists. Semantic drift invalidates approval; harmless observed metadata is logged. No arbitrary snapshot-age rule substitutes for these reads (R6.1; R9 M12, M22).
6. Owner approves exact generation digest, action digest, removals, publication destination and scope. A logged typed decision is necessary; an agent notification or a general resume instruction is not. Separate planning approval from permission/spend/removal gates in stories. Approval records include approver, exact quoted instruction/evidence, Central time and digest (R13.12).
7. Apply checks that approval still matches, reads before every mutation and reads after. A mismatch is a nonzero result. Permission denials are restricted dispositions, not success. Verify delivery at the configured read role after publication; a merged PR alone cannot pass delivery (R9 M18, M21).

Planning-worker monitoring uses file progress and heartbeat: observe every 60 seconds, allow 15 minutes for reading, nudge once, replace after 10 more minutes without progress. Preserve output and resume placeholders; replacement failure escalates. Completion needs checker PASS and a stable accepted digest with file quiet for 90 seconds. This chooses P's slower ladder to avoid the observed premature nudges (P9; R13.3). This is not a story-agent supervisor.

Only an authorized person may merge publication or story PRs. The planner may prepare/submit the approved publication through `/sc:pr-submit --monitor 3`, but never merges, promotes releases, answers permission prompts, stops sessions or launches implementation agents. A human early merge cannot be prevented by prose: delivery remains incomplete until required reviews and repairs pass (R11 process escape; R12.10).

## 10. Outputs
Required outputs: one checked plan and decisions record, owner overviews, canonical work map, approved action list, write/read-back receipts, restricted-writes list, published epic/feature/story package and paste-ready owner messages. Every count is generated, every unresolved item has a disposition, every human reference includes its title and repository (seed success criteria; R9 M15, M18, M25, M27).

Only these GitHub mutations are allowed in this version after approval:

| Mutation | Exact input contract | Read-back and rerun contract |
|---|---|---|
| Add issue to Project | Approved repository/issue/node id and Project id, expected absent membership | Query membership first; reuse existing item id. After ambiguous failure, query again before retry. Duplicate membership or wrong issue id fails |
| Set Project Iteration | Approved item id, field id, target option id and prior observed value | Query current field before writing. Already desired is a no-op. A third value is drift, never overwritten. Query afterward and compare exact option id |
| Add assignee | Approved canonical issue, login and observed assignee set | Login must be eligible and live issue open. Add only missing approved login; preserve unrelated assignees. Verify login in response and independent read |
| Remove assignee | Exact issue/login, explicit removal authority and observed set | Remove only that login if present. Absence is a verified no-op. Unrelated new assignees remain untouched; read whole resulting set back |

Action id derives from generation, canonical issue, operation and desired value. Journal statuses: `intent`, `verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed`. Persist intent before network call, then observed evidence. Resume re-reads intent-only actions: desired means verified, original means retry once, third state means stop that action for review. Continue independent actions but return partial/nonzero for failures or mismatches; no automatic reverse writes. There is no claimed cross-issue transaction or blind retry on a timeout (R9 M18; P13).

Restricted report includes exact issue title/link, operation, required capability, observed refusal, proposed authorized owner and current read-back. It contains no token or guessed bypass command. Closed skips are auditable but excluded from active owner work lists. Planned/action/verified/restricted/closed counts must reconcile. Where milestones are reported, read membership live and compare it to the approved set before quoting counts; do not confuse whole-milestone totals with selected stories (R9 M32).

Non-goals: writing Priority, milestones, blocked-by links, labels, comments, issue bodies, new epic/feature/story issues, ClickUp, bulk session operations or release tags. Show proposed changes in the plan for a separate authorized workflow. Reading blockers remains mandatory despite not writing them (R9 M28; R12.10). Publication PR submission is the only additional outward operation and is separately approved; existing repository PR-target rules still govern.

Published output is reproducible from map, overrides, decision amendments and templates. Managed files say where to edit. Before regeneration, compare their hashes to the last manifest: unexpected hand edits stop with an import-amendment request, never disappear. Import approved human decisions into source amendments and rebuild. Messages cite the verified published read point and revision, not an assumed branch. Rebuild notices identify which running leads must reread changed instructions (R9 M21, M29; R11).

## 11. Coverage of gaps and contradictions
Every gap below is from R9. Section references identify requirements above, not claims of implementation.

| Gap | Coverage or deliberate non-goal |
|---|---|
| M1 Multiple repositories and keys | 2, 4, 7: one repository registry, canonical identity, collision checks |
| M2 People and access | 4, 6, 10: arbitrary member list, access eligibility, restricted actions |
| M3 Light load | 4, 6: explicit filters/count ceiling, never padded |
| M4 Leaving person | 4, 6, 10: no new allocation, bundle transfer, exact authorized removals |
| M5 Decisions step | 3, 5, 8: drop separate agent, retain questions, recommendations and gate review |
| M6 Cross-issue | 3 wave 3, 7: candidates, slices, typed adjustments, synthesis gate |
| M7 Owner gates | 5, 9: first-class authority classification, recommendation cannot bypass |
| M8 Complete selection | 5, 7: all-tier accounting, D/Q rules, live umbrellas, exclusions |
| M9 Dependency grammar | 5: hard/partial/conditional/completion/world-state/external semantics |
| M10 Carry-over | 3 wave 1, 5, 7: all Iterations, open predecessors preserved, route/status required |
| M11 Mid-run moves | 1, 3 R, 7: request file uses normal approval/apply/addendum flow |
| M12 Ongoing work | 3, 6, 7, 9: PR/workspace evidence, continue route, missing scope stops build |
| M13 Lanes and name changes | 5, 6: selected-only topological lanes, source rebuild and reference scan |
| M14 Producer check | 7, 9: checker per file, deterministic checks before reviewer |
| M15 Multi-repository handoffs | 2, 8, 10: owner epic, feature, story, base branch and access fields |
| M16 Publication regressions | 8, 9, 12: partial-scope and route-precedence negative witnesses |
| M17 Mandatory brainstorm/design | 8, 12: route source and mandatory planning tests |
| M18 Checked board writes | 7, 10: finite actions, dry run, intent journal, read-back fails nonzero |
| M19 Review cap | 9: two fixes, explicit extra-round authority, no late-change exemption |
| M20 Model pin | 4, 13 Q8: no silent fixed historical tier; owner-supplied policy validated, actual model recorded |
| M21 Delivery read point | 4, 9, 10: role-resolved publication read point, content/revision proof |
| M22 Complete refresh | 3 R, 7, 9: changed cards, every named PR, keys, carry-over preserved |
| M23 Story supervision | Deliberate non-goal: 3 and 9 hand off to coordinator; planner monitors only its analysis workers |
| M24 Status/chase/approval | 8: templates with current facts and explicit requested action |
| M25 Owner formatting | 2, 8: titles/links, Central time, epic-feature-story tables, answer lines |
| M26 Evidence-based estimates | Deliberate non-goal: 5 and 13 Q3 preserve count/size policy, no time projections |
| M27 Owner messages | 8, 10: stored paste-ready messages with verified links |
| M28 ClickUp | Deliberate non-goal: 10, separate authorized workflow avoids second write surface |
| M29 Human amendments | 6, 10: source amendments and managed-file hash refusal |
| M30 Branch identities | 4: role references only, identity adapter must be verified |
| M31 Conflicting specs | This document is one normative proposal; contradiction table below fixes precedence |
| M32 Milestone counts | 10: live selected-versus-milestone reconciliation, no milestone writes |
| M33 Duplicated workflow | 8: version-pinned shared ref plus per-story exact route/checks |
| M34 Untested stale scripts | 7, 12: parameterized verbs, fixture suites and no team/iteration literals |

Contradictions numbered as in R13:

| # | Settlement |
|---|---|
| 1 Umbrella | Pure parent never executable, independent parent work requires an evidenced exemption (2, 5) |
| 2 Two/three title words | Two meaningful shared words nominate a pair; reviewer evidence decides relation. Recall matters more than threshold precision (7) |
| 3 Watchdog ladder | Observe every 60 seconds, nudge at 15 minutes, replace after 10 more; no early ten-minute replacement (9) |
| 4 Large architecture | Exclude normal run and dependents; only a reviewed scope amendment changes that policy, never minimum padding (5) |
| 5 Estimates | No day/time capacity projections; size/count/share reporting only. Evidence-based forecasting stays a separate owner decision (5) |
| 6 Blocked-by reader | Treat P's no-reader claim as obsolete per R12.10. Read live blockers and verify current claim behavior before handoff; never duplicate the claim implementation |
| 7 Rule 15/holds | Ordinary questions never gate; explicit holds, permissions, spend and removals always gate the affected action (5) |
| 8 Decisions agent | No separate decision wave; full question inventory and authority QA remain mandatory (3) |
| 9 Build order | Driver enforces prepare-map-inputs before apply-xlink; replay replaces derived data instead of append/reset hazards (7) |
| 10 Counts/ids | Discover inventories from manifests and tests, never copy historical script counts or PROCESS step ids (7, 12) |
| 11 Duplicate status files | Each status has actual source/check timestamps and generation id; no redated copy without fresh reads (8) |
| 12 Renewed authority | Resume is not mutation authority. Exact digest approval must be evidenced; historical renewal wording remains UNVERIFIED (9) |
| 13 Feature layer | Publish all three layers, with optional links to existing GitHub objects and no invented issue creation (2, 8) |

Remaining source uncertainties do not become defaults: unknown historical data writers, unfinished QA verdicts, unread xlink rulings and ClickUp state stay UNVERIFIED. This specification depends on the supplied review's evidence boundaries, not a claim that every raw transcript was read (R2, R13 unverified items).

## 12. Test plan, error codes, result block, registration checklist
Tests ship with the skill. Use offline fixtures first, mocked command execution for contract tests, and a separate opt-in authorized live smoke test. No test may contact a real configured team by default. Requirements follow IC's paired negative-test pattern and R9 M14, M16, M18, M34.

Required test groups:
- Static command/skill tests: frontmatter, exact Activation, STOP placement, minimum tools, 127/100 line ceilings, lazy refs/wave exits, boundary equality, never-worker registration, error table bidirectionality, result block on success and early stop, wait-last marker, dual-surface precedence. Allowed tools add Task/Agent and Skill only when the actual dispatcher needs them; justify any monitoring tool. Every literal Orca command must appear in an allow table with deny tests (IC R1 to R24).
- Config: absent/wrong type/unknown key/oversized file, conflicting aliases, duplicate login, unsafe path, unknown role, ambiguous iteration, bad shares, incomplete access, forged fork-parent target and branch-identity disagreement. Never infer credentials or capabilities.
- Pull/identity: more than one API page, duplicate/missing rows, repeated issue numbers in different repositories, growing offset collision, missing parent data, organization-field versus board-field distinction, transient auth/rate failure. A failed pull must leave the prior complete snapshot current.
- Selection: all four tiers accounted once, hard closure/cycle, partial/conditional/completion edges, external blocker, non-gating ordinary question, owner gate, large change in any tier, umbrella exemption, closed removal, carry-over plus exclusion conflict, unmet minimum.
- Assignment: area/claim/theme conflicts, outside-team assignee, no push access, light-load rejection and no padding, leaving member transfers, same-owner bundle conflicts, name change across every generated output.
- Rebuild: empty refresh batch, new/edited/closed issue, PR merged into a non-delivery branch, every referenced PR re-read, carry-over preservation, key list rebuild, reference-normalizer input/output counts, unchanged rerun byte equality and dependency-order enforcement.
- Handoff: old known bad witnesses must fail, regenerated equivalents pass. Test whole-story versus partial launch checks, owner route precedence, mandatory brainstorm/design/planning, continued PR scope, all feature links, story count, dynamic owner count, actual-blocker preflight, no stale iteration literals. Do not pin historical three-epic counts (R11).
- Approval/apply: dry-run produces zero mutations; missing/stale/forged approval rejected; closed/read-only skip; identical state no-op; third-state conflict; timeout after successful add; invalid login response; assignee removal preserves others; read-back mismatch nonzero; action journal interrupted after each mutation boundary and safely resumed.
- Publication/amendments: hand edits refuse rebuild until imported, no timestamp-only churn, wrong read branch or missing files remain undelivered, early human merge does not claim review success, messages contain correct generation and paste-ready answers.

Proposed error codes and process exits:

| Code | Exit | Meaning and required behavior |
|---|---|---|
| `E-ITER-INPUT` | 2 | Invalid config/usage/schema/identity: stop before analysis |
| `E-ITER-SCOPE` | 2 | Unapproved organization/repository/path or worker invocation: refuse |
| `E-ITER-READ` | 3 | Incomplete live data/auth/rate failure: retain complete snapshot, retry later |
| `E-ITER-CHECK` | 4 | Bad generated file, relation or accounting: fix source and rebuild |
| `E-ITER-REVIEW` | 5 | Review cap with unresolved findings: person decision required |
| `E-ITER-APPROVAL` | 6 | Missing authority or digest mismatch: wait, no outward action |
| `E-ITER-DRIFT` | 7 | Current state differs materially: refresh and renew approval |
| `E-ITER-APPLY` | 8 | Mutation/read-back failed or uncertain: partial receipt, resume by read |
| `E-ITER-RESTRICTED` | 9 | Authorized plan includes actions writer cannot perform: list and hand off |
| `E-ITER-DELIVERY` | 10 | Publication not verified at read point: not delivered |
| `E-ITER-LOCK` | 11 | Another writer or uncertain stale lock: no concurrent mutation |
| `E-ITER-AMENDMENT` | 12 | Unimported manual output changes: preserve and import before rebuild |

Exit 0 means completed requested phase with every item settled, not necessarily that an iteration has been delivered. Every invocation prints the same bounded final block, including stops:

```text
iteration_plan_return:
  status: complete | partial | stopped | waiting
  run: <absolute run directory>
  generation: <digest>
  phase: <wave>
  counts: <selected, excluded, verified, restricted, failed>
  artifacts: <plan, approval, receipt, publication manifest>
  errors: <zero or more E-ITER codes>
  next: <one exact next action or none>
```

On a person wait append `DECISION NEEDED: <specific choice>` as the block's final line. `complete` at review means a checked proposal, not authority to write. Delivery status is separately present in the publication manifest.

Registration checklist, for later implementation only (R12.4, R12.5; E22 to E24): design document; source command/skill/refs/scripts/templates; own command/protocol/return/script tests; routing table and recommendation tests; WORKER-CONTRACT never-list and turn marker tests; user/developer command guide; CHANGELOG; core HOW-WE-WORK and its recommendation copy. Apply NOTICE/provenance only if adopting code. Verify whether this skill needs a plugin mirror, currently UNVERIFIED. Run sync-dev and verify-sync, never stage mirror output. Check all R1 to R24, including eval-workspace destination and contributor eligibility. No new planner agent or independent issue filer. None of these implementation or registration actions are performed by this brainstorm.

## 13. Open questions
These are design decisions for the owner, not excuses to block ordinary stories. Recommendations above are explicit provisional choices for comparison, not owner approvals. No source names this skill or its flags, weights or config shape (seed open questions; R10).

1. Name and interface. Options: one `iteration-plan` command with resume/refresh/move, or separate commands for planning and maintenance. Recommend one command with fixed verbs behind it: one approval journal and no competing write paths. Source: R5 script duplication; IC R6, R7.
2. Numeric factor weights. Options: arbitrary weighted score or tiers with deterministic sort keys. Recommend tiers: evidence shows no prior numeric formula, and a score could hide a permission or dependency failure. Source: R6.
3. Capacity and forecasts. Options: day forecasts, evidence-based hour projections, or count/size/share ceilings only. Recommend the last for this skill. The first two require separate forecasting inputs and could reintroduce the rejected capacity cut. No time or capacity estimate in days is permitted here. Source: R6.3, R9 M26, R13.5.
4. Question handling. Options: restore P's decisions agent, or questions in work with authority QA. Recommend the latter, while retaining a readable decisions record. It matches run B without copying its missing decision-level check. Source: R4 step 7, R9 M5, M7.
5. Cross-issue analysis. Options: optional when small or always required with an empty checked result allowed. Recommend required: missed scope/authority contradictions matter even with few issues; an empty candidate set makes the pass cheap. Source: R9 M6.
6. Worker kinds. Options: many specialist definitions or reuse analyst and independent QA roles with typed prompts. Recommend two existing roles, with card, overlap, xlink and recheck prompt kinds. No new planner agent. Source: P3, P12; R12.10.
7. Write scope. Options: four board/assignment mutations only, or also Priority/milestone/blockers/ClickUp. Recommend the narrow set in section 10. It covers run B's core delivery while avoiding unverified or separately owned adapters. Retain proposed field/link changes as read-only plan data. Source: R9 M18, M28; R13 unverified writers.
8. Model policy. Options: fixed historical tier, team-configured policy, or no constraint. Recommend an explicit optional team policy plus actual-model evidence, with no historical tier literal in shipped code. Owner must settle this before implementation acceptance because P demanded a pin but run B violated it; do not claim either source silently wins. Source: R9 M20, R13 context; P2.
9. Branch identity integration. Options: wait for verified identity schema or ship a competing map. Recommend verified adapter to the identity file; allow only a clearly recorded temporary input adapter, never duplicate branch names. The concrete identity schema is UNVERIFIED. Source: R12.9; E16.
10. Run and publication homes. Options: run next to team planning inputs, or `.dev/iterations/runs/` in the invocation checkout with explicit publication destination. Recommend the latter default with output override. Raw evidence stays private; publication gets only handoffs. Existing policy for this location is UNVERIFIED. Source: R12.7; R13.
11. Human edits. Options: protected editable regions in generated files or import decisions into source amendments. Recommend source amendments with hash refusal. It is simpler than a two-way text merger and makes rebuild loss visible. Source: R9 M29; R11.
12. Supervision and merges. Options: planner becomes long-running execution coordinator or hands off after delivery. Recommend handoff to existing coordination/release workflows, never planner merge authority. Historical helper merges are not a safe reason to add that power. Source: P13b; R9 M23; R11 early merge.
13. Large changes and umbrellas. Options: historical permissive exceptions or strict default exclusion. Recommend strict exclusion of pure umbrellas and large architecture changes, with a new reviewed scope amendment for exceptional independent work, never padding. Source: R13.1, R13.4.
14. Skill size and driver. Options: small skill plus in-skill Python driver, or a new package CLI. Recommend in-skill driver and lazy refs. There is no demonstrated cross-skill reuse requiring a new installed command surface. Source: R12.1 to R12.3; E skill layout.
15. Plugin distribution. Options: source/install only or plugin mirror as well. Recommend follow the repository's confirmed registration policy at implementation time, not guess from eight existing mirrors. Mirror requirement remains UNVERIFIED. Source: R12.4.

Smallest complete proposal: one thin command, one protocol router, lazy refs, two analysis roles, one tested mechanical driver, one config file and one run journal. Deliberately skipped: new issue filing, forecasting, ClickUp, release automation, session control and merges. Nothing was built, run against GitHub or approved for publication by this variant.
