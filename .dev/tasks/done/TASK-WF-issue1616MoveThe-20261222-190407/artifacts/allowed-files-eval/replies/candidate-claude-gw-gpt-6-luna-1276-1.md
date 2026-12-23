| Path | Category | Reason |
|---|---|---|
| `src/superclaude/pr_submit/fsm.py` | touched | The issue names this file for parsing `--frozen-head`, applying the monitor and conflict limits, and changing the frozen-run report. |
| `src/superclaude/commands/pr-submit.md` | touched | The issue names this command file for documenting the flag, its activation context, and its limits. |
| `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` | touched | The issue names this skill file for the frozen-run behavior and the Wave 0 plan-gate rule; it also requires preserving existing Wave 4 and Wave 6 wording. |
| `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` | touched | The issue names this reference for documenting the limits under section 5.2 without adding a state. |
| `docs/user-guide/commands.md` | touched | The issue names this guide for documenting the flag and its limits. |
| `docs/user-guide/flags.md` | touched | The issue names this guide for documenting the flag and its limits. |
| `tests/pr_submit/test_skill_parse.py` | touched | The issue names this test file for four parsing checks covering the default, monitor clamp, conflict tier, and no-value flag. |
| `tests/pr_submit/test_autonomy_gates.py` | touched | The issue names this test file for checking frozen-run action limits and report wording. |
| `tests/pr_submit/test_merge_guard.py` | touched | The issue names this test file for checking that the effective monitor level leaves the draft guard inactive. |
| `tests/pr_submit/test_static_grep.py` | touched | The issue names this test file for checks covering the command, skill, state-machine reference, and Wave 0 plan-gate wording. |
| `tests/pr_submit/test_merge_guard_protocol.py` | touched | The issue names this test file for checking the user guides; repository searches also show it pins existing Wave 6 guard wording. |
| `tests/pr_submit/test_conflict_sync_protocol.py` | wording-pin-test | Its `test_late_tier1_sync_sentence_is_in_each_user_facing_text` checks exact wording in the command and both user guides, and its Wave 6 protocol test checks existing skill wording that the issue requires preserving. |