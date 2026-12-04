persona: analyzer
model_class: opus
model: claude-gw-tier1a

## Verdict
FAIL. One instruction in Task 8 (R1-1) makes the plan's own acceptance test fail if it is followed as written; everything else is Medium or Note.

## Findings

R1-1. Blocking (Decision). Task 8 says to add the bare word `coordinator` to both test sets. That suits `_POST_REFRESH_ADDITIONS` (bare names) but `_OTHER_COMMANDS` holds names with the `sc:` prefix and is compared with `==` against the guide table members, so a bare `coordinator` fails Task 8's acceptance run.
- Plan: TASK-WF-issueSummary-20261203-080938.md:111 "Edit `tests/core/test_how_we_work_routing_table.py` (`_OTHER_COMMANDS` set) and `tests/recommend/test_routing_refresh.py` (`_POST_REFRESH_ADDITIONS` set) to include `coordinator`."
- tests/core/test_how_we_work_routing_table.py:28 `"sc:closeout",`; :287-288 `members = {...}` / `assert members == _OTHER_COMMANDS`
- tests/recommend/test_routing_refresh.py:37 `{"closeout", "graph", ...}`
- [Grounded]. Fix: say `"sc:coordinator"` for `_OTHER_COMMANDS` and `"coordinator"` for `_POST_REFRESH_ADDITIONS`.

R1-2. Medium. Task 2 contradicts its own acceptance rule for wave 7: commands "from SPEC lines 140 to 158" include `gh pr merge --match-head-commit` (SPEC.md:157) but the acceptance rule says no ref contains `gh pr merge`.
- Plan: :41 "the wave's commands (from SPEC lines 140 to 158 and the verbs of FR-26)"; :46 "No ref contains a command to approve a permission prompt, `gh pr merge`, ..."
- [Grounded]. Fix: wave 7 names only the FR-26 verbs (`merge-gate`, `merge`), marked not built.

R1-3. Medium. The developer guide keeps its own copy of the never-as-worker list (docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:982), pinned for closeout by tests/skills/test_closeout_protocol.py:3819; no task updates it and the Constraint forbids editing outside src and tests.
- [Grounded]. Fix: add that guide line to Task 7 and widen the Constraint.

R1-4. Medium. Decision D08 item 9 puts the glossary line in HOW-WE-WORK.md and the command with a pinned test; the plan keeps it only in the command.
- DECISIONS.md:363 "a glossary line goes in `HOW-WE-WORK.md` and the command text, with a pinned test."; plan:22
- [Grounded]. Fix: add it to the Task 8 row or say the other half is left to a named later item.

R1-5. Note. Task 3's criterion "each wave row that names a template is one that writes a file" (plan:56) cannot be tested as worded. Fix: list the writing waves (5, 8, 9) and have Task 5 assert that mapping.

## Judgement of T1 candidates
F1 confirmed Medium (fallback "a later child of 716" keeps it from blocking). F2 confirmed Medium (plugin copy test tests/commands/test_routing_plugin_parity.py:38 would fail if skipped; Task 8's byte check catches it). F3 confirmed Medium (docs/user-guide/commands.md:103-105; no test needs the coordinator entry). F4 confirmed Note. F5 rejected (plan:21 already says labels are provisional).

## Checked
The brief, the plan, source.md, accuracy-check.md, the closeout skill and tests, test_worker_contract.py (86-92, 895-906, 1190-1196, 1922-1931), WORKER-CONTRACT.md:24, HOW-WE-WORK.md:288-306, the routing tests, test_primitive_dual_surface_lookup.py, Makefile lint-architecture, SPEC lines 130-169, D08, section-04 rows. Not checked: a full test run.

reviewer_model_self_report: claude-gw-tier1a (Claude, Anthropic)
