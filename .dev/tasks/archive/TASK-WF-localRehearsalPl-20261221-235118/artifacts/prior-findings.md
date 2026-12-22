review: 2 of 4

# Re-review of the revised local rehearsal plan (issue 1476), saved from the reviewer's reply

Candidate: `.dev/tasks/to-do/TASK-WF-localRehearsalPl-20261221-234629/TASK-WF-localRehearsalPl-20261221-234629.md`. Baseline: `.dev/tasks/archive/TASK-WF-localRehearsalPl-20261221-234118/TASK-WF-localRehearsalPl-20261221-234118.md`. Prior report: `.dev/reflect/pre-localRehearsalPl-20261221234259/REPORT.md`. The changed lines are in `diff-w.txt` next to this file.

Verdict: FAIL. One blocking finding is open (G1).

## Prior blocking finding B-01: resolved, but the fix brought in a new blocker

B-01 said Task 2 asked for "the wait line while the request is open" and `release.sh wait` prints none then. The AFTER text no longer asks for it, so B-01 is resolved. The replacement wording (candidate plan:39 and :42) makes the opposite mistake, G1. It came from the suggested wording of the prior report.

## Findings

### G1. Blocking (Decision): the bounded wait run always prints a CHECK line, so the new Task 2 check cannot pass (origin=changed, refs B-01)

- The text: plan:39 says the bounded run "prints no CHECK line then"; plan:42 requires the log to hold "a note that the bounded `wait` run printed no CHECK line, so it was still waiting".
- What the script does: every run of `release.sh` calls `main`, which runs `origin_ok` before `cmd_wait` (`src/superclaude/skills/sc-release-protocol/scripts/release.sh:1142-1155`, call at line 1147). With a fork origin `origin_ok` ends with `pass origin` (line 158), printed as `CHECK origin pass` (lines 91-97); otherwise a `CHECK origin stop code=ORIGIN` line and exit 1 (lines 112-119 and 142-154).
- The project's tests agree: `lines[0] == "CHECK origin pass"` (`tests/skills/test_release_protocol.py:670`, `:676`), and the wait test reads `res.lines[-1]` (`:3180-3181`).
- Grading sentence: an implementer who follows the text builds a W1 step that expects no CHECK line from the bounded `wait` run and logs a note saying so; that is wrong because every `release.sh` run prints `CHECK origin pass` (or an origin stop line) first, so the bullet can only be met by recording something false.
- Suggested wording: plan:39 "It prints `CHECK origin pass` and no `CHECK wait` line then, and the end of that bounded run is W1." plan:42 "a note that the bounded `wait` run printed no `CHECK wait` line, so it was still waiting."

### G2. Medium: the "still waiting" note passes even when the wait never saw the request (origin=changed)

Plan:39 only says the stand-in answers `gh pr list`; `branch-landed.sh` reads the request with `gh pr view <n> --json number,state,...` (`src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:110-112`). Without a `pr view` rule the stand-in exits 1 (`tests/skills/release_testing_fakes.py:190-191`), `branch-landed.sh` prints `UNKNOWN reason=gh_failed` (lines 114-121) and `cmd_wait` reads again silently (`release.sh:695-704`), so the note passes on a broken setup. Suggested wording: the stand-in answers `gh pr view <n>` with state `OPEN` and no approval, and the note cites those reads from the stand-in call log.

## Follow-up candidates

- G2 (Medium). The earlier M-01 to M-03 and N-01 to N-03 were not rechecked. M-03 touches the new text: without `branch-landed.sh` the bounded run prints `CHECK wait fail why=wait_unreadable reason=missing_script` and stops before the timeout (`release.sh:677-678`).

## Findings block

```findings-v1
{"prior": "B-01", "status": "resolved"}
{"id": "G1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "a note that the bounded `wait` run printed no CHECK line, so it was still waiting", "refs": ["B-01"], "claim": "Every release.sh run prints CHECK origin pass from origin_ok before cmd_wait starts, so the bounded wait run always prints a CHECK line and the Task 2 bullet requiring a note that it printed none cannot pass truthfully."}
{"id": "G2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "so it was still waiting", "refs": ["B-01"], "claim": "With no gh pr view rule the stand-in fails branch-landed.sh's read, cmd_wait reads again silently, and the still-waiting note passes even though the wait never saw an open request."}
```
