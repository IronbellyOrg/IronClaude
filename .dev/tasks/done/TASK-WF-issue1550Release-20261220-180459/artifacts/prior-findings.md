review: final, outside the 4-review cap

**What I covered.** I read the whole diff-w.txt (41 lines), the whole candidate, the revision log, and the requirement (issue 1550, including its Fix approach and the coordinator note). I checked the changed lines against the files they name:
- `docs/user-guide/commands.md` line 839
- `common.sh` `read_subs`
- `record.sh` `cmd_post` and `compute_build`
- `refs/run.md` lines 19, 47 and 51
- `refs/promote.md`, "Dropping a candidate"
- the merged-card text for R2:F6 to R2:F11

Fixed-string self-check by Grep: each AFTER line is in the candidate, and each BEFORE line is in the baseline. I searched distinctive fragments of each line, not whole long lines. The candidate matched 10 distinct changed lines (21, 22, 49, 61, 63, 69, 94, 136, 140, 146). The baseline matched 5 fragments.

## Evidence block

BEFORE (baseline), lines starting `<`:
```
< slug: TASK-WF-issue1550Release-20261220-175338
< - Keep unchanged: the `PARENT <P> X=<X> state=new|open` line, the body a full `open` sends, the `BUILD` line, the full `rows` output of a full parent, `templates/parent-body.md`, `refs/record.md`, the safety waiver rule, the fix loop and its cap of 2 fix cycles (3 passes), and the rerun rule. A parent with no mode line is full.
< Goal: `open` records the mode, `rows` and `build` use the same guarded selection. Inputs: Task 1, `file-tests.sh`, `record.sh`, their test files. Outputs: script changes and four small tests. Checkpoint: Task 3's criteria.
< In `tests/skills/test_release_testing_file_tests.py`, using the existing fixtures (`arm`, `existing`, `rows_parent`, `setup_rows`, `DEFAULT_CATALOGUE`, where `C1` is the only safety row), add three small tests:
< - `open --tests fast` creates the parent with the mode line directly above the candidate marker.
< - `rows` on a parent whose body holds the mode line, run with no mode flag (a resume), files exactly `C1` and nothing else.
< - a mode mismatch refuses with `mode_conflict` and writes nothing: `open --tests full` on an open fast parent, and `rows` on a fast parent that already has a non-safety row issue.
< - The three new tests fail when the mode line, the selection or the guard is removed.
< add one error-table row for `REFUSE mode_conflict` (the parent's mode differs from the one asked for, or a fast parent holds a non-safety row: stop; the owner drops the parent or runs again without the option). No script verb is restated.
< - `docs/user-guide/commands.md` (lines 468, 828-837, 845 today) and `docs/user-guide/flags.md` (lines 283-287 today): ...
< ... for prose (`.md` files) separately. The pull request body copies these numbers.
< ... `./artifacts/t6-size.md` holds the three added and removed counts.
```
(The Edit-line, docs-line, size-line and gate-line entries are abbreviated with "..." where the diff shows the whole line. The full text is in diff-w.txt lines 27, 31, 35 and 39.)

AFTER (candidate), lines starting `>`:
```
> slug: TASK-WF-issue1550Release-20261220-180002
> - Keep unchanged: ... A parent with no mode line is full. Cost for the owner to approve (F8): the mode line is an HTML comment a reader of the rendered issue cannot see, and the unchanged template still says one test issue per catalogue row and "Every row is PASS", so a person reading a fast parent cannot tell it is fast.
> Goal: `open` records the mode, `rows` and `build` use the same guarded selection. Inputs: Task 1, `file-tests.sh`, `record.sh`, their test files. Outputs: script changes and three small tests. Checkpoint: Task 3's criteria.
> In `tests/skills/test_release_testing_file_tests.py`, using the existing fixtures (...), add two small tests:
> - `open --tests fast` creates the parent with the mode line directly above the candidate marker, and `rows` on that parent, run with no mode flag (a resume), files exactly `C1` and nothing else.
> - a mode mismatch refuses with `mode_conflict` and writes nothing: `open --tests full` on an open fast parent, and `rows` on a fast parent that already has a non-safety row issue. Kept on purpose: the guard is new behaviour that the issue's one combined test does not cover, and the comparison note before approval says so (F6).
> - The two new tests fail when the mode line, the selection or the guard is removed.
> ... add one error-table row for `REFUSE mode_conflict` (the parent's mode differs from the one asked for: stop, and the owner runs again with the matching option or none; a fast parent holds a non-safety row: stop, because rerunning and closing the stray issue do not clear it, so the owner drops the candidate (`refs/promote.md`) or detaches the stray sub-issue, and `record.sh post --decision NO-GO` is refused the same way) (F10). In fast mode the stop questions in `SKILL.md` and `refs/run.md` offer new evidence or dropping the candidate instead of waiving the non-safety rows, which a fast selection does not hold (F11). No script verb is restated. ...
> - `docs/user-guide/commands.md` (lines 468, 828-837, 839, 845 today; line 839 says a flag with no value prints the usage and stops, which `--fast` breaks) and `docs/user-guide/flags.md` (lines 283-287 today): ...
> ... for prose (`.md` files outside `.dev/tasks/`) separately, with the staged `.dev/tasks` Markdown on its own line (F9: `git diff --numstat` counts it as prose). The pull request body copies these numbers, names what was reused (`catalogue_rows`, `expand_rows`, `find_candidates`, `read_subs` and the existing test fixtures) and compares the measured size with the issue's 300-line initial estimate (F9).
> ... `./artifacts/t6-size.md` holds the three added and removed counts and the `.dev/tasks` Markdown line (F9).
```

## Review of each changed hunk

- **Slug line.** This is the new package id and matches the package folder. No finding.
- **F8 sentence in Constraints.** It is true: `templates/parent-body.md:10` says "Every row is PASS...". It adds no requirement. No finding.
- **F6 test merge (three tests become two, "four" becomes "three", "three new tests" becomes "two").** The counts agree in all three places:
  - Phase 2 outputs say three tests.
  - Task 2 adds two.
  - Task 3 adds one.
  - The Task 2 acceptance line says "two".

  The merged test matches the issue's one combined test. The kept refusal test is a stated choice. No finding. One dependency note: the sentence says the "comparison note before approval says so". That note is not in the package. It is a later coordinator step, which the merged card also treats as a pre-approval note.
- **F7, line 839 of `docs/user-guide/commands.md`.** I checked it. The line reads "...a flag with no value... prints the usage and stops with no write". The citation is correct. No finding.
- **F9, size report.** The wording is consistent between Task 6 and its acceptance line. Counting `.md` files outside `.dev/tasks/` and giving `.dev/tasks` its own line is workable. No finding.
- **F10, mode_conflict row.** The facts hold:
  - `read_subs` reads the `sub_issues` API, which is not filtered by open state, so closing the stray issue does not clear it.
  - `cmd_post` calls `compute_build` before the NO-GO check, so a NO-GO post is refused too.
  - `refs/promote.md` has a "Dropping a candidate" section.

  No blocking finding. See N3 for a form note.
- **F11, stop questions.** This is where the problem is. See N1.

## Findings

- **N1, origin=changed, blocking, Decision/Safety scope.**
  - The F11 repair makes Task 4 edit `refs/run.md` (line 47 holds the stop question, "The owner drops the candidate ... or waives the open non-safety rows").
  - That file is not in the issue's allowed files. Those are the release-testing `SKILL.md`, the scripts, the command file, the pipeline skill and command, and the named tests.
  - It is not in decision D1 either. D1 says the plan leaves the allowed list "for these files only" and then names seven files. `refs/run.md` is not one of them.
  - The issue says to "stop and ask first if the work leaves these allowed files".
  - Task 4 would therefore edit an unlisted file with no owner decision. It also rewrites escalation text that belongs to the fix loop, which the issue's Out of Scope section says not to change.
  - `/sc:implement` would follow it as written. D1's wording (the file list) is false as it stands.
  - Correcting the text means either adding `refs/run.md` to D1 for the owner to approve, or limiting the F11 edit to `SKILL.md` lines 106 and 140. Either way a named decision changes.
  - Affected action: the Task 4 edit of `refs/run.md`.
  - Evidence: the Task 4 line, the D1 line, issue 1550 Fix approach "Allowed files... Stop and ask first if the work leaves these allowed files", and `refs/run.md:47`.
- **N2, origin=changed, minor.** The F11 phrase "the non-safety rows, which a fast selection does not hold" is slightly too wide. An owner extra whose body says `Safety: no` can still be waived in fast mode (the card's own F11 evidence says so). This is only a precision issue in a stop question.
- **N3, origin=changed, minor.** The F10 row names `record.sh post --decision NO-GO`, while the same line says "No script verb is restated". It is one row, and the fact is true. It is a small tension with Build small item 5, not a wrong outcome.

verdict: FAIL

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "In fast mode the stop questions in `SKILL.md` and `refs/run.md` offer new evidence or dropping the candidate instead of waiving the non-safety rows", "refs": ["Decision D1 for the owner (finding F4 of `./source.md`): this plan leaves the issue's allowed files for these files only", "issue-1550.md Fix approach: Stop and ask first if the work leaves these allowed files", "src/superclaude/skills/sc-release-testing-protocol/refs/run.md:47"], "claim": "Task 4 now edits refs/run.md, which is neither an allowed file of issue 1550 nor listed in decision D1 ('these files only'), so implementation would change the fix-loop escalation text outside the declared scope without the owner's decision."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "instead of waiving the non-safety rows, which a fast selection does not hold (F11)", "refs": ["src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:517"], "claim": "An owner extra whose body says Safety: no can still be waived in fast mode, so the stated reason is slightly too broad."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and `record.sh post --decision NO-GO` is refused the same way) (F10)", "refs": ["Build small item 5 of issue 1550"], "claim": "The error row names a script verb while the same line says no script verb is restated, a small form tension that changes no behaviour."}
```

Remaining Medium ids (R2:F6 to R2:F11) are reported, not re-graded. Their repairs are present in the candidate as the fix map says. R2:F11's repair is the one that causes N1.

<!-- Saved verbatim by the coordinator from the reflect-reviewer reply (agent type reflect-reviewer, read-only); the notification showed "<" and ">" as "&lt;" and "&gt;", restored here; the closing file list of the reply is omitted. -->
