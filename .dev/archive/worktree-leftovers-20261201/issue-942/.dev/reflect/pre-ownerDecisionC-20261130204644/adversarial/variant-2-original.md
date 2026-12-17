persona: qa
model_class: haiku
model: claude-gw-tier2[1m]   (alias pin from the orchestrator; the served model is whatever the card below self-reports)
reviewer_model_self_report: OpenAI GPT, exact model identifier unavailable
persisted by the orchestrator on receipt, 2026-11-30T20:59Z

## Verdict

**FAIL.** [INFERRED] The plan has blocking weaknesses in its atomic-write test, fresh-session live check, protection check for settings outside the repository, and justification for proceeding before issue 949 merges. It also publishes an unverified behaviour claim in the worker contract. The plan's basic structure passes inspection, and several Tier 1 concerns are overstated, but those points do not resolve the blocking findings below. Grounded: `/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:34,70,91,115,147`.

## Deviations table

| id | location (plan or spec file:line) | finding | label | grade | evidence |
|---|---|---|---|---|---|
| F1 | `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:115` | The test called "Atomic write" checks cleanup and refusal in a read-only directory, not atomic replacement. [INFERRED] A writer that creates a temporary file, copies its contents over the destination non-atomically, and deletes the temporary file could satisfy these checks. | HIGH | Blocking (Missing): the spec explicitly requires an atomic-write test. The planned test does not detect the absence of that behaviour. | Grounded: `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/source.md:11`, "unit tests … atomic write"; plan at the location cited, "no … tmp file remains" and "made read-only". |
| F2 | `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:147` | The first screen capture happens after the agent answers the supplied `ready` prompt. It therefore tests an after-response state, not the untouched startup state represented by D1. The existing evidence already shows an unprepared session becoming bare after one turn. | HIGH | Blocking (Decision): correcting this changes the required startup acceptance check. As written, the check can pass while startup suggestions remain enabled. | Grounded: plan at the location cited, `--prompt "Reply with the single word: ready"` followed by "wait until it is idle"; `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/SUMMARY.md:9-10`, D1 has suggestion text but D2 is bare after one finished turn. |
| F3 | `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:70` | The acceptance line uses a repository diff to establish that settings outside the repository were not edited. [INFERRED] That command cannot detect such an edit, so the external-settings portion always passes regardless of the external file's contents. | HIGH | Blocking (Decision): correcting this changes the named acceptance check for the required behaviour "do not edit the owner's settings". | Grounded: plan at the location cited, "`git diff --name-only` … nor any file outside the repository"; `source.md:9`, "Do NOT edit" the owner's settings. |
| F4 | `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:134` | Across Tasks 3, 4, 5 and 6, the explicit run list contains only three test files. It omits direct script consumers and additional tests that pin the changed skill and contract documents. No actual regression is established by this omission. | MEDIUM | Medium: this weakens regression detection, but there is no evidence that a named existing test will fail, and the source does not explicitly require running every consumer test. | Grounded: `tests/skills/test_issue_l2_install.py:25-36` loads the changed script; `tests/hooks/test_launch_level_pre_push.py:31-43` does likewise; `tests/hooks/test_launch_level_guard_worker.py:347-353` invokes it. Further omitted document consumers are listed under "What I checked". |
| F5 | `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:91` | Task 4 writes "normally shows no grey suggestion" into the contract before the outstanding behaviour questions are settled. Task 7 delivers a procedure, not observed results, so no task establishes that claim before it is published. | HIGH | Blocking (Decision): the required contract wording asserts an outcome that the plan itself marks unverified. Correcting it changes the required deliverable's claim. | Grounded: plan at the location cited, "normally shows no grey suggestion"; the same file at `:25`, "NOT verified" and "relies on the live check"; at `:28`, a person or authorized coordinator runs that check later. |
| F6 | `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md:34` | The start condition authorizes proceeding before issue 949 merges because the edits supposedly touch none of its lines, while Constraints explicitly say those line ranges are unverified. The changes also include existing wiring and documentation, not just an isolated new function. | HIGH | Blocking (Decision): the reason supporting the named "continue" decision is unsupported. The spec permits proceeding first only through the non-overlapping alternative. | Grounded: plan at `:23`, "line ranges it will edit are UNVERIFIED"; at the location cited, "if it has not merged, continue"; `source.md:21`, "after 949's pull request, or … does not touch the same lines". |
| F7 | `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/source.md:6` | Coverage accounting, not missing implementation: the matrix does not explicitly inventory the heading's "a plan only; no code edit" restriction. INF-014 quotes the separate prohibition on commits, pushes and pull requests. The plan itself covers the restriction. | LOW | Note: inventory omission with no demonstrated change to permitted execution because the plan already stops before approval. | Grounded: source at the location cited, "a plan only; no code edit"; `.dev/reflect/pre-ownerDecisionC-20261130204644/t1-card.md:15-29`, the 15-row inventory; plan `:19`, "Plan only until a person approves it". |

## Tier 1 card rebuttal

### Gaps and risks

| Item | Judgement and evidence |
|---|---|
| G1 | REFUTED as a substantive gap. Grounded: plan `:19` explicitly prohibits execution before approval and prohibits commit, push, posting and PR creation. [INFERRED] A global constraint need not be repeated in a task to remain binding. |
| G2 | CONFIRMED. Grounded: plan `:70`. [INFERRED] The external-file portion cannot be verified by a repository diff. See F3. |
| G3 | CONFIRMED. Grounded: plan `:25,28,91` places an unverified result in the contract before any live result is required. See F5. |
| G4 | REFUTED as evidence of a required uncaught exception. Grounded: plan `:39-40` already requires "never raises" and refusal when the existing file cannot be read. The explicit non-UTF-8 test is absent at `:112`, but the plan does not instruct the executor to leave decoding exceptions uncaught. |
| R1 | CONFIRMED for the unsupported overlap decision, not for a proven conflict. Grounded: plan `:23,34`. [INFERRED] Actual conflicting edits remain unknown. See F6. |
| R2 | CONFIRMED and broader than Tier 1 lists. Grounded: `tests/commands/test_issue_command.py:321-322` also reads the changed skill; `tests/issue_pipeline/test_brief.py:252-280` pins the changed contract. See F4. |
| R3 | CONFIRMED as a planned shared-path risk. Grounded: plan `:64-67` wires the writer into the shared finish path and requires warning-only refusal. [INFERRED] Whether the future implementation honours that remains unverified. |
| R4 | CONFIRMED for the sequence, not as a new preflight regression. Grounded: `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1045-1048` already adds a preflight failure for invalid local JSON. [INFERRED] The planned writer adds an earlier warning; it does not create the existing launch refusal. |
| R5 | UNVERIFIED as an absolute statement about worker-start internals. Grounded: `src/superclaude/core/WORKER-CONTRACT.md:316` documents the direct coordinator route, but that does not establish every check performed inside the external worker-start command. |
| R6 | CONFIRMED. Grounded: plan `:91,144-154` requires the contract assertion but only a later live-check procedure. See F5. |
| R7 | CONFIRMED for ordering. Grounded: plan `:89-98,140-154`. [INFERRED] Repeated sync commands are not themselves a defect; the unsupported assertion is. |
| R8 | REFUTED for the response-counter failure claim. Grounded: `tests/skills/test_issue_orca_worktree.py:60-63,101-105` clamps the response index, so one replacement response works without resetting a counter. [INFERRED] The separate cleanup concern remains possible, but no unavoidable failure was established. |

### Coverage judgements

| Row | Judgement and evidence |
|---|---|
| INF-001 | CONFIRMED as planned coverage. Grounded: plan `:15,38-43,64` specifies worker-local settings and shared wiring. |
| INF-002 | CONFIRMED. Grounded: plan `:38-54` explicitly specifies both keys and their output types. |
| INF-003 | CONFIRMED for implementation instructions, not test sufficiency. Grounded: plan `:36-43` owns merge and atomic-write behaviour; Task 5 is supporting verification. |
| INF-004 | CONFIRMED. Grounded: plan `:21,40,82,130` combines refusal of tracked files, a no-staging rule and an ignore-rule test. |
| INF-005 | CONFIRMED, including Tier 1's wrong-task diagnosis. Grounded: plan `:64-67` supplies the shared wiring. Task 7 does not implement it. |
| INF-006 | CONFIRMED. Grounded: plan `:26,91` records the requested decision and coverage limit. |
| INF-007 | CONFIRMED as partly verified. Grounded: plan `:20,70` clearly states the prohibition but supplies an ineffective external-file check. |
| INF-008 | CONFIRMED, including Tier 1's wrong-task diagnosis. Grounded: plan `:22,96` preserves the existing contract lines. |
| INF-009 | REFUTED as fully covered. Grounded: plan `:108-130` lists the required subjects, but the atomic-write test does not establish atomic replacement. See F1. |
| INF-010 | REFUTED as fully covered. Grounded: plan `:147` submits a turn before the first capture. See F2. |
| INF-011 | CONFIRMED as a procedure requirement, not an observed result. Grounded: plan `:148-149` requires a two-command turn followed by a no-suggestion screen read. |
| INF-012 | REFUTED as fully established. Grounded: plan `:23,34` names the overlap but permits proceeding on an expressly unverified non-overlap claim. See F6. |
| INF-013 | CONFIRMED. Grounded: plan `:24,155` names all four running workers and the restart limit. |
| INF-014 | REFUTED as only partly covered. Grounded: plan `:19` imposes the complete restriction globally. [INFERRED] Repeating it in an acceptance bullet would not add missing behaviour. |
| INF-015 | CONFIRMED. Grounded: plan `:25,38-43` uses explicit off values rather than relying on a default. |

## What I checked

- Spec against the coverage matrix: `source.md:4-24` and `t1-card.md:15-29`. The explicit no-code-edit heading is not separately inventoried. The documentation facts at source lines 14-18 are otherwise represented; no additional independent deliverable was found hidden there.
- Task 3 acceptance: `tests/skills/test_issue_protocol.py:449-460` checks every registered warning code in both documentation locations. Plan `:85-87` additionally requires sync and a bounded manual diff. [INFERRED] These checks are observable and can fail. The automated test verifies code presence, not the added paragraph's meaning; the manual diff must carry that part.
- Task 5 against requirement 5: plan `:108-116`. New file, merge, retained keys, invalid JSON preservation and idempotence have concrete expected outcomes. Atomic replacement lacks a distinguishing test (F1). Non-UTF-8 input is not explicitly listed, but unreadable-file refusal is required at `:40`.
- Task 6 launch ordering and preflight: `tests/skills/test_issue_orca_worktree.py:62-63,1345-1370,1383-1394` supports the proposed fixture and launch-side file check. [INFERRED] The test is implementable, provided it asserts a successful launch result, not merely that a launch call was logged. The removal test required by plan `:135` should expose that mistake.
- Task 6 warning combination: `orca_worktree.py:565-570`. A hard copy error returns before settings preparation, but a non-fatal copy note can coexist with a settings refusal. [INFERRED] The proposed combined-warning test is possible; its fixture must use the non-fatal case.
- Untracked-file check: `.gitignore:127-128` supplies the ignore rule, and plan `:130` tests that rule. [INFERRED] This is an observable ignore-policy check, not a substitute for inspecting the generated worktree's index.
- Task 7 live states and acceptance: plan `:145-156`. The multi-step check and pass/fail text are specified in the task body. The startup check is in the wrong state (F2). [INFERRED] The acceptance bullets alone are weaker than the body because they do not explicitly require both capture stages and their pass/fail rules.
- Task 7 commands: `orca_worktree.py:1914-1919` accepts the worktree command's listed arguments; the same file at `:1826-1829` uses the agent-launch form. `source.md:11` supplies the terminal-read form, and `CLAUDE.md:342` supplies the worktree-removal form. No invented command was established. [INFERRED] Installed-version compatibility remains unverified because no commands were run.
- Omitted test consumers beyond Tier 1: `tests/commands/test_issue_command.py:321-322`, `tests/skills/test_issue_worker_agents.py:332-340`, `tests/skills/test_issue_t1_fallback.py:17-35`, `tests/issue_pipeline/test_brief.py:105-111,252-280`, and `tests/issue_watch/test_marker_contract.py:20,28-39` all consume changed documents and are absent from the explicit run list.
- Plan's structural gate: plan `:1-156`. By inspection, required frontmatter is present, the slug matches the package, Tasks 1-7 are contiguous, every task has acceptance bullets, existing dependencies name lower tasks, and there are no numbered or checkbox lines. `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:26-39` defines those checks. This is not a claim that a gate command was executed.
- Tier 1's artifact-path criticism: REFUTED. `quality-gates.md:20-22` explicitly requires task-owned evidence under package-local artifacts.

## Recommendations

- Task 5, atomic-write test: [INFERRED, based on F1] Require a test that detects replacement of atomic rename with a temporary-file copy. Success means the correct writer passes, while a deliberately non-atomic replacement fails and preserves the original destination on a failed write.
- Task 7, fresh-session capture: [INFERRED, based on F2] Require a startup capture before any prompt is submitted, then a separate capture after the multi-step turn. Success means the procedure cannot accept D2-style after-response evidence as proof that the D1 startup example disappeared.
- Task 2, untouched-settings acceptance: [INFERRED, based on F3] Replace the external-file diff claim with an observable before-and-after comparison. Success means changing the protected external file causes the check to fail.
- Task 4, contract wording: [INFERRED, based on F5] Describe the settings as intended to disable suggestions until a live result supports the stronger claim. Success means no contract assertion presents the unresolved outcome as established.
- Task 1, overlap start condition: [INFERRED, based on F6] Either wait for issue 949's PR or require inspected evidence of non-overlapping edits before continuing. Success means "continue" is supported by evidence rather than the admitted absence of readable line ranges.
- Tasks 3-6, regression run list: [INFERRED, based on F4] Add the discovered script and document consumer tests. Success means each identified consumer has a recorded result; this is a non-blocking improvement, not a claim of an existing regression.
- Task 6, launch-order assertions: [INFERRED] State explicitly that the test asserts successful launch status and that removing settings preparation makes that assertion fail. Grounded basis: plan `:127,131,135`.

## Self-report

**Confidence: 0.91.** [INFERRED] The main uncertainty is how much the executor's task-compliance review checks instructions in the body beyond the acceptance bullets; that could reduce some acceptance-wording weaknesses, but it does not resolve the wrong startup state or the missing atomicity distinction.

I did not run tests, inspect live Orca behaviour, or verify issue 949's unavailable edits. The principal risk is accepting planned checks as proof of behaviour they do not actually distinguish.
