# Reflect Reviewer — Deviation Findings

**reviewer:** 1  
**persona:** analyzer  
**model_class:** haiku (alias claude-gw-tier2)  
**model_note:** Exact runtime model identifier is not exposed by this API.  
**self_confidence:** 0.92  
**Grounding root:** `/home/coder/workspaces/worktrees/IronClaude/issue-770`  
**Audit scope:** UC-1, pre-execution plan against specification; all nine plan tasks examined  
**Verdict:** FAIL — three blocking plan defects  
**Total deviations:** 3 — all Drift; no execution Regression asserted

## Deviations

| id | grade | label | claim | evidence | consequence | fix |
|---|---|---|---|---|---|---|
| R1 | Blocking (Decision) | MEDIUM | **Drift: Task 4 can list an unsupported stage as an adoption candidate.** The fallback reads raw header values, then sends "any other stage" except `implement` to the adoption reader. That reader does not enforce the four permitted brief stages. | `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md:60` — "any other stage goes to … `adopt_show`". `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/source.md:97` restricts candidates to "`research`, `spec`, `plan`, `debug`". `src/superclaude/cli/issue_pipeline/approval_record.py:39` accepts any stage matching `[a-z][a-z0-9-]{0,31}`; at lines 301–306 a missing row becomes `no-row`. | [INFERRED] With no prompt, `Stage: bogus` and `Level: none`, following Task 4 literally produces an `unadopted` candidate when no adoption row exists. Other malformed stage strings can raise `bad-stage`, which the planned per-item handling does not cover. The named output behavior is wrong even if later coordinator gates prevent a start. | Require closed stage and level validation before classification or adoption lookup. Unsupported declarations must produce a closed report row, not a candidate or an uncaught exception. Add fallback tests for unknown and blank values. |
| R2 | Blocking (Missing) | MEDIUM | **Drift: The required command-level read-only test is replaced by a narrower helper test.** Task 5 patches process, socket, rename and removal calls, but not file-write functions; it exercises `build`, not the command. | `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/source.md:131` requires a test that "runs the command" with "file-write functions patched to fail". `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md:76` instead says "runs `build`" and enumerates patches without a write-open guard. Its CLI acceptance list at line 90 adds no equivalent test. | [INFERRED] The planned tests can pass while command argument/configuration handling writes a file outside the three snapshotted directories. The specification's explicitly required verification of the public command is absent in substance. This finding does **not** assert that the unimplemented command already writes anything. | Retain the helper test, but also invoke the actual command with process/network and write-capable file operations guarded to fail, allowing ordinary read opens. Compare the required snapshots around that invocation. |
| R3 | Blocking (Decision) | MEDIUM | **Drift: Task 8's repository-wide acceptance condition cannot pass while obeying its no-change instruction.** It limits all remaining sweep mentions to three categories, rather than limiting the check to false result/stage discovery claims. | `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md:114` — "the only remaining `/sc:sweep` mentions" are WC-16, WC-19 and the never-as-worker list. Line 115 requires no change to the sweep command. `src/superclaude/commands/sweep.md:27–30` contains four legitimate usage examples that must remain. | The named acceptance check rejects valid, unchanged documentation. Satisfying its literal wording would require removing unrelated sweep documentation, contrary to the declared scope and the immediately following criterion. | Keep the first half of the criterion: no statement may attribute discovery of the two progress files to sweep. Remove the blanket restriction on all other sweep mentions. |

## Checked and found sound

- **Task 1 targets the real kept-prompt reader.** It returns an empty dictionary for unreadable/malformed input and filters string pairs, as described. `src/superclaude/cli/issue_watch/cycle.py:1993–2008`.
- **Task 2 matches the existing prompt vocabulary.** The stage-bearing and Ready forms exist, and `prompt_allowed` validates the whole string. Splitting only after that validation is compatible with the current code. `src/superclaude/cli/issue_watch/launch.py:33–52`.
- **Task 6 follows the real CLI configuration/refusal pattern without mistakenly reusing its approver-reading helper.** The existing helper does read approvers; the plan explicitly calls for a separate loader. `src/superclaude/cli/issue_pipeline/cli.py:830–847`, `:885–902`.
- **Task 7 accounts for the real wake-order parity and eligibility pins.** The named tests exist and protect the shared wording and failed-read stop behavior. `tests/skills/test_worker_contract.py:4941–4974`.
- **Task 9 has a real insertion point and preserves the distinction between earlier launch/replay observations and future full-chain evidence.** The existing retry section ends before `Not observed`, and the plan leaves the new verdicts unobserved. `docs/designs/issue-watcher-live-test.md:118–136`; `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md:123–127`.

## Could not verify

- No tests, lint, synchronization, CLI invocation or live chain were run. Their future success is not established by this static audit.
- The proposed discovery module and its new tests are not implemented, so runtime behavior remains unverified.
- Task 3's duplicate-header behavior remains unspecified: the existing checker rejects anything other than exactly one stage and one level line; it does not choose among duplicates. This needs clarification during the R1 correction, but is not counted as another deviation. `src/superclaude/cli/issue_pipeline/stage_steps.py:109–114`.

**Recommendation:** Correct R1–R3 before execution. No files were changed; actual implementation and live safety remain untested.

## Calibration (blind, confidence-calibrator, class sonnet; appended by the orchestrator)

```yaml
calibrator_model_class: sonnet
calibrator_diversity: full        # sonnet is not a reviewer class (reviewers: haiku, opus); it is the executor class (partition degraded)
C: 0.72
per_dimension: {citation_grounding: 0.85, coverage_completeness: 0.88, deviation_classification_clarity: 0.50, risk_surface_coverage: 0.65, recommendation_actionability: 0.72}
per_finding_confidence: {R1: 0.68, R2: 0.55, R3: 0.30}
calibrator_notes:
  R1: "Real. Task 4 sends any non-implement stage from the next-steps path to adopt_show; source line 97 limits candidates to four stages. Blocking arguable; Medium defensible."
  R2: "Real. Source line 131 requires a command-level test with file-write functions patched; plan line 76 tests build only. Medium is more likely correct."
  R3: "Wording inconsistency exists but the grade is overstated; the intent is that no sentence says sweep finds result.md or stage.md. Medium wording fix."
```
