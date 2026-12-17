<!-- Provenance: merged by the orchestrator from reviewer-1-card.md (base) and reviewer-2-card.md; grades per the blind calibrations -->
# Merged reviewer findings (Tier 2, UC-1, plan TASK-WF-ownerDecisionC-20261130-204000)

Verdict: FAIL (2 Blocking). Plan: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-204000/TASK-WF-ownerDecisionC-20261130-204000.md

| id | source | task / plan line | finding | label | grade |
|---|---|---|---|---|---|
| MF-01 | R2 F2 | Task 7, plan:147 | First screen capture is taken after a finished `ready` turn, so it cannot show the startup text the check is meant to compare with (D1). An unprepared session also reads bare after one turn (SUMMARY.md:9-10). | HIGH | Blocking (Decision): changes the startup acceptance check |
| MF-02 | R2 F3 + Tier 1 D5 | Task 2, plan:70 | `git diff --name-only` lists repository paths only, so "no file outside the repository" (`~/.claude/settings.json`, the `ccsession-orca` wrapper) cannot fail. | HIGH | Blocking (Decision), borderline: a named acceptance check |
| MF-03 | R1 F1 | Task 1, plan:36, 43, 58 | `atomic_write_text` sets mode 0644 (`orca_worktree.py:197`); a narrower existing file is widened. Needs a 0600 file with a secret on a shared host. | HIGH | Medium |
| MF-04 | R1 F2 | Task 1, plan:39-43 | "Never raises" names only `OSError`; `UnicodeDecodeError`, `RecursionError` and, on older Python, `is_symlink` errors can escape; `read_settings` catches `(OSError, ValueError)` at `:966`. No non-UTF-8 test. | MEDIUM | Medium |
| MF-05 | R1 F3 | Task 1, plan:21, 130 | "Stays untracked" rests on this repository's `.gitignore:127-128`; the skill runs in other repositories too. | MEDIUM | Medium (consumer-unknown) |
| MF-06 | R1 F4 | Task 1, plan:15, 64 | A hand-edited `worktree.json` can point at the main checkout (`:372-381`); the writer would then switch off suggestions for the owner's own sessions. | MEDIUM | Medium |
| MF-07 | R1 F5 + Tier 1 gap | Task 6, plan:128 | The both-warnings test is only reachable through the "not copied as is" note (`:569-570`) or a failed `write_record` (`:573-575`); the plan names neither. | MEDIUM | Medium |
| MF-08 | R1 F6 | Task 2, plan:64 | The call's indent level is unstated; inside the `if real(source) != real(dest)` block it is skipped when source equals destination. No test covers it. | MEDIUM | Medium |
| MF-09 | R1 F7, F8, F12 + R2 F5 | Task 4, plan:91 | The contract bullet states "normally shows no grey suggestion" (marked unverified at plan:25), paraphrases the input veto more narrowly than `WORKER-CONTRACT.md:124, 139, 141`, and sits in a section that applies only to watcher-claimed issues (`:311`). | HIGH | Medium |
| MF-10 | R2 F1 | Task 5, plan:115 | The "atomic write" test checks cleanup and refusal, not atomic replace. Assert the inode changes on a content-changing rewrite. | HIGH | Medium |
| MF-11 | R2 F4 | Tasks 3 to 6, plan:134 | The run list has three test files; consumers that load the changed script or documents are omitted (`test_issue_l2_install.py:25-36`, `tests/hooks/test_launch_level_pre_push.py:31-43`, `tests/hooks/test_launch_level_guard_worker.py:347-353`, and others). No regression established. | MEDIUM | Medium |
| MF-12 | R2 F6 | Task 1, plan:34 | "Continue" if issue 949 has not merged rests on line ranges the plan itself marks UNVERIFIED (plan:23). Failure mode is a merge conflict. | HIGH | Medium |
| MF-13 | Tier 1 D1 (R1 confirmed) | Task 3 | A claim.md paragraph placed before the table separates the colon at `claim.md:109` from the table at `:111`. | none | Medium |
| MF-14 | R1 F8 | Task 4 | Placement and scope wording (person sessions). | LOW | Note |
| MF-15 | R1 F9 | Task 1, plan:42 | `==` treats stored `0` as false; use `is False`. | LOW | Note |
| MF-16 | R1 F10 | Task 1, plan:43 | `json.dumps` rewrites layout and non-ASCII escapes; values kept. | LOW | Note |
| MF-17 | R1 F11 | Task 2, plan:68 | "No settings file on copy failure" is too broad for a failed `write_record`. | LOW | Note |
| MF-18 | R1 F12 | Task 4, plan:91 | A backticked script name triggers `_check_repo_setup_gated`. | LOW | Note |
| MF-19 | R2 F7 | source.md:6 | "Plan only; no code edit" heading is not in the 15-row inventory; the plan covers it. | LOW | Note |
| MF-20 | Tier 1 D6 | Task 1 | Symlink swap race on `.claude` after the check (`mkstemp(dir=...)`). | none | Note |

Counts: blocking 2, label_high 6 (MF-01, MF-02, MF-03, MF-09, MF-10, MF-12), medium 11, note 7.

Follow-up from the invariant probe: INV-001 (external-file checksum form, UNADDRESSED, MEDIUM) belongs under MF-02; INV-002 (pair the startup capture with an unprepared control read) under MF-01.
Unresolved facts (nobody read them): whether `orca agent launch` accepts no `--prompt` (A-001); issue 949's edited line ranges (A-002).
