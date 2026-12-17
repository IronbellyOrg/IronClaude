<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant B (reviewer 2 card, variant-2-original.md, opus:qa) -->
<!-- Merge date: 2026-12-14 -->

# Merged Review Findings: TASK-WF-implUnattendedR1-20261214-035117

## Scope

<!-- Source: Base (original, modified) - scope condensed from the base card scope_checked and extended with the grading rule per the refactor plan Overview -->
This document merges two review cards of the plan `.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md` (the plan) against its spec snapshot `.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md`: the base is the reviewer 2 card (Variant B, opus:qa, ten findings R2-F1 to R2-F10), and the other variant is the reviewer 1 card (Variant A, haiku:analyzer, findings R1-1 and R1-2). The merge also applies the invariant-probe outcomes INV-004, INV-005, INV-006, INV-011, INV-012, INV-013 and INV-014. Both source cards ended with verdict FAIL. In the claim and consequence text, `plan:NN` means line NN of the plan file and `source.md:NN` means line NN of the spec snapshot; each finding's Citations list gives the full paths. Each finding carries the tag `grounded` (checked against the named lines) or `INFERRED` (reasoned from them, not re-read), as the plan assigns it. The merged verdict file `merged-verdict.yaml` is written by the judge from these findings, not by the merge executor.

Grading rule (the lead's rule): Blocking only when correcting the finding changes a named decision, acceptance check or required behaviour, when a required deliverable is absent in substance, or when following the plan would break a safety boundary or leave a task unable to pass its own acceptance check; otherwise Medium (real defect nothing named rests on) or Note (form only).

## Summary Table

| id | grade | tag | source ids | claim |
|----|-------|-----|------------|-------|
| MF-1 | Blocking | grounded | R1-1, INV-011 | Task 3 `write` needs a plan file and task count, but Task 7 needs a contract for refusals that happen before any plan exists |
| MF-2 | Blocking | grounded | R2-F1, INV-004 | UI-02's attended-path refusal is wired into no protocol text, so an attended run with a banned flag never refuses |
| MF-3 | Blocking | grounded | R1-2, R2-F5, INV-006, INV-012 | Task 5 preflight reports a blocked line after a retry record as an operator review and returns E-PLAN-CHANGED before the first start line |
| MF-4 | Blocking | grounded | R2-F3, INV-005 | check-dir refuses only a parent of or equal to the ledger directory or source, so a deeper ancestor passes against UI-03 |
| MF-5 | Medium | grounded; INFERRED for the write part | R2-F4, INV-014 | The plan never says how check-dir and write find the checkout root while no git command is allowed |
| MF-6 | Medium | grounded | R2-F6 | The three existing staging sentences are not named as replaced by refs/unattended.md and no Task 11 pin covers them |
| MF-7 | Medium | grounded | R2-F7 | The plan bans only the SKILL.md:NN pointer form, while the existing test bans five file names and is outside Task 7's run |
| MF-8 | Medium | grounded | R2-F8, INV-013 | Contract key rules disagree across Tasks 3, 4 and 5 for preflight contracts |
| MF-9 | Note | INFERRED | R2-F2 | Task 7 does not say what to do when parse returns unattended: false |
| MF-10 | Note | grounded | R2-F9 | Task 2's re-run criterion cannot fail with the stub verifier it prescribes |
| MF-11 | Note | grounded | R2-F10 | Three small spec spans are thin: follow-up values, the M-2 hash wording, the implement.md Boundaries line |

Counts: 4 Blocking, 4 Medium, 3 Note.

## Findings

### MF-1: Writer cannot report refusals that happen before a source exists

<!-- Source: Variant A (reviewer 1 card), finding R1-1 - merged per Change #1 (target MF-1; added from the non-base variant and widened by INV-011 and the forced Round 3 qualification; disposition: incorporated) -->

**Grade**: Blocking (Missing)

**Claim**: Task 3 `write` (plan:72) makes `--plan` and `--tasks-total` required and defines its plan hash as the hash of that file's bytes, and it provides no absent, missing or unreadable plan case. Task 7 (plan:138) nevertheless requires this same writer to produce one contract for every pre-run refusal (E-NO-SOURCE, E-SOURCE-MISSING, parse refusals) once a usable report directory is known, including refusals where no readable source file exists and so no plan exists.

**Consequence**: Relaxing the `write` inputs alone is not enough (INV-011). All four parts are needed:
- (a) `write` takes no plan and no task count for refusals before source resolution: `plan_sha256: null`, `plan_path: null` (a departure from UI-07 at source.md:49 that the owner should see), `tasks_total: 0`. It must not create a substitute source file.
- (b) The intake order lets a parse refusal that has a readable `--report-dir` run `check-dir` and `write`; a missing or duplicate `--report-dir` stays chat-only.
- (c) A Task 4 fixture: E-NO-SOURCE with a valid `--report-dir` gives a failed contract with null `plan_sha256` and `tasks_total: 0`, without creating a substitute source file.
- (d) A missing-path fixture (E-SOURCE-MISSING) that likewise produces its failed contract.

**Citations**:
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:72
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:138
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:41
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:49
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:50
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:52
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:77
- src/superclaude/skills/sc-implement-protocol/SKILL.md:61

**Tag**: grounded

**Source ids**: R1-1, INV-011

### MF-2: The attended-path refusal of UI-02 is wired into no protocol text

<!-- Source: Variant B (reviewer 2 card), finding R2-F1 - merged per Change #4 (target MF-2; base finding kept as Blocking, consequence strengthened per INV-004; disposition: modified) -->

**Grade**: Blocking (Decision)

**Claim**: UI-02's refusal on the attended path is not wired into any protocol text. When `--report-dir`, `--plan-review` or `--plan-only` appears without `--unattended`, the spec requires a refusal before any work with the exact chat text "--report-dir, --plan-review and --plan-only need --unattended". The plan puts that text only in the helper's parse subcommand (Task 1). The helper runs only from refs/unattended.md, and that file is loaded only "when the invocation carries --unattended" (Task 8 load line; Task 7 intake). So an attended run carrying one of these flags never runs parse. SKILL.md step 1 only says the flags are "valid only with --unattended", which names no refusal, no text and no stop.

**Consequence**: Affected actions: the Task 8 load line and Wave 0 step 1 edit, and the Task 6 Options rows and section. Correcting this changes a required behaviour. Either the load line (or the parse call) must fire when any of the four flags appears, or step 1 must state the refusal with the exact text. A static pin for the refusal text should be added. As written, a run that ignores the flag and proceeds attended passes every acceptance check of Tasks 1, 6, 8 and 11. Adding the stop inside the Wave 0 step 1 edit (plan:149) fits the "exactly these changes" check (plan:154), so that check is not an obstacle (INV-004). The exact refusal text would then exist twice (parse at plan:37 and SKILL.md), so a Task 11 pin must compare both copies. The plan:15 goal "attended runs behave exactly as before" needs a qualifier, because UI-02 deliberately changes attended runs that pass these flags (SKILL.md:61 otherwise walks `--plan-only` as an option and builds the plan).

**Citations**:
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:31
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:15
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:37
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:122
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:138
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:149
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:154
- src/superclaude/skills/sc-implement-protocol/SKILL.md:60
- src/superclaude/skills/sc-implement-protocol/SKILL.md:61

**Tag**: grounded

**Source ids**: R2-F1, INV-004

### MF-3: Task 5 preflight rules only approximate the real run

<!-- Source: Variant A (reviewer 1 card) finding R1-2 and Variant B (reviewer 2 card) finding R2-F5 - merged per Change #2 (target MF-3; the two findings describe one defect class in the same Task 5 sentences and are merged and regraded Blocking per INV-006 and INV-012; disposition: merged, base finding replaced) -->

**Grade**: Blocking (Decision)

**Claim**: The preflight rules in Task 5 only approximate the real run, in two places.
- (i) plan:106 treats "a halt or a blocked line with no eligible Ruling" as operator-review-not-run. That counts a task that has a retry record and no halt as an operator review, but a blocked line after a retry record is resume row B (ledger.md:164), which the existing resume rules route through the automatic retry ladder and which runs as today (UI-12, source.md:91). Only rows P and H (ledger.md:159, 160) are operator reviews (spec M-12, source.md:341).
- (ii) plan:110 returns E-PLAN-CHANGED whenever the pinned hash differs. A differing hash before the first `T<id>: start` line is re-pinned, not stopped (managed-workspace.md:44; SKILL.md:48), and the pin covers both `plan` and `source_sha256`.

Task 5's acceptance criteria test only the positive cases, so an implementation that over-reports passes them.

**Consequence**: Correcting this changes required behaviour (UI-37, source.md:166: the preflight returns what a real run would give). Task 5 should use the ordered resume conditions (ledger.md:153 to 165, first match wins) rather than treating every blocked record as an operator-review case, and should state the row P and H conditions and the PLAN pin rule exactly as the sources give them (refs/ledger.md; refs/managed-workspace.md:44). It needs two fixtures: a ledger ending in a blocked verdict after a retry record (retry attempt 3 or 4, no halt, no eligible acceptance), and a header-only ledger with a differing pinned hash. Neither may return blocked or E-PLAN-CHANGED, and the first must not return operator-review-not-run (M-12, UI-37). R2-F5's eligible-Ruling ledger test case is kept alongside these two. Note for the reader: WORKER-CONTRACT.md:343 already freezes the row-B state, which limits harm but does not change the required behaviour.

**Citations**:
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:106
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:110
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:91
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:166
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:341
- src/superclaude/skills/sc-implement-protocol/refs/ledger.md:153
- src/superclaude/skills/sc-implement-protocol/refs/ledger.md:159
- src/superclaude/skills/sc-implement-protocol/refs/ledger.md:160
- src/superclaude/skills/sc-implement-protocol/refs/ledger.md:164
- src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:44
- src/superclaude/skills/sc-implement-protocol/SKILL.md:48
- src/superclaude/core/WORKER-CONTRACT.md:343

**Tag**: grounded

**Source ids**: R1-2, R2-F5, INV-006, INV-012

### MF-4: check-dir refuses only a direct parent, not any ancestor

<!-- Source: Variant B (reviewer 2 card), finding R2-F3 - merged per Change #3 (target MF-4; grade raised from Medium to Blocking after the Round 2 concessions of both advocates and INV-005; disposition: modified) -->

**Grade**: Blocking (Decision)

**Claim**: check-dir refuses a directory only when it is "the parent of, or equal to" the ledger directory, package or source file. UI-03 says the directory must contain neither the source nor the ledger, at any depth. A deeper ancestor, such as `.dev/stories/` for a source at `.dev/stories/1/plan.md`, passes under the plan's wording. The spec's own acceptance line says "holding", which leaves direct versus nested containment open, but UI-03's wording does not.

**Consequence**: Task 1 should say "an ancestor of, or equal to" and add one nested-containment refusal case to its check-dir test table (plan:43, which has one case per listed refusal). Correcting this rewrites a refusal rule (plan:39) and that table, so it changes a stated required behaviour. No safety harm was found: revert and archive do not touch ancestors (INV-005), so the grade rests on the stated required behaviour, not on a harm.

**Citations**:
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:33
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:174
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:39
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:43

**Tag**: grounded

**Source ids**: R2-F3, INV-005

### MF-5: No source for the checkout root in check-dir and write

<!-- Source: Variant B (reviewer 2 card), finding R2-F4 - merged per Change #5 (target MF-5; base finding kept as Medium and extended to the `write` subcommand per INV-014; disposition: modified) -->

**Grade**: Medium

**Claim**: check-dir must refuse anything outside "<checkout>/.dev/" by realpath, yet the script runs no git command (Task 1 acceptance criterion), and the plan never says how the checkout root is found: the working directory, an upward search for .git (a file in a linked worktree), or a flag. archive_workspace.py takes `--root` and requires .git to exist; the plan names no such input for check-dir. The same gap applies to `write`: it needs the checkout root to drop paths outside the checkout from `artifacts` (plan:72), has no root argument, and no git command is allowed (plan:44, 72).

**Consequence**: Task 1 (check-dir) and Task 3 (write) should name the root source for both subcommands (for example a `--root` flag defaulting to the working directory, as archive_workspace.py does) and test it from a linked-worktree layout. Otherwise the result depends on the working directory and the tmp_path tests may not show it.

**Citations**:
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:39
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:44
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:72
- src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:128

**Tag**: grounded for the check-dir part; INFERRED for the `write` part (the debate did not re-read archive_workspace.py beyond lines 128 to 133)

**Source ids**: R2-F4, INV-014

### MF-6: The three existing staging sentences are not named as replaced

<!-- Source: Variant B (reviewer 2 card), finding R2-F6 - merged per Change #7 (target MF-6; base finding kept as Medium, text unchanged; disposition: kept) -->

**Grade**: Medium

**Claim**: UI-20 requires one new paragraph saying that, under --unattended, the three existing staging sentences (SKILL.md Q2, the refs/ledger.md intro, the refs/managed-workspace.md bullet) are not carried out and the coordinator stages. M-11 moves that detail into refs/unattended.md, whose load line "replaces the named clauses". Task 7's list of statements has only a generic "staging" item in the forbidden list. It never names those three sentences as replaced, and Task 11 pins no such phrase.

**Consequence**: Task 7 should name the three staging sentences as clauses the reference replaces, and Task 11 should pin that phrase. Otherwise the replacement depends on how a model weighs the Q2 line's "`.dev/tasks/` is always staged" against a generic ban.

**Citations**:
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:109
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:340
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:138
- src/superclaude/skills/sc-implement-protocol/SKILL.md:144

**Tag**: grounded

**Source ids**: R2-F6

### MF-7: The pointer-form ban is narrower than the existing test

<!-- Source: Variant B (reviewer 2 card), finding R2-F7 - merged per Change #7 (target MF-7; base finding kept as Medium, text unchanged; disposition: kept) -->

**Grade**: Medium

**Claim**: The plan bans only the "SKILL.md:NN" line-pointer form (Constraints; Task 7 acceptance regex SKILL.md:[0-9]). The existing test bans SKILL, qa, ledger, retry and managed-workspace .md:NN pointers in every .md under the protocol folder. Task 7's own test run (-k "implement or workflow_command or worker_contract") does not select test_task_workspace_lifecycle.py. A reference citing, for example, refs/ledger.md:129 would pass Task 7 and fail only at Task 12's full run.

**Consequence**: Widen the Constraints and the Task 7 acceptance regex to all five file names, or add test_task_workspace_lifecycle.py to Task 7's run.

**Citations**:
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:23
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:141
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:143
- tests/skills/test_task_workspace_lifecycle.py:261
- tests/skills/test_task_workspace_lifecycle.py:267

**Tag**: grounded

**Source ids**: R2-F7

### MF-8: Contract key rules disagree across Tasks 3, 4 and 5

<!-- Source: Variant B (reviewer 2 card), finding R2-F8 - merged per Change #6 (target MF-8; grade raised from Note to Medium because the Task 12 full run now rests on it, per INV-013; disposition: modified, grade and consequence-basis sentence only) -->

**Grade**: Medium

**Claim**: The contract key rules disagree across tasks. Task 3 requires "the implement: keys exactly" of UI-07, and Task 4 requires "no key outside the UI-07 set". Task 5 adds implement.plan_only, implement.preflight and an unnamed "field or note" for ready-gate-not-checked (UI-37 requires the first two). The plan does not say which key set a preflight contract may hold.

**Consequence**: Name the extra preflight keys in Task 5 and scope the exact-key tests of Tasks 3 and 4 to non-preflight contracts, so the Task 12 full run cannot pit these tests against each other. Grade basis: Medium, not Note, because a named acceptance check (the Task 12 full run, which would exercise both the Task 4 rule at plan:96 and the Task 5 keys at plan:106) rests on it, so it is a real defect and not form only; no task is made unable to pass its own check, so it is not Blocking.

**Citations**:
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:77
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:96
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:106
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:111

**Tag**: grounded

**Source ids**: R2-F8, INV-013

### MF-9: Task 7 does not say what to do when parse returns unattended: false

<!-- Source: Variant B (reviewer 2 card), finding R2-F2 - merged per Change #6 (target MF-9; grade lowered from Medium to Note after R2-F2 was conceded by its own advocate and by Variant A; disposition: modified, grade and consequence-basis sentence only) -->

**Grade**: Note

**Claim**: Task 7 says what to do on a parse refusal but not when parse returns unattended: false. That happens, for example, with a quoted "...--unattended..." inline prompt, where a model could load the reference on seeing the word. UI-01 says that without the standalone unquoted switch nothing in the section applies and no contract is written. The reference never tells the executor to drop it and continue attended in that case.

**Consequence**: Task 7's intake should add one clause: when parse reports unattended: false, ignore this reference for the run. Task 11 should pin that clause. Grade basis: Note, because plan:37 already says "unattended: false and nothing else changes", so only form is affected; both its own advocate and Variant A conceded this.

**Citations**:
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:29
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:37
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:138

**Tag**: INFERRED

**Source ids**: R2-F2

### MF-10: Task 2's re-run criterion cannot fail with the stub verifier

<!-- Source: Variant B (reviewer 2 card), finding R2-F9 - merged per Change #7 (target MF-10; base finding kept as Note, text unchanged; disposition: kept) -->

**Grade**: Note

**Claim**: Task 2's criterion that a re-run gives the same gate result after a cited file is edited cannot fail with the stub verifier the same task prescribes, because a stub reads no evidence. The real proof of M-8 is the recorded argument list without --spec, which is correct (stoprule.py check makes --spec optional and re-reads evidence only when it is given). A real stoprule report fixture would make the re-run check meaningful.

**Consequence**: None required; the argument-list check carries the requirement.

**Citations**:
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:59
- src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1644
- src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:2010

**Tag**: grounded

**Source ids**: R2-F9

### MF-11: Three small spec spans are thin

<!-- Source: Variant B (reviewer 2 card), finding R2-F10 - merged per Change #7 (target MF-11; base finding kept as Note, text unchanged; disposition: kept) -->

**Grade**: Note

**Claim**: Three small spec spans are thin. The follow-up values clean, hit, unavailable and not-run for the safety scan are not stated in Task 7 (UI-16; Task 4 covers only hit as partial). M-2's "the contract says which [hash] it reports" is carried only by the key names plan_sha256 and plan_review.spec12. Components Affected lists an implement.md Boundaries line, which Task 6's region-limited diff forbids touching (no UI requirement depends on it).

**Consequence**: Wording additions only; no task acceptance check or decision changes.

**Citations**:
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:99
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:202
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/source.md:328
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:72
- .dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/TASK-WF-implUnattendedR1-20261214-035117.md:130

**Tag**: grounded

**Source ids**: R2-F10
