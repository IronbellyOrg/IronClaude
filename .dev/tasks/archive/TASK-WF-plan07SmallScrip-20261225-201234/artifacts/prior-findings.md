review: 2 of 4

## Evidence block

### BEFORE (baseline)

```
< slug: TASK-WF-plan07SmallScrip-20261225-195313
< - Why the ask check change refuses nothing less: ... So for every command the new condition skips, today's result is already "valid, nothing found, nothing printed, nothing logged".
< ... a command with `--question` but without the letters `ask` is stopped by the unchanged raw test at line 132 today and stays so; ...
< ... "no verdict changed" stated with the reason in the second constraint; ...
< - Reminder as JSON, added to `tests/skills/test_sc_recommend_routing_contract.py` with the skip rule and the way of running the script that the test at lines 394-425 uses. ...
< - `./artifacts/t1-red.log` shows failing tests for exactly: the reminder as JSON, the two plain task commands, and the text test of `ic`. ...
< - Each test that runs a script uses a temporary `HOME`; none reads or writes the real home folder.
< ... In every other case it goes on as today. A command without `orchestration` ends there as today.
```

### AFTER (candidate)

```
> slug: TASK-WF-plan07SmallScrip-20261225-200801
> (same constraint, plus:) Changed verdicts, all stricter (review finding M1): commands that hold `orchestration` and a quote, a backslash or `--question`, with no `ask` in the command but `ask` elsewhere in the hook input, end early today and will now be checked. One that cannot be split gets the `unparsed` note; one with `--question` gets the question check, which can refuse it in the owner's blocking mode.
> ... a command with `--question` in a hook input without the letters `ask` (review finding M1) is stopped by the unchanged raw test at line 132 today and stays so; ...
> ... the changed verdicts named in the second constraint (review finding M1); ...
> - Reminder as JSON, added to `tests/skills/test_sc_recommend_routing_contract.py` with the skip rule and command of the test at lines 394-425, but with an environment that holds only a temporary `HOME` and the program search path (review finding M2). ...
> - Changed verdict (review finding M1), same file and helpers: for the Bash command `orca orchestration check --question x` with the `description` `list tasks` in the tool input, the stand-in `superclaude` is called.
> - `./artifacts/t1-red.log` shows failing tests for exactly: the reminder as JSON, the two plain task commands, the changed-verdict test (review finding M1), and the text test of `ic`. ...
> - Each new test that runs a script (review finding M2) uses a temporary `HOME`; none reads or writes the real home folder.
> ... In every other case it goes on to the Python check, also when it holds no `ask` (review finding M1). A command without `orchestration` ends there as today.
```

## Prior blocking findings

- **M1 (the plan said no result of the ask check changes): resolved.** The plan now says "Changed verdicts, all stricter", tells the pull request to list them, and adds a test for one. The new description of which commands change is too narrow, which is N1 below.
- **M2 (the new reminder test ran the script with the real home folder): resolved.** The test now uses "an environment that holds only a temporary `HOME` and the program search path", and the acceptance check says "Each new test that runs a script".

## New findings

### N1. Blocking (Decision): the plan misstates which results of the ask check change

- **Origin:** changed.
- **Plan lines:** 20 and 28. Line 33 carries line 20 into the pull request, and line 28 says the limit is repeated there.
- **Evidence:** The hook's first quick text test (`src/superclaude/hooks/scripts/ask-format-check.sh:122-123`) lets any input holding `DECISION NEEDED:` or `AskUserQuestion` straight through. Such input never reaches the `*ask*` test at line 132, and neither string contains lower-case `ask`.
- **Example:** `orca orchestration check --question 'DECISION NEEDED: Which order?'`, with no `ask` anywhere in the hook input.
  - Today it passes line 123 and exits at lines 271-274, because the command holds no `ask`.
  - After the change it gets the full question check (`src/superclaude/cli/sweep/ask_format.py:495-503`), which can refuse it in blocking mode (`ask-format-check.sh:396-397`).
  - A message-sending command holding the marker and a quote that cannot be split would likewise newly get the `unparsed` note.
- **Consequence:** Line 28 is false for this case, and line 20 leaves it out of the changed results. The pull request would repeat both, although the source requires "every verdict that changed".
- **Correction:** In lines 20 and 28, say that the newly checked commands are those whose hook input passes the quick test through `ask`, `DECISION NEEDED:` or `AskUserQuestion`, and that a `--question` command stays unchecked only when the input holds none of the three.

## What was covered

- **Changed lines:** all of them, read in both plan files, plus the prior report and the source text.
- **Code read:** the ask check script, the Python check at lines 405-514, the hook's test helpers and tests, the reminder test at lines 365-425, and the top of the reminder script.
- **New changed-verdict test:** traced by reading, it fails today and passes after a correct build.
  - Today, "tasks" in the description gets it past line 132, then line 273 exits and the stand-in is not called.
  - After the change, `--question` sends it on and the stand-in is called.
- **Narrowed acceptance check:** consistent with the source rule for the new tests. The existing test at lines 412-421 still runs the reminder script with the inherited home folder. The plan forbids editing it, and the lines of the script I read use nothing under the home folder.
- **Not done:** no script or test was run. The three earlier Medium findings were not graded, as instructed.

verdict: FAIL

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "other", "anchor": "a command with `--question` in a hook input without the letters `ask` (review finding M1) is stopped by the unchanged raw test at line 132 today and stays so", "refs": [], "claim": "The pull request would state a false limit and too narrow a set of changed results, because hook input holding DECISION NEEDED: or AskUserQuestion passes the quick test without the letters ask and is newly checked."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
```
