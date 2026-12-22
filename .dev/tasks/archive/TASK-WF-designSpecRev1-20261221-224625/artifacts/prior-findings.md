# Reflect report: pre-execution review of the regenerated issue 1436 plan

```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.85
citations_total: 106
citations_revalidated: 106
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the second review of the plan that rolls out the new pull request template for issue 1436 (`.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md`). The first plan was repaired by writing a new one; three reviewers on three model classes read the new plan, a debate merged their findings, and an independent check re-read every quoted line.
What each answer does: No answer needed from a person. The plan is not ready to run: it has 2 blocking defects, so the next step is the automatic repair of a copy of the plan (one repair round), then a re-review.
Risks: if the plan ran as written, a run that took the fallback path would halt on a bullet it cannot meet, and the first task would fail the moment `.dev/tasks` is staged; one repair (the marker command) also depends on a path that does not exist from the repository root.

## Verdict

FAIL: 2 blocking findings, 6 Medium, 14 Notes (merged by adversarial debate, base reviewer card 3, convergence 0.9615; see `adversarial/adversarial/base-selection.md`).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | C2 needs C1 to pass, and is written first so it can fail first. | source.md:32 | unmatched (none) |
| INF-002 | C7 needs C5 and C6 (and the probe). | source.md:32 | unmatched (none) |
| INF-003 | Tool: `patch -p0` with literal paths. | source.md:40 | Task 8 (containment) |
| INF-004 | Format: `ruff format` clean, line length 88 | source.md:44 | unmatched (none) |
| INF-005 | `main()` is never reached in self-test mode, so `counts.json` is never written. | source.md:61 | Task 3 (containment) |
| INF-006 | Exit codes: 0 all equal, 1 a mismatch. | source.md:62 | Task 3 (containment) |
| INF-007 | so a bare `not known` in a Result or Label cell is now rejected by the equality, not by `WORDS` | source.md:79 | Task 4 (containment) |
| INF-008 | Not changed on purpose: `WORDS` (`validate.py:27`) and the bare-`not known` return at `validate.py:99-100` stay | source.md:82 | Task 4 (containment) |
| INF-009 | It must be CAUGHT (`check_table_row` returns the `do not follow the rule` error). | source.md:84 | unmatched (none) |
| INF-010 | Any other file, or any other number, fires the stop rule | source.md:98 | Task 5 (containment) |
| INF-011 | run the validator and the self-test once each into literal temporary files | source.md:104 | Task 6 (containment) |
| INF-012 | Run `validate.py` once more | source.md:108 | Task 6 (containment) |
| INF-013 | The builder is never run (it would regenerate the whole recommendation) | source.md:112 | Task 7 (containment) |
| INF-014 | C10: delete line 29 (`cp /tmp/reflect-961/...`), trim the line 2 comment; `numstat` `1 2`. | source.md:116 | Task 2 (containment) |
| INF-015 | never staged (the launch prompt forbids staging `.dev/issues/`) | source.md:117 | Task 1 (containment) |
| INF-016 | C12: follows the launch prompt, steps 1 to 7 of its submit block, unchanged. | source.md:118 | unmatched (none) |
| INF-017 | a mismatch here is a research finding: stop and report, never regenerate `counts.json` | source.md:126 | Task 3 (containment) |
| INF-018 | if a number cited by `measurements.md` or `recommendation.md` moves, stop with a `DECISION NEEDED:` line | source.md:130 | Task 5 (containment) |
| INF-019 | `t10build.sh`, `t10check.sh` and `t10verify.sh` are never run otherwise | source.md:136 | Task 2 (containment) |
| INF-020 | the worker never needs it, and it posts nothing on pull request 1435. | source.md:142 | unmatched (none) |
| INF-021 | All commands use literal paths and no shell variables | source.md:143 | unmatched (none) |
| INF-022 | Python runs go through `uv run python` | source.md:145 | Task 10 (containment) |
| INF-023 | So the research chain (C4, C5, C6, C7, C8, C9, C10) runs before the template task (C1) and the guide task (C3). | source.md:177 | unmatched (none) |
| INF-024 | Task numbers follow the execution order (the executor takes tasks in document order), every `Depends on` names a lower number, and phases are re-cut. | source.md:177 | unmatched (none) |
| INF-025 | The plan never edits `render.py:46`. | source.md:193 | Task 4 (containment) |
| INF-026 | Task 5 gates only the three variant C files: | source.md:197 | Task 10 (containment) |
| INF-027 | Task 1 therefore first runs `make sync-dev` once | source.md:201 | Task 1 (containment) |
| INF-029 | This run takes the `Refs` branch | source.md:209 | Task 11 (containment) |
| INF-030 | Stop triggers (research chain, Tasks 4 to 7) are only: | source.md:215 | Task 3 (containment) |
| INF-032 | Every per-file gate and every restore in the research chain uses `HEAD` | source.md:218 | Task 10 (containment) |
| INF-033 | The `Acceptance criteria:` of Tasks 4, 5 and 7 each hold one extra bullet for the fallback path | source.md:222 | Task 4 (containment) |

## Coverage

- Parsed requirement ids: 5 of 5 matched exactly on `Covers:` lines (REQ-1436001 to REQ-1436005).
- Union coverage: 0.75 (27 of 36 rows); the nine unmapped inferred rows were argued away by inspection in the Tier 1 card (`t1-card.md`), and the one reviewer (card 2, finding F5) who said rows were missing aimed at this review's own matrix, not the plan; that finding was excluded.

### Deviation D-01: Task 1 bullet 4 says `git diff --cached --name-only` prints nothing, but the plan itself says `.dev/tasks/` is always staged (plan:23, plan:27), Task 

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:70
- **Mapped tasklist item:** Task 1 (acceptance bullet 4)
- **Spec section:** source.md section 8.7 and the always-staged rule (launch prompt, managed-workspace)
- **Evidence:** "and `git diff --cached --name-only` prints nothing." (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:70); "(`.dev/tasks/` is always staged)" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:23); "a staging of `.dev/tasks` by the executor or the coordinator would hide the edits from the gates" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:27); "this plan's package folder is matched by its pattern" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:244); ".dev/tasks/` is always staged (`git add .dev/tasks`)" (src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:36); "the commands you run may stage `.dev/tasks/`" (.dev/issues/1436/launch-prompt.md:21)
- **Grade:** Blocking (Decision: the Task 1 acceptance check, plan:70; the executor halts at Task 1 once .dev/tasks is staged and no later task runs)
- **Classification:** regression
- **Classification rationale:** contradicts an acceptance criterion or an explicit constraint of the plan or its spec (regression signal); sources V1.F1, V2.F1, V3.F3.
- **Claim:** Task 1 bullet 4 says `git diff --cached --name-only` prints nothing, but the plan itself says `.dev/tasks/` is always staged (plan:23, plan:27), Task 10 lets this plan's package into the staged list (plan:244), and the executor stages `.dev/tasks` (managed-workspace.md:36; the launch prompt says the commands "may stage `.dev/tasks/`"). Once the package is staged, the bullet is unmet at Task 1 and the executor halts before any other task runs.
- **Default remediation:** Replace the whole bullet 4 of Task 1 (plan:70) with the following text, and run the new command from the repository root:
- `git diff --stat origin/integration -- tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py` prints nothing, and `git diff --cached --name-only -- . ':(exclude).dev/tasks'` prints nothing (the package folders under `.dev/tasks` may already be staged, because the executor keeps `.dev/tasks` staged and Task 1 writes into this package; a staged path outside `.dev/tasks`, for example from the folder that `make sync-dev` fills, is a deviation).

### Deviation D-02: Four defects on the fallback paths edit the same plan lines and are one finding

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:96
- **Mapped tasklist item:** Constraints stop rule and Tasks 3 to 8, 10 (fallback path)
- **Spec section:** source.md sections 8.6 and 8.7 (stop rule, restore list, fallback bullets)
- **Evidence:** "Tasks 4 to 7 are skipped" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:96); "the `PLAN` path fix of Task 6 in `write_readme.py`" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:26); "Dispositions after this plan: T1, T2, T3, T5, T6, T7 fixed" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:242); "(only when Task 5 did not fall back)" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:142); "once, with its output redirected to `./artifacts/t5-validate.log`" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:128); "When the fallback or the recount stop was taken here" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:136); "prints `SELFTEST OK` and exits 0 on the untouched renderings" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:95); "shows `exit status: 0`, at least one `body lines` line" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:118); "the bullets above that need the edits do not apply" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:122); "When Task 5 fell back and this task was skipped" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:163); "and any other file under `RP/renderings` that the trial run changed" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:26); "and any other file under `RP/renderings` that the trial run changed;" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/source.md:216); "with open(f"{OUT}/{sample}-{variant}.md", "w", encoding="utf-8") as fh:" (.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py:349); "The executor halts on a task whose bullets are not met, so every bullet of a task that can end in the fallback must be reachable on that path." (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/source.md:222); "lists no path outside the allowed files" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:251); "Run from the root it prints `grep: ./artifacts/*.log: No such file or directory` and exits 2" (.dev/reflect/pre-designSpecRev1-20261221210822/adversarial/adversarial/invariant-probe.md:13); "the managed FINAL can return `issues` and the run ends in `E-ARCHIVE-BLOCKED` on all three fallback paths" (.dev/reflect/pre-designSpecRev1-20261221210822/adversarial/adversarial/invariant-probe.md:34); "A skipped task passes the executor's per-task review." (.dev/reflect/pre-designSpecRev1-20261221210822/adversarial/adversarial/invariant-probe.md:35)
- **Grade:** Blocking (Decision: the acceptance checks of Tasks 3, 4, 5 and 7 and the Task 6 and T6 entries; Safety: the restore boundary and the Task 10 scope check)
- **Classification:** regression
- **Classification rationale:** contradicts an acceptance criterion or an explicit constraint of the plan or its spec (regression signal); sources V1.F2, V2.F2, V2.F3, V3.F1, V3.F2, INV-101, INV-122, INV-123.
- **Claim:** Four defects on the fallback paths edit the same plan lines and are one finding. (a) A Task 3 self-test difference skips Tasks 4 to 7 (plan:96) while plan:26 keeps the `PLAN` path fix of Task 6 and plan:242 reports T6 fixed; if Task 6 runs, plan:142 ("only when Task 5 did not fall back") is true because Task 5 never ran, and row 2.5 is edited against plan:26. (b) A Task 4 trial-run stop leaves Task 5 (a `render.py` run, bullets plan:133 to plan:135, "taken here" at plan:136) and Task 7 with no skip rule. (c) Success bullets and fallback bullets are not exclusive in Tasks 3, 4 and 7 (plan:95 against plan:96; plan:118 against plan:122, which exempts only "the bullets above that need the edits"; plan:160 to plan:162 against plan:163). (d) The restore list restores only files "that the trial run changed", but the Task 5 re-render also writes under `renderings` (`render.py:349`, `:359`, `:406`), so plan:136 ("no other file changed") and the Task 10 scope bullet (plan:251) fail.
- **Default remediation:** One rewrite at 13 sites (E1 to E13), applied in one blocking pass by one reviser as one fix map line for M-02. E5 (plan:121) and the sentence appended to the E6 bullet belong to M-03; the recount clause of plan:128 and the plan:134 ending belong to M-04. Every text replaces or extends the plan text named in its label. The research folder is written out in full in every command (`RP/` is not written in a new command).

E1 (plan:21, append after "no verbatim text changes."):
The stop rule below goes beyond `./source.md` section 8.6 in one place and beyond section 8.1 in another: its restore list also covers a file that the Task 5 re-render changed, not only one that the trial run changed, because Task 5 states that no other file changed; and Task 8 reads 'a skipped task counts as met' where `./source.md` section 8.1 names Task 5, 6 or 7.

E2 (plan:26, replace the whole bullet; carries M-06 and the plan:26 half of M-07):
- Stop rule and fallback for the research chain (Tasks 3 to 7). A stop trigger is any of these: the count self-test of Task 3 prints a difference; the trial run of Task 4 changes any file, exits with a status other than 0 or leaves no `N body lines` line in `./artifacts/t4-probe.log`; in Task 5, the render run exits with a status other than 0, the per-file gate shows anything other than `7 7`, `2 2` and `3 3` for the three variant C files, the status check lists a path other than those three files, `tools/render.py` and `tools/validate.py`, `validate.py` does not print `FAILURES: 0`, `validate.py --selftest` does not print `SELFTEST OK missed=0`, or `count.py --selftest` still prints a difference after the recount rule; or a recount in Task 5 moves a number that `RP/measurements.md` or `RP/recommendation.md` cite. A failed README gate in Task 6 is not a stop trigger: its hand edit of the same five lines applies and the chain goes on. When a trigger fires, the task that found it makes no further edit or run of its own text and does three things in this order. First, it restores exactly these paths with `git checkout HEAD -- <path>` (from HEAD, because a plain checkout reads the index): `RP/renderings/tools/render.py`, `RP/renderings/tools/validate.py`, `RP/variants/variant-c-reviewer-first.md`, `RP/renderings/large-variant-c.md`, `RP/renderings/pr951-variant-c.md`, `RP/renderings/small-variant-c.md`, `RP/measurements-tools/counts.json` when the recount ran, and every other path that `git diff HEAD --name-only -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings` prints, whether the trial run of Task 4 or the re-render of Task 5 changed it (an untracked file is reported and never deleted). Second, it runs the closing check, `git diff HEAD --name-only -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/counts.json`, which must print nothing (the paths are spelled out in full, because git prints nothing and exits 0 for a path that does not exist, so a shorthand would pass for the wrong reason); when it prints a path, the task restores that path with `git checkout HEAD --` and runs the check again; right after the check printed nothing, the task appends the line `closing check: 0 paths` to its own stop log, which is `./artifacts/t3-selftest.log`, `./artifacts/t4-probe.log` or `./artifacts/t5-validate.log`. Third, it appends one line `FALLBACK: Task <n>: <reason>` as the last line of that log; that line is the stop reason and the test every later task uses, and each skip bullet cites it by `path:line`. The marker command is `grep -l '^FALLBACK:' .dev/tasks/*/TASK-WF-designSpecRev1-20261221-210251/artifacts/*.log`, run from the repository root with the package pattern of the allowed files (no `to-do` prefix, so it works while the package sits under `to-do` or `done`): it prints the name of each stop log that holds a `FALLBACK:` line, exits 0 when it prints a name and 1 when it prints none, and always has a file to search because the Task 1 logs exist; the chain took the fallback when it prints a name. Exit status 2 means a wrong path (the folder was not found), never 'no fallback': correct the path and run the command again. Tasks 4, 5 and 7 each run the marker command first and are skipped entirely when it prints a log name. Task 6 runs on every path: after a fallback it makes only the `PLAN` path fix in `write_readme.py` and regenerates the README (row 2.5 untouched, gate `4 4`), and it edits row 2.5 only when the marker command prints nothing. Tasks 8 to 11 run on every path. A skipped task writes nothing and counts as met for every `Depends on` line. Keep the edits of Task 2 (`t10facts.sh`) and Task 3 (`count.py`) and the `PLAN` path fix of Task 6; leave README row 2.5, `build_recommendation.py` and `recommendation.md` unchanged. Task 10 then writes the answers for T1, T2 and T7 from the fallback drafts of the merged requirements section 'Stop rule and fallback', each opened with one sentence saying the fix was attempted (when the Task 3 count self-test stopped the chain: that the fix was not started), what stopped it, and that the issue's strict-check step is therefore open. Never answer silently. A recount trigger also appends one line `DECISION NEEDED: <number> moved from <old> to <new>` to `./artifacts/t5-validate.log` after its `closing check:` line and before its `FALLBACK:` line, edits neither `RP/measurements.md` nor `RP/recommendation.md`, and otherwise takes the same fallback. A fallback or that stop ends the research chain only: Tasks 8, 9, 10 and 11 still run.

E3 (plan:96, Task 3 bullet 2, replace; the bullets at plan:95 and plan:98 stay word for word):
- When the self-test printed a difference (a research finding, found before any re-render): the difference lines are saved in `./artifacts/t3-selftest.log`, followed by the lines `closing check: 0 paths` and `FALLBACK: Task 3: count self-test difference` (the last line of that log), `counts.json` is never regenerated, nothing needs restoring yet, and the research chain takes the fallback of the Constraints; the first bullet does not apply, and the `FALLBACK:` line of `./artifacts/t3-selftest.log`, cited by `path:line`, is the evidence for this bullet.

E4 (Task 4 paragraph, plan:106, insert as the FIRST sentence, before "Work in"):
Run the marker command of the Constraints first and skip this task entirely when it prints a log name.

E6, M-02 part (plan:122, replace the whole bullet; the M-03 sentence is appended to it in the Medium pass):
- When the marker command of the Constraints prints a log name, the `FALLBACK:` line of that stop log, cited by `path:line`, is the evidence: it is the stop reason, and the line `closing check: 0 paths` above it shows that the paths of the restore list had no diff against HEAD when the stop happened. If the line is in `./artifacts/t3-selftest.log` or `./artifacts/t4-probe.log`, the bullets above that need the trial run or the edits do not apply.

E7, M-02 part (Task 5 paragraph, plan:128, insert as the FIRST sentence, before "Run `uv run python"):
Run the marker command of the Constraints first and skip this task entirely when it prints a log name.

E8 (plan:136, replace the whole bullet):
- When the chain took the fallback (this task, Task 3 or Task 4 wrote a `FALLBACK:` line): that line, cited by `path:line`, is the stop reason (a recount stop also has its `DECISION NEEDED:` line above it), the line `closing check: 0 paths` of the same log shows that the paths of the restore list had no diff against HEAD, and the bullets above that need the re-render do not apply.

E9 (plan:142, Task 6): replace "(only when Task 5 did not fall back)" with:
(only when the marker command of the Constraints prints no log name; this task runs on every path)
Plan:147 stays: its `4 4` clause already reads "when the fallback left row 2.5 alone".

E10 (plan:155, Task 7): replace "Skip this task entirely when Task 5 fell back." with:
Run the marker command of the Constraints first and skip this task entirely when it prints a log name.

E11 (plan:163, replace the whole bullet):
- When the marker command printed a log name and this task was skipped: the bullets above do not apply, the stop reason is the `FALLBACK:` line of that stop log, cited by `path:line` (`./artifacts/t3-selftest.log`, `./artifacts/t4-probe.log` or `./artifacts/t5-validate.log`), neither recommendation file shows a diff against HEAD, and `./artifacts/t7-leftovers.md` is not written.

E12 (plan:171, Task 8): replace "(a skipped Task 5, 6 or 7 counts as met)" with:
(a skipped task counts as met)

E13 (plan:242 and plan:249, Task 10):
In plan:242 replace "(Task 4 or Task 5 stopped, or the Task 3 count self-test showed a difference)" with:
(the marker command of the Constraints prints a log name)
In plan:242 replace "the T3 and T5 entries still say fixed" with:
the T3, T5 and T6 entries still say fixed, because Tasks 2, 3 and 6 run on every path
In plan:249 replace "(or the fallback entries say a fix was attempted and open)" with:
(or the fallback entries say the fix is open)

### Deviation D-03: After a Task 5 stop the restore list undoes the Task 4 edits on purpose (plan:26), so the third and fourth bullets (plan:120, plan:121) are false at t

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:121
- **Mapped tasklist item:** Task 4 (acceptance bullets 3 and 4 and the fallback bullet)
- **Spec section:** source.md section 8.7 (the fallback bullets are judged at the end state)
- **Evidence:** "shows only the lines named above" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:121); "over the two scripts prints one hit in each" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:120); "Edit `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py`" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:142); "tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/TASK-WF-planTheResearchI-20261217-062949.md:116" (.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/write_readme.py:9); "when an AC is unmet at the end state, no evidence for it can be found in the current files or logs, a later change contradicts it" (/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:311); "FINAL `issues` naming a blocking defect at the end state" (/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:286); "STOP `E-ARCHIVE-BLOCKED`; the package stays in `to-do/`" (/home/coder/.claude/skills/sc-implement-protocol/refs/managed-workspace.md:70)
- **Grade:** Medium: the Task 4 bullets at plan:120 and plan:121 are false at the end state after a Task 5 restore, and plan:121's pathspec (the whole renderings/tools folder) also covers write_readme.py, which Task 6 edits on every run; the archive FINAL can return issues
- **Classification:** drift
- **Classification rationale:** omits or loosens something without contradicting an acceptance criterion (drift signal); sources ADV2.R2.P9, ADV3.R2.P13, INV-112.
- **Claim:** After a Task 5 stop the restore list undoes the Task 4 edits on purpose (plan:26), so the third and fourth bullets (plan:120, plan:121) are false at the end state; the managed FINAL returns `issues` when an AC is unmet at the end state or a later change contradicts it (qa.md:311, qa.md:286), and `issues` ends in `E-ARCHIVE-BLOCKED` (managed-workspace.md:70). On every run, plan:121 names the whole `renderings/tools` folder, which also holds `write_readme.py` that Task 6 edits (plan:142), so "shows only the lines named above" is false at the end state even on the success path.
- **Default remediation:** Two edits, applied in the Medium pass after the Blocking pass, on the plan as M-02 left it.

E5 (plan:121, replace the whole bullet; the tab character inside `1	1` is part of the text, keep it):
- `git diff HEAD -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants` shows only the lines named above, and `git diff HEAD --numstat -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md` prints `1	1`.

M-03 sentence (append to the plan:122 bullet that E6 wrote, after its last sentence; it starts with a space):
 If it is in `./artifacts/t5-validate.log`, the restore undid the edits of this task on purpose, so the third and fourth bullets above describe the end of this task and no longer hold.

### Deviation D-04: plan:135 allows a changed `counts.json` when the recount rule ran, but plan:134 needs `count.py --selftest` to print `SELFTEST OK` while the saved out

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:134
- **Mapped tasklist item:** Task 5 (acceptance bullet 2, recount path)
- **Spec section:** source.md section 8.6 (recount rule)
- **Evidence:** "all saved in `./artifacts/t5-validate.log`: no count moved." (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:134); "prints nothing unless the recount rule ran" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:135); "Recount rule: only if the count self-test prints a difference" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:128); "self-test difference: run bare `count.py` once; if a number cited by `measurements.md` or `recommendation.md` moves, stop with a `DECISION NEEDED:` line; else FALLBACK" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/source.md:130)
- **Grade:** Medium: Task 5 bullet 2 (plan:134) needs SELFTEST OK from count.py --selftest, but on the recount path where no cited number moves the saved output is the earlier difference
- **Classification:** drift
- **Classification rationale:** omits or loosens something without contradicting an acceptance criterion (drift signal); sources V1.F4.
- **Claim:** plan:135 allows a changed `counts.json` when the recount rule ran, but plan:134 needs `count.py --selftest` to print `SELFTEST OK` while the saved output is the difference that started the recount. After the bare `count.py` run rewrote `counts.json`, the twelve pairs match by construction (probe INV-116: the branch is dead in practice), so one more self-test run is cheap and decisive.
- **Default remediation:** Two edits, applied in the Medium pass after M-02 has written its opening sentence at plan:128 (E7 owns that sentence only).

Plan:128, recount rule: replace
(a `DECISION NEEDED:` line in `./artifacts/t5-validate.log` and no edit of those two files).
with
(a `DECISION NEEDED:` line in `./artifacts/t5-validate.log` and no edit of those two files); if no cited number moves, run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py --selftest` once more, append its output to `./artifacts/t5-validate.log`, and take the fallback of the Constraints if it still prints a difference.

Plan:134: replace `no count moved.` with:
no cited number moved, and the last saved `count.py --selftest` output is the one that counts.

### Deviation D-05: SOURCE:117 requires `thread-answers.md` to be listed in the result file's artifacts, and plan:242 does not say it

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:242
- **Mapped tasklist item:** Task 10 (answers file and the result file)
- **Spec section:** source.md section 3 (the answers file is listed in the result file's artifacts)
- **Evidence:** "Do not stage this file and post nothing on pull request 1435." (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:242); "listed in the result file's artifacts" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/source.md:117); "write `.dev/issues/1436/result.md` with exactly these three lines and nothing else" (.dev/issues/1436/launch-prompt.md:33); "first delete `.dev/issues/1436/result.md` if it exists" (.dev/issues/1436/launch-prompt.md:19)
- **Grade:** Medium: the answers file is not handed to the result file (SOURCE:117 says it is listed in the result file's artifacts; plan:242 says only "Do not stage this file")
- **Classification:** drift
- **Classification rationale:** omits or loosens something without contradicting an acceptance criterion (drift signal); sources V2.F4.
- **Claim:** SOURCE:117 requires `thread-answers.md` to be listed in the result file's artifacts, and plan:242 does not say it. The launch prompt deletes `result.md` at stage start (launch-prompt.md:19) and writes it last with exactly three lines (launch-prompt.md:33 to :39), so the repair is one hand-off sentence in Task 10, not an acceptance bullet.
- **Default remediation:** One sentence appended at the end of the Task 10 paragraph (plan:242), after "Do not stage this file and post nothing on pull request 1435." and after the E13 and N-14 sentences (the text starts with a space):
 The launch prompt's last step writes `.dev/issues/1436/result.md` after this plan is done, and its `artifacts:` line must list `.dev/issues/1436/thread-answers.md`; the result file has exactly three lines and no note field, so on the fallback path T1, T2 and T7 are named as not fixed only inside `thread-answers.md`. This plan writes no result file.
Wording flag: round2-advocate-3.md writes "that file has three lines and no note field"; its nearest noun is `thread-answers.md` (seven level-two headings), so the text above says "the result file has exactly three lines" (the words of launch-prompt.md:33). The parent may revert this one edit.

### Deviation D-06: The trigger list of plan:26 is not the real trigger set, so an executor can read the same event as a stop or as a halt

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:128
- **Mapped tasklist item:** Constraints stop rule (trigger list)
- **Spec section:** source.md section 8.6 (stop triggers)
- **Evidence:** "Any other deviation: use the fallback of the Constraints." (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:128); "If the exit status is not 0, the log holds no `body lines` line, or the status prints anything" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:106); "The only stop triggers are:" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:26)
- **Grade:** Medium: plan:26 says "The only stop triggers are" four items, while plan:106 (no body lines line, exit status) and plan:128 (validator and self-test failures, "Any other deviation") add more
- **Classification:** drift
- **Classification rationale:** omits or loosens something without contradicting an acceptance criterion (drift signal); sources V1.F3.
- **Claim:** The trigger list of plan:26 is not the real trigger set, so an executor can read the same event as a stop or as a halt. Nothing named rests on the word "only", because each task states its own outcome, so no halt follows.
- **Default remediation:** Carried by edit E2 of M-02: the M-02 text of plan:26 lists every trigger and writes "A stop trigger is any of these" with no "only". The Medium pass has no separate text. It checks that `The only stop triggers are` no longer occurs in the plan and answers `applied` for the id, or declines with the stale-anchor reason if its tool marks the finding stale.

### Deviation D-07: plan:96 says Task 4 is skipped after a Task 3 self-test difference, so the fix for T1, T2 and T7 was never started; plan:26 and plan:249 still say "at

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:242
- **Mapped tasklist item:** Constraints and Task 10 (opening sentence of the fallback answers)
- **Spec section:** merged-requirements Stop rule and fallback (what the answers say)
- **Evidence:** "the T1, T2 and T7 entries use the fallback drafts and the fallback opening sentence of the Constraints instead" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:242); "each opened with one sentence saying the fix was attempted" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:26); "(or the fallback entries say a fix was attempted and open)" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:249); "Tasks 4 to 7 are skipped" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:96)
- **Grade:** Medium: the opening sentence "the fix was attempted" (plan:26, plan:249) is untrue when the Task 3 count self-test stops the chain, because Task 4 never begins; the coordinator posts that sentence in the T1, T2 and T7 replies
- **Classification:** drift
- **Classification rationale:** omits or loosens something without contradicting an acceptance criterion (drift signal); sources ADV1.R1, ADV1.R2.P1, ADV3.R2.P14.
- **Claim:** plan:96 says Task 4 is skipped after a Task 3 self-test difference, so the fix for T1, T2 and T7 was never started; plan:26 and plan:249 still say "attempted". A false sentence in a public reply on pull request 1435 is content, not form (advocate 3 round 2 P14). The brief names plan:242 as holding "the fix was attempted"; the phrase is not on that line, which reaches it through "the fallback opening sentence of the Constraints".
- **Default remediation:** Carried by edit E2 of M-02 (the clause "when the Task 3 count self-test stopped the chain: that the fix was not started" at plan:26) and by edit E13 of M-02 (plan:249 "or the fallback entries say the fix is open"). Plan:249 sits in E13 because on a Task 3 stop path the fallback entries say "not started", which the old wording "attempted and open" does not match, so the Task 10 bullet would be unmet there. Plan:242 inherits the sentence through "the fallback opening sentence of the Constraints" and needs no edit for M-07. The Medium pass has no separate text: it verifies, and answers `applied` with the reason "already carried by the M-02 text at plan:26 and plan:249" (zero bytes added).

### Deviation D-08: ledger.md:165 (row S, "Start line only") starts the task again with "A1, as today" and no revert, so the trial run runs on the edited `render.py`, rew

- **Location:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:106
- **Mapped tasklist item:** Task 4 (opening sentence, resumed run)
- **Spec section:** source.md section 8.7 (resume after an interrupted task)
- **Evidence:** "Step zero, before any edit and while `.github/PULL_REQUEST_TEMPLATE.md` is still untouched" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:106); "restore the renderings folder with `git checkout HEAD --` on each changed path and take the fallback of the Constraints" (.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md:106); "Else A1, as today." (/home/coder/.claude/skills/sc-implement-protocol/refs/ledger.md:165); "starts the task again on the edited tree" (.dev/reflect/pre-designSpecRev1-20261221210822/adversarial/adversarial/invariant-probe.md:16)
- **Grade:** Medium: a run interrupted inside Task 4 after the edits and resumed starts the task again on the edited tree, so the step-zero trigger "the trial run changes any file" fires falsely and the restore plus fallback lose the whole chain although nothing was wrong
- **Classification:** drift
- **Classification rationale:** omits or loosens something without contradicting an acceptance criterion (drift signal); sources INV-104.
- **Claim:** ledger.md:165 (row S, "Start line only") starts the task again with "A1, as today" and no revert, so the trial run runs on the edited `render.py`, rewrites the variant C files, and step zero (plan:106) restores the correct edits and writes the fallback. Scratch run of the probe: after the Task 4 edits the renderer rewrote the three variant C files (`7 7`, `2 2`, `3 3`) and `git status` listed 5 paths.
- **Default remediation:** One sentence inserted in the Task 4 paragraph (plan:106) after "(called `RP` here)." and before "Step zero,". It is applied in the Medium pass, after E4 has put the marker sentence at the start of the same paragraph:
If `git diff HEAD --name-only -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md` already lists any of these three paths (a resumed run that stopped after its edits), restore the listed paths with `git checkout HEAD -- <path>` first, so that step zero meets the untouched tree.

## Notes (not repaired)

- N-01: Commands name `./artifacts/` paths, but a Bash call starts at the repository root, where that folder does not exist, so the path needs one sentence saying which folder it means. The sentence carries no `to-do/` prefix, because the plan gate forbids an old `.dev/tasks/to-do/` prefix in operational paths.
- N-02: `grep -c` over two files prints one count line per file, so "prints 0" does not say what each line holds.
- N-03: The two halves of the Task 11 Verification instruction disagree: a row exists only for a command that was run, yet its result may be `not run`.
- N-04: The `grep` for `reported` in Task 4 has no stated outcome for any line other than `small-facts.md:38`, and the status output appended to `./artifacts/t4-probe.log` is empty on the success path, so the bullet at plan:118 has no log line to cite for "an empty `git status`".
- N-05: After the edit of Task 3, `def main` moves from line 72 to line 87, so `count.py:72` points at another line. The bullet stays, because quality-gates.md:32 clause (a) requires it inside `Acceptance criteria:` for a task that adds a flag (`--selftest`).
- N-06: The launch prompt asks that an ask end with a `DECISION NEEDED:` line; the recount stop writes such a line to `./artifacts/t5-validate.log` only, so a coordinator reading the final message does not see it.
- N-07: The template heading reads `Skill, command or agent changes (not available yet)` (with commas), and plan:173 writes it without commas. Plan:179 says "the eleven headings above" and does not spell the heading.
- N-08: After the operator removes the cause of a stop and re-runs, the old `FALLBACK:` line still sits in its stop log, so the marker command skips Tasks 4, 5 and 7 again; and a resume after the line is written but before the closing check would skip the check.
- N-09: Task 1 takes its baseline "before the new test file exists", but a resume after the test file was written starts the task again, so `uv run pytest tests/core -q` is recorded with the red heading test inside and the later "no failure that is not in the baseline" gates excuse it for the full-suite command.
- N-10: `git diff HEAD --name-only` prints nothing and exits 0 for a path that does not exist, so a shorthand path such as `RP/renderings` would pass for the wrong reason.
- N-11: The clause "everything under `.claude/` prints nothing" cannot be typed as a command in a session whose launch guard blocks any command that names that folder; the scope check already catches any `.claude` path, so the effect is an ambiguous bullet, not a hole.
- N-12: A bare `git diff HEAD --numstat` lists every changed file of the repository, including the Task 2 and Task 3 edits, so the `1 1` of the variant C file has to be picked out by eye.
- N-13: A stop log ends with whatever came last (`exit status: 1`, `SELFTEST FAILED` or a `DECISION NEEDED:` line), and the managed archive review returns `issues` when a log cited on a task's latest `complete` line shows a failure at its outcome line.
- N-14: After a Task 3 stop the `count.py` self-test difference is a research finding, but the only place it appears is `./artifacts/t3-selftest.log`; Task 10 writes "T3: Fixed" and says nothing of the difference, and the result file has no note field.

## Excluded points

- C-009: V2 F5 (coverage matrix gaps) excluded: it audits the review's own coverage-matrix.json, not the plan; every omitted topic is in the plan (Task 9 guide, Task 3 twelve pairs, Task 5 numbers, Task 6 generator arguments); audit-trail note only.
- C-011: V1 F6 (drop the Start state bullet of Task 3) excluded: quality-gates.md:32 clause (a) requires the bullet inside `Acceptance criteria:` for a task that adds a flag (Task 3 adds `--selftest`, plan:90); V3 kept it (X-001, 96 percent).
- C-012: V3 F4 (add `Covers: REQ-1436001` to Task 9) excluded: Task 9 has no `Covers:` line and needs none, because the guide example maps to no REQ-1436 id (SOURCE:161) and the gate passes without it; no change and not even a note.
- A-004: One-sentence repair per card, each applied alone, rejected by all three advocates (96 percent): the four fallback defects edit the same lines (plan:21, :26, :96, :118 to :122, :128 to :136, :142, :155 to :163, :242, :249) and collide when applied one by one (plan:142 "only when Task 5 did not fall back" is true after a Task 3 stop); one rewrite, M-02.
- when-prefixes: A "When ..." prefix on every success bullet of Tasks 3, 4, 5 and 7 (advocate 2 round 1, optional hardening) not made: SOURCE:222 asks for the exemption-clause form, the first review accepted it, the reviser prefers narrowing (`remediation.md:89`), and INV-123 is closed by the citable `FALLBACK:` line.
- adv1-note-clause: Advocate 1 "note" clause ("on the fallback path the result file's note must name T1, T2 and T7 as not fixed") not made: result.md has exactly three lines and no note field (`launch-prompt.md:33` to `:39`); the clause comes from `merged-requirements.md:231`, which the launch prompt overrides; M-05 keeps only the hand-off sentence.
- adv2-grep-s-l: Advocate 2 marker `grep -s -l '^FALLBACK:'` over the three named logs, read by printed names, not used: it exits 2 whenever one listed log is missing, which is the normal case on the success path (advocate 3 ran it), so its status is a trap against plan:29 ("Read the exit status of a command"); replaced by the package glob.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 106` = 0.00
- Zero-drop flag: the evidence validators (two agents, one share each) dropped 0 of 106 citations; a zero-drop pass is suspect by the validator's own contract, so their notes are kept in `artifacts/evidence-validation.json`.

## Recommendations

### Recommendation R-001: Repair M-01 in the plan

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md
- **Change:** Replace the whole bullet 4 of Task 1 (plan:70) with the following text, and run the new command from the repository root:
- `git diff --stat origin/integration -- tests/core/test_default_branch_agreement.py tests/core/test_pr_template_launch_contexts.py` prints nothing, and `git diff --cached --name-only -- . ':(exclude).dev/tasks'` prints nothing (the package folders under `.dev/tasks` may already be staged, because the executor keeps `.dev/tasks` staged and Task 1 writes into this package; a staged path outside `.dev/tasks`, for example from the folder that `make sync-dev` fills, is a deviation).
- **Verifier:** Read the repaired Task 1: bullet 4 uses `git diff --cached --name-only -- . ':(exclude).dev/tasks'`; run it from the repository root once and read the exit code and the empty output.
- **Linked deviation(s):** D-01
- **Priority:** P0

### Recommendation R-002: Repair M-02 in the plan

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md
- **Change:** One rewrite at 13 sites (E1 to E13), applied in one blocking pass by one reviser as one fix map line for M-02. E5 (plan:121) and the sentence appended to the E6 bullet belong to M-03; the recount clause of plan:128 and the plan:134 ending belong to M-04. Every text replaces or extends the plan text named in its label. The research folder is written out in full in every command (`RP/` is not written in a new command).

E1 (plan:21, append after "no verbatim text changes."):
The stop rule below goes beyond `./source.md` section 8.6 in one place and beyond section 8.1 in another: its restore list also covers a file that the Task 5 re-render changed, not only one that the trial run changed, because Task 5 states that no other file changed; and Task 8 reads 'a skipped task counts as met' where `./source.md` section 8.1 names Task 5, 6 or 7.

E2 (plan:26, replace the whole bullet; carries M-06 and the plan:26 half of M-07):
- Stop rule and fallback for the research chain (Tasks 3 to 7). A stop trigger is any of these: the count self-test of Task 3 prints a difference; the trial run of Task 4 changes any file, exits with a status other than 0 or leaves no `N body lines` line in `./artifacts/t4-probe.log`; in Task 5, the render run exits with a status other than 0, the per-file gate shows anything other than `7 7`, `2 2` and `3 3` for the three variant C files, the status check lists a path other than those three files, `tools/render.py` and `tools/validate.py`, `validate.py` does not print `FAILURES: 0`, `validate.py --selftest` does not print `SELFTEST OK missed=0`, or `count.py --selftest` still prints a difference after the recount rule; or a recount in Task 5 moves a number that `RP/measurements.md` or `RP/recommendation.md` cite. A failed README gate in Task 6 is not a stop trigger: its hand edit of the same five lines applies and the chain goes on. When a trigger fires, the task that found it makes no further edit or run of its own text and does three things in this order. First, it restores exactly these paths with `git checkout HEAD -- <path>` (from HEAD, because a plain checkout reads the index): `RP/renderings/tools/render.py`, `RP/renderings/tools/validate.py`, `RP/variants/variant-c-reviewer-first.md`, `RP/renderings/large-variant-c.md`, `RP/renderings/pr951-variant-c.md`, `RP/renderings/small-variant-c.md`, `RP/measurements-tools/counts.json` when the recount ran, and every other path that `git diff HEAD --name-only -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings` prints, whether the trial run of Task 4 or the re-render of Task 5 changed it (an untracked file is reported and never deleted). Second, it runs the closing check, `git diff HEAD --name-only -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/counts.json`, which must print nothing (the paths are spelled out in full, because git prints nothing and exits 0 for a path that does not exist, so a shorthand would pass for the wrong reason); when it prints a path, the task restores that path with `git checkout HEAD --` and runs the check again; right after the check printed nothing, the task appends the line `closing check: 0 paths` to its own stop log, which is `./artifacts/t3-selftest.log`, `./artifacts/t4-probe.log` or `./artifacts/t5-validate.log`. Third, it appends one line `FALLBACK: Task <n>: <reason>` as the last line of that log; that line is the stop reason and the test every later task uses, and each skip bullet cites it by `path:line`. The marker command is `grep -l '^FALLBACK:' .dev/tasks/*/TASK-WF-designSpecRev1-20261221-210251/artifacts/*.log`, run from the repository root with the package pattern of the allowed files (no `to-do` prefix, so it works while the package sits under `to-do` or `done`): it prints the name of each stop log that holds a `FALLBACK:` line, exits 0 when it prints a name and 1 when it prints none, and always has a file to search because the Task 1 logs exist; the chain took the fallback when it prints a name. Exit status 2 means a wrong path (the folder was not found), never 'no fallback': correct the path and run the command again. Tasks 4, 5 and 7 each run the marker command first and are skipped entirely when it prints a log name. Task 6 runs on every path: after a fallback it makes only the `PLAN` path fix in `write_readme.py` and regenerates the README (row 2.5 untouched, gate `4 4`), and it edits row 2.5 only when the marker command prints nothing. Tasks 8 to 11 run on every path. A skipped task writes nothing and counts as met for every `Depends on` line. Keep the edits of Task 2 (`t10facts.sh`) and Task 3 (`count.py`) and the `PLAN` path fix of Task 6; leave README row 2.5, `build_recommendation.py` and `recommendation.md` unchanged. Task 10 then writes the answers for T1, T2 and T7 from the fallback drafts of the merged requirements section 'Stop rule and fallback', each opened with one sentence saying the fix was attempted (when the Task 3 count self-test stopped the chain: that the fix was not started), what stopped it, and that the issue's strict-check step is therefore open. Never answer silently. A recount trigger also appends one line `DECISION NEEDED: <number> moved from <old> to <new>` to `./artifacts/t5-validate.log` after its `closing check:` line and before its `FALLBACK:` line, edits neither `RP/measurements.md` nor `RP/recommendation.md`, and otherwise takes the same fallback. A fallback or that stop ends the research chain only: Tasks 8, 9, 10 and 11 still run.

E3 (plan:96, Task 3 bullet 2, replace; the bullets at plan:95 and plan:98 stay word for word):
- When the self-test printed a difference (a research finding, found before any re-render): the difference lines are saved in `./artifacts/t3-selftest.log`, followed by the lines `closing check: 0 paths` and `FALLBACK: Task 3: count self-test difference` (the last line of that log), `counts.json` is never regenerated, nothing needs restoring yet, and the research chain takes the fallback of the Constraints; the first bullet does not apply, and the `FALLBACK:` line of `./artifacts/t3-selftest.log`, cited by `path:line`, is the evidence for this bullet.

E4 (Task 4 paragraph, plan:106, insert as the FIRST sentence, before "Work in"):
Run the marker command of the Constraints first and skip this task entirely when it prints a log name.

E6, M-02 part (plan:122, replace the whole bullet; the M-03 sentence is appended to it in the Medium pass):
- When the marker command of the Constraints prints a log name, the `FALLBACK:` line of that stop log, cited by `path:line`, is the evidence: it is the stop reason, and the line `closing check: 0 paths` above it shows that the paths of the restore list had no diff against HEAD when the stop happened. If the line is in `./artifacts/t3-selftest.log` or `./artifacts/t4-probe.log`, the bullets above that need the trial run or the edits do not apply.

E7, M-02 part (Task 5 paragraph, plan:128, insert as the FIRST sentence, before "Run `uv run python"):
Run the marker command of the Constraints first and skip this task entirely when it prints a log name.

E8 (plan:136, replace the whole bullet):
- When the chain took the fallback (this task, Task 3 or Task 4 wrote a `FALLBACK:` line): that line, cited by `path:line`, is the stop reason (a recount stop also has its `DECISION NEEDED:` line above it), the line `closing check: 0 paths` of the same log shows that the paths of the restore list had no diff against HEAD, and the bullets above that need the re-render do not apply.

E9 (plan:142, Task 6): replace "(only when Task 5 did not fall back)" with:
(only when the marker command of the Constraints prints no log name; this task runs on every path)
Plan:147 stays: its `4 4` clause already reads "when the fallback left row 2.5 alone".

E10 (plan:155, Task 7): replace "Skip this task entirely when Task 5 fell back." with:
Run the marker command of the Constraints first and skip this task entirely when it prints a log name.

E11 (plan:163, replace the whole bullet):
- When the marker command printed a log name and this task was skipped: the bullets above do not apply, the stop reason is the `FALLBACK:` line of that stop log, cited by `path:line` (`./artifacts/t3-selftest.log`, `./artifacts/t4-probe.log` or `./artifacts/t5-validate.log`), neither recommendation file shows a diff against HEAD, and `./artifacts/t7-leftovers.md` is not written.

E12 (plan:171, Task 8): replace "(a skipped Task 5, 6 or 7 counts as met)" with:
(a skipped task counts as met)

E13 (plan:242 and plan:249, Task 10):
In plan:242 replace "(Task 4 or Task 5 stopped, or the Task 3 count self-test showed a difference)" with:
(the marker command of the Constraints prints a log name)
In plan:242 replace "the T3 and T5 entries still say fixed" with:
the T3, T5 and T6 entries still say fixed, because Tasks 2, 3 and 6 run on every path
In plan:249 replace "(or the fallback entries say a fix was attempted and open)" with:
(or the fallback entries say the fix is open)
- **Verifier:** Read the repaired plan: the marker command uses the package glob and its exit status 2 is documented, every stop task appends `closing check: 0 paths`, each skip bullet cites a `FALLBACK:` line by `path:line`, the restore list covers the re-render files, Task 6 runs on every path; then re-run the plan gate.
- **Linked deviation(s):** D-02
- **Priority:** P0

### Recommendation R-003: Repair M-03 in the plan

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md
- **Change:** Two edits, applied in the Medium pass after the Blocking pass, on the plan as M-02 left it.

E5 (plan:121, replace the whole bullet; the tab character inside `1	1` is part of the text, keep it):
- `git diff HEAD -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants` shows only the lines named above, and `git diff HEAD --numstat -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md` prints `1	1`.

M-03 sentence (append to the plan:122 bullet that E6 wrote, after its last sentence; it starts with a space):
 If it is in `./artifacts/t5-validate.log`, the restore undid the edits of this task on purpose, so the third and fourth bullets above describe the end of this task and no longer hold.
- **Verifier:** Read the repaired Task 4: the diff bullet names the two scripts and the fallback bullet says the end-state condition.
- **Linked deviation(s):** D-03
- **Priority:** P1

### Recommendation R-004: Repair M-04 in the plan

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md
- **Change:** Two edits, applied in the Medium pass after M-02 has written its opening sentence at plan:128 (E7 owns that sentence only).

Plan:128, recount rule: replace
(a `DECISION NEEDED:` line in `./artifacts/t5-validate.log` and no edit of those two files).
with
(a `DECISION NEEDED:` line in `./artifacts/t5-validate.log` and no edit of those two files); if no cited number moves, run `uv run python .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/measurements-tools/count.py --selftest` once more, append its output to `./artifacts/t5-validate.log`, and take the fallback of the Constraints if it still prints a difference.

Plan:134: replace `no count moved.` with:
no cited number moved, and the last saved `count.py --selftest` output is the one that counts.
- **Verifier:** Read the repaired Task 5: the recount rule re-runs `count.py --selftest` and bullet 2 reads the last saved output.
- **Linked deviation(s):** D-04
- **Priority:** P1

### Recommendation R-005: Repair M-05 in the plan

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md
- **Change:** One sentence appended at the end of the Task 10 paragraph (plan:242), after "Do not stage this file and post nothing on pull request 1435." and after the E13 and N-14 sentences (the text starts with a space):
 The launch prompt's last step writes `.dev/issues/1436/result.md` after this plan is done, and its `artifacts:` line must list `.dev/issues/1436/thread-answers.md`; the result file has exactly three lines and no note field, so on the fallback path T1, T2 and T7 are named as not fixed only inside `thread-answers.md`. This plan writes no result file.
Wording flag: round2-advocate-3.md writes "that file has three lines and no note field"; its nearest noun is `thread-answers.md` (seven level-two headings), so the text above says "the result file has exactly three lines" (the words of launch-prompt.md:33). The parent may revert this one edit.
- **Verifier:** Read the repaired Task 10: one sentence hands `thread-answers.md` to the `artifacts:` line of `result.md` and says the result file has exactly three lines.
- **Linked deviation(s):** D-05
- **Priority:** P1

### Recommendation R-006: Repair M-06 in the plan

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md
- **Change:** Carried by edit E2 of M-02: the M-02 text of plan:26 lists every trigger and writes "A stop trigger is any of these" with no "only". The Medium pass has no separate text. It checks that `The only stop triggers are` no longer occurs in the plan and answers `applied` for the id, or declines with the stale-anchor reason if its tool marks the finding stale.
- **Verifier:** Read the repaired Constraints: every trigger is listed and the word 'only' is gone.
- **Linked deviation(s):** D-06
- **Priority:** P1

### Recommendation R-007: Repair M-07 in the plan

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md
- **Change:** Carried by edit E2 of M-02 (the clause "when the Task 3 count self-test stopped the chain: that the fix was not started" at plan:26) and by edit E13 of M-02 (plan:249 "or the fallback entries say the fix is open"). Plan:249 sits in E13 because on a Task 3 stop path the fallback entries say "not started", which the old wording "attempted and open" does not match, so the Task 10 bullet would be unmet there. Plan:242 inherits the sentence through "the fallback opening sentence of the Constraints" and needs no edit for M-07. The Medium pass has no separate text: it verifies, and answers `applied` with the reason "already carried by the M-02 text at plan:26 and plan:249" (zero bytes added).
- **Verifier:** Read the repaired Constraints and Task 10: the Task 3 stop path says the fix was not started.
- **Linked deviation(s):** D-07
- **Priority:** P1

### Recommendation R-008: Repair M-08 in the plan

- **File:** .dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md
- **Change:** One sentence inserted in the Task 4 paragraph (plan:106) after "(called `RP` here)." and before "Step zero,". It is applied in the Medium pass, after E4 has put the marker sentence at the start of the same paragraph:
If `git diff HEAD --name-only -- .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/render.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/tools/validate.py .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/variants/variant-c-reviewer-first.md` already lists any of these three paths (a resumed run that stopped after its edits), restore the listed paths with `git checkout HEAD -- <path>` first, so that step zero meets the untouched tree.
- **Verifier:** Read the repaired Task 4: a resumed run restores the three named paths from HEAD before the trial run.
- **Linked deviation(s):** D-08
- **Priority:** P1
