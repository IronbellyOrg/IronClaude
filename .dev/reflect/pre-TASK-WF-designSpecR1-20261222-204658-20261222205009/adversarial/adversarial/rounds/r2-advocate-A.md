# Round 2: Rebuttals

### Variant A Rebuttal
This reviews the plan, not an implementation. Blocking follows the supplied rule, not how small the repair is.
Sources re-read: plan, the implementation steps, /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md (P); requirements, the required outcomes and order, /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md (R); design spec, including the earlier-review repairs, /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md (S).

1. **Early failing test: hold Blocking(Decision).** R:306 requires passing checks at each slice's end; R:309 separately requires writing the behavioural test first and recording its base-commit failure; R:313 expressly delays its passing guard assertion until guard wiring. P:227 instead first writes it in that later task. B identifies a scheduling constraint, not permission to discard the named earlier order. Record the baseline failure early and state how it stays outside the ordinary passing checks until wiring; do not require an ordinary collected test to keep failing through intermediate slices. If those requirements need reconciliation, that still changes named order or checks and therefore blocks under this rule, not Medium (R1-9 / C-011).

2. **Reuse and truthful-outcome labels: hold Blocking(Decision) and Blocking(Missing), respectively.** P:93,100 positively says equal identity and bytes reuse the record. R:249 requires execution facts to match too; the fix changes that existing reuse decision. By contrast, P:76,81,107 carries only parts of the outcome checks and omits the broader truthful-outcome and launch-success checks required by R:105. Those missing checks remain Missing. The distinction is an incorrect stated decision versus absent required checks, not different severity (R1-5 and R1-6).

3. **Own-evidence conversion: concede the unconditional impossibility claim; hold narrowed Blocking(Decision).** P:294,301 explicitly allows recording that the hook is not installed and listing raw files left in place. That branch can satisfy the acceptance wording; no actual already-cited logs in this future execution have been established. The independent defect remains: P:121 defines the history input as committed changes, while P:301 uses it to establish pending conversion compliance. Correct that named check to inspect current files; retain history checking separately. Conversion must respect the cited-file refusal. Hook absence does not disable the independently required commit-planner check at P:231 (R1-1).

4. **Carriage-return tests: hold Blocking(Missing), not Note.** S:172 explicitly requires both the parser task and the summarizer task to test a Windows-style CRLF ending and a lone carriage return. P:82 names one raw-carriage-return rejection case; only P:113 expressly supplies both input cases. The missing parser case is a named test deliverable, even though P:76 already states correct behaviour. Clarifying the separate 70,000-line fixture wording remains Note (C-016).

5. **Calibration repair scope: concede the narrower fix.** R:308 requires stopping when derived limits would not refuse raw fixtures. P:45 omits that stop, despite P:67 requiring refusal of the large prompt fixture. Add that stop and its test, Blocking(Missing). My earlier suggestion to exclude raw prompt copies may be a later repair if calibration stops, but it is not necessary to fix this finding and must not silently broaden classification or make all similarly named files saved prompts. Actual tracking and the resulting calibrated limit are not established by this rebuttal (C-004).

6. **Resource limits need a finding: hold Blocking(Missing); accept B's correction.** R:278,279 requires both timed checks and a streaming summarizer's memory bound. P:107,112,121,127 supplies neither those limits nor their verification. A coverage observation is not a repair finding. Keep the missing speed and memory requirements as one explicit finding, not an unsupported blanket claim that all eight non-functional requirements are absent (R1-7).

## Final merged-register grades
| Finding | Final grade | Reason |
|---|---|---|
| Own-evidence completion check (R1-1) | Blocking(Decision), narrowed | Correct the named pending-file check; withdraw unconditional failure and already-cited-file assumptions. |
| Backup-state record validation (R1-2) | Blocking(Decision) | The required accepted write cannot pass with only an allowed-key change. |
| Saved-prompt metadata comparison (R1-3) | Blocking(Decision) | Resolve the conflict between generated headers and the required passing template comparison. |
| Durable raw copy and atomic summary (R1-4) | Blocking(Missing) | Required publication guarantees and their checks are absent. |
| Reuse with matching execution facts (R1-5) | Blocking(Decision) | Correct the explicit bytes-only reuse decision. |
| Truthful outcomes and launch evidence (R1-6) | Blocking(Missing) | Required broader outcome and launch-success checks are absent. |
| Speed and memory limits (R1-7) | Blocking(Missing) | Required numerical bounds and their checks are absent. |
| Review and transcript retained content (R1-8) | Blocking(Missing) | Required retention rules and tests for those two kinds are absent. |
| Baseline failing test written early (R1-9) | Blocking(Decision) | Restore the named earlier order without abandoning passing slice checks. |

## Limits
Skipped shell commands, test execution, measurements and Git inspection. Actual hook installation, existing citations, fixture tracking and calibrated thresholds remain unverified; these are plan defects, not measured runtime failures.
