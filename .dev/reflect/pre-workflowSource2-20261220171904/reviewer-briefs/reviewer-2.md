Review target (UC-1, pre-execution): the plan `/home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md` against its source `/home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/source.md`, which names the design `/home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/issues/1479/design.md` as the build target. reviewer_grounding_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (read only). There is no diff: audit the plan's tasks against the source and the design. Return your findings in the Output Format of your agent file; write no file.

persona_lens: qa (coverage and acceptance: every source requirement has a task whose acceptance criteria prove it). Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

## T1 card excerpt

## Coverage

Pass 1 parsed 0 requirement ids (the `D-NNN` ids do not match `ID_REGEX`); Pass 2 inferred 38 quote-pinned rows (18 from `source.md:1`, 19 from the D-rows at `source.md:9-20` and `:24-30`, 1 from the file-list sentence at `source.md:5`). Containment matched 34 of 38 (`coverage_pct_union` 0.8947). Unmapped: INF-001 ("Build exactly the design ..."), INF-002 ("Build small ..."), INF-003 ("never follow sc-iteration-plan or sc-iteration-clickup"), INF-018 ("read gh issue 1479 ... with --comments"). INF-001, INF-002 and INF-018 are restated in the plan's `## Constraints` (plan lines 19-20), which containment does not match. `coverage_degraded: parsed-sparse`.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-20T17:15:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1479 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1479

### .dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/source.md:1-31

```markdown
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
```

### .dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md:17-26

```markdown
## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. A prose-pinning test of changed or removed text, or its asserts that pin that text, is deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session moves the test workspace itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`. The two shell exceptions are G01 Step 8 and G17 Step 14 (`orca terminal create`), each because the step sets the environment Claude starts with, which `orca agent launch` cannot (`.dev/issues/1479/proof/home-env.txt`); both were decided by the coordinator on 20 Dec under Clay's standing direction, and Clay did not answer either himself. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal. G09 Step 13 opens no session: it runs through `check` under `script`.
- Safety: every session whose step puts a `gh` or `git` stand-in first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so no session reaches the real, logged-in `gh` (sessions run with permission prompts off, `proof/typing-2.txt:46`).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open. No task before Task 12 runs a live entry.
- Plain English, no em or en dashes in every changed text; the new script and new skill text hold none of the words `integration`, `master` or `main`. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

```

### .dev/issues/1479/design.md:115-125

```markdown
## 7. Validation against the acceptance criteria

| Criterion | Where it is met |
|---|---|
| Every live entry of every group and A5 parts 2 and 3 get a posted result with no person typing | `open`/`send`/`check`/`close` and the helpers.md method; multi-line entries (G02, G04, G15, G17) by `send`; G01 Step 13 and G06 Step 5 rewritten as live steps; results posted with `record.sh result` |
| Every session is started with `orca worktree create --agent` or `orca agent launch`; only G17 Step 14 differs | `open` uses `agent launch --surface terminal`; `--shell` only for G17 Step 14 and, by the coordinator's decision of 20 Dec, G01 Step 8 (prose rule, reason in section 1); G09 Step 13 opens no session (`check` under `script`); a test pins the launch call |
| The installed commit on the test workspace equals the staging head before any live entry | `ready` (test) and Wave 2's order |
| No `[PERSON]` step can hold the verdict | the `[PERSON]` rule in README, `refs/run.md`, G17 Step 8; G01 Step 13 and G06 Step 5 lose the marker (human rows: see 6) |
| `file-tests.sh rows` files 31 test issues | `expand_rows` (test) |
| W2b moves the test workspace with no person step; the active version is unchanged | `ready` runs `coder update --template-version`; proved on `clay/rt-staging-1478` (section 2) |

```

## Coverage slice

| Requirement | Quote | Matched task | Method |
|---|---|---|---|
| INF-001 | Build exactly the design in .dev/issues/1479/design.md (written by /sc:design on this branch; its proofs are in .dev/issues/1479/proof/). | none | none (ratio 0.5833) |
| INF-002 | Build small: the issue's 'Build small' section binds the plan | none | none (ratio 0.5714) |
| INF-003 | never follow sc-iteration-plan or sc-iteration-clickup | none | none (ratio 0.3333) |
| INF-004 | scripts/common.sh, scripts/file-tests.sh, scripts/run-test.sh | T1 | containment (ratio 1.0) |
| INF-005 | new scripts/live-session.sh | T6 | containment (ratio 1.0) |
| INF-006 | SKILL.md, refs/run.md, refs/helpers.md, refs/result.md | T5 | containment (ratio 1.0) |
| INF-007 | templates/catalogue.md | T1 | containment (ratio 1.0) |
| INF-008 | docs/testing/release/ (README.md | T7 | containment (ratio 1.0) |
| INF-009 | G01-routing-help.md | T4 | containment (ratio 1.0) |
| INF-010 | G06-pr-git-closeout.md | T9 | containment (ratio 1.0) |
| INF-011 | G17-session-ccsession.md | T7 | containment (ratio 1.0) |
| INF-012 | XC-cross-cutting.md | T2 | containment (ratio 1.0) |
| INF-013 | rehearsal.md line 79 | T3 | containment (ratio 1.0) |
| INF-014 | CHANGELOG.md [Unreleased] | T11 | containment (ratio 1.0) |
| INF-015 | the tests named in design section 4.5 | T6 | containment (ratio 1.0) |
| INF-016 | One small test per behaviour, script behaviour only; no prose-pinning tests. | T4 | containment (ratio 0.8182) |
| INF-017 | Include one implementation task that proves the new script end to end on the test workspace clay/rt-staging-1478 (environment rt-staging-1478): ready, one G06 T | T12 | containment (ratio 0.7895) |
| INF-018 | read gh issue 1479 on IronbellyOrg/IronClaude with --comments (correction comments win over the body). | none | none (ratio 0.4) |
| INF-019 | D-001: `refs/promote.md:71` still says a person makes the version active and updates the test workspace. Edit it as design section 4.3 says, and delete its pin  | T5 | containment (ratio 0.8276) |
| INF-020 | D-002: `tests/skills/test_release_testing_protocol.py:1032-1035` also pins the removed `refs/run.md:33` clause. Delete that pin with the clause (pins of removed | T5 | containment (ratio 0.8) |
| INF-021 | D-003: the new script breaks `tests/skills/test_release_testing_e2e_install.py:849-857` (exact list of 7 scripts) and `tests/skills/test_release_testing_build_t | T4 | containment (ratio 0.6977) |
| INF-022 | D-004: the scripted tiers of G01, G02, G04 and G17 on the workspace (design section 5 step 3: a `check` block that clones the repository into a new `/tmp` folde | T6 | containment (ratio 0.8378) |
| INF-023 | D-005: every live proof's acceptance is that its output meets the step's own expected result; for A5 that includes both PRECONDITION counts, the Part 2 judge ru | T12 | containment (ratio 0.8846) |
| INF-024 | D-006: exactly one implementation task proves the finished script end to end, after every code and text task and the full test suite, writing commands and outpu | T12 | containment (ratio 0.6333) |
| INF-025 | D-011: on `LIVE not_ready` A5 stays `MISSING` (never SKIP, never PASS); other live rows post SKIP with the reason. | T5 | containment (ratio 0.7333) |
| INF-026 | D-012 (Safety): every session whose step puts a `gh` or `git` stand-in first passes `--path-first ../bin`: G01 Step 13, G06 Step 5, A5 Part 2 and A5 Part 3. A t | T6 | containment (ratio 0.7931) |
| INF-027 | D-014: `setup` writes the settings file only when the block exported a variable or `--path-first` is given, so the `ls -A "$S"` checks of G07 (line 158) and G10 | T6 | containment (ratio 0.6562) |
| INF-028 | D-015: G01 Step 8 runs with `open --shell` (coordinator decision), G09 Step 13 runs through `check` under `script -qec '<line>' /dev/null` (no session), G15 Ste | T6 | containment (ratio 0.8947) |
| INF-029 | D-016: `SKILL.md:104` ("run on the stand-in as `refs/helpers.md` says, or stay `MISSING` for the owner's waiver") must name neither the stand-in nor the waiver; | T5 | containment (ratio 0.75) |
| INF-030 | D-018: six more tests in `tests/skills/test_release_testing_file_tests.py` hard-code 5 rows or numbers 101-105 (named in design section 4.5); update them with t | T1 | containment (ratio 0.6154) |
| INF-031 | D-007: the proof task proves `send` (a multi-line entry: G01 Steps 9 to 11 in one session), `open --shell` and the `exited` end (G01 Step 8, its line ending `;  | T12 | containment (ratio 0.7692) |
| INF-032 | D-008: the proof task runs `ready` first, and says how the template version of the staging head is found (`coder templates versions list` for the newest `stg-<f | T12 | containment (ratio 0.8276) |
| INF-033 | D-013: when a step names its working folder by a variable (G07, G10) the block file ends with `cd` to it; a one-line start (G14) is that line without its final  | T6 | containment (ratio 0.9048) |
| INF-034 | D-017: a group row's Tier A and B start in Wave 2 and do not wait for the build; on `LIVE not_ready` its evidence keeps them and the row posts SKIP. | T5 | containment (ratio 0.8) |
| INF-035 | D-019: G15 Step 23 reads its log count before the session and expects it not to grow (the real home keeps rows from earlier runs). | T7 | containment (ratio 0.8421) |
| INF-036 | D-020: `send` and `close` refuse a handle this run did not open (`not_opened`); `ready` refuses while a session is open (`sessions_open`); tests for both. | T4 | containment (ratio 0.8235) |
| INF-037 | D-021: the new script and new skill text contain none of the words `integration`, `master` or `main` (two protocol tests scan every skill file); the full suite  | T4 | containment (ratio 0.619) |
| INF-038 | Files added to the file list by these fixes: `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md` (line 71), `docs/testing/release/G15-freshness | T4 | containment (ratio 0.7027) |
