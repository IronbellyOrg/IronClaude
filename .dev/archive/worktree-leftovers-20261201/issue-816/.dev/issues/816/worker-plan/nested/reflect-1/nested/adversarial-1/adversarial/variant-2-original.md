---
reviewer: 2
persona: qa
model_class: haiku
reviewer_model_self_report: "ChatGPT (exact model identifier unavailable)"
identity_mismatch_suspected: true   # the alias haiku was requested; the reviewer reports a non-Claude model, so the pinned class is unverified
---

# Reviewer card (qa, haiku)

## Verdict
FAIL. The seven tasks cover most of the design, including the owner-selected defaults, but three spec-relative Drift findings affect required acceptance checks: Task 2 excludes a required fallback value, Task 7 does not carry audit completeness into the W6 caller, and Task 1 does not explicitly test the combined byte budget across both files. The coverage matrix also omits substantial requirement-bearing text. These are pre-execution plan findings, not claims that implemented code has regressed.

## Findings
| ID | Grade | Finding | Evidence (file:line, or "[INFERRED]" first when you could not cite) |
|---|---|---|---|
| F1 | Blocking (Decision: Task 2’s allowed `last_bad_reason` values) | **Drift.** Task 2’s acceptance criterion says `last_bad_reason` never carries text outside `audit.REASONS`, but both its implementation instructions and the spec require the fixed token `unknown_reason` for a bad line with an unknown reason. Following the acceptance criterion literally would reject the required output. Allow known reasons, `unknown_reason`, and null in their specified cases, and exercise an unknown reason on a **bad** line—not only the unknown exit-0 reason already listed. | `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md:51,54,58`; `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:203` |
| F2 | Blocking (Missing: Task 7’s W6 completeness propagation) | **Drift.** The spec requires the caller to derive `complete` from `not tail.exhausted and tail.read_error is None` for every audit source. Task 5 tests the reducer when explicitly passed `complete=False`, but Task 7 only requires a snippet that reads cron files and calls the reducer. Its acceptance criteria do not require deriving or passing completeness. A snippet using the default `complete=True` could therefore pass the listed checks while reporting `pass` over clean-looking, incomplete audit evidence. Require this caller behavior and check exhausted and partially unreadable audit inputs. | `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:221,229-232`; `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md:97,101,124,129` |
| F3 | Blocking (Missing: Task 1’s combined-handle byte-budget test) | **Drift.** The design explicitly requires the reader tests to prove that the byte budget is counted across both handles. Task 1’s counting test uses a 10 MiB current file, which consumes the budget before `.1` can be opened. Its other criteria check whether `.1` is opened, but do not require measuring the combined read when both files contribute. An implementation that mistakenly grants `.1` a fresh budget could pass those checks. Add a counted case with a nonempty current file smaller than the budget and a sufficiently large `.1`, asserting the combined bound and resulting tail. | `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:135,349`; `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md:36-42` |
| F4 | Medium: incomplete requirement extraction | **Drift.** The matrix’s 38 inferred rows omit distinct contracts and test obligations listed below. Most are present in the tasks, so this is not a claim that every omitted matrix row is missing implementation work. However, the reported 35/39 union coverage measures only the extracted subset; it cannot establish completeness against the design body. In particular, the completeness derivation in F2 and combined-handle test in F3 have no corresponding extracted requirement. | `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/issues/816/worker-plan/nested/reflect-1/reviewer-briefs/reviewer-2.md:634-672`; `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:119-135,160-191,203-238,349-356` |

## Coverage audit
I compared the entire supplied spec body with the parsed row and all 38 inferred rows. The following distinct requirement-bearing spans have no corresponding matrix row; a nearby row covering only one clause does not cover the remaining clauses.

- **Reader interfaces and returned metadata:** frozen data shape, `files_read` meaning, method signature and private slice contract. `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:119-121`.
- **Reader failure and parsing rules:** stop without reading older evidence when the current file is unreadable; per-line decoding/parsing failures; object/string-`kind` validation; return unfamiliar kinds; retain current-file lines on an older-file error. `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:125,130-131,154`.
- **Budget and evidence boundaries:** charged look-behind byte, complete `exhausted` definition, combined-file budget, bounded memory, two-open limit and no retries. The matrix captures dropping a partial line, but not these separate obligations. `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:127-128,133-135`.
- **Classification and walk semantics:** exact input types; dry-run neutrality; `cycle_complete` as good; exits 1, 2 and 75 as neutral; unknown-exit counting; classification/counting of all cycle lines before the stopping walk; capped count and absence of a time window. `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:160-181`.
- **Complete report contract:** evidence priority and `window_complete`; default/error containment in the wrapper; unchanged health computation; JSON field types, fallback reason and conditional error field; exact exit truth table; alert/evidence text suffixes. `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:183-215`.
- **W6 behavior beyond its signature:** caller-derived completeness; coverage and mismatch counts; all verdict conditions and their precedence; output hygiene; no 24-hour minimum or switch-on action. `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:221-238`.
- **Test obligations beyond the sampled property test:** writer-built fixtures, combined-handle byte counting, exit-by-reason and E1–E28 cases, exit truth table, independent configurations, SLO shape compatibility, unchanged boundary tests and the held-lock check. `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:343-356`.

The matcher misses for the reducers, contiguity rule and three exit-6 tests are covered in the plan. E15 rotation is explicitly routed to Tasks 1 and 4 by Task 2; I have not counted that cross-reference itself as an absent requirement. The owner’s defaults do not require adding identity checks, de-duplication or a recent-run field.

## What I checked
- Full brief, read in pieces of at most 80 lines: `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/issues/816/worker-plan/nested/reflect-1/reviewer-briefs/reviewer-2.md`, lines 1–673.
- Full design: `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md`, lines 1–402.
- Full seven-task plan: `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md`, lines 1–132.
- Full matrix: `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/issues/816/worker-plan/nested/reflect-1/artifacts/coverage-matrix.json`, lines 1–482.
- Requirements, edge cases, acceptance criteria and owner amendments: `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/issues/816/worker-spec/merged-requirements.md`, lines 285–473, 475–602 and 727–756.
- Existing exact-output, retry, age, store-error and read-only tests, plus lock fixtures: `/home/coder/workspaces/worktrees/IronClaude/issue-816/tests/issue_watch/test_cli.py`, lines 880–1044 and 1070–1289. The two exact-output tests have intentional updates; the age, retry and exit-6 tests remain protected. Extending the read-only test preserves its existing absent-file case.
- Writer rotation tests: `/home/coder/workspaces/worktrees/IronClaude/issue-816/tests/issue_watch/test_audit.py`, lines 550–693. These test writer rotation, not a concurrent reader.
- Writer contracts: `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/audit.py`, lines 1–167 and 249–412.
- Existing report behavior: `/home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/cycle.py`, lines 1562–1658.
- Existing runbook report and snippet pattern: `/home/coder/workspaces/worktrees/IronClaude/issue-816/docs/designs/issue-watcher-setup.md`, lines 434–480.

I checked the planned coverage for empty logs, torn lines, rotation, exit 75, dry runs and unreadable files. I ran nothing and changed no files. External comment wording and runtime behavior remain unverified.

## Self-reported confidence
0.91

reviewer_model_self_report: ChatGPT (exact model identifier unavailable)

## Calibration (blind, calibrator class opus, calibrator_diversity degraded)
C: 0.86. dims: citation 0.95, coverage 0.85, classification 0.85, risk 0.80, actionability 0.85. Calibrator note: F2 and F3 read Blocking but are untested gaps rather than wrong instructions, so Medium would also fit the evidence; F1 rests on a real contradiction (plan lines 51 and 58). Reviewer self-report names a non-Claude model: identity_mismatch_suspected.
