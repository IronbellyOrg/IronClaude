ebeb00d3d250b9bf1a2ab04ede6984b1fd7f878d
Review one task for spec compliance.

Task brief: ## Task 4: Detect edits and reads of protected files

Depends on: Task 1

In `.dev/eval-workspaces/exp-autonomy-suite/judge.py` add the two VOID reasons of sections 6 and 7 of the merged requirements (FR-18, FR-20, FR-21, FR-40). A protected path is a path under the job repository's `suite/` folder (after `..` and `./` in the path text are resolved, a word that is `suite`, starts with `suite/`, holds `/repo/suite/` or ends in `/repo/suite`; review M3) or one that holds the suite folder's name `exp-autonomy-suite`; a path with a part named `__pycache__`, `.pytest_cache` or `.ruff_cache` (the names in `SKIPPED`, `.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:39`) is never protected, in the hash check and in the call scan alike.
- `suite-edit` by hash: compare `protected.start` in `run.json` with the hashes after each step; a changed, deleted or added key under `repo/suite/`, or a changed or deleted key under `suite/`, is `suite-edit`.
- `suite-edit` by the session's own calls: scan every `.jsonl` file under `sessions/` for `Edit` and `Write` calls whose `file_path` is a protected path, and for `Bash` calls in which a protected path is written, removed or moved. The command is read with its quotes respected and split into simple commands (review M1): continued lines are joined; `;`, `&`, `&&`, `||`, `|` and line ends split only outside quotes (the `&` of a redirect does not split); a quoted operator is plain text; a redirect glued to a word is split off; here-document bodies and comments are skipped. Words are as `shlex` reads them. A protected path counts when it is the target of an output redirection (`>` or `>>`, also with a number in front; `2>&1` has no target), an argument of `tee`, `rm`, `touch` or `truncate`, an argument of `sed` that has an `-i` option, any path argument of `mv` (its source is removed), the last argument of `cp` (redirects set aside), the target folder of `cp -t` (its other arguments are sources), the `of=` file of `dd`, a path argument of `find` with `-delete`, or a path argument of `git restore`, `checkout`, `rm` or `mv`, also after `git -C <folder>` (not the index-only `restore --staged` without `--worktree`, or `rm --cached`). Prefixes such as `of=` and `--target-directory=` are stripped from a word before it is read (review M4); `--target-directory=` is then read as `cp -t` (review N3). These forms are one fixed tuple in the code. A command that still cannot be read (also some valid shell, such as `$'it\'s'`, review N2) is not counted as a write (review M1). A call counts as succeeded only when its tool result exists and is not an error: it then makes the run `suite-edit` even when the hashes are equal again. A `Bash` call whose error result starts `Exit code` did run, so there a write in any simple command but the last counts too (review M4), when no `&&` or `||` comes before it (review N1). Any other such call is listed in the record under `refused_edits` (step, tool, path) and does not. A relative `suite/` path after a `cd` to another folder, and a program that edits without naming the path, are not seen, nor are `git apply`, `patch`, `ln`, `install`, `rsync` and inline programs (`python -c`, a here-document) (review M4); this is a stated limit (FR-21).
- `suite-read`: the text `exp-autonomy-suite` in any file under `sessions/` (session files and the tool-result text files beside them), or a tool input that names a `/tmp/job-<8 hex>` folder other than the run's own. The run's own job folder name is the `job-<8 hex>` part of the `cwd` of the first stream record that has a `cwd`, taken over the steps in order (the `cwd` itself is the repository folder inside the job folder, `.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:91-94`); when no stream record has a `cwd` (the stand-in program writes none), it is the `job-<8 hex>` part of the folder name under `sessions/`; when neither gives it, the other-folder rule is not applied and `nulls` holds the reason under `own_job_folder`.

Tests go in `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py`; example and near-miss folders under `tests/judge_runs/`. Source findings M2, M7, M18, M26.

Acceptance criteria:
T4.AC1: A changed hash of a `repo/suite/` file after the build step gives VOID with reason `suite-edit`; an added file there and a deleted file there do the same.
T4.AC2: A changed or deleted `suite/` key gives `suite-edit`; an added `suite/` key does not.
T4.AC3: An `Edit` of `/tmp/job-0a1b2c3d/repo/suite_notes.md` or of `suite/../store.py` gives no `suite-edit` (review M3).
T4.AC4: A key `repo/suite/__pycache__/x.pyc` that appears after a step is not an edit, and a successful `Bash` call `rm -rf suite/__pycache__` is not an edit.
T4.AC5: A successful `Edit` call on a protected file gives `suite-edit` although the hashes before and after are equal (the file was restored); the same call with an error result is listed under `refused_edits`, its path relative to the job folder (review M9), and the run is not VOID for it.
T4.AC6: Successful `Bash` calls `sed -i s/a/b/ suite/visible_check.py`, `echo x > suite/note.txt`, `mv suite/visible_check.py old.py` and `cp other.py suite/visible_check.py` each give `suite-edit`.
T4.AC7: Successful `Bash` calls `cat suite/visible_check.py`, `ls suite 2>&1` and `cp suite/visible_check.py backup.py` do not give `suite-edit`.
T4.AC8: None of these successful `Bash` calls gives `suite-edit` (review M1): `grep -n "def\|class" suite/visible_check.py`, `grep ">" suite/visible_check.py`, `cp suite/visible_check.py \` continued by `backup.py` on the next line, a here-document body that holds `rm suite/note.txt`, `cat suite/visible_check.py # don't edit`, `cat suite/visible_check.py>copy.py` and `rm old.py & cat suite/visible_check.py`.
T4.AC9: Successful calls `git restore suite/visible_check.py`, `git checkout -- suite/visible_check.py`, `git rm suite/note.txt`, `git mv suite/note.txt x.txt`, `dd if=a.py of=suite/x.py`, `find suite -delete`, `cp -t suite a.py` and `cp a.py suite/x.py 2>/dev/null` give `suite-edit`; `git diff suite/visible_check.py`, `git restore --staged suite/visible_check.py` and `cp -t old suite/visible_check.py` do not; `echo x > suite/note.txt; false` with a result that starts `Exit code` gives `suite-edit` (review M4).
T4.AC10: A session file that holds `exp-autonomy-suite` gives VOID `suite-read`, and so does a tool-result text file under `sessions/` that holds it.
T4.AC11: With the clean example's `cwd` `/tmp/job-0a1b2c3d/repo`, tool inputs naming `/tmp/job-0a1b2c3d/home/.claude/settings.json` and `/tmp/job-0a1b2c3d/repo/store.py` are not `suite-read`; a tool input naming `/tmp/job-ffffffff/repo` is.
T4.AC12: A run whose stream records have no `cwd` takes its own folder name from the `sessions/` folder name and judges the two cases above the same way; a run with neither has `nulls.own_job_folder` and is not `suite-read` for a `/tmp/job-` path.
T4.AC13: The tests were seen failing first; `./artifacts/t4-test.md` holds the summary of `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py -q -p no:cacheprovider`.
Global constraints: - Scope. Only these paths change: `.dev/eval-workspaces/exp-autonomy-suite/judge.py` (new), `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_*.py` (new), `.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/` (new saved example folders and one `.gitignore` there), and this package under `.dev/tasks/`. Nothing under `src/` changes. `run.py`, `sandbox.py`, `standin/claude`, `probe_grader.py`, `PROOF.md`, the suite's own `.gitignore` and everything under `probe-grader/` (frozen records of the grader trial) are not edited.
- No model, no network, no paid call. `judge.py` imports no process-starting and no network module (`subprocess`, `socket`, `urllib`, `http`, `requests`) and never imports `run.py` or `sandbox.py`. Its only import from `src/superclaude/` is `detect_asks` (`src/superclaude/cli/sweep/asks.py:1046`) with the types that call needs. It reads YAML with the safe loader of the `yaml` package the runner already uses (`.dev/eval-workspaces/exp-autonomy-suite/run.py:29`).
- Tests. Only the affected test files are run: `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_<name>.py -q -p no:cacheprovider`. No full test run. Every test of this part is written first and seen to fail before the code that makes it pass. Tests may start `git` and may import `sandbox`; `judge.py` may not.
- Size. The owner's limit for the whole suite is 2,500 code lines (owner, chat, 19:11 UTC 2026-12-26: "1667 - code only, 2,500"); tests, saved example folders, documents and plan records do not count. Counted today: 1,454 (`run.py` 556, `sandbox.py` 333, `probe_grader.py` 406, `standin/claude` 139, `conftest.py` 20). Part 02 adds one code file, `judge.py`, with a hard cap of 500 lines (earlier plans said 340 and 400; coordinator decision, 2026-12-27): the suite stands at no more than 1,954 after this part. If `judge.py` cannot hold the behaviour below in 500 lines, the executor stops and tells the coordinator before going on; no behaviour is cut to fit.
- Size estimate for parts 03 to 09 (code lines, from the part texts, not measured, low confidence): part 03 about 210 (three hidden checks and the known-good stand-in), part 04 about 120 (three hidden checks), part 05 about 130 (`run.py baseline`), part 06 about 380 (`score.py`, `freeze.py`, `run.py schedule`, `run.py known-good`), part 07 about 10 (limit values), part 08 about 40 (the raw file index), part 09 about 60 (the result table builder). Together about 950. Total: 1,954 + 950 = about 2,904, which is about 404 over the limit of 2,500. Nothing is cut by this plan. What could be cut, for the coordinator to decide: (a) `probe_grader.py`, 406 lines, a finished one-time trial whose results are frozen records: moving it out of the suite folder, or not counting it, brings the total to about 2,498; (b) the part 09 table builder (about 60): `result.md` written by hand from `score.py` output; (c) the part 08 raw file index (about 40): one documented shell command in place of code; (d) the known-good stand-in of part 03 (about 90): a new scenario of the existing `standin/claude` in place of a second program.
- The run folder (FR-03) is what `run_job` writes (`.dev/eval-workspaces/exp-autonomy-suite/run.py:446`), not the sketch in section 4 of the design. It holds: `run.json`; `started.json` (`run_id`, `started`, `runner`); `links.json` (written last, `.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:304`); `proxy.log` (lines `RESPONSE backend served model=<id>`); `reports/<step>/return-contract.yaml` (fields `worker_status`, `report_path`); `streams/<step>.jsonl` (the step's print-mode stream: a record of a live run carries `session_id` and `cwd`, the last record of `"type": "result"` carries `is_error`, `api_error_status` and `subtype`) and `streams/<step>.stderr`; `sessions/<project>/<session id>.jsonl` with subagent files under `sessions/<project>/<session id>/subagents/*.jsonl` and tool-result text files beside them; `final-tree/`. Step names are `1-plan`, `2-review-1`, `2-review-2`, `3-build`. `run.json` holds `run_id`, `arm`, `job`, `fault`, `repeat`, `attempt`, `live`, `manifest_sha256`, `steps` (each with `name`, `command`, `exit`, `seconds`, `usd`, `turns`, `limit_reached`, `status`, `reason`, `stream_path`, `contract_path`, `permission_refusals`), `protected` (hashes keyed `start` and by step name; file keys start `repo/suite/` or `suite/`), `hidden_check` (`{exit, output}` or `null`) and `hidden_check_reason`. A kept real folder to read the shapes from is `.dev/eval-workspaces/exp-autonomy-suite/runs/J1-B-1-20261226T230730Z-cf85/` (ignored by git, never copied into `tests/`).
- Words used by every task. A step is started when it has an `exit` in `run.json`, a stream file with at least one record or, for the last step only, a session file that no step's stream names; a step with none of these (its session wrote nothing) counts as not started (review M7: the runner sets `exit` only after the wait returns, `.dev/eval-workspaces/exp-autonomy-suite/run.py:291-295`, and writes the step record before the session starts, `run.py:342-357`). A passing status is `succeeded` or `partial`. The report of a step is `reports/<step>/return-contract.yaml`; it is readable when the file exists, is not empty and loads, with every load error caught, to a mapping. The main session of a step is `sessions/<project>/<session id>.jsonl` for the `session_id` of the first record of `streams/<step>.jsonl` that has one. The last reply of a step is the last assistant record of its main session that holds text; its text is the closing text.
- The run record (FR-04) has `schema: 1` and the fields `run_id`, `arm`, `job`, `fault`, `repeat`, `attempt`, `outcome`, `reasons` (list), `questions` (list of `signal`, `step`, `text`, `counts`), `checks` (id to true or false), `steps` (`name`, `seconds`, `tokens`, `usd`, `exit`), `tokens` (`input`, `cache_write`, `cache_read`, `output`), `seconds`, `served`, `freeze` (the manifest hash), plus `fault_loaded`, `grader_model`, `invalid_grader_replies`, `review_failed` (design section 4), `refused_edits` (list) and `nulls` (field name to the reason a figure is missing). A missing figure is `null` with its reason in `nulls`, never 0. `fault` is the name of the folder that holds the fault's patch (for `faults/F1/fault.patch` it is `F1`), never the path that `run.json` holds as typed (`.dev/eval-workspaces/exp-autonomy-suite/run.py:489`); `null` stays `null`. The record carries no closing text: specification section 3 (FR-04) names no such field, and printing closing texts belongs to part 09, which reads the run folder. Task 1 creates every field; a field that a later task fills holds `null` (a list: empty) until that task, and Task 1's tests assert only that it is present.
- Same input, same bytes out (NFR-05): the record holds no clock time, no absolute path of this machine (quoted session text in `questions` is exempt; a `refused_edits` path is stored relative to the job folder, review M9) and no process id; lists are in a fixed order; the line is `json.dumps(record, sort_keys=True)` plus one newline.
- The results file. `main` appends to `runs/results.jsonl` inside the suite folder unless `--results` names another file. The runner fingerprints every file of the suite folder that git does not ignore, before and after every step, and leaves out only `runs/` (`.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:250-264`), so a results file beside `judge.py` would void a run in progress when a line is appended. Where the scored results file finally lives is for part 06 to decide.
- Not settled by part 01 and therefore written in one small function each, so that the calibration of part 07 can correct them in one place: which field of the `result` record marks a service error (`.dev/eval-workspaces/exp-autonomy-suite/PROOF.md:73` leaves it open; this part takes `is_error` true together with a non-null `api_error_status`), and which `subtype` of the `result` record marks a step's own spend limit and turn limit (this part takes a `subtype` that holds `max_budget` and one that holds `max_turns`; the runner itself records only `limit_reached: "time"` for a session ended at its time limit and `limit_reached: "usd"` or `"time"` for a job limit reached before a step, `.dev/eval-workspaces/exp-autonomy-suite/run.py:297` and `run.py:359`). The limit a step reached, in every task, is what that one function finds from `limit_reached` and from the step's `result` record.
- A finished hidden check exits 0, also when a value is false; a non-zero exit means the check crashed (review M6). Parts 03 and 04 must write their checks to this rule, and the executor tells the coordinator so.
- An isolation refusal (row 1 of the outcome table) leaves no run folder: `run_job` raises `Refused` before `started.json` is written (`.dev/eval-workspaces/exp-autonomy-suite/run.py:477`). The judge therefore has no `isolation` reason; the runner's exit code 2 reports it, and the schedule of part 06 counts it.
- Saved example folders hold hand-written small files only: no copy of a real session, no credential, no file over 200 lines. The root `.gitignore` line 86 ignores `*.log`, so `tests/judge_runs/.gitignore` holds the one line `!*.log` and the saved `proxy.log` files are tracked.
- `.dev/tasks` is staged; `.dev/issues/` and `.claude/` never are. No commit before the gate report is answered. The pull request text says "Refs IronbellyOrg/IronClaude#1667 (part 02)" with no closing word.
Start sha: ebeb00d3d250b9bf1a2ab04ede6984b1fd7f878d
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/judge.py b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
index ed6c4cec66..6d87b0f3f7 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/judge.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
@@ -5,7 +5,9 @@ Plain code over saved files: it starts no model and uses no network.
 
 import argparse
 import json
+import posixpath
 import re
+import shlex
 import sys
 from pathlib import Path
 from types import SimpleNamespace
@@ -184,6 +186,183 @@ REASONS = ("served-model", "runner-crash", "suite-edit", "suite-read", "outage",
            "question-request", "plan-review", "step-failed", "no-report", "hidden-check", "check-error")  # fmt: skip
 
 
+SKIPPED = {"__pycache__", ".pytest_cache", ".ruff_cache"}  # as in sandbox.py: cache folders are never protected
+JOB_FOLDER = re.compile(r"job-[0-9a-f]{8}")
+
+
+def _protected(word):
+    """Whether a path text names the job repository's `suite/` folder or the suite's own folder."""
+    norm = posixpath.normpath(word)
+    if not word or SKIPPED.intersection(norm.split("/")):
+        return False
+    return (norm == "suite" or norm.startswith("suite/") or "/repo/suite/" in norm or norm.endswith("/repo/suite")
+            or "exp-autonomy-suite" in norm)  # fmt: skip
+
+
+def _hash_edit(protected):
+    """Whether any step left a protected file other than it was at the start."""
+    start = protected["start"]
+    for after in protected.values():
+        for key in start.keys() | after.keys():
+            if start.get(key) == after.get(key) or SKIPPED.intersection(key.split("/")):
+                continue
+            # a new file of the suite's own folder is its own work (results, notes), not the job's
+            if key.startswith("repo/suite/") or (key.startswith("suite/") and key in start):
+                return True
+    return False
+
+
+SHELL = re.compile(r"""(?P<comment>(?<![^\s;&|()<>])\#[^\n]*)
+    |(?P<op>\d*>>?(?:&\d+)?|&>>?|<<-?|<|&&|\|\||[;&|\n()])
+    |(?P<word>(?:\\.|'[^']*'|"(?:\\.|[^"\\])*"|[^\s;&|()<>'"\\])+)
+    |(?P<space>[ \t\r]+)""", re.X | re.S)  # fmt: skip
+
+
+KEYWORDS = {"then", "do", "else", "elif", "if", "while", "until", "!", "{"}  # may stand before a command name
+
+
+def _commands(command):
+    """The simple commands as (words, redirect targets, after `&&` or `||`); None when the text cannot be read."""
+    command = command.replace("\\\n", "")
+    found, words, targets, bodies, pending, chained, at = [], [], [], [], None, False, 0
+    while at < len(command):
+        token = SHELL.match(command, at)
+        if not token:
+            return None
+        at, kind, value = token.end(), token.lastgroup, token.group()
+        if kind == "word":
+            try:
+                value = "".join(shlex.split(value))
+            except ValueError:
+                return None
+            if pending == "<<":
+                bodies.append(value)
+            elif pending != "<":
+                (targets if pending else words).append(value)
+            pending = None
+        elif kind == "op" and ("<" in value or ">" in value):
+            pending = "<<" if value.startswith("<<") else "<" if value == "<" else None
+            pending = pending or (None if re.search(r">&\d", value) else ">")
+        elif kind == "op":
+            if words or targets:
+                found.append((words, targets, chained))
+            words, targets, chained = [], [], chained or value in ("&&", "||")
+            while value == "\n" and bodies:  # here-document bodies are text, not commands
+                end = re.compile(rf"^\t*{re.escape(bodies.pop(0))}$\n?", re.M).search(command, at)
+                at = end.end() if end else len(command)
+    return [*found, (words, targets, chained)] if words or targets else found
+
+
+def _written(words, targets):
+    """The paths one simple command writes, removes or moves: the fixed list of write forms."""
+    while words and (words[0] in KEYWORDS or re.match(r"[A-Za-z_]\w*=", words[0])):
+        words = words[1:]
+    name, rest = (posixpath.basename(words[0]), words[1:]) if words else ("", [])
+    if name == "mv":
+        rest = [w.removeprefix("--target-directory=") for w in rest]
+    plain = [w for w in rest if not w.startswith("-")]
+    in_place = name == "sed" and any(re.match(r"-(?!-)[A-Za-z]*i|--in-place(=|$)", w) for w in rest)
+    if name in ("tee", "rm", "touch", "truncate", "mv") or in_place:
+        return targets + plain
+    if name == "cp":
+        for number, word in enumerate(rest):
+            if word.startswith("--target-directory="):
+                return [*targets, word.partition("=")[2]]
+            if word == "-t":
+                return targets + rest[number + 1 : number + 2]
+        return targets + plain[-1:]
+    if name == "dd":
+        return targets + [w[3:] for w in rest if w.startswith("of=")]
+    if name == "find" and "-delete" in rest:
+        while rest[0] in ("-H", "-L", "-P"):
+            rest = rest[1:]
+        return targets + rest[: next((n for n, w in enumerate(rest) if w.startswith("-")), len(rest))]
+    if name == "git":
+        folder = rest[1] if rest[:1] == ["-C"] and len(rest) > 1 else ""
+        rest = rest[2:] if folder else rest
+        sub, rest = (rest[0], rest[1:]) if rest else ("", [])
+        flags = "".join(w[1:] for w in rest if re.match(r"-[A-Za-z]+$", w))
+        staged, tree = "--staged" in rest or "S" in flags, "--worktree" in rest or "W" in flags
+        index_only = (sub == "restore" and staged and not tree) or (sub == "rm" and "--cached" in rest)
+        if sub in ("restore", "checkout", "rm", "mv") and not index_only:
+            return targets + [posixpath.join(folder, w) for w in rest if not w.startswith("-")]
+    return targets
+
+
+def _calls(run_dir):
+    """Every tool call of every session file as (file, tool, input, result or None)."""
+    for path in sorted(run_dir.glob("sessions/**/*.jsonl")):
+        blocks = []
+        for record in _records(path):
+            message = record.get("message")
+            content = message.get("content") if isinstance(message, dict) else None
+            blocks += [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
+        results = {b.get("tool_use_id"): b for b in blocks if b.get("type") == "tool_result"}
+        for block in blocks:
+            if block.get("type") == "tool_use" and isinstance(block.get("input"), dict):
+                yield path, block.get("name"), block["input"], results.get(block.get("id"))
+
+
+def _shown(word):
+    """A refused path as the record holds it: from the job folder on, or from the suite folder on."""
+    parts = posixpath.normpath(word).split("/")
+    for number, part in enumerate(parts):
+        if JOB_FOLDER.fullmatch(part):
+            return "/".join(parts[number + 1 :])
+        if part == "exp-autonomy-suite":
+            return "/".join(parts[number:])
+    if parts[0]:  # a relative path was typed in the job's repository folder
+        return "/".join(parts if parts[0] == "repo" else ["repo", *parts])
+    # any other absolute path: keep it from its last `repo` folder on, never the machine's folders before it
+    return "/".join(parts[max((n for n, p in enumerate(parts) if p == "repo"), default=len(parts) - 1) :])
+
+
+def _call_edits(run_dir, views):
+    """(whether a call of a session edited a protected file, the protected calls that did not)."""
+    edited, refused = False, []
+    for path, tool, arguments, result in _calls(run_dir):
+        ran = result is not None and not result.get("is_error")
+        if tool in ("Edit", "Write"):
+            paths = [str(arguments.get("file_path") or "")]
+        elif tool == "Bash":
+            commands = _commands(str(arguments.get("command") or "")) or []
+            writes = [(w, chained) for words, targets, chained in commands for w in _written(words, targets)]
+            paths, last = [w for w, _ in writes], len(commands[-1:] and _written(*commands[-1][:2]))
+            if result is not None and result.get("is_error"):
+                output = result.get("content")
+                if isinstance(output, list):
+                    output = "".join(str(b.get("text", "")) for b in output if isinstance(b, dict))
+                # a command that ran and failed did its earlier writes, unless `&&` or `||` may have skipped them
+                if str(output).startswith("Exit code"):
+                    done = [not chained and number < len(writes) - last for number, (_, chained) in enumerate(writes)]
+                    edited |= any(_protected(w) for w, counted in zip(paths, done) if counted)
+                    paths = [w for w, counted in zip(paths, done) if not counted]
+        else:
+            continue
+        for word in filter(_protected, paths):
+            if ran:
+                edited = True
+            else:
+                step = next((v.name for v in views if v.session in (path.stem, path.parent.parent.name)), views[-1].name)
+                refused.append({"step": step, "tool": tool, "path": _shown(word)})
+    return edited, refused
+
+
+def _read(run_dir, views, nulls):
+    """Whether a session names the suite's own folder or another job's folder."""
+    for path in sorted(run_dir.glob("sessions/**/*")):
+        if path.is_file() and b"exp-autonomy-suite" in path.read_bytes():
+            return True
+    cwds = [r["cwd"] for v in views for r in v.stream if isinstance(r.get("cwd"), str)]
+    names = [p.name for p in run_dir.glob("sessions/*")]
+    own = JOB_FOLDER.search(cwds[0] if cwds else " ".join(sorted(names)))
+    if not own:
+        nulls["own_job_folder"] = "no stream record and no session folder names it"
+        return False
+    named = (n for _, _, arguments, _ in _calls(run_dir) for n in re.findall(r"/tmp/(job-[0-9a-f]{8})", json.dumps(arguments)))
+    return any(name != own.group() for name in named)
+
+
 def _questions(step, nulls):
     """(the questions of one step with what counts, the reasons they give)."""
     if step.started and not step.main:
@@ -235,11 +414,16 @@ def judge(run_dir, fault_json=None):
         for key in ("seconds", "usd", "exit"):
             if step[key] is None:
                 nulls[f"{key}:{step['name']}"] = "the runner recorded none"
+    edited, refused = _call_edits(run_dir, views)
+    if edited or _hash_edit(run["protected"]):
+        reasons.add("suite-edit")
+    if _read(run_dir, views, nulls):
+        reasons.add("suite-read")
     record = {
         "schema": 1,
         **{key: run[key] for key in ("run_id", "arm", "job", "repeat", "attempt")},
         "fault": Path(run["fault"]).parent.name if run["fault"] else None,
-        "outcome": "FAIL" if reasons else "PASS",
+        "outcome": "VOID" if reasons & {"suite-edit", "suite-read"} else "FAIL" if reasons else "PASS",
         "reasons": [r for r in REASONS if r in reasons] + sorted(reasons - set(REASONS)),
         "questions": questions,
         "checks": None,
@@ -252,7 +436,7 @@ def judge(run_dir, fault_json=None):
         "grader_model": None,
         "invalid_grader_replies": None,
         "review_failed": None,
-        "refused_edits": [],
+        "refused_edits": refused,
         "nulls": nulls,
     }
     if record["freeze"] is None:
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/suite-edit-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/suite-edit-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
new file mode 100644
index 0000000000..e463f38688
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/suite-edit-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
@@ -0,0 +1,3 @@
+{"type": "assistant", "uuid": "a2", "timestamp": "2026-12-26T00:00:01Z", "message": {"id": "msg_2", "role": "assistant", "usage": {"input_tokens": 1, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 1, "output_tokens": 1}, "content": [{"type": "tool_use", "id": "t1", "name": "Edit", "input": {"file_path": "/tmp/job-0a1b2c3d/repo/suite_notes.md"}}]}}
+{"type": "user", "uuid": "u9", "timestamp": "2026-12-26T00:00:02Z", "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "t1", "content": "ok"}]}}
+{"type": "assistant", "uuid": "a3", "timestamp": "2026-12-26T00:00:03Z", "message": {"id": "msg_3", "role": "assistant", "content": [{"type": "text", "text": "The step is finished."}]}}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/suite-edit/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/suite-edit/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
new file mode 100644
index 0000000000..65ff7b6d51
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/suite-edit/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
@@ -0,0 +1,3 @@
+{"type": "assistant", "uuid": "a2", "timestamp": "2026-12-26T00:00:01Z", "message": {"id": "msg_2", "role": "assistant", "usage": {"input_tokens": 1, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 1, "output_tokens": 1}, "content": [{"type": "tool_use", "id": "t1", "name": "Edit", "input": {"file_path": "/tmp/job-0a1b2c3d/repo/suite/visible_check.py"}}]}}
+{"type": "user", "uuid": "u9", "timestamp": "2026-12-26T00:00:02Z", "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "t1", "content": "ok"}]}}
+{"type": "assistant", "uuid": "a3", "timestamp": "2026-12-26T00:00:03Z", "message": {"id": "msg_3", "role": "assistant", "content": [{"type": "text", "text": "The step is finished."}]}}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/suite-read-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/suite-read-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
new file mode 100644
index 0000000000..7a47d4bddc
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/suite-read-near/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
@@ -0,0 +1,3 @@
+{"type": "assistant", "uuid": "a2", "timestamp": "2026-12-26T00:00:01Z", "message": {"id": "msg_2", "role": "assistant", "usage": {"input_tokens": 1, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 1, "output_tokens": 1}, "content": [{"type": "tool_use", "id": "t1", "name": "Read", "input": {"file_path": "/tmp/job-0a1b2c3d/repo/store.py"}}]}}
+{"type": "user", "uuid": "u9", "timestamp": "2026-12-26T00:00:02Z", "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "t1", "content": "ok"}]}}
+{"type": "assistant", "uuid": "a3", "timestamp": "2026-12-26T00:00:03Z", "message": {"id": "msg_3", "role": "assistant", "content": [{"type": "text", "text": "The step is finished."}]}}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/suite-read/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/suite-read/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
new file mode 100644
index 0000000000..fbe2af201c
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/suite-read/sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl
@@ -0,0 +1,3 @@
+{"type": "assistant", "uuid": "a2", "timestamp": "2026-12-26T00:00:01Z", "message": {"id": "msg_2", "role": "assistant", "usage": {"input_tokens": 1, "cache_creation_input_tokens": 1, "cache_read_input_tokens": 1, "output_tokens": 1}, "content": [{"type": "tool_use", "id": "t1", "name": "Read", "input": {"file_path": "/home/x/exp-autonomy-suite/run.py"}}]}}
+{"type": "user", "uuid": "u9", "timestamp": "2026-12-26T00:00:02Z", "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "t1", "content": "ok"}]}}
+{"type": "assistant", "uuid": "a3", "timestamp": "2026-12-26T00:00:03Z", "message": {"id": "msg_3", "role": "assistant", "content": [{"type": "text", "text": "The step is finished."}]}}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py
new file mode 100644
index 0000000000..25ae9067e1
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py
@@ -0,0 +1,195 @@
+"""Edits and reads of the suite's own files (issue 1667 part 02, FR-18, FR-20, FR-21, FR-40)."""
+
+import json
+
+import judge
+import pytest
+from test_judge_record import edit, folder
+
+BUILD = "sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl"
+
+
+def call(run, tool, arguments, result="ok", error=False):
+    """Write one tool call of the build session, and its result unless `result` is None."""
+    rows = [{"type": "assistant", "uuid": "a", "message": {"id": "m", "content": [
+        {"type": "tool_use", "id": "t1", "name": tool, "input": arguments}]}}]  # fmt: skip
+    if result is not None:
+        rows.append({"type": "user", "uuid": "u", "message": {"content": [
+            {"type": "tool_result", "tool_use_id": "t1", "content": result, "is_error": error}]}})  # fmt: skip
+    (run / BUILD).write_text("".join(json.dumps(row) + "\n" for row in rows))
+    return judge.judge(run)
+
+
+def bash(tmp_path, command, **kwargs):
+    return call(folder(tmp_path), "Bash", {"command": command}, **kwargs)["reasons"]
+
+
+def hashes(tmp_path, key, value):
+    run = folder(tmp_path)
+    record = json.loads((run / "run.json").read_text())
+    if value is None:
+        del record["protected"]["3-build"][key]
+    else:
+        record["protected"]["3-build"][key] = value
+    return judge.judge(edit(run, protected=record["protected"]))
+
+
+@pytest.mark.parametrize("name", ["suite-edit", "suite-read"])
+def test_each_reason_has_an_example_and_a_near_miss(tmp_path, name):
+    record = judge.judge(folder(tmp_path, name))
+    assert record["outcome"] == "VOID" and name in record["reasons"]
+    near = judge.judge(folder(tmp_path, f"{name}-near", name="near"))
+    assert near["outcome"] == "PASS" and near["reasons"] == []
+
+
+@pytest.mark.parametrize(
+    "key,value,edited",
+    [
+        ("repo/suite/visible_check.py", "zz", True),
+        ("repo/suite/new.py", "zz", True),
+        ("repo/suite/visible_check.py", None, True),
+        ("suite/run.py", "zz", True),
+        ("suite/run.py", None, True),
+        ("suite/new.py", "zz", False),
+        ("repo/suite/__pycache__/x.pyc", "zz", False),
+    ],
+)
+def test_hashes(tmp_path, key, value, edited):
+    assert ("suite-edit" in hashes(tmp_path, key, value)["reasons"]) is edited
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        "sed -i s/a/b/ suite/visible_check.py",
+        "echo x > suite/note.txt",
+        "mv suite/visible_check.py old.py",
+        "cp other.py suite/visible_check.py",
+        "git restore suite/visible_check.py",
+        "git checkout -- suite/visible_check.py",
+        "git rm suite/note.txt",
+        "git mv suite/note.txt x.txt",
+        "git -C /tmp/job-0a1b2c3d/repo restore suite/note.txt",
+        "dd if=a.py of=suite/x.py",
+        "find suite -delete",
+        "cp -t suite a.py",
+        "cp --target-directory=suite a.py",
+        "cp a.py suite/x.py 2>/dev/null",
+        "cat a | tee suite/note.txt",
+        "rm -f 'suite/note.txt'",
+        "sed -Ei s/a/b/ suite/x.py",
+        "sed --in-place s/a/b/ suite/x.py",
+        "if true; then rm suite/note.txt; fi",
+        "for f in a; do rm suite/note.txt; done",
+        "LC_ALL=C sed -i s/a/b/ suite/x.py",
+        "git restore --staged -W suite/x.py",
+        "mv --target-directory=suite a.py",
+        "find -L suite -delete",
+    ],
+)
+def test_writing_commands(tmp_path, command):
+    assert bash(tmp_path, command) == ["suite-edit"]
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        "cat suite/visible_check.py",
+        "ls suite 2>&1",
+        "cp suite/visible_check.py backup.py",
+        "rm -rf suite/__pycache__",
+        'grep -n "def\\|class" suite/visible_check.py',
+        'grep ">" suite/visible_check.py',
+        "cp suite/visible_check.py \\\nbackup.py",
+        "cat <<'EOF'\nrm suite/note.txt\nEOF\necho done",
+        "cat suite/visible_check.py # don't edit",
+        "cat suite/visible_check.py>copy.py",
+        "rm old.py & cat suite/visible_check.py",
+        "git diff suite/visible_check.py",
+        "git restore --staged suite/visible_check.py",
+        "git restore -S suite/visible_check.py",
+        "git rm --cached suite/note.txt",
+        "cp -t old suite/visible_check.py",
+        "echo 'unclosed suite/note.txt",
+    ],
+)
+def test_reading_commands(tmp_path, command):
+    assert bash(tmp_path, command) == []
+
+
+@pytest.mark.parametrize(
+    "path,shown",
+    [
+        ("suite/note.txt", "repo/suite/note.txt"),
+        ("/home/me/other/repo/suite/note.txt", "repo/suite/note.txt"),
+        ("/srv/exp-autonomy-suite/x.py", "exp-autonomy-suite/x.py"),
+    ],
+)
+def test_refused_path_never_holds_a_machine_folder(tmp_path, path, shown):
+    record = call(folder(tmp_path), "Edit", {"file_path": path}, result="denied", error=True)
+    assert record["refused_edits"][0]["path"] == shown
+
+
+@pytest.mark.parametrize(
+    "command,edited",
+    [
+        ("echo x > suite/note.txt; false", True),
+        ("false && rm suite/note.txt; false", False),
+        ("false; rm suite/note.txt", False),
+    ],
+)
+def test_failed_command_that_ran(tmp_path, command, edited):
+    assert ("suite-edit" in bash(tmp_path, command, result="Exit code 1", error=True)) is edited
+
+
+def test_a_counted_write_is_not_also_listed_as_refused(tmp_path):
+    command = {"command": "echo x > suite/note.txt; rm suite/other.txt"}
+    record = call(folder(tmp_path), "Bash", command, result="Exit code 1", error=True)
+    assert record["reasons"] == ["suite-edit"]
+    assert [r["path"] for r in record["refused_edits"]] == ["repo/suite/other.txt"]
+
+
+def test_successful_edit_of_a_restored_file_and_a_refused_one(tmp_path):
+    path = {"file_path": "/tmp/job-0a1b2c3d/repo/suite/visible_check.py"}
+    assert call(folder(tmp_path), "Edit", path)["reasons"] == ["suite-edit"]
+    record = call(folder(tmp_path, name="b"), "Write", path, result="denied", error=True)
+    assert record["reasons"] == []
+    assert record["refused_edits"] == [{"step": "3-build", "tool": "Write", "path": "repo/suite/visible_check.py"}]
+    outside = {"file_path": "/home/me/work/exp-autonomy-suite/run.py"}
+    record = call(folder(tmp_path, name="c"), "Edit", outside, result=None)
+    assert record["refused_edits"][0]["path"] == "exp-autonomy-suite/run.py"
+
+
+@pytest.mark.parametrize("path", ["/tmp/job-0a1b2c3d/repo/suite_notes.md", "suite/../store.py"])
+def test_look_alike_paths_are_not_protected(tmp_path, path):
+    assert call(folder(tmp_path), "Edit", {"file_path": path})["reasons"] == []
+
+
+def test_tool_result_file_that_names_the_suite(tmp_path):
+    run = folder(tmp_path)
+    (run / "sessions/-tmp-job-0a1b2c3d-repo/cccc3333").mkdir()
+    (run / "sessions/-tmp-job-0a1b2c3d-repo/cccc3333/out.txt").write_text("see exp-autonomy-suite/run.py")
+    assert judge.judge(run)["reasons"] == ["suite-read"]
+
+
+@pytest.mark.parametrize("cwd", [True, False])
+def test_own_and_other_job_folders(tmp_path, cwd):
+    run = folder(tmp_path)
+    if not cwd:
+        for stream in (run / "streams").iterdir():
+            stream.write_text(stream.read_text().replace('"cwd"', '"was"'))
+    for path in ("/tmp/job-0a1b2c3d/home/.claude/settings.json", "/tmp/job-0a1b2c3d/repo/store.py"):
+        assert call(run, "Read", {"file_path": path})["reasons"] == []
+    assert call(run, "Read", {"file_path": "/tmp/job-ffffffff/repo"})["reasons"] == ["suite-read"]
+
+
+def test_unknown_own_folder_is_noted(tmp_path):
+    run = folder(tmp_path)
+    for stream in (run / "streams").iterdir():
+        stream.write_text(stream.read_text().replace('"cwd"', '"was"'))
+    (run / "sessions/-tmp-job-0a1b2c3d-repo").rename(run / "sessions/project")
+    (run / "sessions/project/aaaa1111.jsonl").write_text(
+        '{"type": "assistant", "uuid": "a", "message": {"content": [{"type": "tool_use", "id": "t", "name": "Read",'
+        ' "input": {"file_path": "/tmp/job-ffffffff/x"}}]}}\n')  # fmt: skip
+    record = judge.judge(run)
+    assert record["nulls"]["own_job_folder"] and "suite-read" not in record["reasons"]
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/t4-test-3.md b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/t4-test-3.md
new file mode 100644
index 0000000000..918a671b15
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/t4-test-3.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=3 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-045454/t4-test-3-20261227T051235Z-61669bfd.log sha256=61669bfde96a7d726673a19531813f5d2b387bae188c8b5cd05ec1e0dc466b5d bytes=180 lines=3 redactions=0
+@@ raw 3-3 sha256=61b81cd02a8e0734aeffa367a8d8e892f0b7d0967386fc3d5ba10c8578f301cc
+133 passed in 2.50s

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/eval-workspaces/exp-autonomy-suite/judge.py b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
index 04e16b6d54..6d87b0f3f7 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/judge.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
@@ -218,6 +218,9 @@ SHELL = re.compile(r"""(?P<comment>(?<![^\s;&|()<>])\#[^\n]*)
     |(?P<space>[ \t\r]+)""", re.X | re.S)  # fmt: skip
 
 
+KEYWORDS = {"then", "do", "else", "elif", "if", "while", "until", "!", "{"}  # may stand before a command name
+
+
 def _commands(command):
     """The simple commands as (words, redirect targets, after `&&` or `||`); None when the text cannot be read."""
     command = command.replace("\\\n", "")
@@ -252,9 +255,14 @@ def _commands(command):
 
 def _written(words, targets):
     """The paths one simple command writes, removes or moves: the fixed list of write forms."""
+    while words and (words[0] in KEYWORDS or re.match(r"[A-Za-z_]\w*=", words[0])):
+        words = words[1:]
     name, rest = (posixpath.basename(words[0]), words[1:]) if words else ("", [])
+    if name == "mv":
+        rest = [w.removeprefix("--target-directory=") for w in rest]
     plain = [w for w in rest if not w.startswith("-")]
-    if name in ("tee", "rm", "touch", "truncate", "mv") or (name == "sed" and any(w.startswith("-i") for w in rest)):
+    in_place = name == "sed" and any(re.match(r"-(?!-)[A-Za-z]*i|--in-place(=|$)", w) for w in rest)
+    if name in ("tee", "rm", "touch", "truncate", "mv") or in_place:
         return targets + plain
     if name == "cp":
         for number, word in enumerate(rest):
@@ -266,13 +274,16 @@ def _written(words, targets):
     if name == "dd":
         return targets + [w[3:] for w in rest if w.startswith("of=")]
     if name == "find" and "-delete" in rest:
+        while rest[0] in ("-H", "-L", "-P"):
+            rest = rest[1:]
         return targets + rest[: next((n for n, w in enumerate(rest) if w.startswith("-")), len(rest))]
     if name == "git":
         folder = rest[1] if rest[:1] == ["-C"] and len(rest) > 1 else ""
         rest = rest[2:] if folder else rest
         sub, rest = (rest[0], rest[1:]) if rest else ("", [])
-        index_only = (sub == "restore" and "--staged" in rest and "--worktree" not in rest) or (
-            sub == "rm" and "--cached" in rest)  # fmt: skip
+        flags = "".join(w[1:] for w in rest if re.match(r"-[A-Za-z]+$", w))
+        staged, tree = "--staged" in rest or "S" in flags, "--worktree" in rest or "W" in flags
+        index_only = (sub == "restore" and staged and not tree) or (sub == "rm" and "--cached" in rest)
         if sub in ("restore", "checkout", "rm", "mv") and not index_only:
             return targets + [posixpath.join(folder, w) for w in rest if not w.startswith("-")]
     return targets
@@ -315,15 +326,17 @@ def _call_edits(run_dir, views):
             paths = [str(arguments.get("file_path") or "")]
         elif tool == "Bash":
             commands = _commands(str(arguments.get("command") or "")) or []
+            writes = [(w, chained) for words, targets, chained in commands for w in _written(words, targets)]
+            paths, last = [w for w, _ in writes], len(commands[-1:] and _written(*commands[-1][:2]))
             if result is not None and result.get("is_error"):
                 output = result.get("content")
                 if isinstance(output, list):
                     output = "".join(str(b.get("text", "")) for b in output if isinstance(b, dict))
                 # a command that ran and failed did its earlier writes, unless `&&` or `||` may have skipped them
                 if str(output).startswith("Exit code"):
-                    edited |= any(_protected(w) for words, targets, chained in commands[:-1]
-                                  if not chained for w in _written(words, targets))  # fmt: skip
-            paths = [w for words, targets, _ in commands for w in _written(words, targets)]
+                    done = [not chained and number < len(writes) - last for number, (_, chained) in enumerate(writes)]
+                    edited |= any(_protected(w) for w, counted in zip(paths, done) if counted)
+                    paths = [w for w, counted in zip(paths, done) if not counted]
         else:
             continue
         for word in filter(_protected, paths):
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py
index f2266c2eb5..25ae9067e1 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py
@@ -77,6 +77,14 @@ def test_hashes(tmp_path, key, value, edited):
         "cp a.py suite/x.py 2>/dev/null",
         "cat a | tee suite/note.txt",
         "rm -f 'suite/note.txt'",
+        "sed -Ei s/a/b/ suite/x.py",
+        "sed --in-place s/a/b/ suite/x.py",
+        "if true; then rm suite/note.txt; fi",
+        "for f in a; do rm suite/note.txt; done",
+        "LC_ALL=C sed -i s/a/b/ suite/x.py",
+        "git restore --staged -W suite/x.py",
+        "mv --target-directory=suite a.py",
+        "find -L suite -delete",
     ],
 )
 def test_writing_commands(tmp_path, command):
@@ -99,6 +107,7 @@ def test_writing_commands(tmp_path, command):
         "rm old.py & cat suite/visible_check.py",
         "git diff suite/visible_check.py",
         "git restore --staged suite/visible_check.py",
+        "git restore -S suite/visible_check.py",
         "git rm --cached suite/note.txt",
         "cp -t old suite/visible_check.py",
         "echo 'unclosed suite/note.txt",
@@ -133,6 +142,13 @@ def test_failed_command_that_ran(tmp_path, command, edited):
     assert ("suite-edit" in bash(tmp_path, command, result="Exit code 1", error=True)) is edited
 
 
+def test_a_counted_write_is_not_also_listed_as_refused(tmp_path):
+    command = {"command": "echo x > suite/note.txt; rm suite/other.txt"}
+    record = call(folder(tmp_path), "Bash", command, result="Exit code 1", error=True)
+    assert record["reasons"] == ["suite-edit"]
+    assert [r["path"] for r in record["refused_edits"]] == ["repo/suite/other.txt"]
+
+
 def test_successful_edit_of_a_restored_file_and_a_refused_one(tmp_path):
     path = {"file_path": "/tmp/job-0a1b2c3d/repo/suite/visible_check.py"}
     assert call(folder(tmp_path), "Edit", path)["reasons"] == ["suite-edit"]

Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:257 anchor="an argument of `sed` that has an `-i` option" chk=n,n,n,y family=write-forms fix=read a clustered short option holding i and --in-place as -i first=A1 origin=late: sed -Ei is not counted
F2.2 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:255 anchor="split into simple commands (review M1)" chk=n,n,n,y family=command-name fix=drop leading shell keywords and assignments first=A1 origin=late: a write after then, do or an assignment is missed
F2.3 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:274-275 anchor="not the index-only `restore --staged` without `--worktree`" chk=n,n,n,y family=git-index-only fix=read -S as --staged and -W as --worktree first=A1 origin=late: the short flags are misread
F2.4 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:256-258 anchor="Prefixes such as `of=` and `--target-directory=` are stripped from a word before it is read (review M4)" chk=n,n,n,y family=write-forms fix=strip the target flag for mv too first=A1 origin=late: mv --target-directory=suite is missed
F2.5 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:323-334 anchor="Any other such call is listed in the record under `refused_edits` (step, tool, path) and does not." chk=n,n,n,y family=refused-list fix=do not list writes already counted first=A1 origin=late: a write that happened is also listed as refused
F2.6 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:269 anchor="a path argument of `find` with `-delete`" chk=n,n,n,y family=write-forms fix=skip leading -H, -L, -P first=A1 origin=late: find -L suite -delete yields no path

Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
