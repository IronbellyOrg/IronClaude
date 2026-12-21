```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.73
citations_total: 53
citations_revalidated: 53
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the second automatic review of the implementation plan for issue 1550 (a fast release-testing path that runs only the safety tests), done before any code is written. The plan was rebuilt after the first review failed it. Two reviewers on different models read the new plan, their reports were debated and merged, an independent fault check probed the result, and every file and line this report cites was checked again.
What each answer does: No answer needed for this report itself; the repair of the plan that follows it fixes the blocking findings in a copy of the plan, and the owner's two open decisions in the plan (files outside the issue's list, no pipeline test) stay as they are.
Risks: as written, the plan would let the fast filing loop run past its rows and file junk issues on GitHub, skip the issue's full regression run, keep one check that cannot run, and let the release pipeline report or choose the wrong test mode in two cases. Each needs a short change to the plan text, not a new design.

## Summary

- Verdict: the plan has blocking defects: 5 blocking findings of 16 (6 Medium, 5 Notes; merged card `adversarial/merged-card.md`).
- The new plan fixes all six blocking findings of the first review in substance: owner extras, size report, pipeline test gap, allowed files, `--tests` override and the mode line guard (both reviewers and both debate advocates agree; the fault check confirms the owner-extras guard and the fast verdict path in `adversarial/adversarial/invariant-probe.md` INV-016 and INV-024).
- Coverage: Pass 1 parsed 0 requirement ids; Pass 2 inferred 12 rows from `source.md`; 9 matched by containment (`coverage_pct_union` 0.75; `coverage_pct` null). The three unmatched rows are carried by the plan in substance (Task 6, decision D2, Task 5). `coverage_degraded: parsed-sparse` forced Tier 2.
- Tier 2: panel engine (`@wonsol`), 2 reviewers (sonnet slot analyzer, haiku slot qa); adversarial merge `merge_method: adversarial`; diff-point agreement 11 of 12 (0.9167, above 0.80), but convergence is blocked by one HIGH unaddressed invariant (INV-018), which became blocking finding F4.
- Best-practice grade: 3 of 5 (the plan follows the build-small reuse rules, grounds every task in real files and asks the owner before leaving the issue's file list; it misses one script step, the issue's regression gate and two pipeline mode rules, and keeps one check that cannot run).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "read the catalogue's safety column via common.sh, no list of row ids in a script" | .dev/tasks/to-do/TASK-WF-issue1550Release-20261220-163412/source.md:1 | containment 0.83, Task 1 |
| INF-002 | "no new test file, one small test per behaviour in the existing test files" | source.md:1 | containment 0.78, Task 1 |
| INF-003 | "the fast verdict must use the same saved selection without adding the excluded rows back through this extra-row path" | source.md:7 | containment 0.67, Task 3 |
| INF-004 | "The plan must produce these counts and say where they come from." | source.md:8 | none (0.29; carried by Task 6) |
| INF-005 | "The plan must record this gap and the owner's options before approval." | source.md:9 | none (0.38; carried by decision D2) |
| INF-006 | "Every other file the plan touches must be named for the owner's approval." | source.md:10 | containment 0.67, Task 4 |
| INF-007 | "`/sc:release-pipeline --tests fast\|full` overrides it." | source.md:11 | containment 0.86, Task 4 |
| INF-008 | "with a fix for F1 that drops excluded rows, a hand edit of the mode line from full to fast would remove filed, failing rows from the verdict" | source.md:12 | containment 0.60, Task 1 |
| INF-009 | "the user guide states the old usage (docs/user-guide/commands.md:468, 828-837, 845; docs/user-guide/flags.md:283-287)" | source.md:16 | containment 1.0, Task 6 |
| INF-010 | "the G01 release-test step expects the old usage line (docs/testing/release/G01-routing-help.md:188)" | source.md:17 | containment 0.79, Task 6 |
| INF-011 | "a fast selection with zero safety rows would let `record.sh build` print PASS over no rows (record.sh:528-530)" | source.md:18 | containment 0.69, Task 1 |
| INF-012 | "the pipeline rule left the tag `v` prefix, the no-tag case and an unknown mode open" | source.md:18 | none (0.50; carried by Task 5 and `tests_mode`) |

## Findings (gap registry)

UC-1 classifies plan gaps, not executed deviations; each finding carries its grade and basis. Full evidence, consequence and fix for every finding: `adversarial/merged-card.md`.

### F1: Fast filing keeps the old row count (Blocking, Missing)
- Location: plan Task 2 (plan line 58); `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:501` sets `total` before `read_subs` at `file-tests.sh:508`; the loops at `file-tests.sh:511-519` and `file-tests.sh:547-548` run `i < total`.
- Effect: after the selection the loops read past the safety rows; `create_row` (`file-tests.sh:526`) would file a `[TEST null] null` issue on GitHub. Plan lines 63 and 68 fail as written (`src/superclaude/agents/reflect-reviewer.md:124`).
- Fix: count `total` again after `select_rows`.

### F2: The issue's regression gate is not required by any task (Blocking, Missing)
- Location: plan Task 6 criteria (plan lines 142-146); the issue names the gate (`artifacts/issue-1550.md:104`, `artifacts/issue-1550.md:113-117`); the executor's lint and test runs never change its verdict (`src/superclaude/skills/sc-implement-protocol/SKILL.md:178-192`).
- Fix: Task 6 requires the release-testing pytest command with `tests/release_prep/`, the full `uv run pytest`, `make lint` and `make verify-sync`.

### F3: Task 2 criterion 3 cannot run as written (Blocking, Decision)
- Location: plan line 69 names `/sc:release-testing --tests full`; the command gets only `--fast`, and only in Task 4 (plan line 95); Task 2 depends only on Task 1 (plan line 53).
- Fix: Task 2 states the script-level refusals; Task 4 states the command-level stop.

### F4: The pipeline reads the parent's mode without the carriage-return rule (Blocking, Decision; INV-018)
- Location: plan line 115 (no carriage-return clause) against plan line 36 (`tests_mode` ignores one); the parent body's task-list boxes (`src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md:10-11`, `templates/parent-body.md:23`) can be ticked on the web.
- Effect: a fast parent read as full; testing runs fast and the result says `tests: full`, against `artifacts/issue-1550.md:25`.
- Fix: Task 5 uses the same reading rule as `tests_mode`.

### F5: An open fast parent sets the mode of a minor or major release (Blocking, Decision; INV-019)
- Location: plan line 115 lets the parent's mode win whenever `--tests` is absent; plan line 120 states the issue's rule without that exception; the issue's acceptance criterion: `artifacts/issue-1550.md:39`.
- Fix: compare the parent's mode with the mode the pipeline would pick and stop on any difference.

### F6 to F16 (not blocking)
- F6 (Medium): three filing tests where the issue's test plan names one combined test (plan lines 61-64; `artifacts/issue-1550.md:110`, `artifacts/issue-1550.md:76`).
- F7 (Medium): `docs/user-guide/commands.md:839` says a flag with no value stops; Task 6 does not name that line (plan line 136).
- F8 (Medium): a fast parent reads as full to a person (`src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md:8-11`).
- F9 (Medium): no reuse list for the pull request (`artifacts/issue-1550.md:81`) and no check against the 300-line estimate (`artifacts/issue-1550.md:95`).
- F10 (Medium, INV-007): the `mode_conflict` error row (plan line 95) does not match its ways out to its causes; `read_subs` keeps closed sub-issues (`src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:298-301`); the guard also refuses `post --decision NO-GO` (`src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:886`).
- F11 (Medium, INV-020): fast mode leaves nothing to waive (`src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:517`) yet the stop questions offer waiving (`src/superclaude/skills/sc-release-testing-protocol/SKILL.md:86`, `src/superclaude/skills/sc-release-testing-protocol/refs/run.md:47`).
- F12 (Note): `docs/developer-guide/release-pipeline.md:76` is not named in decision D1 (plan line 22).
- F13 (Note, INV-003): `select_rows` must write its own copy of `$SUBS`; `build_rows` writes `subs.json` at `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:660`.
- F14 (Note, INV-005): plan line 77's "only ids outside the catalogue" is inexact (`src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:666-674`).
- F15 (Note, INV-013): no release testing output names the mode (`src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:1015-1018`).
- F16 (Note, INV-021): the catalogue is read at `rows` and at `build` (`src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:245-247`).

## Inferred-claim audit

- citations_inferred: 0. Every finding rests on a cited file and line of the plan, the scripts, the saved issue or the skill files.
- Evidence validator: 53 citations re-read (10 `source.md` lines, 14 plan lines or ranges, 8 saved-issue lines or ranges, 21 repository file:line references), 53 held, 0 dropped, no wrong line number; the six citations the pre-check flagged (files outside the input snapshot) all held. A zero-drop pass is recorded as `zero_drop_flag: true` for spot checks, not as proof.
- One sentence was narrowed on the validator's advice: the Summary now cites INV-016 and INV-024 only for the owner-extras guard and the fast verdict path.

## Recommendations

### Recommendation R-001: Repair Task 2 (recount and the runnable checks)
- File: the plan, Task 2 and Task 4.
- Change: after `select_rows`, count `total` again; replace criterion 3 with the script-level `mode_conflict` checks and move the command-level check to Task 4.
- Verify: a re-review finds F1 and F3 closed.

### Recommendation R-002: Add the regression gate to Task 6
- File: the plan, Task 6 acceptance criteria.
- Change: require the issue's regression gate commands.
- Verify: Task 6's criteria name `uv run pytest`, `make lint` and `make verify-sync` with the release-testing command.

### Recommendation R-003: Make the pipeline's mode rule match the script and the issue
- File: the plan, Task 5.
- Change: read the mode line with the carriage-return rule of `tests_mode`; stop when the open parent's mode differs from the mode the pipeline would pick, with or without `--tests`.
- Verify: a re-review finds F4 and F5 closed.
