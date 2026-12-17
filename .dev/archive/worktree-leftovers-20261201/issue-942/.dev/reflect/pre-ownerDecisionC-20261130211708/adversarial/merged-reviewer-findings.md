<!-- Provenance: merged by the orchestrator from reviewer-1-card.md (base) and reviewer-2-card.md; grades per the blind calibrations -->
# Merged reviewer findings (Tier 2, UC-1, plan TASK-WF-ownerDecisionC-20261130-211000, regenerated)

Verdict: FAIL (3 Blocking). Plan: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md

| id | source | task / plan line | finding | label | grade |
|---|---|---|---|---|---|
| MG-01 | R1 F1 | Task 2, plan:67, 73; Task 7, plan:167 | The checksum readings need `sha256sum ~/.claude/settings.json ~/.claude/WORKER-CONTRACT.md`; the launch-level guard classes any Bash text containing `.claude/settings` as TAMPER and denies it at levels W, WA, F, FS (`launch-level-guard.sh:781`, `:823`), and plan:29 says the executor runs under the guard. The same text sits in `git check-ignore ... .claude/settings.local.json` (plan:21; the Task 6 test runs inside pytest, so only the prose and any hand-run of it is affected). | HIGH | Blocking (Decision): the MF-02 acceptance check cannot run as written (conditional on the executor being a guard-bound session, UNVERIFIED) |
| MG-02 | R1 F2 + R2 F5 | Task 7, plan:157-159 | The control session is read only at startup. An unprepared session also reads a bare `❯` after a turn (`SUMMARY.md:10`), so the second read of the prepared session cannot show post-turn suppression, yet the pass rule counts a bare read as a pass. | HIGH | Blocking (Decision): the acceptance check for source item 5 and the open fact at plan:26 |
| MG-03 | R2 F1 + R1 F10 | Task 1, plan:44 | `atomic_write_text` publishes the new file at mode 0644 (`orca_worktree.py:197-198`) and the plan restores the old mode afterwards: a 0600 file with `env` entries is briefly world-readable, and a failed restore leaves 0644 while the plan says the old file stays as it was. Calibrators differ (R2: Blocking Safety; R1: Medium); the grade follows the rule that an unverified exposure of a possible secret stays open. | HIGH | Blocking (Safety) |
| MG-04 | R2 F6 + R1 D5 | Task 2, plan:67, 167 | The first checksum reading is taken after Task 1's edit, and "no task changed either owner file" overreaches by one task; the owner's live sessions may change the file, so a difference needs attribution. | MEDIUM | Medium |
| MG-05 | R2 F3 + R1 F6 | Task 3, plan:83 | The remedy "fix or remove the file ... then restart that worker" omits re-running the worktree step and is wrong when the launch preflight refuses an invalid file (`orca_worktree.py:1045-1048`). | MEDIUM | Medium |
| MG-06 | R2 F4 | Task 5, plan:122 | The atomic test checks the final state only; a delete-then-rename writer passes. | MEDIUM | Medium |
| MG-07 | R2 F7 + R1 F4 | Task 1, plan:35 | The start condition names `origin/ironbelly/issue-949`, which does not exist (only the local branch does); an empty log does not show 949's future edits do not overlap. Fallback is the coordinator's word. | MEDIUM | Medium |
| MG-08 | R1 F8 + F5 | Task 1, plan:35; Task 3 | The overlap check covers only `orca_worktree.py`; 949's Wave 8 and Task 3's insertion before `## Wave 8` in `claim.md:122` and the shared test file are not checked; "rebase" is impossible with a dirty tracked file and no commit. | MEDIUM | Medium |
| MG-09 | R2 F2 | Task 1, plan:59 | "carries no `disableAllHooks`" is false for a merged file that already sets it true; the unchanged preflight still refuses it. | MEDIUM | Medium |
| MG-10 | R1 F3 | Task 7, plan:156-157 | A read "at once" may land on the session-name question (`test_issue_orca_worktree.py:1326-1334`) or before the input row is drawn; the two reads are timed separately. | MEDIUM | Medium |
| MG-11 | R1 F7 | Task 4, plan:96, 98 vs 28 | The bullet defines "empty prompt" (text after the prompt mark is never one), which plan:28 puts out of scope; the test pins the phrase. | MEDIUM | Medium |
| MG-12 | R1 F11 + Tier 1 G2 | Task 5, plan:118 | `RecursionError` is refused in Task 1 but no test covers it. | LOW | Medium |
| MG-13 | R1 F9 | Tasks 2, 6, plan:67, 143 | `./artifacts/` paths do not say "in this package". | MEDIUM | Note |
| MG-14 | R1 F12 | Task 5, plan:121 | The settings code appears in `detail`, not `warning`, on the record-reuse path. | LOW | Note |
| MG-15 | R1 F13 | Task 6, plan:143 | The "fails on origin/integration too" baseline names no runnable command. | LOW | Note |
| MG-16 | Tier 1 G4 | Task 2 | Only the repository copy of the wrapper is checked. | LOW | Note |
| MG-17 | Tier 1 D9 | Task 1, plan:41 | `main_checkout(main_common)` already exists; the extra `git rev-parse` calls are avoidable. | LOW | Note |
| MG-18 | Tier 1 D10 | Task 2, plan:71 | The stale-worktree and missing-source returns before the writer are not named. | LOW | Note |

Counts: blocking 3, label_high 3 (MG-01, MG-02, MG-03 carry the reviewer label HIGH), medium 9 (MG-04 to MG-12), note 6 (MG-13 to MG-18).
Unresolved facts (nobody could read them): whether the executor of `/sc:implement` is a guard-bound session (A-001); issue 949's approved plan (A-002).
