review: 4 of 4

## In plain words

The one blocking fault from the last review is fixed. The plan's rule for spotting that a shell command started another model client no longer matches the everyday command that records test results. I found one small gap in the new wording: a command that puts a test-only option before `run` would now be missed. It does not block. The verdict is PASS.

## Evidence block

From `/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/reflect/rereview-plan01SessionRea-20261226144837/diff-w-review4.txt`.

### BEFORE (baseline)

```
< slug: TASK-WF-plan01SessionRea-20261226-144111
< `starts_client` is true when [...] the word `superclaude` followed by any number of words and then `run` as a separate word (N4; [...]
< - `starts_client` is true for `claude -p`, [...] and false for `claude --version`, `claude mcp list` and a command that only names a file path holding the word `claude`.
```

### AFTER (candidate)

```
> slug: TASK-WF-plan01SessionRea-20261226-144837
> `starts_client` is true when [...] the word `superclaude` followed by any number of words that do not start with `-` (F1) and then `run` as a separate word (N4; [...]
> - `starts_client` is true for `claude -p`, [...] and false for `claude --version`, `claude mcp list`, `superclaude evidence capture --kind pytest --out X --owner Y -- uv run pytest` (F1) and a command that only names a file path holding the word `claude`.
```

## Earlier blocking finding

- **F1: resolved.** The words between `superclaude` and `run` must now "not start with `-`", so matching stops at `--kind` in the test-recording command. `superclaude reflect run` and `superclaude review decide eval run` still match, and the check now lists the recording command as a false example.

## New findings

**G1. Medium:** origin=changed. An option placed before `run` now hides a client start.

- **What happens:** the command `superclaude review grader-eval --repo <path> run --stage h1` runs a paid model study. The new rule stops at `--repo` and does not match it, so the package would be marked complete although that work is in no total. The earlier wording did match it.
- **Evidence:** `/home/coder/workspaces/worktrees/IronClaude/issue-1666/src/superclaude/cli/review/grader_eval_cmd.py` lines 30 to 37 define `--repo` on the command group, and lines 147 to 165 define `run`.
- **Why it does not block:** the option is hidden and its help text says it is for tests. I found no saved command in the Python, Markdown or shell files that uses it.
- **Smallest repair:** add one sentence to the README's "Known limits" list: a `superclaude` command with an option before `run` is not detected.

## Follow-up candidates

G1 (Medium).

## What I covered

- **Read:** the supplied diff, the previous report, `source.md` and the revised plan in full. I also read the grader study command cited above and the list of top-level commands in `/home/coder/workspaces/worktrees/IronClaude/issue-1666/src/superclaude/cli/main.py`.
- **Quote check:** the changed lines were found in the expected files, so the two roles are not swapped.
- **Not checked:** I ran no commands or tests and did not open the revision log. I did not check every `superclaude` subcommand for options placed before `run`. I did not recheck the previous report's two Medium findings or its Note.

verdict: PASS

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "G1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "the word `superclaude` followed by any number of words that do not start with `-` (F1) and then `run` as a separate word", "refs": ["src/superclaude/cli/review/grader_eval_cmd.py:30", "src/superclaude/cli/review/grader_eval_cmd.py:147"], "claim": "A client start written with an option before `run`, such as `superclaude review grader-eval --repo X run`, is not detected, so that package is marked complete."}
{"prior": "F1", "status": "resolved"}
```