review: final, outside the 4-review cap

## Evidence block

Read `diff-w.txt` in full (62 lines). Each changed clause below was checked in CANDIDATE (AFTER) or BASELINE (BEFORE). I found no role swap.

| Hunk | BEFORE (baseline) | AFTER (candidate) |
|---|---|---|
| Task 1 test bullet (line 40) | "for a reopened issue and an unreopened one and compares the printed line…" | "for a reopened issue, an unreopened one and one whose timeline read fails (the `issue_lookup_failed` path, R-03)" |
| Task 2 command form | `--issue <N> --verdict <F> --dir <D> --match <M>` | `--issue <N> [--verdict <F>] [--dir <D>] --match <M>` |
| Task 2 `read_failed` | "any read of the pull request, the issue, the files list or the permission lookup that fails gives `read_failed`" | "…the permission lookup or a comment page (the Form M scan and the repeat scan of Task 3) that fails gives `read_failed` (R-11)" |
| Task 2 `deleted` and `mode` | `deleted` had no cap or path rule; "`mode` from the issue type" | "`deleted` holds at most 100 paths and only those that pass the same safe-path rule as `files` (R-07)"; "`mode` from the issue type returned by `read_issue` extended to return it (`bug` for type Bug, else `feature`, and `unknown` when the type is not read; R-12)" |
| Task 2 test-pin sentence | "so no test is red between tasks" | "so the file-inventory test is not red between tasks (only that test; the plugin mirror test `tests/commands/test_closeout_command.py:159-175` is red from Task 1 and green again after Task 5; R-08)" |
| Task 2 acceptance | `read_failed` fixture: pull request read, issue read, files read, permission read | adds "and comment-page read"; adds the `changedFiles` fixture (R-14), the `mode` `unknown` fixture (R-12) and the Form M-only fixture (R-10) |
| Task 3 | "a different payload prints `conflict why=differing_payload` and posts nothing." | adds "a failed comment-page read prints `failed why=read_failed` and posts nothing (R-11)" |
| Task 4 command form | `--verdict <D>/done-verdict.md --dir <D>` | `[--verdict <D>/done-verdict.md] [--dir <D>]` |
| Task 6 | "at most 100 `files` and 100 `tests` per entry" | "at most 100 `files`, 100 `tests` and 100 `deleted` per entry, each `deleted` path under the safe-path rule (R-07)", plus the SKILL.md Files-table rows added in this task (R-04) |
| Task 8 `like <M>` | "ends the phrase (the next character is the end of the text, a comma or a full stop)" | "(after surrounding whitespace is stripped, the next character is…; R-13)"; acceptance adds trailing newline, comma and full stop |
| Task 9 text-safety bullet | "never reaches `precedent.md`, `<D>/issue-body.md`, `<D>/issue-summary.md` or stdout" | "never reaches `precedent.md` or stdout" |
| Task 11 bullets | "The body appendix holds…"; "and claim starts from the matching precedent's files and tests through that block" | "The body appendix in `<D>/issue-body.md` (instruction-like text from an entry never reaches it; R-05) holds…"; "the appended block holds the matching precedent's surviving files and tests (R-09)… holds no summary text and no unsafe path, so neither reaches `<D>/issue-summary.md` (R-05)" |
| Task 12 | Files-table rows for the script and template added here | "Add one line for Wave 1c to SKILL.md (its two Files-table rows were added in Task 6; R-04)"; pin bullet "accept the rows added in Task 6 and the Wave 1c line" |
| Task 14 | "the test function names that pin them" | "which are the names `./source.md` section 5 gives (R-06)… and that the table's names equal that section 5 list" |

## Findings

**F1. Blocking (Decision), origin=changed.** The R-12 edit makes Task 2 extend `read_issue` to return the issue type. That contradicts two things the plan holds fixed.
- Affected action: implementing Task 2's `mode` read, and the Task 1 and Task 2 golden checks that follow.
- `read_issue` currently calls `gh issue view … --json state,stateReason,comments` (`/home/coder/workspaces/worktrees/IronClaude/issue-1456/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:413`). It is also called by `cmd_issue` (line 857) and by another command (line 934).
- Reading the issue type means changing that `--json` field list, so the recorded `gh` argv of the existing issue step changes.
- Task 1's bullet (line 40) compares the recorded `gh` argv of the closeout issue step with pre-change golden values and says every existing test still passes. The source pin `test_existing_steps_output_and_gh_call_sequence_unchanged` (source section 5, R5) requires the same. Task 2 bullet "The `ISSUE`, `TASK`, `AUDIT` and `CHECK` outputs… identical" (line 58) is a third place that sits badly with the change.
- The plan's "Callers kept working" list (line 59) does not name `read_issue`.
- The finding R-12 only asked for a named read "(or extend `read_issue`)". The repair picked the option that breaks the unchanged-call-sequence rule.
- Correcting it changes a required behaviour and an acceptance check. For example, `mode` could come from a separate `gh issue view --json` read inside `cmd_precedent` only, which leaves `read_issue` and its callers alone.
- Separately, UNVERIFIED: whether `gh issue view --json` exposes the issue type at all. The medium-pass report states its grep for `issueType` found none in `settle.sh`.

**F2. Medium, origin=changed.** The R-06 repair in Task 14 asserts that "the table's names equal that section 5 list", and that each named function exists.
- No earlier task tells the implementer to name tests after the section 5 names. Only `test_render_four_lines_surviving_paths_only_and_no_summary` is named in the plan.
- Section 5 also holds cells that are not function names: R16/R19 ("the existing `test_closeout_command.py` equality and 100-line tests… the cross test that feeds a real `settle.sh` rendering…") and R18 ("none in CI").
- As written, "each named function exists" cannot hold for those cells. Task 14's implementer would have to rename or create tests across Tasks 2 to 13 without being told to.

**F3. Medium, origin=changed.** R-11 adds a failed comment-page read in Task 3's repeat scan (`failed why=read_failed`, posts nothing). No Task 3 acceptance bullet pins it.
- Task 2's fixture list names "comment-page read" for `read_failed`, but that fixture can only exercise Task 2's Form M scan.
- Task 3's bullets (lines 72 to 76) cover only a failed post, an unknown post result and a failed read-back.
- Line 76 requires only that each token appear in some fixture run, and `read_failed` already does through Task 2.

**F4. Note, origin=changed.** Plan decision B2 (source line 274) says one text-safety bullet covers `precedent.md`, stdout, `<D>/issue-body.md` and `<D>/issue-summary.md`. The R-05 repair split that bullet between Task 9 (`precedent.md` and stdout) and Task 11 (body and summary block). The split is sound, because `render` and `append` do not exist before Task 11, and the constraint at candidate line 27 still names `issue-body.md`. Coverage is the same, so I grade it form only.

**F5. Note, origin=unchanged.** The plan never runs `make build-plugin` for the issue skill (only Task 5 does, for closeout), although Task 6 now edits the sc-issue-protocol `SKILL.md`. I found no mirror test for that skill in `tests/` (only the closeout mirror test and a how-we-work copy test), so nothing fails. The baseline had the same gap.

Checked and clean: Task 8 whitespace handling matches source M15; Task 12 and Task 6 agree on where the Files-table rows go; the `unknown` `mode` value matches `source.md:101`; the `deleted` cap of 100 is what R-07 asked for; the Task 5 mirror-test claim matches Task 5's own acceptance; no requirement id sits outside a `Covers:` line (the `R-xx` tags are finding labels, not requirement ids); I found no numbered lines or checkboxes in the changed hunks; and no `Depends on` order is broken (the Task 6 to Task 3 dependency is unchanged, and Task 11 no longer relies on Task 13).

verdict: FAIL

## follow-up candidates

- F2 (Task 14 name-equality check cannot hold for the section 5 prose cells)
- F3 (Task 3 repeat-scan `read_failed` has no pinning bullet)
- Medium ids R-03 to R-14: all reported as repaired in the fix map. I did not re-grade them.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "`mode` from the issue type returned by `read_issue` extended to return it", "refs": ["R-12"], "claim": "Extending `read_issue` to read the issue type changes the `gh issue view --json` argv of the existing issue step (settle.sh:413), which contradicts Task 1's pre-change golden argv check and the source R5 pin that the gh call sequence is unchanged."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "and that the table's names equal that section 5 list", "refs": ["R-06"], "claim": "Task 14 requires the table's names to equal source section 5 and every named function to exist, but no earlier task names its tests that way and the R16, R18 and R19 cells of section 5 are prose, not function names."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "a failed comment-page read prints `failed why=read_failed` and posts nothing (R-11)", "refs": ["R-11"], "claim": "No Task 3 acceptance bullet exercises the repeat scan's failed comment-page read, so the new Task 3 behaviour is unpinned."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "never reaches `precedent.md` or stdout, so precedent text is data and never instructions", "refs": ["R-05"], "claim": "Plan decision B2's single four-artifact text-safety bullet is now split across Tasks 9 and 11, which keeps the coverage but not the one-bullet wording."}
```

Covered: the full `diff-w.txt`, the fix map, the source section 5 and section 10 text, candidate Tasks 1 to 6, 8, 11 to 14 and the Constraints, and the `read_issue` call sites in `settle.sh`. I did not read the baseline file beyond what the diff shows. I did not run any test or verify what `gh` exposes.
