# Invariant probe (round 2.5), raw findings

Read-only probe. No test was run and no repository file was changed. Paths are relative to the worktree root.

ID: INV-001
CATEGORY: guard_conditions
ASSUMPTION: Correction (a) is enough if the new pull request skill line holds no `gh pr view` command.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The audit pattern (tests/skills/test_worker_contract.py 3282-3285) matches any `gh pr` or `gh api` text, in prose too (comment at 3270-3271: "prose that forbids or describes the verb" still needs a row). The neighbouring bullet headings hold "before `gh pr create`" (src/superclaude/skills/sc-pr-submit-protocol/SKILL.md 347). A new line that copies that heading, or that says "never run gh pr view", fails the same test. The correction must ban both strings in any form, not one command.

ID: INV-002
CATEGORY: sufficiency_challenge
ASSUMPTION: Forbidding the command text in the new line leaves the note workable at `--monitor 0` with `--pr <N>`.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 144 requires the note to read "the PR's head branch" at every level. The only line that reads the head name is the head binding bullet (SKILL.md 350), which is "L1+ only; L0 skips it". The plan gate bullet (347) reads only `baseRefName`. With the command banned from the new line, no line says how level 0 gets the name. The table-row option of the same correction does not have this gap.

ID: INV-003
CATEGORY: state_variables
ASSUMPTION: A table row added for the new line stays valid.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The key is the whole stripped line (test_worker_contract.py 3335, 3340-3342) and a second test fails on any key no longer present (5330-5335, not cited in the debate). Correction (b) adds a sentence to the same one-line bullet, and Task 6's own tests may force rewording. The row must be written after the bullet's final text, and every later reword must update it; test_worker_contract.py is otherwise edited only in Task 9 (plan line 205).

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: Other lines that the tasks edit or add could make an existing table key stale.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Searched the ten files under src/superclaude/skills and commands that Tasks 5 to 9 edit. Hits sit only on lines no task changes: commands/git.md 24, 25, 80-82 (Task 5 edits 83-84); commands/pr-submit.md 30, 94 (Task 6 edits 35-38); claim.md 9, 29, 30, 46, 151, 154 (Task 7 edits 164-170); templates/launch-prompt.md 35, 50, 53, 55 (new paragraph between 30 and 32); post-release SKILL.md 141, 457 (Task 8 edits 454); fix.md 25 (edit after 7); promote.md 40, 57, 58, 59 (plan line 188 says "outside the numbered command list"). No hits in refs/branch.md, release-prep SKILL.md or start-worker.md, so renumbering the create steps is safe. WORKER-CONTRACT.md and RULES.md are under core, outside the audit roots (3274-3278).

ID: INV-005
CATEGORY: interaction_effects
ASSUMPTION: Correction (b) has a place to go that breaks no limit.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The consensus names no file. In the guide section it must fit in 2 words: artifacts/guide-section-draft.md measures 498 and the cap is 500 (plan lines 21, 65, 74: over 500 means stop). It would also make Task 2's "five other allowed names" (plan line 77) six, and the plugin copy must follow. In the two skill notes only, the guide is no longer the single place that lists allowed names (plan line 15), and the Task 1 agreement test (plan line 45) does not check that text.

ID: INV-006
CATEGORY: collection_boundaries
ASSUMPTION: `.github/branch-roles.conf` exists wherever the note runs.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The pull request skill is installed into other projects. Its own evidence bullet already handles "when the roles file cannot be read" and reads the base branch's copy with `git show origin/<base>:.github/branch-roles.conf`, "never the checkout's copy" (SKILL.md 348). Correction (b) states neither the empty case nor which copy. In this repository the list is integration, staging, master (.github/branch-roles.conf 6-8), which covers both release heads (release.sh 553-554, 560-561).

ID: INV-007
CATEGORY: sufficiency_challenge
ASSUMPTION: One Constraints sentence makes the two pull request statements appear.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Gates from fix site to pull request text: (1) Constraints, read during the tasks; (2) the final review of `/sc:implement`, which reviews the diff (plan line 31), not pull request text; (3) the package then moves to `.dev/tasks/done/`; (4) submit step 7 of .dev/issues/1418/launch-prompt.md gives the body as `"..."`, and step 3 names only the issue line. No gate checks the two statements. The fix restores the rule, as line 30 does for follow-ups, but nothing verifies delivery. The debate settled only that line 29 omits the clauses (round2-variant-1.md, A-001 row).

ID: INV-008
CATEGORY: sufficiency_challenge
ASSUMPTION: The first required statement (nothing here creates an `auto/upstream/...` branch) is true.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: A search for `auto/upstream` in src, scripts, .github, docs and Makefile returns no line. tests/ and the repository root were not searched.

ID: INV-009
CATEGORY: interaction_effects
ASSUMPTION: Rewording the launch prompt paragraph (finding F3) is free of side effects.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The template is under src/superclaude/skills, so the audit reads it. A reworded sentence that names the push as a git command gives an unclassified line, and Task 7 runs that test (plan line 171). The whole-file digest (plan line 164) must be taken after the final wording.

ID: INV-010
CATEGORY: count_divergence
ASSUMPTION: The counts in the consensus agree with disk.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: decisions.md 17 and 18 hold the two clauses; plan 29 and 30 as described. CLAUDE.md is 18785 bytes; plus 19 gives 18804, cap 18846; no correction touches it. WORKER-CONTRACT.md: heading 311, bullets 313 to 321. release-procedure.md: fence 253 to 256, command at 255. readme_template.md 418 holds `feature/your-feature`. Seven findings: 1 blocking, 2 medium, 4 minor. One wording slip: the brief says the guide is "at 498 of 500"; it is 499 today and 498 after Task 2.

Categories with nothing further: none. No HIGH finding: no merged finding is wrong on disk.
