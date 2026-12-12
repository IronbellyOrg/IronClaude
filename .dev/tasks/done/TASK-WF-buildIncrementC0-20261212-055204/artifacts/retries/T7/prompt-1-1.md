29c548b6bd322e5e79b6356ff5a92ec25afd61ac
Review one task for spec compliance.

Task brief: ## Task 7: Write `test_request_parity.py`

Depends on: Task 4

Create `tests/skills/iteration_clickup/test_request_parity.py` following design section 16, row `test_request_parity.py`. One `FakeClickUp` instance (Task 2) serves both `clickup_claim.py`'s `request` (loaded from `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` by path as `tests/skills/test_clickup_claim.py` lines 24 to 30 do, with `urllib.request.urlopen` patched and `time.sleep` faked) and `Client.request` (as `transport=`, with fake `sleep`, `clock` and `now`): the same reason word for 401, 403, two 429s on a `GET`, 404, a network error and a bad body. A second group runs the work report script's `call()` on the behaviors all three share, by outcome and call count and not by reason word, because `call()` has no reason words: the token only in the `Authorization` header and never in an error; a 401, 403 or 404 is final after one call; a `POST` that times out or gets a 5xx is sent once; a `GET` 429 then a success returns the body after two calls (`time.sleep` faked). Load that script from `~/.claude/skills/agent-work-report-protocol/scripts/clickup.py` with a stand-in `common` module placed in `sys.modules` (the script's own `common.py` reads that skill's `config.json` on import, its line 17), and skip with a stated reason when the file is absent (that skill ships from the IronFlow repository and CI does not hold it). Where the helper differs on purpose (a 429 on a `POST`, retried by `call()` and never by `Client`), assert the difference in a case named for it, so the stricter rule is pinned.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_clickup/test_request_parity.py -v` (under the `env -u` prefix) passes; the work-report group passes when the installed file exists and shows as skipped, with the reason, when it does not.
- The cases make no network call, set no real token (a made-up sentinel only) and leave `clickup_claim.py` and `tests/skills/test_clickup_claim.py` unchanged.

AC ids (in source order):
T7.AC1: `uv run pytest tests/skills/iteration_clickup/test_request_parity.py -v` (under the `env -u` prefix) passes; the work-report group passes when the installed file exists and shows as skipped, with the reason, when it does not.
T7.AC2: The cases make no network call, set no real token (a made-up sentinel only) and leave `clickup_claim.py` and `tests/skills/test_clickup_claim.py` unchanged.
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
Start sha: 29c548b6bd322e5e79b6356ff5a92ec25afd61ac
Diff against the start snapshot: diff --git a/tests/skills/iteration_clickup/test_request_parity.py b/tests/skills/iteration_clickup/test_request_parity.py
new file mode 100644
index 000000000..3c3dc6330
--- /dev/null
+++ b/tests/skills/iteration_clickup/test_request_parity.py
@@ -0,0 +1,236 @@
+"""Parity of ``Client.request`` with the two other ClickUp clients (design section 16).
+
+One ``FakeClickUp`` instance serves both ``clickup_claim.py``'s ``request`` (by patching
+``urllib.request.urlopen``, as ``tests/skills/test_clickup_claim.py`` does) and
+``Client.request`` (as ``transport=``): the same reason word for the same answer. A second
+group runs the work report script's ``call()`` on the behaviours all three share, by outcome
+and call count, because ``call()`` has no reason words. Where the helper differs on purpose
+the difference is pinned in a case named for it.
+
+Every value is made up and every wait is faked: no real wait and no socket.
+"""
+
+import importlib.util
+import sys
+import types
+from pathlib import Path
+
+import pytest
+
+from .fake_clickup import BAD_BODY, TIMEOUT, URLERROR, FakeClickUp, http
+from .loader import REPO, load_api
+
+api = load_api()
+
+TOKEN = "sentinel-made-up-token"
+NOW = 1_000_000.0
+CLAIM_SCRIPT = (
+    REPO / "src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py"
+)
+WORK_REPORT_SCRIPT = (
+    Path.home() / ".claude/skills/agent-work-report-protocol/scripts/clickup.py"
+)
+
+
+def load_by_path(name, path):
+    spec = importlib.util.spec_from_file_location(name, path)
+    module = importlib.util.module_from_spec(spec)
+    spec.loader.exec_module(module)
+    return module
+
+
+claim = load_by_path("parity_clickup_claim", CLAIM_SCRIPT)
+
+
+@pytest.fixture
+def token(monkeypatch):
+    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)
+
+
+class Waits:
+    """Fake ``sleep`` that records the waits and moves a fake ``now`` with them."""
+
+    def __init__(self):
+        self.sleeps = []
+        self.epoch = NOW
+
+    def sleep(self, seconds):
+        self.sleeps.append(seconds)
+        self.epoch += seconds
+
+    def now(self):
+        return self.epoch
+
+
+def make_fake(forced=None):
+    return FakeClickUp(
+        routes={
+            ("GET", "/user"): {"user": {"id": 9000001}},
+            ("POST", "/task/{task_id}/comment"): {"id": "comm0001"},
+        },
+        forced=forced,
+    )
+
+
+def via_claim(monkeypatch, fake, method="GET", path="/user", body=None):
+    """What ``clickup_claim.request`` gives for ``fake``: ``(body or reason, call count)``."""
+    waits = Waits()
+    monkeypatch.setattr(claim.urllib.request, "urlopen", fake)
+    monkeypatch.setattr(claim.time, "sleep", waits.sleep)
+    try:
+        result = claim.request(method, claim.API + path, TOKEN, body)
+    except claim.ClickUpError as error:
+        result = error.reason
+    return result, len(fake.requests)
+
+
+def via_client(fake, method="GET", path="/user", body=None):
+    """What ``Client.request`` gives for ``fake``: ``(body or reason, call count)``."""
+    waits = Waits()
+    client = api.Client(transport=fake, sleep=waits.sleep, now=waits.now)
+    client.allow({("POST", "/task/task0001/comment")})
+    try:
+        result = client.request(method, path, body)
+    except api.ClickUpError as error:
+        result = error.reason
+    return result, len(fake.requests)
+
+
+# --- group 1: Client.request against clickup_claim.request, one fake serving both ---------
+
+SHARED = [
+    ("401", [http(401)], "auth", 1),
+    ("403", [http(403)], "auth", 1),
+    ("two 429s", [http(429), http(429)], "rate_limited", 2),
+    ("404", [http(404)], "http_404", 1),
+    ("a network error", [URLERROR], "network", 1),
+    ("a timeout", [TIMEOUT], "network", 1),
+    ("a bad body", [BAD_BODY], "bad_response", 1),
+]
+
+
+@pytest.mark.parametrize(
+    "name, forced, reason, calls", SHARED, ids=[s[0] for s in SHARED]
+)
+def test_both_clients_give_the_same_reason_word_for_the_same_answer(
+    token, monkeypatch, name, forced, reason, calls
+):
+    # the passing case beside it: a plain answer is the same body from both
+    assert via_claim(monkeypatch, make_fake()) == ({"user": {"id": 9000001}}, 1)
+    assert via_client(make_fake()) == ({"user": {"id": 9000001}}, 1)
+
+    assert via_claim(monkeypatch, make_fake(list(forced))) == (reason, calls)
+    assert via_client(make_fake(list(forced))) == (reason, calls)
+
+
+def test_a_get_429_then_success_is_the_same_body_after_two_calls_from_both(
+    token, monkeypatch
+):
+    forced = [http(429, **{"Retry-After": "2"})]
+    assert via_claim(monkeypatch, make_fake(list(forced))) == (
+        {"user": {"id": 9000001}},
+        2,
+    )
+    assert via_client(make_fake(list(forced))) == ({"user": {"id": 9000001}}, 2)
+
+
+def test_the_token_is_only_in_the_authorization_header_for_both(token, monkeypatch):
+    for run in (lambda f: via_claim(monkeypatch, f), via_client):
+        fake = make_fake([http(500, **{"X-Leak": TOKEN})])
+        result, _ = run(fake)
+        assert TOKEN not in str(result)
+        assert TOKEN not in repr(
+            fake.requests
+        )  # the fake keeps only that a header was sent
+        assert fake.requests[0]["has_auth"] is True
+
+
+# --- group 2: the work report script's call() on the behaviours all three share --------------
+
+
+@pytest.fixture
+def work_report(monkeypatch):
+    """The installed work report script, loaded with a stand-in ``common`` module (its own
+    ``common.py`` reads that skill's ``config.json`` on import)."""
+    if not WORK_REPORT_SCRIPT.is_file():
+        pytest.skip(
+            f"{WORK_REPORT_SCRIPT} is absent: the work report skill ships from the "
+            "IronFlow repository and is not installed here"
+        )
+    stand_in = types.ModuleType("common")
+    stand_in.CONFIG = {"person": "Test Person"}
+    stand_in.QUIET_REASON = "quiet"
+    stand_in.read_json = lambda path, default=None: default
+    stand_in.state_dir = lambda: Path("/nonexistent-state-dir")
+    stand_in.write_json = lambda path, value: None
+    monkeypatch.setitem(sys.modules, "common", stand_in)
+    module = load_by_path("parity_work_report_clickup", WORK_REPORT_SCRIPT)
+    waits = Waits()
+    monkeypatch.setattr(module.time, "sleep", waits.sleep)
+    module.waits = waits
+    return module
+
+
+def via_call(module, monkeypatch, fake, method="GET", path="/v2/user", body=None):
+    """What the script's ``call`` gives for ``fake``: ``(body or "error", call count)``."""
+    monkeypatch.setattr(module.urllib.request, "urlopen", fake)
+    try:
+        result = module.call(method, path, body)
+    except module.ClickUpError as error:
+        assert TOKEN not in str(error)
+        result = "error"
+    return result, len(fake.requests)
+
+
+def test_work_report_call_sends_the_token_only_in_the_header(
+    token, monkeypatch, work_report
+):
+    fake = make_fake()
+    assert via_call(work_report, monkeypatch, fake) == ({"user": {"id": 9000001}}, 1)
+    assert fake.requests[0]["has_auth"] is True
+    assert TOKEN not in repr(fake.requests)
+
+
+@pytest.mark.parametrize("status", [401, 403, 404])
+def test_work_report_call_treats_a_401_403_or_404_as_final_after_one_call(
+    token, monkeypatch, work_report, status
+):
+    assert via_call(work_report, monkeypatch, make_fake([http(status)])) == ("error", 1)
+    # and so does Client.request (the same outcome and call count)
+    assert via_client(make_fake([http(status)]))[1] == 1
+
+
+@pytest.mark.parametrize("failure", [TIMEOUT, http(500)], ids=["timeout", "5xx"])
+def test_work_report_call_sends_a_post_that_failed_once(
+    token, monkeypatch, work_report, failure
+):
+    post = ("POST", "/v2/task/task0001/comment", {"comment_text": "x"})
+    assert via_call(work_report, monkeypatch, make_fake([failure]), *post) == (
+        "error",
+        1,
+    )
+    client_post = ("POST", "/task/task0001/comment", {"comment_text": "x"})
+    assert via_client(make_fake([failure]), *client_post)[1] == 1
+
+
+def test_work_report_call_retries_a_get_429_and_returns_the_body_after_two_calls(
+    token, monkeypatch, work_report
+):
+    fake = make_fake([http(429)])
+    assert via_call(work_report, monkeypatch, fake) == ({"user": {"id": 9000001}}, 2)
+    assert work_report.waits.sleeps  # it waited (faked) before the retry
+
+
+def test_a_429_on_a_post_is_retried_by_call_and_never_by_client(
+    token, monkeypatch, work_report
+):
+    # the one place the helper is stricter on purpose (design section 14, rule 4): a 429 on
+    # a POST is retried by the work report script's call() and is not by Client
+    forced = [http(429, **{"Retry-After": "1"})]
+    post_script = ("POST", "/v2/task/task0001/comment", {"comment_text": "x"})
+    result, calls = via_call(
+        work_report, monkeypatch, make_fake(list(forced)), *post_script
+    )
+    assert (result, calls) == ({"id": "comm0001"}, 2)
+    post_client = ("POST", "/task/task0001/comment", {"comment_text": "x"})
+    assert via_client(make_fake(list(forced)), *post_client) == ("rate_limited", 1)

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
