# Codegraph grounding: TASK-WF-issueCloseoutCoo-20261201-114645

## Run state

- index_state: fresh
- checked_at: 2026-12-01T11:46:45Z (UTC, taken right after the `codegraph_status` call)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-771
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-771
- access: mcp (the lookup tools `codegraph_search`, `codegraph_node`, `codegraph_callers`, `codegraph_callees`, `codegraph_impact` and `codegraph_files` are listed)
- status answer: "Changes since index: 0 added, 0 modified, 0 removed"
- tokens: none for the index. Markdown files (the contract, the command, the guide, the user guide) are not indexed, so their anchors come from Grep and Read (permanent floor); `graph:unresolved` is not recorded because no graph row was cited.

## Resolved symbols

Read from the files on this branch (`ironbelly/issue-771-archive-fix`, commit 366cf414d); the design's line numbers are for `origin/integration` at 2eba2d81f and are stale here.

| Name | File | Line here |
|---|---|---|
| `### Issue pipeline duties` (heading) | src/superclaude/core/WORKER-CONTRACT.md | 325 |
| `- **Completion.**` (bullet; the new bullet goes right after it) | src/superclaude/core/WORKER-CONTRACT.md | 353 |
| `- **Run note.**` | src/superclaude/core/WORKER-CONTRACT.md | 354 |
| `- **Wake order.**` (its text is pinned equal to docs/designs/issue-watcher-status-pipelines.md; do not edit it) | src/superclaude/core/WORKER-CONTRACT.md | 355 |
| `- **Never:**` | src/superclaude/core/WORKER-CONTRACT.md | 359 |
| `### Worked example: gate hit, answer, new Task` (end of the duties) | src/superclaude/core/WORKER-CONTRACT.md | 361 |
| `- **Never-as-worker list**` (unchanged) | src/superclaude/core/WORKER-CONTRACT.md | 24 |
| `_contract`, `_patched_copy` | tests/skills/test_worker_contract.py | 887, 1207 |
| `_duties`, `_ownership`, `_bullet`, `_without` | tests/skills/test_worker_contract.py | 3828, 3834, 4004, 4010 |
| `test_never_bullet_keeps_the_status_move_rule_and_adds_no_backward_move` | tests/skills/test_worker_contract.py | 4264 |
| last test in the file | tests/skills/test_worker_contract.py | 4269 to 4272 |
| `_text`, `_section`, `test_apply_is_passed_only_when_typed`, `test_boundaries_and_the_worker_rule`, `test_the_command_is_thin` | tests/commands/test_worktrees_command.py | 24, 49, 113, 144, 164 |
| `_KEY_PHRASES`, `_section`, `test_section_is_within_the_word_cap`, `test_mirror_is_byte_identical` | tests/core/test_how_we_work_worktree_policy.py | 149, 185, 211, 242 |
| `- **Lessons before removal.**` (bullet) | src/superclaude/core/HOW-WE-WORK.md | 365 |
| `**Who may run it:**` (user guide) | docs/user-guide/commands.md | 674 |

## Dependents

- `_duties()` has 13 callers in tests/skills/test_worker_contract.py (codegraph_callers, 13 found, shown 13 of 13). They read the whole duties text, so the new bullet must not contain the literal text `terminal send` (a test allows it only in the continuation bullet), must not hold the wake-order step markers of `_WO_STEPS`, and must not change the Wake order bullet (a test pins it equal to the design note).
- `_patched_copy()` has 12 callers (5 shown of 12; `graph:truncated`); the new mutation tests use it the same way and change none of them.
- `tests/core/test_how_we_work_worktree_policy.py` reads the guide section `## Worktrees and branches`: at most 500 words (492 now, so at most 8 more), pure ASCII, each key phrase exactly once, and the plugin mirror byte for byte equal.
- `tests/commands/test_worktrees_command.py` pins phrases in `src/superclaude/commands/worktrees.md` (kept): "Pass `--apply` only when the person typed it", "`archive` is the one verb that writes without it", "`list`, `retire` and `prune` are dry runs unless you type `--apply`", "Add `--apply`, a force flag or any other flag of its own", "Run as a dispatched worker"; the file must stay at most 110 lines (90 now), hold no em or en dash and no `src/superclaude/` path, and list none of `--force`, `--yes`, `--unattended`.
- The write-verb audit in tests/skills/test_worker_contract.py (`WRITE_VERB_RE`) scans src/superclaude/skills, commands and agents for `git add|commit|push|merge|...` and `gh pr|api`; the edit to worktrees.md must add none of those words.
- No plugin copy of `worktrees.md` or of WORKER-CONTRACT.md exists (checked with Grep over plugins/); the guide has one mirror: plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md.

## Pre-check

Read-only, no new readiness check (codegraph fresh from the Run state; Grep and Read for the markdown files, which the index does not hold). Result: 9 of 9 tasks checked, 0 problems.

- Task 1 and 2: `src/superclaude/core/WORKER-CONTRACT.md` exists; the lines that start `- **Completion.**` (353), `- **Run note.**` (354) and `- **Never:**` (359) each occur once; `- **Closeout.**` (349, the Dispatch id the new bullet points to) exists.
- Task 3: `src/superclaude/commands/worktrees.md` exists (90 lines); all five quoted edit anchors occur once (lines 17, 21, 40, 75, 81).
- Task 4: the replaced text `` `--apply`, and checks that comment first `` occurs once in `src/superclaude/core/HOW-WE-WORK.md` (line 365) and once in the mirror; the two files are byte for byte equal now (`cmp`), and the section holds 492 words against a cap of 500.
- Task 5: `**Who may run it:** a person only.` occurs once in `docs/user-guide/commands.md` (line 674).
- Task 6 and 7: `_duties`, `_bullet`, `_without` and `_contract` exist in `tests/skills/test_worker_contract.py`; the file's last test is `test_the_adoption_bullet_reads_claim_status_and_keeps_stage_status_for_the_plan_hash` (line 4269); `_duties()` has 13 callers.
- Task 8: `test_boundaries_and_the_worker_rule`, `_text` and `_section` exist in `tests/commands/test_worktrees_command.py`.
- Task 9: `_KEY_PHRASES` ends with `"issue 881"` (line 181) in `tests/core/test_how_we_work_worktree_policy.py`.

Dependents of the touched files that no task names (all stay unchanged on purpose):

- `docs/designs/issue-closeout-coordinator-route.md` still says "Nothing here is implemented" in its status line; the plan does not edit the design file.
- `CHANGELOG.md` has no entry for the new rule; the design does not ask for one.
- `docs/designs/issue-watcher-status-pipelines.md` holds the Wake order text that a test pins equal to the contract; the plan leaves the Wake order bullet untouched, so that design note stays valid.
- `~/.claude/WORKER-CONTRACT.md` (the installed copy) is refreshed by `superclaude install`, not by this plan.
- `docs/onboarding/ironclaude-onboarding.html` is read by `test_how_we_work_worktree_policy.py` (deck card); the guide edit is outside the text that test compares.
