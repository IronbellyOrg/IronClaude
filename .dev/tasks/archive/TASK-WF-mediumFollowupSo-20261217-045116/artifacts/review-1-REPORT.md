review: 1 of 3

# Pre-execution review of TASK-WF-mediumFollowupSo-20261217-045116 (reflect-reviewer, Tier 1, depth quick)

Verdict: FAIL. Two Blocking findings, three Medium, five Notes.

## Checked and sound

- Part A text on disk: the old Will Do bullets 2 to 5 are the exact text at SKILL.md lines 103 to 106; bullet 1 and the return-contract bullet are at 102 and 107. The two old Will Not Do bullets are at SKILL.md lines 111 and 112 and iteration-clickup.md lines 67 and 68, word for word. The parity test (test_iteration_clickup_command.py lines 233 to 242) compares the lists as the plan says. `probe-delete` appears in no test file.
- Part B quoted places exist as quoted (command lines 21, 50, 97; SKILL.md lines 55, 76; commands.md line 636). No "wave 13" text in refs/.
- Part C quoted places exist; commands.md line 622 is the "What it does" paragraph.
- Part D: the commands.md line 45 row is true; SKILL.md headings match design line 238.
- Part E: all 13 statements are at the named lines; each can be deleted without breaking a table's cell count; no test under tests/ names them.
- No test asserts text the plan removes. Nothing touches scripts/, data files or templates, and nothing stages .claude/. Task order 1 to 5 is sensible.

## Findings

F1. Blocking (Decision). Task 3 (Part C item 6) removes from the SKILL.md Rules bullet at SKILL.md line 42 how `<key>` is derived from the run id, on the stated reason that the driver prints `key=` after `intake`. That holds only for `intake`. `resume` returns only `run`, `next`, `stale`, `mode`, `refresh` and `take_over` (iterclick.py lines 3054 to 3061), and `_find_run` finds the run by globbing `*/runs/<run id>` (iterclick.py lines 2960 to 2964). After `--resume <run id>` in a fresh session the session must pass `--run <state root>/<key>/runs/<run id>` to read, derive, texts, preview and finish; with the derivation removed it has no `key=` and no rule to build the folder. Affected action: every `--resume` run. Fix: keep one clause for the derivation, or tell the session to find `<state root>/*/runs/<run id>`.

F2. Blocking (Decision, broken plan check). The Task 4 acceptance check "git diff --stat shows only deletions plus the single three-to-two edit" cannot hold. Ten of the 13 edits change a line in place (lines 70, 261, 266, 508, 512, 534, 1002, 1253, 1256, 1339), which git counts as one insertion and one deletion each; only rows 1172, 1174 and 1175 are pure deletions. The check fails on a correct edit. Fix: expect 13 changed lines (3 removed, 10 shortened) or use a word diff.

F3. Medium. Design line 508 ends with "The test's cases: ..." after the paragraph's last sentence; it lists the cases of test_inv001_fresh_state_root.py. Once the test name is deleted it describes a test that is no longer named. Line 1000 "each pinned by a test" has the same effect for the other test.

F4. Medium. Deleting "## The parts of preview.md" leaves SKILL.md line 96 saying `E-CLK-AMBIGUOUS` is "a finding in part 4 of the preview", with no ref defining the parts any more (the driver test test_drift.py line 138 still relies on `## Part 4` in the generated file).

F5. Medium. Task 5's acceptance says "the staged paths are the files named in this plan plus .dev/tasks", but no task stages anything; the rule that .dev/tasks is always staged has no step.

F6. Note. Task 5 orders "append paragraph with check output" before "run make sync-dev"; sync-dev and the checks must run first. The before-line-count of the design page is not captured in Task 4 (recoverable from git HEAD).

F7. Note. The Task 2 Triggers edit leaves a dangling comma and a misplaced "or"; it must read "..., or a coordinator session starts it ...".

F8. Note. Task 4 calls the risk row 2 column "Mitigation"; the header at design line 1336 is "What this design does".

F9. Note. Part B cites the planning skill's refs/return-contract.md as saying it does not call this skill; that file has no ClickUp text. The change is still true because nothing calls it (SKILL.md line 158 in the planning skill says it never writes to ClickUp).

F10. Note. Part C item 1 asks for a one-line meaning of `waits` and `next`, but the ref has none today (return-contract.md line 27), so the executor has to author it with no wording given.

```findings-v1
{"id":"F1","grade":"blocking","summary":"Task 3 drops how key is derived from the run id (SKILL.md:42) but resume prints no key=; a --resume in a fresh session cannot build the run folder."}
{"id":"F2","grade":"blocking","summary":"Task 4 acceptance 'git diff --stat shows only deletions plus the three-to-two edit' cannot hold: 10 of 13 edits modify a line in place."}
{"id":"F3","grade":"medium","summary":"Design line 508 keeps 'The test's cases: ...' after the test name is deleted; line 1000 'each pinned by a test' likewise."}
{"id":"F4","grade":"medium","summary":"Deleting 'The parts of preview.md' leaves SKILL.md:96 saying E-CLK-AMBIGUOUS is 'a finding in part 4 of the preview' with no ref defining the parts."}
{"id":"F5","grade":"medium","summary":"Task 5 acceptance names staged paths but no task stages anything; .dev/tasks always-staged rule has no step."}
{"id":"F6","grade":"note","summary":"Task 5 orders the check-output paragraph before make sync-dev; before-line-count of the design page is not captured in Task 4."}
{"id":"F7","grade":"note","summary":"Task 2 Triggers edit leaves a dangling comma and misplaced 'or'."}
{"id":"F8","grade":"note","summary":"Task 4 calls the risk row 2 column 'Mitigation'; the header is 'What this design does'."}
{"id":"F9","grade":"note","summary":"Part B premise cites a planning-skill ref that has no ClickUp text; the change is still true."}
{"id":"F10","grade":"note","summary":"Part C item 1 asks for a one-line meaning of waits and next with no wording given."}
```
