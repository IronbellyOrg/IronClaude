2e1feec1f1379b9de91c51f0d3d9eec7894f08a6
Review one task for spec compliance.

Task brief: ## Task 18: Detect asks written into files from `Write` and `Edit` records

Depends on: Task 17

In `src/superclaude/cli/sweep/asks.py` add `_file_asks(records, session_id, parse_time)` and call it from `detect_asks`, exactly as design section 3.2 step 6. Inputs are assistant `tool_use` blocks named `Write` (text is `input.content`) or `Edit` (text is `input.new_string`) with a string `input.file_path`. It qualifies when `ask_format.file_opt_in` finds `ask_format: <n>` in the leading frontmatter (any file name; an unknown version still counts and carries `unknown_version`), or the legacy form holds (path ends `.md`, leading frontmatter holds `needs_human_decision: true`, its `status` is not `RESOLVED`, the body has a `## Question` heading whose section is the question, flag `legacy_form`); a leading `ask_status: answered` line mints nothing. A reflect `REPORT.md` header, a `return-contract.yaml` and a tasklist with a `## Reflect Verdict State` section mint nothing. Pair each tool use with its result as the dispatch detector does (`asks.py:283-291`): an error result is not an ask, a result whose text holds the prefix `ask-format:` (a hook denial) is not an ask, no result gives the flag `delivery_unknown`. A later human reply settles it (`asks.py:118-121`). The id is `ask1:<session>:tu:<tool use id>#<n>` with `n` counting blocks in that tool input from 0 (`#0` always written); `kind` is `file`; `question` is the block text from the marker line; `source_path` is `input.file_path`. The detector reads only records already parsed from the transcript tail: no file, folder or Orca call.

Acceptance criteria:
- New tests in `tests/sweep/test_asks.py` pass: a `Write` with the opt-in line (also a non-`.md` name), an `Edit` whose `new_string` itself holds the opt-in, the legacy form, the three negative fixtures (no ask), `ask_status: answered` (no ask), an error result and a hook-denied result (no ask), a missing result (ask with `delivery_unknown`), and one `Write` with two blocks giving two asks `#0` and `#1`.
- A `Write` or `Edit` whose content holds the opt-in line but no live marker block, and is not the legacy form, mints no ask.
- Existing marker, selection and dispatch ids are byte-identical (the golden test of Task 15 passes).

AC ids (source order):
T18.AC1: New tests in `tests/sweep/test_asks.py` pass: a `Write` with the opt-in line (also a non-`.md` name), an `Edit` whose `new_string` itself holds the opt-in, the legacy form, the three negative fixtures (no ask), `ask_status: answered` (no ask), an error result and a hook-denied result (no ask), a missing result (ask with `delivery_unknown`), and one `Write` with two blocks giving two asks `#0` and `#1`.
T18.AC2: A `Write` or `Edit` whose content holds the opt-in line but no live marker block, and is not the legacy form, mints no ask.
T18.AC3: Existing marker, selection and dispatch ids are byte-identical (the golden test of Task 15 passes).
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
Start sha: 2e1feec1f1379b9de91c51f0d3d9eec7894f08a6
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index 6a71358d9..7336c55b4 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -347,6 +347,126 @@ def _dispatch_asks(
     ]
 
 
+_KNOWN_ASK_FORMAT = "1"
+_REFLECT_STATE = re.compile(r"^## Reflect Verdict State\b", re.MULTILINE)
+_QUESTION_HEADING = re.compile(r"^## Question[ \t]*$", re.MULTILINE)
+
+
+def _split_frontmatter(text: str) -> tuple[list[str], str]:
+    """``(leading frontmatter lines, body)``; no leading frontmatter gives ``([], text)``."""
+    lines = text.lstrip("\ufeff").splitlines()
+    i = 0
+    while i < len(lines) and not lines[i].strip():
+        i += 1
+    if i >= len(lines) or lines[i].strip() != "---":
+        return [], text
+    for j in range(i + 1, len(lines)):
+        if lines[j].strip() == "---":
+            return lines[i + 1 : j], "\n".join(lines[j + 1 :])
+    return [], text
+
+
+def _front_value(front: list[str], key: str) -> str | None:
+    for ln in front:
+        m = re.match(rf"^{re.escape(key)}:[ \t]*(.*?)[ \t]*$", ln)
+        if m:
+            return m.group(1).strip("\"'")
+    return None
+
+
+def _file_blocks(path: str, text: str) -> tuple[list[str], tuple[str, ...]]:
+    """``(question texts, flags)`` of the asks a file write holds; ``([], ())`` when it holds none.
+
+    A file qualifies with an ``ask_format:`` line in its leading frontmatter (any file name) or in
+    the legacy form (``.md``, ``needs_human_decision: true``, a ``## Question`` section, status not
+    ``RESOLVED``). ``ask_status: answered`` mints nothing, and neither does a Reflect tasklist.
+    """
+    front, body = _split_frontmatter(text)
+    if (_front_value(front, "ask_status") or "").lower() == "answered":
+        return [], ()
+    version = ask_format.file_opt_in(text)
+    if version is not None:
+        flags = () if version == _KNOWN_ASK_FORMAT else ("unknown_version",)
+        return ask_format.blocks(body), flags
+    if (
+        path.endswith(".md")
+        and (_front_value(front, "needs_human_decision") or "").lower() == "true"
+        and (_front_value(front, "status") or "").upper() != "RESOLVED"
+        and not _REFLECT_STATE.search(body)
+    ):
+        m = _QUESTION_HEADING.search(body)
+        if m:
+            rest = body[m.end() :]
+            section = re.split(r"^## ", rest, maxsplit=1, flags=re.MULTILINE)[0].strip()
+            if section:
+                return [section], ("legacy_form",)
+    return [], ()
+
+
+def _file_asks(
+    records: list[dict], session_id: str, parse_time: ParseTime
+) -> list[AskEvidence]:
+    """Asks written into a file by a ``Write`` (``input.content``) or ``Edit`` (``input.new_string``).
+
+    Id ``tu:<tool use id>#<n>`` with ``n`` counting the blocks of that tool input from 0. An error
+    result and a hook denial (``ask-format:`` in the result) are not asks; no result yet gives the
+    flag ``delivery_unknown``; a later person's reply settles it. Only records already parsed are read.
+    """
+    results: dict[str, dict] = {}
+    for r in records:
+        if r["type"] == "user":
+            for b in _blocks(r):
+                tid = b.get("tool_use_id")
+                if b.get("type") == "tool_result" and isinstance(tid, str):
+                    results.setdefault(tid, b)
+    asks: list[AskEvidence] = []
+    for k, record in enumerate(records):
+        if record["type"] != "assistant" or any(
+            _is_human_reply(r) for r in records[k + 1 :]
+        ):
+            continue
+        for b in _blocks(record):
+            tool_input = b.get("input")
+            tid = b.get("id")
+            if (
+                b.get("type") != "tool_use"
+                or b.get("name") not in ("Write", "Edit")
+                or not isinstance(tool_input, dict)
+                or not isinstance(tid, str)
+                or not isinstance(tool_input.get("file_path"), str)
+            ):
+                continue
+            text = tool_input.get("content" if b["name"] == "Write" else "new_string")
+            if not isinstance(text, str):
+                continue
+            questions, flags = _file_blocks(tool_input["file_path"], text)
+            if not questions:
+                continue
+            result = results.get(tid)
+            if result is not None and (
+                result.get("is_error") or "ask-format:" in _result_text(result)
+            ):
+                continue
+            if result is None:
+                flags = (*flags, "delivery_unknown")
+            moved_on = any(r["type"] == "assistant" for r in records[k + 1 :])
+            for n, question in enumerate(questions):
+                asks.append(
+                    AskEvidence(
+                        ask_id=f"ask1:{session_id}:tu:{tid}#{n}",
+                        kind="file",
+                        question=question,
+                        record_uuid=record["uuid"],
+                        tool_use_id=tid,
+                        record_ts=parse_time(record.get("timestamp")),
+                        moved_on=moved_on,
+                        source_path=tool_input["file_path"],
+                        quality=flags,
+                    )
+                )
+    return asks
+
+
 def has_human_reply(parsed: list[object]) -> bool:
     """True when the records hold a person's own reply.
 
@@ -401,7 +521,8 @@ def detect_asks(
     markers = [
         a for a in _marker_asks(records, session_id, parse_time) if not is_copy(a)
     ]
-    asks = _selection_asks(records, session_id, parse_time) + dispatch + markers
+    files = _file_asks(records, session_id, parse_time)
+    asks = _selection_asks(records, session_id, parse_time) + dispatch + markers + files
     return tuple(
         sorted(asks, key=lambda a: (a.record_ts is None, a.record_ts, a.ask_id))
     )
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index d4b2d6485..8bd10728e 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -1196,3 +1196,166 @@ def test_the_dispatch_detector_keeps_answered_asks_for_the_shared_reader(tmp_pat
     assert [
         a.tool_use_id for a in sweep_asks._dispatch_asks(records, SID, lambda _: None)
     ] == ["toolu_B"]
+
+
+# --- asks written into files (issue 1298, Task 18) -----------------------------------------------------
+
+FILE_BLOCK = (
+    "DECISION NEEDED: Which rollout order should the release train use?\n"
+    "Category: open-decision\n"
+    "Context: Two orders are possible and the team has not chosen one yet.\n"
+    "Options:\n"
+    "- First: ship the sweep part before the hook part\n"
+    "- Second: ship the hook part before the sweep part\n"
+    "Recommend: First (Agent triage): the sweep part is the safer start\n"
+    "Evidence: src/superclaude/cli/sweep/asks.py"
+)
+OPTED_IN = (
+    "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: x\n\n"
+    + FILE_BLOCK
+    + "\n"
+)
+
+
+def _write(
+    tid: str, path: str, content: str, ts: str = "2026-12-02T10:00:00.000Z"
+) -> dict:
+    block = {
+        "type": "tool_use",
+        "id": tid,
+        "name": "Write",
+        "input": {"file_path": path, "content": content},
+    }
+    return _rec("assistant", [block], ts)
+
+
+def _edit(tid: str, path: str, new_string: str) -> dict:
+    block = {
+        "type": "tool_use",
+        "id": tid,
+        "name": "Edit",
+        "input": {"file_path": path, "old_string": "x", "new_string": new_string},
+    }
+    return _rec("assistant", [block], "2026-12-02T10:00:00.000Z")
+
+
+def _file_asks(tmp_path, records):
+    return [a for a in _tail(tmp_path, records).asks if a.kind == "file"]
+
+
+@pytest.mark.parametrize("path", [".dev/holds/hold-1.md", ".dev/holds/hold-1.txt"])
+def test_a_write_with_the_opt_in_line_is_a_file_ask_whatever_its_name(tmp_path, path):
+    records = [_write("toolu_W", path, OPTED_IN), _result("toolu_W")]
+    (ask,) = _file_asks(tmp_path, records)
+    assert ask.ask_id == f"ask1:{SID}:tu:toolu_W#0"
+    assert ask.source_path == path and ask.quality == ()
+    assert ask.question.startswith("DECISION NEEDED: Which rollout order")
+
+
+def test_an_edit_whose_new_string_holds_the_opt_in_is_a_file_ask(tmp_path):
+    records = [_edit("toolu_E", "hold.md", OPTED_IN), _result("toolu_E")]
+    (ask,) = _file_asks(tmp_path, records)
+    assert ask.ask_id == f"ask1:{SID}:tu:toolu_E#0" and ask.source_path == "hold.md"
+
+
+def test_the_legacy_file_form_is_a_file_ask_with_the_legacy_flag(tmp_path):
+    text = "---\nneeds_human_decision: true\nstatus: OPEN\n---\n\n# Hold\n\n## Question\n\nMay we ship on Friday?\n\n## Notes\n\nnone\n"
+    records = [_write("toolu_L", "holds/hold.md", text), _result("toolu_L")]
+    (ask,) = _file_asks(tmp_path, records)
+    assert ask.question == "May we ship on Friday?" and ask.quality == ("legacy_form",)
+
+
+@pytest.mark.parametrize(
+    "path,text",
+    [
+        (
+            "REPORT.md",
+            "# Reflect report\n\n```yaml\nstatus: needs_human_decision\n```\n\n## Question\n\nx?\n",
+        ),
+        ("return-contract.yaml", "status: partial\nneeds_human_decision: true\n"),
+        (
+            "tasklist.md",
+            "---\nneeds_human_decision: true\n---\n\n## Reflect Verdict State\n\nx\n\n## Question\n\nx?\n",
+        ),
+        (
+            "hold.md",
+            "---\nneeds_human_decision: true\nstatus: RESOLVED\n---\n\n## Question\n\nx?\n",
+        ),
+        (
+            "hold.md",
+            "---\nask_format: 1\nask_status: answered\n---\n\n" + FILE_BLOCK + "\n",
+        ),
+        ("hold.md", "---\nask_format: 1\n---\n\nNo block here, only prose.\n"),
+        ("notes.md", "Plain notes with no frontmatter and no marker.\n"),
+    ],
+    ids=[
+        "reflect-report",
+        "return-contract",
+        "reflect-tasklist",
+        "legacy-resolved",
+        "ask-status-answered",
+        "opt-in-without-a-block",
+        "no-frontmatter",
+    ],
+)
+def test_files_that_are_not_asks_mint_none(tmp_path, path, text):
+    records = [_write("toolu_N", path, text), _result("toolu_N")]
+    assert _file_asks(tmp_path, records) == []
+
+
+def test_an_error_result_and_a_hook_denial_are_not_file_asks(tmp_path):
+    error = _rec(
+        "user",
+        [
+            {
+                "type": "tool_result",
+                "tool_use_id": "toolu_A",
+                "content": "boom",
+                "is_error": True,
+            }
+        ],
+        "2026-12-02T10:01:00.000Z",
+    )
+    assert _file_asks(tmp_path, [_write("toolu_A", "h.md", OPTED_IN), error]) == []
+    denied = _rec(
+        "user",
+        [
+            {
+                "type": "tool_result",
+                "tool_use_id": "toolu_B",
+                "content": "ask-format: this question does not match",
+            }
+        ],
+        "2026-12-02T10:01:00.000Z",
+    )
+    assert _file_asks(tmp_path, [_write("toolu_B", "h.md", OPTED_IN), denied]) == []
+
+
+def test_a_write_with_no_result_yet_is_a_file_ask_with_delivery_unknown(tmp_path):
+    (ask,) = _file_asks(tmp_path, [_write("toolu_P", "h.md", OPTED_IN)])
+    assert ask.quality == ("delivery_unknown",)
+
+
+def test_an_unknown_ask_format_version_still_counts_and_is_flagged(tmp_path):
+    text = OPTED_IN.replace("ask_format: 1", "ask_format: 2")
+    records = [_write("toolu_V", "h.md", text), _result("toolu_V")]
+    (ask,) = _file_asks(tmp_path, records)
+    assert ask.quality == ("unknown_version",)
+
+
+def test_one_write_with_two_blocks_gives_two_asks(tmp_path):
+    second = FILE_BLOCK.replace("rollout order", "rollback plan")
+    text = "---\nask_format: 1\n---\n\n" + FILE_BLOCK + "\n\n" + second + "\n"
+    records = [_write("toolu_T", "h.md", text), _result("toolu_T")]
+    asks = _file_asks(tmp_path, records)
+    assert [a.ask_id.rsplit("#", 1)[1] for a in asks] == ["0", "1"]
+    assert "rollback plan" in asks[1].question
+
+
+def test_a_later_person_reply_settles_a_file_ask(tmp_path):
+    records = [
+        _write("toolu_S", "h.md", OPTED_IN),
+        _result("toolu_S"),
+        _text("user", "Take the first order.", ts="2026-12-02T10:30:00.000Z"),
+    ]
+    assert _file_asks(tmp_path, records) == []


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task adds `_file_asks` and its helpers (`_split_frontmatter`, `_front_value`, `_file_blocks`) to src/superclaude/cli/sweep/asks.py and one call in `detect_asks` (`files = _file_asks(...)`, added to the sorted list); no existing function changes. Dependents: `detect_asks` keeps its signature and return type; probes.py receives the same tuple of `AskEvidence`, now possibly with `kind="file"`; the report builder reads `ask.kind` as a string and prints `source_path` only after Task 20, so a file ask reaches the report like the other kinds. The detector reads only the records already parsed (no file, folder or Orca call). Tests added to tests/sweep/test_asks.py: a Write with the opt-in line (a `.md` and a `.txt` name), an Edit whose new_string holds the opt-in, the legacy form, seven negative cases (reflect REPORT.md header, return contract, Reflect tasklist, legacy RESOLVED, `ask_status: answered`, opt-in without a block, no frontmatter), an error result, a hook-denied result, a missing result (delivery_unknown), an unknown version, one Write with two blocks (`#0` and `#1`) and a later person's reply. The golden test of Task 15 still passes unchanged (existing marker, selection and dispatch ids and hashes are byte-identical). `uv run ruff check` passes on both files; `uv run pytest tests/sweep tests/asks tests/engine tests/cli/test_ask_format.py tests/skills/test_turn_end_marker.py -q` gives 2041 passed.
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
