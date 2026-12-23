---
variant: 3
model: haiku
persona: backend
---

## Summary and recommendation
Background: worktree progress needs reliable task counts, not another editable copy of them.
Recommend deriving implementation counts from a stable read of the pinned plan and its ledger during each existing sweep.
Add one small, explicit spec-stage record only because spec sub-stage counts cannot be derived from today's sources.
Expose both through one reusable progress document inside the existing sweep JSON transport, not through session report entries.
This recommendation needs no new running service and no central database. The owner must decide whether to adopt it instead of central storage.
Do not report unknown, changing or conflicting evidence as zero or complete. A bar measures tasks, not release readiness.
All behavior below is proposed unless a citation explicitly describes current code; no implementation changes are made.

## Requirements
### Per-worktree terminal display (REQ-1099001)
- Design: add a worktree progress list, separate from worker/session rows. One canonical worktree path means one row even if several sessions use it. Active means at least one non-archived managed package or an explicit spec-stage record marked active; uncertain membership is listed as unknown, not silently dropped.
- Acceptance: three active worktrees with five sessions produce three progress rows; all three are reachable through scrolling when only two fit.
- Source: /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/issues/1099/issue-summary.md:59.

### Stage and task arithmetic (REQ-1099002)
- Design: stages are specification, task execution, and whole-list review/closeout. Specification displays `stage 1 of 3` and its separate sub-stage fraction. A valid plan switches to task counts even before execution starts; zero tasks displays `0 tasks`, never 100%. Whole-list review retains the task fraction and adds `stage 3 of 3`.
- Acceptance: a four-task plan with two completed tasks displays `2/4 tasks, 50%`; a blocked task is open. A spec without recorded counts displays `stage 1 of 3, sub-stages unknown` with no filled bar.
- Source: /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/issues/1099/issue-summary.md:60.

### End-of-task freshness (REQ-1099003)
- Design: use the existing task-end ledger write, not a second implementation status write. Recompute during each sweep; reread the published document during observer polling. No new background job is introduced. When sweeps stop, show age and stale state rather than claiming the dashboard is live.
- Acceptance: append one valid complete record, run one sweep, then poll once; the numerator increases exactly once. Repeating either operation does not increase it again. Exceeding the document's 300-second freshness limit marks it stale.
- Source: /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/issues/1099/issue-summary.md:61; task completion semantics verified in the ledger evidence below.

### Local-project roll-up (REQ-1099004)
- Design: local project scope is the sweep's project root and discovered worktrees, not all repositories. Sum distinct eligible task identities across active worktrees. Open equals total minus complete, including blocked and not-started tasks. Exclude issue/PR counts and spec sub-stage units from task arithmetic. Mark partial coverage when discovery or any task total is unknown.
- Acceptance: plans of 4 and 6 tasks with 2 and 3 complete yield `5/10 tasks, 5 open, 2 active worktrees`; a third unknown plan changes coverage to partial without turning unknown tasks into zero.
- Source: /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/issues/1099/issue-summary.md:62.

### Explicit comparison and screen design (REQ-1099005)
- Design: compare the five storage choices below; use a short project line, worktree rows and four written KPIs. Central storage remains an owner decision, not an implementation assumption.
- Acceptance: the design review can compare each option's freshness, operating burden, failures, fit and effort; screen tests cover 80, 120 and 160 columns and short terminals.
- Source: /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/issues/1099/issue-summary.md:63.

### Independent data contract (REQ-1099006)
- Design: a standalone JSON Schema defines progress. The sweep transports an optional `progress` object; standalone consumers can receive the identical object without the sweep envelope. No report-entry identifier, report-entry content or work report skill input is permitted.
- Acceptance: a fixture containing only the progress document validates and renders; deleting session/report data changes no counts. Unsupported major versions produce unavailable progress without breaking session display.
- Source: /home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/issues/1099/issue-summary.md:64.

## Storage and update options compared
Comparison is of proposed designs, not measured performance. Effort is relative implementation effort, not an hours estimate.

| Option | Freshness | New services | Failure modes and recovery | Fit with sweep and ledger | Effort |
|---|---|---|---|---|---|
| Derive numbers during reads of ledger plus plan | Next sweep plus next observer poll | None | Moving inputs produce unknown counts; retry once; next sweep repairs the view | Reuses task-end evidence; adds plan parsing | Lowest for task progress |
| New file per task at task end | Next poll after writer succeeds | None | Ledger succeeds but status write fails; retries duplicate files or preserve stale completions unless keyed by plan and task | Duplicates ledger truth and expands executor writes | Medium |
| One polled status record per package | Writer publication plus poll | None if foreground commands write it; a poller daemon would be a new service | Last writer can overwrite newer state; needs locking, revision checks and atomic replacement | Useful for spec sub-stages; redundant for task verdicts | Medium |
| Central PostgreSQL database | Each successful publication plus consumer refresh | Database service, connection configuration and operations | Publication outage splits local completion from central status; needs retry, unique identities and stale-state rules | Additional producer and consumer path, not a replacement for the existing ledger | Highest |
| Embedded local database | Next transaction plus observer poll | No separate database server | File ownership, stale writers and local database recovery become additional responsibilities | Another state store beside the ledger; no cross-machine benefit in this scope | Medium-high |

**Recommended choice: derive implementation counts at sweep read time, plus one small polled record for specification only.** Do not store implementation counters separately. The existing sweep JSON exports worktree paths and package identities but only package location/state, so add the independent progress object rather than overloading those state strings (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/report.py:1119-1141).
The current ledger reader only detects a final marker and may read a bounded tail, so it cannot be reused unchanged as a task counter (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:810-822). Use a full bounded parse; exceeding the bound yields unknown, never a tail-derived total.
Reuse the existing retry-on-changing-file policy, extended across the plan and ledger together (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/probes.py:793-807).
This choice adds no new running service and no central database. PostgreSQL remains an owner decision. Whether the repository already contains an unrelated database client is UNVERIFIED here; this recommendation does not rely on its absence.

## Progress contract
Names in backticks below are wire fields, meaning literal JSON keys, not UI labels. Proposed required fields:
- `schemaVersion`: integer major version, initially 1. `producer`: implementation name. `generatedAt`: UTC publication time. `observedAt`: UTC end of input collection. `maxAgeSeconds`: 300 by default; age is measured from observation, not publication.
- `projectKey`: stable project identity supplied by the scope adapter. `revision`: content identity of sorted normalized progress facts, excluding publication times; unchanged evidence yields the same identity.
- `coverage`: `complete` or `partial`. `project`: `activeWorktrees`, `unknownWorktrees`, `omittedWorktrees`, and task `total`, `complete`, `open`, `blocked`; project task counts are sums of eligible known tasks, with partial coverage explicitly attached. Omitted means a discovered worktree excluded from this document for size; unknown includes unreadable or uncertain discovered worktrees. Undiscovered worktrees are represented by partial coverage, not a fabricated count.
- `worktrees`: array of `worktreeKey`, `label`, `active` (boolean or null), and `packages`. Each package has `packageKey`, `planRevision` (string or null), `inputRevision`, `stage` (1, 2, 3 or null), `state` (`ok`, `unknown`, `conflict`, `error`), `reason` (short code or null), `tasks`, `spec`.
- `tasks`: null when unmeasurable, otherwise `total`, `complete`, `open`, `blocked` nonnegative integers. `spec`: null or `{revision, completed, total}` with nonnegative integer counts. Stages are labels, not weights in an overall percentage.

Compatibility: consumers reject unknown major versions only for progress, ignore unknown optional fields and unknown stage values, and validate known fields. Breaking meaning, removing keys or changing types requires a new major version. The declared schema uses closed objects and must be updated when adding optional fields; old strict validators cannot validate a newer schema unchanged. This follows the existing snapshot's stated additive policy without ignoring its closed-object constraint (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/snapshot.schema.json:2-9).
The existing sweep parser accepts envelope version 1 but currently reduces only selected fields, so passing through progress requires a deliberate reader change, not just publishing another JSON key (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/sweepfile.py:280-314).

Example document, with illustrative identities and no report references:
```json
{
  "schemaVersion": 1,
  "producer": "local-progress",
  "projectKey": "example-project",
  "revision": "facts-7",
  "generatedAt": "2026-12-22T20:00:01Z",
  "observedAt": "2026-12-22T20:00:00Z",
  "maxAgeSeconds": 300,
  "coverage": "complete",
  "project": {
    "activeWorktrees": 1, "unknownWorktrees": 0, "omittedWorktrees": 0,
    "tasks": {"total": 4, "complete": 2, "open": 2, "blocked": 1}
  },
  "worktrees": [{
    "worktreeKey": "example-worktree", "label": "example", "active": true,
    "packages": [{
      "packageKey": "example-package", "planRevision": "plan-a",
      "inputRevision": "inputs-b", "stage": 2, "state": "ok", "reason": null,
      "tasks": {"total": 4, "complete": 2, "open": 2, "blocked": 1},
      "spec": null
    }]
  }]
}
```

The schema carries facts, not terminal glyphs, filesystem requirements or Orca session IDs. A ledger adapter and a future database adapter must produce the same facts. Source-specific locations stay inside adapters. The containing sweep file is transport, not a report-entry dependency; standalone validation needs none of its other fields.

### Integrity and publication rules
1. Parse the pinned plan's explicit task IDs, not checkboxes, acceptance-check bullets or a count of ledger lines. Reject duplicate plan IDs, unknown ledger task IDs and unrecognized plan forms. A missing ledger with a valid plan means zero complete; an unreadable ledger means unknown.
2. Take bounded reads of the entire plan and ledger, with identity, size and modification checks before and after both reads. Retry the pair once; any second change yields conflict. Limit each input to 2 MiB; do not borrow a final-marker tail optimization for counting.
3. Require strict UTF-8 decoding, a terminating newline and legal grammar for every ledger record. A truncated tail yields unknown, not a new completed task. Count each task's latest valid status exactly once, including valid accepted completions; retry and re-review records never increment a counter. A later blocked status removes completion.
4. Match the plan to its pinned revision. After execution starts, a changed pin or source means conflict and null counts, not a new denominator paired with old completion evidence. Managed pin checking is already specified (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/ledger.md:242-252).
5. Keep task counts consistent: `complete + open = total`, `blocked <= open`, `complete <= total`. Task completion does not establish final-review validity or archive readiness. Derive stage 3 from all tasks complete; display `review/closeout`, not `finished`.
6. Deduplicate project tasks by project, package, pinned plan and task identity. Shared packages with identical normalized facts count once; shared identities with different facts are excluded and mark coverage partial. Do not choose an owner by freshest wall-clock time. Distinct active packages in one worktree sum task counts; spec-only packages add a written count, not task units.
7. Serialize whole sweep publication with a stable project-scoped lockfile held from collection through publication. Validate, write a temporary sibling, flush and sync it, atomically replace the destination, then sync its directory; on failure preserve the last complete document. The lockfile must not be the replaced data inode. Existing transport crash durability is UNVERIFIED: the writer implementation was not read. Require killed-writer tests before claiming this guarantee.
8. A consumer accepts only whole validated documents. Keep the last good one on read failure, mark it stale immediately, and label its age; never merge fields from separate revisions. An observation older than the last accepted observation is rejected until a fresh collection arrives; a clock more than 30 seconds ahead is an error. No progress evidence is a neutral unknown row.
9. Repeated sweeps over identical facts yield identical count values and content revision. New publication timestamps do not make old task evidence newer. A crash before task-end evidence leaves the task open on the next sweep; the progress producer never repairs or writes the ledger.
10. Two writers to one ledger are outside the current protocol: it explicitly requires one invocation and has no lock (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/ledger.md:149). Reject observable corruption or changing reads. Valid-looking concurrent appends cannot reliably be detected by a reader; this design must not promise otherwise.

## Dashboard placement and UI
Current screen order starts with title, freshness and count rows, then optional changes; questions can occupy the gap area, and footer height is reserved separately (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/render.py:1276-1316). Add progress immediately after the count strip, before changes and questions. Do not insert a duplicate bar into every session row.
The view currently carries session row collections and sweep freshness, not a worktree progress collection; add a separate typed collection (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/view.py:373-427).

- Row 1: `Project [#####-----] 5/10 tasks 50% | active 2 | open 5 | blocked 1`.
- Row 2: `Worktree progress 2/7 shown | known 2/3 | age 40s`; `known` is worktrees with fully known counts over active or possibly-active worktrees.
- Rows 3-5: up to three worktree rows, sorted by canonical identity, with selection retained across refresh. Example: `example [#####-----] 2/4 tasks 50% stage 2 of 3`. Spec example: `example [###-------] 1/3 sub-stages, stage 1 of 3`.
- At 80-119 columns use 10 bar cells; 120-159 use 16; 160 or wider use 20. Reserve 20 cells for worktree labels at 80 columns, increasing to 30 at 120 and 40 at 160; truncate names with `...`, never truncate the fraction or state. Full identity and reason appear in the inspector.
- The filled width is floor(bar width times complete divided by total). Percentage is floor(100 times that fraction). Unknown is `[??????????]` plus `unknown`, zero denominator is an empty track plus `0 tasks`; stale values retain the last fraction with `stale` beside it. Partial project coverage labels the fraction `known tasks`, not overall completion.
- Use monochrome `#` and `-`, explicit state words and numeric labels. No color palette or pointer hover is required for this terminal-only proposal. The list plus exported values serves as the text alternative.
- Height budget: progress gets at most five rows. Allocate it only after existing footer, question minimum, session title, heading and one session row fit. Show only the project row when fewer than three progress rows fit. Remaining rows page through a focused worktree list; reserve row 2 for shown/total count. Tab reaches that list; arrow keys move selection and reveal hidden rows.
- Progress never hides required questions or the selected session. Existing question priority reserves a session row under pressure (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/render.py:1318-1339); keep that rule. Existing session capacity is calculated from header/footer reservations, so include progress rows in that reservation (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/render.py:1148-1155).
- Below 80 columns or in the existing too-small mode, retain the current fallback; no progress rows are promised there. Current fallbacks are explicit early returns (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/render.py:1264-1274).

## Compact KPIs
All KPIs, meaning short written measures, come from the same validated progress document as the bars, not independent counters.

| Label | Definition | Data source |
|---|---|---|
| Active | Distinct known-active worktree identities; add `+?` when discovery/membership is incomplete | `worktrees[].active`, scope coverage and `project.activeWorktrees` |
| Open | Eligible known tasks whose latest status is not complete, including not-started tasks | Pinned plan IDs minus ledger-complete IDs, exported as `project.tasks.open` |
| Blocked | Eligible known tasks whose latest verdict is blocked; a subset of Open, not another addition to it | Latest ledger verdict per task, exported as `project.tasks.blocked` |
| Known | Fully measurable active worktrees divided by active or possibly-active discovered worktrees | Package states and null task counts in `worktrees` |

Age is a freshness label beside Known, not a productivity score: current time minus `observedAt`, with stale at more than `maxAgeSeconds`. Do not display velocity, estimated finish time, percent of effort or issue/PR throughput; the proposed inputs do not measure those.

## Spec-stage sub-progress
`stage 1 of 3` means specification before a valid tasklist exists. Stage 2 means a valid tasklist exists and at least one task is not complete. Stage 3 means all tasks are complete and whole-list review/closeout remains a separate status. Never infer stage 3 means merged or released.
The seed explicitly says there is no machine-readable spec sub-stage source today (/home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/seed-brief.md:29). This proposal therefore requires a new record; reading prose cannot meet the spec-count requirement reliably.

- Proposed source: one `spec-progress.json` beside the selected specification source, registered with a stable package identity and worktree identity. This is a new filename, not a claim about an existing file. The spec command creates it; the sweep reads only registered, root-contained records, not arbitrary JSON files.
- The record declares a version, package identity, spec revision, increasing integer generation, update time, an `active` boolean and an ordered list of unique sub-stage IDs, labels and `pending`/`complete` states. Explicit retirement sets active false; completing sub-stages alone does not retire the worktree. Examples of declared sub-stages are requirements captured, design selected, and specification checked. Count complete entries over list length; do not infer a fixed denominator from the number 3 in the outer stage label.
- The selected spec process declares its whole list before completing its first sub-stage. Completion is written only after that process's existing step check succeeds. Changing the list or specification revision starts a new generation with all states pending unless individually rechecked; it never carries forward unchecked completion.
- New record writes must take a stable sibling lock, compare expected generation, validate, write a temporary sibling, flush and sync it, atomically replace the record, then sync its directory. Publish only a complete document. Readers see either old or new bytes; a crash before replacement leaves the old record, not half a new one.
- Retrying the same desired state against the same spec revision is a no-op, even if the completion call is repeated. A differing update with a stale expected generation fails with conflict; it cannot overwrite a newer state. Two spec writers therefore serialize and one must reread before retrying.
- Failed publication leaves the previous sub-stage count and surfaces a publication error to the command. A new sweep does not invent the missing completion. A stale updater cannot mark a different spec revision complete.
- A valid tasklist takes precedence over the spec record, so a crash before the spec writer records a transition cannot leave the dashboard displaying stage 1 forever. Absent or malformed spec records show unknown sub-stage progress, not `0/3`.
- Integration into spec commands is proposed work, not a verified existing capability. The required observer, sweep and ledger files were read; a repository-wide search proving every spec command lacks another count source was not run, so that broader absence is UNVERIFIED.

## Risks and open questions
- Evidence limits: required files were read in excerpts of at most 80 lines. No network, git commands, runtime tests or repository-wide database search were used. Database presence, sweep writer durability, legacy plan formats and existing reusable plan parsers remain UNVERIFIED. The enrichment's broader absence claims were not accepted as code evidence.
- Completion is not a count of `complete` strings. Current grammar allows accepted non-compliant completion and repeated re-review completion, and later blocks/starts invalidate acceptance (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/ledger.md:60-86). The adapter must honor those rules; after a new start, an older complete record cannot supply completion. It reads ledger status, not report-entry evidence content.
- Two valid-looking concurrent ledger writers can produce misleading facts even when reads are stable. Keep the existing single-writer precondition explicit; adding writer exclusion is a separately approved protocol change, not a guarantee provided by this reader.
- A new optional payload can still exhaust the transport budget. The observer bounds reads and rejects oversized files (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/sweepfile.py:178-192). Reserve at most 256 KiB for progress within the existing envelope limit; if exceeded, omit package details as whole records, mark coverage partial and retain an explicit omitted-worktree count. Never truncate JSON or displace session data.
- Current package records expose final-marker and active/state information but no task counts (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/sweep/models.py:329-347). Extending them must not change existing cleanup classifications. A 100% task bar grants no permission to archive, close terminals, commit or merge.
- First implementation scope is managed packages with pinned plans. Legacy or unsupported plan formats must remain visible with unknown counts; decide separately whether supporting them is required before rollout.
- Sweep cadence limits freshness. This variant promises visibility after one sweep and one observer poll, not an unattended real-time update interval. A guaranteed maximum wall-clock delay requires a cadence decision, and possibly an owner-approved new running service.

## Owner decisions
1. **Storage and operating burden:** accept the recommended no-service, no-central-database design, or request central PostgreSQL and authorize the running database and its operations. No database or new service is authorized by this specification.
2. **Meaning of known items:** approve task-only roll-ups, with issue and pull-request counts excluded. This prevents mixing unlike units under one percentage.
3. **Stage meaning:** approve specification, task execution and whole-list review/closeout as the three named stages. This is a proposed product meaning, not an existing machine-readable lifecycle.
4. **Freshness promise:** accept observation-based freshness with a 300-second stale threshold and no new scheduler, or require a guaranteed collection interval. A new daemon or scheduler service needs separate explicit approval.
5. **Coverage:** accept unknown rows for legacy and unrecognized plans at first rollout, or require those formats before release. Do not hide that limitation behind a zero count.

None of these choices is recorded here as an owner answer. The recommended storage is a recommendation, not consent to operate infrastructure.

## Test plan
Tests below are required future checks, not executed results. Build fresh temporary managed packages; do not restore or depend on the issue's removed example package. Use ledger grammar examples as fixture syntax, including user-accepted completion and repeated re-review (/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/skills/sc-implement-protocol/refs/ledger.md:44-86).

| Fixture or injected event | Required result |
|---|---|
| Four unique plan tasks; two complete, one blocked, one untouched | 2/4, open 2, blocked 1; repeat collection unchanged |
| Blocked, authorized acceptance, complete, repeated re-review | Exactly one completed task; a later block or new start removes it |
| Same inputs with no sessions, no report entries and no work report output | Same document facts and bars |
| Empty plan; missing ledger; unreadable ledger; duplicate task IDs; orphan ledger IDs | Respectively 0 tasks, zero complete, unknown, conflict, conflict |
| Plan bytes change after pin; source pin changes; files change between paired reads | Null counts with conflict; never combine old numerator with new denominator |
| Truncated complete line, invalid UTF-8, oversized ledger and valid-looking partial tail | Unknown counts; no invented completion; later valid sweep recovers |
| Two concurrent sweeps with a barrier around collection/publication | Writer lock serializes collection; no older sweep overwrites newer observations |
| Kill publication before flush, before replacement and after replacement | Reader sees complete old or complete new JSON; restarting publication succeeds without duplicate counts |
| Two spec updates with the same expected generation; retry the winner | One wins, one conflicts; retry of identical desired state makes no change |
| Spec list changes revision; absent record; tasklist arrives before spec transition write | Reset unchecked sub-stages; unknown spec fraction; tasklist takes precedence |
| Two worktrees share one package identity, first equal then divergent | Project counts it once when equal, excludes it with partial coverage when divergent |
| Full discovery, incomplete discovery, no active worktrees, payload-budget overflow | Exact total; explicit lower bound; 0 active with no percentage; whole-record omission and partial coverage |
| Duplicate JSON keys, booleans used as counts, negative counts, unsupported major version | Progress unavailable, session view unaffected |
| Old observation arrives after new; clock ahead by 31 seconds; read failure; age 301 seconds | Reject rollback; clock error; stale last-good; stale threshold enforced |
| Screens at 80/120/160 columns, 12/24/40 rows; questions open; many worktrees | Width/height bounds hold, questions and session reservation preserved, every retained worktree reachable |

Before implementation, inspect the existing plan parser and sweep publisher, then decide reuse versus a bounded adapter. This design stage adds no test runner command or new service. Live UI rendering, lock behavior and crash durability remain untested until the implementation checks above run.
