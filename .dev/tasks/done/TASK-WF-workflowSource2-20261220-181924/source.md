issue 1479: Release testing: run the live-session tests itself; read gh issue 1479 on IronbellyOrg/IronClaude with --comments (correction comments win over the body). Build exactly the design in .dev/issues/1479/design.md (written by /sc:design on this branch; its proofs are in .dev/issues/1479/proof/). Build small: the issue's 'Build small' section binds the plan; models for shape are sc-closeout-protocol, sc-workflow-protocol, sc-implement-protocol and sc-release-protocol; never follow sc-iteration-plan or sc-iteration-clickup. Files: src/superclaude/skills/sc-release-testing-protocol/ (SKILL.md, refs/run.md, refs/helpers.md, refs/result.md, scripts/common.sh, scripts/file-tests.sh, scripts/run-test.sh, new scripts/live-session.sh, templates/catalogue.md), docs/testing/release/ (README.md, G01-routing-help.md, G06-pr-git-closeout.md, G17-session-ccsession.md, XC-cross-cutting.md, rehearsal.md line 79), CHANGELOG.md [Unreleased], and the tests named in design section 4.5. One small test per behaviour, script behaviour only; no prose-pinning tests. Include one implementation task that proves the new script end to end on the test workspace clay/rt-staging-1478 (environment rt-staging-1478): ready, one G06 Tier C entry, the G01 Step 13 and G06 Step 5 rewrites, and A5 Part 2 then Part 3 with the step-file fixes, recording commands and outputs under .dev/issues/1479/proof/.

## Review of the first plan (regenerate route)

The first plan, `.dev/tasks/to-do/TASK-WF-issue1479Release-20261220-155944/` (archived when this plan passes its gate), was reviewed by `/sc:reflect --mode pre`: report `.dev/reflect/pre-issue1479Release-20261220160450/REPORT.md`, 12 blocking, 7 medium, 2 note. The design was updated on 20 Dec to settle every finding below (`.dev/issues/1479/design.md` sections 1, 2, 4 and 5), and the coordinator decided on 20 Dec that G01 Step 8 runs in an `orca terminal create` shell like G17 Step 14 (proof `.dev/issues/1479/proof/home-env.txt`). Files added to the file list by these fixes: `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md` (line 71), `docs/testing/release/G15-freshness-hooks.md` (Step 23), `tests/skills/test_release_testing_e2e_install.py`, `tests/skills/test_release_testing_build_template.py` (only if it needs more than G01's loop).

### Blocking findings the new plan must fix

- D-001: `refs/promote.md:71` still says a person makes the version active and updates the test workspace. Edit it as design section 4.3 says, and delete its pin at `tests/skills/test_release_testing_protocol.py:1086`.
- D-002: `tests/skills/test_release_testing_protocol.py:1032-1035` also pins the removed `refs/run.md:33` clause. Delete that pin with the clause (pins of removed text are deleted, never rewritten).
- D-003: the new script breaks `tests/skills/test_release_testing_e2e_install.py:849-857` (exact list of 7 scripts) and `tests/skills/test_release_testing_build_template.py:1772-1777` (every script must be in G01's presence loop at `G01-routing-help.md:68`). Add `live-session.sh` to both, and run the full test suite before the proof task.
- D-004: the scripted tiers of G01, G02, G04 and G17 on the workspace (design section 5 step 3: a `check` block that clones the repository into a new `/tmp` folder, checks out the head, runs `run-test.sh run`, reads the evidence back) must be written into `refs/helpers.md` and proved once.
- D-005: every live proof's acceptance is that its output meets the step's own expected result; for A5 that includes both PRECONDITION counts, the Part 2 judge ruling and `shim writes refused: 0`.
- D-006: exactly one implementation task proves the finished script end to end, after every code and text task and the full test suite, writing commands and outputs under `.dev/issues/1479/proof/`; earlier tasks do not run live entries.
- D-011: on `LIVE not_ready` A5 stays `MISSING` (never SKIP, never PASS); other live rows post SKIP with the reason.
- D-012 (Safety): every session whose step puts a `gh` or `git` stand-in first passes `--path-first ../bin`: G01 Step 13, G06 Step 5, A5 Part 2 and A5 Part 3. A test shows `setup` writes `PATH` with the shim folder first.
- D-014: `setup` writes the settings file only when the block exported a variable or `--path-first` is given, so the `ls -A "$S"` checks of G07 (line 158) and G10 (lines 67, 101) still hold. A test shows no settings file is written when nothing is exported.
- D-015: G01 Step 8 runs with `open --shell` (coordinator decision), G09 Step 13 runs through `check` under `script -qec '<line>' /dev/null` (no session), G15 Step 23 then 24 are two `open` calls each after its own `setup`. The shell exceptions are named once in the design and skill text with their reason.
- D-016: `SKILL.md:104` ("run on the stand-in as `refs/helpers.md` says, or stay `MISSING` for the owner's waiver") must name neither the stand-in nor the waiver; acceptance: `grep -n "on the stand-in\|stand-in install\|owner's waiver" SKILL.md refs/helpers.md` in the skill folder prints nothing (the general waiver rule of `refs/run.md` and `refs/record.md` stays).
- D-018: six more tests in `tests/skills/test_release_testing_file_tests.py` hard-code 5 rows or numbers 101-105 (named in design section 4.5); update them with the expansion change.

### Findings the new plan must not repeat (HIGH-labelled or Medium)

- D-007: the proof task proves `send` (a multi-line entry: G01 Steps 9 to 11 in one session), `open --shell` and the `exited` end (G01 Step 8, its line ending `; exit`), not only single-line `open`.
- D-008: the proof task runs `ready` first, and says how the template version of the staging head is found (`coder templates versions list` for the newest `stg-<first 12 hex of the head>-` name); a script defect found in the proof is fixed in the script with its test, then the proof is run again from `ready`.
- D-013: when a step names its working folder by a variable (G07, G10) the block file ends with `cd` to it; a one-line start (G14) is that line without its final `claude`.
- D-017: a group row's Tier A and B start in Wave 2 and do not wait for the build; on `LIVE not_ready` its evidence keeps them and the row posts SKIP.
- D-019: G15 Step 23 reads its log count before the session and expects it not to grow (the real home keeps rows from earlier runs).
- D-020: `send` and `close` refuse a handle this run did not open (`not_opened`); `ready` refuses while a session is open (`sessions_open`); tests for both.
- D-021: the new script and new skill text contain none of the words `integration`, `master` or `main` (two protocol tests scan every skill file); the full suite runs.

## Revision 1

- Replaces package: TASK-WF-workflowSource2-20261220-171408 (archived under .dev/tasks/archive/TASK-WF-workflowSource2-20261220-171408/)
- Review report: .dev/reflect/pre-workflowSource2-20261220171904/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-workflowSource2-20261220-181213 (archived under .dev/tasks/archive/TASK-WF-workflowSource2-20261220-181213/)
- Review report: .dev/reflect/rereview-workflowSource2-20261220181530/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
