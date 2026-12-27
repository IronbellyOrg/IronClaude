# Issue 1672, part 05 only: the blind readers and the scorer

Taken from `.dev/brainstorms/20261227-031354-issue-1672-proof-checks/merged-requirements.md` (FR-6, FR-8, FR-9, FR-32 to FR-39, FR-51, FR-52, FR-60, FR-63) and `.dev/issues/1672/parts/05-readers-scorer.md`. Builds on the shared base (`common.py`, `proof.py`). Parts 06 to 12 are out of scope.

## Goal

The code that shows each flag to model readers who are not told it came from a script, checks their replies, and turns results into PASS, FAIL or incomplete for all four checks. Tested with a fake reader only.

## Scope and limits

- Everything lives in `.dev/eval-workspaces/exp-proof-checks/`. No installed command, skill, agent or hook changes.
- No model call, no network, no freeze, no scored run. The caller is a function `call(model, prompt)` passed in; part 05 writes no real caller. Part 06 adds the real one before the first freeze.
- At most 750 changed lines of hand-written code and tests, for part 05 only (coordinator, 2026-12-27).
- Run only this folder's tests locally. Tests first.
- What one flag shows a reader (diff or command, description, pull request text) is built per check by later parts. Part 05 takes it as ready items.

## Requirements

1. An item is one location: an id, its case, the diff or command, the change's own description, the check's written meaning of a real problem, the review history (pull request text, commit messages and review comments, or none), and for controls the known answer. A packet (the text one reader call sees) holds up to 6 locations and 2 controls (one real, one harmless), in hash order, numbered. It does not say that a script raised an item, name the check, or say which items are controls. Fewer than 5 real or 5 harmless controls for a check stops with an error.
2. Two questions per item: `real` (yes or no, against the written meaning) and `caught` (was the problem named in the review history before the merge). A `caught` yes needs a word-for-word quote that the script finds in that item's history; else that reader's answer is no. The prompt is `prompts/reader.md`.
3. Seats from `rules/shared.json`: first, second, third (only where the first two differ on `real`), stand-in (when a seat fails twice on a packet). Refused: more than one large model (large means not a Flash, Ember, Luna or Haiku model), and any GLM or Opus model.
4. A rejected reply is: not readable JSON, a missing item, a wrong control, or a served model that is not the one asked. It is sent once more, then to the stand-in. If that fails, the items are unread for that seat. A too-long reason is cut, never rejected.
5. One control-only packet per seat comes first. The call ceiling and the dollar ceiling of the rule file stop the run with the size it would need. Every call records model asked and served, tokens in and out, and USD. Replies are saved, so that scoring them again needs no model and gives the same verdicts.
6. Deciding: `real` needs two matching answers, else the location is unresolved. `caught` is yes if either of the first two readers gives a found quote. A location with no review history is "unknown". Each location is one of: real and not caught, real but caught, real with unknown history, false alarm (not real, or unresolved).
7. Scoring, for checks 3 and 4: counted problems (real and not caught, one per change) at least `problems_min`; false alarms over locations at most `false_alarm_max_percent`, computed as `false_alarms * 100 <= percent * locations`; every case under `case_seconds_below`. The hook check allows 300 seconds for the launch-guard cases only (coordinator ruling), as a value in `rules/hook_replay.json`.
8. Check 1 also needs all plants caught and the median added time within `median_seconds_max`. Check 2 needs correct reproductions of arm B at least `correct_repro_min` and arm B at least `root_cause_lead_min` correct root causes ahead of arm A. The scorer takes these figures as input; the checks produce them in later parts.
9. Words: `PASS` when all lines hold, `FAIL` when at least one does not, `incomplete` when a control failed, more than `left_out_max_percent` of scored cases were left out, or more than `unread_max_percent` of locations are unresolved because of unread items. A check still incomplete after one rerun gets `FAIL`, labelled "not shown", with the shortfall.
10. The report prints every line of the pass rule with its figure and result for all three verdicts, the check's coverage statement, and for information the false-alarm verdict under "at most 1 when fewer than 10". A missing rule value stops the scorer; there are no defaults.
11. `proof.py score` and `proof.py report` work for a check with saved rows and replies, after the freeze verify that is already there. `read` stays unwritten until part 06 has the real caller.

## Done when

- Made-up result sets give PASS, FAIL and incomplete as expected.
- Every line of each pass rule is printed in all three.

## Tests written first

- A reader packet names neither the check nor which items are controls.
- A wrong answer to a control causes one repeat, then a stand-in reader.
- A quote the script cannot find turns "already caught" into "no"; one found quote means "caught"; no history gives "unknown".
- A location the readers cannot settle counts as a false alarm.
- The false-alarm limit: 1 in 9 fails, 1 in 10 passes, 2 in 19 fails, 2 in 20 passes, 0 in 0 passes.
- One change with many real locations counts once toward the problems line.
- A missing pass-rule value stops the scorer; two large models, or a GLM model, are refused.
- A check still incomplete after one rerun gets FAIL, labelled "not shown".

## Findings the new plan must fix (review `.dev/reflect/pre-readersScorer-r1/review.md`)

- F1 `tests/test_proof.py:39-54` expects "not written" for `score` and `report`: it is the one existing test that changes; `run` and `read` keep the answer.
- F2 One change with two hook cases counts once toward the problems line.
- F3 A scored case whose rows are all not `ok` (broken included) counts as left out.
- F4 Check 2 stops early with FAIL after too many wrong reproductions; the missing rows are then no shortfall.
- F5 Text for a model goes through `superclaude.cli.evidence.secrets.redact` first, and quotes are matched against the redacted history.
- F6 to F10 (Medium) Give each behaviour a check; name the decided-locations file; say what a failed control-only packet and missing control rows do; list the required rule values per check; say whose answer a stand-in reply is.

## Revision 1

- Replaces package: TASK-WF-readersScorer-20261227-155711 (archived under .dev/tasks/archive/TASK-WF-readersScorer-20261227-155711/)
- Review report: .dev/reflect/pre-readersScorer-r2/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
