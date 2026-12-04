71f4c5edbd911d573db27a96c4cbb0affdbf1efd
Review one task for spec compliance.

Task brief: ## Task 9: Map every sweep report section to a JSON key

Depends on: Task 8

Gate: same as Task 6.

Write `./artifacts/report-json-inventory.md` in this package. Read `SECTIONS` and `render` in `src/superclaude/cli/sweep/report.py` (the report is assembled near line 805) and `to_json` (line 809). For every report section, record the JSON key that carries it, or name it as an intended omission, or list it as blocked. The statement "the observer shows the same facts as the sweep" is made only for the mapped sections.

Acceptance criteria:
- T9.AC1: `./artifacts/report-json-inventory.md` lists every entry of `SECTIONS` with one of: the JSON key, "intended omission" with a reason, or "blocked" with the blocker.
- T9.AC2: Every JSON key it names exists in the output of `to_json` after Task 8.
- T9.AC3: The file ends with one sentence stating which sections the observer may claim to match.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep fixture field is never presented as an Orca field; every fact names its source.
- The two owner points below (Q4; Q5 to Q7) are open. Do not decide them. A task that is marked as gated must stop and report when its decision has no recorded answer.
- An owner answer counts as recorded only when the executor can read it in the run's brief or in a file the brief names. An answer that this plan quotes but the executor cannot find is unrecorded. When two recorded answers conflict, stop and report; never pick one.
- The quoted owner answers about items 5 and 7 ("2) B", "3) B and c" in the owner's comment of 2026-12-03 09:08Z on issue 706) were relayed to the planner by the coordinator. The planner could not find them in a file in the repository, so they are unverified here.
- OWNER RULING RECORDED (2026-12-03, final, relayed by the coordinator and written to `./artifacts/owner-answers.md` in this package): the dashboard does not read Orca directly; it reads the sweep report. Q1 is answered with option (a): the sweep's version 1 JSON plus additive keys, saved as a file beside the report that the observer reads. Q2 is answered yes: the observer may read that one local file besides Orca. Q3 is answered yes: the four dimensions become JSON keys (`detail.dimensions`). This reverses the ruling D1 on issue 409. The gates of Tasks 6, 8 and 10 are met by this record; a task still stops and reports if the record names anything other than (a), yes and yes.

DECISION NEEDED: Who runs the sweep, and how often (question Q4 of the design). The observer never runs the sweep, so the age limit that decides when a sweep fact is called stale cannot be given a number until the owner names the runner and the interval (a scheduled job, the coordinator in its loop, or by hand only). The limit option and the stale label are built anyway (Tasks 11 and 12) and are only active when `--sweep-max-age` is passed; until a number exists the view shows each fact's age and the note "no age limit set", never labels a fact stale, and shows "unknown" after a failed read.

DECISION NEEDED: Items 5 and 7 and the read-only boundary (questions Q5, Q6 and Q7). Item 7 (recommendation text and watcher state): the merged design recommends facts only with watcher state listed as unavailable, but the owner's comment of 2026-12-03 09:08Z on issue 706 answered "3) B and c", which is read-only recommendation text and showing watcher state. Item 5 (opening a session) follows the owner's relayed answer "2) B": disclose that the view cannot open sessions. The read-only boundary (Q7, "read-only here; stable ids only") has no recorded answer. Task 15 needs Q5 and Q7 recorded for the open-session line, and builds the ask-relay line only when Q6 is also recorded as facts only; Task 13 needs Q7 recorded as "read-only here; stable ids only" and stops and reports on any other answer, and Task 16 needs Q6 recorded.

- Release gate that needs a person with Orca access, outside this plan: the design's check V-8 (the observer's runtime dispatch id has the same text form as the sweep's `<dispatch>` in `orca:<dispatch>`) must be recorded as VERIFIED before the join of Task 13 reaches users. No task here can verify it without running an Orca command. The join is built behind one constant `JOIN_ENABLED` in `src/superclaude/cli/observe/view.py`, set to True only when V-8 is recorded as verified; until then, or when V-8 is recorded as failed, every row reads "unknown (no sweep row)" and everything else in Tasks 13 to 18 ships normally. The merge hold covers only the change that sets `JOIN_ENABLED` to True.
Start sha: 71f4c5edbd911d573db27a96c4cbb0affdbf1efd
Diff against the start snapshot: 
The diff is empty on purpose: the deliverable of this task is the new file /home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-designSpec-20261203-134138/artifacts/report-json-inventory.md (it lives under .dev/tasks, which the product diff leaves out). Read it in full; its contents:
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

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
