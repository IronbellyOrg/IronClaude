# Reviewer brief 2 (persona: qa)

## T1 card excerpt

## Coverage

Matrix: 59 rows, 41 matched, 18 unmapped (coverage_pct_union 0.6949, coverage-matrix.yaml:1-27). The matcher does not scan the Constraints block of the tasklist and matches content words only, so most unmapped rows are false negatives.

| Row | Requirement | Verdict | Carrier |
|---|---|---|---|
| INF-003 | OD-2 closure by recorded identity, else `cleanup-blocked` | FALSE-NEGATIVE | Task 3 (closure outcomes AC), Task 15 (closure clause), Task 12 (`claim-handle-unknown`) |
| INF-008 | `enforce` subcommand | FALSE-NEGATIVE | Task 10 |
| INF-014 | Wave 7 failure writes `failed` | FALSE-NEGATIVE | Task 2 AC, Task 12 |
| INF-022 | Orca wins on disagreement | FALSE-NEGATIVE | Task 15 identity rule (order of authority) |
| INF-023 | Claim reaches the package only via the `superclaude` CLI | FALSE-NEGATIVE | Task 5, Task 12 ("name the CLI"), Task 18 |
| INF-025 | Malformed record, hash mismatch, `failed/blocked` reported, no start | REAL (partial) | Malformed and `failed/blocked` are covered (Task 1, Task 15). The check that each `inputs` hash equals the file on disk (H2, replaces `stale_prompt`) is in no task. See T1-F5. |
| INF-027 | `blocked:foreign-agent` | FALSE-NEGATIVE (weak) | Task 15 step "count agents"; the refusal word is not named |
| INF-028 | `W-ENFORCEMENT-ABSENT` leaves handoff unchanged | FALSE-NEGATIVE | Task 10 AC |
| INF-029 | `pending` once per start | FALSE-NEGATIVE | Task 15 AC |
| INF-031 | Zero or several Dispatches: a person decides | REAL (minor) | Task 15 says "read back the Dispatch and Run from Orca" but never states the zero/several rule |
| INF-032 | Count of 2 reported with handles, nothing closed (AC-1) | REAL (minor) | Task 15 says "verify and mark" only; no AC-1 text |
| INF-033 | Coordinator down: records wait | FALSE-NEGATIVE | Task 6 two-coordinator race; behaviour is inherent |
| INF-038 | `cmd_launch` shares the helper | FALSE-NEGATIVE | Task 10 |
| INF-039 | Rollout condition OB-H1 stays | FALSE-NEGATIVE | Task 12 ship-gate line |
| INF-046 | Second attempt writes a new file | FALSE-NEGATIVE | Task 2 AC (AC-11) |
| INF-047 | H3 refuses `full-submit` | FALSE-NEGATIVE | Task 19, Task 15 last sentence |
| INF-056 | Never stage `.claude/` | FALSE-NEGATIVE | Constraints, tasklist line 21 |
| INF-058 | Gates `uv run pytest`, `make lint`, `make verify-sync` | REAL | No task runs lint, verify-sync or the full suite. Constraints mention only `make sync-dev`. Task 9 runs two test files. |

Totals: 4 real (INF-025 part, 031, 032, 058, all minor) and 14 false negatives. No named requirement is wholly uncarried; the real ones are procedure details.

## Best-practice grade

Grade: 3.5 of 5, rounded to 3.

Met: tasks are standalone with named files and line numbers; there are no checkbox or numbered lines; acceptance criteria are mostly observable (file bytes, exit codes, reasons); no bulk tasks except Task 14 (about 20 doc locations, borderline); dependencies are declared and mostly correct; the scope is bounded with an explicit out-of-scope list; the source's errors are corrected (the `publish_no_replace` import problem, the standalone script).

Missed: three ordering defects (T1-F1, F2, F3); test-only tasks split from their implementation (Tasks 6, 9, 18), which causes the red-suite gap; Task 14 is a bulk multi-file documentation task that also breaks the Constraints (T1-F4); no task runs the repository gates; Task 19 is tiny and could be folded into Task 4 or Task 15.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-11-30T20:12Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-949 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-949

### .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/source.md:1-299

````markdown
# Design: one primary coordinator owns governed claim work (issue 949)

Status: design specification (architecture), written by `/sc:design` under `--unattended` on 2026-11-30. It is a proposal for a later implementation step. It changes no existing code and generates no implementation code.

Input: `/home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-spec/merged-requirements.md` (the brainstorm's merged requirements, with the owner's decisions written into its Section 8).

Grounding: index_state: fresh, checked_at 2026-11-30T19:48:21Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-949, codegraph tools used: codegraph_status, codegraph_files, codegraph_node (symbolsOnly), codegraph_impact, codegraph_search, codegraph_callers. Every `file:line` below was read with Read after the graph located it; a citation marked UNVERIFIED was not read.

Citation convention: `$SRC` is `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude`. `$WC` is `$SRC/core/WORKER-CONTRACT.md`. `$OW` is `$SRC/skills/sc-issue-protocol/scripts/orca_worktree.py`.

## 1. Inputs and the owner's decisions

The owner wrote four decisions under Section 8 of the input (lines 390 to 413). The wording "Option A/B" maps to the option letters in that section: OD-1 "Option B" is option (b), OD-3 "Option B" is option (b), OD-4 "Option A" is option (a), OD-2 "a" is option (a).

| Decision | Owner's choice | What it does to the design |
|---|---|---|
| OD-1: does an initial agent exist | (b) drop it | No second, restricted agent is ever started. The claim agent finishes after it has made the worktree and written a handoff. Everything the input tags "applies if OD-1 = keep" is deleted: the initial-agent row, steps 3 and 4 of the sequence, FR-1.2, FR-1.3, FR-6.10 (`--role`), FR-6.11, FR-8.2 and the `initial` keys. |
| OD-2: how earlier agents are closed | (a) required closure by recorded identity, after proving the session stopped; otherwise `cleanup-blocked` and escalate | With OD-1 (b) only one earlier session exists, the claim agent's terminal. Section 3.6 turns this into one coordinator step. |
| OD-3: `full --submit` | (b) moves to the coordinator with the other governed levels | The coordinator starts the work agent at level `full-submit` too. This collides with two rules of the worker contract; Section 3.8 names the collision and keeps the change separable. |
| OD-4: who starts the work agent | (a) the coordinator, with `adopt-create`, `pending`, `brief.build` and `worker-start` | The `launch` subcommand is no longer called by the claim. A Task and a Dispatch id now exist for every governed claim, so `/sc:closeout --dispatch` can reach it. |

Also carried in: the 11 HIGH-severity invariants (INV-001, 002, 003, 004, 006, 013, 014, 015, 016, 017, 019) and the 7 MEDIUM ones (INV-007 to 011, 018, 020) of Section 7 of the input, and the four coordinator gaps (Sections 4.3, 4.4, 5.3 and 5.4 of the input; the input says they come from the coordinator's notes and were not debated).

## 2. Design in one view

What goes wrong today (read in code): at levels `worktree` and `full`, the claim agent, which the watcher started in the Coordinator worktree (`$SRC/cli/issue_watch/launch.py:145-166`, `$SRC/cli/issue_watch/cycle.py:1351-1352`), runs `launch`, which starts a second agent with `orca agent launch` (`$OW:1825-1829`). No Task and no Dispatch id exist for that agent, and the coordinator's contract says it starts no worker for these levels (`$WC:314`). At level `none` the coordinator already does the right thing: `worktree` step, then `adopt-create`, then `worker-start` (`$WC:315-316`).

The design makes levels `worktree`, `full` and `full-submit` follow the `none` path from the point where the worktree exists:

```
Watcher (unchanged)            Claim agent                        Coordinator                       Work agent
  |  orca agent launch  ------>  Waves 0-6 (unchanged)
  |  (Coordinator worktree)      Wave 7: worktree step
  |                              Wave 8 (new): handoff-create
  |                              ends its turn
  |                                       .dev/issues/N/handoff/<id>.json  ---->  H1 discover (own worktree)
  |                                                                               H2-H4 validate, claim-status, count agents
  |                                                                               H5 retire claim terminal or cleanup-blocked
  |                                                                               H6 enforce check, adopt-create
  |                                                                               H7 pending nonce + start intent
  |                                                                               H8 brief.build + worker-start  ------->  follows launch-prompt.md
  |                                                                               H9 adopt-mark started, record Dispatch + Run
  |                                                                               H10 verify counts, mark cleaned-up
```

Reuse (nothing here is new code):

| Existing piece | Reused for |
|---|---|
| `worktree` step of `$OW` (`cmd_worktree`, `finish` at `$OW:538-576`) | Creates or reuses `issue-<N>`, copies the issue folder, closes the first tab. Unchanged. |
| `publish_no_replace` (`$OW:1166-1201`): private temp file, hard link, no replace, fsync | Exclusive create of the handoff file and of the start-intent file. |
| `adopt_create` / `adopt_mark` (`$SRC/cli/issue_pipeline/approval_record.py:235-298`) | The reservation. Refuses a second start: `already-started` or `uncertain-launch` (lines 249-253). |
| `_Guard` flock and `_fsync_dir` of `approval_record.py` (lines 15, 73, 108) | The issue lock and directory fsync for handoff updates (FR-4.2, FR-4.5). |
| `pending --level worktree|full|full-submit` (`$OW:1936-1943`, `publish_pending` `$OW:1531-1555`) | The launch nonce for a coordinator-started worker. The word is the level. |
| `[marker]` section of `worker-brief.txt` (lines 18-19) and the nonce check of `brief.build` (`brief.py:49,74`) | Binds the work agent to the launch-level guard. A hook test already shows a brief with a `pending` nonce binds a worker (`tests/hooks/test_launch_level_guard_worker.py:338-366`). |
| `claim-status`, `complete`, `advance`, stage files (`$WC:313,319,321-324`) | Unchanged: the coordinator keeps reading `stage.md`, `result.md`, `continue.md` in the worktree. |

New (five items): the handoff record and its three CLI verbs (Section 3.2, 3.3); a `launch` row and `level` slot in the worker brief (3.5); an `enforce` subcommand that gives the coordinator the IR-4 preflight and L2 check that only `launch` runs today (3.5); the coordinator's ten-step Handoff duty (3.4); contract amendments (Section 6).

## 3. Components and interfaces

### 3.1 Claim side (`refs/claim.md`, `$OW`)

- Waves 0 to 7 stay as they are. Wave 7 is the existing `worktree` step (`claim.md` lines 103-120 as read); it already closes the plain first tab for a new worktree (`$OW:579`, `close_first_tab`, and the `W-FIRST-TAB-LEFT` code of the Wave 7 table).
- Wave 8 for `worktree`, `full` and `full --submit` changes from "launch an agent" to "write the handoff". The claim runs `superclaude issue-pipeline handoff-create ...` (3.3) and ends its turn. It runs no `launch`, no `orca agent launch` and no `pending`. Level `none` is unchanged: the claim still ends after the comments (`claim.md:99`).
- The `prompt` step that renders `launch-prompt.md` (`$OW:766-802`) is unchanged. The prompt already carries the level block, the optional `submit` block, the stage block and the `result` block, so the work agent needs nothing else from the claim.
- A claim run that finds an open handoff for the issue does not create another one (3.2, rule L). For stage `implement` it keeps writing `continue.md` into the worktree copy of the issue folder, as `claim.md:139` says today for an `already_launched` result.
- The handoff is a file in the claim's own issue folder `<D>`. The claim runs in the Coordinator worktree (`launch.py:145-166` passes `path:<Coordinator worktree>`; `cycle.py:1352` passes `cfg.worktree`), so `<D>` is `<Coordinator worktree>/.dev/issues/<N>/`, the coordinator's own checkout. The coordinator therefore needs no cross-checkout path from the watcher store.
- `copy_issue_dir` (`$OW:450`) must skip the `handoff/` folder, so the worktree copy never holds a second copy of the record. Today its skip test is `rel.as_posix() in (RECORD_NAME, LAUNCH_RESULT_NAME)` (`$OW:477`), which matches only those two top-level file names, so a `handoff/<id>.json` file would be copied. The change is one more test on the first path part of `rel`.

### 3.2 The handoff record (one file per attempt)

Location: `<D>/handoff/<handoff_id>.json`, mode 0600, in a folder of mode 0700. `<handoff_id>` is the first 32 hex characters of SHA-256 over `repo|issue|stage|match_key|claim_started_at` (the approval event is not in the id, see "Deviation D-1" in 3.2.3). A text pointer `<D>/handoff/by-dispatch/<dispatch_id>` (a regular file holding the handoff id, never a symlink) is added after the start (GAP-3-R1, GAP-4-R2).

#### 3.2.1 Setup part (written once by the claim; immutable after publication, FR-2.5)

| Field | Content |
|---|---|
| `schema` | `sc-handoff/v1`; an unknown value is refused |
| `handoff_id`, `repo`, `issue`, `stage`, `level` | closed enums and validated values; `level` is `worktree`, `full` or `full-submit` (the word `pending` takes, `$OW:1940-1942`) |
| `worktree_path`, `worktree_key`, `branch` | the `path`, `match_key` and branch of the Wave 7 result; `worktree_path` must be canonical and be an Orca worktree of this repository |
| `claim` | `{operation_id: null, session_id: <or null>, terminal: <or null>, started_at}`; `terminal` is null unless the claim can prove its own handle (3.6) |
| `inputs` | map of `launch-prompt.md`, `next-steps.md`, `issue-summary.md` to `{path, sha256}` |
| `worktree` | `{status: created|reused, first_tab: closed|left|unknown, warnings: [closed W- codes]}` |
| `outcome` | `ready`, `blocked` or `failed`, with a closed `reason` code; a Wave 7 failure writes `failed` so the coordinator can report it instead of seeing silence (AC-7) |
| `created_at` | UTC time |

#### 3.2.2 Progress part (mutable only through `handoff-mark`, under a `revision` check, FR-4.3)

| Field | Content |
|---|---|
| `state` | `handed-off`, `start-reserved`, `coordinator-agent-started`, `cleaned-up`, `settled` (3.2.4) |
| `revision` | integer; a stale writer gets `conflict` and nothing changes |
| `approval_event_id` | filled by the coordinator at step H3 from the watcher store (read-only) |
| `cleanup` | `{claim: pending|retired|already_gone|blocked, reason, by, at}` (GAP-4-R3: who closed which handle, when, result; no Orca Task needed) |
| `execution` | `{start_intent_id, nonce, dispatch_id, run_id, terminal}`; each null until known; `dispatch_id` and `run_id` come from Orca's `worker-list`, never from a file (GAP-2-R3, INV-018) |
| `coordinator_id`, `updated_at`, `error_code` | `error_code` is a closed enum and never resets `state` (FR-5.7) |

The partition is exact: `handoff-mark` rewrites only the progress keys and checks that the setup keys and `handoff_sha256` of the setup part are unchanged (RK-6).

#### 3.2.3 Deviation D-1 from the input (needs the owner's eye)

FR-4.1 derives `handoff_id` from the approval event. The claim agent cannot read the approval event today: the watcher's claim prompt carries only the issue number, the pipeline value and the stage (`launch.py:121-142`), and the watcher store is the coordinator's read-only source (`$WC:313`). The design therefore derives the id from the claim's own facts and lets the coordinator bind the approval event at H3. Whether a claim can read `dispatch.json` is UNVERIFIED; if it can, the id may include the event and nothing else changes.

#### 3.2.4 State machine

| From | To | Written by | Condition |
|---|---|---|---|
| (none) | `handed-off` | claim, `handoff-create` | exclusive create on the final name (INV-003); no handoff of this issue is open (rule L) |
| `handed-off` | `start-reserved` | coordinator, `handoff-mark` | steps H2 to H7 passed; the start-intent file was created; `execution.nonce` and `start_intent_id` are written before `worker-start` runs |
| `start-reserved` | `coordinator-agent-started` | coordinator | `worker-list` shows exactly one Dispatch for this start; `adopt-mark started` succeeded |
| `coordinator-agent-started` | `cleaned-up` | coordinator | H10 verification passed |
| any | same state, `error_code` set | either | a refusal; never a move back to an earlier state |
| `cleaned-up` | `settled` | coordinator | the work agent finished (`complete`) or the worktree is gone; also set by a person's decision |

Rule L (INV-004): `handoff-create` returns `blocked:handoff-open` when any handoff of the same issue is not `settled`. A re-armed claim after a person's Status move therefore creates nothing while the first work agent lives. The coordinator, not the claim, decides what a Status move means for the live agent (the continuation rules of `$WC:323-324` stay as they are).

#### 3.2.5 Write rules

1. First write: `publish_no_replace` (`$OW:1166-1201`) on the final name. It never replaces, and a reader never sees a partial file.
2. Later writes: serialized under the same flock as the adoption store (`approval_record.py:15,108`), temp file in the same folder, flush, fsync, atomic replace, directory fsync (the pattern of `approval_record._write_row` and `_fsync_dir`, lines 73-98 and 225-229). `atomic_write_text` (`$OW:183-201`) is not enough: it sets mode 0644 (line 197) and does not fsync.
3. A malformed or unknown-schema record is refused, not treated as absent (FR-4.7). Reading a record whose permissions are wider than 0600, or whose parent holds a symlink, is refused (FR-4.4, FR-4.6).
4. Multiple files are not one transaction (FR-4.9, RK-7). Recovery order: start-intent file, then adoption row, then handoff `execution`, then Orca's `worker-list`. Orca wins on any disagreement about whether a Dispatch exists.

### 3.3 CLI verbs (new, in the `superclaude issue-pipeline` group next to `adopt-create` and `adopt-mark`, `cli.py:110-133`)

The claim skill reaches package behaviour only through the `superclaude` CLI, as the repository rule for installed primitives requires.

| Verb | Caller | Arguments | One JSON result |
|---|---|---|---|
| `handoff-create` | claim | `--dir <D> --repo --issue --stage --level [--submit] --path --branch --match-key --outcome --reason [--claim-terminal --claim-session]` | `{status: written|already|blocked|failed, state, revision, reason, handoff_id}` |
| `handoff-show` | coordinator | `--dir <issue folder parent> --issue` | `{handoffs: [...]}`: a list, because a worktree can have several attempts (INV-017) |
| `handoff-mark` | coordinator | `--dir --issue --handoff-id --expect-revision --to <state> [--set <closed key>=<value>]...` | same shape as `handoff-create` |

`handoff-mark` is a coordinator verb. The launch-level guard already refuses `complete` for a governed session by a text pattern (`$WC:319`); `handoff-mark` joins that list (UNVERIFIED: the guard's source was not read). A refusal is best effort; the control is the revision check plus the coordinator's own state.

### 3.4 The coordinator's Handoff duty (text for `$WC` "Issue pipeline duties", replaces the sentence at `$WC:314` that says the coordinator starts no worker for the other levels)

Runs at every wake, for each issue whose handoff is not `settled`, after the `claim-status` read of the existing Wake order (`$WC:321`). All reads of Orca are read-only.

| Step | What the coordinator does | If it fails |
|---|---|---|
| H1 Discover | Run `handoff-show` over the `.dev/issues/*/handoff/` folders of its own worktree (the claim ran there, 3.1). | Nothing found: nothing to do. |
| H2 Validate | Schema, closed enums, mode 0600, no symlink in the parents, `worktree_path` is a canonical Orca worktree of this repository, each `inputs` hash equals the file now on disk (this replaces the `stale_prompt` check of `$OW:1771`, which only `launch` runs). `outcome` must be `ready`. | A malformed record, a hash mismatch or `outcome: failed|blocked` is reported to the person; no start (AC-5, AC-7). |
| H3 Eligibility | `claim-status --repo <R> <N>`: approval, assignment, labels, live Status. Read the watcher store's `claimed` entry (read-only, `$WC:313`), write its approval event into `approval_event_id`, and refuse when the handoff `level` differs from the entry's pipeline (FR-6.15, INV-004). A level `full-submit` is refused until contract amendment A5 is approved (3.8). | Any mismatch: record `error_code`, report, no start. |
| H4 Count agents | `orca terminal list --worktree path:<wt> --json` and `worker-list`, both read-only. The only agent allowed is the claim session. | A foreign agent session: `blocked:foreign-agent`, report, no start (INV-001, INV-002, INV-013). A leftover plain first tab with no agent is recorded, not counted. |
| H5 Retire the claim session | Section 3.6. | `cleanup.claim = blocked` with a reason, one escalation; the start goes on (FR-8.7). |
| H6 Enforcement and reservation | `orca_worktree.py enforce` (3.5) must return `ok`; then `adopt-create`; only `created` allows a start (`approval_record.py:235-265`). | `W-ENFORCEMENT-ABSENT`: report, start nothing, leave the handoff unchanged (FR-6.14). `uncertain-launch` or `already-started`: do not start, reconcile (H9). |
| H7 Start intent | `pending --level <level>` once (it publishes a new nonce on every call, `$OW:1545-1555`, so it is never retried); create `<handoff_id>.start-intent` with `publish_no_replace`; then `handoff-mark --to start-reserved --set execution.nonce=... --set execution.start_intent_id=...`. | Intent file already exists: do not call `pending` again; go to H9 (INV-003, FR-6.7). |
| H8 Start | `brief.build` with `level` and the nonce (3.5), then `worker-start --worktree path:<wt> --agent claude --spec <brief>` on the exact worktree, as for level `none` (`$WC:316`). A timeout never removes the intent or the pending record (FR-6.8; the unlink at `$OW:1832` is the pattern to avoid). | Reply lost or not ready: `adopt-mark --state uncertain`, go to H9. |
| H9 Read back | `worker-list`: exactly one Dispatch in this worktree newer than the intent gives `dispatch_id` and `run_id` (from Orca, never from a file). Then `adopt-mark --state started --dispatch-id <id>` and `handoff-mark --to coordinator-agent-started`; write the `by-dispatch/<dispatch_id>` pointer. Zero or several matches: a person decides, no second start (FR-8.4). | `uncertain`: the row stays; never start again for it (`$WC:315`). |
| H10 Verify | Count again as H4: governed starts for the issue at most 1; live agent sessions reported (expected 1); then `handoff-mark --to cleaned-up`. Later, when `complete` ran or the worktree is gone, `--to settled`. | A count of 2 is reported with the terminal handles; nothing is closed automatically (AC-1). |

If the coordinator is down, records wait: nothing starts while it is down (`$WC:311`). A coordinator that returns after a replacement cannot start twice, because the start-intent file is an exclusive create and the adoption row refuses a second start; this answers the split-brain case of INV-011 without defining a new "primary" (the project's one coordinator role of `$WC:311` stays the definition). The recheck at H3 replaces an expiry date for the handoff.

### 3.5 Starting the work agent

Brief (`$SRC/cli/issue_pipeline/brief.py`, `templates/worker-brief.txt`):

- `build(issue, stage, route=None, nonce=None, level="none")`. `level` is one of `none`, `worktree`, `full`, `full-submit`, the same words `pending` takes (`$OW:1940-1942`).
- Level `none`: output byte-identical to today (AC-8; the golden tests `test_golden_brief_per_allowed_status` and `test_fixed_lines_equal_the_contract_template_word_for_word` stay as they are).
- A governed level requires a valid nonce (the existing 32-hex test, `brief.py:49,74`) and accepts the stage `implement` besides the four in `STAGES` (`brief.py:19`); a `route` is refused, because the spec route is already inside `launch-prompt.md`.
- New template section `[launch]`, used instead of a `Command:` row: the five fixed head lines and the `[marker]` line stay (lines 8-19 of the template), then two lines: read `.dev/issues/{N}/launch-prompt.md` in this worktree and follow it; when its result step is done, send `worker_done` with `--report-path .dev/issues/{N}/result.md`. The prompt text itself is rendered by the claim (`$OW:766-802`), so the brief adds no issue text (the closed-input rule of `brief.py:7-9` holds).
- Consequence for the brief guard: the guard checks only `Command:` lines (`$WC` section 1, "Brief guard"), so a `launch` row passes it by having none, and the commands the prompt runs are not forced to carry `--unattended`. Amendment A4 (Section 6) says so openly instead of leaving it implied.

Enforcement binding:

- New subcommand `orca_worktree.py enforce --number <N> --source <D> --level <worktree|full|full-submit>`: runs the IR-4 preflight (`enforcement_preflight`, `$OW:1779`) and the L2 install and check (`install_l2`, `l2_status`, `$OW:1803-1805`), prints one JSON object (`status: ok|failed`, `warning`, `detail`, `layers`), writes no pending record and starts no agent. `cmd_launch` calls the same helper, so both paths agree (FR-6.13). Without it the coordinator path would skip every enforcement check, because today only `launch` runs them.
- Limit that stays: the preflight verifies the calling process's HOME, PATH and settings files, not the environment of the agent Orca starts (the text at `$OW:1789-1791`). The coordinator's environment is not the worker's; this is RK-1 and RK-8.
- Binding: `pending --level <L>` gives the nonce; the brief's `[marker]` line carries it. A hook test already shows this pair binds a worker session (`tests/hooks/test_launch_level_guard_worker.py:338-366`, at level `worktree`, stage `plan`). Whether the guard accepts the stage chains of `implement` and `full-submit` under a `worker-start` agent is not observed (OB-H1, INV-006): the rollout condition of the input stays.

### 3.6 Retiring the claim session (OD-2 option a)

With OD-1 option (b) the only earlier session is the claim agent's terminal. The watcher's claim prompt is not nonce-marked, so the claim session holds no launch-level session record: there is nothing to release, and the dead-session release step of FR-8.10 (a person's step) does not arise for it. It would arise only if the work agent dies, as today.

The identity problem: the watcher stores only the Orca `operation_id` of the launch (`cycle.py:1355-1356`, `LaunchOutcome` at `launch.py:310-329`), and the reply paths it reads are marked `[PROPOSAL, UNVERIFIED]` in the code (`launch.py:76-82`). No terminal handle of the claim agent is recorded anywhere today (RK-3). The claim and the coordinator both run in the Coordinator worktree, so choosing "a Claude terminal in that worktree" would risk closing the coordinator's own terminal. Rule:

1. `claim.terminal` is written into the handoff only when the claim obtained its own handle from a source Orca names for "this terminal" (UNVERIFIED which: an environment variable or an Orca verb for the current terminal). It never comes from a list filter.
2. H5 closes a terminal only when all of these hold: the handle is recorded; it differs from the coordinator's own handle; the handoff is `handed-off`; the idle-prompt probe of `$WC:323-324` shows an idle empty prompt on two reads 5 minutes apart (the contract's own quiescence rule for a live terminal, WC-6); then `orca terminal close --terminal <handle> --tab --json` (the form Wave 7 already uses for the first tab).
3. Otherwise `cleanup.claim` is `blocked` with a closed reason (`claim-handle-unknown`, `claim-not-idle`, `own-terminal`), the coordinator reports it once and the start goes on. A claim terminal left open is inert after it ended its turn; INV-001 stays a named open risk because nothing fences a person typing into it (RK-4).
4. Result is recorded in `cleanup.claim` with who closed it, when and the result (`closed`, `already_gone`, `blocked`), and a line in the issue's work report; no Orca Task is needed (GAP-4-R3, INV-019).
5. Until a proven handle source exists, step 3 is the normal outcome, not the exception. This is the honest reading of OD-2 option (a): closure is attempted for every claim and escalated when it cannot be proven.
6. `$WC` needs an explicit clause that lets the coordinator close another session's terminal under rule 2 and nowhere else (amendment A2, INV-007); today the contract has no such clause.

### 3.7 Dispatch ids, Runs and closeout (the four coordinator gaps)

- Gap 1, no Task for governed claims. After this change every governed start goes through `worker-start`, so a Task and a Dispatch id exist. `/sc:closeout --dispatch <dispatch_id>` takes the id from the handoff's `execution.dispatch_id` and the adoption row (`dispatch_id` is stored by `adopt_mark`, `approval_record.py:293-295`). The claim agent's terminal never has a Task (INV-014, INV-015). A handoff that no coordinator ever acted on has no Task; closeout then ends `task: not_reached`, which is stated, not a fault (GAP-1-R3).
- Gap 2, one Run per coordinator. Minimal rule until issues 755 and 786 settle the Run lifecycle: the coordinator holds exactly one Run for the work it starts, the one it is bound to; after a restart it rebinds with `run-use` to the `run_id` of the last open handoff `execution`; it never runs `run-create` because of a claim wake. For a Dispatch in another Run it reads `worker-list --run <id>` and `task-list --run <id>` (read-only, no bind) at each wake, so a finished worker in an unbound Run is seen and routed to a person even when `check` is refused with `consumer_fenced`. The Run id always comes from Orca, never from the handoff or the brief (INV-016, INV-018; the effect of `run-use` is UNVERIFIED, RK-10).
- Gap 3, worktrees span Runs. `handoff-show` returns a list; a record is accepted only when its `dispatch_id` equals the row Orca returns; a second attempt in the same worktree under another Run writes a new handoff file and never overwrites the first (GAP-3-R2, INV-017). The adoption row stays keyed by issue and stage (`approval_record.py:255-263`).
- Gap 4, handoff in the contract. Amendment A1 (Section 6) puts the ten steps of 3.4 into `$WC`. The hand-made `handoff.md` and `new-session-prompt.md` of past takeovers (named in the coordinator's notes) stay allowed for an agent started before this change, as bodies only; the identity record is the JSON file (INV-020).

### 3.8 `full --submit` (OD-3 option b) and the contract collision

Mechanism: nothing new. The claim renders `launch-prompt.md` with `--submit` (`$OW:1923`, the `submit` block of `launch-prompt.md`), and the coordinator runs `pending --level full-submit`, so the nonce word is the same one `launch` uses today (`$OW:1808`). Enforcement layers are the same ones (L1 guard word, L2 pre-push hook).

The collision (the design cannot remove it, only name it): the work agent is now started by `worker-start`, so it is a worker run by definition (`$WC` section 1, "Worker run": a session whose prompt carries a Task and Dispatch id). Two rules then bind it literally:

- WC-9 (`$WC:41`): under `--unattended` every outward default (push, PR, GitHub post) is off, and no brief can turn it on.
- `$WC:262`: "PRs go only through `/sc:pr-submit --monitor 3`, run in an ordinary top-level session as decision D3 states, never as a worker."

The Full Submit go in `$WC:263` names "the launched agent", which is a different role. So OD-3 option (b) needs amendment A5 (Section 6): a defined role "governed work agent" (an agent the coordinator started with a launch-level nonce) that may, at level `full-submit` and only under that issue's Full Submit go, push its own feature branch and run `/sc:pr-submit --monitor 3` in its own top-level session. That changes decisions D3 and D4 of the contract; it is the owner's call, and this design does not assume it. Safe default until A5 is approved: H3 refuses level `full-submit` with `blocked:submit-not-authorized`, so nothing pushes and the claim's other levels do not depend on it. The change set that carries submit is separable (Section 7, set B); dropping it restores OD-3 option (a) for the files of that set only.

### 3.9 What happens to `launch`

`cmd_launch` (`$OW:1739-1883`) has no caller left in the claim. The subcommand stays, with its tests, as a manual path through one release: its `already_launched` guard (`$OW:1752-1770`) keeps protecting a person who runs it by hand. It is removed in a follow-up after the observation gate for the `worker-start` path is passed (RK-8). `launch-result.json` is not written for the coordinator path; `handoff.execution` carries the same facts.

## 4. How each invariant is met

"Named open risk" means the design does not claim to have solved it. Test names marked (new) do not exist yet.

| ID | Met by | Test |
|---|---|---|
| INV-001 resumed claim session | H4 count and H5 proof before any start; claim terminal retired or `cleanup-blocked`. Named open risk RK-4: nothing fences a person typing into the claim terminal after the start. | (new) stub with a live second session: start refused, escalation recorded |
| INV-002 default first tab | Only the claim creates the worktree, through the Wave 7 step that closes the tab (`$OW:579-610`); the coordinator creates no worktree. `worktree.first_tab` is recorded; H4 counts agents, not plain tabs. Named open risk: a person starting an agent in a leftover tab. | (new) `first_tab: left` is recorded and does not count as an agent; an agent in it blocks the start |
| INV-003 `already_launched` gap | Start-intent file by exclusive create before `worker-start`; no code path removes it on a timeout (the unlink at `$OW:1832` is not copied). | (new) AC-10: inject a timeout after the intent create, second start refused |
| INV-004 re-armed claim | Rule L in `handoff-create`; level check at H3; `continue.md` for a re-armed Implement stays as `claim.md:139`. Watcher code is unchanged, so the check lives in the claim's instructions and the verb (RK-12). | (new) AC-3 watcher re-run stub: second claim writes no handoff |
| INV-006 guard acceptance | Not verifiable statically. Fail closed (`W-ENFORCEMENT-ABSENT` leaves the handoff unchanged and starts nothing). The binding by brief marker has a hook test at stage `plan`; `implement` and `full-submit` under `worker-start` are unobserved. Rollout condition: observed binding (OB-H1) first. Named open risk RK-1, RK-8. | existing `test_a_brief_built_with_a_pending_nonce_binds_the_worker_and_one_without_does_not`; (new) governed level and stage `implement` |
| INV-013 sufficiency | The design guarantees at most one agent started through governed paths (counted by the start-intent file and the adoption row); it does not guarantee exactly one live agent, because `orca agent launch` is an ordinary command. AC-1 counts both numbers and reports the second. | (new) AC-1 |
| INV-014 closeout reach | Start through `worker-start` (OD-4 a), so a Dispatch exists. | (new) AC-12: argv snapshot shows `worker-start`; `worker-list` row has a Dispatch id |
| INV-015 Dispatch id location | Recorded in the adoption row (`approval_record.py:293-295`) and in `handoff.execution`, then given to `/sc:closeout --dispatch`. | (new) handoff-mark test: id equals the Orca row |
| INV-016 one Run | Minimal rule in 3.7; depends on issues 755 and 786. Named open risk RK-10. | (new) fixture: a settled row in an unbound Run is seen via `worker-list --run` and reported |
| INV-017 many attempts | `handoff-show` returns a list; accept only when `dispatch_id` equals Orca's row. | (new) AC-11 |
| INV-019 handover record | `cleanup` entry with handle, who, when, result; no Task needed. | (new) closing a terminal that has no Task still leaves the entry |
| INV-007 (MEDIUM) authority to close | Amendment A2 names the clause; no clause, no close. | text-agreement test |
| INV-008 zero, one, many records | One claim session per handoff; zero recorded gives `blocked: claim-handle-unknown`; several attempts each have their own handoff and their own `claim`. | (new) three cases |
| INV-009 live agents versus records | The count in H4 and H10 uses Orca's terminal list and `worker-list`, never session files or records. | (new) a stale session file does not raise the count |
| INV-010 one authoritative count | Order of authority: Orca (`worker-list`, terminal list), then the adoption row, then `handoff.execution`, then the legacy `launch` entry of `worktree.json`. Reconcile in that order; the higher source wins. | (new) three disagreeing fixtures |
| INV-011 coordinator availability | Records queue while it is down; the exclusive intent file and the adoption row stop a second start by a returning or replacing coordinator; H3 rechecks eligibility. | (new) two coordinators race: one start |
| INV-018 Run id source | From Orca (`worker-list`), read back after `worker-start` because the start result may lack a Run id (the ledger hook logged such misses, per the coordinator's notes). | (new) |
| INV-020 handoff.md bridge | Amendment A1 says the JSON record is the identity; the markdown files are bodies only. | text-agreement test |

## 5. Failure and recovery

| Crash or fault | State left | Recovery |
|---|---|---|
| Claim dies before the worktree exists | nothing | As today: the watcher entry says launched; a person re-arms by moving the Status back. |
| Claim dies after Wave 7, before `handoff-create` | worktree and `worktree.json` | A re-run of the claim reuses the worktree (reuse lookup, `claim.md:101` text) and writes the handoff. |
| `handoff-create` torn | none visible | Hard-link publication: a reader sees the whole file or no file (`$OW:1166-1201`). |
| Coordinator dies between `pending` and `worker-start` | intent file, nonce, adoption `reserved` | Next wake: `adopt-create` refuses (`uncertain-launch`); reconcile with `worker-list`; never start again for that row. |
| `worker-start` reply lost | adoption `uncertain` | Exactly one new Dispatch in the worktree: mark `started`; zero or several: a person decides (FR-8.4). |
| Enforcement preflight fails | handoff unchanged | Report; the person fixes the named condition and the next wake retries from H6. |
| Guard refuses the coordinator's start | handoff unchanged or `start-reserved` | Fail closed; nobody starts an agent by hand because that agent would be ungoverned (FR-6.14). |
| Claim terminal not provable | `cleanup.claim = blocked` | One escalation; the start is not delayed. |
| A person starts an agent by hand in the worktree | count of 2 at H10 | Reported with handles; nothing closed automatically. |
| Person moves Status back while the work agent lives | open handoff | Rule L: no new handoff; Implement continuation through `continue.md` as today. |

## 6. Amendments to the worker contract and docs

These are text changes the implementation carries; A5 is a policy change only the owner can approve.

- A1 `$WC` "Issue pipeline duties": replace the sentence at `$WC:314` ("the coordinator starts no worker for them") with the Handoff duty of 3.4; add the one-line identity rule (the JSON record is identity; markdown handoffs are bodies).
- A2 Add the clause that lets the coordinator close the claim terminal under the rule of 3.6 and nowhere else.
- A3 Add the Run rule of 3.7 and name issues 755 and 786 as owners.
- A4 Define "governed work agent": an agent the coordinator started with `worker-start`, a launch-level nonce and a `launch` brief row. It runs the chain of its launch prompt; it has no `Command:` lines, so the brief guard has nothing to check; it ends with `worker_done` carrying `--report-path .dev/issues/<N>/result.md`. State that the commands in the prompt are not forced to carry `--unattended`, and that every outward action stays off except under A5.
- A5 (owner decision, not assumed): at level `full-submit` the governed work agent may push only its own feature branch and run `/sc:pr-submit --monitor 3` in its own top-level session, under that issue's Full Submit go. This amends WC-9 (`$WC:41`), the "never as a worker" sentence (`$WC:262`) and the "launched agent" wording of `$WC:263`. Until it is approved, H3 refuses `full-submit`.
- A6 `refs/claim.md` (Wave 8, the final output, the coordinator handoff paragraph at line 101, the ship-gate paragraph at line 143: add that the `worker-start` path is not yet observed), `commands/issue.md` (the `--pipeline` row says `worktree` and `full` launch an agent; UNVERIFIED line, seen through search only) and `docs/designs/sc-issue-claim-pipeline-flag.md` (UNVERIFIED, seen through search only).

## 7. Files to change and tests

Set A (levels `worktree` and `full`; needs OD-1 b, OD-2 a, OD-4 a):

- `$SRC/cli/issue_pipeline/handoff.py` (new): record, state machine, locks, writes.
- `$SRC/cli/issue_pipeline/cli.py`: three verbs next to `adopt-create` and `adopt-mark` (`cli.py:110-133`).
- `$SRC/cli/issue_pipeline/brief.py` and `templates/worker-brief.txt`: `level`, stage `implement` for governed levels, `[launch]` row.
- `$OW`: `enforce` subcommand and shared preflight helper (`$OW:1779-1807`); `copy_issue_dir` skips `handoff/` (`$OW:477`); `launch` stays unused (3.9).
- `$SRC/skills/sc-issue-protocol/refs/claim.md`: Wave 8, final output, handoff paragraph, ship gate.
- `$WC`: A1 to A4. Guard refusal list: add `handoff-mark` (file UNVERIFIED).
- Regenerate mirrors with `make sync-dev` and the plugin mirror as the repository's sync target requires; never stage `.claude/` paths.

Set B (`full-submit`; needs OD-3 b and amendment A5): the `full-submit` branches of `handoff.py`, `brief.py` and the H3 refusal; `$WC` A5. Dropping set B leaves set A complete and returns `full --submit` to the claim-launch path (OD-3 a).

Tests to change or add:

- Change `tests/issue_pipeline/test_brief.py::test_the_brief_has_no_level_slot` (lines 228-239): it pins the signature to four parameters; it becomes a test that `level` defaults to `none` and that level `none` output is unchanged. `test_no_row_runs_implement_commit_push_or_submit_and_every_command_is_unattended` (lines 209-223) keeps iterating level `none`; add a governed-level test that the `launch` row has no `Command:` line and no forbidden word.
- Add: `tests/issue_pipeline/test_handoff.py` (create, exclusive create, partition, revision conflict, rule L, malformed record, symlink parent, mode); crash injection for AC-4; two-coordinator race; the table of Section 4.
- Extend `tests/skills/test_issue_orca_worktree.py` (`enforce`, copy skip, `launch` unchanged); add a text-agreement test that `claim.md` and `$WC` name the same start owner for `worktree` and `full`.
- `tests/issue_watch/test_launch.py`: only a pin that the watcher prompt and argv are unchanged (A-005). The watcher needs no code change.
- Re-run `tests/hooks/test_launch_level_guard_worker.py` and the launch-level observations test (path UNVERIFIED). Gates: `uv run pytest`, `make lint`, `make verify-sync`.

Acceptance criteria carry over from Section 9 of the input with these changes: AC-1 reads "at most one governed start; live count reported"; AC-7 and AC-10 to AC-12 apply as written; AC-9 (unchanged `full --submit` argv) is replaced by a test that `full-submit` is refused until A5 is approved.

## 8. Risks and what was not verified

| Risk | Effect | Handling |
|---|---|---|
| CR-1 contract collision of OD-3 b (3.8) | A governed agent pushing as a worker breaks WC-9 and D3 | Set B is separable; H3 refuses `full-submit` until the owner approves A5. |
| INV-006: the guard may refuse the coordinator-started agent | Nothing starts, or a person starts an ungoverned agent | Fail closed; observe binding first. The hook test covers stage `plan` only. |
| RK-8: OB-H1 observations cover no `worker-start` agent | Enforcement unobserved on the new path | Rollout condition; the ship-gate text in `claim.md:143` gets a new line. |
| Claim terminal handle unknown (RK-3) | Closure is `blocked` for every claim today | Honest outcome of OD-2 a; a handle source must be found (UNVERIFIED which). |
| Approval event not readable by the claim (D-1) | `handoff_id` differs from FR-4.1 | Bound at H3 instead; owner may prefer to give the claim read access. |
| The launch prompt chain is not `--unattended`; commands may open a question the coordinator cannot see | A stalled worker | Workers must use the preamble's `ask`; same exposure the launched agent has today. Whether the `result` block of `launch-prompt.md` fits `worker_done` is unchecked (RK-2). |
| Run lifecycle (RK-10) | A finished worker in an unbound Run is not consumed | Read-only reads of other Runs; depends on issues 755 and 786. |
| Idle-prompt probe and quiescence reads delay the claim terminal closure by about 5 minutes | Slower retire | The start does not wait for a `blocked` closure. |

Not verified: the guard's source and its refusal list; the exact place Orca gives a terminal its own handle; whether `dispatch.json` is readable from the claim; the shape of Orca's launch reply (`launch.py:76-82` marks it a proposal); `commands/issue.md` and `docs/designs/` line numbers; that the `submit` block of `launch-prompt.md` matches A5 (only its marker line was read).

## 9. Not decided here

OD-1 to OD-4 were decided by the owner and are applied. This design decides nothing about: A5 (the owner's policy call), the Run rule beyond the minimum (issues 755 and 786), removal of the `launch` subcommand, and any watcher change.
````

### .dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md:1-27

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designReport-20261130-195848
version: "1"
priority: Medium
created_date: "2026-11-30"
---

# Implement coordinator-owned handoff for governed claim work (issue 949)

Source: ./source.md
Goal: After a watcher claim at level `worktree` or `full`, the claim agent ends after writing a durable handoff file, and the project's primary coordinator starts the only work agent in the issue worktree with `worker-start`, so exactly one governed start exists per issue and every governed claim has a Task and a Dispatch id. Level `full-submit` is built but refused until the owner approves contract amendment A5.

## Constraints

- Owner decisions already applied (source Section 1): no initial agent exists; the claim terminal is closed only by a recorded identity after it is proven stopped, otherwise `cleanup-blocked` is recorded and escalated; `full --submit` moves to the coordinator but stays refused until amendment A5 is approved; the coordinator starts the work agent with `adopt-create`, `pending`, `brief.build` and `worker-start`.
- Out of scope: level `none` behaviour (its brief output stays byte-identical), the watcher under `src/superclaude/cli/issue_watch/` (its prompt and argv are already pinned by `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py`), the adoption-row contract of `src/superclaude/cli/issue_pipeline/approval_record.py`, and removal of the `launch` subcommand of `orca_worktree.py`.
- Edit only under `src/superclaude/`, `tests/` and `docs/designs/`. Run `make sync-dev` before running tests that read the installed copies. Never add `.claude/` paths to a commit.
- Installed primitives (`refs/`, `SKILL.md`, `commands/`, `WORKER-CONTRACT.md`) never tell an agent to read a `src/superclaude/...` path; they use `~/.claude/...` installed paths or the `superclaude` CLI.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` is a standalone script run with `uv run --no-project python`; package code under `src/superclaude/cli/` cannot import it. The handoff module therefore carries its own copy of the hard-link exclusive create pattern of `publish_no_replace` (`orca_worktree.py:1166-1201`). This corrects Section 3.2.5 of the source, which names `publish_no_replace` for reuse.
- Handoff folder locking reuses `approval_record.init_dir` (creates the folder 0700 and its `lock` file 0600) and `approval_record._Guard` (flock, `lock-held` refusal); new CLI verbs follow the existing style: a positional directory, one JSON result on stdout, `refused:<reason>` with exit 1 for a closed refusal, `lock-held, retry` with exit 75.
- A Run id, a Dispatch id or an approval event is never taken from a file the claim writes: the coordinator reads them from Orca (`worker-list`) and from the watcher store (read-only).
- Still unverified and not assumed by any task: whether the launch-level guard accepts a coordinator-started agent at stage `implement` or level `full-submit`, where a session obtains its own terminal handle, and whether a claim can read the watcher's `dispatch.json`. Task 14 records them as open in the claim documentation.

```

## Coverage slice

| Requirement | Spec line | Status | Matched task | Quote |
|---|---|---|---|---|
| INF-001 | 17 | matched | T4 | No second, restricted agent is ever started. |
| INF-002 | 17 | matched | T12 | The claim agent finishes after it has made the worktree and written a handoff. |
| INF-003 | 18 | UNMAPPED | - | required closure by recorded identity, after proving the session stopped; otherwise `cleanup-blocked` and esca |
| INF-004 | 19 | matched | T12 | The coordinator starts the work agent at level `full-submit` too. |
| INF-005 | 20 | matched | T15 | The `launch` subcommand is no longer called by the claim. |
| INF-006 | 20 | matched | T15 | A Task and a Dispatch id now exist for every governed claim, so `/sc:closeout --dispatch` can reach it. |
| INF-007 | 28 | matched | T7 | The design makes levels `worktree`, `full` and `full-submit` follow the `none` path from the point where the w |
| INF-008 | 58 | UNMAPPED | - | an `enforce` subcommand that gives the coordinator the IR-4 preflight and L2 check that only `launch` runs tod |
| INF-009 | 65 | matched | T12 | It runs no `launch`, no `orca agent launch` and no `pending`. |
| INF-010 | 67 | matched | T12 | A claim run that finds an open handoff for the issue does not create another one (3.2, rule L). |
| INF-011 | 69 | matched | T11 | `copy_issue_dir` (`$OW:450`) must skip the `handoff/` folder, so the worktree copy never holds a second copy o |
| INF-012 | 73 | matched | T2 | Location: `<D>/handoff/<handoff_id>.json`, mode 0600, in a folder of mode 0700. |
| INF-013 | 79 | matched | T1 | `sc-handoff/v1`; an unknown value is refused |
| INF-014 | 85 | UNMAPPED | - | a Wave 7 failure writes `failed` so the coordinator can report it instead of seeing silence (AC-7) |
| INF-015 | 96 | matched | T15 | `dispatch_id` and `run_id` come from Orca's `worker-list`, never from a file |
| INF-016 | 97 | matched | T3 | `error_code` is a closed enum and never resets `state` (FR-5.7) |
| INF-017 | 99 | matched | T3 | The partition is exact: `handoff-mark` rewrites only the progress keys and checks that the setup keys and `han |
| INF-018 | 113 | matched | T3 | a refusal; never a move back to an earlier state |
| INF-019 | 116 | matched | T2 | Rule L (INV-004): `handoff-create` returns `blocked:handoff-open` when any handoff of the same issue is not `s |
| INF-020 | 120 | matched | T2 | First write: `publish_no_replace` (`$OW:1166-1201`) on the final name. |
| INF-021 | 122 | matched | T1 | A malformed or unknown-schema record is refused, not treated as absent (FR-4.7). |
| INF-022 | 123 | UNMAPPED | - | Orca wins on any disagreement about whether a Dispatch exists. |
| INF-023 | 127 | UNMAPPED | - | The claim skill reaches package behaviour only through the `superclaude` CLI, as the repository rule for insta |
| INF-024 | 143 | matched | T15 | Run `handoff-show` over the `.dev/issues/*/handoff/` folders of its own worktree (the claim ran there, 3.1). |
| INF-025 | 144 | UNMAPPED | - | A malformed record, a hash mismatch or `outcome: failed/blocked` is reported to the person; no start (AC-5, AC |
| INF-026 | 145 | matched | T15 | A level `full-submit` is refused until contract amendment A5 is approved (3.8). |
| INF-027 | 146 | UNMAPPED | - | A foreign agent session: `blocked:foreign-agent`, report, no start (INV-001, INV-002, INV-013). |
| INF-028 | 148 | UNMAPPED | - | `W-ENFORCEMENT-ABSENT`: report, start nothing, leave the handoff unchanged (FR-6.14). |
| INF-029 | 149 | UNMAPPED | - | `pending --level <level>` once (it publishes a new nonce on every call, `$OW:1545-1555`, so it is never retrie |
| INF-030 | 150 | matched | T4 | A timeout never removes the intent or the pending record |
| INF-031 | 151 | UNMAPPED | - | Zero or several matches: a person decides, no second start (FR-8.4). |
| INF-032 | 152 | UNMAPPED | - | A count of 2 is reported with the terminal handles; nothing is closed automatically (AC-1). |
| INF-033 | 154 | UNMAPPED | - | If the coordinator is down, records wait: nothing starts while it is down (`$WC:311`). |
| INF-034 | 161 | matched | T7 | Level `none`: output byte-identical to today (AC-8; |
| INF-035 | 162 | matched | T7 | a `route` is refused, because the spec route is already inside `launch-prompt.md`. |
| INF-036 | 163 | matched | T15 | New template section `[launch]`, used instead of a `Command:` row |
| INF-037 | 168 | matched | T10 | New subcommand `orca_worktree.py enforce --number <N> --source <D> --level <worktree/full/full-submit>` |
| INF-038 | 168 | UNMAPPED | - | `cmd_launch` calls the same helper, so both paths agree (FR-6.13). |
| INF-039 | 170 | UNMAPPED | - | the rollout condition of the input stays. |
| INF-040 | 178 | matched | T12 | It never comes from a list filter. |
| INF-041 | 179 | matched | T15 | H5 closes a terminal only when all of these hold: the handle is recorded; it differs from the coordinator's ow |
| INF-042 | 180 | matched | T3 | the coordinator reports it once and the start goes on. |
| INF-043 | 183 | matched | T15 | `$WC` needs an explicit clause that lets the coordinator close another session's terminal under rule 2 and now |
| INF-044 | 187 | matched | T15 | closeout then ends `task: not_reached`, which is stated, not a fault (GAP-1-R3). |
| INF-045 | 188 | matched | T15 | it never runs `run-create` because of a claim wake. |
| INF-046 | 189 | UNMAPPED | - | a second attempt in the same worktree under another Run writes a new handoff file and never overwrites the fir |
| INF-047 | 201 | UNMAPPED | - | Safe default until A5 is approved: H3 refuses level `full-submit` with `blocked:submit-not-authorized`, so not |
| INF-048 | 205 | matched | T12 | `launch-result.json` is not written for the coordinator path |
| INF-049 | 251 | matched | T15 | add the one-line identity rule (the JSON record is identity; markdown handoffs are bodies). |
| INF-050 | 252 | matched | T15 | Add the clause that lets the coordinator close the claim terminal under the rule of 3.6 and nowhere else. |
| INF-051 | 253 | matched | T15 | Add the Run rule of 3.7 and name issues 755 and 786 as owners. |
| INF-052 | 254 | matched | T16 | State that the commands in the prompt are not forced to carry `--unattended`, and that every outward action st |
| INF-053 | 255 | matched | T15 | Until it is approved, H3 refuses `full-submit`. |
| INF-054 | 256 | matched | T12 | add that the `worker-start` path is not yet observed |
| INF-055 | 262 | matched | T2 | `$SRC/cli/issue_pipeline/handoff.py` (new): record, state machine, locks, writes. |
| INF-056 | 268 | UNMAPPED | - | never stage `.claude/` paths. |
| INF-057 | 275 | matched | T2 | Add: `tests/issue_pipeline/test_handoff.py` |
| INF-058 | 278 | UNMAPPED | - | Gates: `uv run pytest`, `make lint`, `make verify-sync`. |
| INF-059 | 280 | matched | T16 | AC-9 (unchanged `full --submit` argv) is replaced by a test that `full-submit` is refused until A5 is approved |
