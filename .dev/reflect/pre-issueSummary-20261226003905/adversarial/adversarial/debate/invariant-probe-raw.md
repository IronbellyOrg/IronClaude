# Invariant probe (round 2.5): raw findings

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1418`. "Plan" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md`. Read, Grep and `wc` only; no test was run and no repository file changed.

ID: INV-001
CATEGORY: count_divergence
ASSUMPTION: A-001: the plan's trims (34 words) offset its added text (34 words), so keeping the stop cases leaves the guide section 2 to 8 words over 500.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Measured with `wc -w` (same whitespace split as `tests/core/test_how_we_work_worktree_policy.py:213`). Section (guide lines 410-419): 499. Trims: 10 + 16 + 7 = 33, not 34 (the "Any other state (...)" sentence at `src/superclaude/core/HOW-WE-WORK.md:415` is 22 words, its short form 6). The draft at plan line 65 is 31 words, not 34. The plan as written lands at 497. Keeping "several worktrees" alone (2 words) gives 499 and fits with no further trim. Keeping both cases (9 words) gives 506, 6 over. The correct range is 0 to 6 over, not 2 to 8. Both advocates took the 34 from plan lines 63 and 67 (round1-variant-1.md "trims about 34 and adds 34"; round1-variant-2.md "10 + 17 + 7 = 34").

ID: INV-002
CATEGORY: interaction_effects
ASSUMPTION: The remedy for blocker 2 ("line 155 already points to the guide, so the edit can simply be dropped") leaves `CLAUDE.md` in agreement with the changed guide.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `CLAUDE.md:155` says "Two exceptions, as in the guide". After Task 2 the guide's Names bullet holds a new list headed "Exceptions:" with five other items and a form for work with no issue (plan line 65). The count in the unchanged, checksum-locked line then disagrees with the guide. `tests/core/test_claude_md_worktree_rule.py:59` shows the count is deliberate ("so the summary never overstates the rule"). The agreement check of plan line 43 compares six fragments only, so it stays green. Correcting line 155 needs the same owner approval as blocker 2 (`tests/core/test_project_claude_md_absolute_rules.py:20`). The merged finding should name this residue, or reword the guide draft so it does not call the new items "Exceptions".

ID: INV-003
CATEGORY: sufficiency_challenge
ASSUMPTION: Blocker 3's remedy (drop the pointer from `CLAUDE.md` line 128) is alone enough for `test_claude_md_does_not_grow` to pass.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Measured: file 18785 bytes, ceiling 18846 (`tests/core/test_project_claude_md_absolute_rules.py:93,100-102`), room 61. Line 128 without the pointer: minus 30, plus 29, net minus 1. That leaves 62 bytes for line 132 (73 bytes today), whose replacement text exists nowhere (round2-variant-1.md: "my hand count of a draft sentence, not plan text"). Plan line 83 words line 132 as "named by that section"; once line 128 carries no pointer, line 132 must name the section itself, about 45 bytes more. It fits, but only under a stated budget. Gates: (a) byte ceiling, not shown passed for line 132; (b) section checksum, passed only if line 155 is untouched; (c) Task 3 (plan line 90) still does not run this test file. The correction needs a byte budget (net growth of lines 128 plus 132 at most 61) and the test file added to Task 3's check.

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: Blocker 1 can be corrected the way blocker 2 is, by dropping the edit.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The consensus names the defect and no remedy. Dropping the edit is closed: `source.md:80` (REQ-1418004) requires the rendered prompt to carry the pointer, and plan line 43 lists `launch-prompt.md` as a pointer file. The only remedy is a new digest at `tests/skills/test_issue_protocol.py:2840`, which changes an existing assertion value, so plan lines 22 and 161 need a written exception. Precedent exists: comments at lines 2821-2839 record seven refreshes, each stating the card-moving text is unchanged; the failure message (2891-2892) guards card moving only, with no owner-approval wording, unlike the `CLAUDE.md` pin. Condition for the refresh: the new sentence stays outside the `stage.md` clause (template lines 32 and 68). Not traced by me: other readers of the template, `tests/skills/test_issue_protocol.py:3243` and `tests/skills/test_confirmation_channels.py:424`.

ID: INV-005
CATEGORY: collection_boundaries
ASSUMPTION: The three pins of blockers 1 to 3 are the only checksum or size locks on files the plan edits.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `STAGE_TEXT_PINS` (`tests/skills/test_issue_protocol.py:2761-2842`) pins four Wave 5 lines and the tasklist locator of `refs/claim.md`; Task 7's target, "## Wave 7: worktree" (`refs/claim.md:164`), is not pinned. Grep for `sha256|hashlib` in the 19 test files the plan names hits only prose in `test_worker_contract.py` and `test_issue_handoff_agreement.py`. `CLAUDE.md` lines 128 and 132 lie outside the locked section (starts at line 139). No plugin copy of `launch-prompt.md` exists. Limit: test files the plan does not name were not searched.

ID: INV-006
CATEGORY: collection_boundaries
ASSUMPTION: "Tasks 3 to 9" excuses every pointer file that fails after Task 2.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Of the 16 files in plan line 43, Grep finds both strings today only in `CLAUDE.md` (`docs/developer-guide/contributing-code.md` has the file name, not the section name). The other 15 are each edited by one of Tasks 3 to 9 (plan lines 83-86, 101, 117, 136, 154-155, 175-179, 197-198). No file is left outside the range.

ID: INV-007
CATEGORY: guard_conditions
ASSUMPTION: Fixing the minor finding on login-less examples by adding a login trips no other guard.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `tests/identity/test_no_typed_names.py:1-5,49-53` scans for branch role names only, not logins. `clayphi/issue-289-wtrule` is an accepted case at `tests/core/test_how_we_work_worktree_policy.py:66`.

## Categories with nothing further

- state_variables: zero findings. The cited positions hold on disk today (`CLAUDE.md` 128, 132, 155; guide 410-419; pins at 2816-2841 and 2886-2893), and the task-order assumption is stated in the diff analysis.
- count_divergence, beyond INV-001: 5 blocking + 1 medium + 2 minor = 8 = 7 + 1; 18846 - 18785 = 61; line 128 net +70 confirmed.
- Medium finding (lint): `.github/workflows/test.yml:3-7,235-241` runs lint and format checks on pushes and pull requests to the protected branches. Confirmed.
- "Stop and ask" stays exactly once in either remedy for blocker 5; no key phrase covers either dropped stop case (`tests/core/test_how_we_work_worktree_policy.py:149-183`).
