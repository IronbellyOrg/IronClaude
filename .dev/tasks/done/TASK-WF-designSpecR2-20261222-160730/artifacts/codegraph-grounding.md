# Codegraph grounding: TASK-WF-designSpecR2-20261222-160730

Carried forward from the first package of this plan, `.dev/tasks/archive/TASK-WF-designSpecR2-20261222-145506/artifacts/codegraph-grounding.md`. The repairs of Wave 4R changed text of the plan only; no new lookup was run and no file or symbol the plan names was added or removed, except that `tests/skills/test_worker_contract.py` (write-verb classification keys, Task 19) was added to the scope by finding F3.

## Run state

- index_state: fresh (`codegraph_status`: 5686 files, 0 added, 0 modified, 0 removed since the index; no `init` or `index` process running)
- checked_at: 2026-12-22T15:01:49Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
- access mode: MCP tools (`mcp__codegraph__codegraph_*`)
- tokens: none

## Resolved symbols

Rows are leads; each file range was also read with Read before a task named it.

- `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` (98 symbols, no other indexed file depends on it): `PRIORITY_WORDS` :83, `ITEM_ORDER` :86, `MAX_CALLS` :104, `PROJECTS_QUERY` :142, `ITEMS_QUERY` :151, `MOVE_MUTATION` :189, `Report` :267 (`prepared`, `already`, `not_set`, `note`, `lines`, `as_json`), `Context` :329, `Issue` :414, `read_issue` :491, `sync_fields` :770, `Item` :838, `resolve_project` :871, `read_project_items` :906, `select_live` :977, `locate_item` :1008, `move` :1025, `read_live` :1053, `sync_project` :1105, `prepare` :1224, `main` :1257.
- `tests/skills/test_issue_protocol.py`: `PLAN_SECTIONS` :46, `ISSUE_TEMPLATES` :100, `plan_section_problems` :880, `plan_block` :971, pins `Write any issue field other than Complexity.` at :809 and :1372-1384, `PLAN_SECTIONS_SENTENCE` :2887 (Read).
- `tests/skills/test_issue_prepare.py`: `World` :85, `World.node` :140, `World._graphql` :274, `run` :321, drift guards :1335-1360 (Read); the five tests whose expected output lists gain rows (Task 17) at :1025, :1052, :1079, :1152 and :1180 (Read by the re-reviewer).
- `tests/skills/test_worker_contract.py`: `WRITE_VERB_CLASSIFICATION` :3386, entries for `sc-issue-protocol` :4620-4727, `test_every_write_verb_hit_is_classified` :5244, `test_classification_table_has_no_stale_entries` :5248 (Read by the re-reviewer).
- `tests/cli/test_issue_body_templates.py`: `_COMMON` :21, `_HEADINGS` :22, heading test :40, pins :88, :126, :137, :180 (Read).

## Dependents

- `sync_fields` has one caller, `prepare` (`codegraph_callers`, issue_prepare.py:1224); `prepare` is called by `main`. `read_issue` is called inside `prepare` and returns the issue's label names, which the new priority check reads.
- `sync_project` is called only when a Status, Pipeline or Iteration was requested (`prepare`, :1245); the new Project Priority write is a separate function so those paths do not change.
- The Context field `priority` already exists (:345); `PRIORITY_WORDS` is used by `validate` and `main`.
- `ITEM_ORDER` and `Report.lines`, `Report.as_json` print only items named in `ITEM_ORDER`; a new row key must be added there.
- Drift tests of `tests/skills/test_issue_prepare.py` compare `MOVE_MUTATION` and the Status and Pipeline reads of `ITEMS_QUERY` with the watcher's text; adding Priority reads keeps both passing.
- Readers of the create templates by path or heading: `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_worker_agents.py` (PLAN_SECTIONS_RULE, line 34), `tests/skills/test_issue_estimate_filter.py` (fixture text only); readers of the core templates: `tests/cli/test_issue_body_templates.py`, `tests/cli/test_ask_format.py` (finds the sentence containing "Only Owner answer" by content), `docs/testing/release/G01-routing-help.md`.
- `issue_criteria.py` (consumer, unchanged): `_classify`, `_starts_section`, `_normalise_heading`, `extract_items`; `sc-closeout-protocol/refs/done-check.md` line 15 reads "acceptance criteria, Test plan and any Done when list" and accepts both headings.
- `tests/skills/test_worker_contract.py` pins the exact write-verb lines of `SKILL.md`, `refs/create.md` and `refs/labels.md`; Tasks 7, 18 and 19 change such lines, so Task 19 updates its classification keys.

## Pre-check

Run after the Wave 3 gate passed (21 tasks, 8 phases; gate checks: no checkbox or numbered line, REQ-1301001 to REQ-1301005 only on `Covers:` lines, every task has `Acceptance criteria:`, `Depends on` names lower tasks only). One batch of read-only checks (grep and test -e, no codegraph lookup needed beyond the status and the three lookups above): 25 named files exist; the new test file `tests/skills/test_issue_template_consistency.py` is absent as the plan expects; 45 named symbols, test names and quoted sentences were found (`_classify`, `_starts_section`, `extract_items`, `_SECTION_EQUALS` in `issue_criteria.py`; `sync_fields`, `mark_closed`, `locate_item`, `resolve_project`, `move`, `read_live`, `_value`, `_field`, `select_live`, `prepare`, `ITEM_ORDER`, `Item`, `Report` in `issue_prepare.py`; `plan_section_problems`, `plan_block`, `PLAN_SECTIONS`, `PLAN_SECTIONS_SENTENCE` and the four pinned tests in `test_issue_protocol.py`; `World` and `check_mutations` in `test_issue_prepare.py`; `_COMMON` and the four-headings test in `test_issue_body_templates.py`; the quoted comment line of `ask_format.py`; the quoted sentences of `refs/create.md`, `SKILL.md`, `commands/issue.md` and `ISSUE-STANDARD.md`). Result: BATCH_OK failures=0. After the repairs, the re-reviewer also confirmed the five named tests of `test_issue_prepare.py`, the two named tests of `test_worker_contract.py` and the `ITEM_ORDER` and `prepare` lines above by reading them.

Dependents no task names but that were checked: `tests/skills/test_issue_estimate_filter.py` and the fixtures under `tests/skills/fixtures/issue_create/` hold template-shaped text as data and read no template file; `docs/user-guide/flags.md` and `docs/designs/sc-issue-command.md` name only Complexity as the created issue field and are recorded as follow-ups in Task 21, not edited. Not verified: the Project's own `Priority` field and its options (no live read was possible), and the helper's worst-case call count after Task 16 (Task 16 records it).
