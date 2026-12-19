# Cut note (WORKER-BRIEF step 2)

Compared the plan's modules and tests with issue 1471 (its four comments of corrections included) and with `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.

- New code: one script, `scripts/preflight.sh`. The only other new code is `prep_at`, which is moved out of `promote.sh` (the one copy the issue asks to reuse), and the token `checks_pending`, which correction 2.4 of the issue needs to tell a slow CI from a red one. No new wait script: the wait is a short block of prose in `refs/promote.md` that calls `branch-landed.sh`.
- New tests: two for the preflight (a pass, one refusal), one for unassigned filing, one for `checks_pending` against `checks_not_green`, one for several follow-up issues. Every other test change is a deletion or a follow-the-text fix, plus the two pinned files the review found (`tests/skills/test_worker_contract.py` rows and `docs/testing/release/a6-baseline.md` lines).
- Cut from the first idea: a test per wait ending, a test for `prep_at` on its own, a test of the changelog headings, and any rewrite of `refs/helpers.md` (it names no removed rule).
- Kept although the issue does not list them, because removing `--team` and the questions breaks them otherwise: `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, `docs/testing/release/G01-routing-help.md` (a release test step that would fail a correct usage block) and `docs/testing/release/rehearsal.md`.
- Deviation noted: step 0 runs `propose` from a private checkout of `origin/<development>` (the owner's `--commit` when typed), not from the merged prep commit, because the merged prep commit is only known after `propose` has found it. `check --pr` runs from the merged prep commit, as the security correction says.
- Not built: no test of the prose wait block (the issue forbids a new wait script and prose tests); it is checked by review.

## Medium findings left open for the implementer (not repaired by the one Medium pass)

- F3: the Task 4 criterion "the word `assignee` appears in those files only in `--no-assign` and one new test" is too strict (helper item names are quoted in tests). Read it as: no test of `propose`, the team file or the assignee table remains.
- F4: Task 8 says the fix branch is "the branch name the worktree create call printed". That is not verified; read the branch from `orca worktree list` (or `git -C <worktree> branch --show-current`).
- F7: `refs/promote.md` line 20 says the checks wait ends in `checks_not_green`; after Task 5 a timeout is `checks_pending`. Edit that sentence in Task 8.
- F8: `refs/promote.md` has no `checks_pending` row and no `needs_approval` row: add them (the `needs_approval` row also exists in `SKILL.md`, Task 7).
