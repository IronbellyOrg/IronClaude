# Find, then disprove: a review experiment

This folder holds the experiment of issue 1671; these files are issue 1671, part 01. It compares today's
one-step code review of a finished task with a two-step review that first finds defects and
then tries to disprove them.

- `SPEC.md` is the specification and `DESIGN.md` the design. SPEC.md is the text DESIGN.md calls
  `merged-requirements.md`, and SPEC.md wins over DESIGN.md.
- Run the tests with `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`.
- `ftd/formats.py` reads and writes the five record formats (case list, finding, repeat row,
  label, check record) and three working-file formats (candidate, rejection, draw).
- `ftd/difflines.py` reads the added and shown lines of a saved diff. The design's
  `ftd/numbered_diff.py` now stands beside it and uses the same walk over the diff.
- `ftd/numbered_diff.py` renders a saved diff with new-file line numbers, the form a reviewer of
  arm A (today's one-step review) is shown, and gives the added and shown lines of each file.
- `prompts/arm_a.txt` is the byte copy of today's reviewer prompt. A test compares it with the
  live file until the freeze (`plan/freeze.json`) exists.
- `ftd/arm_a_prompt.py` fills that prompt for one case from the case's task text and numbered diff.
- `ftd/reply.py` reads a reviewer's reply into finding records and criterion marks, or gives the
  reason why the reply cannot be read.
- `ftd/grade.py` grades the findings of one parsed review by today's rules and gives the outcome
  of the review.
- `LEFT-OUT-RULES.md` lists the live review rules that the rebuilt review leaves out or reduces,
  and the known limits of the reply reader and the grading function.
- Arm B (the two-step review), issue 1671, part 03. All of it is pure functions; no model is called here.
  - `prompts/find.txt` is the find step's prompt, and `ftd/find_prompt.py` fills it for one case.
  - `ftd/reply.py` also reads a find reply and a disprove reply.
  - `wordlist.txt` holds the words about security and data loss, and `ftd/protect.py` keeps a finding
    that they, its safety tag or the safety scan mark away from the disprove step.
  - `ftd/hunks.py` picks the blocks of the change that the findings cite.
  - `prompts/disprove.txt` is the disprove step's prompt, and `ftd/disprove.py` fills it, checks its
    rulings and gives arm B's outcome.
  - Its tests are `tests/test_find_prompt.py`, `tests/test_reply_find.py`, `tests/test_protect.py`,
    `tests/test_disprove_prompt.py`, `tests/test_disprove.py` and `tests/test_arm_b_purity.py`.
- The pass rule, the catch test, the result file and the scorer command, issue 1671, part 04. All
  pure functions except `ftd/score.py`, which reads and writes the files, partly through `ftd/freeze.py`.
  - `ftd/catch.py` says which findings block, which match a case's accepted places, and which
    reader answer goes with them.
  - `ftd/passrule.py` computes lines 1 to 6 of the pass rule from counted numbers.
  - `ftd/robustness.py` counts a study from its records, runs the four robustness checks and gives
    the verdict.
  - `ftd/result.py` builds the text of the result file from the records.
  - `ftd/score.py` is the scorer command, started by `score_study.py`. Run it with
    `uv run python .dev/eval-workspaces/exp-find-then-disprove/score_study.py --cases <file> --rows <file>
    --checks <file> --labels <file> --freeze <file> --rule <file> --markers <folder> --results <folder>
    --out <file>`. Exit code 0: a result was written, PASS or FAIL. 1: no verdict yet, for a missing row,
    label or check. 2: bad input or wrong usage. Only exit 0 writes.
  - Its tests are `tests/test_passrule.py`, `tests/test_catch.py`, `tests/test_counts.py`,
    `tests/test_verdict.py`, `tests/test_result.py`, `tests/test_score.py` and
    `tests/test_score_purity.py`.
- Freeze, verify and the launch marker, issue 1671, part 05.
  - `ftd/freeze.py` hashes every input of a study, names the first file that differs, refuses a used
    study name or a start without a committed marker, and lists the markers. It reads and writes files
    and calls no model.
  - `freeze_study.py` starts its commands. Run
    `uv run python .dev/eval-workspaces/exp-find-then-disprove/freeze_study.py` followed by one of
    `freeze --study <name>`, `verify --study <name>`, `check-start --study <name>`, `markers`.
    Exit code 0: done or passed. 1: refused, or a file differs. 2: wrong usage or any other error.
  - Its tests are `tests/test_freeze.py`.
- The call layer, issue 1671, part 10, first change.
  - `ftd/calls.py` runs one step of one repeat through the runner's supervisor, asks once more when the
    reply cannot be read, and returns the call entries with the reason when the step failed.
  - Its tests are `tests/test_calls.py`, `tests/test_run_call.py` and `tests/test_run_step.py`. They use
    a made-up process and proxy; no model is called.
- The repeat rows, issue 1671, part 10, second change.
  - `ftd/rows.py` builds the result row of one repeat of one case: `review_row` for today's review and
    `disprove_row` for find, then disprove. It saves each finding's claim and fix in the private folder.
    - Its tests are `tests/test_rows.py`; `tests/test_rows_review.py` holds the helpers that build a row.
    They use the same made-up process and proxy; no model is called.
- The scored run, issue 1671, part 10, third change, first piece.
  - `ftd/run.py` runs every repeat of every scored case through both review methods and writes the repeat
    rows and check records the scorer reads. It calls a model. Start it with
    `uv run python .dev/eval-workspaces/exp-find-then-disprove/run_study.py --study <name> --model <model>
    --effort <effort> --pilot <pilot study> [--upstream <url>]`. Exit code 0: done. 1: refused, stopped by
    a model program that did not start, or a failed check. 2: wrong usage or any other error. The same
    command goes on after a stop. Run a study from one checkout only.
  - `run_study.py` starts it.
  - Its tests are `tests/test_run.py`. They use a made-up process and proxy; no model is called.
- The pilot run, issue 1671, part 10, third change, second piece.
  - `ftd/pilot.py` makes a few unscored calls over the pilot cases and writes the pilot report with its
    forecast. It calls a model. Start it with
    `uv run python .dev/eval-workspaces/exp-find-then-disprove/run_pilot.py --study <name starting with
    pilot> --model <model> --effort <effort> [--upstream <url>]`. Exit code 0: done. 1: refused, stopped,
    or a report that is not usable. 2: wrong usage or any other error.
  - `run_pilot.py` starts it.
  - Its tests are `tests/test_pilot.py`. They use a made-up process and proxy; no model is called.
- The labelling, issue 1671, part 10, fourth change.
  - `ftd/labels.py` makes the sheet the second reader answers, turns the answers into the label records the
    scorer reads, and lists the study's result files over 1,000 lines. It calls no model. Run
    `uv run python .dev/eval-workspaces/exp-find-then-disprove/label_study.py sheet --study <name>`,
    `... labels --study <name> --answers <file>` or `... large --study <name>`. An answers file holds one JSON
    object a line: `entry`, `answer` (`yes`, `no` or `unsure`), `reader`, `date`. Exit code 0: done.
    1: refused. 2: wrong usage or any other error.
  - `label_study.py` starts it.
  - Its tests are `tests/test_labels.py`.
- `ftd/casecheck.py` passes or refuses a saved case and the case list. Run it with
  `uv run python .dev/eval-workspaces/exp-find-then-disprove/check_cases.py [--full] [<cases folder>]`.
  Exit code 0: every case passed. 1: one line per refusal. 2: wrong usage, or a list that
  cannot be read.
- `ftd/candidates.py` lists the finished tasks of this clone that can become a case, `ftd/draw.py`
  gives them their slots from a seed, and `ftd/trim.py` shortens a task's text by the rule in
  `TRIMMING.md`. Run them with `uv run python .dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py`
  followed by one of:
  - `candidates --out <file> [--repo <folder>]`
  - `draw --seed <integer> --candidates <file> [--rejections <file>] --out <file>`
  - `trim --plan <file> --task <id> [--drop <label>]... --out <file>`

  Exit code 0: the file was written. 1: the draw or the trimming failed and no file was written
  or changed. 2: wrong usage, a folder that is no git repository, or a file that cannot be read
  or written.
- `draw/` holds the candidate list (`draw/candidates.jsonl`), the rejections (`draw/rejections.jsonl`)
  and the draw (`draw/draw.jsonl`). The draw file says which case is planted and is never sent to a
  model. The coordinator named the seed; the draw file and the case list header hold it.
- The pilot cases, issue 1671, part 06.
  - `cases/case-list.jsonl` and `cases/pilot/` hold one clean and two planted cases; the case list
    says which are which and is never sent to a model.
  - `review_packet.py` writes `review/review-packet.md`, what the second reader confirms cases from. Run
    `uv run python .dev/eval-workspaces/exp-find-then-disprove/review_packet.py p1 p2 p3`.
    `review/defects.jsonl` is the planter's record and `review/rulings.jsonl` the reader's answers.
  - Its tests are `tests/test_pilot_cases.py`.
- The scored cases, batch 1, issue 1671, part 07.
  - `cases/scored/` holds `c01` to `c10`: five planted and five clean, recorded in the same case list,
    with their lines in `review/defects.jsonl` and `review/rulings.jsonl`.
  - `review_packet.py` takes a last `--out <file>`, so the reader of a batch gets a file of its own.
  - Its tests are `tests/test_batch_cases.py`.
- The scored cases, batch 2, issue 1671, part 08.
  - `cases/scored/` also holds `c11` to `c20`: five planted and five clean, recorded and ruled like batch 1.
- `private/` is never tracked.
