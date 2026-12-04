# Report section to JSON key inventory (Task 9)

Source: `SECTIONS` in `src/superclaude/cli/sweep/report.py` (the tuple near line 758), each section function between lines 269 and 757, `render` (near line 822) and `to_json` (near line 885). Key paths are written as `to_json` writes them. "Intended omission" means the report prints it and the JSON does not, on purpose (a constant sentence). "Blocked" means a fact the report prints that has no JSON key.

## Mapping

| Section function | Prints | JSON key path, intended omission or blocked |
|---|---|---|
| `_header` | observed and collected times | `observed_at`, `collected.start`, `collected.end` |
| `_header` | the Scope line | `scope.runs`, `scope.worktrees`, `summary.visible`, `summary.total`, `summary.total_is_lower_bound`, `window`; the words "(lower bound: remote hosts not scanned)" are a constant: intended omission |
| `_header` | run source line, "Project folders" line, `Orca binary`, `Orca lock risk`, the `result.truncated` banner | blocked: `to_json` writes no key for `ctx.run_source`, `ctx.scope`, `result.orca_binary`, `result.orca_version` or `result.truncated` (`scope.root` is `ctx.root`, a different value) |
| `_header` | "Last complete ask scan" and the lapse line | `safety_net.last_scan_at`, `safety_net.limit_seconds`, `safety_net.lapsed`; the lapse sentence and its age text are not written |
| `_header` | `Sources:` | `sources[].name`, `sources[].coverage`, `sources[].age_seconds` |
| `_header` | child worktrees not discovered banner | `orca_available`, `sources[].unscanned`; the banner sentence is not written |
| `_header` | show-cap banner | `summary.bound_reached` |
| `_header` | "Messages coverage: partial", "Untracked paths..." | intended omission (constants) |
| `_source_coverage` | the per-source table | `sources[].name`, `sources[].coverage`, `sources[].age_seconds` (null where the report prints "unknown"), `sources[].unscanned`; fully mapped |
| `_waiting_a` | id, evidence, rule | `rows[].row_id`, `rows[].evidence`, `rows[].rule`, filtered to `rows[].waiting_kind == "a"` and `rows[].rule != "terminal_ask"`; `waiting.a` also holds the `terminal_ask` rows this section leaves out, so it equals the section only after that filter |
| `_waiting_a` | worktree part of "Affected" | `rows[].detail.worktree_path` |
| `_waiting_a` | wait age, contract `blocked_question`, the Run in "Affected" | blocked |
| `_waiting_a` | "Requested by", "Decision owner" (always the text "unknown"), "Seen is not resolved", "Answered: could not determine" | intended omission (constants) |
| `_asks` | ask id, handle, kind, age, past limit, question, option labels | `asks[].ask_id`, `asks[].row_id`, `asks[].kind`, `asks[].age_seconds`, `asks[].past_limit`, `asks[].question`, `asks[].options[].label` |
| `_asks` | delivery-limit and no-scan lines | `safety_net.limit_seconds`, `safety_net.last_scan_at`; the sentences are constants: intended omission |
| `_asks` | "Ask coverage unknown" row ids (`row.ask_coverage_unknown`) | blocked |
| `_waiting_b` | id, rule, evidence | `rows[].row_id`, `rows[].rule`, `rows[].evidence` where `rows[].waiting_kind == "b"`, and `waiting.b` |
| `_waiting_b` | the not-ready versus Orca-`ready` split and the Run of a ready row (`row.orca.status`, `row.orca.run`) | blocked (`rows[].policy` is the freeze policy, a different thing) |
| `_could_not_determine` | id, rule, evidence, notes | `rows[].row_id`, `rows[].rule`, `rows[].evidence`, `rows[].notes` where `rows[].class == "could not determine"`; the class count is in `summary.counts`; headings and explanatory sentences are constants: intended omission |
| `_retained_problems` | interrupted-archive and conflict packages | `worktrees[].path`, `worktrees[].packages[].id`, `worktrees[].packages[].state` |
| `_retained_problems` | packages shared across worktrees | `worktrees[].shared_package_ids`, `worktrees[].path` |
| `_retained_problems` | the WC-13 note and the invalid-contract note | `rows[].notes`, `rows[].row_id`, `rows[].class` |
| `_retained_problems` | show-cap line | `summary.bound_reached` |
| `_sessions` | shown rows and the total | `rows[]` where `rows[].class != "idle"`, `summary.visible` (the shown count, `total - historical`, `classify.py` line 1094) and `summary.total` |
| `_sessions` | id, class, waiting kind, rule, evidence, notes | `rows[].row_id`, `rows[].class`, `rows[].waiting_kind`, `rows[].rule`, `rows[].evidence`, `rows[].notes` |
| `_sessions` | four dimension cells | `rows[].detail.dimensions.lifecycle`, `.health`, `.result`, `.freshness`; the freshness age in brackets (`freshness_age_s`) is not written |
| `_sessions` | frozen column | `rows[].policy` |
| `_sessions` | safe to close | `rows[].safe_to_close.terminal`, `.worktree`, `.reason` |
| `_sessions` | Phase, Approval, Admission, Evidence packet, Tests review | blocked: no key |
| `_sessions` | "Next inspection" text; the two fixed lines under the heading | intended omission (derivable from `rows[].rule`; constants) |
| `_worktrees` | the worktree table | `worktrees[].path`, `.uncommitted`, `.unpushed`, `.dev_tasks_unsaved`, `.packages[].id`, `.packages[].state`, `.removable`, `.removable_reason`; also `worktrees[].branch` and `worktrees[].origin_repo` (not printed in the report) |
| `_worktrees` | the upstream note in brackets after "Unpushed" (`w.upstream_note`) | blocked |
| `_historical` | id and evidence | `rows[].row_id`, `rows[].evidence` where `rows[].class == "idle"`; `summary.historical` carries the count |
| `_historical` | "Last activity" (`row.last_activity`) | blocked |
| `_shift_brief` | the distinct id set | union of `waiting.a`, `waiting.b` and the `rows[].row_id` values where `rows[].class == "could not determine"` |
| `_shift_brief` | "Raw logs are omitted..." | intended omission (constant) |
| `_not_determined` | unscanned sources | `sources[].name`, `sources[].unscanned` |
| `_not_determined` | "Orca became unavailable" | `orca_available` |
| `_not_determined` | lower-bound flag | `summary.total_is_lower_bound`; the two constant sentences (remote hosts, messages coverage) are an intended omission |
| `_not_determined` | "worker list was not read in full" (`result.truncated`) | blocked |
| `_footer` | source names and coverage; the lapse line | `sources[].name`, `sources[].coverage`, `safety_net.lapsed` |
| `_footer` | `Inspection only.`, `Report complete` | intended omission (constants) |

Class strings: `"idle"` is `CLASSES[5]` and `"could not determine"` is `CLASSES[7]` (`src/superclaude/cli/sweep/models.py` line 99, `report.py` lines 46 and 47).

## What the observer may claim

The observer may claim "the observer shows the same facts as the sweep" only for the fully mapped sections `_source_coverage`, `_retained_problems`, `_worktrees` (except the upstream note), `_shift_brief` and `_asks` (except the ask-coverage-unknown row ids), and for the mapped parts of `_header`, `_waiting_a`, `_waiting_b`, `_could_not_determine`, `_sessions`, `_historical`, `_not_determined` and `_footer`; it may not claim it for the blocked parts: in `_header` the run source, project folders, Orca binary, Orca version and truncated banner; in `_waiting_a` the age, the question and the Run; in `_waiting_b` the ready split and the Run; in `_sessions` Phase, Approval, Admission, Evidence packet, Tests review and the freshness age; in `_historical` the last activity; and in `_not_determined` the truncated line.
