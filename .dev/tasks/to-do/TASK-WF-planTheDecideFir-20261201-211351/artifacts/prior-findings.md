# Re-review of the regenerated plan (scope: changed lines plus prior blockers)

Reviewer: `reflect-reviewer` agent (opus alias), read-only. Candidate: `.dev/tasks/to-do/TASK-WF-planTheDecideFir-20261201-210207/TASK-WF-planTheDecideFir-20261201-210207.md`. Baseline: `.dev/tasks/archive/TASK-WF-planTheDecideFir-20261201-200523/TASK-WF-planTheDecideFir-20261201-200523.md`. Diff supplied: `./plan.diff` (the output of `diff -w baseline candidate`). Prior review: `.dev/reflect/pre-TASK-WF-planTheDecideFir-20261201-200523-20261201201439/adversarial/adversarial/merged-verdict.md`. This is a scoped re-review, not a full reflect run of the new plan: the plan was not put through the three-reviewer ensemble and the adversarial merge again. Line numbers below are the reviewer's, taken from the candidate file as it was when read.

Verdict: the plan does not pass. 10 of 13 prior blockers resolved, 3 open; 2 new blocking findings.

## Prior blockers

| Id | Status | Reasoning and candidate quote |
|---|---|---|
| M-01 | resolved | l.266 "whose frozen baseline is the single-judge configuration named for `claude-sonnet-5-5` with all five roles on `claude-sonnet-5-5`" (Task 21 and the Constraints rule at l.21) |
| M-02 | open | l.277 "ATTRIBUTED-WEAK for a tier-id request ... UNKNOWN otherwise". Tier-id requests are now handled (model-aliases.md:196 and :200; proxy lines :689-719). But the frozen baseline uses `claude-sonnet-5-5`: Claude models keep their own id with no `claude-gw-` alias (models.py:342-343, :370), and the proxy writes a REQUEST line only for `claude-gw-` names (:696-706). So every Sonnet, Opus and Haiku row is neither ATTRIBUTED nor ATTRIBUTED-WEAK; those rows become UNKNOWN, then INVALID, and Task 25 (l.313) leaves them out of the ranking. The reason stated at l.21, that each call "holds its own REQUEST line", is false for them |
| M-03 | resolved | l.277 "The expected native identity is stored on the row apart from the requested picker id." |
| M-04 | resolved | l.289 "every eval launch sets `reviewer_profile=True`"; the named ClaudeProcess parameters exist (process.py:87-102); the reviewer profile drops both flags (:150-154); acceptance l.292 tests the built reader command |
| M-05 | resolved | l.21 "Ranked eval calls run one at a time"; applied in Tasks 23 and 24 (l.289, l.301) |
| M-06 | open | l.67 "Start this task only on the branch that `./artifacts/engine-pr-handoff.md` names." The handoff names the branches of the two engine pull requests (l.54), which conflicts with l.22 "start on a branch created after the coordinator reports"; followed as written, Decide code lands on an engine pull-request branch. No step creates the separate branches |
| M-07 | resolved | l.253 add `"decide"` to `_POST_REFRESH_ADDITIONS` in `tests/recommend/test_routing_refresh.py`; sufficient: only line 662 compares with shipped commands; `_OTHER_COMMANDS` in test_how_we_work_routing_table.py:27-37 pins the guide's own list; test_cli_install.py:457-461 checks baseline files only |
| M-08 | resolved | l.277 "and `input_sha256` (the digest of the exact bytes given to the agent" |
| M-09 | resolved | l.183 "No owner-origin source was supplied, so no premise carries an owner label." and Task 13 `owner_origin_supplied` |
| M-10 | resolved | l.313 "never the tier file `classes` map"; vendor field from Task 21 |
| M-11 | open | l.193 "the five-card pack (the five exemplar cards rendered into one `pack.md`". The exemplar is rebuilt from the spec (l.20); a rebuilt synthetic exemplar is not a real five-card pack (spec l.374), and the test set lists the same cards twice |
| M-12 | resolved | l.277 "two subcommands, `models-append` and `models-attribute`"; the skill calls them (l.241) |
| M-13 | resolved | l.269 "each of the other ten stage-one configurations resolves to the frozen baseline with only the judge role changed" |

## New findings

- N-01, Blocking (Decision). Task 21 acceptance. l.270 "checks each against the output of `assign_aliases`". `assign_aliases` skips Claude models (models.py:370), so `claude-sonnet-5-5`, `claude-opus-5-5` and `claude-haiku-5-5` have no entry to compare against and the check cannot pass as written. Same root cause as M-02.
- N-02, Blocking (Missing). Production `/sc:decide` runs. l.171 "The call cap is enforced by the launcher of Task 23" and "written by the skill through the CLI". Task 23 is a module with no CLI command; spec l.372 says production runs on Route A; the skill reaches package code only through the CLI (l.23) and its stage list (l.241) has no cap check; no CLI command writes `producers.json`. In production nothing stops launches at the cap (spec l.459); the acceptance checks pass on stored fixtures.
- N-03, Medium. l.277 says the reader digest covers "the rendered card bytes plus the nine questions", l.159 records "the sha256 of the rendered card bytes"; the two cover different bytes and never match.
- N-04, Medium (consumer-unknown). l.289 describes "production fan-out and unranked runs" inside `dispatch.py` but restricts tools only for "every eval launch"; a production launch through this module would get permission bypass and all tools. No production caller exists today.
- N-05, Medium. l.22 "The executor of this plan stops after Task 3 until then." There is no halt or ledger form, no file for the coordinator's report, and Task 4's acceptance does not check that report; `/sc:implement` ignores `Depends on` and runs in document order (SKILL.md:97, :115), so a rerun goes straight into Task 4.
- N-06, Note. l.94 "OPEN, OPEN, SHRUNK and MOOT": the record's state is "OPEN, SHRUNK" (open-decisions.md:79), which reads as a repeated word when unquoted.
- N-07, Note. l.277 "the native model the tier file gives for the requested picker id": the tier file has no picker-id map (Task 21's `models` table does); the `[1m]` suffix stripping is still not mentioned.

## Other checks

Decided rules against tasks: the conflicts are the stop point against Task 4 (M-06) and the REQUEST-line reason (M-02). Task 22 attribution is correct for tier ids; the gap is Claude-named requests (M-02). Numbering runs 1 to 26 with no gaps; Task 21 depends on Task 18; Task 8 reaches Task 2 through 4, 3, 2.

Counts of the new findings: blocking 2, label_high 0, medium 3, note 2. Unresolved prior blockers: M-02, M-06, M-11. Open blockers in total: M-02, M-06, M-11, N-01, N-02 (5).

Not checked by the reviewer: no command was run, so quotes were not verified with `grep -nF`; whether the proxy's `named_fallback` writes a TIER line for Claude-named requests (does not change M-02).

## Orchestrator note on a possible fix

M-02 and N-01 share one fix (define how a Claude-named request is attributed and compared); M-06 and N-05 share one (a step that creates the two engine branches and a file where the coordinator records the merged or accepted pull requests, which Task 4 checks); M-11 needs the five-card pack described as synthetic in the Task 25 test set or a real pack supplied; N-02 needs a CLI subcommand for the launcher cap and `producers.json`. These are suggestions from the re-review and were not applied: the routing rule gave `escalate` after one regenerate.
