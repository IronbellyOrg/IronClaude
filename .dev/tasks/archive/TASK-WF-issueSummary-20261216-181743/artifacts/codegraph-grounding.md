# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-16T18:17:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps
- projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps
- access mode: MCP tool `codegraph_status` (0 added, 0 modified, 0 removed since indexing)
- tokens: none. Lookups used for this plan were Grep and Read: the work is prose, shell and test text, and the lookups were by exact sentence or test name, which Grep answers directly.

## Resolved symbols

- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`: Wave 1 bullet at line 43, Wave 2 stage, recheck and commit lines at 48 to 51, Will Not Do at line 96.
- `src/superclaude/commands/release-prep.md`: Will Not bullet at line 63.
- `tests/skills/test_release_prep_protocol.py`: `test_check_runs_before_commit` (takes the first check line only).
- `tests/commands/test_release_prep_command.py`: `test_boundaries_match_the_skill_will_do_and_will_not_do` (command equals skill).
- `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py`: `cmd_lineage` (ancestry against `refs/remotes/origin/<branch>` at lines 245 to 247), `cmd_finish` (report write at 630, manifest write at 634), `_write_text`.
- `tests/skills/post_release_fixtures.py`: `make_repos`, `Repos.tag_seed`, `Repos.push_seed`, `run_resolve`, `TEMPLATES`, `SCRIPT`.
- `tests/docs/test_post_release_docs.py`: `ROOT` (environment override `POST_RELEASE_DOCS_ROOT`).
- `src/superclaude/skills/sc-release-protocol/SKILL.md`: hand-off line 91 and Return contract line 117; `docs/user-guide/commands.md` line 499; `src/superclaude/commands/release.md` lines 20, 52 and 59.
- `tests/skills/test_release_protocol.py`: `ledger_rows` and the two ledger tests at lines 1868 and 1894.

## Dependents

- The tests that read a file this plan edits: `tests/skills/test_release_protocol.py` reads `.dev/issues/1385/findings-ledger.md` (rows with an id of the form B, M or N plus digits; it pins 23 rows, the OWNER-GATED set B1, M11, N3, the NO-CHANGE set N1, N4, N7, the word "failed" or "mutation run" in every FIXED row, the text `2bb70aefa` in M12, and `1377`, `scope check` and `pr-body.md` in N7); `tests/docs/test_post_release_docs.py` reads the issue 1386 evidence folder and bars the text `.dev/issues/1386/` there.
- No test reads the release-testing ledger snapshot, the release-testing owner patch folder, the frozen-head ledger or the owner hand-off file (Grep over `tests/` for their names).
- Callers of `_write_text` in `resolve.py`: `cmd_stub` and `cmd_finish` only.

## Pre-check

Run 2026-12-16 after the plan was gated (read-only; Grep, Git and Read, no new readiness check):

- All 33 repo paths checked (the files the 13 tasks edit or read) are tracked on the base commit (`git ls-files --error-unmatch`); none missing.
- Symbols resolve: `cmd_lineage`, `cmd_finish`, `_write_text` in `resolve.py`; `_write_text` has exactly four call sites (lines 582, 583, 630, 634), all in `cmd_stub` and `cmd_finish`; `make_repos`, `Repos.commit`, `Repos.push_seed`, `Repos.tag_seed`, `run_resolve`, `SCRIPT`, `TEMPLATES` in `post_release_fixtures.py`; `test_check_runs_before_commit` (line 73), `test_boundaries_match_the_skill_will_do_and_will_not_do` (line 88), `_SECTION_SHA256` (line 34) and `test_rule_section_is_unchanged` (line 68, parametrized over the section headings).
- Quoted phrases occur once each where the tasks say: `With no version the script printed facts`, `Choose the version for the owner` (skill and command), `The never-as-worker list (`, `Some commands are never workers:`, and the release `The result block is printed last` at line 117.
- Dependents not named by a task: the tests that read an edited file are the two listed under `## Dependents`; Task 10 and Task 9 name their pinned constraints. No further dependents were found.
- Not graph-derived: no `graph:*` token applies, because every lookup was by exact text or test name.
