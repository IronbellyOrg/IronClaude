# Codegraph grounding (plan TASK-WF-designSpec-20261222-091641)

This package is the Medium-pass repair of `TASK-WF-designSpec-20261222-083312`, which was the first regeneration of `TASK-WF-designSpec-20261222-072455`. The repair touched only Task 4, Task 9 and one Constraints line (deletion by `git rm` or plain removal; residual-risk record in the evidence file). The codegraph readiness check ran once for the run (below); this repair reuses it and adds no second check. The grounding below is carried forward unchanged from the predecessor, because no symbol, file or caller the plan names was changed by the repair.

## Run state

- index_state: fresh (MCP `codegraph_status`: 5672 files, "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-22T07:25:57Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1583
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-1583
- access: mcp (lookup tools listed)
- switch: SUPERCLAUDE_CODEGRAPH_PRIMITIVES unset; no build running
- tokens: none

## Resolved symbols

| Symbol | File:line (read before use) | Note |
|---|---|---|
| `_REPO`, `_FIXTURES`, `STYLE`, `_SCAN_TREES` | tests/skills/test_review_severity_rule.py:24-28 | `_REPO` is the scan's `cwd` |
| `_tracked_text` | same :36 | `git ls-files -z`, `check=True`, `lru_cache` |
| `S_OPENINGS`, `canonical_rule_bullets` | same :69-75 and :78-96 | the guide cites `:69-75`, which holds `S_OPENINGS` only |
| `S1_S3_FILES`, `S5_FILES` | same :181, :194 | `S5_FILES = S1_S3_FILES[:6]` |
| `test_e_every_cap_edits_row_holds`, `test_j_every_sweep_edits_row_holds`, `test_ej_fixtures_are_byte_copies_of_the_plan_tables` | same :283, :290, :297 | counts at :285 (52) and :292 (25) |
| `NO_CONDITIONAL_PASS`, `test_g_no_conditional_pass_kept` | same :358, :367 | section (g) spans 356-368; lines 354-355 and 369-370 are blank |
| `PKG`, `_names`, `_PACKAGE_RESOURCES`, `_force_include_roots`, `_assert_present`, `_isolated_home`, `_install_templates` | tests/unit/test_cli_install.py:38, 41, 52, 437, 456, 464, 957 | baseline line 302 names the retired member; the baseline test spans 1005-1013 |
| `install_templates`, `list_available_templates`, `list_installed_templates` | src/superclaude/cli/install_templates.py | copies by `rglob`; no filename list |

## Dependents

Rows are leads; each call site below was confirmed by reading the line, or is named as a dependent only.

- `canonical_rule_bullets` (tests/skills/test_review_severity_rule.py:79): callers in the same module (`test_b_...` :103, `test_a_matcher_ignores_the_new_rule_text` :163, `test_c_s1_s3_copied_verbatim` :198, `test_d_canonical_cap_text_in_style` :250) and importers `tests/skills/test_implement_severity_static.py:12`, `tests/skills/test_review_severity_mapping.py:20`. `tests/skills/test_spec_panel_review_loop.py:15` and `tests/skills/test_spec_panel_stoprule.py:15` import `AT_CAP_CLAUSES` and `CANONICAL_CAP_TEXT` (found by Grep). Dependents of the module: four modules; no Git call may run at import.
- `list_available_templates` (src/superclaude/cli/install_templates.py): callers `install` in src/superclaude/cli/main.py:55, and two tests in tests/cli/test_install_keep.py (:540, :559) that only compare listings.
- `install_templates` (same module): callers `update` (src/superclaude/cli/main.py:367, `force=True`), `_install_templates` (tests/unit/test_cli_install.py:957) and four tests in tests/cli/test_install_keep.py and tests/cli/test_update_command.py; none names the retired file.
- `tests/unit/test_cli_install.py`: no other indexed file depends on it.
- `tests/skills/test_review_severity_rule.py`: used by four files (above).
- Graph rows are leads only; an empty graph answer was never used as proof of absence. The name search is `git grep -l -F skill_template.md` (278 tracked files at the baseline: 13 outside `.dev/`, 265 under it).

## Pre-check

Run after the gate passed (read-only; the plan was not edited by this step). Result: 9 tasks, 0 unresolved names.

- Files named by the tasks all exist at the baseline (the template, both test modules, both fixtures, the guide, both live tables, `CHANGELOG.md`, `tests/cli/test_verify_sync_hooks.py`, `docs/developer-guide/agent-dispositions.md`, `docs/releases/v6.1.0.md`).
- Line anchors in the plan were re-read in the review that preceded the regeneration (evidence validator, 77 of 77 citations held) and again in the second review (87 of 87 citations held): `tests/unit/test_cli_install.py:302`, `:957-959`, `:1005-1013`, `:869`; `tests/skills/test_review_severity_rule.py:69-75`, `:78-96`, `:179-194`, `:285`, `:292`, `:354-371`; the cap fixture row C-022 at lines 144 to 151 and the sweep fixture row S-097 at lines 159 to 166.
- Dependents of touched symbols that no task names, and why none needs a task: `docs/getting-started/upgrading.md:237` states expected template counts for 6.4.1 only (release specific, not edited); `tests/cli/test_install_keep.py` and `tests/cli/test_update_command.py` call `install_templates` with their own sources and name no retired file; `tests/skills/test_review_prompt_overrides.py:261` lists `agent_template_qa.md`, not the starter.
- Held records: the two stage 4 plans and the stage 4 request under `.dev/tasks/` name the template (lines 55 and 61, 56 and 62, 86); the plan leaves them unchanged and records the disposition (Constraints and Task 9).
- Tokens: none.
