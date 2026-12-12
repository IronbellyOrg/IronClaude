7da3b2b9da949f005c763d4d671e9cd2c7d74571
Review one task for spec compliance.

Task brief: ## Task 5: Add the one-method-per-call API to `Client`, its cases in `test_clickup_api.py`, and the row-versus-method cases of `test_api_facts.py`

Depends on: Task 4

In the same `clickup_api.py` add the methods of design section 14 (module table row `lib/clickup_api.py`, and the paragraph after the answer table), except `delete_task`: `get_user()`, `get_members(workspace_id) -> list`, `get_list(list_id)`, `list_tasks(workspace_id, list_ids, max_pages) -> (tasks, complete)`, `get_task(task_id, subtasks=False)`, `create_task(list_id, body)`, `update_task(task_id, body)`, `get_comments(task_id, since_ms)`, `post_comment(task_id, text)`. These nine are the API-call methods; `request` and `allow` are helpers and have no row. Rules to build and test, in `test_clickup_api.py`:

`get_members` reads `GET /team` and returns the member user ids of the workspace whose id equals `workspace_id` only (work report script `clickup.py` lines 118 to 124). `list_tasks` pages from page 0 with `subtasks=true`, `include_markdown_description=true`, `include_closed=true` and one `list_ids[]` per list; it is complete after a page whose `last_page` is true, or, for pages with no flag, only after an empty page (a short page without the flag is not the end; work report script lines 127 to 136, and `clickup_claim.py` lines 184 to 206); reaching `max_pages` without either gives `complete` false. Every task returned by `list_tasks` or `get_task` gets a boolean `closed` that is true when `status.type` is `closed` or `done`, or `date_closed` is set, whichever listing returned it (work report script `finished()`, lines 100 and 101). `get_task` with `subtasks=True` sends `include_subtasks=true` and `include_markdown_description=true`; a 401 or 403 on `get_task` is followed at once by `GET /user` and, when that succeeds, becomes `inaccessible`, else stays `auth`; a 404 becomes `not_found`. `get_comments` reads newest first, 25 per page, pages back with `start` and `start_id` taken from the last comment of the page (work report script lines 139 to 151) until a comment is older than `since_ms`, a page holds fewer than 25, or `max_pages`; reaching the cap raises `page_cap`. `create_task` is `POST /list/{list_id}/task`, `update_task` is `PUT /task/{task_id}`, `post_comment` is `POST /task/{task_id}/comment` with `comment_text`; all three go through the allow-list of Task 4 and none is called by anything built in this increment.

Add to `test_api_facts.py` the cases that need the client: the set of public `Client` methods other than `request` and `allow` equals the set of row ids (exactly one row per API-call method, and every row names a real method); a function `unverified_calls_used(verbs, rows)` returns the UNVERIFIED rows and the UNVERIFIED facts that a verb table uses (a verb names row ids and, for a row with facts, the fact names it uses; for the real file the function reads the verb table from the `verbs` lists of `data/api-surface.json`, so a verb uses a row when the row's `verbs` names it, and a fact when the fact's own `verbs`, or else its row's, names it; made-up tables serve only as the paired cases), with a case where a made-up verb uses an UNVERIFIED row (returned), one where it uses a verified row but an UNVERIFIED fact of it such as `update_task` with `status change` (returned), one where it uses only verified rows and facts (empty), and a case that the built verb `probe` is exempt, as section 14 says ("the probe is the verb that records facts"); the test holds a constant `BUILT_VERBS = {"probe"}`, and the real-file case checks, for every verb in `BUILT_VERBS` other than the exempt `probe`, that it uses no UNVERIFIED row or fact, so the guard reads the real file and holds back a built verb other than the probe; one more case checks that every verb named in any row's `verbs` is a non-empty string.

Acceptance criteria:
- `test_clickup_api.py` has a case for each rule above, each beside a passing case: `inaccessible` versus `auth` on `get_task`, `not_found` on a 404, `get_members` returning only the configured workspace's members, `list_tasks` complete on `last_page` true, complete only after an empty page when there is no flag, not complete at `max_pages`, a `done` status type and a set `date_closed` both reading `closed`, `get_comments` paging with `start` and `start_id` and stopping at `since_ms`, and `page_cap` at the cap.
- No method named `delete_task` exists and the string literal `"DELETE"` appears nowhere under `scripts/` (checked by a case in `test_clickup_api.py`, skipping `__pycache__`).
- `uv run pytest tests/skills/iteration_clickup/test_clickup_api.py tests/skills/iteration_clickup/test_api_facts.py -v` (under the `env -u` prefix) passes, with the nine-row cases passing against the real `data/api-surface.json`.

AC ids (in source order):
T5.AC1: `test_clickup_api.py` has a case for each rule above, each beside a passing case: `inaccessible` versus `auth` on `get_task`, `not_found` on a 404, `get_members` returning only the configured workspace's members, `list_tasks` complete on `last_page` true, complete only after an empty page when there is no flag, not complete at `max_pages`, a `done` status type and a set `date_closed` both reading `closed`, `get_comments` paging with `start` and `start_id` and stopping at `since_ms`, and `page_cap` at the cap.
T5.AC2: No method named `delete_task` exists and the string literal `"DELETE"` appears nowhere under `scripts/` (checked by a case in `test_clickup_api.py`, skipping `__pycache__`).
T5.AC3: `uv run pytest tests/skills/iteration_clickup/test_clickup_api.py tests/skills/iteration_clickup/test_api_facts.py -v` (under the `env -u` prefix) passes, with the nine-row cases passing against the real `data/api-surface.json`.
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
Start sha: 7da3b2b9da949f005c763d4d671e9cd2c7d74571
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
index d99b0409c..893dd65d7 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
@@ -34,9 +34,12 @@ API = "https://api.clickup.com/api/v2"
 TIMEOUT_SECONDS = 30
 METHODS = frozenset({"GET", "POST", "PUT"})
 MAX_WAIT_SECONDS = 60
+COMMENT_PAGE_SIZE = 25
+DEFAULT_COMMENT_PAGES = 20
 TOKEN_VARIABLE = "CLICKUP_API_TOKEN"
 
 _TIME_SEGMENTS = frozenset({"time", "time_entries", "time_in_status"})
+_CLOSED_TYPES = ("closed", "done")
 _SURFACE_FILE = Path(__file__).resolve().parents[2] / "data" / "api-surface.json"
 
 
@@ -80,6 +83,28 @@ def _header(headers, name):
         return None
 
 
+def _quote(value):
+    return urllib.parse.quote(str(value), safe="")
+
+
+def _mark_closed(task):
+    """Set ``closed`` on a task and on its listed subtasks: a ``done`` or ``closed``
+    status type, or a ``date_closed``, whichever listing returned the task."""
+    if isinstance(task, dict):
+        status = task.get("status")
+        kind = status.get("type") if isinstance(status, dict) else None
+        task["closed"] = bool(kind in _CLOSED_TYPES or task.get("date_closed"))
+        for sub in task.get("subtasks") or []:
+            _mark_closed(sub)
+    return task
+
+
+def _as_dict(body):
+    if not isinstance(body, dict):
+        raise ClickUpError("bad_response") from None
+    return body
+
+
 class Client:
     def __init__(
         self,
@@ -229,3 +254,102 @@ class Client:
             if wait > 0:
                 self._sleep(wait)
         self._last_write = self._clock()
+
+    # --- one method per row of data/api-surface.json -------------------------------
+
+    def get_user(self):
+        return _as_dict(self.request("GET", "/user"))
+
+    def get_members(self, workspace_id):
+        """The member user ids of the workspace whose id is ``workspace_id`` only."""
+        body = _as_dict(self.request("GET", "/team"))
+        for team in body.get("teams") or []:
+            if str(team.get("id")) == str(workspace_id):
+                return [
+                    member["user"]["id"]
+                    for member in team.get("members") or []
+                    if (member.get("user") or {}).get("id") is not None
+                ]
+        return []
+
+    def get_list(self, list_id):
+        return _as_dict(self.request("GET", f"/list/{_quote(list_id)}"))
+
+    def list_tasks(self, workspace_id, list_ids, max_pages):
+        """Page from 0 with subtasks, markdown descriptions and closed tasks. Complete
+        after a page whose ``last_page`` is true or, for a page with no flag, after an
+        empty page (a short page without the flag is not the end). Returns
+        ``(tasks, complete)``; reaching ``max_pages`` first gives ``complete`` False."""
+        tasks = []
+        for page in range(max_pages):
+            query = [
+                ("page", page),
+                ("subtasks", "true"),
+                ("include_markdown_description", "true"),
+                ("include_closed", "true"),
+            ] + [("list_ids[]", list_id) for list_id in list_ids]
+            path = f"/team/{_quote(workspace_id)}/task?{urllib.parse.urlencode(query)}"
+            body = _as_dict(self.request("GET", path))
+            got = body.get("tasks") or []
+            tasks.extend(_mark_closed(task) for task in got)
+            if "last_page" in body:
+                if body["last_page"] is True:
+                    return tasks, True
+            elif not got:
+                return tasks, True
+        return tasks, False
+
+    def get_task(self, task_id, subtasks=False):
+        path = f"/task/{_quote(task_id)}"
+        if subtasks:
+            path += "?include_subtasks=true&include_markdown_description=true"
+        try:
+            return _mark_closed(_as_dict(self.request("GET", path)))
+        except ClickUpError as exc:
+            if exc.reason == "auth":
+                # the token may work and this one task be hidden from it
+                try:
+                    self.request("GET", "/user")
+                except ClickUpError:
+                    raise ClickUpError("auth") from None
+                raise ClickUpError("inaccessible") from None
+            if exc.reason == "http_404":
+                raise ClickUpError("not_found") from None
+            raise
+
+    def create_task(self, list_id, body):
+        return _as_dict(self.request("POST", f"/list/{_quote(list_id)}/task", body))
+
+    def update_task(self, task_id, body):
+        return _as_dict(self.request("PUT", f"/task/{_quote(task_id)}", body))
+
+    def get_comments(self, task_id, since_ms, max_pages=DEFAULT_COMMENT_PAGES):
+        """Comments not older than ``since_ms`` (one dated exactly ``since_ms`` is kept),
+        newest first, 25 per page, paged back with ``start`` and ``start_id`` taken from
+        the last comment of a page. Stops at a comment older than ``since_ms`` or a page of
+        fewer than 25; reaching ``max_pages`` first raises ``page_cap``."""
+        base = f"/task/{_quote(task_id)}/comment"
+        query = ""
+        kept = []
+        for _ in range(max_pages):
+            body = _as_dict(self.request("GET", base + query))
+            page = body.get("comments") or []
+            try:
+                fresh = [c for c in page if int(c["date"]) >= since_ms]
+                if page:
+                    query = "?" + urllib.parse.urlencode(
+                        {"start": page[-1]["date"], "start_id": page[-1]["id"]}
+                    )
+            except (KeyError, TypeError, ValueError):
+                raise ClickUpError("bad_response") from None
+            kept.extend(fresh)
+            if len(page) < COMMENT_PAGE_SIZE or len(fresh) < len(page):
+                return kept
+        raise ClickUpError("page_cap")
+
+    def post_comment(self, task_id, text):
+        return _as_dict(
+            self.request(
+                "POST", f"/task/{_quote(task_id)}/comment", {"comment_text": text}
+            )
+        )
diff --git a/tests/skills/iteration_clickup/test_api_facts.py b/tests/skills/iteration_clickup/test_api_facts.py
index 33a1532e3..e43abda94 100644
--- a/tests/skills/iteration_clickup/test_api_facts.py
+++ b/tests/skills/iteration_clickup/test_api_facts.py
@@ -1,8 +1,8 @@
 """The API-facts file ``data/api-surface.json`` and the recorded fixtures (design 14 and 16).
 
 Static cases first, each beside a paired negative (break one thing in a temporary copy;
-the check must fail). The cases that need the client (one row per ``Client`` method, the
-guard that holds back a built verb using an UNVERIFIED fact) are added with the client.
+the check must fail). Then the cases that need the client: one row per ``Client`` method,
+and the guard that holds back a built verb that uses an UNVERIFIED call or fact.
 """
 
 import copy
@@ -13,7 +13,7 @@ import shutil
 import pytest
 
 from . import idrules
-from .loader import DATA, RECORDED, REPO
+from .loader import DATA, RECORDED, REPO, load_api
 
 SURFACE = DATA / "api-surface.json"
 
@@ -506,3 +506,186 @@ def test_the_id_rule_accepts_the_made_up_forms_and_refuses_the_real_ones():
     ]:
         assert idrules.problems([bad]) != [], bad
     assert idrules.problems({"pk_key": 1}) != []  # keys are scanned too
+
+
+# === the cases that need the client (Task 5) ====================================================
+
+api = load_api()
+
+HELPER_METHODS = {"request", "allow"}  # helpers, not API calls: they have no row
+BUILT_VERBS = {"probe"}  # the verbs built so far; C-1 and later add theirs here
+EXEMPT_VERBS = {
+    "probe"
+}  # "the probe is the verb that records facts" (design section 14)
+
+
+def api_call_methods(cls):
+    """The public methods of ``cls`` that make an API call (all but the helpers)."""
+    return {
+        name
+        for name in dir(cls)
+        if not name.startswith("_")
+        and callable(getattr(cls, name))
+        and name not in HELPER_METHODS
+    }
+
+
+def method_row_problems(methods, row_ids):
+    problems = []
+    for name in sorted(set(methods) - set(row_ids)):
+        problems.append(f"method {name} has no row")
+    for name in sorted(set(row_ids) - set(methods)):
+        problems.append(f"row {name} names no method")
+    return problems
+
+
+def verb_table(doc):
+    """``{verb: {row id: [fact names the verb uses]}}`` read from the ``verbs`` lists of the
+    file: a verb uses a row when the row's list names it, and a fact when the fact's own
+    list names it, or, when the fact has none, when its row's list does."""
+    table = {}
+    for row in doc["rows"]:
+        for verb in row["verbs"]:
+            facts = [
+                fact["name"]
+                for fact in row.get("facts", [])
+                if verb in fact.get("verbs", row["verbs"])
+            ]
+            table.setdefault(verb, {})[row["id"]] = facts
+    return table
+
+
+def unverified_calls_used(table, rows, verbs=None):
+    """The UNVERIFIED rows and the UNVERIFIED facts (of any row) that the verbs of ``table``
+    use, as ``(verb, "row")`` or ``(verb, "row.fact")`` pairs, sorted. ``rows`` is a list of
+    rows with ``id``, ``status`` and ``facts``; ``verbs`` limits the verbs looked at."""
+    by_id = {row["id"]: row for row in rows}
+    found = []
+    for verb, used in table.items():
+        if verbs is not None and verb not in verbs:
+            continue
+        for row_id, fact_names in used.items():
+            row = by_id[row_id]
+            if row["status"] == "UNVERIFIED":
+                found.append((verb, row_id))
+            facts = {f["name"]: f for f in row.get("facts", [])}
+            for name in fact_names:
+                if facts[name]["status"] == "UNVERIFIED":
+                    found.append((verb, f"{row_id}.{name}"))
+    return sorted(found)
+
+
+def guard_failures(table, rows, built=BUILT_VERBS, exempt=EXEMPT_VERBS):
+    """What the guard fails on: an UNVERIFIED call or fact used by a built verb that is
+    not exempt."""
+    return unverified_calls_used(table, rows, verbs=set(built) - set(exempt))
+
+
+MADE_UP_ROWS = [
+    {"id": "r_ok", "status": "verified", "facts": []},
+    {"id": "r_new", "status": "UNVERIFIED", "facts": []},
+    {
+        "id": "r_part",
+        "status": "verified",
+        "facts": [
+            {"name": "known", "status": "verified"},
+            {"name": "status change", "status": "UNVERIFIED"},
+        ],
+    },
+]
+
+
+def test_every_public_client_method_but_the_helpers_has_exactly_one_row():
+    ids = [row["id"] for row in load_surface()["rows"]]
+    assert len(ids) == len(set(ids))
+    assert method_row_problems(api_call_methods(api.Client), ids) == []
+    assert api_call_methods(api.Client) == set(EXPECTED)
+    assert "delete_task" not in api_call_methods(api.Client)
+
+
+def test_a_method_without_a_row_and_a_row_without_a_method_are_found():
+    methods = api_call_methods(api.Client)
+    ids = [row["id"] for row in load_surface()["rows"]]
+    assert method_row_problems(methods | {"get_other"}, ids) == [
+        "method get_other has no row"
+    ]
+    assert method_row_problems(methods, [*ids, "delete_task"]) == [
+        "row delete_task names no method"
+    ]
+    # the helpers are not API calls: counting them as methods would need two more rows
+    assert len(method_row_problems(methods | HELPER_METHODS, ids)) == 2
+
+
+def test_a_made_up_verb_that_uses_an_unverified_row_is_returned():
+    table = {"other": {"r_ok": [], "r_new": []}}
+    assert unverified_calls_used(table, MADE_UP_ROWS) == [("other", "r_new")]
+
+
+def test_a_made_up_verb_that_uses_an_unverified_fact_of_a_verified_row_is_returned():
+    table = {"other": {"r_part": ["known", "status change"]}}
+    assert unverified_calls_used(table, MADE_UP_ROWS) == [
+        ("other", "r_part.status change")
+    ]
+
+
+def test_a_made_up_verb_that_uses_only_verified_rows_and_facts_gives_nothing():
+    table = {"other": {"r_ok": [], "r_part": ["known"]}}
+    assert unverified_calls_used(table, MADE_UP_ROWS) == []
+
+
+def test_the_probe_is_exempt_and_another_built_verb_is_not():
+    table = {
+        "probe": {"r_new": [], "r_part": ["status change"]},
+        "other": {"r_new": []},
+    }
+    # the passing case: only the probe is built, and it records facts
+    assert guard_failures(table, MADE_UP_ROWS, built={"probe"}) == []
+    # a second built verb is held to the rule
+    assert guard_failures(table, MADE_UP_ROWS, built={"probe", "other"}) == [
+        ("other", "r_new")
+    ]
+    # a verb that is not built is not looked at
+    assert guard_failures(table, MADE_UP_ROWS, built={"probe"}, exempt=set()) == [
+        ("probe", "r_new"),
+        ("probe", "r_part.status change"),
+    ]
+
+
+def test_the_verb_table_is_read_from_the_verbs_lists_of_the_real_file():
+    table = verb_table(load_surface())
+    assert {"get_user", "get_list", "get_task"} <= set(table["probe"])
+    assert "get_members" not in table["probe"]
+    # a fact with its own verbs list is used only by those verbs
+    assert table["probe"]["get_task"] == [SUBTASK_FACT]
+    assert table["apply"]["get_task"] == []
+    # a fact with no list of its own follows its row
+    assert table["apply"]["update_task"] == [
+        "status_change",
+        "assignees_rem",
+        "name",
+        "markdown_description",
+    ]
+
+
+def test_the_guard_reads_the_real_file_and_passes_today():
+    doc = load_surface()
+    assert set(BUILT_VERBS) == {"probe"}
+    assert BUILT_VERBS <= set(
+        verb_table(doc)
+    )  # a built verb that no row names would be a typo
+    assert guard_failures(verb_table(doc), doc["rows"]) == []
+
+
+def test_the_guard_on_the_real_file_fails_for_a_verb_that_uses_an_unverified_call():
+    # the negative beside the passing case: the same file, with later verbs counted as built
+    doc = load_surface()
+    table = verb_table(doc)
+    assert guard_failures(table, doc["rows"], built={"intake"}) == [
+        ("intake", "get_list")
+    ]
+    failures = guard_failures(table, doc["rows"], built={"apply"})
+    assert ("apply", "post_comment") in failures
+    assert ("apply", "update_task.status_change") in failures
+    assert ("apply", "get_task") in failures
+    # a verb that uses only verified calls and facts passes
+    assert guard_failures(table, doc["rows"], built={"finish"}) == []
diff --git a/tests/skills/iteration_clickup/test_clickup_api.py b/tests/skills/iteration_clickup/test_clickup_api.py
index 63ef56f72..6c29df34a 100644
--- a/tests/skills/iteration_clickup/test_clickup_api.py
+++ b/tests/skills/iteration_clickup/test_clickup_api.py
@@ -578,3 +578,370 @@ def test_the_scan_finds_a_second_file_that_names_the_variable(tmp_path):
         "data/extra.json",
         "scripts/lib/clickup_api.py",
     ]
+
+
+# === the one method per call (Task 5) ===========================================================
+
+
+from .fake_clickup import load_fixture  # noqa: E402
+
+WORKSPACE = "team0001"
+
+
+def comment_dates():
+    page = load_fixture("comments-page-25.json")["comments"]
+    return [int(c["date"]) for c in page]
+
+
+def comments_route(pages_by_start):
+    """A route answering the comment listing: the first call gets the first page, a call
+    with ``start`` gets the page keyed by that start value."""
+
+    def answer(request):
+        start = request["params"].get("start", [None])[0]
+        return load_fixture(pages_by_start[start])
+
+    return answer
+
+
+COMMENT_PAGES = {
+    None: "comments-page-25.json",
+    str(comment_dates()[-1]): "comments-page-short.json",
+}
+
+
+def without_flag(name):
+    body = dict(load_fixture(name))
+    body.pop("last_page", None)
+    return body
+
+
+def tasks_route(*pages):
+    def answer(request):
+        index = int(request["params"]["page"][0])
+        return pages[index] if index < len(pages) else {"tasks": []}
+
+    return answer
+
+
+def listing(fake_pages, **kwargs):
+    fake = FakeClickUp(
+        routes={("GET", "/team/{team_id}/task"): tasks_route(*fake_pages)}
+    )
+    client, fake, ft = build(fake)
+    return client, fake
+
+
+# --- get_user, get_members, get_list ---------------------------------------------------------
+
+
+def test_get_user_returns_the_token_user(token):
+    client, fake, _ = build(
+        FakeClickUp()
+    )  # its default routes serve the recorded fixtures
+    assert client.get_user() == load_fixture("user.json")
+    assert fake.paths() == ["/user"]
+
+
+def test_get_members_returns_the_members_of_the_configured_workspace_only(token):
+    client, _, _ = build()
+    assert client.get_members("team0001") == [9000001, 9000002]
+    assert client.get_members("team0002") == [9000003]  # the passing case beside it
+    assert client.get_members("team9999") == []
+
+
+def test_get_list_reads_the_list_with_its_id_quoted(token):
+    fake = FakeClickUp(routes={("GET", "/list/{list_id}"): "list.json"})
+    client, fake, _ = build(fake)
+    assert client.get_list("list0001")["statuses"][0]["status"] == "to do"
+    assert client.get_list("a/b")  # an id is one path segment, whatever it holds
+    assert fake.paths() == ["/list/list0001", "/list/a%2Fb"]
+
+
+# --- list_tasks ------------------------------------------------------------------------------
+
+
+def test_list_tasks_is_complete_on_a_page_with_last_page_true(token):
+    client, fake = listing(
+        [load_fixture("tasks-page-flag.json"), load_fixture("tasks-page-last.json")]
+    )
+    tasks, complete = client.list_tasks(
+        WORKSPACE, ["list0001", "list0002"], max_pages=5
+    )
+    assert complete is True
+    assert [t["id"] for t in tasks] == ["task0001", "task0002", "task0003"]
+    assert [r["params"]["page"] for r in fake.calls("GET")] == [
+        ["0"],
+        ["1"],
+    ]  # stopped at the flag
+    first = fake.calls("GET")[0]["params"]
+    assert first["subtasks"] == ["true"]
+    assert first["include_markdown_description"] == ["true"]
+    assert first["include_closed"] == ["true"]
+    assert first["list_ids[]"] == ["list0001", "list0002"]
+
+
+def test_a_page_without_the_flag_ends_the_listing_only_when_it_is_empty(token):
+    full = without_flag("tasks-page-flag.json")  # two tasks, no flag
+    client, fake = listing([full])
+    tasks, complete = client.list_tasks(WORKSPACE, ["list0001"], max_pages=5)
+    assert complete is True and len(tasks) == 2
+    assert len(fake.calls("GET")) == 2  # a short page without the flag was not the end
+
+
+def test_a_short_page_with_no_flag_is_not_taken_as_the_end(token):
+    short = {"tasks": [{"id": "task0001", "status": {"type": "open"}}]}
+    more = {"tasks": [{"id": "task0002", "status": {"type": "open"}}]}
+    client, fake = listing([short, more])
+    tasks, complete = client.list_tasks(WORKSPACE, [], max_pages=5)
+    assert [t["id"] for t in tasks] == ["task0001", "task0002"]
+    assert complete is True
+    assert len(fake.calls("GET")) == 3  # page 0, page 1, then the empty page 2
+
+
+def test_reaching_max_pages_without_an_end_is_not_complete(token):
+    page = dict(load_fixture("tasks-page-flag.json"))  # last_page false every time
+    client, fake = listing([page, page, page])
+    tasks, complete = client.list_tasks(WORKSPACE, ["list0001"], max_pages=2)
+    assert complete is False and len(tasks) == 4
+    assert len(fake.calls("GET")) == 2
+    # the passing case beside it: the flag on the first page ends it at once
+    client, fake = listing([load_fixture("tasks-page-last.json")])
+    assert client.list_tasks(WORKSPACE, [], max_pages=2)[1] is True
+    assert len(fake.calls("GET")) == 1
+
+
+def test_a_flag_that_is_false_on_an_empty_page_keeps_paging_to_the_cap(token):
+    client, fake = listing([{"tasks": [], "last_page": False}] * 3)
+    tasks, complete = client.list_tasks(WORKSPACE, [], max_pages=3)
+    assert (tasks, complete) == ([], False)
+    assert len(fake.calls("GET")) == 3
+
+
+def test_max_pages_of_zero_makes_no_request_and_is_not_complete(token):
+    client, fake = listing([load_fixture("tasks-page-last.json")])
+    assert client.list_tasks(WORKSPACE, [], max_pages=0) == ([], False)
+    assert fake.requests == []
+
+
+@pytest.mark.parametrize(
+    "task, closed",
+    [
+        ({"status": {"type": "done"}}, True),
+        ({"status": {"type": "closed"}}, True),
+        ({"status": {"type": "open"}, "date_closed": "1796000000000"}, True),
+        ({"status": {"type": "custom"}, "date_closed": None}, False),
+        ({"status": {"type": "open"}}, False),
+        ({"status": "to do"}, False),
+        ({}, False),
+    ],
+)
+def test_a_task_reads_closed_whichever_listing_returned_it(token, task, closed):
+    task = {"id": "task0001", **task}
+    client, _ = listing([{"tasks": [dict(task)], "last_page": True}])
+    assert client.list_tasks(WORKSPACE, [], 1)[0][0]["closed"] is closed
+    fake = FakeClickUp(routes={("GET", "/task/{task_id}"): dict(task)})
+    client, _, _ = build(fake)
+    assert client.get_task("task0001")["closed"] is closed
+
+
+def test_the_listed_subtasks_of_a_task_get_closed_too(token):
+    fake = FakeClickUp(routes={("GET", "/task/{task_id}"): "task-with-subtasks.json"})
+    client, _, _ = build(fake)
+    task = client.get_task("parent0001", subtasks=True)
+    assert task["closed"] is False
+    assert [s["closed"] for s in task["subtasks"]] == [True, True]
+
+
+# --- get_task --------------------------------------------------------------------------------
+
+
+def test_get_task_with_subtasks_sends_the_two_include_keys(token):
+    fake = FakeClickUp(routes={("GET", "/task/{task_id}"): "task-with-subtasks.json"})
+    client, fake, _ = build(fake)
+    client.get_task("parent0001", subtasks=True)
+    client.get_task("parent0001")
+    with_keys, without_keys = fake.calls("GET")
+    assert with_keys["params"] == {
+        "include_subtasks": ["true"],
+        "include_markdown_description": ["true"],
+    }
+    assert without_keys["query"] == ""
+
+
+def test_get_task_404_becomes_not_found_and_another_error_is_unchanged(token):
+    client, _, _ = build(forced=[http(404)])
+    with pytest.raises(api.ClickUpError) as caught:
+        client.get_task("task0001")
+    assert caught.value.reason == "not_found"
+    client, _, _ = build(forced=[http(500)])
+    with pytest.raises(api.ClickUpError) as caught:
+        client.get_task("task0001")
+    assert caught.value.reason == "http_500"
+    assert build()[0].get_task("task0001")["id"] == "task0001"  # the passing case
+
+
+@pytest.mark.parametrize("status", [401, 403])
+def test_get_task_with_a_working_user_read_is_inaccessible_not_auth(token, status):
+    client, fake, _ = build(forced=[http(status)])
+    with pytest.raises(api.ClickUpError) as caught:
+        client.get_task("task0001")
+    assert caught.value.reason == "inaccessible"
+    assert fake.paths("GET") == [
+        "/task/task0001",
+        "/user",
+    ]  # the user read follows at once
+
+
+@pytest.mark.parametrize("status", [401, 403])
+def test_get_task_stays_auth_when_the_user_read_fails_too(token, status):
+    client, fake, _ = build(forced=[http(status), http(status)])
+    with pytest.raises(api.ClickUpError) as caught:
+        client.get_task("task0001")
+    assert caught.value.reason == "auth"
+    assert fake.paths("GET") == ["/task/task0001", "/user"]
+
+
+# --- get_comments ----------------------------------------------------------------------------
+
+
+def comment_client(token_unused=None):
+    fake = FakeClickUp(
+        routes={("GET", "/task/{task_id}/comment"): comments_route(COMMENT_PAGES)}
+    )
+    return build(fake)
+
+
+def test_get_comments_pages_back_with_start_and_start_id(token):
+    client, fake, _ = comment_client()
+    comments = client.get_comments("task0001", 0)
+    assert len(comments) == 28
+    first, second = fake.calls("GET")
+    assert first["query"] == ""
+    last_of_first_page = load_fixture("comments-page-25.json")["comments"][-1]
+    assert second["params"] == {
+        "start": [last_of_first_page["date"]],
+        "start_id": [last_of_first_page["id"]],
+    }
+    assert [c["id"] for c in comments][:2] == ["comm0001", "comm0002"]  # newest first
+
+
+def test_get_comments_stops_at_since_ms_and_keeps_a_comment_dated_exactly_then(token):
+    dates = comment_dates()
+    client, fake, _ = comment_client()
+    kept = client.get_comments("task0001", dates[9])  # the tenth comment's own time
+    assert len(kept) == 10 and len(fake.calls("GET")) == 1  # one page was enough
+    client, fake, _ = comment_client()
+    assert (
+        len(client.get_comments("task0001", dates[9] + 1)) == 9
+    )  # one ms later: older
+
+
+def test_get_comments_ends_on_a_page_of_fewer_than_25(token):
+    fake = FakeClickUp(
+        routes={("GET", "/task/{task_id}/comment"): "comments-page-short.json"}
+    )
+    client, fake, _ = build(fake)
+    assert len(client.get_comments("task0001", 0)) == 3
+    assert len(fake.calls("GET")) == 1
+
+
+def test_get_comments_raises_page_cap_at_the_cap(token):
+    client, fake, _ = comment_client()
+    with pytest.raises(api.ClickUpError) as caught:
+        client.get_comments("task0001", 0, max_pages=1)
+    assert caught.value.reason == "page_cap"
+    assert len(fake.calls("GET")) == 1
+    client, _, _ = comment_client()
+    assert (
+        len(client.get_comments("task0001", 0, max_pages=2)) == 28
+    )  # the passing case
+
+
+def test_get_comments_default_cap_is_twenty_pages(token):
+    page = load_fixture(
+        "comments-page-25.json"
+    )  # a full page of fresh comments, forever
+    fake = FakeClickUp(routes={("GET", "/task/{task_id}/comment"): page})
+    client, fake, _ = build(fake)
+    with pytest.raises(api.ClickUpError) as caught:
+        client.get_comments("task0001", 0)
+    assert caught.value.reason == "page_cap" and len(fake.calls("GET")) == 20
+
+
+def test_get_comments_with_no_comment_is_an_empty_list_and_a_bad_date_is_bad_response(
+    token,
+):
+    fake = FakeClickUp(routes={("GET", "/task/{task_id}/comment"): {"comments": []}})
+    client, _, _ = build(fake)
+    assert client.get_comments("task0001", 0) == []
+    bad = {"comments": [{"id": "comm0001", "date": "soon"}]}
+    fake = FakeClickUp(routes={("GET", "/task/{task_id}/comment"): bad})
+    client, _, _ = build(fake)
+    with pytest.raises(api.ClickUpError) as caught:
+        client.get_comments("task0001", 0)
+    assert caught.value.reason == "bad_response"
+
+
+# --- the three writes ------------------------------------------------------------------------
+
+
+def test_the_write_methods_send_the_right_calls_through_the_allow_list(token):
+    client, fake, _ = build()
+    assert client.create_task("list0001", {"name": "Example"})["id"] == "task0002"
+    assert client.update_task("task0001", {"assignees": {"add": [9000001]}})
+    assert client.post_comment("task0001", "hello")
+    assert [(r["method"], r["path"]) for r in fake.writes()] == [
+        ("POST", "/list/list0001/task"),
+        ("PUT", "/task/task0001"),
+        ("POST", "/task/task0001/comment"),
+    ]
+    assert fake.writes()[2]["body"] == {"comment_text": "hello"}
+
+
+@pytest.mark.parametrize(
+    "call",
+    [
+        lambda c: c.create_task("list0001", {}),
+        lambda c: c.update_task("task0001", {}),
+        lambda c: c.post_comment("task0001", "x"),
+    ],
+)
+def test_a_write_method_with_no_allow_list_entry_sends_nothing(token, call):
+    fake = FakeClickUp(routes=ROUTES)
+    ft = FakeTime()
+    client = api.Client(transport=fake, sleep=ft.sleep, clock=ft.clock, now=ft.now)
+    with pytest.raises(api.ClickUpError) as caught:
+        call(client)
+    assert caught.value.reason == "not_allowed" and fake.requests == []
+
+
+# --- no delete anywhere ----------------------------------------------------------------------
+
+
+def test_there_is_no_delete_task_method_and_no_delete_literal_under_scripts():
+    assert not hasattr(api.Client, "delete_task")
+    assert literal_hits(SKILL / "scripts") == []
+
+
+def literal_hits(folder):
+    """Paths under ``folder`` that hold the HTTP method as a quoted string literal."""
+    import re
+
+    word = "DEL" + "ETE"  # spelled in two parts so this test file is not itself a hit
+    pattern = re.compile(rf"""["']{word}["']""")
+    hits = []
+    for path in sorted(folder.rglob("*")):
+        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
+            if pattern.search(path.read_text(encoding="utf-8")):
+                hits.append(path.relative_to(folder).as_posix())
+    return hits
+
+
+def test_the_delete_literal_scan_finds_a_planted_literal(tmp_path):
+    copy = tmp_path / "skill"
+    shutil.copytree(SKILL, copy, ignore=shutil.ignore_patterns("__pycache__"))
+    assert literal_hits(copy / "scripts") == []
+    planted = copy / "scripts" / "lib" / "other.py"
+    planted.write_text('METHOD = "DEL' + 'ETE"\n', encoding="utf-8")
+    assert literal_hits(copy / "scripts") == ["lib/other.py"]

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
