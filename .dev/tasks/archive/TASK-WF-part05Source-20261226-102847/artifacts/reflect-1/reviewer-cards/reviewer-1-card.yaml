persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6

**Reviewer 1 (analyzer) card: FAIL, with 3 blocking and 2 medium findings.** I tried to send this card to the team lead, but the launch-level guard hook blocked the message, so this reply is the only copy.

| Status | Result |
|---|---|
| DONE | Read the whole brief and source, and compared the plan with the installer code and its tests. |
| NEXT | Fix the three blocking findings in the plan before any code is written. |

Plan file: `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`. Line numbers below are in that file unless another file is named.

**F1, Blocking (Decision): Task 5's search check can never pass.**
- Line 166 requires `grep -n "prompt_for_api_key" src/ tests/ -r` to print nothing.
- Line 137 requires a new test under `tests/` that checks the installer no longer has `prompt_for_api_key` (the function that asks for a key), so the test file contains that name.
- **Fix:** search only `src/`.

**F2, Blocking (Decision): the proof can pass on leftover files.**
- The proof registers two stand-in servers and runs them twice, with the variable set and then unset. Each server writes to a file named after itself (line 42), and nothing clears the files between runs.
- In the second run, a leftover file makes the second server look started even if it never started. The first server's old value also hides "not started".
- This result decides whether Task 5 gets built (lines 46 and 49).
- **Fix:** delete or rename both files before the second run.

**F3, Blocking (Missing): nothing checks one required message.**
- The source requires "the stored key was replaced by a reference to `NAME`" (`source.md` line 68).
- None of the eight tests (lines 135-142) and no acceptance criterion checks it, so Task 5 passes without it.
- Line 152 puts the lookup under "After a successful add" and never says to read the old entry before removing it. Read after the add, it finds the new reference and always suppresses the message.
- **Fix:** say to read the old entry before removal, and test both success messages.

**F4, Medium: the same message can be false.**
- An old entry may never have held a key, because today a user can decline it (`src/superclaude/cli/install_mcp.py` lines 702-706).
- It may also exist only in project or local settings.
- Line 152 would still say a stored key was replaced. The source limits the message to an entry "with a typed key".

**F5, Medium: the proof covers only one settings location.**
- The proof uses the user's own settings (lines 43-49), but Task 5 writes the reference for every `--scope`, including `local`.
- If Claude Code does not fill in the variable there, the server gets the literal text while the installer reports success.

**What I checked and found right**
- The plan's line numbers and names that I compared for the gateway step, the command runner, the installed-server checks and the key-handling block.
- The seven gateway test cases fail on today's code, as the plan says.
- The existing command-line, Tavily and registry tests can still pass with the changes the plan names.
- The only caller of the changed installed-server check outside the installer is `src/superclaude/cli/recommend/plugin_eval.py` line 49.

On the earlier first-pass card in the brief: its first item (the fresh-install dry-run case already passes today) only breaks line 164 if that test is split into two cases. As one test, it fails today on the older-entry case. I did not re-report its other items.

I ran no tests or commands. I did not check Claude Code's real output or how it stores entries, or `tests/cli/test_install_hooks.py`.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 5 requires grep for prompt_for_api_key in src/ and tests/ to print nothing, but its own new test in tests/ must name that attribute, so the criterion cannot pass.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":137,"line_end":137},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":166,"line_end":166}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 1 reuses the stand-in's output files across both runs and never clears them, so leftovers can show proof-b started and hide that proof-a did not; this result gates Task 5.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":42,"line_end":49},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md","line_start":52,"line_end":52}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"No test or criterion checks 'the stored key was replaced by a reference', and the plan does not say to read the old entry before removal; read after the add, the message is always suppressed.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":135,"line_end":142},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":152,"line_end":152},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md","line_start":68,"line_end":68}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 5 prints 'the stored key was replaced' for any replaced entry lacking the reference, including one that never held a key; the source limits it to an entry with a typed key.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":152,"line_end":152},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md","line_start":68,"line_end":68}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The proof covers only user-scope registrations, but Task 5 sends the reference for every --scope, so expansion under --scope local is never checked.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md","line_start":43,"line_end":49},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md","line_start":54,"line_end":54}]}
```

reviewer_model_self_report: claude-gw-tier1b[1m] (the harness names the underlying model as Claude Fable 5.2)
