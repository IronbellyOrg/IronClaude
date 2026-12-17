ad5fd2939e39ccde05a155a9dbb90353dd165ab3
Review one task for spec compliance.

Task brief: ## Task 6: Build `scripts/iterclick.py` with the read part of `probe`, a config fixture, and `test_probe_read.py`

Depends on: Task 5

Create `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py` (standard library plus `lib/clickup_api`), run as `uv run --no-project python "<skill base>/scripts/iterclick.py" probe ...`. The script puts its own folder first on `sys.path` before importing `lib.clickup_api`, so it runs from any working directory. Only one verb exists in this increment: `probe --config <path> --out <fixture dir>`, plus read-only options that name what the owner chooses to read: `--parent-task <id>`, `--closed-subtask <id>`, `--archived-subtask <id>` (the parent that has one closed and one archived subtask, and their ids), `--missing-task <id>` (an id that does not exist), `--hidden-task <id>` (one the token cannot see) and `--gh-issue <owner>/<repo>#<number>` (repeatable; for one issue transferred and one closed as a duplicate). The design names no flags for these inputs ("a parent task the owner names", section 18), so the names are this plan's, and Task 9 records them as a deviation. The options `--scratch-list`, `--cleanup`, `--source`, `--by`, `--channel`, `--relayed-by` and `--at` are not accepted: argparse rejects them with a usage error (exit 2) and nothing is read.

Behavior, following design sections 14 ("Rules every verb follows", the `probe` row) and 18 (C-0 read half "Accepted when"): print exactly one line `ITERCLICK probe <ok|wait|stop> key=value ...` (with `code=<E-CLK code>` when not `ok`); catch every exception at the edge and print a closed reason, never a traceback; use the exit codes of section 11.3 (0 done, 2 usage or config, 3 a read failed, 4 refused by a guard or auth). Read the team file at `--config` with a small private reader (not the C-1 `lib/config.py`): a regular JSON file of at most 64 KB; it needs `workspace_id` and `list_id`, and reads `department` (`field_id`) and `status_closed` when present; a missing file gives `E-CLK-CONFIG-MISSING`, any other fault `E-CLK-CONFIG-INVALID` naming the key path; a value starting `pk_` anywhere is refused without echoing it; the token variable unset or empty gives `E-CLK-NO-TOKEN` before any call (use `token_present()`). Reads, all `GET` and none passing an allow-list: the token user; the list with its statuses and their type (and whether the word `status_closed` names is one of them); the parent task with `subtasks=True`, recording the fact `include_subtasks_lists_closed_and_archived_subtasks` as `true` only when both `--closed-subtask` and `--archived-subtask` are named and the answer lists both ids, `false` when both are named and the answer lacks either, and `not_tested` when `--parent-task` is not named or fewer than both subtask ids are named; the Department value as read back from the parent task's `custom_fields` entry whose id equals `department.field_id`; the answer for the missing task id and for the hidden task id (the client's reason words `not_found` and `inaccessible`); and each `--gh-issue` through a private runner call with the argv exactly `["gh", "api", "repos/<owner>/<repo>/issues/<number>"]`, `shell=False`, a 30 second timeout, the owner, repo and number matched against `^[A-Za-z0-9._-]+$` and digits, reading `state`, `state_reason`, `repository_url` and `assignees` only. Anything not named by the owner is recorded as `skipped` with that reason. Write into `--out` (created; refused with exit 2 if it exists and is not empty): `recorded/<name>.json` files whose every value has passed a private `_scrub` (ids and user ids mapped to made-up forms, names, emails, urls, descriptions and timestamps replaced; booleans, small counts, `status.status` words and `type` words kept) and `probe-read-facts.json` with the facts above. Before writing, the serialized output is checked to hold neither the token value nor `pk_`; if it does, nothing is written and the verb stops. The module docstring documents how to run the live read probe (under `env`, with the token set only for that one run, by the owner), states plainly that this build did not run it, and does not name the token variable.

Create the config fixture `tests/skills/iteration_clickup/fixtures/config/team-example.json` with made-up values in the shape of design section 13.7 (workspace id, list id, a `department` object, `status_closed`), no value starting `pk_` and no real id.

Tests, in `tests/skills/iteration_clickup/test_probe_read.py` (an addition to the four test files section 18 names; Task 9 records it as a deviation), each beside a passing case, with the fake transport and a fake `gh` runner passed to `iterclick.main(argv, transport=..., runner=...)`: the happy path writes scrubbed fixtures and `probe-read-facts.json` and prints one `ITERCLICK probe ok` line; the fake records only `GET` requests; a parent whose `subtasks` lack the archived subtask gives the fact `false` and one that lists both gives `true`; no `--parent-task`, a parent with no subtask ids named, and a parent with only one of the two ids named each give `not_tested` (three cases); a missing config, an invalid config, a `pk_` value in the config, and an unset token each give their code and exit code with nothing written and no request made; a 401 gives `E-CLK-AUTH`, and a read failure gives `E-CLK-READ`; the write-half options are rejected with exit 2; a sentinel token appears in no stdout, stderr or written file; an unscrubbed name, email or url from the recorded input appears nowhere in the output directory; a scan of every file the probe wrote (the cases of Task 3: no `pk_`, only made-up ids) passes; a non-empty `--out` is refused; an `--gh-issue` with a bad owner or repo is refused before anything runs, and the recorded argv is exactly the three words; running `iterclick.py` through `subprocess` from a different working directory finds `lib`.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_clickup/test_probe_read.py -v` (under the `env -u` prefix) passes every case above.
- Under the prefix `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, `uv run --no-project python src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py probe --help` exits 0 and prints usage naming the read-only options and none of the write-half options, and `uv run --no-project python src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py probe --config tests/skills/iteration_clickup/fixtures/config/team-example.json --out <a new temporary folder>` prints one line starting `ITERCLICK probe stop` with `code=E-CLK-NO-TOKEN`, exits 2, and makes no network call (the token is unset, so the verb stops before any request).
- The word `DELETE` as a string literal appears nowhere in `iterclick.py` and the token variable's name appears nowhere in it.

AC ids (in source order):
T6.AC1: `uv run pytest tests/skills/iteration_clickup/test_probe_read.py -v` (under the `env -u` prefix) passes every case above.
T6.AC2: Under the prefix `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, `uv run --no-project python src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py probe --help` exits 0 and prints usage naming the read-only options and none of the write-half options, and `uv run --no-project python src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py probe --config tests/skills/iteration_clickup/fixtures/config/team-example.json --out <a new temporary folder>` prints one line starting `ITERCLICK probe stop` with `code=E-CLK-NO-TOKEN`, exits 2, and makes no network call (the token is unset, so the verb stops before any request).
T6.AC3: The word `DELETE` as a string literal appears nowhere in `iterclick.py` and the token variable's name appears nowhere in it.
Global constraints: - The design that governs is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md`, sections 14 (scripts and library), 16 (tests), 18 (build increments, "C-0 read half" row and "Shipping C-0") and 19 (unverified facts); the file-table row for `data/api-surface.json` (line 273) is also binding. It is called "the design" below. Section numbers in this plan are the design's.
- Build only the read half of C-0. Do not build the write half: no `--scratch-list`, no scratch task, no delete, no `probe --cleanup`, no probe journal or probe run folder, no `probe-results.md`, no `probe-delete` line, no `lib/approvals.py`, no `test_no_delete_no_time.py`, no write part of `test_live_smoke.py`. Do not build C-1, C-2, C-3 or C-4: no command file, no `SKILL.md`, no `refs/`, no `templates/`, no other `lib/` module, no registration edit (`HOW-WE-WORK.md`, `WORKER-CONTRACT.md`, `CHANGELOG.md`, user guide, developer guide).
- No `DELETE` anywhere: the HTTP method `DELETE` is not in `METHODS`, there is no `delete_task` method and no `DELETE` row in `data/api-surface.json`. The write half adds all three.
- No live ClickUp call and no live GitHub call or write of any kind while building. Every test runs on a fake transport and a fake `gh` runner, with scrubbed fixtures whose ids are made up. The live read probe is a documented verb tested only on fixtures; it is not run.
- The ClickUp token variable (`CLICKUP_API_TOKEN`) is exported in the shell that runs this plan. So every command this plan runs (`uv run pytest`, `uv run ... iterclick.py`, `make lint`, `make test`, `make sync-dev`, `make verify-sync`) is run under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, and `tests/skills/iteration_clickup/conftest.py` also clears the three variables for every test except the one live smoke test (Task 2, Task 8). A command run without that prefix is a breach of the no-live-call limit.
- The token variable is never printed, written to a file, put in a prompt or put in a fixture. Its name is written in no file of the skill folder except `scripts/lib/clickup_api.py`. Tests may set it on the process environment with a made-up sentinel value only.
- The skill folder is `src/superclaude/skills/sc-iteration-clickup-protocol/`. Every file of this increment sits under its `scripts/` or `data/` subfolder: nothing at the top level of the folder (no `SKILL.md`, no `__init__.py`, no `.py`, `.json`, `.js` or `.ts` file), because the installer's own test of a skill folder looks at top-level files (Task 1). Tests sit under `tests/skills/iteration_clickup/`.
- Scripts import only the Python standard library and the skill's own `scripts/lib/`. Run Python only through `uv run` (for example `uv run pytest tests/skills/iteration_clickup -v`), never `python -m`, `pip` or a bare `python`.
- Every scan of the skill folder or of `scripts/` that a test makes skips `__pycache__` folders and `*.pyc` files.
- Accepted CI failures: the skill folder has no `SKILL.md` and no command, so `make verify-sync` and `lint-architecture` Check 2 are expected to fail on it until C-1 (Task 1, Task 9). Do not edit the `Makefile`, add a `SKILL.md` or add a command to make them pass. The later pull request step is told this in its own prompt and in the pull request body.
- No typing of a branch name into any file, skill or test. Do not edit `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` or its test.
- Notes carried from `.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, as notes and never as blocking work for this increment (all three concern the write half): the owner's statement that the scratch list is private is made once and not re-checked at cleanup; the sentence the owner approves says "only you" while the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. Task 9 copies them into the result file.
- Plain English and no em dashes or en dashes in any file written. Never use a general-purpose agent to edit files.
Start sha: ad5fd2939e39ccde05a155a9dbb90353dd165ab3
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t6-acceptance.log b/.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t6-acceptance.log
new file mode 100644
index 000000000..163b5abe5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildIncrementC0-20261212-055204/artifacts/t6-acceptance.log
@@ -0,0 +1,36 @@
+== probe --help
+usage: iterclick.py probe [-h] --config CONFIG --out OUT
+                          [--parent-task PARENT_TASK]
+                          [--closed-subtask CLOSED_SUBTASK]
+                          [--archived-subtask ARCHIVED_SUBTASK]
+                          [--missing-task MISSING_TASK]
+                          [--hidden-task HIDDEN_TASK]
+                          [--gh-issue OWNER/REPO#NUMBER]
+
+options:
+  -h, --help            show this help message and exit
+  --config CONFIG       the team file (JSON)
+  --out OUT             a new or empty folder for the fixtures
+  --parent-task PARENT_TASK
+                        a parent task with a closed and an archived subtask
+  --closed-subtask CLOSED_SUBTASK
+                        its closed subtask
+  --archived-subtask ARCHIVED_SUBTASK
+                        its archived subtask
+  --missing-task MISSING_TASK
+                        a task id that does not exist
+  --hidden-task HIDDEN_TASK
+                        a task id the token cannot see
+  --gh-issue OWNER/REPO#NUMBER
+                        a GitHub issue to read (repeatable)
+rc=0
+
+== probe with the config fixture, no token (env -u prefix)
+ITERCLICK probe stop code=E-CLK-NO-TOKEN
+rc=2
+files created in the out parent: 0
+
+== pytest test_probe_read.py
+................................                                         [100%]
+
+============================== 54 passed in 0.84s ==============================
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
new file mode 100644
index 000000000..283becfab
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -0,0 +1,562 @@
+"""iterclick: the driver of the iteration ClickUp skill. Increment C-0, read half: one verb.
+
+    uv run --no-project python "<skill base>/scripts/iterclick.py" probe \
+        --config <team file> --out <new folder> [read options]
+
+``probe`` reads from ClickUp and GitHub, and only reads. It records what it saw as scrubbed
+fixtures (every id, name, e-mail, url, description and timestamp replaced by a made-up
+value, and every string it was not told to keep replaced too) and the facts the design
+leaves UNVERIFIED, in ``<out>/recorded/*.json`` and ``<out>/probe-read-facts.json``.
+
+Read options (each names something only the owner can choose; anything not named is
+recorded as skipped):
+    --parent-task <id>        a parent task that has a closed and an archived subtask
+    --closed-subtask <id>     that closed subtask
+    --archived-subtask <id>   that archived subtask
+    --missing-task <id>       an id that does not exist
+    --hidden-task <id>        a task the token cannot see
+    --gh-issue <owner>/<repo>#<number>   repeatable; for one issue transferred and one
+                              closed as a duplicate
+
+It prints exactly one line, ``ITERCLICK probe <ok|wait|stop> key=value ...`` (with
+``code=<E-CLK code>`` when not ok), and never a traceback. Exit codes: 0 done; 2 usage or
+config; 3 a read failed; 4 refused by a guard (the token was refused).
+
+Running the live read probe (by the owner only, once): put the ClickUp token in the
+environment of that one command (the variable's name is in ``lib/clickup_api.py``), pass the
+team file and a new empty output folder, and name the read options above. This build did
+not run it: every case of the tests runs on a fake transport and made-up fixtures, so every
+UNVERIFIED fact of ``data/api-surface.json`` stays UNVERIFIED until the owner runs it.
+"""
+
+import argparse
+import json
+import re
+import stat
+import subprocess
+import sys
+from pathlib import Path
+
+CONFIG_LIMIT_BYTES = 64 * 1024
+GH_TIMEOUT_SECONDS = 30
+_ID = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
+_GH_ISSUE = re.compile(
+    r"^(?P<owner>[A-Za-z0-9._-]+)/(?P<repo>[A-Za-z0-9._-]+)#(?P<number>[0-9]{1,10})$"
+)
+_UUID = re.compile(
+    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
+)
+_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+$")
+_STATE_WORDS = {"open", "closed"}
+_STATE_REASONS = {"completed", "not_planned", "duplicate", "reopened", "transferred"}
+EXIT = {
+    "E-CLK-CONFIG-MISSING": 2,
+    "E-CLK-CONFIG-INVALID": 2,
+    "E-CLK-NO-TOKEN": 2,
+    "E-CLK-AUTH": 4,
+    "E-CLK-RATE-LIMITED": 3,
+    "E-CLK-READ": 3,
+}
+
+# --- the scrub ---------------------------------------------------------------------------
+
+_TIME_BASE = 1_796_000_000_000  # a made-up millisecond timestamp
+_KIND_BY_PARENT = {
+    "user": "user",
+    "creator": "user",
+    "assignees": "user",
+    "members": "user",
+    "watchers": "user",
+    "list": "list",
+    "folder": "folder",
+    "space": "space",
+    "teams": "team",
+    "team": "team",
+    "statuses": "status",
+    "status": "status",
+    "subtasks": "sub",
+    "comments": "comm",
+    "tags": "tag",
+    "custom_fields": "field",
+}
+_NAME_KEYS = {
+    "name",
+    "username",
+    "title",
+    "text_content",
+    "description",
+    "markdown_description",
+    "comment_text",
+}
+_REFERENCE_KEYS = {"parent": "task", "top_level_parent": "task", "start_id": "comm"}
+
+
+class _Scrubber:
+    """Replaces every id, name, e-mail, url, description and timestamp by a made-up value.
+
+    Kept as they are: booleans, null, small counts (0 to 999), the ``type`` words and the
+    ``status.status`` words. Every other string is replaced as well (default-replace), so a
+    real list, folder, tag or custom-field label never reaches a file."""
+
+    def __init__(self):
+        self.ids = {}
+        self.kinds = {}
+        self.texts = {}
+        self.times = {}
+
+    def made_up_id(self, real, kind, numeric):
+        key = (kind, str(real))
+        if key not in self.ids:
+            self.kinds[kind] = self.kinds.get(kind, 0) + 1
+            n = self.kinds[kind]
+            if kind == "uuid":
+                self.ids[key] = f"00000000-0000-4000-8000-{n:012d}"
+            elif numeric or kind == "user":
+                self.ids[key] = str(9000000 + n)
+            else:
+                self.ids[key] = f"{kind}{n:04d}"
+        value = self.ids[key]
+        return int(value) if numeric and isinstance(real, int) else value
+
+    def text(self, real, label):
+        if real not in self.texts:
+            self.texts[real] = f"Example {label} {len(self.texts) + 1}"
+        return self.texts[real]
+
+    def timestamp(self, real):
+        if real not in self.times:
+            self.times[real] = _TIME_BASE + (len(self.times) + 1) * 60_000
+        stamp = self.times[real]
+        return stamp if isinstance(real, int) else str(stamp)
+
+    @staticmethod
+    def id_kind(path):
+        key = path[-1]
+        if key in _REFERENCE_KEYS:
+            return _REFERENCE_KEYS[key]
+        if key.endswith("_id") and key[:-3] in _KIND_BY_PARENT:
+            return _KIND_BY_PARENT[key[:-3]]
+        for ancestor in reversed(path[:-1]):
+            if ancestor in _KIND_BY_PARENT:
+                return _KIND_BY_PARENT[ancestor]
+        return "task"
+
+    def key(self, key):
+        text = str(key)
+        if _UUID.match(text):
+            return self.made_up_id(text, "uuid", False)
+        if text.isdigit() and len(text) >= 6:
+            return self.made_up_id(text, "key", False)
+        return key
+
+    def scrub(self, value, path=()):
+        if isinstance(value, dict):
+            return {
+                self.key(k): self.scrub(v, (*path, str(k))) for k, v in value.items()
+            }
+        if isinstance(value, list):
+            return [self.scrub(item, path) for item in value]
+        if value is None or isinstance(value, bool):
+            return value
+        key = path[-1] if path else ""
+        if value == "":
+            return value
+        if (
+            key.startswith("date")
+            or key.endswith("_date")
+            or key in {"updated", "created", "timestamp"}
+        ):
+            return self.timestamp(value)
+        if isinstance(value, str) and _UUID.match(value):
+            return self.made_up_id(value, "uuid", False)
+        if key == "id" or key.endswith("_id") or key in _REFERENCE_KEYS:
+            kind = self.id_kind(path)
+            numeric = isinstance(value, int) or kind == "user"
+            return self.made_up_id(value, kind, numeric)
+        if isinstance(value, (int, float)):
+            return value if isinstance(value, int) and 0 <= value < 1000 else 0
+        if key == "type":
+            return value
+        if key == "status" and len(path) >= 2 and path[-2] in ("status", "statuses"):
+            return value
+        if _EMAIL.match(value):
+            return (
+                f"user{self.text(value, 'mail').rsplit(' ', 1)[1].zfill(4)}@example.com"
+            )
+        if value.startswith(("http://", "https://")):
+            return f"https://example.com/{self.text(value, 'url').rsplit(' ', 1)[1]}"
+        label = key if key in _NAME_KEYS else "text"
+        return self.text(value, label)
+
+
+# --- the team file -----------------------------------------------------------------------
+
+
+class _Stop(Exception):
+    def __init__(self, code, **fields):
+        super().__init__(code)
+        self.code = code
+        self.fields = fields
+
+
+def _walk_token_shaped(value, where="$"):
+    """Yield the key path of every string value that starts with ``pk_`` (never the value)."""
+    if isinstance(value, dict):
+        for key, item in value.items():
+            yield from _walk_token_shaped(item, f"{where}.{key}")
+    elif isinstance(value, list):
+        for index, item in enumerate(value):
+            yield from _walk_token_shaped(item, f"{where}[{index}]")
+    elif isinstance(value, str) and value.strip().startswith("pk_"):
+        yield where
+
+
+def read_config(path):
+    """The few keys the read probe needs from the team file; raises ``_Stop`` otherwise.
+
+    A small private reader: the full team-file loader belongs to a later increment."""
+    path = Path(path)
+    try:
+        info = path.stat()
+    except FileNotFoundError:
+        raise _Stop("E-CLK-CONFIG-MISSING") from None
+    except OSError:
+        raise _Stop("E-CLK-CONFIG-INVALID", key="$") from None
+    if not stat.S_ISREG(info.st_mode) or info.st_size > CONFIG_LIMIT_BYTES:
+        raise _Stop("E-CLK-CONFIG-INVALID", key="$")
+    try:
+        data = json.loads(path.read_bytes().decode("utf-8"))
+    except (OSError, UnicodeDecodeError, ValueError, RecursionError):
+        # RecursionError: a file under 64 KB can still nest deeper than the parser allows
+        raise _Stop("E-CLK-CONFIG-INVALID", key="$") from None
+    if not isinstance(data, dict):
+        raise _Stop("E-CLK-CONFIG-INVALID", key="$")
+    try:
+        token_shaped = next(_walk_token_shaped(data), None)
+    except RecursionError:
+        raise _Stop("E-CLK-CONFIG-INVALID", key="$") from None
+    if token_shaped is not None:
+        raise _Stop("E-CLK-CONFIG-INVALID", key=token_shaped)
+    config = {}
+    for key in ("workspace_id", "list_id"):
+        if not isinstance(data.get(key), str) or not _ID.match(data[key]):
+            raise _Stop("E-CLK-CONFIG-INVALID", key=key)
+        config[key] = data[key]
+    if "department" in data:
+        department = data["department"]
+        if not isinstance(department, dict) or not isinstance(
+            department.get("field_id"), str
+        ):
+            raise _Stop("E-CLK-CONFIG-INVALID", key="department.field_id")
+        option = department.get("option_id")
+        if option is not None and not isinstance(option, str):
+            raise _Stop("E-CLK-CONFIG-INVALID", key="department.option_id")
+        config["department"] = {"field_id": department["field_id"], "option_id": option}
+    if "status_closed" in data:
+        word = data["status_closed"]
+        if not isinstance(word, str) or not word.strip() or len(word) > 100:
+            raise _Stop("E-CLK-CONFIG-INVALID", key="status_closed")
+        config["status_closed"] = word
+    return config
+
+
+# --- the reads ---------------------------------------------------------------------------
+
+
+def _api():
+    """Import ``lib.clickup_api`` with this file's folder first on ``sys.path``, so the
+    script runs from any working directory (and under ``python -I``)."""
+    here = str(Path(__file__).resolve().parent)
+    if sys.path[:1] != [here]:
+        sys.path.insert(0, here)
+    from lib import clickup_api
+
+    return clickup_api
+
+
+def _gh_read(runner, owner, repo, number):
+    """One ``gh api`` read of an issue; argv is exactly three words. None on any failure."""
+    argv = ["gh", "api", f"repos/{owner}/{repo}/issues/{number}"]
+    try:
+        done = runner(
+            argv,
+            capture_output=True,
+            text=True,
+            timeout=GH_TIMEOUT_SECONDS,
+            shell=False,
+            check=False,
+        )
+        if done.returncode != 0:
+            return None
+        data = json.loads(done.stdout)
+    except (OSError, subprocess.SubprocessError, ValueError, AttributeError):
+        return None
+    return data if isinstance(data, dict) else None
+
+
+def _stop_for(api, error, step):
+    if error.reason == "auth":
+        return _Stop("E-CLK-AUTH", step=step)
+    if error.reason == "rate_limited":
+        return _Stop("E-CLK-RATE-LIMITED", step=step)
+    return _Stop("E-CLK-READ", step=step, reason=error.reason)
+
+
+def run_reads(args, config, client, api, runner):
+    """Make every read; return ``(raw answers, facts)``. Raises ``_Stop`` on a failed read."""
+    raw = {}
+    facts = {"schema": "iteration-clickup-probe-read/1", "skipped": {}}
+
+    def read(step, call, *call_args, **kwargs):
+        try:
+            return call(*call_args, **kwargs)
+        except api.ClickUpError as error:
+            raise _stop_for(api, error, step) from None
+
+    raw["user"] = read("user", client.get_user)
+    facts["token_user_read"] = True
+
+    listing = read("list", client.get_list, config["list_id"])
+    raw["list"] = listing
+    statuses = listing.get("statuses") or []
+    words = [s.get("status") for s in statuses if isinstance(s, dict)]
+    facts["list"] = {
+        "status_count": len(words),
+        "status_types": sorted(
+            {s.get("type") for s in statuses if isinstance(s, dict) and s.get("type")}
+        ),
+        "status_closed_is_a_status": (
+            config["status_closed"] in words
+            if "status_closed" in config
+            else "not_tested"
+        ),
+    }
+
+    if args.parent_task:
+        parent = read("parent_task", client.get_task, args.parent_task, subtasks=True)
+        raw["parent-task"] = parent
+        listed = {
+            str(s.get("id"))
+            for s in parent.get("subtasks") or []
+            if isinstance(s, dict)
+        }
+        named = [args.closed_subtask, args.archived_subtask]
+        if all(named):
+            facts["include_subtasks_lists_closed_and_archived_subtasks"] = all(
+                task_id in listed for task_id in named
+            )
+        else:
+            facts["include_subtasks_lists_closed_and_archived_subtasks"] = "not_tested"
+        field = (config.get("department") or {}).get("field_id")
+        if field is None:
+            facts["department_read_back"] = "not_tested"
+        else:
+            entries = [
+                f
+                for f in parent.get("custom_fields") or []
+                if isinstance(f, dict) and f.get("id") == field
+            ]
+            option = config["department"].get("option_id")
+            facts["department_read_back"] = {
+                "present": bool(entries),
+                "matches_option": (
+                    str(entries[0].get("value")) == option
+                    if entries and option is not None
+                    else "not_tested"
+                ),
+            }
+    else:
+        facts["include_subtasks_lists_closed_and_archived_subtasks"] = "not_tested"
+        facts["department_read_back"] = "not_tested"
+        facts["skipped"]["parent_task"] = "not named by the owner"
+
+    for label, task_id in (
+        ("missing", args.missing_task),
+        ("hidden", args.hidden_task),
+    ):
+        if not task_id:
+            facts[f"{label}_task_answer"] = "not_tested"
+            facts["skipped"][f"{label}_task"] = "not named by the owner"
+            continue
+        try:
+            client.get_task(task_id)
+            answer = "found"
+        except api.ClickUpError as error:
+            # only the two answer words of the table are answers; any other reason
+            # (a 5xx, a lost connection, a rate limit, an auth refusal) is a failed read
+            if error.reason not in ("not_found", "inaccessible"):
+                raise _stop_for(api, error, f"{label}_task") from None
+            answer = error.reason
+        facts[f"{label}_task_answer"] = answer
+        raw[f"task-{label}"] = {"answer": answer}
+
+    issues = []
+    for number, text in enumerate(args.gh_issue, start=1):
+        match = _GH_ISSUE.match(text)
+        data = _gh_read(runner, match["owner"], match["repo"], match["number"])
+        if data is None:
+            issues.append({"read": "failed"})
+            continue
+        reason = data.get("state_reason")
+        repository = str(data.get("repository_url") or "")
+        raw[f"github-issue-{number}"] = {
+            "state": data.get("state")
+            if data.get("state") in _STATE_WORDS
+            else "other",
+            "state_reason": reason if reason in _STATE_REASONS else None,
+            "repository_url": repository,
+            "assignees": [
+                {"id": (a or {}).get("id")}
+                for a in data.get("assignees") or []
+                if isinstance(a, dict)
+            ],
+        }
+        issues.append(
+            {
+                "read": "ok",
+                "state": raw[f"github-issue-{number}"]["state"],
+                "state_reason": raw[f"github-issue-{number}"]["state_reason"],
+                "assignee_count": len(data.get("assignees") or []),
+                "in_the_named_repository": repository.endswith(
+                    f"/repos/{match['owner']}/{match['repo']}"
+                ),
+            }
+        )
+    facts["github_issues"] = issues
+    if not args.gh_issue:
+        facts["skipped"]["github_issues"] = "none named by the owner"
+    return raw, facts
+
+
+# --- the verb ----------------------------------------------------------------------------
+
+
+def build_parser():
+    parser = argparse.ArgumentParser(
+        prog="iterclick.py",
+        description="Driver of the iteration ClickUp skill (C-0 read half: probe).",
+        allow_abbrev=False,
+    )
+    verbs = parser.add_subparsers(dest="verb", required=True)
+    probe = verbs.add_parser(
+        "probe",
+        help="read from ClickUp and GitHub; write only scrubbed fixtures",
+        allow_abbrev=False,
+    )
+    probe.add_argument("--config", required=True, help="the team file (JSON)")
+    probe.add_argument(
+        "--out", required=True, help="a new or empty folder for the fixtures"
+    )
+    probe.add_argument(
+        "--parent-task", help="a parent task with a closed and an archived subtask"
+    )
+    probe.add_argument("--closed-subtask", help="its closed subtask")
+    probe.add_argument("--archived-subtask", help="its archived subtask")
+    probe.add_argument("--missing-task", help="a task id that does not exist")
+    probe.add_argument("--hidden-task", help="a task id the token cannot see")
+    probe.add_argument(
+        "--gh-issue",
+        action="append",
+        default=[],
+        metavar="OWNER/REPO#NUMBER",
+        help="a GitHub issue to read (repeatable)",
+    )
+    return parser
+
+
+def _line(status, **fields):
+    parts = ["ITERCLICK", "probe", status]
+    parts += [f"{key}={value}" for key, value in fields.items()]
+    return " ".join(parts)
+
+
+def _check_arguments(args):
+    for name in (
+        "parent_task",
+        "closed_subtask",
+        "archived_subtask",
+        "missing_task",
+        "hidden_task",
+    ):
+        value = getattr(args, name)
+        if value is not None and not _ID.match(value):
+            raise _Stop("E-CLK-CONFIG-INVALID", key=f"--{name.replace('_', '-')}")
+    if args.closed_subtask and args.closed_subtask == args.archived_subtask:
+        # one id cannot be both the closed and the archived subtask
+        raise _Stop("E-CLK-CONFIG-INVALID", key="--archived-subtask")
+    for text in args.gh_issue:
+        match = _GH_ISSUE.match(text)
+        if not match or {match["owner"], match["repo"]} & {".", ".."}:
+            raise _Stop("E-CLK-CONFIG-INVALID", key="--gh-issue")
+
+
+def _prepare_out(out):
+    out = Path(out)
+    if out.exists() and (not out.is_dir() or any(out.iterdir())):
+        raise _Stop("E-CLK-CONFIG-INVALID", key="--out", reason="not_empty")
+    return out
+
+
+def _write(out, raw, facts, api):
+    scrubber = _Scrubber()
+    files = {
+        f"recorded/{name}.json": scrubber.scrub(body) for name, body in raw.items()
+    }
+    files["probe-read-facts.json"] = facts
+    texts = {
+        name: json.dumps(body, indent=2, sort_keys=True) + "\n"
+        for name, body in files.items()
+    }
+    for text in texts.values():
+        if "pk_" in text or api.holds_token(text):
+            raise _Stop("E-CLK-READ", reason="unsafe_output")
+    (out / "recorded").mkdir(parents=True, exist_ok=True)
+    for name, text in texts.items():
+        (out / name).write_text(text, encoding="utf-8")
+    return len(files)
+
+
+def probe(args, transport=None, runner=None):
+    """Run the read probe; return the exit code after printing one line."""
+    api = _api()
+    try:
+        _check_arguments(args)
+        config = read_config(args.config)
+        if not api.token_present():
+            raise _Stop("E-CLK-NO-TOKEN")
+        out = _prepare_out(args.out)
+        client = api.Client(**({"transport": transport} if transport else {}))
+        raw, facts = run_reads(args, config, client, api, runner or subprocess.run)
+        count = _write(out, raw, facts, api)
+    except _Stop as stop:
+        fields = {"code": stop.code, **stop.fields}
+        print(_line("stop", **fields))
+        return EXIT[stop.code] if stop.code in EXIT else 2
+    except (
+        Exception
+    ):  # never a traceback, and nothing the exception holds, on the output
+        print(_line("stop", code="E-CLK-READ", reason="unexpected"))
+        return 3
+    print(
+        _line(
+            "ok",
+            recorded=count,
+            subtask_fact=str(
+                facts["include_subtasks_lists_closed_and_archived_subtasks"]
+            ).lower(),
+        )
+    )
+    return 0
+
+
+def main(argv=None, transport=None, runner=None):
+    parser = build_parser()
+    try:
+        args = parser.parse_args(argv)
+    except SystemExit as exit_:
+        return int(exit_.code or 0)
+    return probe(args, transport=transport, runner=runner)
+
+
+if __name__ == "__main__":
+    sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
index 893dd65d7..3a8de4e19 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
@@ -62,6 +62,13 @@ def env_without_token():
     return {k: v for k, v in os.environ.items() if k != TOKEN_VARIABLE}
 
 
+def holds_token(text):
+    """True when ``text`` holds the token's value (a check before a file is written);
+    like ``token_present`` it never returns the value."""
+    token = (os.environ.get(TOKEN_VARIABLE) or "").strip()
+    return bool(token) and token in text
+
+
 def load_surface(path=None):
     """The rows of ``data/api-surface.json`` (each has at least ``method`` and ``path``)."""
     return json.loads(Path(path or _SURFACE_FILE).read_text(encoding="utf-8"))["rows"]
diff --git a/tests/skills/iteration_clickup/fixtures/config/team-example.json b/tests/skills/iteration_clickup/fixtures/config/team-example.json
new file mode 100644
index 000000000..f66fa0679
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/config/team-example.json
@@ -0,0 +1,35 @@
+{
+  "schema": "iteration-clickup/1",
+  "team_slug": "sample",
+  "item_prefix": "Sample",
+  "workspace_id": "team0001",
+  "folder_id": "folder0001",
+  "list_id": "list0001",
+  "department": {
+    "field_id": "00000000-0000-4000-8000-000000000001",
+    "option_id": "00000000-0000-4000-8000-000000000002",
+    "name": "Engineering"
+  },
+  "priority": 2,
+  "status_open": "to do",
+  "status_closed": "complete",
+  "tags": {"common": ["internal"], "feature": "story", "task": "subtask"},
+  "due_local_time": "17:00",
+  "approver": "kim",
+  "writer": "kim",
+  "people": {
+    "kim": {"clickup_user_id": 9000001, "aliases": ["kim-sample"]},
+    "lou": {"clickup_user_id": 9000002, "aliases": ["lou-sample"]}
+  },
+  "state_root": "/srv/example/clickup-state/sample",
+  "max_pages": 20,
+  "min_interval_seconds": 1.0,
+  "writes": {
+    "create": true,
+    "update": true,
+    "reassign": false,
+    "close": true,
+    "comment": true,
+    "move": false
+  }
+}
diff --git a/tests/skills/iteration_clickup/test_probe_read.py b/tests/skills/iteration_clickup/test_probe_read.py
new file mode 100644
index 000000000..2fc1f8420
--- /dev/null
+++ b/tests/skills/iteration_clickup/test_probe_read.py
@@ -0,0 +1,779 @@
+"""The read half of the ``probe`` verb of ``scripts/iterclick.py`` (design sections 14, 18).
+
+Every case runs on the fake ClickUp transport, a fake ``gh`` runner and made-up
+fixtures: the probe is never run live here. Each refusal sits beside a passing case.
+"""
+
+import json
+import subprocess
+import sys
+
+import pytest
+
+from . import idrules
+from .fake_clickup import (
+    PASS,
+    TIMEOUT,
+    FakeClickUp,
+    Response,
+    Sequence,
+    http,
+    load_fixture,
+)
+from .loader import FIXTURES, SKILL, load_api, load_iterclick
+
+api = load_api()
+iterclick = load_iterclick()
+
+CONFIG = FIXTURES / "config" / "team-example.json"
+TOKEN = "sentinel-made-up-token"
+PARENT = load_fixture("task-with-subtasks.json")
+READ_ARGS = [
+    "--parent-task",
+    "parent0001",
+    "--closed-subtask",
+    "sub0001",
+    "--archived-subtask",
+    "sub0002",
+    "--missing-task",
+    "gone0001",
+    "--hidden-task",
+    "hidden0001",
+]
+FACT = "include_subtasks_lists_closed_and_archived_subtasks"
+
+
+def task_route(parent):
+    def answer(request):
+        task_id = request["path"].rsplit("/", 1)[1]
+        if task_id == "parent0001":
+            return parent
+        if task_id == "hidden0001":
+            return Response({"err": "hidden"}, 403)
+        return Response({"err": "gone"}, 404)
+
+    return answer
+
+
+def make_fake(parent=PARENT, **kwargs):
+    return FakeClickUp(
+        routes={
+            ("GET", "/list/{list_id}"): "list.json",
+            ("GET", "/task/{task_id}"): task_route(parent),
+        },
+        **kwargs,
+    )
+
+
+class FakeGh:
+    """A ``subprocess.run`` stand-in that records each argv and its keyword arguments."""
+
+    def __init__(self, answers=None, returncode=0):
+        self.answers = answers or {}
+        self.returncode = returncode
+        self.calls = []
+
+    def __call__(self, argv, **kwargs):
+        self.calls.append((list(argv), kwargs))
+        body = self.answers.get(argv[-1], {})
+        return subprocess.CompletedProcess(
+            argv, self.returncode, stdout=json.dumps(body), stderr=""
+        )
+
+
+@pytest.fixture
+def token(monkeypatch):
+    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)
+
+
+def run(capsys, out, *extra, fake=None, gh=None, config=CONFIG):
+    """Run ``iterclick.main``; return ``(exit code, stdout lines, stderr)``."""
+    argv = ["probe", "--config", str(config), "--out", str(out), *extra]
+    code = iterclick.main(argv, transport=fake or make_fake(), runner=gh or FakeGh())
+    captured = capsys.readouterr()
+    return code, captured.out.strip().splitlines(), captured.err
+
+
+def facts_of(out):
+    return json.loads((out / "probe-read-facts.json").read_text(encoding="utf-8"))
+
+
+def everything_written(out):
+    return {
+        p.relative_to(out).as_posix(): p.read_text(encoding="utf-8")
+        for p in sorted(out.rglob("*"))
+        if p.is_file()
+    }
+
+
+# --- the happy path ------------------------------------------------------------------------
+
+
+def test_the_happy_path_writes_scrubbed_fixtures_and_the_facts(token, capsys, tmp_path):
+    out = tmp_path / "out"
+    fake = make_fake()
+    code, lines, err = run(capsys, out, *READ_ARGS, fake=fake)
+    assert code == 0 and err == ""
+    assert lines == ["ITERCLICK probe ok recorded=6 subtask_fact=true"]
+    assert sorted(everything_written(out)) == [
+        "probe-read-facts.json",
+        "recorded/list.json",
+        "recorded/parent-task.json",
+        "recorded/task-hidden.json",
+        "recorded/task-missing.json",
+        "recorded/user.json",
+    ]
+    facts = facts_of(out)
+    assert facts[FACT] is True
+    assert facts["list"]["status_closed_is_a_status"] is True
+    assert facts["department_read_back"] == {"present": True, "matches_option": True}
+    assert facts["missing_task_answer"] == "not_found"
+    assert facts["hidden_task_answer"] == "inaccessible"
+
+
+def test_the_probe_makes_only_get_requests(token, capsys, tmp_path):
+    fake = make_fake()
+    run(capsys, tmp_path / "out", *READ_ARGS, fake=fake)
+    assert fake.requests and {r["method"] for r in fake.requests} == {"GET"}
+    assert fake.writes() == []
+    assert all(r["has_auth"] for r in fake.requests)
+
+
+def test_an_existing_empty_out_folder_is_accepted(token, capsys, tmp_path):
+    out = tmp_path / "out"
+    out.mkdir()
+    assert run(capsys, out)[0] == 0
+
+
+# --- the subtask fact ------------------------------------------------------------------------
+
+
+def test_a_parent_that_lists_both_subtasks_gives_true_and_one_that_lacks_one_false(
+    token, capsys, tmp_path
+):
+    assert facts_after(capsys, tmp_path / "a", READ_ARGS)[FACT] is True
+    lacking = dict(
+        PARENT, subtasks=[s for s in PARENT["subtasks"] if s["id"] != "sub0002"]
+    )
+    assert facts_after(capsys, tmp_path / "b", READ_ARGS, parent=lacking)[FACT] is False
+    no_subtasks = {k: v for k, v in PARENT.items() if k != "subtasks"}
+    assert (
+        facts_after(capsys, tmp_path / "c", READ_ARGS, parent=no_subtasks)[FACT]
+        is False
+    )
+
+
+def facts_after(capsys, out, extra, parent=PARENT):
+    code, lines, _ = run(capsys, out, *extra, fake=make_fake(parent))
+    assert code == 0 and lines[0].startswith("ITERCLICK probe ok")
+    return facts_of(out)
+
+
+@pytest.mark.parametrize(
+    "extra",
+    [
+        [],  # no parent task named
+        ["--parent-task", "parent0001"],  # a parent, but no subtask id named
+        [
+            "--parent-task",
+            "parent0001",
+            "--closed-subtask",
+            "sub0001",
+        ],  # only one of two
+        ["--parent-task", "parent0001", "--archived-subtask", "sub0002"],
+    ],
+)
+def test_fewer_than_both_subtask_ids_named_is_not_tested(
+    token, capsys, tmp_path, extra
+):
+    assert facts_after(capsys, tmp_path / "out", extra)[FACT] == "not_tested"
+    # the passing case beside it: both named and both listed is true
+    assert facts_after(capsys, tmp_path / "ok", READ_ARGS)[FACT] is True
+
+
+def test_the_same_id_as_the_closed_and_the_archived_subtask_is_refused(
+    token, capsys, tmp_path
+):
+    fake = make_fake()
+    args = ["--parent-task", "parent0001", "--closed-subtask", "sub0001"]
+    code, lines, _ = run(
+        capsys, tmp_path / "out", *args, "--archived-subtask", "sub0001", fake=fake
+    )
+    assert code == 2 and "code=E-CLK-CONFIG-INVALID" in lines[0]
+    assert fake.requests == [] and not (tmp_path / "out").exists()
+
+
+def test_what_the_owner_did_not_name_is_recorded_as_skipped(token, capsys, tmp_path):
+    out = tmp_path / "out"
+    run(capsys, out)
+    facts = facts_of(out)
+    assert set(facts["skipped"]) == {
+        "parent_task",
+        "missing_task",
+        "hidden_task",
+        "github_issues",
+    }
+    assert facts["missing_task_answer"] == "not_tested"
+    assert facts["department_read_back"] == "not_tested"
+
+
+def test_status_closed_that_the_list_lacks_is_recorded_false(token, capsys, tmp_path):
+    config = tmp_path / "team.json"
+    data = json.loads(CONFIG.read_text())
+    data["status_closed"] = "Closed"
+    config.write_text(json.dumps(data))
+    out = tmp_path / "out"
+    assert run(capsys, out, config=config)[0] == 0
+    assert facts_of(out)["list"]["status_closed_is_a_status"] is False
+
+
+# --- the team file, the token and the other stops --------------------------------------------
+
+
+def stop_case(capsys, tmp_path, *extra, config=CONFIG, fake=None, gh=None):
+    out = tmp_path / "out"
+    fake = fake or make_fake()
+    code, lines, err = run(capsys, out, *extra, config=config, fake=fake, gh=gh)
+    assert len(lines) == 1 and lines[0].startswith("ITERCLICK probe stop ")
+    assert not out.exists()  # nothing written
+    return code, lines[0], fake
+
+
+def test_a_missing_team_file_stops_before_any_request(token, capsys, tmp_path):
+    code, line, fake = stop_case(capsys, tmp_path, config=tmp_path / "nope.json")
+    assert (code, "code=E-CLK-CONFIG-MISSING" in line) == (2, True)
+    assert fake.requests == []
+
+
+@pytest.mark.parametrize(
+    "text, key",
+    [
+        ("{not json", "key=$"),
+        ("[]", "key=$"),
+        ('{"workspace_id": "team0001"}', "key=list_id"),
+        ('{"list_id": "list0001"}', "key=workspace_id"),
+        ('{"workspace_id": 5, "list_id": "list0001"}', "key=workspace_id"),
+        ('{"workspace_id": "a b", "list_id": "list0001"}', "key=workspace_id"),
+        (
+            '{"workspace_id": "team0001", "list_id": "list0001", "department": {"x": 1}}',
+            "key=department.field_id",
+        ),
+        (
+            '{"workspace_id": "team0001", "list_id": "list0001", "status_closed": ""}',
+            "key=status_closed",
+        ),
+    ],
+)
+def test_an_invalid_team_file_stops_naming_the_key_before_any_request(
+    token, capsys, tmp_path, text, key
+):
+    config = tmp_path / "team.json"
+    config.write_text(text)
+    code, line, fake = stop_case(capsys, tmp_path, config=config)
+    assert code == 2 and "code=E-CLK-CONFIG-INVALID" in line and key in line
+    assert fake.requests == []
+    assert (
+        run(capsys, tmp_path / "ok")[0] == 0
+    )  # the passing case: the fixture file works
+
+
+def test_a_token_shaped_value_in_the_team_file_is_refused_and_never_echoed(
+    token, capsys, tmp_path
+):
+    secret = "pk_000000_NOTAREALTOKENVALUE"
+    config = tmp_path / "team.json"
+    data = json.loads(CONFIG.read_text())
+    data["department"]["name"] = secret
+    config.write_text(json.dumps(data))
+    code, line, fake = stop_case(capsys, tmp_path, config=config)
+    assert code == 2 and "code=E-CLK-CONFIG-INVALID" in line
+    assert "key=$.department.name" in line and secret not in line
+    assert fake.requests == []
+
+
+def test_a_team_file_over_64_kb_or_that_is_a_folder_is_invalid(token, capsys, tmp_path):
+    big = tmp_path / "big.json"
+    big.write_text(
+        '{"workspace_id": "team0001", "list_id": "list0001", "pad": "%s"}'
+        % ("x" * 70000)
+    )
+    assert stop_case(capsys, tmp_path, config=big)[0] == 2
+    assert (
+        stop_case(capsys, tmp_path, config=tmp_path)[0] == 2
+    )  # a folder is not a regular file
+
+
+def test_an_unset_or_empty_token_stops_before_any_request_and_writes_nothing(
+    capsys, tmp_path, monkeypatch
+):
+    code, line, fake = stop_case(capsys, tmp_path)
+    assert (code, "code=E-CLK-NO-TOKEN" in line) == (2, True)
+    assert fake.requests == []
+    monkeypatch.setenv("CLICKUP_API_TOKEN", "  ")
+    assert stop_case(capsys, tmp_path)[0] == 2
+
+
+def test_a_401_stops_with_the_auth_code_and_a_failed_read_with_the_read_code(
+    token, capsys, tmp_path
+):
+    code, line, _ = stop_case(capsys, tmp_path, fake=make_fake(forced=[http(401)]))
+    assert (code, "code=E-CLK-AUTH" in line) == (4, True)
+    code, line, _ = stop_case(capsys, tmp_path, fake=make_fake(forced=[http(500)]))
+    assert (code, "code=E-CLK-READ" in line) == (3, True)
+    code, line, _ = stop_case(
+        capsys, tmp_path, fake=make_fake(forced=[http(429, **{"Retry-After": "100"})])
+    )
+    assert (code, "code=E-CLK-RATE-LIMITED" in line) == (3, True)
+    assert run(capsys, tmp_path / "ok")[0] == 0  # the passing case beside them
+
+
+def test_a_401_on_a_task_read_is_inaccessible_when_the_user_read_works_else_a_stop(
+    token, capsys, tmp_path
+):
+    # the token works (the user read answers), so one task refused to it is an answer
+    fake = make_fake()
+    fake.routes[("GET", "/task/{task_id}")] = lambda request: Response({}, 401)
+    out = tmp_path / "answer"
+    assert run(capsys, out, "--hidden-task", "hidden0001", fake=fake)[0] == 0
+    assert facts_of(out)["hidden_task_answer"] == "inaccessible"
+    # the user read fails the second time too: the token itself is refused, a stop
+    fake = make_fake()
+    fake.routes[("GET", "/task/{task_id}")] = lambda request: Response({}, 401)
+    fake.routes[("GET", "/user")] = Sequence(
+        [load_fixture("user.json"), Response({}, 401)]
+    )
+    code, line, _ = stop_case(
+        capsys, tmp_path, "--hidden-task", "hidden0001", fake=fake
+    )
+    assert code == 4 and "code=E-CLK-AUTH" in line
+
+
+@pytest.mark.parametrize(
+    "extra",
+    [
+        ["--scratch-list", "list0001"],
+        ["--cleanup"],
+        ["--source", "words"],
+        ["--by", "someone"],
+        ["--channel", "chat"],
+        ["--relayed-by", "someone"],
+        ["--at", "now"],
+    ],
+)
+def test_the_write_half_options_are_refused_with_a_usage_error(
+    token, capsys, tmp_path, extra
+):
+    fake = make_fake()
+    out = tmp_path / "out"
+    code, lines, err = run(capsys, out, *extra, fake=fake)
+    assert code == 2 and lines == [] and "unrecognized arguments" in err
+    assert fake.requests == [] and not out.exists()
+    assert run(capsys, out, fake=fake)[0] == 0  # the passing case: no write-half option
+
+
+def test_a_non_empty_out_folder_or_a_file_as_out_is_refused(token, capsys, tmp_path):
+    full = tmp_path / "full"
+    full.mkdir()
+    (full / "keep.txt").write_text("x")
+    fake = make_fake()
+    code, lines, _ = run(capsys, full, fake=fake)
+    assert code == 2 and "key=--out" in lines[0] and fake.requests == []
+    assert (full / "keep.txt").read_text() == "x" and [
+        p.name for p in full.iterdir()
+    ] == ["keep.txt"]
+    afile = tmp_path / "afile"
+    afile.write_text("x")
+    assert run(capsys, afile)[0] == 2
+
+
+@pytest.mark.parametrize(
+    "bad",
+    [
+        "owner/repo",
+        "owner/repo#",
+        "owner/repo#12x",
+        "../repo#5",
+        "owner/..#5",
+        "./repo#5",
+        "owner repo#5",
+        "owner/repo/extra#5",
+        "{owner}/{repo}#5",
+    ],
+)
+def test_a_bad_gh_issue_is_refused_before_anything_runs(token, capsys, tmp_path, bad):
+    fake, gh = make_fake(), FakeGh()
+    code, lines, _ = run(capsys, tmp_path / "out", "--gh-issue", bad, fake=fake, gh=gh)
+    assert code == 2 and "key=--gh-issue" in lines[0]
+    assert fake.requests == [] and gh.calls == []
+    # the passing case: a well-formed issue runs
+    run(capsys, tmp_path / "ok", "--gh-issue", "owner/repo#5", fake=fake, gh=gh)
+    assert len(gh.calls) == 1
+
+
+def test_a_bad_id_option_is_refused_before_any_request(token, capsys, tmp_path):
+    fake = make_fake()
+    code, lines, _ = run(capsys, tmp_path / "out", "--parent-task", "a/b", fake=fake)
+    assert code == 2 and "key=--parent-task" in lines[0] and fake.requests == []
+
+
+# --- the gh reads ----------------------------------------------------------------------------
+
+
+def test_each_gh_issue_is_read_with_exactly_three_words_and_no_shell(
+    token, capsys, tmp_path
+):
+    gh = FakeGh(
+        answers={
+            "repos/owner/repo/issues/5": {
+                "state": "closed",
+                "state_reason": "duplicate",
+                "repository_url": "https://api.github.com/repos/owner/repo",
+                "assignees": [{"id": 4242424, "login": "somebody"}],
+                "title": "Secret title",
+                "body": "Secret body",
+            },
+            "repos/owner/new/issues/6": {
+                "state": "closed",
+                "state_reason": "transferred",
+                "repository_url": "https://api.github.com/repos/other/place",
+                "assignees": [],
+            },
+        }
+    )
+    out = tmp_path / "out"
+    code, lines, _ = run(
+        capsys, out, "--gh-issue", "owner/repo#5", "--gh-issue", "owner/new#6", gh=gh
+    )
+    assert code == 0
+    assert [argv for argv, _ in gh.calls] == [
+        ["gh", "api", "repos/owner/repo/issues/5"],
+        ["gh", "api", "repos/owner/new/issues/6"],
+    ]
+    for _, kwargs in gh.calls:
+        assert kwargs["shell"] is False and kwargs["timeout"] == 30
+    issues = facts_of(out)["github_issues"]
+    assert issues[0] == {
+        "read": "ok",
+        "state": "closed",
+        "state_reason": "duplicate",
+        "assignee_count": 1,
+        "in_the_named_repository": True,
+    }
+    assert issues[1]["in_the_named_repository"] is False  # transferred away
+    written = "".join(everything_written(out).values())
+    for leaked in (
+        "Secret title",
+        "Secret body",
+        "somebody",
+        "4242424",
+        "api.github.com",
+    ):
+        assert leaked not in written
+
+
+def test_a_failed_gh_read_is_recorded_and_the_probe_goes_on(token, capsys, tmp_path):
+    out = tmp_path / "out"
+    code, lines, _ = run(
+        capsys, out, "--gh-issue", "owner/repo#5", gh=FakeGh(returncode=1)
+    )
+    assert code == 0 and lines[0].startswith("ITERCLICK probe ok")
+    assert facts_of(out)["github_issues"] == [{"read": "failed"}]
+
+
+# --- what reaches the files ------------------------------------------------------------------
+
+LEAKS = [
+    "86zq7secret",
+    "86zq7parent",
+    "86zq7sub1",
+    "Secret Roadmap",
+    "Confidential plan",
+    "Acme",
+    "Jane Roe",
+    "jane.roe",
+    "55555555",
+    "66666666",
+    "John Doe",
+    "launch-secret",
+    "5f2a9c1e",
+    "1700000012345",
+    "12345",
+    "Real List Label",
+    "Quarterly Folder",
+    "app.clickup.com/t/86zq7secret",
+]
+REAL_LOOKING_PARENT = {
+    "id": "86zq7secret",
+    "name": "Secret Roadmap Q3",
+    "markdown_description": "Confidential plan for Acme",
+    "url": "https://app.clickup.com/t/86zq7secret",
+    "status": {"status": "in review", "type": "custom"},
+    "creator": {
+        "id": 55555555,
+        "username": "Jane Roe",
+        "email": "jane.roe@acme.example",
+    },
+    "assignees": [{"id": 66666666, "username": "John Doe"}],
+    "date_closed": "1700000012345",
+    "orderindex": 5,
+    "points": 12345,
+    "custom_fields": [
+        {
+            "id": "5f2a9c1e-7b3d-4e8f-a1c2-9d0e8f7a6b5c",
+            "name": "Department",
+            "value": "Acme Platform",
+        }
+    ],
+    "tags": [{"name": "launch-secret"}],
+    "parent": "86zq7parent",
+    "subtasks": [
+        {"id": "86zq7sub1", "name": "Real List Label", "parent": "86zq7secret"}
+    ],
+}
+REAL_LOOKING_LIST = {
+    "id": "list7777777",
+    "name": "Real List Label",
+    "folder": {"id": "88888888", "name": "Quarterly Folder"},
+    "statuses": [{"id": "st1", "status": "to do", "type": "open", "orderindex": 0}],
+}
+
+
+def test_no_name_email_url_id_or_unlisted_label_of_the_input_reaches_a_file(
+    token, capsys, tmp_path
+):
+    fake = FakeClickUp(
+        routes={
+            ("GET", "/list/{list_id}"): REAL_LOOKING_LIST,
+            ("GET", "/task/{task_id}"): REAL_LOOKING_PARENT,
+        }
+    )
+    out = tmp_path / "out"
+    code, lines, err = run(capsys, out, "--parent-task", "parent0001", fake=fake)
+    assert code == 0, lines
+    files = everything_written(out)
+    written = "\n".join(files.values())
+    for leaked in LEAKS:
+        assert leaked not in written, leaked
+    # the words the scrub keeps are the status and type words only
+    parent = json.loads(files["recorded/parent-task.json"])
+    assert parent["status"] == {"status": "in review", "type": "custom"}
+    assert parent["orderindex"] == 5 and parent["points"] == 0
+    # every file the probe wrote passes the rule of the recorded fixtures
+    for name, text in files.items():
+        assert idrules.problems(json.loads(text)) == [], name
+
+
+def test_the_scrub_maps_one_real_id_to_one_made_up_id_everywhere():
+    scrubber = iterclick._Scrubber()
+    first = scrubber.scrub(REAL_LOOKING_PARENT)
+    assert first["subtasks"][0]["parent"] == first["id"]
+    assert first["creator"]["id"] == 9000001 and first["assignees"][0]["id"] == 9000002
+    again = scrubber.scrub({"id": "86zq7secret", "parent": "86zq7secret"})
+    assert again == {"id": first["id"], "parent": first["id"]}
+    assert first["custom_fields"][0]["id"] == "00000000-0000-4000-8000-000000000001"
+
+
+def test_the_scrub_replaces_every_string_it_was_not_told_to_keep():
+    scrubber = iterclick._Scrubber()
+    out = scrubber.scrub(
+        {
+            "label": "A Real Label",
+            "custom": {"anything": "else"},
+            "type": "drop_down",
+            "status": {"status": "to do", "type": "open"},
+            "flag": True,
+            "nothing": None,
+            "count": 7,
+            "big": 123456789,
+            "empty": "",
+        }
+    )
+    assert out["label"].startswith("Example text ")
+    assert out["custom"]["anything"].startswith("Example text ")
+    assert out["type"] == "drop_down"
+    assert out["status"] == {"status": "to do", "type": "open"}
+    assert (out["flag"], out["nothing"], out["count"], out["big"], out["empty"]) == (
+        True,
+        None,
+        7,
+        0,
+        "",
+    )
+
+
+def test_a_sentinel_token_appears_in_no_stdout_stderr_or_written_file(
+    token, capsys, tmp_path
+):
+    out = tmp_path / "out"
+    code, lines, err = run(capsys, out, *READ_ARGS)
+    assert code == 0
+    assert TOKEN not in "".join(lines) and TOKEN not in err
+    assert TOKEN not in "".join(everything_written(out).values())
+    code, lines, err = run(
+        capsys, tmp_path / "bad", *READ_ARGS, fake=make_fake(forced=[http(500)])
+    )
+    assert TOKEN not in "".join(lines) and TOKEN not in err
+
+
+def test_a_body_that_holds_the_token_or_pk_stops_the_probe_and_writes_nothing(
+    token, capsys, tmp_path
+):
+    for value in (TOKEN, "pk_000000_NOTREAL"):
+        # an input field the scrub keeps (a type word) that holds the value
+        listing = dict(
+            load_fixture("list.json"), statuses=[{"status": "to do", "type": value}]
+        )
+        fake = FakeClickUp(routes={("GET", "/list/{list_id}"): listing})
+        out = tmp_path / f"out-{len(value)}"
+        code, lines, _ = run(capsys, out, fake=fake)
+        assert (
+            code == 3 and "code=E-CLK-READ" in lines[0] and "unsafe_output" in lines[0]
+        )
+        assert not out.exists()
+        assert TOKEN not in lines[0]
+
+
+def test_an_unexpected_failure_prints_a_closed_line_and_no_traceback(
+    token, capsys, tmp_path
+):
+    def broken(req, timeout=None):
+        raise RuntimeError("boom " + TOKEN)
+
+    out = tmp_path / "out"
+    code = iterclick.main(
+        ["probe", "--config", str(CONFIG), "--out", str(out)],
+        transport=broken,
+        runner=FakeGh(),
+    )
+    captured = capsys.readouterr()
+    assert code == 3
+    assert (
+        captured.out.strip() == "ITERCLICK probe stop code=E-CLK-READ reason=unexpected"
+    )
+    assert TOKEN not in captured.out + captured.err and "Traceback" not in captured.err
+
+
+# --- the script as a program -----------------------------------------------------------------
+
+
+def test_the_script_runs_from_another_folder_under_isolated_mode(tmp_path):
+    script = SKILL / "scripts" / "iterclick.py"
+    env = (
+        api.env_without_token()
+    )  # the child gets no token: it stops before any request
+    out = tmp_path / "o"
+    done = subprocess.run(
+        [
+            sys.executable,
+            "-I",
+            str(script),
+            "probe",
+            "--config",
+            str(CONFIG),
+            "--out",
+            str(out),
+        ],
+        cwd=tmp_path,
+        env=env,
+        capture_output=True,
+        text=True,
+        timeout=60,
+    )
+    assert done.returncode == 2, done.stderr
+    assert done.stdout.startswith("ITERCLICK probe stop ")
+    assert "code=E-CLK-NO-TOKEN" in done.stdout and not out.exists()
+    assert done.stderr == ""
+
+
+def test_probe_help_names_the_read_options_and_none_of_the_write_half(tmp_path):
+    script = SKILL / "scripts" / "iterclick.py"
+    done = subprocess.run(
+        [sys.executable, "-I", str(script), "probe", "--help"],
+        cwd=tmp_path,
+        env=api.env_without_token(),
+        capture_output=True,
+        text=True,
+        timeout=60,
+    )
+    assert done.returncode == 0
+    for option in (
+        "--config",
+        "--out",
+        "--parent-task",
+        "--closed-subtask",
+        "--archived-subtask",
+        "--missing-task",
+        "--hidden-task",
+        "--gh-issue",
+    ):
+        assert option in done.stdout
+    for option in (
+        "--scratch-list",
+        "--cleanup",
+        "--source",
+        "--by",
+        "--channel",
+        "--relayed-by",
+        "--at",
+    ):
+        assert option not in done.stdout
+
+
+def test_the_script_names_neither_the_token_variable_nor_the_http_method_literal():
+    text = (SKILL / "scripts" / "iterclick.py").read_text(encoding="utf-8")
+    assert "CLICKUP_API_TOKEN" not in text
+    assert "DEL" + "ETE" not in text
+    assert "src/superclaude" not in text
+
+
+# --- faults the team-file reader and the two answer reads must not turn into answers -----------
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "[" * 30000,  # under 64 KB, nested deeper than the parser allows
+        '{"a":' * 450
+        + "1"
+        + "}" * 450,  # parses, but is deep for the token-shaped walk
+        '{"a":' * 4000 + "1" + "}" * 4000,
+    ],
+)
+def test_a_deeply_nested_team_file_is_invalid_not_an_unexpected_failure(
+    token, capsys, tmp_path, text
+):
+    config = tmp_path / "team.json"
+    config.write_text(text)
+    assert len(text) < 64 * 1024
+    code, line, fake = stop_case(capsys, tmp_path, config=config)
+    assert (
+        code == 2 and "code=E-CLK-CONFIG-INVALID" in line and "unexpected" not in line
+    )
+    assert fake.requests == []
+    assert (
+        run(capsys, tmp_path / "ok")[0] == 0
+    )  # the passing case: the fixture file works
+
+
+@pytest.mark.parametrize("label", ["missing", "hidden"])
+@pytest.mark.parametrize(
+    "failure, code_word, exit_code",
+    [
+        (http(500), "E-CLK-READ", 3),
+        (TIMEOUT, "E-CLK-READ", 3),
+        (http(429, **{"Retry-After": "100"}), "E-CLK-RATE-LIMITED", 3),
+    ],
+)
+def test_a_failed_read_of_the_missing_or_hidden_task_stops_the_probe(
+    token, capsys, tmp_path, label, failure, code_word, exit_code
+):
+    # the user read and the list read pass; the third request is the task read
+    fake = make_fake(forced=[PASS, PASS, failure])
+    code, line, _ = stop_case(
+        capsys, tmp_path, f"--{label}-task", "gone0001", fake=fake
+    )
+    assert code == exit_code and f"code={code_word}" in line
+    # the passing case beside it: a 404 is the answer for a task that does not exist
+    out = tmp_path / "answer"
+    assert run(capsys, out, f"--{label}-task", "gone0001")[0] == 0
+    assert facts_of(out)[f"{label}_task_answer"] == "not_found"

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
index 93f5e09f8..283becfab 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
@@ -226,12 +226,17 @@ def read_config(path):
         raise _Stop("E-CLK-CONFIG-INVALID", key="$")
     try:
         data = json.loads(path.read_bytes().decode("utf-8"))
-    except (OSError, UnicodeDecodeError, ValueError):
+    except (OSError, UnicodeDecodeError, ValueError, RecursionError):
+        # RecursionError: a file under 64 KB can still nest deeper than the parser allows
         raise _Stop("E-CLK-CONFIG-INVALID", key="$") from None
     if not isinstance(data, dict):
         raise _Stop("E-CLK-CONFIG-INVALID", key="$")
-    for where in _walk_token_shaped(data):
-        raise _Stop("E-CLK-CONFIG-INVALID", key=where)
+    try:
+        token_shaped = next(_walk_token_shaped(data), None)
+    except RecursionError:
+        raise _Stop("E-CLK-CONFIG-INVALID", key="$") from None
+    if token_shaped is not None:
+        raise _Stop("E-CLK-CONFIG-INVALID", key=token_shaped)
     config = {}
     for key in ("workspace_id", "list_id"):
         if not isinstance(data.get(key), str) or not _ID.match(data[key]):
@@ -377,7 +382,9 @@ def run_reads(args, config, client, api, runner):
             client.get_task(task_id)
             answer = "found"
         except api.ClickUpError as error:
-            if error.reason == "auth":
+            # only the two answer words of the table are answers; any other reason
+            # (a 5xx, a lost connection, a rate limit, an auth refusal) is a failed read
+            if error.reason not in ("not_found", "inaccessible"):
                 raise _stop_for(api, error, f"{label}_task") from None
             answer = error.reason
         facts[f"{label}_task_answer"] = answer
diff --git a/tests/skills/iteration_clickup/test_probe_read.py b/tests/skills/iteration_clickup/test_probe_read.py
index 0cd2c83e3..2fc1f8420 100644
--- a/tests/skills/iteration_clickup/test_probe_read.py
+++ b/tests/skills/iteration_clickup/test_probe_read.py
@@ -11,7 +11,15 @@ import sys
 import pytest
 
 from . import idrules
-from .fake_clickup import FakeClickUp, Response, Sequence, http, load_fixture
+from .fake_clickup import (
+    PASS,
+    TIMEOUT,
+    FakeClickUp,
+    Response,
+    Sequence,
+    http,
+    load_fixture,
+)
 from .loader import FIXTURES, SKILL, load_api, load_iterclick
 
 api = load_api()
@@ -716,3 +724,56 @@ def test_the_script_names_neither_the_token_variable_nor_the_http_method_literal
     assert "CLICKUP_API_TOKEN" not in text
     assert "DEL" + "ETE" not in text
     assert "src/superclaude" not in text
+
+
+# --- faults the team-file reader and the two answer reads must not turn into answers -----------
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "[" * 30000,  # under 64 KB, nested deeper than the parser allows
+        '{"a":' * 450
+        + "1"
+        + "}" * 450,  # parses, but is deep for the token-shaped walk
+        '{"a":' * 4000 + "1" + "}" * 4000,
+    ],
+)
+def test_a_deeply_nested_team_file_is_invalid_not_an_unexpected_failure(
+    token, capsys, tmp_path, text
+):
+    config = tmp_path / "team.json"
+    config.write_text(text)
+    assert len(text) < 64 * 1024
+    code, line, fake = stop_case(capsys, tmp_path, config=config)
+    assert (
+        code == 2 and "code=E-CLK-CONFIG-INVALID" in line and "unexpected" not in line
+    )
+    assert fake.requests == []
+    assert (
+        run(capsys, tmp_path / "ok")[0] == 0
+    )  # the passing case: the fixture file works
+
+
+@pytest.mark.parametrize("label", ["missing", "hidden"])
+@pytest.mark.parametrize(
+    "failure, code_word, exit_code",
+    [
+        (http(500), "E-CLK-READ", 3),
+        (TIMEOUT, "E-CLK-READ", 3),
+        (http(429, **{"Retry-After": "100"}), "E-CLK-RATE-LIMITED", 3),
+    ],
+)
+def test_a_failed_read_of_the_missing_or_hidden_task_stops_the_probe(
+    token, capsys, tmp_path, label, failure, code_word, exit_code
+):
+    # the user read and the list read pass; the third request is the task read
+    fake = make_fake(forced=[PASS, PASS, failure])
+    code, line, _ = stop_case(
+        capsys, tmp_path, f"--{label}-task", "gone0001", fake=fake
+    )
+    assert code == exit_code and f"code={code_word}" in line
+    # the passing case beside it: a 404 is the answer for a task that does not exist
+    out = tmp_path / "answer"
+    assert run(capsys, out, f"--{label}-task", "gone0001")[0] == 0
+    assert facts_of(out)[f"{label}_task_answer"] == "not_found"

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:228-229 anchor="any other fault `E-CLK-CONFIG-INVALID` naming the key path" chk=n,n,n,y family=config-reader-faults fix=also catch RecursionError around json.loads and around _walk_token_shaped and map it to E-CLK-CONFIG-INVALID key=$; add a test with deeply nested files first=A1 origin=new: a team file under 64 KB that is deeply nested JSON raises RecursionError, which is not in the caught tuple, so it falls to the catch-all and prints E-CLK-READ reason=unexpected with exit 3, not E-CLK-CONFIG-INVALID with exit 2.
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:376-384 anchor="a read failure gives `E-CLK-READ`" chk=n,n,n,y family=missing-hidden-answer fix=in the except of the missing and hidden task reads, accept only not_found and inaccessible as answers and send every other reason through _stop_for; add a test with a forced 500 on the missing-task read first=A1 origin=new: only auth stops the probe on those two reads; a 500, a network failure or a rate limit is stored as the answer (missing_task_answer=http_500) and the probe prints ok with exit 0.

Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:202:def _walk_token_shaped(value, where="$"):
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:206:            yield from _walk_token_shaped(item, f"{where}.{key}")
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:209:            yield from _walk_token_shaped(item, f"{where}[{index}]")
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:221:    except FileNotFoundError:
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:223:    except OSError:
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:228:        data = json.loads(path.read_bytes().decode("utf-8"))
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:229:    except (OSError, UnicodeDecodeError, ValueError, RecursionError):
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:230:        # RecursionError: a file under 64 KB can still nest deeper than the parser allows
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:235:        token_shaped = next(_walk_token_shaped(data), None)
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:236:    except RecursionError:
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:291:        data = json.loads(done.stdout)
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:292:    except (OSError, subprocess.SubprocessError, ValueError, AttributeError):
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:313:        except api.ClickUpError as error:
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:384:        except api.ClickUpError as error:
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:531:    except _Stop as stop:
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:535:    except (
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:556:    except SystemExit as exit_:
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:297:def _stop_for(api, error, step):
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:306:    """Make every read; return ``(raw answers, facts)``. Raises ``_Stop`` on a failed read."""
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:313:        except api.ClickUpError as error:
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:314:            raise _stop_for(api, error, step) from None
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:336:        parent = read("parent_task", client.get_task, args.parent_task, subtasks=True)
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:378:            facts[f"{label}_task_answer"] = "not_tested"
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:382:            client.get_task(task_id)
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:383:            answer = "found"
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:384:        except api.ClickUpError as error:
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:385:            # only the two answer words of the table are answers; any other reason
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:388:                raise _stop_for(api, error, f"{label}_task") from None
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:389:            answer = error.reason
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:390:        facts[f"{label}_task_answer"] = answer
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:391:        raw[f"task-{label}"] = {"answer": answer}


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
