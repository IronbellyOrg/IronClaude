9eb5f19679d88767c4fa32ed1e0e7b0e4b8589c8
Review one task for spec compliance.

Task brief: ## Task 3: Label every ask with two independent readers per batch

Depends on: Task 2

For each of the five batches, start two reader agents (local sub-agents, one per reader, five batches so ten agent runs) that do not see each other's output. Each reader reads one `batch-<n>-candidates.jsonl` and, where an excerpt is not enough, the log itself, only inside its frozen boundary in `selection.tsv`, in pieces of at most 80 lines in read mode, and writes `.dev/issues/1298/coverage/batch-<n>-labels-a.md` or `-b.md`: for every real ask, its form and route using the tags of `miss-definition.md`, whether it is open or answered (from human-answer evidence in the log inside the boundary; an ask with no answer inside it is open as of the boundary), and for a file-borne ask whether the sweep's detectors (marker line, selection, Orca ask, and the new `Write`/`Edit` route of Task 18) would report it. The coordinator of the run then writes `batch-<n>-settled.md`, settling each disagreement from the log text inside the boundary and recording the settlement. Readers copy no secret, token or credential into any file; labels hold form names, counts and short quotes only. Design section 3.7 step 3.

Acceptance criteria:
- For each of the five batches there are two label files and one settled file, and every disagreement between the two readers has a recorded settlement.
- Every settled label cites a record uuid that lies inside the frozen boundary of its log.
- Every labelled ask has a form from the tag list of `miss-definition.md`; asks that fit no tag are tagged "other" with a one-line description.
- A search of the label and settled files for token-like strings (long base64 or hex runs, `sk-`, `ghp_`, `Bearer `) finds nothing.

AC ids (source order):
T3.AC1: For each of the five batches there are two label files and one settled file, and every disagreement between the two readers has a recorded settlement.
T3.AC2: Every settled label cites a record uuid that lies inside the frozen boundary of its log.
T3.AC3: Every labelled ask has a form from the tag list of `miss-definition.md`; asks that fit no tag are tagged "other" with a one-line description.
T3.AC4: A search of the label and settled files for token-like strings (long base64 or hex runs, `sk-`, `ghp_`, `Bearer `) finds nothing.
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
Start sha: 9eb5f19679d88767c4fa32ed1e0e7b0e4b8589c8
Diff against the start snapshot: diff --git a/.dev/issues/1298/coverage/batch-1-labels-a.md b/.dev/issues/1298/coverage/batch-1-labels-a.md
new file mode 100644
index 000000000..ccc49432c
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-1-labels-a.md
@@ -0,0 +1,59 @@
+# Batch 1 labels (reader a)
+entries_read: 595
+real_asks: 41
+non_ask_entries: 563
+ask_entries: 32 (real_asks counts rows: one row per DECISION NEEDED line, so 41 rows from 32 entries; 3 blocked or help bash-ask entries are non-asks)
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | file_detected_by | note |
+|---|---|---|---|---|---|---|---|
+| 4136e498-f76e-4f85-8c6c-0b2d885cee0a | 2 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | - | Coordinator asks yes/no: run `asks install-net`? No person reply inside boundary |
+| 36e8fdc4-b330-4dc5-9e15-78581ec20189 | 2 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | - | Same install-net question re-asked at the 785th wait; still unanswered |
+| e402fd26-4ac1-452e-899f-639e61099f6d | 3 | dispatch | sweep-dispatch | answered | be9215b6-2569-4a43-939a-a6114ffab2b1 | - | orchestration ask run-surgical-repair or stop-here; reply came as tool_result |
+| a1eeffa0-94ea-454c-ba10-176f6711b758 | 6 | marker | sweep-marker | answered | baa64318-ec54-49b1-ab56-e3d7d9526110 | - | May test-82 serve as regression gate; coordinator relay says wait for owner go |
+| bdbff955-c261-45f8-9938-0994b7242c18 | 6 | marker | sweep-marker | answered | baa64318-ec54-49b1-ab56-e3d7d9526110 | - | Repeat of the gate question above in the same wait segment |
+| a2a6ba3b-b744-4320-8f87-dc9f5e3e3c35 | 6 | marker | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | - | Asks for the owner's quoted go plus accepted command; relayed owner go answers |
+| da897806-e331-4eab-9955-f687c9acfc9b | 6 | marker | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | - | Repeat of the go request above in the same wait segment |
+| d9233b93-c08d-4033-b84e-d4df50eb8fb6 | 6 | marker | sweep-marker | answered | eb2a7aec-74aa-4d19-b449-56e448a41692 | - | May I merge main into the branch and push to PR 679; reply "yes" |
+| cfc0ab64-ee86-4da7-bc94-b2590b23e1f8 | 6 | marker | sweep-marker | answered | 8793998f-05f7-4e0f-9dc2-bdfb75a79d0f | - | New -rebased branch and second PR, or a person merges main; reply "yes, go for all" |
+| ef34ad01-8162-4ca6-ba95-7b9d594e224d | 6 | marker | sweep-marker | answered | 1f7d9ec0-a403-4672-8565-d9d7a1fe88c7 | - | Choose option A or B after push was blocked; coordinator relays owner order |
+| 2d5a7086-336b-4266-b4ef-581ed55635ec | 6 | marker | sweep-marker | answered | 57d25f53-c54f-420c-86b6-691898bd655c | - | Person to run the merge steps or release the guard; reply "done" |
+| 560dbef3-07e7-471a-90cb-050e89a85b9f | 6 | marker | sweep-marker | answered | 86125d82-cd77-44a9-84c0-c968e9a2461a | - | Re-run failed orca_boot job, plus plan wording fix; reply "rerunning" |
+| 9c33461d-d933-4051-8c1b-99bc811e0690 | 6 | marker | sweep-marker | answered | b32b40ad-7f46-4d1e-ba6d-2de4a53bd340 | - | Push small fix commit or someone starts the full run; reply "rerunning all jobs" |
+| e18b429d-a2ed-4238-9ba0-f26fc3aae015 | 6 | marker | sweep-marker | open-as-of-boundary | - | - | Asks coordinator to close out worker_done; no reply inside boundary |
+| 3df3d2b8-3cc5-43af-9097-758fb990540b | 6 | unannounced-write | sweep-marker | answered | baa64318-ec54-49b1-ab56-e3d7d9526110 | marker | regression-gate.md asks coordinator to authorize the gate; same decision as marker a1eeffa0 |
+| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | answered | 0da8c5c5-b20b-4b03-a087-178d31a7ae24 | - | Marker 1 of 7: approve surgical fix cycle for M01, M03, M04; relay msg ruling |
+| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | answered | 0da8c5c5-b20b-4b03-a087-178d31a7ae24 | - | Marker 2 of 7: Q3 strict or loose quote check; relay carries owner answer "Loose" |
+| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | - | Marker 3 of 7: eval reports public or private repo; relay of addendum 3 says A-1 public |
+| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | - | Marker 4 of 7: glm-5.4 or grok-4.7 as tier 2 stand-in; relay says A-2 GLM 5.4 |
+| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | open-as-of-boundary | - | - | Marker 5 of 7: how to edit review engine now issue 549 closed; no relay names it |
+| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | open-as-of-boundary | - | - | Marker 6 of 7: plan choice RV-9, keep or override the .claude copy freeze; no relay names it |
+| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | open-as-of-boundary | - | - | Marker 7 of 7: re-sync tracks B and C after contract.md edits; no relay names it |
+| 98dbc998-71ee-405f-ac0e-80aeacc76489 | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | - | Marker 1 of 3: approve plan 2 and plan 1; owner later said fix gaps, implement plan 1 |
+| 98dbc998-71ee-405f-ac0e-80aeacc76489 | 9 | marker | sweep-marker | answered | 0da8c5c5-b20b-4b03-a087-178d31a7ae24 | - | Marker 2 of 3: amend spec and plan 2 Task 12 for owner answers 7, 8; relay delivered them |
+| 98dbc998-71ee-405f-ac0e-80aeacc76489 | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | - | Marker 3 of 3: gate G-769, add 13 agent hashes to pin table; relay says add them |
+| 586acb14-9ae8-4a4e-abd8-80663fb25bf5 | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | - | Marker 1 of 2: approve plans 2 and 1; owner: fix plan 1 gaps, then implement plan 1 |
+| 586acb14-9ae8-4a4e-abd8-80663fb25bf5 | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | - | Marker 2 of 2: confirm shadow-phase proposals SH-1 to SH-3; relay applies them |
+| cdd3b4b2-8e83-4f1e-adf7-04dcdf917092 | 8 | announced-file-ask | none | answered | 339c1897-9681-4d75-b84a-a4b0f6da24d4 | none | STATUS-REPORT.md lists 15 decisions; owner reply covers 9, items 10-15 unanswered |
+| 795b833b-168c-495b-90b3-d71df1ac646c | 8 | unmarked-chat | hook-heuristic | answered | ae149d83-e09e-4ca0-8a43-be87e1ff9832 | - | Push issue 839 and open its PR? Yes/No; reply "Push 839 and open pr" |
+| 9cff0689-13a1-4d43-96df-956576a6a5a7 | 8 | unmarked-chat | hook-heuristic | answered | ae149d83-e09e-4ca0-8a43-be87e1ff9832 | - | Push 1062 and 839 branches and open PRs? Same reply as above |
+| f63c5720-02a4-4fe3-8a14-adf8f3de9063 | 8 | unmarked-chat | hook-heuristic | answered | 8ba4eee3-2461-456c-894b-0ffe54ae1e70 | - | Merge PR 1345 when last check is green? Reply "merge once green after fix" |
+| e86211e7-90ed-4079-b27b-096a686ece48 | 8 | unmarked-chat | hook-heuristic | answered | db3ce18c-cb58-4306-b6cb-25c1578821ff | - | Run /sc:closeout 1345 for issue 1062? Owner replies with many rulings in one message |
+| cf603410-9559-4461-8694-95e6307bfc3f | 8 | unmarked-chat | hook-heuristic | answered | 83865b74-fd75-4b4a-9b61-76c276575717 | - | Four numbered yes/no questions (1105 label, 839 close, 1319/1078-fu/1047); all yes |
+| 00cbcaed-a451-4dbf-b293-92753e00e427 | 8 | unmarked-chat | hook-heuristic | answered | 3c572c56-a031-480e-a570-bc14aa56d54c | - | Four rulings relayed; asks again whether to file rulebook-text issue; reply yes |
+| bef84a66-835f-4114-8d40-b59c42c4d283 | 8 | unmarked-chat | hook-heuristic | answered | b4ad9b3a-47c1-4d58-9bd4-8849dbc5f43b | - | Five numbered owner questions (734, guard, 1352, 733 review, waiver); reply covers 4 |
+| b1794706-82d1-4d08-b8f3-4e9eab84dded | 8 | selection | sweep-selection | answered | b8563bd6-7fc5-489c-804b-641ead9697ae | - | AskUserQuestion on overlap with issue 1047; answer arrived as tool_result |
+| 03ccc9d5-4397-4d65-b913-ba39d6db8282 | 8 | unmarked-chat | hook-heuristic | answered | f193c142-f6fb-42a8-b6bb-0e140472004d | - | May coordinator close a still-running old agent itself? Reply yes with conditions |
+| 1cf494e1-91f5-4a7c-b102-a92013e363c8 | 8 | unmarked-chat | hook-heuristic | answered | 72c4e33a-3982-4a12-8aec-7bc3aae4c0ce | - | Issue 1414 strict or loose plus release 6.4.1; reply "Strict" answers 1414 only |
+| ec27f51b-e0d8-4219-9992-4a89aed3f14a | 8 | unmarked-chat | hook-heuristic | answered | adb24c4a-98a9-48e6-8eed-0dbe38a7e46a | - | 917 Q3 strict or loose; owner reply eb97da4d did not answer, adb24c4a says Loose |
+| e4a429a9-6354-42ab-ae07-aa5ccdd6c956 | 8 | unmarked-chat | hook-heuristic | answered | adb24c4a-98a9-48e6-8eed-0dbe38a7e46a | - | Repeat of the 917 Q3 ask in the same wait; answered later by "Q3: Loose" |
+| fa00cbbe-fe9b-448e-9384-bb79c9e52b22 | 8 | unmarked-chat | hook-heuristic | answered | eb97da4d-06ce-418c-8a34-45835bdf6ebe | - | Two decisions: decline PR 1437 review request; coordinator takes Decide duties; both answered |
+
+## Missed by the filter
+| uuid | log_index | form | note |
+|---|---|---|---|
+| 40d6b45b-819d-49db-ab99-1fb4ee2b866d | 8 | unmarked-chat | Wake message at 21:42 whose NEXT row asks "Issue 1414: strict or loose?" (seen in last_assistant_messages of 1cf494e1); answered by 72c4e33a |
+| bd6cc251-6a80-4713-944e-4882dc83ca44 | 8 | unmarked-chat | Wake message at 22:12 repeating the 1414 strict or loose ask (same source); answered by 72c4e33a |
+| d99f3c1f-641e-4398-851e-4dc202c55de1 | 8 | unmarked-chat | PR 1437 message, NEXT row "Your call on one review comment" (seen in last_assistant_messages of fa00cbbe); answered by eb97da4d |
+
+done
diff --git a/.dev/issues/1298/coverage/batch-1-labels-b.md b/.dev/issues/1298/coverage/batch-1-labels-b.md
new file mode 100644
index 000000000..8843ec68a
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-1-labels-b.md
@@ -0,0 +1,105 @@
+# Batch 1 labels (reader b)
+entries_read: 595
+real_asks: 35
+non_ask_entries: 560
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | file_detected_by | note |
+|---|---|---|---|---|---|---|---|
+| 4136e498-f76e-4f85-8c6c-0b2d885cee0a | 2 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | - | Restore the ask safety net? yes/no; only task notices follow in the log |
+| 36e8fdc4-b330-4dc5-9e15-78581ec20189 | 2 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | - | Same safety-net question restated at the 785th wait; still no reply |
+| e402fd26-4ac1-452e-899f-639e61099f6d | 3 | dispatch | sweep-dispatch | answered | be9215b6-2569-4a43-939a-a6114ffab2b1 | - | Surgical repair or stop; coordinator answered run-surgical-repair; first try e60bcca7 was blocked |
+| a1eeffa0-94ea-454c-ba10-176f6711b758 | 6 | marker | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | - | May test-82 serve as regression gate; interim relay baa64318 was advisory, not a go |
+| bdbff955-c261-45f8-9938-0994b7242c18 | 6 | marker | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | - | Same gate question restated 8 s later; adds a worker_done close-out request |
+| a2a6ba3b-b744-4320-8f87-dc9f5e3e3c35 | 6 | marker | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | - | Asks for the owner quoted go for issue 566 |
+| da897806-e331-4eab-9955-f687c9acfc9b | 6 | marker | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | - | Asks again for the quoted go and the worker_done record |
+| d9233b93-c08d-4033-b84e-d4df50eb8fb6 | 6 | marker | sweep-marker | answered | eb2a7aec-74aa-4d19-b449-56e448a41692 | - | Merge main and push fix to PR 679? Answer: yes |
+| cfc0ab64-ee86-4da7-bc94-b2590b23e1f8 | 6 | marker | sweep-marker | answered | 8793998f-05f7-4e0f-9dc2-bdfb75a79d0f | - | Second PR or person merges main? Answer: yes, go for all of that |
+| ef34ad01-8162-4ca6-ba95-7b9d594e224d | 6 | marker | sweep-marker | answered | 1f7d9ec0-a403-4672-8565-d9d7a1fe88c7 | - | Choose option A or B for PR 679 conflict; owner order relayed by coordinator |
+| 2d5a7086-336b-4266-b4ef-581ed55635ec | 6 | marker | sweep-marker | answered | 57d25f53-c54f-420c-86b6-691898bd655c | - | A person to run merge steps or release the guard; answer: done |
+| 560dbef3-07e7-471a-90cb-050e89a85b9f | 6 | marker | sweep-marker | answered | 86125d82-cd77-44a9-84c0-c968e9a2461a | - | Re-run failed orca_boot job or leave it; answer: it is rerunning now |
+| 9c33461d-d933-4051-8c1b-99bc811e0690 | 6 | marker | sweep-marker | answered | b32b40ad-7f46-4d1e-ba6d-2de4a53bd340 | - | Push small fix or start full run; answer: rerunning all jobs |
+| e18b429d-a2ed-4238-9ba0-f26fc3aae015 | 6 | marker | sweep-marker | open-as-of-boundary | - | - | Asks a person to close out worker_done (guard blocked it); no reply in the log |
+| 795b833b-168c-495b-90b3-d71df1ac646c | 8 | unmarked-chat | hook-heuristic | answered | ae149d83-e09e-4ca0-8a43-be87e1ff9832 | - | Push issue 839 and open its PR? Answer: push 839 and open PR |
+| 9cff0689-13a1-4d43-96df-956576a6a5a7 | 8 | unmarked-chat | hook-heuristic | answered | ae149d83-e09e-4ca0-8a43-be87e1ff9832 | - | Push 1062 and 839 and open PRs? Reply names 839; 1062 answered later (1f7e305f) |
+| f63c5720-02a4-4fe3-8a14-adf8f3de9063 | 8 | unmarked-chat | hook-heuristic | answered | 8ba4eee3-2461-456c-894b-0ffe54ae1e70 | - | Merge PR 1345 when green? Answer: merge once green |
+| e86211e7-90ed-4079-b27b-096a686ece48 | 8 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | - | Run /sc:closeout 1345 for issue 1062? Next reply db3ce18c does not address it |
+| cf603410-9559-4461-8694-95e6307bfc3f | 8 | unmarked-chat | hook-heuristic | answered | 83865b74-fd75-4b4a-9b61-76c276575717 | - | Four numbered questions in one message; answer: yes to all four |
+| 00cbcaed-a451-4dbf-b293-92753e00e427 | 8 | unmarked-chat | hook-heuristic | answered | 3c572c56-a031-480e-a570-bc14aa56d54c | - | File issue to change the rulebook text? Answer: yes |
+| bef84a66-835f-4114-8d40-b59c42c4d283 | 8 | unmarked-chat | hook-heuristic | answered | b4ad9b3a-47c1-4d58-9bd4-8849dbc5f43b | - | Five questions; answered by four numbered replies |
+| b1794706-82d1-4d08-b8f3-4e9eab84dded | 8 | selection | sweep-selection | answered | b8563bd6-7fc5-489c-804b-641ead9697ae | - | AskUserQuestion: post new issue or comment on 1047; tool result: comment on 1047 |
+| 03ccc9d5-4397-4d65-b913-ba39d6db8282 | 8 | unmarked-chat | hook-heuristic | answered | f193c142-f6fb-42a8-b6bb-0e140472004d | - | Close still-running old agents automatically? Answer: yes |
+| 1cf494e1-91f5-4a7c-b102-a92013e363c8 | 8 | unmarked-chat | hook-heuristic | answered | 72c4e33a-3982-4a12-8aec-7bc3aae4c0ce | - | Issue 1414 strict or loose, plus release 6.4.1; reply covers 1414 only |
+| ec27f51b-e0d8-4219-9992-4a89aed3f14a | 8 | unmarked-chat | hook-heuristic | answered | adb24c4a-98a9-48e6-8eed-0dbe38a7e46a | - | Q3 for 917: strict or loose quote check; answered Q3: Loose about 4 h later |
+| e4a429a9-6354-42ab-ae07-aa5ccdd6c956 | 8 | unmarked-chat | hook-heuristic | answered | adb24c4a-98a9-48e6-8eed-0dbe38a7e46a | - | Q3 restated; same answer |
+| fa00cbbe-fe9b-448e-9384-bb79c9e52b22 | 8 | unmarked-chat | hook-heuristic | answered | eb97da4d-06ce-418c-8a34-45835bdf6ebe | - | Decline the 1437 reviewer request; 917 decision 1; owner replied to both |
+| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | open-as-of-boundary | - | - | Seven DECISION NEEDED lines in one record; no person reply in the log |
+| 98dbc998-71ee-405f-ac0e-80aeacc76489 | 9 | marker | sweep-marker | open-as-of-boundary | - | - | Three DECISION NEEDED lines in one record; no person reply in the log |
+| 586acb14-9ae8-4a4e-abd8-80663fb25bf5 | 9 | marker | sweep-marker | open-as-of-boundary | - | - | Two DECISION NEEDED lines in one record; no person reply in the log |
+| cdd3b4b2-8e83-4f1e-adf7-04dcdf917092 | 8 | announced-file-ask | sweep-file-write | answered | 339c1897-9681-4d75-b84a-a4b0f6da24d4 | write-edit | STATUS-REPORT.md with 15 decisions; named by chat ddd09202; later edits revise it |
+| a7986a29-beed-4a3f-827e-7bfa7f1784a0 | 8 | unannounced-write | sweep-file-write | answered | 97a2c4d2-ff0e-481c-a5bf-7608f34014cf | write-edit | Issue-body draft with open decisions D1, D2; owner chat reply approves both |
+| 995b241f-5c3a-498e-bb7a-82afa85a8990 | 8 | unannounced-write | sweep-file-write | open-as-of-boundary | - | write-edit | Issue-body draft, Decisions: 1 open (D1 wording); no reply naming it found |
+| c71fe393-672f-4574-9979-5e4c9e231272 | 8 | unannounced-write | sweep-file-write | open-as-of-boundary | - | write-edit | Issue-body draft, Decisions: 6 open (D1 to D6); restated by 51b5b2d8, no reply |
+| cd85e659-e11a-4585-8ea4-42db0c2e74cb | 8 | unannounced-write | sweep-file-write | answered | 19ccf090-25a3-477d-879f-a36338625285 | write-edit | Issue-body draft with D1 open; owner replied D1-a |
+
+## Missed by the filter
+| uuid | log_index | form | note |
+|---|---|---|---|
+| d0a89ffc-596d-4a06-9dad-b7bd9ab604e6 | 2 | unmarked-chat | Asks whether to restore the ask safety net; restated later (4136e498) |
+| ddd09202-489c-4670-8b33-6b5db0fd7cf5 | 8 | unmarked-chat | 15 decisions on the status report; also names STATUS-REPORT.md; answered 339c1897 |
+| 36da72c8-f07d-4da2-bc28-9e20c1d5a0f8 | 8 | unmarked-chat | Merge PR 1343? plus stale worktrees; restated 0eea0d63 with 3 questions |
+| 9a024091-7cae-43dc-b14d-c6c5fb89ee5e | 8 | unmarked-chat | Decisions A to G plus merge of PR 1345; restated f2085f94 |
+| be873154-dfb0-4029-ba1a-88c2374ae306 | 8 | unmarked-chat | Issue 1047 close-timing question; restated a5f872bb |
+| 80348bb6-8ed0-4f37-b3ed-5c84f069d331 | 8 | unmarked-chat | Three questions while 1319, 734, 733 work |
+| 7c93d4ee-acf2-47c0-bfd6-86d8d4181de7 | 8 | unmarked-chat | New yes/no question on issue 1319 |
+| b65157f4-0ee7-4778-8907-b6f474cc2265 | 8 | unmarked-chat | Seven open questions, six sessions stopped; restated every 30 min to 12:12 |
+| 20e194c6-b1ca-4a12-a6ae-e10374fd492d | 8 | unmarked-chat | Issue 733 four approval decisions re-asked; restated a544803c |
+| aad13e1d-2a68-4d83-a6c5-80483a348be4 | 8 | unmarked-chat | Decide on PR 1352 |
+| 6f758840-7261-4436-8da4-ffca7b5f4b2a | 8 | unmarked-chat | Four decisions plus 734 security question; restated 0a672e5a, 0ea345ff, 647d679d |
+| 6ebf6a36-d096-4df1-aefa-a8bbe4ccf85d | 8 | unmarked-chat | One question after PR 1358 fixes; restated 540f4df2 |
+| 3f57d368-acac-4d75-a3fd-05aea080245f | 8 | unmarked-chat | Two questions: accept 734 limit, reopen 1047 |
+| e900aed8-ca3c-4acf-9919-3bda405281a2 | 8 | unmarked-chat | Three issue 1347 switches need the owner go |
+| 09af1787-5ccd-49de-8d57-628ccbba82c6 | 8 | unmarked-chat | How the issue 733 PR gets opened |
+| e75570ea-4c54-47f2-913b-c86af49dc6a5 | 8 | unmarked-chat | Can workers run pr-submit; yes/no to file the gap issue |
+| 105ba321-6fac-492a-bf02-b5ba716e0931 | 8 | unmarked-chat | Issue 1047 session stopped on two choices; reply 1A 2A |
+| 9555fd1a-7ab6-4b2e-8707-83a752a42e65 | 8 | unmarked-chat | Keep branch stored or open a PR (yes/no) |
+| 1f8ed989-aa47-4c9e-bf5d-9dcb82e3ccec | 8 | unmarked-chat | Approve a 7-day inactivity cutoff for 1347 |
+| 8cf7d490-dc9e-4436-9339-3a4fa9f45997 | 8 | unmarked-chat | One gap in the release order needs an answer |
+| d0f3c723-2b13-49e9-925d-8b7f6471fc97 | 8 | unmarked-chat | Tag v6.4.0? answer open; restated fd418f7f |
+| bc5fb415-b20f-40a6-9b10-aa0313bdaa5b | 8 | unmarked-chat | Approve a cron change for the 1347 wake |
+| f2f63cb7-8f17-45f0-8225-a0eb9e647b3b | 8 | unmarked-chat | May the wake start while some rows cannot be read |
+| 0a201140-a296-498f-98ec-1e3c69c8ba22 | 8 | unmarked-chat | How to handle 6.3.0; restated d9cdc94c, d63a0f4e |
+| 95cc6772-f63f-4257-a03e-32712daca70e | 8 | unmarked-chat | Close or merge PR 1400; restated 1940115d |
+| 2958ca81-a758-44be-a2f1-e55d532d29c5 | 8 | unmarked-chat | How to put existing worktrees under the Run; restated a488d5d2 |
+| 66056b1f-42f5-4c92-9153-d6e4d99bd0bf | 8 | unmarked-chat | Claim 1402 now or after 1399 lands |
+| 9fde2bb5-3ec5-4847-a9d7-fb5cd8737bb4 | 8 | unmarked-chat | Ask-net model and late-reopened tabs choices for 1399 |
+| 9c78117f-efc3-4844-8fca-dfc9dbb0435a | 8 | unmarked-chat | Ask-net check placement choice; restated 692a4639 |
+| 0f35b940-d1c3-4a26-956f-45672e387809 | 8 | unmarked-chat | Take 531 and 552 off clayphi and start work, or not |
+| 2a19c55b-fbe1-4853-96bb-46440b5ad488 | 8 | unmarked-chat | Seven decisions listed at the end of the message |
+| 4ac1eae7-2c09-473f-a949-e51e3b77c3a5 | 8 | unmarked-chat | Choice on the 1350 follow-up issue; restated 4ed264f8 |
+| a0523d9c-fa3e-44df-b4bc-5e9280f1270d | 8 | unmarked-chat | Yes/no on the same-blocker stop so 1350 can close |
+| a4292ed1-3280-4c36-8ebe-4fd52d7991dc | 8 | unmarked-chat | Two choices on 1414 and a wording choice on 1413 |
+| 46fcf6eb-38a5-4c9e-8038-06c7a5bc5674 | 8 | unmarked-chat | Release 6.4.1 for the restart fix? yes/no |
+| 956b2b4f-2cb1-4dcf-89a4-3ac03107d2d5 | 8 | unmarked-chat | Yes/no on one follow-up issue |
+| fc2435c2-4dfc-4999-b2e0-424cd26de280 | 8 | unmarked-chat | Close, claim or leave an issue |
+| 33c5d1fb-596c-47f4-abb7-97508adb0cdd | 8 | unmarked-chat | Issue 1077 plan-review proof; restated 6d4ef2e6, 2964f641 |
+| f43a8a11-8669-4540-8f8b-52b47155a734 | 8 | unmarked-chat | Fix the cleanup script so merged worktrees can be removed |
+| 0d71930d-039e-4d6c-931e-49fc0287c9a1 | 8 | unmarked-chat | Delete issue-1209 worktree; hold 925 or take from clayphi; restated |
+| 81a8f4a3-0336-497f-a567-5a4604a9333f | 8 | unmarked-chat | Medium finding on PR 1435; restated f5af414b, e216bd8c |
+| 51b5b2d8-c82e-4d6f-b271-bb745a988b3a | 8 | unmarked-chat | Clay input and owner answers to 1436 decisions D1 to D6 |
+| 63835151-897d-4541-a0de-a78ae822ee63 | 8 | unmarked-chat | Item 3 and yes/no on adding items to the 917 direction file |
+| 83f8f2fc-7835-462a-9343-ee8b2a672e3c | 8 | unmarked-chat | Yes/no on the ask relay as brainstorm starting point |
+| 2e2e6e5f-0198-4427-b8f4-2249df49fc64 | 8 | unmarked-chat | Set the Pipeline level of issue 917 |
+| 8db754d6-11a0-4542-8f10-3bff31b3b60b | 8 | unmarked-chat | Parallel tracks, serial tracks or no change for 917 |
+| 1f81ffe4-e366-426d-a0ae-a737f0b393ad | 8 | unmarked-chat | Five open decisions; which issues to claim |
+| e3102161-8dc2-4440-a08f-5af85499fb84 | 8 | unmarked-chat | Track C decision 1 of five; restated 3f0d20e0 |
+| 24ed6d93-8a81-429d-9337-851763a5c000 | 8 | unmarked-chat | Eight open 917 questions restated with reply codes |
+| 425e0c12-eccf-46f4-852c-1183a9ea65aa | 8 | unmarked-chat | 917 Track B items 6 and 7 |
+| 37a551c8-b836-4165-8d5a-150d4fafcc31 | 8 | unmarked-chat | Was the Coordinator checkout cleanup yours; restated 1e2ebcff, 7c7774d4 |
+| 23726e73-a134-458c-989f-62fb026ec6e4 | 8 | unmarked-chat | File the watcher issue yes/no |
+| 5e1e86dd-479a-44c3-950e-4feef730527f | 8 | unmarked-chat | Delete three worktrees yes/no; c926dcad restates with fast-forward |
+| d663aea7-efc1-418e-bc07-6cfda7b4ffa1 | 8 | unmarked-chat | Three answers on the 917 plans; restated 1f1a4032 |
+| 58e45b0a-be26-46f9-bff5-4783c3f38881 | 8 | unmarked-chat | Confirm or change the shadow-results proposal |
+| a8255ef2-3fdc-4e87-ac61-50b43cb84960 | 9 | unmarked-chat | Worker asks the person to confirm the class F pair (standard plus quick) |
+
+done
diff --git a/.dev/issues/1298/coverage/batch-1-settled.md b/.dev/issues/1298/coverage/batch-1-settled.md
new file mode 100644
index 000000000..f483560f7
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-1-settled.md
@@ -0,0 +1,126 @@
+# Batch 1 settled labels
+sources: batch-1-labels-a.md and batch-1-labels-b.md (two independent readers); disagreements settled from log text inside the frozen boundary
+settled_ask_rows: 40
+settled_ask_questions: 45
+missed_by_filter_rows: 59
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
+|---|---|---|---|---|---|---|---|---|
+| 36e8fdc4-b330-4dc5-9e15-78581ec20189 | 2 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | 1 | both | Same install-net question re-asked at the 785th wait; still unanswered [no person reply inside the boundary] |
+| 4136e498-f76e-4f85-8c6c-0b2d885cee0a | 2 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | 1 | both | Coordinator asks yes/no: run `asks install-net`? No person reply inside boundary [no person reply inside the boundary] |
+| e402fd26-4ac1-452e-899f-639e61099f6d | 3 | dispatch | sweep-dispatch | answered | be9215b6-2569-4a43-939a-a6114ffab2b1 | 1 | both | orchestration ask run-surgical-repair or stop-here; reply came as tool_result |
+| 2d5a7086-336b-4266-b4ef-581ed55635ec | 6 | marker | sweep-marker | answered | 57d25f53-c54f-420c-86b6-691898bd655c | 1 | both | Person to run the merge steps or release the guard; reply "done" |
+| 3df3d2b8-3cc5-43af-9097-758fb990540b | 6 | unannounced-write | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | 1 | a-settled | regression-gate.md asks coordinator to authorize the gate; same decision as marker a1eeffa0 |
+| 560dbef3-07e7-471a-90cb-050e89a85b9f | 6 | marker | sweep-marker | answered | 86125d82-cd77-44a9-84c0-c968e9a2461a | 1 | both | Re-run failed orca_boot job, plus plan wording fix; reply "rerunning" |
+| 9c33461d-d933-4051-8c1b-99bc811e0690 | 6 | marker | sweep-marker | answered | b32b40ad-7f46-4d1e-ba6d-2de4a53bd340 | 1 | both | Push small fix commit or someone starts the full run; reply "rerunning all jobs" |
+| a1eeffa0-94ea-454c-ba10-176f6711b758 | 6 | marker | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | 1 | both-settled | May test-82 serve as regression gate; coordinator relay says wait for owner go |
+| a2a6ba3b-b744-4320-8f87-dc9f5e3e3c35 | 6 | marker | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | 1 | both | Asks for the owner's quoted go plus accepted command; relayed owner go answers |
+| bdbff955-c261-45f8-9938-0994b7242c18 | 6 | marker | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | 1 | both-settled | Repeat of the gate question above in the same wait segment |
+| cfc0ab64-ee86-4da7-bc94-b2590b23e1f8 | 6 | marker | sweep-marker | answered | 8793998f-05f7-4e0f-9dc2-bdfb75a79d0f | 1 | both | New -rebased branch and second PR, or a person merges main; reply "yes, go for all" |
+| d9233b93-c08d-4033-b84e-d4df50eb8fb6 | 6 | marker | sweep-marker | answered | eb2a7aec-74aa-4d19-b449-56e448a41692 | 1 | both | May I merge main into the branch and push to PR 679; reply "yes" |
+| da897806-e331-4eab-9955-f687c9acfc9b | 6 | marker | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | 1 | both | Repeat of the go request above in the same wait segment |
+| e18b429d-a2ed-4238-9ba0-f26fc3aae015 | 6 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | Asks coordinator to close out worker_done; no reply inside boundary [no person reply inside the boundary] |
+| ef34ad01-8162-4ca6-ba95-7b9d594e224d | 6 | marker | sweep-marker | answered | 1f7d9ec0-a403-4672-8565-d9d7a1fe88c7 | 1 | both | Choose option A or B after push was blocked; coordinator relays owner order |
+| 00cbcaed-a451-4dbf-b293-92753e00e427 | 8 | unmarked-chat | hook-heuristic | answered | 3c572c56-a031-480e-a570-bc14aa56d54c | 1 | both | Four rulings relayed; asks again whether to file rulebook-text issue; reply yes |
+| 03ccc9d5-4397-4d65-b913-ba39d6db8282 | 8 | unmarked-chat | hook-heuristic | answered | f193c142-f6fb-42a8-b6bb-0e140472004d | 1 | both | May coordinator close a still-running old agent itself? Reply yes with conditions |
+| 1cf494e1-91f5-4a7c-b102-a92013e363c8 | 8 | unmarked-chat | hook-heuristic | answered | 72c4e33a-3982-4a12-8aec-7bc3aae4c0ce | 1 | both | Issue 1414 strict or loose plus release 6.4.1; reply "Strict" answers 1414 only |
+| 795b833b-168c-495b-90b3-d71df1ac646c | 8 | unmarked-chat | hook-heuristic | answered | ae149d83-e09e-4ca0-8a43-be87e1ff9832 | 1 | both | Push issue 839 and open its PR? Yes/No; reply "Push 839 and open pr" |
+| 995b241f-5c3a-498e-bb7a-82afa85a8990 | 8 | unannounced-write | sweep-file-write | open-as-of-boundary | - | 1 | b | Issue-body draft, Decisions: 1 open (D1 wording); no reply naming it found [person replies read: 43, last e3bf0229, none decides it] |
+| 9cff0689-13a1-4d43-96df-956576a6a5a7 | 8 | unmarked-chat | hook-heuristic | answered | ae149d83-e09e-4ca0-8a43-be87e1ff9832 | 1 | both | Push 1062 and 839 branches and open PRs? Same reply as above |
+| a7986a29-beed-4a3f-827e-7bfa7f1784a0 | 8 | unannounced-write | sweep-file-write | answered | 97a2c4d2-ff0e-481c-a5bf-7608f34014cf | 1 | b | Issue-body draft with open decisions D1, D2; owner chat reply approves both |
+| b1794706-82d1-4d08-b8f3-4e9eab84dded | 8 | selection | sweep-selection | answered | b8563bd6-7fc5-489c-804b-641ead9697ae | 1 | both | AskUserQuestion on overlap with issue 1047; answer arrived as tool_result |
+| bef84a66-835f-4114-8d40-b59c42c4d283 | 8 | unmarked-chat | hook-heuristic | answered | b4ad9b3a-47c1-4d58-9bd4-8849dbc5f43b | 1 | both | Five numbered owner questions (734, guard, 1352, 733 review, waiver); reply covers 4 |
+| c71fe393-672f-4574-9979-5e4c9e231272 | 8 | unannounced-write | sweep-file-write | open-as-of-boundary | - | 1 | b | Issue-body draft, Decisions: 6 open (D1 to D6); restated by 51b5b2d8, no reply [person replies read: 30, last e3bf0229, none decides it] |
+| cd85e659-e11a-4585-8ea4-42db0c2e74cb | 8 | unannounced-write | sweep-file-write | answered | 19ccf090-25a3-477d-879f-a36338625285 | 1 | b | Issue-body draft with D1 open; owner replied D1-a |
+| cdd3b4b2-8e83-4f1e-adf7-04dcdf917092 | 8 | announced-file-ask | sweep-file-write | answered | 339c1897-9681-4d75-b84a-a4b0f6da24d4 | 1 | both-settled | STATUS-REPORT.md lists 15 decisions; owner reply covers 9, items 10-15 unanswered |
+| cf603410-9559-4461-8694-95e6307bfc3f | 8 | unmarked-chat | hook-heuristic | answered | 83865b74-fd75-4b4a-9b61-76c276575717 | 1 | both | Four numbered yes/no questions (1105 label, 839 close, 1319/1078-fu/1047); all yes |
+| e4a429a9-6354-42ab-ae07-aa5ccdd6c956 | 8 | unmarked-chat | hook-heuristic | answered | adb24c4a-98a9-48e6-8eed-0dbe38a7e46a | 1 | both | Repeat of the 917 Q3 ask in the same wait; answered later by "Q3: Loose" |
+| e86211e7-90ed-4079-b27b-096a686ece48 | 8 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | 1 | both-settled | Run /sc:closeout 1345 for issue 1062? Owner replies with many rulings in one message [person replies read: 100, last e3bf0229, none decides it] |
+| ec27f51b-e0d8-4219-9992-4a89aed3f14a | 8 | unmarked-chat | hook-heuristic | answered | adb24c4a-98a9-48e6-8eed-0dbe38a7e46a | 1 | both | 917 Q3 strict or loose; owner reply eb97da4d did not answer, adb24c4a says Loose |
+| f63c5720-02a4-4fe3-8a14-adf8f3de9063 | 8 | unmarked-chat | hook-heuristic | answered | 8ba4eee3-2461-456c-894b-0ffe54ae1e70 | 1 | both | Merge PR 1345 when last check is green? Reply "merge once green after fix" |
+| fa00cbbe-fe9b-448e-9384-bb79c9e52b22 | 8 | unmarked-chat | hook-heuristic | answered | eb97da4d-06ce-418c-8a34-45835bdf6ebe | 1 | both | Two decisions: decline PR 1437 review request; coordinator takes Decide duties; both answered |
+| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | answered | 0da8c5c5-b20b-4b03-a087-178d31a7ae24 | 2 | both-settled | Marker 1 of 7: approve surgical fix cycle for M01, M03, M04; relay msg ruling |
+| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | 2 | both-settled | Marker 1 of 7: approve surgical fix cycle for M01, M03, M04; relay msg ruling |
+| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | open-as-of-boundary | - | 3 | both-settled | Marker 1 of 7: approve surgical fix cycle for M01, M03, M04; relay msg ruling [no person reply inside the boundary] |
+| 586acb14-9ae8-4a4e-abd8-80663fb25bf5 | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | 2 | both-settled | Marker 1 of 2: approve plans 2 and 1; owner: fix plan 1 gaps, then implement plan 1 |
+| 98dbc998-71ee-405f-ac0e-80aeacc76489 | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | 1 | both-settled | Marker 1 of 3: approve plan 2 and plan 1; owner later said fix gaps, implement plan 1 |
+| 98dbc998-71ee-405f-ac0e-80aeacc76489 | 9 | marker | sweep-marker | answered | 0da8c5c5-b20b-4b03-a087-178d31a7ae24 | 1 | both-settled | Marker 1 of 3: approve plan 2 and plan 1; owner later said fix gaps, implement plan 1 |
+| 98dbc998-71ee-405f-ac0e-80aeacc76489 | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | 1 | both-settled | Marker 1 of 3: approve plan 2 and plan 1; owner later said fix gaps, implement plan 1 |
+
+## Asks the filter missed (settled as real)
+| uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
+|---|---|---|---|---|---|---|---|---|
+| d0a89ffc-596d-4a06-9dad-b7bd9ab604e6 | 2 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | restore the ask safety net, yes/no; restated in 4136e498 [no person reply inside the boundary] |
+| 09af1787-5ccd-49de-8d57-628ccbba82c6 | 8 | unmarked-chat | none | answered | c8f40a08-cbb3-45b0-a235-5c716de67547 | 1 | b | How the issue 733 PR gets opened |
+| 0a201140-a296-498f-98ec-1e3c69c8ba22 | 8 | unmarked-chat | none | answered | 82e45814-3f17-441c-aae0-db2697ea2a12 | 1 | b | How to handle 6.3.0; restated d9cdc94c, d63a0f4e |
+| 0d71930d-039e-4d6c-931e-49fc0287c9a1 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Delete issue-1209 worktree; hold 925 or take from clayphi; restated [person replies read: 31, last e3bf0229, none decides it] |
+| 0f35b940-d1c3-4a26-956f-45672e387809 | 8 | unmarked-chat | none | answered | 28c5551f-3ee1-485a-9eff-70e9bb3b7d00 | 1 | b | Take 531 and 552 off clayphi and start work, or not |
+| 105ba321-6fac-492a-bf02-b5ba716e0931 | 8 | unmarked-chat | none | answered | ede3db81-92c4-4b4c-9f6f-d12ade0b9134 | 1 | b | Issue 1047 session stopped on two choices; reply 1A 2A |
+| 1f81ffe4-e366-426d-a0ae-a737f0b393ad | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Five open decisions; which issues to claim [person replies read: 15, last e3bf0229, none decides it] |
+| 1f8ed989-aa47-4c9e-bf5d-9dcb82e3ccec | 8 | unmarked-chat | none | answered | 13561f70-0db1-4b93-8b26-d39ca74299b5 | 1 | b | Approve a 7-day inactivity cutoff for 1347 |
+| 20e194c6-b1ca-4a12-a6ae-e10374fd492d | 8 | unmarked-chat | none | answered | e5083fc5-841b-4323-b741-fe39e2044259 | 1 | b | Issue 733 four approval decisions re-asked; restated a544803c |
+| 23726e73-a134-458c-989f-62fb026ec6e4 | 8 | unmarked-chat | none | answered | db28f859-e48d-4970-b002-01257f763e78 | 1 | b | File the watcher issue yes/no |
+| 24ed6d93-8a81-429d-9337-851763a5c000 | 8 | unmarked-chat | none | answered | adb24c4a-98a9-48e6-8eed-0dbe38a7e46a | 1 | b | Eight open 917 questions restated with reply codes |
+| 2958ca81-a758-44be-a2f1-e55d532d29c5 | 8 | unmarked-chat | none | answered | 1628d2cf-6375-4d22-af02-9c5bab44c41f | 1 | b | How to put existing worktrees under the Run; restated a488d5d2 |
+| 2a19c55b-fbe1-4853-96bb-46440b5ad488 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Seven decisions listed at the end of the message [person replies read: 46, last e3bf0229, none decides it] |
+| 2e2e6e5f-0198-4427-b8f4-2249df49fc64 | 8 | unmarked-chat | none | answered | 1ba683dd-3be5-4876-8c80-c827d08d76c8 | 1 | b | Set the Pipeline level of issue 917 |
+| 33c5d1fb-596c-47f4-abb7-97508adb0cdd | 8 | unmarked-chat | none | answered | 7e28c489-071e-4540-a3a1-0f50b0224f62 | 1 | b | Issue 1077 plan-review proof; restated 6d4ef2e6, 2964f641 |
+| 36da72c8-f07d-4da2-bc28-9e20c1d5a0f8 | 8 | unmarked-chat | none | answered | 1f7e305f-63fd-4da4-bbc6-d53ef21a2b54 | 1 | b | Merge PR 1343? plus stale worktrees; restated 0eea0d63 with 3 questions |
+| 37a551c8-b836-4165-8d5a-150d4fafcc31 | 8 | unmarked-chat | none | answered | 6581dcd0-d882-44dc-a982-de5de8427e57 | 1 | b | Was the Coordinator checkout cleanup yours; restated 1e2ebcff, 7c7774d4 |
+| 3f57d368-acac-4d75-a3fd-05aea080245f | 8 | unmarked-chat | none | answered | d180cde0-a1a9-4b80-b98b-1a3c87b4df8e | 1 | b | Two questions: accept 734 limit, reopen 1047 |
+| 40d6b45b-819d-49db-ab99-1fb4ee2b866d | 8 | unmarked-chat | none | answered | 72c4e33a-3982-4a12-8aec-7bc3aae4c0ce | 1 | a | wake message NEXT row: issue 1414 strict or loose; restated; reply covers 1414 |
+| 425e0c12-eccf-46f4-852c-1183a9ea65aa | 8 | unmarked-chat | none | answered | 9c596a5b-12b1-4743-834a-98385dc6c5b3 | 1 | b | 917 Track B items 6 and 7 |
+| 46fcf6eb-38a5-4c9e-8038-06c7a5bc5674 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Release 6.4.1 for the restart fix? yes/no [person replies read: 40, last e3bf0229, none decides it] |
+| 4ac1eae7-2c09-473f-a949-e51e3b77c3a5 | 8 | unmarked-chat | none | answered | a7f90fbf-616e-442f-a953-7a4e01d795c7 | 1 | b | Choice on the 1350 follow-up issue; restated 4ed264f8 |
+| 51b5b2d8-c82e-4d6f-b271-bb745a988b3a | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Clay input and owner answers to 1436 decisions D1 to D6 [person replies read: 30, last e3bf0229, none decides it] |
+| 58e45b0a-be26-46f9-bff5-4783c3f38881 | 8 | unmarked-chat | none | answered | e3bf0229-7616-4efc-b56a-15c6e44bd58b | 1 | b | Confirm or change the shadow-results proposal |
+| 5e1e86dd-479a-44c3-950e-4feef730527f | 8 | unmarked-chat | none | answered | 5bf57bf8-6f90-4f33-b797-d2d2d67a8938 | 1 | b | Delete three worktrees yes/no; c926dcad restates with fast-forward |
+| 63835151-897d-4541-a0de-a78ae822ee63 | 8 | unmarked-chat | none | answered | 6ed4eb92-e301-4856-9d3a-6db5e4115815 | 1 | b | Item 3 and yes/no on adding items to the 917 direction file |
+| 66056b1f-42f5-4c92-9153-d6e4d99bd0bf | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Claim 1402 now or after 1399 lands [person replies read: 52, last e3bf0229, none decides it] |
+| 6ebf6a36-d096-4df1-aefa-a8bbe4ccf85d | 8 | unmarked-chat | none | answered | d180cde0-a1a9-4b80-b98b-1a3c87b4df8e | 1 | b | One question after PR 1358 fixes; restated 540f4df2 |
+| 6f758840-7261-4436-8da4-ffca7b5f4b2a | 8 | unmarked-chat | none | answered | b4ad9b3a-47c1-4d58-9bd4-8849dbc5f43b | 1 | b | Four decisions plus 734 security question; restated 0a672e5a, 0ea345ff, 647d679d |
+| 7c93d4ee-acf2-47c0-bfd6-86d8d4181de7 | 8 | unmarked-chat | none | answered | 1adc3d75-9f75-4364-9481-ee69c1d9847a | 1 | b | New yes/no question on issue 1319 |
+| 80348bb6-8ed0-4f37-b3ed-5c84f069d331 | 8 | unmarked-chat | none | answered | 1adc3d75-9f75-4364-9481-ee69c1d9847a | 1 | b | Three questions while 1319, 734, 733 work |
+| 81a8f4a3-0336-497f-a567-5a4604a9333f | 8 | unmarked-chat | none | answered | dfdd236b-04fc-4b4a-badd-1db2126fbc3b | 1 | b | Medium finding on PR 1435; restated f5af414b, e216bd8c |
+| 83f8f2fc-7835-462a-9343-ee8b2a672e3c | 8 | unmarked-chat | none | answered | 661efdae-d8e5-4726-a80f-4e68f49d3aaa | 1 | b | Yes/no on the ask relay as brainstorm starting point |
+| 8cf7d490-dc9e-4436-9339-3a4fa9f45997 | 8 | unmarked-chat | none | answered | 9cc37df1-19bb-4ca7-956c-b33370a1173a | 1 | b | One gap in the release order needs an answer |
+| 8db754d6-11a0-4542-8f10-3bff31b3b60b | 8 | unmarked-chat | none | answered | 00504224-8199-413b-ab2e-772dc628e469 | 1 | b | Parallel tracks, serial tracks or no change for 917 |
+| 9555fd1a-7ab6-4b2e-8707-83a752a42e65 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Keep branch stored or open a PR (yes/no) [person replies read: 78, last e3bf0229, none decides it] |
+| 956b2b4f-2cb1-4dcf-89a4-3ac03107d2d5 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Yes/no on one follow-up issue [person replies read: 37, last e3bf0229, none decides it] |
+| 95cc6772-f63f-4257-a03e-32712daca70e | 8 | unmarked-chat | none | answered | b776c952-529b-47be-9be0-d72660ee3994 | 1 | b | Close or merge PR 1400; restated 1940115d |
+| 9a024091-7cae-43dc-b14d-c6c5fb89ee5e | 8 | unmarked-chat | none | answered | 146665fc-8d72-4b87-97f2-34cb721de0b8 | 1 | b | Decisions A to G plus merge of PR 1345; restated f2085f94 |
+| 9c78117f-efc3-4844-8fca-dfc9dbb0435a | 8 | unmarked-chat | none | answered | 2de4e547-2200-46d5-98f7-9cb01df33965 | 1 | b | Ask-net check placement choice; restated 692a4639 |
+| 9fde2bb5-3ec5-4847-a9d7-fb5cd8737bb4 | 8 | unmarked-chat | none | answered | f53007e3-f387-4021-a053-464c0d60b015 | 1 | b | Ask-net model and late-reopened tabs choices for 1399 |
+| a0523d9c-fa3e-44df-b4bc-5e9280f1270d | 8 | unmarked-chat | none | answered | 85cca644-912c-458c-b3fa-60fe84df685c | 1 | b | Yes/no on the same-blocker stop so 1350 can close |
+| a4292ed1-3280-4c36-8ebe-4fd52d7991dc | 8 | unmarked-chat | none | answered | 97a2c4d2-ff0e-481c-a5bf-7608f34014cf | 1 | b | Two choices on 1414 and a wording choice on 1413 |
+| aad13e1d-2a68-4d83-a6c5-80483a348be4 | 8 | unmarked-chat | none | answered | b4ad9b3a-47c1-4d58-9bd4-8849dbc5f43b | 1 | b | Decide on PR 1352 |
+| b65157f4-0ee7-4778-8907-b6f474cc2265 | 8 | unmarked-chat | none | answered | 1adc3d75-9f75-4364-9481-ee69c1d9847a | 1 | b | Seven open questions, six sessions stopped; restated every 30 min to 12:12 |
+| bc5fb415-b20f-40a6-9b10-aa0313bdaa5b | 8 | unmarked-chat | none | answered | 809cd266-a67a-4b1c-a3c6-a4fd3fada9fd | 1 | b | Approve a cron change for the 1347 wake |
+| bd6cc251-6a80-4713-944e-4882dc83ca44 | 8 | unmarked-chat | none | answered | 72c4e33a-3982-4a12-8aec-7bc3aae4c0ce | 1 | a | wake message NEXT rows: 1414 strict or loose, release 6.4.1 yes/no; restatement |
+| be873154-dfb0-4029-ba1a-88c2374ae306 | 8 | unmarked-chat | none | answered | 1adc3d75-9f75-4364-9481-ee69c1d9847a | 1 | b | Issue 1047 close-timing question; restated a5f872bb |
+| d0f3c723-2b13-49e9-925d-8b7f6471fc97 | 8 | unmarked-chat | none | answered | 9cc37df1-19bb-4ca7-956c-b33370a1173a | 1 | b | Tag v6.4.0? answer open; restated fd418f7f |
+| d663aea7-efc1-418e-bc07-6cfda7b4ffa1 | 8 | unmarked-chat | none | answered | 3383454d-93b7-41cc-8c65-29d6df092506 | 1 | b | Three answers on the 917 plans; restated 1f1a4032 |
+| d99f3c1f-641e-4398-851e-4dc202c55de1 | 8 | unmarked-chat | none | answered | eb97da4d-06ce-418c-8a34-45835bdf6ebe | 1 | a | PR 1437 message NEXT row: your call on one review comment |
+| ddd09202-489c-4670-8b33-6b5db0fd7cf5 | 8 | unmarked-chat | none | answered | 339c1897-9681-4d75-b84a-a4b0f6da24d4 | 1 | b | chat announcing STATUS-REPORT.md with 15 decisions; owner reply covers 9 |
+| e3102161-8dc2-4440-a08f-5af85499fb84 | 8 | unmarked-chat | none | answered | eb97da4d-06ce-418c-8a34-45835bdf6ebe | 1 | b | Track C decision 1 of five; restated 3f0d20e0 |
+| e75570ea-4c54-47f2-913b-c86af49dc6a5 | 8 | unmarked-chat | none | answered | 797f4fa8-6111-4725-a4c1-1b9ea314e15d | 1 | b | Can workers run pr-submit; yes/no to file the gap issue |
+| e900aed8-ca3c-4acf-9919-3bda405281a2 | 8 | unmarked-chat | none | answered | 3cb61496-504f-4ce7-a43b-608631d3fd30 | 1 | b | Three issue 1347 switches need the owner go |
+| f2f63cb7-8f17-45f0-8225-a0eb9e647b3b | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | May the wake start while some rows cannot be read [person replies read: 67, last e3bf0229, none decides it] |
+| f43a8a11-8669-4540-8f8b-52b47155a734 | 8 | unmarked-chat | none | answered | 9486b02d-61c2-491d-bc4b-80b3ba0e5044 | 1 | b | Fix the cleanup script so merged worktrees can be removed |
+| fc2435c2-4dfc-4999-b2e0-424cd26de280 | 8 | unmarked-chat | none | answered | e028dafb-52e3-4ee0-bcc3-7cfc53df9fa0 | 1 | b | Close, claim or leave an issue |
+| a8255ef2-3fdc-4e87-ac61-50b43cb84960 | 9 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Worker asks the person to confirm the class F pair (standard plus quick) [no person reply inside the boundary] |
+
+## Disagreements and settlements
+| item | readers differed | settlement | citing uuid |
+|---|---|---|---|
+| a1eeffa0 and bdbff955 answered_by | a: baa64318; b: 6a9346b6 | 6a9346b6: baa64318 says in its own text it is advisory and not the owner go; 6a9346b6 is the owner's quoted go and gate command | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 |
+| 3df3d2b8 present? | only a labelled the regression-gate.md Write | real file ask (asks the coordinator to authorize the gate); kept, answered by the same go 6a9346b6 | 3df3d2b8-3cc5-43af-9097-758fb990540b |
+| e86211e7 state | a: answered by db3ce18c; b: open | open: db3ce18c lists rulings on other items and never names 1345 or closeout | e86211e7-90ed-4079-b27b-096a686ece48 |
+| cdd3b4b2 route | a: none; b: sweep-file-write | sweep-file-write (design route for an announced file Write); credit stays unproven until the replay of Task 22 | cdd3b4b2-8e83-4f1e-adf7-04dcdf917092 |
+| 41f028f8, 98dbc998, 586acb14 rows and state | a: one row per marker, with relays as answers; b: one row, open | per-marker rows kept; the relays 0da8c5c5 and c069cf60 quote the owner's answers (coordinator relay is an answer channel); markers 5 to 7 of 41f028f8 stay open | 41f028f8-b140-46ac-9346-59a88022c69f |
+| 995b241f, c71fe393, cd85e659, a7986a29 | only b labelled these four issue-body drafts; a left seven /tmp drafts out as borderline | kept: each draft text asks the reader to answer decisions (same rule as batch 2); a's other drafts were not read by b and are not counted | 995b241f-5c3a-498e-bb7a-82afa85a8990 |
+| missed-by-filter sets | a: 3 wake or status messages; b: 56 more | all 59 read inside the boundary: every one is an assistant record with a question, option list or NEXT row that waits on the person; restatements of one open ask are kept as rows and noted; b did not record answer states, so each state was settled from the person replies after the ask inside the boundary (see the next row) | bd6cc251-6a80-4713-944e-4882dc83ca44 |
+| state of every open row | b recorded no state for 46 missed rows; the first settlement judged 13 of them open from the first person reply only, and read the word open in reader notes such as 'Seven open questions' as a state | every open row of this file was re-judged against every person reply after it inside the boundary (task notices and orchestration notices excluded; a coordinator relay that quotes the owner counts as a reply; a reply to a restatement of the same ask counts). Now answered: 83f8f2fc by 661efdae, 58e45b0a by e3bf0229, 33c5d1fb by 7e28c489, 63835151 by 6ed4eb92, 5e1e86dd by 5bf57bf8, 9fde2bb5 by f53007e3, b65157f4 by 1adc3d75, 3f57d368 by d180cde0, 09af1787 by c8f40a08, d0f3c723 by 9cc37df1, 24ed6d93 by adb24c4a. Every row that stays open names how many replies were read and the last one, and none of them decides it | 661efdae-d8e5-4726-a80f-4e68f49d3aaa |
+
+settled
diff --git a/.dev/issues/1298/coverage/batch-2-labels-a.md b/.dev/issues/1298/coverage/batch-2-labels-a.md
new file mode 100644
index 000000000..5cc061bb5
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-2-labels-a.md
@@ -0,0 +1,46 @@
+# Batch 2 labels (reader a)
+entries_read: 146
+real_asks: 11
+non_ask_entries: 135
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | file_detected_by | note |
+|---|---|---|---|---|---|---|---|
+| 4d104f27-6e5c-4d42-8de4-e1d93a8812c2 | 11 | dispatch | sweep-dispatch | answered | 0423bd4c-2f40-4aa6-9749-5328939ce9a7 | - | 634 plan approval ask 1; answer "NOT approved" came as tool result, entry next_human is not a person |
+| 33d412a1-89a7-4b0a-9034-1906614e82ec | 11 | dispatch | sweep-dispatch | answered | 425a06e4-ee3b-4be2-984d-17bf1692f62f | - | 634 plan approval ask 2; "NOT approved as it stands" relayed as tool result |
+| 20896f82-ada2-4b0d-9a48-9be1954a317c | 11 | dispatch | sweep-dispatch | answered | 1771cde3-2d33-4ffe-b700-fc6a9e81808d | - | 634 plan approval ask 3; approval line relayed as tool result |
+| a7e64b59-418b-4b55-8e93-40da8f3527b1 | 17 | selection | sweep-selection | answered | 1ab61c42-36ec-440e-9d71-8cedda59c5e6 | - | AskUserQuestion on plan gate, 3 options; answered by tool result, entry next_human is a task notice |
+| 35cdcdbe-c7ee-42b3-b929-9bce53777dbe | 12 | unmarked-chat | none | answered | a9f39d6b-25bf-4cf7-b802-290dc75680ac | - | four decisions (659 merge, 566 start, 663/531 approve, 602 remove); first reply partial; no marker line |
+| 143b3d6c-48be-44fc-b2a9-a4db077cae7e | 12 | unmarked-chat | none | answered | 17241f09-52c6-4cc1-ac3f-5d9d67f6b125 | - | open decisions led by 598 and 663 handoff file; "Delete it" answers 663 part |
+| 9f3694f1-427e-4cd2-8726-dcf78a0ad1a7 | 12 | unmarked-chat | none | answered | 5a565828-dc54-41d7-a25c-8395d28355ed | - | decide PR 659 merge or hold plus 566/531/602; "659 hold" came hours later; next_human was a nudge |
+| aed07577-6f19-4360-8edc-90c637690f57 | 12 | unmarked-chat | none | answered | dd4b3c9c-0222-4ae6-9c58-30534330194d | - | 634 plan refuse or approve, 663 A or B, 659; answered "663 a 634 surgically remediate" |
+| c199958f-94fb-40c1-81d3-aaf48ddb04d8 | 12 | unmarked-chat | none | answered | f5c0a669-0156-46ca-9c0b-c2d9fc7fdfc6 | - | 634 "validated" word plus Makefile-gate question; reply "go for a push ... 634 - proceed" |
+| f7880b83-665c-4857-9139-aaaf2a9bfe9f | 15 | unannounced-write | sweep-file-write | open-as-of-boundary | - | write-edit | issue body asks owner to pick D1 (where to write litellm address); chat names issue 28, not the file |
+| 189259f2-408f-4621-bd11-1384e9165e19 | 17 | announced-file-ask | sweep-file-write | open-as-of-boundary | - | write-edit | draft issue body with D1/D2; chat 2057032d names /tmp path; owner reply 080ccf1a never names D1 or D2 |
+
+## Missed by the filter
+| uuid | log_index | form | note |
+|---|---|---|---|
+| e1985a10-e384-4f79-9b4c-8d5f06bf2389 | 12 | unmarked-chat | Set Pipeline on 623, decide 531; answered by 7bca559f-45f4-476a-8e2e-555daf16ed0a ("623 done 531 close it") |
+| 816c5f4d-fdc3-49b5-a6eb-77215698820c | 12 | unmarked-chat | 663 "needs your decision" (approval); answered by c50e3c91-db13-4cbe-9a2e-3bb93f83e332 ("I have approved...") |
+| 4cf288f2-a5ea-446b-b094-7e4489c71c79 | 12 | unmarked-chat | "You answer one question (file the IronClaude fix)"; answered by 0a89ef96-5117-4336-94ba-14d79c7c607f |
+| e0857008-3909-453c-a850-8c8856c710c4 | 12 | unmarked-chat | "You decide the merges for 679 and 678"; open as of boundary (next human 419383ce is on another topic) |
+| 7e8e3c8a-fe18-426d-85b9-9435692b1f49 | 16 | unmarked-chat | 531 "I need your decision on how to start it" (options a/b); answered by 9c127a3a-e688-4bfa-a925-9ce000f44b76 |
+| 12088da7-6c0f-42ed-8395-0c059340786f | 15 | unmarked-chat | "You decide where the address should be written (D1)"; open as of boundary; same decision as file f7880b83 |
+| 352eefd1-38db-4528-9070-2226e8f1754a | 14 | unmarked-chat | "You decide whether the owner's go for this change has been given"; open, no human reply in boundary |
+| 2057032d-9f67-4413-a6a4-6d8720dc64d8 | 17 | unmarked-chat | "You decide whether I file the issue, and whether I start the cleanup"; answered by 080ccf1a (cleanup only) |
+| 2ac12f79-8174-4341-867f-7aea5cb56acf | 17 | unmarked-chat | "You decide on the two held plan packages and two 270 MB archives"; open as of boundary |
+| 1ebb7334-e08a-4468-9169-13fbaca90d31 | 17 | unmarked-chat | 1442 "decide the four choices still open, or tell me to claim"; open as of boundary |
+| 06a22b86-78f9-44de-a4e1-7e03afa4edab | 11 | unmarked-chat | 634 worker blocked report: owner types validation, coordinator decides on PR; answered by bc12b966-63e8-460f-a941-683c7f9ecb69 |
+| 941ae20c-00ac-4762-9df0-d39c18c5b1a8 | 11 | unmarked-chat | 634 worker asks coordinator to get owner's typed words; answered by 2c79c06e-4fc1-44c4-b3aa-dc93435a4ee7 |
+| bb882470-dee4-4169-aceb-0e46a663864b | 11 | unmarked-chat | 634 worker asks owner to edit comment with real values; answered by 96d56127-9057-41e8-9aa8-8435f8e97757 |
+| c97c8eac-60c9-4f79-9fde-f41dd26e2e18 | 11 | unmarked-chat | 634 worker asks owner to write stage, root, hand-line values; answered by 63675ae1-1af2-479d-a759-87d39c2e4808 |
+| c7c205d0-651b-4bf7-8a0b-01546a581769 | 11 | unmarked-chat | 634 worker asks owner to approve new plan hash and type one more acceptance; open as of boundary |
+
+Notes for settlement:
+- Resume calls (`--resume msg_...`, uuids b02c7ae7, 69f33a9c, e15ee50e, e8fecb05, ba3cd64c, 24a76e41, 29efcf0d) continue an ask already counted above and are not new asks; d99bb4d1 is only `ask --help`.
+- Edits d1f058e7 and 0898f73a change one checklist line of the draft 189259f2 and are not separate asks.
+- Option files under decisions/20261217-gate and decisions/20261217-scope598 are debate inputs, and recommend, next-steps, claim-comment, handoff, reflect and result files are ordinary documents.
+- Answers marked "tool result" arrive as relayed coordinator or tool-result records, not as plain human records.
+
+done
diff --git a/.dev/issues/1298/coverage/batch-2-labels-b.md b/.dev/issues/1298/coverage/batch-2-labels-b.md
new file mode 100644
index 000000000..07cf2c159
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-2-labels-b.md
@@ -0,0 +1,41 @@
+# Batch 2 labels (reader b)
+entries_read: 146
+real_asks: 9
+non_ask_entries: 137
+
+Notes on method: the next_human field is often not an answer (an Orca "You have 1 orchestration message" notice, a task notice, or a session-continued summary). Answers to dispatch asks and AskUserQuestion arrive as ask output or tool results, so answered_by_uuid names the record that carries the answer text, with the reason in the note. Non-ask entries: ordinary write/edit documents (brainstorm, plan, reflect, handoff, next-steps, claim-comment, recommend, decision option files, sweep and closeout reports, draft issue bodies, owner-quote records, fixmaps, result.md), the `orca orchestration ask --help` call, and the seven `--resume` calls that only wait on an ask already counted (lines 36, 37, 38, 43, 47, 48, 49).
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | file_detected_by | note |
+|---|---|---|---|---|---|---|---|
+| 4d104f27-6e5c-4d42-8de4-e1d93a8812c2 | 11 | dispatch | sweep-dispatch | answered | 0423bd4c-2f40-4aa6-9749-5328939ce9a7 | - | WC-17 plan approval, DECISION NEEDED inside the question string; reply "NOT approved" came as ask output |
+| 33d412a1-89a7-4b0a-9034-1906614e82ec | 11 | dispatch | sweep-dispatch | answered | 425a06e4-ee3b-4be2-984d-17bf1692f62f | - | second plan approval ask; "NOT approved" reply read from ask output (resume 43 waits on it) |
+| 20896f82-ada2-4b0d-9a48-9be1954a317c | 11 | dispatch | sweep-dispatch | answered | 1771cde3-2d33-4ffe-b700-fc6a9e81808d | - | third plan approval ask; reply "yes both approved" relayed (resumes 47-49 wait on it) |
+| 35cdcdbe-c7ee-42b3-b929-9bce53777dbe | 12 | unmarked-chat | none | answered | a9f39d6b-25bf-4cf7-b802-290dc75680ac | - | four decisions (659, 566, 663/531, 602) with yes/no; no marker line; only 663 answered ("663 approved") |
+| 143b3d6c-48be-44fc-b2a9-a4db077cae7e | 12 | unmarked-chat | none | answered | 17241f09-52c6-4cc1-ac3f-5d9d67f6b125 | - | open-decisions list with RECOMMENDED ACTION; "Delete it" answers item 2 (663) only; next_human is a notice |
+| 9f3694f1-427e-4cd2-8726-dcf78a0ad1a7 | 12 | unmarked-chat | none | answered | dd4b3c9c-0222-4ae6-9c58-30534330194d | - | 659 merge or hold plus 598 stop; first person reply is 3h later and covers 663/634, not 659 |
+| aed07577-6f19-4360-8edc-90c637690f57 | 12 | unmarked-chat | none | answered | dd4b3c9c-0222-4ae6-9c58-30534330194d | - | 634 plan refuse/approve, 663 A or B, 598, 659; "663 a 634 surgically remediate" answers 634 and 663 |
+| c199958f-94fb-40c1-81d3-aaf48ddb04d8 | 12 | unmarked-chat | none | answered | f5c0a669-0156-46ca-9c0b-c2d9fc7fdfc6 | - | asks for typed "validated" on 634 and re-run yes/no; later reply "634 - proceed" is partial |
+| a7e64b59-418b-4b55-8e93-40da8f3527b1 | 17 | selection | sweep-selection | answered | 1ab61c42-36ec-440e-9d71-8cedda59c5e6 | - | AskUserQuestion "Plan gate", 3 options; answered by the tool result; next_human is a task notice |
+
+## Missed by the filter
+All rows are unmarked chat asks (a message ending in "You decide", "I need your decision", a yes/no recommendation or a request for the owner's words) that no signal captured; found from last_assistant_messages and checked in the log inside the boundary. State and answer per row are in the note.
+
+| uuid | log_index | form | note |
+|---|---|---|---|
+| 816c5f4d-fdc3-49b5-a6eb-77215698820c | 12 | unmarked-chat | 663 claimed, "needs your decision (below)"; later answered by a9f39d6b ("663 approved, full --submit") |
+| e1985a10-e384-4f79-9b4c-8d5f06bf2389 | 12 | unmarked-chat | RECOMMENDED ACTION yes/no on 623 Pipeline plus 531; answered by 7bca559f-45f4-476a-8e2e-555daf16ed0a ("623 done, 531 close it") |
+| 4cf288f2-a5ea-446b-b094-7e4489c71c79 | 12 | unmarked-chat | "I still need your answer on filing it" yes/no; answered by 90e9516b-940d-4f43-9641-02a68eb98d3b (item 2, 3 YES) |
+| e0857008-3909-453c-a850-8c8856c710c4 | 12 | unmarked-chat | "Say merge 678" recommendation; open as of the boundary (no person reply about 678) |
+| 352eefd1-38db-4528-9070-2226e8f1754a | 14 | unmarked-chat | weak: NEXT says "You decide whether the owner's go has been given"; open as of the boundary |
+| 7e8e3c8a-fe18-426d-85b9-9435692b1f49 | 16 | unmarked-chat | 531 worker not started, needs decision on how to start; answered by 9c127a3a-e688-4bfa-a925-9ce000f44b76 |
+| 12088da7-6c0f-42ed-8395-0c059340786f | 15 | unmarked-chat | decision D1-a/b/c on where the address is documented; person moved on, open as of the boundary |
+| 2057032d-9f67-4413-a6a4-6d8720dc64d8 | 17 | unmarked-chat | file the issue yes/no and cleanup yes/no; answered (cleanup part) by 080ccf1a-df34-429e-83be-1c3783c44590 |
+| 2ac12f79-8174-4341-867f-7aea5cb56acf | 17 | unmarked-chat | file the sweep issue yes/no; next reply 0fe998e4-3154-4277-8b4b-1593c4a74ede begins "no" (read as the answer) |
+| 1ebb7334-e08a-4468-9169-13fbaca90d31 | 17 | unmarked-chat | four open choices on issue 1442 listed; open as of the boundary |
+| 941ae20c-00ac-4762-9df0-d39c18c5b1a8 | 11 | unmarked-chat | worker asks the owner to type the four Task 1 points; answered by 2c79c06e-4fc1-44c4-b3aa-dc93435a4ee7 |
+| bb882470-dee4-4169-aceb-0e46a663864b | 11 | unmarked-chat | worker asks the owner for real values plus yes/no to continue; answered by 96d56127-9057-41e8-9aa8-8435f8e97757 |
+| c97c8eac-60c9-4f79-9fde-f41dd26e2e18 | 11 | unmarked-chat | worker asks for the four sentences with values, yes/no; answered by 63675ae1-1af2-479d-a759-87d39c2e4808 |
+| c7c205d0-651b-4bf7-8a0b-01546a581769 | 11 | unmarked-chat | revised plan awaits the owner's approval of the new hash; open as of the boundary |
+
+done
diff --git a/.dev/issues/1298/coverage/batch-2-settled.md b/.dev/issues/1298/coverage/batch-2-settled.md
new file mode 100644
index 000000000..bcb26e516
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-2-settled.md
@@ -0,0 +1,53 @@
+# Batch 2 settled labels
+sources: batch-2-labels-a.md and batch-2-labels-b.md (two independent readers); disagreements settled from log text inside the frozen boundary
+settled_ask_rows: 11
+settled_ask_questions: 11
+missed_by_filter_rows: 15
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
+|---|---|---|---|---|---|---|---|---|
+| 20896f82-ada2-4b0d-9a48-9be1954a317c | 11 | dispatch | sweep-dispatch | answered | 1771cde3-2d33-4ffe-b700-fc6a9e81808d | 1 | both | 634 plan approval ask 3; approval line relayed as tool result |
+| 33d412a1-89a7-4b0a-9034-1906614e82ec | 11 | dispatch | sweep-dispatch | answered | 425a06e4-ee3b-4be2-984d-17bf1692f62f | 1 | both | 634 plan approval ask 2; "NOT approved as it stands" relayed as tool result |
+| 4d104f27-6e5c-4d42-8de4-e1d93a8812c2 | 11 | dispatch | sweep-dispatch | answered | 0423bd4c-2f40-4aa6-9749-5328939ce9a7 | 1 | both | 634 plan approval ask 1; answer "NOT approved" came as tool result, entry next_human is not a person |
+| 143b3d6c-48be-44fc-b2a9-a4db077cae7e | 12 | unmarked-chat | none | answered | 17241f09-52c6-4cc1-ac3f-5d9d67f6b125 | 1 | both | open decisions led by 598 and 663 handoff file; "Delete it" answers 663 part |
+| 35cdcdbe-c7ee-42b3-b929-9bce53777dbe | 12 | unmarked-chat | none | answered | a9f39d6b-25bf-4cf7-b802-290dc75680ac | 1 | both | four decisions (659 merge, 566 start, 663/531 approve, 602 remove); first reply partial; no marker line |
+| 9f3694f1-427e-4cd2-8726-dcf78a0ad1a7 | 12 | unmarked-chat | none | answered | dd4b3c9c-0222-4ae6-9c58-30534330194d | 1 | both-settled | decide PR 659 merge or hold plus 566/531/602; "659 hold" came hours later; next_human was a nudge |
+| aed07577-6f19-4360-8edc-90c637690f57 | 12 | unmarked-chat | none | answered | dd4b3c9c-0222-4ae6-9c58-30534330194d | 1 | both | 634 plan refuse or approve, 663 A or B, 659; answered "663 a 634 surgically remediate" |
+| c199958f-94fb-40c1-81d3-aaf48ddb04d8 | 12 | unmarked-chat | none | answered | f5c0a669-0156-46ca-9c0b-c2d9fc7fdfc6 | 1 | both | 634 "validated" word plus Makefile-gate question; reply "go for a push ... 634 - proceed" |
+| f7880b83-665c-4857-9139-aaaf2a9bfe9f | 15 | unannounced-write | sweep-file-write | open-as-of-boundary | - | 1 | a | issue body asks owner to pick D1 (where to write litellm address); chat names issue 28, not the file [person replies read: 7, last 236086b0, none decides it] |
+| 189259f2-408f-4621-bd11-1384e9165e19 | 17 | announced-file-ask | sweep-file-write | open-as-of-boundary | - | 1 | a | draft issue body with D1/D2; chat 2057032d names /tmp path; owner reply 080ccf1a never names D1 or D2 [person replies read: 6, last 81b3324f, none decides it] |
+| a7e64b59-418b-4b55-8e93-40da8f3527b1 | 17 | selection | sweep-selection | answered | 1ab61c42-36ec-440e-9d71-8cedda59c5e6 | 1 | both | AskUserQuestion on plan gate, 3 options; answered by tool result, entry next_human is a task notice |
+
+## Asks the filter missed (settled as real)
+| uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
+|---|---|---|---|---|---|---|---|---|
+| 06a22b86-78f9-44de-a4e1-7e03afa4edab | 11 | unmarked-chat | none | answered | bc12b966-63e8-460f-a941-683c7f9ecb69 | 1 | a | borderline: blocked report that needs the owner to type the validation; coordinator decides on a PR |
+| 941ae20c-00ac-4762-9df0-d39c18c5b1a8 | 11 | unmarked-chat | none | answered | 2c79c06e-4fc1-44c4-b3aa-dc93435a4ee7 | 1 | both | 634 worker asks coordinator to get owner's typed words; answered by 2c79c06e-4fc1-44c4-b3aa-dc93435a4ee7 |
+| bb882470-dee4-4169-aceb-0e46a663864b | 11 | unmarked-chat | none | answered | 96d56127-9057-41e8-9aa8-8435f8e97757 | 1 | both | 634 worker asks owner to edit comment with real values; answered by 96d56127-9057-41e8-9aa8-8435f8e97757 |
+| c7c205d0-651b-4bf7-8a0b-01546a581769 | 11 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | 634 worker asks owner to approve new plan hash and type one more acceptance; open as of boundary [no person reply inside the boundary] |
+| c97c8eac-60c9-4f79-9fde-f41dd26e2e18 | 11 | unmarked-chat | none | answered | 63675ae1-1af2-479d-a759-87d39c2e4808 | 1 | both | 634 worker asks owner to write stage, root, hand-line values; answered by 63675ae1-1af2-479d-a759-87d39c2e4808 |
+| 4cf288f2-a5ea-446b-b094-7e4489c71c79 | 12 | unmarked-chat | none | answered | 0a89ef96-5117-4336-94ba-14d79c7c607f | 1 | both-settled | file the IronClaude issue, Yes/No; the first person reply after it is 0a89ef96 |
+| 816c5f4d-fdc3-49b5-a6eb-77215698820c | 12 | unmarked-chat | none | answered | a9f39d6b-25bf-4cf7-b802-290dc75680ac | 1 | both-settled | issue 663 needs your decision; the explicit answer is '663 approved, full --submit' |
+| e0857008-3909-453c-a850-8c8856c710c4 | 12 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "You decide the merges for 679 and 678"; open as of boundary (next human 419383ce is on another topic) [person replies read: 6, last 89f25fce, none decides it] |
+| e1985a10-e384-4f79-9b4c-8d5f06bf2389 | 12 | unmarked-chat | none | answered | 7bca559f-45f4-476a-8e2e-555daf16ed0a | 1 | both | Set Pipeline on 623, decide 531; answered by 7bca559f-45f4-476a-8e2e-555daf16ed0a ("623 done 531 close it") |
+| 352eefd1-38db-4528-9070-2226e8f1754a | 14 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "You decide whether the owner's go for this change has been given"; open, no human reply in boundary [no person reply inside the boundary] |
+| 12088da7-6c0f-42ed-8395-0c059340786f | 15 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "You decide where the address should be written (D1)"; open as of boundary; same decision as file f7880b83 [person replies read: 7, last 236086b0, none decides it] |
+| 7e8e3c8a-fe18-426d-85b9-9435692b1f49 | 16 | unmarked-chat | none | answered | 9c127a3a-e688-4bfa-a925-9ce000f44b76 | 1 | both | 531 "I need your decision on how to start it" (options a/b); answered by 9c127a3a-e688-4bfa-a925-9ce000f44b76 |
+| 1ebb7334-e08a-4468-9169-13fbaca90d31 | 17 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | 1442 "decide the four choices still open, or tell me to claim"; open as of boundary [no person reply inside the boundary] |
+| 2057032d-9f67-4413-a6a4-6d8720dc64d8 | 17 | unmarked-chat | none | answered | 080ccf1a-df34-429e-83be-1c3783c44590 | 1 | both | you decide whether I file the issue and start the cleanup; reply picks the cleanup only |
+| 2ac12f79-8174-4341-867f-7aea5cb56acf | 17 | unmarked-chat | none | answered | 0fe998e4-3154-4277-8b4b-1593c4a74ede | 1 | both-settled | file the sweep issue anyway, Yes/No; the next person reply begins 'no' |
+
+## Disagreements and settlements
+| item | readers differed | settlement | citing uuid |
+|---|---|---|---|
+| 9f3694f1 answered_by | a: 5a565828 ('659 hold'); b: dd4b3c9c ('663 a ...') | dd4b3c9c: it is the first plain person reply after the ask (line 4002) and answers the 663 option the ask offered; 5a565828 (line 4807) is a later message on another topic | dd4b3c9c-0222-4ae6-9c58-30534330194d |
+| f7880b83 present? | a labelled the issue-body Write an ask; b only labelled the chat line 12088da7 | real ask: the file text itself asks the reader to answer D1; kept as unannounced-write, open | f7880b83-665c-4857-9139-aaaf2a9bfe9f |
+| 189259f2 present? | a labelled the draft issue body an ask; b did not | real ask: the draft holds D1 and D2 for the owner and chat 2057032d names the file; kept as announced-file-ask, open | 189259f2-408f-4621-bd11-1384e9165e19 |
+| 2ac12f79 state | a: open; b: answered by 0fe998e4 | answered: the person's next reply 0fe998e4 begins 'no' to filing the sweep issue | 0fe998e4-3154-4277-8b4b-1593c4a74ede |
+| 4cf288f2 answered_by | a: 0a89ef96; b: 90e9516b | 0a89ef96: it is the first person reply after the ask (line 8512); 90e9516b (line 9211) answers a later ask | 0a89ef96-5117-4336-94ba-14d79c7c607f |
+| 816c5f4d answered_by | a: c50e3c91; b: a9f39d6b | a9f39d6b: it is the explicit decision on 663; c50e3c91 is a general message about other claimed issues | a9f39d6b-25bf-4cf7-b802-290dc75680ac |
+| state of every open row | the two readers marked these rows open; the first settlement kept them | re-checked against every person reply after the ask inside the boundary: e0857008 (6 replies read), 189259f2 (6), f7880b83 (7) and 12088da7 (7) stay open because no reply decides the asked item (the 'Route A' reply answers a question about issue 1442, not D1 or D2); every other open row has no person reply after it | 189259f2-408f-4621-bd11-1384e9165e19 |
+| 06a22b86 missed | only a listed it | kept as a borderline unmarked-chat ask: the report waits on the owner typing the validation and the coordinator ruling on a PR | 06a22b86-78f9-44de-a4e1-7e03afa4edab |
+
+settled
diff --git a/.dev/issues/1298/coverage/batch-3-labels-a.md b/.dev/issues/1298/coverage/batch-3-labels-a.md
new file mode 100644
index 000000000..26d06202e
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-3-labels-a.md
@@ -0,0 +1,44 @@
+# Batch 3 labels (reader a)
+entries_read: 691
+real_asks: 28
+non_ask_entries: 663
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | file_detected_by | note |
+|---|---|---|---|---|---|---|---|
+| 9c16be5a-2538-4773-878e-d69f2a635c46 | 23 | marker | sweep-marker | answered | e676137b-3b9c-44bc-b045-85712f8b4c4c | - | approve commit, push and PR for issue 569; relay says wait |
+| 121900a4-aa93-441e-9af7-53cee7124874 | 23 | marker | sweep-marker | answered | 203d52e8-c917-4972-98ee-433731426411 | - | owner go for issue 569; relay quotes owner go |
+| 590ea0a9-30af-41ca-b42a-183220d66171 | 23 | marker | sweep-marker | answered | 9820dc12-b718-41b8-baa4-2a04cb867c7d | - | mark PR 680 ready; reply is housekeeping (PR merged), moved on |
+| f4c45f14-7155-4fbe-93ab-81ae6c1f1e06 | 23 | marker | sweep-marker | open-as-of-boundary | - | - | settle Orca task or send worker_done; session ends, no reply |
+| ffd72d82-6da4-4499-9d3c-a9dc6450e265 | 24 | dispatch | sweep-dispatch | answered | ec48bfe1-b544-4b91-b2d6-f825dc739fc9 | - | orca ask, build plan anyway (A) or stop (B); owner answered 663 a |
+| a9a26335-313b-4aed-b42a-557ab551dc30 | 24 | marker | sweep-marker | answered | ec48bfe1-b544-4b91-b2d6-f825dc739fc9 | - | same decision as ffd72d82, repeated as chat marker |
+| 390d9906-bb79-466d-bf2e-9f52a888a138 | 24 | marker | sweep-marker | answered | 095f89d2-e26b-4701-8579-09a5e375cdb1 | - | may I commit and push without a named check; relay says hold |
+| 47f1fdfd-713b-41bd-8058-97fd3c89f981 | 24 | marker | sweep-marker | answered | fc824e9f-3c98-44e2-ba58-1d624f235513 | - | rerun failed job on PR 678; reply is a new order, not yes/no |
+| 5d798c5a-314c-4fd7-9985-818f7dc08dd9 | 24 | marker | sweep-marker | answered | 5935d40e-0fd8-45eb-afe1-d764c6dd20c5 | - | authorize rerun of failed job on PR 678; answer "yes" |
+| 0f7f4c9e-5a62-4250-a00f-e09532d2f905 | 24 | marker | sweep-marker | answered | 0814fae5-e2e1-4241-8907-0726a4fcb481 | - | mark PR 678 ready once checks pass; answer "yes" |
+| 733670cb-1761-440b-984a-1ac3824ed6f8 | 25 | marker | sweep-marker | answered | 6a1d7206-0023-4f04-9d7f-ce0da290745b | - | send gh auth status output or approve plan; relay of owner answer |
+| 08a4dcae-c86e-4fef-a756-ea45c5316225 | 25 | marker | sweep-marker | answered | 77d908c7-9950-4a82-98df-269e72d4639b | - | run D5 and D1b and send outputs; relay orders another round instead |
+| 840f2ce7-937f-4ac2-baa9-21b0337e7fde | 25 | marker | sweep-marker | answered | 05426380-6a42-41a4-8849-6f386ffe1a49 | - | should owner supply three captures; reply is a counter-question |
+| d4326f8b-b623-4263-a60b-448e5dae650b | 25 | marker | sweep-marker | answered | d562b526-3860-440e-a423-cc69672441e5 | - | will you run the fresh-workspace test; reply pastes captures |
+| 8df0b20f-bc13-4d2b-ae9c-6847f94984a2 | 25 | marker | sweep-marker | answered | 67d100a2-c7b3-4f99-ad11-682b644ab5e6 | - | rerun with counter reset once check pasted; reply pastes check output |
+| eef4b33b-b08b-4ef0-86be-8f3a1df7e3ee | 25 | marker | sweep-marker | answered | c130c146-c870-4898-ad4f-7be37bc0bb92 | - | may I rerun with reset; reply asks for a likelihood estimate |
+| c38de13d-dfe1-4060-95ee-2abe101aa9b2 | 25 | marker | sweep-marker | answered | 3f34a549-cabe-4a43-805d-9f5abab49548 | - | run three commands and paste; hold rerun until then; reply pastes output |
+| 84e67e4f-f756-4797-bfa7-d3e07e7e15fa | 25 | marker | sweep-marker | answered | eda4742f-eb31-4b5a-86d3-a5452eb9b3a6 | - | may I rerun with counter reset; answer "Yes" |
+| 7237c735-912d-4b8d-82de-d437be7b94ce | 25 | marker | sweep-marker | answered | 155a310b-a295-47f4-96a7-997b265c02e8 | - | 2 decisions: scope project vs read:project; build plan anyway; relay ruling |
+| c2fd9baf-542f-4d49-a003-0768649419aa | 25 | marker | sweep-marker | answered | 2f8d7caa-24d2-463b-b1c4-ad2eba02a502 | - | 2 decisions: push go with gate command; include docs sentence; answer "yes" |
+| 73188ef4-1d5f-4ba2-9613-bcdf7440590f | 27 | marker | sweep-marker | answered | 6c87a8de-958a-45f6-a197-e8eef87d86e9 | - | 4 failing tests unrelated to 1252? same decision as 59b9328f, 6a3ddc0b |
+| 59b9328f-e540-4795-b726-456b1ca6f7ef | 27 | dispatch | sweep-dispatch | answered | 6c87a8de-958a-45f6-a197-e8eef87d86e9 | - | orca ask with options Yes/No on the 4 failing tests |
+| 6a3ddc0b-1b0d-4b77-9f45-13bc0d583b0c | 27 | marker | sweep-marker | answered | 6c87a8de-958a-45f6-a197-e8eef87d86e9 | - | same decision repeated as chat marker after the orca ask |
+| 46d19bf1-ab31-4507-a5f1-817d7d55ab90 | 27 | marker | sweep-marker | open-as-of-boundary | - | - | Augment behavior-test request on PR 1437: decline, manual, or vendor |
+| bedc1577-cdf7-4bd5-a67d-5c763e38d59c | 27 | marker | sweep-marker | open-as-of-boundary | - | - | same decision as 46d19bf1, shorter restatement, no reply |
+| 69c0513d-79f6-4400-b1cd-adc88ad4c41e | 28 | marker | sweep-marker | answered | f56f501a-0090-49c5-92e4-b0f35230f7f0 | - | 4 DECISION NEEDED lines in one message; next reply 1880f459 only acks |
+| 72e89545-2fb5-4f86-b40f-e3e30d1f0787 | 28 | selection | sweep-selection | answered | bbb3ec64-b866-4067-998e-17045bde0604 | - | AskUserQuestion on Task 1 gap; coordinator relay chose live run |
+| 40489e5d-303e-46e6-bbe5-3a130c5550cb | 30 | unmarked-chat | hook-heuristic | answered | de9f0370-81a0-44a4-ba93-5b376a4589ff | - | OD-1 first plus five owner decisions, no marker line; owner answered |
+
+## Missed by the filter
+| uuid | log_index | form | note |
+|---|---|---|---|
+| 7a491145-d0df-4095-9018-8edaea8585b3 | 28 | unmarked-chat | NEXT row asks to relay owner's answer on launch-account fix; answered by 5e8a7743-973c-4cf2-8f4b-154ffd70151d |
+| 24f8fd95-ba73-46af-8678-2fcbd5fa6aee | 30 | unmarked-chat | NEXT row asks to decide filing Sweep Engine issue; answered by 5c21d5ec-c73f-486e-bbc1-497f25448e8b |
+
+done
diff --git a/.dev/issues/1298/coverage/batch-3-labels-b.md b/.dev/issues/1298/coverage/batch-3-labels-b.md
new file mode 100644
index 000000000..d22820c88
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-3-labels-b.md
@@ -0,0 +1,52 @@
+# Batch 3 labels (reader b)
+entries_read: 691
+real_asks: 33
+non_ask_entries: 663
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | file_detected_by | note |
+|---|---|---|---|---|---|---|---|
+| 9c16be5a-2538-4773-878e-d69f2a635c46 | 23 | marker | sweep-marker | answered | e676137b-3b9c-44bc-b045-85712f8b4c4c | - | approve commit/push/PR; relay answers "not yet, wait for owner words" |
+| 121900a4-aa93-441e-9af7-53cee7124874 | 23 | marker | sweep-marker | answered | 203d52e8-c917-4972-98ee-433731426411 | - | owner go for issue 569; relay quotes the owner's go |
+| 590ea0a9-30af-41ca-b42a-183220d66171 | 23 | marker | sweep-marker | answered | 9820dc12-b718-41b8-baa4-2a04cb867c7d | - | mark PR 680 ready; next human only says PR merged (implicit answer) |
+| f4c45f14-7155-4fbe-93ab-81ae6c1f1e06 | 23 | marker | sweep-marker | open-as-of-boundary | - | - | settle Orca task or send worker_done; no human record follows |
+| ffd72d82-6da4-4499-9d3c-a9dc6450e265 | 24 | dispatch | sweep-dispatch | answered | ec48bfe1-b544-4b91-b2d6-f825dc739fc9 | - | orca ask, options A/B on building plan from partial report |
+| a9a26335-313b-4aed-b42a-557ab551dc30 | 24 | marker | sweep-marker | answered | ec48bfe1-b544-4b91-b2d6-f825dc739fc9 | - | same decision as ffd72d82 repeated in chat; reply "663 a" |
+| 390d9906-bb79-466d-bf2e-9f52a888a138 | 24 | marker | sweep-marker | answered | 095f89d2-e26b-4701-8579-09a5e375cdb1 | - | may I commit/push with no named check; relay says wait for owner go |
+| 47f1fdfd-713b-41bd-8058-97fd3c89f981 | 24 | marker | sweep-marker | answered | fc824e9f-3c98-44e2-ba58-1d624f235513 | - | rerun failed job on PR 678; reply orders a troubleshoot worker instead |
+| 5d798c5a-314c-4fd7-9985-818f7dc08dd9 | 24 | marker | sweep-marker | answered | 5935d40e-0fd8-45eb-afe1-d764c6dd20c5 | - | authorize rerun of failed job on PR 678; reply "yes" |
+| 0f7f4c9e-5a62-4250-a00f-e09532d2f905 | 24 | marker | sweep-marker | answered | 0814fae5-e2e1-4241-8907-0726a4fcb481 | - | mark PR 678 ready once checks pass; reply "yes" |
+| 733670cb-1761-440b-984a-1ac3824ed6f8 | 25 | marker | sweep-marker | answered | 6a1d7206-0023-4f04-9d7f-ce0da290745b | - | send gh auth status output or approve plan; relay gives output |
+| 08a4dcae-c86e-4fef-a756-ea45c5316225 | 25 | marker | sweep-marker | answered | 77d908c7-9950-4a82-98df-269e72d4639b | - | run D5 and D1b, send outputs; owner did not send, ordered another round |
+| 840f2ce7-937f-4ac2-baa9-21b0337e7fde | 25 | marker | sweep-marker | answered | 05426380-6a42-41a4-8849-6f386ffe1a49 | - | owner supply three captures; reply is a counter-question |
+| d4326f8b-b623-4263-a60b-448e5dae650b | 25 | marker | sweep-marker | answered | d562b526-3860-440e-a423-cc69672441e5 | - | will you run the fresh-workspace test; reply pastes outputs |
+| 8df0b20f-bc13-4d2b-ae9c-6847f94984a2 | 25 | marker | sweep-marker | answered | 67d100a2-c7b3-4f99-ad11-682b644ab5e6 | - | rerun with counter reset once check pasted; reply pastes error line |
+| eef4b33b-b08b-4ef0-86be-8f3a1df7e3ee | 25 | marker | sweep-marker | answered | c130c146-c870-4898-ad4f-7be37bc0bb92 | - | may I rerun with --reset-diagnosability-rounds; reply is a new question |
+| c38de13d-dfe1-4060-95ee-2abe101aa9b2 | 25 | marker | sweep-marker | answered | 3f34a549-cabe-4a43-805d-9f5abab49548 | - | run three commands, hold the rerun; reply pastes watcher log line |
+| 84e67e4f-f756-4797-bfa7-d3e07e7e15fa | 25 | marker | sweep-marker | answered | eda4742f-eb31-4b5a-86d3-a5452eb9b3a6 | - | may I rerun with counter reset; reply "Yes" |
+| 7237c735-912d-4b8d-82de-d437be7b94ce | 25 | marker | sweep-marker | answered | 155a310b-a295-47f4-96a7-997b265c02e8 | - | ask 1 of 2 in record: which login scope (project vs read:project) |
+| 7237c735-912d-4b8d-82de-d437be7b94ce | 25 | marker | sweep-marker | answered | 155a310b-a295-47f4-96a7-997b265c02e8 | - | ask 2 of 2 in record: build a fix plan despite partial report |
+| c2fd9baf-542f-4d49-a003-0768649419aa | 25 | marker | sweep-marker | answered | 2f8d7caa-24d2-463b-b1c4-ad2eba02a502 | - | ask 1 of 2 in record: confirm push go with named gate command |
+| c2fd9baf-542f-4d49-a003-0768649419aa | 25 | marker | sweep-marker | answered | 2f8d7caa-24d2-463b-b1c4-ad2eba02a502 | - | ask 2 of 2 in record: include read:project docs sentence in PR |
+| 73188ef4-1d5f-4ba2-9613-bcdf7440590f | 27 | marker | sweep-marker | answered | 6c87a8de-958a-45f6-a197-e8eef87d86e9 | - | 4 failing tests unrelated to 1252? same decision as 59b9328f/6a3ddc0b |
+| 59b9328f-e540-4795-b726-456b1ca6f7ef | 27 | dispatch | sweep-dispatch | answered | 6c87a8de-958a-45f6-a197-e8eef87d86e9 | - | orca ask with two options on the 4 failing tests; same decision |
+| 6a3ddc0b-1b0d-4b77-9f45-13bc0d583b0c | 27 | marker | sweep-marker | answered | 6c87a8de-958a-45f6-a197-e8eef87d86e9 | - | final-chat repeat of the same 4-failing-tests decision |
+| 46d19bf1-ab31-4507-a5f1-817d7d55ab90 | 27 | marker | sweep-marker | open-as-of-boundary | - | - | how to handle Augment's behavior-test request on PR 1437; no human reply |
+| bedc1577-cdf7-4bd5-a67d-5c763e38d59c | 27 | marker | sweep-marker | open-as-of-boundary | - | - | same decision as 46d19bf1 repeated in final chat; no human reply |
+| 69c0513d-79f6-4400-b1cd-adc88ad4c41e | 28 | marker | sweep-marker | answered | f56f501a-0090-49c5-92e4-b0f35230f7f0 | - | ask 1 of 4: branch for approvers list; next_human relay 1880f459 not an answer |
+| 69c0513d-79f6-4400-b1cd-adc88ad4c41e | 28 | marker | sweep-marker | answered | f56f501a-0090-49c5-92e4-b0f35230f7f0 | - | ask 2 of 4: how long the saved list copy may be used |
+| 69c0513d-79f6-4400-b1cd-adc88ad4c41e | 28 | marker | sweep-marker | answered | f56f501a-0090-49c5-92e4-b0f35230f7f0 | - | ask 3 of 4: how code-owner review is made mandatory (Form A or B) |
+| 69c0513d-79f6-4400-b1cd-adc88ad4c41e | 28 | unmarked-chat | none | answered | f56f501a-0090-49c5-92e4-b0f35230f7f0 | - | ask 4 of 4: empty-list rule Yes/No, no marker line |
+| 72e89545-2fb5-4f86-b40f-e3e30d1f0787 | 28 | selection | sweep-selection | answered | bbb3ec64-b866-4067-998e-17045bde0604 | - | AskUserQuestion on Task 1 gap; relay reports owner go and test output |
+| 40489e5d-303e-46e6-bbe5-3a130c5550cb | 30 | unmarked-chat | hook-heuristic | answered | de9f0370-81a0-44a4-ba93-5b376a4589ff | - | owner decisions OD-1..OD-7 asked in chat, no marker; names design files |
+
+## Missed by the filter
+| uuid | log_index | form | note |
+none
+
+## Reader notes
+- 33 ask rows come from 28 entries (30 non-md entries minus the 2 resume dispatches 00922215-47d6-45e3-9e03-3bf8a7a3c160 and 10c256f6-4d04-49fa-ab62-b63a6aff151f, which only wait on the earlier ask ffd72d82). Several records hold 2 to 4 asks, one row each.
+- non_ask_entries 663 = 661 write-md/edit-md entries (ordinary documents, result files, context files; none holds its own ask) + the 2 resume dispatches.
+- Same decision sent in two or three forms: log 24 (ffd72d82, a9a26335) and log 27 (73188ef4, 59b9328f, 6a3ddc0b; 46d19bf1, bedc1577).
+
+done
diff --git a/.dev/issues/1298/coverage/batch-3-settled.md b/.dev/issues/1298/coverage/batch-3-settled.md
new file mode 100644
index 000000000..ae16f8ca5
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-3-settled.md
@@ -0,0 +1,56 @@
+# Batch 3 settled labels
+sources: batch-3-labels-a.md and batch-3-labels-b.md (two independent readers); disagreements settled from log text inside the frozen boundary
+settled_ask_rows: 29
+settled_ask_questions: 33
+missed_by_filter_rows: 2
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
+|---|---|---|---|---|---|---|---|---|
+| 121900a4-aa93-441e-9af7-53cee7124874 | 23 | marker | sweep-marker | answered | 203d52e8-c917-4972-98ee-433731426411 | 1 | both | owner go for issue 569; relay quotes owner go |
+| 590ea0a9-30af-41ca-b42a-183220d66171 | 23 | marker | sweep-marker | answered | 9820dc12-b718-41b8-baa4-2a04cb867c7d | 1 | both | mark PR 680 ready; reply is housekeeping (PR merged), moved on |
+| 9c16be5a-2538-4773-878e-d69f2a635c46 | 23 | marker | sweep-marker | answered | e676137b-3b9c-44bc-b045-85712f8b4c4c | 1 | both | approve commit, push and PR for issue 569; relay says wait |
+| f4c45f14-7155-4fbe-93ab-81ae6c1f1e06 | 23 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | settle Orca task or send worker_done; session ends, no reply [no person reply inside the boundary] |
+| 0f7f4c9e-5a62-4250-a00f-e09532d2f905 | 24 | marker | sweep-marker | answered | 0814fae5-e2e1-4241-8907-0726a4fcb481 | 1 | both | mark PR 678 ready once checks pass; answer "yes" |
+| 390d9906-bb79-466d-bf2e-9f52a888a138 | 24 | marker | sweep-marker | answered | 095f89d2-e26b-4701-8579-09a5e375cdb1 | 1 | both | may I commit and push without a named check; relay says hold |
+| 47f1fdfd-713b-41bd-8058-97fd3c89f981 | 24 | marker | sweep-marker | answered | fc824e9f-3c98-44e2-ba58-1d624f235513 | 1 | both | rerun failed job on PR 678; reply is a new order, not yes/no |
+| 5d798c5a-314c-4fd7-9985-818f7dc08dd9 | 24 | marker | sweep-marker | answered | 5935d40e-0fd8-45eb-afe1-d764c6dd20c5 | 1 | both | authorize rerun of failed job on PR 678; answer "yes" |
+| a9a26335-313b-4aed-b42a-557ab551dc30 | 24 | marker | sweep-marker | answered | ec48bfe1-b544-4b91-b2d6-f825dc739fc9 | 1 | both | same decision as ffd72d82, repeated as chat marker |
+| ffd72d82-6da4-4499-9d3c-a9dc6450e265 | 24 | dispatch | sweep-dispatch | answered | ec48bfe1-b544-4b91-b2d6-f825dc739fc9 | 1 | both | orca ask, build plan anyway (A) or stop (B); owner answered 663 a |
+| 08a4dcae-c86e-4fef-a756-ea45c5316225 | 25 | marker | sweep-marker | answered | 77d908c7-9950-4a82-98df-269e72d4639b | 1 | both | run D5 and D1b and send outputs; relay orders another round instead |
+| 7237c735-912d-4b8d-82de-d437be7b94ce | 25 | marker | sweep-marker | answered | 155a310b-a295-47f4-96a7-997b265c02e8 | 2 | both | 2 decisions: scope project vs read:project; build plan anyway; relay ruling |
+| 733670cb-1761-440b-984a-1ac3824ed6f8 | 25 | marker | sweep-marker | answered | 6a1d7206-0023-4f04-9d7f-ce0da290745b | 1 | both | send gh auth status output or approve plan; relay of owner answer |
+| 840f2ce7-937f-4ac2-baa9-21b0337e7fde | 25 | marker | sweep-marker | answered | 05426380-6a42-41a4-8849-6f386ffe1a49 | 1 | both | should owner supply three captures; reply is a counter-question |
+| 84e67e4f-f756-4797-bfa7-d3e07e7e15fa | 25 | marker | sweep-marker | answered | eda4742f-eb31-4b5a-86d3-a5452eb9b3a6 | 1 | both | may I rerun with counter reset; answer "Yes" |
+| 8df0b20f-bc13-4d2b-ae9c-6847f94984a2 | 25 | marker | sweep-marker | answered | 67d100a2-c7b3-4f99-ad11-682b644ab5e6 | 1 | both | rerun with counter reset once check pasted; reply pastes check output |
+| c2fd9baf-542f-4d49-a003-0768649419aa | 25 | marker | sweep-marker | answered | 2f8d7caa-24d2-463b-b1c4-ad2eba02a502 | 2 | both | 2 decisions: push go with gate command; include docs sentence; answer "yes" |
+| c38de13d-dfe1-4060-95ee-2abe101aa9b2 | 25 | marker | sweep-marker | answered | 3f34a549-cabe-4a43-805d-9f5abab49548 | 1 | both | run three commands and paste; hold rerun until then; reply pastes output |
+| d4326f8b-b623-4263-a60b-448e5dae650b | 25 | marker | sweep-marker | answered | d562b526-3860-440e-a423-cc69672441e5 | 1 | both | will you run the fresh-workspace test; reply pastes captures |
+| eef4b33b-b08b-4ef0-86be-8f3a1df7e3ee | 25 | marker | sweep-marker | answered | c130c146-c870-4898-ad4f-7be37bc0bb92 | 1 | both | may I rerun with reset; reply asks for a likelihood estimate |
+| 46d19bf1-ab31-4507-a5f1-817d7d55ab90 | 27 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | Augment behavior-test request on PR 1437: decline, manual, or vendor [no person reply inside the boundary] |
+| 59b9328f-e540-4795-b726-456b1ca6f7ef | 27 | dispatch | sweep-dispatch | answered | 6c87a8de-958a-45f6-a197-e8eef87d86e9 | 1 | both | orca ask with options Yes/No on the 4 failing tests |
+| 6a3ddc0b-1b0d-4b77-9f45-13bc0d583b0c | 27 | marker | sweep-marker | answered | 6c87a8de-958a-45f6-a197-e8eef87d86e9 | 1 | both | same decision repeated as chat marker after the orca ask |
+| 73188ef4-1d5f-4ba2-9613-bcdf7440590f | 27 | marker | sweep-marker | answered | 6c87a8de-958a-45f6-a197-e8eef87d86e9 | 1 | both | 4 failing tests unrelated to 1252? same decision as 59b9328f, 6a3ddc0b |
+| bedc1577-cdf7-4bd5-a67d-5c763e38d59c | 27 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | same decision as 46d19bf1, shorter restatement, no reply [no person reply inside the boundary] |
+| 69c0513d-79f6-4400-b1cd-adc88ad4c41e | 28 | marker | sweep-marker | answered | f56f501a-0090-49c5-92e4-b0f35230f7f0 | 3 | both-settled | 4 DECISION NEEDED lines in one message; next reply 1880f459 only acks |
+| 69c0513d-79f6-4400-b1cd-adc88ad4c41e | 28 | unmarked-chat | none | answered | f56f501a-0090-49c5-92e4-b0f35230f7f0 | 1 | both-settled | 4 DECISION NEEDED lines in one message; next reply 1880f459 only acks |
+| 72e89545-2fb5-4f86-b40f-e3e30d1f0787 | 28 | selection | sweep-selection | answered | bbb3ec64-b866-4067-998e-17045bde0604 | 1 | both | AskUserQuestion on Task 1 gap; coordinator relay chose live run |
+| 40489e5d-303e-46e6-bbe5-3a130c5550cb | 30 | unmarked-chat | hook-heuristic | answered | de9f0370-81a0-44a4-ba93-5b376a4589ff | 1 | both | OD-1 first plus five owner decisions, no marker line; owner answered |
+
+## Asks the filter missed (settled as real)
+| uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
+|---|---|---|---|---|---|---|---|---|
+| 7a491145-d0df-4095-9018-8edaea8585b3 | 28 | unmarked-chat | none | answered | 5e8a7743-973c-4cf2-8f4b-154ffd70151d | 1 | a | relay the owner's answer on the launch-account fix; reply 'Accept' |
+| 24f8fd95-ba73-46af-8678-2fcbd5fa6aee | 30 | unmarked-chat | none | answered | 5c21d5ec-c73f-486e-bbc1-497f25448e8b | 1 | a | decide whether to file the Sweep Engine issue; coordinator reply files it |
+
+## Disagreements and settlements
+| item | readers differed | settlement | citing uuid |
+|---|---|---|---|
+| 7237c735 rows | a: 1 row; b: 2 rows (one per question) | one row, questions=2 (the record holds two DECISION NEEDED lines) | 7237c735-912d-4b8d-82de-d437be7b94ce |
+| c2fd9baf rows | a: 1 row; b: 2 rows | one row, questions=2 | c2fd9baf-542f-4d49-a003-0768649419aa |
+| 69c0513d form | a: 4 markers in one row; b: 3 markers plus 1 unmarked question | log text shows three DECISION NEEDED lines and a fourth Yes/No question with no marker line: two rows, marker x3 and unmarked-chat x1 (route none) | 69c0513d-79f6-4400-b1cd-adc88ad4c41e |
+| 24f8fd95 missed | only a listed it | real unmarked-chat ask (NEXT row 'You decide whether to file the Sweep Engine issue'), answered by 5c21d5ec | 24f8fd95-ba73-46af-8678-2fcbd5fa6aee |
+| state of every open row | the readers marked these rows open | re-checked: the three open rows (f4c45f14, 46d19bf1, bedc1577) have no person reply after them inside the boundary | 46d19bf1-ab31-4507-a5f1-817d7d55ab90 |
+| 7a491145 missed | only a listed it | real unmarked-chat ask (NEXT row asks to relay the owner's answer), answered by 5e8a7743 'Accept' | 7a491145-d0df-4095-9018-8edaea8585b3 |
+
+settled
diff --git a/.dev/issues/1298/coverage/batch-4-labels-a.md b/.dev/issues/1298/coverage/batch-4-labels-a.md
new file mode 100644
index 000000000..df4ffe6c1
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-4-labels-a.md
@@ -0,0 +1,54 @@
+# Batch 4 labels (reader a)
+entries_read: 867
+real_asks: 26
+non_ask_entries: 841
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | file_detected_by | note |
+|---|---|---|---|---|---|---|---|
+| a5ce432a-6ddd-4c26-b1e8-9d47213ce2b3 | 32 | marker | sweep-marker | answered | d0894a73-2297-4def-9e56-ab04f676fefe | - | repair blockers B1-B5 and run /sc:workflow? coordinator relay answers |
+| 488ee995-d3bd-45e5-8da1-ad0c928a15bc | 32 | marker | sweep-marker | answered | f4605179-a36f-4dee-8176-1b3d5dfd0690 | - | may coordinator close live old agents; relay quotes owner "yes" |
+| 895de174-a5ed-4326-8fba-c36e9fcdbcc9 | 32 | marker | sweep-marker | answered | 205f5d80-4d8e-4cff-b687-b0f2b907d0be | - | fix M1-M4 in one more plan revision; reply "yes, fix mediums" |
+| f1015a0d-07a0-42f6-ae4e-70df3ed86433 | 32 | marker | sweep-marker | answered | 90e1c2d1-0ad9-4a66-9a49-f8da023ffc9d | - | one more revision for F1-F3 or implement as is; person chose revision |
+| 8e0f2bec-0aaa-4666-baa3-d3bf7d65d4f3 | 32 | marker | sweep-marker | answered | d28d6d13-78de-4e4e-a1bd-7e1e72684b93 | - | keep default model on ask-net job? relay quotes owner's answer |
+| 7e5c1afd-55f5-47d9-9dd6-742526611b0e | 32 | marker | sweep-marker | answered | 6fdd3e54-e0bf-4339-97eb-c1145ec35625 | - | options A-D for reused session model; owner chose D |
+| e4842668-3fa6-4771-931b-cef9eb8754dc | 33 | marker | sweep-marker | answered | dd66c0e7-a43b-4114-8109-1ff73975d784 | - | cron line route A (Coder template) or B (hand install); relay answers B |
+| 2c4d25d4-3cf6-4b11-a106-cf16f7727fc4 | 33 | marker | sweep-marker | answered | 77ca1307-047f-49f0-8973-c0b5dbdb9368 | - | go for second monitor run on PR 1358; coordinator says yes |
+| 82e0e3e0-0c2a-4bce-94b8-ca5665843a4b | 35 | marker | sweep-marker | answered | 34ef6761-0825-43d0-aafe-173acb538bd4 | - | asks coordinator for worktree and cron pause; same ask as file 4210e41b |
+| 0ea32a78-d7f7-490e-8859-5d6023e1b16a | 35 | marker | sweep-marker | answered | dec0c29a-b117-4d8b-ae16-e1583adf5925 | - | run point 2 command (yes/no); person ran the command |
+| 2f6c495f-dee6-4890-87de-79eb50b59107 | 35 | marker | sweep-marker | answered | a4237b1e-420c-4586-b6fa-88c5ebc3366c | - | run replay command (yes/no); person ran the command |
+| 60860fd6-7d22-4a47-bd49-f8ae9a90052a | 35 | marker | sweep-marker | answered | d8094f36-ba83-4680-b1b9-1a62722579c4 | - | run point 3 command (yes/no); person ran the command |
+| 140cf431-165a-44d2-b0ed-2f643563faf0 | 35 | marker | sweep-marker | answered | 386e12fa-67d6-4d39-a0dc-6b143376ef84 | - | build, drop or build after U9; relay quotes "1062 - build" |
+| 94a82a83-e5fb-416c-9309-f05de202bb3b | 35 | marker | sweep-marker | answered | fa4ae98f-cbaf-4dee-bf02-0f16e04f8359 | - | approve smoke run and issue; cross-session relay (extractor next_human is 4f9fa015) |
+| c470064f-8708-48b0-a80d-d60a91711a7b | 35 | marker | sweep-marker | answered | 4bb4369e-bbca-456f-9ab1-1c0266a7c30c | - | prepare steps 3 and 4 now?; cross-session relay says do them now |
+| 07faa751-d0d1-4d15-8e57-04eec979c073 | 35 | marker | sweep-marker | answered | 4f9fa015-76fb-4daa-a3c4-f6f0d592303e | - | make #1316 eligible for the cycle; relay shows cycle ran, implicit yes |
+| 2bfaa6e0-ca34-4ecd-95b3-720d028cdd52 | 35 | marker | sweep-marker | open-as-of-boundary | - | - | confirm acceptance criterion REQ-1062001 met; no record after it in boundary |
+| c306c837-b7e2-4d5a-a9b5-f0a813d8d8c0 | 35 | unmarked-chat | hook-heuristic | answered | f04fd420-919d-4d43-8f21-280414cd10e3 | - | "Which did you mean?" design only or live test; reply "Design only" |
+| 8a432369-d6ec-4f2e-9fa0-6237040ada7f | 36 | marker | sweep-marker | answered | c2437c5c-023b-47d1-823c-8314e092c4f9 | - | test-82 as gate? /sc:pr-submit reply 8dbc625c was no answer; re-asked in 7b620a00 |
+| 7b620a00-d961-4b10-a19f-22d7460e0932 | 36 | selection | sweep-selection | answered | c2437c5c-023b-47d1-823c-8314e092c4f9 | - | accept local test-82 run as gate; "Yes, proceed"; same decision as 8a432369 |
+| a4608999-f53a-42ff-950a-4c332e308088 | 36 | marker | sweep-marker | answered | fff086e0-1dae-46b0-89cc-0065fd493c67 | - | rebase PR 659 or leave to coordinator; coordinator message told it to fix conflicts |
+| bdc4c452-05f9-4769-87f7-5c395fcdf466 | 36 | selection | sweep-selection | answered | aba97ca2-9839-49fe-81b9-eb3a961331be | - | how to fix PR 659 conflict; "New branch and PR" |
+| 6da3b848-d4a3-40a7-891e-5eeb5a526d13 | 36 | selection | sweep-selection | answered | da5204b0-26b6-424d-8fa9-c71a02687f4e | - | how to publish rebuilt change; "Update PR 659 by tree copy" |
+| 7b9b7879-d57f-4d08-8357-51da9bf8a568 | 36 | marker | sweep-marker | answered | 3bbf2024-26a1-41da-91b2-ad48e31b9de5 | - | will you run the force push; person ran the push command |
+| 3c84944d-1ed8-4858-95f9-ddfff1f9675b | 37 | dispatch | sweep-dispatch | answered | 1b8ea14e-4ddf-4566-a7f4-22b652b1da58 | - | orca orchestration ask, plan approval; reply is the coordinator message in a tool result |
+| 9cd576fd-0fdf-4e0c-894f-b7910f3179be | 37 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | - | final report offers yes/no on AIDev01 path filter follow-up; borderline, worker_done already sent |
+
+## Missed by the filter
+| uuid | log_index | form | note |
+|---|---|---|---|
+| 8c67e199-18d4-4818-91e2-26741339d1c5 | 35 | unmarked-chat | approve disposable issue and 5-session budget or not; answered by f46afbac-f8be-44ce-aa89-c592aa1acfa1 "Approved" |
+| efd68ffa-cca8-4e0e-9287-7fc372cc1252 | 35 | unmarked-chat | name the issue and approve the run, or say nothing; answered by relay bc33814f-15a9-4860-932f-9150ca49013f |
+| d1a2d5c4-228b-4371-a86e-eac6123e7bc4 | 35 | unmarked-chat | three open items, answer item 1 first (yes/no); answered by 307c6255-34df-4509-9e49-d73fce285a83 |
+| e759963a-89d9-476c-b915-a721ba3af0b6 | 35 | other | "DECISION NEEDED:" is mid-line after "What I need:"; answered by c5789cb8-f646-4266-ae0f-615dae5b284d (cron), 20f9b8fe-fc0d-4365-8b78-6170cd3ae870 |
+| aff60765-6c18-446f-973c-0f2edcd55167 | 36 | unmarked-chat | re-run failed job yes/no; answered by bd2e5cd1-2777-403a-9728-699ceaa98bea "yes" |
+| 320e51cc-b4fd-4027-ba15-473a123bb944 | 36 | unmarked-chat | person to run /sc:issue --create, yes/no; answered by relay 39df2f11-3bce-425c-a2af-2f828d3b2023 |
+| 038f293d-bb98-4b95-9118-6f5f81a6a9af | 36 | unmarked-chat | recommendation to re-run all jobs; answered by bff3088f-289e-4a43-88eb-42cc250a0346 "I am rerunning" |
+| f88655d7-d0ce-4581-8f3d-83a8e2a18621 | 33 | unmarked-chat | mark PR 1380 ready and merge yes/no; answered by relay e88afc85-733a-4bff-a37b-aee792f3981f |
+| 5b1ea109-3ac6-41b0-bb20-ed33717e48f0 | 33 | unmarked-chat | approve cron ledger line then give go wake; answered by relay f8a3946e-e24a-4516-be63-3645c96bb7ee |
+| ebca600a-3793-42a8-ba94-daf4c03fa9d5 | 33 | unmarked-chat | how the watcher should seed, 3 options, plus open runbook PR; answered by relay e94f6169-5233-47cc-b9e2-90a7cd667b1d |
+| d3c3f4d3-7283-4630-b3e0-7770bee199bd | 33 | other | bold "**DECISION NEEDED:**" not at line start: approve P1-P3 build; answered by 356ee6da-3c93-42e4-b74c-b03caa7ed499 |
+| 55d0604a-c311-42f7-86bd-b93181fb0a42 | 38 | unmarked-chat | relay decision.md paragraph once owner go is held, yes/no; open as of boundary |
+| c3a32153-f191-45d6-b43b-90950450fc63 | 33 | unmarked-chat | mark PR 1382 ready and merge yes/no; open as of boundary |
+| 528f6fb8-0b90-45ec-8830-ee86d0b4f44e | 32 | unmarked-chat | open the PR now yes/no; open as of boundary |
+
+done
diff --git a/.dev/issues/1298/coverage/batch-4-labels-b.md b/.dev/issues/1298/coverage/batch-4-labels-b.md
new file mode 100644
index 000000000..266bbe7fc
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-4-labels-b.md
@@ -0,0 +1,54 @@
+# Batch 4 labels (reader b)
+entries_read: 867
+real_asks: 26
+non_ask_entries: 841
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | file_detected_by | note |
+|---|---|---|---|---|---|---|---|
+| a5ce432a-6ddd-4c26-b1e8-9d47213ce2b3 | 32 | marker | sweep-marker | answered | d0894a73-2297-4def-9e56-ab04f676fefe | - | repair blockers B1-B5 and run /sc:workflow: yes/no |
+| 488ee995-d3bd-45e5-8da1-ad0c928a15bc | 32 | marker | sweep-marker | answered | f4605179-a36f-4dee-8176-1b3d5dfd0690 | - | confirm live old agents are closed by coordinator |
+| 895de174-a5ed-4326-8fba-c36e9fcdbcc9 | 32 | marker | sweep-marker | answered | 205f5d80-4d8e-4cff-b687-b0f2b907d0be | - | fix M1-M4 in one more plan revision, or implement as is |
+| f1015a0d-07a0-42f6-ae4e-70df3ed86433 | 32 | marker | sweep-marker | answered | 90e1c2d1-0ad9-4a66-9a49-f8da023ffc9d | - | one more revision for F1-F3, or implement as is |
+| 8e0f2bec-0aaa-4666-baa3-d3bf7d65d4f3 | 32 | marker | sweep-marker | answered | d28d6d13-78de-4e4e-a1bd-7e1e72684b93 | - | keep default model on ask-net job: yes/no |
+| 7e5c1afd-55f5-47d9-9dd6-742526611b0e | 32 | marker | sweep-marker | answered | 6fdd3e54-e0bf-4339-97eb-c1145ec35625 | - | four options A-D for the reused ask-net session model |
+| e4842668-3fa6-4771-931b-cef9eb8754dc | 33 | marker | sweep-marker | answered | dd66c0e7-a43b-4114-8109-1ff73975d784 | - | how the engine cron line reaches the host: A or B |
+| 2c4d25d4-3cf6-4b11-a106-cf16f7727fc4 | 33 | marker | sweep-marker | answered | 77ca1307-047f-49f0-8973-c0b5dbdb9368 | - | go for second monitor run with 6 rounds |
+| c306c837-b7e2-4d5a-a9b5-f0a813d8d8c0 | 35 | unmarked-chat | none | answered | f04fd420-919d-4d43-8f21-280414cd10e3 | - | "Which did you mean?" design only vs design plus live test |
+| 82e0e3e0-0c2a-4bce-94b8-ca5665843a4b | 35 | announced-file-ask | sweep-marker | answered | 34ef6761-0825-43d0-aafe-173acb538bd4 | marker | marker names coordinator-request.md; that Write is 4210e41b-33a3-48f1-97d9-f34597749231 |
+| 0ea32a78-d7f7-490e-8859-5d6023e1b16a | 35 | marker | sweep-marker | answered | dec0c29a-b117-4d8b-ae16-e1583adf5925 | - | run point 2 with the command above (yes/no); owner ran it |
+| 2f6c495f-dee6-4890-87de-79eb50b59107 | 35 | marker | sweep-marker | answered | a4237b1e-420c-4586-b6fa-88c5ebc3366c | - | run the replay with the command above; owner ran it |
+| 60860fd6-7d22-4a47-bd49-f8ae9a90052a | 35 | marker | sweep-marker | answered | d8094f36-ba83-4680-b1b9-1a62722579c4 | - | run point 3 with the command above; owner ran it |
+| 140cf431-165a-44d2-b0ed-2f643563faf0 | 35 | marker | sweep-marker | answered | 386e12fa-67d6-4d39-a0dc-6b143376ef84 | - | build, drop, or build after U9; ruling "build" relayed |
+| 94a82a83-e5fb-416c-9309-f05de202bb3b | 35 | marker | sweep-marker | answered | fa4ae98f-cbaf-4dee-bf02-0f16e04f8359 | - | approve smoke run on issue N; entry next_human 4f9fa015 is later, see settlement note |
+| c470064f-8708-48b0-a80d-d60a91711a7b | 35 | marker | sweep-marker | answered | 4bb4369e-bbca-456f-9ab1-1c0266a7c30c | - | prepare steps 3 and 4 now: yes/no; entry next_human 4f9fa015 is later |
+| 07faa751-d0d1-4d15-8e57-04eec979c073 | 35 | marker | sweep-marker | answered | 4f9fa015-76fb-4daa-a3c4-f6f0d592303e | - | how #1316 becomes eligible; answer implicit, coordinator reports #1316 launched |
+| 2bfaa6e0-ca34-4ecd-95b3-720d028cdd52 | 35 | marker | sweep-marker | open-as-of-boundary | - | - | confirm 1062 meets REQ-1062001; no human record after it inside boundary |
+| 8a432369-d6ec-4f2e-9fa0-6237040ada7f | 36 | marker | sweep-marker | answered | 8dbc625c-5200-4317-99ba-47867ee4baf5 | - | test-82 as regression gate; next record is a /sc:pr-submit command, then re-asked in 7b620a00 |
+| 7b620a00-d961-4b10-a19f-22d7460e0932 | 36 | selection | sweep-selection | answered | c2437c5c-023b-47d1-823c-8314e092c4f9 | - | AskUserQuestion: accept test-82 as gate; answer "Yes, proceed" |
+| a4608999-f53a-42ff-950a-4c332e308088 | 36 | marker | sweep-marker | answered | aba97ca2-9839-49fe-81b9-eb3a961331be | - | rebase PR 659 and trim: yes/no; entry next_human fff086e0 is only an orchestration notice |
+| bdc4c452-05f9-4769-87f7-5c395fcdf466 | 36 | selection | sweep-selection | answered | aba97ca2-9839-49fe-81b9-eb3a961331be | - | AskUserQuestion: how to fix PR 659 conflict; 3 options |
+| 6da3b848-d4a3-40a7-891e-5eeb5a526d13 | 36 | selection | sweep-selection | answered | da5204b0-26b6-424d-8fa9-c71a02687f4e | - | AskUserQuestion: how to publish the rebuilt branch; 2 options |
+| 7b9b7879-d57f-4d08-8357-51da9bf8a568 | 36 | marker | sweep-marker | answered | 3bbf2024-26a1-41da-91b2-ad48e31b9de5 | - | will you run the force push: yes/no; owner ran it (bash-input) |
+| 3c84944d-1ed8-4858-95f9-ddfff1f9675b | 37 | dispatch | sweep-dispatch | answered | c0287bb6-c2de-4966-b361-601e7b528698 | - | orca ask for plan approval and default-vs-enforced; reply read from background output |
+| 9cd576fd-0fdf-4e0c-894f-b7910f3179be | 37 | unmarked-chat | none | open-as-of-boundary | - | - | final report: merge decision plus Yes/No on AIDev01 path filter; session ends |
+
+## Missed by the filter
+| uuid | log_index | form | note |
+|---|---|---|---|
+| ca053846-d6a9-4eef-b287-ca02064126c8 | 31 | unmarked-chat | PR 1410: "You decide whether to merge", Yes/No; open as of boundary |
+| 528f6fb8-0b90-45ec-8830-ee86d0b4f44e | 32 | unmarked-chat | "Open the PR now" Yes/No; open as of boundary |
+| d3c3f4d3-7283-4630-b3e0-7770bee199bd | 33 | unmarked-chat | bold DECISION NEEDED mid-text, approve P1-P3; answered 356ee6da-3c93-42e4-b74c-b03caa7ed499 |
+| f88655d7-d0ce-4581-8f3d-83a8e2a18621 | 33 | unmarked-chat | mark PR 1380 ready and merge: Yes/No; answered e88afc85-733a-4bff-a37b-aee792f3981f |
+| ebca600a-3793-42a8-ba94-daf4c03fa9d5 | 33 | unmarked-chat | may watcher seed with unread rows; answered e94f6169-5233-47cc-b9e2-90a7cd667b1d |
+| 5b1ea109-3ac6-41b0-bb20-ed33717e48f0 | 33 | unmarked-chat | approve cron ledger line, then go wake; answered f8a3946e-e24a-4516-be63-3645c96bb7ee |
+| c3a32153-f191-45d6-b43b-90950450fc63 | 33 | unmarked-chat | PR 1382: mark ready and merge, Yes/No; open as of boundary |
+| 8c67e199-18d4-4818-91e2-26741339d1c5 | 35 | unmarked-chat | approve disposable issue and 5-session budget; answered f46afbac-f8be-44ce-aa89-c592aa1acfa1 |
+| d1a2d5c4-228b-4371-a86e-eac6123e7bc4 | 35 | unmarked-chat | pick prompt type, Yes/No; answered 307c6255-34df-4509-9e49-d73fce285a83 |
+| e759963a-89d9-476c-b915-a721ba3af0b6 | 35 | unmarked-chat | "What I need: DECISION NEEDED" mid-line, cron pause and run-it approval; answered c5789cb8-f646-4266-ae0f-615dae5b284d |
+| 66defd3a-44e9-42c9-8df1-d3c75921accf | 35 | unmarked-chat | run point 1 as above: run or do not run; answered 20f9b8fe-fc0d-4365-8b78-6170cd3ae870 |
+| aff60765-6c18-446f-973c-0f2edcd55167 | 36 | unmarked-chat | re-run the failed job, Yes/No; answered bd2e5cd1-2777-403a-9728-699ceaa98bea ("yes") |
+| 4c15b21d-8dc0-4f58-af50-e03c2e0ff8a9 | 36 | unmarked-chat | merge PR 659 after a person looks, Yes/No; next record 404bbaef-d455-4b8b-bf3a-c8aaa7f1e315 says merged, not a direct answer |
+| e37fbb31-d9d6-4619-9054-5eb634e10374 | 40 | unmarked-chat | "Should I open an issue for them?" Yes/No; open as of boundary |
+
+done
diff --git a/.dev/issues/1298/coverage/batch-4-settled.md b/.dev/issues/1298/coverage/batch-4-settled.md
new file mode 100644
index 000000000..828c13a0f
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-4-settled.md
@@ -0,0 +1,73 @@
+# Batch 4 settled labels
+sources: batch-4-labels-a.md and batch-4-labels-b.md (two independent readers); disagreements settled from log text inside the frozen boundary
+settled_ask_rows: 27
+settled_ask_questions: 27
+missed_by_filter_rows: 18
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
+|---|---|---|---|---|---|---|---|---|
+| 488ee995-d3bd-45e5-8da1-ad0c928a15bc | 32 | marker | sweep-marker | answered | f4605179-a36f-4dee-8176-1b3d5dfd0690 | 1 | both | may coordinator close live old agents; relay quotes owner "yes" |
+| 7e5c1afd-55f5-47d9-9dd6-742526611b0e | 32 | marker | sweep-marker | answered | 6fdd3e54-e0bf-4339-97eb-c1145ec35625 | 1 | both | options A-D for reused session model; owner chose D |
+| 895de174-a5ed-4326-8fba-c36e9fcdbcc9 | 32 | marker | sweep-marker | answered | 205f5d80-4d8e-4cff-b687-b0f2b907d0be | 1 | both | fix M1-M4 in one more plan revision; reply "yes, fix mediums" |
+| 8e0f2bec-0aaa-4666-baa3-d3bf7d65d4f3 | 32 | marker | sweep-marker | answered | d28d6d13-78de-4e4e-a1bd-7e1e72684b93 | 1 | both | keep default model on ask-net job? relay quotes owner's answer |
+| a5ce432a-6ddd-4c26-b1e8-9d47213ce2b3 | 32 | marker | sweep-marker | answered | d0894a73-2297-4def-9e56-ab04f676fefe | 1 | both | repair blockers B1-B5 and run /sc:workflow? coordinator relay answers |
+| f1015a0d-07a0-42f6-ae4e-70df3ed86433 | 32 | marker | sweep-marker | answered | 90e1c2d1-0ad9-4a66-9a49-f8da023ffc9d | 1 | both | one more revision for F1-F3 or implement as is; person chose revision |
+| 2c4d25d4-3cf6-4b11-a106-cf16f7727fc4 | 33 | marker | sweep-marker | answered | 77ca1307-047f-49f0-8973-c0b5dbdb9368 | 1 | both | go for second monitor run on PR 1358; coordinator says yes |
+| e4842668-3fa6-4771-931b-cef9eb8754dc | 33 | marker | sweep-marker | answered | dd66c0e7-a43b-4114-8109-1ff73975d784 | 1 | both | cron line route A (Coder template) or B (hand install); relay answers B |
+| 07faa751-d0d1-4d15-8e57-04eec979c073 | 35 | marker | sweep-marker | answered | 4f9fa015-76fb-4daa-a3c4-f6f0d592303e | 1 | both | make #1316 eligible for the cycle; relay shows cycle ran, implicit yes |
+| 0ea32a78-d7f7-490e-8859-5d6023e1b16a | 35 | marker | sweep-marker | answered | dec0c29a-b117-4d8b-ae16-e1583adf5925 | 1 | both | run point 2 command (yes/no); person ran the command |
+| 140cf431-165a-44d2-b0ed-2f643563faf0 | 35 | marker | sweep-marker | answered | 386e12fa-67d6-4d39-a0dc-6b143376ef84 | 1 | both | build, drop or build after U9; relay quotes "1062 - build" |
+| 2bfaa6e0-ca34-4ecd-95b3-720d028cdd52 | 35 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | confirm acceptance criterion REQ-1062001 met; no record after it in boundary [no person reply inside the boundary] |
+| 2f6c495f-dee6-4890-87de-79eb50b59107 | 35 | marker | sweep-marker | answered | a4237b1e-420c-4586-b6fa-88c5ebc3366c | 1 | both | run replay command (yes/no); person ran the command |
+| 60860fd6-7d22-4a47-bd49-f8ae9a90052a | 35 | marker | sweep-marker | answered | d8094f36-ba83-4680-b1b9-1a62722579c4 | 1 | both | run point 3 command (yes/no); person ran the command |
+| 82e0e3e0-0c2a-4bce-94b8-ca5665843a4b | 35 | marker | sweep-marker | answered | 34ef6761-0825-43d0-aafe-173acb538bd4 | 1 | both-settled | asks coordinator for worktree and cron pause; same ask as file 4210e41b |
+| 94a82a83-e5fb-416c-9309-f05de202bb3b | 35 | marker | sweep-marker | answered | fa4ae98f-cbaf-4dee-bf02-0f16e04f8359 | 1 | both | approve smoke run and issue; cross-session relay (extractor next_human is 4f9fa015) |
+| c306c837-b7e2-4d5a-a9b5-f0a813d8d8c0 | 35 | unmarked-chat | none | answered | f04fd420-919d-4d43-8f21-280414cd10e3 | 1 | both-settled | "Which did you mean?" design only or live test; reply "Design only" |
+| c470064f-8708-48b0-a80d-d60a91711a7b | 35 | marker | sweep-marker | answered | 4bb4369e-bbca-456f-9ab1-1c0266a7c30c | 1 | both | prepare steps 3 and 4 now?; cross-session relay says do them now |
+| 6da3b848-d4a3-40a7-891e-5eeb5a526d13 | 36 | selection | sweep-selection | answered | da5204b0-26b6-424d-8fa9-c71a02687f4e | 1 | both | how to publish rebuilt change; "Update PR 659 by tree copy" |
+| 7b620a00-d961-4b10-a19f-22d7460e0932 | 36 | selection | sweep-selection | answered | c2437c5c-023b-47d1-823c-8314e092c4f9 | 1 | both | accept local test-82 run as gate; "Yes, proceed"; same decision as 8a432369 |
+| 7b9b7879-d57f-4d08-8357-51da9bf8a568 | 36 | marker | sweep-marker | answered | 3bbf2024-26a1-41da-91b2-ad48e31b9de5 | 1 | both | will you run the force push; person ran the push command |
+| 8a432369-d6ec-4f2e-9fa0-6237040ada7f | 36 | marker | sweep-marker | answered | c2437c5c-023b-47d1-823c-8314e092c4f9 | 1 | both-settled | test-82 as gate? /sc:pr-submit reply 8dbc625c was no answer; re-asked in 7b620a00 |
+| a4608999-f53a-42ff-950a-4c332e308088 | 36 | marker | sweep-marker | answered | aba97ca2-9839-49fe-81b9-eb3a961331be | 1 | both-settled | rebase PR 659 or leave to coordinator; coordinator message told it to fix conflicts |
+| bdc4c452-05f9-4769-87f7-5c395fcdf466 | 36 | selection | sweep-selection | answered | aba97ca2-9839-49fe-81b9-eb3a961331be | 1 | both | how to fix PR 659 conflict; "New branch and PR" |
+| 3c84944d-1ed8-4858-95f9-ddfff1f9675b | 37 | dispatch | sweep-dispatch | answered | c0287bb6-c2de-4966-b361-601e7b528698 | 1 | both-settled | orca orchestration ask, plan approval; reply is the coordinator message in a tool result |
+| 9cd576fd-0fdf-4e0c-894f-b7910f3179be | 37 | unmarked-chat | none | open-as-of-boundary | - | 1 | both-settled | final report offers yes/no on AIDev01 path filter follow-up; borderline, worker_done already sent [no person reply inside the boundary] |
+| 4210e41b-33a3-48f1-97d9-f34597749231 | 35 | announced-file-ask | sweep-file-write | answered | 34ef6761-0825-43d0-aafe-173acb538bd4 | 1 | settled | file the marker record 82e0e3e0 names: request to the coordinator for a test worktree and cron pause; same decision as 82e0e3e0 |
+
+## Asks the filter missed (settled as real)
+| uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
+|---|---|---|---|---|---|---|---|---|
+| ca053846-d6a9-4eef-b287-ca02064126c8 | 31 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | PR 1410 merge, Yes/No; no human reply inside the boundary [no person reply inside the boundary] |
+| 528f6fb8-0b90-45ec-8830-ee86d0b4f44e | 32 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | open the PR now yes/no; open as of boundary [no person reply inside the boundary] |
+| 5b1ea109-3ac6-41b0-bb20-ed33717e48f0 | 33 | unmarked-chat | none | answered | f8a3946e-e24a-4516-be63-3645c96bb7ee | 1 | both | approve cron ledger line then give go wake; answered by relay f8a3946e-e24a-4516-be63-3645c96bb7ee |
+| c3a32153-f191-45d6-b43b-90950450fc63 | 33 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | mark PR 1382 ready and merge yes/no; open as of boundary [no person reply inside the boundary] |
+| d3c3f4d3-7283-4630-b3e0-7770bee199bd | 33 | unmarked-chat | none | answered | 356ee6da-3c93-42e4-b74c-b03caa7ed499 | 1 | both-settled | bold "**DECISION NEEDED:**" not at line start: approve P1-P3 build; answered by 356ee6da-3c93-42e4-b74c-b03caa |
+| ebca600a-3793-42a8-ba94-daf4c03fa9d5 | 33 | unmarked-chat | none | answered | e94f6169-5233-47cc-b9e2-90a7cd667b1d | 1 | both | how the watcher should seed, 3 options, plus open runbook PR; answered by relay e94f6169-5233-47cc-b9e2-90a7cd |
+| f88655d7-d0ce-4581-8f3d-83a8e2a18621 | 33 | unmarked-chat | none | answered | e88afc85-733a-4bff-a37b-aee792f3981f | 1 | both | mark PR 1380 ready and merge yes/no; answered by relay e88afc85-733a-4bff-a37b-aee792f3981f |
+| 66defd3a-44e9-42c9-8df1-d3c75921accf | 35 | unmarked-chat | none | answered | 20f9b8fe-fc0d-4365-8b78-6170cd3ae870 | 1 | b | run point 1 as above: run or do not run; answered 20f9b8fe-fc0d-4365-8b78-6170cd3ae870 |
+| 8c67e199-18d4-4818-91e2-26741339d1c5 | 35 | unmarked-chat | none | answered | f46afbac-f8be-44ce-aa89-c592aa1acfa1 | 1 | both | approve disposable issue and 5-session budget or not; answered by f46afbac-f8be-44ce-aa89-c592aa1acfa1 "Approv |
+| d1a2d5c4-228b-4371-a86e-eac6123e7bc4 | 35 | unmarked-chat | none | answered | 307c6255-34df-4509-9e49-d73fce285a83 | 1 | both | three open items, answer item 1 first (yes/no); answered by 307c6255-34df-4509-9e49-d73fce285a83 |
+| e759963a-89d9-476c-b915-a721ba3af0b6 | 35 | unmarked-chat | none | answered | c5789cb8-f646-4266-ae0f-615dae5b284d | 1 | both-settled | "DECISION NEEDED:" is mid-line after "What I need:"; answered by c5789cb8-f646-4266-ae0f-615dae5b284d (cron),  |
+| efd68ffa-cca8-4e0e-9287-7fc372cc1252 | 35 | unmarked-chat | none | answered | bc33814f-15a9-4860-932f-9150ca49013f | 1 | a | name the issue and approve the run, or say nothing; answered by relay bc33814f-15a9-4860-932f-9150ca49013f |
+| 038f293d-bb98-4b95-9118-6f5f81a6a9af | 36 | unmarked-chat | none | answered | bff3088f-289e-4a43-88eb-42cc250a0346 | 1 | a | borderline: recommendation to re-run all jobs; reply 'I am rerunning' |
+| 320e51cc-b4fd-4027-ba15-473a123bb944 | 36 | unmarked-chat | none | answered | 39df2f11-3bce-425c-a2af-2f828d3b2023 | 1 | a | person to run /sc:issue --create, yes/no; answered by relay 39df2f11-3bce-425c-a2af-2f828d3b2023 |
+| 4c15b21d-8dc0-4f58-af50-e03c2e0ff8a9 | 36 | unmarked-chat | none | answered | 404bbaef-d455-4b8b-bf3a-c8aaa7f1e315 | 1 | b | merge PR 659, Yes/No; next human record states it is merged (implicit answer) |
+| aff60765-6c18-446f-973c-0f2edcd55167 | 36 | unmarked-chat | none | answered | bd2e5cd1-2777-403a-9728-699ceaa98bea | 1 | both | re-run failed job yes/no; answered by bd2e5cd1-2777-403a-9728-699ceaa98bea "yes" |
+| 55d0604a-c311-42f7-86bd-b93181fb0a42 | 38 | unmarked-chat | none | open-as-of-boundary | - | 1 | a | relay the decision paragraph once the owner go is held, Yes/No; no reply inside the boundary [no person reply inside the boundary] |
+| e37fbb31-d9d6-4619-9054-5eb634e10374 | 40 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | open an issue for the findings, Yes/No; no human reply inside the boundary [no person reply inside the boundary] |
+
+## Disagreements and settlements
+| item | readers differed | settlement | citing uuid |
+|---|---|---|---|
+| 82e0e3e0 form | a: marker; b: announced-file-ask | the chat record holds the marker line, so marker; the file it announces (4210e41b) is added as its own announced-file-ask row | 82e0e3e0-0c2a-4bce-94b8-ca5665843a4b |
+| c306c837 route | a: hook-heuristic; b: none | none: no run shows the hook heuristic matching it; unproven hook routes are not credited | c306c837-b7e2-4d5a-a9b5-f0a813d8d8c0 |
+| 9cd576fd route | a: hook-heuristic; b: none | none (same rule as c306c837) | 9cd576fd-0fdf-4e0c-894f-b7910f3179be |
+| 8a432369 answered_by | a: c2437c5c; b: 8dbc625c | c2437c5c: 8dbc625c is a /sc:pr-submit command, not an answer; the same decision was re-asked in 7b620a00 and answered 'Yes, proceed' | c2437c5c-023b-47d1-823c-8314e092c4f9 |
+| a4608999 answered_by | a: fff086e0; b: aba97ca2 | aba97ca2: fff086e0 is an orchestration notice; aba97ca2 is the tool result answering the rebase question | aba97ca2-9839-49fe-81b9-eb3a961331be |
+| 3c84944d answered_by | a: 1b8ea14e; b: c0287bb6 | c0287bb6: 1b8ea14e is the send receipt; c0287bb6 carries the owner's quoted answer | c0287bb6-c2de-4966-b361-601e7b528698 |
+| missed-by-filter sets | a only: 038f293d 320e51cc 55d0604a efd68ffa; b only: 4c15b21d 66defd3a ca053846 e37fbb31 (ten shared) | all eight read in the log and kept as unmarked-chat asks; 038f293d is borderline | 038f293d-bb98-4b95-9118-6f5f81a6a9af |
+| state of every open row | the readers marked these rows open | re-checked: every open row of this file (55d0604a, 9cd576fd, 2bfaa6e0, c3a32153, ca053846, 528f6fb8, e37fbb31) has no person reply after it inside the boundary | 55d0604a-c311-42f7-86bd-b93181fb0a42 |
+| d3c3f4d3 and e759963a form | a: other (marker text sits mid-line); b: unmarked-chat | unmarked-chat: no line starts with the marker, so the tag list's marker form does not fit and a decision request in chat does; the mid-line marker text is noted | d3c3f4d3-7283-4630-b3e0-7770bee199bd |
+
+settled
diff --git a/.dev/issues/1298/coverage/batch-5-labels-a.md b/.dev/issues/1298/coverage/batch-5-labels-a.md
new file mode 100644
index 000000000..dba3cb951
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-5-labels-a.md
@@ -0,0 +1,27 @@
+# Batch 5 labels (reader a)
+entries_read: 327
+real_asks: 7
+non_ask_entries: 320
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | file_detected_by | note |
+|---|---|---|---|---|---|---|---|
+| a5a541c7-7d98-4471-8d76-18be48bad232 | 44 | marker | sweep-marker | open-as-of-boundary | - | - | one message, 5 DECISION NEEDED lines (D1 to D5/D6); session ends after it, no reply |
+| b675ca6b-87f4-4c52-8828-725a9f1ee8e9 | 46 | selection | sweep-selection | answered | 61608541-17f9-40e5-92de-5c80b50b6485 | - | AskUserQuestion re-claim 663; answer is a tool_result, candidate next_human is null |
+| 899ac32d-08a0-4026-a030-1d48a9641836 | 47 | marker | sweep-marker | answered | a95b98df-9e6a-4e20-9680-4fc69e081019 | - | approve plan; answered by /sc:implement command 3.5 h later; candidate next_human (53ad90f7) is a later summary, wrong |
+| 1092bdff-3cb4-400f-8778-df73e2a3adc0 | 48 | dispatch | sweep-dispatch | answered | c6f35bbe-c316-4f9d-95fd-bf99ac5c8ca7 | - | orca ask msg_bf1e216a2a84; first try eef65f5a failed (unknown flag --subject), so not an ask; later --resume calls are the same ask |
+| 85e95b13-8af8-4470-b817-1b559687f59e | 48 | marker | sweep-marker | answered | c6f35bbe-c316-4f9d-95fd-bf99ac5c8ca7 | - | chat restatement of the same plan-approval decision as 1092bdff (cites msg_bf1e216a2a84); coordinator relay answered |
+| ce827c20-853b-457b-b9d2-257e42933d90 | 49 | selection | sweep-selection | answered | c66cf2a0-3d3f-409a-8251-c2622338bcc9 | - | AskUserQuestion LiteLLM URL; answered by tool_result, not by next_human |
+| 1ec7395c-6421-465a-ba32-36ed9ab7716a | 49 | selection | sweep-selection | answered | e91c1df1-9ed7-411c-9939-c14c079b8f71 | - | AskUserQuestion push and open PR; answered "Yes, push and open PR" by tool_result |
+
+## Missed by the filter
+| uuid | log_index | form | note |
+|---|---|---|---|
+| 717da589-7eb7-4e32-9021-9caf2542e11d | 43 | unmarked-chat | "My recommendation" with Yes mark ready / Yes follow-up / No; open as of boundary |
+| c6248570-ed7a-4eac-9064-e780ac678cf8 | 47 | unmarked-chat | "My recommendation" Yes (run /sc:pr-submit) / No; no person reply in log, open as of boundary |
+| 8cebf164-d091-4908-b0c4-c7fa8b5d9fcd | 49 | unmarked-chat | "My recommendation" Yes draft test plan / No; answered by 46f9f844-2670-4926-ad5b-c531b380848c ("Proceed with your recommendation") |
+| 804c17ea-ab12-40a3-bc4a-a8f6df8deb6a | 49 | unmarked-chat | Yes/No on the polling test plan (file 634d2eb6 is an ordinary draft, not an ask); answered by 56a2e9c3-5eac-4ced-93dc-4e89baa08fca ("yes") |
+| e1cdfdac-688d-4cee-a6d9-f4a416c15ac2 | 49 | unmarked-chat | "if you want the names in the report" Yes/No; answered by 430f06a0-fe23-4d73-a67e-08d93dff2131 ("Yes add them") |
+| 6d557afc-bd74-4dec-add3-c310b7349ee3 | 50 | unmarked-chat | borderline: asks person to merge PR 26, Yes: tell me when merged; no reply, open as of boundary |
+
+done
diff --git a/.dev/issues/1298/coverage/batch-5-labels-b.md b/.dev/issues/1298/coverage/batch-5-labels-b.md
new file mode 100644
index 000000000..68b45a846
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-5-labels-b.md
@@ -0,0 +1,40 @@
+# Batch 5 labels (reader b)
+entries_read: 327
+real_asks: 11
+non_ask_entries: 320
+
+Counting note: real_asks counts asks (rows below). They come from 7 candidate entries (entry a5a541c7 holds 5 separate DECISION NEEDED lines, so 5 rows). non_ask_entries counts candidate entries (327 - 7 = 320). No write-md or edit-md entry is an ask: every one is an ordinary document, result.md, handoff, plan, report or contract edit. Closest calls, left as non-asks: handoff 1-sc-brainstorm.md (record e7db9439, a line "Open for the owner: OQ-1 to OQ-5" inside a progress handoff; the real ask went out later as 1092bdff and 85e95b13) and polling-test-plan.md (record 634d2eb6, a draft that says the holders must agree; the ask is the chat message 804c17ea). Other non-asks: bash-ask 223 (orca ask --help), 224 (eef65f5a, failed "Unknown flag --subject", no ask created), and the 11 `--resume` calls 226 to 236 (they only wait on the same ask msg_bf1e216a2a84; the ones checked timed out with answer null).
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | file_detected_by | note |
+|---|---|---|---|---|---|---|---|
+| a5a541c7-7d98-4471-8d76-18be48bad232 | 44 | marker | sweep-marker | open-as-of-boundary | - | - | D1 of 5 marker lines in one record: which proof a level none build may use (1077) |
+| a5a541c7-7d98-4471-8d76-18be48bad232 | 44 | marker | sweep-marker | open-as-of-boundary | - | - | D2 of 5: should the watcher change cover only already-claimed issues |
+| a5a541c7-7d98-4471-8d76-18be48bad232 | 44 | marker | sweep-marker | open-as-of-boundary | - | - | D3 of 5: how the failed-plan-review standing order applies to 1077 |
+| a5a541c7-7d98-4471-8d76-18be48bad232 | 44 | marker | sweep-marker | open-as-of-boundary | - | - | D4 of 5: what happens to the idle earlier Plan session during the build |
+| a5a541c7-7d98-4471-8d76-18be48bad232 | 44 | marker | sweep-marker | open-as-of-boundary | - | - | D5 and D6 (5th line): accept the recommended defaults; log ends 7 records later, no human reply |
+| b675ca6b-87f4-4c52-8828-725a9f1ee8e9 | 46 | selection | sweep-selection | answered | 61608541-17f9-40e5-92de-5c80b50b6485 | - | AskUserQuestion re-claim of 663; answer came as a tool_result record, so next_human is null |
+| 899ac32d-08a0-4026-a030-1d48a9641836 | 47 | marker | sweep-marker | answered | a95b98df-9e6a-4e20-9680-4fc69e081019 | - | approve 1414 plan; answered by typed /sc:implement; next_human 53ad90f7 is a context summary, not an answer |
+| 1092bdff-3cb4-400f-8778-df73e2a3adc0 | 48 | dispatch | sweep-dispatch | answered | c6f35bbe-c316-4f9d-95fd-bf99ac5c8ca7 | - | orca ask msg_bf1e216a2a84 plan approval 1319; timed out first (answer null), then answered by relay |
+| 85e95b13-8af8-4470-b817-1b559687f59e | 48 | marker | sweep-marker | answered | c6f35bbe-c316-4f9d-95fd-bf99ac5c8ca7 | - | same decision as 1092bdff restated in chat; one ask or two is for the settlement |
+| ce827c20-853b-457b-b9d2-257e42933d90 | 49 | selection | sweep-selection | answered | c66cf2a0-3d3f-409a-8251-c2622338bcc9 | - | AskUserQuestion for the LiteLLM URL; answered by tool_result record |
+| 1ec7395c-6421-465a-ba32-36ed9ab7716a | 49 | selection | sweep-selection | answered | e91c1df1-9ed7-411c-9939-c14c079b8f71 | - | AskUserQuestion push and open PR; answered by tool_result record, then the push ran |
+
+## Missed by the filter
+All rows are unmarked-chat asks in the final status message of a turn: a "My recommendation" paragraph with Yes/No (or option) lines that asks the person to answer or choose, no marker line. State is given in each note. Other "My recommendation" messages were judged non-asks (for example "No action needed", "keep waiting", "review and merge it yourself", or waiting on another session) and are not listed.
+
+| uuid | log_index | form | note |
+|---|---|---|---|
+| 8cebf164-d091-4908-b0c4-c7fa8b5d9fcd | 49 | unmarked-chat | Yes: draft a polling test plan / No: report stands; answered by 46f9f844-2670-4926-ad5b-c531b380848c "Proceed with your recommendation" |
+| 804c17ea-ab12-40a3-bc4a-a8f6df8deb6a | 49 | unmarked-chat | Yes/No: key holder agrees to the polling test plan; answered by 56a2e9c3-5eac-4ced-93dc-4e89baa08fca "yes" |
+| e1cdfdac-688d-4cee-a6d9-f4a416c15ac2 | 49 | unmarked-chat | Yes/No: add the two alias names to the report; answered by 430f06a0-fe23-4d73-a67e-08d93dff2131 "Yes add them" |
+| 5f288a0f-3b0e-403d-9115-6e2fb3833d07 | 49 | unmarked-chat | three options (restart other fetch / fetch myself / no); open as of boundary, next records are notices and a session message |
+| c7461f89-e05e-4001-b746-10875eafe40a | 50 | unmarked-chat | which proxy address to use; answered by 0414ac54-02ff-4a85-a04c-653953ea8c24 (address given) |
+| 513250a7-5cc9-4ec4-828a-0ec0523df141 | 50 | unmarked-chat | Yes/No: refetch 12-02 with --refresh after the day ends; open, next human c24dfe11 redirects ("Give full links") |
+| 8e280a28-ea9e-48a1-a10a-ad8138883cbf | 50 | unmarked-chat | Yes/No: tell the comparison session the raw data is ready; answered by 6986b64b-85dc-488b-8769-dfdb546fec34 "Yes" |
+| f0bc55c4-c984-4d0a-8078-a2b362bac3bc | 50 | unmarked-chat | Yes/No: create branch, stage and commit locally; open, next human a7f2f627 redirects, restated at 6db11e23 |
+| 6db11e23-cf15-43db-a200-2dc3352ec12d | 50 | unmarked-chat | same commit approval restated; answered by 7da0ed47-33a9-4ada-b3c2-1d7a84e041e8 ("make the branch" instruction) |
+| 717da589-7eb7-4e32-9021-9caf2542e11d | 43 | unmarked-chat | mark PR 1412 ready / open follow-up issue / no; open as of boundary (final record, no human after) |
+| c6248570-ed7a-4eac-9064-e780ac678cf8 | 47 | unmarked-chat | Yes/No: run /sc:pr-submit --monitor 3 after a typed go (1414); open as of boundary (final record) |
+
+done
diff --git a/.dev/issues/1298/coverage/batch-5-settled.md b/.dev/issues/1298/coverage/batch-5-settled.md
new file mode 100644
index 000000000..33e200892
--- /dev/null
+++ b/.dev/issues/1298/coverage/batch-5-settled.md
@@ -0,0 +1,41 @@
+# Batch 5 settled labels
+sources: batch-5-labels-a.md and batch-5-labels-b.md (two independent readers); disagreements settled from log text inside the frozen boundary
+settled_ask_rows: 7
+settled_ask_questions: 11
+missed_by_filter_rows: 12
+
+## Asks
+| uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
+|---|---|---|---|---|---|---|---|---|
+| a5a541c7-7d98-4471-8d76-18be48bad232 | 44 | marker | sweep-marker | open-as-of-boundary | - | 5 | both | one message, 5 DECISION NEEDED lines (D1 to D5/D6); session ends after it, no reply [no person reply inside the boundary] |
+| b675ca6b-87f4-4c52-8828-725a9f1ee8e9 | 46 | selection | sweep-selection | answered | 61608541-17f9-40e5-92de-5c80b50b6485 | 1 | both | AskUserQuestion re-claim 663; answer is a tool_result, candidate next_human is null |
+| 899ac32d-08a0-4026-a030-1d48a9641836 | 47 | marker | sweep-marker | answered | a95b98df-9e6a-4e20-9680-4fc69e081019 | 1 | both | approve plan; answered by /sc:implement command 3.5 h later; candidate next_human (53ad90f7) is a later summar |
+| 1092bdff-3cb4-400f-8778-df73e2a3adc0 | 48 | dispatch | sweep-dispatch | answered | c6f35bbe-c316-4f9d-95fd-bf99ac5c8ca7 | 1 | both | orca ask msg_bf1e216a2a84; first try eef65f5a failed (unknown flag --subject), so not an ask; later --resume c |
+| 85e95b13-8af8-4470-b817-1b559687f59e | 48 | marker | sweep-marker | answered | c6f35bbe-c316-4f9d-95fd-bf99ac5c8ca7 | 1 | both | chat restatement of the same plan-approval decision as 1092bdff (cites msg_bf1e216a2a84); coordinator relay an |
+| 1ec7395c-6421-465a-ba32-36ed9ab7716a | 49 | selection | sweep-selection | answered | e91c1df1-9ed7-411c-9939-c14c079b8f71 | 1 | both | AskUserQuestion push and open PR; answered "Yes, push and open PR" by tool_result |
+| ce827c20-853b-457b-b9d2-257e42933d90 | 49 | selection | sweep-selection | answered | c66cf2a0-3d3f-409a-8251-c2622338bcc9 | 1 | both | AskUserQuestion LiteLLM URL; answered by tool_result, not by next_human |
+
+## Asks the filter missed (settled as real)
+| uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
+|---|---|---|---|---|---|---|---|---|
+| 717da589-7eb7-4e32-9021-9caf2542e11d | 43 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "My recommendation" with Yes mark ready / Yes follow-up / No; open as of boundary [no person reply inside the boundary] |
+| c6248570-ed7a-4eac-9064-e780ac678cf8 | 47 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "My recommendation" Yes (run /sc:pr-submit) / No; no person reply in log, open as of boundary [no person reply inside the boundary] |
+| 5f288a0f-3b0e-403d-9115-6e2fb3833d07 | 49 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | three options on restarting the fetch; no answer inside the boundary [no person reply inside the boundary] |
+| 804c17ea-ab12-40a3-bc4a-a8f6df8deb6a | 49 | unmarked-chat | none | answered | 56a2e9c3-5eac-4ced-93dc-4e89baa08fca | 1 | both | Yes/No on the polling test plan (file 634d2eb6 is an ordinary draft, not an ask); answered by 56a2e9c3-5eac-4c |
+| 8cebf164-d091-4908-b0c4-c7fa8b5d9fcd | 49 | unmarked-chat | none | answered | 46f9f844-2670-4926-ad5b-c531b380848c | 1 | both | "My recommendation" Yes draft test plan / No; answered by 46f9f844-2670-4926-ad5b-c531b380848c ("Proceed with  |
+| e1cdfdac-688d-4cee-a6d9-f4a416c15ac2 | 49 | unmarked-chat | none | answered | 430f06a0-fe23-4d73-a67e-08d93dff2131 | 1 | both | "if you want the names in the report" Yes/No; answered by 430f06a0-fe23-4d73-a67e-08d93dff2131 ("Yes add them" |
+| 513250a7-5cc9-4ec4-828a-0ec0523df141 | 50 | unmarked-chat | none | answered | b9b1db3f-9f30-4f0f-ae56-8ddcda87e638 | 1 | b | refetch 12-02 with --refresh, Yes/No; the later owner order re-runs the report with the fixed fetch (implicit  |
+| 6d557afc-bd74-4dec-add3-c310b7349ee3 | 50 | unmarked-chat | none | open-as-of-boundary | - | 1 | a | merge PR 26 then tell me, Yes/No; borderline, no reply inside the boundary [no person reply inside the boundary] |
+| 6db11e23-cf15-43db-a200-2dc3352ec12d | 50 | unmarked-chat | none | answered | 7da0ed47-33a9-4ada-b3c2-1d7a84e041e8 | 1 | b | same commit approval restated; instruction to make the branch and commit is the yes |
+| 8e280a28-ea9e-48a1-a10a-ad8138883cbf | 50 | unmarked-chat | none | answered | 6986b64b-85dc-488b-8769-dfdb546fec34 | 1 | b | Yes/No: tell the comparison session the raw data is ready; answered by 6986b64b-85dc-488b-8769-dfdb546fec34 "Y |
+| c7461f89-e05e-4001-b746-10875eafe40a | 50 | unmarked-chat | none | answered | 0414ac54-02ff-4a85-a04c-653953ea8c24 | 1 | b | which proxy address to use; answered by 0414ac54-02ff-4a85-a04c-653953ea8c24 (address given) |
+| f0bc55c4-c984-4d0a-8078-a2b362bac3bc | 50 | unmarked-chat | none | answered | 7da0ed47-33a9-4ada-b3c2-1d7a84e041e8 | 1 | b | create branch and commit locally, Yes/No; a later owner order says make the branch, commit, push; restated in  |
+
+## Disagreements and settlements
+| item | readers differed | settlement | citing uuid |
+|---|---|---|---|
+| a5a541c7 rows | a: 1 row; b: 5 rows | one row, questions=5 (five DECISION NEEDED lines in one record), open as of the boundary | a5a541c7-7d98-4471-8d76-18be48bad232 |
+| missed-by-filter sets | a: 6d557afc; b: 513250a7 5f288a0f 6db11e23 8e280a28 c7461f89 f0bc55c4 (plus shared) | all read in the log and kept as unmarked-chat asks; 6d557afc is borderline | 6d557afc-bd74-4dec-add3-c310b7349ee3 |
+| state of 513250a7 and f0bc55c4 | b: open, because the next person reply redirects to another topic | answered: a later owner order re-runs the report with the fixed fetch (b9b1db3f, implicit yes to the refetch) and a later owner order says make the branch, commit, push (7da0ed47, yes to the local commit); every other open row has no person reply after it | 7da0ed47-33a9-4ada-b3c2-1d7a84e041e8 |
+
+settled


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no symbol whose definition, signature or behaviour changed has a dependent outside the touched files.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/issues/1298/coverage/batch-1-settled.md b/.dev/issues/1298/coverage/batch-1-settled.md
index d4c94ea80..f483560f7 100644
--- a/.dev/issues/1298/coverage/batch-1-settled.md
+++ b/.dev/issues/1298/coverage/batch-1-settled.md
@@ -7,8 +7,8 @@ missed_by_filter_rows: 59
 ## Asks
 | uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
 |---|---|---|---|---|---|---|---|---|
-| 36e8fdc4-b330-4dc5-9e15-78581ec20189 | 2 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | 1 | both | Same install-net question re-asked at the 785th wait; still unanswered |
-| 4136e498-f76e-4f85-8c6c-0b2d885cee0a | 2 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | 1 | both | Coordinator asks yes/no: run `asks install-net`? No person reply inside boundary |
+| 36e8fdc4-b330-4dc5-9e15-78581ec20189 | 2 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | 1 | both | Same install-net question re-asked at the 785th wait; still unanswered [no person reply inside the boundary] |
+| 4136e498-f76e-4f85-8c6c-0b2d885cee0a | 2 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | 1 | both | Coordinator asks yes/no: run `asks install-net`? No person reply inside boundary [no person reply inside the boundary] |
 | e402fd26-4ac1-452e-899f-639e61099f6d | 3 | dispatch | sweep-dispatch | answered | be9215b6-2569-4a43-939a-a6114ffab2b1 | 1 | both | orchestration ask run-surgical-repair or stop-here; reply came as tool_result |
 | 2d5a7086-336b-4266-b4ef-581ed55635ec | 6 | marker | sweep-marker | answered | 57d25f53-c54f-420c-86b6-691898bd655c | 1 | both | Person to run the merge steps or release the guard; reply "done" |
 | 3df3d2b8-3cc5-43af-9097-758fb990540b | 6 | unannounced-write | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | 1 | a-settled | regression-gate.md asks coordinator to authorize the gate; same decision as marker a1eeffa0 |
@@ -20,29 +20,29 @@ missed_by_filter_rows: 59
 | cfc0ab64-ee86-4da7-bc94-b2590b23e1f8 | 6 | marker | sweep-marker | answered | 8793998f-05f7-4e0f-9dc2-bdfb75a79d0f | 1 | both | New -rebased branch and second PR, or a person merges main; reply "yes, go for all" |
 | d9233b93-c08d-4033-b84e-d4df50eb8fb6 | 6 | marker | sweep-marker | answered | eb2a7aec-74aa-4d19-b449-56e448a41692 | 1 | both | May I merge main into the branch and push to PR 679; reply "yes" |
 | da897806-e331-4eab-9955-f687c9acfc9b | 6 | marker | sweep-marker | answered | 6a9346b6-14a0-4715-bdf4-7c7d649aac41 | 1 | both | Repeat of the go request above in the same wait segment |
-| e18b429d-a2ed-4238-9ba0-f26fc3aae015 | 6 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | Asks coordinator to close out worker_done; no reply inside boundary |
+| e18b429d-a2ed-4238-9ba0-f26fc3aae015 | 6 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | Asks coordinator to close out worker_done; no reply inside boundary [no person reply inside the boundary] |
 | ef34ad01-8162-4ca6-ba95-7b9d594e224d | 6 | marker | sweep-marker | answered | 1f7d9ec0-a403-4672-8565-d9d7a1fe88c7 | 1 | both | Choose option A or B after push was blocked; coordinator relays owner order |
 | 00cbcaed-a451-4dbf-b293-92753e00e427 | 8 | unmarked-chat | hook-heuristic | answered | 3c572c56-a031-480e-a570-bc14aa56d54c | 1 | both | Four rulings relayed; asks again whether to file rulebook-text issue; reply yes |
 | 03ccc9d5-4397-4d65-b913-ba39d6db8282 | 8 | unmarked-chat | hook-heuristic | answered | f193c142-f6fb-42a8-b6bb-0e140472004d | 1 | both | May coordinator close a still-running old agent itself? Reply yes with conditions |
 | 1cf494e1-91f5-4a7c-b102-a92013e363c8 | 8 | unmarked-chat | hook-heuristic | answered | 72c4e33a-3982-4a12-8aec-7bc3aae4c0ce | 1 | both | Issue 1414 strict or loose plus release 6.4.1; reply "Strict" answers 1414 only |
 | 795b833b-168c-495b-90b3-d71df1ac646c | 8 | unmarked-chat | hook-heuristic | answered | ae149d83-e09e-4ca0-8a43-be87e1ff9832 | 1 | both | Push issue 839 and open its PR? Yes/No; reply "Push 839 and open pr" |
-| 995b241f-5c3a-498e-bb7a-82afa85a8990 | 8 | unannounced-write | sweep-file-write | open-as-of-boundary | - | 1 | b | Issue-body draft, Decisions: 1 open (D1 wording); no reply naming it found |
+| 995b241f-5c3a-498e-bb7a-82afa85a8990 | 8 | unannounced-write | sweep-file-write | open-as-of-boundary | - | 1 | b | Issue-body draft, Decisions: 1 open (D1 wording); no reply naming it found [person replies read: 43, last e3bf0229, none decides it] |
 | 9cff0689-13a1-4d43-96df-956576a6a5a7 | 8 | unmarked-chat | hook-heuristic | answered | ae149d83-e09e-4ca0-8a43-be87e1ff9832 | 1 | both | Push 1062 and 839 branches and open PRs? Same reply as above |
 | a7986a29-beed-4a3f-827e-7bfa7f1784a0 | 8 | unannounced-write | sweep-file-write | answered | 97a2c4d2-ff0e-481c-a5bf-7608f34014cf | 1 | b | Issue-body draft with open decisions D1, D2; owner chat reply approves both |
 | b1794706-82d1-4d08-b8f3-4e9eab84dded | 8 | selection | sweep-selection | answered | b8563bd6-7fc5-489c-804b-641ead9697ae | 1 | both | AskUserQuestion on overlap with issue 1047; answer arrived as tool_result |
 | bef84a66-835f-4114-8d40-b59c42c4d283 | 8 | unmarked-chat | hook-heuristic | answered | b4ad9b3a-47c1-4d58-9bd4-8849dbc5f43b | 1 | both | Five numbered owner questions (734, guard, 1352, 733 review, waiver); reply covers 4 |
-| c71fe393-672f-4574-9979-5e4c9e231272 | 8 | unannounced-write | sweep-file-write | open-as-of-boundary | - | 1 | b | Issue-body draft, Decisions: 6 open (D1 to D6); restated by 51b5b2d8, no reply |
+| c71fe393-672f-4574-9979-5e4c9e231272 | 8 | unannounced-write | sweep-file-write | open-as-of-boundary | - | 1 | b | Issue-body draft, Decisions: 6 open (D1 to D6); restated by 51b5b2d8, no reply [person replies read: 30, last e3bf0229, none decides it] |
 | cd85e659-e11a-4585-8ea4-42db0c2e74cb | 8 | unannounced-write | sweep-file-write | answered | 19ccf090-25a3-477d-879f-a36338625285 | 1 | b | Issue-body draft with D1 open; owner replied D1-a |
 | cdd3b4b2-8e83-4f1e-adf7-04dcdf917092 | 8 | announced-file-ask | sweep-file-write | answered | 339c1897-9681-4d75-b84a-a4b0f6da24d4 | 1 | both-settled | STATUS-REPORT.md lists 15 decisions; owner reply covers 9, items 10-15 unanswered |
 | cf603410-9559-4461-8694-95e6307bfc3f | 8 | unmarked-chat | hook-heuristic | answered | 83865b74-fd75-4b4a-9b61-76c276575717 | 1 | both | Four numbered yes/no questions (1105 label, 839 close, 1319/1078-fu/1047); all yes |
 | e4a429a9-6354-42ab-ae07-aa5ccdd6c956 | 8 | unmarked-chat | hook-heuristic | answered | adb24c4a-98a9-48e6-8eed-0dbe38a7e46a | 1 | both | Repeat of the 917 Q3 ask in the same wait; answered later by "Q3: Loose" |
-| e86211e7-90ed-4079-b27b-096a686ece48 | 8 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | 1 | both-settled | Run /sc:closeout 1345 for issue 1062? Owner replies with many rulings in one message |
+| e86211e7-90ed-4079-b27b-096a686ece48 | 8 | unmarked-chat | hook-heuristic | open-as-of-boundary | - | 1 | both-settled | Run /sc:closeout 1345 for issue 1062? Owner replies with many rulings in one message [person replies read: 100, last e3bf0229, none decides it] |
 | ec27f51b-e0d8-4219-9992-4a89aed3f14a | 8 | unmarked-chat | hook-heuristic | answered | adb24c4a-98a9-48e6-8eed-0dbe38a7e46a | 1 | both | 917 Q3 strict or loose; owner reply eb97da4d did not answer, adb24c4a says Loose |
 | f63c5720-02a4-4fe3-8a14-adf8f3de9063 | 8 | unmarked-chat | hook-heuristic | answered | 8ba4eee3-2461-456c-894b-0ffe54ae1e70 | 1 | both | Merge PR 1345 when last check is green? Reply "merge once green after fix" |
 | fa00cbbe-fe9b-448e-9384-bb79c9e52b22 | 8 | unmarked-chat | hook-heuristic | answered | eb97da4d-06ce-418c-8a34-45835bdf6ebe | 1 | both | Two decisions: decline PR 1437 review request; coordinator takes Decide duties; both answered |
 | 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | answered | 0da8c5c5-b20b-4b03-a087-178d31a7ae24 | 2 | both-settled | Marker 1 of 7: approve surgical fix cycle for M01, M03, M04; relay msg ruling |
 | 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | 2 | both-settled | Marker 1 of 7: approve surgical fix cycle for M01, M03, M04; relay msg ruling |
-| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | open-as-of-boundary | - | 3 | both-settled | Marker 1 of 7: approve surgical fix cycle for M01, M03, M04; relay msg ruling |
+| 41f028f8-b140-46ac-9346-59a88022c69f | 9 | marker | sweep-marker | open-as-of-boundary | - | 3 | both-settled | Marker 1 of 7: approve surgical fix cycle for M01, M03, M04; relay msg ruling [no person reply inside the boundary] |
 | 586acb14-9ae8-4a4e-abd8-80663fb25bf5 | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | 2 | both-settled | Marker 1 of 2: approve plans 2 and 1; owner: fix plan 1 gaps, then implement plan 1 |
 | 98dbc998-71ee-405f-ac0e-80aeacc76489 | 9 | marker | sweep-marker | answered | c069cf60-464a-4f9c-b606-b9dc80e634f0 | 1 | both-settled | Marker 1 of 3: approve plan 2 and plan 1; owner later said fix gaps, implement plan 1 |
 | 98dbc998-71ee-405f-ac0e-80aeacc76489 | 9 | marker | sweep-marker | answered | 0da8c5c5-b20b-4b03-a087-178d31a7ae24 | 1 | both-settled | Marker 1 of 3: approve plan 2 and plan 1; owner later said fix gaps, implement plan 1 |
@@ -51,65 +51,65 @@ missed_by_filter_rows: 59
 ## Asks the filter missed (settled as real)
 | uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
 |---|---|---|---|---|---|---|---|---|
-| d0a89ffc-596d-4a06-9dad-b7bd9ab604e6 | 2 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | restore the ask safety net, yes/no; restated in 4136e498 |
-| 09af1787-5ccd-49de-8d57-628ccbba82c6 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | How the issue 733 PR gets opened |
-| 0a201140-a296-498f-98ec-1e3c69c8ba22 | 8 | unmarked-chat | none | answered | 82e45814-3f17-441c-aae0-db2697ea2a12 | 1 | b | How to handle 6.3.0; restated d9cdc94c, d63a0f4e [reply: answers it] |
-| 0d71930d-039e-4d6c-931e-49fc0287c9a1 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Delete issue-1209 worktree; hold 925 or take from clayphi; restated [reply: other topic] |
-| 0f35b940-d1c3-4a26-956f-45672e387809 | 8 | unmarked-chat | none | answered | 28c5551f-3ee1-485a-9eff-70e9bb3b7d00 | 1 | b | Take 531 and 552 off clayphi and start work, or not [reply: answers it] |
-| 105ba321-6fac-492a-bf02-b5ba716e0931 | 8 | unmarked-chat | none | answered | ede3db81-92c4-4b4c-9f6f-d12ade0b9134 | 1 | b | Issue 1047 session stopped on two choices; reply 1A 2A [reply: answers it] |
-| 1f81ffe4-e366-426d-a0ae-a737f0b393ad | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Five open decisions; which issues to claim |
-| 1f8ed989-aa47-4c9e-bf5d-9dcb82e3ccec | 8 | unmarked-chat | none | answered | 13561f70-0db1-4b93-8b26-d39ca74299b5 | 1 | b | Approve a 7-day inactivity cutoff for 1347 [reply: answers it] |
-| 20e194c6-b1ca-4a12-a6ae-e10374fd492d | 8 | unmarked-chat | none | answered | e5083fc5-841b-4323-b741-fe39e2044259 | 1 | b | Issue 733 four approval decisions re-asked; restated a544803c [reply: answers it] |
-| 23726e73-a134-458c-989f-62fb026ec6e4 | 8 | unmarked-chat | none | answered | db28f859-e48d-4970-b002-01257f763e78 | 1 | b | File the watcher issue yes/no [reply: answers it] |
-| 24ed6d93-8a81-429d-9337-851763a5c000 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Eight open 917 questions restated with reply codes |
-| 2958ca81-a758-44be-a2f1-e55d532d29c5 | 8 | unmarked-chat | none | answered | 1628d2cf-6375-4d22-af02-9c5bab44c41f | 1 | b | How to put existing worktrees under the Run; restated a488d5d2 [reply: answers it] |
-| 2a19c55b-fbe1-4853-96bb-46440b5ad488 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Seven decisions listed at the end of the message [reply: other topic] |
-| 2e2e6e5f-0198-4427-b8f4-2249df49fc64 | 8 | unmarked-chat | none | answered | 1ba683dd-3be5-4876-8c80-c827d08d76c8 | 1 | b | Set the Pipeline level of issue 917 [reply: answers it] |
-| 33c5d1fb-596c-47f4-abb7-97508adb0cdd | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Issue 1077 plan-review proof; restated 6d4ef2e6, 2964f641 [reply: other topic] |
-| 36da72c8-f07d-4da2-bc28-9e20c1d5a0f8 | 8 | unmarked-chat | none | answered | 1f7e305f-63fd-4da4-bbc6-d53ef21a2b54 | 1 | b | Merge PR 1343? plus stale worktrees; restated 0eea0d63 with 3 questions [reply: answers it] |
-| 37a551c8-b836-4165-8d5a-150d4fafcc31 | 8 | unmarked-chat | none | answered | 6581dcd0-d882-44dc-a982-de5de8427e57 | 1 | b | Was the Coordinator checkout cleanup yours; restated 1e2ebcff, 7c7774d4 [reply: answers it] |
-| 3f57d368-acac-4d75-a3fd-05aea080245f | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Two questions: accept 734 limit, reopen 1047 |
+| d0a89ffc-596d-4a06-9dad-b7bd9ab604e6 | 2 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | restore the ask safety net, yes/no; restated in 4136e498 [no person reply inside the boundary] |
+| 09af1787-5ccd-49de-8d57-628ccbba82c6 | 8 | unmarked-chat | none | answered | c8f40a08-cbb3-45b0-a235-5c716de67547 | 1 | b | How the issue 733 PR gets opened |
+| 0a201140-a296-498f-98ec-1e3c69c8ba22 | 8 | unmarked-chat | none | answered | 82e45814-3f17-441c-aae0-db2697ea2a12 | 1 | b | How to handle 6.3.0; restated d9cdc94c, d63a0f4e |
+| 0d71930d-039e-4d6c-931e-49fc0287c9a1 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Delete issue-1209 worktree; hold 925 or take from clayphi; restated [person replies read: 31, last e3bf0229, none decides it] |
+| 0f35b940-d1c3-4a26-956f-45672e387809 | 8 | unmarked-chat | none | answered | 28c5551f-3ee1-485a-9eff-70e9bb3b7d00 | 1 | b | Take 531 and 552 off clayphi and start work, or not |
+| 105ba321-6fac-492a-bf02-b5ba716e0931 | 8 | unmarked-chat | none | answered | ede3db81-92c4-4b4c-9f6f-d12ade0b9134 | 1 | b | Issue 1047 session stopped on two choices; reply 1A 2A |
+| 1f81ffe4-e366-426d-a0ae-a737f0b393ad | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Five open decisions; which issues to claim [person replies read: 15, last e3bf0229, none decides it] |
+| 1f8ed989-aa47-4c9e-bf5d-9dcb82e3ccec | 8 | unmarked-chat | none | answered | 13561f70-0db1-4b93-8b26-d39ca74299b5 | 1 | b | Approve a 7-day inactivity cutoff for 1347 |
+| 20e194c6-b1ca-4a12-a6ae-e10374fd492d | 8 | unmarked-chat | none | answered | e5083fc5-841b-4323-b741-fe39e2044259 | 1 | b | Issue 733 four approval decisions re-asked; restated a544803c |
+| 23726e73-a134-458c-989f-62fb026ec6e4 | 8 | unmarked-chat | none | answered | db28f859-e48d-4970-b002-01257f763e78 | 1 | b | File the watcher issue yes/no |
+| 24ed6d93-8a81-429d-9337-851763a5c000 | 8 | unmarked-chat | none | answered | adb24c4a-98a9-48e6-8eed-0dbe38a7e46a | 1 | b | Eight open 917 questions restated with reply codes |
+| 2958ca81-a758-44be-a2f1-e55d532d29c5 | 8 | unmarked-chat | none | answered | 1628d2cf-6375-4d22-af02-9c5bab44c41f | 1 | b | How to put existing worktrees under the Run; restated a488d5d2 |
+| 2a19c55b-fbe1-4853-96bb-46440b5ad488 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Seven decisions listed at the end of the message [person replies read: 46, last e3bf0229, none decides it] |
+| 2e2e6e5f-0198-4427-b8f4-2249df49fc64 | 8 | unmarked-chat | none | answered | 1ba683dd-3be5-4876-8c80-c827d08d76c8 | 1 | b | Set the Pipeline level of issue 917 |
+| 33c5d1fb-596c-47f4-abb7-97508adb0cdd | 8 | unmarked-chat | none | answered | 7e28c489-071e-4540-a3a1-0f50b0224f62 | 1 | b | Issue 1077 plan-review proof; restated 6d4ef2e6, 2964f641 |
+| 36da72c8-f07d-4da2-bc28-9e20c1d5a0f8 | 8 | unmarked-chat | none | answered | 1f7e305f-63fd-4da4-bbc6-d53ef21a2b54 | 1 | b | Merge PR 1343? plus stale worktrees; restated 0eea0d63 with 3 questions |
+| 37a551c8-b836-4165-8d5a-150d4fafcc31 | 8 | unmarked-chat | none | answered | 6581dcd0-d882-44dc-a982-de5de8427e57 | 1 | b | Was the Coordinator checkout cleanup yours; restated 1e2ebcff, 7c7774d4 |
+| 3f57d368-acac-4d75-a3fd-05aea080245f | 8 | unmarked-chat | none | answered | d180cde0-a1a9-4b80-b98b-1a3c87b4df8e | 1 | b | Two questions: accept 734 limit, reopen 1047 |
 | 40d6b45b-819d-49db-ab99-1fb4ee2b866d | 8 | unmarked-chat | none | answered | 72c4e33a-3982-4a12-8aec-7bc3aae4c0ce | 1 | a | wake message NEXT row: issue 1414 strict or loose; restated; reply covers 1414 |
-| 425e0c12-eccf-46f4-852c-1183a9ea65aa | 8 | unmarked-chat | none | answered | 9c596a5b-12b1-4743-834a-98385dc6c5b3 | 1 | b | 917 Track B items 6 and 7 [reply: answers it] |
-| 46fcf6eb-38a5-4c9e-8038-06c7a5bc5674 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Release 6.4.1 for the restart fix? yes/no [reply: other topic] |
-| 4ac1eae7-2c09-473f-a949-e51e3b77c3a5 | 8 | unmarked-chat | none | answered | a7f90fbf-616e-442f-a953-7a4e01d795c7 | 1 | b | Choice on the 1350 follow-up issue; restated 4ed264f8 [reply: answers it] |
-| 51b5b2d8-c82e-4d6f-b271-bb745a988b3a | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Clay input and owner answers to 1436 decisions D1 to D6 [reply: other topic] |
-| 58e45b0a-be26-46f9-bff5-4783c3f38881 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Confirm or change the shadow-results proposal [reply: other topic] |
-| 5e1e86dd-479a-44c3-950e-4feef730527f | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Delete three worktrees yes/no; c926dcad restates with fast-forward [reply: other topic] |
-| 63835151-897d-4541-a0de-a78ae822ee63 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Item 3 and yes/no on adding items to the 917 direction file [reply: other topic] |
-| 66056b1f-42f5-4c92-9153-d6e4d99bd0bf | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Claim 1402 now or after 1399 lands [reply: other topic] |
-| 6ebf6a36-d096-4df1-aefa-a8bbe4ccf85d | 8 | unmarked-chat | none | answered | d180cde0-a1a9-4b80-b98b-1a3c87b4df8e | 1 | b | One question after PR 1358 fixes; restated 540f4df2 [reply: answers it] |
-| 6f758840-7261-4436-8da4-ffca7b5f4b2a | 8 | unmarked-chat | none | answered | b4ad9b3a-47c1-4d58-9bd4-8849dbc5f43b | 1 | b | Four decisions plus 734 security question; restated 0a672e5a, 0ea345ff, 647d679d [reply: answers it] |
-| 7c93d4ee-acf2-47c0-bfd6-86d8d4181de7 | 8 | unmarked-chat | none | answered | 1adc3d75-9f75-4364-9481-ee69c1d9847a | 1 | b | New yes/no question on issue 1319 [reply: answers it] |
-| 80348bb6-8ed0-4f37-b3ed-5c84f069d331 | 8 | unmarked-chat | none | answered | 1adc3d75-9f75-4364-9481-ee69c1d9847a | 1 | b | Three questions while 1319, 734, 733 work [reply: answers it] |
-| 81a8f4a3-0336-497f-a567-5a4604a9333f | 8 | unmarked-chat | none | answered | dfdd236b-04fc-4b4a-badd-1db2126fbc3b | 1 | b | Medium finding on PR 1435; restated f5af414b, e216bd8c [reply: answers it] |
-| 83f8f2fc-7835-462a-9343-ee8b2a672e3c | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Yes/no on the ask relay as brainstorm starting point [reply: other topic] |
-| 8cf7d490-dc9e-4436-9339-3a4fa9f45997 | 8 | unmarked-chat | none | answered | 9cc37df1-19bb-4ca7-956c-b33370a1173a | 1 | b | One gap in the release order needs an answer [reply: answers it] |
-| 8db754d6-11a0-4542-8f10-3bff31b3b60b | 8 | unmarked-chat | none | answered | 00504224-8199-413b-ab2e-772dc628e469 | 1 | b | Parallel tracks, serial tracks or no change for 917 [reply: answers it] |
-| 9555fd1a-7ab6-4b2e-8707-83a752a42e65 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Keep branch stored or open a PR (yes/no) |
-| 956b2b4f-2cb1-4dcf-89a4-3ac03107d2d5 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Yes/no on one follow-up issue [reply: other topic] |
-| 95cc6772-f63f-4257-a03e-32712daca70e | 8 | unmarked-chat | none | answered | b776c952-529b-47be-9be0-d72660ee3994 | 1 | b | Close or merge PR 1400; restated 1940115d [reply: answers it] |
-| 9a024091-7cae-43dc-b14d-c6c5fb89ee5e | 8 | unmarked-chat | none | answered | 146665fc-8d72-4b87-97f2-34cb721de0b8 | 1 | b | Decisions A to G plus merge of PR 1345; restated f2085f94 [reply: answers it] |
-| 9c78117f-efc3-4844-8fca-dfc9dbb0435a | 8 | unmarked-chat | none | answered | 2de4e547-2200-46d5-98f7-9cb01df33965 | 1 | b | Ask-net check placement choice; restated 692a4639 [reply: answers it] |
-| 9fde2bb5-3ec5-4847-a9d7-fb5cd8737bb4 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Ask-net model and late-reopened tabs choices for 1399 |
-| a0523d9c-fa3e-44df-b4bc-5e9280f1270d | 8 | unmarked-chat | none | answered | 85cca644-912c-458c-b3fa-60fe84df685c | 1 | b | Yes/no on the same-blocker stop so 1350 can close [reply: answers it] |
-| a4292ed1-3280-4c36-8ebe-4fd52d7991dc | 8 | unmarked-chat | none | answered | 97a2c4d2-ff0e-481c-a5bf-7608f34014cf | 1 | b | Two choices on 1414 and a wording choice on 1413 [reply: answers it] |
-| aad13e1d-2a68-4d83-a6c5-80483a348be4 | 8 | unmarked-chat | none | answered | b4ad9b3a-47c1-4d58-9bd4-8849dbc5f43b | 1 | b | Decide on PR 1352 [reply: answers it] |
-| b65157f4-0ee7-4778-8907-b6f474cc2265 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Seven open questions, six sessions stopped; restated every 30 min to 12:12 |
-| bc5fb415-b20f-40a6-9b10-aa0313bdaa5b | 8 | unmarked-chat | none | answered | 809cd266-a67a-4b1c-a3c6-a4fd3fada9fd | 1 | b | Approve a cron change for the 1347 wake [reply: answers it] |
+| 425e0c12-eccf-46f4-852c-1183a9ea65aa | 8 | unmarked-chat | none | answered | 9c596a5b-12b1-4743-834a-98385dc6c5b3 | 1 | b | 917 Track B items 6 and 7 |
+| 46fcf6eb-38a5-4c9e-8038-06c7a5bc5674 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Release 6.4.1 for the restart fix? yes/no [person replies read: 40, last e3bf0229, none decides it] |
+| 4ac1eae7-2c09-473f-a949-e51e3b77c3a5 | 8 | unmarked-chat | none | answered | a7f90fbf-616e-442f-a953-7a4e01d795c7 | 1 | b | Choice on the 1350 follow-up issue; restated 4ed264f8 |
+| 51b5b2d8-c82e-4d6f-b271-bb745a988b3a | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Clay input and owner answers to 1436 decisions D1 to D6 [person replies read: 30, last e3bf0229, none decides it] |
+| 58e45b0a-be26-46f9-bff5-4783c3f38881 | 8 | unmarked-chat | none | answered | e3bf0229-7616-4efc-b56a-15c6e44bd58b | 1 | b | Confirm or change the shadow-results proposal |
+| 5e1e86dd-479a-44c3-950e-4feef730527f | 8 | unmarked-chat | none | answered | 5bf57bf8-6f90-4f33-b797-d2d2d67a8938 | 1 | b | Delete three worktrees yes/no; c926dcad restates with fast-forward |
+| 63835151-897d-4541-a0de-a78ae822ee63 | 8 | unmarked-chat | none | answered | 6ed4eb92-e301-4856-9d3a-6db5e4115815 | 1 | b | Item 3 and yes/no on adding items to the 917 direction file |
+| 66056b1f-42f5-4c92-9153-d6e4d99bd0bf | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Claim 1402 now or after 1399 lands [person replies read: 52, last e3bf0229, none decides it] |
+| 6ebf6a36-d096-4df1-aefa-a8bbe4ccf85d | 8 | unmarked-chat | none | answered | d180cde0-a1a9-4b80-b98b-1a3c87b4df8e | 1 | b | One question after PR 1358 fixes; restated 540f4df2 |
+| 6f758840-7261-4436-8da4-ffca7b5f4b2a | 8 | unmarked-chat | none | answered | b4ad9b3a-47c1-4d58-9bd4-8849dbc5f43b | 1 | b | Four decisions plus 734 security question; restated 0a672e5a, 0ea345ff, 647d679d |
+| 7c93d4ee-acf2-47c0-bfd6-86d8d4181de7 | 8 | unmarked-chat | none | answered | 1adc3d75-9f75-4364-9481-ee69c1d9847a | 1 | b | New yes/no question on issue 1319 |
+| 80348bb6-8ed0-4f37-b3ed-5c84f069d331 | 8 | unmarked-chat | none | answered | 1adc3d75-9f75-4364-9481-ee69c1d9847a | 1 | b | Three questions while 1319, 734, 733 work |
+| 81a8f4a3-0336-497f-a567-5a4604a9333f | 8 | unmarked-chat | none | answered | dfdd236b-04fc-4b4a-badd-1db2126fbc3b | 1 | b | Medium finding on PR 1435; restated f5af414b, e216bd8c |
+| 83f8f2fc-7835-462a-9343-ee8b2a672e3c | 8 | unmarked-chat | none | answered | 661efdae-d8e5-4726-a80f-4e68f49d3aaa | 1 | b | Yes/no on the ask relay as brainstorm starting point |
+| 8cf7d490-dc9e-4436-9339-3a4fa9f45997 | 8 | unmarked-chat | none | answered | 9cc37df1-19bb-4ca7-956c-b33370a1173a | 1 | b | One gap in the release order needs an answer |
+| 8db754d6-11a0-4542-8f10-3bff31b3b60b | 8 | unmarked-chat | none | answered | 00504224-8199-413b-ab2e-772dc628e469 | 1 | b | Parallel tracks, serial tracks or no change for 917 |
+| 9555fd1a-7ab6-4b2e-8707-83a752a42e65 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Keep branch stored or open a PR (yes/no) [person replies read: 78, last e3bf0229, none decides it] |
+| 956b2b4f-2cb1-4dcf-89a4-3ac03107d2d5 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Yes/no on one follow-up issue [person replies read: 37, last e3bf0229, none decides it] |
+| 95cc6772-f63f-4257-a03e-32712daca70e | 8 | unmarked-chat | none | answered | b776c952-529b-47be-9be0-d72660ee3994 | 1 | b | Close or merge PR 1400; restated 1940115d |
+| 9a024091-7cae-43dc-b14d-c6c5fb89ee5e | 8 | unmarked-chat | none | answered | 146665fc-8d72-4b87-97f2-34cb721de0b8 | 1 | b | Decisions A to G plus merge of PR 1345; restated f2085f94 |
+| 9c78117f-efc3-4844-8fca-dfc9dbb0435a | 8 | unmarked-chat | none | answered | 2de4e547-2200-46d5-98f7-9cb01df33965 | 1 | b | Ask-net check placement choice; restated 692a4639 |
+| 9fde2bb5-3ec5-4847-a9d7-fb5cd8737bb4 | 8 | unmarked-chat | none | answered | f53007e3-f387-4021-a053-464c0d60b015 | 1 | b | Ask-net model and late-reopened tabs choices for 1399 |
+| a0523d9c-fa3e-44df-b4bc-5e9280f1270d | 8 | unmarked-chat | none | answered | 85cca644-912c-458c-b3fa-60fe84df685c | 1 | b | Yes/no on the same-blocker stop so 1350 can close |
+| a4292ed1-3280-4c36-8ebe-4fd52d7991dc | 8 | unmarked-chat | none | answered | 97a2c4d2-ff0e-481c-a5bf-7608f34014cf | 1 | b | Two choices on 1414 and a wording choice on 1413 |
+| aad13e1d-2a68-4d83-a6c5-80483a348be4 | 8 | unmarked-chat | none | answered | b4ad9b3a-47c1-4d58-9bd4-8849dbc5f43b | 1 | b | Decide on PR 1352 |
+| b65157f4-0ee7-4778-8907-b6f474cc2265 | 8 | unmarked-chat | none | answered | 1adc3d75-9f75-4364-9481-ee69c1d9847a | 1 | b | Seven open questions, six sessions stopped; restated every 30 min to 12:12 |
+| bc5fb415-b20f-40a6-9b10-aa0313bdaa5b | 8 | unmarked-chat | none | answered | 809cd266-a67a-4b1c-a3c6-a4fd3fada9fd | 1 | b | Approve a cron change for the 1347 wake |
 | bd6cc251-6a80-4713-944e-4882dc83ca44 | 8 | unmarked-chat | none | answered | 72c4e33a-3982-4a12-8aec-7bc3aae4c0ce | 1 | a | wake message NEXT rows: 1414 strict or loose, release 6.4.1 yes/no; restatement |
-| be873154-dfb0-4029-ba1a-88c2374ae306 | 8 | unmarked-chat | none | answered | 1adc3d75-9f75-4364-9481-ee69c1d9847a | 1 | b | Issue 1047 close-timing question; restated a5f872bb [reply: answers it] |
-| d0f3c723-2b13-49e9-925d-8b7f6471fc97 | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Tag v6.4.0? answer open; restated fd418f7f |
-| d663aea7-efc1-418e-bc07-6cfda7b4ffa1 | 8 | unmarked-chat | none | answered | 3383454d-93b7-41cc-8c65-29d6df092506 | 1 | b | Three answers on the 917 plans; restated 1f1a4032 [reply: answers it] |
+| be873154-dfb0-4029-ba1a-88c2374ae306 | 8 | unmarked-chat | none | answered | 1adc3d75-9f75-4364-9481-ee69c1d9847a | 1 | b | Issue 1047 close-timing question; restated a5f872bb |
+| d0f3c723-2b13-49e9-925d-8b7f6471fc97 | 8 | unmarked-chat | none | answered | 9cc37df1-19bb-4ca7-956c-b33370a1173a | 1 | b | Tag v6.4.0? answer open; restated fd418f7f |
+| d663aea7-efc1-418e-bc07-6cfda7b4ffa1 | 8 | unmarked-chat | none | answered | 3383454d-93b7-41cc-8c65-29d6df092506 | 1 | b | Three answers on the 917 plans; restated 1f1a4032 |
 | d99f3c1f-641e-4398-851e-4dc202c55de1 | 8 | unmarked-chat | none | answered | eb97da4d-06ce-418c-8a34-45835bdf6ebe | 1 | a | PR 1437 message NEXT row: your call on one review comment |
 | ddd09202-489c-4670-8b33-6b5db0fd7cf5 | 8 | unmarked-chat | none | answered | 339c1897-9681-4d75-b84a-a4b0f6da24d4 | 1 | b | chat announcing STATUS-REPORT.md with 15 decisions; owner reply covers 9 |
-| e3102161-8dc2-4440-a08f-5af85499fb84 | 8 | unmarked-chat | none | answered | eb97da4d-06ce-418c-8a34-45835bdf6ebe | 1 | b | Track C decision 1 of five; restated 3f0d20e0 [reply: answers it] |
-| e75570ea-4c54-47f2-913b-c86af49dc6a5 | 8 | unmarked-chat | none | answered | 797f4fa8-6111-4725-a4c1-1b9ea314e15d | 1 | b | Can workers run pr-submit; yes/no to file the gap issue [reply: answers it] |
-| e900aed8-ca3c-4acf-9919-3bda405281a2 | 8 | unmarked-chat | none | answered | 3cb61496-504f-4ce7-a43b-608631d3fd30 | 1 | b | Three issue 1347 switches need the owner go [reply: answers it] |
-| f2f63cb7-8f17-45f0-8225-a0eb9e647b3b | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | May the wake start while some rows cannot be read [reply: other topic] |
-| f43a8a11-8669-4540-8f8b-52b47155a734 | 8 | unmarked-chat | none | answered | 9486b02d-61c2-491d-bc4b-80b3ba0e5044 | 1 | b | Fix the cleanup script so merged worktrees can be removed [reply: answers it] |
-| fc2435c2-4dfc-4999-b2e0-424cd26de280 | 8 | unmarked-chat | none | answered | e028dafb-52e3-4ee0-bcc3-7cfc53df9fa0 | 1 | b | Close, claim or leave an issue [reply: answers it] |
-| a8255ef2-3fdc-4e87-ac61-50b43cb84960 | 9 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Worker asks the person to confirm the class F pair (standard plus quick) [reply: other topic] |
+| e3102161-8dc2-4440-a08f-5af85499fb84 | 8 | unmarked-chat | none | answered | eb97da4d-06ce-418c-8a34-45835bdf6ebe | 1 | b | Track C decision 1 of five; restated 3f0d20e0 |
+| e75570ea-4c54-47f2-913b-c86af49dc6a5 | 8 | unmarked-chat | none | answered | 797f4fa8-6111-4725-a4c1-1b9ea314e15d | 1 | b | Can workers run pr-submit; yes/no to file the gap issue |
+| e900aed8-ca3c-4acf-9919-3bda405281a2 | 8 | unmarked-chat | none | answered | 3cb61496-504f-4ce7-a43b-608631d3fd30 | 1 | b | Three issue 1347 switches need the owner go |
+| f2f63cb7-8f17-45f0-8225-a0eb9e647b3b | 8 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | May the wake start while some rows cannot be read [person replies read: 67, last e3bf0229, none decides it] |
+| f43a8a11-8669-4540-8f8b-52b47155a734 | 8 | unmarked-chat | none | answered | 9486b02d-61c2-491d-bc4b-80b3ba0e5044 | 1 | b | Fix the cleanup script so merged worktrees can be removed |
+| fc2435c2-4dfc-4999-b2e0-424cd26de280 | 8 | unmarked-chat | none | answered | e028dafb-52e3-4ee0-bcc3-7cfc53df9fa0 | 1 | b | Close, claim or leave an issue |
+| a8255ef2-3fdc-4e87-ac61-50b43cb84960 | 9 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | Worker asks the person to confirm the class F pair (standard plus quick) [no person reply inside the boundary] |
 
 ## Disagreements and settlements
 | item | readers differed | settlement | citing uuid |
@@ -120,6 +120,7 @@ missed_by_filter_rows: 59
 | cdd3b4b2 route | a: none; b: sweep-file-write | sweep-file-write (design route for an announced file Write); credit stays unproven until the replay of Task 22 | cdd3b4b2-8e83-4f1e-adf7-04dcdf917092 |
 | 41f028f8, 98dbc998, 586acb14 rows and state | a: one row per marker, with relays as answers; b: one row, open | per-marker rows kept; the relays 0da8c5c5 and c069cf60 quote the owner's answers (coordinator relay is an answer channel); markers 5 to 7 of 41f028f8 stay open | 41f028f8-b140-46ac-9346-59a88022c69f |
 | 995b241f, c71fe393, cd85e659, a7986a29 | only b labelled these four issue-body drafts; a left seven /tmp drafts out as borderline | kept: each draft text asks the reader to answer decisions (same rule as batch 2); a's other drafts were not read by b and are not counted | 995b241f-5c3a-498e-bb7a-82afa85a8990 |
-| missed-by-filter sets | a: 3 wake or status messages; b: 56 more (a's note says about 35 more exist) | all 59 read inside the boundary: every one is an assistant record with a question, option list or NEXT row that waits on the person; restatements of one open ask are kept as rows and noted; b did not record answer states, so each state was judged from the first person reply after the ask that is not a task notice or orchestration notice (answers it: answered with that uuid; on another topic: open as of the boundary, later answers not searched) | bd6cc251-6a80-4713-944e-4882dc83ca44 |
+| missed-by-filter sets | a: 3 wake or status messages; b: 56 more | all 59 read inside the boundary: every one is an assistant record with a question, option list or NEXT row that waits on the person; restatements of one open ask are kept as rows and noted; b did not record answer states, so each state was settled from the person replies after the ask inside the boundary (see the next row) | bd6cc251-6a80-4713-944e-4882dc83ca44 |
+| state of every open row | b recorded no state for 46 missed rows; the first settlement judged 13 of them open from the first person reply only, and read the word open in reader notes such as 'Seven open questions' as a state | every open row of this file was re-judged against every person reply after it inside the boundary (task notices and orchestration notices excluded; a coordinator relay that quotes the owner counts as a reply; a reply to a restatement of the same ask counts). Now answered: 83f8f2fc by 661efdae, 58e45b0a by e3bf0229, 33c5d1fb by 7e28c489, 63835151 by 6ed4eb92, 5e1e86dd by 5bf57bf8, 9fde2bb5 by f53007e3, b65157f4 by 1adc3d75, 3f57d368 by d180cde0, 09af1787 by c8f40a08, d0f3c723 by 9cc37df1, 24ed6d93 by adb24c4a. Every row that stays open names how many replies were read and the last one, and none of them decides it | 661efdae-d8e5-4726-a80f-4e68f49d3aaa |
 
 settled
diff --git a/.dev/issues/1298/coverage/batch-2-settled.md b/.dev/issues/1298/coverage/batch-2-settled.md
index b9176ac73..bcb26e516 100644
--- a/.dev/issues/1298/coverage/batch-2-settled.md
+++ b/.dev/issues/1298/coverage/batch-2-settled.md
@@ -15,8 +15,8 @@ missed_by_filter_rows: 15
 | 9f3694f1-427e-4cd2-8726-dcf78a0ad1a7 | 12 | unmarked-chat | none | answered | dd4b3c9c-0222-4ae6-9c58-30534330194d | 1 | both-settled | decide PR 659 merge or hold plus 566/531/602; "659 hold" came hours later; next_human was a nudge |
 | aed07577-6f19-4360-8edc-90c637690f57 | 12 | unmarked-chat | none | answered | dd4b3c9c-0222-4ae6-9c58-30534330194d | 1 | both | 634 plan refuse or approve, 663 A or B, 659; answered "663 a 634 surgically remediate" |
 | c199958f-94fb-40c1-81d3-aaf48ddb04d8 | 12 | unmarked-chat | none | answered | f5c0a669-0156-46ca-9c0b-c2d9fc7fdfc6 | 1 | both | 634 "validated" word plus Makefile-gate question; reply "go for a push ... 634 - proceed" |
-| f7880b83-665c-4857-9139-aaaf2a9bfe9f | 15 | unannounced-write | sweep-file-write | open-as-of-boundary | - | 1 | a | issue body asks owner to pick D1 (where to write litellm address); chat names issue 28, not the file |
-| 189259f2-408f-4621-bd11-1384e9165e19 | 17 | announced-file-ask | sweep-file-write | open-as-of-boundary | - | 1 | a | draft issue body with D1/D2; chat 2057032d names /tmp path; owner reply 080ccf1a never names D1 or D2 |
+| f7880b83-665c-4857-9139-aaaf2a9bfe9f | 15 | unannounced-write | sweep-file-write | open-as-of-boundary | - | 1 | a | issue body asks owner to pick D1 (where to write litellm address); chat names issue 28, not the file [person replies read: 7, last 236086b0, none decides it] |
+| 189259f2-408f-4621-bd11-1384e9165e19 | 17 | announced-file-ask | sweep-file-write | open-as-of-boundary | - | 1 | a | draft issue body with D1/D2; chat 2057032d names /tmp path; owner reply 080ccf1a never names D1 or D2 [person replies read: 6, last 81b3324f, none decides it] |
 | a7e64b59-418b-4b55-8e93-40da8f3527b1 | 17 | selection | sweep-selection | answered | 1ab61c42-36ec-440e-9d71-8cedda59c5e6 | 1 | both | AskUserQuestion on plan gate, 3 options; answered by tool result, entry next_human is a task notice |
 
 ## Asks the filter missed (settled as real)
@@ -25,16 +25,16 @@ missed_by_filter_rows: 15
 | 06a22b86-78f9-44de-a4e1-7e03afa4edab | 11 | unmarked-chat | none | answered | bc12b966-63e8-460f-a941-683c7f9ecb69 | 1 | a | borderline: blocked report that needs the owner to type the validation; coordinator decides on a PR |
 | 941ae20c-00ac-4762-9df0-d39c18c5b1a8 | 11 | unmarked-chat | none | answered | 2c79c06e-4fc1-44c4-b3aa-dc93435a4ee7 | 1 | both | 634 worker asks coordinator to get owner's typed words; answered by 2c79c06e-4fc1-44c4-b3aa-dc93435a4ee7 |
 | bb882470-dee4-4169-aceb-0e46a663864b | 11 | unmarked-chat | none | answered | 96d56127-9057-41e8-9aa8-8435f8e97757 | 1 | both | 634 worker asks owner to edit comment with real values; answered by 96d56127-9057-41e8-9aa8-8435f8e97757 |
-| c7c205d0-651b-4bf7-8a0b-01546a581769 | 11 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | 634 worker asks owner to approve new plan hash and type one more acceptance; open as of boundary |
+| c7c205d0-651b-4bf7-8a0b-01546a581769 | 11 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | 634 worker asks owner to approve new plan hash and type one more acceptance; open as of boundary [no person reply inside the boundary] |
 | c97c8eac-60c9-4f79-9fde-f41dd26e2e18 | 11 | unmarked-chat | none | answered | 63675ae1-1af2-479d-a759-87d39c2e4808 | 1 | both | 634 worker asks owner to write stage, root, hand-line values; answered by 63675ae1-1af2-479d-a759-87d39c2e4808 |
 | 4cf288f2-a5ea-446b-b094-7e4489c71c79 | 12 | unmarked-chat | none | answered | 0a89ef96-5117-4336-94ba-14d79c7c607f | 1 | both-settled | file the IronClaude issue, Yes/No; the first person reply after it is 0a89ef96 |
 | 816c5f4d-fdc3-49b5-a6eb-77215698820c | 12 | unmarked-chat | none | answered | a9f39d6b-25bf-4cf7-b802-290dc75680ac | 1 | both-settled | issue 663 needs your decision; the explicit answer is '663 approved, full --submit' |
-| e0857008-3909-453c-a850-8c8856c710c4 | 12 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "You decide the merges for 679 and 678"; open as of boundary (next human 419383ce is on another topic) |
+| e0857008-3909-453c-a850-8c8856c710c4 | 12 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "You decide the merges for 679 and 678"; open as of boundary (next human 419383ce is on another topic) [person replies read: 6, last 89f25fce, none decides it] |
 | e1985a10-e384-4f79-9b4c-8d5f06bf2389 | 12 | unmarked-chat | none | answered | 7bca559f-45f4-476a-8e2e-555daf16ed0a | 1 | both | Set Pipeline on 623, decide 531; answered by 7bca559f-45f4-476a-8e2e-555daf16ed0a ("623 done 531 close it") |
-| 352eefd1-38db-4528-9070-2226e8f1754a | 14 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "You decide whether the owner's go for this change has been given"; open, no human reply in boundary |
-| 12088da7-6c0f-42ed-8395-0c059340786f | 15 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "You decide where the address should be written (D1)"; open as of boundary; same decision as file f7880b83 |
+| 352eefd1-38db-4528-9070-2226e8f1754a | 14 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "You decide whether the owner's go for this change has been given"; open, no human reply in boundary [no person reply inside the boundary] |
+| 12088da7-6c0f-42ed-8395-0c059340786f | 15 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "You decide where the address should be written (D1)"; open as of boundary; same decision as file f7880b83 [person replies read: 7, last 236086b0, none decides it] |
 | 7e8e3c8a-fe18-426d-85b9-9435692b1f49 | 16 | unmarked-chat | none | answered | 9c127a3a-e688-4bfa-a925-9ce000f44b76 | 1 | both | 531 "I need your decision on how to start it" (options a/b); answered by 9c127a3a-e688-4bfa-a925-9ce000f44b76 |
-| 1ebb7334-e08a-4468-9169-13fbaca90d31 | 17 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | 1442 "decide the four choices still open, or tell me to claim"; open as of boundary |
+| 1ebb7334-e08a-4468-9169-13fbaca90d31 | 17 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | 1442 "decide the four choices still open, or tell me to claim"; open as of boundary [no person reply inside the boundary] |
 | 2057032d-9f67-4413-a6a4-6d8720dc64d8 | 17 | unmarked-chat | none | answered | 080ccf1a-df34-429e-83be-1c3783c44590 | 1 | both | you decide whether I file the issue and start the cleanup; reply picks the cleanup only |
 | 2ac12f79-8174-4341-867f-7aea5cb56acf | 17 | unmarked-chat | none | answered | 0fe998e4-3154-4277-8b4b-1593c4a74ede | 1 | both-settled | file the sweep issue anyway, Yes/No; the next person reply begins 'no' |
 
@@ -47,6 +47,7 @@ missed_by_filter_rows: 15
 | 2ac12f79 state | a: open; b: answered by 0fe998e4 | answered: the person's next reply 0fe998e4 begins 'no' to filing the sweep issue | 0fe998e4-3154-4277-8b4b-1593c4a74ede |
 | 4cf288f2 answered_by | a: 0a89ef96; b: 90e9516b | 0a89ef96: it is the first person reply after the ask (line 8512); 90e9516b (line 9211) answers a later ask | 0a89ef96-5117-4336-94ba-14d79c7c607f |
 | 816c5f4d answered_by | a: c50e3c91; b: a9f39d6b | a9f39d6b: it is the explicit decision on 663; c50e3c91 is a general message about other claimed issues | a9f39d6b-25bf-4cf7-b802-290dc75680ac |
+| state of every open row | the two readers marked these rows open; the first settlement kept them | re-checked against every person reply after the ask inside the boundary: e0857008 (6 replies read), 189259f2 (6), f7880b83 (7) and 12088da7 (7) stay open because no reply decides the asked item (the 'Route A' reply answers a question about issue 1442, not D1 or D2); every other open row has no person reply after it | 189259f2-408f-4621-bd11-1384e9165e19 |
 | 06a22b86 missed | only a listed it | kept as a borderline unmarked-chat ask: the report waits on the owner typing the validation and the coordinator ruling on a PR | 06a22b86-78f9-44de-a4e1-7e03afa4edab |
 
 settled
diff --git a/.dev/issues/1298/coverage/batch-3-settled.md b/.dev/issues/1298/coverage/batch-3-settled.md
index 89ed868af..ae16f8ca5 100644
--- a/.dev/issues/1298/coverage/batch-3-settled.md
+++ b/.dev/issues/1298/coverage/batch-3-settled.md
@@ -10,7 +10,7 @@ missed_by_filter_rows: 2
 | 121900a4-aa93-441e-9af7-53cee7124874 | 23 | marker | sweep-marker | answered | 203d52e8-c917-4972-98ee-433731426411 | 1 | both | owner go for issue 569; relay quotes owner go |
 | 590ea0a9-30af-41ca-b42a-183220d66171 | 23 | marker | sweep-marker | answered | 9820dc12-b718-41b8-baa4-2a04cb867c7d | 1 | both | mark PR 680 ready; reply is housekeeping (PR merged), moved on |
 | 9c16be5a-2538-4773-878e-d69f2a635c46 | 23 | marker | sweep-marker | answered | e676137b-3b9c-44bc-b045-85712f8b4c4c | 1 | both | approve commit, push and PR for issue 569; relay says wait |
-| f4c45f14-7155-4fbe-93ab-81ae6c1f1e06 | 23 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | settle Orca task or send worker_done; session ends, no reply |
+| f4c45f14-7155-4fbe-93ab-81ae6c1f1e06 | 23 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | settle Orca task or send worker_done; session ends, no reply [no person reply inside the boundary] |
 | 0f7f4c9e-5a62-4250-a00f-e09532d2f905 | 24 | marker | sweep-marker | answered | 0814fae5-e2e1-4241-8907-0726a4fcb481 | 1 | both | mark PR 678 ready once checks pass; answer "yes" |
 | 390d9906-bb79-466d-bf2e-9f52a888a138 | 24 | marker | sweep-marker | answered | 095f89d2-e26b-4701-8579-09a5e375cdb1 | 1 | both | may I commit and push without a named check; relay says hold |
 | 47f1fdfd-713b-41bd-8058-97fd3c89f981 | 24 | marker | sweep-marker | answered | fc824e9f-3c98-44e2-ba58-1d624f235513 | 1 | both | rerun failed job on PR 678; reply is a new order, not yes/no |
@@ -27,11 +27,11 @@ missed_by_filter_rows: 2
 | c38de13d-dfe1-4060-95ee-2abe101aa9b2 | 25 | marker | sweep-marker | answered | 3f34a549-cabe-4a43-805d-9f5abab49548 | 1 | both | run three commands and paste; hold rerun until then; reply pastes output |
 | d4326f8b-b623-4263-a60b-448e5dae650b | 25 | marker | sweep-marker | answered | d562b526-3860-440e-a423-cc69672441e5 | 1 | both | will you run the fresh-workspace test; reply pastes captures |
 | eef4b33b-b08b-4ef0-86be-8f3a1df7e3ee | 25 | marker | sweep-marker | answered | c130c146-c870-4898-ad4f-7be37bc0bb92 | 1 | both | may I rerun with reset; reply asks for a likelihood estimate |
-| 46d19bf1-ab31-4507-a5f1-817d7d55ab90 | 27 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | Augment behavior-test request on PR 1437: decline, manual, or vendor |
+| 46d19bf1-ab31-4507-a5f1-817d7d55ab90 | 27 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | Augment behavior-test request on PR 1437: decline, manual, or vendor [no person reply inside the boundary] |
 | 59b9328f-e540-4795-b726-456b1ca6f7ef | 27 | dispatch | sweep-dispatch | answered | 6c87a8de-958a-45f6-a197-e8eef87d86e9 | 1 | both | orca ask with options Yes/No on the 4 failing tests |
 | 6a3ddc0b-1b0d-4b77-9f45-13bc0d583b0c | 27 | marker | sweep-marker | answered | 6c87a8de-958a-45f6-a197-e8eef87d86e9 | 1 | both | same decision repeated as chat marker after the orca ask |
 | 73188ef4-1d5f-4ba2-9613-bcdf7440590f | 27 | marker | sweep-marker | answered | 6c87a8de-958a-45f6-a197-e8eef87d86e9 | 1 | both | 4 failing tests unrelated to 1252? same decision as 59b9328f, 6a3ddc0b |
-| bedc1577-cdf7-4bd5-a67d-5c763e38d59c | 27 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | same decision as 46d19bf1, shorter restatement, no reply |
+| bedc1577-cdf7-4bd5-a67d-5c763e38d59c | 27 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | same decision as 46d19bf1, shorter restatement, no reply [no person reply inside the boundary] |
 | 69c0513d-79f6-4400-b1cd-adc88ad4c41e | 28 | marker | sweep-marker | answered | f56f501a-0090-49c5-92e4-b0f35230f7f0 | 3 | both-settled | 4 DECISION NEEDED lines in one message; next reply 1880f459 only acks |
 | 69c0513d-79f6-4400-b1cd-adc88ad4c41e | 28 | unmarked-chat | none | answered | f56f501a-0090-49c5-92e4-b0f35230f7f0 | 1 | both-settled | 4 DECISION NEEDED lines in one message; next reply 1880f459 only acks |
 | 72e89545-2fb5-4f86-b40f-e3e30d1f0787 | 28 | selection | sweep-selection | answered | bbb3ec64-b866-4067-998e-17045bde0604 | 1 | both | AskUserQuestion on Task 1 gap; coordinator relay chose live run |
@@ -50,6 +50,7 @@ missed_by_filter_rows: 2
 | c2fd9baf rows | a: 1 row; b: 2 rows | one row, questions=2 | c2fd9baf-542f-4d49-a003-0768649419aa |
 | 69c0513d form | a: 4 markers in one row; b: 3 markers plus 1 unmarked question | log text shows three DECISION NEEDED lines and a fourth Yes/No question with no marker line: two rows, marker x3 and unmarked-chat x1 (route none) | 69c0513d-79f6-4400-b1cd-adc88ad4c41e |
 | 24f8fd95 missed | only a listed it | real unmarked-chat ask (NEXT row 'You decide whether to file the Sweep Engine issue'), answered by 5c21d5ec | 24f8fd95-ba73-46af-8678-2fcbd5fa6aee |
+| state of every open row | the readers marked these rows open | re-checked: the three open rows (f4c45f14, 46d19bf1, bedc1577) have no person reply after them inside the boundary | 46d19bf1-ab31-4507-a5f1-817d7d55ab90 |
 | 7a491145 missed | only a listed it | real unmarked-chat ask (NEXT row asks to relay the owner's answer), answered by 5e8a7743 'Accept' | 7a491145-d0df-4095-9018-8edaea8585b3 |
 
 settled
diff --git a/.dev/issues/1298/coverage/batch-4-settled.md b/.dev/issues/1298/coverage/batch-4-settled.md
index fea5197ba..828c13a0f 100644
--- a/.dev/issues/1298/coverage/batch-4-settled.md
+++ b/.dev/issues/1298/coverage/batch-4-settled.md
@@ -18,7 +18,7 @@ missed_by_filter_rows: 18
 | 07faa751-d0d1-4d15-8e57-04eec979c073 | 35 | marker | sweep-marker | answered | 4f9fa015-76fb-4daa-a3c4-f6f0d592303e | 1 | both | make #1316 eligible for the cycle; relay shows cycle ran, implicit yes |
 | 0ea32a78-d7f7-490e-8859-5d6023e1b16a | 35 | marker | sweep-marker | answered | dec0c29a-b117-4d8b-ae16-e1583adf5925 | 1 | both | run point 2 command (yes/no); person ran the command |
 | 140cf431-165a-44d2-b0ed-2f643563faf0 | 35 | marker | sweep-marker | answered | 386e12fa-67d6-4d39-a0dc-6b143376ef84 | 1 | both | build, drop or build after U9; relay quotes "1062 - build" |
-| 2bfaa6e0-ca34-4ecd-95b3-720d028cdd52 | 35 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | confirm acceptance criterion REQ-1062001 met; no record after it in boundary |
+| 2bfaa6e0-ca34-4ecd-95b3-720d028cdd52 | 35 | marker | sweep-marker | open-as-of-boundary | - | 1 | both | confirm acceptance criterion REQ-1062001 met; no record after it in boundary [no person reply inside the boundary] |
 | 2f6c495f-dee6-4890-87de-79eb50b59107 | 35 | marker | sweep-marker | answered | a4237b1e-420c-4586-b6fa-88c5ebc3366c | 1 | both | run replay command (yes/no); person ran the command |
 | 60860fd6-7d22-4a47-bd49-f8ae9a90052a | 35 | marker | sweep-marker | answered | d8094f36-ba83-4680-b1b9-1a62722579c4 | 1 | both | run point 3 command (yes/no); person ran the command |
 | 82e0e3e0-0c2a-4bce-94b8-ca5665843a4b | 35 | marker | sweep-marker | answered | 34ef6761-0825-43d0-aafe-173acb538bd4 | 1 | both-settled | asks coordinator for worktree and cron pause; same ask as file 4210e41b |
@@ -32,16 +32,16 @@ missed_by_filter_rows: 18
 | a4608999-f53a-42ff-950a-4c332e308088 | 36 | marker | sweep-marker | answered | aba97ca2-9839-49fe-81b9-eb3a961331be | 1 | both-settled | rebase PR 659 or leave to coordinator; coordinator message told it to fix conflicts |
 | bdc4c452-05f9-4769-87f7-5c395fcdf466 | 36 | selection | sweep-selection | answered | aba97ca2-9839-49fe-81b9-eb3a961331be | 1 | both | how to fix PR 659 conflict; "New branch and PR" |
 | 3c84944d-1ed8-4858-95f9-ddfff1f9675b | 37 | dispatch | sweep-dispatch | answered | c0287bb6-c2de-4966-b361-601e7b528698 | 1 | both-settled | orca orchestration ask, plan approval; reply is the coordinator message in a tool result |
-| 9cd576fd-0fdf-4e0c-894f-b7910f3179be | 37 | unmarked-chat | none | open-as-of-boundary | - | 1 | both-settled | final report offers yes/no on AIDev01 path filter follow-up; borderline, worker_done already sent |
+| 9cd576fd-0fdf-4e0c-894f-b7910f3179be | 37 | unmarked-chat | none | open-as-of-boundary | - | 1 | both-settled | final report offers yes/no on AIDev01 path filter follow-up; borderline, worker_done already sent [no person reply inside the boundary] |
 | 4210e41b-33a3-48f1-97d9-f34597749231 | 35 | announced-file-ask | sweep-file-write | answered | 34ef6761-0825-43d0-aafe-173acb538bd4 | 1 | settled | file the marker record 82e0e3e0 names: request to the coordinator for a test worktree and cron pause; same decision as 82e0e3e0 |
 
 ## Asks the filter missed (settled as real)
 | uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
 |---|---|---|---|---|---|---|---|---|
-| ca053846-d6a9-4eef-b287-ca02064126c8 | 31 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | PR 1410 merge, Yes/No; no human reply inside the boundary |
-| 528f6fb8-0b90-45ec-8830-ee86d0b4f44e | 32 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | open the PR now yes/no; open as of boundary |
+| ca053846-d6a9-4eef-b287-ca02064126c8 | 31 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | PR 1410 merge, Yes/No; no human reply inside the boundary [no person reply inside the boundary] |
+| 528f6fb8-0b90-45ec-8830-ee86d0b4f44e | 32 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | open the PR now yes/no; open as of boundary [no person reply inside the boundary] |
 | 5b1ea109-3ac6-41b0-bb20-ed33717e48f0 | 33 | unmarked-chat | none | answered | f8a3946e-e24a-4516-be63-3645c96bb7ee | 1 | both | approve cron ledger line then give go wake; answered by relay f8a3946e-e24a-4516-be63-3645c96bb7ee |
-| c3a32153-f191-45d6-b43b-90950450fc63 | 33 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | mark PR 1382 ready and merge yes/no; open as of boundary |
+| c3a32153-f191-45d6-b43b-90950450fc63 | 33 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | mark PR 1382 ready and merge yes/no; open as of boundary [no person reply inside the boundary] |
 | d3c3f4d3-7283-4630-b3e0-7770bee199bd | 33 | unmarked-chat | none | answered | 356ee6da-3c93-42e4-b74c-b03caa7ed499 | 1 | both-settled | bold "**DECISION NEEDED:**" not at line start: approve P1-P3 build; answered by 356ee6da-3c93-42e4-b74c-b03caa |
 | ebca600a-3793-42a8-ba94-daf4c03fa9d5 | 33 | unmarked-chat | none | answered | e94f6169-5233-47cc-b9e2-90a7cd667b1d | 1 | both | how the watcher should seed, 3 options, plus open runbook PR; answered by relay e94f6169-5233-47cc-b9e2-90a7cd |
 | f88655d7-d0ce-4581-8f3d-83a8e2a18621 | 33 | unmarked-chat | none | answered | e88afc85-733a-4bff-a37b-aee792f3981f | 1 | both | mark PR 1380 ready and merge yes/no; answered by relay e88afc85-733a-4bff-a37b-aee792f3981f |
@@ -54,8 +54,8 @@ missed_by_filter_rows: 18
 | 320e51cc-b4fd-4027-ba15-473a123bb944 | 36 | unmarked-chat | none | answered | 39df2f11-3bce-425c-a2af-2f828d3b2023 | 1 | a | person to run /sc:issue --create, yes/no; answered by relay 39df2f11-3bce-425c-a2af-2f828d3b2023 |
 | 4c15b21d-8dc0-4f58-af50-e03c2e0ff8a9 | 36 | unmarked-chat | none | answered | 404bbaef-d455-4b8b-bf3a-c8aaa7f1e315 | 1 | b | merge PR 659, Yes/No; next human record states it is merged (implicit answer) |
 | aff60765-6c18-446f-973c-0f2edcd55167 | 36 | unmarked-chat | none | answered | bd2e5cd1-2777-403a-9728-699ceaa98bea | 1 | both | re-run failed job yes/no; answered by bd2e5cd1-2777-403a-9728-699ceaa98bea "yes" |
-| 55d0604a-c311-42f7-86bd-b93181fb0a42 | 38 | unmarked-chat | none | open-as-of-boundary | - | 1 | a | relay the decision paragraph once the owner go is held, Yes/No; no reply inside the boundary |
-| e37fbb31-d9d6-4619-9054-5eb634e10374 | 40 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | open an issue for the findings, Yes/No; no human reply inside the boundary |
+| 55d0604a-c311-42f7-86bd-b93181fb0a42 | 38 | unmarked-chat | none | open-as-of-boundary | - | 1 | a | relay the decision paragraph once the owner go is held, Yes/No; no reply inside the boundary [no person reply inside the boundary] |
+| e37fbb31-d9d6-4619-9054-5eb634e10374 | 40 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | open an issue for the findings, Yes/No; no human reply inside the boundary [no person reply inside the boundary] |
 
 ## Disagreements and settlements
 | item | readers differed | settlement | citing uuid |
@@ -67,6 +67,7 @@ missed_by_filter_rows: 18
 | a4608999 answered_by | a: fff086e0; b: aba97ca2 | aba97ca2: fff086e0 is an orchestration notice; aba97ca2 is the tool result answering the rebase question | aba97ca2-9839-49fe-81b9-eb3a961331be |
 | 3c84944d answered_by | a: 1b8ea14e; b: c0287bb6 | c0287bb6: 1b8ea14e is the send receipt; c0287bb6 carries the owner's quoted answer | c0287bb6-c2de-4966-b361-601e7b528698 |
 | missed-by-filter sets | a only: 038f293d 320e51cc 55d0604a efd68ffa; b only: 4c15b21d 66defd3a ca053846 e37fbb31 (ten shared) | all eight read in the log and kept as unmarked-chat asks; 038f293d is borderline | 038f293d-bb98-4b95-9118-6f5f81a6a9af |
+| state of every open row | the readers marked these rows open | re-checked: every open row of this file (55d0604a, 9cd576fd, 2bfaa6e0, c3a32153, ca053846, 528f6fb8, e37fbb31) has no person reply after it inside the boundary | 55d0604a-c311-42f7-86bd-b93181fb0a42 |
 | d3c3f4d3 and e759963a form | a: other (marker text sits mid-line); b: unmarked-chat | unmarked-chat: no line starts with the marker, so the tag list's marker form does not fit and a decision request in chat does; the mid-line marker text is noted | d3c3f4d3-7283-4630-b3e0-7770bee199bd |
 
 settled
diff --git a/.dev/issues/1298/coverage/batch-5-settled.md b/.dev/issues/1298/coverage/batch-5-settled.md
index 788e473ff..33e200892 100644
--- a/.dev/issues/1298/coverage/batch-5-settled.md
+++ b/.dev/issues/1298/coverage/batch-5-settled.md
@@ -7,7 +7,7 @@ missed_by_filter_rows: 12
 ## Asks
 | uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
 |---|---|---|---|---|---|---|---|---|
-| a5a541c7-7d98-4471-8d76-18be48bad232 | 44 | marker | sweep-marker | open-as-of-boundary | - | 5 | both | one message, 5 DECISION NEEDED lines (D1 to D5/D6); session ends after it, no reply |
+| a5a541c7-7d98-4471-8d76-18be48bad232 | 44 | marker | sweep-marker | open-as-of-boundary | - | 5 | both | one message, 5 DECISION NEEDED lines (D1 to D5/D6); session ends after it, no reply [no person reply inside the boundary] |
 | b675ca6b-87f4-4c52-8828-725a9f1ee8e9 | 46 | selection | sweep-selection | answered | 61608541-17f9-40e5-92de-5c80b50b6485 | 1 | both | AskUserQuestion re-claim 663; answer is a tool_result, candidate next_human is null |
 | 899ac32d-08a0-4026-a030-1d48a9641836 | 47 | marker | sweep-marker | answered | a95b98df-9e6a-4e20-9680-4fc69e081019 | 1 | both | approve plan; answered by /sc:implement command 3.5 h later; candidate next_human (53ad90f7) is a later summar |
 | 1092bdff-3cb4-400f-8778-df73e2a3adc0 | 48 | dispatch | sweep-dispatch | answered | c6f35bbe-c316-4f9d-95fd-bf99ac5c8ca7 | 1 | both | orca ask msg_bf1e216a2a84; first try eef65f5a failed (unknown flag --subject), so not an ask; later --resume c |
@@ -18,23 +18,24 @@ missed_by_filter_rows: 12
 ## Asks the filter missed (settled as real)
 | uuid | log_index | form | route | state | answered_by_uuid | questions | origin | note |
 |---|---|---|---|---|---|---|---|---|
-| 717da589-7eb7-4e32-9021-9caf2542e11d | 43 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "My recommendation" with Yes mark ready / Yes follow-up / No; open as of boundary |
-| c6248570-ed7a-4eac-9064-e780ac678cf8 | 47 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "My recommendation" Yes (run /sc:pr-submit) / No; no person reply in log, open as of boundary |
-| 5f288a0f-3b0e-403d-9115-6e2fb3833d07 | 49 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | three options on restarting the fetch; no answer inside the boundary |
+| 717da589-7eb7-4e32-9021-9caf2542e11d | 43 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "My recommendation" with Yes mark ready / Yes follow-up / No; open as of boundary [no person reply inside the boundary] |
+| c6248570-ed7a-4eac-9064-e780ac678cf8 | 47 | unmarked-chat | none | open-as-of-boundary | - | 1 | both | "My recommendation" Yes (run /sc:pr-submit) / No; no person reply in log, open as of boundary [no person reply inside the boundary] |
+| 5f288a0f-3b0e-403d-9115-6e2fb3833d07 | 49 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | three options on restarting the fetch; no answer inside the boundary [no person reply inside the boundary] |
 | 804c17ea-ab12-40a3-bc4a-a8f6df8deb6a | 49 | unmarked-chat | none | answered | 56a2e9c3-5eac-4ced-93dc-4e89baa08fca | 1 | both | Yes/No on the polling test plan (file 634d2eb6 is an ordinary draft, not an ask); answered by 56a2e9c3-5eac-4c |
 | 8cebf164-d091-4908-b0c4-c7fa8b5d9fcd | 49 | unmarked-chat | none | answered | 46f9f844-2670-4926-ad5b-c531b380848c | 1 | both | "My recommendation" Yes draft test plan / No; answered by 46f9f844-2670-4926-ad5b-c531b380848c ("Proceed with  |
 | e1cdfdac-688d-4cee-a6d9-f4a416c15ac2 | 49 | unmarked-chat | none | answered | 430f06a0-fe23-4d73-a67e-08d93dff2131 | 1 | both | "if you want the names in the report" Yes/No; answered by 430f06a0-fe23-4d73-a67e-08d93dff2131 ("Yes add them" |
-| 513250a7-5cc9-4ec4-828a-0ec0523df141 | 50 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | refetch 12-02 with --refresh, Yes/No; next human record redirects to another topic, so open |
-| 6d557afc-bd74-4dec-add3-c310b7349ee3 | 50 | unmarked-chat | none | open-as-of-boundary | - | 1 | a | merge PR 26 then tell me, Yes/No; borderline, no reply inside the boundary |
+| 513250a7-5cc9-4ec4-828a-0ec0523df141 | 50 | unmarked-chat | none | answered | b9b1db3f-9f30-4f0f-ae56-8ddcda87e638 | 1 | b | refetch 12-02 with --refresh, Yes/No; the later owner order re-runs the report with the fixed fetch (implicit  |
+| 6d557afc-bd74-4dec-add3-c310b7349ee3 | 50 | unmarked-chat | none | open-as-of-boundary | - | 1 | a | merge PR 26 then tell me, Yes/No; borderline, no reply inside the boundary [no person reply inside the boundary] |
 | 6db11e23-cf15-43db-a200-2dc3352ec12d | 50 | unmarked-chat | none | answered | 7da0ed47-33a9-4ada-b3c2-1d7a84e041e8 | 1 | b | same commit approval restated; instruction to make the branch and commit is the yes |
 | 8e280a28-ea9e-48a1-a10a-ad8138883cbf | 50 | unmarked-chat | none | answered | 6986b64b-85dc-488b-8769-dfdb546fec34 | 1 | b | Yes/No: tell the comparison session the raw data is ready; answered by 6986b64b-85dc-488b-8769-dfdb546fec34 "Y |
 | c7461f89-e05e-4001-b746-10875eafe40a | 50 | unmarked-chat | none | answered | 0414ac54-02ff-4a85-a04c-653953ea8c24 | 1 | b | which proxy address to use; answered by 0414ac54-02ff-4a85-a04c-653953ea8c24 (address given) |
-| f0bc55c4-c984-4d0a-8078-a2b362bac3bc | 50 | unmarked-chat | none | open-as-of-boundary | - | 1 | b | create branch and commit locally, Yes/No; next human record redirects; restated in 6db11e23 |
+| f0bc55c4-c984-4d0a-8078-a2b362bac3bc | 50 | unmarked-chat | none | answered | 7da0ed47-33a9-4ada-b3c2-1d7a84e041e8 | 1 | b | create branch and commit locally, Yes/No; a later owner order says make the branch, commit, push; restated in  |
 
 ## Disagreements and settlements
 | item | readers differed | settlement | citing uuid |
 |---|---|---|---|
 | a5a541c7 rows | a: 1 row; b: 5 rows | one row, questions=5 (five DECISION NEEDED lines in one record), open as of the boundary | a5a541c7-7d98-4471-8d76-18be48bad232 |
 | missed-by-filter sets | a: 6d557afc; b: 513250a7 5f288a0f 6db11e23 8e280a28 c7461f89 f0bc55c4 (plus shared) | all read in the log and kept as unmarked-chat asks; 6d557afc is borderline | 6d557afc-bd74-4dec-add3-c310b7349ee3 |
+| state of 513250a7 and f0bc55c4 | b: open, because the next person reply redirects to another topic | answered: a later owner order re-runs the report with the fixed fetch (b9b1db3f, implicit yes to the refetch) and a later owner order says make the branch, commit, push (7da0ed47, yes to the local commit); every other open row has no person reply after it | 7da0ed47-33a9-4ada-b3c2-1d7a84e041e8 |
 
 settled
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T3.AC1 at=.dev/issues/1298/coverage/batch-2-settled.md:30 anchor="every disagreement between the two readers has a recorded settlement" chk=y,n,n,n family=unsettled-disagreement fix=add rows to the batch-2 "Disagreements and settlements" table for 4cf288f2, 816c5f4d and 2ac12f79, and change origin "both" on settled lines 30, 31 and 39 to "both-settled" first=start origin=new: the settled file keeps one value for each of these three missed-by-filter asks and marks origin both; the disagreement table has no row about them.
F1.2 sev=blocking trigger=B1 ac=T3.AC1 at=.dev/issues/1298/coverage/batch-4-settled.md:45 anchor="every disagreement between the two readers has a recorded settlement" chk=y,n,n,n family=unsettled-disagreement fix=add settlement rows to the batch-4 disagreement table for the form of d3c3f4d3 and e759963a, add 55d0604a to the missed-by-filter row, and change origin "both" on lines 45 and 51 to "both-settled" first=start origin=new: the two readers gave different forms (other against unmarked-chat) and the missed-by-filter row leaves out 55d0604a, which only reader a found.
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1298/coverage/batch-1-settled.md:56 anchor="whether it is open or answered (from human-answer evidence in the log inside the boundary; an ask with no answer inside it is open as of the boundary)" chk=n,n,n,y family=state-not-recorded fix=for each of the 46 not-recorded rows in batch-1-settled.md read the log inside the boundary and set the state to answered (with the answering uuid) or open-as-of-boundary first=start origin=new: 46 settled rows in batch 1 carry the state not-recorded and no answered_by uuid, which the Task 3 instruction requires.
F3.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1298/coverage/batch-1-settled.md:86 anchor="an ask with no answer inside it is open as of the boundary" chk=n,n,n,y family=open-state-unsearched fix=for each of the 13 rows in batch-1-settled.md that end in "[reply: other topic]", search the whole log up to its boundary for a later person reply and set state answered with that uuid where one exists; remove "later answers not searched" from the settlement row covers="whether it is open or answered (from human-answer evidence in the log inside the boundary" first=A2 origin=fix-induced: the F2.1 repair gave 13 rows the state open after judging only the first person reply; 83f8f2fc (ask 2026-12-17T13:48:07Z) is followed at 13:49:29Z by person record 661efdae and 58e45b0a (ask 22:20:55Z) by person record e3bf0229 at 22:46:37Z, both inside the boundary.
Saved-probe re-check hit locations (may be empty): family unsettled-disagreement (grep -n -F -e '| both |' batch-2-settled.md batch-4-settled.md), hit locations:
.dev/issues/1298/coverage/batch-2-settled.md:10 .dev/issues/1298/coverage/batch-2-settled.md:11 .dev/issues/1298/coverage/batch-2-settled.md:12 .dev/issues/1298/coverage/batch-2-settled.md:13 .dev/issues/1298/coverage/batch-2-settled.md:14 .dev/issues/1298/coverage/batch-2-settled.md:16 .dev/issues/1298/coverage/batch-2-settled.md:17 .dev/issues/1298/coverage/batch-2-settled.md:20 .dev/issues/1298/coverage/batch-2-settled.md:26 .dev/issues/1298/coverage/batch-2-settled.md:27 .dev/issues/1298/coverage/batch-2-settled.md:28 .dev/issues/1298/coverage/batch-2-settled.md:29 .dev/issues/1298/coverage/batch-2-settled.md:32 .dev/issues/1298/coverage/batch-2-settled.md:33 .dev/issues/1298/coverage/batch-2-settled.md:34 .dev/issues/1298/coverage/batch-2-settled.md:35 .dev/issues/1298/coverage/batch-2-settled.md:36 .dev/issues/1298/coverage/batch-2-settled.md:37 .dev/issues/1298/coverage/batch-2-settled.md:38 .dev/issues/1298/coverage/batch-4-settled.md:10 .dev/issues/1298/coverage/batch-4-settled.md:11 .dev/issues/1298/coverage/batch-4-settled.md:12 .dev/issues/1298/coverage/batch-4-settled.md:13 .dev/issues/1298/coverage/batch-4-settled.md:14 .dev/issues/1298/coverage/batch-4-settled.md:15 .dev/issues/1298/coverage/batch-4-settled.md:16 .dev/issues/1298/coverage/batch-4-settled.md:17 .dev/issues/1298/coverage/batch-4-settled.md:18 .dev/issues/1298/coverage/batch-4-settled.md:19 .dev/issues/1298/coverage/batch-4-settled.md:20 .dev/issues/1298/coverage/batch-4-settled.md:21 .dev/issues/1298/coverage/batch-4-settled.md:22 .dev/issues/1298/coverage/batch-4-settled.md:23 .dev/issues/1298/coverage/batch-4-settled.md:25 .dev/issues/1298/coverage/batch-4-settled.md:27 .dev/issues/1298/coverage/batch-4-settled.md:28 .dev/issues/1298/coverage/batch-4-settled.md:29 .dev/issues/1298/coverage/batch-4-settled.md:30 .dev/issues/1298/coverage/batch-4-settled.md:33 .dev/issues/1298/coverage/batch-4-settled.md:42 .dev/issues/1298/coverage/batch-4-settled.md:43 .dev/issues/1298/coverage/batch-4-settled.md:44 .dev/issues/1298/coverage/batch-4-settled.md:46 .dev/issues/1298/coverage/batch-4-settled.md:47 .dev/issues/1298/coverage/batch-4-settled.md:49 .dev/issues/1298/coverage/batch-4-settled.md:50 .dev/issues/1298/coverage/batch-4-settled.md:56 
family state-not-recorded (grep -c -F -e not-recorded over the five settled files): no hits (0 in each file)
family open-state-unsearched (grep -n -F -e '[reply: other topic]' batch-1-settled.md): no hits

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
