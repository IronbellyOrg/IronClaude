---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261211-145955
version: "1"
priority: Medium
created_date: "2026-12-10"
---

# Exclude long-idle untracked sessions from ask coverage so the ask-net precheck can exit 1

Source: ./source.md
Goal: On top of origin/integration (1ec4832c7), a transcript row that the sweep's join code did not match to an Orca worker, that is idle past the sweep window (6 hours by default, which is the window the ask net's own sweep uses) (F11) and whose tail is cut with no human reply is excluded (F1: a joined worker row, and a transcript matched by tab-map key but left unjoined, are never excluded) from ask coverage, reported in `ask_coverage.excluded_rows`, and its unseen pending asks close as `coverage_excluded`, so `superclaude asks relay --check` can exit 1 when such rows are the only thing holding coverage open. Exit 1 still also needs no live session without a human reply in its last 4 MiB, no unscanned transcript source, no undelivered ask (those hold the gate by design), the fixed code installed for the `superclaude asks relay --check` process and for its child `superclaude sweep run` (release plus Coder template update) (F10), and a Run resolved by the job's own terminal (Run discovery, issue 1263) (F10). Known limit (F1, owner decision, option (a)): a worker with no tab-map entry (for example the 7 of the 16 workers of Run run_194a4f5c4a71 whose ccsession hook was killed before pull request 1289, or any session whose tab-map entry was lost) cannot be joined, so the guard does not protect it and it is excluded when idle past the window. First-scan closings (F12): on the first complete scans after rollout the existing rule at `src/superclaude/cli/asks/store.py:135-145` closes every unseen in-scope pending ask as `reply_observed`, including an ask that only scrolled out of the 4 MiB tail (this plan does not change that rule); the final report of the implementation tells the owner this before rollout and records it in the progress ledger.

## Constraints

- Work on a branch based on origin/integration (1ec4832c7); every line number below is from that commit.
- Follow `.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md` for the stale rule (its Amendment section) and the `coverage_excluded` closing; its relay-job parts (`RELAY_SEND`, `is_relay_job`, net.py, probes.py) are out of scope.
- The precheck exit rule in `src/superclaude/core/WORKER-CONTRACT.md:157` stays word for word; `TRANSCRIPT_TAIL` stays 4 MiB; Run discovery (`relay.discover_project_run`) is not changed; Orca-joined rows, and transcripts the join code matched to an Orca worker's tab-map key but left unjoined (`joins.left`), are never excluded as stale (F1).
- Edit only the files named in the tasks: the five source files under `src/superclaude/`, the contract, and the tests under `tests/sweep/` and `tests/asks/`; never stage `.claude/` paths.
- Python runs through UV only (`uv run pytest ...`, `uv run ruff check ...`).

## Phase 1: Owner's go and contract wording

## Task 1: Get the owner's go and add the contract sentences

Before any other task, ask the owner in chat for a go on two sentences in `src/superclaude/core/WORKER-CONTRACT.md`. If the go is refused or not given, stop the whole plan: no later task runs. With the go, add at the end of the bullet at :150 one sentence that an ask closed as `coverage_excluded` is no longer tracked by the ask net, is not settled and is not a reply; and at the end of the bullet at :157 one sentence that ask coverage leaves out transcripts idle past the sweep window (6 hours by default, which is the window the ask net's own sweep uses) (F11) whose tail is cut with no human reply, unless the sweep matched the transcript to an Orca worker by its tab-map key (a joined worker, or one whose join was declined, stays covered) (F1), and that such a session's unseen ask is closed as `coverage_excluded`. Owner's go (owner go): given in chat on 2026-12-11 at 14:58 UTC with the words "2 sentences are approved - go"; do not ask again, and quote these words and this time in the progress ledger.

Acceptance criteria:
- The owner's go is quoted (time and words) in this package's progress ledger before Task 2 starts.
- The two sentences end the bullets at :150 and :157; the sentence "exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing" is unchanged.
- (F2) `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_confirmation_channels.py tests/issue_pipeline/test_brief.py -q` passes; these four files pin the contract wording (all four exist at this checkout).

## Phase 2: Data model

## Task 2: Add the "excluded" field to the sweep data model

Depends on: Task 1

In `src/superclaude/cli/sweep/models.py` add `ask_coverage_excluded: bool = False` after `ask_coverage_unknown` on `TranscriptTail` (field at :248) and on `SessionRow` (field at :289). It means the row would have been "ask coverage unknown" but is left out of coverage by the stale rule. Fix the comment at :246-247 to say the tail is cut and holds no human reply (as the code at `src/superclaude/cli/sweep/probes.py:978` does), not "no assistant record".

Acceptance criteria:
- Every existing `TranscriptTail(...)` and `SessionRow(...)` call in `src/superclaude/cli/sweep/` and `tests/sweep/` works unchanged and gets the default False.
- `uv run pytest tests/sweep -q` passes.

## Phase 3: Sweep classification and report

## Task 3: Exclude stale unjoined rows in the classifier

Depends on: Task 2

In `classify_all` in `src/superclaude/cli/sweep/classify.py`, for the transcripts left over after the Orca join (loop at :1075-1098, `stale = last < ctx.window_start` at :1082, field at :1097) define `excluded = tail.ask_coverage_unknown and stale and idx not in joins.left` and set `ask_coverage_unknown=tail.ask_coverage_unknown and not excluded` and `ask_coverage_excluded=excluded` (F1). `joins.left` holds each transcript the join code matched to a worker by tab-map key but declined to join (`_join_path_b`, `_join_transcripts`, :760-833), so such a row is never excluded (F1). Orca-joined rows (:1046-1067) keep `ask_coverage_unknown=tail.ask_coverage_unknown` and are never excluded. Add a one-line comment naming the accepted narrow risk: an unanswered question more than 4 MiB before the end of an idle unjoined session is no longer covered once the session is older than the sweep window; the same comment names the known limit (F1): a worker with no tab-map entry is not protected.

Acceptance criteria:
- New tests in `tests/sweep/test_classify.py`: a stale unjoined row whose tail has `ask_coverage_unknown=True` is excluded and not unknown, both with `tab_map=()` and with `tab_map=(entry(sid),)`; a fresh unjoined row stays unknown and not excluded; a stale Orca-joined row stays unknown and not excluded, as a path-B test (F1, fixture `path_b`): a stale Orca worker whose cut tail joins through its pane key (row from `pane_row(..., pane_key=PANE_KEY)`, tail `replace(tail(..., complete=False), start_ts=..., ask_coverage_unknown=True)`, a tab-map entry, every time before 06:00 under `b_result`'s default now) stays `ask_coverage_unknown` True and not excluded on row `orca:D1`; a second path-B test (F1): a stale cut-tail transcript that the join matched by tab-map key but declined (the shape of `test_path_b_cut_tail_with_a_head_start_after_the_window_does_not_join` at :1668 with every time moved before 06:00) stays unknown and not excluded on row `transcript:S`. Build the tails with `dataclasses.replace(tail(...), ask_coverage_unknown=True)` or a direct `TranscriptTail(...)`, because `tail()` (:178-199) takes no coverage arguments and `_tail_result` (:1716-1724) always adds a tab-map entry; use the window from `make_ctx` (:137-146).
- (F11) New test in `tests/sweep/test_cli_contract.py`: `DEFAULT_WINDOW` in `src/superclaude/cli/sweep/commands.py` (line 39) equals "6h".
- The production caller `run` in `src/superclaude/cli/sweep/commands.py` is unchanged, and the existing `classify_all` tests in `tests/sweep/test_classify.py`, `tests/sweep/test_report.py`, `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_terminal_ask.py` pass.

## Task 4: Report excluded rows and fix the coverage wording

Depends on: Task 3

In `src/superclaude/cli/sweep/report.py`, `_ask_coverage` (:899-919) adds `"excluded_rows"`: sorted, `sanitize`d row ids of rows with `ask_coverage_excluded`, built like `unknown_rows`; `complete` stays `not unknown and not unscanned`. Replace "no assistant record" with "no human reply" in the report line at :411-413, the `_ask_coverage` docstring (:900-906) and the module docstring (:23-26), keeping the exact prefix `Ask coverage unknown` that `relay.COVERAGE_MARK` matches; document `excluded_rows` in both docstrings.

Acceptance criteria:
- `tests/sweep/test_cli_contract.py` (:1051-1055) adds `"excluded_rows": [str]` to the `ask_coverage` shape.
- The three exact-dict tests in `tests/sweep/test_report.py` (:770-774, :783-787, :797-801) add `"excluded_rows": []` to their expected dicts.
- New test in `tests/sweep/test_report.py`: one excluded row and no unknown rows gives `complete: True` and that id in `excluded_rows`; ids pass through `sanitize`.
- No file under `src/superclaude/cli/sweep/` still contains "no assistant record" (Grep), and `uv run pytest tests/sweep -q` passes.

## Phase 4: Ask ledger and precheck

## Task 5: Close an excluded session's unseen ask as `coverage_excluded`

Depends on: Task 1

In `observe` in `src/superclaude/cli/asks/store.py` (:85-147) add a keyword parameter `excluded: frozenset[str] | set[str] = frozenset()` after `run_id`. In the complete-scan loop (:135-145) an unseen, in-scope, pending row that matches `excluded` gets `resolution: "coverage_excluded"` with `resolved_at`, instead of `reply_observed`. A row matches when its `row_id` is in the set, or its `ask_id` has the form `ask1:<sid>:...` and `transcript:<sid>` is in the set (so an ask first stored under `orca:<dispatch>` is matched through its session). This assumes a transcript's file name equals the `sessionId` of its last complete record; state that in a code comment. Return matched ids in a new `"excluded"` list; `"resolved"` keeps only `reply_observed` closings. Name `coverage_excluded` ("left out of ask coverage by rule; no longer tracked by the ask net, not settled and not a reply") in the module docstring (:13-14) and the function docstring (:92-98).

Acceptance criteria:
- New tests in `tests/asks/test_asks.py`: with `coverage_complete=True` and `excluded={"transcript:S9"}`, the unseen pending `ask1:S9:...` row closes as `coverage_excluded` and `pending_relays` no longer lists it; on the same scan another session's unseen pending row closes as `reply_observed`; a row stored with `row_id` `orca:D1` and `ask_id` `ask1:S9:...` is matched through the session; with `coverage_complete=False` nothing closes; a `coverage_excluded` row seen again becomes `pending`.
- Every existing positional `observe` caller in `tests/asks/test_asks.py`, `tests/paid/test_terminal_asks_real.py` and `src/superclaude/cli/asks/relay.py` works unchanged, and `test_a_missing_ask_is_resolved_only_by_a_complete_scan` still passes.
- A Grep of `src/` for code that reads or lists ask resolutions (`reply_observed`, `coverage_excluded`, `"resolution"`) finds no consumer outside `store.py`; record the result in the progress ledger.
- (F12) The final report of the implementation tells the owner, before rollout, that on the first complete scans the existing rule at `src/superclaude/cli/asks/store.py:135-145` closes every unseen in-scope pending ask as `reply_observed`, including an ask that only scrolled out of the 4 MiB tail (this plan does not change that rule), and records this in the progress ledger.
- `uv run pytest tests/asks -q` passes.

## Task 6: Pass excluded rows from the sweep to the ledger in the relay

Depends on: Task 4, Task 5

In `src/superclaude/cli/asks/relay.py` add `excluded_rows(payload: dict) -> frozenset[str]` beside `coverage_unknown` (:70-97): the string items of `payload["ask_coverage"]["excluded_rows"]`, or an empty set when the key is missing, `ask_coverage` is not a dict or `excluded_rows` is not a list, never raising (mirror :77-80). `_scan` (:308-323) passes `excluded=excluded_rows(payload)` to `store.observe`. `check` (:326-342), `send` and Run discovery keep their logic.

Acceptance criteria:
- New tests in `tests/asks/test_asks.py` with a fake `sweep`: `check()` returns 1 for a payload whose `ask_coverage` is `{"complete": True, "unknown_rows": [], "excluded_rows": ["transcript:S9"], "unscanned_sources": []}` with no asks and a pending ledger row of S9 (stored with `run_id` None, or built with `payload_of`, whose `scope.runs` is `[RUN]`, :44-56); that row ends `coverage_excluded`; a no-Run pending row absent from a complete scan is closed and `check()` returns 1 in the same call; payloads with `excluded_rows` missing, None or a string, or `ask_coverage` not a dict, never raise and act like an empty set.
- (F11) New test in `tests/asks/test_asks.py`: `relay.run_sweep` (`src/superclaude/cli/asks/relay.py:42-51`) puts no `--window` in the command it runs; `subprocess.run` is stubbed as in `test_run_sweep_passes_the_run_id_to_the_sweep` (`tests/asks/test_asks.py:567`).
- Existing `check`, `send` and Run-discovery tests (`tests/asks/test_asks.py`, `tests/asks/test_run_discovery.py`) pass.
- Closing check, recorded in the progress ledger: `git diff --name-only origin/integration` lists only `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/models.py`, `src/superclaude/cli/sweep/classify.py`, `src/superclaude/cli/sweep/report.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/relay.py` and tests under `tests/sweep/` and `tests/asks/` (plus this package under `.dev/tasks/`); `uv run pytest tests/sweep tests/asks tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_confirmation_channels.py tests/issue_pipeline/test_brief.py -q` (F2) and `uv run ruff check src/superclaude/cli/sweep src/superclaude/cli/asks` pass; the project's type check is run on the changed modules if one is configured, and the result or "none configured" is recorded.
