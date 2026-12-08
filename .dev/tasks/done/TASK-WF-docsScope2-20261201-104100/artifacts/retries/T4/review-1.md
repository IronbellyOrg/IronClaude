a1301aba777df5da629049cae2ef926fc89da917 tree=8d68dfc0e54c0b723b7ad2c6ff9c626a3736b1a2
No earlier blocking findings were passed in, so there are no status lines.

T4.AC1 met. `grep -c "claude-gw-"` on the guide returns 0 matches, and my regex for `claude-(opus|sonnet|haiku|fable)-[0-9]` also returns 0. Paragraph line 414 names no picker id, and the paragraph tail is unchanged. `Ti.ACk@` form: T4.AC1@docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414. The saved output exists at `.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-no-picker-id.txt:1-8`.

T4.AC2 met on the guide text (T4.AC2@docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414), with one citation error in the evidence file (F1.1). I checked each statement against the live test file and agent files:
- **Optional for skills and commands.** `tests/skills/test_model_alias_policy.py:178-179` skips a file with no `model:` line.
- **Every agent file must state one.** `test_every_agent_has_an_explicit_model_outcome` (`test_model_alias_policy.py:186-198`).
- **Aliases and `inherit`.** `ALIASES` at `:24`, applied at `:157-158`.
- **Tier picker ID or any non-image gateway picker ID.** `_gateway_id_allowed` (`:95-103`), applied at `:159-161`.
- **The 12 agents.** I counted 12 non-issue agents under `src/superclaude/agents/` on `claude-gw-tier1b`: five `audit-*`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor` and `workflow-reviser`.
- **Only `audit-scanner` is required.** The assert is at `:351`.
- **Six issue workers and judges, and the two `opus` exceptions.** `ISSUE_WORKER_PINS` (`:29-38`) and `OWNER_MODEL_PINS` (`:41-44`), applied at `:153-156`. `auggie-reviewer` and `eval-suite-author` both say `opus`.
- **Plugin copies.** `test_plugin_agent_copies_carry_their_sources_model_line` (`:202-221`).

T4.AC3 met. The diff has one hunk, `@@ -411,7 +411,7 @@`, covering only the paragraph line, and nothing near line 485. The last two sentences ("The Agent call's `model` parameter accepts aliases only and overrides the frontmatter. So a skill that needs a pinned tier spawns the agent by `subagent_type` and must not pass `model`.") are unchanged. T4.AC3@docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414.

T4.AC4 met, with a weak-evidence note (F1.2). T4.AC4@`.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-search.txt:1-3` lists the two found test files. T4.AC4@`.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-tests.log:6` shows "424 passed" and no failures.

F1.1 sev=blocking trigger=B2 ac=T4.AC2 at=.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-statements-vs-test.md:11 anchor=tests/skills/test_model_alias_policy.py:351 chk=amiss:n,false:y,harm:n,constraint:n family=evidence-citation fix=change "`:348`" to "`:351`" in the row about the 12 agents (the assert on `audit-scanner` is at line 351; line 348 is a blank line in the docstring) covers="each statement matches the test file as it is on disk" first=A1 origin=new: the evidence row cites `:348` for the `audit-scanner` requirement, but the supporting line is 351. The guide text itself is correct. The paragraph's claim is true, and only the line number in the evidence table is wrong.

F1.2 sev=note trigger=none ac=T4.AC4 at=.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-tests.log:1 anchor=none chk=amiss:n,false:n,harm:n,constraint:n family=evidence-completeness fix=keep the full pytest output, including the command and the per-file progress lines, in the log covers="with the result in ./artifacts/t4-tests.log" first=A1 origin=new: the log is a six-line tail that starts at `test_model_alias_policy.py` at 65%. It has no command line and no progress line for `tests/skills/test_closeout_protocol.py` or `tests/docs/test_retired_docs_absent.py`. The pass result is present, but the log cannot show on its own that those two files ran. I did not find a contradiction, so this is a note, not a blocker.
F1.1 resolved
