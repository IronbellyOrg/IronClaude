| Path | Category | Reason |
|---|---|---|
| `src/superclaude/pr_submit/fsm.py` | touched | `SkillArgs`, `parse_args`, `RunConfig` and `run_skill` hold the parsing, monitor level and proposal behavior that need the frozen option. |
| `src/superclaude/commands/pr-submit.md` | touched | The argument hint, options table, activation context and boundaries describe the command inputs and limits. |
| `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` | touched | The required inputs and Wave 0 bullets govern the live protocol, including the plan gate; Wave 4 currently specifies the ordinary level-1 fix prompt. |
| `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` | touched | Section 5.2 defines the monitor-level gates and is the requested place to describe the frozen limits without adding a state. |
| `docs/user-guide/commands.md` | touched | The `/sc:pr-submit` usage line and merge-conflict section describe the existing flags and their behavior. |
| `docs/user-guide/flags.md` | touched | The PR Submit flags table lists the monitor, conflict-tier and merge-guard options that the new flag limits. |
| `tests/pr_submit/test_skill_parse.py` | touched | The issue names this file for the default, clamp, conflict-tier and no-value parsing tests. |
| `tests/pr_submit/test_autonomy_gates.py` | touched | The issue names this file for the no-side-effects and frozen-report tests; it also pins the ordinary `fix these? y/n` prompt. |
| `tests/pr_submit/test_merge_guard.py` | touched | The issue names this file for the test that the effective monitor level leaves the draft guard inactive. |
| `tests/pr_submit/test_static_grep.py` | touched | The issue names this file for the flag documentation and Wave 0 plan-gate tests; it also checks existing Wave 4 and Wave 6 wording. |
| `tests/pr_submit/test_merge_guard_protocol.py` | touched | The issue names this file for the user-guide test; it also pins the Wave 6 pre-push and re-trigger wording. |
| `tests/pr_submit/test_pre_pr_checks.py` | wording-pin-test | `test_wave0_plan_gate_bullet_is_in_the_skill_and_says_what_it_is` checks the plan-gate bullet's exact phrases and its position within Wave 0. |
| `tests/pr_submit/test_conflict_sync_protocol.py` | wording-pin-test | `test_spec_byte_identical_fragments_survive` checks exact fragments in the Wave 0 and Wave 6 bullets, command boundary and state-machine reference. |