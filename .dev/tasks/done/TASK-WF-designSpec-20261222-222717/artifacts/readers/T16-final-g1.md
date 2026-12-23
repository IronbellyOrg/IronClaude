R05.01 OK
R05.02 OK
R05.03 OK
R05.04 OK
R05.05 OK
R05.06 OK
R05.07 OK
R05.08 OK
R05.09 OK
R05.10 OK
R05.11 MISMATCH The cited lines (adversarial.md:145-157, brainstorm.md:141-146) show only those two commands' closing sections and do not show that a command holds the interface only. Commands with a skill also hold behaviour: src/superclaude/commands/task.md:97-104 (EXEMPT and LIGHT work runs from the command file) and src/superclaude/commands/spec-panel-stoprule.md:37-44 and 265-272 (Behavioral Flow and Review Loop).
R05.12 OK
R05.13 OK
R05.14 OK
R05.15 OK
R05.16 OK
R05.17 OK
R05.18 OK
R05.19 OK
R05.20 OK
R05.21 OK
R05.22 OK
R05.23 OK
R05.24 MISMATCH The guide sentence is right, but the evidence lists only four "other forms". The same grep also shows `name: ccsession-tag` (src/superclaude/skills/ccsession-tag/SKILL.md:2) and `name: Confidence Check` (src/superclaude/skills/confidence-check/SKILL.md:2).
R05.25 OK
R05.26 OK
R05.27 OK
R05.28 OK
R05.29 OK
R05.30 OK
R05.31 OK
R05.32 OK
R05.33 OK
R05.34 OK
R05.35 OK
R05.36 OK
R05.37 OK
R05.38 OK
R05.39 OK
R05.40 OK
R05.41 OK
R05.42 MISMATCH The guide cites many rules by id alone, with no heading (guide lines 554, 565, 566, 567, 769, 959). The cited test lines (test_post_release_docs.py:572-618) only govern which quoted counts are allowed; they do not enforce a citation style.
R05.43 OK
R05.44 OK
R05.45 OK
R05.46 MISMATCH The cell gives "`@agent-<name>`, or a skill that delegates" as what starts an agent. Claude also delegates to an agent on its own from its description (/tmp/ic1582-docs.0kiAbSkz/sub-agents.md:879), and commands start agents too (src/superclaude/commands/agent.md:31-38). The evidence covers only the @-mention.
R05.47 OK
R06.01 OK
R06.02 OK
R06.03 OK
R06.04 OK
R06.05 MISMATCH The evidence quote is about which frontmatter fields a command file supports, not about how `commands/sc/hello.md` becomes `/sc:hello`. The guide sentence itself is true: see /tmp/ic1582-docs.0kiAbSkz/skills.md:473.
R06.06 OK
R06.07 OK
R06.08 OK
R06.09 OK
R06.10 OK
R06.11 OK
R06.12 OK
R06.13 MISMATCH The test accepts any skill example anywhere in the guide, not only the one in section 2.2 (tests/docs/test_post_release_docs.py:771-777), and it skips targets that contain `<` (line 784), such as the Appendix B command example (guide line 1440).
R06.14 OK
R06.15 OK
R06.16 OK
R06.17 OK
R06.18 OK
R06.19 OK
R06.20 OK
R06.21 OK
R06.22 OK
R06.23 OK
R06.24 OK
R06.25 OK
R06.26 OK
R06.27 OK
R06.28 OK
R06.29 OK
R06.30 OK
R06.31 OK
R06.32 OK
R06.33 OK
R06.34 OK
R06.35 OK
R06.36 OK
R06.37 MISMATCH The section touches a third test file. Adding commands/hello.md breaks tests/recommend/test_routing_refresh.py:663-664, which compares the set of shipped commands with a frozen list; the two files the guide names do not show this.
R06.38 OK
R06.39 OK
R06.40 OK
R06.41 OK
R06.42 OK
R06.43 OK
R06.44 OK
R06.45 OK
R06.46 MISMATCH The greeter hash row is not the only test edit needed. The new `hello` command also makes tests/recommend/test_routing_refresh.py:663-664 fail unless `hello` is added to `_POST_REFRESH_ADDITIONS` (line 39), so `uv run pytest` in section 2.4 does not pass as written.
R06.47 OK
FALSE 35 "Two parts of the package do run code, the `superclaude` CLI and the hook scripts" The package also ships Python and shell scripts inside skills that are run (for example src/superclaude/skills/sc-git-protocol/scripts/vcs.py, src/superclaude/skills/sc-release-protocol/scripts/release.sh) and a pytest plugin (src/superclaude/pytest_plugin.py).
FALSE 60 "A command's Activation section, or Claude itself when the skill's description fits the task" Leaves out the user: a user can type `/skill-name` for any skill that does not set `user-invocable: false` (/tmp/ic1582-docs.0kiAbSkz/skills.md:581); src/superclaude/core/HOW-WE-WORK.md:315 calls `/confidence-check` a user-facing skill.
FALSE 61 "`@agent-<name>`, or a skill that delegates" Leaves out that Claude delegates on its own from the agent's description (/tmp/ic1582-docs.0kiAbSkz/sub-agents.md:879) and that commands start agents (src/superclaude/commands/agent.md:31-38).
FALSE 63 "A command holds the interface only" Some commands with a skill also hold behaviour: src/superclaude/commands/task.md:97-104, src/superclaude/commands/spec-panel-stoprule.md:37-44 and 265-272.
FALSE 75 "so no user types a command for them" src/superclaude/core/HOW-WE-WORK.md:315 tells users to type `/confidence-check`. Neither confidence-check nor sc-crash-recovery sets `user-invocable: false`, so both can be typed (/tmp/ic1582-docs.0kiAbSkz/skills.md:581).
FALSE 76 "so Claude or another skill starts it, not a user" src/superclaude/skills/sc-bare-review/SKILL.md has no `user-invocable: false` line, so a user can type `/sc-bare-review` (/tmp/ic1582-docs.0kiAbSkz/skills.md:581). "Delegate-only" in the description is text, not a block.
UNROWED FALSE 83 "A command that backs a skill ends its interface with an `## Activation` section" It is not at the end. src/superclaude/commands/brainstorm.md:141 is followed by Unattended mode (148), Boundaries and more; most commands with a skill are like this, and src/superclaude/commands/spec-panel-stoprule.md:12 puts Activation at the top, before Triggers, Usage and about twenty further sections.
FALSE 98 "The command holds no execution steps" src/superclaude/commands/task.md:101-102 says to execute EXEMPT and LIGHT work directly from the command; src/superclaude/commands/spec-panel-stoprule.md:37-44 holds numbered review steps.
FALSE 148 "When this guide shows a number, it is a rule quoted with its source" Line 39 shows a plain fact about a file ("lists three"), and section 10 shows many line numbers and line ranges (guide lines 1261-1311).
FALSE 149 "cites rules by id and heading, never by line number" Many rules are cited by id alone (guide lines 554, 565, 566, 567, 769, 959). The "never by line number" half holds.
FALSE 157 "(section 2.4 adds one test edit)" A second test edit is needed: tests/recommend/test_routing_refresh.py:663-664 fails when `hello.md` is added to the commands folder. Shown by reading the test (it passes today, 143 passed); the three practice files were not created to run it.
FALSE 207 "That last line must name a skill that section 2.2 shows" The test accepts a skill example from anywhere in the guide and skips placeholder targets (tests/docs/test_post_release_docs.py:771-785).
FALSE 318 "the two test files that this section touches" The section also touches tests/recommend/test_routing_refresh.py (lines 663-664), through the new command.
ROWS 94
