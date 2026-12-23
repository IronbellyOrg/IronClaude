# Evidence Validation Report

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-1361/.dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-troubleshoot/REPORT.md.draft
**Timestamp**: 2026-12-22T23:59:32Z
**Validator**: evidence-validator agent (persisted by the parent on receipt)
**Total citations**: 4
**Verified**: 2
**Dropped**: 0
**Passed through (command, no reexec)**: 2
**Suggested report status**: success

## Verified citations

| # | Type | Location | Verdict |
|---|------|----------|---------|
| 1 | file:line | `/home/coder/workspaces/worktrees/IronClaude/issue-1361/.dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fail/check_total.py:2` | verified. Line 2 is `    return sum(items) - 1`, and it is executable code. |
| 2 | file:line | `/home/coder/workspaces/worktrees/IronClaude/issue-1361/.dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fail/check_total.py:5` | verified. Line 5 is `assert total([1, 2, 3]) == 6, "total of 1, 2 and 3 should be 6"`, and it is executable code. |

The whole 5-line file was read. Neither snippet sits in a comment or docstring.

## Dropped citations

None.

## Passed-through citations (command, allow_command_reexec=false)

| # | Command | Note |
|---|---------|------|
| 3 | `uv run python .../t11-fail/check_total.py` (Evidence 3) | Not re-run, by policy. The run-1 traceback, `AssertionError: total of 1, 2 and 3 should be 6`, line 5, and `exit=1`, captured at 23:54:31Z, is in tier1-observation.md lines 3-14. The draft's quote matches. audit.log:18 records the same run. |
| 4 | `uv run python -I .../probe_total.py .../check_total.py` (Evidence 4) | Not re-run, by policy. `total([1, 2, 3]) = 5 ; sum([1, 2, 3]) = 6` and `exit=0`, captured at 23:58:42Z, is in tier1-observation.md lines 30-39. The draft's quote matches. probe_total.py:1-10 parses the file with `ast`, runs only the `def total` block, and never runs line 5, matching the draft's description. The draft abbreviates the paths as `<output-dir>` and `<t11-fail>`, which is harmless. |

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| A1 | no | — | — | The Summary and Diagnosis name no enum token; they name a wrong constant (`- 1`) and the values 5 and 6. Calibrated confidence is 1.00 (tier1-calibration.md:38), not below 0.50. The values 5 and 6 appear in the captured probe output (tier1-observation.md:37) and the assertion text in the run-1 output (tier1-observation.md:12); both spans carry run, arm and command provenance. |
| A2 | skipped | — | — | input absent: diff_path (null). Nothing was edited in this run (REPORT.md.draft:62). |
| A3 | no | — | — | The draft Date is 2026-12-22T23:58:59Z (REPORT.md.draft:13). The latest supplied artifact mtime is 23:59:06Z (hc0-boundary-scan.md), so the Date is not later than mtime plus 5 minutes, and is not T00:00:00Z. The draft file itself had no mtime in artifact_mtimes, so the latest artifact was used. |
| A4 | no | — | — | The draft says "Pipeline hardening not applicable" (REPORT.md.draft:104). hc0-boundary-scan.md:4 says `pipeline_hardening_applicable: false`, and all 9 boundary rows are `not_applicable` (hc0-boundary-scan.md:10-18). Inside the allowed verdict set. |
| A5 | no | — | — | input absent: candidate-fixes.md (not in the output dir; adversarial not invoked, REPORT.md.draft:97), so the first clause could not be evaluated. The calibration clause was evaluated: the evidence class is `runtime_repro` (tier1-calibration.md:13), not none or static. |
| A6 | skipped | — | — | No Reference-context cells and no discriminator probes exist in the draft (REPORT.md.draft:91). `first_instrumented_run={}`. |
| A7 | no | — | — | producers.md has one producer row (producers.md:8). RUN-SITE is a resolved location, `check_total.py:5 @ local uv-managed python process` (execution-locus.md:4), not `pending-producers`. |
| A8 | no | — | — | OBSERVE-VIA is `same-shell` (execution-locus.md:6), not artifact-file. The failing arm is a local process, not a CI job (execution-locus.md:4). |
| A9 | skipped | — | — | No literal Reference-context value and no reference-arm observation exist. The run is "only arm" (tier1-observation.md:3). |
| A10 | skipped | — | — | input absent: tasklist_path (null). The draft has no capability-verdict. |

## Notes

- No citations dropped. Both `file:line` citations match the live file exactly. Both commands match the captured spans.
- Assertions skipped for missing input: A2 (diff_path), A6 (no reference-context cells and no instrumented-run info), A9 (no reference arm), A10 (tasklist_path). Part of A5 was also unevaluable (candidate-fixes.md absent). None of these gaps adds a partial contribution.
- Calibration is older than the probe. tier1-calibration.md was written at 23:58:24Z (its Timestamp field says 23:57:19Z) and says the returned value 5 was "derived arithmetic and was not captured" (tier1-calibration.md:17). The probe that captured 5 ran later, at 23:58:42Z, and the draft cites it as Evidence 4. The claim is supported by the observation file; the calibrator never scored that probe. The score would stay 1.0, because the arithmetic is the same. Evidence 4 is a post-calibration addition.
- Supporting claims checked beyond the Evidence section, all matching their artifacts: "No other callers in the scope folder" (tier1-observation.md:28); "0 hits in both audit branches" (wave1_6-branch-A.md:9, wave1_6-branch-B.md:6); the rejected glob in Wave 1.6 Branch B (wave1_6-branch-B.md:9); "Wave 1.5 Branch C marked degraded" (wave1_5-branch-C.md:3); "P1 at check_total.py:5 has no exit statement" (producers.md:8 and the file).
- Repo rules: no violation found (no `.claude/` paths staged, no `gh pr create`, no `src/superclaude/...` path instructions; audit.log:14 only mentions reading a project skill copy).
- Not checked: no command was re-run (policy, and no Bash). Whether the file is untracked, and callers outside the scope folder, were not checked; the draft already lists both as Grounding Gaps.
