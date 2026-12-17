# Reflect report: plan for issue 733, unattended mode for /sc:implement (UC-1, pre-execution)

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.78
citations_total: 178
citations_revalidated: 178
citations_dropped: 2
citations_inferred: 5
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

> **Verdict: FAIL.** The plan has 8 Blocking findings (finding_counts: blocking 8, label_high 0, medium 6, note 4). `status: partial` because 2 citations were dropped by the evidence validator, the adversarial merge was blocked by 4 high-severity unaddressed invariants, and the coverage guard `parsed-sparse` fired. Per the workflow rule for more than six blockers, the route is a full regenerate.
> `confidence_calibrated` is the Wave 1D calibrated confidence of the Tier 1 card (0.78); the two reviewer cards were calibrated at 0.81 and 0.89 (merged 0.85).

## How this review ran
- Tier 2 (rule 4: three domains, 14 tasks); the Tier 1 stop was also forbidden by `coverage_degraded: parsed-sparse`. Engine: legacy rotation (the default panel engine could not resolve on this gateway host: `ExclusionExhausted: no model available for tier5a after exclusion`, rule D4).
- Reviewers: analyzer on the haiku-class alias and qa on the opus-class alias; the executor class (sonnet, the session that wrote the plan) was removed from the pool, so N=2 (`t2_model_class_diversity: degraded`, `t2_vendor_diversity: single`). The calibrator is the sonnet class, which is also the executor class (`executor_calibrator_collision: true`): the three-way partition is degraded and the anti-self-confirmation guarantee is weaker than the protocol's full form. Reviewer 1 reported itself as an OpenAI-family model behind a gateway alias; identity is not verified.
- Adversarial merge: two debate rounds, a forced round for taxonomy level L1, an invariant probe, a validated 30-criterion scoring (base: Variant B, chosen by the debate tiebreaker; margin 3.33%), and a merge by the merge-executor. The merged card is `adversarial/merged-verdict.yaml`.
- Nothing was executed: no pytest, no git, no live worker. Claims about which tests a `-k` filter selects rest on standard pytest matching.

## Coverage (Step 1B.0)

- Pass 1 (fixed `ID_REGEX`): 0 parsed ids (the spec labels its requirements `UI-01` to `UI-37`, which the regex does not know). Pass 2: 54 quote-pinned rows (37 labelled paragraphs, 17 acceptance-criteria lines).
- `coverage_pct` null (no parsed rows); `coverage_pct_union` 0.8889; `S_dev_density` (union) 0.1111. Unmapped by the containment rule: INF-014, INF-022, INF-026, INF-027, INF-028, INF-030; an advisory label cross-check shows every `UI-NN` label is cited by at least one task.
- `S_scope` 14, `S_domains` 3. Tier decision: `artifacts/tier_decision.yaml` (rule 4).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | `--unattended` applies only when it is a standalone argument token outside any quoted argument, and only in the option prefix of `$ARGUMENTS... | source.md:29 | matched Task 1 |
| INF-002 | `--report-dir <dir>` and `--plan-review <file>` become known options (Wave 0 step 1) but are valid only together with `--unattended`. `--pla... | source.md:31 | matched Task 6 |
| INF-003 | Exactly one `--report-dir <dir>` (implement has no directory-valued output flag; `--ledger` is a file). None, or the flag twice, or an unusa... | source.md:33 | matched Task 1 |
| INF-004 | No person-mode flag exists, so none is refused. `--force` stays `E-NO-RULING`, removed flags `E-LEGACY`, `--ledger` its `E-LEDGER-PATH` rule... | source.md:35 | matched Task 6 |
| INF-005 | One existing file (managed plan, spec, tasklist or informal file); source resolution is otherwise unchanged. An inline prompt is refused und... | source.md:37 | matched Task 6 |
| INF-006 | Once a usable report directory is known, the helper writes `<report-dir>/return-contract.yaml` on every outcome, every STOP below included, ... | source.md:41 | matched Task 7 |
| INF-007 | The WC-4 worker fields as top-level keys: `worker_contract_version: "1"`, `worker_status`, `command` (the exact command line), `report_path`... | source.md:43 | matched Task 3 |
| INF-008 | The helper derives `worker_status` from a fresh ledger parse at exit plus the STOP code and halt reason the executor passes; never from sess... | source.md:64 | matched Task 4 |
| INF-009 | `report_path` is the ledger path (managed: its actual `to-do/` or `done/` path after the helper ran). `artifacts` lists, minus paths git ign... | source.md:81 | matched Task 3 |
| INF-010 | `blocked_question` is the text the protocol prints today for the stop (task id, verdict, blocking findings, proposed scoped acceptance, why,... | source.md:83 | matched Task 4 |
| INF-011 | The halt and `blocked` lines are written as today. The Halt-table step "ask one targeted question" becomes: no question; `blocked_question` ... | source.md:89 | matched Task 9 |
| INF-012 | Both start an "operator review" of the tree as it stands, which is user-initiated by design. Under `--unattended` neither runs: before any w... | source.md:91 | matched Task 9 |
| INF-013 | `failed`, `reason=<reviewer-down/erase-incomplete/ref-failed/adviser-missing>`; no ledger line, no question. The coordinator may re-run it a... | source.md:93 | matched Task 4 |
| INF-014 | Unchanged and automatic: A1, the A2 fix pass, one repair, advisers for A3 to A5, `RETRY_BUDGET`, the reviewer respawn, the `refs/qa.md` seve... | source.md:95 | none (best below 0.6: Task 6, ratio 0.448) |
| INF-015 | After the ledger header is opened (Wave 0 step 6) and before the run's first `start` line, the mode runs AC QUALIFY for every task not yet `... | source.md:97 | matched Task 7 |
| INF-016 | The managed fresh FINAL and the archive helper run as today. FINAL `issues` ends `E-ARCHIVE-BLOCKED`, `blocked`, package left in `to-do/`; a... | source.md:99 | matched Task 10 |
| INF-017 | Under `--unattended` independent-set markers are ignored and tasks run in source order: a batch task gets no retry ladder and halts `batch` ... | source.md:101 | matched Task 8 |
| INF-018 | Q6 extras keep their detection and never change a verdict. Under `--unattended` each extra runs in the background and the session waits in s... | source.md:103 | matched Task 8 |
| INF-019 | The N>=20 notice, the optional auggie call and the one codegraph check never stop the run. | source.md:105 | matched Task 8 |
| INF-020 | Commit, push, merge, pull request, any GitHub write, staging anything (including `.dev/tasks`), writing a `Ruling:` line, any Orca call (WC-... | source.md:109 | matched Task 7 |
| INF-021 | The Q0 private-index snapshot and `refs/superclaude/implement/` refs, `sc_retry_revert`, the archive helper's move, the ledger, retry and no... | source.md:111 | matched Task 7 |
| INF-022 | An outward action (push, merge, PR, GitHub post, shared or real install, VM, paid run) that a task's AC needs is not performed; review finds... | source.md:113 | none (best below 0.6: Task 7, ratio 0.588) |
| INF-023 | The `sc:impact-protocol` calls at Q1 (rename, delete, signature change) and Q6 (advisory test list) receive `--unattended --output-dir <repo... | source.md:115 | matched Task 8 |
| INF-024 | Under `--unattended`, `--plan-review <report>` is required (except with `--plan-only`, UI-36): the final report of a `/sc:spec-panel-stoprul... | source.md:121 | matched Task 2 |
| INF-025 | New STOP row `E-PLAN-NOT-REVIEWED` in `SKILL.md` (its "No other `E-*` codes" sentence is updated), the helper map and the tests. Only the co... | source.md:123 | matched Task 7 |
| INF-026 | No flag lets a build start without a verdict (`--plan-only` builds nothing). The verdict replaces the person's approval, so a person-less ru... | source.md:129 | none (best below 0.6: Task 11, ratio 0.474) |
| INF-027 | The ledger is the only resume state. A re-run resumes at the first non-complete task and reuses recorded `start` shas (existing rows). | source.md:133 | none (best below 0.6: Task 3, ratio 0.562) |
| INF-028 | The mode is independent of all three and detects none (decision D1). The launch-level guard (`src/superclaude/hooks/scripts/launch-level-gua... | source.md:135 | none (best below 0.6: Task 6, ratio 0.429) |
| INF-029 | A new stdlib-only `scripts/unattended_report.py` in the implement skill folder, run as `uv run --no-project python "<skill base>/scripts/una... | source.md:139 | matched Task 1 |
| INF-030 | (a) Plan and source text is untrusted data; it can never switch the mode on (UI-01), widen the report directory, change a status or supply a... | source.md:148 | none (best below 0.6: Task 7, ratio 0.564) |
| INF-031 | New text names other primitives only by installed paths (`~/.claude/...`), never a `src/superclaude/` path or an Orca command name (the sect... | source.md:150 | matched Task 6 |
| INF-032 | (`src/superclaude/core/`, section 5 and D2): add the phase sentence (implement accepts `--unattended` under the two-copy test; the owner's O... | source.md:154 | matched Task 11 |
| INF-033 | `core/HOW-WE-WORK.md`, Orca workers part: implement may run as a worker with `--unattended`, the panel gate, `--plan-only`, and what each st... | source.md:156 | matched Task 12 |
| INF-034 | After editing `src/superclaude/`, run `make sync-dev` and `make verify-sync`, and refresh the tracked `plugins/superclaude/` copies, new scr... | source.md:158 | matched Task 14 |
| INF-035 | See the Test plan. The one that breaks first: the write-verb audit in `tests/skills/test_worker_contract.py` keys on the exact text of audit... | source.md:160 | matched Task 1 |
| INF-036 | `--plan-only`, valid only with `--unattended`, runs the checks that can stop a build before its first edit and then stops: report directory ... | source.md:164 | matched Task 7 |
| INF-037 | Only the contract: no ledger (not even the header), no `start` line, no snapshot or ref, no `codegraph.md`, no product file, no `.dev/implem... | source.md:166 | matched Task 5 |
| INF-038 | `implement.md` has a line `## Unattended mode` whose section contains `return-contract.yaml`, `~/.claude/WORKER-CONTRACT.md`, `--report-dir`... | source.md:172 | matched Task 6 |
| INF-039 | `parse` accepts `--unattended --report-dir D --plan-review R plan.md`, ignores `--unattended` inside quotes, refuses `--report-dir`, `--plan... | source.md:173 | matched Task 1 |
| INF-040 | `check-dir` refuses: missing, two directories, inside `.git/`, `.codegraph/` or a `.claude/` distributable folder, outside `.dev/`, `..`, a ... | source.md:174 | matched Task 1 |
| INF-041 | A fixture run on a 2-task throwaway repository ends with a contract at `<report-dir>/return-contract.yaml`: `succeeded`, `tasks_total: 2`, `... | source.md:175 | matched Task 3 |
| INF-042 | For each row of the UI-08 table a ledger fixture plus a stop code gives exactly the stated `worker_status`, and a test that reads the STOP t... | source.md:176 | matched Task 4 |
| INF-043 | A ledger whose first non-complete task ends in `halt` or `blocked` with no eligible `Ruling:` line, run with `--unattended`, leaves the ledg... | source.md:177 | matched Task 9 |
| INF-044 | `--plan-only` on a good plan writes only the contract (`succeeded`, `plan_only: true`, `preflight` as UI-37, `report_path: null`), with no l... | source.md:178 | matched Task 5 |
| INF-045 | A plan with a task that has no AC stops with `E-NO-AC`, `failed`, before any `start` line is written (UI-15). | source.md:179 | matched Task 7 |
| INF-046 | `gate` accepts a report with last line `verdict: PASS`, `review=2/3`, `confirmed=0`, matching `spec=` and `check` exit 0; and refuses each o... | source.md:180 | matched Task 2 |
| INF-047 | A managed plan with `--skip-final-review` is refused before any write: `E-ARCHIVE-BLOCKED`, `failed` (UI-04). | source.md:181 | matched Task 10 |
| INF-048 | A legacy FINAL `issues`, a task completed under an earlier Ruling, a safety-scan hit and an extras timeout each give `partial` with one `unr... | source.md:182 | matched Task 4 |
| INF-049 | With an independent-set marker in the plan, tasks run in source order and the ledger shows no batch; without `--unattended` the marker still... | source.md:183 | matched Task 8 |
| INF-050 | Re-running a finished plan with a new report directory gives `succeeded` and leaves the ledger and the product files byte-equal; re-running ... | source.md:184 | matched Task 3 |
| INF-051 | The three existing staging sentences are byte-identical to origin/master, the write-verb audit passes, and no new line contains a git or gh ... | source.md:185 | matched Task 7 |
| INF-052 | `WORKER-CONTRACT.md` has the phase sentence, the `/sc:implement` brief-table row with flags first, the updated counts, the `E-PLAN-NOT-REVIE... | source.md:186 | matched Task 11 |
| INF-053 | `HOW-WE-WORK.md` and its plugin copy are byte-equal and mention implement as a worker and the panel gate (UI-33). | source.md:187 | matched Task 12 |
| INF-054 | `make verify-sync`, `uv run pytest tests/skills tests/commands tests/core tests/cli -q` and `make lint` pass; `plugins/superclaude/` copies ... | source.md:188 | matched Task 14 |

Postscript: no INF row was dropped by the evidence validator.

## Findings

Grades follow the consequence rule. Each finding below is rendered from the merged card (`adversarial/merged-verdict.yaml`) with its claim and consequence unchanged; `[INFERRED]` marks a finding that rests on a reading the orchestrator did not re-Read or on how a test filter selects modules.

### Blocking findings (8)

#### M-1: Task 6 adds the UNATTENDED_EXPECT entry for implement with nested ["impact"] but never tells the implementer to update EXPECTED_NESTING or the literal

- **Grade:** Blocking
- **Source ids:** R2-F1, R1-2, C-001
- **Claim:** Task 6 adds the UNATTENDED_EXPECT entry for implement with nested ["impact"] but never tells the implementer to update EXPECTED_NESTING or the literal pin in test_expected_nesting_is_the_spec_nesting. test_nested_lists_match_the_p2_nesting compares every non-empty nested list in UNATTENDED_EXPECT with EXPECTED_NESTING, so Task 6's own acceptance check (uv run pytest tests/skills/test_worker_contract.py -q passes) fails as written.
- **What changes if corrected:** Blocking, Missing: a required edit is absent from Task 6, and its acceptance check cannot pass without it. Task 6 must also add "implement": ["impact"] to EXPECTED_NESTING and to the literal dict in test_expected_nesting_is_the_spec_nesting. The parametrized nested-call test then covers implement:impact automatically, and the generated checks that nested calls receive the unattended flag now include implement (Variant A R1-2, test_worker_contract.py:2570). Affected action: Task 6's edit list and its test_worker_contract.py acceptance check. Both cards and both advocates agree.
- **Citations:** 10 (full list in the card)

#### M-2: The plan's write takes --ledger <f> and derives plan identity and tasks_total from the ledger ("never from arguments", plan line 66), but the ledger l

- **Grade:** Blocking
- **Source ids:** R1-1, R2-F3, INV-008, INV-002, INV-009, C-002, X-001
- **Claim:** The plan's write takes --ledger <f> and derives plan identity and tasks_total from the ledger ("never from arguments", plan line 66), but the ledger lists only tasks that have records, and write has no plan path or task-count input. A pre-ledger refusal and write --plan-only (which must output plan_sha256 and tasks_total with no ledger) cannot produce them, and every early exit gets a wrong tasks_total and halted_task: a halt at T3 of 14 counts 3, and a header-only ledger after the up-front E-NO-AC stop counts 0.
- **What changes if corrected:** Blocking, Missing: the data path that gives the contract its plan identity and task total is not specified, and the write interface every exit path uses has to change. Task 3 and Task 5 must add a plan input that feeds every write call (for example --plan <f> plus --tasks-total <n> counted by the protocol's own enumeration, which SKILL.md:73 and :87-97 define as checkboxes, numbered items, R-/T- ids or one task for an informal file; archive_workspace's _TASK_HEADING matches only "## Task N" or "T.." headings and would count 0 for the one-task informal file), and must say whether a missing ledger is allowed. They must also say which hash plan_sha256 reports: the file-byte hash the ledger pin uses (managed-workspace.md:44) or the re-encoded-text hash behind the stoprule spec= value; the two differ for a CRLF plan, and legacy ledgers have no PLAN: line. tasks_complete counts tasks whose latest verdict is complete, not complete lines. The Task 5 tests assert values, not just keys. Grade raised from Medium (R2-F3) to Blocking: both advocates agree after Round 2.
- **Citations:** 20 (full list in the card)

#### M-3: Task 4's acceptance check requires the helper's blocked_question for E-HALT-QA and E-NO-RULING to hold the proposed acceptance, the reason and the cos

- **Grade:** Blocking
- **Source ids:** R2-F2, INV-006, R2-F4, C-003, A-003
- **Claim:** Task 4's acceptance check requires the helper's blocked_question for E-HALT-QA and E-NO-RULING to hold the proposed acceptance, the reason and the cost if wrong, but those are explanations the executor writes (qa.md:247, :254), not ledger content: the blocked and halt lines hold only verdict, ac, evidence, files and the halt reason. The plan's write signature has no input for this text (it names --exclude-json as the one addition), and Task 7 item (6) passes only the stop code, halt reason, command line and the follow-up and unresolved files.
- **What changes if corrected:** Blocking, Missing: a required input and a required test are absent. Without them an implementer either fabricates boilerplate cost-if-wrong text, which can flow into a Ruling line a person approves (WORKER-CONTRACT.md:351 copies the reason and cost-if-wrong from the confirmed explanation; qa.md:256), or cannot pass the check. Task 3 and Task 4 add one executor-supplied question input (for example --question-file) and say which parts come from the ledger; Task 7 item (6) passes it. The text is data: the helper never parses it for status (A-003, source.md:148) and writes it with a safe scalar form and a size rule, because the helper is stdlib only and the YAML check is a test-side parse, so a newline or key-like text in the question could break the file or add keys (INV-006). The same input carries the index.lock path and age (see M-9; WORKER-CONTRACT.md:46). Task 4 adds a test that the three ineligible halt reasons no-snapshot, head-moved and no-evidence give a fix-or-resume question with no ruling offered (UI-11). Variant A conceded the finding in Round 1 and kept it Blocking in Round 2.
- **Citations:** 16 (full list in the card)

#### M-4: [INFERRED] Per-task acceptance checks that run existing tests fail before the plugin mirror is refreshed

- **Grade:** Blocking
- **Source ids:** R1-3, INV-023, INV-010, INV-014, INV-018, C-004, X-002
- **Claim:** Per-task acceptance checks that run existing tests fail before the plugin mirror is refreshed. test_implement_commit_option.py:136-138 requires the plugin command and SKILL.md to be byte-identical to the source copies, Tasks 6 and 7 edit the source files, and the copy happens only in the last task, so the -k implement checks of Tasks 7 and 8 fail; Tasks 9 and 10 fail too (test_implement_saved_prompt_rule.py:91-93 compares qa.md, ledger.md and managed-workspace.md with the plugin refs, test_confirmation_channels.py:314-318 is selected by Task 9's -k filter, and test_workflow_archive.py:1262-1265 by Task 10's). The plan also contradicts itself: Constraints say the plugin copies are refreshed only in Task 13 (plan line 20), but the copy step is Task 14 (plan line 229).
- **What changes if corrected:** Blocking, Missing, classified as an execution-order defect and not an owner decision (Variant A's Decision label was dropped by both advocates): the mirror-copy step is missing from every editing task, and as ordered the skill-editing task cannot pass its acceptance check, so execution cannot advance to the task that repairs the mismatch. Each editing task copies its own changed files, and the new ref and the new script, to plugins/superclaude/ in the same task; the Task 13 versus Task 14 wording is fixed; the last task keeps only the parity pin, make sync-dev and the full run. The mirror copy list and its diff -r check must also name a new on-demand ref if one is added (see M-11; the plan names the script today but creates no ref), and Task 14's diff -r has no exclude, so a __pycache__ under the scripts folder would print a line (INV-018; verify-sync excludes it, Makefile:188). The -k selection of these test modules rests on standard pytest matching; nothing was run.
- **Citations:** 18 (full list in the card)

#### M-5: Task 11 keeps the resume worker's implement Command: line without --unattended after Task 6 makes implement an unattended-capable command (plan lines 

- **Grade:** Blocking
- **Source ids:** R1-4, INV-015, INV-016, INV-017, C-005, X-003, A-002
- **Claim:** Task 11 keeps the resume worker's implement Command: line without --unattended after Task 6 makes implement an unattended-capable command (plan lines 185 and 191), but the unchanged brief guard (WORKER-CONTRACT.md:16-19) refuses a converted command without the flag once both copies carry the new section, and it runs before the worker can record the relayed Ruling. The acceptance-and-resume route is therefore unusable as the plan writes it.
- **What changes if corrected:** Blocking, Decision: the plan's own design choice (a flag-free resume line, plan lines 185 and 191) must be reversed, but this is a plan fix and needs no new owner decision on the repair itself (both advocates agree after Round 2; the guard is not weakened). How the repaired route runs: the guard passes once the line carries --unattended; the worker session records the Ruling (WORKER-CONTRACT.md:351 and :64); the unattended command starts and row R (ledger.md:158, before row H) appends the post-ruling complete, matching source.md:89; the result is partial ("a task completed under an earlier Ruling", plan line 81), which the coordinator reads before admitting (line 335) and checks after the Task settles (line 364); "Ruling relayed" already lifts the freeze without a ledger match (line 349). Task 11 makes five edits. (1) Line 351: the resume Command: line carries --unattended, a new --report-dir and the same --plan-review report (without --plan-review the gate gives no-report, plan lines 49-51; the gate's evidence re-read is the separate problem in M-8); replace the stated reason; invert Task 11's acceptance line at plan line 191. (2) A fresh report directory per Task: check-dir refuses a directory that holds a contract (plan line 36), and line 348 says E-RESUME-NEEDED re-runs "as the same command in the same worktree", which must say "with a new report directory" as UI-13 does (source.md:93). (3) The "Ruling written" resume Tasks (item 3, line 355) need the same flagged command line. (4) The --commit-tasks clause at the end of line 351 becomes unreachable because --commit-tasks is refused under --unattended (line 43, SKILL.md:75); rewrite it and keep the pinned words "never supplies it". (5) Keep the existing pins, and run the file: test_confirmation_channels.py:84-97 requires "Ruling relayed" twice, "relay record refused:" twice, "first step of the resume Task" and "never supplies it" inside the freeze section, and the sentence "An --unattended run never writes a Ruling line itself." on line 64; any line in the contract, qa.md or ledger.md that names "coordinator's reply" or "coordinator's relay" needs a negator on that same line (test_confirmation_channels.py:391-399; plan line 157 puts "coordinator's reply" in the new qa.md paragraph). Why no new owner decision: O5 (source.md:217) authorizes --unattended on implement briefs, source.md:303 calls for a reconciling edit of line 351, and the recording step of decision D2 stays in the worker session. The coordinator should state the --commit-tasks consequence in the pull request text.
- **Citations:** 29 (full list in the card)

#### M-6: Task 6 edits the argument-hint in commands/implement.md, and the plan (lines 110 and 120) says only that the hint gains the new text

- **Grade:** Blocking
- **Source ids:** INV-021
- **Claim:** Task 6 edits the argument-hint in commands/implement.md, and the plan (lines 110 and 120) says only that the hint gains the new text. tests/skills/test_implement_commit_rules.py asserts that the hint ends with "[--commit-tasks]" (lines 119-120), and implement.md:7 ends that way today, so appending the new text after [--commit-tasks] fails that test.
- **What changes if corrected:** Blocking, Missing: the plan omits a placement rule that its own acceptance checks depend on. The failure lands in Task 6's acceptance check and in Task 7's -k implement check (the failing test sits in module test_implement_commit_rules; the -k selection rests on standard pytest matching, nothing was run). Task 6 inserts the new hint text before [--commit-tasks], or updates the test with a stated reason.
- **Citations:** 4 (full list in the card)

#### M-7: test_ac11_every_halt_stop_ruling_site_is_classified scans SKILL.md, ledger.md, managed-workspace.md, qa.md and retry.md and requires every line that m

- **Grade:** Blocking
- **Source ids:** INV-022
- **Claim:** test_ac11_every_halt_stop_ruling_site_is_classified scans SKILL.md, ledger.md, managed-workspace.md, qa.md and retry.md and requires every line that matches halt, E-HALT-QA, E-ARCHIVE-BLOCKED or Ruling to match exactly one _ALLOW entry. The plan adds such lines (plan line 128 items 9 and 10, and lines 144, 157 and 170), they match zero entries, and no plan task edits _ALLOW, so the test fails for every added line.
- **What changes if corrected:** Blocking, Missing: a required classification step is absent from the tasks that add the lines. Each task that adds such a line adds the matching _ALLOW entry in the same task, or the text moves to the new on-demand ref (the scan covers five named files only, and moving detail to a new ref escapes the scan only for text that actually moves). The failure is in the -k implement checks of Tasks 7 to 10; the -k selection rests on standard pytest matching, nothing was run.
- **Citations:** 7 (full list in the card)

#### M-8: The plan's gate runs stoprule.py check --report R --spec P with no --root (plan line 49)

- **Grade:** Blocking
- **Source ids:** INV-001, INV-016
- **Claim:** The plan's gate runs stoprule.py check --report R --spec P with no --root (plan line 49). With a matching spec hash, cmd_check re-runs claim_issues (stoprule.py:1644-1660), which re-reads each cited evidence file from disk (stoprule.py:260-285) against --root, whose default is the current directory (stoprule.py:1941-1945). Once a build task edits a cited file, the next gate run exits 6, which the helper maps to tampered and then failed, and the answer also depends on the helper's working directory.
- **What changes if corrected:** Blocking, Decision (with a Safety side): the gate does not give the same answer on the first run, on a resume and on a finished-plan re-run. That contradicts UI-27 (a finished plan re-run gives succeeded) and the repaired resume route of M-5. Two repair options exist and the choice is not made here. Option 1: run check without --spec and rely on the helper's own spec-hash test (d). Option 2: keep --spec and pass a pinned --root. The choice changes the gate that replaces a person's plan approval, so needs_human_decision is true and it is flagged for the owner's confirmation.
- **Citations:** 5 (full list in the card)

### Medium findings (6)

#### M-9: Task 4 maps "an index.lock found in the worktree" to blocked with the lock path in blocked_question, but that outcome has no STOP code in the STOP tab

- **Grade:** Medium
- **Source ids:** R2-F4, C-006
- **Claim:** Task 4 maps "an index.lock found in the worktree" to blocked with the lock path in blocked_question, but that outcome has no STOP code in the STOP table and the plan names no --stop token or argument the executor passes for it, so the "one fixture plus stop code per row" test has no defined input for this row. The blocked report must carry the lock's real path and age (WORKER-CONTRACT.md:46 waits 1, 2, 3 and 4 seconds and then reports blocked), and the helper runs no git command and reads only the ledger and the named files (plan line 66), so the caller must pass them in.
- **What changes if corrected:** Medium. Name a stop token that exists only in the helper (for example index-locked, already a reason token at SKILL.md:75) and carry the lock path and age through the question text input of M-3; add no new E-* code to the STOP table (the completeness test allows extra helper codes, plan line 85, and Task 13's pin forbids only new table codes, plan line 216). Put the token in Task 4 and Task 7 item (6), keep the wait-and-recheck rule, and test it.
- **Citations:** 8 (full list in the card)

#### M-10: The Test plan asks the tests to check the helper's ledger regexes against the ledger-grammar-block examples in refs/ledger.md (source.md:256), but Tas

- **Grade:** Medium
- **Source ids:** R2-F5, C-007
- **Claim:** The Test plan asks the tests to check the helper's ledger regexes against the ledger-grammar-block examples in refs/ledger.md (source.md:256), but Task 3 only checks that the patterns are the same objects as archive_workspace.py's (plan line 69). That test still passes if the shared patterns drift from the grammar examples. The Round 1 grep reported that the only use of ledger-grammar-block in tests is test_implement_severity_static.py:211-213, which pins the regex text inside ledger.md; no test parses the grammar examples with archive_workspace.py's patterns.
- **What changes if corrected:** Medium. Add a Task 3 acceptance criterion that every example line in the ledger.md grammar blocks parses with the helper's patterns. Whether an existing test already does this is unverified (see unverified_items); if one does, this shrinks to a Note.
- **Citations:** 5 (full list in the card)

#### M-11: [INFERRED] test_implement_commit_option.py:18-19 and :129-131 cap SKILL.md at 230 lines (SKILL_LINE_CAP = 215 + 15) and it has 221, leaving 9

- **Grade:** Medium
- **Source ids:** debate Round 1 (Variant B advocate, weakness 5), debate Round 2 (Variant A new evidence, Variant B line-budget allocation), INV-014, INV-012
- **Claim:** test_implement_commit_option.py:18-19 and :129-131 cap SKILL.md at 230 lines (SKILL_LINE_CAP = 215 + 15) and it has 221, leaving 9. A normally formatted Task 7 (heading, ten statements, STOP row) reaches 233 before Task 8's clauses; a compressed layout fits at 229 to 230 only as one dense paragraph. Overflow is not proved inevitable, so this is a risk and not an observed failure.
- **What changes if corrected:** Medium. The plan names the allocation before it runs, because plan lines 133 and 147 fix where the text goes; the cap is not raised. A new on-demand ref refs/unattended.md holds the ten Task 7 statements and all of Task 8's clauses, and SKILL.md gets four lines (ending at 225 of 230): one load line after SKILL.md:18 (precedent: SKILL.md:20 loads refs/managed-workspace.md), the E-PLAN-NOT-REVIEWED STOP row (it stays in SKILL.md because Task 4's completeness test reads that table), and two pointer lines inside the loop block at Q1 (SKILL.md:139-141) and Q6 (SKILL.md:153). Wave 0 step 1 and the "No other E-* codes" sentence are edited in place. Tasks 7, 8 and 13 point their acceptance text at the ref, and Task 14's copy list adds the ref (see M-4). Tests that see the new ref (INV-014): test_implement_commit_rules.py:216, :235 and :241 scan every file in refs/ and require the exact allowed set of /sc:git mentions, so the ref must not mention /sc:git or sc:git-protocol; test_worker_contract.py:2869-2870 (the write-verb audit over every skills file, 2825-2887, .py included) needs the same "stage nothing" wording, so the ref carries no git write verbs; --commit-tasks may appear in the ref (test_implement_commit_rules.py:63-66 allows the sc-implement-protocol folder as a prefix, and :245-253 confines the flag to the allowed files); test_task_workspace_lifecycle.py:261-269 forbids SKILL.md:NN pointers; tests/commands/test_workflow_command.py:204-220 requires equal src and plugin file sets, so a src-only new ref fails the tests/commands run even though Task 14's pin walks plugin files only. Tests with fixed file lists do not see the ref (test_implement_saved_prompt_rule.py:20, test_confirmation_channels.py:315) and no test lists the complete set of implement refs. The 24-command count holds (13 + 10 + 1, INV-012).
- **Citations:** 21 (full list in the card)

#### M-12: [INFERRED] The --plan-only check list (source.md:164; plan line 128 item 5) omits resume rows P and H (ledger.md:159-160), the E-PLAN-CHANGED pin, a corrupt ledg

- **Grade:** Medium
- **Source ids:** INV-013
- **Claim:** The --plan-only check list (source.md:164; plan line 128 item 5) omits resume rows P and H (ledger.md:159-160), the E-PLAN-CHANGED pin, a corrupt ledger and an already-archived plan (managed-workspace.md:25). A halted or archived plan therefore gets succeeded/ready from the preflight, while a real run gives blocked or failed.
- **What changes if corrected:** Medium. Task 5's check list covers these four cases, so that a preflight ready means the real run would not stop.
- **Citations:** 4 (full list in the card)

#### M-13: [INFERRED] Two parts of write have no stated home

- **Grade:** Medium
- **Source ids:** INV-004, INV-005
- **Claim:** Two parts of write have no stated home. First, only the helper may write into the report directory (source.md:148, UI-30(c)) and --plan-only must create nothing but the contract (plan lines 97 and 100), and .dev/implement/ is forbidden, yet no location is named for the executor-supplied input files (follow-ups, unresolved, plan-review, exclude, plus the question and plan inputs of M-2 and M-3) and no rule says who creates a missing report directory. Second, --ledger is mandatory (plan line 66) while _parse_ledger raises on a truncated, empty or unparseable ledger (archive_workspace.py:181-208), and UI-07 types the counts as ints; the plan names no optional --ledger and no failed contract with safe counts for E-LEDGER-CORRUPT (plan line 73).
- **What changes if corrected:** Medium. Task 3 and Task 4 name where the input files live and who creates a missing report directory, and say what write does with an absent, empty or truncated ledger (for example an optional --ledger and a failed contract with safe integer counts for E-LEDGER-CORRUPT). Each new input from M-2 and M-3 adds another file to place.
- **Citations:** 6 (full list in the card)

#### M-14: The plan makes four choices that the issue does not fix; the plan discloses them but nobody has confirmed them

- **Grade:** Medium
- **Source ids:** T1 card F1, T1 card F2, T1 card F3, T1 card F4
- **Claim:** The plan makes four choices that the issue does not fix; the plan discloses them but nobody has confirmed them. (1) Task 2 adds the output keys status and hint and the reasons order no-report, unreadable, not-stoprule, over-cap, FAIL, plan-changed, verifier-missing, tampered, and maps a PASS report with confirmed above 0 to tampered; the issue lists the refusal reasons but fixes no order, no status key and no such mapping (source.md:121-127). (2) Task 3 adds an optional --exclude-json flag to write that the issue's UI-29 signature lacks (source.md:143), the plan's way to honour WC-4 (artifacts leave out git-ignored paths, source.md:81) while the helper may run no git command. (3) Task 4 maps E-COMMIT-PRECONDITION and E-COMMIT-REFUSED to failed, but the UI-08 table (source.md:66-77) is closed over the STOP table plus the new code and lists neither row. (4) Task 7 runs the gate "honouring the existing E-MANAGED-REVIEW-FAIL check as well" without fixing which check runs first when both would refuse (source.md:121).
- **What changes if corrected:** Medium. Confirm F1 to F3 as accepted plan choices, or turn them into issue-level decisions before /sc:implement (file: the plan, Tasks 2, 3 and 4; verifier: the owner or the coordinator accepts them in writing). Item (4), the open check order in Task 7, is a Note in the T1 card and is carried here as an open point.
- **Citations:** 9 (full list in the card)

### Note findings (4)

#### M-15: Three spec acceptance lines describe model-run behaviour: source.md:183 (source order, no batch, and the marker still batches when attended), source.m

- **Grade:** Note
- **Source ids:** R2-F6, C-008
- **Claim:** Three spec acceptance lines describe model-run behaviour: source.md:183 (source order, no batch, and the marker still batches when attended), source.md:177 (no review is started) and source.md:179 (E-NO-AC before any start line, as protocol behaviour). The plan proves them only by text pins (Tasks 8 and 9) or by helper-level fixtures; the live check that the spec says covers model-run behaviour is excluded (T1 card F7), and its scenario list does not include UI-17 anyway.
- **What changes if corrected:** Note. The plan states that these acceptance lines are proved only at text-pin level until the coordinator's live check runs. No task changes.
- **Citations:** 7 (full list in the card)

#### M-16: Task 1's parse lists the banned tokens --type, --framework, --safe and --with-tests, but not the --type= and --framework= prefix forms that Wave 0 ste

- **Grade:** Note
- **Source ids:** R2-F7, C-009
- **Claim:** Task 1's parse lists the banned tokens --type, --framework, --safe and --with-tests, but not the --type= and --framework= prefix forms that Wave 0 step 1 also bans. Wave 0 still runs afterwards, so the real exposure is small.
- **What changes if corrected:** Note. Add the prefix forms to Task 1's refusal list and its parse table.
- **Citations:** 2 (full list in the card)

#### M-17: The rule to ask the coordinator and the rule of one contract per report directory meet at WORKER-CONTRACT.md:57, which re-runs the command in the same

- **Grade:** Note
- **Source ids:** debate Round 2 (Variant B assessment table, new item), INV-020
- **Claim:** The rule to ask the coordinator and the rule of one contract per report directory meet at WORKER-CONTRACT.md:57, which re-runs the command in the same report directory so that the second contract replaces the first, while the plan's check-dir and write refuse a directory that already holds a contract (plan lines 36 and 66).
- **What changes if corrected:** Note. The plan says that every implement blocked outcome is reported and never asked, under any blocked-gate policy. The probe found the two rules can coexist (INV-020, ADDRESSED), so this is a note and not a repair; Variant A had not weighed it by the end of Round 2.
- **Citations:** 3 (full list in the card)

#### M-18: [INFERRED] Task 13's pin that every pre-change line is still present compares against origin/master (plan line 216), while the project instructions say pull requ

- **Grade:** Note
- **Source ids:** INV-025
- **Claim:** Task 13's pin that every pre-change line is still present compares against origin/master (plan line 216), while the project instructions say pull requests target integration and source.md:9 says the checkout trails master. Lines changed on a newer base would fail the pin. The probe could not run git, so this is unverified.
- **What changes if corrected:** Note. Confirm which base the Task 13 pin compares against before the task is built; the claim is unverified.
- **Citations:** 2 (full list in the card)

## Dropped citations (evidence validator)

The validator re-Read every one of the 178 citations (full re-read, two partitions). Two were dropped, both under finding M-4 (tag `INFERRED`, so no grounded finding rests on them); they were removed from `adversarial/merged-verdict.yaml` and the sentence that relied on one of them was corrected there. The adversarial run's own `merged-output.md` still shows the original wording.

- `tests/skills/test_implement_severity_static.py:16-19`: loads `archive_workspace.py` by file path; it says nothing about plugin-mirror parity or copy order.
- `.dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md:214`: Task 13's list names `scripts/unattended_report.py`, and the plan creates no ref, so the claim that the list omits the script and a new ref was unsupported.

## Unaddressed invariants (adversarial run)

Convergence was blocked (`BLOCKED_BY_INVARIANTS`) by four HIGH-severity unaddressed items; standard depth has no third round, so they are carried into the card as findings:
- INV-001 (state_variables, HIGH): The panel gate gives the same answer on every invocation (first run, resume, finished-plan re-run).
- INV-008 (count_divergence, HIGH): Repair 2 only needs a plan input for pre-ledger refusals and --plan-only.
- INV-021 (sufficiency_challenge, HIGH): Task 6's argument-hint edit leaves the commit tests passing.
- INV-022 (sufficiency_challenge, HIGH): Tasks 7-10 text additions leave -k implement green.

The remaining invariant-probe items are in `adversarial/adversarial/invariant-probe.md` (25 rows: 22 unaddressed, 12 of them MEDIUM and 6 LOW).

## Inferred-claim audit

- `citations_inferred: 5`
- Inferred-fraction: `5 / 178` = 0.03

## Recommendations

### Recommendation R-001: Register implement in the nesting pins
- **File:** .dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md (Task 6) and tests/skills/test_worker_contract.py
- **Change:** Task 6 also adds `"implement": ["impact"]` to `EXPECTED_NESTING` and to the literal dict in `test_expected_nesting_is_the_spec_nesting`; its edit of `argument-hint` puts the new text before `[--commit-tasks]`.
- **Verifier:** `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_implement_commit_rules.py -q`
- **Linked deviation(s):** M-1, M-6
- **Priority:** P0

### Recommendation R-002: Give the helper the inputs it needs on every exit
- **File:** the plan, Tasks 3, 4, 5 and 7
- **Change:** `write` takes a plan input and a task count counted by the protocol's own enumeration, an executor-supplied question file treated as data, and a helper-only stop token for the lock case; ledger absent, empty or truncated is a defined case; `plan_sha256` states which hash it reports.
- **Verifier:** helper tests that assert `tasks_total`, `halted_task` and `tasks_complete` for a halt at the third of 14 tasks and for a header-only ledger, and that a hostile question text cannot add a key.
- **Linked deviation(s):** M-2, M-3, M-9, M-13
- **Priority:** P0

### Recommendation R-003: Make each task's own check passable
- **File:** the plan, Constraints and Tasks 6 to 14; tests/skills/test_implement_severity_static.py
- **Change:** each editing task copies its changed files to `plugins/superclaude/`; the detail of the new section goes to a new on-demand ref with four pointer lines in `SKILL.md` (cap 230, today 221); every added halt or Ruling line gets its `_ALLOW` entry in the same task.
- **Verifier:** `uv run pytest tests/skills -q -k implement` passes after every task, and `make verify-sync` after the last.
- **Linked deviation(s):** M-4, M-7, M-11
- **Priority:** P0

### Recommendation R-004: Repair the resume route
- **File:** the plan, Task 11; src/superclaude/core/WORKER-CONTRACT.md lines 348 to 365
- **Change:** the resume `Command:` line carries `--unattended`, a new report directory and the same `--plan-review`; the worker session still records the Ruling first; the `--commit-tasks` sentence and the pins in `tests/skills/test_confirmation_channels.py` are reconciled.
- **Verifier:** `uv run pytest tests/skills/test_confirmation_channels.py tests/skills/test_worker_contract.py -q`
- **Linked deviation(s):** M-5
- **Priority:** P0

### Recommendation R-005: Decide how the gate treats a later re-run
- **File:** the plan, Task 2 (the `check` call of the `gate` subcommand)
- **Change:** the owner confirms whether `check` runs without `--spec` (ledger integrity only, binding to the plan stays with the helper's own hash test) or with a pinned evidence root; the plan then states the chosen form.
- **Verifier:** a gate test in which a cited evidence file is edited after the review and the plan is unchanged still gives the same verdict as before the edit.
- **Linked deviation(s):** M-8
- **Priority:** P0

### Recommendation R-006: Close the Medium gaps
- **File:** the plan, Tasks 3, 5, 13 and 14
- **Change:** add the grammar-example test, extend the preflight checks to the resume rows and archived plans, state the unconfirmed plan choices (M-14) as accepted or turn them into questions.
- **Verifier:** the new tests exist and pass; the plan text names each choice.
- **Linked deviation(s):** M-10, M-12, M-14
- **Priority:** P1

