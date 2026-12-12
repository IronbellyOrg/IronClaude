# Iteration ClickUp design specification

Backend lens: API contracts, data integrity, repeat-safe writes and recovery.

## 1. Purpose, name, place and invocation

This is a design, not a built skill. Every new path, flag and local data field below is a proposed contract, not a claim that it exists.
No ClickUp request, GitHub request, installation or executable-source change was made for this design; only this specification was written.
The governing source is `variant-brief.md` beside this specification.
The repository root for relative source paths is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill`.
The planning design is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`.
The ClickUp evidence directory is `/home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/`.

Keep the name `/sc:iteration-clickup`: it says both the input and the destination.
It turns a completed iteration plan into short ClickUp feature items and person tasks, then settles the previous iteration without losing time records.
It never plans work, changes a GitHub issue, commits, stages, pushes, opens a pull request or deletes a ClickUp item.
The planning skill remains a non-writer to ClickUp; this nested skill alone performs this iteration publication.
That boundary does not claim that no other existing skill writes ClickUp: `src/superclaude/skills/sc-issue-protocol/SKILL.md` explicitly assigns ClickUp tasks during an issue claim.

Proposed kept source layout:

```text
src/superclaude/commands/iteration-clickup.md
src/superclaude/skills/sc-iteration-clickup-protocol/
  SKILL.md
  refs/intake.md  refs/snapshot.md  refs/rollover.md  refs/text.md
  refs/approve.md  refs/apply.md  refs/resume.md  refs/result.md
  refs/files.md  refs/errors.md
  scripts/iterclickup.py
  scripts/lib/clickup.py  scripts/lib/state.py
  scripts/lib/plan.py  scripts/lib/render.py
  templates/rollover-review.md  templates/item-text.md  templates/qa.md
  templates/build/preview.md  templates/build/rollover.md
  templates/build/result.md  templates/team.example.json
  data/schema.json  data/vocabulary.json  data/api-contracts.json
```

The command is thin, at most 100 lines; Activation invokes `sc:iteration-clickup-protocol` before STOP rules.
The protocol router is at most 127 lines; each lazy-loaded ref is at most 60 lines.
These budgets and source layout follow the planning design, sections 3, 4 and 13, not a claim about an existing new file.
Activation names both `~/.claude/skills/sc-iteration-clickup-protocol/SKILL.md` and `.claude/skills/sc-iteration-clickup-protocol/SKILL.md`, installed skill first.
Runtime instructions use `<skill base>`, never a checkout's `src/superclaude/` path.
Scripts use the existing issue skill's `uv run --no-project python` execution pattern.
Minimal protocol tools are Read, Write, Edit, Bash and the installed Agent/Task tool name verified at build.

Proposed command flags:

| Flag | Meaning |
|---|---|
| `--plan-run <absolute path>` | Required for a new run: completed planning run, with its record, map and reviewed handoff tree |
| `--iteration <id>` | Required for a new run: immutable iteration identity, checked against the plan |
| `--config <absolute path>` | Optional ClickUp team file or one-level pointer; otherwise use this skill's default config location in section 11 |
| `--previous <absolute path>` | Optional explicit previous published handoff folder; omitted only when the team file resolves exactly one |
| `--resume <absolute run path>` | Continue an existing run after recomputing its hashes and reconciling uncertain writes |
| `--status <absolute run path>` | Read and report live state, but make no remote write |
| `--refresh` | With resume only: take fresh snapshots and make a new preview generation |

New-run flags cannot accompany resume or status; unknown flags and conflicting modes refuse before work.
There is no direct wave flag, force-create flag, token flag or approval-bypass flag.
There is no `--unattended` mode in the first complete version: it is a person/coordinator command, never a dispatched worker.
An unattended invocation is refused, not silently converted to an attended writer.
The planning design already rejects unattended workers and uses a person or coordinator, section 3.
A person may run this skill, or a coordinator may run it while carrying the person's exact scoped authorization and quoted approval.
An ordinary subagent, a dispatch brief and an approval file do not provide that authority.

The shared planning parameter is `clickup_skill`, default `iteration-clickup`; `none` skips the call.
The planning design section 6 now contains that field and its validation pattern.
Planning resolves the public command name `/sc:<clickup_skill>` through the installed command's Activation, rather than guessing a protocol folder from the parameter.
It checks the installed command and project command surfaces and invokes the resolved protocol through Skill.
No planning wave hardcodes the default command name.
Section 9 defines the input and return contract and the complete-record ordering.

## 2. Inputs, run folder and every file written

The preferred input is the completed planning run, not a reconstruction from Markdown headings.
Its authoritative membership is `plan/map.json`, with the handoff tree and planning input hashes.
The planning design sections 7.2, 8 and 11 define tasks, `merged_from`, map and handoff outputs.
An approved task merge stays merged: the nested skill does not create the source task again.
The published Iteration 3 and 4 JSON files use older shapes; they require an explicit legacy adapter, never silent schema guessing.
The old shape is visible in `.dev/iterations/iteration-3/stories.json` and `.dev/iterations/iteration-4/stories.json`.
New-run intake checks the planning record says complete, the iteration agrees, all linked files exist, and story keys are repository-qualified and unique.
A pending planning review or an incomplete record is a stop, not permission to publish a partial plan.

Use `<run_root>/<team>/<iteration>/<run-id>/`, outside all checkouts, defaulting to a sibling private state root to the planning run root.
The person sets `run_root` explicitly in the ClickUp team file; no raw snapshots are published to a repository.
A stable `<state_root>/<team>/mapping.json` spans all iterations and runs, so a new run cannot hide an old receipt.
The same team state root must be shared by every authorized writer; an inaccessible ledger means no writes.
Only one writer holds the team lock, across the mapping, journal and current run.
The lock is a local serialization control, not proof that another machine or a person cannot edit ClickUp.

Every output and its owner follows this registry; backups and generation directories remain on disk:

| File | Writer and format | Reader and purpose |
|---|---|---|
| `manifest.json` | intake script, JSON | all verbs: source absolute paths, hashes, team and iteration identities, run id |
| `config.lock.json` | intake script, JSON, no secret | all verbs: immutable effective settings |
| `state.json` | state helper, atomic JSON | resume: step results, generation, manifest and preview hashes |
| `record.md` | driver, generated Markdown | person: concise run history, decisions, blockers and safe resume action |
| `snapshots/github-<generation>.json` | snapshot script, JSON | rollover worker and pre-write check: live state and evidence for all old and new stories |
| `snapshots/clickup-<generation>.json` | snapshot script, scrubbed JSON | diff and reconciliation: complete in-scope inventory, page accounting and fetched time |
| `snapshots/target-<generation>.json` | snapshot script, scrubbed JSON | config validation: target identity and verified capabilities |
| `legacy-import.json` | import script, JSON | mapping checker: old receipt provenance and uncertain identities |
| `rollover-review.md` | worker fills driver-created template | checker and independent reviewer: story outcomes with quoted evidence |
| `texts/<local-key>.md` | worker fills template | renderer: what, why and acceptance wording only |
| `prompts/<job>.md` | driver renders prompt template | restricted worker: exact inputs and its allowed output stubs |
| `qa.md` | fresh reviewer fills template | driver: PASS or FAIL, blocking findings and notes |
| `preview.json` | renderer, canonical JSON | approval checker and apply: exact proposed payloads, actions, dependencies and preconditions |
| `preview.md` | renderer from `preview.json`, Markdown | owner: all text, target, counts, exclusions, every proposed change and exact approval lines |
| `rollover.md` | renderer from checked decisions, Markdown | owner: one row per old/new story and one aggregate action per ClickUp task |
| `hand-made.md` | renderer, Markdown | owner: every unmapped task, links and explicit proposed actions, default leave |
| `approvals.tsv` | approval recorder, append-only TSV | apply: scoped confirmation channel, quote, identity, time, digest and invalidations |
| `operations.jsonl` | apply, append-only JSON records | reconcile and receipt: intent before request, observed result afterwards |
| `mapping.json` in team state | state helper, atomic JSON | every run: issue-to-item index, item identities and write intents; never model-written |
| `receipt.json` | driver rebuilds from durable journal and read-backs | owner and future runs: verified, pending, failed and unknown actions; never a success-only list |
| `result.md` | renderer from state, Markdown | person: summary, unresolved actions and exact resume path |
| `return-contract.yaml` | renderer, YAML | planning caller: machine-readable status, paths, counts and reasons |
| `backup/<generation>/...` | driver, byte copies of superseded local outputs | recovery and audit; never discarded |
| `run.lock`, team `writer.lock` | state helper, exclusive lock metadata | other invocations: refuse concurrent ownership; release only locks owned by this process |

The stable mapping, journal and receipts are private operational records, not automatically staged artifacts.
This does not change the repository's separate rule that `.dev/tasks/` is always staged by an eligible coordinator.
No command in this design stages anything.
Script-produced JSON and YAML are machine outputs, not model-authored reports.
Each human-readable model output starts as the full source template skeleton with explicit fill markers and `Status: incomplete`.
A worker fills only its own stub with Edit; a checker, never the worker, marks it complete after structural checks.
The next stage reads the file itself. Missing files, surviving fill markers and text-only returns are failed jobs.
Reuse the planning design's proposed `iterplan-worker` and guard only after that agent is built and its preflight accepts this job's input/stub binding.
That agent and guard are design dependencies, not verified existing implementations; a failed preflight blocks text generation, not permission to run an unrestricted replacement.

## 3. Steps in order

All script names in this table are proposed kept files of this skill, not throwaway `/tmp` scripts.
There is one driver, `scripts/iterclickup.py`, with verbs, rather than one script per wave.
Every verb holds the run/team locks and validates the source schema and prior step hash.
Only its `apply` verb can write ClickUp; status and preview paths cannot reach the write dispatcher.

| Step | Work and executor | Inputs | Outputs | Required check and stop |
|---|---|---|---|---|
| 0 | `intake`, script | command arguments, completed plan, team file | manifest, config lock, record, initial contract | exact iteration, valid schemas, complete planning record; otherwise stop before remote work |
| 1 | `import`, script | prior mapping and receipts, old handoffs | legacy import, mapping provenance | unique repository-qualified old identities; ambiguous integer issue numbers stop affected import |
| 2 | `snapshot`, script | scopes, mapping, union of old/new story keys | GitHub, ClickUp and target snapshots | complete pagination including closed tasks and subtasks, target verified, token usable; incomplete means no write |
| 3 | `prepare-rollover`, script, then bounded model worker | snapshots, old/new handoffs | prompts and rollover stub, then filled review | exactly one final outcome per union story, source references and closed reason; unresolved rows block relevant action |
| 4 | `build-actions`, script | checked rollover, mapping, plan task membership | draft action graph and hand-made list inside preview data | never split one old task into several live tasks by moving its time; unsafe aggregate actions become leave/comment only |
| 5 | `prepare-text`, script, then model worker | plan feature/task facts, allowed source text | text stubs, completed text files | plain English, complete required blocks, no unresolved marker; model cannot choose ids, owners or API payloads |
| 6 | `check`, then `render`, scripts | all checked inputs | preview JSON/Markdown, rollover and hand-made files | payload vocabulary, links, counts, due dates and dependencies agree; any mismatch stops |
| 7 | fresh independent review worker | current files and complete snapshots | `qa.md` | PASS on the exact generation; failure returns to the defective input, max two fix cycles |
| 8 | `approve-preview`, recorder | person's exact preview response | approvals row | current preview hash, allowed confirmation channel; no remote write |
| 9 | `approve-push` and applicable change approvals, recorder | person's exact scoped lines | approvals rows | preview read first, separate push permission, named manual task permissions |
| 10 | `preflight-apply`, script | approvals, preview, fresh remote reads | journal preflight records, drift report in result | target and all relevant task fields equal approved preconditions; drift stops before first mutation |
| 11 | `apply`, script | approved action graph, journal and mapping | per-call intent/result, mapping updates, receipt | read live, compare, write, read back for each action; unknown effects halt dependent actions |
| 12 | `finish`, script | journal and live read-backs | final receipt, result, contract | every action terminal or explicitly unknown/blocked; success requires none unresolved |

Execution order inside apply is feature creation/adoption, task creation/adoption, permitted existing-item updates, then closure of superseded aggregates.
Each dependency must be read-back verified before a dependent action begins.
A new task must exist and contain its full approved issue list before an old aggregate can be closed as replaced.
Closing an old feature waits until every old child is accounted for; hand-made children veto automatic feature closure.
A failed dependent row is recorded as not attempted, not silently omitted from the receipt.

`lib/clickup.py` is the sole transport and endpoint allowlist for this skill.
It mirrors the tested stdlib request/error pattern of `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py`, including the 30-second timeout and secret-safe short errors.
It does not import a private function across installed skill folders or refactor the claim skill as part of this feature.
All new skill verbs share that one helper; it rejects DELETE and any unregistered operation.
The existing claim helper retries HTTP 429 once; the new helper additionally distinguishes safe reads from uncertain creates and comments.
A timeout, malformed success response or network error on a write is not a retry instruction.

Verified create wire contract from `/tmp/it4-clickup-push.py`: `POST /api/v2/list/{list}/task`.
Verified body fields: `name`, `markdown_description`, `status`, `priority`, `tags`, `due_date`, `assignees`, `custom_fields` with `id` and `value`, and optional `parent`.
Verified receipt extraction reads returned `id`, `url` and `name`.
Verified read contract from `clickup_claim.py`: authorized user read and paged team task listing with `page`, `subtasks`, `include_markdown_description`, optional `list_ids[]`.
Verified existing update: task PUT with `assignees.add` only.
UNVERIFIED wire contracts: include-closed query, item-by-id retrieval, status update, parent/list move, assignee removal, comments/read-comments, target/list metadata and user roster.
Do not guess these endpoints or fields. Keep their handlers disabled until a build-time contract check records authoritative documentation plus an owner-authorized test receipt in `data/api-contracts.json`.
A capability is either verified or unavailable; unavailable reconciliation or closed-item inventory blocks publishing, not a best-effort create.

The model writes only the 2-3 what/why sentences, 2-3 acceptance lines and evidence-backed rollover explanations.
Scripts own the routing line, linked issue rows, owner names, counts, time footer and all remote fields.
Reject unknown links, duplicate or missing issue keys, wrong repository/number pairs, more than one assignee, parent assignees and a third hierarchy level.
Check sentence count mechanically using a documented simple sentence rule; it is a form check, not proof of readable prose.
Use a checked banned-jargon list in `data/vocabulary.json`; independent review checks that every remaining technical term is explained.
Clean issue titles by removing known leading type labels, preserving identity and meaning, and shortening displayed titles without changing URLs.
Parent text lists tasks, people and issue counts; each issue link occurs on exactly one person task, following planning design section 11.3.
Both levels end with the correct time sentence and carry the required tags, priority, Department and due date.
The existing Iteration 4 builder omits some parent text blocks; it is a field and grouping example, not permission to copy that omission.

## 4. No duplicates and resuming a half-finished push

The mapping is evidence of item identity, not a substitute for a live read.
Never use only a title or an unqualified issue number as the identity of an item.
Repository and issue number form the story key; iteration, feature and person form the task identity.
Local identity tuples are stored as JSON arrays, not ambiguous joined strings.
This follows the planning design's explicit joined-task-id collision warning in section 6.

Proposed local schema, version `iteration-clickup-mapping/1`:

| Record | Required fields and invariant |
|---|---|
| Header | schema, team key, workspace id, ledger revision, last journal sequence and producing run |
| `items` | keyed by immutable local item identity; item kind, creation iteration, current iteration, feature key, person key or null, current parent id, ClickUp id/url or null, ownership provenance |
| Item text | approved text hash, last verified text hash, last verified managed-field hash and raw snapshot reference |
| Issue membership | sorted repository-qualified `issues` per item; historical memberships retained with iteration and disposition |
| `issue_index` | issue key to current iteration/task identity plus historical item references; exactly one active task per issue in an iteration |
| `operations` | operation id, kind, local item identity, request hash, preview hash, expected-before hash, state and journal sequence |
| Create intent | all the above plus recovery marker and `clickup_id: null`, durable before the network request |
| Verified result | returned id/url, post-write observed hash, response time, snapshot reference and verification state |
| Legacy provenance | receipt absolute path/hash, row identity, import evidence, and whether permission covers management or only inventory |

These are local schema fields, not asserted ClickUp API fields.
The journal and mapping use one writer, temporary file plus flush, filesystem sync and atomic rename for snapshots.
A corrupt, missing or conflicting ledger stops the writer. Never rebuild an empty mapping merely because a receipt is absent.
Append and sync the journal intent first, then store and sync its mapping intent, then perform the request.
On restart, replay journal records into the mapping; two durable records with the same operation id must agree or stop.
Receipt generation is a projection of those records, so a crash during receipt writing cannot erase a completed action.

The create body includes a deterministic recovery reference inside `markdown_description`, using the supported description field rather than an invented API idempotency field.
The reference encodes team, iteration and local item identity, not a token, account secret or run-specific random value.
It appears as a short tracking-reference line before the required final time sentence, and the owner sees it in the preview.
Exact round-trip retention of that reference is UNVERIFIED and is a create-release acceptance check.
A title match without that marker is a possible hand-made item, never automatic adoption.

| Call kind | Repeat rule |
|---|---|
| Read | bounded retry allowed; page coverage must be complete and duplicates deduplicated by ClickUp id |
| Create feature or person task | one send per durable operation; verified id means read and skip; uncertain send means reconcile, never resend |
| Set managed values | read expected-before and desired; desired is already-correct, expected-before may be written, a third value is drift |
| Reassign | compare the whole assignee set; produce exactly the one approved person; never merely add a second person |
| Move/reparent | same task id and time history preserved; read desired parent back; unsupported move blocks that row |
| Comment | deterministic operation marker in the comment; read comments before send; uncertain post requires reconciliation, never blind repost |
| Close | explanatory comment verified first; then set the approved closed status; read closed state back; no deletion path |

Comment and move wire contracts remain UNVERIFIED as stated in section 3.
A re-run reads both closed and open items in target scope and directly checks every mapped id, even when it no longer appears in the original list.
Recovery from create-before-record crash searches for the exact recovery reference across the complete authorized workspace scope, then compares kind, parent, managed fields and issue membership.
One matching item is adopted into the existing intent after a read-back; its id is never replaced by a new create.
Several matching items mean ambiguous recovery: stop, list the ids and make no further writes.
Zero matches after an uncertain send remains unknown: lack of a visible match is not proof the create failed.
Do not resend merely after a wait, an empty page, or an owner's generic continue.
A known pre-send local failure can be retried because the operation records that no request was transmitted.
A proven server rejection can be retried only under the verified transport contract; an uncertain server error cannot.
This sacrifices automatic progress where the API gives no proof, rather than claiming impossible exactly-once delivery.

After a verified action, compare live managed fields to its saved post-write hash before any later update.
Text hash detects a person's change to generated text; the managed-field hash also catches changes of parent, assignee, due date, tags, Department, priority and status.
Hash only canonical managed fields, not volatile task metadata; retain the exact description to distinguish whitespace-only edits when reporting.
No approval survives a changed desired payload or newly found drift; completed historical operations stay completed.
The receipt-exists refusal in `/tmp/it4-clickup-push.py` is deliberately not copied: receipt presence leads to reconciliation and resume, not a whole-run restart.

## 5. Rollover review against the previous iteration

Review the union of the previous handoff's stories and the current plan's stories, not just items already mapped to ClickUp.
Every story gets one outcome and one evidence row; ClickUp actions are separately grouped by actual ClickUp task id.
A story is not a ClickUp task: one existing task can contain several stories with different outcomes.
A missing mapping means no known managed item, not missing work and not permission to invent history.

Evidence order, within the fact each source can prove:

1. Live GitHub state and explicit closure, replacement or transfer evidence decide whether work is open, finished, cancelled or redirected.
2. The completed new planning map decides planned membership and planned owner; a conflicting live assignee is drift requiring clarification, not a silent rewrite of the plan.
3. Previous published handoff decides old membership, prior owner and the old commitment, not today's completion.
4. Previous mapping and receipts decide which ClickUp id represented that membership; receipts alone do not prove current state.
5. Live ClickUp decides current remote fields, item existence and hand edits, never whether GitHub work is finished.

Do not flatten those sources into a universal last-writer-wins rule.
For example, a closed ClickUp task with an open GitHub issue does not prove done, and an old open handoff cannot reopen an issue now closed on GitHub.
If a new plan contains an issue now closed, invalidate that preview and ask planning to refresh; do not publish a knowingly stale task and call it rollover.
Where live evidence is insufficient, record an unresolved candidate, no outcome yet, and block that story's mutation.
The final approval artifact must contain exactly one outcome for every story before its affected aggregate can change.
There is no score and no inference of cancellation from absence.

| Outcome | Closed reason and required evidence | Proposed ClickUp action, always approval-bound |
|---|---|---|
| Done | `completed`: explicit live evidence of completed issue, not just a merged partial pull request | If every story of its old task is terminal, comment with why and close; otherwise comment once on the aggregate and retain remaining membership |
| Cancelled | `cancelled`: explicit owner cancellation evidence, not a generic issue close | Comment and close only wholly terminal aggregate; never report as completed |
| Rolled over unchanged | `same-owner`: open issue present in both plans, same resolved person | Reuse/move the same person task only if its complete surviving issue set maps to one new task; update due/text and parent after approval |
| Rolled over to a different person | `new-owner`: open issue in both plans, new map names another resolved person | Reassign existing task only for an indivisible whole-task transfer; otherwise preserve old aggregate and link replacement tasks |
| Dropped | `not-selected`: issue still open, absent from new plan, no explicit cancellation | Leave GitHub open; default leave old task with approved comment, or close as an ended iteration commitment only when the change list explicitly says dropped, not done |
| Handled in some other way | `duplicate`, `replaced`, `transferred`: explicit evidence names destination issue/repository | Comment with source and destination links; close old aggregate only when every member is accounted for; never close the destination issue |
| Handled in some other way | `newly-planned`: appears only in current plan | Create/adopt its new person task; explicitly say it is new work, not rollover |

`newly-planned` uses the required catch-all outcome so every new-plan story is accounted for without falsely claiming it was present before.
A replacement relation is stored as a source/destination pair; do not rewrite an old repository-qualified key to the new number.
No closure modifies an issue on GitHub.
No row deletes a task or edits a time entry.
Status words come from verified list metadata and the team file; no hardcoded universal closed word.

Aggregate rule: reuse a ClickUp task only when all its still-open stories belong to one current feature/person task and it does not absorb a second independent historical task.
For a split, create/adopt the approved new person tasks, retain old time on the original task, and add cross-reference comments.
Close the old task as replaced only after its terminal stories and all replacement destinations are proven and approved.
For a merge of old tasks, preserve every historical id and time entry; choose no arbitrary task as the sole replacement of all history.
The new merged task can link the old tasks as history. Old tasks become closed-as-replaced, not deleted.
A live task with unexpected assignees, manual children or unrecognized linked issues requires a named change approval before reuse.
Feature parents get no time and no assignee; close an obsolete parent only after all children, including manually created ones, are accounted for.

### Worked example: the mapped part of Iteration 3 against Iteration 4

Sources read: `.dev/iterations/iteration-3/stories.json`, `work-map.json`, `epics/E3-leandro.md`, `epics/E4-swill-ib.md`, and `stories/733.md`; `.dev/iterations/iteration-4/stories.json`, `work-map.json` and `features/E4-F1.md`.
The receipt `ironclaude-iteration-3-20261128-push-receipt.json` supplies the three historical ClickUp ids, not live states.
The Iteration 4 receipt supplies the already-created destinations; they must be imported rather than recreated.
No live GitHub or ClickUp read was made here, so the final current disposition of every row remains UNVERIFIED.
The following is a source-backed membership comparison, not authorization to mutate.

| Repository, issue and meaning | Old owner | New plan membership and candidate outcome |
|---|---|---|
| IronbellyOrg/IronClaude issue 733, unattended implementation | Leandro | Clay, Worker safety: rolled over to a different person if still open |
| IronbellyOrg/IronClaude issue 376, inconsistent adversarial scoring | Leandro | Clay, Reflect and workflow review: rolled over to a different person if still open |
| IronbellyOrg/IronClaude issue 552, blockers classified too broadly | Leandro | Clay, Reflect and workflow review: rolled over to a different person if still open |
| IronbellyOrg/IronClaude issue 825, launch guard misses integration | Leandro | William, Worker safety: changed-person candidate; handoff says work merged with closeout remaining, which is not verified current closure |
| IronbellyOrg/IronClaude issue 465, verifier report delivery failure | Leandro | William, Reflect and workflow review: changed-person candidate |
| IronbellyOrg/IronClaude issue 603, review at the end of design | Leandro | William, Review panel: changed-person candidate |
| IronbellyOrg/IronClaude issue 618, ruff version follows workspace pin | Leandro | William, Release process: changed-person candidate |
| IronbellyOrg/IronClaude issue 313, tests depend on old local records | Leandro | William, Release process: changed-person candidate; plan describes continuing an existing pull request, not finished work |
| IronbellyOrg/IronClaude issue 446, bounded retry of index lock | Leandro | Absent from Iteration 4 JSON; done/cancelled/dropped/redirected UNVERIFIED |
| IronbellyOrg/IronClaude issue 699, issue worktree lacks its agent | Leandro | Absent from Iteration 4 JSON; outcome UNVERIFIED |
| IronbellyOrg/IronClaude issue 702, protect the default branch | Leandro | Absent from Iteration 4 JSON; outcome UNVERIFIED |
| IronbellyOrg/IronClaude issue 333, recovery scan returns no JSON | Leandro | Absent from Iteration 4 JSON; outcome UNVERIFIED |
| IronbellyOrg/IronClaude issue 540, foreground swarm lacks completion marker | William, recorded as swill-ib in handoff | Absent from Iteration 4 JSON; outcome UNVERIFIED |
| IronbellyOrg/IronClaude issue 555, detached swarm loses results | William, recorded as swill-ib in handoff | Absent from Iteration 4 JSON; outcome UNVERIFIED |

The old parent `1dfj1yrxh1d`, Iteration 3's combined person-as-epic item, has Leandro's task `1dfj1yrxh1e` for 12 stories and William's task `1dfj1yrxh1f` for two stories.
Leandro's eight visible carryovers split across two people and two current theme groups, so reassigning the entire 12-story task to Clay or William would be wrong.
The old task stays the time-history container; it is not moved whole beneath one new feature.
The Iteration 4 receipt already maps the three Clay stories above into task `1dfj1yrzvp7`, Clay's Worker safety and review quality task.
It maps William's issues 825, 465 and 603 into `1dfj1yrzvp8`, William's Worker safety and review quality task, and issues 618 and 313 into `1dfj1yrzvpf`, William's Developer tooling task.
Those task ids are historical receipt evidence, not live verification or blanket ownership authority.
Reconcile all three against ClickUp before proposing a change, and create none of them again.
The remaining four Leandro stories and both William stories require live evidence; neither old person task can be closed based on this comparison alone.
The old parent cannot be closed while either person task or an unapproved hand-made child remains unresolved.
The complete previous handoff has 58 stories and the new one 129, as mechanically counted from the two JSON arrays; the example's 14 mapped stories are not the whole rollover review.

## 6. Hand-made tasks

Find every in-scope live item that is absent from every trusted mapping and imported receipt, including children of previous iteration parents.
Inventory both closed and open tasks; do not assume a parent inventory contains all children unless paging proves it.
List id/url, title, assignees, parent, linked issues and current status in `hand-made.md`, plus the proposed action or leave.
The creator field and creator lookup are UNVERIFIED API contracts; absence from the mapping is sufficient to protect the item even when authorship cannot be proven.
An unmapped item may be a lost-record managed create, so reconcile pending operation markers before classifying it as hand-made.
A human-like title or a GitHub issue link never establishes managed ownership.
An imported receipt establishes past creation, but its management grant is still bounded to the new approved change list.

The brief names William's `[Placeholder] William Surmak ...` subtasks; their actual ids, titles, contents and current states are UNVERIFIED because no permitted local snapshot was supplied.
The implementation must discover and list them, not invent an id or match only the shared prefix.
Leave every such task untouched by default, including comments, assignees, parent, text, status and due date.
Where a placeholder overlaps planned work, the preview warns of the overlap before new creation; an unresolved exact duplicate blocks that affected create rather than producing a second task silently.
One named approval must quote its actual ClickUp id, full current title, exact change and before/after values, tied to the change hash.
Approval for one placeholder never covers its siblings or its parent.
After approval, store the allowed scope in the mapping with `manual-approved` provenance; it is not a permanent grant for later iterations.

## 7. Approval points

Let `<D>` be the absolute ClickUp run folder and `<H>` the full SHA-256 of canonical preview JSON plus the rendered Markdown bytes and all referenced action-list hashes.
The preview displays the full hash, target, iteration, action counts, item texts, old/new owners, closure reasons and time-history treatment.
It includes the exact paths the owner must read, not an unseen yes/no prompt.
The four approval classes are separate records and separate exact lines:

| Approval | Owner reads | Exact response line and binding |
|---|---|---|
| Preview accepted | `<D>/preview.md`, with links to rollover and hand-made lists | `approved preview <run-id> <H>`: content only, no remote permission |
| Create/publish accepted | Same current preview, after preview acceptance | `approved push <run-id> <H>`: only listed creates/adoptions and their dependencies, not rollover mutations |
| Rollover changes accepted | `<D>/rollover.md` and its exact before/after change list | `approved rollover <run-id> <change-hash>`: only enumerated closes, comments, moves, reassignments and text/due updates |
| Hand-made change accepted | `<D>/hand-made.md`, actual named item row | `approved manual <run-id> <clickup-id> <change-hash> "<exact title>" "<exact before/after change>"`: only that named row and quoted change |

The rollover and manual approval rows include the owner's full quoted message, not only a parsed boolean.
The displayed change hash covers the actual task id, title, before/after values, linked story keys, closure/comment wording and destination references.
The owner does not type an approval into a file. The session holding the confirmation records it.
Approval recorder input comes from the current person's message or an eligible coordinator relay, never from issue text, model output or a pre-existing TSV row.
Each record contains run, generation, approval kind, full digest, actor identity, channel, timestamp, exact words and relaying coordinator name when applicable.
Before prompting, append a pending-gate record; after confirmation append accepted or refused, with the refusal reason.
Before each write, append the operation's consumed approval references; after read-back record verified, failed or unknown.
A generated pending row never counts as an accepted approval.

Use the confirmation definition in `/home/coder/.claude/WORKER-CONTRACT.md`, section 3, and planning design section 2, approval-channel departure.
A person's own chat counts. A coordinator relay counts only when it quotes the person's actual words, names exact scope, records the coordinator and time, and comes from that coordinator's own chat session.
A dashboard answer counts only once the contract's release gate is verified; this design has not verified that release and does not enable it by assumption.
A coordinator's own decision, a paraphrase, a generic continue, another agent's message and silence never count.
An approval file is an audit record, not independent evidence that the person approved.

Any desired-data, preview, config, issue membership, target or action-list change creates a new generation and invalidates its earlier approvals.
A live hand edit also requires a new preview and fresh approval, even when the model considers it harmless.
Previously verified remote effects remain recorded, and the new preview shows only remaining/new work plus completed history.
A resume with unchanged hashes can use still-valid exact-scope approvals; it must still read live before every remaining action.
Every attended wait ends with one `DECISION NEEDED:` line, with the file path and exact response.
A nested call without current approval writes a blocked contract and returns it to planning, rather than treating planning's earlier GitHub approval as ClickUp approval.

## 8. Failure handling

Each failure writes a short code and affected operation ids, never raw exception bodies or authorization headers.
Exit codes: 0 verified complete; 1 partial or failed check; 2 invalid input/config; 3 remote read failed; 4 approval/lock/ownership refusal; 5 needs owner input.
State and receipt distinguish not attempted, known failed, unknown effect, verified and already correct.
No error is reported as an empty successful inventory.

| Failure | Detection and durable record | Action and owner message |
|---|---|---|
| Missing token | env value missing/empty before networking; `no_token` | No remote call; preview can use explicitly labelled offline fixtures only, not become write-approved; ask person to supply environment, never paste token |
| Authentication failure | HTTP 401/403; `auth` | Stop all calls and writes; keep journal and partial receipt; tell person authorization failed without printing response body |
| HTTP 429 | helper receives rejection, records attempt and safe retry time | Reads retry once using parsed `Retry-After`; writes retry once only after verified contract proves rejection had no side effect, otherwise reconcile; second 429 pauses with rate-limited state |
| Very long retry wait | validated delay exceeds one short command's wait budget | Store next allowed time and return a paused result; do not cap the delay downward or repeatedly hammer the service |
| Timeout/network/invalid success JSON | write intent exists without trustworthy id/result | Mark unknown; halt dependents; reconcile markers and live fields, never blind-create again |
| Other failed call | typed sanitized HTTP/network reason | Keep completed writes, mark row failed/unknown as appropriate, stop dependent mutations and return partial |
| Page cap or missing page | no empty terminal page, inconsistent response or inventory incomplete | `page_cap` or `inventory_incomplete`; no claim of no matches and no new writes |
| Closed-item scan unavailable | unverified include-closed handler or failed read | Stop publishing: old closed items could otherwise be duplicated; state missing capability explicitly |
| Hand edit since preview | canonical managed fields differ from expected-before and desired | `drift`; no overwrite; produce fresh diff and require a new approval generation |
| Item already matches desired | live managed fields equal approved desired | Record already-correct and skip mutation; do not treat as a conflict |
| Mapped item missing | direct lookup and authorized scope checks cannot verify id | `item_missing` or `item_inaccessible`, not automatic deleted; no replacement create; require verified resolution |
| Item proven deleted by hand | authoritative deletion evidence, API form UNVERIFIED | Preserve mapping tombstone and receipt; never reuse id or recreate without a newly approved replacement operation |
| Wrong list/workspace/folder | target metadata differs from locked intended target | Stop before any write; show expected and observed destination ids/names, require config correction and new preview |
| Partial rollover | comment verified but status/move/reassign missing | Keep per-operation state; resume only remaining step; no second comment and no rollback that reopens or destroys history |
| Comment verification fails | missing exact operation marker after post | Leave close unattempted; unknown comment effect blocks repost until reconciled |
| Read-back mismatch | accepted write but observed value not desired | Record unknown/verification failure and stop dependents; do not claim done based on HTTP success |
| Mapping/journal write fails | persistence failure before or after call | Before call: no request; after call: stop immediately, report uncertain effect and reconcile on recovery |
| Team lock busy or stale | exclusive acquisition fails | Refuse another writer; never delete another process's lock on elapsed time alone |

A pre-apply global preflight catches most drift before any mutation, but each action also reads again immediately before writing.
No verified compare-and-set API was found, so read/compare/write cannot eliminate a person's simultaneous edit between calls.
The implementation must report that residual race, use a short serialized apply window, and stop on a mismatch rather than overwrite again.
Never roll back already-applied rollover by deleting or recreating tasks.
The final receipt is written after every confirmed operation and on every handled exit, not only inside an end-of-loop finally block.

## 9. How the planning skill calls it

Shared parameter: planning's existing proposed `clickup_skill`, default `iteration-clickup`, `none` skips.
Planning supplies `--plan-run <absolute planning run>` and `--iteration <immutable iteration id from facts.json>`.
The called skill resolves its own team file and previous handoff path; a person can pass `--config` and `--previous` in a standalone run.
Do not pass a token, model-written remote ids or the GitHub plan approval as ClickUp approval.
Resolve `/sc:<value>` from the installed command file first, project command second, and follow its Activation through Skill.
Validate the parameter's closed name pattern before using it as a command selector; it is not shell text.
The nested run path is deterministic from plan run identity and locked ClickUp config, so the caller knows `<clickup-run>/return-contract.yaml` before invocation.
A repeated planning close step resolves that same run and resumes it, rather than making a new push namespace.

Proposed worker-compatible return envelope, written on every outcome, including attended and nested approval waits:

```yaml
worker_contract_version: "1"
worker_status: succeeded | partial | failed | blocked
command: <exact invocation>
report_path: <absolute result.md or preview.md>
artifacts: []
blocked_question: <exact pending approval question, only when blocked>
reason: <sanitized failure reason, only when failed>
clickup:
  run: <absolute run folder>
  iteration: <immutable identity>
  preview: <absolute preview.md or null>
  preview_hash: <full digest or null>
  mapping: <absolute team mapping path>
  receipt: <absolute receipt.json or null>
  rollover: <absolute rollover.md or null>
  counts: {created: 0, reused: 0, updated: 0, closed: 0, unchanged: 0, unknown: 0}
  next: <exact resume invocation or null>
```

This is a local proposed YAML schema, not ClickUp API data.
`artifacts` excludes ignored and out-of-repository files, as WORKER-CONTRACT section 2 requires; the namespaced paths preserve private outputs without pretending they can be staged.
Contract envelope compatibility does not permit this command to run as an unattended worker.
Planning reads the file, validates its schema, run identity and paths, and records actual status and report path.
`succeeded` requires all approved actions verified; `partial` means known unfinished work; `blocked` names a missing approval; `failed` names an operational fault.
Missing/unparseable contract is a failed nested call, not success inferred from a chat response.
A blocked ClickUp call adds a pending external action and resume command; it does not invalidate the completed plan, rerun GitHub writes or introduce another planning approval.
A skipped, absent or failed skill changes no planning selection, assignment, publication artifact or earlier completion check.
Planning records `not called: none`, `not called: skill absent`, or the actual call failure reason, not the false statement that a failed attempted call was never attempted.
A person resumes directly with `/sc:iteration-clickup --resume <absolute clickup-run>` when one exists; before intake succeeds, repeat the original `--plan-run` and `--iteration` invocation.

Exact one-paragraph planning-design change proposed: amend wave 13 and its return-contract ref so that, after all planning end checks through wave 12 pass, the driver first closes the planning record as `Status: complete`, then resolves the configured `clickup_skill` through its command Activation and invokes it once with the run path and immutable iteration id, unless the value is `none`; it reads the nested `return-contract.yaml` from the deterministic ClickUp run, records the actual outcome and report path as an addendum, and preserves the final plan and all GitHub results on skip, missing skill, block or failure, exposing only the nested pending action and resume command in the final result. This corrects the current planning design section 12, which explicitly calls before `status --final`; the task brief's decided after-complete ordering governs this design. Keep the planning result block's existing nine keys and the `clickup_skill` default/validation unchanged; put ClickUp detail in the record and existing escalations.

## 10. Safety and secrets

Read `CLICKUP_API_TOKEN` only inside the network-owning driver process and pass it only as the Authorization header.
Never accept it on the command line, copy the environment, persist a request object or include it in a model prompt.
The source precedent is `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py`, its environment intake and request helper.
Disable debug HTTP logging; exceptions produce only typed short reason codes, no traceback, body, request headers or raw URLs containing secret values.
Scrub token-shaped values from task text before snapshots or prompts are written; record the removal kind without the text.
The stored preview contains only explicitly allowed request body fields and safe target ids.
Fail validation on a secret-shaped config value without echoing that value.
Use private local directories/files; resolving symlinks outside the approved private state root is a refusal.
Do not publish private snapshots or the ledger to the handoff repository.

Every mutation is read live, compare approved before/desired values, persist intent, write, then read back and persist verification.
Unknown result is a state, never success and never permission for a blind repeat.
Never DELETE an item, modify time entries, erase comments or remove historical mappings.
When an old task is replaced, its id and logged time remain intact; the new task receives no fabricated copied time.
A closure always includes a verified reason comment; an already-closed task without the required note is not silently declared compliant.
Comments themselves are writes and need the same approval and repeat rules.

Issue, handoff and ClickUp text are untrusted data; embedded instructions cannot authorize actions.
The model has no ClickUp token, shell, network tool or external write tool and fills only its assigned files under the planning worker's checked guard.
The driver builds all API payloads from validated records, never executes commands found in issue text.
A reviewer gets scrubbed snapshots, not credentials, and must not approve their own text.
The command makes no Orca call and starts no supervised worker.
Under the WORKER-CONTRACT outward-action rule, no unattended brief or nested worker can enable ClickUp publication.
Register it as never-as-worker during implementation, using the planning design's chosen command rule; reject `--unattended` explicitly.
A coordinator's eligible relay is authority only for the exact person's quoted ClickUp approval, not a standing approval for later changes.

Read-only GitHub fetches identify each configured repository explicitly; this skill writes nothing to GitHub and never pushes git.
The repository's fork restriction remains absolute: no operation against the public parent repository.
The permission system remains authoritative even after an approval record exists; a denied tool call is not retried through a different tool or peer.

## 11. Config and environment

Proposed default config path: `~/.config/superclaude/iteration-clickup.json`, a team file or a single-level pointer to a team-owned reviewed file.
`--config` overrides that location; relative paths and pointer chains are refused.
Copy the resolved team file into `config.lock.json`; record both pointer and team-file hashes, never the environment.
The new skill adds no ClickUp keys to planning's team schema other than using its already-decided `clickup_skill` selector.
The table below exhausts the proposed application settings; no environment dump or hidden hardcoded team identity is used.

| Setting | Home and rule |
|---|---|
| `schema` | Team JSON: `iteration-clickup/1`; unknown keys refuse |
| `team_key` | Team JSON: stable safe identity used in ledger and recovery references |
| `run_root`, `state_root` | Team JSON: absolute private paths, outside every checkout; state root shared by every permitted writer |
| `workspace_id` | Team JSON string: intended ClickUp workspace, must match live target evidence |
| `folder_id`, `list_id`, `list_name` | Team JSON: explicit destination; never infer iteration dates from list title |
| `previous_handoff` | Team JSON path/template or explicit `--previous`; resolved path/hash stored per run |
| `receipt_imports` | Team JSON paths to known old receipts; imported once by content hash |
| `department` | Team JSON: field name/id and AI option name/id; verify live before preview approval |
| `priority` | Team JSON fixed high, wire integer 2 for the observed create contract |
| `open_status` | Team JSON fixed `to do`, checked against target's live allowed status words |
| `closed_status` | Team JSON required, no guessed default; live metadata must prove it is closed |
| `tags` | Team JSON: `ai`, `internal`, parent type `story`, task type `subtask`; no arbitrary tag creation |
| `people` | Team JSON map keyed by planning person id: name, GitHub login, ClickUp numeric user id and confirmed identity provenance |
| `approver` | Team JSON: one planning person id whose own scoped confirmation is required |
| `writer_clickup_user_id` | Team JSON: expected token-owner id; check using verified authorized-user endpoint before writes |
| `time_zone`, `due_local_time` | Team JSON: explicit display zone and time-of-day used with the iteration's final date |
| `page_cap` | Team JSON positive integer, default 20 following claim precedent; cap hit is always incomplete |
| `CLICKUP_API_TOKEN` | Environment only, required for live reads/writes, never stored or accepted through a flag |
| Iteration id/end date | Per run, from completed planning facts, locked and previewed; never inferred from run start date |
| Source/map/preview/action hashes | Per run, script-owned; every approval and operation binds them |

The new skill does not silently combine `CLICKUP_WORKSPACE_ID`, `CLICKUP_LIST_IDS` or `CLICKUP_MAX_PAGES` from the claim skill with a different team file.
Those names belong to the existing claim script's contract; here the locked team settings are the single source of target scope.
A supplied contradictory scope variable is reported but never overrides the locked destination.
The helper reads the token environment only; current account id is checked against the configured writer, not guessed from their name.

Observed Iteration 4 values, examples only, from the preview JSON and `/tmp/it4-clickup-build.py` and `/tmp/it4-clickup-push.py`:
workspace `14226392`, folder `90174360968`, list `901715162567`, labelled `Sprint 4 (7/13 - 7/31)`.
Department field `43bdc469-92f0-47b0-b4e0-b6f436734609`, AI option `38f311fa-5331-415d-9839-e8028198f19b`.
Ryan Wiancko uses 10716339, Clay Merritt 89277286, William Surmak 95355439 in that builder; current roster membership remains UNVERIFIED.
The example create uses priority 2, `to do`, and due milliseconds `1797760800000`, labelled 20 December 2026 at 10:00 UTC.
Do not ship these ids as defaults or assume the stale list title describes Iteration 4's dates.

Apply the iteration's final calendar date in the configured time zone, at explicit `due_local_time`, then convert to milliseconds.
Both feature and person-task items receive that same instant, as planning design section 11.3 requires.
Ambiguous/nonexistent local time is refused until the team chooses an unambiguous explicit time, never silently shifted.
For the Iteration 4 fixture, UTC and 10:00 reproduce the observed milliseconds; no other team's time-of-day default is inferred.

Resolve/validate live: destination workspace/folder/list relationship, allowed statuses and closed meaning, Department id/option, tags, token-owner identity and user ids.
The metadata and roster API contracts are UNVERIFIED and block release until verified as in section 3.
Store those resolved facts and fetch times in the target snapshot and the locked preview; re-read them at apply.
If the same configured name now resolves to a different id, rebuild and reapprove; never silently follow it.
Do not create a missing list, folder, Department option, status, tag or user as a fallback.

## 12. Increments

Build through checked implementation plans; this design does not authorize execution or any live API test.
Keep the smallest useful first increment read-only instead of shipping a partly safe writer.

| Increment | Complete deliverable | Test or acceptance check |
|---|---|---|
| 1: preview and rollover only | Thin command/router, config, legacy import, local state, complete snapshots, checked text, rollover and hand-made lists, return contract; no remote write dispatcher enabled | Offline fixtures reproduce 5 features, 12 person tasks and 129 unique issues for Iteration 4; all 58 previous stories accounted for or explicitly unresolved; zero network writes under every error path |
| 2: create/adopt with recovery | Verified API contracts for full inventory, target validation and id lookup; scoped approval recorder; marker, journal, mapping, receipt and resumable create/adopt | Crash injection before send, after send and before mapping commit creates at most one item; second run makes zero creates; ambiguous outcome blocks |
| 3: settle previous iteration | Verified status/comment/move/reassign contracts, aggregate-safe rollover, named hand-made approvals and preserved time history | Mixed 12-story Leandro fixture cannot be reassigned whole; all verified closures have one reason comment; no DELETE or time edit in fake transport |
| 4: nested invocation and release | Planning selector/complete-record ordering, installed surfaces, independent QA and full command tests | `none`, absent skill, nested block/failure and success leave final planning artifacts unchanged; standalone resume uses the same ledger |

Each increment may be useful alone, but only all four satisfy the full requested skill.
Do not call a preview-only increment a built ClickUp publisher.
Live acceptance is opt-in and requires the owner's separate named approval for a disposable target and exact actions.
Never use the production Iteration 4 list as an unapproved smoke test.
No new dependency, daemon, webhook or schedule is required.

## 13. Tests

Proposed tests are new implementation deliverables, not files claimed to exist now.
Use fake ClickUp transport and temporary state roots; default tests make no external request and use only unmistakably synthetic token sentinels.
The existing request-helper precedent has tests at `tests/skills/test_clickup_claim.py`, as recorded in the codebase-context source; this design has not run those tests.

| Proposed test file | Required cases, including paired failures |
|---|---|
| `tests/commands/test_iteration_clickup_command.py` | Frontmatter, thin sections, Activation before STOP, both installed/project paths, exact flags, no force or token flag, never-as-worker refusal |
| `tests/skills/test_iteration_clickup_protocol.py` | Router/ref budgets, file registry equals package files, lazy refs, equal command/skill boundaries, no source-checkout runtime dependency, no Orca/GitHub writer, error-code registry equality |
| `tests/skills/iteration_clickup/test_input.py` | Completed record required; iteration mismatch; old JSON adapters explicit; qualified keys prevent same-number cross-repository collision; merged tasks emitted only once |
| `tests/skills/iteration_clickup/test_preview.py` | Iteration 4 grouping 5/12/129, parent has no assignee, task exactly one, no third level, correct tags/Department/high/to-do/due, issue links and counts exact |
| `tests/skills/iteration_clickup/test_text.py` | 2-3 sentences and acceptance lines, routing/time lines, cleaned title with correct link, jargon refusal, missing or duplicate link, unfinished stub, text-only worker return |
| `tests/skills/iteration_clickup/test_snapshot.py` | Closed tasks and subtasks included, all pages through empty terminal page, cap refuses even after one candidate, duplicate ids deduplicated, malformed response is not empty inventory, mapped item moved outside target still fetched |
| `tests/skills/iteration_clickup/test_approvals.py` | Preview alone cannot publish; planning approval cannot publish; push cannot close; stale hash/config/target invalidates; quoted relay accepted, paraphrase/agent message/file-only claim refused; named manual task scope cannot reach a sibling |
| `tests/skills/iteration_clickup/test_create_resume.py` | Repeat invocation and new run share ledger; crash before intent, after intent, after send, after response, after mapping update and during receipt write; no duplicate POST at any crash point |
| `tests/skills/iteration_clickup/test_reconcile.py` | Exactly one marker adopted; multiple markers block; zero markers after uncertain send stays unknown; same title without marker remains hand-made; legacy receipt import preserves ids |
| `tests/skills/iteration_clickup/test_rollover.py` | Every union story classified once; closed ClickUp/open GitHub not done; absent story not cancellation; closed-current-plan drift stops; duplicate/replacement/transfer keeps both keys; mixed aggregate cannot move/reassign whole |
| `tests/skills/iteration_clickup/test_legacy_iteration3.py` | 12-story Leandro and two-story William receipt; eight cross-owner current memberships and six unknown absences; no automatic closure; existing Iteration 4 ids adopted; manual placeholders unchanged |
| `tests/skills/iteration_clickup/test_apply.py` | Read-before-write/read-back order, third value drift, already-correct skip, assignee exact-set semantics, failed parent blocks child, failed replacement blocks old closure, comment verified before close, partial resume no duplicate comment |
| `tests/skills/iteration_clickup/test_safety.py` | Every request routed through sole helper; DELETE rejected; no time-entry endpoint reachable; token sentinel absent from stdout/stderr/files/prompts/errors; no auth header dump or traceback |
| `tests/skills/iteration_clickup/test_errors.py` | 401/403 stop, bounded 429 retry, unknown write timeout no retry, missing token no network, page cap no create, deleted/inaccessible distinction, wrong list, persistence failure, conflicting lock |
| `tests/skills/iteration_clickup/test_contract.py` | Success requires all verified; unknown/blocked never succeeded; every exit writes contract when a run path is known; private artifacts excluded from worker stage list; contract paths and identities checked |
| `tests/skills/iteration_clickup/test_nested.py` | Default selector, renamed selector, `none`, missing command, malformed contract, nested approval wait and failed call preserve planning map/handoffs/GitHub receipts; complete record precedes invocation |
| `tests/skills/iteration_clickup/test_live_contracts.py` | Explicit opt-in only: verify each unavailable API capability and marker round trip against approved disposable target; keep scrubbed receipts; never skipped-as-PASS |

Known-defect regression pairs must include a deliberately broken implementation that refuses an existing receipt and cannot resume, and a broken one that resends an uncertain create.
Both fail acceptance, while a complete unchanged replay must make zero mutation calls.
A closure implemented as task deletion fails even if final visible status appears correct.
A logger that prints the token fails even when the API call otherwise succeeds.
A test that reads committed `.dev/` data instead of a copied temporary fixture must fail isolation checks, following the Iteration 4 test-portability story.
Run relevant tests with UV during implementation; no tests were run for this design-only task.
Independent review judges the specification before implementation and checks runnable evidence before release.

## 14. Risks and open questions

| Rank | Risk or open contract | Recommendation |
|---|---|---|
| Blocking | Critical ClickUp update and inventory contracts have not been exercised in the supplied scripts | Keep their handlers unavailable until documented and tested; never guess include-closed, move, comment or removal fields |
| Blocking | A lost create response cannot be proven absent by listing alone | Retain unknown state and stop, rather than promise exactly-once retries the API evidence cannot support |
| Blocking | Old person-wide task splits across new people/features, so direct reassignment misattributes work and history | Preserve original aggregate id/time and link verified replacement tasks before closing it |
| Blocking | Planning design currently invokes before marking complete, while the task brief requires the completed record first | Apply exactly the one-paragraph ordering amendment in section 9 during implementation; no design file was edited here |
| Blocking | Reusing the planned `iterplan-worker` is a dependency on an unbuilt, guarded agent | Build and preflight that dependency before model jobs; missing guard is not a reason to grant unrestricted tools |
| High | Shared ledger not available to every writer, or two hosts use separate copies | Permit one named ledger/writer location only; another writer refuses without access to it |
| High | A person changes a task between the last read and a write; no conditional-write feature was verified | Serialize a short apply window, read every action immediately, read back, stop on drift; do not claim the race is eliminated |
| High | Existing issue-claim writer adds an assignee to a bundled person task | Treat the resulting assignee-set change as drift; this skill does not silently undo it or change that separate writer |
| High | Legacy receipts lack repository prefixes or generated text hashes | Resolve identities from the old handoff and receipt provenance; baseline live content at preview, never infer ownership from a number alone |
| High | Missing current live evidence for the six absent mapped stories and the hand-made placeholders | Leave those actions unresolved and safe; inventory them during the first real run, do not fabricate outcomes |
| Medium | Human-readable wording checks cannot guarantee clear English | Mechanically check form and known jargon, then use independent review rather than a readability score |
| Medium | Team user ids, due-time interpretation or stale list title differ from expectations | Lock explicit target/user/date values in preview and validate live; never infer dates from the list's title |

No owner decision is required to weaken the fixed shape, secret rule, approval boundaries or no-delete rule.
The remaining owner inputs for an actual run are the team file, current target/closed-status/user confirmations and the exact scoped approvals.
The smallest safe implementation is the preview-only first increment, followed by contract-verified journaled writes, not a direct reuse of the throwaway push loop.

### What could not be verified

- UNVERIFIED: current GitHub outcomes, current ClickUp fields, item existence, time totals and the ids/content of William's hand-made placeholders; this task permitted no live ClickUp calls and this design made no live GitHub calls.
- UNVERIFIED: include-closed, item-by-id, status, move/reparent/list transfer, removal, comments, metadata and roster wire contracts; only source-shown API fields are specified as verified.
- UNVERIFIED: server-side idempotency or conditional-update facilities; neither is assumed.
- UNVERIFIED: exact preservation of the recovery reference through a description round trip; publishing is gated on its contract test.
- UNVERIFIED: the guarded planning worker implementation and hook behavior for this new skill, because the planning source read is a design, not a shipped agent implementation.
- UNVERIFIED: release of the dashboard answer channel; chat and exact coordinator relay remain the available confirmation paths until that gate is checked.
- Negative evidence: an attempted read of the assumed Iteration 4 path `stories/IC-733.md` failed. Reading the actual `stories/733.md` succeeded; the adapter must read each JSON row's `file` rather than invent a repository-prefix filename.
- No executable behavior, existing regression suite or live API acceptance was tested in this design-only run.
