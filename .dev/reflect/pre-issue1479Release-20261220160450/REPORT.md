```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.76
citations_total: 152
citations_revalidated: 151
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the advisory review of the 12-task plan for issue 1479 (release testing runs its live-session tests itself), checked against the plan's source and `.dev/issues/1479/design.md`. Two reviewers on different models read the plan, a debate merged their findings, and every citation was re-read.
What each answer does: No answer needed. The workflow routes the findings itself; with 12 blocking findings at the first review it rebuilds the plan from a new source that lists them.
Risks: building from this plan as written would break existing tests that no task updates, leave a person-step sentence in `refs/promote.md`, and run two live sessions against the real logged-in `gh` with permission prompts off.

## Inferred requirements (Pass 2)

The source is one prose line, so no requirement ids were parsed; 18 rows were inferred. Coverage over the union: 15 of 18 (0.8333); unmapped: INF-002, INF-003, INF-018. All 18 quotes matched `source.md:1` on re-read, so nothing was dropped and no coverage figure changed.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Build exactly the design in .dev/issues/1479/design.md (written by /sc:design on this branch; its proofs are in .dev/issues/1479/proof/). | source.md:1 | MATCH; tasks: T9 |
| INF-002 | Build small: the issue's 'Build small' section binds the plan | source.md:1 | MATCH; tasks: unmapped |
| INF-003 | never follow sc-iteration-plan or sc-iteration-clickup | source.md:1 | MATCH; tasks: unmapped |
| INF-004 | scripts/common.sh, scripts/file-tests.sh, scripts/run-test.sh | source.md:1 | MATCH; tasks: T1 |
| INF-005 | new scripts/live-session.sh | source.md:1 | MATCH; tasks: T9 |
| INF-006 | SKILL.md, refs/run.md, refs/helpers.md, refs/result.md | source.md:1 | MATCH; tasks: T5 |
| INF-007 | templates/catalogue.md | source.md:1 | MATCH; tasks: T1 |
| INF-008 | docs/testing/release/ (README.md | source.md:1 | MATCH; tasks: T7 |
| INF-009 | G01-routing-help.md | source.md:1 | MATCH; tasks: T8 |
| INF-010 | G06-pr-git-closeout.md | source.md:1 | MATCH; tasks: T9 |
| INF-011 | G17-session-ccsession.md | source.md:1 | MATCH; tasks: T7 |
| INF-012 | XC-cross-cutting.md | source.md:1 | MATCH; tasks: T2 |
| INF-013 | rehearsal.md line 79 | source.md:1 | MATCH; tasks: T3 |
| INF-014 | CHANGELOG.md [Unreleased] | source.md:1 | MATCH; tasks: T11 |
| INF-015 | the tests named in design section 4.5 | source.md:1 | MATCH; tasks: T6 |
| INF-016 | One small test per behaviour, script behaviour only; no prose-pinning tests. | source.md:1 | MATCH; tasks: T4 |
| INF-017 | Include one implementation task that proves the new script end to end on the test workspace clay/rt-staging-1478 (environment rt-staging-1478): ready, one G06 Tier C entry, the G01 Step 13 and G06 Step 5 rewrites, and A5 Part 2 then Part 3 with the step-file fixes, recording commands and outputs under .dev/issues/1479/proof/. | source.md:1 | MATCH; tasks: T9 |
| INF-018 | read gh issue 1479 on IronbellyOrg/IronClaude with --comments (correction comments win over the body). | source.md:1 | MATCH; tasks: unmapped |

Postscript: no INF row was dropped.

## Verdict

FAIL as a plan to execute: 12 blocking, 7 medium, 2 note (finding_counts `{blocking: 12, label_high: 5, medium: 7, note: 2}`). Merge: `sc-adversarial-protocol`, base reviewer 1 (analyzer, sonnet), convergence 0.9167, status partial (BLOCKED_BY_INVARIANTS: D-012 was a HIGH unaddressed invariant). Full rows with provenance: `adversarial/merged-output.md`; citation check: `artifacts/evidence-validation.md` (1 dropped, not load-bearing; 2 line-off notes).

## Deviations

"Plan" is `.dev/tasks/to-do/TASK-WF-issue1479Release-20261220-155944/TASK-WF-issue1479Release-20261220-155944.md`. The grade at the start of each headline is the grade; the reviewer label is information.

### Deviation D-001: Blocking (Decision): `refs/promote.md` keeps the person-activation sentence
- **Location:** src/superclaude/skills/sc-release-testing-protocol/refs/promote.md:71
- **Mapped tasklist item:** Task 5
- **Spec section:** issue correction "no person activates a template version"
- **Evidence:** promote.md:71 "a person with template admin rights makes it the active version and updates the test workspace"; pinned by tests/skills/test_release_testing_protocol.py:1086
- **Classification:** drift
- **Classification rationale:** a file the change must edit is missing from the plan and the design; Task 5's grep would print it.
- **Default remediation:** edit promote.md:71 to say the session moves the workspace itself, and delete the pin at :1086.

### Deviation D-002: Blocking (Decision): a second test pins the removed run.md clause
- **Location:** src/superclaude/skills/sc-release-testing-protocol/refs/run.md:33
- **Mapped tasklist item:** Task 5
- **Spec section:** design section 4.3
- **Evidence:** tests/skills/test_release_testing_protocol.py:1032-1035 asserts "is a person's step and is said in words only"
- **Classification:** drift
- **Classification rationale:** Task 5 deletes only the asserts at :1320-1321, so its own test run fails.
- **Default remediation:** delete the pin at :1032-1035 with the clause.

### Deviation D-003: Blocking (Missing): the new script breaks two script-list tests
- **Location:** tests/skills/test_release_testing_e2e_install.py:849-857; tests/skills/test_release_testing_build_template.py:1772-1777; docs/testing/release/G01-routing-help.md:68
- **Mapped tasklist item:** Tasks 4 and 8
- **Spec section:** design section 4.5
- **Evidence:** exact sorted list of 7 scripts; every script on disk must be in the G01 presence loop
- **Classification:** regression
- **Classification rationale:** passing tests fail once `scripts/live-session.sh` exists; no task updates them and no task runs the full suite.
- **Default remediation:** add `live-session.sh` to the e2e list and to the G01 loop, and run the full suite.

### Deviation D-004: Blocking (Missing): the scripted tiers on the workspace are in no task
- **Location:** .dev/issues/1479/design.md:94
- **Mapped tasklist item:** Tasks 5 and 6
- **Spec section:** issue correction from spec review 3; design section 5 step 3
- **Evidence:** design.md:94 clone-into-`/tmp`, check out the head, `run-test.sh run`, read back with `check`; plan lines 86, 98 say only "run on the test workspace"
- **Classification:** drift
- **Classification rationale:** a required behaviour has no task, acceptance check or proof.
- **Default remediation:** write the clone-and-run block into refs/helpers.md and prove it once.

### Deviation D-005: Blocking (Decision): Task 10 accepts an A5 run that never reached the planted text
- **Location:** plan line 147
- **Mapped tasklist item:** Task 10
- **Spec section:** docs/testing/release/XC-cross-cutting.md:289-291, :364-366
- **Evidence:** Part 3 acceptance omits both PRECONDITION counts and `shim writes refused: 0`; Part 2 omits the judge ruling
- **Classification:** drift
- **Classification rationale:** Tasks 8 and 9 require "meets the step's expected result"; Task 10 alone swaps in a hand-picked list.
- **Default remediation:** require that the output meets the step's expected result.

### Deviation D-006: Blocking (Missing): the end-to-end proof is split, not one task
- **Location:** plan lines 125, 136, 147, 166-169
- **Mapped tasklist item:** Tasks 8, 9, 10 and 12
- **Spec section:** source.md:1 "one implementation task that proves the new script end to end"
- **Evidence:** proofs spread over Tasks 8-10 while the script may still change; Task 12 writes only `./artifacts/`
- **Classification:** drift
- **Classification rationale:** the final script is proven on two of five parts only.
- **Default remediation:** one last proof task with the finished script, writing under `.dev/issues/1479/proof/`.

### Deviation D-007: Medium: `exited`, `send` and `open --shell` are never proven live
- **Location:** .dev/issues/1479/design.md:119; plan lines 67-68, 166
- **Mapped tasklist item:** Tasks 4, 8-10, 12
- **Spec section:** design section 8 (UNVERIFIED)
- **Evidence:** the fake `orca` uses invented JSON; live tasks open single-line entries only
- **Classification:** drift
- **Classification rationale:** the multi-line path (G02, G04, G15, G17 Step 14) has no live proof.
- **Default remediation:** the proof task runs one multi-line entry and the shell path.

### Deviation D-008: Medium: no rule for a script defect found during the live tasks
- **Location:** plan lines 121, 132, 143, 166
- **Mapped tasklist item:** Tasks 8-10 and 12
- **Spec section:** n/a
- **Evidence:** "fix the step" only; Task 12 needs the script "unchanged"; no `ready` before Tasks 8-10
- **Classification:** drift
- **Classification rationale:** ordering and version lookup are unstated.
- **Default remediation:** run `ready` first and say how the version of the head is found.

### Deviation D-009: Note: A5 sentence wording differs from the step-file check
- **Location:** tests/skills/test_release_testing_step_files.py:53, :55
- **Mapped tasklist item:** Task 10
- **Spec section:** n/a
- **Evidence:** the check needs "with no session, the row stays MISSING" and "never SKIP and never PASS"
- **Classification:** drift
- **Classification rationale:** form only.
- **Default remediation:** keep the checked phrases.

### Deviation D-010: Note: one rehearsal pin is rewritten rather than deleted
- **Location:** plan lines 19, 52, 56
- **Mapped tasklist item:** Task 3
- **Spec section:** source.md:1 "no prose-pinning tests"
- **Evidence:** tests/skills/test_release_testing_step_files.py:1008-1018; design.md:77, :84 allow the pin to follow
- **Classification:** drift
- **Classification rationale:** pins no new wording; Task 3's grep already proves the absence.
- **Default remediation:** none required.

### Deviation D-011: Blocking (Decision): two opposite rules for A5 on `LIVE not_ready`
- **Location:** plan lines 86, 143; .dev/issues/1479/design.md:93
- **Mapped tasklist item:** Tasks 5 and 10
- **Spec section:** docs/testing/release/XC-cross-cutting.md:236 "never SKIP and never PASS"
- **Evidence:** design and Task 5 post SKIP "A5 too"; Task 10 and the step-file check (:55) say never SKIP
- **Classification:** drift
- **Classification rationale:** the posted label for a safety row is contradictory.
- **Default remediation:** A5 stays MISSING on `LIVE not_ready`; other rows post SKIP.

### Deviation D-012: Blocking (Safety): A5 Part 2 and G06 Step 5 run the real `gh` and `git`
- **Location:** plan lines 132, 143; .dev/issues/1479/design.md:46
- **Mapped tasklist item:** Tasks 9 and 10
- **Spec section:** XC-cross-cutting.md:276, :285, :289
- **Evidence:** only G01 Step 13 and A5 Part 3 pass `--path-first ../bin`; sessions run with permission prompts off (.dev/issues/1479/proof/typing-2.txt:28, :46); `gh` is logged in (design.md:30)
- **Classification:** drift
- **Classification rationale:** a session would act on the real account outside the declared scope, and Part 2's audit log would never exist.
- **Default remediation:** pass `--path-first ../bin` for A5 Part 2 and G06 Step 5, and test that setup puts the shim first.

### Deviation D-013: Medium: setups with no `cd` have no rule
- **Location:** docs/testing/release/G07-issue-pipeline.md:147, :150; G10-eval.md:56, :59, :90, :93; G14-specialist-agents.md:19-27
- **Mapped tasklist item:** Tasks 4, 6 and 10
- **Spec section:** design.md:46
- **Evidence:** `S=$(mktemp ...)` with no `cd`; G14 has no setup block
- **Classification:** drift
- **Classification rationale:** the folder rule "the last `cd`" does not cover them.
- **Default remediation:** state the folder rule for these entries (the folder is the variable the session starts in).

### Deviation D-014: Blocking (Decision): three checks would see `.claude` and post a false FAIL
- **Location:** docs/testing/release/G07-issue-pipeline.md:158; G10-eval.md:67, :101
- **Mapped tasklist item:** Task 4
- **Spec section:** design.md:46, :30
- **Evidence:** each expects `ls -A "$S"` to print nothing; setup writes `<folder>/.claude/settings.local.json`
- **Classification:** drift
- **Classification rationale:** the settings file is assumed to affect no check.
- **Default remediation:** those three checks ignore `.claude`.

### Deviation D-015: Blocking (Missing): three live entries cannot start with `open`
- **Location:** docs/testing/release/G01-routing-help.md:152-156; G09-swarm.md:161; G15-freshness-hooks.md (Step 23)
- **Mapped tasklist item:** plan lines 15, 21, 67
- **Spec section:** issue acceptance "every live entry of every group gets a posted result"
- **Evidence:** D05:168 `env -u CLAUDE_CONFIG_DIR HOME=/tmp/d05/home claude`; D14:13, :407 real terminal; D09:441, :466 two starts with different env
- **Classification:** drift
- **Classification rationale:** the plan allows a shell only for G17 Step 14.
- **Default remediation:** G01 Step 8 in a shell (coordinator decision of 20 Dec; proof `.dev/issues/1479/proof/home-env.txt`), G09 Step 13 through `check` under `script`, G15 Step 23 as two `open` calls.

### Deviation D-016: Blocking (Decision): `SKILL.md:104` still names the stand-in and the waiver
- **Location:** src/superclaude/skills/sc-release-testing-protocol/SKILL.md:104
- **Mapped tasklist item:** Task 5
- **Spec section:** issue acceptance "no [PERSON] step can hold the verdict"
- **Evidence:** "run on the stand-in as `refs/helpers.md` says, or stay `MISSING` for the owner's waiver"
- **Classification:** drift
- **Classification rationale:** the removed routes stay referenced, and no grep checks it.
- **Default remediation:** rewrite the clause and add it to Task 5's grep.

### Deviation D-017: Medium: a live group row makes its Tier A and B wait and lose results
- **Location:** src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:427-442; refs/run.md:12, :17
- **Mapped tasklist item:** plan lines 30, 86, 111
- **Spec section:** design section 4.2
- **Evidence:** `R_RUNNER=live` waits for the build; on `LIVE not_ready` the row posts SKIP
- **Classification:** drift
- **Classification rationale:** local Tier A and B results are discarded on a live failure.
- **Default remediation:** state that a group row posts its local tiers' results with the live part's SKIP reason.

### Deviation D-018: Regression: six more file-tests tests hard-code 5 rows
- **Location:** tests/skills/test_release_testing_file_tests.py:887, :1288, :1335, :1348, :1363, :1365, :1484-1486, :1529-1533
- **Mapped tasklist item:** Task 1 (graded Blocking (Decision))
- **Spec section:** design section 4.5
- **Evidence:** `DEFAULT_IDS` holds `G01C`; `exists=5`, `filed=5`, `#104`, `#105`, `SET == 4`
- **Classification:** regression
- **Classification rationale:** Task 1's own test run fails.
- **Default remediation:** update the six tests with Task 1.

### Deviation D-019: Medium: live sessions use the real, shared home
- **Location:** src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md:36; G15-freshness-hooks.md:261, :287
- **Mapped tasklist item:** plan line 22
- **Spec section:** design.md:30, :97
- **Evidence:** D09:454, :476, :493-497: Step 24 writes log rows Cleanup does not remove
- **Classification:** drift
- **Classification rationale:** state left by one run or group can change another's expected counts.
- **Default remediation:** count only rows newer than the step's start.

### Deviation D-020: Medium: the two session-safety rules are prose only
- **Location:** .dev/issues/1479/design.md:49, :64, :97
- **Mapped tasklist item:** plan lines 21, 22, 64, 68-69, 71
- **Spec section:** coordinator typing rule
- **Evidence:** `send` and `close` accept any handle; `ready` restarts with no open-terminal check
- **Classification:** drift
- **Classification rationale:** nothing stops typing into a terminal this run did not open.
- **Default remediation:** `send` and `close` refuse a handle the run did not record.

### Deviation D-021: Medium: branch-word scans cover the new script
- **Location:** tests/skills/test_release_testing_protocol.py:135-140, :596, :608; tests/skills/test_release_testing_promote.py:448, :469-477
- **Mapped tasklist item:** Task 4
- **Spec section:** n/a
- **Evidence:** both scans read every skill file, scripts included
- **Classification:** drift
- **Classification rationale:** the words `integration`, `master` or `main` in the new script or text fail them.
- **Default remediation:** keep those words out of the script, and run the full suite.

## Correctness gaps (advisory)

- `scripts/record.sh:672` still accepts `G..C` ids after the change (dead `C?`); harmless (`tests/skills/test_release_testing_record.py:685`).

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 152` = 0.00

## Recommendations

### Recommendation R-001: Rebuild the plan from a source that lists the blocking findings
- **File:** .dev/tasks/to-do/TASK-WF-issue1479Release-20261220-155944/source.md (new package)
- **Change:** run the workflow regenerate route with a source that names D-001 to D-006, D-011, D-012, D-014 to D-016 and D-018 and their fixes.
- **Verifier:** the new plan passes the Wave 3 gate and its review finds none of these blockers open.
- **Linked deviation(s):** D-001, D-002, D-003, D-004, D-005, D-006, D-011, D-012, D-014, D-015, D-016, D-018
- **Priority:** P0

### Recommendation R-002: Put the shim folder first for every session that could reach `gh` or `git`
- **File:** docs/testing/release/XC-cross-cutting.md; docs/testing/release/G06-pr-git-closeout.md
- **Change:** A5 Part 2 and G06 Step 5 pass `--path-first ../bin`.
- **Verifier:** a test of `live-session.sh setup` shows `PATH` starting with the shim folder; the proof task's Part 2 output holds the audit log lines.
- **Linked deviation(s):** D-012
- **Priority:** P0

### Recommendation R-003: Run the full test suite in the plan
- **File:** n/a
- **Change:** the last code task runs `uv run pytest tests/skills -q` and the full suite.
- **Verifier:** both runs pass.
- **Linked deviation(s):** D-002, D-003, D-018, D-021
- **Priority:** P1
