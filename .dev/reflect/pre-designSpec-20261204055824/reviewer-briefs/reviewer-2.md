## T1 card excerpt

Persona: qa (coverage and acceptance lens; you also own the verification-results and spec-body surface). Excerpt of `.dev/reflect/pre-designSpec-20261204055824/t1-card.md`, verbatim.

### Coverage (deterministic Wave 1B; artifact `artifacts/coverage-matrix.json`)

- Pass 1 (ID_REGEX `R-|REQ-|SPEC-|T-`): 0 parsed ids in the spec and 0 in the plan, so the spec is unlabeled.
- Pass 2: 40 inferred requirement rows emitted, each with a verbatim quote; 39 valid (spec lines cited in the matrix), 1 dropped at emission (INF-040: its quote is plan text, not spec text).
- Containment match (>= 0.6 content-word containment in one task): 29 of 39 matched, `coverage_pct_union` 0.7436, `S_dev_density` (union) 0.2564. `coverage_pct` (parsed-only) is null.
- Because inferred rows outnumber parsed rows, Step 1B.2b sets `coverage_degraded: parsed-sparse`, a table-wide pre-filter that forbids a Tier 1 stop.
- The 10 rows the lexical rule left unmapped are INF-004, 006, 008, 019, 020, 028, 029, 030, 036, 037. The orchestrator's manual read of each against the plan: all ten are covered in substance, and the miss is wording only (the evidence is in the T1 card; re-check it yourself).

### Structural signals

- S_scope: 9 tasks. S_domains: 3 (code under `src/`, tests under `tests/`, docs under `docs/designs/`). S_dev_density: 0.2564.

### Findings (T1)

- F1 (Medium): Task 3 says `declared` should "choose a line the same way `check_next_steps` does", but `check_next_steps` (`src/superclaude/cli/issue_pipeline/stage_steps.py:109-114`) refuses unless exactly one `Stage:` and one `Level:` line exist; the duplicate-line behavior of `declared` is unspecified in the plan.
- F2 (Note): the seventh report word `worktree-too-large` has no CLI test case in Task 6.
- F3 (Note): source section 7 item 5 (the verb prints no `approved` word) is not pinned by any acceptance bullet.
- F4 (Note): the live run of source section 10 is not a task (Constraints say so).

Paths to audit: spec `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/source.md`; plan `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md` (both under `/home/coder/workspaces/worktrees/IronClaude/issue-770`).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T06:00:58Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-770 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-770

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

### .dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/source.md:1-188

`````markdown
# Design spec: `issue-pipeline pending-list` (issue 770, option c)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/770
- Type: component design, format: spec. No implementation code is part of this document.
- Baseline: worktree HEAD `55fb2a574` (equal to `origin/integration` at the time of the claim).
- Grounding: `index_state: fresh`, `checked_at: 2026-12-04T05:14:48Z`, `worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-770`; codegraph used: `codegraph_status`, `codegraph_node` (file outlines), `codegraph_callers` (`_read_prompts`), `codegraph_impact` (`issue_pipeline_group`). Every `file:line` below was read with Read after the graph located it. Caller rows are definition lines, confirmed by Read at `cycle.py:2008` and `cycle.py:2128`.
- Status of unknowns: marked `Not known yet` where this pass could not verify them (list in section 11).

## 1. Problem and decision already made

The owner's 2026-12-02 answer chose option (c): the coordinator runs one read-only list command at each wake and finds (a) watcher claims at level `none` that nobody adopted yet and (b) new `result.md` and `stage.md` files, with no person passing them on. Governed levels (`worktree`, `full`, `full-submit`) stay with the handoff duty of PR #968 (`WORKER-CONTRACT.md:425-437`, steps H1 to H10). The scheduled wake (issue 757) stays a separate issue. This design adds the command and corrects the three places that say the sweep reads these files.

Non-goals (each would be a different issue): a scheduler or wake timer; any change to `/sc:sweep`; any change to the watcher launch or to the adoption row schema; a second claim store; a migration of `dispatch.json`; building the proposed `wake-check`, `state` and `wake-ack` verbs of `skills/sc-coordinator-protocol/refs/wake.md`.

## 2. Verified facts the design rests on

| # | Fact | Evidence read |
|---|---|---|
| F1 | No code anywhere under `src/superclaude/cli/` reads `result.md` or `stage.md`; the only mention is the worker brief line `--report-path .dev/issues/{N}/result.md`. | grep over `src/superclaude/cli`: one hit, `issue_pipeline/templates/worker-brief.txt:53` |
| F2 | `FileStore.load` reads, migrates in memory and validates `dispatch.json`; it never writes and takes no lock. Errors are `StoreError("store_missing"|"store_invalid")`. | `issue_watch/record.py:422-443` |
| F3 | `Entry` carries `issue`, `state` (`claimed` among six), `approval_event_id`, `launch_cwd`, `launch_prompt`, `updated_at`. `launch_cwd` is set from `cfg.worktree`, the checkout that ran the claim. | `record.py:72-93`, `cycle.py:1623` |
| F4 | The closed claim prompt is `/sc:issue --claim <N> --pipeline (none\|worktree\|full[ --submit]) --stage <stage>`, or without `--stage` for governed Ready claims. `launch.prompt_allowed` checks it whole. | `issue_watch/launch.py:33-52` |
| F5 | `launch-prompts.json` beside the store is a best-effort cache keyed by issue number; `_read_prompts` returns `{}` for an unreadable or malformed file. | `cycle.py:1985-2001` |
| F6 | An adoption row is keyed by (issue, stage) only. `adopt_show` returns the row or raises `ApprovalError("no-row")`, and raises `row-invalid` for a malformed or non-regular file. States are `reserved`, `started`, `uncertain`. | `approval_record.py:126-129, 177-222, 301-307` |
| F7 | `_read_row` returns `None` for a missing file, so a wrong or missing approvals directory reads as "no adoption" unless the directory is checked first. | `approval_record.py:206-214` |
| F8 | `handoff-show` takes one issue folder. `handoff.read_all` is per issue; nothing lists across issues. | `cli.py:321-331`, `handoff.py:277-295` |
| F9 | The contract says the result file is "noticed through the `/sc:sweep` report" in Completion (`WORKER-CONTRACT.md:445`) and Stage progress (`:454`); the status-pipelines design says the same at `docs/designs/issue-watcher-status-pipelines.md:91`. The sweep reads neither file (accuracy check row 8; F1). | files read |
| F10 | The wake order and the level-`none` adoption duties live in `WORKER-CONTRACT.md:420-422, 453-454`. A sweep reads only its own project (`:360`, `:371`); a coordinator keeps only rows under its project's worktree folder (`:368`). | files read |
| F11 | `result.md` has a closed three-line shape read by `complete._read_summary`; `stage.md` is acted on by presence only, with no file times (M-02). | `complete.py:184-209`, `WORKER-CONTRACT.md:454` |
| F12 | `stage_steps` already parses the `Stage:` and `Level:` lines of `next-steps.md` (`_STAGE_LINE`, `_LEVEL_LINE`, `normalize_level`); `route_floor.stage_of_prompt` parses a stage block. | `stage_steps.py:68-76`, `route_floor.py:206-215` |

## 3. Component and placement

One new module, `src/superclaude/cli/issue_pipeline/discover.py`, holds the logic as pure functions that take paths and return a plain dict. One new Click command, `pending-list`, is registered in `cli.py` beside `claim-status` and `handoff-show`, and does only argument checking, calling `discover.build`, and printing the JSON. Same split as `claim_status.py` plus its verb: the module is testable without Click.

```
coordinator wake
   |  superclaude issue-pipeline pending-list --repo R --approvals-dir A --worktrees-root W
   v
cli.pending_list_command  -> cycle.load_config(...)   (state_dir, repo; read-only)
   |                      -> discover.build(state_dir, approvals_dir, worktrees_root)
   v
discover.build
   |-- record.FileStore(state_dir).load()            dispatch.json   (read-only)
   |-- cycle.read_prompts(state_dir)                 launch-prompts.json (read-only)
   |-- approval_record.adopt_show(A, N, stage)       adoption rows   (read-only)
   |-- <launch_cwd>/.dev/issues/N/{next-steps,issue-summary}.md      (lstat + bounded read)
   `-- <W>/*/.dev/issues/N/{result,stage}.md         (lstat only)
```

Nothing in this graph writes, locks, renames, starts a process or calls the network. The command is not added to any allowlist as a write verb.

### 3.1 Small changes to existing modules (reuse, no copies)

| Module | Change | Why | Consumers checked |
|---|---|---|---|
| `issue_watch/cycle.py` | Rename `_read_prompts` to `read_prompts` (public); update its two callers in the same file (`_remember_prompt` at `:2004`, `status_report` at `:2092`). | Reuse the one reader of the kept-prompt cache instead of re-implementing JSON handling. | `codegraph_callers`: exactly those two; no test references the name (grep over `tests/`: none). |
| `issue_watch/launch.py` | Add `parse_prompt(prompt) -> tuple[str, str \| None] \| None`: `None` unless `prompt_allowed(prompt)`; else `(level, stage)` with level in `none, worktree, full, full-submit` (`full --submit` maps to `full-submit`) and stage `None` for the Ready form. Implemented by splitting the already validated string; no new regex. | One closed vocabulary for the level and stage words, next to the patterns that define them. | New function; no existing caller changes. |
| `issue_pipeline/stage_steps.py` | Add `declared(text) -> tuple[str \| None, str \| None]`: the `Stage:` and `Level:` values of a `next-steps.md` text (level through `normalize_level`), `None` when a line is absent. | Reuse `_STAGE_LINE` and `_LEVEL_LINE` without importing privates. | New function; `sweep/classify.py` already imports this module, unaffected. |

Alternative rejected: import the private names from `discover.py`. It works today and breaks silently on a rename; three tiny public functions are cheaper than that risk.

## 4. Interface

```
superclaude issue-pipeline pending-list
    --approvals-dir <dir>      required; the coordinator's approvals directory (must already exist)
    --worktrees-root <dir>     required; the project's own worktree folder (WC-19)
    [--repo <owner/name>]      as claim-status: must equal the config's repo, else refused:repo-mismatch
    [--config <path>]          as claim-status: default per-repo config, else the default config
    [--all]                    also list adopted and governed claims (default: counts only)
```

The name, flags and schema are decided here (the issue left them open). The two required directories have no default because the contract names no fixed location for either (`Not known yet`); the coordinator already holds both.

### 4.1 Output (stdout, one JSON object, `sort_keys`, no issue text, no file bodies)

```json
{
  "schema": "sc-pending-list/v1",
  "repo": "IronbellyOrg/IronClaude",
  "unadopted": [
    {"issue": 770, "stage": "spec", "approval_event_id": 123, "claimed_at": "2026-12-04T05:00:00Z",
     "level_source": "entry", "ready": true}
  ],
  "report": [
    {"issue": 801, "word": "level-conflict"}
  ],
  "files": [
    {"issue": 770, "kind": "result", "worktree": "/home/coder/workspaces/worktrees/IronClaude/issue-770",
     "size": 74, "copies": 1}
  ],
  "counts": {"claimed": 14, "unadopted": 1, "adopted": 11, "governed": 2, "report": 1, "files": 1}
}
```

- `unadopted`: claimed entries of level `none` with a known stage that has a brief row (`research`, `spec`, `plan`, `debug`), no adoption row for (issue, stage), and level evidence that agrees. Each is a candidate for the existing adoption steps. It is data, not authorization: `claim-status`, `steps-check`, the grant row and `adopt-create` still decide (`WORKER-CONTRACT.md:420-422`, `:453`).
- `ready`: both `issue-summary.md` and `next-steps.md` exist as regular files in `<launch_cwd>/.dev/issues/<N>/`. When false the claim session has not finished writing them (the contract's adopt step reads those files); the coordinator leaves the row for the next wake. `Not known yet`: no explicit "claim finished" marker exists, so file presence is the only available signal.
- `report`: rows a person must look at; the coordinator reports them and starts nothing. Closed `word` set: `level-unknown`, `level-conflict`, `launch-prompt-invalid`, `stage-no-brief` (level `none` with stage `implement`, which the watcher ends before claiming and for which no brief row exists), `adoption-row-invalid`, `next-steps-unreadable`.
- `files`: one row per existing file named exactly `result.md` or `stage.md` (`kind` is `result` or `stage`) under a worktree of the project, for an issue whose entry is `claimed`. `copies` is the number of worktrees holding that same (issue, kind); a value above 1 means the coordinator must report and act on none of them. `result.done` and `stage.done` never appear.
- `counts.adopted` counts claimed `none` entries whose adoption row is `reserved`, `uncertain` or `started`. All three are existing reservations that must not start another worker (`approval_record.py:240-253`); with `--all` they are listed in an `adopted` array with the row state, `updated_at` and the entry's `claimed_at`, so a stale row from an earlier attempt is visible to a person.
- `counts.governed` counts claimed entries at `worktree`, `full` or `full-submit`; they belong to H1 to H10 and are never adopted here.

Exit codes follow the group: `0` for a successful read (even when `report` is non-empty), `1` for `refused:<reason>` on a failure that makes the whole listing untrustworthy, `2` for a configuration error (`cycle.ConfigError`). Refusal reasons: `bad-repo`, `repo-mismatch`, `store_missing`, `store_invalid`, `approvals-dir-missing`, `worktrees-root-missing`. Per-item trouble is a `report` row, never a silent skip.

## 5. Algorithm

1. Validate `--repo`, load the config as `claim-status` does, and take `state_dir` and the config repo. Check `--approvals-dir` and `--worktrees-root` exist as real directories (lstat; symlink or missing is a refusal). The approvals check is required because `_read_row` returns `None` for a missing file (F7): a mistyped directory would otherwise report every claim as unadopted.
2. `doc = FileStore(state_dir).load()` once. `claimed = {n: e for n, e in doc.entries.items() if e.state == "claimed"}`. Entries in any other state are not listed (an `unknown` entry stays the watcher `status` command's report, as the contract already says).
3. For each claimed entry resolve `(level, stage, source)` in the contract's order (`WORKER-CONTRACT.md:420`):
   1. `launch.parse_prompt(entry.launch_prompt)` when it is set and valid: `source = entry`. A set but invalid prompt gives `launch-prompt-invalid`.
   2. Else the kept line `read_prompts(state_dir).get(str(n))`, parsed the same way, and trusted only when it agrees with `stage_steps.declared(next-steps.md)` where those lines exist; `source = kept-line`. A disagreement is `level-conflict` and starts nothing.
   3. Else the `Stage:` and `Level:` lines of `<launch_cwd>/.dev/issues/<N>/next-steps.md`: `source = next-steps`.
   4. Else `level-unknown`. The command never guesses.
4. Level `none` only: if the stage is `implement`, `stage-no-brief`. Otherwise `adopt_show(approvals_dir, n, stage)`: no row means unadopted; `reserved`, `uncertain`, `started` mean adopted; `row-invalid` is `adoption-row-invalid` (never read as absent).
5. File discovery. List the immediate children of `--worktrees-root` (sorted). For each child that is a real directory (lstat, not a symlink): walk `.dev/issues` one level, checking each component with lstat (no symlink anywhere on the path). For each entry whose name is a decimal issue number present in `claimed`, lstat `result.md` and `stage.md`; a regular file becomes a `files` row (size from lstat, no read). Bounds: at most 500 names per `.dev/issues` folder (excess: `report` row `worktree-too-large` for that folder, rest skipped). The scan reads directory listings and lstat only.
6. Count `copies`, sort every list by (issue, kind, path), print.

Repeated wakes: the command keeps no state. The same pending file appears at every wake until the coordinator's existing action renames it to `.done`; a failed eligibility read or failed action leaves the file in place and visible, matching the current rule that failed actions leave files pending. An unadopted claim stays in `unadopted` until `adopt-create` writes its row; after that it moves to `adopted` and cannot be started twice (F6).

## 6. Why these choices

- Join, not a new store: claim data from `dispatch.json`, level words from the prompt vocabulary, adoption from the existing rows. Nothing is added to `dispatch.json` and no migration is written (`FileStore.load` never saves, F2).
- File discovery scans the project's own worktree folder rather than computing `<root>/issue-<N>`: the analysis forbids inventing worktree paths from issue numbers, and the folder name is not the identity. The scan only lists real directories and reports ambiguity (`copies`) instead of choosing. Level-`none` claims have no handoff record to name their worktree (`WORKER-CONTRACT.md:420`), so a scan is the only source that exists for them. For governed levels the handoff record's `worktree_path` is the stronger identity; using it to narrow the scan is deferred. `shortcut: scan by location, upgrade to handoff identity when a live run shows copies above 1.`
- Presence only for `stage.md`; shape check left to `complete` for `result.md`: the contract acts on existing files and compares no file times, and `complete` already validates the closed three-line format. The list does not duplicate that parser.
- Counts instead of full lists for adopted and governed claims: `dispatch.json` keeps `claimed` entries after their work ends, so a full list would grow without bound and bury the one row that needs action.
- Exit 0 with `report` rows, not a nonzero exit, for per-item problems: the other rows stay usable and the contract already requires reporting to the person.

## 7. Safety properties (each pinned by a test, section 9)

1. Read-only: no write, no lock, no rename, no `subprocess`, no network, no GitHub or ClickUp call. Verified by a test that runs the command with `subprocess`, `socket` and file-write functions patched to fail, and compares a directory snapshot before and after.
2. Project boundary: only children of `--worktrees-root` are read (WC-19). A worktree outside it, a symlinked child or a symlink anywhere on the path is never listed.
3. No file bodies or issue text in output; paths are the absolute worktree path and closed words only.
4. Foreign or unclaimed issue numbers in worktrees are ignored (counted nowhere), so another project's or a person's folder never becomes a candidate.
5. Listing is never authorization. The instruction text says so in the wake pass, and the verb prints no `approved` word.

## 8. Instruction changes

All edits go to the source of truth under `src/superclaude/` and the design doc; `.claude/` mirrors are produced by `make sync-dev` and are never staged.

1. `src/superclaude/core/WORKER-CONTRACT.md`
   - **Wake order** (`:453`): add a step "(0) once per wake, before the per-issue steps, run `superclaude issue-pipeline pending-list --repo <repo> --approvals-dir <dir> --worktrees-root <the project's worktree folder>`. Its output names issues to look at; it authorizes nothing and each issue still starts at step (1)." The step is read-only and needs no send, probe or grant.
   - **Adopt** bullet (`:420`): add "the `unadopted` rows of `pending-list` are the candidates for this duty; a `report` row is told to the owner and starts nothing; a `ready: false` row waits for the next wake".
   - **Completion** (`:445`): replace "(noticed through the `/sc:sweep` report it already reads, WC-16)" with "(listed in the `files` rows of `pending-list` at each wake; a row with `copies` above 1 is reported, not acted on)".
   - **Stage progress** (`:454`): replace "(found through the `/sc:sweep` report it already reads)" the same way.
   - Leave WC-16 and WC-19 untouched: they describe what the sweep does, which is correct. Do not edit the obsolete line number from the owner comment; edit by sentence.
2. `docs/designs/issue-watcher-status-pipelines.md:91`: replace "noticed by the `/sc:sweep` report the coordinator already reads at each wake (WC-16)" with the `pending-list` reading; keep the closed result format, the rename-to-done rules and the presence-not-time rule as they stand.
3. `docs/designs/issue-watcher-live-test.md`: add section "Full-chain live test (issue 770)" with the empty acceptance table of section 10; extend the "Not observed" list only when the run is done.
4. `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md`: no change, except that if its scaffolding names a discovery step, add one line pointing to `pending-list` as the existing read. It stays scaffolding.

## 9. Test plan

| File | Cases |
|---|---|
| `tests/issue_pipeline/test_discover.py` (new) | unadopted `none` claim lists with stage and `ready`; each adoption state (`reserved`, `uncertain`, `started`) is counted as adopted and not listed; invalid adoption row is `adoption-row-invalid`; missing approvals dir is refused; governed levels counted, never listed in `unadopted`; entry prompt beats kept line; kept line conflicting with `next-steps.md` is `level-conflict`; no prompt and no `next-steps.md` is `level-unknown`; invalid prompt; `none` with `implement` is `stage-no-brief`; older schema-1 and schema-2 stores read without writing (file bytes and mtime unchanged); `store_missing` and `store_invalid` refuse; fresh `result.md` and `stage.md` listed; `.done` files not listed; two consecutive runs give identical output; a consumed (renamed) file disappears on the next run; `copies` is 2 for the same file in two worktrees; a symlinked worktree child, a symlinked `.dev` and a non-regular `result.md` are ignored; issue numbers without a claimed entry are ignored; files outside `--worktrees-root` are not seen; output carries no file text; the read-only test of section 7 item 1; the 500-name bound. |
| `tests/cli/test_issue_pipeline_registered.py` | assert `pending-list` appears in `issue-pipeline --help` (extend the existing group test). |
| `tests/skills/test_worker_contract.py` | pin the Wake order step (0), the adopt-bullet sentence, and the two replaced file-discovery sentences; assert the string "noticed through the `/sc:sweep` report" no longer occurs in the contract; keep every existing gate assertion (the file's current pins around claim-status, grant rows, reservation and project boundary stay unchanged). |
| existing | `tests/issue_pipeline/test_handoff*.py`, `test_start_fault.py`, `test_approval_*` run unchanged as regressions; `tests/issue_watch/test_cycle*.py` covers the `read_prompts` rename. |

Run: `uv run pytest tests/issue_pipeline tests/cli/test_issue_pipeline_registered.py tests/skills/test_worker_contract.py tests/issue_watch -q`, then `make lint`, `make sync-dev`, `make verify-sync`.

## 10. Live acceptance (authorized run, after the code is merged)

The issue requires a recorded chain: cron tick, claim, adoption, Run worker, `issue-pipeline complete`. Existing evidence is partial (`issue-watcher-live-test.md` Parts A and B cover launch and replay), and closure of issues 755, 590, 761 and 450 is not evidence. The record is made on a test issue the owner names, with the outward-action grants the contract already requires (`complete` only under that issue's grant row). Table to fill, each row with the exact audit or dispatch line it comes from:

| Step | Evidence to record |
|---|---|
| Cron tick | the cron job id and fire time; the matching watcher `audit.jsonl` cycle line |
| Claim | the `dispatch.json` entry (state `claimed`, `approval_event_id`, `launch_prompt` word) and its audit decision line |
| Listing | the `pending-list` output of the wake that first showed the row in `unadopted` |
| Adoption | `adopt-create` result, adoption row, then `adopt-mark started` with the Dispatch id |
| Run worker | `worker-start` receipt, the Dispatch id and Run id read from Orca |
| Result | the `files` row for `result.md`, then the rename to `result.done` |
| Complete | the printed closed word of `issue-pipeline complete` and the result comment marker on the issue |

Cron timing is issue 757's scope: if no scheduled wake exists, the record states that the wake was started by hand and that the cron-tick row is not met. Do not mark a row met without its evidence; a missing row stays `Not observed`.

## 11. Risks, open points and limits

- `Not known yet`: how a person or script learns that the claim session finished writing its files (the design uses file presence as `ready`); the coordinator's real approvals directory path and worktree-folder path (passed in, not defaulted); whether live worktrees ever hold a stale `result.md` for a claimed issue (the `copies` field exists to expose it); and everything about the host in section 10.
- Adoption rows are keyed by (issue, stage) and nothing retires them (`WORKER-CONTRACT.md:431`). A new level-`none` claim at an issue and stage that was adopted earlier shows as adopted, not unadopted, so it is never auto-started. `--all` prints the row's `updated_at` beside the claim's `claimed_at` so a person can see the stale row. This design does not change that key. `shortcut: the key stays (issue, stage); upgrade when repeated attempts at one stage become common.`
- `claimed` entries accumulate in `dispatch.json`, so the scan cost grows with the history. The worktree scan is bounded by directory counts, not by entries; the store read is one file.
- A worker or person can create a file named `result.md` in any worktree of the project. That is why the output is data and every action keeps its own eligibility, grant and idle-prompt gates.
- Not covered on purpose: the `unknown` entries, governed handoffs without a record, the scheduler, and anything on the sweep side.

## 12. Estimated change size

New: `discover.py` (about 200 lines), one verb in `cli.py` (about 60 lines), `test_discover.py`. Edited: `cycle.py` (rename, 3 lines), `launch.py` (+1 function), `stage_steps.py` (+1 function), the contract (4 sentences), the status-pipelines design (1 sentence), the live-test record (1 section), two test files. Matches the 12-hour estimate of the issue summary, of which 2 hours remain for the authorized live run. Re-score if implementation grows into a scheduler, a sweep change or an adoption migration.
`````

## Coverage slice

The rows below are the matrix rows the lexical rule left UNMAPPED, plus the acceptance and test rows. Matrix artifact: `.dev/reflect/pre-designSpec-20261204055824/artifacts/coverage-matrix.json`.

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-004 discover.py holds pure functions returning a plain dict | best Task 4 (0.56) | UNMAPPED by the lexical rule | source.md:34 |
| INF-006 approvals directory required and must exist | best Task 5 (0.25) | UNMAPPED by the lexical rule | source.md:67 |
| INF-008 listing is data, not authorization | best Task 9 (0.33) | UNMAPPED by the lexical rule | source.md:97 |
| INF-019 the command keeps no state between wakes | best Task 1 (0.20) | UNMAPPED by the lexical rule | source.md:119 |
| INF-020 read-only test with subprocess, socket and write functions patched | best Task 4 (0.40) | UNMAPPED by the lexical rule | source.md:131 |
| INF-028 `wake.md` stays unchanged | best Task 7 (0.58) | UNMAPPED by the lexical rule | source.md:149 |
| INF-029 contract no longer holds the sweep sentence | best Task 1 (0.33) | UNMAPPED by the lexical rule | source.md:157 |
| INF-030 registration test asserts `pending-list` in help | best Task 6 (0.56) | UNMAPPED by the lexical rule | source.md:156 |
| INF-036 read-only property list | best Task 4 (0.50) | UNMAPPED by the lexical rule | source.md:131 |
| INF-037 `copies` above 1 means report, act on none | best Task 4 (0.50) | UNMAPPED by the lexical rule | source.md:100 |
| INF-027 live-test section with empty acceptance table | Task 9 | covered (0.80) | source.md:148 |
| INF-031 run lint, sync-dev and verify-sync | Task 9 | covered (1.00) | source.md:160 |
| INF-032 do not mark a live row met without evidence | Task 9 | covered (0.63) | source.md:176 |
| INF-033 no scheduled wake means the cron-tick row is not met | Task 9 | covered (0.88) | source.md:176 |
| INF-038 schema-1 and schema-2 stores read without writing | Task 4 | covered (0.70) | source.md:155 |
| INF-039 `.done` files never listed | Task 5 | covered (0.75) | source.md:100 |
