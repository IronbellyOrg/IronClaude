# Reviewer brief 1 (persona: analyzer)

## T1 card excerpt

Tier 1 card of the plan against its spec, the part for the analyzer lens (summary, the design-flow and code-form findings, what was found sound, the risk list). Verbatim from `.dev/reflect/pre-issue821Stage2Bo-20261222182800/t1-card.md`.

**Summary**

Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md` (12 tasks, 7 phases) against `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/source.md` (54 lines). Tier 1, advisory, read-only. Grounding used Read and Grep (codegraph was not needed); I read every source, test and design-document range the plan cites, plus `github.py` (what "absent from discovery" means) and the rest of `cycle.py` that touches `entries`.
The plan is faithful to the spec and its citations are accurate: every named symbol and test helper exists where the plan says, the audit task is exact, the day-cap, reset, migration and one-place-only invariants hold in the design, and the dependencies are in order apart from one swap.
One High: Task 6's acceptance line "with the pull request 1611 tests unchanged" cannot be met, because the new compaction changes the outcome of `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13`.
Seven Medium: Task 1 misses about ten schema pins; compaction lands one task before the code that turns a row back (a double-launch window between them); the 365-day eviction clock counts from the old claim, not from compaction; a compacted claimed entry leaves the coordinator's list on weak evidence; Task 8's claimed tests can pass with no row at all; no task produces the gate logs Task 12 cites; Task 10's "report row" claim only holds with no kept prompt line.
Seven Low: form and wording (see the table).
Numbers: 15 findings (1 High, 7 Medium, 7 Low). Coverage: parsed 3, inferred 19, matched 3 + 6; `coverage_pct` 1.0000 (only REQ-821001 is built), `coverage_pct_union` 0.4091, `S_dev_density` 0.5909 (0.1364 by hand), `S_scope` 12, `S_domains` 3. Matrix: `.dev/reflect/pre-issue821Stage2Bo-20261222182800/artifacts/coverage-matrix.md`.

| ID | Severity | What is wrong or missing | Consequence if left as is | Citations (plan line; spec or source line) |
|---|---|---|---|---|
| F-01 | High | Task 6's last acceptance line says `uv run pytest tests/issue_watch/test_cycle.py -q` passes "with the pull request 1611 tests unchanged". One of those tests cannot pass once Tasks 3 and 6 are built. `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13` seeds one claimed entry and one tombstone (`exhausted=(600,)`), discovery returns nothing (a complete read), and the file is exactly 1 byte over the limit (`over=1`). `trim_store` finds nothing; the new `compact_store` then turns the tombstone ("finished at once", plan line 20) into a row, so the file drops under the limit. The test asserts `saved > record.STORE_SIZE_LIMIT` and `tmp_state.load().entries == before`; both fail. Its sibling `test_an_empty_discovery_read_trims_eligible_entries__w13` still passes, because the trim already brings that file under the limit before compaction runs. Task 6 already adds a replacement (`test_a_protected_only_store_over_the_limit_reports_zero_counts__w13s2`), so the old test has to be rewritten, not kept. | The implementer meets a red test the plan says not to touch, and must edit it against the acceptance line, weaken compaction against the design, or stop. The acceptance check as written cannot be satisfied. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:123` (also `:114`, `:116`, `:20`). Source: `tests/issue_watch/test_cycle.py:10656-10669`, `:10559-10594` (`_w13_seed`, `over`), `:10634-10653`; `src/superclaude/cli/issue_watch/cycle.py:2163-2179` |
| F-03 | Medium | Compaction is built and wired into the cycle (Task 6) one task before the code that turns a row back into its entry (Task 7, "Depends on: Task 2, Task 6"). Between them the commit point writes rows that nothing reads back: an issue that has only a row reaches `_examine` with `entry` None (`cycle.py:1348`, `:1609-1610`), takes the new-issue path to `_launch` and `mark_pending` (allowed from no entry, `record.py:657-659`), which launches a second session. The plan resumes by task ("run the same command again"), so a stop or a per-task commit after Task 6 leaves exactly this code. Task 7's tests need rows, but can seed them with `record.compact_store` or by saving a store directly, so Task 6 is not needed first. | A task boundary exists where the watcher can double-launch. It is transient on a feature branch, but it is the one safety property the whole plan is about, and no test of Tasks 6 to 7 would show it. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:110`, `:127`, `:131`. Source: `src/superclaude/cli/issue_watch/cycle.py:1341-1365`, `:1605-1692`; `src/superclaude/cli/issue_watch/record.py:649-686` |
| F-04 | Medium | The eviction clock counts from the entry's last change, not from compaction or from the issue's absence. Task 3 stamps `since=entry.updated_at`; Task 4 drops a row when the issue is absent from the current complete read and `now - since` is at least 365 days, and runs on rows made in the same call. So an entry changed more than a year ago, whose issue is absent in one cycle (a label taken off and put back counts), is compacted and, if the store is still over the limit, evicted in the same commit. The plan, Goal and PR text say rows are "dropped after a year", which a reader takes as a year as a row. The stated accepted loss is "a reopened issue's relaunch"; the real exposure is any absent-for-one-cycle issue with an entry older than a year. It needs a store still over 1 MiB after wholesale compaction, so it is rare, but it is the one path that deletes a launch guard. | A second session for a claimed issue (or three more attempts for a tombstone) after a short absence, while the owner was told the guard lasts a year. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:68`, `:85`, `:20`, `:15`, `:204`. Spec: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/source.md:20`, `:21` |
| F-05 | Medium | For a `claimed` entry "finished" means only: absent from a complete discovery read and 30 days since `updated_at`. The coordinator evidence is not used. The coordinator's listing sorts claimed entries into `unadopted`, `adopted`, `governed` and `report` (`discover.py:216-228`) and scans `result.md` and `stage.md` only for issues in the claimed set (`discover.py:402-403`, `:331-363`). A claimed entry that is 30 days old, not yet adopted, and whose issue left discovery for any reason (closed, label removed, reassigned) therefore vanishes from both. The spec asks that the coordinator "can still find claimed work across restarts" and says the reader "must keep finding unfinished work". The plan states the loss (Constraints line 22, Task 10) and sends the default to the owner, so this is a decision to confirm, not a hidden defect; but "unadopted for 30 days" is exactly the case the coordinator wants to see. | Old unadopted claims disappear silently from the coordinator's wake report; the first sign is a missing result file. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:20`, `:22`, `:174-178`. Spec: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/source.md:1`, `:25`, `:36`. Source: `src/superclaude/cli/issue_pipeline/discover.py:216-228`, `:331-363`, `:402-403`; `src/superclaude/cli/issue_watch/github.py:1392-1435` |
| F-08 | Medium | Task 10's second criterion says the entry turned back from a `claimed` row "is listed as a report row". That holds only when no kept prompt line exists for the issue. `_resolve` falls back to `launch-prompts.json`, which the watcher writes before every launch it makes (`cycle.py:1906`, `:2328-2340`); with a kept line the entry classifies as `unadopted` with `ready` False (level none, no adoption row) or `governed`, not as a `report` row (`discover.py:121-147`, `:154-183`). The test passes only because its `World` never calls `keep()`. | The check is not true for watcher-launched claims, and an implementer may bend code to make a report row appear. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:174`, `:177-178`. Source: `src/superclaude/cli/issue_pipeline/discover.py:121-183`; `src/superclaude/cli/issue_watch/cycle.py:1906`, `:2309-2340`; `tests/issue_pipeline/test_discover.py:101-104` |
| F-10 | Low | Tasks 2, 6 and 7 each end a criteria block with a "Start state:" bullet that points at code the task does not change (`cli.py:409-427`, `cycle.py:1864-1894`). It states no outcome to check. | None beyond noise in a compliance pass. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:57`, `:122`, `:138` |
| F-11 | Low | Task 11 ends "No other line of either document changes". Section 7.3 keeps its diagram and line "claimed: terminal" (`issue-watcher.md:487`), which T-17 and T-18 contradict (a claimed entry becomes a row and returns). Same pattern as the stage 1 card (F-07). | The design document disagrees with its own table. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:189`. Source: `docs/designs/issue-watcher.md:469-488` |
| F-14 | Low | Task 3 says to reuse `sized_store` for the byte-exact threshold test (1,048,575, 1,048,576, 1,048,577). `sized_store` holds three failed entries and one pending entry, none of which `compact_store` can compact, so at 1,048,577 bytes the result equals the input and the test could not tell a strict `>` from `>=`. It needs one compactable tombstone in the builder. | A threshold test that cannot fail on the off-by-one it is named for. | Plan: `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md:70`. Source: `tests/issue_watch/test_record.py:3067-3087`, `:3090-3104` |
| F-01 | `.dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-181054/TASK-WF-issue821Stage2Bo-20261222-181054.md` (Task 6, lines 116 and 123) | Say that `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13` is rewritten (seed a protected entry only: a claimed entry under 30 days, an `in_backoff` entry, a `pending`/`launched` entry; no tombstone) and that every other PR 1611 test stays unchanged. Move the tombstone case to the new `__w13s2` test. | `uv run pytest tests/issue_watch/test_cycle.py -q -k "w13"` passes; a scratch run with the old test unchanged shows the two failing assertions at `test_cycle.py:10667` and `:10669`. |
| F-03 | same plan file (Tasks 6 and 7, lines 110 and 127) | Swap the order: Task 7 (rehydrate in `_candidates`) first, depending on Task 2 and writing its rows with `record.compact_store` or a saved store; Task 6 then depends on Task 7. | In the plan, "Depends on" of Task 6 names Task 7; Task 7's tests pass with no `_commit_store` change. |
| F-04 | same plan file (Tasks 3 and 4, lines 68 and 85; Goal line 15; Task 12 line 204) | Either stamp `since` at compaction time (the 30-day claimed test keeps using `entry.updated_at`; `rehydrate` keeps `floor`), or keep `since=entry.updated_at` and word the rule everywhere as "a year after the entry's last change, even if the row was made today". Add a test that a row made this call from a 400-day-old entry is, or is not, evicted in the same call, whichever the owner picks. | The new test names the chosen rule; `grep -n "after a year" ` in the plan and the PR-body draft shows the exact wording. |
| F-05 | same plan file (Constraints line 22; Task 12 line 204) | Name the claimed-entry rule as the main owner decision in the PR body, with the sentence that an unadopted claim older than 30 days and absent from discovery leaves the coordinator's list and file scan. Optional follow-up to name, not build: a guard that keeps a claimed entry while the coordinator has no adoption row. | `./artifacts/pr-body.md` holds the sentence; Task 10's first test pins the listing before and after. |
| F-08 | same plan file (Task 10, lines 174 and 177-178) | Say the turned-back entry is listed as `report` only when no kept prompt line exists, and as `unadopted` with `ready` false or `governed` when one does; test both (with and without `world.keep(...)`). | Both cases appear in `uv run pytest tests/issue_pipeline/test_discover.py -q`. |
| F-10 | same plan file (lines 57, 122, 138) | Delete the three "Start state:" bullets, or turn each into a check ("the launch path is unchanged: `git diff` shows no change in `_launch`"). | The bullets are gone or name a check. |
| F-11 | same plan file (Task 11, line 189) | Add the section 7.3 diagram lines (row, return, the "claimed: terminal" line) to the edit list, or state in T-17 that the diagram is not updated. | Reading section 7.3 and 7.4 shows the same transitions. |
| F-14 | same plan file (Task 3, line 70) | Say the threshold test needs a builder with one compactable tombstone, not `sized_store` as it is. | At 1,048,577 bytes the result is smaller than the input; at 1,048,576 it is the same object. |

**What I checked and found sound**

- Citations. Every plan line that cites code, test or document text says what the plan claims: `record.py` 33, 101-113, 134-146, 245-282, 320-323, 373-388, 569-572, 627-636, 906, 916-920, 923-945, 948-974, 977-991, 1093-1103; `cycle.py` 1041-1043, 1348, 1566, 1605-1692, 1864-1894, 1997-2007, 2150-2179, 2181; `audit.py` 127, 407-408, 440-441, 521-522, 663-684; `cli.py` 409-427; `discover.py` 216-228, 402; `dispatch.py` 101, 231-238; the two design documents (`issue-watcher.md` 417-429, 455, 457, 506, 509, 906; `issue-watcher-setup.md` 576, 623, 1054); `test_approval_record.py` 299-315.
- Names. Every helper the tests reuse exists at the cited line: `entry_raw` 88, `store_raw` 133, `doc_of` 1017, `sized_store` 3067, `W13_T0`/`W13_LATER` 3061/3064 and the two `nfr005` table tests 1401/1493 in `test_record.py`; `_run` 1883, `_lines_of` 3097, `_warnings_of` 9586, `_w13_seed` 10559, `_w13_file` 10597, `_w13_failed_for_9` 10715, `_w13_paired` 10744, `_world` 6320, `_status` 6332, `_claimed_run` 6336, `gate_open` 8418, `_seed_unknown` 8431 in `test_cycle.py`; `reset_env` 2462, `config_file` 134, `reset` 2501, `seed_reset_store` 2568, `one_line` 2525, `ISSUE_FLAGS` 2444 in `test_cli.py`; `entry` 33, `doc_of` 59, `World` 77, `store` 693, `listing` 706 in `test_discover.py`. The failed-save patch target (`superclaude.cli.swarm.atomic.write_prepared_bytes`, `test_cycle.py:10690`) works because `FileStore.save` imports it inside the function.
- (a) One place only. The invariant is enforced three ways: `validate` rejects a key in both maps, `_with_entry` drops the row, `rehydrate` swaps one for the other. The only code that reads `entries` to decide a launch is `_examine` through `_candidates` (`cycle.py:1348`); the replay pass reads `unknown` entries only (`:1997-2007`), `dispatch.py` reads open states only (`:101`, `:231-238`), `status` and `slo` read `unknown` and `abandoned pending_orphan` (`:2290-2298`). `consumed_log` holds times, not issue numbers, so the invariant concerns `entries` and `completed` (the plan words it that way). A row made at compaction refuses a launch because the cycle turns it back before `_examine`; the only way to a second launch is eviction or the order problem of F-03.
- (b) Day cap. `day_cap_count` is equal before and after compaction, and Task 3's rule is complete. In real data the "append `consumed_at` to `consumed_log`" branch never fires for a claimed entry: `consumed_at` is never later than `updated_at`, and compaction needs `updated_at` 30 days old, so `consumed_at` is always outside the 24-hour window. The branch is a safe guard and the test (a hand-built entry) can fail; the equality holds by construction.
- (c) Schema. `_migrate_3_to_4`, the `MIGRATIONS[3]` entry, `_STORE_KEYS`, `validate`, `_to_raw`, `init_state` and the `StoreDoc` default (`completed` last, so `record.py:272`, `:1093`, `test_discover.py:60` and `test_slo_helper.py:118` keep working) are sound. `FileStore.load` sets `migrated` for a schema 3 file, so a real cycle saves it and a dry run does not. A schema 3 binary stops on a schema 4 file (`version > SCHEMA_VERSION`); the plan documents it. The test pins are the gap (F-02).
- (d) Reader. `dispatch.py` cannot be hurt by a row. The listing change (a compacted claimed entry leaves it) is real and is F-05; the claim that `discover.py` needs no code change is true under the plan's definition of "finished".
- (e) `reset_entry` on a compact row: removing an `exhausted` row and refusing a `claimed` row matches `_RESETTABLE` (`record.py:557`) and maps to `reset_refused` in `_reset_locked` (`cli.py:422-425`); `reset` on a tombstone row keeps the day-cap count (a tombstone has no `consumed_at`).
- (f) Re-arm. A rehydrated claimed entry gives the same floor (`pending_at` = stored floor, `retry_at` None) as the full entry at `cycle.py:1566`, and `_undo_rearm` (`:1578-1603`) restores the rehydrated entry without touching `consumed_log`, so the day cap stays equal.
- (g) Audit task. `store_size_limit` stays `("warning", 0)`, the name count stays 80 (`issue-watcher-setup.md:576`), and the five edit places for two new integer keys are exact.
- Dependencies, apart from F-03, run in order: 1, 2 (needs 1), 3 (1, 2), 4 (3), 5 (none), 6 (3, 4, 5), 7 (2, 6), 8 (6, 7), 9 (2), 10 (3; uses `rehydrate` from 2), 11 (4, 5, 7, 9), 12 (8 to 11).
- Deliberate omissions. REQ-821002 and REQ-821003 are named out of scope in Constraints line 19, in Task 12's text and in its criteria, and the issue summary says the same (`source.md:54`).


**Risks**

Regression candidates and blast radius, from the code read above:

- The commit point (`_commit_store`, `cycle.py:2150-2179`) runs on every saving cycle (about once a minute under the documented schedule). Compaction adds a few more `json.dumps` of the store per cycle while it is over the limit and only the one size check below it (`compact_store` returns once the size is at or under the limit), so cost is bounded.
- Rows are a new state the cycle must always turn back before deciding (F-03 is the order problem). Any future code that reads `doc.entries` for an issue without going through `_candidates` will treat a row issue as new; `status` (`cycle.py:2548-2549`) and the coordinator listing (`discover.py:216-228`) already do, by design, so a `status` `counts` figure falls after the first compaction and the setup document does not say so.
- Eviction (F-04) and the claimed-entry rule (F-05) are the two owner-visible behaviours; both are constants and both are in the PR body list, but only after the plan's own wording is made exact.
- A schema 3 binary exits 6 (`store_invalid`) on a schema 4 file every cycle. Rollback needs the file saved before the upgrade; Task 11 says so.
- Test churn: Task 1 touches about 14 existing tests across `test_record.py` and `test_cycle.py` (F-02 adds ten the plan does not name); Task 6 must rewrite one PR 1611 test (F-01).
- Rehydration makes the cycle dirty for each row issue it examines, so a returning row issue costs one extra save on that cycle. No launch decision changes.
- The unused-code risk is small: the day-cap append in `compact_store` cannot fire for real claimed entries (see (b) in the sound list); keep it and its test as a guard.


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-22T18:12:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-821 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-821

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

### src/superclaude/cli/issue_watch/cycle.py:1341-1365

`````python
    def _candidates(
        self, order: list[int], by_number: dict[int, DiscoveredIssue]
    ) -> None:
        for n in order:
            if self.halt:
                break
            assert self.doc is not None
            c = _Cand(n, by_number[n], self.doc.entries.get(n))
            try:
                reason, state = self._examine(c)
            except _Skip as skip:
                self._undo_rearm(c)
                reason, state = skip.reason, None
            except _Stop as stop:
                self._undo_rearm(c)
                # Gate C fix C-2 (strict DF-41): the candidate that ends the cycle
                # gets no decision line; the cycle line carries the stop reason.
                if stop.stamp:
                    self.examined.append(n)
                raise
            self._issue_line(c, reason, state)
            if reason != "budget_exhausted":
                self.examined.append(n)
            if c.launching:
                self.halt = True  # S1: nothing after a launch-step outcome (DF-50)
`````

### src/superclaude/cli/issue_watch/cycle.py:1605-1692

`````python
    def _examine(self, c: _Cand) -> tuple[str, str | None]:
        """Steps 10 and 11 for one candidate: ``(reason, entry state or None)``."""
        d, cfg = self.deps, self.deps.config
        assert self.doc is not None
        e = c.entry
        state = e.state if e is not None else None
        c.seen_prior = self.doc.seen_status.get(c.n)
        items: object = None
        if state == "pending":
            raise _Skip("already_dispatched")
        if e is not None and state == "claimed":
            # Issue 891: a claimed issue is read once per cycle. Only a person's
            # move to Implement re-arms it; every other Status stays dispatched.
            items = self._val(
                github.project_items(
                    d.runner, self.budget, c.n, self._tf, repo=cfg.repo
                ),
                "already_dispatched",
            )
            live = self._observe(c, items)
            if live is None or live.status_name != "Implement":
                raise _Skip("already_dispatched")
            self._status_gate(c, live)
            self._rearm(c, e)
            e = None
            state = None
        if e is not None and (
            state in ("launched", "unknown")
            or (state == "abandoned" and e.pending_at is not None)
        ):
            markers = self._val(
                github.marker_comments(
                    d.runner, self.budget, c.n, self._tf, repo=cfg.repo
                )
            )
            if self._hit(markers, e.pending_at, None, self.doc.rearmed.get(c.n)):
                return self._claim(c, None)  # T-10
            raise _Skip("already_dispatched")
        if state == "abandoned":  # an attempts_exhausted tombstone
            return self._reclaim(c, "already_dispatched")
        if e is not None and not record.backoff_elapsed(e, self.now()):
            return self._reclaim(c, "in_backoff")  # OQ-36
        if self._day_cap_reached():
            raise _Skip("day_cap")
        assert c.issue is not None
        owned, why = predicates.is_intended_owner(c.issue.assignees, self.login or "")
        if not owned:
            raise _Skip(why or "assigned_other")
        markers = self._val(
            github.marker_comments(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
        )
        events = self._events(c.n)
        approval = self._approve(c, events)
        if self._hit(markers, None, self._floor(c.n, approval.approved_at)):
            return self._claim(c, approval)  # T-11, T-12
        edits = self._val(
            github.edits(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
        )
        why = predicates.unchanged_since(
            approval.approved_at,  # type: ignore[arg-type]
            edits,  # type: ignore[arg-type]
            events,  # type: ignore[arg-type]
            own_login=self.login or "",
        )
        if why is not None:
            raise _Skip(why)
        if items is None:  # a re-armed claim already read it this cycle
            items = self._val(
                github.project_items(
                    d.runner, self.budget, c.n, self._tf, repo=cfg.repo
                )
            )
        live = self._observe(c, items)
        why = predicates.project_check(items, cfg.project_id)  # type: ignore[arg-type]
        if why is not None:
            raise _Skip(why)
        c.item = live
        assert live is not None  # project_check passed, so exactly one live item
        self._status_gate(c, live)
        # The ship gate (R33) sits before _launch, so a dry run's would_launch is
        # honest and a gated level touches no store and no probe.
        if (
            not launch.GOVERNED_LEVELS_ALLOWED
            and c.item is not None
            and c.item.pipeline_name not in (None, "None")
        ):
            raise _Skip("level_gated")
        return self._launch(c, approval)
`````

### src/superclaude/cli/issue_watch/cycle.py:2150-2179

`````python
    def _commit_store(self) -> None:
        doc = self.doc
        if doc is None:
            return
        now = self.now()
        changed = self.dirty
        if self.examined and self.discovered is not None:
            numbers = [i.number for i in self.discovered]
            doc = record.set_considered(doc, self.examined, numbers, now)
            changed = True
        if self.stop_reason is None and self._exit() == 0:
            doc = record.set_last_completed(doc, now)  # step 14
            changed = True
        if changed:
            doc = record.prune_consumed_log(doc, now)
            # Numbers, never DiscoveredIssue objects: an issue discovered this cycle but
            # not examined (past MAX_CANDIDATES) must look discovered to the trim.
            keep = (
                None
                if self.discovered is None
                else frozenset(i.number for i in self.discovered)
            )
            doc, removed, size = record.trim_store(doc, keep, now)
            self.doc = doc
            self.deps.store.save(self.doc)
            self.dirty = False
            if removed or size > record.STORE_SIZE_LIMIT:
                self._warn(
                    "store_size_limit", store_bytes=size, trimmed_entries=len(removed)
                )
`````

### src/superclaude/cli/issue_watch/record.py:906-1012

`````python
def _in_window(t: datetime, now: datetime) -> bool:
    return now - DAY_CAP_WINDOW < t <= now


def prune_consumed_log(doc: StoreDoc, now: datetime) -> StoreDoc:
    """Drop every ``consumed_log`` time ``t <= now - 24 h`` (design section 7.5)."""
    cutoff = now - DAY_CAP_WINDOW
    return replace(doc, consumed_log=tuple(t for t in doc.consumed_log if t > cutoff))


def day_cap_count(doc: StoreDoc, now: datetime) -> int:
    """Count ``consumed_at`` and ``consumed_log`` times in ``(now - 24 h, now]``."""
    times = [e.consumed_at for e in doc.entries.values() if e.consumed_at]
    times.extend(doc.consumed_log)
    return sum(1 for t in times if _in_window(t, now))


def trim_eligible(
    entry: Entry, discovered: frozenset[int] | None, now: datetime
) -> bool:
    """True when ``entry`` is inert and may leave a store that is over its size limit.

    The four clauses run in order and short-circuit: (1) state ``failed``; (2) it never
    launched (``launches`` 0, ``consumed_at``, ``pending_at`` and ``operation_id`` null);
    (3) its backoff has elapsed; (4) a complete discovery read lacks the issue. The state
    test comes first because ``backoff_elapsed`` raises for any other state. Total on
    every valid ``Entry``: it never raises and reads no clock.
    """
    if entry.state != "failed":
        return False
    if (
        entry.launches != 0
        or entry.consumed_at is not None
        or entry.pending_at is not None
        or entry.operation_id is not None
    ):
        return False
    if not backoff_elapsed(entry, now):
        return False
    return discovered is not None and entry.issue not in discovered


def trim_store(
    doc: StoreDoc,
    discovered: frozenset[int] | None,
    now: datetime,
    limit: int = STORE_SIZE_LIMIT,
) -> tuple[StoreDoc, tuple[int, ...], int]:
    """Remove the inert ``failed`` entries when the saved file would exceed ``limit``.

    Returns ``(doc, removed issue numbers ascending, size)``; ``size`` is the byte length
    of the returned document. At or below ``limit``, with ``discovered`` None (no complete
    read), or with nothing eligible, the same ``doc`` object comes back unchanged. Only
    ``entries`` changes, so ``day_cap_count`` is equal before and after. Pure: no I/O,
    no clock, no mutation of ``doc``.
    """
    size = len(serialize_store(doc))
    if size <= limit or discovered is None:
        return doc, (), size
    removed = tuple(
        sorted(n for n, e in doc.entries.items() if trim_eligible(e, discovered, now))
    )
    if not removed:
        return doc, (), size
    gone = set(removed)
    trimmed = replace(
        doc, entries={n: e for n, e in doc.entries.items() if n not in gone}
    )
    return trimmed, removed, len(serialize_store(trimmed))


def reset_entry(doc: StoreDoc, n: int, now: datetime) -> StoreDoc:
    """T-13: remove an ``abandoned`` or ``unknown`` entry (``reset N``).

    A non-null ``consumed_at`` moves to ``consumed_log`` so the day-cap count
    is unchanged, then ``consumed_log`` is pruned. A missing entry or any other
    state raises ``TransitionError`` (the CLI maps it to ``reset_refused``).
    """
    entry = doc.entries.get(n)
    if entry is None or entry.state not in _RESETTABLE:
        raise _refuse(n, _state_of(doc, n), "reset")
    entries = {k: v for k, v in doc.entries.items() if k != n}
    log = doc.consumed_log
    if entry.consumed_at is not None:
        log = (*log, entry.consumed_at)
    return prune_consumed_log(replace(doc, entries=entries, consumed_log=log), now)


def rearm(doc: StoreDoc, n: int, now: datetime) -> StoreDoc:
    """Re-arm a ``claimed`` entry after a person's move to Implement.

    Removes the entry as ``reset_entry`` does (the old ``consumed_at`` moves to
    ``consumed_log``, so ``day_cap_count`` is unchanged) and records
    ``rearmed[n] = now``, the floor the claim-marker check uses. Any other state,
    or no entry, raises ``TransitionError``.
    """
    entry = doc.entries.get(n)
    if entry is None or entry.state != "claimed":
        raise _refuse(n, _state_of(doc, n), "rearm")
    entries = {k: v for k, v in doc.entries.items() if k != n}
    log = doc.consumed_log
    if entry.consumed_at is not None:
        log = (*log, entry.consumed_at)
    rearmed = {**doc.rearmed, n: now}
    return prune_consumed_log(
        replace(doc, entries=entries, consumed_log=log, rearmed=rearmed), now
    )
`````

### src/superclaude/cli/issue_watch/record.py:649-690

`````python
def mark_pending(doc: StoreDoc, n: int, ctx: PendingContext, now: datetime) -> StoreDoc:
    """T-4: write ``pending`` for issue ``n`` (from no entry or ``failed``).

    Sets ``launches`` 1, ``consumed_at`` and ``pending_at`` to ``now`` and the
    ``PendingContext`` fields (``operation_id`` always, None included);
    ``attempts`` and ``created_at`` are kept. A non-None ``operation_id`` must
    match ``ORCA_ID_PATTERN``; ``ValueError`` else.
    """
    state = _state_of(doc, n)
    if state not in (None, "failed"):
        raise _refuse(n, state, "pending")
    _check_approval(ctx.approver_id, ctx.approval_event_id, ctx.approved_at)
    if ctx.operation_id is not None and not (
        valid_operation_id(ctx.operation_id)
        and ORCA_ID_PATTERN.fullmatch(ctx.operation_id)
    ):
        raise ValueError("operation_id must be None or match the Orca id pattern")
    if not isinstance(ctx.launch_cwd, str) or not os.path.isabs(ctx.launch_cwd):
        raise ValueError("launch_cwd must be an absolute path")
    if not isinstance(ctx.launch_login, str) or not ctx.launch_login:
        raise ValueError("launch_login must be a non-empty string")
    if not _positive_id(ctx.launch_account_id):
        raise ValueError("launch_account_id must be a positive integer")
    entry = doc.entries.get(n) or _new_entry(n, "pending", now)
    return _with_entry(
        doc,
        replace(
            entry,
            state="pending",
            launches=1,
            consumed_at=now,
            pending_at=now,
            updated_at=now,
            # No reason in the closed table names a pending write.
            last_reason=None,
            **asdict(ctx),
        ),
    )


def _pending_to(
    doc: StoreDoc, n: int, trigger: str, now: datetime, **fields: object
`````

### src/superclaude/cli/issue_pipeline/discover.py:121-183

`````python
def _resolve(
    entry: record.Entry, kept: dict[str, str]
) -> tuple[tuple[str, str | None], str]:
    """``((level, stage), source)`` in the contract order: entry, kept line, next-steps."""
    n = entry.issue
    if entry.launch_prompt is not None:
        parsed = launch.parse_prompt(entry.launch_prompt)
        if parsed is None:
            raise _Report(PROMPT_INVALID)
        return parsed, SOURCE_ENTRY
    line = launch.parse_prompt(kept.get(str(n)))
    if line is not None:  # a kept line that does not parse is skipped
        text = _read_next_steps(entry.launch_cwd, n)
        if text is not None:
            stage, level = _declared(text)
            if (level is not None and level != line[0]) or (
                stage is not None and line[1] is not None and stage != line[1]
            ):
                raise _Report(LEVEL_CONFLICT)
        return line, SOURCE_KEPT_LINE
    text = _read_next_steps(entry.launch_cwd, n)
    if text is None:
        raise _Report(LEVEL_UNKNOWN)
    stage, level = _declared(text)
    if level is None or (level == "none" and stage is None):
        raise _Report(LEVEL_UNKNOWN)
    return (level, stage), SOURCE_NEXT_STEPS


def _classify(
    entry: record.Entry, kept: dict[str, str], approvals_dir: Path
) -> tuple[str, dict[str, Any]]:
    """``(kind, row)``: ``unadopted``, ``adopted`` or ``governed``; a ``_Report`` otherwise."""
    n = entry.issue
    (level, stage), source = _resolve(entry, kept)
    claimed_at = predicates.format_utc(entry.updated_at)
    if level != "none":
        return "governed", {
            "issue": n,
            "level": level,
            "claimed_at": claimed_at,
            "level_source": source,
        }
    if stage == "implement":
        raise _Report(STAGE_NO_BRIEF)
    if stage not in BRIEF_STAGES:
        raise _Report(LEVEL_UNKNOWN)
    try:
        row = approval_record.adopt_show(approvals_dir, n, stage)
    except approval_record.ApprovalError as exc:
        if exc.reason == "no-row":
            ready = all(
                claim_file(entry.launch_cwd, n, name)[0] == "ok"
                for name in _CLAIM_FILES
            )
            return "unadopted", {
                "issue": n,
                "stage": stage,
                "approval_event_id": entry.approval_event_id,
                "claimed_at": claimed_at,
                "level_source": source,
                "ready": ready,
            }
`````

### src/superclaude/cli/issue_pipeline/discover.py:216-228

`````python
    for n in sorted(doc.entries):
        entry = doc.entries[n]
        if entry.state != "claimed":
            continue
        try:
            kind, row = _classify(entry, kept, approvals_dir)
        except _Report as report:
            out["report"].append({"issue": n, "word": report.word})
        except Exception:  # one bad entry must not abort the listing
            out["report"].append({"issue": n, "word": LEVEL_UNKNOWN})
        else:
            out[kind].append(row)
    return out
`````

### src/superclaude/cli/issue_pipeline/discover.py:331-363

`````python
def scan_files(
    worktrees_root: Path, claimed: frozenset[int]
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """``(files, report)``: every ``result.md`` or ``stage.md`` of a claimed issue.

    Only the immediate children of ``worktrees_root`` that are real directories are
    looked at; a symlinked child, a worktree outside the root and issue numbers with no
    claimed entry are never listed. ``result.done`` and ``stage.done`` are other names and
    never match.

    ``copies`` is the number of worktrees that hold the same (issue, kind), plus one for
    each too-large worktree whose folder for that issue was skipped (it may hold a copy
    that was not looked at). A truncated scan therefore can never make a duplicate read
    as one copy: any row it might have hidden has ``copies`` above 1, and the coordinator
    reports such a row and acts on none of them.
    """
    root = Path(os.path.abspath(worktrees_root))
    files: list[dict[str, Any]] = []
    report: list[dict[str, Any]] = []
    unscanned: Counter[int] = Counter()
    for name in sorted(os.listdir(root)):
        child = root / name
        if not _real_dir(child):
            continue
        rows, too_large, skipped = _scan_worktree(child, claimed)
        files.extend(rows)
        report.extend(too_large)
        unscanned.update(skipped)
    copies = Counter((row["issue"], row["kind"]) for row in files)
    for row in files:
        row["copies"] = copies[(row["issue"], row["kind"])] + unscanned[row["issue"]]
    files.sort(key=lambda r: (r["issue"], r["kind"], r["worktree"]))
    return files, report
`````

### src/superclaude/cli/issue_pipeline/discover.py:402-410

`````python
    claimed = frozenset(n for n, e in doc.entries.items() if e.state == "claimed")
    files, too_large = scan_files(Path(worktrees_root), claimed)
    report = sorted([*found["report"], *too_large], key=_report_key)
    out: dict[str, Any] = {
        "schema": SCHEMA,
        "unadopted": found["unadopted"],
        "report": report,
        "files": files,
        "counts": {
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

### tests/issue_watch/test_cycle.py:10634-10669

`````python
def test_an_empty_discovery_read_trims_eligible_entries__w13(
    tmp_path, tmp_state, gh_world
):
    _w13_seed(
        tmp_state,
        claimed=(500, 501),
        exhausted=(600,),
        in_backoff=(700,),
        failed=(101, 102),
        over=1,
    )
    before = tmp_state.load().entries
    res, _ = _run(tmp_path, tmp_state, gh_world())  # a successful read with no result
    assert res.exit_code == 0
    stored = tmp_state.load().entries
    assert sorted(stored) == [500, 501, 600, 700]  # every protected entry stays
    for n in (500, 501, 600, 700):
        assert stored[n] == before[n]
    [warning] = _warnings_of(_lines_of(tmp_state, res), "store_size_limit")
    assert warning["trimmed_entries"] == 2


def test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13(
    tmp_path, tmp_state, gh_world
):
    _w13_seed(tmp_state, claimed=(500,), exhausted=(600,), over=1)
    before = tmp_state.load().entries
    res, _ = _run(tmp_path, tmp_state, gh_world())
    assert res.exit_code == 0 and res.reason == "cycle_complete"
    lines = _lines_of(tmp_state, res)
    assert _the_cycle_line(lines)["exit"] == 0
    [warning] = _warnings_of(lines, "store_size_limit")
    saved = _w13_file(tmp_state).stat().st_size
    assert saved > record.STORE_SIZE_LIMIT  # nothing could go, so it stays above
    assert (warning["store_bytes"], warning["trimmed_entries"]) == (saved, 0)
    assert tmp_state.load().entries == before
`````

### tests/issue_watch/test_cycle.py:6336-6343

`````python
def _claimed_run(tmp_state, *, seen="In review", seen_at=_SEEN_AT):
    """The store after a first run: a ``claimed`` entry with its ``consumed_at``."""
    _seed(tmp_state, 9, "launched", _PENDING_AT)
    doc = record.mark_claimed(tmp_state.load(), 9, _PENDING_AT + timedelta(minutes=1))
    if seen is not None:
        doc = record.set_seen_status(doc, 9, seen, seen_at)
    tmp_state.save(doc)
    return doc.entries[9]
`````


## Coverage slice

**Header block**

```yaml
parsed_count: 3            # REQ-821001, REQ-821002, REQ-821003
parsed_matched: 3          # all three by exact token; REQ-821002 and REQ-821003 only by the "Covers:" tag of Task 12 (not built, by design)
inferred_count: 19         # INF-001 .. INF-019
inferred_matched: 6        # containment >= 0.6: INF-004, 005, 011, 014, 017, 018
union_total: 22
union_matched: 9
coverage_pct: 1.0000       # parsed only (3 / 3)
coverage_pct_union: 0.4091 # 9 / 22
unmapped_requirements: []
unmapped_requirements_union: [INF-001, INF-002, INF-003, INF-006, INF-007, INF-008, INF-009, INF-010, INF-012, INF-013, INF-015, INF-016, INF-019]   # 13 rows
S_dev_density: 0.5909      # 13 unmapped union rows / 22 union rows; missing_implementations_count counted 0 (no abstract symbol is added; the Store protocol keeps its methods)
S_dev_density_manual: 0.1364   # 3 / 22 after reading the unmapped rows by hand (INF-002, INF-009, INF-015 are only partly covered; see section 4)
S_scope: 12                # tasks (7 phases)
S_domains: 3               # code, tests, docs (no infra, no config path)
inferred_gt_parsed: true   # 19 > 3, so the parse-density guard fires (coverage_degraded: parsed-sparse)
```

Reading: the spec is prose; its only ID-shaped tokens are the three REQ-82100n criteria of the issue, so Pass 1 is thin and the deterministic density is high (0.5909, above the 0.20 line) for a structural reason. By hand only three rows are not fully covered, and none is wholly absent.


**4. Reading of the unmapped rows by hand**

Of the 13 rows the matcher left unmapped, by hand:

- 10 are covered by a task, an acceptance criterion or a Constraint line (INF-001, 003, 006, 007, 008, 010, 012, 013, 016, 019). INF-013 is an estimate.
- 3 are only partly covered: INF-002 and INF-015 (the coordinator can still find claimed work, for a compacted claimed entry) and INF-009 (eviction removes launch-blocking rows). None is wholly absent from the plan.
- Manual density: 3 / 22 = 0.1364. The deterministic 0.5909 is left as computed; most misses are one-line restatements whose words sit across several tasks.

Of the 6 inferred rows the matcher mapped: 4 are right (INF-004, 005, 011, 017); INF-014 is accidental (no new reason is added) and INF-018 names Task 1 although its home is Task 11.

Parsed `REQ-821002` and `REQ-821003`: the 100 % parsed coverage hides that 2 of the 3 issue criteria are deliberately not built. The plan says so in Constraints line 19, Task 12 and its AC; the matrix header repeats it.
