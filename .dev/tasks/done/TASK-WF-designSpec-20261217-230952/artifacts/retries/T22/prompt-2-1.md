65e40644763515adc311d68252d0882a097ae8f6
Review one task for spec compliance.

Task brief: ## Task 22: Build the sanitised replay fixture and its test

Depends on: Task 4, Task 19

From the settled labels of Task 3 build `tests/sweep/fixtures/ask-format-coverage.jsonl`: one JSON object per line `{"example","form","route","expect","records":[...]}` with at least one sanitised example for every form observed in slice 0 (names, paths and secrets replaced; scan every example for token-like strings before writing), the three negative examples of the file detector, one short-session example and one helper-transcript example each labelled as such, and the `ask_format: 1` form as examples labelled `synthetic` that are never counted as replay evidence. The replay reads tool-input content from the frozen logs, never today's files. If the 50 logs hold no file-borne ask, the fixture header says file capture rests on synthetic fixtures only. Add a test to `tests/sweep/test_asks.py` that replays each example through `detect_asks` and asserts exactly one ask of the expected kind with every field of its question intact (and no ask for a negative example). No `KNOWN_MISSES` table is kept.

Acceptance criteria:
- The replay test passes for every example and fails if one example is changed so a field is dropped.
- A scan of the fixture finds no token-like strings and no real user or host names; synthetic examples carry the label `synthetic`.
- If slice 0 observed a form with no detector, the test names it as a failed criterion instead of skipping it.

AC ids (source order):
T22.AC1: The replay test passes for every example and fails if one example is changed so a field is dropped.
T22.AC2: A scan of the fixture finds no token-like strings and no real user or host names; synthetic examples carry the label `synthetic`.
T22.AC3: If slice 0 observed a form with no detector, the test names it as a failed criterion instead of skipping it.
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
Start sha: 65e40644763515adc311d68252d0882a097ae8f6
Diff against the start snapshot: diff --git a/tests/sweep/fixtures/ask-format-coverage.jsonl b/tests/sweep/fixtures/ask-format-coverage.jsonl
new file mode 100644
index 000000000..de2f13e74
--- /dev/null
+++ b/tests/sweep/fixtures/ask-format-coverage.jsonl
@@ -0,0 +1,17 @@
+{"example": "header", "expect": {"note": "Rebuilt by hand in the shape of the records seen in the frozen logs of the slice 0 review; no text, name, path or id is copied from a log. Tool-input content stands for what the frozen logs held, never for a file read from disk today. The file forms seen in slice 0 predate the ask_format: 1 line, so the derived file examples carry no such line; the opt-in forms are synthetic. Examples named synthetic-* are never counted as replay evidence."}, "form": "header", "records": [], "route": "-"}
+{"example": "derived/marker-block", "expect": {"count": 1, "kind": "marker", "quality": [], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start", "Evidence: docs/rollout-plan.md"]}, "form": "marker", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-001"}, {"message": {"content": [{"text": "The plan is ready.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: docs/rollout-plan.md", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-002"}], "route": "sweep-marker"}
+{"example": "derived/selection", "expect": {"count": 1, "kind": "selection", "options": ["Yes (Recommended)", "No", "Talk first"], "question_has": ["Push the merge now?"]}, "form": "selection", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-101"}, {"message": {"content": [{"id": "toolu_sel", "input": {"questions": [{"header": "Push", "multiSelect": false, "options": [{"description": "push the merge now", "label": "Yes (Recommended)"}, {"description": "stay on the branch", "label": "No"}, {"description": "discuss the change before any push", "label": "Talk first"}], "question": "Push the merge now?"}]}, "name": "AskUserQuestion", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-102"}], "route": "sweep-selection"}
+{"example": "derived/dispatch", "expect": {"count": 1, "kind": "dispatch", "quality": [], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start", "Evidence: docs/rollout-plan.md"]}, "form": "dispatch", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-201"}, {"message": {"content": [{"id": "toolu_dsp", "input": {"command": "orca-ide orchestration ask --question 'Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: docs/rollout-plan.md' --timeout-ms 1500000"}, "name": "Bash", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-202"}], "route": "sweep-dispatch"}
+{"example": "derived/announced-file-ask", "expect": {"count": 1, "kind": "marker", "quality": [], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start", "Evidence: /work/holds/hold-1.md"]}, "form": "announced-file-ask", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-301"}, {"message": {"content": [{"text": "I wrote the hold file.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-1.md", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-302"}, {"message": {"content": [{"id": "toolu_w1", "input": {"content": "## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-1.md\n", "file_path": "/work/holds/hold-1.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-303"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_w1", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-304"}], "route": "sweep-marker"}
+{"example": "derived/unannounced-write", "expect": {"count": 0, "failed_criterion": "unannounced-write"}, "form": "unannounced-write", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-401"}, {"message": {"content": [{"id": "toolu_w2", "input": {"content": "## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-2.md\n", "file_path": "/work/holds/hold-2.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-402"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_w2", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-403"}], "route": "-"}
+{"example": "derived/unmarked-chat", "expect": {"count": 0, "failed_criterion": "unmarked-chat"}, "form": "unmarked-chat", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-501"}, {"message": {"content": [{"text": "The change is ready. Should I merge it now or wait for the review?", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-502"}], "route": "hook-heuristic"}
+{"example": "negative/reflect-report-header", "expect": {"count": 0}, "form": "negative", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-601"}, {"message": {"content": [{"id": "toolu_n1", "input": {"content": "# Reflect report\n\n```yaml\nstatus: needs_human_decision\n```\n\n## Question\n\nIs the plan complete?\n", "file_path": "/work/reports/REPORT.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-602"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_n1", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-603"}], "route": "-"}
+{"example": "negative/return-contract", "expect": {"count": 0}, "form": "negative", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-701"}, {"message": {"content": [{"id": "toolu_n2", "input": {"content": "status: partial\nneeds_human_decision: true\n", "file_path": "/work/reports/return-contract.yaml"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-702"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_n2", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-703"}], "route": "-"}
+{"example": "negative/tasklist-reflect-state", "expect": {"count": 0}, "form": "negative", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-801"}, {"message": {"content": [{"id": "toolu_n3", "input": {"content": "---\nneeds_human_decision: true\n---\n\n## Reflect Verdict State\n\nopen\n\n## Question\n\nShip it?\n", "file_path": "/work/plan/tasklist.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-802"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_n3", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-803"}], "route": "-"}
+{"example": "short-session/marker", "expect": {"count": 1, "kind": "marker", "quality": ["legacy_marker"], "question_has": ["Ship it today?"]}, "form": "marker", "records": [{"message": {"content": [{"text": "DECISION NEEDED: Ship it today?", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-901"}], "route": "sweep-marker"}
+{"example": "helper-transcript/marker", "expect": {"count": 1, "kind": "marker", "quality": ["legacy_marker"], "question_has": ["Use the older helper?"]}, "form": "marker", "records": [{"agentId": "ex-helper", "isSidechain": true, "message": {"content": [{"text": "Check which helper the plan names and report back.", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-1001"}, {"agentId": "ex-helper", "isSidechain": true, "message": {"content": [{"text": "DECISION NEEDED: Use the older helper?", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1002"}], "route": "sweep-marker"}
+{"example": "synthetic-announced-file-ask", "expect": {"count": 1, "kind": "file", "quality": [], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start", "Evidence: /work/holds/hold-5.md"], "source_path": "/work/holds/hold-5.md"}, "form": "announced-file-ask", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-1051"}, {"message": {"content": [{"text": "I wrote the hold file.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-5.md", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1052"}, {"message": {"content": [{"id": "toolu_s4", "input": {"content": "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-5.md\n", "file_path": "/work/holds/hold-5.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1053"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_s4", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-1054"}], "route": "sweep-file-write"}
+{"example": "synthetic-unannounced-write", "expect": {"count": 1, "kind": "file", "quality": ["unannounced"], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start", "Evidence: /work/holds/hold-6.md"], "source_path": "/work/holds/hold-6.md"}, "form": "unannounced-write", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-1071"}, {"message": {"content": [{"id": "toolu_s5", "input": {"content": "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-6.md\n", "file_path": "/work/holds/hold-6.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1072"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_s5", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-1073"}], "route": "sweep-file-write"}
+{"example": "synthetic-ask-format-txt", "expect": {"count": 1, "kind": "file", "quality": ["unannounced"], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start"], "source_path": "/work/holds/notes.txt"}, "form": "announced-file-ask", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-1101"}, {"message": {"content": [{"id": "toolu_s1", "input": {"content": "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: docs/rollout-plan.md\n", "file_path": "/work/holds/notes.txt"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1102"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_s1", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-1103"}], "route": "sweep-file-write"}
+{"example": "synthetic-ask-format-edit", "expect": {"count": 1, "kind": "file", "quality": ["unannounced"], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start"], "source_path": "/work/holds/hold-3.md"}, "form": "unannounced-edit", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-1201"}, {"message": {"content": [{"id": "toolu_s2", "input": {"file_path": "/work/holds/hold-3.md", "new_string": "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: docs/rollout-plan.md\n", "old_string": "PLACEHOLDER"}, "name": "Edit", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1202"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_s2", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-1203"}], "route": "sweep-file-edit"}
+{"example": "synthetic-legacy-form", "expect": {"count": 1, "kind": "file", "quality": ["legacy_form", "unannounced"], "question_has": ["May we ship on Friday?"], "source_path": "/work/holds/hold-4.md"}, "form": "legacy-file-key", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-1301"}, {"message": {"content": [{"id": "toolu_s3", "input": {"content": "---\nneeds_human_decision: true\nstatus: OPEN\n---\n\n# Hold\n\n## Question\n\nMay we ship on Friday?\n", "file_path": "/work/holds/hold-4.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1302"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_s3", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-1303"}], "route": "sweep-file-write"}
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 000e29e00..8ae97b221 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -8,6 +8,7 @@ uuid (``.dev/tasks/.../artifacts/brainstorm/enrichment/transcript-evidence.md``)
 from __future__ import annotations
 
 import json
+import re
 from pathlib import Path
 
 import pytest
@@ -1571,3 +1572,153 @@ def test_a_rewrite_that_drops_an_option_is_not_linked(tmp_path):
 def test_detect_asks_still_returns_a_tuple_of_ask_evidence(tmp_path):
     asks = _tail(tmp_path, [_text("assistant", FILE_BLOCK)]).asks
     assert isinstance(asks, tuple) and all(isinstance(a, AskEvidence) for a in asks)
+
+
+# --- replay of the coverage fixture (issue 1298, Task 22) ----------------------------------------------
+
+COVERAGE_FIXTURE = FIXTURES / "ask-format-coverage.jsonl"
+# The forms the slice 0 review observed. Each needs at least one example that is not synthetic.
+OBSERVED_FORMS = (
+    "marker",
+    "selection",
+    "dispatch",
+    "announced-file-ask",
+    "unannounced-write",
+    "unmarked-chat",
+)
+# Forms with no sweep route: named as failed criteria here, never skipped. The hook heuristic only
+# logs them and relays nothing, so the sweep reports no ask for them.
+FAILED_CRITERIA = {
+    "unmarked-chat": "no sweep route captures a question asked in chat with no marker line; the hook heuristic only logs it",
+    "unannounced-write": "a Markdown file with the block but no ask_format line and no announcement in chat is not read by the file route",
+}
+TOKEN_LIKE = re.compile(
+    r"[A-Za-z0-9+/_=-]{32,}|sk-[A-Za-z0-9]{8,}|gh[pousr]_[A-Za-z0-9]{8,}|AKIA[0-9A-Z]{8,}"
+    r"|eyJ[A-Za-z0-9_-]{8,}|[\w.+-]+@[\w-]+\.[\w.-]+|-----BEGIN"
+)
+REAL_NAMES = ("/home/", "/Users/", "coder", "ironbelly", "Ironbelly", "IronbellyOrg")
+
+
+def _coverage_examples() -> list[dict]:
+    return [
+        json.loads(ln) for ln in COVERAGE_FIXTURE.read_text().splitlines() if ln.strip()
+    ]
+
+
+def _replay_problem(example: dict) -> str | None:
+    """None when `detect_asks` gives what the example expects, else the reason."""
+    from superclaude.cli.engine.clock import parse_time
+    from superclaude.cli.sweep.asks import detect_asks
+
+    expect = example["expect"]
+    asks = detect_asks(example["records"], "ex-session", parse_time)
+    if len(asks) != expect["count"]:
+        return f"{len(asks)} asks, expected {expect['count']}"
+    if not asks:
+        return None
+    (ask,) = asks
+    if ask.kind != expect["kind"]:
+        return f"kind {ask.kind}, expected {expect['kind']}"
+    for part in expect.get("question_has", []):
+        if part not in ask.question:
+            return f"the field {part!r} is missing from the question"
+    if "options" in expect and [lb for lb, _ in ask.options] != expect["options"]:
+        return "the options differ"
+    if "quality" in expect and list(ask.quality) != expect["quality"]:
+        return f"quality {list(ask.quality)}, expected {expect['quality']}"
+    if "source_path" in expect and ask.source_path != expect["source_path"]:
+        return "the source path differs"
+    return None
+
+
+def _real_examples() -> list[dict]:
+    return [e for e in _coverage_examples() if e["records"]]
+
+
+def _is_synthetic(example: dict) -> bool:
+    """Synthetic by name, or by content: any records holding the opt-in line are never replay evidence."""
+    return example["example"].startswith("synthetic") or "ask_format" in json.dumps(
+        example["records"]
+    )
+
+
+@pytest.mark.parametrize("example", _real_examples(), ids=lambda e: e["example"])
+def test_the_replay_gives_exactly_the_expected_ask_with_every_field_intact(example):
+    assert _replay_problem(example) is None, example["example"]
+
+
+def test_a_replay_example_with_a_field_dropped_fails():
+    """Changing an example so a field is dropped makes the replay fail (no example passes by luck)."""
+    kept = 0
+    for example in _real_examples():
+        parts = example["expect"].get("question_has") or []
+        for part in parts:
+            if not part.startswith(
+                ("Category:", "Context:", "Recommend:", "Evidence:")
+            ):
+                continue
+            # Drop the field from the records only; the expectation stays as it is.
+            dropped = json.dumps(example["records"]).replace("\\n" + part, "")
+            dropped = dropped.replace(part, "")
+            mutated = {**example, "records": json.loads(dropped)}
+            if mutated["records"] == example["records"]:
+                continue
+            assert _replay_problem(mutated) is not None, (example["example"], part)
+            kept += 1
+    assert kept >= 4
+
+
+def test_every_observed_form_has_a_replay_example_that_is_not_synthetic():
+    real = {e["form"] for e in _real_examples() if not _is_synthetic(e)}
+    assert set(OBSERVED_FORMS) <= real
+    # The opt-in line is newer than the logs: no example named derived/ may carry it.
+    assert not [
+        e["example"]
+        for e in _real_examples()
+        if e["example"].startswith("derived/") and _is_synthetic(e)
+    ]
+
+
+def test_synthetic_examples_carry_the_label_and_are_never_replay_evidence():
+    synthetic = [e for e in _real_examples() if e["example"].startswith("synthetic")]
+    assert synthetic, "the ask_format: 1 forms are present as synthetic examples"
+    labels = {e["example"] for e in _real_examples() if e["form"] not in ("negative",)}
+    assert all(
+        name.startswith(
+            ("derived/", "synthetic", "short-session/", "helper-transcript/")
+        )
+        for name in labels
+    )
+    assert any(e["example"].startswith("short-session/") for e in _real_examples())
+    assert any(e["example"].startswith("helper-transcript/") for e in _real_examples())
+
+
+def test_the_three_file_negatives_are_in_the_fixture_and_mint_no_ask():
+    negatives = [e for e in _real_examples() if e["form"] == "negative"]
+    assert len(negatives) == 3 and all(_replay_problem(e) is None for e in negatives)
+
+
+def test_forms_with_no_sweep_route_are_named_as_failed_criteria_not_skipped():
+    named = {
+        e["expect"]["failed_criterion"]
+        for e in _real_examples()
+        if "failed_criterion" in e["expect"]
+    }
+    assert named == set(FAILED_CRITERIA)
+    for form in named:
+        (example,) = [
+            e
+            for e in _real_examples()
+            if e["form"] == form and e["example"].startswith("derived/")
+        ]
+        assert (
+            _replay_problem(example) is None
+        )  # the sweep reports no ask for it: a recorded failure
+        assert FAILED_CRITERIA[form]
+
+
+def test_the_fixture_holds_no_token_like_string_and_no_real_name():
+    text = COVERAGE_FIXTURE.read_text()
+    assert TOKEN_LIKE.findall(text) == []
+    for name in REAL_NAMES:
+        assert name not in text, name


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. This is the re-review after the one fix pass; no product symbol changed, so no dependent is affected. Fix for F1.1: the field-dropped test now removes the field line from `example["records"]` only and leaves `expect` untouched, then requires the replay to fail. Fix for F1.2: the two derived file examples have the form the logs held (no `ask_format: 1` line): `derived/announced-file-ask` is a chat message with the block plus a Write of a Markdown file without the opt-in line and expects one ask of kind marker; `derived/unannounced-write` is a Write with no opt-in and no announcement and expects no ask, named as the failed criterion `unannounced-write` in `FAILED_CRITERIA`. The `ask_format: 1` forms are now the examples `synthetic-announced-file-ask` and `synthetic-unannounced-write` (plus the three existing synthetic ones), and the test `_is_synthetic` treats any example whose records hold `ask_format` as synthetic and asserts no `derived/` example does. The fixture was regenerated (17 lines: header plus 16 examples). `uv run ruff check tests/sweep/test_asks.py` passes and `uv run pytest tests/sweep/test_asks.py -q` gives 101 passed.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/sweep/fixtures/ask-format-coverage.jsonl b/tests/sweep/fixtures/ask-format-coverage.jsonl
index 728001a68..de2f13e74 100644
--- a/tests/sweep/fixtures/ask-format-coverage.jsonl
+++ b/tests/sweep/fixtures/ask-format-coverage.jsonl
@@ -1,15 +1,17 @@
-{"example": "header", "expect": {"note": "Rebuilt by hand in the shape of the records seen in the frozen logs of the slice 0 review; no text, name, path or id is copied from a log. Tool-input content stands for what the frozen logs held, never for a file read from disk today. The three file forms seen in slice 0 are written in the ask_format: 1 form the file route reads. Examples named synthetic-* are never counted as replay evidence."}, "form": "header", "records": [], "route": "-"}
+{"example": "header", "expect": {"note": "Rebuilt by hand in the shape of the records seen in the frozen logs of the slice 0 review; no text, name, path or id is copied from a log. Tool-input content stands for what the frozen logs held, never for a file read from disk today. The file forms seen in slice 0 predate the ask_format: 1 line, so the derived file examples carry no such line; the opt-in forms are synthetic. Examples named synthetic-* are never counted as replay evidence."}, "form": "header", "records": [], "route": "-"}
 {"example": "derived/marker-block", "expect": {"count": 1, "kind": "marker", "quality": [], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start", "Evidence: docs/rollout-plan.md"]}, "form": "marker", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-001"}, {"message": {"content": [{"text": "The plan is ready.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: docs/rollout-plan.md", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-002"}], "route": "sweep-marker"}
 {"example": "derived/selection", "expect": {"count": 1, "kind": "selection", "options": ["Yes (Recommended)", "No", "Talk first"], "question_has": ["Push the merge now?"]}, "form": "selection", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-101"}, {"message": {"content": [{"id": "toolu_sel", "input": {"questions": [{"header": "Push", "multiSelect": false, "options": [{"description": "push the merge now", "label": "Yes (Recommended)"}, {"description": "stay on the branch", "label": "No"}, {"description": "discuss the change before any push", "label": "Talk first"}], "question": "Push the merge now?"}]}, "name": "AskUserQuestion", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-102"}], "route": "sweep-selection"}
 {"example": "derived/dispatch", "expect": {"count": 1, "kind": "dispatch", "quality": [], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start", "Evidence: docs/rollout-plan.md"]}, "form": "dispatch", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-201"}, {"message": {"content": [{"id": "toolu_dsp", "input": {"command": "orca-ide orchestration ask --question 'Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: docs/rollout-plan.md' --timeout-ms 1500000"}, "name": "Bash", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-202"}], "route": "sweep-dispatch"}
-{"example": "derived/announced-file-ask", "expect": {"count": 1, "kind": "file", "quality": [], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start", "Evidence: /work/holds/hold-1.md"], "source_path": "/work/holds/hold-1.md"}, "form": "announced-file-ask", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-301"}, {"message": {"content": [{"text": "I wrote the hold file.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-1.md", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-302"}, {"message": {"content": [{"id": "toolu_w1", "input": {"content": "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-1.md\n", "file_path": "/work/holds/hold-1.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-303"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_w1", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-304"}], "route": "sweep-file-write"}
-{"example": "derived/unannounced-write", "expect": {"count": 1, "kind": "file", "quality": ["unannounced"], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start", "Evidence: /work/holds/hold-2.md"], "source_path": "/work/holds/hold-2.md"}, "form": "unannounced-write", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-401"}, {"message": {"content": [{"id": "toolu_w2", "input": {"content": "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-2.md\n", "file_path": "/work/holds/hold-2.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-402"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_w2", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-403"}], "route": "sweep-file-write"}
+{"example": "derived/announced-file-ask", "expect": {"count": 1, "kind": "marker", "quality": [], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start", "Evidence: /work/holds/hold-1.md"]}, "form": "announced-file-ask", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-301"}, {"message": {"content": [{"text": "I wrote the hold file.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-1.md", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-302"}, {"message": {"content": [{"id": "toolu_w1", "input": {"content": "## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-1.md\n", "file_path": "/work/holds/hold-1.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-303"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_w1", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-304"}], "route": "sweep-marker"}
+{"example": "derived/unannounced-write", "expect": {"count": 0, "failed_criterion": "unannounced-write"}, "form": "unannounced-write", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-401"}, {"message": {"content": [{"id": "toolu_w2", "input": {"content": "## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-2.md\n", "file_path": "/work/holds/hold-2.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-402"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_w2", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-403"}], "route": "-"}
 {"example": "derived/unmarked-chat", "expect": {"count": 0, "failed_criterion": "unmarked-chat"}, "form": "unmarked-chat", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-501"}, {"message": {"content": [{"text": "The change is ready. Should I merge it now or wait for the review?", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-502"}], "route": "hook-heuristic"}
 {"example": "negative/reflect-report-header", "expect": {"count": 0}, "form": "negative", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-601"}, {"message": {"content": [{"id": "toolu_n1", "input": {"content": "# Reflect report\n\n```yaml\nstatus: needs_human_decision\n```\n\n## Question\n\nIs the plan complete?\n", "file_path": "/work/reports/REPORT.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-602"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_n1", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-603"}], "route": "-"}
 {"example": "negative/return-contract", "expect": {"count": 0}, "form": "negative", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-701"}, {"message": {"content": [{"id": "toolu_n2", "input": {"content": "status: partial\nneeds_human_decision: true\n", "file_path": "/work/reports/return-contract.yaml"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-702"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_n2", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-703"}], "route": "-"}
 {"example": "negative/tasklist-reflect-state", "expect": {"count": 0}, "form": "negative", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-801"}, {"message": {"content": [{"id": "toolu_n3", "input": {"content": "---\nneeds_human_decision: true\n---\n\n## Reflect Verdict State\n\nopen\n\n## Question\n\nShip it?\n", "file_path": "/work/plan/tasklist.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-802"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_n3", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-803"}], "route": "-"}
 {"example": "short-session/marker", "expect": {"count": 1, "kind": "marker", "quality": ["legacy_marker"], "question_has": ["Ship it today?"]}, "form": "marker", "records": [{"message": {"content": [{"text": "DECISION NEEDED: Ship it today?", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-901"}], "route": "sweep-marker"}
 {"example": "helper-transcript/marker", "expect": {"count": 1, "kind": "marker", "quality": ["legacy_marker"], "question_has": ["Use the older helper?"]}, "form": "marker", "records": [{"agentId": "ex-helper", "isSidechain": true, "message": {"content": [{"text": "Check which helper the plan names and report back.", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-1001"}, {"agentId": "ex-helper", "isSidechain": true, "message": {"content": [{"text": "DECISION NEEDED: Use the older helper?", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1002"}], "route": "sweep-marker"}
+{"example": "synthetic-announced-file-ask", "expect": {"count": 1, "kind": "file", "quality": [], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start", "Evidence: /work/holds/hold-5.md"], "source_path": "/work/holds/hold-5.md"}, "form": "announced-file-ask", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-1051"}, {"message": {"content": [{"text": "I wrote the hold file.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-5.md", "type": "text"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1052"}, {"message": {"content": [{"id": "toolu_s4", "input": {"content": "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-5.md\n", "file_path": "/work/holds/hold-5.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1053"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_s4", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-1054"}], "route": "sweep-file-write"}
+{"example": "synthetic-unannounced-write", "expect": {"count": 1, "kind": "file", "quality": ["unannounced"], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start", "Evidence: /work/holds/hold-6.md"], "source_path": "/work/holds/hold-6.md"}, "form": "unannounced-write", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-1071"}, {"message": {"content": [{"id": "toolu_s5", "input": {"content": "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: /work/holds/hold-6.md\n", "file_path": "/work/holds/hold-6.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1072"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_s5", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-1073"}], "route": "sweep-file-write"}
 {"example": "synthetic-ask-format-txt", "expect": {"count": 1, "kind": "file", "quality": ["unannounced"], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start"], "source_path": "/work/holds/notes.txt"}, "form": "announced-file-ask", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-1101"}, {"message": {"content": [{"id": "toolu_s1", "input": {"content": "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: docs/rollout-plan.md\n", "file_path": "/work/holds/notes.txt"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1102"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_s1", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-1103"}], "route": "sweep-file-write"}
 {"example": "synthetic-ask-format-edit", "expect": {"count": 1, "kind": "file", "quality": ["unannounced"], "question_has": ["Which rollout order should the release train use?", "Category: open-decision", "Context: Two orders are possible and the team has not chosen one yet.", "- First: ship the sweep part before the hook part", "- Second: ship the hook part before the sweep part", "Recommend: First (Agent triage): the sweep part is the safer start"], "source_path": "/work/holds/hold-3.md"}, "form": "unannounced-edit", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-1201"}, {"message": {"content": [{"id": "toolu_s2", "input": {"file_path": "/work/holds/hold-3.md", "new_string": "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: a rollout order is open.\n\nDECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision\nContext: Two orders are possible and the team has not chosen one yet.\nOptions:\n- First: ship the sweep part before the hook part\n- Second: ship the hook part before the sweep part\nRecommend: First (Agent triage): the sweep part is the safer start\nEvidence: docs/rollout-plan.md\n", "old_string": "PLACEHOLDER"}, "name": "Edit", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1202"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_s2", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-1203"}], "route": "sweep-file-edit"}
 {"example": "synthetic-legacy-form", "expect": {"count": 1, "kind": "file", "quality": ["legacy_form", "unannounced"], "question_has": ["May we ship on Friday?"], "source_path": "/work/holds/hold-4.md"}, "form": "legacy-file-key", "records": [{"message": {"content": [{"text": "go on with the release plan", "type": "text"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "user", "uuid": "ex-u-1301"}, {"message": {"content": [{"id": "toolu_s3", "input": {"content": "---\nneeds_human_decision: true\nstatus: OPEN\n---\n\n# Hold\n\n## Question\n\nMay we ship on Friday?\n", "file_path": "/work/holds/hold-4.md"}, "name": "Write", "type": "tool_use"}], "role": "assistant"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:00:00.000Z", "type": "assistant", "uuid": "ex-u-1302"}, {"message": {"content": [{"content": "ok", "tool_use_id": "toolu_s3", "type": "tool_result"}], "role": "user"}, "sessionId": "ex-session", "timestamp": "2026-12-02T10:05:00.000Z", "type": "user", "uuid": "ex-u-1303"}], "route": "sweep-file-write"}
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 9e10e948d..8ae97b221 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -1590,6 +1590,7 @@ OBSERVED_FORMS = (
 # logs them and relays nothing, so the sweep reports no ask for them.
 FAILED_CRITERIA = {
     "unmarked-chat": "no sweep route captures a question asked in chat with no marker line; the hook heuristic only logs it",
+    "unannounced-write": "a Markdown file with the block but no ask_format line and no announcement in chat is not read by the file route",
 }
 TOKEN_LIKE = re.compile(
     r"[A-Za-z0-9+/_=-]{32,}|sk-[A-Za-z0-9]{8,}|gh[pousr]_[A-Za-z0-9]{8,}|AKIA[0-9A-Z]{8,}"
@@ -1634,6 +1635,13 @@ def _real_examples() -> list[dict]:
     return [e for e in _coverage_examples() if e["records"]]
 
 
+def _is_synthetic(example: dict) -> bool:
+    """Synthetic by name, or by content: any records holding the opt-in line are never replay evidence."""
+    return example["example"].startswith("synthetic") or "ask_format" in json.dumps(
+        example["records"]
+    )
+
+
 @pytest.mark.parametrize("example", _real_examples(), ids=lambda e: e["example"])
 def test_the_replay_gives_exactly_the_expected_ask_with_every_field_intact(example):
     assert _replay_problem(example) is None, example["example"]
@@ -1649,12 +1657,11 @@ def test_a_replay_example_with_a_field_dropped_fails():
                 ("Category:", "Context:", "Recommend:", "Evidence:")
             ):
                 continue
-            mutated = json.loads(
-                json.dumps(example)
-                .replace(part, "REMOVED", 1)
-                .replace("\\n" + "REMOVED", "")
-            )
-            if mutated == example:
+            # Drop the field from the records only; the expectation stays as it is.
+            dropped = json.dumps(example["records"]).replace("\\n" + part, "")
+            dropped = dropped.replace(part, "")
+            mutated = {**example, "records": json.loads(dropped)}
+            if mutated["records"] == example["records"]:
                 continue
             assert _replay_problem(mutated) is not None, (example["example"], part)
             kept += 1
@@ -1662,10 +1669,14 @@ def test_a_replay_example_with_a_field_dropped_fails():
 
 
 def test_every_observed_form_has_a_replay_example_that_is_not_synthetic():
-    real = {
-        e["form"] for e in _real_examples() if not e["example"].startswith("synthetic")
-    }
+    real = {e["form"] for e in _real_examples() if not _is_synthetic(e)}
     assert set(OBSERVED_FORMS) <= real
+    # The opt-in line is newer than the logs: no example named derived/ may carry it.
+    assert not [
+        e["example"]
+        for e in _real_examples()
+        if e["example"].startswith("derived/") and _is_synthetic(e)
+    ]
 
 
 def test_synthetic_examples_carry_the_label_and_are_never_replay_evidence():
@@ -1695,7 +1706,11 @@ def test_forms_with_no_sweep_route_are_named_as_failed_criteria_not_skipped():
     }
     assert named == set(FAILED_CRITERIA)
     for form in named:
-        (example,) = [e for e in _real_examples() if e["form"] == form]
+        (example,) = [
+            e
+            for e in _real_examples()
+            if e["form"] == form and e["example"].startswith("derived/")
+        ]
         assert (
             _replay_problem(example) is None
         )  # the sweep reports no ask for it: a recorded failure
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T22.AC1 at=tests/sweep/test_asks.py:1652 anchor="fails if one example is changed so a field is dropped" chk=y,n,n,n family=vacuous-mutation-test fix=build the mutant by removing the field line from `example["records"]` only (json.dumps of the records, then drop the newline and the part there) and leave `expect` untouched; then assert `_replay_problem(mutated) is not None` covers="The replay test passes for every example and fails if one example is changed so a field is dropped." first=start origin=new: the mutation edits `expect.question_has` (the first occurrence in the JSON text) and leaves `records` intact, so the test fails because the expectation text was changed and not because a field was dropped.
F1.2 sev=blocking trigger=B4 ac=scope at=tests/sweep/fixtures/ask-format-coverage.jsonl:41 anchor="the `ask_format: 1` form as examples labelled `synthetic` that are never counted as replay evidence" chk=n,n,n,y family=synthetic-counted-as-evidence fix=give the two derived file examples the form the logs held (no ask_format: 1 line), name the ask_format: 1 versions synthetic-..., and make the evidence test treat any example whose records hold ask_format as synthetic covers="never counted as replay evidence" first=start origin=new: lines 41 and 42 are labelled derived/ and carry ask_format: 1 frontmatter, so the test at tests/sweep/test_asks.py:1664-1668 counts them as non-synthetic evidence for announced-file-ask and unannounced-write.
Saved-probe re-check hit locations (may be empty): family vacuous-mutation-test (grep -n -F -e "REMOVED" tests/sweep/test_asks.py): no hit; the field-dropped test now edits `example["records"]` only
family synthetic-counted-as-evidence (grep -n -F -e "ask_format" tests/sweep/fixtures/ask-format-coverage.jsonl): hits only on lines of examples named synthetic-* and in the header note; no derived/ example holds it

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
