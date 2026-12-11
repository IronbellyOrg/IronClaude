persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5

# Pre-execution plan review, reviewer 1 (analyzer)

**Plan:** `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md`
**Code of record:** `/tmp/integ-src` (export of origin/integration f4aa02101), read directly.

**Verdict: FAIL, one blocking finding.** The other findings are MAJOR or MINOR and non-blocking.

## What I checked and found correct

- **Line numbers.** The plan's line numbers match the integration code in every place I checked: classify.py `:1056-1059`, `:1068-1093`, `:1075`, `:1090`; models.py `:242-244` and `:281`; report.py `:23-26`, `:412`, `:899-919`; store.py `:85-147` and `:13-14`; relay.py `:70-97`, `:308-323`, `:326-342`; WORKER-CONTRACT.md `:150` is the "What counts as answered" bullet and `:157` is the precheck bullet.
- **Test targets.** `tests/sweep/test_report.py` `:770-774`, `:783-787`, `:797-801` and `tests/sweep/test_cli_contract.py` `:1051-1055` are right. No other exact-dict assertion on `ask_coverage`; `test_cli_contract.py:1093` and `test_report.py:1917` check only top-level keys.
- **`observe` callers.** All use positional or keyword arguments that stay valid with a new keyword `excluded`. Existing tests index `["new"]` and `["resolved"]` only, so the extra `"excluded"` key breaks nothing.
- **Resolution consumers.** `pending_relays` skips any row whose resolution is not `pending` (store.py `:77`). No consumer of the resolution values outside `store.py`.
- **`check()` path.** The ledger-row-S9 test is buildable as described: `run_id` None, `in_scope` true, a complete scan closes it, `pending_relays` returns empty, `check()` returns 1.
- **Report-text test.** `test_the_json_verdict_matches_what_the_relay_read_from_the_report_text` (`test_report.py:810`) is unaffected.
- **Contract append.** The substring pins in `tests/skills/test_worker_contract.py` (`:289-316`) tolerate appending a sentence to the end of the `:150` and `:157` bullets.
- **Task order.** Sound: Task 5 depends only on Task 1, Task 6 on Tasks 4 and 5.

## Findings

**F1 (Blocking, Decision): "Orca-joined rows are never excluded as stale" is false in production.** In production `JOIN_PATH = "B"` (classify.py `:42`). In `_join_path_b` (`:758-777`) a transcript whose tail is cut is never joined: it goes to `j.left[idx]` and the Orca row gets no tail. `ask_coverage_unknown` is true only for cut tails (probes.py `:949`). So every coverage-unknown transcript of an Orca worker lands in the unjoined loop (`:1068`) and Task 3's `and not stale` excludes it; the strict Orca branch (`:1056-1059`) only ever sees a complete tail, which cannot be coverage-unknown. An Orca worker idle past the window with a cut, reply-less tail is excluded and its unseen ask closes as `coverage_excluded` and is never relayed again. The planned "stale Orca-joined row stays unknown" test passes only for a path-A tail (`:816-825`) or a complete tail with the flag forced on, so it proves nothing about production. The Task 1 contract sentence says "unjoined transcripts" and does not tell the owner Orca workers are included. The owner must choose before Task 3: keep Orca workers strict (exclude only when `stale and idx not in joins.left`, with a path-B test), or accept the reach, drop the claim and widen the Task 1 sentence. Before choosing, check from the recheck run whether `13857fc3` and `300123bf` are in `joins.left`.

**F2 (MAJOR, non-blocking): the Task 1 pytest acceptance does not check the contract edit.** `tests/sweep/test_asks.py` and `tests/sweep/test_report.py` only name `WORKER-CONTRACT.md` in comments (`test_asks.py:1`, `test_report.py:562`). The real pins are in `tests/skills/test_worker_contract.py` (`:289-316`), `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_confirmation_channels.py` and `tests/issue_pipeline/test_brief.py`. Replace the Task 1 acceptance with those and add them to the Task 6 closing check.

**F3 (MINOR):** Constraints say the `:157` rule stays "word for word" while Task 1 appends a sentence to that bullet; scope the Constraints wording to the exit-rule sentence.

**F4 (MINOR):** "No assistant record" wraps across report.py `:24-25`; a single-line Grep misses it. Use `no assistant\s+record` multiline or check by reading.

**F5 (MINOR):** For non-dict `ask_coverage`, `coverage_unknown` already returns True (relay.py `:77-80`), so `check()` returns 0; assert `excluded_rows(payload) == frozenset()` and `check() == 0`.

**F6 (MINOR):** `TranscriptTail.ask_coverage_excluded` is never set; Task 2 should say it is reserved and always False.

**F7 (MINOR):** The Task 5 Grep for `"resolution"` over `src/` hits unrelated `pr_submit/conflicts.py` and `cli/review/merge_cmd.py`; record them as unrelated or narrow the search.

**F8 (MINOR):** The Amendment (`merged-output.md:63`) says the contract sentence names the accepted narrow risk; S14 (`:145`) says it covers "every open worker terminal", but the stale rule can leave out an open terminal idle past the window. Show the owner a sentence that says both. Excluded rows appear only in JSON, not the report text, which is acceptable but worth stating.

## Risks the plan does not fix

- Ask matched on `path.stem` (probes `:935`) while exclusion keys on the last record's `sessionId`; the plan states the assumption and tests the `orca:D1` case.
- A row closed as `coverage_excluded` is never relayed again, even if the session later rejoins.
- A shorter `--window` widens the exclusion.

## Findings block

```findings-v2
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Under JOIN_PATH B a cut-tail Orca worker transcript is never joined, so Task 3 excludes stale Orca workers too; 'Orca-joined rows never excluded' protects nothing in production.","refs":["INF-012","INF-022","INF-039"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md","line_start":21,"line_end":21},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md","line_start":54,"line_end":57},{"role":"spec","path":"src/superclaude/cli/sweep/classify.py","line_start":758,"line_end":777,"quote":"j.left[idx] = NOTE_TAIL_ONLY if observable else NOTE_WINDOW_NOT_OBSERVABLE"}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 1 acceptance runs tests/sweep/test_asks.py and test_report.py as if they read the contract; they do not, so the contract edit is unchecked (real pins are in tests/skills/test_worker_contract.py).","refs":["INF-034"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md","line_start":34,"line_end":34},{"role":"spec","path":"tests/skills/test_worker_contract.py","line_start":289,"line_end":316}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Constraints say the :157 rule stays word for word, but Task 1 appends a sentence to the :157 bullet; scope the constraint to the exit-rule sentence.","refs":["INF-009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md","line_start":21,"line_end":21},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md","line_start":29,"line_end":33}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 4's single-line Grep for 'no assistant record' misses the module docstring, which wraps across report.py:24-25, so the check can pass with it unfixed.","refs":["INF-025"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md","line_start":70,"line_end":70},{"role":"spec","path":"src/superclaude/cli/sweep/report.py","line_start":23,"line_end":26}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 6 'act like an empty set' for non-dict ask_coverage is ambiguous: coverage_unknown already returns True so check() returns 0; assert excluded_rows()==frozenset() and check()==0.","refs":["INF-055"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md","line_start":93,"line_end":93},{"role":"spec","path":"src/superclaude/cli/asks/relay.py","line_start":77,"line_end":80}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"TranscriptTail.ask_coverage_excluded added in Task 2 is never set by any task (only SessionRow is), so the field is dead; say it is reserved and always False.","refs":["INF-018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md","line_start":42,"line_end":42},{"role":"spec","path":"src/superclaude/cli/sweep/probes.py","line_start":947,"line_end":949}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 5's consumer Grep for \"resolution\" over src/ also hits unrelated modules (pr_submit/conflicts.py, review/merge_cmd.py), so 'no consumer outside store.py' needs a recorded judgment.","refs":["INF-060"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md","line_start":83,"line_end":83}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The :157 sentence Task 1 asks the owner to approve does not name the accepted A-001 risk or that an open terminal idle past the window can be left out, which the Amendment says the contract sentence names.","refs":["INF-015","INF-016"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261210-214456/TASK-WF-remediationSourc-20261210-214456.md","line_start":29,"line_end":29},{"role":"spec","path":".dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md","line_start":63,"line_end":63}]}
```

reviewer_model_self_report: I am running as claude-sonnet-5-5 (the harness reports the model as claude-gw-tier1b).

(Reviewer note: did not run tests; did not check mirrored plugin copies of the contract, which do not exist in this checkout. Body condensed by the orchestrator for storage; the findings block is verbatim.)
