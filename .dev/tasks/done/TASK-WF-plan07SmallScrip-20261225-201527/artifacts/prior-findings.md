review: 3 of 4

## Evidence block

### BEFORE (baseline)

```
slug: TASK-WF-plan07SmallScrip-20261225-200801

(line 20) Changed verdicts, all stricter (review finding M1): commands that hold `orchestration` and a quote, a backslash or `--question`, with no `ask` in the command but `ask` elsewhere in the hook input, end early today and will now be checked.

(line 28) a command with `--question` in a hook input without the letters `ask` (review finding M1) is stopped by the unchanged raw test at line 132 today and stays so;
```

### AFTER (candidate)

```
slug: TASK-WF-plan07SmallScrip-20261225-201234

(line 20) Changed verdicts, all stricter (review finding M1): commands that hold `orchestration` and a quote, a backslash or `--question`, with no `ask` in the command, in a hook input that passes the quick test at `ask-format-check.sh:122-137` (through `ask`, `DECISION NEEDED:`, `AskUserQuestion` or `"Edit"`; review finding N1), end early today and will now be checked.

(line 28) a command with `--question` in a hook input that holds none of `ask`, `DECISION NEEDED:`, `AskUserQuestion` or `"Edit"` (review findings M1, N1) is stopped by the unchanged raw test at line 132 today and stays so;
```

## Prior blocking finding

**N1 (the plan misstated which results of the ask check change): resolved.** Line 20 now says the hook input passes the quick test "through `ask`, `DECISION NEEDED:`, `AskUserQuestion` or `"Edit"`", and line 28 limits the unchanged case to input "that holds none of" those four.

## Checks against the code

**The list of ways through the quick test is complete and correct for a Bash tool call.** The script is `/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/ask-format-check.sh`.
- Line 123 lets through `DECISION NEEDED:`, `AskUserQuestion` and `ask_format:`. The plan does not name `ask_format:`, but that string contains `ask`, so "through `ask`" covers it.
- Lines 126-129 let through input holding `"Edit"` with its quotes. A Bash call meets this when a JSON value is exactly `Edit` (for example, its description). Quotes typed inside a command arrive escaped and do not match. `jq` (the JSON reading tool) must be installed.
- Lines 130-135 let through an `orchestration` input only when it holds `ask`. All other input exits at line 133 or 136.

**The written limit is true as now worded.** An `orchestration` command with `--question`, in input holding none of the four strings, exits at line 133. Task 4 (the condition at lines 269-277) is never reached, so the result stays the same.

**The changed results are stated correctly.** Today lines 271-274 end early any parsed command without `ask`. After the change, a quote, a backslash or `--question` sends it on to the Python check. That check can then report `unparsed` or run the question check (`/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/cli/sweep/ask_format.py:423-445` and `:495-503`).

## New findings

None.

## What was covered

- **Changed text:** lines 6, 20 and 28. I found each quoted part by reading both plan files in full, and the slug matches the package folder name.
- **Dependencies:** line 33 (the pull request text, which repeats the changed results) and the changed-result test at line 46 still agree with the new wording.
- **Also read:** the previous review report, the requirement text, the whole hook script and the Python check.
- **Not done:** no script or test was run. The three earlier Medium findings were not rechecked or graded.

verdict: PASS

scoped PASS: changed lines + prior blockers; 3 critical or major finding(s) deferred, demoted or withdrawn

The 3 are the earlier M3, M4 and M5, which the first review labelled MAJOR but marked non-blocking, and which are left unrepaired on purpose for now.

## Findings block

```findings-v1
{"prior": "N1", "status": "resolved"}
```
