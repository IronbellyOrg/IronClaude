Persisted by the orchestrator on receipt, 2026-11-30T21:26Z, copied from the calibrator reply without edits. Calibrator class: sonnet slot (claude-gw-tier1b), disjoint from the two reviewers (opus slot, haiku slot) and equal to the executor class, so the three-way partition is degraded. The timestamp line the calibrator wrote reads "not supplied"; this header supplies it.

# Calibration Report

- **Card**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/reflect/pre-ownerDecisionC-20261130211708/t1-card.md
- **Rubric**: /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md (five reflection dimensions, arithmetic mean)
- **Tier**: 1 (UC-1, pre-execution review of a plan)
- **Timestamp**: not supplied (`input_absent: now_iso`)
- **Calibrator class**: blind calibrator with Read only. I wrote no file and ran no command.

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.93 | Every checkable citation matched. A few helper line numbers in the test file were not read, and one count in section 4 is wrong (see Findings). |
| Coverage completeness | 0.90 | All 31 INF rows have a quote, a cite, a ratio and a judgement. The card also lists the unmapped set, seven plan tasks, MF-01 to MF-13, and a section 11 of what was not read. The yes/partly tally in section 4 contradicts the table. |
| Deviation-classification clarity | 0.80 | Each row gets one of yes, partly or not fixed, and each defect D1 to D10 gets one plain statement. The card does not use the Aligned/Refinement/Drift/Regression labels. A few rows blend a verdict with a residual (INF-009, 021 and 028 are "yes with a named residual"). |
| Risk surface coverage | 0.88 | R1 to R7 cover overlap with 949, the blast radius of `finish()`, a double failure for a refused file, a time-of-check race, an unverified `env` type, a test-removal fragility and an environment-dependent test. The effect of a failed `chmod` on the file is covered under D2. Little reasoning is given on the cost of a wrong live-check result. |
| Recommendation actionability | 0.90 | Nine recommendations, each with a plan line target and a success criterion. Recommendation 8 is garbled ("run the failing test file again after `git stash` is not allowed; use a new Orca worktree through a coordinator"). |

## Stage-2 trace

| Step | Value |
|---|---|
| Mean of the five scores | (0.93 + 0.90 + 0.80 + 0.88 + 0.90) / 5 = 0.882 |
| Cap | None. The rubric defines no cap on the mean. It gives thresholds only: C below 0.85 escalates, and C at or above 0.90 is needed for the strict T1 STOP. |
| **Calibrated C** | **0.88** |
| Delta against the card's own grade | The card states no confidence figure. It states `best_practice_grade = 4/5`, which is a plan-quality grade, so I did not use it. |

Two structural signals in the card sit in the rubric's escalation territory whatever C is. The card reports `S_domains = 3`, which is an automatic ESCALATE under rule 4. It also reports `S_dev_density = 0.2581`, which is above the 0.20 line for automatic ESCALATE. The card does not mention either consequence. I did not check the ratio vectors beyond a plausibility read. INF-014 (2 of 8 content words, 0.250) is plausible.

## Spot-check record

I re-read about 40 citations. All matched unless marked otherwise.

**Defects**
- **D1:** `/home/coder/workspaces/IronClaude/.git/packed-refs` has no `refs/remotes/origin/ironbelly/issue-949`, and the loose ref file does not exist. The local branch exists: the loose `refs/heads/ironbelly/issue-949` holds `8920e4c9b2af...`, which matches the card. Whether it touches `orca_worktree.py` is UNVERIFIED, because I cannot run git.
- **D2:** `orca_worktree.py:183`, 197 (`os.chmod(tmp_name, 0o644)`) and 198 (`os.replace`) are as stated. Plan:44 does say a failed mode restore "leaves the old file as it was", which is wrong because the replace has already happened.
- **D3:** plan:96 contains "text after the prompt mark is never an empty prompt", and plan:28 puts the definition of "empty prompt" out of scope.
- **D4:** `./artifacts/` appears at plan:67, 143, 153, 164 and 167.
- **D5:** plan:67 says "Before the first edit of this task", which comes after Task 1's edit.
- **D6:** `tests/skills/test_issue_orca_worktree.py:1326-1334` (`SCREEN_QUESTION`, "Session name (Enter or Ctrl+C = untagged; untagged after 30s):") and the script docstring at lines 58-61 are as stated.
- **D7:** The launch form at `orca_worktree.py:1826-1829` always passes `--prompt`. I did not check the `orca agent launch --help` claim.
- **D8:** plan:143 has the unrunnable baseline clause.
- **D9:** `main_checkout` is at 305-307, `git_common_dir` at 298-302 (it already uses `--path-format=absolute`), and `finish()` takes `main_common`.
- **D10:** The stale-worktree return at 552-557 and the missing-source return at 561-563 are as stated.

**Gaps**
- **G1:** plan:19 is the only place the "no commit, push or pull request" rule appears.
- **G2:** plan:40 lists `RecursionError`, and the refusal list at plan:118 has no deeply nested JSON case.
- **G3:** plan:158-159 and `SUMMARY.md:10` (D2 row) are as stated.
- **G4:** Not checked. I did not read the `ccsession-orca` copy.

**Section 6**
- `run` at 132, `atomic_write_text` at 183, `WARNING_ORDER` at 230-239, `Outcome.as_dict` at 276 (`WARNING_ORDER.index` at 279), `first_symlink` at 435, `write_record` at 518, `finish` at 538-576 (copy block at 564, "not copied as is" note at 569-570), and the call sites at 652, 676 and 737.
- `guarded_record_path` at 372-381 checks only the common dir.
- `enforcement_preflight` settings loop at 1045-1049 and `disableAllHooks` at 1050-1055.
- `copy_issue_dir` names a tracked file at 487-489 before it compares content.
- `WORKER-CONTRACT.md` lines 124 (S3), 132 (S11), 139 (A3), 141 (input veto), 316, and 321-324.
- `SKILL.md` lines 91 and 161.
- `claim.md` line 109 ends with a colon, the table runs 111-120, and `## Wave 8` is at 122.
- `.gitignore` line 127 is `.claude/*` and line 128 is `!.claude/settings.json`.
- `test_issue_protocol.py:449-460`, and `test_worker_contract.py` lines 903-908 (the regex does not match a backticked `.json` path), 1241, 3787 and 4001.
- The test-file helpers `launch_scene` at 1345, `run_launch` at 1383, `launch_calls` at 1401 and `tree_listing` at 1405.
- `test_fo14_prev_files_and_tracked_files` at 732.

**INF quotes**
I checked INF-001 to 018 and 019 to 031 against `source.md`. Every quote is a verbatim substring of its cited line (4, 6, 7, 8, 9, 10, 11, 16, 17, 21, 22, 24, 29, 30 and 32).

## Findings that look wrong or overstated

1. **Section 4 tally is wrong.** It says "20 yes and 11 partly", then corrects itself to "8 partly". The table itself shows 8 partly and 23 yes. This is a bookkeeping error, not a substantive one.
2. **D1 is partly overstated.** The ref is missing, so the literal command fails. Plan:35 has an explicit fallback for that case: "If the branch `origin/ironbelly/issue-949` does not exist, say so to the coordinator and continue only on the coordinator's word". So the executor is not stalled forever, and the plan already anticipates the case. The real defect is that the plan names a ref that cannot be checked, which still warrants a fix. The claim that the local branch has no script commit is UNVERIFIED by me.
3. **D3 is arguable.** The sentence restates the existing input veto rather than defining "empty prompt". The card's reading, that it conflicts with plan:28, is plausible but not certain.
4. **D4 is low severity.** `./artifacts/` is relative to the package folder, which is the plan's own location. The earlier card's preference for repo-relative paths is a style choice, not a break.
5. **The card runs a script while calling itself read-only.** Its header says it ran a stdlib script that printed to stdout. That is consistent with section 11, but a stricter reader might object.
6. **Recommendation 8 is garbled.** It is not usable as written.

## Citations that could not be verified

- D7, and the claim that `orca agent launch --help` shows `--prompt` as optional (needs a command run).
- D1, the content of branch 949 (no `orca_worktree.py` commits, no uncommitted changes), and 949's plan.
- The mtime of `~/.claude/settings.json` ("Nov 30 16:25"), the `sha256sum` and `git check-ignore` outputs, and `Makefile` `sync-dev`.
- The 118 test functions, the `"effect"` mechanism at test file lines 33-39 and 62-63, the helper line numbers 181, 301, 321, 333, 341, 350, 354, 376 and 397, and the comparison at 2278-2290.
- The eight consumer test files named in plan:143 (existence and grep counts).
- `test_worker_contract.py` lines 241, 370, 531, 920-932 and 3916.
- `SUMMARY.md`'s D1 capture file, and G4's `src/superclaude/skills/ccsession-tag/ccsession-orca`.
- The two earlier review files.

I did not independently recompute the containment ratios for every INF row.
