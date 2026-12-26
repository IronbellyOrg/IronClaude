# Round 2.5 invariant probe: faults in the emerging consensus

Scope: the three blocking fixes (B1 link assertion, B2 merge rule, B3 interrupt at either rename) and the non-blocking items. Read-only; nothing was run, so all runtime behaviour is inferred from code and text. "Plan" is `TASK-WF-plan01SafeSkillR-20261225-061906.md`, "source" is `source.md`.

## Findings

ID: INV-001
CATEGORY: sufficiency_challenge
ASSUMPTION: Adding test cases that raise KeyboardInterrupt from the first and second rename proves the B3 fix (nothing can delete the only old copy).
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: B3's data-loss path is an interrupt AFTER the first rename has completed (round2-variant-1.md "Deletion path"; round2-variant-2.md "The path"). A fake that only raises moves nothing: the installed folder stays at the target and the temporary folder holds only `new`. The unsafe build (delete the temporary folder in a `finally`, no first-rename handling) then passes that test. The first-rename fake must do the real rename and THEN raise. The test must also use `force=True` and `pytest.raises(KeyboardInterrupt)`, and must patch the same rename call the code uses (Task 1 writes it before Task 3 picks one, plan line 88).

ID: INV-002
CATEGORY: interaction_effects
ASSUMPTION: The two B3 clauses "put <temp>/old back if it exists and the target does not" and "do the put-back only when an old copy was moved" say the same thing.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: A natural reading of "was moved" is a flag set on the line after the first rename. In B3's own path (interrupt delivered as that rename returns) the flag is never set, so no put-back runs and the skill is left missing from its place, kept only in `.install-*`. The fix must define "moved" as disk state (`<temp>/old` exists), not as a flag. Basis: plan lines 88-89; consensus item B3.

ID: INV-003
CATEGORY: guard_conditions
ASSUMPTION: The B3 fix covers every way a rename can fail.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: B3 adds handling for an interrupt at either rename only. An ordinary error (OSError) at the FIRST rename still has no stated result: plan line 89 speaks only of "that second rename". It would leave `install_skill_command` as an exception; the call at install_skills.py:106 has no `try`, so the remaining skills are not installed, and `update` calls the step unguarded (main.py:385, :413), giving a traceback. `_run_step` covers `install` only (main.py:18-24, :217). The old copy is safe, and today's delete at install_skill.py:48 fails the same way, so this is robustness, not data loss.

ID: INV-004
CATEGORY: count_divergence
ASSUMPTION: The new interrupt test cases drop into the plan without other edits.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 32 orders "the twelve tests", line 52 accepts a file that "holds the twelve test functions named above", and line 96 lists which tests Task 3 must pass. Two new functions make fourteen and contradict lines 32 and 52; adding them as cases of `test_failed_swap_puts_the_old_skill_back` clashes with its "result is a failure" assertion (line 41), because an interrupt returns no result, and a first-rename case has no put-back in the second-rename sense. The fix must update lines 32, 52 and 96.

ID: INV-005
CATEGORY: sufficiency_challenge
ASSUMPTION: The B1 fix alone makes plan line 53 (failing-first cases fail on unfixed code) attainable and meaningful.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `test_failed_copy_keeps_the_installed_skill` (plan line 40) and `test_failed_swap_puts_the_old_skill_back` (line 41) never say `force=True` (source lines 106-107 do not either). Without it, today's code returns "already installed" at install_skill.py:40-44: a failure result, old bytes unchanged, no `.install-*`. Both tests then pass before the fix AND after it without ever reaching the copy or the swap, so a broken swap goes unnoticed. Lines 38, 43 and 45 state force; these two do not. Neither card nor any transcript raised this. Graded Medium because a builder can add `force=True` without contradicting the plan.

ID: INV-006
CATEGORY: sufficiency_challenge
ASSUMPTION: The B2 constraint ("merge origin/integration before each commit; the changelog entry is its own last commit after that merge") can be carried out and meets source line 124.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Without `--commit-tasks` the executor commits nothing (commit-step.md:117), so at first commit time `CHANGELOG.md` is already edited by Task 5 (plan line 128) and uncommitted. If the development branch changed that file, which source line 146 makes likely, git refuses the merge ("local changes would be overwritten"; inferred from git behaviour, not run). Source line 124 also says to WRITE the entry after taking in the newest branch; B2 only moves its commit. The fix needs: fetch (or the ref is stale), merge, then write the entry, or keep the entry out of the tree until the code is committed and merged. A bare stash is unsafe here (the stash list is shared across worktrees). Plan line 25's single test run "before the commit" also does not say whether it tests the merged tree. No acceptance check verifies the new constraint.

ID: INV-007
CATEGORY: interaction_effects
ASSUMPTION: "Whoever commits" can follow the B2 rule when the committer is the executor with `--commit-tasks`.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The executor commits at task boundaries (commit-step.md:123-124), so there is one commit per task or batch, not the two that B2 and plan line 25 picture. Its commit procedure (commit-step.md:127-141) has no merge step, so it would follow B2 only by leaving its protocol. "Never while a task is open" (commit-step.md:47) allows a merge between boundaries but nothing orders it there. After Task 5's commit, later `.dev/tasks` ledger and archive changes can also make the changelog not the last commit.

ID: INV-008
CATEGORY: guard_conditions
ASSUMPTION: Only the dangling-link test needs the exact refusal phrase.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: `test_linked_skill_is_refused_and_its_target_untouched` (plan line 43) still asserts only "link", and its temporary folder name `test_linked_skill_is_refused_a0` contains it (tmpdir.py:320-325). It does fail on unfixed code (the delete at install_skill.py:48 raises), but after the fix any failure message that holds the path passes, so the live-link refusal text is never checked. Same one-line repair as B1.

ID: INV-009
CATEGORY: guard_conditions
ASSUMPTION: The B1 phrase "is a link or a file, not a folder" fails on unfixed code and on a build with no link rule.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Unfixed code returns "Failed to install skill: <copytree error with path>" (install_skill.py:59-60), which does not hold the phrase, for all four cases (install_skills.py:102 is also false for a dangling link). A swap build with no link rule would fail renaming a folder onto a link and return or raise other text. After the fix the phrase is in the refusal message (plan line 80), so the gates at plan lines 96 and 117 can pass.

ID: INV-010
CATEGORY: state_variables
ASSUMPTION: B3's condition "target exists" is reliable, that is, the target is never a link or a file during the swap, and the put-back state covers a fresh install.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Links and files are refused before anything is created (plan line 78), and an existing folder without `force` returns early (line 82), so the swap sees only a folder or nothing. Temporary folder states: after copy {new}; after first rename {new, old}; after second {old}; a fresh install has no `old`, and B3 deletes the folder correctly. `_run_step` catches only OSError (main.py:23), so a re-raised interrupt leaves the loop and `install` as intended. Only two installers running at once could put something at the target mid-swap; not treated as a finding.

## Checked with no finding

- State variables: the temporary folder contents at each step (INV-010). The target folder placement and unseeded home are already in the consensus's non-blocking list.
- Guard conditions: the other failing-first name cases do fail on unfixed code: `.` and the empty name resolve to `skills/`, which holds `__init__.py` and so counts as valid (install_skill.py:114-116), and `../hooks` holds `hooks.json`. Of the twelve test names, only the two link tests put "link" in the first 30 characters and so in the temporary path.
- Collection boundaries: empty shipped list, one failing skill, several failing skills, command-served names plus failures (install_skills.py:144-150 with `and not failed`), and a fresh install with no old copy. No new finding.
- Existing tests against the swap: test_cli_install.py:970, :1072 and :1107-1117 are unaffected by reading.
