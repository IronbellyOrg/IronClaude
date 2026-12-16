<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (reviewer 1, analyzer persona, sonnet class) -->
<!-- Merge date: 2026-12-15T17:00:00Z -->
<!-- Source: Base (original) — reviewer header lines of the base card -->
persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5
model_observed: claude-gw-tier1b (self-reported by the reviewer)

# Reflect Reviewer 1 (analyzer): pre-execution audit card

<!-- Source: Base (original) — subject lines -->
Plan: `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md`
Spec: `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md`

<!-- Source: Base (original, modified) — verdict line aligned with the merged verdict (Change #9: three blocking findings, two in Task 12 and one in Task 11); the base's false sentence about the T1 card's plan line numbers is deleted per Change #7 (X-003: the T1 card's citations match the plan on disk) -->
Verdict: FAIL for the plan as written. Three blocking defects: two in Task 12 (the ask-net migration) and one in Task 11 (the session-flag search check). Five more are real but non-blocking (MAJOR), and two are minor. See "Merged verdict" below.

## What I checked

<!-- Source: Base (original) -->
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

<!-- Source: Base (original) -->
What held up:
- Citations: correct: `--fresh-session` only at `net.py:44` and `test_asks.py:573`, `bind_run` at `probes.py:482`, `discover_project_run` at `relay.py:244`, the roster comment "(20)" at `test_cli_registration.py:31`, and the contract test at `test_worker_contract.py:2010`.
- Plan gate rules: no checkbox or numbered lines, and each REQ id appears only on a `Covers:` line inside a task body.
- Dependency order: no forward dependencies.
- Coverage: all five REQ ids are covered.
- Scan scope: the new `coord_standing` package sits outside every directory the call-site tests scan (`test_callsite_inventory.py:55-57` and `:447`; `test_callsite_static.py:29-31`). Its Orca policy is therefore enforced only by its own Task 10 test. That is acceptable, but the plan does not say so.

## Findings

<!-- Source: Base (original, modified) — base F1, corrected per Change #4: two pins, not three (X-005, test_allowlist_asks.py:119-121 is not a pin); interaction effects added from INV-001, INV-002, INV-003 -->
F1 (blocking, unpassable check). Task 12 says `--migrate` "recreates the job" and "a disabled job stays disabled" (plan:186, :192). Task 11 also says the job stays `enabled: false` (plan:173). `create_args` hard-codes `"--enabled"` (`src/superclaude/cli/asks/net.py:52`). Two tests pin it: `tests/asks/test_asks.py:573` and `tests/asks/test_sentinel_pins.py:155`. The existing `FakeOrca` creates every row as `enabled: True` (`tests/asks/test_asks.py:552`). A recreate through `create_args` therefore switches a disabled job on. The plan neither drops or conditions `--enabled` nor adds a step that disables the job afterwards.

Neither obvious fix works on its own (the fault-finder's findings):
- Changing `create_args` is more than a pin update. `ASK_CONTROL` takes its only create template from `net.create_args("<workspace>")` (`policy.py:29-32`), and `tests/engine/test_allowlist_asks.py:106-108` asserts exactly one create template, so a second, disabled create shape breaks `tests/engine/`, which plan:193 requires to pass. The paid harness also builds its job from `net.create_args(...)` (`tests/paid/harness.py:571`), and `tests/asks/test_sentinel_pins.py:155` pins `--enabled` on that shape, so the default must stay enabled; "update the pins" would silence that safeguard. A parameter whose default stays enabled avoids the harness problem, but the disabled shape still needs a stated place under the one-template rule.
- A disable step after the recreate leaves a window. The recreate still goes through `create_args`, which ends in `--enabled`, and the job's trigger is `*/5 * * * *` (`net.py:18`), so the job can fire before the disable call. A failed disable leaves it on, against `source.md:209`. The disable verb is unverified (`source.md:208`).

Which route to take is a decision, and it changes an argv two existing tests pin.

<!-- Source: Base (original, modified) — base F2, completed per Change #5 with INV-005 (real list reply may lack the field) and INV-006 (missing `enabled` value) -->
F2 (blocking, contradiction and ambiguity). Task 12 asks `install_net` to "report the existing job's `reuseSession` value" and to keep `exists` and `enabled` (plan:186). It also requires four existing tests to pass unchanged (plan:193). Those tests compare the whole returned dict: `{"status": "exists", "enabled": True}` at `tests/asks/test_asks.py:563-566` and `{"status": "exists", "enabled": False}` at `:596`. Their fake rows have no `reuseSession` key (`:552`, `:595`). The plan does not say what a missing key means. If it counts as false, the existing tests get `needs-migration` and fail. If the status stays `exists`, the dict must not gain a key. `source.md:208` says the field name and the Orca verbs are unverified. If the real `automations list` does not carry the field, every real job is either always flagged or never flagged.

Two further gaps (the fault-finder's findings):
- Under the rule "a missing key keeps `exists`", if the real list reply has no `reuseSession` field, every real job reports `exists`, the migration never fires, and every test passes while the requirement is unmet. Plan:186 only reads `orca automations --help`, for the verbs.
- `install_net` returns `existing.get("enabled")`, which can be `None` (`net.py:88`); `tests/asks/test_asks.py:609` uses a row with no `enabled` key. Plan:192 does not say what happens when `enabled` is missing or `reuseSession` is not a boolean.

The plan should state the missing-key rule and whether `reuseSession` is added to the `exists` dict, confirm the field name in one real `automations list` reply, and refuse to migrate when `enabled` or `reuseSession` is missing or not a boolean.

<!-- Source: Variant 2, Deviations row F1 and Finding details F1 — merged per Change #1 (U-009, C-005; conceded by Variant 1 in round2-rebuttal-1.md section 1; re-read by the fault-finder, INV-013); search-scope conditions added from INV-004 -->
F3 (blocking, unpassable check). Task 11 tells the implementer to prove that the generated arguments do not contain `--fresh-session`, the old flag that starts a fresh session (plan:173, :179). Its acceptance then requires a search of `src/` and `tests/` to find no `fresh-session` text (plan:180). The obvious test, `assert "--fresh-session" not in argv`, contains that text, so it fails the search. The check does not tell a forbidden production argument from a test proving its absence, and the plan offers no way out. The plan must choose one of two fixes: limit the search to production use, or require an assertion on the complete expected argument list, which never names the old flag.

Whichever fix is chosen (the fault-finder's findings, INV-004):
- The search must still cover the text Tasks 12 and 13 write. `src/superclaude/core/WORKER-CONTRACT.md`, which Task 13 edits (plan:202), sits under `src/`.
- Keep the literal hyphenated string `fresh-session` as the pattern. Today it hits only `net.py:44` and `tests/asks/test_asks.py:573`. A looser pattern would hit unrelated lines such as `tests/asks/test_run_discovery.py:380` and `tests/lifecycle/test_launch_paths.py:281`, which use another spelling.

<!-- Source: Base (original, modified) — base F3, re-graded MAJOR non-blocking per Change #6 (both advocates, round2-rebuttal-1.md section 4 and round2-rebuttal-2.md section 4); conditions added from INV-007 and INV-008; the inferred shape match is replaced by the fault-finder's reading of `shape_ok` -->
F4 (MAJOR, non-blocking, unpassable check under conditions). Task 12 says to add the migration argv to `ASK_CONTROL` while keeping `test_every_harness_orca_argv_is_known_and_none_fits_a_checked_ask_policy` true (plan:186). The only verb the plan names is `automations remove` (harness at `tests/paid/harness.py:618`). That test asserts that no ask policy admits any harness argv, except `("automations","list","--json")` for the `control` policy (`tests/engine/test_callsite_inventory.py:498-502`). It also requires the pair `("automations","remove")` to be present among the harness argvs (`:490`).

- The shape match that the base card only inferred is confirmed by the fault-finder: `shape_ok` uses `re.fullmatch` (`tests/engine/callsites.py:197`), so the `[^-].*` pattern (`policy.py:31`) admits the harness token `<arg>` and breaks `tests/engine/test_callsite_inventory.py:498-502`.
- A control entry with a strict id pattern would not admit `<arg>`, so both instructions at plan:186 can hold. That is why this finding is not blocking.
- `tests/engine/test_allowlist_asks.py:123` requires the control policy to refuse `["automations","remove","--id","x","--json"]`. Task 12's list of tests to keep true (plan:186) does not name it.
- The recreate is a remove then a create, not one operation: a failed create after the remove deletes the safety-net job.

It becomes blocking if Orca's remove takes `--id` (then any id pattern that accepts `x` fails `test_allowlist_asks.py:123`) or if Orca's ids have no fixed format (then no strict pattern can be written). The real verb shape is unverified (`source.md:208`).

<!-- Source: Base (original, modified) — base F4 merged with Variant 2 F2 per Change #2 (C-004 both-valid; X-001 won by Variant 1: MAJOR, not blocking; Variant 2 conceded in round2-rebuttal-2.md section 1); one remedy settled per INV-012 -->
F5 (MAJOR, non-blocking, contradiction). Task 5 calls the answer function "A pure function: it writes nothing" (plan:87). Its acceptance check asserts no file write (plan:95). The same function, per Task 4 (plan:72, :77), writes the record on a first-seen `keep`. Task 6 then extends "the decision step" so `wait` and `ambiguous` write `waiting_since` and `last_alert` (plan:101-107). The plan does not say which callable stays write-free and which owns the writes.

It is passable, which is why it is not blocking. Task 5's test feeds only inputs with no connected terminal, where the first-seen write never fires. Task 6 offers "a small `waiting.py` it imports" (plan:101), where the waiting-state writes can live. If those writes go inside the answer function instead, Task 5's cases that end in `wait` or `ambiguous` fail, and Task 9 re-runs all of `tests/cli/` (plan:150).

One remedy: the answer function stays write-free except the first-seen record write that Task 4 requires, and the waiting state is written by a separate step. Say so in Tasks 5 and 6. The remedy decides how Task 4's checks (plan:77, :81) and Task 10's "every answer case" test (plan:165) are written, so those checks must agree with it.

<!-- Source: Base (original) — base F5, renumbered F6 -->
F6 (MAJOR, non-blocking, ambiguity). Task 8's `record` and `clear` list only `--repo`, `--session`, `--force`, `--record` and `--marker` (plan:131). `decide` also takes `--state-dir`, `--tab-records-dir` and `--projects-dir`. `record` must find a saved conversation "for the Coordinator folder", and `--repo` alone cannot name that folder. The plan does not say whether to use the by-name pattern. The tests in plan:136-137 need to point the state dir, the projects dir and the lock file at temporary paths. The plan gives no option or environment override for the lock path, so the implementer has to guess; monkeypatching `HOME` is the likely route.

<!-- Source: Base (original) — base F6, renumbered F7 -->
F7 (MAJOR, non-blocking, ambiguity). Task 4 gives two rules that both match one input (plan:72). With no record, more than one connected terminal gives `ambiguous`. With no record, a connected terminal that has no match gives `unknown`. Two terminals where one is unmatched satisfy both. Task 4 states only "unreadable input first" as its order. The parametrized order test (plan:94) lists "unknown, then connected-terminal rules" and does not order the rules inside that group. `source.md:325` (M-c) asked for one order for overlapping answers.

<!-- Source: Variant 2, Deviations row F3 and Finding details F3 — merged per Change #3 (U-010, C-010; X-006 both-valid); the launch-safeguard overreach removed (X-006); boundary note from round2-rebuttal-1.md section 2 (X-006) -->
F8 (MAJOR, non-blocking, coverage accounting). The coverage matrix (`.dev/reflect/pre-TASK-WF-planSource-20261215-162652-20261215163331/artifacts/coverage-matrix.json`, rows at lines 18-440) omits requirement-bearing parts of the spec. Its five parsed rows and 34 inferred rows do not separately represent the command-input and output contract, failure handling, or several final review refinements. Unmapped spans include `source.md:133-160`, `:175-199`, `:323-324`, `:326` and `:328`. Some of these requirements are present in the plan. The defect is that the matrix does not account for them as distinct inferred requirements, so its coverage figure is not evidence of complete spec coverage; it is also not evidence that the plan lacks those behaviours. The spans at `source.md:193-199` are requirements on the interface document, which Task 14 carries (plan:215); a matrix row pointing them to Task 14 would not edit the Coder repository, so `source.md:3` is not breached.

<!-- Source: Base (original) — base F7, renumbered F9 -->
F9 (MINOR). Task 9's `--help` check for `owned` (plan:149) is deferred to "Task 10 extends it". Task 10's acceptance (plan:164-167) has no `--help` check, so nothing verifies it. Tasks 9 and 10 depend only on Task 7, so their order is not enforced either.

<!-- Source: Base (original) — base F8, renumbered F10 -->
F10 (MINOR). `source.md:196` says the case-sensitive title test that misses `COORD-Ironclaude-2` is "listed as a follow-up in the report". Task 14's content list (plan:215) does not include it, so it may never reach the Coder coordinator.

## Recommendations

<!-- Source: Base (original, modified) — renumbered to the merged F1-F10; F1 updated per Change #4 (two pins; one-template rule; enabled default), F2 per Change #5, F3 added per Change #1 (Variant 2 fix options), F4 per Change #6, F5 per Change #2 (single remedy), F8 added per Change #3 (no next action in Variant 2; matrix row note from round2-rebuttal-1.md X-006); F6, F7, F9, F10 are the base recommendations for base F5, F6, F7, F8 -->
- F1: state how a recreated job stays disabled. If `create_args` changes, give it a parameter whose default stays enabled (the paid harness at `tests/paid/harness.py:571` depends on it), keep the two pins, and say where the disabled create shape sits given that `ASK_CONTROL` allows exactly one create template (`tests/engine/test_allowlist_asks.py:106-108`). A disable step after the recreate is not enough on its own: the job can fire before it.
- F2: state that a missing `reuseSession` key keeps `exists`, and that the `exists` dict is byte-equal to today's. Add `reuseSession` to the result only on `needs-migration`. Confirm the field name in one real `automations list` reply, and refuse to migrate when `enabled` or `reuseSession` is missing or not a boolean.
- F3: reword the check at plan:180: either limit the search to production use, or require an assertion on the complete expected argument list. Keep the literal `fresh-session` pattern and keep the text Tasks 12 and 13 write in scope.
- F4: name where the removal argv goes so that `test_callsite_inventory.py:484-502` stays true, or say that test is edited. Add `tests/engine/test_allowlist_asks.py:123` to Task 12's list of tests to keep true, use a strict id pattern rather than `[^-].*`, and say how a failed create after the remove is handled.
- F5: say in Tasks 5 and 6 that the answer function stays write-free except the first-seen record write Task 4 requires, and that the waiting state is written by a separate step; align Task 4's checks (plan:77, :81) and Task 10's test (plan:165) with it.
- F6: give `record` and `clear` the same directory options as `decide`. Name how the Coordinator folder is found without `--worktree-path`, and how a test points the lock file elsewhere.
- F7: add one explicit order for the no-record connected-terminal cases to Task 4, and add it to the order test.
- F8: no plan change. The coverage matrix needs rows for the unmapped spans; a row may point the interface-document spans at Task 14.
- F9: move the `owned` `--help` check to Task 10's acceptance.
- F10: add the follow-up to Task 14's content list.

## Merged verdict

<!-- Source: Fault-finder sufficiency challenge (invariant-probe.md) and refactor-plan.md blocking rule — inserted per Change #9; counts per Change #8 -->
Verdict: FAIL for the plan as written.

Blocking rule (one rule for every finding, resolving INV-011): a finding is blocking when following the plan's text as written breaks a stated acceptance check or an existing test and the plan names no passing path. It is MAJOR when the plan names a passing path (an option it offers) or when the conflict depends on an unverified fact.

Blocking findings:
- F1: `--migrate` recreates the job through `create_args`, which hard-codes `--enabled`, so a disabled job is switched on.
- F2: the meaning of a missing `reuseSession` key is unstated, and existing tests compare the whole `exists` dict.
- F3: Task 11's required negative assertion fails its own repository-wide search check.

The fault-finder re-read `net.py:52`, `tests/asks/test_asks.py:552`, `:563-566`, `:596` and plan:173, :180; all three blocking findings hold, and the plan lines cited match the file on disk (INV-013).

Counts: ten findings. Three blocking (F1, F2, F3), five MAJOR non-blocking (F4 to F8), two MINOR (F9, F10). As contract counts: `finding_counts: {blocking: 3, label_high: 0, medium: 5, note: 2}`.

Fixing the three blocking findings is not enough for a passable plan. The plan's author must also resolve:
- The one-create-template rule: `tests/engine/test_allowlist_asks.py:106-108` allows exactly one create template in `ASK_CONTROL`, so the disabled create shape that F1 needs must have a stated place (INV-001).
- The real `reuseSession` field: confirm it in one real `automations list` reply; otherwise F2's missing-key rule passes every test while the migration never fires in production (INV-005).
- The removal argv: if Orca's remove takes `--id`, or Orca's ids have no fixed format, the removal argv conflicts with `tests/engine/test_allowlist_asks.py:123` or `tests/engine/test_callsite_inventory.py:498-502`, and F4 becomes blocking (INV-008).

Sources: this card merges reviewer 1's card (the base), reviewer 2's card (F3, part of F5, F8), the two debate rounds and the fault-finder's statements (INV-001 to INV-013). Facts that reviewer 1 did not Read are attributed in the finding text to the debate or the fault-finder. Nothing was run.

## Findings block

<!-- Source: Base (original, modified) — findings-v2 block rebuilt per Change #8: ten merged findings, blocking true only for F1-F3 (INV-009); citations reused from the base block and Variant 2's block, with the new citations named in Changes #1, #4, #5, #6 -->
```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 --migrate must recreate the job yet keep a disabled job disabled, but create_args hard-codes --enabled (pinned by 2 tests); ASK_CONTROL allows one create template, the paid harness needs the enabled default, and a later disable step leaves a window.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":186,"line_end":192,"quote":"a job with `reuseSession: false` is recreated with `--reuse-session` and its `enabled` value is not changed to true"},{"role":"plan","path":"src/superclaude/cli/asks/net.py","line_start":52,"line_end":52,"quote":"\"--enabled\","},{"role":"plan","path":"tests/asks/test_asks.py","line_start":573,"line_end":573},{"role":"plan","path":"tests/asks/test_sentinel_pins.py","line_start":155,"line_end":155},{"role":"plan","path":"tests/engine/test_allowlist_asks.py","line_start":106,"line_end":108},{"role":"plan","path":"src/superclaude/cli/asks/net.py","line_start":18,"line_end":18},{"role":"plan","path":"tests/paid/harness.py","line_start":571,"line_end":571},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md","line_start":209,"line_end":209}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 12 reports reuseSession and returns needs-migration when false but never says what a missing key or a missing enabled value means; existing tests compare the whole exists dict on rows with no such key, and the real list reply may lack the field.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":186,"line_end":193},{"role":"plan","path":"tests/asks/test_asks.py","line_start":563,"line_end":566,"quote":"\"status\": \"exists\","},{"role":"plan","path":"tests/asks/test_asks.py","line_start":596,"line_end":596},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md","line_start":208,"line_end":208},{"role":"plan","path":"src/superclaude/cli/asks/net.py","line_start":88,"line_end":88},{"role":"plan","path":"tests/asks/test_asks.py","line_start":609,"line_end":609}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 11 requires a test asserting --fresh-session is absent, but its acceptance search of src/ and tests/ must find no fresh-session text, so the obvious negative assertion fails the search and the plan offers no way out.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":173,"line_end":180},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":202,"line_end":202},{"role":"plan","path":"src/superclaude/cli/asks/net.py","line_start":44,"line_end":44},{"role":"plan","path":"tests/asks/test_run_discovery.py","line_start":380,"line_end":380},{"role":"plan","path":"tests/lifecycle/test_launch_paths.py","line_start":281,"line_end":281}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 adds the migration argv to ASK_CONTROL while keeping the harness inventory test true; a [^-].* id pattern admits the harness <arg>, test_allowlist_asks.py:123 refuses a --id remove, and the recreate is not atomic. Blocking if Orca's remove takes --id.","refs":["REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":186,"line_end":186},{"role":"plan","path":"tests/engine/test_callsite_inventory.py","line_start":496,"line_end":502,"quote":"assert admitted in ([], [\"control\"]), (argv, admitted)"},{"role":"plan","path":"tests/paid/harness.py","line_start":618,"line_end":618,"quote":"self.orca.call(\"automations\", \"remove\", self.net_id)"},{"role":"plan","path":"tests/engine/test_allowlist_asks.py","line_start":123,"line_end":123},{"role":"plan","path":"tests/engine/callsites.py","line_start":197,"line_end":197},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md","line_start":208,"line_end":208}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 5 calls the answer function pure and asserts no write, but Task 4 has it write the first-seen record and Task 6 adds waiting-state writes to the decision step; passable only if those writes sit in a separate step such as waiting.py, which the plan offers but does not require.","refs":["REQ-1399002","REQ-1399004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":87,"line_end":87,"quote":"A pure function: it writes nothing"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":95,"line_end":95},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":72,"line_end":77},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":101,"line_end":107},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":81,"line_end":81},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":165,"line_end":165}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 8 gives record and clear no state-dir, projects-dir or lock-path options and no way to find the Coordinator folder from --repo alone, so its tests and the saved-conversation check leave the implementer guessing.","refs":["REQ-1399003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":131,"line_end":131},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":136,"line_end":137},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":117,"line_end":117}]}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 leaves the order unstated between 'more than one connected terminal gives ambiguous' and 'a connected terminal with no match gives unknown' when no record exists; the pinned order test does not order rules inside the connected-terminal group.","refs":["REQ-1399001","REQ-1399002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":72,"line_end":72},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":94,"line_end":94},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md","line_start":325,"line_end":325}]}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The coverage matrix omits requirement-bearing spans of source.md (133-160, 175-199, 323-328), so its coverage figure does not show complete spec coverage; an accounting defect, not evidence that the plan lacks those behaviours.","refs":[],"citations":[{"role":"plan","path":".dev/reflect/pre-TASK-WF-planSource-20261215-162652-20261215163331/artifacts/coverage-matrix.json","line_start":18,"line_end":440},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md","line_start":133,"line_end":160},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md","line_start":175,"line_end":199},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md","line_start":323,"line_end":328}]}
{"id":"F9","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 9 defers the --help check for owned to Task 10, but Task 10's acceptance has no such check, and both tasks depend only on Task 7, so nothing verifies it.","refs":["REQ-1399003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":149,"line_end":149},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":164,"line_end":167}]}
{"id":"F10","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The spec's follow-up that the script's case-sensitive title test misses COORD-Ironclaude-2 is not in Task 14's content list, so it may never reach the Coder coordinator.","refs":["REQ-1399005"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md","line_start":196,"line_end":196},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md","line_start":215,"line_end":215}]}
```

<!-- Source: Base (original) and Variant 2 (original) — self-report lines copied from both sources; merge_sources line added per Change #8 -->
reviewer_model_self_report (variant-1): claude-gw-tier1b (Claude, run through the gateway as "claude-gw-tier1b[1m]").
reviewer_model_self_report (variant-2): claude-gw-tier2[1m] (environment-reported identifier; exact backend model not independently verified).
merge_sources: variant-1 (base), variant-2, debate rounds 1-2, invariant probe

<!-- Source: Base (original, modified) — F3 renumbered F4; the shape match is no longer only inferred (fault-finder INV-008); Tasks 1-2 disclosure kept per the "Changes NOT Being Made" row C-011 -->
Not checked: the lines of the plan before line 60 (Tasks 1-2), `harness_orca_argvs` (reviewer 1 did not Read it or `shape_ok`; F4's shape match rests on the fault-finder's reading of `shape_ok` at `tests/engine/callsites.py:197`), whether `orca automations remove` takes `--id`, and the bodies of `tests/skills/test_worker_contract.py` beyond line 2010 (Task 13's `RULE_PHRASES` mechanics). Nothing was run.
