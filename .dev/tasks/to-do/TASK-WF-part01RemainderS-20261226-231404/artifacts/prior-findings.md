```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.79
citations_total: 53
citations_revalidated: 53
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: This is the first review of the small plan for the part 01 remainder of issue 1775 (the last places that name the Orca program only as `orca` also name `orca-ide`, plus two small points from the part 02 final review). The plan was read against its source text and against the code and tests it names. It was a quick review by one reader, as the quick depth of the plan asks.
What each answer does: No answer needed. The review found no blocking finding, one Medium finding and two Notes; the plan route decides what happens with them.
Risks: The review ran nothing but a word-match helper. Whether the tests fail and pass exactly where the plan says is shown only by the build. The quick depth kept the review with one reader although the source has no labelled requirement ids (the rule that would otherwise call a second tier was overridden by the quick depth), and the calibrated confidence is 0.79, below the 0.85 at which a standard review would stop at one reader.

## Verdict

PASS with notes. Blocking findings: 0. Medium: 1. Notes: 2.

Names used below: "Plan" is `.dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/TASK-WF-part01RemainderS-20261226-230048.md`; "Source" is `.dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md`; "hook" is `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`; "hook tests" is `tests/hooks/test_require_orca_worktree_agent.py`; "identity tests" is `tests/hooks/test_worker_stop_guard_identity.py`; "user guide" is `docs/user-guide/freshness-hooks.md`.

## What was checked

- The one condition that decides a block is hook:349, `[ "$WORD" = "orca" ] || exit 0`; the plan leaves it unchanged.
- The first two lines of the refusal text are hook:352-353; they name `orca worktree create` only, and the plan changes exactly these two lines of the text.
- The scanner already takes the second program name at hook:145 (`b == "orca-ide"`), so no condition needs to change.
- The exact refusal text is the constant `BLOCK_MESSAGE` at hook tests:32-39.
- That constant is compared with `==` at hook tests:134 (and again at lines 255 and 273), so the tests the plan names fail until the script changes.
- The governed test checks only the prefix, `tests/hooks/test_require_orca_worktree_agent_governed.py:55` (`ORCA WORKTREE BLOCK:`), which the new text keeps.
- The word list is at `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:53` and reads "none of the words orca, tmux, screen, ccsession"; after the change it holds the text the new test looks for.
- The existing test of the `Report:` line is `tests/issue_pipeline/test_brief.py:567-580`; Plan:35 places the new test after it and uses the same build call.
- The comment test is identity tests:778-782 (`test_script_states_the_limit_of_asking_orca_first`); it collects comment lines, which fits the added assert.
- The user guide names only `orca worktree create` at user guide:54-55.
- The user guide says "script version 3" at user guide:97.
- The rule Escape starts with the program word `orca` alone at `docs/designs/sc-issue-launch-level-hook.md:178`.
- The nine files of the Source (Source:51-59) are the nine files of Plan:20.

## Findings

### F1 (Medium): the line numbers in the diff checks are those of the files before the change

- Where: Plan:57 ("changed lines only at line numbers up to 61 and from 351 to 357, and line 349 unchanged"; "changes only inside lines 146 to 153"), with the same numbers in Plan:19.
- What: Plan:50 adds words to header comment lines of the hook and Plan:52 adds words to the comment of the stop guard. If a comment needs one more line, every later line number moves by one and the numbers of the check no longer fit the changed file.
- Consequence: the builder either squeezes the comments to keep the line count, or cannot tell whether the check is met. No wrong script results, because the same check also demands that the condition line is unchanged.
- Correction: say in Plan:57 that its line numbers are those of the file before the task (the old side of the diff).

### F2 (Note): wording for the user guide

- Plan:67 writes that the stop guard asks the second program "when that is absent or shows no open task". The wording used for part 02 is "did not show an open task"; the builder should use that form and add nothing about cases the stop guard's own comment excludes.

### F3 (Note): one sentence of the source is not repeated

- Source:76 ends "If one seems needed, stop and ask." Plan:19 carries the rule without that sentence. The worker's standing rules already demand the ask.

## Inferred requirements (Pass 2)

The source has no labelled requirement ids. Each row below is one requirement sentence of the source with its place; the helper checked that each quote stands on its cited line, and matched it to the plan by shared words (26 of 32 matched). The six rows with match `none` are covered in other words: INF-002 by Plan:35, INF-016 and INF-018 by Plan:36 and Plan:39, INF-024 by Plan:19, INF-027 by Plan:21, INF-028 by Plan:20.

| Id | Source | Citation | Match | Ratio | Nearest item | Quote |
|---|---|---|---|---|---|---|
| INF-001 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:29 | containment Task 2 | 0.88 | Task 2 | `orca-ide` is added to the list of words on line 53, right after `orca`. |
| INF-002 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:29 | none  | 0.56 | Task 1 | A new test in `tests/issue_pipeline/test_brief.py` asserts that the `Report:` line of a built brief holds the word `orca-ide` in that list; it is written and seen to fail first. |
| INF-003 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:29 | containment Constraints | 0.67 | Constraints | The existing tests of that file stay unchanged and green. |
| INF-004 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:32 | containment Task 2 | 0.77 | Task 2 | Refusal text line 352 names both forms: the command runs `orca worktree create` (or `orca-ide worktree create`) without `--agent`. |
| INF-005 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:33 | containment Task 1 | 0.67 | Task 1 | says that the same form holds with `orca-ide` as the program name. |
| INF-006 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:34 | containment Task 2 | 0.83 | Task 2 | Header lines 4, 30 and 35 to 37 say `orca` or `orca-ide` where they state the rule. |
| INF-007 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:35 | containment Task 1 | 0.62 | Task 1 | Line 349 and every other condition stay byte for byte as they are. |
| INF-008 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:36 | containment Task 1 | 0.83 | Task 1 | `BLOCK_MESSAGE` in `tests/hooks/test_require_orca_worktree_agent.py` is changed to the new text first, and the test file is seen to fail on it before the script changes. |
| INF-009 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:36 | containment Constraints | 0.8 | Constraints | No row of the blocked and allowed tables changes. |
| INF-010 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:37 | containment Task 2 | 0.83 | Task 2 | The plugin copy is replaced by a byte copy of the changed script. |
| INF-011 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:38 | containment Task 1 | 0.6 | Task 1 | The script has no version line, so none is raised. |
| INF-012 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:41 | containment Task 3 | 0.86 | Task 3 | `docs/user-guide/freshness-hooks.md` lines 54 and 55 name both program names. |
| INF-013 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:41 | containment Task 3 | 0.78 | Task 3 | Line 97 is corrected to stop guard script version 4 and to both names |
| INF-014 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:42 | containment Task 3 | 0.71 | Task 3 | the rule Escape names `orca` or `orca-ide` as the program word. |
| INF-015 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:45 | containment Task 2 | 1.0 | Task 2 | The `shortcut:` comment also names an `orca` that answers its pages slowly as a case that leaves no call for `orca-ide`. |
| INF-016 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:45 | none  | 0.5 | Task 1 | The test of that comment is extended to look for those words, first, and seen to fail. |
| INF-017 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:46 | containment Task 1 | 1.0 | Task 1 | gains the line `assert calls[IDE] == [ARGS_FIRST]`. |
| INF-018 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:46 | none  | 0.44 | Task 1 | It is expected to pass at once, because the behaviour exists; that is said in the build record. |
| INF-019 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:47 | containment Constraints | 0.75 | Constraints | No behaviour of the stop guard changes, so its version line stays 4. |
| INF-020 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:63 | containment Task 2 | 0.88 | Task 2 | Focused test files: `tests/issue_pipeline/test_brief.py`, `tests/hooks/test_require_orca_worktree_agent.py`, `tests/hooks/test_require_orca_worktree_agent_governed.py`, `tests/hooks/test_worker_stop_guard_identity.py`, `tests/hooks/test_worker_stop_guard.py`. |
| INF-021 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:64 | containment Task 2 | 0.64 | Task 2 | The worker shows byte equality with `cmp` on the two script paths and names the one test for the coordinator to run. |
| INF-022 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:65 | containment Task 3 | 0.7 | Task 3 | `bash -n` on both changed scripts, `make sync-dev`, `make verify-sync`, `make lint` and the format check. |
| INF-023 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:66 | containment Task 3 | 0.67 | Task 3 | A search that the old one-name refusal sentence no longer stands in `src/` and `plugins/` |
| INF-024 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:76 | none  | 0.5 | Constraints | No change may make a guard refuse less. If one seems needed, stop and ask. |
| INF-025 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:77 | containment Constraints | 0.85 | Constraints | Each test of new text is run and seen to fail before the change, except the one assert of point D that is named as passing at once. |
| INF-026 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:78 | containment Constraints | 1.0 | Constraints | Tests start hook scripts only with a temporary home folder and made-up input. |
| INF-027 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:79 | none  | 0.57 | Constraints | No test is deleted, loosened or skipped to let a change through. |
| INF-028 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:80 | none  | 0.5 | Constraints | Only the files named above change. |
| INF-029 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:81 | containment Constraints | 0.92 | Constraints | No installed hook and no real settings file is touched, and nothing under `.claude/` is staged. No installed primitive gains a `src/superclaude/` path. |
| INF-030 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:82 | containment Constraints | 0.94 | Constraints | While building only the named test files run. No full test run, no commit, no push and no pull request is part of the plan; each needs the coordinator's word. |
| INF-031 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:83 | containment Task 3 | 0.88 | Task 3 | The pull request notes list what changed per place, the tests with before and after results, the one changed expected text, that no refusal verdict changed, that a machine gets the new scripts only when its hooks are installed again (a person's step), and the follow-up list. |
| INF-032 | inferred | .dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/source.md:83 | containment Task 3 | 0.71 | Task 3 | The body carries the line `Refs IronbellyOrg/IronClaude#1775 (parts 01 and 02)` and no closing word with the issue number. No issue is created. |

## Grounding Gaps

- Dropped by the citation check: the draft said the `Start state` line at Plan:59 carries the same line numbers as Plan:57. Plan:59 names only line 349. The statement was removed from finding F1; the finding stands on Plan:57 and Plan:19. This one drop is why the status is `partial`.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 53` = 0.00

## Recommendations

### Recommendation R-001: Say which file state the line numbers of the diff checks mean

- **File:** `.dev/tasks/to-do/TASK-WF-part01RemainderS-20261226-230048/TASK-WF-part01RemainderS-20261226-230048.md`
- **Change:** In the third acceptance criterion of Task 2, say that the line numbers are those of the file before the task (the old side of the diff).
- **Verifier:** Read the changed criterion; the plan gate (no checkbox or numbered lines, every task has acceptance criteria) still passes.
- **Linked deviation(s):** none (finding F1)
- **Priority:** P2

follow-up candidates: F1 (Medium), with the evidence above.

## Findings block

The same three findings in the form the plan repair script reads (MAJOR and not blocking means Medium; MINOR means Note).

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "shows changed lines only at line numbers up to 61 and from 351 to 357, and line 349 unchanged", "refs": ["Task 2", "Constraints"], "claim": "Medium: the line numbers of the diff checks are those of the files before the change; if a changed comment needs one more line they no longer fit the changed file, and the check does not say which state it means."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "when that is absent or shows no open task", "refs": ["Task 3"], "claim": "Note: the wording used for part 02 is did not show an open task; the builder should use that form."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "No change may make a guard refuse less.", "refs": ["Constraints"], "claim": "Note: the source sentence If one seems needed, stop and ask is not repeated; the standing rules already demand the ask."}
```
