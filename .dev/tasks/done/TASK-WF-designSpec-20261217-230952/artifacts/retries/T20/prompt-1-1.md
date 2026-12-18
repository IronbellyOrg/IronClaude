1f56f58c5ec23f44db3225d57e4c8c250c781077
Review one task for spec compliance.

Task brief: ## Task 20: Add the four fields to the report and the contract, and update the schema pins

Depends on: Task 19

In `src/superclaude/cli/sweep/report.py` add to each `asks[]` entry (`report.py:1037-1063`) the keys `source_path` (sanitised string or `None`), `quality` (list of sanitised ids), `repairs` (sanitised string or `None`) and `fields` (the parsed dict with every string sanitised, or `None`; a small helper may sanitise recursively). `report.py` may import only `models` from the sweep package, so it imports nothing new. In `src/superclaude/cli/sweep/contract.py` add `asks[].source_path`, `asks[].quality`, `asks[].repairs` and `asks[].fields` to `CONSUMED_FIELDS` (line 24). Update `tests/sweep/test_cli_contract.py` (the exact key set of `asks[]` at lines 1034-1048, using the file's own type syntax for a free-form object or `None`) and `tests/sweep/test_relay_contract.py` (the consumed-field pins), and add a report test that an ask with a source path, a quality list and a repair link is serialised with those keys.

Acceptance criteria:
- `uv run pytest tests/sweep/test_cli_contract.py tests/sweep/test_relay_contract.py tests/sweep/test_report.py tests/sweep/test_classify.py -v` passes, including the import-boundary test for `report.py` (`tests/sweep/test_classify.py:2432-2436`).
- `tests/observe/test_sweepfile.py` passes unchanged (the observer drops `asks` after parsing).

AC ids (source order):
T20.AC1: `uv run pytest tests/sweep/test_cli_contract.py tests/sweep/test_relay_contract.py tests/sweep/test_report.py tests/sweep/test_classify.py -v` passes, including the import-boundary test for `report.py` (`tests/sweep/test_classify.py:2432-2436`).
T20.AC2: `tests/observe/test_sweepfile.py` passes unchanged (the observer drops `asks` after parsing).
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: 1f56f58c5ec23f44db3225d57e4c8c250c781077
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/contract.py b/src/superclaude/cli/sweep/contract.py
index 1b6012e8a..d7117e67b 100644
--- a/src/superclaude/cli/sweep/contract.py
+++ b/src/superclaude/cli/sweep/contract.py
@@ -28,6 +28,10 @@ CONSUMED_FIELDS = (
     "asks[].question",
     "asks[].options",
     "asks[].project_key",
+    "asks[].source_path",  # issue 1298: the file a file ask was written to
+    "asks[].quality",
+    "asks[].repairs",
+    "asks[].fields",
     "ask_coverage.complete",
     "ask_coverage.unknown_rows",
     "ask_coverage.excluded_rows",  # issue 1285: row ids left out of ask coverage
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index 58a9026a9..20eddfe3f 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -7,13 +7,16 @@ publication of the report (the one write) lives in ``commands``, never here.
 
 JSON v1 key ``asks`` (issue 980, additive, schema_version stays 1): one object per open ask
 in the transcript tails read, oldest first, one entry per ask id. Keys: ``ask_id``,
-``kind`` (``marker``, ``selection`` or ``dispatch``), ``row_id`` (the session row that holds it),
+``kind`` (``marker``, ``selection``, ``dispatch`` or ``file``), ``row_id`` (the session row that holds it),
 ``question`` (sanitized, never cut), ``options`` (``[{"label", "description"}]`` in the order
 shown), ``record_time``, ``age_seconds``, ``past_limit`` (True when older than the 10 minute
 delivery limit of WORKER-CONTRACT.md S14, None when the age is unknown),
 ``past_degraded_limit`` (the same against the 15 minute degraded limit), ``moved_on``,
-``multi_select``, ``alias`` and ``project_key`` (the Claude project folder of the session's
-transcript, None without one). The dashboard of issues 409 and 716 reads this key.
+``multi_select``, ``alias``, ``project_key`` (the Claude project folder of the session's
+transcript, None without one) and, since issue 1298, ``source_path`` (the file a file ask was
+written to, else None), ``quality`` (the ids of the checks the ask failed, a list), ``repairs``
+(the id of the earlier ask this one repairs, else None) and ``fields`` (the parsed ask block with
+every string sanitized, else None). The dashboard of issues 409 and 716 reads this key.
 
 JSON v1 key ``safety_net`` (issue 980, additive): ``last_scan_at`` (when ``superclaude asks
 relay`` last finished a complete scan, None when none is recorded), ``limit_seconds`` (the
@@ -362,6 +365,17 @@ def _past_degraded_limit(age: int | None) -> bool | None:
     return None if age is None else age > ASK_DEGRADED_LIMIT_S
 
 
+def _sanitized(value: object) -> object:
+    """A parsed value with every string sanitized, lists and objects walked, other values kept."""
+    if isinstance(value, str):
+        return sanitize(value)
+    if isinstance(value, (list, tuple)):
+        return [_sanitized(v) for v in value]
+    if isinstance(value, dict):
+        return {sanitize(k): _sanitized(v) for k, v in value.items()}
+    return value
+
+
 def _options_text(options: tuple) -> str:
     return "; ".join(f"{i}. {label}" for i, (label, _) in enumerate(options, 1))
 
@@ -1053,6 +1067,12 @@ def to_json(
                 "moved_on": ask.moved_on,
                 "multi_select": ask.multi_select,
                 "alias": None if ask.alias is None else sanitize(ask.alias),
+                "source_path": (
+                    None if ask.source_path is None else sanitize(ask.source_path)
+                ),
+                "quality": [sanitize(q) for q in ask.quality],
+                "repairs": None if ask.repairs is None else sanitize(ask.repairs),
+                "fields": None if ask.fields is None else _sanitized(ask.fields),
                 # the Claude project folder of the session's transcript (None when the row
                 # has no transcript): lets the ask relay keep only its own project's asks
                 "project_key": (
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index 751641c26..c7a16e300 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -1045,6 +1045,12 @@ GOLDEN_V1 = {
             "multi_select": bool,
             "alias": (str, type(None)),
             "project_key": (str, type(None)),
+            # Issue 1298, additive: where a file ask was written, the checks it failed, the earlier
+            # ask it repairs and its parsed block (None, or a free-form object with string values).
+            "source_path": (str, type(None)),
+            "quality": [str],
+            "repairs": (str, type(None)),
+            "fields": (dict, type(None)),
         }
     ],
     # Issue 980, additive: the ask safety net's last complete scan, for the dashboard.
diff --git a/tests/sweep/test_relay_contract.py b/tests/sweep/test_relay_contract.py
index 1e8f3027b..a8a1e0d2a 100644
--- a/tests/sweep/test_relay_contract.py
+++ b/tests/sweep/test_relay_contract.py
@@ -155,6 +155,18 @@ TYPES = {
     "asks[].question": lambda v: isinstance(v, str),  # store.observe, format_body
     "asks[].options": _options_ok,  # store.observe, format_body
     "asks[].project_key": lambda v: v is None or isinstance(v, str),  # own_project_asks
+    "asks[].source_path": lambda v: (
+        v is None or isinstance(v, str)
+    ),  # store.observe, format_body
+    "asks[].quality": lambda v: (
+        isinstance(v, list) and all(isinstance(q, str) for q in v)
+    ),
+    "asks[].repairs": lambda v: (
+        v is None or isinstance(v, str)
+    ),  # store.observe, format_body
+    "asks[].fields": lambda v: (
+        v is None or isinstance(v, dict)
+    ),  # the dashboard, not the relay
     "ask_coverage.complete": lambda v: isinstance(v, bool),  # coverage_unknown
     "ask_coverage.unknown_rows": lambda v: isinstance(v, list),  # relay.send summary
     "ask_coverage.excluded_rows": lambda v: (
@@ -246,6 +258,10 @@ MUTATION_CLASS = {
     "asks[].question": "fail-open",  # recorded as None; the ask is still pending
     "asks[].options": "fail-open",  # recorded as []; the ask is still pending
     "asks[].project_key": "must-fail",
+    "asks[].source_path": "tolerated",  # issue 1298: read with .get; an older sweep omits it
+    "asks[].quality": "tolerated",
+    "asks[].repairs": "tolerated",
+    "asks[].fields": "tolerated",  # the store and the relay never read it
     "ask_coverage.complete": "fail-open",  # None is not True: coverage counts as unknown
     "ask_coverage.unknown_rows": "tolerated",
     "ask_coverage.excluded_rows": "tolerated",  # an older sweep excludes nothing
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index 604ace17b..70e5ed1e7 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -630,11 +630,43 @@ def test_marker_ask_is_listed_with_age_flag_and_the_question(ctx):
                 "multi_select": False,
                 "alias": None,
                 "project_key": None,  # this row has no transcript file
+                "source_path": None,
+                "quality": [],
+                "repairs": None,
+                "fields": None,
             }
         ]
     )
 
 
+def test_an_ask_with_a_source_path_a_quality_list_and_a_repair_link_is_serialised(ctx):
+    ask = an_ask(
+        ask_id="ask1:S1:tu:toolu_9#0",
+        kind="file",
+        source_path="/work/holds/hold-1.md",
+        quality=("T2", "unannounced"),
+        repairs="ask1:S1:rec:u-0#0",
+        fields={
+            "question": "Which order?",
+            "options": [{"label": "A", "effect": "ship it\x1b[31m"}],
+            "category": None,
+            "evidence": ["src/a.py"],
+        },
+    )
+    result = result_of(ctx, [ask_row("transcript:S1", ask)])
+    item = report.to_json(result, ctx, "/r.md")["asks"][0]
+    assert item["kind"] == "file"
+    assert item["source_path"] == "/work/holds/hold-1.md"
+    assert item["quality"] == ["T2", "unannounced"]
+    assert item["repairs"] == "ask1:S1:rec:u-0#0"
+    assert item["fields"]["category"] is None
+    assert item["fields"]["evidence"] == ["src/a.py"]
+    assert item["fields"]["options"][0]["label"] == "A"
+    assert (
+        "\x1b" not in item["fields"]["options"][0]["effect"]
+    )  # every string is sanitized
+
+
 def test_selection_ask_lists_every_option_in_order_and_is_inside_the_limit(ctx):
     ask = an_ask(
         ask_id="ask1:S2:tu:toolu_77",


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task adds four keys (`source_path`, `quality`, `repairs`, `fields`) to each `asks[]` entry of `to_json` in src/superclaude/cli/sweep/report.py, with a small recursive helper `_sanitized` (report.py still imports only `models`, `re` and `unicodedata`, so its import rule holds), updates the module docstring, adds the four paths to `CONSUMED_FIELDS` in src/superclaude/cli/sweep/contract.py, and updates the pins: the exact `asks[]` key set in tests/sweep/test_cli_contract.py, the reader types and mutation classes in tests/sweep/test_relay_contract.py (the four new paths are `tolerated`: nothing reads them yet and an older sweep omits them), the existing payload pin in tests/sweep/test_report.py, and a new report test that an ask with a source path, a quality list and a repair link is serialised with those keys and sanitised strings. Dependents: the readers of the asks keys are src/superclaude/cli/asks/relay.py and store.py (they read whole ask dicts and `.get`, so extra keys are harmless; Task 21 reads the new keys) and tests/observe/test_sweepfile.py (the observer drops `asks` after parsing), which passes unchanged. Extras: `uv run ruff check src/superclaude/cli/sweep tests/sweep` passes; `uv run pytest tests/sweep tests/observe tests/asks tests/engine tests/coord_watch tests/cli/test_ask_format.py -q` gives 4000 passed, which includes tests/sweep/test_classify.py with the import-boundary test for report.py.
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
