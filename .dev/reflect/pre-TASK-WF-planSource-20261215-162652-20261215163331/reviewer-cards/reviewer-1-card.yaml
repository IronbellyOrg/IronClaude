persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5
model_observed: claude-gw-tier1b (self-reported by the reviewer)

# Reflect Reviewer 1 (analyzer): pre-execution audit card

Plan: `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md`
Spec: `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md`

Verdict: three blocking defects, all in Task 12 (the ask-net migration). Three more are real but non-blocking, and two are minor.

The T1 card's line numbers for the plan (for example "tasklist:149") do not match the file on disk. I cite lines I Read in the file as it is now.

## What I checked

I Read all of the plan (lines 60-224) and all of `source.md`. I also Read or grepped these repo files:
- `src/superclaude/cli/asks/net.py`
- `src/superclaude/cli/engine/state.py` (`locked` at :33, `write_atomic` at :65, `private_umask` at :109)
- `src/superclaude/cli/engine/allowlist.py` (`Policy` at :30, `check` at :47)
- `tests/asks/test_asks.py:525-644`
- `tests/engine/test_callsite_inventory.py:55-70` and `:430-503`
- `tests/engine/test_callsite_static.py:20-110`
- `tests/cli/test_cli_registration.py`
- `tests/skills/test_worker_contract.py:2010`
- `tests/paid/harness.py` (greps)
- `src/superclaude/core/WORKER-CONTRACT.md` (heading and phrase greps only)

What held up:
- Citations: correct: `--fresh-session` only at `net.py:44` and `test_asks.py:573`, `bind_run` at `probes.py:482`, `discover_project_run` at `relay.py:244`, the roster comment "(20)" at `test_cli_registration.py:31`, and the contract test at `test_worker_contract.py:2010`.
- Plan gate rules: no checkbox or numbered lines, and each REQ id appears only on a `Covers:` line inside a task body.
- Dependency order: no forward dependencies.
- Coverage: all five REQ ids are covered.
- Scan scope: the new `coord_standing` package sits outside every directory the call-site tests scan (`test_callsite_inventory.py:55-57` and `:447`; `test_callsite_static.py:29-31`). Its Orca policy is therefore enforced only by its own Task 10 test. That is acceptable, but the plan does not say so.

## Findings

F1 (blocking, unpassable check). Task 12 says `--migrate` "recreates the job" and "a disabled job stays disabled" (plan:186, :192). Task 11 also says the job stays `enabled: false` (plan:173). `create_args` hard-codes `"--enabled"` (`src/superclaude/cli/asks/net.py:52`). Three tests pin it: `tests/asks/test_asks.py:573`, `tests/asks/test_sentinel_pins.py:155` and `tests/engine/test_allowlist_asks.py:120`. The existing `FakeOrca` creates every row as `enabled: True` (`tests/asks/test_asks.py:552`). A recreate through `create_args` therefore switches a disabled job on. The plan neither drops or conditions `--enabled` nor adds a step that disables the job afterwards. Which of those to do is a decision, and it changes an argv three existing tests pin.

F2 (blocking, contradiction and ambiguity). Task 12 asks `install_net` to "report the existing job's `reuseSession` value" and to keep `exists` and `enabled` (plan:186). It also requires four existing tests to pass unchanged (plan:193). Those tests compare the whole returned dict: `{"status": "exists", "enabled": True}` at `tests/asks/test_asks.py:563-566` and `{"status": "exists", "enabled": False}` at `:596`. Their fake rows have no `reuseSession` key (`:552`, `:595`). The plan does not say what a missing key means. If it counts as false, the existing tests get `needs-migration` and fail. If the status stays `exists`, the dict must not gain a key. `source.md:208` says the field name and the Orca verbs are unverified. If the real `automations list` does not carry the field, every real job is either always flagged or never flagged. The plan should state the missing-key rule, and whether `reuseSession` is added to the `exists` dict.

F3 (blocking, unpassable check, partly inferred). Task 12 says to add the migration argv to `ASK_CONTROL` while keeping `test_every_harness_orca_argv_is_known_and_none_fits_a_checked_ask_policy` true (plan:186). The only verb the plan names is `automations remove` (harness at `tests/paid/harness.py:618`). That test asserts that no ask policy admits any harness argv, except `("automations","list","--json")` for the `control` policy (`tests/engine/test_callsite_inventory.py:498-502`). It also requires the pair `("automations","remove")` to be present among the harness argvs (`:490`). A control template for `automations remove <id>` would likely admit the harness argv. [INFERRED: I did not Read `harness_orca_argvs` or `shape_ok`, so I do not know how the id token is represented.] If the verb is `remove`, the plan's two instructions cannot both hold. The plan needs a decision: edit that test, put the argv in a separate policy, or use a different verb.

F4 (MAJOR, non-blocking, contradiction). Task 5 calls the answer function "A pure function: it writes nothing" (plan:87). Its acceptance check asserts no file write (plan:95). The same function, per Task 4 (plan:72), writes the record on a first-seen `keep`. Task 6 then extends "the decision step" so `wait` and `ambiguous` write `waiting_since` and `last_alert` (plan:101). Task 5's no-write assertion cannot stay true after Task 6 unless the state writes live in a wrapper or in `waiting.py`. The plan offers `waiting.py` only as an option. The plan should say that the pure part and the writing part are separate.

F5 (MAJOR, non-blocking, ambiguity). Task 8's `record` and `clear` list only `--repo`, `--session`, `--force`, `--record` and `--marker` (plan:131). `decide` also takes `--state-dir`, `--tab-records-dir` and `--projects-dir`. `record` must find a saved conversation "for the Coordinator folder", and `--repo` alone cannot name that folder. The plan does not say whether to use the by-name pattern. The tests in plan:136-137 need to point the state dir, the projects dir and the lock file at temporary paths. The plan gives no option or environment override for the lock path, so the implementer has to guess; monkeypatching `HOME` is the likely route.

F6 (MAJOR, non-blocking, ambiguity). Task 4 gives two rules that both match one input (plan:72). With no record, more than one connected terminal gives `ambiguous`. With no record, a connected terminal that has no match gives `unknown`. Two terminals where one is unmatched satisfy both. Task 4 states only "unreadable input first" as its order. The parametrized order test (plan:94) lists "unknown, then connected-terminal rules" and does not order the rules inside that group. `source.md:325` (M-c) asked for one order for overlapping answers.

F7 (MINOR). Task 9's `--help` check for `owned` (plan:149) is deferred to "Task 10 extends it". Task 10's acceptance (plan:164-167) has no `--help` check, so nothing verifies it. Tasks 9 and 10 depend only on Task 7, so their order is not enforced either.

F8 (MINOR). `source.md:196` says the case-sensitive title test that misses `COORD-Ironclaude-2` is "listed as a follow-up in the report". Task 14's content list (plan:215) does not include it, so it may never reach the Coder coordinator.

## Recommendations

- F1: state how a recreated job stays disabled. Either change `create_args` and update the three pins, or add a disable step after the recreate.
- F2: state that a missing `reuseSession` key keeps `exists`, and that the `exists` dict is byte-equal to today's. Add `reuseSession` to the result only on `needs-migration`.
- F3: name where the removal argv goes so that `test_callsite_inventory.py:484-502` stays true, or say that test is edited.
- F4: split the record and state writes from the pure answer function, and say so in Tasks 5 and 6.
- F5: give `record` and `clear` the same directory options as `decide`. Name how the Coordinator folder is found without `--worktree-path`, and how a test points the lock file elsewhere.
- F6: add one explicit order for the no-record connected-terminal cases to Task 4, and add it to the order test.
- F7: move the `owned` `--help` check to Task 10's acceptance.
- F8: add the follow-up to Task 14's content list.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 --migrate must recreate the job yet keep a disabled job disabled, but create_args hard-codes --enabled (pinned by 3 tests) and the plan neither changes it nor adds a disable step.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":186,"line_end":192,"quote":"a job with `reuseSession: false` is recreated with `--reuse-session` and its `enabled` value is not changed to true"},{"role":"plan","path":"src/superclaude/cli/asks/net.py","line_start":52,"line_end":52,"quote":"\"--enabled\","},{"role":"plan","path":"tests/asks/test_asks.py","line_start":573,"line_end":573},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md","line_start":209,"line_end":209}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 12 reports reuseSession and returns needs-migration when false but never says what a missing key means; existing tests compare the whole exists dict on rows with no such key, so either reading breaks a stated check.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":186,"line_end":193},{"role":"plan","path":"tests/asks/test_asks.py","line_start":563,"line_end":566,"quote":"\"status\": \"exists\","},{"role":"plan","path":"tests/asks/test_asks.py","line_start":596,"line_end":596},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md","line_start":208,"line_end":208}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 adds the migration argv to ASK_CONTROL while keeping the harness test true, but that test forbids any ask policy admitting the harness's `automations remove` (inferred: a control template for it would admit that argv).","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":186,"line_end":186},{"role":"plan","path":"tests/engine/test_callsite_inventory.py","line_start":496,"line_end":502,"quote":"assert admitted in ([], [\"control\"]), (argv, admitted)"},{"role":"plan","path":"tests/paid/harness.py","line_start":618,"line_end":618,"quote":"self.orca.call(\"automations\", \"remove\", self.net_id)"}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 5 says the answer function writes nothing and asserts no file write, but Task 4 writes the record in it and Task 6 adds state-file writes to the same decision step, so Task 5's check can fail once Task 6 lands.","refs":["REQ-1399002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":87,"line_end":87,"quote":"A pure function: it writes nothing"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":95,"line_end":95},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":72,"line_end":72},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":101,"line_end":101}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 8 gives record and clear no state-dir, projects-dir or lock-path options and no way to find the Coordinator folder from --repo alone, so its tests and the saved-conversation check leave the implementer guessing.","refs":["REQ-1399003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":131,"line_end":131},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":136,"line_end":137},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":117,"line_end":117}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 leaves the order unstated between 'more than one connected terminal gives ambiguous' and 'a connected terminal with no match gives unknown' when no record exists; the pinned order test does not order rules inside the connected-terminal group.","refs":["REQ-1399001","REQ-1399002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":72,"line_end":72},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":94,"line_end":94},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md","line_start":325,"line_end":325}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 9 defers the --help check for owned to Task 10, but Task 10's acceptance has no such check, and both tasks depend only on Task 7, so nothing verifies it.","refs":["REQ-1399003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":149,"line_end":149},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":164,"line_end":167}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The spec's follow-up that the script's case-sensitive title test misses COORD-Ironclaude-2 is not in Task 14's content list, so it may never reach the Coder coordinator.","refs":["REQ-1399005"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md","line_start":196,"line_end":196},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":215,"line_end":215}]}
```

reviewer_model_self_report: claude-gw-tier1b (Claude, run through the gateway as "claude-gw-tier1b[1m]").

Not checked: the lines of the plan before line 60 (Tasks 1-2), `harness_orca_argvs` and `shape_ok` (so F3's shape match is inferred), and the bodies of `tests/skills/test_worker_contract.py` beyond line 2010 (Task 13's `RULE_PHRASES` mechanics). Nothing was run.
