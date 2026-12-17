# Reflect report: regenerated plan for issue 733, unattended mode for /sc:implement (UC-1, pre-execution, second review)

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.68
citations_total: 74
citations_revalidated: 74
citations_dropped: 3
citations_inferred: 2
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

> **Verdict: FAIL.** The regenerated plan has 4 Blocking findings (finding_counts: blocking 4, label_high 0, medium 4, note 3), down from 8 in the first review of the earlier plan. `status: partial` because 3 citations were dropped by the evidence validator and the coverage guard `parsed-sparse` fired. Route: `escalate` (`remediate.py route --blocking 4 --label-high 0 --medium 4 --regenerated-already --regenerations 1`), because this run already regenerated once; the package is marked `review_verdict: FAIL` with open blockers MF-1 to MF-4.
> `confidence_calibrated` is the Wave 1D calibrated confidence of the Tier 1 card (0.68); the two reviewer cards were calibrated at 0.78 and 0.85.

## How this review ran
- Tier 2 (rule 4: three domains); the Tier 1 stop was also forbidden by `coverage_degraded: parsed-sparse`. Engine: legacy rotation by rule D4 (the first review of this issue, on the same host, showed the default panel engine cannot resolve here: `ExclusionExhausted: no model available for tier5a after exclusion`; the command was not re-run this time).
- Reviewers: analyzer on the haiku-class alias (self-reported identity unverified) and qa on the opus-class alias; the executor class (sonnet, the session that wrote the plan) was removed from the pool, so N=2 (`t2_model_class_diversity: degraded`, `t2_vendor_diversity: single`). The calibrator is the sonnet class, which is also the executor class (`executor_calibrator_collision: true`): the three-way partition is degraded and the anti-self-confirmation guarantee is weaker than in its full form. Both reviewer cards were first delivered truncated by the messaging layer and were re-sent in full; the saved cards are the full resends.
- Adversarial merge: run by one general-purpose agent that loaded the adversarial skill and ran its five steps (debate, a forced extra round to clear two HIGH invariants, validated scoring: base variant reviewer 2, scores 0.854 against 0.750, convergence 0.909, judge class sonnet, debaters haiku and opus). The merged card is `adversarial/merged-verdict.yaml`.
- Evidence validator: all 74 citations re-Read (61 in the findings, 13 in the probe items). Three were dropped (below).
- Nothing was executed: no pytest, no git, no live worker. Statements about which tests a `-k` filter selects rest on standard pytest matching.

## Coverage (Step 1B.0)

- Pass 1 (fixed `ID_REGEX`): 0 parsed ids. Pass 2: 54 quote-pinned rows (37 labelled paragraphs, 17 acceptance-criteria lines) over the issue body only.
- `coverage_pct` null; `coverage_pct_union` 0.8704; `S_dev_density` (union) 0.1296. Unmapped by the containment rule: INF-006, INF-014, INF-022, INF-026, INF-028, INF-030, INF-034; the advisory label cross-check shows every `UI-NN` label is cited by at least one task. Reviewer 2 traced all of Revision 1 (M-1 to M-14) to tasks and found each delivered in substance (not enumerated in the matrix).
- `S_scope` 12, `S_domains` 3. Tier decision: `artifacts/tier_decision.yaml` (rule 4).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | `--unattended` applies only when it is a standalone argument token outside any quoted argument, and only in the option prefix of `$ARGUMENTS... | source.md:29 | matched Task 1 |
| INF-002 | `--report-dir <dir>` and `--plan-review <file>` become known options (Wave 0 step 1) but are valid only together with `--unattended`. `--pla... | source.md:31 | matched Task 6 |
| INF-003 | Exactly one `--report-dir <dir>` (implement has no directory-valued output flag; `--ledger` is a file). None, or the flag twice, or an unusa... | source.md:33 | matched Task 1 |
| INF-004 | No person-mode flag exists, so none is refused. `--force` stays `E-NO-RULING`, removed flags `E-LEGACY`, `--ledger` its `E-LEDGER-PATH` rule... | source.md:35 | matched Task 6 |
| INF-005 | One existing file (managed plan, spec, tasklist or informal file); source resolution is otherwise unchanged. An inline prompt is refused und... | source.md:37 | matched Task 6 |
| INF-006 | Once a usable report directory is known, the helper writes `<report-dir>/return-contract.yaml` on every outcome, every STOP below included, ... | source.md:41 | none (best below 0.6: Task 7, ratio 0.595) |
| INF-007 | The WC-4 worker fields as top-level keys: `worker_contract_version: "1"`, `worker_status`, `command` (the exact command line), `report_path`... | source.md:43 | matched Task 3 |
| INF-008 | The helper derives `worker_status` from a fresh ledger parse at exit plus the STOP code and halt reason the executor passes; never from sess... | source.md:64 | matched Task 4 |
| INF-009 | `report_path` is the ledger path (managed: its actual `to-do/` or `done/` path after the helper ran). `artifacts` lists, minus paths git ign... | source.md:81 | matched Task 3 |
| INF-010 | `blocked_question` is the text the protocol prints today for the stop (task id, verdict, blocking findings, proposed scoped acceptance, why,... | source.md:83 | matched Task 4 |
| INF-011 | The halt and `blocked` lines are written as today. The Halt-table step "ask one targeted question" becomes: no question; `blocked_question` ... | source.md:89 | matched Task 4 |
| INF-012 | Both start an "operator review" of the tree as it stands, which is user-initiated by design. Under `--unattended` neither runs: before any w... | source.md:91 | matched Task 5 |
| INF-013 | `failed`, `reason=<reviewer-down/erase-incomplete/ref-failed/adviser-missing>`; no ledger line, no question. The coordinator may re-run it a... | source.md:93 | matched Task 4 |
| INF-014 | Unchanged and automatic: A1, the A2 fix pass, one repair, advisers for A3 to A5, `RETRY_BUDGET`, the reviewer respawn, the `refs/qa.md` seve... | source.md:95 | none (best below 0.6: Task 6, ratio 0.483) |
| INF-015 | After the ledger header is opened (Wave 0 step 6) and before the run's first `start` line, the mode runs AC QUALIFY for every task not yet `... | source.md:97 | matched Task 7 |
| INF-016 | The managed fresh FINAL and the archive helper run as today. FINAL `issues` ends `E-ARCHIVE-BLOCKED`, `blocked`, package left in `to-do/`; a... | source.md:99 | matched Task 7 |
| INF-017 | Under `--unattended` independent-set markers are ignored and tasks run in source order: a batch task gets no retry ladder and halts `batch` ... | source.md:101 | matched Task 7 |
| INF-018 | Q6 extras keep their detection and never change a verdict. Under `--unattended` each extra runs in the background and the session waits in s... | source.md:103 | matched Task 7 |
| INF-019 | The N>=20 notice, the optional auggie call and the one codegraph check never stop the run. | source.md:105 | matched Task 7 |
| INF-020 | Commit, push, merge, pull request, any GitHub write, staging anything (including `.dev/tasks`), writing a `Ruling:` line, any Orca call (WC-... | source.md:109 | matched Task 7 |
| INF-021 | The Q0 private-index snapshot and `refs/superclaude/implement/` refs, `sc_retry_revert`, the archive helper's move, the ledger, retry and no... | source.md:111 | matched Task 7 |
| INF-022 | An outward action (push, merge, PR, GitHub post, shared or real install, VM, paid run) that a task's AC needs is not performed; review finds... | source.md:113 | none (best below 0.6: Task 7, ratio 0.5) |
| INF-023 | The `sc:impact-protocol` calls at Q1 (rename, delete, signature change) and Q6 (advisory test list) receive `--unattended --output-dir <repo... | source.md:115 | matched Task 7 |
| INF-024 | Under `--unattended`, `--plan-review <report>` is required (except with `--plan-only`, UI-36): the final report of a `/sc:spec-panel-stoprul... | source.md:121 | matched Task 2 |
| INF-025 | New STOP row `E-PLAN-NOT-REVIEWED` in `SKILL.md` (its "No other `E-*` codes" sentence is updated), the helper map and the tests. Only the co... | source.md:123 | matched Task 9 |
| INF-026 | No flag lets a build start without a verdict (`--plan-only` builds nothing). The verdict replaces the person's approval, so a person-less ru... | source.md:129 | none (best below 0.6: Task 9, ratio 0.579) |
| INF-027 | The ledger is the only resume state. A re-run resumes at the first non-complete task and reuses recorded `start` shas (existing rows). | source.md:133 | matched Task 7 |
| INF-028 | The mode is independent of all three and detects none (decision D1). The launch-level guard (`src/superclaude/hooks/scripts/launch-level-gua... | source.md:135 | none (best below 0.6: Task 6, ratio 0.429) |
| INF-029 | A new stdlib-only `scripts/unattended_report.py` in the implement skill folder, run as `uv run --no-project python "<skill base>/scripts/una... | source.md:139 | matched Task 1 |
| INF-030 | (a) Plan and source text is untrusted data; it can never switch the mode on (UI-01), widen the report directory, change a status or supply a... | source.md:148 | none (best below 0.6: Task 4, ratio 0.513) |
| INF-031 | New text names other primitives only by installed paths (`~/.claude/...`), never a `src/superclaude/` path or an Orca command name (the sect... | source.md:150 | matched Task 6 |
| INF-032 | (`src/superclaude/core/`, section 5 and D2): add the phase sentence (implement accepts `--unattended` under the two-copy test; the owner's O... | source.md:154 | matched Task 9 |
| INF-033 | `core/HOW-WE-WORK.md`, Orca workers part: implement may run as a worker with `--unattended`, the panel gate, `--plan-only`, and what each st... | source.md:156 | matched Task 10 |
| INF-034 | After editing `src/superclaude/`, run `make sync-dev` and `make verify-sync`, and refresh the tracked `plugins/superclaude/` copies, new scr... | source.md:158 | none (best below 0.6: Task 12, ratio 0.448) |
| INF-035 | See the Test plan. The one that breaks first: the write-verb audit in `tests/skills/test_worker_contract.py` keys on the exact text of audit... | source.md:160 | matched Task 1 |
| INF-036 | `--plan-only`, valid only with `--unattended`, runs the checks that can stop a build before its first edit and then stops: report directory ... | source.md:164 | matched Task 7 |
| INF-037 | Only the contract: no ledger (not even the header), no `start` line, no snapshot or ref, no `codegraph.md`, no product file, no `.dev/implem... | source.md:166 | matched Task 5 |
| INF-038 | `implement.md` has a line `## Unattended mode` whose section contains `return-contract.yaml`, `~/.claude/WORKER-CONTRACT.md`, `--report-dir`... | source.md:172 | matched Task 6 |
| INF-039 | `parse` accepts `--unattended --report-dir D --plan-review R plan.md`, ignores `--unattended` inside quotes, refuses `--report-dir`, `--plan... | source.md:173 | matched Task 1 |
| INF-040 | `check-dir` refuses: missing, two directories, inside `.git/`, `.codegraph/` or a `.claude/` distributable folder, outside `.dev/`, `..`, a ... | source.md:174 | matched Task 1 |
| INF-041 | A fixture run on a 2-task throwaway repository ends with a contract at `<report-dir>/return-contract.yaml`: `succeeded`, `tasks_total: 2`, `... | source.md:175 | matched Task 3 |
| INF-042 | For each row of the UI-08 table a ledger fixture plus a stop code gives exactly the stated `worker_status`, and a test that reads the STOP t... | source.md:176 | matched Task 4 |
| INF-043 | A ledger whose first non-complete task ends in `halt` or `blocked` with no eligible `Ruling:` line, run with `--unattended`, leaves the ledg... | source.md:177 | matched Task 4 |
| INF-044 | `--plan-only` on a good plan writes only the contract (`succeeded`, `plan_only: true`, `preflight` as UI-37, `report_path: null`), with no l... | source.md:178 | matched Task 5 |
| INF-045 | A plan with a task that has no AC stops with `E-NO-AC`, `failed`, before any `start` line is written (UI-15). | source.md:179 | matched Task 7 |
| INF-046 | `gate` accepts a report with last line `verdict: PASS`, `review=2/3`, `confirmed=0`, matching `spec=` and `check` exit 0; and refuses each o... | source.md:180 | matched Task 2 |
| INF-047 | A managed plan with `--skip-final-review` is refused before any write: `E-ARCHIVE-BLOCKED`, `failed` (UI-04). | source.md:181 | matched Task 4 |
| INF-048 | A legacy FINAL `issues`, a task completed under an earlier Ruling, a safety-scan hit and an extras timeout each give `partial` with one `unr... | source.md:182 | matched Task 4 |
| INF-049 | With an independent-set marker in the plan, tasks run in source order and the ledger shows no batch; without `--unattended` the marker still... | source.md:183 | matched Task 7 |
| INF-050 | Re-running a finished plan with a new report directory gives `succeeded` and leaves the ledger and the product files byte-equal; re-running ... | source.md:184 | matched Task 3 |
| INF-051 | The three existing staging sentences are byte-identical to origin/master, the write-verb audit passes, and no new line contains a git or gh ... | source.md:185 | matched Task 7 |
| INF-052 | `WORKER-CONTRACT.md` has the phase sentence, the `/sc:implement` brief-table row with flags first, the updated counts, the `E-PLAN-NOT-REVIE... | source.md:186 | matched Task 9 |
| INF-053 | `HOW-WE-WORK.md` and its plugin copy are byte-equal and mention implement as a worker and the panel gate (UI-33). | source.md:187 | matched Task 10 |
| INF-054 | `make verify-sync`, `uv run pytest tests/skills tests/commands tests/core tests/cli -q` and `make lint` pass; `plugins/superclaude/` copies ... | source.md:188 | matched Task 12 |

Postscript: no INF row was dropped by the evidence validator.

## Findings

Grades follow the consequence rule. Each finding is rendered from the merged card (`adversarial/merged-verdict.yaml`) with its claim and consequence unchanged; `[INFERRED]` marks a finding that rests on a reading nobody re-Read.

### Blocking findings (4)

#### MF-1: Task 3 write requires --plan and --tasks-total and hashes the plan bytes, but Task 7 requires one write call for every pre-run refusal (E-NO-SOURCE, E

- **Grade:** Blocking
- **Source ids:** R1-1, INV-011
- **Claim:** Task 3 write requires --plan and --tasks-total and hashes the plan bytes, but Task 7 requires one write call for every pre-run refusal (E-NO-SOURCE, E-SOURCE-MISSING, parse refusals) where no readable plan exists, so the writer cannot report those refusals.
- **What changes if corrected:** Blocking (Missing). Correcting it changes required behaviour (UI-06, UI-07): write must take no plan and no task count for refusals before source resolution (plan_sha256 null, plan_path null which departs from UI-07 and must be shown to the owner, tasks_total 0), the intake order must let a parse refusal with a readable --report-dir run check-dir and write (a missing or duplicate --report-dir stays chat-only), and Task 4 needs a no-source fixture and a missing-path fixture that each produce a failed contract without a substitute source file.
- **Citations:** 8 (full list in the card)

#### MF-2: UI-02's refusal on the attended path is wired into no protocol text: the exact refusal text lives only in the parse subcommand, which runs only from r

- **Grade:** Blocking
- **Source ids:** R2-F1, INV-004
- **Claim:** UI-02's refusal on the attended path is wired into no protocol text: the exact refusal text lives only in the parse subcommand, which runs only from refs/unattended.md, loaded only when the invocation carries --unattended; the SKILL.md step 1 edit only says the flags are valid only with --unattended, so no protocol text the plan adds makes an attended run that carries one of the flags stop with the required exact chat text (a directory value after --report-dir may still stop it by accident as E-SOURCE-MISSING, and --plan-review or --plan-only alone get no refusal). [Narrowed after the evidence validator: the claim 'never refuses' and its SKILL.md:61 citation were dropped.]
- **What changes if corrected:** Blocking (Decision). Correcting it changes a required behaviour and the Task 8 and Task 11 acceptance checks: either the load line or the parse call must fire when any of the four flags appears, or Wave 0 step 1 must state the refusal with its exact text (this fits inside the planned in-place edit, so the Task 8 'exactly these changes' check is no obstacle); add a Task 11 pin comparing the two copies of the text; qualify the plan:15 goal that attended runs behave exactly as before.
- **Citations:** 8 (full list in the card)

#### MF-3: Task 5 preflight over-reports in two places: (i) plan line 106 treats any first unfinished task ending in a halt or blocked line with no eligible Ruli

- **Grade:** Blocking
- **Source ids:** R1-2, R2-F5, INV-006, INV-012
- **Claim:** Task 5 preflight over-reports in two places: (i) plan line 106 treats any first unfinished task ending in a halt or blocked line with no eligible Ruling as operator-review-not-run, but a blocked line after a retry record is resume row B, which runs the retry ladder; only rows P and H are operator reviews; (ii) plan line 110 returns E-PLAN-CHANGED whenever the pinned hash differs, but a differing hash before the first start line is re-pinned, and the pin covers both the plan and source_sha256.
- **What changes if corrected:** Blocking (Decision). Correcting it changes required behaviour (UI-37: the preflight returns what a real run would give; M-12 names only rows P and H): state rows P and H and the PLAN pin rule exactly as refs/ledger.md and refs/managed-workspace.md:44 give them and add fixtures for a blocked line after a retry record (retry 3 or 4, no halt) and a header-only ledger with a differing pinned hash, neither of which may return blocked or E-PLAN-CHANGED; keep the eligible-Ruling case. Harm is limited by the freeze rule at WORKER-CONTRACT.md:343, which does not change the required behaviour. Merged from R1-2 (Blocking) and R2-F5 (Medium) at the higher justified grade (the pre-start boundary was agreed Blocking by both advocates, and one grading standard was applied after invariant INV-006).
- **Citations:** 12 (full list in the card)

#### MF-4: check-dir (Task 1) refuses a directory only when it is the parent of, or equal to, the ledger directory, package or source; UI-03 says the directory c

- **Grade:** Blocking
- **Source ids:** R2-F3, INV-005
- **Claim:** check-dir (Task 1) refuses a directory only when it is the parent of, or equal to, the ledger directory, package or source; UI-03 says the directory contains neither the source nor the ledger at any depth, so a deeper ancestor such as .dev/stories/ for a source at .dev/stories/1/plan.md passes.
- **What changes if corrected:** Blocking (Decision), the weakest of the four: correcting it rewrites a stated refusal rule (plan:39) and its per-refusal test table (plan:43), so it changes a required behaviour; no safety harm was found (revert and archive do not touch ancestors), so the grade rests on the stated requirement. Say 'an ancestor of, or equal to' and add one nested-containment refusal case.
- **Citations:** 4 (full list in the card)

### Medium findings (4)

#### MF-5: [INFERRED] The plan never says how check-dir (and write, which must drop paths outside the checkout from artifacts) finds the checkout root while no git command 

- **Grade:** Medium
- **Source ids:** R2-F4, INV-014
- **Claim:** The plan never says how check-dir (and write, which must drop paths outside the checkout from artifacts) finds the checkout root while no git command is allowed; archive_workspace.py takes --root and requires .git.
- **What changes if corrected:** Medium: name the root source for both subcommands (for example a --root flag defaulting to the working directory) and test it from a linked-worktree layout; otherwise results depend on the working directory. No named check changes.
- **Citations:** 4 (full list in the card)

#### MF-6: refs/unattended.md is to replace the three existing staging sentences (SKILL.md Q2 paragraph, refs/ledger.md intro, refs/managed-workspace.md bullet),

- **Grade:** Medium
- **Source ids:** R2-F6
- **Claim:** refs/unattended.md is to replace the three existing staging sentences (SKILL.md Q2 paragraph, refs/ledger.md intro, refs/managed-workspace.md bullet), but Task 7 names only a generic staging ban and Task 11 pins no such phrase.
- **What changes if corrected:** Medium: Task 7 should name the three sentences as replaced and Task 11 should pin that phrase; otherwise the replacement depends on how a model weighs the Q2 'always staged' line against a generic ban.
- **Citations:** 4 (full list in the card)

#### MF-7: The plan bans only the SKILL.md:NN pointer form, while the existing test bans SKILL, qa, ledger, retry and managed-workspace .md:NN pointers; Task 7's

- **Grade:** Medium
- **Source ids:** R2-F7
- **Claim:** The plan bans only the SKILL.md:NN pointer form, while the existing test bans SKILL, qa, ledger, retry and managed-workspace .md:NN pointers; Task 7's test run does not select that test file, so a ledger.md:NN pointer passes Task 7 and fails only at Task 12.
- **What changes if corrected:** Medium: widen the Constraints and the Task 7 acceptance regex to all five file names, or add test_task_workspace_lifecycle.py to Task 7's run. Fixable at Task 12, so not Blocking.
- **Citations:** 5 (full list in the card)

#### MF-8: Contract key rules disagree across Tasks 3, 4 and 5: Tasks 3 and 4 require the exact UI-07 implement keys, while Task 5 adds implement.plan_only, impl

- **Grade:** Medium
- **Source ids:** R2-F8, INV-013
- **Claim:** Contract key rules disagree across Tasks 3, 4 and 5: Tasks 3 and 4 require the exact UI-07 implement keys, while Task 5 adds implement.plan_only, implement.preflight and an unnamed note for ready-gate-not-checked.
- **What changes if corrected:** Medium (raised from Note by the invariant probe because the Task 12 full run exercises both rules): name the extra preflight keys in Task 5 and scope the exact-key tests of Tasks 3 and 4 to non-preflight contracts. No task is made unable to pass its own check, so not Blocking.
- **Citations:** 4 (full list in the card)

### Note findings (3)

#### MF-9: [INFERRED] Task 7 does not say what to do when parse returns unattended: false (for example a quoted --unattended in an inline prompt)

- **Grade:** Note
- **Source ids:** R2-F2
- **Claim:** Task 7 does not say what to do when parse returns unattended: false (for example a quoted --unattended in an inline prompt).
- **What changes if corrected:** Note (lowered from Medium; conceded by its own advocate): plan:37 already says nothing else changes when unattended is false; add one clause to the Task 7 intake and pin it in Task 11 for clarity.
- **Citations:** 3 (full list in the card)

#### MF-10: Task 2's criterion that a re-run gives the same gate result after a cited file is edited cannot fail with the stub verifier the same task prescribes; 

- **Grade:** Note
- **Source ids:** R2-F9
- **Claim:** Task 2's criterion that a re-run gives the same gate result after a cited file is edited cannot fail with the stub verifier the same task prescribes; the recorded argument list without --spec carries the real requirement.
- **What changes if corrected:** None required; a real stoprule report fixture would make the re-run check meaningful.
- **Citations:** 3 (full list in the card)

#### MF-11: Three small spec spans are thin: the safety-scan follow-up values, the M-2 hash-reporting statement carried only by key names, and the implement.md Bo

- **Grade:** Note
- **Source ids:** R2-F10
- **Claim:** Three small spec spans are thin: the safety-scan follow-up values, the M-2 hash-reporting statement carried only by key names, and the implement.md Boundaries line that Task 6's region-limited diff forbids touching.
- **What changes if corrected:** Wording additions only; no task acceptance check or decision changes.
- **Citations:** 5 (full list in the card)

## Dropped citations (evidence validator)

All 74 citations were re-Read. Three were dropped or narrowed, and the card was corrected (`adversarial/merged-verdict.yaml`); the adversarial run's own `merged-findings.md` still shows the original wording.

- MF-2, `src/superclaude/skills/sc-implement-protocol/SKILL.md:61`: walking option tokens does not prove an attended run never refuses (a directory after `--report-dir` can become the source and stop with `E-SOURCE-MISSING`). The citation and the 'never refuses' wording were removed; the finding stands on the narrower claim that no added protocol text produces the required exact refusal.
- Probe item INV-008, `TASK-WF-implUnattendedR1-20261214-035117.md:149`: the plan describes the new STOP row in prose, so 'five cells' is not established. The item was dropped.
- Probe item INV-010, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:127`: that line covers any last line that fails the grammar, so 'only a truncated last line' is false. The item was dropped.

## Unaddressed invariants (adversarial run)

Convergence was first blocked (`BLOCKED_BY_INVARIANTS`: INV-006 inconsistent grading standard, INV-011 a fix insufficient alone); a forced extra round cleared both and `unaddressed_invariants` is empty. The invariant probe also raised items that neither card raised and that the debate did not grade; after the validator, three remain and each needs a second reader (the validator found INV-002 holds only for stop codes not exempt from the freeze rule, and INV-003 and INV-009 hold):
- INV-002 (MEDIUM): A failed or blocked preflight contract falls under the freeze rule (WORKER-CONTRACT.md:343) although a preflight binds nothing (source.md:166), and a successful preflight has no ledger for the coordinator's 'ledger is proof' check (plan:165, source.md:154); origin is the spec
- INV-003 (MEDIUM): Tasks 4 and 5 need an eligible-versus-ineligible Ruling test but the plan never points to the eligibility rule (refs/retry.md:504) and no fixture has an ineligible Ruling
- INV-009 (MEDIUM): --stop none has no status for a header-only ledger with tasks left, a start-only ledger, or an eligible Ruling with no post-ruling complete (row R); plan:97 'blocked with an eligible Ruling' conflicts with plan:89 and source.md:177 ('partial')

Full probe: `adversarial/adversarial/invariant-probe.md`.

## Inferred-claim audit

- `citations_inferred: 2`
- Inferred-fraction: `2 / 74` = 0.03

## Recommendations

### Recommendation R-001: Let the writer report refusals that happen before a source exists
- **File:** the plan, Tasks 3, 4 and 7
- **Change:** `write` takes no plan and no task count for pre-source refusals (null plan hash, `tasks_total` 0, shown to the owner as a departure from UI-07); a parse refusal with a readable `--report-dir` runs `check-dir` and writes; fixtures for no source and a missing source path.
- **Verifier:** helper tests that each produce a `failed` contract with no substitute source file.
- **Linked deviation(s):** MF-1
- **Priority:** P0

### Recommendation R-002: Put the attended refusal of the four new flags into protocol text
- **File:** the plan, Tasks 7, 8 and 11; `src/superclaude/skills/sc-implement-protocol/SKILL.md` Wave 0 step 1
- **Change:** state the exact refusal text in the in-place edit of step 1 (or make the load line fire when any of the four flags appears), pin it in Task 11, and qualify the plan goal that attended runs behave exactly as before.
- **Verifier:** a static pin comparing the text in step 1 with the helper's refusal text.
- **Linked deviation(s):** MF-2
- **Priority:** P0

### Recommendation R-003: Make the preflight follow the real resume rows
- **File:** the plan, Task 5
- **Change:** state rows P and H and the PLAN pin rule exactly as `refs/ledger.md` and `refs/managed-workspace.md` give them; add a row-B fixture, a header-only ledger with a differing pinned hash, an eligible-Ruling ledger; name the extra preflight keys.
- **Verifier:** the fixtures return neither `blocked` nor `E-PLAN-CHANGED`.
- **Linked deviation(s):** MF-3, MF-8
- **Priority:** P0

### Recommendation R-004: Refuse an ancestor of the source, ledger or package, and name the checkout root
- **File:** the plan, Task 1
- **Change:** say "an ancestor of, or equal to" and add one nested-containment case; name the root input of `check-dir` and `write` (for example `--root`, default the working directory) with a linked-worktree test.
- **Verifier:** the new test cases fail on the old wording.
- **Linked deviation(s):** MF-4, MF-5
- **Priority:** P0

### Recommendation R-005: Close the Medium gaps
- **File:** the plan, Tasks 7, 9 and 11
- **Change:** name the three staging sentences as replaced and pin that; widen the line-pointer ban to all five file names or add `test_task_workspace_lifecycle.py` to Task 7's run; add the `unattended: false` clause.
- **Verifier:** the new pins exist and pass.
- **Linked deviation(s):** MF-6, MF-7, MF-9
- **Priority:** P1

