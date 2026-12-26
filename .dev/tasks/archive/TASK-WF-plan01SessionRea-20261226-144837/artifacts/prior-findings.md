review: 3 of 4

## In plain words

All six earlier blocking faults in the plan are repaired. The repair of one of them brought a new blocking fault. The plan must mark a finished task folder's results "incomplete" when a shell command started another model client. The widened text rule for spotting that also matches the everyday command that records test results (`superclaude evidence capture ... -- uv run pytest`), which starts no model. So ordinary task folders would be wrongly marked incomplete. The verdict is FAIL on that one finding.

## Evidence block

From `/home/coder/workspaces/worktrees/IronClaude/issue-1666/.dev/reflect/rereview-plan01SessionRea-20261226144111/diff-w-review3.txt`.

### BEFORE (baseline)

```
< slug: TASK-WF-plan01SessionRea-20261226-134114
< - `expcost/sessions.py`, `expcost/record.py` and `expcost/survey.py` use the Python standard library only and import nothing from the repository.
< `starts_client` is true when [...] the word `superclaude` followed by one word and then `run` [...]
< - `starts_client` is true for `claude -p`, `codex exec`, `superclaude reflect run` and a `curl` [...]
< - Overlap. If the start of one task lies inside the span of another, `OverlappingTasks` is raised naming both; the package is not used.
< - A task with a start line and no verdict line raises `OpenTask`; a start line inside another task's span raises `OverlappingTasks`.
< - `review`: one per review. [...] and `review`, its number in start order over the whole package, from 1. A `review` row is a breakdown and is not added again.
< Each `task`, `round`, `review`, `outside` and `other` row has [...] `wall_s` (seconds from the first to the last event of the row) and `work_s` (working seconds). [...]
< `work_s`: [...] written again here in a few lines because this file imports nothing from the repository.
< - On a made-up package with two tasks, [...] one review helper started after the last task ends, one reply between the tasks and one reply before the first start line, [...]
< - The two reviews in one task give two `review` rows with that task's id; [...] its tokens are in the `outside` row.
< - A test parses [...] fails if any of them imports a module that is not in `sys.stdlib_module_names` or imports from `superclaude`.
< Add `expcost/realcheck.py` (standard library only, [...]
< `realcheck` takes the package folders [...] the session files to read: the session files, in the projects folders named in the Constraints [...] in which the package folder name occurs. [...]
< `README.md` holds: [...] counted in this package's `outside` row; a running total that matches neither sum is reported, not explained; [...]
< - `tests/test_realcheck.py` is written first [...] and the last line's counts.
```

### AFTER (candidate)

```
> slug: TASK-WF-plan01SessionRea-20261226-144111
> - `expcost/sessions.py`, `expcost/record.py` and `expcost/survey.py` use only the Python standard library and their own package `expcost` (N2).
> `starts_client` is true when [...] the word `superclaude` followed by any number of words and then `run` as a separate word (N4; [...]
> - `starts_client` is true for `claude -p`, `codex exec`, `superclaude reflect run`, `superclaude review decide eval run` (N4) and a `curl` [...]
> - Overlap. If `start_a <= start_b < end_a` for two tasks a and b, `OverlappingTasks` is raised naming both; the package is not used (N1).
> - A task with a start line and no verdict line raises `OpenTask`; a start line inside another task's span and before its `end` raises `OverlappingTasks` (N1).
> - `review`: one per review. [...] Only a review whose start call's instant lies in the package window gets a row, and the numbers are given after that filter. The window ends at the latest matched record line, so a final review counts only when a record line, such as the `FINAL:` line, follows it (N5).
> Each `task`, `round`, `review`, `outside` and `other` row has [...] `wall_s` (elapsed seconds) and `work_s` (working seconds). [...]
> `wall_s` (N6): for a `task` or `round` row, the end of its span minus its start. A `review`, `outside` or `other` row has no single span, so it is the seconds from the first to the last event of the row [...], and 0 with fewer than two events. `work_s` is not capped by `wall_s` and can be larger, [...]
> `work_s`: [...] because this file imports nothing from the repository outside `expcost` (N2).
> - On a made-up package [...] one review helper started after the last task ends with a `FINAL:` record line after it, one review helper started before the first start line (N5), [...]
> - The two reviews in one task [...] the review helper started before the first start line has no `review` row (N5).
> - A task whose start-writing reply is at second 0 and whose only reply is the completion reply at second 60 has `wall_s == 60` (N6).
> - A test parses [...] fails if any of them imports a module that is neither in `sys.stdlib_module_names` nor part of the `expcost` package (N2).
> Add `expcost/realcheck.py` (standard library and `expcost` only (N2), [...]
> `realcheck` takes [...] (N3): the candidates are the session files [...] A candidate is selected only when `tool_calls` on it or on one of its helper files returns a call whose `record_path` ends with `<package folder name>/progress.md`. Only selected sessions, with their helper files, are given to `rows`, [...] A `UsageError` while a candidate is read for this choice is not raised: that file gives no call, and a left-out session with such an error is counted. Client starts in left-out sessions are not looked at. [...]
> `README.md` holds: [...] a session that worked on a task and wrote no record line through a resolved path is left out, so its work is in no row (N3); [...]
> - `tests/test_realcheck.py` is written first [...] A concurrent session that only mentions the package name, with a reply inside a task's time and a record of an unknown type, is left out and counted, and the package's totals do not change (N3).
```

## Earlier blocking findings

- **N1: resolved.** "If `start_a <= start_b < end_a`" no longer raises when one task's start equals the other's end, and two tasks with the same start still raise.
- **N2: resolved.** Both the constraint and the import test now allow "their own package `expcost`".
- **N3: resolved.** A session is used only when a call in it writes this package's task record, left-out read errors are counted, client starts there are stated as ignored, and the remaining limit and a test are stated. Two weaker points are listed as Medium below.
- **N4: resolved.** "any number of words and then `run`" now matches `superclaude review decide eval run`, and the check names it. The new fault this wording causes is F1.
- **N5: resolved.** Review rows are limited to the package window and numbered after that filter, the need for a later `FINAL:` line is stated, and the made-up package has one.
- **N6: resolved.** Elapsed time for task and round rows is end minus start, the other row kinds and the relation to working time are defined, and the 0-to-60 test is there.

## New findings

**F1. Blocking (Decision):** origin=changed. The client-start rule now counts the test-recording command as starting a model.

An implementer who follows the stated text as written builds a rule that matches `superclaude evidence capture --kind pytest --out X --owner Y -- uv run pytest`. The word `superclaude` is followed by some words and then `run`, and nothing in that command is split at `;`, `&&`, `||`, `|` or a line end. That is wrong because the command starts no model client, and the source (line 25) marks a package incomplete only for a shell call that starts one.

- **How often:** the task executor runs every test, lint and type check this way (`src/superclaude/skills/sc-implement-protocol/SKILL.md` line 156, and `refs/evidence.md` lines 7 to 13 in the same skill folder). Real packages with such a call would have every row marked incomplete.
- **Affected action:** the `incomplete` value on every row, and the list of client starts.
- **Why no check catches it:** the false examples in the plan's check do not include this command.
- **The repair:** allow only words that do not start with `-` between `superclaude` and `run`. This still matches `superclaude reflect run` and `superclaude review decide eval run`. Add the test-recording command to the false examples.

**F2. Medium:** origin=changed. A reader fault can be hidden in the real-package check.

The text says a read error while choosing sessions "is not raised: that file gives no call". If the session that did the work holds a record the reader rejects, it is left out. The package then shows as "no session files", or as an unmatched record line, and the file and record type that caused it are never printed. The plan's rule to fix reader faults has little to go on. A fix is to print the error name and file name for left-out sessions that had a read error.

**F3. Medium:** origin=changed. The new test does not prove the new selection rule.

The made-up concurrent session holds "a record of an unknown type", so it is left out by the read-error path. A reader that selected every readable session would still pass, although a clean session that only mentions the package would add its tokens to a task. A fix is to add a second concurrent session with no unknown record and require that it is left out too.

**F4. Note:** origin=unchanged, depends on the changed line `slug: TASK-WF-plan01SessionRea-20261226-144111`.

The three result-recording commands still pass `--owner TASK-WF-plan01SessionRea-20261226-134114`, the archived plan's id. The commands still run; the raw copies are filed under the old name.

## Follow-up candidates

F2 and F3 (Medium), F4 (Note).

## What I covered

- **Read:** the supplied diff, the earlier report, `source.md`, the revised plan in full, and the executor's test-recording instructions cited in F1.
- **Quote check:** I searched a sample of the quoted AFTER phrases in the revised plan and BEFORE phrases in the baseline; each was found in the expected file.
- **Not checked:** I ran no commands or tests, did not open the revision log, did not read the baseline in full, and did not recheck the earlier Medium findings and Notes (N7 to N20).

verdict: FAIL

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "the word `superclaude` followed by any number of words and then `run` as a separate word", "refs": ["source.md:25", "src/superclaude/skills/sc-implement-protocol/SKILL.md:156", "src/superclaude/skills/sc-implement-protocol/refs/evidence.md:10"], "claim": "The rule marks `superclaude evidence capture ... -- uv run pytest`, which starts no model client, as a client start, so ordinary packages are wrongly marked incomplete."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "A `UsageError` while a candidate is read for this choice is not raised: that file gives no call", "refs": [], "claim": "A real reader fault in the session that did the work is reported only as a count, so the error name and file needed to fix it are lost."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "A concurrent session that only mentions the package name, with a reply inside a task's time and a record of an unknown type", "refs": [], "claim": "The test can pass without the record-write selection rule, because the unknown record type alone leaves the session out."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "--owner TASK-WF-plan01SessionRea-20261226-134114 -- sh -c", "anchor2": "slug: TASK-WF-plan01SessionRea-20261226-144111", "refs": [], "claim": "The result-recording commands name the archived plan's id, so raw copies are filed under the old name."}
{"prior": "N1", "status": "resolved"}
{"prior": "N2", "status": "resolved"}
{"prior": "N3", "status": "resolved"}
{"prior": "N4", "status": "resolved"}
{"prior": "N5", "status": "resolved"}
{"prior": "N6", "status": "resolved"}
```