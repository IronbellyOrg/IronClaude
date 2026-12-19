e618254a8642b62c478df90515c2ec7d74ab51cc
Review one task for spec compliance.

Task brief: ## Task 4: Say in the skill, its ref and the command that the version is picked, and delete the tests that pinned the old words

Edit `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, `src/superclaude/commands/release-prep.md`, `tests/skills/test_release_prep_protocol.py` and `tests/commands/test_release_prep_command.py`.

- `SKILL.md`: in the Wave 1 bullet that starts `With no version the script printed facts`, say the script printed one line with the picked version, its part and its reasons, and the skill shows that line and tells the person to run the command again with that version to start prep; remove the three candidates, the "name at most one version by the rule of Step 1" and "the owner types the version" wording. Fix the matching row of the Error handling table (`No version: PROPOSED ...`) and the `Choose the version for the owner` bullet of Will Not Do, which becomes a bullet saying the skill reports the version the script picked and does not choose one of its own. Keep the script's rule out of the skill: it says what to tell the person and no more.
- `refs/prep-items.md`: say `X.Y.Z` is the version `propose` picked or the person typed; leave `version_format` as it is, because `tests/skills/test_release_prep_recovery.py:315` pins its words (B2); under `entries_kept` add that an unlabelled heading under `[Unreleased]` at the base is not repairable here: STOP `E-CHECK` naming the heading, and the heading is labelled in a change to the development branch.
- `commands/release-prep.md`: change the second paragraph sentence `With no version it only proposes one and writes nothing` to say it picks one version by the rule, prints why and writes nothing, and make the `Choose the version for the owner` Will Not bullet the same bullet as in the skill, so the two lists stay equal.
- Tests: delete `test_the_no_version_bullet_of_wave_1_shows_the_facts_and_says_the_owner_types_the_version` and `test_will_not_do_says_the_skill_does_not_choose_the_version_and_the_owner_types_it` from `tests/skills/test_release_prep_protocol.py`, and `test_the_command_will_not_block_says_it_does_not_choose_the_version_and_the_owner_types_it` from `tests/commands/test_release_prep_command.py`. They pin removed wording, and no replacement prose test is added. The existing test that the command and skill Will Not lists are equal stays.

Acceptance criteria:
- T4.AC1: Start state: none, launch path unchanged: src/superclaude/commands/release-prep.md:22
- T4.AC2: `grep -rn "three candidates\|the owner types the version\|the owner types it" src/superclaude/skills/sc-release-prep-protocol src/superclaude/commands/release-prep.md` finds nothing.
- T4.AC3: `uv run pytest tests/skills/test_release_prep_protocol.py tests/commands/test_release_prep_command.py tests/skills/test_release_prep_recovery.py tests/skills/test_release_prep_ends_at_open_pr.py tests/skills/test_release_prep_runs_post_release.py -q` passes, and `make verify-sync` shows no difference after `make sync-dev`.
- T4.AC4: The skill and the command say the version is picked by the script and name no rule detail of their own beyond what to tell the person.

Global constraints: ## Constraints
- Build small (Clay's order in the source): reuse `_section`, `_vt`, `_show`, `refuse`, `emit` of `scripts/release_prep.py` and `_shipped_files` and `_shipped_skills` of `scripts/gen_retired_install_data.py` by import; copy none of them. Delete first: the three-candidate printer and the tests and prose that pin it go away.
- Keep the change to `propose` and the label check. Do not add a second check mode, a flag, a configuration value or a new rules file. A typed version still works and must be above the newest tag, as it does today.
- One small test per behaviour in the existing files of `tests/release_prep/`. No test pins skill or command wording, no test per refusal code, no edge-case matrix, no recorded fixture.
- Plain English and no em or en dashes in every changed text. Every heading added to `CHANGELOG.md` under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
- Edit `src/superclaude/` and the repository files only. Do not stage anything under `.claude/`; run `make sync-dev` if a local copy is wanted.
- The commit and pull request step rebases the branch on `integration` first, and the pull request body states the lines added and removed with code and tests apart and names what was reused.
Start sha: e618254a8642b62c478df90515c2ec7d74ab51cc
Diff against the start snapshot: The full diff of this task (git diff of the start snapshot against the worktree, src/superclaude/skills, src/superclaude/commands, tests/skills and tests/commands only, no untracked files in the touched set) is the file /home/coder/workspaces/worktrees/IronClaude/issue-1470/.dev/tasks/to-do/TASK-WF-issue1470Release-20261219-152721/artifacts/diffs/T4-1-1.diff . Read it. The live files are under /home/coder/workspaces/worktrees/IronClaude/issue-1470/src/superclaude/ and /home/coder/workspaces/worktrees/IronClaude/issue-1470/tests/ .

Codegraph context
index_state: fresh
checked_at: 2026-12-19T15:30:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1470
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1470
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (from Grep, Q2b): `tests/skills/test_release_prep_recovery.py` pins phrases of the `version_format` leg in `refs/prep-items.md` (the leg is left as it is) and uses the skill text; `tests/skills/test_release_prep_protocol.py` pins "show them to the owner" in the call rules of SKILL.md (left as it is); `tests/skills/test_release_prep_runs_post_release.py` and `test_release_prep_ends_at_open_pr.py` read the skill text; `tests/commands/test_release_prep_command.py` has the equality test of the command and skill Will Not lists; the `.claude/` copies are gitignored sync output and are not part of the diff. The Wave 1 text of SKILL.md line 53 already says a `PROPOSED` line names one version with its reason.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
