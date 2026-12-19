# Wave 1.6 Branch A (log-call inspection; worker data, parent-condensed)

File: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh. captured_bytes: null for every hit (parent supplied none). degraded: false. Hit count returned by worker: 29; the rows that matter to the symptom are kept below (line numbers re-verified by the worker with Read/Grep).

Worker findings:
- The only merge gate in the script is the caller-supplied flag OPT_MATCH (set_match :96-101), acted on only when it equals `differs` (:792, :869, :940, :1103, :1183). OPT_MATCH is reset to empty at :775, :852, :925, :1162. Empty default and `unchecked` never take the merge_differs branch and nothing logs that the merge state was unchecked.
- `mergedAt` is fetched at :763, :956, :962, :1024; used only for a date string (:728, :745) or evidence text (:1040); no line tests it to refuse an unmerged PR; no stderr line mentions merge state.
- Result lines (issue_out :219, task_out :1144, EVIDENCE :1076, ENTRY :1108-1135) carry no merge-state field.
- gh/orca stderr is discarded (`2>/dev/null`, e.g. :763, :956, :1116, :1202); ev_fail (:906) always prints why=gh_failed; every orca failure is no_orca.

```json
{"branch":"A","degraded":false,"hits":[
 {"file_path":"settle.sh","line":60,"call_type":"error_reporter_init","framework":"bash","level":"error","snippet":"setfail() prints settle: <detail> to stderr and SETTLE_FAIL <reason>; exit 2","richness":"rich","distance_to_symptom":"caller","captured_bytes":null},
 {"file_path":"settle.sh","line":219,"call_type":"print","framework":"bash","level":"info","snippet":"issue_out prints one line, exit 0 unless escalated; no merge-state field","richness":"minimal","distance_to_symptom":"in_function","captured_bytes":null},
 {"file_path":"settle.sh","line":765,"call_type":"exception_handler","framework":"bash","level":"error","snippet":"load_pr checks only that the answer is a JSON object","richness":"silent","distance_to_symptom":"in_function","captured_bytes":null},
 {"file_path":"settle.sh","line":792,"call_type":"error_reporter_init","framework":"bash","level":"error","snippet":"if OPT_MATCH = differs then issue_out escalated why=merge_differs","richness":"minimal","distance_to_symptom":"in_function","captured_bytes":null},
 {"file_path":"settle.sh","line":813,"call_type":"print","framework":"bash","level":"info","snippet":"issue_out already_final how=already_closed (no merge check before it)","richness":"minimal","distance_to_symptom":"in_function","captured_bytes":null},
 {"file_path":"settle.sh","line":883,"call_type":"print","framework":"bash","level":"info","snippet":"issue_out clear how=not_closing (audit; 890 clear how=done; 891 flagged)","richness":"minimal","distance_to_symptom":"in_function","captured_bytes":null},
 {"file_path":"settle.sh","line":1076,"call_type":"print","framework":"bash","level":"info","snippet":"EVIDENCE ok line, no merge-state field","richness":"minimal","distance_to_symptom":"in_function","captured_bytes":null},
 {"file_path":"settle.sh","line":1108,"call_type":"print","framework":"bash","level":"info","snippet":"ENTRY already_final how=issue_open, exit 0 before any PR read","richness":"minimal","distance_to_symptom":"in_function","captured_bytes":null},
 {"file_path":"settle.sh","line":1195,"call_type":"logger_call","framework":"bash","level":"warn","snippet":"task: no --dispatch and the issue did not end closed by a done verdict ... (stderr)","richness":"rich","distance_to_symptom":"in_function","captured_bytes":null},
 {"file_path":"settle.sh","line":1252,"call_type":"print","framework":"bash","level":"info","snippet":"task_out settled id=<id> how=completed","richness":"minimal","distance_to_symptom":"in_function","captured_bytes":null}
]}
```
