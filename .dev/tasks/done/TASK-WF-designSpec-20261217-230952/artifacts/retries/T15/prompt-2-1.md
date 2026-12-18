d1f96f812d435bc2475e65004021ff8e25d37d23
Review one task for spec compliance.

Task brief: ## Task 15: Record the golden baseline before any sweep edit

Depends on: Task 5

In `tests/sweep/test_asks.py` add a golden test that runs `detect_asks` (`src/superclaude/cli/sweep/asks.py:338`) over the existing ask fixtures `tests/sweep/fixtures/synthetic-ask-c1-marker.jsonl`, `synthetic-ask-c2-selection.jsonl` and `synthetic-ask-c3-grey.jsonl` and over the inline records that the existing marker, selection and dispatch tests of that file already build, and asserts that the returned ids and the `payload_hash` of each ask (computed with `payload_hash` from `src/superclaude/cli/asks/store.py:63`) equal literal values written into the test. Compute those literals by running the unedited code now, before Task 16 touches `asks.py`. The test also holds a named list, empty at first, of the dispatch fixtures allowed to change because the old reader cut their question (Task 17 fills it).

Acceptance criteria:
- The golden test passes on the unedited tree and lists every fixture it covers by name.
- The literals are present in the test file (not read from a file produced at run time), so a later change of an id or a hash fails the test.

AC ids (source order):
T15.AC1: The golden test passes on the unedited tree and lists every fixture it covers by name.
T15.AC2: The literals are present in the test file (not read from a file produced at run time), so a later change of an id or a hash fails the test.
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
Start sha: d1f96f812d435bc2475e65004021ff8e25d37d23
Diff against the start snapshot: diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 30b760104..9705061d3 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -624,3 +624,495 @@ def test_a_later_independent_marker_with_the_same_words_is_still_an_ask(tmp_path
     assert tail.asks[0].ask_id.startswith(
         f"ask1:{SID}:rec:"
     )  # the new marker, not the old copy
+
+
+# --- golden baseline of `detect_asks` (issue 1298, Task 15) ------------------------------------------
+# Ids and payload hashes of every ask form on the tree before the shared-reader work. Records here carry
+# fixed uuids so the ids do not depend on the order of the other tests. A later change of an id or a hash
+# fails the test; the only allowed differences are the names in DISPATCH_QUESTION_CUT_ALLOWED.
+FIXTURES = Path(__file__).parent / "fixtures"
+GOLDEN_FIXTURES = (
+    "synthetic-ask-c1-marker",
+    "synthetic-ask-c2-selection",
+    "synthetic-ask-c3-grey",
+)
+# Dispatch cases whose stored question the old reader cut (Task 17 names them here once it fixes the reader).
+DISPATCH_QUESTION_CUT_ALLOWED: tuple[str, ...] = ()
+
+
+def _g(uuid: str, kind: str, content, ts: str = "2026-12-02T10:00:00.000Z") -> dict:
+    return {
+        "type": kind,
+        "uuid": uuid,
+        "sessionId": SID,
+        "timestamp": ts,
+        "message": {"role": kind, "content": content},
+    }
+
+
+def _gtext(
+    uuid: str, kind: str, text: str, ts: str = "2026-12-02T10:00:00.000Z"
+) -> dict:
+    return _g(uuid, kind, [{"type": "text", "text": text}], ts)
+
+
+def _gbash(
+    uuid: str, tid: str, command: str, ts: str = "2026-12-02T10:00:00.000Z"
+) -> dict:
+    block = {
+        "type": "tool_use",
+        "id": tid,
+        "name": "Bash",
+        "input": {"command": command},
+    }
+    return _g(uuid, "assistant", [block], ts)
+
+
+def _gselection(uuid: str, tid: str) -> dict:
+    block = {
+        "type": "tool_use",
+        "id": tid,
+        "name": "AskUserQuestion",
+        "input": {
+            "questions": [
+                {
+                    "question": "Push merge?",
+                    "header": "Push",
+                    "multiSelect": False,
+                    "options": [
+                        {"label": "Yes", "description": "push now"},
+                        {"label": "No", "description": "stay local"},
+                        {"label": "chat", "description": "talk first"},
+                    ],
+                }
+            ]
+        },
+    }
+    return _g(uuid, "assistant", [block])
+
+
+def _gresult(uuid: str, tid: str, content: str = "ok") -> dict:
+    return _g(
+        uuid,
+        "user",
+        [{"type": "tool_result", "tool_use_id": tid, "content": content}],
+        "2026-12-02T10:05:00.000Z",
+    )
+
+
+def _golden_inline_cases() -> dict[str, list[dict]]:
+    """Name -> the records of one scenario (the marker, selection and dispatch cases of this file)."""
+    go = _gtext("g-user", "user", "go")
+    return {
+        "marker-single-with-options": [
+            go,
+            _gtext(
+                "g-m1",
+                "assistant",
+                "Done with the plan.\n\nDECISION NEEDED: Merge PR 12?\n- A: yes\n- B: no",
+            ),
+        ],
+        "marker-two-lines-one-record": [
+            _gtext(
+                "g-m2",
+                "assistant",
+                "DECISION NEEDED: first?\nDECISION NEEDED: second? [ask_id=alias-7]",
+            ),
+        ],
+        "marker-unbalanced-fence": [
+            _gtext(
+                "g-m3",
+                "assistant",
+                "```\nDECISION NEEDED: real, the fence never closes",
+            ),
+        ],
+        "marker-fenced-is-no-ask": [
+            _gtext(
+                "g-m4",
+                "assistant",
+                "Example:\n```\nDECISION NEEDED: not real\n```\nDone.",
+            ),
+        ],
+        "selection-pending": [go, _gselection("g-s1", "toolu_77")],
+        "dispatch-pending": [go, _gbash("g-d1", "toolu_X", ORCA_ASK)],
+        "dispatch-timeout-stays-open": [
+            _gbash("g-d2", "toolu_X", ORCA_ASK),
+            _gresult("g-r2", "toolu_X", "timed out; resume with --resume m1"),
+        ],
+        "dispatch-answered-no-ask": [
+            _gbash("g-d3", "toolu_X", ORCA_ASK),
+            _gresult("g-r3", "toolu_X"),
+        ],
+        "marker-copy-of-dispatch-one-ask": [
+            _gtext("g-m5", "assistant", "DECISION NEEDED: use A or B?"),
+            _gbash("g-d4", "toolu_X", ORCA_ASK),
+        ],
+        "marker-with-options-copy-of-dispatch-one-ask": [
+            _gtext(
+                "g-m6", "assistant", "DECISION NEEDED: use A or B?\n- A: yes\n- B: no"
+            ),
+            _gbash("g-d5", "toolu_X", ORCA_ASK),
+        ],
+        "short-dispatch-does-not-hide-longer-marker": [
+            _gtext("g-m7", "assistant", "DECISION NEEDED: Use A or B?"),
+            _gbash("g-d6", "toolu_X", _ask_command("Use A")),
+        ],
+        "decorated-marker-copy-is-a-second-ask": [
+            _gtext("g-m8", "assistant", "DECISION NEEDED: Use A or B? (reply A/B)"),
+            _gbash("g-d7", "toolu_X", _ask_command("Use A or B?")),
+        ],
+        "later-independent-marker-is-an-ask": [
+            _gtext("g-m9", "assistant", "DECISION NEEDED: use A or B?"),
+            _gbash("g-d8", "toolu_X", ORCA_ASK, ts="2026-12-02T10:00:01.000Z"),
+            _gresult("g-r8", "toolu_X"),
+            _gtext(
+                "g-u9",
+                "user",
+                "Now do the next release.",
+                ts="2026-12-02T10:30:00.000Z",
+            ),
+            _gtext(
+                "g-m10",
+                "assistant",
+                "DECISION NEEDED: use A or B?",
+                ts="2026-12-02T10:31:00.000Z",
+            ),
+        ],
+        "marker-prefix-alone-copy-of-dispatch-one-ask": [
+            _gtext("g-m11", "assistant", "DECISION NEEDED:\nuse A or B?\n- A: yes"),
+            _gbash("g-d11", "toolu_X", ORCA_ASK),
+        ],
+        "marker-case-and-blank-space-copy-of-dispatch-one-ask": [
+            _gtext("g-m12", "assistant", "DECISION NEEDED:   USE a  OR b?  \n- A: yes"),
+            _gbash("g-d12", "toolu_Y", _ask_command("use A or B?")),
+        ],
+        "marker-copy-of-answered-dispatch-then-other-marker": [
+            _gtext("g-m13", "assistant", "DECISION NEEDED: use A or B?"),
+            _gbash("g-d13", "toolu_X", ORCA_ASK, ts="2026-12-02T10:00:01.000Z"),
+            _gresult("g-r13", "toolu_X"),
+            _gtext(
+                "g-m14",
+                "assistant",
+                "DECISION NEEDED: ship it today?",
+                ts="2026-12-02T10:06:00.000Z",
+            ),
+        ],
+        "selection-other-result-leaves-it-open": [
+            _gselection("g-s2", "toolu_A"),
+            _gresult("g-r14", "toolu_OTHER"),
+        ],
+        "selection-two-asks-one-answered": [
+            _gselection("g-s3", "toolu_A"),
+            _gselection("g-s4", "toolu_B"),
+            _gresult("g-r15", "toolu_A"),
+        ],
+        "marker-unrelated-user-records-do-not-settle": [
+            _gtext("g-m15", "assistant", "DECISION NEEDED: ship it?"),
+            _gtext("g-u1", "user", "continue"),
+            _gresult("g-r16", "toolu_other"),
+            _gtext(
+                "g-u2", "user", "<system-reminder>\nhook says hi\n</system-reminder>"
+            ),
+            {
+                **_gtext("g-u3", "user", "wake up", ts="2026-12-02T10:01:00.000Z"),
+                "isMeta": True,
+            },
+        ],
+        "marker-later-human-reply-settles-no-ask": [
+            _gtext("g-m16", "assistant", "DECISION NEEDED: ship it?"),
+            _gtext("g-u4", "user", "yes, ship it"),
+        ],
+        "marker-moved-on-stays-open": [
+            _gtext("g-m17", "assistant", "DECISION NEEDED: ship it?"),
+            _g(
+                "g-w1",
+                "assistant",
+                [{"type": "tool_use", "id": "t9", "name": "Bash", "input": {}}],
+                "2026-12-02T10:02:00.000Z",
+            ),
+        ],
+        "selection-api-request-blob-copies-neither-mint-nor-settle": [
+            _gselection("g-s5", "toolu_C"),
+            {
+                "type": "api-request-blob",
+                "sessionId": SID,
+                "message": {
+                    "content": [
+                        {
+                            "type": "tool_use",
+                            "id": "toolu_C",
+                            "name": "AskUserQuestion",
+                            "input": {},
+                        }
+                    ]
+                },
+            },
+            {
+                "type": "api-request-blob",
+                "sessionId": SID,
+                "message": {
+                    "content": [{"type": "tool_result", "tool_use_id": "toolu_C"}]
+                },
+            },
+        ],
+        "marker-workers-own-later-message-settles-nothing": [
+            _gtext("g-m18", "assistant", "DECISION NEEDED: use A or B?"),
+            _gtext(
+                "g-w2",
+                "assistant",
+                "waiting, meanwhile I tidy up",
+                ts="2026-12-02T10:03:00.000Z",
+            ),
+        ],
+        "dispatch-refused-result-stays-open": [
+            _gbash("g-d14", "toolu_X", ORCA_ASK),
+            _gresult(
+                "g-r17",
+                "toolu_X",
+                '{"ok": false, "error": {"code": "dispatch_inactive"}}',
+            ),
+        ],
+        "dispatch-error-result-stays-open": [
+            _gbash("g-d15", "toolu_X", ORCA_ASK),
+            {
+                **_gresult("g-r18", "toolu_X", "Error: Exit code 1"),
+                "message": {
+                    "role": "user",
+                    "content": [
+                        {
+                            "type": "tool_result",
+                            "tool_use_id": "toolu_X",
+                            "content": "Error: Exit code 1",
+                            "is_error": True,
+                        }
+                    ],
+                },
+            },
+        ],
+        # the old reader stops at the first inner quote or apostrophe of the question; Task 17 changes these two
+        "dispatch-inner-double-quotes": [
+            _gbash(
+                "g-d9",
+                "toolu_X",
+                'orca-ide orchestration ask --question "say \\"owner words\\" now" --timeout-ms 1500000',
+            ),
+        ],
+        "dispatch-apostrophe": [
+            _gbash(
+                "g-d10",
+                "toolu_X",
+                "orca-ide orchestration ask --question 'it'\\''s fine to push?' --timeout-ms 1500000",
+            ),
+        ],
+    }
+
+
+def _ask_dict(ask: AskEvidence) -> dict:
+    """The keys of an ask that `store.payload_hash` reads, in the shape the sweep report carries."""
+    return {
+        "kind": ask.kind,
+        "question": ask.question,
+        "options": [{"label": lb, "description": d} for lb, d in ask.options],
+    }
+
+
+def _golden_actual(tmp_path: Path) -> dict[str, list[tuple[str, str]]]:
+    from superclaude.cli.asks.store import payload_hash
+
+    actual: dict[str, list[tuple[str, str]]] = {}
+    for stem in GOLDEN_FIXTURES:
+        tail = read_transcript_tail(FIXTURES / f"{stem}.jsonl")
+        actual[stem] = [(a.ask_id, payload_hash(_ask_dict(a))) for a in tail.asks]
+    for name, records in _golden_inline_cases().items():
+        sub = tmp_path / name
+        sub.mkdir()
+        tail = _tail(sub, records)
+        actual[name] = [(a.ask_id, payload_hash(_ask_dict(a))) for a in tail.asks]
+    return actual
+
+
+GOLDEN: dict[str, list[tuple[str, str]]] = {
+    "synthetic-ask-c1-marker": [
+        (
+            "ask1:synthetic-ask-c1-marker:rec:00000000-0000-4000-8000-0000000001a2#0",
+            "3d7f1c4160aa80da37cd205771b9a9ce0a08907a9706ebab0f03f075a99259cb",
+        ),
+    ],
+    "synthetic-ask-c2-selection": [
+        (
+            "ask1:synthetic-ask-c2-selection:tu:toolu_01PUSHMERGE",
+            "bc89821bf281f038358fa178cbd6b06f7e135f08b767d333a9916784e219a801",
+        ),
+    ],
+    "synthetic-ask-c3-grey": [],
+    "marker-single-with-options": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m1#0",
+            "d3c15f4ec353571836c5b475f30bd2f0cb9cddf0b2a12506e62c883da9d427f6",
+        ),
+    ],
+    "marker-two-lines-one-record": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m2#0",
+            "d5431ef59f98392b308a736d39d9da1388afcb3869573e4e2dfed6792f803097",
+        ),
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m2#1",
+            "76776dcadfe81193661a0fce5634ad8f1cb866d477411bed40614301dcc92c0b",
+        ),
+    ],
+    "marker-unbalanced-fence": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m3#0",
+            "2e3e864ef57f50fc368444027f6d0b46cd6e6592fa1e4be73973b452816d0ff4",
+        ),
+    ],
+    "marker-fenced-is-no-ask": [],
+    "selection-pending": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_77",
+            "0a8889371d0b90648ff09857b6de24af8d36a9b2bfed183a7069818b3abf103c",
+        ),
+    ],
+    "dispatch-pending": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
+        ),
+    ],
+    "dispatch-timeout-stays-open": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
+        ),
+    ],
+    "dispatch-answered-no-ask": [],
+    "marker-copy-of-dispatch-one-ask": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
+        ),
+    ],
+    "marker-with-options-copy-of-dispatch-one-ask": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
+        ),
+    ],
+    "short-dispatch-does-not-hide-longer-marker": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m7#0",
+            "9ced91a58ef304ae9e8f034d2192c82d7c64904a89f3af12ce735026b4ddb414",
+        ),
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "ff0394554c5b00950fc0ab266cc1ce387925d17716a12b874a158f0e0f1aac5e",
+        ),
+    ],
+    "decorated-marker-copy-is-a-second-ask": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m8#0",
+            "992cca49949454c481fc88771a0652b156a1af7db07c6c89943df97d49cd227e",
+        ),
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "1592e35004e1e18df6fc6171bdd3e943ee961d665d4a3572f4828ca206ca7f1e",
+        ),
+    ],
+    "later-independent-marker-is-an-ask": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m10#0",
+            "e1eb5fcbda0c8023541e2a94806b794b4f9af7206068dbb8b7c05f96962a6a5b",
+        ),
+    ],
+    "marker-prefix-alone-copy-of-dispatch-one-ask": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
+        ),
+    ],
+    "marker-case-and-blank-space-copy-of-dispatch-one-ask": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_Y",
+            "81c7a4647dff9c96d7596330ec56e8d80454822626ac7afc570fe90550af36d0",
+        ),
+    ],
+    "marker-copy-of-answered-dispatch-then-other-marker": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m14#0",
+            "ade791052c3327dc3aa9419e9f32da04e027a621a70e0fa3704601a00fb5d188",
+        ),
+    ],
+    "selection-other-result-leaves-it-open": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_A",
+            "0a8889371d0b90648ff09857b6de24af8d36a9b2bfed183a7069818b3abf103c",
+        ),
+    ],
+    "selection-two-asks-one-answered": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_B",
+            "0a8889371d0b90648ff09857b6de24af8d36a9b2bfed183a7069818b3abf103c",
+        ),
+    ],
+    "marker-unrelated-user-records-do-not-settle": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m15#0",
+            "1391d83cb25c70d610433491ea62ec0adb4f29eb164c1bc841dd3d8a99c90615",
+        ),
+    ],
+    "marker-later-human-reply-settles-no-ask": [],
+    "marker-moved-on-stays-open": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m17#0",
+            "1391d83cb25c70d610433491ea62ec0adb4f29eb164c1bc841dd3d8a99c90615",
+        ),
+    ],
+    "selection-api-request-blob-copies-neither-mint-nor-settle": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_C",
+            "0a8889371d0b90648ff09857b6de24af8d36a9b2bfed183a7069818b3abf103c",
+        ),
+    ],
+    "marker-workers-own-later-message-settles-nothing": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m18#0",
+            "e1eb5fcbda0c8023541e2a94806b794b4f9af7206068dbb8b7c05f96962a6a5b",
+        ),
+    ],
+    "dispatch-refused-result-stays-open": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
+        ),
+    ],
+    "dispatch-error-result-stays-open": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
+        ),
+    ],
+    "dispatch-inner-double-quotes": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "7b3cb97fb385900b3a163cc1287a9d4a501e91d5c56ec40d0f6723235be8307f",
+        ),
+    ],
+    "dispatch-apostrophe": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "a1f61319f92d11beb3434f208c226dab54700b8d80b59426c7fb8e67d21a22ba",
+        ),
+    ],
+}
+
+
+def test_golden_baseline_of_every_existing_ask_form(tmp_path):
+    actual = _golden_actual(tmp_path)
+    assert set(actual) == set(GOLDEN), (
+        "the golden test lists every fixture and case by name"
+    )
+    changed = {name for name in GOLDEN if actual[name] != GOLDEN[name]}
+    assert changed <= set(DISPATCH_QUESTION_CUT_ALLOWED), {
+        n: (GOLDEN[n], actual[n]) for n in changed
+    }


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. This is the re-review after the one fix pass: the fix added 12 inline scenarios from the existing marker, selection and dispatch tests (marker prefix alone, case and blank-space copy, answered dispatch then another marker, other-result selection, two selections one answered, unrelated user records, later human reply, moved-on, api-request-blob copies, the worker's own later message, a refused dispatch result and an error dispatch result) to the cases of the golden test in tests/sweep/test_asks.py, with literals computed by running the unedited `detect_asks` (src/superclaude/cli/sweep/asks.py is unchanged; its diff is empty). All hash literals of the first 18 entries are unchanged. The file has no removed line against the start. `uv run ruff check tests/sweep/test_asks.py` passes and `uv run pytest tests/sweep/test_asks.py -q` gives 42 passed.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 59da62305..9705061d3 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -778,6 +778,117 @@ def _golden_inline_cases() -> dict[str, list[dict]]:
                 ts="2026-12-02T10:31:00.000Z",
             ),
         ],
+        "marker-prefix-alone-copy-of-dispatch-one-ask": [
+            _gtext("g-m11", "assistant", "DECISION NEEDED:\nuse A or B?\n- A: yes"),
+            _gbash("g-d11", "toolu_X", ORCA_ASK),
+        ],
+        "marker-case-and-blank-space-copy-of-dispatch-one-ask": [
+            _gtext("g-m12", "assistant", "DECISION NEEDED:   USE a  OR b?  \n- A: yes"),
+            _gbash("g-d12", "toolu_Y", _ask_command("use A or B?")),
+        ],
+        "marker-copy-of-answered-dispatch-then-other-marker": [
+            _gtext("g-m13", "assistant", "DECISION NEEDED: use A or B?"),
+            _gbash("g-d13", "toolu_X", ORCA_ASK, ts="2026-12-02T10:00:01.000Z"),
+            _gresult("g-r13", "toolu_X"),
+            _gtext(
+                "g-m14",
+                "assistant",
+                "DECISION NEEDED: ship it today?",
+                ts="2026-12-02T10:06:00.000Z",
+            ),
+        ],
+        "selection-other-result-leaves-it-open": [
+            _gselection("g-s2", "toolu_A"),
+            _gresult("g-r14", "toolu_OTHER"),
+        ],
+        "selection-two-asks-one-answered": [
+            _gselection("g-s3", "toolu_A"),
+            _gselection("g-s4", "toolu_B"),
+            _gresult("g-r15", "toolu_A"),
+        ],
+        "marker-unrelated-user-records-do-not-settle": [
+            _gtext("g-m15", "assistant", "DECISION NEEDED: ship it?"),
+            _gtext("g-u1", "user", "continue"),
+            _gresult("g-r16", "toolu_other"),
+            _gtext(
+                "g-u2", "user", "<system-reminder>\nhook says hi\n</system-reminder>"
+            ),
+            {
+                **_gtext("g-u3", "user", "wake up", ts="2026-12-02T10:01:00.000Z"),
+                "isMeta": True,
+            },
+        ],
+        "marker-later-human-reply-settles-no-ask": [
+            _gtext("g-m16", "assistant", "DECISION NEEDED: ship it?"),
+            _gtext("g-u4", "user", "yes, ship it"),
+        ],
+        "marker-moved-on-stays-open": [
+            _gtext("g-m17", "assistant", "DECISION NEEDED: ship it?"),
+            _g(
+                "g-w1",
+                "assistant",
+                [{"type": "tool_use", "id": "t9", "name": "Bash", "input": {}}],
+                "2026-12-02T10:02:00.000Z",
+            ),
+        ],
+        "selection-api-request-blob-copies-neither-mint-nor-settle": [
+            _gselection("g-s5", "toolu_C"),
+            {
+                "type": "api-request-blob",
+                "sessionId": SID,
+                "message": {
+                    "content": [
+                        {
+                            "type": "tool_use",
+                            "id": "toolu_C",
+                            "name": "AskUserQuestion",
+                            "input": {},
+                        }
+                    ]
+                },
+            },
+            {
+                "type": "api-request-blob",
+                "sessionId": SID,
+                "message": {
+                    "content": [{"type": "tool_result", "tool_use_id": "toolu_C"}]
+                },
+            },
+        ],
+        "marker-workers-own-later-message-settles-nothing": [
+            _gtext("g-m18", "assistant", "DECISION NEEDED: use A or B?"),
+            _gtext(
+                "g-w2",
+                "assistant",
+                "waiting, meanwhile I tidy up",
+                ts="2026-12-02T10:03:00.000Z",
+            ),
+        ],
+        "dispatch-refused-result-stays-open": [
+            _gbash("g-d14", "toolu_X", ORCA_ASK),
+            _gresult(
+                "g-r17",
+                "toolu_X",
+                '{"ok": false, "error": {"code": "dispatch_inactive"}}',
+            ),
+        ],
+        "dispatch-error-result-stays-open": [
+            _gbash("g-d15", "toolu_X", ORCA_ASK),
+            {
+                **_gresult("g-r18", "toolu_X", "Error: Exit code 1"),
+                "message": {
+                    "role": "user",
+                    "content": [
+                        {
+                            "type": "tool_result",
+                            "tool_use_id": "toolu_X",
+                            "content": "Error: Exit code 1",
+                            "is_error": True,
+                        }
+                    ],
+                },
+            },
+        ],
         # the old reader stops at the first inner quote or apostrophe of the question; Task 17 changes these two
         "dispatch-inner-double-quotes": [
             _gbash(
@@ -914,6 +1025,73 @@ GOLDEN: dict[str, list[tuple[str, str]]] = {
             "e1eb5fcbda0c8023541e2a94806b794b4f9af7206068dbb8b7c05f96962a6a5b",
         ),
     ],
+    "marker-prefix-alone-copy-of-dispatch-one-ask": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
+        ),
+    ],
+    "marker-case-and-blank-space-copy-of-dispatch-one-ask": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_Y",
+            "81c7a4647dff9c96d7596330ec56e8d80454822626ac7afc570fe90550af36d0",
+        ),
+    ],
+    "marker-copy-of-answered-dispatch-then-other-marker": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m14#0",
+            "ade791052c3327dc3aa9419e9f32da04e027a621a70e0fa3704601a00fb5d188",
+        ),
+    ],
+    "selection-other-result-leaves-it-open": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_A",
+            "0a8889371d0b90648ff09857b6de24af8d36a9b2bfed183a7069818b3abf103c",
+        ),
+    ],
+    "selection-two-asks-one-answered": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_B",
+            "0a8889371d0b90648ff09857b6de24af8d36a9b2bfed183a7069818b3abf103c",
+        ),
+    ],
+    "marker-unrelated-user-records-do-not-settle": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m15#0",
+            "1391d83cb25c70d610433491ea62ec0adb4f29eb164c1bc841dd3d8a99c90615",
+        ),
+    ],
+    "marker-later-human-reply-settles-no-ask": [],
+    "marker-moved-on-stays-open": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m17#0",
+            "1391d83cb25c70d610433491ea62ec0adb4f29eb164c1bc841dd3d8a99c90615",
+        ),
+    ],
+    "selection-api-request-blob-copies-neither-mint-nor-settle": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_C",
+            "0a8889371d0b90648ff09857b6de24af8d36a9b2bfed183a7069818b3abf103c",
+        ),
+    ],
+    "marker-workers-own-later-message-settles-nothing": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m18#0",
+            "e1eb5fcbda0c8023541e2a94806b794b4f9af7206068dbb8b7c05f96962a6a5b",
+        ),
+    ],
+    "dispatch-refused-result-stays-open": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
+        ),
+    ],
+    "dispatch-error-result-stays-open": [
+        (
+            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
+            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
+        ),
+    ],
     "dispatch-inner-double-quotes": [
         (
             "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/sweep/test_asks.py:633-952 anchor="over the inline records that the existing marker, selection and dispatch tests of that file already build" chk=n,n,n,y family=golden-coverage fix=add the omitted existing-test scenarios (at least the marker-prefix-alone case from line 245, the case and blank-space copy from lines 237-239, the answered-Bash-ask-then-other-marker case from lines 593-608, and the two-selection partial-settle case from lines 266-278) to `_golden_inline_cases` and `GOLDEN`, with literals computed on the unedited tree covers="inline records that the existing marker, selection and dispatch tests ... already build" first=A1 origin=new: the golden set is a hand-picked subset of 15 scenarios, so a Task 16 change to matching on those other marker/dispatch forms would pass this baseline unnoticed.
Saved-probe re-check hit locations (may be empty): family golden-coverage (grep -n -F -e "def _golden_inline_cases" -e "_ask_command(" -e "_result(" tests/sweep/test_asks.py): see the golden cases of tests/sweep/test_asks.py, now 27 inline scenarios plus the 3 fixtures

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
