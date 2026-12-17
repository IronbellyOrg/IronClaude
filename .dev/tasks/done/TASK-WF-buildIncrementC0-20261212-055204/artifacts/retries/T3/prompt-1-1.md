326c7b1e2328232ce3c539dd706921cd5e3afca8
Review one task for spec compliance.

Task brief: ## Task 3: Write `data/api-surface.json` and the static cases of `test_api_facts.py`

Depends on: Task 2

Create `src/superclaude/skills/sc-iteration-clickup-protocol/data/api-surface.json` with one row per API-call method of the client of Task 5 (the nine methods `get_user`, `get_members`, `get_list`, `list_tasks`, `get_task`, `create_task`, `update_task`, `get_comments`, `post_comment`; nine rows, no `DELETE` row), each with the keys `id` (the method name), `method`, `path` (template with `{name}` segments), `keys` (body or query keys), `write` (true or false), `status` (`verified` or `UNVERIFIED`), `evidence` (see the forms below; empty only while UNVERIFIED) and `verbs` (a list of the names of the verbs that use the call; the names come from design section 14, which the executor reads while writing the file; the rows the probe reads, `get_user`, `get_list` and `get_task`, list `probe`; a row that no verb the design names uses holds an empty list, only after the executor has checked that the design names none), plus an optional list `facts` of `{name, status, evidence}` for single facts inside one call (a fact may carry its own `verbs` list; when it has none the row's list applies). The paths are exactly: `GET /user`, `GET /team`, `GET /team/{team_id}/task`, `GET /list/{list_id}`, `GET /task/{task_id}`, `POST /list/{list_id}/task`, `PUT /task/{task_id}`, `GET /task/{task_id}/comment`, `POST /task/{task_id}/comment`. Reuse the facts section 14 already records; do not re-derive them. Verified from files today: `get_user` (`GET /user`, `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` line 176); `list_tasks` (`GET /team/{team_id}/task` with `page`, `subtasks`, `include_markdown_description`, `list_ids[]`, `clickup_claim.py` lines 185 to 190; `include_closed` and the `last_page` flag, work report script `clickup.py` lines 127 to 136 and 301 to 304); the task fields `creator`, `status.type`, `date_closed`, `parent`, `top_level_parent` (same script lines 100 and 101 and 230 to 262); `get_comments` (`GET /task/{task_id}/comment`, newest first, 25 per page, `start` and `start_id`, same script lines 139 to 151); `get_members` (`GET /team`, same script lines 118 to 124); `create_task` (`POST /list/{list_id}/task` with `name`, `markdown_description`, `status`, `priority`, `tags`, `due_date`, `assignees`, `custom_fields`, `parent`, answering `id`, `url`, `name`; the throwaway push script lines 17 to 24); `update_task` verified only for `assignees.add` (`clickup_claim.py` line 236), with the facts `status change`, `assignees.rem`, `name` and `markdown_description` UNVERIFIED. UNVERIFIED rows: `get_list` (statuses and their type), `get_task` (with `include_subtasks` and `include_markdown_description`) carrying the extra fact `include_subtasks_lists_closed_and_archived_subtasks` UNVERIFIED, and `post_comment` (`comment_text`).

The evidence forms are exactly four: `<repo path>:<line>` or `<repo path>:<line>-<line>` (checked to exist and to be within the file's line count), `installed:<path>:<line>` or `installed:<path>:<line>-<line>` (the work report script's installed copy and its IronFlow source named in the row; format only, because CI does not hold that skill), `fixture:<name>` (checked to exist under `fixtures/recorded/`), and `external:<path>:<line>-<line> read <date>` (for a file outside the repository and outside any install, such as the throwaway push script `/tmp/it4-clickup-push.py` lines 17 to 24, `read 2026-12-11`; format only, never path-checked). The `create_task` row uses the `external:` form.

Create `tests/skills/iteration_clickup/test_api_facts.py` with these static cases: every row has the keys above and a `status` of exactly `verified` or `UNVERIFIED`; every row has a `verbs` list of strings, and the rows `get_user`, `get_list` and `get_task` list `probe`; a row or fact marked verified names evidence in one of the four forms (with the checks named for each); the file has exactly nine rows, with the nine ids above and the nine paths above; no row has method `DELETE`; `get_list`, `get_task` and `post_comment` and the fact `include_subtasks_lists_closed_and_archived_subtasks` are `UNVERIFIED`; the scan of every file under `fixtures/recorded/` described in Task 2 (no value starting `pk_`, only made-up ids, at least eleven files, each listed in `index.json`). Task 5 adds the cases that need the client, and Task 6 adds the scan of the probe's own output.

Acceptance criteria:
- `data/api-surface.json` is valid JSON with nine rows, the evidence lines it cites for `clickup_claim.py` are real (the test reads the cited lines), and the four forms are the only ones it uses.
- `uv run pytest tests/skills/iteration_clickup/test_api_facts.py -v` (run under the `env -u` prefix of the Constraints) passes, and a copy of the file with one verified row's evidence blanked, and another with the `create_task` evidence written in no allowed form, each fails the evidence case, and a copy with `verbs` removed from one row fails the `verbs` case (paired negatives inside the test using temporary copies, never an edit of the real file).

AC ids (in source order):
T3.AC1: `data/api-surface.json` is valid JSON with nine rows, the evidence lines it cites for `clickup_claim.py` are real (the test reads the cited lines), and the four forms are the only ones it uses.
T3.AC2: `uv run pytest tests/skills/iteration_clickup/test_api_facts.py -v` (run under the `env -u` prefix of the Constraints) passes, and a copy of the file with one verified row's evidence blanked, and another with the `create_task` evidence written in no allowed form, each fails the evidence case, and a copy with `verbs` removed from one row fails the `verbs` case (paired negatives inside the test using temporary copies, never an edit of the real file).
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
Start sha: 326c7b1e2328232ce3c539dd706921cd5e3afca8
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/data/api-surface.json b/src/superclaude/skills/sc-iteration-clickup-protocol/data/api-surface.json
new file mode 100644
index 000000000..0ec668ec3
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/data/api-surface.json
@@ -0,0 +1,175 @@
+{
+  "schema": "iteration-clickup-api-surface/1",
+  "about": "One row per ClickUp call the skill may make. A new call is one Client method plus one row here. A row or fact is verified only when its evidence names a file and line, an installed script, a recorded fixture or an outside file read on a stated day; everything else is UNVERIFIED until the live read probe records it. `verbs` lists the verbs of design section 14 that use the call.",
+  "evidence_forms": [
+    "<repo path>:<line> or <repo path>:<line>-<line>",
+    "installed:<path>:<line> or installed:<path>:<line>-<line>",
+    "fixture:<file name under tests/skills/iteration_clickup/fixtures/recorded/>",
+    "external:<path>:<line>-<line> read <YYYY-MM-DD>"
+  ],
+  "rows": [
+    {
+      "id": "get_user",
+      "method": "GET",
+      "path": "/user",
+      "keys": [],
+      "write": false,
+      "status": "verified",
+      "evidence": "src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:176",
+      "verbs": ["intake", "probe"],
+      "facts": [
+        {
+          "name": "answer_carries_user_id",
+          "status": "verified",
+          "evidence": "fixture:user.json"
+        }
+      ]
+    },
+    {
+      "id": "get_members",
+      "method": "GET",
+      "path": "/team",
+      "keys": [],
+      "write": false,
+      "status": "verified",
+      "evidence": "installed:~/.claude/skills/agent-work-report-protocol/scripts/clickup.py:118-124",
+      "note": "Read from the installed copy of the work report skill's script (its source lives in the IronFlow repository); its header records the shapes as verified live on 2026-10-30. Each workspace in the answer lists its members.",
+      "verbs": ["intake"]
+    },
+    {
+      "id": "get_list",
+      "method": "GET",
+      "path": "/list/{list_id}",
+      "keys": [],
+      "write": false,
+      "status": "UNVERIFIED",
+      "evidence": "",
+      "note": "The list's statuses and their type: shape from reference documentation read on 2026-12-11, not yet recorded live.",
+      "verbs": ["intake", "probe"]
+    },
+    {
+      "id": "list_tasks",
+      "method": "GET",
+      "path": "/team/{team_id}/task",
+      "keys": [
+        "page",
+        "subtasks",
+        "include_markdown_description",
+        "include_closed",
+        "list_ids[]"
+      ],
+      "write": false,
+      "status": "verified",
+      "evidence": "src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:185-190",
+      "note": "include_closed and the last_page flag are verified from the installed work report script (facts below).",
+      "verbs": ["read", "apply", "finish", "status"],
+      "facts": [
+        {
+          "name": "include_closed",
+          "status": "verified",
+          "evidence": "installed:~/.claude/skills/agent-work-report-protocol/scripts/clickup.py:301-304"
+        },
+        {
+          "name": "last_page_flag",
+          "status": "verified",
+          "evidence": "installed:~/.claude/skills/agent-work-report-protocol/scripts/clickup.py:127-136"
+        },
+        {
+          "name": "task_fields_creator_status_type_date_closed",
+          "status": "verified",
+          "evidence": "installed:~/.claude/skills/agent-work-report-protocol/scripts/clickup.py:100-101"
+        },
+        {
+          "name": "task_fields_parent_top_level_parent",
+          "status": "verified",
+          "evidence": "installed:~/.claude/skills/agent-work-report-protocol/scripts/clickup.py:230-262"
+        }
+      ]
+    },
+    {
+      "id": "get_task",
+      "method": "GET",
+      "path": "/task/{task_id}",
+      "keys": ["include_subtasks", "include_markdown_description"],
+      "write": false,
+      "status": "UNVERIFIED",
+      "evidence": "",
+      "note": "Both query keys come from reference documentation read on 2026-12-11, not yet recorded live.",
+      "verbs": ["read", "apply", "probe", "status"],
+      "facts": [
+        {
+          "name": "include_subtasks_lists_closed_and_archived_subtasks",
+          "status": "UNVERIFIED",
+          "evidence": "",
+          "verbs": ["probe"]
+        }
+      ]
+    },
+    {
+      "id": "create_task",
+      "method": "POST",
+      "path": "/list/{list_id}/task",
+      "keys": [
+        "name",
+        "markdown_description",
+        "status",
+        "priority",
+        "tags",
+        "due_date",
+        "assignees",
+        "custom_fields",
+        "parent"
+      ],
+      "write": true,
+      "status": "verified",
+      "evidence": "external:/tmp/it4-clickup-push.py:17-24 read 2026-12-11",
+      "note": "A throwaway script outside the repository and outside any install; the answer carries id, url and name. Evidence for this create only, never for any other write.",
+      "verbs": ["apply", "probe"]
+    },
+    {
+      "id": "update_task",
+      "method": "PUT",
+      "path": "/task/{task_id}",
+      "keys": [
+        "assignees.add",
+        "assignees.rem",
+        "status",
+        "name",
+        "markdown_description"
+      ],
+      "write": true,
+      "status": "verified",
+      "evidence": "src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:236",
+      "note": "Verified only for assignees.add; the other keys are UNVERIFIED facts below.",
+      "verbs": ["apply", "probe"],
+      "facts": [
+        {"name": "status_change", "status": "UNVERIFIED", "evidence": ""},
+        {"name": "assignees_rem", "status": "UNVERIFIED", "evidence": ""},
+        {"name": "name", "status": "UNVERIFIED", "evidence": ""},
+        {"name": "markdown_description", "status": "UNVERIFIED", "evidence": ""}
+      ]
+    },
+    {
+      "id": "get_comments",
+      "method": "GET",
+      "path": "/task/{task_id}/comment",
+      "keys": ["start", "start_id"],
+      "write": false,
+      "status": "verified",
+      "evidence": "installed:~/.claude/skills/agent-work-report-protocol/scripts/clickup.py:139-151",
+      "note": "Newest first, 25 per page, paged with start and start_id; from the installed copy of the work report skill's script.",
+      "verbs": ["apply"]
+    },
+    {
+      "id": "post_comment",
+      "method": "POST",
+      "path": "/task/{task_id}/comment",
+      "keys": ["comment_text"],
+      "write": true,
+      "status": "UNVERIFIED",
+      "evidence": "",
+      "note": "comment_text from reference documentation read on 2026-12-11, not yet recorded live.",
+      "verbs": ["apply", "probe"]
+    }
+  ]
+}
diff --git a/tests/skills/iteration_clickup/test_api_facts.py b/tests/skills/iteration_clickup/test_api_facts.py
new file mode 100644
index 000000000..33a1532e3
--- /dev/null
+++ b/tests/skills/iteration_clickup/test_api_facts.py
@@ -0,0 +1,508 @@
+"""The API-facts file ``data/api-surface.json`` and the recorded fixtures (design 14 and 16).
+
+Static cases first, each beside a paired negative (break one thing in a temporary copy;
+the check must fail). The cases that need the client (one row per ``Client`` method, the
+guard that holds back a built verb using an UNVERIFIED fact) are added with the client.
+"""
+
+import copy
+import json
+import re
+import shutil
+
+import pytest
+
+from . import idrules
+from .loader import DATA, RECORDED, REPO
+
+SURFACE = DATA / "api-surface.json"
+
+ROW_KEYS = {"id", "method", "path", "keys", "write", "status", "evidence", "verbs"}
+ROW_OPTIONAL = {"facts", "note"}
+FACT_KEYS = {"name", "status", "evidence"}
+FACT_OPTIONAL = {"verbs"}
+STATUSES = {"verified", "UNVERIFIED"}
+METHODS = {"GET", "POST", "PUT"}
+MIN_FIXTURES = 11
+
+EXPECTED = {
+    "get_user": ("GET", "/user"),
+    "get_members": ("GET", "/team"),
+    "get_list": ("GET", "/list/{list_id}"),
+    "list_tasks": ("GET", "/team/{team_id}/task"),
+    "get_task": ("GET", "/task/{task_id}"),
+    "create_task": ("POST", "/list/{list_id}/task"),
+    "update_task": ("PUT", "/task/{task_id}"),
+    "get_comments": ("GET", "/task/{task_id}/comment"),
+    "post_comment": ("POST", "/task/{task_id}/comment"),
+}
+WRITE_ROWS = {"create_task", "update_task", "post_comment"}
+UNVERIFIED_ROWS = {"get_list", "get_task", "post_comment"}
+SUBTASK_FACT = "include_subtasks_lists_closed_and_archived_subtasks"
+PROBE_ROWS = {"get_user", "get_list", "get_task"}
+
+# words the cited lines of a repository file must contain, so a row cannot cite a line
+# that says something else
+CITED_LINES_SAY = {
+    "get_user": ["/user"],
+    "list_tasks": ["page", "subtasks", "include_markdown_description", "list_ids[]"],
+    "update_task": ["assignees", "add"],
+}
+
+_REPO_FORM = re.compile(r"^(?P<path>[^\s:]+):(?P<a>\d+)(?:-(?P<b>\d+))?$")
+_INSTALLED_FORM = re.compile(
+    r"^installed:(?P<path>[^\s:]+):(?P<a>\d+)(?:-(?P<b>\d+))?$"
+)
+_FIXTURE_FORM = re.compile(r"^fixture:(?P<name>[A-Za-z0-9._-]+\.json)$")
+_EXTERNAL_FORM = re.compile(
+    r"^external:(?P<path>/[^\s:]+):(?P<a>\d+)-(?P<b>\d+) read (?P<day>\d{4}-\d{2}-\d{2})$"
+)
+
+
+def load_surface():
+    return json.loads(SURFACE.read_text(encoding="utf-8"))
+
+
+def _line_range(match):
+    a = int(match.group("a"))
+    b = int(match.group("b") or a)
+    return a, b
+
+
+def evidence_problem(evidence, recorded=RECORDED, repo=REPO):
+    """Return why ``evidence`` is not one of the four allowed forms, else None."""
+    if not isinstance(evidence, str) or not evidence.strip():
+        return "evidence is empty"
+    if evidence.startswith("installed:"):
+        # format only: CI does not hold that skill
+        match = _INSTALLED_FORM.match(evidence)
+        if not match:
+            return f"bad installed form {evidence!r}"
+        a, b = _line_range(match)
+        return None if 1 <= a <= b else f"bad line range in {evidence!r}"
+    if evidence.startswith("fixture:"):
+        match = _FIXTURE_FORM.match(evidence)
+        if not match:
+            return f"bad fixture form {evidence!r}"
+        if not (recorded / match.group("name")).is_file():
+            return f"no fixture named {match.group('name')}"
+        return None
+    if evidence.startswith("external:"):
+        # format only: a file outside the repository and outside any install
+        match = _EXTERNAL_FORM.match(evidence)
+        if not match:
+            return f"bad external form {evidence!r}"
+        a, b = _line_range(match)
+        return None if 1 <= a <= b else f"bad line range in {evidence!r}"
+    match = _REPO_FORM.match(evidence)
+    if not match:
+        return f"evidence {evidence!r} is in none of the four allowed forms"
+    path = repo / match.group("path")
+    if not path.is_file():
+        return f"no repository file {match.group('path')}"
+    a, b = _line_range(match)
+    count = len(path.read_text(encoding="utf-8").splitlines())
+    if not 1 <= a <= b <= count:
+        return f"lines {a}-{b} are outside {match.group('path')} ({count} lines)"
+    return None
+
+
+def cited_text(evidence, repo=REPO):
+    match = _REPO_FORM.match(evidence)
+    path = repo / match.group("path")
+    lines = path.read_text(encoding="utf-8").splitlines()
+    a, b = _line_range(match)
+    return "\n".join(lines[a - 1 : b])
+
+
+def _status_and_evidence_problems(owner, item, recorded, repo):
+    problems = []
+    if item.get("status") not in STATUSES:
+        problems.append(
+            f"{owner}: status {item.get('status')!r} is not verified or UNVERIFIED"
+        )
+        return problems
+    if item["status"] == "verified" or item.get("evidence"):
+        why = evidence_problem(item.get("evidence"), recorded, repo)
+        if why:
+            problems.append(f"{owner}: {why}")
+    return problems
+
+
+def check_rows(doc, recorded=RECORDED, repo=REPO):
+    """Return every problem found in a loaded ``api-surface.json`` (empty when sound)."""
+    problems = []
+    rows = doc.get("rows")
+    if not isinstance(rows, list):
+        return ["rows is not a list"]
+    ids = [row.get("id") for row in rows if isinstance(row, dict)]
+    if (
+        len(rows) != len(EXPECTED)
+        or set(ids) != set(EXPECTED)
+        or len(set(ids)) != len(ids)
+    ):
+        problems.append(f"rows are not exactly the {len(EXPECTED)} expected ids: {ids}")
+    for row in rows:
+        if not isinstance(row, dict):
+            problems.append("a row is not an object")
+            continue
+        name = row.get("id", "?")
+        missing = ROW_KEYS - set(row)
+        unknown = set(row) - ROW_KEYS - ROW_OPTIONAL
+        if missing:
+            problems.append(f"{name}: missing keys {sorted(missing)}")
+        if unknown:
+            problems.append(f"{name}: unknown keys {sorted(unknown)}")
+        if missing:
+            continue
+        if row["method"] not in METHODS:
+            problems.append(
+                f"{name}: method {row['method']!r} is outside GET, POST, PUT"
+            )
+        if name in EXPECTED and (row["method"], row["path"]) != EXPECTED[name]:
+            problems.append(f"{name}: method and path are not {EXPECTED[name]}")
+        if not isinstance(row["write"], bool) or row["write"] != (name in WRITE_ROWS):
+            problems.append(f"{name}: write flag is wrong")
+        if not isinstance(row["keys"], list) or not all(
+            isinstance(k, str) for k in row["keys"]
+        ):
+            problems.append(f"{name}: keys is not a list of strings")
+        problems += _verbs_problems(name, row["verbs"])
+        problems += _status_and_evidence_problems(name, row, recorded, repo)
+        for fact in row.get("facts", []):
+            label = f"{name}.{fact.get('name', '?')}"
+            if FACT_KEYS - set(fact) or set(fact) - FACT_KEYS - FACT_OPTIONAL:
+                problems.append(f"{label}: fact keys are wrong")
+                continue
+            if "verbs" in fact:
+                problems += _verbs_problems(label, fact["verbs"])
+            problems += _status_and_evidence_problems(label, fact, recorded, repo)
+    return problems
+
+
+def _verbs_problems(owner, verbs):
+    if not isinstance(verbs, list) or not all(
+        isinstance(v, str) and v.strip() for v in verbs
+    ):
+        return [f"{owner}: verbs is not a list of non-empty strings"]
+    return []
+
+
+def scan_fixtures(folder=RECORDED):
+    """Return every problem found in a folder of recorded fixtures (empty when sound)."""
+    problems = []
+    files = sorted(p for p in folder.glob("*.json"))
+    fixtures = [p for p in files if p.name != "index.json"]
+    if len(fixtures) < MIN_FIXTURES:
+        problems.append(
+            f"only {len(fixtures)} fixtures, at least {MIN_FIXTURES} are needed"
+        )
+    index = None
+    for path in files:
+        try:
+            value = json.loads(path.read_text(encoding="utf-8"))
+        except ValueError:
+            problems.append(f"{path.name} does not parse as JSON")
+            continue
+        if path.name == "index.json":
+            index = value
+        # index.json is prose (dates, line numbers): only pk_ and real ids are refused there
+        found = idrules.problems(value, strict=path.name != "index.json")
+        problems += [f"{path.name} {where}: {why}" for where, why in found]
+    if index is None:
+        return [*problems, "no index.json"]
+    listed = [entry.get("file") for entry in index.get("fixtures", [])]
+    for entry in index.get("fixtures", []):
+        if not str(entry.get("source", "")).strip():
+            problems.append(f"index.json: {entry.get('file')} has no source")
+        if entry.get("file") == "index.json":
+            problems.append("index.json lists itself")
+        elif not (folder / str(entry.get("file"))).is_file():
+            problems.append(f"index.json lists a missing file {entry.get('file')}")
+    for path in fixtures:
+        if listed.count(path.name) != 1:
+            problems.append(
+                f"{path.name} is listed {listed.count(path.name)} times in index.json"
+            )
+    return problems
+
+
+# --- the real file -------------------------------------------------------------------
+
+
+def test_the_real_file_passes_every_row_check():
+    assert check_rows(load_surface()) == []
+
+
+def test_nine_rows_with_the_nine_ids_methods_and_paths():
+    rows = load_surface()["rows"]
+    assert {row["id"]: (row["method"], row["path"]) for row in rows} == EXPECTED
+    assert len(rows) == 9
+
+
+def test_no_row_is_a_delete_and_no_method_is_outside_the_three():
+    rows = load_surface()["rows"]
+    assert all(row["method"] in METHODS for row in rows)
+    assert not [row for row in rows if row["method"] == "DELETE"]
+
+
+def test_only_the_three_writes_are_marked_write():
+    assert {r["id"] for r in load_surface()["rows"] if r["write"]} == WRITE_ROWS
+
+
+def test_the_unverified_rows_and_the_subtask_fact():
+    rows = {row["id"]: row for row in load_surface()["rows"]}
+    assert {
+        i for i, r in rows.items() if r["status"] == "UNVERIFIED"
+    } == UNVERIFIED_ROWS
+    facts = {f["name"]: f for f in rows["get_task"]["facts"]}
+    assert facts[SUBTASK_FACT]["status"] == "UNVERIFIED"
+    update_facts = {f["name"]: f["status"] for f in rows["update_task"]["facts"]}
+    assert update_facts == {
+        "status_change": "UNVERIFIED",
+        "assignees_rem": "UNVERIFIED",
+        "name": "UNVERIFIED",
+        "markdown_description": "UNVERIFIED",
+    }
+
+
+def test_every_row_has_a_verbs_list_and_the_probe_rows_name_probe():
+    rows = {row["id"]: row for row in load_surface()["rows"]}
+    assert all(isinstance(r["verbs"], list) for r in rows.values())
+    for name in PROBE_ROWS:
+        assert "probe" in rows[name]["verbs"], name
+    assert (
+        "probe" not in rows["get_members"]["verbs"]
+    )  # the read half does not list the roster
+
+
+def test_repository_evidence_cites_lines_that_say_what_the_row_claims():
+    rows = {row["id"]: row for row in load_surface()["rows"]}
+    for name, words in CITED_LINES_SAY.items():
+        text = cited_text(rows[name]["evidence"])
+        for word in words:
+            assert word in text, (name, word)
+
+
+def test_every_evidence_string_is_in_one_of_the_four_forms():
+    surface = load_surface()
+    seen = set()
+    for row in surface["rows"]:
+        for item in [row, *row.get("facts", [])]:
+            if item["evidence"]:
+                assert evidence_problem(item["evidence"]) is None, item
+                seen.add(
+                    item["evidence"].split(":", 1)[0] if ":" in item["evidence"] else ""
+                )
+    # the repo form (a path), installed, fixture and external are all in use
+    assert {"installed", "fixture", "external"} <= seen
+    assert any(s.startswith("src/") for s in seen)
+
+
+def test_the_recorded_fixtures_pass_the_scan():
+    assert scan_fixtures(RECORDED) == []
+
+
+# --- paired negatives: break one thing in a copy, the check must fail ----------------
+
+
+def _row(doc, name):
+    return next(row for row in doc["rows"] if row["id"] == name)
+
+
+def _mutations():
+    def blank_verified_evidence(doc):
+        _row(doc, "get_user")["evidence"] = ""
+
+    def create_task_in_no_form(doc):
+        _row(doc, "create_task")["evidence"] = "read from the throwaway script"
+
+    def create_task_without_the_day(doc):
+        _row(doc, "create_task")["evidence"] = "external:/tmp/it4-clickup-push.py:17-24"
+
+    def repo_evidence_outside_the_file(doc):
+        _row(doc, "get_user")["evidence"] = (
+            "src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:99999"
+        )
+
+    def repo_evidence_in_a_missing_file(doc):
+        _row(doc, "get_user")["evidence"] = "src/nowhere/missing.py:1"
+
+    def fixture_evidence_of_a_missing_fixture(doc):
+        _row(doc, "get_user")["facts"][0]["evidence"] = "fixture:nothing.json"
+
+    def installed_without_lines(doc):
+        _row(doc, "get_members")["evidence"] = "installed:~/.claude/skills/x/clickup.py"
+
+    def verbs_removed(doc):
+        del _row(doc, "get_user")["verbs"]
+
+    def verbs_not_strings(doc):
+        _row(doc, "get_user")["verbs"] = ["probe", 3]
+
+    def delete_row(doc):
+        doc["rows"].append(
+            {
+                "id": "delete_task",
+                "method": "DELETE",
+                "path": "/task/{task_id}",
+                "keys": [],
+                "write": True,
+                "status": "UNVERIFIED",
+                "evidence": "",
+                "verbs": [],
+            }
+        )
+
+    def a_tenth_row(doc):
+        doc["rows"].append(copy.deepcopy(_row(doc, "get_user")) | {"id": "get_other"})
+
+    def a_row_with_a_wrong_path(doc):
+        _row(doc, "get_list")["path"] = "/folder/{list_id}"
+
+    def a_row_with_an_unknown_key(doc):
+        _row(doc, "get_list")["owner"] = "someone"
+
+    def a_status_that_is_neither_word(doc):
+        _row(doc, "get_list")["status"] = "maybe"
+
+    return [
+        blank_verified_evidence,
+        create_task_in_no_form,
+        create_task_without_the_day,
+        repo_evidence_outside_the_file,
+        repo_evidence_in_a_missing_file,
+        fixture_evidence_of_a_missing_fixture,
+        installed_without_lines,
+        verbs_removed,
+        verbs_not_strings,
+        delete_row,
+        a_tenth_row,
+        a_row_with_a_wrong_path,
+        a_row_with_an_unknown_key,
+        a_status_that_is_neither_word,
+    ]
+
+
+@pytest.mark.parametrize("mutate", _mutations(), ids=lambda f: f.__name__)
+def test_a_broken_copy_of_the_file_fails_its_check(mutate):
+    assert check_rows(load_surface()) == []  # the passing case beside it
+    broken = copy.deepcopy(load_surface())
+    mutate(broken)
+    assert check_rows(broken) != []
+
+
+def _copy_fixtures(tmp_path):
+    folder = tmp_path / "recorded"
+    shutil.copytree(RECORDED, folder, ignore=shutil.ignore_patterns("__pycache__"))
+    return folder
+
+
+def _edit(folder, name, edit):
+    path = folder / name
+    value = json.loads(path.read_text(encoding="utf-8"))
+    edit(value)
+    path.write_text(json.dumps(value), encoding="utf-8")
+
+
+def test_fixture_scan_passes_on_a_copy_and_fails_on_each_break(tmp_path):
+    folder = _copy_fixtures(tmp_path)
+    assert scan_fixtures(folder) == []
+
+    def broken(name, edit):
+        target = tmp_path / f"broken-{name}-{edit.__name__}"
+        shutil.copytree(folder, target)
+        _edit(target, name, edit)
+        return scan_fixtures(target)
+
+    def a_token(value):
+        value["user"]["username"] = "pk_000000_NOTAREALTOKEN"
+
+    def a_real_id(value):
+        value["user"]["id"] = 14226392
+
+    def an_eight_digit_id(value):
+        value["user"]["id"] = 12345678
+
+    def a_task_id_in_the_real_shape(value):
+        value["tasks"][0]["id"] = "86abc0001"
+
+    def a_uuid_that_is_not_made_up(value):
+        value["tasks"][0]["id"] = "12345678-1234-1234-1234-123456789012"
+
+    def a_thirteen_digit_number_that_is_no_timestamp(value):
+        value["tasks"][0]["date_closed"] = "9999999999999"
+
+    for name, edit in [
+        ("user.json", a_token),
+        ("user.json", a_real_id),
+        ("user.json", an_eight_digit_id),
+        ("tasks-page-flag.json", a_task_id_in_the_real_shape),
+        ("tasks-page-flag.json", a_uuid_that_is_not_made_up),
+        ("tasks-page-flag.json", a_thirteen_digit_number_that_is_no_timestamp),
+    ]:
+        assert broken(name, edit) != [], (name, edit.__name__)
+
+
+def test_fixture_scan_fails_on_an_unparsable_unlisted_missing_or_too_few_file(tmp_path):
+    folder = _copy_fixtures(tmp_path)
+    (folder / "extra.json").write_text("{}", encoding="utf-8")
+    assert any("extra.json is listed 0 times" in p for p in scan_fixtures(folder))
+    (folder / "extra.json").write_text("{not json", encoding="utf-8")
+    assert any("does not parse" in p for p in scan_fixtures(folder))
+    (folder / "extra.json").unlink()
+
+    (folder / "user.json").unlink()  # still listed, and only ten fixtures remain
+    problems = scan_fixtures(folder)
+    assert any("lists a missing file user.json" in p for p in problems)
+    assert any("only 10 fixtures" in p for p in problems)
+
+    empty = tmp_path / "empty"
+    empty.mkdir()
+    assert scan_fixtures(empty) != []  # an empty folder fails
+
+
+def test_fixture_scan_fails_on_a_source_less_entry_and_on_an_index_listing_itself(
+    tmp_path,
+):
+    folder = _copy_fixtures(tmp_path)
+
+    def blank_source(index):
+        index["fixtures"][0]["source"] = " "
+
+    _edit(folder, "index.json", blank_source)
+    assert any("has no source" in p for p in scan_fixtures(folder))
+
+    folder2 = _copy_fixtures(tmp_path / "second")
+
+    def self_listing(index):
+        index["fixtures"].append({"file": "index.json", "source": "itself"})
+
+    _edit(folder2, "index.json", self_listing)
+    assert any("lists itself" in p for p in scan_fixtures(folder2))
+
+
+def test_the_id_rule_accepts_the_made_up_forms_and_refuses_the_real_ones():
+    ok = [
+        "task0001",
+        "https://app.clickup.com/t/task0001",
+        9000001,
+        9999999,
+        "1796000000000",
+        "00000000-0000-4000-8000-000000000001",
+        "Example task number 3",
+    ]
+    assert idrules.problems(ok) == []
+    for bad in [
+        "pk_1",
+        "14226392",
+        "901715162567",
+        8999999,
+        10000000,
+        "86abc0001",
+        "9999999999999",
+        "43bdc469-92f0-47b0-b4e0-b6f436734609",
+        "00000000-0000-4000-8000-0000000000aa",
+    ]:
+        assert idrules.problems([bad]) != [], bad
+    assert idrules.problems({"pk_key": 1}) != []  # keys are scanned too

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
