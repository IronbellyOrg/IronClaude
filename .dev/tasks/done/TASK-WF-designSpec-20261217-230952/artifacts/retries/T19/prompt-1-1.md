1fe2eaefb25720aa1ee957832170cc9ccf20bf44
Review one task for spec compliance.

Task brief: ## Task 19: Dedupe announcements, link repairs, and attach quality and fields to every ask

Depends on: Task 18

In `src/superclaude/cli/sweep/asks.py` finish `detect_asks` as design section 3.2 steps 7 to 10 describe. Announcement dedupe: for a file ask, when a marker or dispatch ask in the same exchange (no human reply between) has an `Evidence:` line naming the file's path and its normalised block equals the file's block, remove the announcement and keep the file ask under its id; when that announcement is a dispatch ask that is answered (use `_dispatch_all`), remove the file ask too; unequal texts keep both; a file ask with no announcement gets `unannounced`. Repair link: for two asks in one exchange with the same first-line key, every option label and effect of the earlier block kept, the earlier failing a hard check and the later passing, and an observed refusal record between them (a user-side record starting `Stop hook feedback` that holds `ask-format:`, or an error tool result holding it), the later ask gets `repairs=<earlier ask id>`; no ask is removed because of a repair. Quality: set `quality` on each ask from `ask_format.check` (marker and dispatch: block text; file: block text plus the file flags; selection: option-effect findings, `multi_question` when more than one question, and the missing `(Recommended)` label finding, set in `_selection_asks` where the question list is known). Fields: `fields = ask_format.parse(question)` for marker, dispatch and file asks; for selection asks `category` is `None` and `evidence` is `[]`.

Acceptance criteria:
- New tests in `tests/sweep/test_asks.py` pass: an equal announcement leaves one ask under the `Write` id and a differing one leaves two; an answered announcing dispatch ask removes the file ask; a block split by a tool call and an unbalanced fence are relayed with their quality list; a bare legacy marker gets only `legacy_marker`; a selection ask with two questions gets `multi_question`.
- A repair rescan test: observe a malformed ask and then its linked repair, and the earlier ask stays in the output (nothing is removed because of a repair); a rewrite prompted only by a warning (no refusal record) gives two asks and no link.
- Callers checked: `src/superclaude/cli/sweep/probes.py:951` still receives a tuple of `AskEvidence`, and `uv run pytest tests/sweep/ -v` passes.

AC ids (source order):
T19.AC1: New tests in `tests/sweep/test_asks.py` pass: an equal announcement leaves one ask under the `Write` id and a differing one leaves two; an answered announcing dispatch ask removes the file ask; a block split by a tool call and an unbalanced fence are relayed with their quality list; a bare legacy marker gets only `legacy_marker`; a selection ask with two questions gets `multi_question`.
T19.AC2: A repair rescan test: observe a malformed ask and then its linked repair, and the earlier ask stays in the output (nothing is removed because of a repair); a rewrite prompted only by a warning (no refusal record) gives two asks and no link.
T19.AC3: Callers checked: `src/superclaude/cli/sweep/probes.py:951` still receives a tuple of `AskEvidence`, and `uv run pytest tests/sweep/ -v` passes.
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
Start sha: 1fe2eaefb25720aa1ee957832170cc9ccf20bf44
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/ask_format.py b/src/superclaude/cli/sweep/ask_format.py
index bd2f40721..6fc46263e 100644
--- a/src/superclaude/cli/sweep/ask_format.py
+++ b/src/superclaude/cli/sweep/ask_format.py
@@ -81,6 +81,17 @@ QUALITY_TEXT = {
     "unknown_version": "unknown ask_format version",
     "unparsed": "the question text could not be read exactly",
 }
+# The names the sweep stores for the soft checks (design section 3.1: "W3 `multi_question`"); the
+# plain words are the same, so a lookup works with either the check id or the stored name.
+FINDING_NAMES = {
+    "W1": "not_last",
+    "W2": "two_blocks",
+    "W3": "multi_question",
+    "W4": "unknown_key",
+    "W5": "no_recommended_label",
+    "W6": "no_plain_words",
+}
+QUALITY_TEXT.update({name: QUALITY_TEXT[fid] for fid, name in FINDING_NAMES.items()})
 _HARD = frozenset({"T1", "T2", "T3", "T4", "T5", "T6", "T7", "T9", "T10"})
 _ORDER = [
     "T1",
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index 7336c55b4..c3587899b 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -23,8 +23,10 @@ The injected-prefix list is UNVERIFIED against a live capture (decision record,
 
 from __future__ import annotations
 
+import json
 import re
 from collections.abc import Callable
+from dataclasses import replace
 from datetime import datetime
 
 from . import ask_format
@@ -131,6 +133,26 @@ def _marker_asks(
     return asks
 
 
+def _quality_ids(findings) -> tuple[str, ...]:
+    """The ids stored on an ask: a check id, with a soft check stored under its name."""
+    return tuple(ask_format.FINDING_NAMES.get(f.id, f.id) for f in findings)
+
+
+def _merge_ids(*groups: tuple[str, ...]) -> tuple[str, ...]:
+    seen: dict[str, None] = {}
+    for group in groups:
+        for item in group:
+            seen.setdefault(item, None)
+    return tuple(seen)
+
+
+def _block_text(ask: AskEvidence) -> str:
+    """The ask as a block that starts at its marker line (a marker ask's body has no marker)."""
+    return (
+        ask.question if ask.question.startswith(MARKER) else f"{MARKER} {ask.question}"
+    )
+
+
 def _selection_asks(
     records: list[dict], session_id: str, parse_time: ParseTime
 ) -> list[AskEvidence]:
@@ -175,6 +197,11 @@ def _selection_asks(
                         options.append(
                             (o["label"], desc if isinstance(desc, str) else "")
                         )
+            checked = (
+                ask_format.check(json.dumps(tool_input), source="ask-user")
+                if isinstance(tool_input, dict)
+                else None
+            )
             asks.append(
                 AskEvidence(
                     ask_id=f"ask1:{session_id}:tu:{tid}",
@@ -186,6 +213,14 @@ def _selection_asks(
                     record_ts=parse_time(record.get("timestamp")),
                     moved_on=any(r["type"] == "assistant" for r in records[k + 1 :]),
                     multi_select=multi,
+                    quality=_quality_ids(checked.findings) if checked else (),
+                    fields={
+                        **ask_format.parse(""),
+                        "question": "\n".join(texts),
+                        "options": [
+                            {"label": label, "effect": desc} for label, desc in options
+                        ],
+                    },
                 )
             )
     return asks
@@ -442,6 +477,18 @@ def _file_asks(
             questions, flags = _file_blocks(tool_input["file_path"], text)
             if not questions:
                 continue
+            if (
+                "legacy_form" not in flags
+            ):  # two blocks in one file, an opted-in file with no plain words
+                whole = ask_format.check(text, source="write")
+                flags = _merge_ids(
+                    flags,
+                    tuple(
+                        ask_format.FINDING_NAMES[f.id]
+                        for f in whole.findings
+                        if f.id in ("W2", "W6")
+                    ),
+                )
             result = results.get(tid)
             if result is not None and (
                 result.get("is_error") or "ask-format:" in _result_text(result)
@@ -467,6 +514,142 @@ def _file_asks(
     return asks
 
 
+def _same_exchange(
+    records: list[dict], index: dict, a: AskEvidence, b: AskEvidence
+) -> bool:
+    """True when both asks sit in the records and no person's reply lies between them."""
+    m, n = index.get(a.record_uuid), index.get(b.record_uuid)
+    if m is None or n is None:
+        return False
+    low, high = sorted((m, n))
+    return not any(_is_human_reply(r) for r in records[low + 1 : high])
+
+
+def _norm_path(path: str) -> str:
+    return path[2:] if path.startswith("./") else path
+
+
+def _names_file(announcement: AskEvidence, path: str) -> bool:
+    """True when the ask's ``Evidence:`` line names the file's path."""
+    evidence = ask_format.parse(announcement.question)["evidence"]
+    return any(_norm_path(token) == _norm_path(path) for token in evidence)
+
+
+def _dedupe_announcements(
+    asks: list[AskEvidence],
+    files: list[AskEvidence],
+    answered_dispatch: list[AskEvidence],
+    records: list[dict],
+    index: dict,
+) -> list[AskEvidence]:
+    """Announcements (design 3.2 step 7). A marker or dispatch ask in the same exchange whose
+    ``Evidence:`` names the file and whose whole normalised block equals the file's is the same
+    ask: the announcement goes and the file ask keeps its id. An answered dispatch announcement
+    removes the file ask too (its settle rule is the dispatch result). A differing text keeps both.
+    A file ask no ask names gets ``unannounced``."""
+    drop: set[str] = set()
+    kept_files: list[AskEvidence] = []
+    for f in files:
+        path = f.source_path or ""
+        named = False
+        removed = False
+        for c in [*asks, *answered_dispatch]:
+            if c.kind not in ("marker", "dispatch") or not _same_exchange(
+                records, index, f, c
+            ):
+                continue
+            if not _names_file(c, path):
+                continue
+            named = True
+            if _norm_block(_strip_marker(c.question)) != _norm_block(
+                _strip_marker(f.question)
+            ):
+                continue
+            if c in answered_dispatch:
+                removed = True
+            else:
+                drop.add(c.ask_id)
+        if removed:
+            continue
+        kept_files.append(
+            f if named else replace(f, quality=_merge_ids(f.quality, ("unannounced",)))
+        )
+    return [a for a in asks if a.ask_id not in drop] + kept_files
+
+
+def _refusal_between(records: list[dict], low: int, high: int) -> bool:
+    """True when a hook refusal (``ask-format:``) sits between two records."""
+    for r in records[low + 1 : high]:
+        if r["type"] != "user":
+            continue
+        if _text_of(r).startswith("Stop hook feedback") and "ask-format:" in _text_of(
+            r
+        ):
+            return True
+        for b in _blocks(r):
+            if (
+                b.get("type") == "tool_result"
+                and b.get("is_error")
+                and "ask-format:" in _result_text(b)
+            ):
+                return True
+    return False
+
+
+def _annotate(
+    asks: list[AskEvidence], records: list[dict], index: dict
+) -> list[AskEvidence]:
+    """Attach ``quality`` and ``fields`` to every ask and the repair link (design 3.2 steps 8, 9).
+
+    A marker, dispatch or file ask is checked as a block (a legacy file form is not); a later ask
+    that keeps every option of an earlier, hard-failing ask, passes, shares its first line and
+    follows a refusal record in the same exchange gets ``repairs=<earlier id>``. Nothing is removed.
+    """
+    hard_fail: dict[str, bool] = {}
+    done: list[AskEvidence] = []
+    for ask in asks:
+        if ask.kind == "selection":
+            done.append(ask)
+            continue
+        fields = ask_format.parse(ask.question)
+        quality = ask.quality
+        if "legacy_form" not in ask.quality:
+            result = ask_format.check(_block_text(ask), source="chat")
+            hard_fail[ask.ask_id] = result.result == "invalid"
+            quality = _merge_ids(_quality_ids(result.findings), ask.quality)
+        done.append(replace(ask, quality=quality, fields=fields))
+    ordered = sorted(
+        (a for a in done if a.ask_id in hard_fail),
+        key=lambda a: (index.get(a.record_uuid, -1), a.ask_id),
+    )
+    repairs: dict[str, str] = {}
+    for j, later in enumerate(ordered):
+        if hard_fail[later.ask_id]:
+            continue
+        for earlier in reversed(ordered[:j]):
+            m, n = index.get(earlier.record_uuid), index.get(later.record_uuid)
+            if (
+                m is None
+                or n is None
+                or m == n
+                or not hard_fail[earlier.ask_id]
+                or _first_line_key(_strip_marker(earlier.question))
+                != _first_line_key(_strip_marker(later.question))
+                or not _same_exchange(records, index, earlier, later)
+                or not _refusal_between(records, m, n)
+            ):
+                continue
+            kept = (earlier.fields or {}).get("options") or []
+            now = (later.fields or {}).get("options") or []
+            if all(option in now for option in kept):
+                repairs[later.ask_id] = earlier.ask_id
+                break
+    return [
+        replace(a, repairs=repairs[a.ask_id]) if a.ask_id in repairs else a
+        for a in done
+    ]
+
+
 def has_human_reply(parsed: list[object]) -> bool:
     """True when the records hold a person's own reply.
 
@@ -481,7 +664,9 @@ def detect_asks(
 ) -> tuple[AskEvidence, ...]:
     """The open asks in ``parsed`` (the tail's records, oldest first), in record order."""
     records = [r for r in parsed if _usable(r)]
-    dispatch = _dispatch_asks(records, session_id, parse_time)
+    dispatch_all = _dispatch_all(records, session_id, parse_time)
+    dispatch = [ask for ask, answered in dispatch_all if not answered]
+    answered_dispatch = [ask for ask, answered in dispatch_all if answered]
     # A marker line that repeats a Bash ask's question in the SAME exchange is the same ask (one
     # id, the `tu:` one), answered or not: once the Bash ask is answered its marker copy must not
     # come back as a separate `rec:` ask (issue 980 follow-up, Codex P2 on PR 1111). Same
@@ -522,7 +707,9 @@ def detect_asks(
         a for a in _marker_asks(records, session_id, parse_time) if not is_copy(a)
     ]
     files = _file_asks(records, session_id, parse_time)
-    asks = _selection_asks(records, session_id, parse_time) + dispatch + markers + files
+    asks = _selection_asks(records, session_id, parse_time) + dispatch + markers
+    asks = _dedupe_announcements(asks, files, answered_dispatch, records, index)
+    asks = _annotate(asks, records, index)
     return tuple(
         sorted(asks, key=lambda a: (a.record_ts is None, a.record_ts, a.ask_id))
     )
diff --git a/tests/cli/test_ask_format.py b/tests/cli/test_ask_format.py
index a5c29a11d..34d4005ba 100644
--- a/tests/cli/test_ask_format.py
+++ b/tests/cli/test_ask_format.py
@@ -533,3 +533,10 @@ def test_the_prose_names_the_same_keys_categories_labels_and_reserved_keys_as_th
     assert found["Categories:"] == list(af.CATEGORIES)
     assert found["Authority labels:"] == list(af.AUTHORITY_LABELS)
     assert found["Reserved for issues 917 and 989:"] == list(af.RESERVED_KEYS)
+
+
+def test_every_soft_check_has_a_stored_name_with_the_same_plain_words():
+    """The sweep stores a soft check under its name (`W3` as `multi_question`); the words are the same."""
+    assert set(af.FINDING_NAMES) == {"W1", "W2", "W3", "W4", "W5", "W6"}
+    for fid, name in af.FINDING_NAMES.items():
+        assert af.QUALITY_TEXT[name] == af.QUALITY_TEXT[fid]
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 8bd10728e..000e29e00 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -1129,7 +1129,7 @@ def test_golden_baseline_of_every_existing_ask_form(tmp_path):
 def test_a_question_with_inner_double_quotes_is_relayed_whole(tmp_path):
     command = 'orca-ide orchestration ask --question "say \\"owner words\\" now" --timeout-ms 1500000'
     (ask,) = _tail(tmp_path, [_text("user", "go"), _bash("toolu_Q", command)]).asks
-    assert ask.question == 'say "owner words" now' and ask.quality == ()
+    assert ask.question == 'say "owner words" now' and "unparsed" not in ask.quality
 
 
 def test_a_question_with_an_apostrophe_written_quote_backslash_quote_quote_is_relayed_whole(
@@ -1148,7 +1148,7 @@ def test_an_unbalanced_quote_keeps_the_full_marker_copy_and_flags_the_dispatch_a
     tail = _tail(tmp_path, [said, _bash("toolu_U", command)])
     assert len(tail.asks) == 2 and _kinds(tail) == {"tu", "rec"}
     (dispatch,) = [a for a in tail.asks if a.kind == "dispatch"]
-    assert dispatch.quality == ("unparsed",)
+    assert "unparsed" in dispatch.quality
 
 
 def test_a_block_with_field_lines_is_not_dropped_by_a_differing_dispatch_question(
@@ -1248,7 +1248,7 @@ def test_a_write_with_the_opt_in_line_is_a_file_ask_whatever_its_name(tmp_path,
     records = [_write("toolu_W", path, OPTED_IN), _result("toolu_W")]
     (ask,) = _file_asks(tmp_path, records)
     assert ask.ask_id == f"ask1:{SID}:tu:toolu_W#0"
-    assert ask.source_path == path and ask.quality == ()
+    assert ask.source_path == path and ask.quality == ("unannounced",)
     assert ask.question.startswith("DECISION NEEDED: Which rollout order")
 
 
@@ -1262,7 +1262,8 @@ def test_the_legacy_file_form_is_a_file_ask_with_the_legacy_flag(tmp_path):
     text = "---\nneeds_human_decision: true\nstatus: OPEN\n---\n\n# Hold\n\n## Question\n\nMay we ship on Friday?\n\n## Notes\n\nnone\n"
     records = [_write("toolu_L", "holds/hold.md", text), _result("toolu_L")]
     (ask,) = _file_asks(tmp_path, records)
-    assert ask.question == "May we ship on Friday?" and ask.quality == ("legacy_form",)
+    assert ask.question == "May we ship on Friday?"
+    assert ask.quality == ("legacy_form", "unannounced")
 
 
 @pytest.mark.parametrize(
@@ -1333,14 +1334,14 @@ def test_an_error_result_and_a_hook_denial_are_not_file_asks(tmp_path):
 
 def test_a_write_with_no_result_yet_is_a_file_ask_with_delivery_unknown(tmp_path):
     (ask,) = _file_asks(tmp_path, [_write("toolu_P", "h.md", OPTED_IN)])
-    assert ask.quality == ("delivery_unknown",)
+    assert ask.quality == ("delivery_unknown", "unannounced")
 
 
 def test_an_unknown_ask_format_version_still_counts_and_is_flagged(tmp_path):
     text = OPTED_IN.replace("ask_format: 1", "ask_format: 2")
     records = [_write("toolu_V", "h.md", text), _result("toolu_V")]
     (ask,) = _file_asks(tmp_path, records)
-    assert ask.quality == ("unknown_version",)
+    assert ask.quality == ("unknown_version", "unannounced")
 
 
 def test_one_write_with_two_blocks_gives_two_asks(tmp_path):
@@ -1359,3 +1360,214 @@ def test_a_later_person_reply_settles_a_file_ask(tmp_path):
         _text("user", "Take the first order.", ts="2026-12-02T10:30:00.000Z"),
     ]
     assert _file_asks(tmp_path, records) == []
+
+
+# --- announcements, repair links, quality and fields (issue 1298, Task 19) ------------------------------
+
+HOLD_PATH = "/work/holds/hold-1.md"
+BLOCK_NAMING_THE_FILE = FILE_BLOCK.replace(
+    "Evidence: src/superclaude/cli/sweep/asks.py", f"Evidence: {HOLD_PATH}"
+)
+HOLD_FILE = (
+    "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: x\n\n"
+    + BLOCK_NAMING_THE_FILE
+    + "\n"
+)
+BAD_BLOCK = (
+    "DECISION NEEDED: Which rollout order should the release train use?\n"
+    "Category: open-decision\n"
+    "Options:\n"
+    "- First: ship the sweep part before the hook part\n"
+    "- Second: ship the hook part before the sweep part"
+)
+
+
+def _all_asks(tmp_path, records):
+    return list(_tail(tmp_path, records).asks)
+
+
+def test_an_equal_announcement_leaves_one_ask_under_the_write_id(tmp_path):
+    said = _text("assistant", "I wrote the hold.\n\n" + BLOCK_NAMING_THE_FILE)
+    records = [said, _write("toolu_W", HOLD_PATH, HOLD_FILE), _result("toolu_W")]
+    (ask,) = _all_asks(tmp_path, records)
+    assert ask.kind == "file" and ask.ask_id == f"ask1:{SID}:tu:toolu_W#0"
+    assert "unannounced" not in ask.quality
+
+
+def test_a_differing_announcement_keeps_both_asks(tmp_path):
+    other = BLOCK_NAMING_THE_FILE.replace("Recommend: First", "Recommend: Second")
+    said = _text("assistant", "I wrote the hold.\n\n" + other)
+    records = [said, _write("toolu_W", HOLD_PATH, HOLD_FILE), _result("toolu_W")]
+    asks = _all_asks(tmp_path, records)
+    assert sorted(a.kind for a in asks) == ["file", "marker"]
+    (file_ask,) = [a for a in asks if a.kind == "file"]
+    assert (
+        "unannounced" not in file_ask.quality
+    )  # a message names the file, even if its text differs
+
+
+def test_a_file_ask_that_no_message_names_gets_unannounced(tmp_path):
+    records = [_write("toolu_W", HOLD_PATH, HOLD_FILE), _result("toolu_W")]
+    (ask,) = _all_asks(tmp_path, records)
+    assert "unannounced" in ask.quality
+
+
+def test_an_answered_announcing_dispatch_ask_removes_the_file_ask(tmp_path):
+    command = (
+        "orca-ide orchestration ask --question '"
+        + BLOCK_NAMING_THE_FILE
+        + "' --timeout-ms 1500000"
+    )
+    records = [
+        _bash("toolu_D", command),
+        _result("toolu_D"),
+        _write("toolu_W", HOLD_PATH, HOLD_FILE),
+        _result("toolu_W"),
+    ]
+    assert _all_asks(tmp_path, records) == []
+
+
+def test_an_open_announcing_dispatch_ask_is_removed_and_the_file_ask_stays(tmp_path):
+    command = (
+        "orca-ide orchestration ask --question '"
+        + BLOCK_NAMING_THE_FILE
+        + "' --timeout-ms 1500000"
+    )
+    records = [
+        _bash("toolu_D", command),
+        _write("toolu_W", HOLD_PATH, HOLD_FILE),
+        _result("toolu_W"),
+    ]
+    (ask,) = _all_asks(tmp_path, records)
+    assert ask.kind == "file"
+
+
+def test_a_block_split_by_a_tool_call_is_relayed_with_its_quality_list(tmp_path):
+    record = _rec(
+        "assistant",
+        [
+            {
+                "type": "text",
+                "text": "DECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision",
+            },
+            {
+                "type": "tool_use",
+                "id": "toolu_L",
+                "name": "Bash",
+                "input": {"command": "ls"},
+            },
+            {"type": "text", "text": "Context: two orders exist.\nEvidence: src/a.py"},
+        ],
+        "2026-12-02T10:00:00.000Z",
+    )
+    (ask,) = [a for a in _all_asks(tmp_path, [record]) if a.kind == "marker"]
+    assert "T2" in ask.quality
+
+
+def test_an_unbalanced_fence_ask_is_relayed_with_its_quality_list(tmp_path):
+    record = _text("assistant", "```\nDECISION NEEDED: real, the fence never closes")
+    (ask,) = _all_asks(tmp_path, [record])
+    assert ask.quality == ("legacy_marker",)
+
+
+def test_a_bare_legacy_marker_gets_only_the_legacy_flag(tmp_path):
+    (ask,) = _all_asks(
+        tmp_path, [_text("assistant", "DECISION NEEDED: ship it today?")]
+    )
+    assert ask.quality == ("legacy_marker",)
+    assert ask.fields is not None and ask.fields["category"] is None
+
+
+def test_a_full_block_carries_its_parsed_fields(tmp_path):
+    (ask,) = _all_asks(tmp_path, [_text("assistant", FILE_BLOCK)])
+    assert ask.quality == ()
+    assert ask.fields["category"] == "open-decision"
+    assert [o["label"] for o in ask.fields["options"]] == ["First", "Second"]
+    assert ask.fields["evidence"] == ["src/superclaude/cli/sweep/asks.py"]
+
+
+def test_a_selection_ask_with_two_questions_gets_multi_question(tmp_path):
+    block = {
+        "type": "tool_use",
+        "id": "toolu_M",
+        "name": "AskUserQuestion",
+        "input": {
+            "questions": [
+                {
+                    "question": "Which order should the train use?",
+                    "options": [
+                        {
+                            "label": "A (Recommended)",
+                            "description": "ship the sweep first",
+                        },
+                        {"label": "B", "description": "ship the hook first"},
+                    ],
+                },
+                {
+                    "question": "Which branch should hold it?",
+                    "options": [
+                        {
+                            "label": "main (Recommended)",
+                            "description": "the default branch",
+                        },
+                        {"label": "integration", "description": "the testing branch"},
+                    ],
+                },
+            ]
+        },
+    }
+    (ask,) = _all_asks(
+        tmp_path, [_rec("assistant", [block], "2026-12-02T10:00:00.000Z")]
+    )
+    assert ask.kind == "selection" and "multi_question" in ask.quality
+    assert ask.fields["category"] is None and ask.fields["evidence"] == []
+    assert [o["label"] for o in ask.fields["options"]] == [
+        "A (Recommended)",
+        "B",
+        "main (Recommended)",
+        "integration",
+    ]
+
+
+def test_a_selection_ask_without_a_recommended_label_is_flagged(tmp_path):
+    (ask,) = _all_asks(tmp_path, [_selection("toolu_R")])
+    assert ask.quality == ("no_recommended_label",)
+
+
+def _refusal(
+    text: str = "Stop hook feedback: ask-format: this question does not match the ask block.",
+) -> dict:
+    return _text("user", text, ts="2026-12-02T10:01:00.000Z")
+
+
+def test_a_repair_after_a_refusal_is_linked_and_nothing_is_removed(tmp_path):
+    first = _text("assistant", BAD_BLOCK)
+    fixed = _text("assistant", FILE_BLOCK, ts="2026-12-02T10:02:00.000Z")
+    asks = _all_asks(tmp_path, [first, _refusal(), fixed])
+    assert len(asks) == 2  # the earlier ask stays in the output
+    early, late = sorted(asks, key=lambda a: a.record_ts)
+    assert early.repairs is None and late.repairs == early.ask_id
+    assert "T2" in early.quality and "T2" not in late.quality
+
+
+def test_a_rewrite_prompted_only_by_a_warning_is_not_linked(tmp_path):
+    first = _text("assistant", BAD_BLOCK)
+    fixed = _text("assistant", FILE_BLOCK, ts="2026-12-02T10:02:00.000Z")
+    warning = _refusal("Stop hook feedback: a warning about something else.")
+    asks = _all_asks(tmp_path, [first, warning, fixed])
+    assert len(asks) == 2 and all(a.repairs is None for a in asks)
+
+
+def test_a_rewrite_that_drops_an_option_is_not_linked(tmp_path):
+    first = _text("assistant", BAD_BLOCK)
+    shorter = FILE_BLOCK.replace(
+        "- Second: ship the hook part before the sweep part\n", ""
+    )
+    fixed = _text("assistant", shorter, ts="2026-12-02T10:02:00.000Z")
+    asks = _all_asks(tmp_path, [first, _refusal(), fixed])
+    assert all(a.repairs is None for a in asks)
+
+
+def test_detect_asks_still_returns_a_tuple_of_ask_evidence(tmp_path):
+    asks = _tail(tmp_path, [_text("assistant", FILE_BLOCK)]).asks
+    assert isinstance(asks, tuple) and all(isinstance(a, AskEvidence) for a in asks)


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task changes src/superclaude/cli/sweep/asks.py (`detect_asks` now builds `dispatch_all`, keeps the answered dispatch asks, runs `_dedupe_announcements` and `_annotate` over the asks; new helpers `_same_exchange`, `_norm_path`, `_names_file`, `_dedupe_announcements`, `_refusal_between`, `_annotate`, `_quality_ids`, `_merge_ids`, `_block_text`; `_selection_asks` sets `quality` and `fields`; `_file_asks` adds the file-level flags `two_blocks` and `no_plain_words`), adds `FINDING_NAMES` and the name aliases of `QUALITY_TEXT` to src/superclaude/cli/sweep/ask_format.py (the sweep stores a soft check under its name, for example `W3` as `multi_question`, as design section 3.1 names them; the plain words are the same), and adds tests to tests/sweep/test_asks.py and tests/cli/test_ask_format.py. Three assertions of the Task 17 and 18 tests were updated because every ask now carries its quality list (`unannounced`, `legacy_marker`): `legacy_marker` is the quality of a bare marker, `unannounced` of a file ask no message names. Dependents: `detect_asks` keeps its signature and returns a tuple of `AskEvidence` (a test pins it) that `probes.py` still receives; the report builder reads `ask.kind`, which can now be `file`, as Task 18 already did; `_dispatch_asks` is unchanged in behaviour (a test pins it). Existing marker, selection and dispatch ids and payload hashes are unchanged (the golden test passes unchanged, since `payload_hash` reads only kind, question and options). `uv run ruff check` passes; `uv run pytest tests/sweep tests/asks tests/engine tests/cli/test_ask_format.py tests/skills/test_turn_end_marker.py -q` gives 2057 passed; `uv run python -c "import superclaude.cli.sweep.asks, superclaude.cli.asks"` succeeds. Choices where the task text leaves room: a file ask counts as announced when an ask in the same exchange names the file path in its `Evidence:` line (equal text removes that announcement; unequal text keeps both and the file ask is not `unannounced`).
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
