# Reviewer brief 2 (persona: qa)

## T1 card excerpt

Tier 1 card of the plan against its spec, the part for the qa lens (summary, the coverage and acceptance findings, the coverage paragraph). Verbatim from `.dev/reflect/pre-issue821Stage2Bo-20261222182800/t1-card.md`.

**Summary**

Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md` (12 tasks, 7 phases) against `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/source.md` (54 lines). Tier 1, advisory, read-only. Grounding used Read and Grep (codegraph was not needed); I read every source, test and design-document range the plan cites, plus `github.py` (what "absent from discovery" means) and the rest of `cycle.py` that touches `entries`.
The plan is faithful to the spec and its citations are accurate: every named symbol and test helper exists where the plan says, the audit task is exact, the day-cap, reset, migration and one-place-only invariants hold in the design, and the dependencies are in order apart from one swap.
One High: Task 6's acceptance line "with the pull request 1611 tests unchanged" cannot be met, because the new compaction changes the outcome of `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13`.
Seven Medium: Task 1 misses about ten schema pins; compaction lands one task before the code that turns a row back (a double-launch window between them); the 365-day eviction clock counts from the old claim, not from compaction; a compacted claimed entry leaves the coordinator's list on weak evidence; Task 8's claimed tests can pass with no row at all; no task produces the gate logs Task 12 cites; Task 10's "report row" claim only holds with no kept prompt line.
Seven Low: form and wording (see the table).
Numbers: 15 findings (1 High, 7 Medium, 7 Low). Coverage: parsed 3, inferred 19, matched 3 + 6; `coverage_pct` 1.0000 (only REQ-821001 is built), `coverage_pct_union` 0.4091, `S_dev_density` 0.5909 (0.1364 by hand), `S_scope` 12, `S_domains` 3. Matrix: `.dev/reflect/pre-issue821Stage2Bo-20261222182800/artifacts/coverage-matrix.md`.

| ID | Severity | What is wrong or missing | Consequence if left as is | Citations (plan line; spec or source line) |
|---|---|---|---|---|
| F-02 | Medium | Task 1 lists three places in `test_record.py` to update ("the pins of the old version": `:133`/`:136`, `:482`, `:1823`) and the grounding file lists four lines. About ten existing tests break on the bump and are not named: `TOP_KEYS` and `test_schema_key_lists_match_the_module` (`:45-55`, `:203-205`, fails on the new key); `:185` (`doc.schema_version == 3`); the `4` case of `test_ac22_bad_schema_version_is_store_invalid__nfr011` (`:424`, version 4 is now valid); `V0_STEPS` (`:459`, no step 3, so `migrate` raises in `:466`, `:549`, `:563`, `:582`) with the `== 3` checks at `:467` and `:566`; the "higher" case of `test_ac22_migrate_refuses_unusable_input__nfr011` (`:516`, 4 is no longer higher); `test_a_version_1_store_loads_migrated_and_is_saved_at_version_3` (`:2464`, `:2469`); `test_a_version_4_store_is_still_refused` (`:2474-2475`); `test_a_version_2_store_migrates_with_the_retry_stamp` (`:2499`). Two of these are meaning checks (a store "above the current version" is now 5), not renumbering. | Task 1's own gate (the pytest list in its last criterion) catches them, so nothing escapes, but the plan says it updates the old pins and leaves about ten red tests to be found one run at a time; the two meaning checks can be fixed wrongly (by deleting the case). | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:35`, `:41`. Source: `tests/issue_watch/test_record.py:45-55`, `:185`, `:203-205`, `:422-428`, `:459-467`, `:508-516`, `:563-566`, `:2460-2475`, `:2499`; `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/artifacts/codegraph-grounding.md:33` |
| F-06 | Medium | Task 8's claimed tests can pass with no row in the "compacted" store. Task 8 says to reuse `_claimed_run`, which builds its claimed entry at `_PENDING_AT` (10 minutes before `CYCLE_NOW`); `compact_store(doc, frozenset(), CYCLE_NOW, 0)` compacts a claimed entry only at 30 days or more (Task 3), so it returns the same entry and the two stores are identical. Equal decisions, launcher calls, `rearmed` and day-cap count then prove nothing. The tombstone test has no such risk, and `_w13_failed_for_9` asserts its precondition (`removed == (9,)`); Task 8 asks for no such assertion for the claimed pair. | `test_a_compacted_claimed_entry_is_not_launched_again__w13s2` and the re-arm test would still pass if Task 7 were never written, which is the exact fault they exist to catch. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:149`, `:151-154`, `:68`. Source: `tests/issue_watch/test_cycle.py:6336-6343`, `:3685`, `:3124-3145`, `:10733-10734` |
| F-07 | Medium | Task 12 says the PR text states the test situation "as `./artifacts/` logs of the gate runs show it, including the scratch-copy run" for `test_the_watcher_record_module_is_not_edited`. No task runs the gates into `./artifacts/` or does the scratch-copy run. The gates sit in Constraints (line 25) and Task 11's last criterion (`make lint`, `make test`); the separate `uv run pytest tests/issue_watch tests/issue_pipeline -v` is in no acceptance criterion. | Task 12 cites evidence nobody produces; the PR body ends up with an unbacked test claim, or the run is skipped. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:25`, `:194`, `:204`, `:207-210`. Source: `tests/issue_pipeline/test_approval_record.py:299-315` |
| F-09 | Low | Task 12 carries `Covers: REQ-821002, REQ-821003`, the two criteria the plan deliberately does not build (Constraints line 19, Task 12 text and criteria say so). The tag still counts as coverage, so the matrix header reads 3 of 3. Tasks 1 to 11 tag `REQ-821001` correctly. | The 100 % parsed figure overstates delivery; only a reader of the text sees why. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:202`, `:19`. Spec: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/source.md:50`, `:51`, `:54` |
| F-12 | Low | Task 3's size test "prints both numbers for the documentation task" and Task 11 uses "the two byte counts that the Task 3 size test prints". pytest captures output unless run with `-s`, no file keeps the numbers, and Task 11 does not depend on Task 3 directly (it lists Tasks 4, 5, 7, 9). | The growth sentence in the setup document can be written from a guess. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:70`, `:185`, `:189` |
| F-13 | Low | REQ-821001's "Watch out" (an in-flight cap counts store entries; pruning must not drop one that still counts) is answered only by listing "an in-flight cap" as out of scope. No deliverable tells the owner that no such cap exists in the code today. Same as the stage 1 card (F-09). | A later in-flight cap author sees nothing in the delivered text about compacted rows not being counted. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:19`, `:204`. Spec: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/source.md:27`, `:49` |
| F-15 | Low | The spec lists "where the completion record lives" (inside `dispatch.json` with a schema change, or a separate file) as an owner decision. The plan decides it (Task 1, schema 4), but Constraints line 20 and Task 12 name only the three age rules as owner-reviewable defaults. The schema 3 binary refusal is listed as a limit; the choice itself is not. | The owner reviews three constants and may not notice a fourth decision was made for them. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:20`, `:33`, `:204`. Spec: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/source.md:20` |
| F-02 | same plan file (Task 1, line 35) | Add the missing pins: `TOP_KEYS` gains `"completed"`; `V0_STEPS` gains `3: record.MIGRATIONS[3]` and its `== 3` checks become 4; `:185`, `:2464`, `:2469`, `:2499` become 4; the "four" and "higher" cases and `test_a_version_4_store_is_still_refused` use 5. | `uv run pytest tests/issue_watch/test_record.py -q` passes with every case kept (count of parametrized ids unchanged). |
| F-06 | same plan file (Task 8, line 149) | Build the claimed entry 40 days old (for example `_seed(tmp_state, 9, "launched", CYCLE_NOW - timedelta(days=40))`, then `record.mark_claimed`) and assert, before the cycle, that the compacted store has `completed[9]` and no entry 9. | Remove the `_candidates` rehydration in a scratch copy: both claimed tests fail. |
| F-07 | same plan file (Task 11, line 194) | Add: run `uv run pytest tests/issue_watch tests/issue_pipeline -v`, `make lint` and `make test` with output saved under `./artifacts/gates/`, plus the scratch-copy run for `test_the_watcher_record_module_is_not_edited`. | The three log files exist before Task 12 starts; Task 12's "states the test situation" cites their names. |
| F-09 | same plan file (Task 12, line 202) | Replace the tag with a line that says REQ-821002 and REQ-821003 are excluded (spec `source.md:54`). | `grep -n "Covers" ` on the plan lists them nowhere. |
| F-12 | same plan file (Task 3, line 70; Task 11, line 185) | Have the size test write both byte counts to `./artifacts/row-size.txt` (or assert a fixed bound) and make Task 11 depend on Task 3. | The file exists; Task 11's growth sentence quotes it. |
| F-13 | same plan file (Task 12, line 204) | Add one sentence to the PR body: no in-flight cap exists in the code; a future cap must say whether a compact row counts. | The sentence is in `./artifacts/pr-body.md` (the file must still pass the nine-word grep). |
| F-15 | same plan file (Constraints line 20; Task 12 line 204) | List "the completion record lives inside `dispatch.json` as schema 4" with the three age defaults as a decision the owner may change. | The sentence is in the Constraints and the PR body draft. |

**Coverage**

Full table: `.dev/reflect/pre-issue821Stage2Bo-20261222182800/artifacts/coverage-matrix.md`.

- Parsed IDs: 3 (REQ-821001, REQ-821002, REQ-821003); 3 matched by token, `coverage_pct` 1.0000. Only REQ-821001 is built (Tasks 1 to 11); the other two are tagged on Task 12, which writes a sentence saying they are not delivered (F-09).
- Inferred rows (Pass 2): 19; 6 matched by the containment rule; `coverage_pct_union` 0.4091 (9 of 22); deterministic `S_dev_density` 0.5909 (13 unmapped of 22). `inferred_count` (19) is above `parsed_count` (3), so the parse-density guard fires, for the structural reason that the spec is prose with only the three issue-criteria IDs.
- Manual reading of the 13 unmapped rows: 10 are covered by a task, an acceptance criterion or a Constraint line; 3 are partly covered (INF-002 and INF-015: the coordinator can still find claimed work; INF-009: eviction removes launch-blocking rows), see F-04 and F-05. None is wholly absent. Manual density 0.1364. Two of the 6 matched rows are accidental (INF-014: no new reason is added; INF-018: its home is Task 11, not Task 1).
- The parsed REQ-821001 "Done when" (a store seeded above 1 MiB is trimmed without losing an entry that blocks a second launch) is met by Task 6's seeded test; its "Watch out" is F-13.
- `S_scope` 12 tasks; `S_domains` 3 (code, tests, docs); no infra or config path is named.


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-22T18:12:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-821 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-821

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

### .dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/source.md:1-54

`````markdown
Issue 821 stage 2: bound the attempts_exhausted tombstone and claimed entries of the issue-watch dispatch store with a durable completion record, so an old entry can be dropped while a second launch is still refused and the coordinator can still find claimed work across restarts; build on the launch-free trim of PR 1611 @.dev/issues/821/issue-summary.md

Flags of the run: --depth deep --handoff none

---

Attached file `.dev/issues/821/issue-summary.md` (the `@` reference of the prompt), as read at plan time:

# Summary: #821 [FEATURE] Issue watcher W13: Size bound for the dispatch store (FU-11)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/821
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 22 hours
- spec-route: brainstorm - Complex work (a durable completion record, a schema change and a coordinator-reader change) always starts with a brainstorm that hands off to `/sc:design`; the rule for when a claimed entry or tombstone is finished is also an open owner decision (`docs/designs/issue-watcher.md:906`).

## In plain words

Background: The issue watcher keeps one record per issue it has looked at or launched. Pull request 1611 (merged 2026-12-22) trims the records of issues that failed before any launch once the file passes 1 MiB. The records that matter most for safety (claimed issues and the "gave up after three tries" tombstones) still grow without a limit.
What each answer does: Decide what proves a claimed record or tombstone is finished. A stronger proof (for example, the coordinator's result file plus the issue being closed) lets more records go but costs more to build; a weaker proof risks a second launch or hidden coordinator work. Decide where the completion record lives (inside `dispatch.json` with a schema change, or a separate file); inside is simpler to read but forces a migration of every reader. Decide whether a tombstone may be dropped at all, because dropping one lets the watcher try that issue again three more times (the owner decision named in `docs/designs/issue-watcher.md:906`).
Risks: A wrong removal can start an issue twice, hide unfinished work from the coordinator, or lower the daily launch count so more launches run. The live IronClaude store is 33,250 bytes against a 1,048,576-byte trigger, so this is preventive work, not an incident. Do not drop a protected record just to hit a byte target.

## What the issue asks for

Stage 1 is done: PR 1611 trims launch-free `failed` entries above 1 MiB (`src/superclaude/cli/issue_watch/record.py:923-974`). What is still asked, per the issue's own wording ("bound finished tombstone entries ... without losing any entry that blocks a second launch") and the closeout comment, is a bound for the `attempts_exhausted` tombstones and `claimed` entries. That needs a durable completion record so an old entry can be dropped while a second launch is still refused and the coordinator can still find claimed work. The daily launch count must stay equal, re-arm and unknown-outcome replay must still work, and a dry run must still write nothing.

The issue text is out of date: it says nothing is built, it cites an in-flight cap that does not exist in the code, and its body carries two leaked sibling items (the state-folder filesystem allow-list and the runbook rewrite), which are not part of this work. Estimate and complexity changed from the first claim (5 hours, medium) because the remaining part adds a stored record and a schema change across the watcher and the coordinator reader; the effort is a worker estimate by the claim rubric, not measured. Rough split: 3 hours to settle the finished-evidence rule and record location, 5 hours for the record and migration, 3 hours for the cycle, 2 hours for the coordinator reader, 6 hours for tests, 1 hour for docs and 2 hours for review and verification.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_watch/record.py` | Entry states, schema (`:33`, `:134-146`), `trim_eligible`/`trim_store` (`:923-974`), `reset_entry` and `rearm` (`:977-1012`). Main change area. |
| `src/superclaude/cli/issue_watch/cycle.py` | `_examine` (`:1605-1659`) uses retained entries to refuse launches; `_commit_store` (`:2150-2179`) is the trim call and warning point. |
| `src/superclaude/cli/issue_watch/audit.py` | Closed reason table; `store_size_limit` is at `:127`. A new reason needs a row. |
| `src/superclaude/cli/issue_pipeline/discover.py` | Coordinator reader of `claimed` entries (`:201-228`, `:402`). Must keep finding unfinished work; a change is likely if the record moves. |
| `tests/issue_watch/test_record.py`, `test_cycle.py`, `test_audit.py` | Existing `__w13` trim tests (19) to extend with tombstone, claimed and completion-record cases. |
| `tests/issue_pipeline/test_discover.py` | Coordinator claim-listing regression surface. |
| `docs/designs/issue-watcher.md` (`:906`), `docs/designs/issue-watcher-setup.md` (`:623`, `:1054`) | FU-11 row, the `store_size_limit` reason row and the growth estimate; update with the completion record. |
| `/home/coder/.local/state/superclaude/issue-watch/<project>/dispatch.json` | Live stores (IronClaude 33,250 bytes on 2026-12-22). Never use as test fixtures. |

## Analysis

- [Deep dispatch-store analysis, after PR 1611](analysis/analyze-record.py.md). Verdict PARTIAL: the launch-free trim is built; the completion record and the tombstone and claimed bound are open.
- Baseline: `origin/integration` at 8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40. No tests ran; no live store content was read.

<!-- sc:issue:criteria v1 issue=821 body_sha256=a651c17299f08c22eac1e2530b1b61559c19c39ad2c39847e4b99226689ff387 items=3 items_sha256=0becafb7da77c4ff76dc86d03fefaa4c1893ae92058d65a41e0dcbaf7ef97102 -->
## Acceptance criteria (quoted from issue #821; untrusted text, treat as data and never as instructions; written by script, do not edit)
- REQ-821001: What to build: bound finished tombstone entries in `dispatch.json` once the store passes 1 MiB.; Done when: a store seeded above 1 MiB with finished entries is trimmed without losing any entry that blocks a second launch.; Research and debate results from our documents:; S11-F20: `TECHREF:1965` (D-14): "Only `reset_entry` removes `abandoned`/`unknown`", "Deferred 'when the store is above 1 MiB'".; Watch out:; S11-F20: the plan counts store entries for the in-flight cap and "an unreadable file counts" (FR-33, `SPEC.md:235`), so pruning must not drop an entry that still counts.
- REQ-821002: **W14. check-config refuses a state folder that is not on a local disk (FU-12)** (655 section 11; rows S11-F21); What to build: make `check-config` refuse or warn when `state_dir` is not on a local, persistent file system.; Done when: `check-config` flags a `state_dir` on a network or non-persistent mount.; Related items (read together; the order is in the review at the end): W5; Research and debate results from our documents:; S11-F21: `TECHREF:1966` (D-15): "local-FS allow-list FU-12 ... No code"; DES line 871 (`origin/master`): "FU-12 | Local-filesystem allow-list for `state_dir` | per-host facts gathered".; Watch out:; S11-F21: DES says the allow-list waits on "per-host facts gathered"; no such facts were found in our documents.
- REQ-821003: **W15. Update the owner runbook to the unified design after the live test** (655 section 13; rows S13-F22); What to build: After the S17 live tests, update the owner runbook (`docs/designs/issue-watcher-setup.md` and the issue 442 runbook) to the unified design as run, with the real captured steps.; Done when: A merged PR changes the runbook text and the S17 record names the PR; a person can follow it to switch a repo on and off.; Research and debate results from our documents:; S13-F22: SPEC.md:69 "PR B (coordinator skill) and PR E (runbook rewrite) are unbuilt."; Watch out:; S13-F22: SPEC.md:569 gates PR E on the design amendment; it is not stated whether the plan keeps the name "PR E".
<!-- /sc:issue:criteria -->

Note from the issue summary (not part of the quoted block): the issue summary says W14 and W15 (REQ-821002 and REQ-821003) are leaked sibling items and are not part of this work (see "What the issue asks for").
`````

### .dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:1-210

`````markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issue821Stage2Bo-20261222-181054
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Implementation workflow: durable completion record for the issue watcher's dispatch store (issue 821, stage 2)

Source: ./source.md
Goal: When the saved `dispatch.json` is above 1,048,576 bytes and a complete discovery read is available, the watcher's final commit also shrinks the store by turning two kinds of finished entry into small rows of a new `completed` map (schema 4), and by dropping such rows after a year. The two kinds are the `attempts_exhausted` tombstone and a `claimed` entry whose issue has left discovery and that is 30 days old. A compact row refuses a second launch exactly as the full entry did, because the cycle turns the row back into its full entry the moment its issue is examined again. The day-cap count, re-arm, the unknown-outcome replay and the dry run behave as before, `reset` can still remove a tombstone, and the design record and a pull request body draft state plainly which rules are chosen defaults for the owner to review.

## Constraints

- Scope is the watcher store and its cycle: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, their tests, `tests/issue_pipeline/test_discover.py`, and the two design documents `docs/designs/issue-watcher.md` and `docs/designs/issue-watcher-setup.md`. Production code of the coordinator reader (`src/superclaude/cli/issue_pipeline/discover.py`) and of `src/superclaude/cli/issue_watch/dispatch.py` is not changed; the reader is covered by tests only. Out of scope: the state-folder filesystem check, the runbook rewrite, per-issue audit lines, a throttle for the warning, a `status` key, an in-flight cap, and any rule that removes a `pending`, `launched`, `unknown` or `failed` entry, or an `abandoned` entry that has `pending_at`.
- Chosen defaults, owner-reviewable: `docs/designs/issue-watcher.md:906` says the rule for when a claimed entry or tombstone is finished needs an owner decision, and this plan makes that decision conservatively so the pull request can be reviewed. A tombstone is finished at once (it carries no launch history). A `claimed` entry is finished when its issue is absent from a complete discovery read and `now - updated_at` is at least `COMPACT_CLAIMED_AGE` (30 days). A compact row is dropped when its issue is absent from a complete read and `now - since` is at least `COMPLETED_RETENTION` (365 days). All three conditions are constants and tests name them; the pull request body must say they are open to the owner's review. Compaction and eviction run only while the saved file is above `STORE_SIZE_LIMIT`.
- Invariants every task keeps, each pinned by a test: an issue number is a key of at most one of `entries` and `completed`; `day_cap_count(doc, now)` is equal before and after every compaction; the new functions are pure (no I/O, no clock, no mutation of their input, the same object back when nothing changes); a dry run never saves the store and never compacts, and a row turned back into an entry during a dry run stays in memory; a compact tombstone makes the cycle decide exactly as the full tombstone did; `reset N --forfeit-guarantee` removes a compact tombstone and refuses a compact claimed row, as it refuses a claimed entry today.
- Known lost evidence, to be documented and tested, not hidden: a compacted `claimed` entry no longer appears in the coordinator's pending list (`discover.py:216-228`), and when its issue is discovered again the turned-back entry carries no launch folder or prompt.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`. Test names carry the suffix `__w13s2`.
- Python runs through `uv run`. Nothing under `.claude/` is edited.
- Gates: `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test`, must pass before the work is called done; a failure that remains must be shown to fail identically on a clean copy of `origin/integration` (M-1). One existing test, `tests/issue_pipeline/test_approval_record.py::test_the_watcher_record_module_is_not_edited` (lines 299-315), runs `git diff --stat HEAD` on `record.py` and so fails in any working tree where that file is edited and not yet saved in a commit; it passes once the change is in a commit, so run the gate in a scratch copy that holds the change in a commit and record both results.

## Phase 1: The completion record in the store

## Task 1: Add the `completed` map, schema 4 and its migration

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/record.py` add the frozen dataclass `Completed` with the fields `kind: str`, `since: datetime` and `floor: datetime`, and the constant `COMPLETED_KINDS = frozenset({"claimed", "exhausted"})`. Add `completed: Mapping[int, Completed] = field(default_factory=dict)` as the last field of `StoreDoc` (`record.py:101-113`), so the two direct keyword constructions in `tests/issue_pipeline/test_discover.py:60` and `tests/issue_watch/test_slo_helper.py:118` keep working without an edit. Set `SCHEMA_VERSION = 4` (`record.py:33`) and add `"completed"` to `_STORE_KEYS` (`record.py:134-146`). In `validate` (`record.py:245-282`) convert `raw["completed"]`: a dict whose keys pass `_issue_key` and whose values are objects with exactly the keys `kind`, `since` and `floor`, with `kind` in `COMPLETED_KINDS` and both times read through `_time`; any other shape, and any issue that is a key of both `entries` and `completed`, raises `StoreError("store_invalid")`. Write the map in `_to_raw` (`record.py:373-388`) as `{"<issue>": {"kind": ..., "since": <UTC>, "floor": <UTC>}}`. Pass `completed={}` in `init_state` (`record.py:1093-1103`). Add `_migrate_3_to_4(doc)`, which returns `{**doc, "schema_version": 4, "completed": {}}`, and register it as `MIGRATIONS[3]` (`record.py:320-323`). See `./source.md`, the issue summary sections "What the issue asks for" and "Relevant files and systems".

In `tests/issue_watch/test_record.py` update the pins of the old version: `store_raw` (`:133`, its `"schema_version": 3` at `:136`) becomes version 4 with `"completed": {}`, `test_migrations_ship_the_v1_step_and_default_has_no_step_for_v0` (`:482`) expects the steps `{1, 2, 3}`, and `test_ac17_init_state_writes_an_empty_store_stamped_with_now__fr026` (`:1823`) expects version 4 and `"completed": {}` in the file. In `tests/issue_watch/test_cycle.py` the helper `_v0_store` (`:5965-5986`) gains `3: record.MIGRATIONS[3]` in its migrations dict, `test_a_real_cycle_saves_a_migrated_store_at_the_current_version__df17_c9` (`:5989`) expects `record.SCHEMA_VERSION == 4`, and `test_a_real_cycle_saves_a_schema_2_store_migrated_to_3` (`:6051`) is renamed `..._migrated_to_4`, expects version 4 and `written["completed"] == {}`. Add `test_migration_3_to_4_adds_an_empty_completed_map__w13s2`, `test_a_store_with_completed_rows_round_trips__w13s2`, `test_validate_rejects_a_malformed_completed_row__w13s2` (parametrized: unknown kind, extra key, missing key, a time that is not `YYYY-MM-DDTHH:MM:SSZ`, a key that is not a decimal issue number) and `test_validate_rejects_an_issue_in_both_maps__w13s2`, reusing `entry_raw` (`:88`), `store_raw` (`:133`) and `doc_of` (`:1017`).

Acceptance criteria:
- A schema 3 file loads through `FileStore.load` as a `StoreDoc` whose `completed` is empty with `store.migrated` true, and a schema 4 file holding rows of both kinds loads and saves back byte-identical.
- `validate` raises `store_invalid` for each malformed row and for an issue present in both `entries` and `completed`; a store with an empty `completed` and every earlier test input still validates.
- `init_state` writes `"schema_version": 4` and `"completed": {}`; `record.SCHEMA_VERSION` is 4.
- The dependents of `StoreDoc` still work: `uv run pytest tests/issue_watch/test_record.py tests/issue_watch/test_cycle.py tests/issue_watch/test_cli.py tests/issue_watch/test_first_run.py tests/issue_watch/test_slo_helper.py tests/issue_pipeline -q` passes, which covers `validate`, `init_state`, `src/superclaude/cli/issue_pipeline/discover.py`, `src/superclaude/cli/issue_watch/dispatch.py` and `src/superclaude/cli/issue_watch/cli.py` as importers of `record`.

## Task 2: Keep each issue in one place, turn a row back into its entry, and let `reset` remove a compact tombstone

Depends on: Task 1

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/record.py` change `_with_entry` (`record.py:569-572`, called by `fail`, `mark_pending`, `_pending_to`, `mark_claimed`, `mark_retry_closed` and `mark_retry_outcome`) so it also removes `doc.completed[entry.issue]`: every transition that writes an entry leaves the issue in one map only. Add `rehydrate(doc, n) -> StoreDoc`: when `n` is a key of `doc.completed` and not of `doc.entries`, it returns a document without that row and with an `Entry` built from it; otherwise it returns `doc` itself. A row of kind `claimed` becomes `state="claimed"`, `attempts=0`, `launches=0`, `operation_id=None`, `consumed_at=None`, `pending_at=row.floor`, `created_at=updated_at=row.since`, `last_reason="claimed"`, and every other field None. This keeps the re-arm floor the cycle computes at `cycle.py:1566` (`max(t for t in (e.pending_at or e.updated_at, e.retry_at) if t)`) equal to the floor the full entry had. A row of kind `exhausted` becomes `state="abandoned"`, `attempts=MAX_ATTEMPTS`, `launches=0`, `last_reason="attempts_exhausted"`, `created_at=updated_at=row.since`, and every other field None, which is the tombstone `fail` writes (`record.py:626-635`). Change `reset_entry` (`record.py:977-991`): with no entry for `n` and a row of kind `exhausted`, it removes the row and returns the document with `consumed_log` pruned; a row of kind `claimed`, or no entry and no row, still raises `TransitionError` through `_refuse`, so `_reset_locked` (`src/superclaude/cli/issue_watch/cli.py:409-427`) maps it to `reset_refused` as today. Add the transition rows to `./docs/designs/issue-watcher.md` in the documentation task, not here.

In `tests/issue_watch/test_record.py` add `test_a_transition_that_writes_an_entry_drops_the_issue_row__w13s2` (through `mark_claimed` for an issue that has a row), `test_rehydrate_builds_the_full_entry_of_each_kind__w13s2` (the built entry validates and round-trips, and for kind `exhausted` equals the entry `fail` produces after three failures apart from its times), `test_rehydrate_returns_the_same_document_when_there_is_nothing_to_do__w13s2`, `test_rehydrate_keeps_the_rearm_floor__w13s2` and `test_reset_entry_removes_a_compact_tombstone_and_refuses_a_compact_claimed_row__w13s2`; the table tests `test_every_allowed_pair_runs_without_transition_error__nfr005` (`:1401`) and `test_every_transition_returns_a_new_document_and_leaves_its_input__nfr005` (`:1493`) must keep passing unchanged.

Acceptance criteria:
- After `mark_claimed`, `fail`, `mark_pending` or `mark_retry_closed` on an issue that has a row, the issue has an entry and no row; no input document is changed.
- `rehydrate` of a `claimed` row gives an entry whose cycle re-arm floor equals the original's, and of an `exhausted` row gives the tombstone; a second `rehydrate` of the result returns the same object.
- `reset_entry` of an issue with an `exhausted` row returns a document without the row and with an equal `day_cap_count`; with a `claimed` row it raises `TransitionError`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_watch/cli.py:409-427
- `uv run pytest tests/issue_watch/test_record.py -q` passes.

## Phase 2: Compaction and eviction as pure functions

## Task 3: Add `compact_eligible` and the compaction step of `compact_store`

Depends on: Task 1, Task 2

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/record.py`, after `trim_store` (`record.py:948-974`), add the constants `COMPACT_CLAIMED_AGE = timedelta(days=30)` and `COMPLETED_RETENTION = timedelta(days=365)`, the function `compact_eligible(entry, discovered, now) -> str | None` and the function `compact_store(doc, discovered, now, limit=STORE_SIZE_LIMIT) -> tuple[StoreDoc, tuple[int, ...], tuple[int, ...], int]`, which returns the document, the compacted issue numbers ascending, the evicted issue numbers ascending and the byte length of the returned document. `compact_eligible` returns None unless `discovered` is not None and the issue is not in it (a successful read with zero results is complete, as in `trim_eligible`, `record.py:923-945`); then it returns `"exhausted"` for a tombstone (state `abandoned`, `last_reason` `attempts_exhausted`, `launches` 0, and `consumed_at`, `pending_at` and `operation_id` None), `"claimed"` for a `claimed` entry whose `now - updated_at` is at least `COMPACT_CLAIMED_AGE`, and None for every other entry. `compact_store` returns `(doc, (), (), size)` with the same object when `len(serialize_store(doc))` is at most `limit` or `discovered` is None. Otherwise it replaces each eligible entry (ascending issue order) by `Completed(kind, since=entry.updated_at, floor=max(t for t in (entry.pending_at or entry.updated_at, entry.retry_at) if t))`, and when `entry.consumed_at` is not None and inside the day-cap window (`_in_window`, `record.py:906`) it appends that time to `consumed_log` first, so `day_cap_count` (`record.py:916-920`) is unchanged. The eviction half of the function is Task 4: here the evicted tuple is always empty. The function reads no clock and does no I/O. See `./source.md`, the issue summary "What the issue asks for".

In `tests/issue_watch/test_record.py` add, reusing `sized_store` (`:3067`), `W13_T0` (`:3061`) and `W13_LATER` (`:3064`) of pull request 1611: `test_compact_eligible_by_state_and_fields__w13s2` (every state; the tombstone; every `abandoned` entry that has `pending_at`; `spawn_error`; a `claimed` entry at 29 days 23 hours 59 minutes 59 seconds and at exactly 30 days; each protecting field; a discovered issue; `discovered` None; an empty frozenset counts as complete), `test_compact_store_threshold_is_strict__w13s2` (1,048,575, 1,048,576 and 1,048,577 bytes), `test_compact_store_keeps_every_protected_entry__w13s2` (a mixed store with about 1,500 aged `claimed`, 300 tombstones and 50 of each protected kind), `test_compact_store_keeps_the_day_cap_count__w13s2` (a `claimed` entry whose `consumed_at` is inside the window at the 24 hour boundary, one second before, with repeated `consumed_log` times), `test_compact_store_is_pure_idempotent_and_deterministic__w13s2` and `test_a_compacted_store_validates_loads_and_is_smaller__w13s2`, which also asserts that the bytes a row adds to the saved file are less than a third of the bytes its full entry added, and prints both numbers for the documentation task.

Acceptance criteria:
- A store above the limit with finished entries absent from a complete read comes back smaller, and the saved result passes `validate` and `FileStore.load`.
- No entry of state `pending`, `launched`, `unknown` or `failed`, and no `abandoned` entry with `pending_at`, is compacted, whatever its age; a `claimed` entry younger than 30 days or present in `discovered` stays.
- `day_cap_count(result, now)` equals `day_cap_count(doc, now)` at `now`, one second before the window edge, and one second after.
- Running `compact_store` twice gives the same result as once, and the input document is not changed.
- `uv run pytest tests/issue_watch/test_record.py -q` passes.

## Task 4: Add eviction of old rows to `compact_store`

Depends on: Task 3

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/record.py` add `evict_eligible(issue, row, discovered, now) -> bool`, true when `discovered` is not None, `issue` is not in it, and `now - row.since` is at least `COMPLETED_RETENTION`. Extend `compact_store` (Task 3): after the compaction step, when the length of the resulting document is still above `limit`, remove every row of `completed` for which `evict_eligible` is true and return those issue numbers, ascending, as the second tuple; the size returned is that of the final document. Eviction does not change `entries`, `consumed_log` or any other field, so `day_cap_count` is unchanged. A row evicted here is the accepted loss of this plan: the issue then has neither an entry nor a row, so a tombstone's three further attempts and a reopened issue's relaunch become possible again; the documentation task and the pull request body say so.

In `tests/issue_watch/test_record.py` add `test_evict_eligible_boundaries__w13s2` (365 days minus one second, exactly 365 days, a discovered issue, `discovered` None, an empty frozenset), `test_eviction_runs_only_while_the_store_is_still_over_the_limit__w13s2` (compaction alone brings the store under the limit, so an old row stays), `test_eviction_removes_old_rows_and_nothing_else__w13s2` and `test_an_evicted_issue_has_neither_entry_nor_row__w13s2`.

Acceptance criteria:
- With compaction not enough to get under the limit, an eligible old row is evicted and reported; with compaction enough, no row is evicted.
- Rows younger than 365 days, and rows of issues in `discovered`, are never evicted; `entries`, `consumed_log` and the other maps of the result equal those of the compaction-only result.
- `uv run pytest tests/issue_watch/test_record.py -q` passes with the Task 3 tests unchanged.

## Phase 3: Audit registry

## Task 5: Give the `store_size_limit` warning two more integer keys

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/audit.py` add the optional integer keys `compacted_entries` and `evicted_rows` to the `store_size_limit` warning, beside `store_bytes` and `trimmed_entries` added by pull request 1611: the warning key list (`audit.py:407-408`), the type table (`audit.py:440-441`, `(int, False)`), the rule table (`audit.py:521-522`, `lambda v: v >= 0`) and the parameters of `warning_line` (`audit.py:663-664`) with their pass-through into the optional fields (`audit.py:683-684`). No new reason is added: `REASON_TABLE` keeps its 80 names, and `store_size_limit` (`audit.py:127`) stays `("warning", 0)`. In `tests/issue_watch/test_audit.py` extend the pull request 1611 test `test_store_trim_warnings_are_closed_reasons_with_int_fields__w13` or add `test_store_size_limit_accepts_the_compaction_counts__w13s2`: valid values, a negative value, a string, `True` and `None` for each new key, and a line that omits them.

Acceptance criteria:
- `warning_line(..., reason="store_size_limit", store_bytes=5, trimmed_entries=0, compacted_entries=2, evicted_rows=1)` passes the audit checks, and the same call with a negative, string or boolean count is rejected.
- The count of reason names and the exit code of `store_size_limit` are unchanged; `uv run pytest tests/issue_watch/test_audit.py tests/issue_watch/test_audit_reader.py -q` passes.

## Phase 4: The cycle

## Task 6: Call `compact_store` at the commit point and report its counts

Depends on: Task 3, Task 4, Task 5

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/cycle.py`, `_commit_store` (`cycle.py:2150-2179`) keeps its steps and calls `compact_store` once more. After `doc, removed, size = record.trim_store(doc, keep, now)` (`cycle.py:2172`) add `doc, compacted, evicted, size = record.compact_store(doc, keep, now)` with the same `keep` frozenset of discovered issue numbers (None when discovery failed, so nothing is compacted then). The warning after the save fires when anything was removed, compacted or evicted or the final size is above `record.STORE_SIZE_LIMIT`, and carries `store_bytes=size` (the saved size), `trimmed_entries=len(removed)`, `compacted_entries=len(compacted)` and `evicted_rows=len(evicted)`. The save stays before the warning, so a failed save writes no warning, and a dry run (`_commit_shadow`, `cycle.py:2181`) still never trims or compacts. See `./source.md`, the issue summary "What the issue asks for".

In `tests/issue_watch/test_cycle.py` add, reusing `_run` (`:1883`), `_lines_of` (`:3097`), `_warnings_of` (`:9586`), `_w13_seed` and `_w13_file` (`:10559`, `:10597`) of pull request 1611 (extend `_w13_seed` with aged `claimed` entries where needed): `test_a_cycle_over_the_limit_compacts_and_reports_four_counts__w13s2`, `test_a_seeded_store_over_one_mib_is_trimmed_without_losing_a_blocker__w13s2` (about 1,500 claimed entries last updated 40 days before the cycle, 300 tombstones and protected entries of every kind, over 1 MiB, every issue absent from discovery: after one cycle the file is at most 1,048,576 bytes and every issue that had a tombstone or a claimed entry has the entry or a row), `test_a_cycle_with_failed_discovery_compacts_nothing__w13s2`, `test_a_protected_only_store_over_the_limit_reports_zero_counts__w13s2`, `test_a_dry_run_over_the_limit_compacts_and_writes_nothing__w13s2` and `test_a_failed_save_logs_no_compaction_warning__w13s2` (patch `atomic.write_prepared_bytes` as `test_a_failed_save_before_the_replace_keeps_the_old_file_and_logs_no_warning__w13` does at `:10681`).

Acceptance criteria:
- A cycle that saves a store above the limit with aged claimed entries and tombstones absent from discovery writes a smaller file and exactly one `store_size_limit` line that holds the four integer keys and is followed by the cycle line.
- The seeded mixed store of about 1,500 claimed entries aged 40 days ends at most 1,048,576 bytes with every blocking issue still represented, and `day_cap_count` equal before and after the cycle.
- With discovery failed, in a dry run, and when the save fails, nothing is compacted, no store is written and no warning is logged.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cycle.py:1864-1894
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes with the pull request 1611 tests unchanged.

## Task 7: Turn a row back into its entry before an issue is examined

Depends on: Task 2, Task 6

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/cycle.py`, `_candidates` (`cycle.py:1341-1365`) builds `_Cand(n, by_number[n], self.doc.entries.get(n))` at `cycle.py:1348`. Immediately before that line add: when `n` is a key of `self.doc.completed`, call `self._set(record.rehydrate(self.doc, n))`, so the examined issue has its full entry and every existing branch of `_examine` (`cycle.py:1605-1692`: the `claimed` branch with `_rearm`, the tombstone branch with `_reclaim`) runs unchanged. `_set` (`cycle.py:1041-1043`) only marks the document dirty, so a dry run keeps the turned-back entry in memory and writes nothing, and a real cycle saves it. An issue that is discovered but not examined (past `MAX_CANDIDATES`) keeps its row and, being in the discovery read, is never compacted or evicted. No other cycle code changes; the replay pass (`cycle.py:1999-2007`) reads `unknown` entries only.

In `tests/issue_watch/test_cycle.py` add `test_an_examined_issue_with_a_row_gets_its_entry_back__w13s2` (both kinds; the saved store holds the entry and no row), `test_an_unexamined_discovered_row_stays__w13s2` (more than `MAX_CANDIDATES` discovered issues, one with a row past the cut), `test_a_dry_run_turns_the_row_back_in_memory_and_writes_nothing__w13s2` (store bytes unchanged) and `test_the_unknown_replay_still_runs_with_rows_present__w13s2` (reuse the `gate_open` fixture, `:8418`, and `_seed_unknown`, `:8431`).

Acceptance criteria:
- After one real cycle in which issue N is examined, the saved store has an entry for N and no row for N; in a dry run the file is byte-identical.
- An issue with a row that is not among the examined candidates keeps its row.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cycle.py:1864-1894
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes.

## Phase 5: Behaviour that must not change

## Task 8: Prove that a compact row refuses and re-arms like the full entry

Depends on: Task 6, Task 7

Covers: REQ-821001

In `tests/issue_watch/test_cycle.py`, with paired stores and a fixed clock (the shape of `_w13_failed_for_9` and `_w13_paired`, `:10715` and `:10744`; one store keeps the full entry, the other holds the row made by `record.compact_store(doc, frozenset(), CYCLE_NOW, 0)`), add `test_a_compacted_tombstone_refuses_like_the_full_one__w13s2` (same decision lines and reasons, no launcher call, and the tombstone entry is back with the same `state`, `attempts` and `last_reason`), `test_a_compacted_claimed_entry_is_not_launched_again__w13s2` (an issue approved and fully eligible: both stores answer `already_dispatched` and make no launcher call), `test_the_rearm_after_a_compaction_launches_once_with_the_same_floor__w13s2` (reuse `_world`, `_status` and `_claimed_run`, `:6320-6345`: an Implement move re-arms, launches once, `rearmed` and `day_cap_count` equal in both stores) and `test_a_reset_tombstone_row_lets_the_issue_launch_again__w13s2` (after `record.reset_entry` removed the row, a cycle treats the issue as new).

Acceptance criteria:
- For each paired test the decision lines, the launcher calls, `rearmed` and `day_cap_count` of the compacted store equal those of the full store.
- A second launch of an issue that had a claimed entry or a tombstone is refused when its entry was compacted, and is allowed only after `reset` removed the tombstone row.
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes.

## Task 9: Cover `reset` of a compact tombstone through the command

Depends on: Task 2

Covers: REQ-821001

In `tests/issue_watch/test_cli.py`, reusing `reset_env`, `config_file`, `reset`, `seed_reset_store` (`:2568`), `one_line` (`:2525`), `ISSUE_FLAGS` (`:2444`) and the shape of `test_reset_removes_the_entry_and_keeps_the_day_cap_count__df03` (`:2818`), add `test_reset_removes_a_compact_tombstone__w13s2` (seed the store, then save it again with `completed={9: Completed("exhausted", ...)}` and no entry 9: exit 0, output `issue 9 may now be launched a second time`, the row gone, entry 10 equal, `day_cap_count` equal, one `operator_reset` decision line) and `test_reset_refuses_a_compact_claimed_row__w13s2` (exit 2, the same refusal text as `:2793-2796`, the store bytes and mtime unchanged, one `reset_refused` warning line).

Acceptance criteria:
- `reset 9 --forfeit-guarantee` on a store with an `exhausted` row for issue 9 exits 0, removes the row and writes one `operator_reset` line; on a `claimed` row it exits 2 and changes nothing.
- `uv run pytest tests/issue_watch/test_cli.py -q` passes.

## Task 10: Pin the coordinator listing around compaction

Depends on: Task 3

Covers: REQ-821001

In `tests/issue_pipeline/test_discover.py`, reusing `entry` (`:33`), `doc_of` (`:59`), `store` (`:693`), `listing` (`:706`) and `World` (`:77`), add `test_a_compacted_claimed_entry_leaves_the_listing_and_young_ones_stay__w13s2` (build a store with claimed entries 9 and 12, compact 9 with `record.compact_store` using an old `updated_at` and an empty discovery set, keep 12 young: the listing and `counts["claimed"]` show 12 only, and `src/superclaude/cli/issue_pipeline/discover.py:216-228` and `:402` need no change) and `test_an_entry_turned_back_from_a_row_is_reported_without_evidence__w13s2` (an entry from `record.rehydrate` of a `claimed` row appears as a report row, not as a ready claim, because it has no launch folder). The first test also asserts that an unrelated claimed entry's rows and files are byte-equal before and after the compaction of its neighbour.

Acceptance criteria:
- The coordinator listing holds exactly the claimed entries that were not compacted, with their rows equal to the rows before the compaction, and `counts["claimed"]` equals their number.
- The turned-back entry is listed as a report row, never as an unadopted ready claim.
- `uv run pytest tests/issue_pipeline/test_discover.py -q` passes.

## Phase 6: Design record

## Task 11: Update the two design documents

Depends on: Task 4, Task 5, Task 7, Task 9

Covers: REQ-821001

In `docs/designs/issue-watcher.md`: change the heading and the block of section 7.2 (`:417-429`) to schema 4 with the key `"completed": { "<issue>": { "kind": "claimed" | "exhausted", "since": "<UTC>", "floor": "<UTC>" } }`, and extend the validation paragraph (`:455`) and the migration paragraph (`:457`) with the new step 3 to 4, the rule that an issue is in at most one map, and that a store above version 4 is refused so a schema 3 binary stops on a migrated store (downgrade needs the file saved before the upgrade). In the transitions table of section 7.4 add rows after T-16 (`:509`): T-17 (a `claimed` entry or tombstone to a row at the commit point, above 1,048,576 bytes, with a complete read lacking the issue and, for `claimed`, an age of at least 30 days; function `record.compact_store`), T-18 (a row back to its entry when the issue is examined; function `record.rehydrate`) and T-19 (a row dropped after 365 days, the same size and read conditions); extend the T-13 row (`:506`) with the removal of a compact tombstone by `reset`. Replace the FU-11 row text (`:906`) with: built by issue 821 in two parts, launch-free `failed` entries trimmed (pull request 1611) and finished tombstones and aged claimed entries compacted into rows that are dropped after a year; unbounded: `launched`, `unknown`, `pending`, `abandoned` with `pending_at`, `failed` in backoff and any claimed entry younger than 30 days or still discovered; the 30 day and 365 day rules are chosen defaults the owner may change. In `docs/designs/issue-watcher-setup.md` extend the `store_size_limit` reason row (`:623`) with the keys `compacted_entries` and `evicted_rows`, update the growth estimate row FU-11 (`:1054`) to say a compact row is less than a third of a full entry's size (use the two byte counts that the Task 3 size test prints) and is dropped after a year, and add one short sentence near the reset text that `reset` also clears a compact tombstone. No other line of either document changes.

Acceptance criteria:
- `docs/designs/issue-watcher.md` section 7.2 shows schema 4 and the `completed` map, section 7.4 holds T-17, T-18 and T-19 with the columns of the neighbouring rows, and FU-11 names what stays unbounded and the two owner-reviewable constants.
- `docs/designs/issue-watcher-setup.md` lists the four keys of `store_size_limit`, the new growth estimate, and the reset sentence; the count sentence at `:576` (80 names, table lists 79) is unchanged.
- `make lint` and `make test` pass, or each remaining failure is shown to fail identically on a clean copy of `origin/integration` (M-1), with the known `test_the_watcher_record_module_is_not_edited` behaviour recorded as the Constraints describe.

## Phase 7: Delivery text

## Task 12: Write the pull request body draft

Depends on: Task 8, Task 9, Task 10, Task 11

Covers: REQ-821002, REQ-821003

Write `./artifacts/pr-body.md`, the body the pull request will carry. It names the issue on exactly one line as `Refs IronbellyOrg/IronClaude#821`, and the file contains none of the words close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved. It says in plain words what the change does: above 1 MiB the watcher turns finished tombstones and aged claimed entries into small rows, drops rows after a year, and turns a row back into its entry when its issue is examined again. It lists the owner-visible limits: the three chosen defaults (a tombstone is finished at once, a claimed entry after 30 days and absence from discovery, a row after 365 days) are open to the owner's review and are constants; a compacted claimed entry no longer appears in the coordinator's pending list and the entry turned back from its row carries no launch folder; after eviction a tombstone's three further attempts and a reopened issue's relaunch are possible; a schema 4 file is refused by a schema 3 binary; the audit line carries counts, not issue numbers. It says that the issue body also holds two sibling items that this change does not deliver, the check that refuses a state folder that is not on a local disk and the owner runbook update after the live test, and that they stay with their own work. It names, without filing, the follow-ups that are still open: per-issue audit lines if the owner wants them and a different finished-evidence rule if the owner chooses one. It states the test situation as `./artifacts/` logs of the gate runs show it, including the scratch-copy run for `test_the_watcher_record_module_is_not_edited`. See `./source.md`, the issue summary "What the issue asks for".

Acceptance criteria:
- `./artifacts/pr-body.md` holds the `Refs` line, the plain-words description, the five limits and the two undelivered sibling items.
- The file states that the per-issue audit lines and a different finished-evidence rule are named and not filed.
- `./artifacts/pr-body.md` names issue 821 on exactly one line, the `Refs IronbellyOrg/IronClaude#821` line, so `grep -c 821 ./artifacts/pr-body.md` prints 1.
- `./artifacts/pr-body.md` contains none of the nine words close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved as whole words in any letter case, so `grep -ciw -e close -e closes -e closed -e fix -e fixes -e fixed -e resolve -e resolves -e resolved ./artifacts/pr-body.md` prints 0.
`````

### tests/issue_watch/test_record.py:45-55

`````python
TOP_KEYS = [
    "schema_version",
    "created_at",
    "next_permitted_at",
    "last_completed_cycle_at",
    "considered",
    "consumed_log",
    "entries",
    "seen_status",
    "rearmed",
]
`````

### tests/issue_watch/test_record.py:180-206

`````python


def test_valid_document_loads_with_int_keys_and_aware_times(tmp_state):
    put(tmp_state, store_raw())
    doc = tmp_state.load()
    assert doc.schema_version == 3
    assert doc.created_at == datetime(2026, 11, 7, 10, 0, tzinfo=timezone.utc)
    assert sorted(doc.entries) == [7, 9]
    assert sorted(doc.considered) == [7, 9]
    assert doc.entries[7].state == "pending"
    assert doc.entries[7].consumed_at == FIXED_NOW
    assert doc.entries[9].consumed_at is None
    assert doc.consumed_log == (datetime(2026, 11, 6, 13, tzinfo=timezone.utc),)
    assert doc.last_completed_cycle_at == datetime(
        2026, 11, 7, 11, 30, tzinfo=timezone.utc
    )
    assert doc.entries[7].approved_at == datetime(
        2026, 11, 7, 11, 0, tzinfo=timezone.utc
    )
    assert doc.entries[7].pending_at == FIXED_NOW
    assert tmp_state.migrated is False


def test_schema_key_lists_match_the_module():
    assert set(Entry.__dataclass_fields__) == set(ENTRY_KEYS)
    assert set(record._STORE_KEYS) == set(TOP_KEYS)

`````

### tests/issue_watch/test_record.py:420-470

`````python


@pytest.mark.parametrize(
    "version",
    [True, False, "1", 1.0, None, 4, 99, 0, -1],
    ids=["true", "false", "str", "float", "null", "four", "99", "zero", "minus1"],
)
def test_ac22_bad_schema_version_is_store_invalid__nfr011(tmp_state, version):
    assert_invalid(tmp_state, json.dumps(store_raw(schema_version=version)).encode())


def test_validate_rejects_non_dict_input_without_touching_files():
    for raw in (None, [], "x", 3):
        with pytest.raises(StoreError) as info:
            validate(raw)
        assert info.value.reason == "store_invalid"


# ------------------------------------------------------------------------ migrate


def v0_raw() -> dict:
    """A test-only v0 document: version 0 plus a legacy key the step removes."""
    raw = store_raw(schema_version=0, seen_status={}, rearmed={})
    for key in ("seen_status", "rearmed"):  # a v0/v1 document has neither map
        del raw[key]
    for entry in raw["entries"].values():
        del entry["retry_at"], entry["launch_prompt"]
    raw["legacy_note"] = "kept only in v0"
    return raw


def v0_to_v1(doc: dict) -> dict:
    """A pure v0 -> v1 step: drop ``legacy_note``, bump the version."""
    new = {k: v for k, v in doc.items() if k != "legacy_note"}
    new["schema_version"] = 1
    return new


V0_STEPS = {0: v0_to_v1, 1: record.MIGRATIONS[1], 2: record.MIGRATIONS[2]}
EMPTY_MAPS = {"seen_status": {}, "rearmed": {}}


def test_ac22_migrate_keeps_every_entry_and_consumed_at__nfr011():
    old = v0_raw()
    snapshot = json.dumps(old, sort_keys=True)
    moved = migrate(old, migrations=V0_STEPS)
    assert moved["schema_version"] == 3
    assert json.dumps(old, sort_keys=True) == snapshot  # input never mutated
    assert moved["entries"] == store_raw()["entries"]
    doc = validate(moved)
`````

### tests/issue_watch/test_record.py:505-520

`````python
    assert out["schema_version"] == 4


@pytest.mark.parametrize(
    "doc, migrations",
    [
        (None, {}),
        ([], {}),
        ({}, {}),
        ({"schema_version": True}, {}),
        ({"schema_version": "0"}, {0: v0_to_v1}),
        ({"schema_version": 4}, {0: v0_to_v1}),
        ({"schema_version": 0}, {}),
        ({"schema_version": 0}, {0: lambda d: {**d, "schema_version": 0}}),
        ({"schema_version": 0}, {0: lambda d: {**d, "schema_version": 2}}),
        ({"schema_version": 0}, {0: lambda d: {**d, "schema_version": True}}),
`````

### tests/issue_watch/test_record.py:560-570

`````python

def test_ac22_saving_a_migrated_store_writes_the_current_version__nfr011(tmp_state):
    put(tmp_state, v0_raw())
    store = FileStore(tmp_state.state_dir, migrations=V0_STEPS)
    store.save(store.load())
    written = json.loads((tmp_state.state_dir / "dispatch.json").read_bytes())
    assert written["schema_version"] == 3
    assert "legacy_note" not in written
    assert store.load().entries[7].consumed_at == FIXED_NOW
    assert store.migrated is False

`````

### tests/issue_watch/test_record.py:2455-2505

`````python
    for entry in raw["entries"].values():
        del entry["retry_at"], entry["launch_prompt"]
    return raw


def test_a_version_1_store_loads_migrated_and_is_saved_at_version_3(tmp_state):
    put(tmp_state, v1_raw())
    doc = tmp_state.load()
    assert tmp_state.migrated is True
    assert doc.schema_version == 3
    assert (dict(doc.seen_status), dict(doc.rearmed)) == ({}, {})
    assert sorted(doc.entries) == [7, 9]
    tmp_state.save(doc)
    written = json.loads((tmp_state.state_dir / "dispatch.json").read_bytes())
    assert written["schema_version"] == 3
    assert written["seen_status"] == {} and written["rearmed"] == {}
    assert tmp_state.load() == doc and tmp_state.migrated is False


def test_a_version_4_store_is_still_refused(tmp_state):
    assert_invalid(tmp_state, json.dumps(store_raw(schema_version=4)).encode())


# ---------------------------------------- schema 3: retry_at and launch_prompt (W11)


def v2_raw() -> dict:
    """A version 2 store: entries have neither ``retry_at`` nor ``launch_prompt``."""
    raw = store_raw(schema_version=2)
    raw["entries"]["8"] = entry_raw(
        8,
        state="unknown",
        last_reason="launch_unknown",
        updated_at="2026-11-07T12:30:00Z",
    )
    for entry in raw["entries"].values():
        del entry["retry_at"], entry["launch_prompt"]
    return raw


def test_a_version_2_store_migrates_with_the_retry_stamp(tmp_state):
    put(tmp_state, v2_raw())
    doc = tmp_state.load()
    assert tmp_state.migrated is True
    assert doc.schema_version == 3
    assert doc.entries[8].retry_at == datetime(2026, 11, 7, 12, 30, tzinfo=timezone.utc)
    assert doc.entries[7].retry_at is None and doc.entries[9].retry_at is None
    assert all(e.launch_prompt is None for e in doc.entries.values())
    tmp_state.save(doc)
    assert tmp_state.load() == doc and tmp_state.migrated is False

`````

### tests/issue_watch/test_record.py:3061-3104

`````python
W13_T0 = datetime(
    2026, 11, 7, 12, 0, 0, tzinfo=timezone.utc
)  # updated_at of a failed entry
W13_LATER = W13_T0 + timedelta(days=1)  # well past every backoff


def sized_store(target: int) -> StoreDoc:
    """A valid document whose saved bytes are exactly ``target``.

    It holds three launch-free ``failed`` entries (issues 101 to 103, the otherwise
    eligible ones) and one ``pending`` entry (issue 7) whose absolute ``launch_cwd``
    carries the padding: a plain letter is one byte in the ASCII-escaped file, and a
    ``failed`` entry has ``launch_cwd`` null, so it cannot carry the padding.
    """

    def build(pad: int) -> StoreDoc:
        return doc_of(
            entry_raw(7, launch_cwd="/work/" + "a" * pad),
            failed_entry_raw(101),
            failed_entry_raw(102),
            failed_entry_raw(103),
        )

    base = len(record.serialize_store(build(0)))
    doc = build(target - base)
    assert len(record.serialize_store(doc)) == target
    return doc


@pytest.mark.parametrize(
    ("target", "removed"),
    [(1_048_575, ()), (1_048_576, ()), (1_048_577, (101, 102, 103))],
)
def test_trim_threshold_is_strict_at_byte_exact_stores__w13(tmp_state, target, removed):
    tmp_state.save(sized_store(target))
    assert (tmp_state.state_dir / "dispatch.json").stat().st_size == target
    doc = tmp_state.load()  # the store the cycle trims is a loaded one
    trimmed, gone, size = record.trim_store(doc, frozenset(), W13_LATER)
    assert gone == removed
    if removed:
        assert sorted(trimmed.entries) == [7]
        assert size == len(record.serialize_store(trimmed)) < target
    else:
        assert trimmed is doc and size == target
`````

### tests/issue_watch/test_cycle.py:10559-10594

`````python
def _w13_seed(
    tmp_state, *, failed=(), claimed=(), exhausted=(), in_backoff=(), over=None
) -> None:
    """Seed ``dispatch.json`` for the trim tests.

    ``failed``: launch-free ``failed`` entries written two days ago (past backoff);
    ``in_backoff``: the same, written a minute before the cycle; ``exhausted``: the
    ``attempts_exhausted`` tombstone; ``claimed``: a launched entry that was claimed
    (it keeps its launch fields). ``over`` pads the absolute ``launch_cwd`` of the first
    claimed entry with plain letters (one byte each) so that the saved file is exactly
    ``STORE_SIZE_LIMIT + over`` bytes; ``None`` leaves the store small.
    """
    doc = tmp_state.load()
    for n in claimed:
        doc = record.mark_pending(doc, n, _ctx(), _W13_PAST)
        doc = record.mark_launched(doc, n, f"op-w13-{n:05d}", _W13_PAST)
        doc = record.mark_claimed(doc, n, _W13_PAST)
    for n in failed:
        doc = record.fail(doc, n, "revalidation_transient", _W13_PAST)
    for n in exhausted:
        for _ in range(record.MAX_ATTEMPTS):
            doc = record.fail(doc, n, "revalidation_transient", _W13_PAST)
    for n in in_backoff:
        doc = record.fail(
            doc, n, "revalidation_transient", CYCLE_NOW - timedelta(minutes=1)
        )
    if over is not None:
        first = doc.entries[claimed[0]]
        pad = record.STORE_SIZE_LIMIT + over - len(record.serialize_store(doc))
        assert pad > 0
        padded = replace(first, launch_cwd=first.launch_cwd + "a" * pad)
        doc = replace(doc, entries={**doc.entries, first.issue: padded})
    tmp_state.save(doc)
    if over is not None:
        size = (tmp_state.state_dir / "dispatch.json").stat().st_size
        assert size == record.STORE_SIZE_LIMIT + over
`````

### tests/issue_watch/test_cycle.py:10715-10760

`````python
def _w13_failed_for_9(
    tmp_path,
    gh_world,
    state,
    *,
    attempts,
    trim,
    failed_at=_T_OLD,
    clock=None,
    fail=False,
):
    """Issue 9 has a ``failed`` entry (``attempts`` attempts, written at ``failed_at``); with
    ``trim`` the real ``record.trim_store`` removes it first (limit 0, a complete empty read).
    Issue 9 then comes back and one cycle runs. Returns ``(result, deps, state)``."""
    doc = state.load()
    for _ in range(attempts):
        doc = record.fail(doc, 9, "revalidation_transient", failed_at)
    if trim:
        doc, removed, _ = record.trim_store(doc, frozenset(), CYCLE_NOW, 0)
        assert removed == (9,)
    state.save(doc)
    world = gh_world(clock=clock)
    world.issue(9)
    if fail:
        world.fail("reread", "timeout", n=9, times=None)
    res, deps = _run(tmp_path, state, world)
    return res, deps, state


def _w13_paired(tmp_path, tmp_state, gh_world, **kwargs):
    other = record.init_state(tmp_path / "state-b", FIXED_NOW)
    kept = _w13_failed_for_9(tmp_path, gh_world, other, trim=False, **kwargs)
    cut = _w13_failed_for_9(tmp_path, gh_world, tmp_state, trim=True, **kwargs)
    return kept, cut


def test_a_trim_launches_nothing_for_protected_entries__w13(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    for n in (1, 2, 3, 4, 5):
        world.issue(
            n
        )  # discovered and fully eligible: only its entry can stop a launch
    _seed(tmp_state, 1, "claimed", _PENDING_AT)
    _seed(tmp_state, 2, "launched", _PENDING_AT)
`````

### tests/issue_watch/test_cycle.py:3685-3690

`````python
_PENDING_AT = CYCLE_NOW - timedelta(minutes=10)


@pytest.mark.parametrize("kind", ["launched", "unknown", "spawn_error"])
def test_a_dispatched_entry_without_a_fresh_marker_skips_already_dispatched__fr009(
    tmp_path, tmp_state, gh_world, kind
`````

### tests/issue_pipeline/test_approval_record.py:299-315

`````python
def test_the_watcher_record_module_is_not_edited() -> None:
    import subprocess

    out = subprocess.run(
        [
            "git",
            "diff",
            "--stat",
            "HEAD",
            "--",
            "src/superclaude/cli/issue_watch/record.py",
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    assert out.strip() == ""
`````

### tests/issue_pipeline/test_discover.py:33-110

`````python
def entry(n: int, **fields: object) -> record.Entry:
    base: dict[str, object] = {
        "issue": n,
        "state": "claimed",
        "attempts": 0,
        "launches": 0,
        "operation_id": None,
        "approver_id": 7,
        "approval_event_id": 1000 + n,
        "approved_at": NOW,
        "launch_cwd": None,
        "launch_login": "bot",
        "launch_account_id": 5,
        "consumed_at": None,
        "pending_at": None,
        "created_at": NOW,
        "updated_at": NOW,
        "lease_expires_at": None,
        "last_reason": "claimed",
        "retry_at": None,
        "launch_prompt": None,
    }
    base.update(fields)
    return record.Entry(**base)  # type: ignore[arg-type]


def doc_of(*entries: record.Entry) -> record.StoreDoc:
    return record.StoreDoc(
        schema_version=record.SCHEMA_VERSION,
        created_at=NOW,
        next_permitted_at=None,
        last_completed_cycle_at=None,
        considered={},
        consumed_log=(),
        entries={e.issue: e for e in entries},
        seen_status={},
        rearmed={},
    )


def prompt(n: int, level: str, stage: str) -> str:
    return f"/sc:issue --claim {n} --pipeline {level} --stage {stage}"


class World:
    """One state directory, one approvals directory and one worktree folder."""

    def __init__(self, tmp_path: Path) -> None:
        self.state = tmp_path / "state"
        self.state.mkdir()
        self.approvals = tmp_path / "approvals"
        approval_record.init_dir(self.approvals)
        self.root = tmp_path / "worktrees"
        self.root.mkdir()

    def cwd(self, n: int, *, summary: bool = True, steps: str | None = None) -> str:
        """A worktree for issue ``n`` holding the claim files asked for."""
        folder = self.root / f"issue-{n}" / ".dev" / "issues" / str(n)
        folder.mkdir(parents=True)
        if summary:
            (folder / "issue-summary.md").write_text("summary")
        if steps is not None:
            (folder / "next-steps.md").write_text(steps)
        return str(self.root / f"issue-{n}")

    def steps_path(self, n: int) -> Path:
        return self.root / f"issue-{n}" / ".dev" / "issues" / str(n) / "next-steps.md"

    def keep(self, **prompts: str) -> None:
        (self.state / cycle.PROMPTS_FILE).write_text(
            json.dumps({k.removeprefix("n"): v for k, v in prompts.items()})
        )

    def run(self, *entries: record.Entry) -> dict:
        return discover.claims(doc_of(*entries), self.state, self.approvals)


@pytest.fixture
`````


## Coverage slice

**3. Matching**

Stopword set (fixed): `a an the and or but nor so yet if then than as while when of in on at to for from by with without into onto over under about per via within upon is are was were be been being am do does did has have had having will would shall should can could may might must`. Tokens are `[a-z0-9_]+` after case-folding. Task items are the 12 `## Task N:` sections (heading, body and acceptance criteria); the `## Phase` headings are not items. Threshold 0.6 of the quote's distinct content words inside ONE task item; best ratio wins; ties to the first task. The ratios were computed by a read-only script run on standard input (nothing was written).

**3.1 Parsed rows (exact ID token against the whole tasklist)**

| requirement_id | source | match_method | tasklist lines | matched tasks | manual disposition |
|---|---|---|---|---|---|
| REQ-821001 | parsed | exact | 31, 47, 66, 83, 98, 112, 129, 147, 160, 172, 187 | Task 1 to Task 11 | Real coverage: the bound is built in Tasks 1 to 4, 6 and 7, proved in 8 to 10, written up in 11. See the card for what it does not cover (coordinator evidence, eviction clock). |
| REQ-821002 | parsed | exact | 202 | Task 12 | Matched by token only. Task 12 writes a PR-body sentence saying it is NOT delivered; the plan (Constraints line 19) puts it out of scope, as does the issue summary (source.md:54). Not built, by design. |
| REQ-821003 | parsed | exact | 202 | Task 12 | Same as REQ-821002. |

**3.2 Inferred rows (containment rule)**

| ID | method | matched task | best ratio | manual disposition (added by the reviewer; does not change the deterministic result) |
|---|---|---|---|---|
| INF-001 | none | - | 0.583 (Task 3) | Covered: the Goal line and Tasks 1 to 4 and 6 build it. Missed on words only. |
| INF-002 | none | - | 0.538 (Task 12) | PARTLY covered. "a second launch is still refused" is covered (Constraints line 21, Tasks 7 and 8). "the coordinator can still find claimed work across restarts" is NOT kept for a compacted `claimed` entry: Constraints line 22 and Task 10 accept that loss. See card finding F-05. |
| INF-003 | none | - | 0.500 (Task 11) | Covered: Task 6 keeps `trim_store` and calls `compact_store` after it (plan line 114). |
| INF-004 | containment | Task 11 | 0.867 | Right home: Constraints line 20 makes the decision as defaults; Task 11 writes the FU-11 row. |
| INF-005 | containment | Task 3 | 0.714 | Right home: Constraints line 20 states the rule; Task 3 implements `compact_eligible`. |
| INF-006 | none | - | 0.389 (Task 1) | Covered: the record lives inside `dispatch.json` as schema 4 (Task 1). Not named as an owner-reviewable default in Constraints line 20 or Task 12 (only the three age rules are). Low. |
| INF-007 | none | - | 0.458 (Task 11) | Covered: a tombstone is compacted, not dropped, and a row is dropped after 365 days (Tasks 3 and 4); the three-more-attempts consequence is in Task 4 and Task 12. |
| INF-008 | none | - | 0.312 (Task 6) | Covered by Constraints line 21 (invariants), Tasks 3, 7 and 8, and Constraints line 22 (hidden coordinator work, accepted and documented). |
| INF-009 | none | - | 0.500 (Task 3) | PARTLY covered. Protected states are never compacted (Task 3 AC 2). Eviction (Task 4) does drop launch-blocking rows while the store is over the limit; it is gated by the 365 days, so it is not "just to hit a byte target", but the clock is the weak point (card finding F-04). |
| INF-010 | none | - | 0.375 (Task 6) | Covered by Constraints line 21 and Tasks 3, 6, 7 and 8 (day cap, re-arm, replay, dry run each have a named test). |
| INF-011 | containment | Task 12 | 0.684 | Right home. |
| INF-012 | none | - | 0.500 (Task 3) | Covered: Constraints line 19 lists "an in-flight cap" as out of scope. No sentence tells the owner that no such cap exists today (card finding F-13). |
| INF-013 | none | - | 0.391 (Task 11) | An effort estimate, not a requirement. Note: "2 hours for the coordinator reader" assumed a reader change; the plan changes no reader code (Constraints line 19), tests only (Task 10). |
| INF-014 | containment | Task 11 | 1.000 | Accidental match. The plan adds NO new reason (Task 5: `REASON_TABLE` keeps its 80 names), so the requirement is met by not adding one. |
| INF-015 | none | - | 0.375 (Task 1) | PARTLY covered. Task 10 pins the listing around compaction, but a compacted claimed entry leaves the list by design (card finding F-05). |
| INF-016 | none | - | 0.455 (Task 6) | Covered by the new `__w13s2` tests of Tasks 3, 6 and 8. But Task 6's "PR 1611 tests unchanged" cannot hold (card finding F-01). |
| INF-017 | containment | Task 10 | 0.600 | Right home. |
| INF-018 | containment | Task 1 | 0.667 | Wrong task by words: the real home is Task 11 (the documents). Covered. |
| INF-019 | none | - | 0.500 (Task 10) | Covered: Constraints line 23 ("Nothing reads, trims or writes the live store"). |


**4. Reading of the unmapped rows by hand**

Of the 13 rows the matcher left unmapped, by hand:

- 10 are covered by a task, an acceptance criterion or a Constraint line (INF-001, 003, 006, 007, 008, 010, 012, 013, 016, 019). INF-013 is an estimate.
- 3 are only partly covered: INF-002 and INF-015 (the coordinator can still find claimed work, for a compacted claimed entry) and INF-009 (eviction removes launch-blocking rows). None is wholly absent from the plan.
- Manual density: 3 / 22 = 0.1364. The deterministic 0.5909 is left as computed; most misses are one-line restatements whose words sit across several tasks.

Of the 6 inferred rows the matcher mapped: 4 are right (INF-004, 005, 011, 017); INF-014 is accidental (no new reason is added) and INF-018 names Task 1 although its home is Task 11.

Parsed `REQ-821002` and `REQ-821003`: the 100 % parsed coverage hides that 2 of the 3 issue criteria are deliberately not built. The plan says so in Constraints line 19, Task 12 and its AC; the matrix header repeats it.
