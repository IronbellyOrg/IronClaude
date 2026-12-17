# Analyze: issue watcher paths for #1057 (origin/integration 1148b90fa)

Method: static read with `git show origin/integration:<path>` and `git grep`; codegraph and runtime not used. Depth: deep (focused on Ready).

## Findings

1. Eligibility. `predicates.py:321` `ALLOWED_STATUSES` holds Research, Spec, Plan, Implement, Debug. Ready is absent, so `project_check` returns `project_mismatch`.
2. Ready already has a role. `predicates.py:337` `IMPLEMENT_SOURCE_STATUSES = (Backlog, Ready, In review)`: an Implement claim is valid only if the last Status the watcher saw was one of these. The watcher records every Status it reads except Implement (`cycle.py:1004-1013`). If Ready becomes a trigger, a Ready issue is claimed first, and the later Ready to Implement move still passes the source check but meets the `claimed` entry and the approver-only re-arm (`cycle.py:1028-1060`, `implement_mover_check`).
3. Prompt. `launch.py:33-37` `PROMPT_PATTERN` requires ` --stage (research|spec|plan|implement|debug)$`; `STAGE_OF_STATUS` (`launch.py:40-46`) has no Ready; `build_claim_prompt` (`launch.py:121-141`) raises `ValueError` for any other Status and always appends `--stage`. The issue's no-stage prompt needs a second pattern branch (the guard has no allow-list; the pin is this pattern, per design 3) and a Ready entry that yields no stage.
4. Revalidation. `cycle.py:1195-1248` `_revalidate` compares the live (Status, Pipeline) with the examined pair and builds the prompt from the confirmed item (`:1289-1296`). A Ready entry works with this unchanged once the prompt builder accepts Ready.
5. Level handling. `_implement_gate` (`cycle.py:1016-1026`) is Implement only: `implement_level_none` for Pipeline None. The issue says None and Worktree keep their boundaries; for Ready, None would launch a `none` claim with no stage, which must be decided (the design says a Ready/None claim uses the none boundary of a no-stage claim).
6. Stepwise Status movement and completion (`complete.py`, section 14.5 of the design): the end-Status table is keyed by the five allowed Statuses and moves only from those (compare-and-set). A Ready claim has no entry, so "ends In review" and `status_moved_by_person` need an explicit rule.
7. Docs conflict. `docs/designs/issue-watcher-status-pipelines.md:9` and the table row at line 24 state "Ready triggers nothing"; `docs/designs/issue-watcher.md` and design section 14.1 name Ready as a source. Both need edits.
8. Tests that pin the current behaviour: `tests/issue_watch/test_predicates.py`, `test_launch.py`, `test_cycle.py`, `test_record.py`, plus `tests/skills/test_issue_protocol.py` and the launch-level hook observation tests. A test that asserts Ready is a `project_mismatch` will need to change.

## Where the issue's proposal must change

- Implement is not absent on integration. Drop "do not assume #891 is present"; build on it.
- Ready is not "currently failing a check by oversight": the design decided it triggers nothing and uses it as an Implement source. The issue must say it reverses that decision (owner call) and how the Ready claim and a later Implement move interact (claimed entry, re-arm by an approver).
- The "no `--stage`" form is new surface in `PROMPT_PATTERN`, which is a safety pin; it needs its own exact regex and tests, not a loosening.
- Completion and Status movement for Ready (section 14.5, `complete.py`) is missing from the issue.
- Line numbers in the body are stale (predicates 300 to 321; launch 33-45 to 33-47; cycle ranges shifted by about 200 lines).
