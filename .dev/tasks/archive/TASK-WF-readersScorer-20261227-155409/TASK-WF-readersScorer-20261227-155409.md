---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-readersScorer-20261227-155409
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Proof checks runner, part 05: blind readers and scorer

Source: ./source.md
Goal: `.dev/eval-workspaces/exp-proof-checks/` can put items in front of blind readers through a passed-in caller, decide each location, and print PASS, FAIL or incomplete with every line of each check's pass rule.

## Constraints

- Change only files under `.dev/eval-workspaces/exp-proof-checks/`. Nothing under `src/`, `tests/`, `plugins/` or `.claude/`.
- No model call, no network, no freeze, no scored run. No real caller is written here: every caller in this part is a fake in a test.
- At most 750 changed lines of hand-written code and tests; stop and report before going over.
- Run only this folder's tests (`uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q`). Write each new test and see it fail before the code that passes it.
- The existing tests of the folder keep passing unchanged.

## Phase 1: The readers

## Task 1: Packets, seats, reply checks and deciding in readers.py

Add `.dev/eval-workspaces/exp-proof-checks/readers.py` and `prompts/reader.md`.

An item is a dict `{"id", "case", "shown", "description", "meaning", "history" (string or None), "control" (None, "real" or "harmless")}`. A location is an item with no control; its id is unique.

`seats(rule)` returns the four model ids of `rules/shared.json` `readers` (first, second, third, stand_in) and raises `ValueError` when two or more of them are large (a model is small only when its id names flash, ember, luna or haiku) or any names glm or opus.

`packets(check, locations, controls, rule)` puts locations in hash order (`runner_env.seeded("1672-<check>", ids)`), up to `flags_per_packet` per packet, and adds to each packet one real and one harmless control, taken in turn from each pool in hash order. It raises `ValueError` when either pool has fewer than 5 controls. The text of a packet is `prompts/reader.md` followed by the items numbered from 1 in hash order, each with its shown text, description, meaning and history; it holds no id, no case, no check name, no control answer and no word saying a script raised an item.

The reply is JSON `{"items": [{"n", "real" ("yes" or "no"), "caught" ("yes" or "no"), "quote", "reason"}]}`. It is rejected when it is not readable JSON, an item number is missing, a value is neither yes nor no, a control's `real` differs from its known answer, or the served model is not the one asked. A reason longer than 500 characters is cut, never a rejection. A `caught` yes counts only when the quote is not empty and is found word for word (runs of whitespace taken as one space) in that item's history; otherwise it is no.

`read(check, locations, controls, rule, call, out)` uses the caller `call(model, prompt)` returning `{"text", "served", "tokens_in", "tokens_out", "usd"}`. It first sends one control-only packet to each of the four seats. Every location packet goes to first and second; locations on which their `real` answers differ are packed again for third. A rejected reply is sent once more to the same model, then once to the stand-in; if that is rejected too, the packet's items are unread for that seat. Every call appends one line to `out` (JSON lines): seat, model asked, model served, item ids, accepted, rejection reason, reply text, tokens in and out, USD. It refuses an `out` that exists. Before a call that would exceed `calls_max` calls, or when the USD spent has reached `usd_max`, it raises `ValueError` naming the calls made, the USD spent and the packets still to send.

`decide(locations, answers)` is a pure function of the locations and the accepted answers: `real` needs two matching answers among first, second and third, else the location is unresolved; `caught` is yes when first or second has a found quote. Each location gets one class: `new` (real, not caught), `caught` (real and caught), `unknown` (real, history None), `false_alarm` (not real, or unresolved), and `unread` true when it is unresolved because a seat's answer is missing. `read` returns this result and writes it beside `out`.

Acceptance criteria:
- With a fake caller, no packet text holds a check name, the word `control`, an item id, or a known answer.
- A reply with a wrong control is sent to the same model once more and then to the stand-in; when the stand-in is also wrong, the locations are unread for that seat and end as `false_alarm` with `unread` true.
- A reply with a quote that is not in the history gives `new`, one found quote from either reader gives `caught`, history None gives `unknown`, a disagreement is settled by third, and third is not called when the first two agree.
- `seats` refuses two large models and a GLM id and accepts the four ids of `rules/shared.json`.
- The call ceiling and the USD ceiling each stop the run before the next call with the size still needed; the first four calls are the control-only packets; an existing `out` is refused.
- A too-long reason is cut and the reply accepted; a wrong served model is rejected.

## Phase 2: The scorer

## Task 2: Pass lines, verdict words and report in score.py, with the rule values

Depends on: Task 1

Add `.dev/eval-workspaces/exp-proof-checks/score.py`, reading rows (the row shape of `common.write_row`), decided locations of Task 1, and a rule dict; it calls no model and reads no other file.

`score(check, rows, locations, scored_ids, rule, figures=None, rerun=False)` returns `{"verdict", "label", "lines": [{"name", "figure", "limit", "ok"}], "notes": [...]}`. A required rule value that is absent raises `ValueError` naming it (use `common.load_rule` names or the same check on the dict); no value has a default in code.

Lines. Checks `weaker_tests` and `hook_replay`: distinct cases with at least one `new` location at least `problems_min`; `false_alarms * 100 <= false_alarm_max_percent * locations`; every scored row with state `ok` has `seconds` below `case_seconds_below`, or below the value `case_seconds_below_by_hook` gives for the hook file name before `@` in its case id. Check `fix_removed`: the first two lines, `figures["plants_caught"]` at least `plants_caught_min`, `figures["median_added_seconds"]` at most `median_seconds_max`. Check `repro_first`: `figures["correct_repro_b"]` at least `correct_repro_min`, `figures["root_cause_b"] - figures["root_cause_a"]` at least `root_cause_lead_min`. A needed figure that is absent raises `ValueError`.

Words. `incomplete` when a control row's state is not `ok`, a scored id has no row, `left_out * 100 > left_out_max_percent * scored`, or `unread * 100 > unread_max_percent * locations`; for `repro_first`, when `figures["replacements"]` exceeds `replacements_max`. Otherwise `PASS` when every line is ok, else `FAIL`. With `rerun` true an `incomplete` result becomes `FAIL` with label `not shown` and the shortfall in `notes`.

Report. `report(result, check, rule)` returns text holding every line with its figure, limit and result for all three words, the check's `coverage` text when the rule file has one (required for checks 3 and 4), the notes, and, for checks with a false-alarm line, one information line with the verdict under "at most 1 when fewer than 10".

Add to `rules/weaker_tests.json`: `case_seconds_below` 60 and `coverage` (what the check does and does not read, from its `PLAN.md`). Add to `rules/hook_replay.json`: `case_seconds_below` 60, `case_seconds_below_by_hook` `{"launch-level-guard.sh": 300}` (coordinator ruling, decide run 20261227T144937Z-1672-case-time) and `coverage`: before-and-after cases exist for three hooks (launch guard, worktree-agent, job identity); bare-python and detached-background have only a creation each, which is not scored.

Acceptance criteria:
- Made-up result sets give `PASS`, `FAIL` and `incomplete`, and the report of each holds every line of that check's rule, for each of the four checks.
- False alarms 1 of 9 fail, 1 of 10 pass, 2 of 19 fail, 2 of 20 pass, 0 of 0 passes.
- One case with many `new` locations counts once toward the problems line.
- Removing any required rule value raises, naming it.
- A launch-guard case of 200 seconds passes the time line, and a worktree-hook case of 61 seconds fails it.
- An `incomplete` result with `rerun` true reads `FAIL`, `not shown`.
- The `hook_replay` and `weaker_tests` tests that read their rule files pass unchanged.

## Phase 3: The commands

## Task 3: score and report in proof.py

Depends on: Task 2

In `.dev/eval-workspaces/exp-proof-checks/proof.py`, `score` and `report` take a new flag `--rerun`, run after the existing `common.verify`, and replace the "not written" answer for those two commands: `score` reads `results/<check>.jsonl` (rows whose `freeze` is `<check>-<round>`, roles `scored` and `control`), the decided locations file beside `results/<check>.round<round>.replies.jsonl`, `<check>/cases.json` scored ids and the merged rule files, calls `score.score`, writes `results/<check>.round<round>.verdict.json` and prints the word. `report` computes the same, prints `score.report` text and the freeze id, and runs `common.verify` again at the end. A missing input file stops with its name. `read` and `run` keep answering "not written". `figures` for checks 1 and 2 are read from `results/<check>.round<round>.figures.json` when the file exists.

Acceptance criteria:
- With a made-up root holding frozen files, rows, decided locations and cases, `score` prints the word and writes the verdict file, and `report` prints every line and the freeze id; a changed frozen file stops both before they read results.
- Running `score` twice on the same saved files gives the same verdict file, with no caller involved.
- A missing decided-locations file stops with its path; `read` still answers "not written".
- The folder tests pass in under 60 seconds; `uv run ruff check .dev/eval-workspaces/exp-proof-checks --no-force-exclude` and `make lint` pass.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-proof-checks/proof.py:13
