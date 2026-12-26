review: 2 of 4

## In plain words

Background: this is the second review of the work plan for issue 1766, part 05 (honest setup of the helper programs Claude Code starts, and keeping keys out of commands), after its three blocking faults were repaired.
What each answer does: No answer needed. The verdict is PASS. Two new Medium faults are left for the later repair pass.
Risks: nothing was run. Whether the real Claude Code program fills in a `${NAME}` reference is still unknown until the plan's proof step runs.

## Step 1: evidence block

Taken from the coordinator's `diff -w`. Long lines are quoted in part, and each quote is an exact piece of the line.

BEFORE (baseline)
```text
< slug: TASK-WF-part05Source-20261226-102847
< - Register it twice in the user's settings with the real program: once as `proof-a`
< The proof succeeded only when `proof-a` wrote `made-up-proof-value` in the run with the variable set and `proof-b` was started in the run with the variable unset.
< - With `proof: succeeded`: `grep -n "prompt_for_api_key" src/ tests/ -r` prints nothing
```

AFTER (candidate)
```text
> slug: TASK-WF-part05Source-20261226-112955
> - With `SC_PROOF_VALUE=made-up-proof-value` exported (the installer also adds with the variable set), register it twice in the user's settings with the real program, passing `${SC_PROOF_VALUE}` in single quotes so that the shell does not fill it in: once as `proof-a`
> - Start each stand-in with its own name as the first argument. Before each of the two runs, delete the files `proof-a` and `proof-b` in the scratch folder. A file that does not exist after a run means that server was not started in that run.
> The proof succeeded only when the stored value of `proof-a` in `config/.claude.json`, read right after that add, is exactly the text `${SC_PROOF_VALUE}`, `proof-a` wrote `made-up-proof-value` in the run with the variable set and `proof-b` was started in the run with the variable unset.
> - With `proof: succeeded`: `grep -rn --include='*.py' "prompt_for_api_key" src/` prints nothing (the tests may name the removed function)
```

## Prior blocking findings

- **B1 (a completion check that could never pass): resolved.** The search now covers only Python files under `src/`. Today its only hits there are the function and its one call (`src/superclaude/cli/install_mcp.py:685`, `:1231`), and Task 5 removes both. A test may now name the function. A leftover test fake of the removed function would still fail, because pytest's `monkeypatch` refuses by default to replace a missing attribute, and Task 5 runs those test files.
- **B2 (the proof could pass on files from its own first run): resolved.** Both files are deleted before each run, and a missing file now means the server did not start.
- **B3 (the proof could succeed although the installer would store the key): resolved.** The registration now happens with the variable set, single quotes keep the shell from filling in the reference, and success requires the stored value to be exactly the reference text. A program that fills in the value when a server is added now gives a failed proof.

## New findings (follow-up candidates)

Both come from the new package id (the changed line `slug: TASK-WF-part05Source-20261226-112955`), which unchanged lines depend on. The coordinator called that line no content change. If it is treated that way, both drop to minor notes. Neither blocks.

| ID | Origin | Location | What is wrong | Evidence | Severity |
|---|---|---|---|---|---|
| F1 | origin=unchanged (broken by the changed id line) | plan lines 21, 94, 104 | Medium: the plan sends the reader to `./artifacts/codegraph-grounding.md` (the table of code places and callers), but the new package has no such file. It exists only in the archived package. No check or decision depends on it. Repair: name `.dev/tasks/archive/TASK-WF-part05Source-20261226-102847/artifacts/codegraph-grounding.md` in the three places. | A file search of the new package finds no such file, and the script that places a revised package does not write it (`/home/coder/.claude/skills/sc-workflow-protocol/scripts/remediate.py:1172-1207`). | MAJOR |
| F2 | origin=unchanged (broken by the changed id line) | plan line 29 | Medium: the evidence command still names the archived package as `--owner`, so the full copies of test output would be filed under the replaced package's name. Captures still work. Repair: say `--owner <this package's id>`, which also survives another revision. | `/home/coder/.claude/skills/sc-implement-protocol/refs/evidence.md:5` says the owner is the package id. | MAJOR |

## What was covered and what was not

Covered:
- The changed lines and the three prior blocking findings.
- The unchanged lines they touch: the proof record criterion, the later proof steps and Task 5's test changes.
- The source text, `install_mcp.py`, and the list of files in the new package.

Not checked:
- The three sha256 values, because I cannot run commands.
- The diff itself. I used the coordinator's, and reading both files I saw no other difference.
- How the real Claude Code program stores or fills in registrations.
- No test or search command from the plan was run as written.
- The earlier Medium findings M1 to M8 and Notes N1 to N4 were not re-examined, as instructed.

Delivery: I tried to send this report to `team-lead` as a message, and the session's launch-level guard hook blocked it. I did not try another route, so this reply is the only copy.

Self-check: each quoted AFTER line was found in the candidate and each quoted BEFORE line in the baseline.

verdict: PASS
scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "B1", "status": "resolved"}
{"prior": "B2", "status": "resolved"}
{"prior": "B3", "status": "resolved"}
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "The table of places and dependents is in `./artifacts/codegraph-grounding.md`.", "refs": [], "claim": "Medium: the plan points three times at a grounding file that the new package does not hold, so the executor does not find the table of code places and callers where the plan says it is."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "--owner TASK-WF-part05Source-20261226-102847 -- <command>", "refs": [], "claim": "Medium: the evidence command names the replaced package as owner, so the full copies of test output are filed under the wrong package name."}
```
