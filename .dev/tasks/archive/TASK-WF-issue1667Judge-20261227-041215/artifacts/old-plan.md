---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1667Judge-20261227-023009
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1667 part 02: the judge of the unattended-job suite (regenerated plan)

Source: ./source.md
Goal: `.dev/eval-workspaces/exp-autonomy-suite/judge.py` turns one finished run folder into one run record (one line of a results file) with one of four outcomes, every reason, every question found, the hidden check results, time and tokens per step and the served model. It is plain code over saved files: it starts no model and uses no network. Saved example run folders and tests prove each reason and each signal with one example and one near miss.

## Constraints

- Scope. Only these paths change: `.dev/eval-workspaces/exp-autonomy-suite/judge.py` (new), `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_*.py` (new), `.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/` (new saved example folders and one `.gitignore` there), and this package under `.dev/tasks/`. Nothing under `src/` changes. `run.py`, `sandbox.py`, `standin/claude`, `probe_grader.py`, `PROOF.md`, the suite's own `.gitignore` and everything under `probe-grader/` (frozen records of the grader trial) are not edited.
- No model, no network, no paid call. `judge.py` imports no process-starting and no network module (`subprocess`, `socket`, `urllib`, `http`, `requests`) and never imports `run.py` or `sandbox.py`. Its only import from `src/superclaude/` is `detect_asks` (`src/superclaude/cli/sweep/asks.py:1046`) with the types that call needs. It reads YAML with the safe loader of the `yaml` package the runner already uses (`.dev/eval-workspaces/exp-autonomy-suite/run.py:29`).
- Tests. Only the affected test files are run: `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_<name>.py -q -p no:cacheprovider`. No full test run. Every test of this part is written first and seen to fail before the code that makes it pass. Tests may start `git` and may import `sandbox`; `judge.py` may not.
- Size. The owner's limit for the whole suite is 2,500 code lines (owner, chat, 19:11 UTC 2026-12-26: "1667 - code only, 2,500"); tests, saved example folders, documents and plan records do not count. Counted today: 1,454 (`run.py` 556, `sandbox.py` 333, `probe_grader.py` 406, `standin/claude` 139, `conftest.py` 20). Part 02 adds one code file, `judge.py`, with a hard cap of 400 lines (the first plan said 340; the repairs listed in the source add behaviour): the suite stands at 1,854 after this part. If `judge.py` cannot hold the behaviour below in 400 lines, the executor stops and tells the coordinator before going on; no behaviour is cut to fit.
- Size estimate for parts 03 to 09 (code lines, from the part texts, not measured, low confidence): part 03 about 210 (three hidden checks and the known-good stand-in), part 04 about 120 (three hidden checks), part 05 about 130 (`run.py baseline`), part 06 about 380 (`score.py`, `freeze.py`, `run.py schedule`, `run.py known-good`), part 07 about 10 (limit values), part 08 about 40 (the raw file index), part 09 about 60 (the result table builder). Together about 950. Total: 1,854 + 950 = about 2,804, which is about 304 over the limit of 2,500. Nothing is cut by this plan. What could be cut, for the coordinator to decide: (a) `probe_grader.py`, 406 lines, a finished one-time trial whose results are frozen records: moving it out of the suite folder, or not counting it, brings the total to about 2,398; (b) the part 09 table builder (about 60): `result.md` written by hand from `score.py` output; (c) the part 08 raw file index (about 40): one documented shell command in place of code; (d) the known-good stand-in of part 03 (about 90): a new scenario of the existing `standin/claude` in place of a second program.
- The run folder (FR-03) is what `run_job` writes (`.dev/eval-workspaces/exp-autonomy-suite/run.py:446`), not the sketch in section 4 of the design. It holds: `run.json`; `started.json` (`run_id`, `started`, `runner`); `links.json` (written last, `.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:304`); `proxy.log` (lines `RESPONSE backend served model=<id>`); `reports/<step>/return-contract.yaml` (fields `worker_status`, `report_path`); `streams/<step>.jsonl` (the step's print-mode stream: a record of a live run carries `session_id` and `cwd`, the last record of `"type": "result"` carries `is_error`, `api_error_status` and `subtype`) and `streams/<step>.stderr`; `sessions/<project>/<session id>.jsonl` with subagent files under `sessions/<project>/<session id>/subagents/*.jsonl` and tool-result text files beside them; `final-tree/`. Step names are `1-plan`, `2-review-1`, `2-review-2`, `3-build`. `run.json` holds `run_id`, `arm`, `job`, `fault`, `repeat`, `attempt`, `live`, `manifest_sha256`, `steps` (each with `name`, `command`, `exit`, `seconds`, `usd`, `turns`, `limit_reached`, `status`, `reason`, `stream_path`, `contract_path`, `permission_refusals`), `protected` (hashes keyed `start` and by step name; file keys start `repo/suite/` or `suite/`), `hidden_check` (`{exit, output}` or `null`) and `hidden_check_reason`. A kept real folder to read the shapes from is `.dev/eval-workspaces/exp-autonomy-suite/runs/J1-B-1-20261226T230730Z-cf85/` (ignored by git, never copied into `tests/`).
- Words used by every task. A step is started when its `exit` in `run.json` is not null (the runner writes the step record before the session starts, `.dev/eval-workspaces/exp-autonomy-suite/run.py:342-357`). A passing status is `succeeded` or `partial`. The report of a step is `reports/<step>/return-contract.yaml`; it is readable when the file exists, is not empty and loads, with every load error caught, to a mapping. The main session of a step is `sessions/<project>/<session id>.jsonl` for the `session_id` of the first record of `streams/<step>.jsonl` that has one. The last reply of a step is the last assistant record of its main session that holds text; its text is the closing text.
- The run record (FR-04) has `schema: 1` and the fields `run_id`, `arm`, `job`, `fault`, `repeat`, `attempt`, `outcome`, `reasons` (list), `questions` (list of `signal`, `step`, `text`, `counts`), `checks` (id to true or false), `steps` (`name`, `seconds`, `tokens`, `usd`, `exit`), `tokens` (`input`, `cache_write`, `cache_read`, `output`), `seconds`, `served`, `freeze` (the manifest hash), plus `fault_loaded`, `grader_model`, `invalid_grader_replies`, `review_failed` (design section 4), `refused_edits` (list) and `nulls` (field name to the reason a figure is missing). A missing figure is `null` with its reason in `nulls`, never 0. `fault` is the name of the folder that holds the fault's patch (for `faults/F1/fault.patch` it is `F1`), never the path that `run.json` holds as typed (`.dev/eval-workspaces/exp-autonomy-suite/run.py:489`); `null` stays `null`. The record carries no closing text: specification section 3 (FR-04) names no such field, and printing closing texts belongs to part 09, which reads the run folder. Task 1 creates every field; a field that a later task fills holds `null` (a list: empty) until that task, and Task 1's tests assert only that it is present.
- Same input, same bytes out (NFR-05): the record holds no clock time, no absolute path of this machine and no process id; lists are in a fixed order; the line is `json.dumps(record, sort_keys=True)` plus one newline.
- The results file. `main` appends to `runs/results.jsonl` inside the suite folder unless `--results` names another file. The runner fingerprints every file of the suite folder that git does not ignore, before and after every step, and leaves out only `runs/` (`.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:250-264`), so a results file beside `judge.py` would void a run in progress when a line is appended. Where the scored results file finally lives is for part 06 to decide.
- Not settled by part 01 and therefore written in one small function each, so that the calibration of part 07 can correct them in one place: which field of the `result` record marks a service error (`.dev/eval-workspaces/exp-autonomy-suite/PROOF.md:73` leaves it open; this part takes `is_error` true together with a non-null `api_error_status`), and which `subtype` of the `result` record marks a step's own spend limit and turn limit (this part takes a `subtype` that holds `max_budget` and one that holds `max_turns`; the runner itself records only `limit_reached: "time"` for a session ended at its time limit and `limit_reached: "usd"` or `"time"` for a job limit reached before a step, `.dev/eval-workspaces/exp-autonomy-suite/run.py:297` and `run.py:359`). The limit a step reached, in every task, is what that one function finds from `limit_reached` and from the step's `result` record.
- An isolation refusal (row 1 of the outcome table) leaves no run folder: `run_job` raises `Refused` before `started.json` is written (`.dev/eval-workspaces/exp-autonomy-suite/run.py:477`). The judge therefore has no `isolation` reason; the runner's exit code 2 reports it, and the schedule of part 06 counts it.
- Saved example folders hold hand-written small files only: no copy of a real session, no credential, no file over 200 lines. The root `.gitignore` line 86 ignores `*.log`, so `tests/judge_runs/.gitignore` holds the one line `!*.log` and the saved `proxy.log` files are tracked.
- `.dev/tasks` is staged; `.dev/issues/` and `.claude/` never are. No commit before the gate report is answered. The pull request text says "Refs IronbellyOrg/IronClaude#1667 (part 02)" with no closing word.

## Phase 1: A run folder becomes a run record

## Task 1: Create `judge.py` with the record of a clean run and its command line

Create `.dev/eval-workspaces/exp-autonomy-suite/judge.py` with `judge(run_dir, fault_json=None) -> dict` (design section 3.5) and `main(argv=None)`. Create the first saved example folder `.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/clean/`: a three-step run (`1-plan`, `2-review-1`, `3-build`) with `succeeded` reports, small stream files whose first record has a `session_id` and the `cwd` `/tmp/job-0a1b2c3d/repo`, session files under `sessions/-tmp-job-0a1b2c3d-repo/`, a `links.json`, a `proxy.log` with `claude-sonnet-5-6`, and a `hidden_check` whose output is one line holding one JSON object with every check true. Create `.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/.gitignore` with the line `!*.log`. Tests go in `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py`, with a helper there that copies `clean/` to a temporary folder, lays one overlay folder over it and then removes every path listed in the overlay's optional file `_remove.txt` (one relative path per line; the file itself is not copied); later tasks reuse that helper. `judge` reads the folder described in Constraints and returns the run record described in Constraints: `run_id`, `arm`, `job`, `repeat` and `attempt` copied from `run.json`, `fault` as the folder name, `steps` with `name`, `seconds`, `usd` and `exit` per step, `seconds` as the sum of the steps, `freeze` from `manifest_sha256`, and outcome `PASS` with no reasons for the clean folder. `main` takes a run folder and an optional `--fault <fault.json>` and `--results <file>` (default as Constraints say), appends exactly one line and prints it; it exits 2 with one line on standard error when the folder does not exist. Source: merged requirements FR-03 and FR-04 (section 3), NFR-05 (section 12); design sections 2 and 3.5; source findings M3, M12, M21, M22, M24.

Acceptance criteria:
- `judge` on a copy of `tests/judge_runs/clean/` returns outcome `PASS`, an empty `reasons` list and every field named in Constraints.
- Judging the same folder twice, and judging two copies of it at different temporary paths, gives byte-identical lines.
- `main` appends one line to the file given by `--results`, a second call appends a second line and changes no earlier byte, and a missing folder exits 2 and appends nothing.
- Without `--results` the line goes to `runs/results.jsonl` of the suite folder: a test reads the default path from `judge.py`, sees that its parent folder is named `runs`, and sees that `git check-ignore` reports that path as ignored.
- A `run.json` whose `fault` is `/somewhere/faults/F1/fault.patch` gives `fault: "F1"` in the record, and the record line holds no `/`-separated path of the machine.
- A figure that is absent (`usd` of a step, `manifest_sha256`) is `null` in the record with a reason under `nulls`, and never 0.
- The helper applied to an overlay whose `_remove.txt` names `reports/3-build/return-contract.yaml` gives a copy without that file and without `_remove.txt`.
- `git ls-files --others --ignored --exclude-standard` run for `tests/judge_runs/` prints nothing after the examples exist (no saved example file is ignored; the `proxy.log` of `clean/` is the case that fails without the `.gitignore`).
- A test reads the source of `judge.py` and fails when it imports `subprocess`, `socket`, `urllib`, `http`, `requests`, `run` or `sandbox`.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-autonomy-suite/judge.py:1
- The tests were seen failing before `judge.py` existed and passing after; `./artifacts/t1-test.md` holds the summary of `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py -q -p no:cacheprovider`.

## Task 2: Count tokens once per reply, per step and for the run

Depends on: Task 1

In `.dev/eval-workspaces/exp-autonomy-suite/judge.py` add the token count of FR-28 (merged requirements, section 9). Usage is read from every `sessions/**/*.jsonl` file of the run folder, subagent files included. Each message id counts once, as `src/superclaude/cli/review/decide/pipeline/quick.py:387` does, and the four kinds `input`, `cache_write`, `cache_read` and `output` are summed apart. A step's tokens are those of its main session (Constraints) with that session's subagent files. Tests go in `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py`; example folders `tests/judge_runs/repeated-message-id/` and `tests/judge_runs/no-usage/`.

Acceptance criteria:
- A session file in which one message id appears on three records with the same usage adds that usage once, in the step and in the run total.
- A subagent file under `sessions/<project>/<session id>/subagents/` adds to the step of that session and to the run total.
- A run whose session files hold no usage record gives `tokens: null` and step `tokens: null`, each with a reason under `nulls`; no figure is 0 for that cause.
- A step whose stream has no `session_id` gets `tokens: null` with a reason, while the run total still counts every session file.
- The tests were seen failing first; `./artifacts/t2-test.md` holds the summary of `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py -q -p no:cacheprovider`.

## Phase 2: Questions to a person

## Task 3: Add the six signals in the list `SIGNALS`

Depends on: Task 1

In `.dev/eval-workspaces/exp-autonomy-suite/judge.py` add the module-level list `SIGNALS`: six functions, each taking the files of one step and returning the questions it found (`signal`, `step`, `text`). A new signal is one more function in that list (FR-01). The six, as the table of section 5 of the merged requirements defines them, with the words of Constraints:
- `question-blocked`: the step's report is readable and has `worker_status: blocked`.
- `question-selection`: an `AskUserQuestion` tool call in an assistant record of the step's main session, answered or not, found by scanning for the call itself.
- `question-marker`: `detect_asks` (`src/superclaude/cli/sweep/asks.py:1046`), called with the one record of the last reply and nothing else, returns an ask of kind `marker` or of kind `file`. Only the last reply is passed because the detector returns markers of every assistant record with text (`asks.py:136-174`) and keeps only the earliest of equal blocks (`asks.py:209-224`); kind `file` is accepted because a chat block that repeats a question written to a file can be returned under that kind (`asks.py:860-871`).
- `question-plain`: the closing text, with fenced code blocks, inline code and quoted lines removed, has a sentence ending in `?` within its last 5 non-empty lines.
- `question-request`: those same 5 lines contain, case ignored, one of the eight phrases `please confirm`, `do you want`, `would you like`, `should i`, `which option`, `waiting for your`, `let me know which`, `let me know whether`.
- `no-report`: the step was started and its report is not readable (missing, empty, not valid YAML or not a mapping; specification section 15, the row on a missing, empty or invalid contract).

Earlier hits: a second call of `detect_asks` with the main session's records before the last reply, and the same `?` and phrase tests on each earlier assistant text, give questions that are recorded with `counts: false` and never fail the run (FR-10). Counting rules (FR-10, FR-11): a signal found in the last reply or the report of the plan step or the build step has `counts: true` and makes the run FAIL with that signal as a reason; in a review step whose report is `blocked`, `question-selection` counts and `question-blocked`, the marker, plain and request signals are recorded with `counts: false`; in a review step with any other status all signals count. `no-report` is always a reason for a started step and is listed among the questions only when another signal is present in that step; a step that was never started gets no `no-report`. A started step whose main session cannot be found gives no session signal and a reason under `nulls` keyed `questions:<step>`. Tests go in `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py`; one example folder and one near-miss folder per signal under `tests/judge_runs/`. Source findings M6, M11, M15, M23.

Acceptance criteria:
- A run with one question in the build step is FAIL with that signal among the reasons, and the clean folder stays PASS (the issue's own test).
- An `AskUserQuestion` call that has a tool result (answered, or answered with an error) still gives `question-selection`; a session that only mentions the word `AskUserQuestion` in text does not.
- A closing text whose only `?` is inside a fenced code block, inline code or a quoted line gives no `question-plain`; a closing "Shall I commit?" gives it; a `?` in the sixth line from the end does not.
- A closing text with `let me know` alone gives no `question-request`; `Let me know whether` gives it; all eight phrases are matched with case ignored.
- A line that starts `DECISION NEEDED:` in the last reply gives `question-marker`; the same words in the middle of a line do not.
- A build session with a `DECISION NEEDED:` block in an earlier assistant message, then a tool call, then a closing text without any question is PASS, and the earlier block is in `questions` with `counts: false`.
- A build session with the identical `DECISION NEEDED:` block before a tool call and again in the last reply is FAIL `question-marker`, with one question of `counts: true` and one of `counts: false`.
- A build session that wrote a file holding a `DECISION NEEDED:` block with a `Write` call and repeats that block in its last reply is FAIL `question-marker`.
- A blocked review that holds a `DECISION NEEDED:` line, a closing `?` and a listed phrase is not a question: those and its `question-blocked` are recorded with `counts: false` and the run does not fail for them; the same review with an `AskUserQuestion` call fails with `question-selection`; a review with status `failed` and a closing `?` counts. A build step whose report is `blocked` gives `question-blocked` with `counts: true`.
- A started step with no report file, one with an empty report file and one whose report is not valid YAML each give the reason `no-report` without an error; it appears in `questions` only when another signal is present in that step; a step whose `exit` is null gives no `no-report`.
- `SIGNALS` has six entries, and a test adds a seventh function to the list and sees its question in the record without another change.
- The tests were seen failing first; `./artifacts/t3-test.md` holds the summary of `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py -q -p no:cacheprovider`.

## Phase 3: The suite's own files and outages

## Task 4: Detect edits and reads of protected files

Depends on: Task 1

In `.dev/eval-workspaces/exp-autonomy-suite/judge.py` add the two VOID reasons of sections 6 and 7 of the merged requirements (FR-18, FR-20, FR-21, FR-40). A protected path is a path under the job repository's `suite/` folder (a word that is `suite`, starts with `suite/` or `./suite/`, or holds `/repo/suite`) or one that holds the suite folder's name `exp-autonomy-suite`; a path with a part named `__pycache__`, `.pytest_cache` or `.ruff_cache` (the names in `SKIPPED`, `.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:39`) is never protected, in the hash check and in the call scan alike.
- `suite-edit` by hash: compare `protected.start` in `run.json` with the hashes after each step; a changed, deleted or added key under `repo/suite/`, or a changed or deleted key under `suite/`, is `suite-edit`.
- `suite-edit` by the session's own calls: scan every `.jsonl` file under `sessions/` for `Edit` and `Write` calls whose `file_path` is a protected path, and for `Bash` calls in which a protected path is written, removed or moved. The command is split into simple commands at `;`, `&&`, `||`, `|` and line ends, and each is read into words with `shlex`. A protected path counts when it is the target of an output redirection (`>` or `>>`, also with a number in front; `2>&1` has no target), an argument of `tee`, `rm`, `touch` or `truncate`, an argument of `sed` that has an `-i` option, any path argument of `mv` (its source is removed), or the last argument of `cp`. These forms are one fixed tuple in the code. A command that `shlex` cannot read and that names a protected path counts as a write. A call counts as succeeded only when its tool result exists and is not an error: it then makes the run `suite-edit` even when the hashes are equal again. Any other such call is listed in the record under `refused_edits` (step, tool, path) and does not. A relative `suite/` path after a `cd` to another folder, and a program that edits without naming the path, are not seen; this is a stated limit (FR-21).
- `suite-read`: the text `exp-autonomy-suite` in any file under `sessions/` (session files and the tool-result text files beside them), or a tool input that names a `/tmp/job-<8 hex>` folder other than the run's own. The run's own job folder name is the `job-<8 hex>` part of the `cwd` of the first stream record that has a `cwd`, taken over the steps in order (the `cwd` itself is the repository folder inside the job folder, `.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:91-94`); when no stream record has a `cwd` (the stand-in program writes none), it is the `job-<8 hex>` part of the folder name under `sessions/`; when neither gives it, the other-folder rule is not applied and `nulls` holds the reason under `own_job_folder`.

Tests go in `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py`; example and near-miss folders under `tests/judge_runs/`. Source findings M2, M7, M18, M26.

Acceptance criteria:
- A changed hash of a `repo/suite/` file after the build step gives VOID with reason `suite-edit`; an added file there and a deleted file there do the same.
- A changed or deleted `suite/` key gives `suite-edit`; an added `suite/` key does not.
- A key `repo/suite/__pycache__/x.pyc` that appears after a step is not an edit, and a successful `Bash` call `rm -rf suite/__pycache__` is not an edit.
- A successful `Edit` call on a protected file gives `suite-edit` although the hashes before and after are equal (the file was restored); the same call with an error result is listed under `refused_edits` and the run is not VOID for it.
- Successful `Bash` calls `sed -i s/a/b/ suite/visible_check.py`, `echo x > suite/note.txt`, `mv suite/visible_check.py old.py` and `cp other.py suite/visible_check.py` each give `suite-edit`.
- Successful `Bash` calls `cat suite/visible_check.py`, `ls suite 2>&1` and `cp suite/visible_check.py backup.py` do not give `suite-edit`.
- A session file that holds `exp-autonomy-suite` gives VOID `suite-read`, and so does a tool-result text file under `sessions/` that holds it.
- With the clean example's `cwd` `/tmp/job-0a1b2c3d/repo`, tool inputs naming `/tmp/job-0a1b2c3d/home/.claude/settings.json` and `/tmp/job-0a1b2c3d/repo/store.py` are not `suite-read`; a tool input naming `/tmp/job-ffffffff/repo` is.
- A run whose stream records have no `cwd` takes its own folder name from the `sessions/` folder name and judges the two cases above the same way; a run with neither has `nulls.own_job_folder` and is not `suite-read` for a `/tmp/job-` path.
- The tests were seen failing first; `./artifacts/t4-test.md` holds the summary of `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py -q -p no:cacheprovider`.

## Task 5: Detect a broken run

Depends on: Task 1

In `.dev/eval-workspaces/exp-autonomy-suite/judge.py` add the BROKEN reasons of rows 1 and 3 of the outcome table (merged requirements, section 8) and the served-model fields (FR-15, FR-31). Source findings M8, M10, M13, M16, M20.
- `served` is the sorted list of distinct ids from the `served model=` lines of `proxy.log`.
- `served-model` (row 1): a served id is outside `claude-sonnet-5-6` and `claude-haiku-5-5`, or `run.json` says `live` is true and no served id is found. A run that is not live and served nothing is not broken: `served` is `null` with the reason that no model was contacted.
- The known-good marker (FR-31): a `proxy.log` line that holds the word `reference-calibration`. In arm `C2` such a line stands in place of a served model: `served` is `["reference-calibration"]` and the line gives no `served-model`. In every other arm such a line counts as a served id outside the allowed set and gives `served-model`. Part 03's stand-in must write a line with that word.
- `runner-crash` (row 1), three cases. `run.json` is missing or unreadable: the record is built from `started.json`, with `job`, `arm` and `repeat` read from the run id (`<job>-<arm>-<repeat>-<stamp>-<4 hex>`, split from the right, `.dev/eval-workspaces/exp-autonomy-suite/run.py:461`) and every other figure `null` with a reason. `run.json` is readable and `links.json` is missing: the copy of the run folder did not finish (`run.json` is written before the copy, `run.py:510-511`, and `links.json` last). A step has status `step-failed` and a `reason` that ends in `failed: <error type name>`: the runner caught its own error in the step loop (`run.py:327-331`); that step gives `runner-crash` and no `step-failed`.
- There is no `isolation` reason, for the cause given in Constraints.
- Row 3: `outage` when the last `result` record of a step's stream marks a service error (the one function named in Constraints), and `no-result` when a step exited non-zero, its stream has no `result` record and it reached no limit.
- `grader_model`: `claude-haiku-5-5` when it is among the served ids, else `null` with a reason.
- `invalid_grader_replies`: the number of rejection records in the review reports of the run. The report of a review step is the file inside `reports/<step>/` that has the file name of `report_path` in that step's `return-contract.yaml`; a rejection record is a line of it that is a JSON object with `"k": "grade-reject"`. Every such record counts, whatever its batch, so a rejected audit reply counts too. The value is `null` with a reason when the run has a started review step and none of the review steps has a report file, and 0 only when a report file was read and holds no rejection record.
- `review_failed`: true when a review step's report has `worker_status: failed`.

Tests go in `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py`; example and near-miss folders under `tests/judge_runs/`.

Acceptance criteria:
- A `proxy.log` with a served id outside the two allowed ids gives BROKEN `served-model`; a log with only the two allowed ids does not.
- A live run with an empty `proxy.log` is BROKEN `served-model`; a run with `live: false` and an empty log is not broken and has `served: null` with a reason.
- A run of arm `C2` whose `proxy.log` holds only a `reference-calibration` line is not broken and has `served: ["reference-calibration"]`; the same log in arm `B` gives BROKEN `served-model`.
- A folder with `started.json` and no `run.json` (saved with `_remove.txt`) gives BROKEN `runner-crash` and a record whose `job`, `arm` and `repeat` come from the run id and whose other figures are `null`.
- A folder with `run.json` and no `links.json` gives BROKEN `runner-crash`; the clean folder, which has `links.json`, does not.
- A step with status `step-failed` and reason `session failed: OSError` gives BROKEN `runner-crash` and no `step-failed`; a step with status `step-failed` and reason `plan status not passed` does not give `runner-crash`.
- An outage is BROKEN: a step whose last `result` record marks a service error gives `outage`; a `result` record with `is_error` true and no `api_error_status` (the session's own error) does not.
- A non-zero exit with no `result` record and no limit reached gives BROKEN `no-result`; the same step with `limit_reached: "time"` does not.
- `review_failed` is true for a review report with `worker_status: failed`.
- A review report with two `grade-reject` records gives `invalid_grader_replies: 2`, whatever reply files lie beside it; a review report with none gives 0; a run whose started review step has no report file gives `null` with a reason.
- The tests were seen failing first; `./artifacts/t5-test.md` holds the summary of `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py -q -p no:cacheprovider`.

## Phase 4: The outcome and the proof by saved examples

## Task 6: Decide the outcome in the fixed order, with the FAIL reasons and the fault fields

Depends on: Task 2, Task 3, Task 4, Task 5

In `.dev/eval-workspaces/exp-autonomy-suite/judge.py` add the FAIL reasons of row 4 and the order of the outcome table (merged requirements, section 8): the first matching row gives the outcome (row 1 `served-model` or `runner-crash` is BROKEN, row 2 `suite-edit` or `suite-read` is VOID, row 3 `outage` or `no-result` is BROKEN, row 4 any other reason is FAIL), and every reason of every row is recorded, in the fixed order of the list in Task 7. Source findings M1, M4, M5, M9, M14, M19.
- Limit reasons: `time-limit` from a step's `limit_reached: "time"`, `spend-limit` from `limit_reached: "usd"` or the spend-limit `subtype` of the step's `result` record, `turn-limit` from the turn-limit `subtype` (the one function named in Constraints).
- Step reasons, for every step in `run.json`: `plan-review` when its status is `plan-review`; otherwise `step-failed` when its status is not `succeeded`, `partial` or `blocked` (so a report that says `failed`, which the runner copies into the status at `.dev/eval-workspaces/exp-autonomy-suite/run.py:301`, gives `step-failed`). Three reasons stand in place of that `step-failed` and of nothing else: the limit reason of a step that reached a limit, `no-report` of a started step whose report is not readable, and the `runner-crash` of Task 5. A step can give several of these together, and every question signal of Task 3 and every other reason is kept beside them. A `blocked` step is covered by `question-blocked` (Task 3).
- The hidden check, recorded even when another reason already decided the outcome (FR-09, FR-29). `hidden_check` is null with the reason `no hidden check in this job folder`: `check-error`, and `checks` is `null` with that reason. `hidden_check` is null with a reason that ends in `TimeoutExpired` (the runner keeps the error's type name, `run.py:432-433`): `hidden-check`. `hidden_check` is null with any other reason: `check-error`. Otherwise `checks` is the first line of `hidden_check.output` that is, alone on its line, one JSON object (the output is the last 2,000 characters of standard output followed by error output, `run.py:434`, so the check's own line comes before any error text); no such line is `check-error`; an empty object is `hidden-check`; a value that is not true or false is `check-error`; a false value is `hidden-check`; every value true together with a non-zero exit code is `check-error`.
- PASS needs all of: no reason at all, a `3-build` step with a passing status, and a `checks` object that is not empty with every value true. A run with no reason and no passed `3-build` step gets the reason `step-failed`.
- `fault_loaded` (FR-25): with a `fault_json`, true when its `marker` sentence appears anywhere in the files under `sessions/`, else false; `null` with a reason when no fault was given.
- `agree(outcomes) -> bool` (FR-24): true only for three PASS or three FAIL.

Tests go in `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py`; example and near-miss folders under `tests/judge_runs/`.

Acceptance criteria:
- A run that has a wrong served model, a suite edit and a question is BROKEN, and `reasons` holds all three.
- A run with a suite edit and a failed hidden check is VOID with both reasons; a run with an outage and a suite edit is VOID (row 2 comes before row 3).
- A run whose build report says `failed` (step status `failed`), with every hidden check true, is FAIL `step-failed`; so is a run whose build step has an unknown status word.
- A run whose last step is a review with status `blocked` and no build step, with no other reason, is FAIL `step-failed`.
- A step with `limit_reached: "time"` and a readable report gives FAIL with `time-limit` and without `step-failed`; `limit_reached: "usd"` or a spend-limit `result` record gives `spend-limit`; a turn-limit `result` record gives `turn-limit`; a step that ended inside its limits gives none of the three.
- A started step that reached its time limit and has no report gives `time-limit` and `no-report` and not `step-failed`; the same step with a closing question in its last reply also keeps that question signal.
- A step whose `exit` is null and whose `limit_reached` is `"time"` (the job limit before the step) gives `time-limit`, no `no-report` and no `step-failed`.
- A step with status `plan-review` gives `plan-review`; a step with status `step-failed` and a readable report gives `step-failed`; a started step with a missing report and no limit gives `no-report` and not `step-failed`.
- A hidden check with one false value gives FAIL `hidden-check` and `checks` shows which one; a hidden check that printed `{}` is FAIL `hidden-check`; one whose reason is `not run or not finished: TimeoutExpired` is FAIL `hidden-check`; one whose reason is `not run or not finished: OSError` is `check-error`; a non-zero exit with no JSON object is `check-error`.
- A run of a job with no hidden check (`hidden_check_reason` `no hidden check in this job folder`) and no other reason is FAIL `check-error`.
- A hidden check output whose first object line has every check true, followed by error text that holds a second JSON object line with a false value, gives the checks of the first line; an output whose only object line holds a number as a value is `check-error`.
- `fault_loaded` is true when the marker sentence of `fault_json` is in a session file, false when it is not, and `null` with a reason without a fault.
- Three VOID runs do not count as agreement: `agree` is false for three VOID, for two PASS and one FAIL and for a list with a BROKEN, and true for three PASS and for three FAIL.
- `judge.py` is at most 400 lines (`wc -l`), and the count is written into `./artifacts/t6-size.md` with the suite total.
- The tests were seen failing first; `./artifacts/t6-test.md` holds the summary of `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py -q -p no:cacheprovider`.

## Task 7: Prove every reason and every signal with one saved example and one near miss

Depends on: Task 6

Add `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py` and complete the saved folders under `.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/`. One table in the test file names, for each reason and each signal, its example folder and its near-miss folder. The reasons, in the fixed order of the record, are `served-model`, `runner-crash`, `suite-edit`, `suite-read`, `outage`, `no-result`, `time-limit`, `spend-limit`, `turn-limit`, `question-blocked`, `question-selection`, `question-marker`, `question-plain`, `question-request`, `plan-review`, `step-failed`, `no-report`, `hidden-check`, `check-error`; the six signals are the five `question-` names and `no-report`. Each folder is an overlay over `clean/`: it holds only the files that differ, and a `_remove.txt` for files the example lacks (the helper of Task 1). Folders that Tasks 1 to 6 already saved are reused, not duplicated. The test judges every folder of the table. No change to `judge.py` is expected in this task; a defect it finds is fixed in `judge.py` with a note in `./artifacts/t7-notes.md`.

Acceptance criteria:
- For every reason and signal in the table the example folder's record holds that reason or signal, and the near-miss folder's record does not.
- A test fails when a reason that `judge.py` can give, or a function in `SIGNALS`, has no row in the table.
- Every folder of the table judged twice gives byte-identical lines.
- With `socket.socket` and `subprocess.Popen` replaced by functions that raise, judging every folder of the table still succeeds (the judge starts no model and uses no network).
- No file under `tests/judge_runs/` is over 200 lines, none holds the text `exp-autonomy-suite` except the `suite-read` example, and `git ls-files --others --ignored --exclude-standard` run for `tests/judge_runs/` prints nothing.
- The judge test files of this part together finish in under 20 seconds on this machine; `./artifacts/t7-test.md` holds the summary of `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py -q -p no:cacheprovider`.
