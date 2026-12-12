71283001cbb327081c4e7aeb154928e42764afbc
Review one task for spec compliance.

Task brief: ## Task 8: Write the read part of `test_live_smoke.py`

Depends on: Task 6

Create `tests/skills/iteration_clickup/test_live_smoke.py` for the read probe only (section 16 row `test_live_smoke.py`, first clause; the write probe and the cleanup belong to the write half and are not written). The one test is opt-in: it is skipped, with a stated reason, unless the environment variable `ITERCLICK_LIVE_READ` is set to `1`, and it also needs the token variable set and the path of a team file in `ITERCLICK_LIVE_CONFIG`; with those present it runs `iterclick.main` against the real transport into a temporary `--out` folder and asserts only that the output is `ITERCLICK probe ok`, that every request made was a `GET`, and that the written files pass the same scrub checks as `test_probe_read.py`. It is the one module the `conftest.py` guard of Task 2 leaves alone. It uses no `pytest.mark` that is not already registered (the repository runs `--strict-markers`); use `pytest.mark.skipif`. Every run of this plan uses the `env -u` prefix of the Constraints, which removes all three variables, so the test is reported as skipped; the `ITERCLICK_LIVE_*` names are this plan's choice, and Task 9 records them as a deviation.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_clickup/test_live_smoke.py -v` (under the `env -u` prefix) reports the test as skipped with its reason and no failure.
- The file contains no write call, no `--scratch-list` and no `--cleanup`, and sets no token value.

AC ids (in source order):
T8.AC1: `uv run pytest tests/skills/iteration_clickup/test_live_smoke.py -v` (under the `env -u` prefix) reports the test as skipped with its reason and no failure.
T8.AC2: The file contains no write call, no `--scratch-list` and no `--cleanup`, and sets no token value.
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
Start sha: 71283001cbb327081c4e7aeb154928e42764afbc
Diff against the start snapshot: diff --git a/tests/skills/iteration_clickup/test_live_smoke.py b/tests/skills/iteration_clickup/test_live_smoke.py
new file mode 100644
index 000000000..a03267ec5
--- /dev/null
+++ b/tests/skills/iteration_clickup/test_live_smoke.py
@@ -0,0 +1,115 @@
+"""The opt-in live smoke test of the read probe (design section 16, first clause).
+
+Skipped, with a stated reason, unless all three are set in the environment: the opt-in
+``ITERCLICK_LIVE_READ=1``, the ClickUp token variable, and ``ITERCLICK_LIVE_CONFIG`` (the
+path of a team file). With them present it runs the read probe against the real ClickUp
+into a temporary folder and checks only that the one line is ``ITERCLICK probe ok``, that
+every request was a ``GET``, and that every written file passes the same scrub rule as
+``test_probe_read.py``. The read options that record facts (a parent task, two subtask
+ids) are not passed here: the owner runs the verb by hand with them.
+
+This is the one module the guard of ``conftest.py`` leaves alone (it must see those
+variables and a real socket). It writes nothing and sets no token value. The write probe
+and its cleanup belong to the write half and are not here. The static cases at the end
+make no call.
+"""
+
+import json
+import os
+import urllib.request
+from pathlib import Path
+
+import pytest
+
+from . import idrules
+from .loader import load_api, load_iterclick
+
+api = load_api()
+iterclick = load_iterclick()
+
+TOKEN_VARIABLE = "CLICKUP_API_TOKEN"
+OPT_IN = "ITERCLICK_LIVE_READ"
+CONFIG_VARIABLE = "ITERCLICK_LIVE_CONFIG"
+SKIP_REASON = (
+    f"the live read probe is opt-in: set {OPT_IN}=1, the ClickUp token variable and "
+    f"{CONFIG_VARIABLE} (the path of a team file)"
+)
+
+
+def opted_in(environ):
+    """True only when the opt-in is exactly ``1`` and the token and the team file path are set."""
+    return (
+        environ.get(OPT_IN) == "1"
+        and bool((environ.get(TOKEN_VARIABLE) or "").strip())
+        and bool((environ.get(CONFIG_VARIABLE) or "").strip())
+    )
+
+
+class RecordingUrlopen:
+    """The real ``urlopen``, recording the method of every request it sends."""
+
+    def __init__(self):
+        self.methods = []
+
+    def __call__(self, req, timeout=None):
+        self.methods.append(req.get_method())
+        return urllib.request.urlopen(req, timeout=timeout)
+
+
+@pytest.mark.skipif(not opted_in(os.environ), reason=SKIP_REASON)
+def test_the_live_read_probe_reads_only_and_writes_scrubbed_files(capsys, tmp_path):
+    transport = RecordingUrlopen()
+    out = tmp_path / "live"
+    code = iterclick.main(
+        ["probe", "--config", os.environ[CONFIG_VARIABLE], "--out", str(out)],
+        transport=transport,
+    )
+    lines = capsys.readouterr().out.strip().splitlines()
+    assert code == 0 and len(lines) == 1, lines
+    assert lines[0].startswith("ITERCLICK probe ok")
+    assert transport.methods and set(transport.methods) == {"GET"}
+    written = sorted(p for p in out.rglob("*.json"))
+    assert written
+    for path in written:
+        found = idrules.problems(json.loads(path.read_text(encoding="utf-8")))
+        assert found == [], (path.name, found)
+
+
+# --- static cases: the gate and the shape of this file; none makes a call ---------------------
+
+
+@pytest.mark.parametrize(
+    "environ",
+    [
+        {},
+        {OPT_IN: "1"},
+        {OPT_IN: "1", TOKEN_VARIABLE: "x"},
+        {OPT_IN: "1", CONFIG_VARIABLE: "/some/team.json"},
+        {TOKEN_VARIABLE: "x", CONFIG_VARIABLE: "/some/team.json"},
+        {OPT_IN: "0", TOKEN_VARIABLE: "x", CONFIG_VARIABLE: "/some/team.json"},
+        {OPT_IN: "true", TOKEN_VARIABLE: "x", CONFIG_VARIABLE: "/some/team.json"},
+        {OPT_IN: "1", TOKEN_VARIABLE: " ", CONFIG_VARIABLE: "/some/team.json"},
+        {OPT_IN: "1", TOKEN_VARIABLE: "x", CONFIG_VARIABLE: ""},
+    ],
+)
+def test_the_opt_in_needs_all_three_variables_and_exactly_one(environ):
+    assert opted_in(environ) is False
+    # the passing case beside it
+    assert opted_in(
+        {OPT_IN: "1", TOKEN_VARIABLE: "x", CONFIG_VARIABLE: "/some/team.json"}
+    )
+
+
+def test_this_file_holds_no_write_call_and_no_write_half_option():
+    text = Path(__file__).read_text(encoding="utf-8")  # this very file
+    # the forbidden words are spelled in two parts so that this scan does not find itself
+    forbidden = ["--scratch" + "-list", "--clean" + "up", '"PO' + 'ST"', '"P' + 'UT"']
+    forbidden += [
+        "p" + "k_",
+        "post_" + "comment",
+        "create_" + "task",
+        "update_" + "task",
+    ]
+    for word in forbidden:
+        assert word not in text, word
+    assert "CLICKUP" + "_API_TOKEN = " not in text  # no token value is set here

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
