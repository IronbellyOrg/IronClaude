# Codegraph grounding

## Run state

- index_state: fresh (status call: 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-21T20:52:46Z)
- checked_at: 2026-12-21T20:57:32Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1367
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1367
- access: mcp (lookup tools listed); codegraph CLI 1.6.2 equals the pin; no index or init running
- graph tokens: none for the test file. `graph:ambiguous` for the name `check_staleness` (a second, unrelated function of that name lives in `src/superclaude/cli/audit/docs_audit.py:135`; every lookup below is pinned to the test file). Codegraph indexes Python only, so the Markdown record was resolved with Read and Grep.

## Resolved symbols

Test file `tests/docs/test_private_repo_protection_decision.py` (codegraph outline, 54 symbols, read before citing): `_record` (line 209), `_CONFIRMED_LINES` (221), `_run_rules` (231), `test_rules_on_strings` (253), `_FIGURE` (261), the nine rule functions `check_paired` (82), `check_sentence` (99), `check_staleness` (108), `check_status` (113), `check_decision` (122), `check_confirmed_lines` (129), `check_open_route` (135), `check_dependencies` (143), `check_section_order` (160), and the helpers `_latest_block` (47), `_next_nonblank` (64), `_value` (68), `_section` (73). Constants `_SENTENCE` (19), `_STALENESS` (26), `_SECTIONS` (31). No existing module-level name collides with the new names `_on_block`, `_without`, `_headings`, `_DEP`, `_BODY`, `_NO_SENTENCE`, `_KEYS`, `_BROKEN`, `test_each_rule_fails_when_its_input_is_broken`.

Record `docs/developer-guide/private-repo-protection-decision.md` (Read and Grep): the paragraph to reword starts at line 51 (revision 1) and line 186 (revision 2); lines 136 and 138 are the pinned sentence and staleness line; the markdownlint comments are at lines 132 and 263.

## Dependents

- `check_staleness` (test line 108): direct callers `_run_rules` (231) and `test_staleness_line_follows_the_sentence` (181); transitive `test_rules_on_strings` (253). All three are tests in the same file. Adding a message to the assertion changes no behaviour for them. Production dependents: none found in the index (an empty answer is not proof of absence; the plan names the three tests explicitly).
- The other eight rule functions are only read by the new test; none changes.
- The record paragraph is read by the page-level tests of the same file: `test_every_figure_carries_a_label` (280), `test_every_id_is_defined_by_a_table_row` (285), `test_no_owner_is_an_assumed_agent` (290). The new wording keeps "unverified", adds no id token and no "scribe".
- The record is linked from `docs/developer-guide/branch-protection-multi-repo.md` and `docs/developer-guide/documentation-index.md` (two links); the edit changes no link.

## Pre-check

Checked read-only after the plan was written (codegraph fresh, Read and Grep for the Markdown):

- Files named by the tasks exist: `docs/developer-guide/private-repo-protection-decision.md`, `tests/docs/test_private_repo_protection_decision.py`; Task 4's `./artifacts/notes-1-and-3-not-defects.md` is a new file in this package.
- Symbols named by the tasks resolve in the test file: `check_staleness` (108), `_run_rules` (231), `test_staleness_line_follows_the_sentence` (181), `test_rules_on_strings` (253), `_FIGURE` (261), `_record`, `_latest_block`, `_SENTENCE`, `_STALENESS`, `_SECTIONS`, `_CONFIRMED_LINES` and the nine rule functions.
- Record lines named by Task 1 hold the text to replace: lines 51 and 186 begin "The values of F1, F2, F3, F6 and F10 were read on 2026-12-11"; lines 43, 44, 172, 173 carry `ASSUMPTION:`; lines 132 and 263 are the markdownlint comments; lines 136 and 138 are the pinned sentence and staleness line.
- Dependents of the touched symbols that no task names: none found (production dependents of `check_staleness`: none in the index).
- Count: 4 tasks checked, 4 pass, 0 unnamed dependents.
