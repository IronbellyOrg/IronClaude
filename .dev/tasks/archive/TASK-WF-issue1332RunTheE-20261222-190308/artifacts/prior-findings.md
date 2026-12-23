review: 2 of 4

# Reflect report (UC-1, pre-execution), review of the regenerated plan

- spec: .dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-185446/source.md
- tasklist: .dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-185446/TASK-WF-issue1332RunTheE-20261222-185446.md
- prior report: .dev/reflect/pre-issue1332RunTheE-20261222185500/REPORT.md
- reviewers: two independent read-only `reflect-reviewer` passes (analyzer lens, qa lens), merged by the orchestrator; each finding that the two disagreed on was re-Read against the code (the guard test at tests/paid/test_harness.py:2067-2074 exists; `.gitignore` has no `.dev/issues` rule, only lines 246-275 for other `.dev/` folders)
- verdict: FAIL (one blocking finding)

## Prior blocking findings

N-01 to N-06 are resolved in the regenerated plan: all seven variables are removed and recorded (N-01), raw evidence leaves the package (N-02), the witnesses are stated per case from what the files hold (N-03), the starting-state check has the rev-list count and the empty differences (N-04), an all-error run is a finished run with the word `error` (N-05), and one docstring sentence is added after the run (N-06). The N-07 to N-09 Medium findings of review 1 are not repeated.

## Findings

Blocking (Safety) P-01, Task 5: the scan prints each matching line in full (`grep -rEni`) and its output is saved to `./artifacts/t5-secret-scan.txt`, inside the always-staged package, while it also reads the raw case files outside it; a credential match is therefore copied into the package by the scan itself, and the acceptance criteria check only `results.md` and `paid-run-cases/`. Correcting it prints only `file:line` or counts (`-l`, `-c`, or a masked output) and adds the scan file and the redacted logs to the acceptance check.

Medium P-02, Constraints and Task 5: the raw folder `.dev/issues/1332/paid-run/` is not git-ignored (`.gitignore` has no `.dev/issues` rule), so a later `git add .dev/issues` would stage transcripts and screens; the only guard is a point-in-time check. Correcting it uses a git-ignored folder such as `.dev/eval-runs/`.

Medium P-03, Task 3: "Change no other line" does not name the free test that pins the docstring (tests/paid/test_harness.py:2067-2074 asserts that "coordinator's mailbox" and "not that a person saw it" are in the module docstring); a sentence inserted inside those phrases turns Task 4 red from the plan's own edit. Correcting it says to add the sentence as new text after line 8 and to keep both phrases.

Medium P-04, Task 5 verdict: when all five target cases passed and a free test failed, the "otherwise" list is empty and the last line would not mention the free-test failure, although the criterion names `uv run pytest tests/paid -q` as proof. Correcting it adds a third verdict form that names the failed free test.

Medium P-05, Tasks 1, 2 and 5: Task 1 says the blocked status is carried to Tasks 2 and 5, Task 2 says Tasks 3 to 5 do not start, and its first criterion requires the pre-run checks and the command, which a `not run` file does not hold. A blocked start therefore ends with no results record. Correcting it lets the `not run` file satisfy that criterion and gives Task 5 a short not-run record.

Medium P-06, Task 2: the command depends on `PIPESTATUS` in the same shell command list and runs for tens of minutes (the cases wait 180 to 420 seconds each); sent as two separate lines, or killed by a time limit in a foreground tool call, it leaves a wrong or missing status line and the single run is lost. Correcting it writes the command as one `;`-joined line, bash only, and says to run it detached.

Notes: P-07 the Task 2 log header re-checks the local `origin/integration` ref without a fetch (the harness itself uses that local ref, tests/paid/harness.py:46), and the worker contract says a worker never touches a remote outside its grant (Task 1's fetch is read-only); P-08 `Suite.save` does not write `relay-messages.txt`, `overlay-hashes.json`, `titles/` or `sweeps/` (they come from `print_relay`, `setup`, the title and sweep captures); P-09 the log header omits `git status --short -- src tests`; P-10 the executing session must write the Task 2 command file with the Write tool, because a shell command holding both `claude` and `-p` is blocked by its launch guard; P-11 the scan regex misses `Bearer`, `ghs_` and `github_pat_` tokens and the scan does not cover `t1-run-inputs.md`, `t2-run-command.md`, `t2-git-status.txt` or `t3-docstring.md`; P-12 the overlay also copies git-ignored files under `.claude/`, which the starting-state check does not cover.

finding_counts: blocking 1, label_high 1, medium 5, note 6.

## Limits

No adversarial merge, panel manifest or blind calibration ran (see the first report). Two reviewers disagreed on N-04, on the fetch finding and on whether a free test pins the docstring; each was settled by reading the cited lines.

## Findings block

```findings-v1
{"id": "P-01", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "save its output to `./artifacts/t5-secret-scan.txt` and read every match", "refs": ["Constraints"], "claim": "the scan output prints each matching line in full into the always-staged package, so a matched credential is copied into a package file by the scan itself"}
{"id": "P-02", "severity": "MAJOR", "blocking": false, "category": "safety", "anchor": "is written to `.dev/issues/1332/paid-run/`, outside the always-staged package, and is never staged", "refs": ["Constraints"], "claim": "the raw folder is not git-ignored, so a later broad add stages raw transcripts and screens"}
{"id": "P-03", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "Change no other line: no assertion, helper, constant or test of the file", "refs": ["Task 3", "Task 4"], "claim": "a free test asserts two phrases in the module docstring, so an edit that splits them turns Task 4 red and the verdict cannot say all passed"}
{"id": "P-04", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "otherwise the list of the target cases that failed, errored or were skipped with the failure text for each", "refs": ["Task 5"], "claim": "with all five target cases passed and a free test failed the verdict list is empty and omits the free-test failure"}
{"id": "P-05", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "the blocked status is carried to Tasks 2 and 5", "refs": ["Task 1", "Task 2", "Task 5"], "claim": "a blocked start leaves Task 5 unstarted and no results record is written"}
{"id": "P-06", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "tee -a <absolute path of ./artifacts/t2-paid-run.log>", "refs": ["Task 2"], "claim": "the exit status depends on the same shell command list and a long foreground run may be killed, which wastes the single paid run"}
{"prior": "N-01", "status": "resolved"}
{"prior": "N-02", "status": "resolved"}
{"prior": "N-03", "status": "resolved"}
{"prior": "N-04", "status": "resolved"}
{"prior": "N-05", "status": "resolved"}
{"prior": "N-06", "status": "resolved"}
```
