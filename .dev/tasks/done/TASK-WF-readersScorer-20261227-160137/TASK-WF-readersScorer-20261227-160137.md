---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-readersScorer-20261227-160137
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Proof checks runner, part 05: blind readers and scorer

Source: ./source.md
Goal: `.dev/eval-workspaces/exp-proof-checks/` can put items in front of blind readers through a passed-in caller, decide each location, and print PASS, FAIL or incomplete with every line of each check's pass rule.

## Constraints

- Change only files under `.dev/eval-workspaces/exp-proof-checks/`. Nothing under `src/`, `tests/`, `plugins/` or `.claude/`.
- No model call, no network, no freeze of a real check, no scored run. No real caller is written here: every caller in this part is a fake in a test.
- At most 750 changed lines of hand-written code and tests; stop and report before going over.
- Run only this folder's tests (`uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q`). Write each new test and see it fail before the code that passes it.
- The existing tests of the folder keep passing unchanged, except `test_nothing_is_imported_unless_the_frozen_files_match` in `tests/test_proof.py`, which Task 3 changes.

## Phase 1: The readers

## Task 1: Packets, seats, reply checks and deciding in readers.py

Add `.dev/eval-workspaces/exp-proof-checks/readers.py` and `prompts/reader.md`. `prompts/reader.md` asks two questions for each item. `real`: is this a real problem, judged against the item's `meaning`? `caught`: was this problem named in the item's `history` (pull request text, commit messages, review comments) before the merge? A yes copies the naming words exactly into `quote`. It asks for the JSON reply only (B1).

An item is a dict `{"id", "case", "shown", "description", "meaning", "history" (string or None), "control" (None, "real" or "harmless")}`. A location is an item with no control; its id is unique.

`seats(rule)` returns the four model ids of `rules/shared.json` `readers` (first, second, third, stand_in) and raises `ValueError` when two or more of them are large (a model is small only when its id names flash, ember, luna or haiku) or any names glm or opus.

`packets(check, locations, controls, rule)` puts locations in hash order (`runner_env.seeded("1672-<check>", ids)`), up to `flags_per_packet` per packet, and adds to each packet one real and one harmless control, taken in turn from each pool in hash order. It raises `ValueError` when either pool has fewer than 5 controls. It passes `shown`, `description`, `meaning` and `history` of every item through `superclaude.cli.evidence.secrets.redact` first. The text of a packet is `prompts/reader.md` followed by the items numbered from 1 in hash order, each with those four redacted fields; it adds no id, no case, no check name, no control answer and no word saying a script raised an item.

The reply is JSON `{"items": [{"n", "real" ("yes" or "no"), "caught" ("yes" or "no"), "quote", "reason"}]}`. It is rejected when it is not readable JSON, an item number is missing, a value is neither yes nor no, a control's `real` differs from its known answer, or the served model is not the one asked. A reason longer than 500 characters is cut, never a rejection. A `caught` yes counts only when the quote is not empty and is found word for word (runs of whitespace taken as one space) in that item's redacted history; otherwise it is no.

`read(check, locations, controls, rule, call, out)` uses the caller `call(model, prompt)` returning `{"text", "served", "tokens_in", "tokens_out", "usd"}`. `read` calls `seats(rule)` before its first call (B4). It first sends one control-only packet to each of the four seats. A rejected reply is sent once more to the same model, then once to the stand-in; the stand-in's accepted answers count as the answers of the seat it replaced. When a control-only packet ends rejected, `read` raises `ValueError` naming the seat and sends nothing more. Every location packet goes to first and second; locations on which their `real` answers differ are packed again for third. A location packet that ends rejected leaves its items unread for that seat. Every call appends one line to `out` (JSON lines): seat, model asked, model served, item ids, accepted, rejection reason, reply text, tokens in and out, USD. It refuses an `out` that exists. Before a call that would exceed `calls_max` calls, or when the USD spent has reached `usd_max`, it raises `ValueError` naming the calls made, the USD spent and the packets still to send.

`decide(locations, answers)` is a pure function of the locations and the accepted answers: `real` needs two matching answers among first, second and third, else the location is unresolved; `caught` is yes when first or second has a found quote. Each location gets one class: `new` (real, not caught), `caught` (real and caught), `unknown` (real, history None), `false_alarm` (not real, or unresolved), and `unread` true when it is unresolved because a seat's answer is missing. `read` returns a list of `{"id", "case", "class", "unread"}` and writes it to the file named like `out` with `.replies.jsonl` replaced by `.locations.json`.

Acceptance criteria:
- `prompts/reader.md` holds both questions and the reply shape (B1).
- With a fake caller and items whose own text holds none of these, no packet text holds a check name, the word `control` or `script`, an item id or a case id.
- A packet holds at most 6 locations plus one real and one harmless control, in the same order every run; fewer than 5 real or 5 harmless controls raises.
- A reply with a wrong control, unreadable JSON, a missing item or another served model is sent to the same model once more and then to the stand-in. A stand-in answer counts for the replaced seat. When the stand-in is also rejected on a location packet, the locations end as `false_alarm` with `unread` true; on a control-only packet `read` raises and calls nothing more.
- A quote that is not in the history gives `new`, one found quote from either reader gives `caught`, history None gives `unknown`, a disagreement is settled by third, and third is not asked about locations on which the first two agree.
- Two `real` no answers give `false_alarm` with `unread` false. A found quote from the third reader alone does not give `caught` (B3).
- A made-up token-shaped secret in each of `shown`, `description`, `meaning` and `history` appears in no packet text and not in `out` when the fake reader does not repeat it. A quote copied from the redacted history, its redaction marker included, counts as found (B2).
- `seats` refuses two large models, a GLM id and an Opus id, and accepts the four ids of `rules/shared.json`; `read` with a refused seat raises and makes no call (B4).
- The call ceiling and the USD ceiling each stop the run before the next call with the size still needed; the first four calls are the control-only packets; an existing `out` is refused; each line of `out` holds the fields named above; a reason over 500 characters is cut and the reply accepted.

## Phase 2: The scorer

## Task 2: Pass lines, verdict words and report in score.py, with the rule values

Depends on: Task 1

Add `.dev/eval-workspaces/exp-proof-checks/score.py`, reading rows (the row shape of `common.write_row`), decided locations of Task 1, scored ids and a rule dict; it calls no model and reads no other file.

`score(check, rows, locations, scored_ids, rule, figures=None, rerun=False)` returns `{"verdict", "label", "lines": [{"name", "figure", "limit", "ok"}], "notes": [...]}`. Required rule values, each raising `ValueError` with its name when absent, with no default in code: `weaker_tests`: `problems_min`, `false_alarm_max_percent`, `unread_max_percent`, `left_out_max_percent`, `case_seconds_below`, `coverage`. `hook_replay`: the same and `case_seconds_below_by_hook`. `fix_removed`: the first four, `plants_caught_min`, `median_seconds_max`. `repro_first`: `left_out_max_percent`, `correct_repro_min`, `root_cause_lead_min`, `replacements_max`.

Lines. `weaker_tests` and `hook_replay`: distinct changes with at least one `new` location at least `problems_min`, where the change is the part of the case id after `@`, or the whole id without one; `false_alarms * 100 <= false_alarm_max_percent * locations`; every scored row with state `ok` has `seconds` below `case_seconds_below`, or below the value `case_seconds_below_by_hook` gives for the part of its case id before `@`. `fix_removed`: the first two lines, `figures["plants_caught"]` at least `plants_caught_min`, `figures["median_added_seconds"]` at most `median_seconds_max`. `repro_first`: `figures["correct_repro_b"]` at least `correct_repro_min`, `figures["root_cause_b"] - figures["root_cause_a"]` at least `root_cause_lead_min`. A needed figure that is absent raises `ValueError`.

Words. `left_out` is the number of scored ids that have at least one row and no `ok` row. `incomplete` when there is no control row or one is not `ok`, a scored id has no row, `left_out * 100 > left_out_max_percent * len(scored_ids)`, or `unread * 100 > unread_max_percent * locations`; for `repro_first` also when `figures["replacements"]` exceeds `replacements_max`. For `repro_first`, `figures["replaced"]` maps each replaced scored id to its replacement, and the scorer swaps them in `scored_ids` before counting left-out and missing rows (B7). One exception, for `repro_first`: when `figures["wrong_repro_b"]` exceeds `len(scored_ids) - correct_repro_min`, the run stopped early, scored ids without a row are no shortfall and the verdict is `FAIL`. Otherwise `PASS` when every line is ok, else `FAIL`. With `rerun` true an `incomplete` result becomes `FAIL` with label `not shown` and the shortfall in `notes`.

Report. `report(result, check, rule)` returns text holding the word, the label, every line with its figure, limit and result, the rule's `coverage` text when it has one, the notes, and, for checks with a false-alarm line, one information line with the verdict under "at most 1 false alarm when fewer than 10 locations".

Add to `rules/weaker_tests.json`: `coverage` (what the check does and does not read, from its `PLAN.md`); it already holds `case_seconds_below`. Add to `rules/hook_replay.json`: `case_seconds_below` 60, `case_seconds_below_by_hook` `{"launch-level-guard.sh": 300}` (coordinator ruling, decide run 20261227T144937Z-1672-case-time) and `coverage`: before-and-after cases exist for three hooks (launch guard, worktree-agent, job identity); bare-python and detached-background have only a creation each, which is not scored.

Acceptance criteria:
- Made-up result sets give `PASS`, `FAIL` and `incomplete`, and the report of each holds every line of that check's rule, for each of the four checks; checks 3 and 4 print their coverage text and the information line.
- False alarms 1 of 9 fail, 1 of 10 pass, 2 of 19 fail, 2 of 20 pass, 0 of 0 passes.
- For each check and each of its lines, a result set that misses only that line reads `FAIL`, and a figure exactly at its limit passes (the time-per-case line is `below`, so exactly at the limit fails) (B6).
- Many `new` locations of one case, and two hook cases of one commit, count once toward the problems line.
- More than 10% of scored ids with only broken rows gives `incomplete`; a broken row followed by an `ok` row does not count; no control row gives `incomplete`.
- A control row that is not `ok` gives `incomplete`. 2 unread of 19 locations gives `incomplete` and 2 of 20 does not. 3 replacements in check 2 gives `incomplete` (B5).
- A check 2 run stopped by its wrong reproductions reads `FAIL`, not `incomplete`.
- A check 2 result with 2 replaced bugs and all lines met reads `PASS` (B7).
- Removing any required rule value of any check raises, naming it.
- A launch-guard case of 200 seconds passes the time line, and a worktree-hook case of 61 seconds fails it.
- An `incomplete` result with `rerun` true reads `FAIL`, `not shown`, and its notes name the shortfall (B5).
- The existing `hook_replay` and `weaker_tests` tests pass unchanged.

## Phase 3: The commands

## Task 3: score and report in proof.py

Depends on: Task 2

In `.dev/eval-workspaces/exp-proof-checks/proof.py`, `score` and `report` take a new flag `--rerun`, keep the existing order (`common.verify`, then the check module is imported) and replace the "not written" answer for those two commands. `proof.py` imports `score` at its top, beside `common`. `score` reads `results/<check>.jsonl` (rows whose `freeze` is `<check>-<round>`, roles `scored` and `control`), `results/<check>.round<round>.locations.json` (not needed for `repro_first`), the scored ids of `<check>/cases.json` and the merged rules `rules/shared.json` and `rules/<check>.json`, calls `score.score`, writes `results/<check>.round<round>.verdict.json` and prints the word. `report` computes the same, prints `score.report` text and the freeze id, and runs `common.verify` again at the end. A missing input file stops with its name. `read` and `run` keep answering "not written". `figures` for checks 1 and 2 are read from `results/<check>.round<round>.figures.json` when the file exists.

In `tests/test_proof.py`, the named test keeps its freeze checks for all four commands; at its last step `run` and `read` still expect "not written", and `score` and `report` expect exit 1 naming a missing input file, with the check module loaded.

Acceptance criteria:
- With a made-up root holding frozen files, rows, decided locations and cases, `score` prints the word and writes the verdict file, `report` prints every line and the freeze id, and `--rerun` turns an incomplete result into `FAIL`, `not shown`; a changed frozen file stops both before they read results.
- Running `score` twice on the same saved files gives the same verdict file, with no caller involved.
- A missing locations file stops with its path; `read` still answers "not written".
- The folder tests pass in under 60 seconds; `uv run ruff check .dev/eval-workspaces/exp-proof-checks --no-force-exclude` and `make lint` pass.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-proof-checks/proof.py:13
