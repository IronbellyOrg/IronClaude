```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.77
citations_total: 110
citations_revalidated: 110
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflection report (pre-execution): Sweep Engine workspace plan against its spec

Spec: `.dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md`. Run folder: `.dev/reflect/pre-brainstormMerged-20261220190430/`.

## In plain words

Background: This is a pre-implementation review of a six-task plan that makes the Sweep Engine find every project under the workspace and report a scan of a non-project folder as degraded. Two independent read-only reviewers and an adversarial debate checked the plan against its spec and the real code.
What each answer does: The review verdict is FAIL because two findings are graded Blocking: the plan's cron block would drop the owner-gated `--module sweep` limit (M13), and its clone acceptance check cannot produce its evidence under the environment it names (M14). Repairing both and re-reviewing turns the verdict to PASS; if a person re-grades both Medium, the verdict is PASS at once. Eight further findings are Medium and four are Notes.
Risks: Both Blocking grades were ruled by the orchestrator on 1-1 splits of the debate advocates (Decision clause), and the claim in M14 holds only when the implementer's shell has no Orca identity and no valid Run ledger (not confirmed).

## Verdict

FAIL (2 Blocking, 8 Medium, 4 Note; 2 reviewer findings dropped as false). Merge method: adversarial, base variant `reviewer-1-card` (combined score 0.8492 against 0.7542, validated by `validate_scoring.py`). Convergence score 1.0 over 18 debated points; convergence status BLOCKED_BY_INVARIANTS, so `return_contract.status` is partial. The merged findings, with corrected citations, calibrated confidence and grade reasons, are in `.dev/reflect/pre-brainstormMerged-20261220190430/adversarial/merged-verdict.yaml`.

## Findings

Grades follow the review severity rule (Blocking only when correcting the text changes a named decision, required behaviour or acceptance check, a required deliverable is absent in substance, or safety is at stake).

| Id | Grade | Finding and fix | Source |
|---|---|---|---|
| M13 | Blocking (Decision) | Task 6 writes the `cron-workspace` block "in the same shape as the stage-two line" with no `--module sweep`; the spec replaces only `--root` and the live template keeps `--module sweep` as an owner-gated limit (`/usr/local/bin/aidev-startup:184-185,228`), so the documented line would turn on the change watcher. Fix: the block and the handoff keep `--module sweep` and name the stage-one limit as the owner's to lift. | probe INV-006 |
| M14 | Blocking (Decision) | Task 5's A2 clone check runs under a temporary HOME and XDG_STATE_HOME with no Run ledger; without an inherited ledger or Orca identity the real sweep raises `BindingError` before any report (`ledger.py:414-438`, `commands.py:569-579`), so the check cannot make the evidence it names. Fix: state the environment (a valid ledger file or Orca identity, `--module sweep`, a pinned or absent Orca command) and the accepted outcome. | probe INV-015 |
| M1 | Medium | Spec A5 (`--root` on an empty folder gives `degraded` with `scope_unknown`, `source.md:123`) has no command-level check; a command-level check needs the ledger precondition of M14. | reviewer-1 F1, reviewer-2 F1 |
| M2 | Medium | `ExcludeUnreadable` (Task 2) has no status, stderr line or exit code in Tasks 4 and 5. | reviewer-1 F2 |
| M3 | Medium | Spec A7's "the tick never scans it" is not checked at tick level in Task 4 or Task 5. | reviewer-2 F2 |
| M4 | Medium | "Log when a project scan starts" cannot be known before `run_tick` returns `ran`; tie the line to a `ran` result. | reviewer-1 F3 |
| M9 | Medium | Task 5's `--workspace` CLI tests run through the real `orca_runner` and the real `~/.aidev/engine-exclude`; inject both. | debate |
| M10 | Medium | The ordering rule does not name a record whose `last_complete_scan_at` is `None` (a raw sort of `None` and text raises `TypeError`). | probe INV-002 |
| M11 | Medium | The A2 run sets neither `--module sweep` nor a pinned Orca command, so on a host with Orca it can scan real repositories and run `asks` and `coord_watch`. | probe INV-011 |
| M12 | Medium | Constraint line 24 says `asks` and `coord_watch` retry next cycle; one deadline of at most 105 s cuts them every cycle for a long sweep. | probe INV-013 |
| M5 | Note | Plan Constraints say the Orca reply shape was never observed; `accuracy-check.md:19` records `result.repos[]` with `path` and `kind`. | reviewer-1 F4, reviewer-2 F3 |
| M6 | Note | The coverage matrix has no row for spec lines 67 and 105. | reviewer-2 F4 |
| M7 | Note | Task 2 depends on Task 1 without using it. | reviewer-1 F5 |
| M8 | Note | Task 3's note on the call-site inventory is imprecise (the working-folder test covers every engine file). | reviewer-1 F7 |

Dropped as false by the debate and the validator: reviewer-1 F6 (the "Start state: none" wording is the gate's mandated opt-out) and reviewer-1 F8 (`./artifacts/` is package-relative and staged). Card defects: reviewer-1 cites spec lines about 32 too high and `worker.py:388-395` for `plan_tick` (corrected in the merged findings); reviewer-2 self-reported "OpenAI ChatGPT" against its pin `claude-haiku-5-5` (`identity_mismatch_suspected: true`).

**Validator qualification on M14 and M1.** `commands.py:569-571` has a second route: with `ORCA_AGENT_SESSION_ID` or `ORCA_TERMINAL_HANDLE` set and a successful run binding, no ledger is needed. The claim holds only when the shell has no Orca identity.

## Inferred requirements (Pass 2)

Pass 1 found 0 labelled requirement IDs (the spec names its tests A1 to A9, which the ID pattern does not match); Pass 2 inferred 35 quote-pinned rows. `coverage_pct_union` is 0.8857 and `S_dev_density` is 0.1143. Unmapped by wording: INF-002, INF-013, INF-025; INF-023 is the spec's own owner-gated deferral.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | It must not import `sweep` or `asks` | `source.md:38` | containment, task 2 |
| INF-002 | add `--workspace DIR`, exclusive with `--root`. `--root` behaves as today. | `source.md:39` | none |
| INF-003 | A fan-out controller that calls the existing `run_tick(root, ...)` once per root. Each root keeps its own lock, state and worker. | `source.md:40` | containment, task 4 |
| INF-004 | reason `scope_unknown` when `ctx.scope is None or not ctx.scope.known` | `source.md:41` | containment, task 1 |
| INF-005 | Replace `--root ${HOME}/.aidev/engine-root` with `--workspace ${HOME}/workspaces` | `source.md:45` | containment, task 2 |
| INF-006 | A folder-scan candidate is a direct child of the workspace, not starting with `.`, whose `.git` is a real directory | `source.md:54` | containment, task 2 |
| INF-007 | Any candidate, from any source, is ready when `.git/HEAD` resolves | `source.md:55` | containment, task 2 |
| INF-008 | Linked worktrees have a `.git` file and are excluded | `source.md:56` | containment, task 2 |
| INF-009 | the sources are one tuple, `SOURCES = (orca_repos, folder_checkouts)` | `source.md:63` | containment, task 2 |
| INF-010 | `orca_repos` calls `engine/orca.py:orca_runner(["repo", "list", "--json"])` and keeps the entries whose `kind` is `git`. | `source.md:64` | containment, task 3 |
| INF-011 | its repo paths are added to the candidate list, and duplicates collapse by resolved path. | `source.md:65` | containment, task 2 |
| INF-012 | When Orca fails or is slow, the folder scan alone is used, and one log line is written when this state changes. | `source.md:66` | containment, task 4 |
| INF-013 | The readiness test above applies to every candidate, whatever its source | `source.md:68` | none |
| INF-014 | It creates no state folder, no lock and no report. | `source.md:79` | containment, task 4 |
| INF-015 | A missing or symlinked `~/workspaces` prints `no_workspace` and exits 0 | `source.md:79` | containment, task 5 |
| INF-016 | the command logs a line only when the discovered set changes, when a scan starts, or once an hour | `source.md:82` | containment, task 4 |
| INF-017 | A second cron invocation that starts while the first still runs is safe, because the per-root lock skips any project already running. | `source.md:88` | containment, task 4 |
| INF-018 | Order by `last_complete_scan_at` ascending, absent first | `source.md:90` | containment, task 4 |
| INF-019 | Per project `term_after_s = min(100, remaining - 35)` | `source.md:91` | containment, task 4 |
| INF-020 | At most two 100 s scans fit in the 210 s usable | `source.md:92` | containment, task 4 |
| INF-021 | A busy root returns `skipped_overlap` at once | `source.md:93` | containment, task 4 |
| INF-022 | Discovery passes the resolved `~/workspaces/<name>`, the same key as a manual `--root` run. | `source.md:98` | containment, task 2 |
| INF-023 | Fix: append `.dev/sweeps/` once to `<root>/.git/info/exclude`. | `source.md:103` | none |
| INF-024 | v1 scans them unless they are listed in the exclude file `~/.aidev/engine-exclude` | `source.md:104` | containment, task 2 |
| INF-025 | The boot-time check in Rollout order step 2 prevents this for an image whose IronClaude is older than the template. | `source.md:106` | none |
| INF-026 | IronClaude first (`--root` unchanged, so the old cron line keeps working). | `source.md:111` | containment, task 6 |
| INF-027 | writes the new `--workspace` line only when the help lists `--workspace` | `source.md:114` | containment, task 6 |
| INF-028 | Empty `HOME`, empty `~/workspaces`: exit 0, `no_project`, empty stderr, engine state folder unchanged. | `source.md:119` | containment, task 5 |
| INF-029 | the next tick scans it | `source.md:120` | containment, task 4 |
| INF-030 | During the clone, before HEAD resolves, no state folder exists for it. | `source.md:121` | containment, task 5 |
| INF-031 | One project forced to sleep 100 s: a second is still scanned in the same tick; a third waits for the next. | `source.md:122` | containment, task 4 |
| INF-032 | `--root` on an empty folder gives `degraded` with `scope_unknown`. | `source.md:123` | containment, task 1 |
| INF-033 | `discover` does not return it and the tick never scans it; with the file absent, every ready checkout is returned. | `source.md:127` | containment, task 2 |
| INF-034 | a path found by both sources appears once; when the Orca call fails, `discover` still returns the folder-scan results. | `source.md:128` | containment, task 3 |
| INF-035 | the `aidev02-engine-tick` block writes today's `--root ${HOME}/.aidev/engine-root` line | `source.md:129` | containment, task 6 |

No inferred row was dropped by the evidence validator.

## Dropped citation

M5, `tests/worktree_cleanup/fixtures/README.md:20-22`: the lines call the `orca repo list` shape unverified for another feature and do not support M5's provenance statement; the finding stands on `accuracy-check.md:19`. This forces `status: partial`.

## Telemetry notes

- Tier 2 forced by the table-wide `coverage_degraded: parsed-sparse` pre-filter; rule 4 (three domains) and rule 6 (calibrated C 0.77 below 0.85) also fire.
- Panel engine: template `@wonsol` resolved two reviewers (sonnet, haiku) with `--env anthropic-only`; a third slot had no model after exclusion (`panel_shortfall`), so `t2_model_class_diversity` is degraded; `t2_vendor_diversity` is single.
- Executor class unresolved (`executor_class_source: unknown`, `executor_class_resolved: false`): the anti-self-confirmation guarantee is weakened.
- `judge_identity: unknown`, `judge_class_collision: unknown` (the adversarial contract names no judge).
- The adversarial Round 2 and the resolution round used fresh local advocate agents because a launch guard blocked messages to the Round 1 advocates (`fallback_mode: true`).
- Reviewer isolation was off (`reviewer_isolation: disabled`); reviewers read the live worktree.
- Memory: the gitignored `last-pass` file was written; the tracked `docs/memory/reflect/deviation-patterns-issue-1561.md` was not written, so this run adds no unrelated tracked file to the issue's change.

## Findings block

```findings-v2
{"id":"M13","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 6 writes the cron-workspace block in the same shape as the stage-two line (no --module sweep) and a handoff without it, while the spec replaces only --root and the live template keeps --module sweep as an owner-gated limit.","refs":["A9"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":121,"line_end":122},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/source.md","line_start":45,"line_end":45}]}
{"id":"M14","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 5's A2 clone check runs under a temporary HOME and XDG_STATE_HOME with no Run ledger, so the real sweep can fail before any report and the check cannot produce the evidence it names.","refs":["A2"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":112,"line_end":112},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/source.md","line_start":120,"line_end":120}]}
{"id":"M1","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Spec A5 (--root on an empty folder gives degraded with scope_unknown) has no command-level check in the plan; only module output and the token check are tested.","refs":["A5"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":33,"line_end":37},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/source.md","line_start":123,"line_end":123}]}
{"id":"M2","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 2 makes discover raise ExcludeUnreadable but Tasks 4 and 5 define no status, stderr line or exit code for it.","refs":["A7"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":50,"line_end":50},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/source.md","line_start":104,"line_end":104}]}
{"id":"M3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Spec A7 requires that the tick never scans an excluded checkout; the plan checks only discover results and no Task 4 or Task 5 criterion runs a tick with an excluded checkout.","refs":["A7"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":72,"line_end":72},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/source.md","line_start":127,"line_end":127}]}
{"id":"M4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The quiet-log rule logs when a project scan starts, but the controller learns a scan ran only when run_tick returns ran; a literal reading logs a line per project per minute.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":91,"line_end":91},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/source.md","line_start":82,"line_end":82}]}
{"id":"M9","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 5 CLI tests run --workspace through the default discover with the real orca_runner and the real exclude file; only Task 3 forbids the real runner.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":110,"line_end":110}]}
{"id":"M10","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The ordering rule puts an absent record first but does not name a record whose last_complete_scan_at is None; a raw sort of None and text raises TypeError before any scan.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":88,"line_end":88}]}
{"id":"M11","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The A2 manual clone run sets neither --module sweep nor a pinned Orca command, so on a host with Orca it can scan real repositories and run asks and coord_watch.","refs":["A2"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":112,"line_end":112}]}
{"id":"M12","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Constraint line 24 says asks and coord_watch are interrupted for that cycle and retry next cycle, but one worker deadline of at most 105 s covers all three modules, so for a long sweep they are cut every cycle.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":24,"line_end":24}]}
{"id":"M5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Plan Constraints say the Orca reply shape was never observed; accuracy-check.md records a live reply with result.repos[] rows carrying path and kind.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":25,"line_end":25}]}
{"id":"M6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The reflect coverage matrix has no row for spec lines 67 and 105.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/source.md","line_start":67,"line_end":67}]}
{"id":"M7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 2 lists Depends on: Task 1 but uses nothing from Task 1.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":43,"line_end":43}]}
{"id":"M8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Plan Task 3 says the inventory scans only engine/orca.py among engine files; the working-folder test globs every engine file and applies to the new files.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md","line_start":75,"line_end":75}]}
```
