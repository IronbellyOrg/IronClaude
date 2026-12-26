review: 3 of 4

## In plain words

Background: This is the third review of the build plan for sub-issue 1813 (`superclaude swarm run` must never call models when their answers cannot be kept, and must always leave a final state). The latest revision rewrote two test descriptions for the case of an empty model list.
What each answer does: No answer needed.
Risks: No blocking fault is left in what was reviewed. The second review's medium findings and notes still wait for their separate pass, and no test was run.

## Evidence block

`ROOT` is `/home/coder/workspaces/worktrees/IronClaude/issue-1765`. The changed lines are taken from the comparison output the coordinator supplied.

BEFORE (baseline):

```
< slug: TASK-WF-subIssue1813OfIs-20261225-201050
< - Finding M5, in a folder that holds an older job's `manifest.json` and `execution-log.jsonl` with a marker text: the new result file names neither. Fails today in a different way (no reducer result is written); the fail log says so.
< - Finding M8, an empty model list together with an unregistered recipe: exit 1, both rule names in the error, the hand-written result file as today, no state file, no `done.json`, and an older `done.json` in the folder is unchanged. The last three parts pass today; the test as a whole depends on Task 4 and is named so in the fail log.
```

AFTER (candidate):

```
> slug: TASK-WF-subIssue1813OfIs-20261225-210640
> - Finding M5, in a folder that holds an older job's `manifest.json` and `execution-log.jsonl` with a marker text: the new result file names neither. Its `artifacts.state_path` names this run's state file (Review 2 finding F1). That assertion fails first, because the path is empty today; the two older files are not named today either, and the fail log says so.
> - Finding M8, an empty model list together with an unregistered recipe, in two cases (Review 2 finding F2). Both: exit 1, both rule names in the error, the hand-written result file as today, no state file. In an unused folder there is no `done.json`; in a folder that holds an older `done.json` with a marker text, that file is unchanged byte for byte. The state-file and `done.json` checks pass today; the test as a whole depends on Task 4 and is named so in the fail log.
```

Self-check: I read each AFTER line in the candidate (line 6 and lines 227 to 228) and each BEFORE line in the baseline (line 6 and lines 227 to 228). All were found, so the roles are not swapped. The slug line is a package rename and was not reviewed.

## Prior blocking findings

**F1 (the reused-folder test had no check that fails before the change): resolved.** Candidate line 227 now names a check that fails first.

- **It fails today.** The hand-written result file has an empty state path (`ROOT/src/superclaude/cli/swarm/preflight.py:1135`, inside the file list at lines 1133 to 1139). It is written whenever the empty-model-list rule fails (lines 1951 to 1955).
- **It passes after the change.**
  - Candidate line 218 gives the new ending a file list that names this run's state file, and line 178 passes that list to the result builder.
  - The builder looks for files on disk only when it is given no list (`ROOT/src/superclaude/cli/swarm/reduce.py:646`). A given list is copied as it is (line 716) and written to the result file (lines 719 to 720).
  - So the path is recorded even though the state file is written a moment later (candidate lines 179 to 180).
- **The rest of the sentence is true.** The two older files are not named today, because every path in the hand-written list is empty.

**F2 (one test asked for two things that cannot both hold in one folder): resolved.** Candidate line 228 now has two separate folders.

- **Unused folder:** no `done.json` and no state file.
- **Folder with an older `done.json`:** that file is unchanged and no state file is written.
- **Agreement with the rest of the plan:** both cases match line 212 (a mixed failure stays a plain refusal) and line 242 (a refused run leaves the older file). The removal of an older `done.json` at line 219 applies only to the new failed ending.
- **Both rule names can appear:** the first checks collect every failure in one list (`preflight.py:1792`, `1922-1923`, `1945`), and Task 4 adds the recipe failure to that list (candidate line 121).
- **Hand-written file as today:** it is written whenever the empty-model-list rule is among the failures (`preflight.py:1952-1955`).
- **"Pass today" is true:** today's refusal in `ROOT/src/superclaude/cli/swarm/commands.py:1949-1954` exits without writing a state file or `done.json`.

## Findings

No new findings.

I checked both changed test lines against the lines they depend on and against today's code. The new state-path check fails before the change and passes after the ending described at candidate lines 210 to 221. Both cases of the mixed-failure test can be met and agree with line 212.

## Follow-up candidates

None new. The second review's medium findings and notes were left for a later pass on purpose, so I did not re-check or mark them.

## Coverage

- **Read:**
  - the candidate in full;
  - the baseline's opening lines and lines 225 to 230;
  - the prior report and the requirements file (`source.md`) in full;
  - the relevant parts of `preflight.py`, `reduce.py` and `commands.py`.
- **Also checked:** by the time Task 7 is built, Task 4 is already in place, so the mixed-failure test passes before Task 7's own code change. Line 228 says the test depends on Task 4, so I do not count this as a fault.
- **Not checked:**
  - I ran no commands, so the three file checksums are unverified.
  - I relied on the supplied comparison being complete.
  - No test was run.
  - Unchanged parts of the plan were not reviewed again.
- **Message to the team lead:** I also tried to send a short copy of the verdict. The session's launch guard blocked it, and I did not work around it.

verdict: PASS
scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
```
