# Reflect report (UC-1, pre-execution): TASK-WF-fixIssue1446AGov-20261218-031325

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.81
citations_total: 25
citations_revalidated: 25
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: null
```

The evidence validator re-read all 25 file:line citations and dropped one: B1's citation of `tests/skills/test_launch_prompt_handoff.py:385` (that test splits at the first "Last step", so a second "Last step" does not fail it). Three wrong line numbers were corrected below. Status is `partial` because a citation was dropped.

## Verdict

FAIL: the plan has one blocking finding. The plan is `.dev/tasks/to-do/TASK-WF-fixIssue1446AGov-20261218-031325/TASK-WF-fixIssue1446AGov-20261218-031325.md`; its spec is `source.md` in the same folder. Engine: panel (Tier 2, two reviewers: analyzer on claude-sonnet-5-5, qa on claude-haiku-5-5; the third seat had no model in an anthropic-only run). The merge was done through the adversarial skill (merge_method adversarial, convergence 1.0). The merged verdict is `adversarial/merged-output.md`.

## Coverage matrix

Parsed requirements 5 of 5 covered (REQ-1446001 to REQ-1446005, each on a `Covers:` line of Tasks 1 to 5). Inferred (Pass 2) rows 5 of 5 matched. Union coverage 10 of 10 = 1.00; `coverage_pct` 1.00; unmapped none.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|--------|----------------|----------|--------------|
| INF-001 | "Do not weaken the guard: no other address, no other Run, no expansion, multiline, pipeline, chaining or redirection." | source.md:3 | Constraints bullet 3, Task 1 |
| INF-002 | "First find the actual refused command and add a failing regression test." | source.md:3 | Constraints bullet 1 (by substitution, see M2), Task 2 |
| INF-003 | "Pins the exact brief text and the `Report:` line position; must change with the brief." | source.md:32 | Task 3 |
| INF-004 | "leaving src/superclaude/hooks/scripts/launch-level-guard.sh unchanged in strength" | source.md:3 | Constraints bullet 3, Task 1 |
| INF-005 | "use the result-file-only alternative, aligning the brief and src/superclaude/hooks/scripts/worker-stop-guard.sh, only if diagnosis shows it is needed" | source.md:3 | Constraints bullet 1 |

## Findings

Counts: blocking 1, Medium 5, Note 3 (`finding_counts: {blocking: 1, label_high: 0, medium: 5, note: 3}`). The merged verdict's M3 (guard-refused body words) was folded into B1 after the orchestrator ran the guard, so it is not counted twice.

### Blocking

- **B1 (Decision).** Task 3 (plan line 60) tells the executor to write "no git, gh or issue-pipeline command words" into the brief rules, and Task 4 (plan lines 73 to 76) repeats those rules in the launch prompt. `tests/skills/test_issue_protocol.py:363` forbids `issue-pipeline`, `gh issue`, `gh label`, `gh project` and `gh api` in every rendered launch prompt, and Task 4's own acceptance command runs that test, so following the plan as written fails its acceptance check. Affected action: completing Task 4. The rules sentence must also stay clear of the other pinned strings: `gh pr` and `git add|commit|push|merge|stash` (`tests/skills/test_worker_contract.py:3242`; a match must be classified there), `block:` (`tests/skills/test_issue_orca_worktree.py:1400`), and the phrases "wait for approval" (`tests/skills/test_turn_end_marker.py:32`) and "stop and ask" (`tests/skills/test_turn_end_marker.py:40`). The orchestrator also ran the shipped guard on 2026-12-18 (`.dev/issues/1446/scratch/test_probe_words.py`): a worker body that contains the word `orca`, `tmux`, `screen`, `ccsession`, `install_hooks` or `.claude` is refused (`src/superclaude/hooks/scripts/launch-level-guard.sh:563`, `:593`, `:599`); so is a body with a backtick, a dollar sign, a line break or more than 8192 bytes; a plain-word body is allowed. A documented call that does not warn about those words leaves the worker with trial and error, which REQ-1446001 forbids. Repair: name the refused-word list in Task 3 and Task 4 as words the worker must keep out of the body, and write the launch-prompt version so the prompt itself contains none of the strings pinned above (the brief template has no such ban and may spell the words out).

### Medium

- **M1.** Task 5's last acceptance bullet (plan line 92) cannot pass literally: `?? .dev/issues/1446/` is untracked from the start. Say "no other tracked file changed".
- **M2.** The plan does not say the incident command is unrecoverable (`.dev/issues/1446/issue-body.md:32`); the matrix row "find command, failing test first" reads as covered. Mark it "covered by substitution".
- **M4.** Task 4's seven test files omit `tests/skills/test_turn_end_marker.py`, which scans the launch prompt template. `tests/skills/test_worker_contract.py` also scans it but is not an allowed file. Add the first to the acceptance run and tell the executor to stop and ask if a new write-verb hit needs a classification outside the allowed files.
- **M5.** The outcome mapping covers failed and blocked only; `result.md` also allows `partial`, which WC-5 maps to succeeded (`src/superclaude/core/WORKER-CONTRACT.md:68`).
- **M6.** The new no-Dispatch sentence must not restate or change the pinned sentence at `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:26`; reword to "follow the no-Dispatch rule above".

### Notes

- **N1.** Plan line 65 says the six head lines and the `Launch marker:` line are compared with the worker contract copy. The six-prefix comparison exists (`tests/issue_pipeline/test_brief.py:390`); only the marker clause is wrong (the marker is pinned at `tests/issue_pipeline/test_brief.py:264`). Both reviewer cards wrongly said the comparison does not exist.
- **N2.** Task 2 does not say how level names map to the `LEVEL_FILES` keys (W, WA, F, FS; `tests/hooks/test_launch_level_guard.py:781`). A probe of the plain call at all four levels showed it allowed.
- **N3.** The spec's brainstorm-then-design routing line is not a requirement at Stage plan (`.dev/issues/1446/next-steps.md:6`).

## Grounding notes

- The diagnosis in the plan Constraints was produced by running the shipped guard through the test harness on 2026-12-18; probe files: `.dev/issues/1446/scratch/test_probe.py`, `test_probe_levels.py` and `test_probe_words.py` in that folder.
- The blind calibrator scored card 1 at C = 0.84 and card 2 at C = 0.79; the Tier 1 card scored C = 0.81, below 0.85, which forced Tier 2 (rule 6).
- The citation pre-check (`panel/precheck.json`) flagged all 22 reviewer citations as `missing-file: not-in-snapshot` because reviewers cited repo-root paths and the snapshot lists package-relative paths; this is a path-form mismatch, and every citation went to the evidence validator re-read set.
- `judge_identity`: unknown (the adversarial return contract names no judge).

## Notes on skipped steps

- Verification run, reachability gate and runtime-surface sweep: not applicable to a pre-execution review.
- Reuse sweep (Step 4a): not run; the plan names no new symbol.
