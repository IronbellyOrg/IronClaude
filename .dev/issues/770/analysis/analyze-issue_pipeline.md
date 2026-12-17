# Code analysis: issue_pipeline — issue #770

## Scope and method

Standard `/sc:analyze` pass, with no `--depth`, following the installed command's Discover → Scan → Evaluate → Recommend → Report flow. This is a static analysis, not an implementation or a live test.

- Primary target: `src/superclaude/cli/issue_pipeline/`.
- Supporting reads: `src/superclaude/cli/issue_watch/{record,launch,cycle}.py`, `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/`, the sweep command and skill, coordinator wake/watch instructions, the status-pipelines design, and the existing live-test record.
- Baseline: `origin/integration` at `55fb2a574963667f42af5b776cb1636d1e9a37cd`.
- The Coordinator checkout is older, at `e20e8cce6d4ed41657556467783f4ffee71f3171`. Current-code findings below come from immutable integration objects read with `git show` and `git grep`, not from assuming that checkout files are current. Large command results were read through their captured output files.
- Codegraph and Augment MCP tools are not exposed in this worker's tool list. The readiness guard found a running codegraph init/index process, so CLI status was deliberately skipped and no graph mutation ran. Dedicated Glob/Grep also failed with `EACCES` spawning ripgrep; source discovery continued with read-only `git ls-tree`, `git grep`, `git log`, `git show`, and Read.

Codegraph: index_state=stale, checked_at=2026-12-04T05:06:08Z; degraded: graph:stale

No dedicated analysis template is included in the issue-protocol template directory; this file follows the analysis command's required report structure. The accuracy check and issue summary use their installed templates.

## Discover: current architecture and change reach

| Surface | Verified role and effect on this issue |
|---|---|
| `src/superclaude/cli/issue_pipeline/cli.py` | Click command registration. Has adoption, per-issue handoff inspection, eligibility, completion and stage verbs, but no project-wide list of unadopted None claims and pending result/stage files. |
| `src/superclaude/cli/issue_watch/record.py` | Existing `dispatch.json` source. `Entry` carries state, issue, approval event, launch directory and attempt-bound launch prompt. `FileStore.load` reads and migrates in memory without writing. |
| `src/superclaude/cli/issue_pipeline/approval_record.py` | Adoption rows are separate from the watcher store and keyed by issue and stage. `adopt_show` reads; `adopt_create` reserves the one start; reserved/uncertain rows cannot be treated as unadopted. |
| `src/superclaude/cli/issue_pipeline/handoff.py` | Durable governed-level handoff records, validator, per-issue `read_all`, progress states and worktree identity. None is not a handoff level. |
| `src/superclaude/cli/issue_pipeline/complete.py` | Coordinator-only completion, closed result-file reader, per-run/per-stage comment markers and guarded Status changes. It does not discover files. |
| `src/superclaude/core/WORKER-CONTRACT.md` | Existing H1–H10 governed handoff pass and the None adoption duties. Completion and Stage progress still incorrectly attribute file discovery to sweep. |
| `docs/designs/issue-watcher-status-pipelines.md` | Defines closed result files, stage files and rename-to-done consumption rules. Its later amendment replaces governed claim-agent launch with coordinator-owned handoff starts. |
| `src/superclaude/cli/sweep/`, `src/superclaude/skills/sc-sweep-protocol/`, `src/superclaude/commands/sweep.md` | Current report collection and instructions contain no `result.md`, `stage.md`, `dispatch.json` or `claimed` matches. Worker-contract classification and JSON export do not implement the requested discovery. |
| `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md` | New coordinator skill exists, but this wake body is explicitly scaffolding; proposed wake-check/state/wake-ack verbs are not built. It is not an implementation of option (c). |
| `tests/issue_pipeline/`, `tests/cli/test_issue_pipeline_registered.py`, `tests/skills/test_worker_contract.py` | Existing unit, registration and instruction-test surfaces. The current registration test only checks the group and plan-hash, not the requested list command. |
| `docs/designs/issue-watcher-live-test.md` | Now exists, but records partial permission observations and watcher launch/replay tests, not the requested full cron-to-completion chain. |

Change reach is one issue-pipeline discovery workflow plus its instructions and tests. The watcher is an existing read-only data source, not a subsystem to redesign; sweep and the scheduled wake remain outside implementation scope. That bounded interpretation supports Medium, rather than charging for all three original options.

## Scan and evaluation

### High — the selected discovery command is still missing

The owner-answer comment of 2026-12-02 chooses option (c) for unadopted level-None claims and newly present `result.md` or `stage.md`. `cli.py` contains no command that enumerates this set across the project. `handoff-show` takes a single issue directory and calls `handoff.read_all`; it neither lists None claims nor inspects result/stage files.

Impact: the coordinator has sources and action rules, but still lacks the requested single discovery read at each wake. This does not mean the whole original issue remains unimplemented: PR #968 already provides the Worktree/Full handoff path.

Recommendation: add one read-only list command to the existing command group. Its exact name, flags and output schema are Not known yet. Feed it the existing watcher state and adoption records, and resolve result/stage files through known issue worktree identities. Do not introduce another claim store or a scheduled wake service.

### Medium — two live contract duties and one design sentence name a reader that does not exist

At the pinned integration revision, `WORKER-CONTRACT.md` Completion and Stage progress both say file discovery comes from `/sc:sweep`; the status-pipelines design makes the same claim under completion. The sweep implementation and its instructions do not read either filename.

Impact: changing only the line number quoted in the owner comment would leave another wrong instruction in effect. That historical line number has moved; update by section and sentence, not by an old line number.

Recommendation: name the new command in the wake pass, Completion, Stage progress and the corresponding design sentence. Preserve the current action order: fresh claim-status first; leftover handling next; stage/complete actions only under the existing eligibility and grant rules. Discovery is data, not authorization to start, send, advance or complete.

### Medium — do not turn a repeated listing into a second start or second completion

`approval_record.adopt_create` refuses an existing reserved or uncertain adoption with uncertain-launch and a started one with already-started. The contract already requires reconciliation rather than another start. The handoff implementation also has exclusive start-intent and revision checks. Completion markers are keyed by approval event and optionally stage.

The status-pipelines design and contract already consume files by renaming `result.md` to `result.done` and `stage.md` to `stage.done`. They expressly use file presence, not file times. The list command must not consume, rename or mark anything itself: a failed subsequent eligibility read or action must leave the pending file visible.

Recommendation: list pending candidates repeatedly until the existing coordinator action consumes them, then omit the done filenames. Treat any valid adoption row, including reserved and uncertain, as an existing reservation. Do not silently reinterpret a malformed adoption as absent. Keep repeated-attempt limitations of the existing issue/stage adoption key visible rather than changing its schema in this issue.

### Medium — derive a None claim from the attempt's evidence, not today's Project value

PR #1121 corrected the source order: the claimed entry's launch_prompt first, then the older launch-prompts.json cache checked against next-steps.md, then the header copy when no prompt exists. A re-arm can leave an older cache, and an early-stopped claim can have no next-steps.md. PR #1069 added launch_prompt to dispatch schema 3; FileStore.load already supports in-memory migration.

Recommendation: reuse the existing prompt vocabulary and source precedence. Unknown or conflicting level/stage evidence must be reported, not guessed and dispatched. Do not assume every claimed entry has reached all claim waves. Do not write a migrated store during this read-only operation.

### Medium — the end-to-end live acceptance criterion remains unproved

The live-test file now exists through PRs #1061, #1092, #1097 and #1116. The normal watcher launch and replay observations are useful, but no record read here ties a cron tick, claimed entry, coordinator adoption, actual Run worker and issue-pipeline complete into the requested one chain.

Recommendation: after implementation and normal test gates, record that chain on an authorized test issue, linking audit and dispatch entries to the Run and Dispatch. Host access and the necessary outward-action grants are prerequisites, not consent supplied by this analysis. The scheduled wake of #757 remains separate; this issue does not implement it.

## Quality, security and performance assessment

- Quality: reuse exists for dispatch validation, in-memory migration, adoption reads and handoff identity. A small discovery helper and one CLI wrapper should suffice; do not copy the dispatch schema or create a competing state machine.
- Security: no vulnerability is established by this static pass. The prospective list must retain existing validation and project boundaries, emit bounded metadata rather than arbitrary file bodies, and never make eligibility or grant decisions from the mere presence of a file. Symlinked, unreadable, malformed or foreign paths must not become actionable issue candidates.
- Performance: no timing benchmark ran. Read local state once per invocation and inspect only project-owned issue locations; avoid recursive host-wide scans, per-candidate network reads in the list, or polling inside it. The existing coordinator performs live checks before acting.
- Compatibility: preserve H1–H10, adoption reservation, uncertain-start recovery, Ready-claim behavior, full-submit rules and completion's closed outcome format. Do not alter watcher launching to implement option (b).

## Metrics and evidence coverage

| Measure | Result |
|---|---|
| PR lookup retry | Succeeded; no HTTP 504 on this retry |
| Returned PRs | 200; requested 200 limit reached, therefore truncated |
| Returned changed-file entries screened | 9,477 |
| PR file arrays at 100 entries | 38; potentially incomplete file lists, so absence from those arrays was not treated as proof of irrelevance |
| Earliest/latest returned merge | 2026-11-25T14:48:05Z / 2026-12-04T04:59:11Z |
| Supplement for capped history | Integration path-scoped git log since 2026-11-24T18:26:24Z, plus substantive commit file lists for PRs #944, #1069, #1107 and #1151 and the four scout commits |
| Requested project-wide discovery verbs found | 0; per-issue handoff-show is not that verb |
| Sweep matches for result.md/stage.md/dispatch.json/claimed | 0 in implementation, skill and command at the pinned revision |
| Tests executed | 0; read-only static pass only |
| Full live acceptance run verified | 0; Not known yet whether an unrecorded host run exists |

Every returned PR title and changed-file path was screened for relevance. Relevant changes were traced into current source; task packages, review artifacts and unrelated model, agent, installer, release and evaluation changes do not themselves implement discovery. Capped arrays and the 200-result cap prevent claiming an exhaustive GitHub inventory. The historical scout log remains available, but was not needed as an HTTP-error fallback because the retry succeeded.

Important substantive changes are recorded in the accuracy-check table. Additional adjacent changes reviewed include #1187/#1123/#1139 (coordinator skeleton constraints, guide loading and result format), #1165/#1134/#1065/#1100 (standing orders, escalation and project boundaries), #1161/#1149/#1125 (full-submit permissions and wording), #1133/#1012 (hand-back and closeout), #1111/#1117/#1145 (ask relay), #1191/#1031/#1015/#1167 (watcher health, cap and approver policy), and #907/#937/#945/#948/#1036/#1119/#1135/#1151/#1178 (sweep collection, contract validation, project scope and export). None adds the missing None/result/stage listing.

## Recommended fix and verification roadmap

1. Define the one list command's inputs and closed output. Keep claim state in dispatch.json and adoption state in the existing approvals directory. Assumption: the command is read-only and returns pending file metadata without consuming files; this follows the selected option and existing rename rules.
2. Implement discovery within issue_pipeline, reusing watcher FileStore.load and existing validation/read helpers. Exclude governed claims from the None-adoption list without disabling existing handoff discovery. Resolve file candidates only within the owning project and do not invent worktree paths from issue numbers.
3. Wire the command into each coordinator wake in the contract and correct both sweep-attribution duties and the design sentence. Keep the newer wake skill's scaffolding explicit rather than building its separate proposed verbs here.
4. Add focused tests for: unadopted None claim; each adoption state; Worktree/Full/Full Submit exclusion from None adoption; early-stopped claim; old-schema in-memory reads without writes; missing/conflicting prompt evidence; unknown dispatch state; new result and stage files; done-file exclusion; two consecutive wakes; disappeared/unreadable/malformed files; project isolation; no subprocess start, GitHub write or rename from listing; registration of the chosen command; contract/design wording.
5. Run the affected unit and instruction tests and the repository regression checks during implementation, then record the authorized live chain. This pass ran none of those checks and makes no claim that they pass.

Estimated effort: 12 hours: 2 hours interface/path resolution, 4 hours implementation, 3 hours tests, 1 hour instruction alignment, 2 hours live evidence. Assumption: normal authorized host access is available for the final check; waiting for that access is not included. Re-score if scope expands to a new scheduler, sweep subsystem, adoption migration or another subsystem.
