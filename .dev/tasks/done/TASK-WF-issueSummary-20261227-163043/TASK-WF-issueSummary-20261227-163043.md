---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-163043
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1778, part 1 of 3: the ClickUp iteration skill

Source: ./source.md
Goal: The ClickUp iteration skill reads the planning skill's current story list, its apply step does not lose or hide work, and all 24 findings of the issue have a recorded part or outcome.

## Constraints

- This plan is part 1 of 3 and delivers one pull request. Part 1 is the eight findings of the ClickUp skill: C-0724, C-0819, C-0820, C-0821, C-0822, C-0851, C-0852, C-0861.
- Part 2 (planning skill, bad input refused instead of crashing): C-0725, C-0727, C-0728, C-0729, C-0730, C-0731, C-0825. Part 3 (planning skill, refresh and run files): C-0726, C-0823, C-0824, C-0826, C-0827, C-0828, C-0829, C-0862, C-0863. Parts 2 and 3 stay inside issue 1778; no sub-issue and no follow-up issue is filed.
- The pull request refers to the issue with "Refs", never with a closing word.
- Edit under `src/superclaude/` only, then `make sync-dev`. Nothing under `.claude/` is staged. No new dependency; the skill scripts stay standard library only.
- Every result word, stop code and exit code that the skill texts promise stays true: the code and `SKILL.md` and `refs/` change together.
- The full `make test` is not run locally; the hosted checks are the full gate.

## Phase 1: Read the planning skill's story list

## Task 1: Accept the current story list and keep cut titles within the limit

In `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py`, fix `read_handoff` (C-0724) and `clean_title` (C-0852). `build` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py` writes `handoff/stories.json` rows with a text `key`, a whole-number `number`, `repo` and `owner`, and no `title` or `url`; `read_handoff` looks only at `num`, `issue` and a whole-number `key`, so it skips every row. Read `number` too and keep the older names working. `clean_title` returns up to 111 characters when the first 108 hold no space; cut that case so the result is at most `TITLE_LIMIT`, without changing how a title with a space is cut. Tests go in `tests/skills/iteration_clickup/test_plan.py`.

Covers: REQ-1778002

Acceptance criteria:
- A test builds `handoff/stories.json` with the planning skill's own `handoffs.build` (not a hand-written fixture), passes the folder to `read_handoff`, and gets every story with its repository, number and owner and no warning; it fails on the unchanged code.
- A row in the older shape with `num` is still read, and a row with no number or no repository still produces the warning.
- A story from the current shape gets the default GitHub URL and an empty title, and `derive` and `preview` run to the end with it in a flow test of that story list (R1:F6).
- A 200-character title with no space is cut to exactly 110 characters ending in `...`, and `tests/skills/iteration_clickup/test_preview_iteration4.py` passes without regenerating its golden file.

## Phase 2: Make apply safe to rerun and honest about its result

## Task 2: Decide "this task is ours" the same way at derive and at apply

In `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py`, `_derive` adopts any live task with the same name and parent, while `_create_all` also compares the description and refuses other text (C-0819). Texts do not exist yet at derive, so use one shared test, in `lib/items.py`, on the lines of the item template that hold no `{{...}}` marker (F3): a description that holds those lines is this skill's item, anything else is not. ClickUp may not return a description as it was sent, so this test and the full-text comparison below use one shared normalisation on both sides: in every line drop a leading bullet marker (`-`, `*` or `+` followed by spaces) and backslash escapes before punctuation, collapse whitespace, and drop blank lines. `_read` runs it on each task and stores only the result (feature, task or neither) in `live.json`, not the text; `_derive` adopts on that result, stops with `E-CLK-STEP-ORDER` (`run read first`) when a saved row lacks it (F1), and reports a same-name, same-parent task that fails it as a finding. The tasks under a same-name feature that failed it are neither old items nor hand-made offers: `_derive` adds their ids to the `existing` set it passes to `rollover.old_items` and `rollover.handmade` (R1:N2). `_create_all` keeps its full-text comparison and uses it in recovery too (a `creating` or `unknown` line): of all same-name, same-parent tasks it adopts one that passes, and stops with `E-CLK-UNCERTAIN` if none does. The `E-CLK-UNCERTAIN` stop sentence and its `SKILL.md` error row say that no matching task is in the list, and that a same-name task with other text must be renamed or removed before `--resend` (R1:N1). Correct `refs/apply.md` to say so (F2). `refs/apply.md` and the `derive` wording in `SKILL.md` stay true.

Covers: REQ-1778002

Acceptance criteria:
- A test with a hand-made task of the wanted name and other description shows `derive` does not mark the item as existing, lists a finding naming it, and no subtask is created under it; the test fails on the unchanged code.
- A task created by this skill, with any filled texts, is still adopted by a later run's `derive`, and the existing flow tests in `tests/skills/iteration_clickup/test_flow.py` pass.
- A saved `live.json` whose rows lack that result makes `derive` stop with `E-CLK-STEP-ORDER` (F1).
- A test adds an issue to a feature after its tasks were created: a later `derive` still adopts the feature task (F3).
- A test changes a fixed template line of a feature task made by this skill: `derive` offers none of its subtasks for closing (R1:N2).
- A test leaves a create `unknown` with only a same-name, same-parent task of other text in the list: apply adopts nothing and stops with `E-CLK-UNCERTAIN`, and the printed stop says to rename or remove it (R1:N1); it fails on the unchanged code (F2).
- A test where the fake ClickUp in `tests/skills/iteration_clickup/world.py` returns every description with `*   ` bullets, backslash escapes and changed blank lines: a later `derive` still adopts this skill's items, and recovery of an `unknown` create adopts the task instead of stopping.
- The callers of `items_lib.name_items`, `items_lib.render` and `make_stub` keep working: `tests/skills/iteration_clickup/test_items.py` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1229

## Task 3: Survive a half-written record line and a create answer with no id

Depends on: Task 2

In `iterclick.py`, `class Record`: a process killed during `add` leaves a last line with no newline, and `last` then raises on every later run (C-0820). `add` writes and syncs the `creating` or `doing` line before the call it announces, so an unterminated, unparseable tail can be cut off safely: the key's previous line stands. Cut it before the next append, print it as a notice that does not make the apply partial (R1:F4), and read the file once per apply instead of once per row. A damaged line that is not the unterminated tail stays a refusal. A last line that parses but lacks only its newline is kept, and the newline is added before the next append (R1:F5). In `_create_all`, an answer without an id is recorded as `created` with the id `None` (C-0821): record it as `unknown` and stop with a write-failed stop, so the next run looks the task up by name. A `created` line already in a record with the id `None` is treated as `unknown`. Tests go in `tests/skills/iteration_clickup/test_flow.py` (fake world in `world.py`).

Covers: REQ-1778002

Acceptance criteria:
- A test cuts the last record line in half and applies again: the apply finishes, no task is created twice, and the notice is printed with outcome `complete` (R1:F4); it fails on the unchanged code.
- A test removes only the newline of the last record line of a stopped apply and applies again: every record line still parses; it fails on the unchanged code (R1:F5).
- A damaged line in the middle of the record still stops with `E-CLK-STATE`.
- A test makes `create_task` answer with no id: no `created` line and no id `None` is recorded, the apply stops non-zero, and a second apply adopts the task by name or stops with `E-CLK-UNCERTAIN`; it fails on the unchanged code.
- `_finish_apply`, `_settle_all` and `_create_all` read the same record object, and the existing tests of `--resend` and `E-CLK-UNCERTAIN` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1229

## Task 4: Do not report a partial apply as ok

Depends on: Task 3

In `_finish_apply` of `iterclick.py`, a partial apply prints `ITERCLICK apply ok` and exits 0 (C-0822). Print the status word `stop` and exit 1 while keeping `outcome: partial`, the counts, the findings, the `next` hint and `result.md`. Update the module header's exit-code sentence, `SKILL.md`, `refs/apply.md` and `src/superclaude/commands/iteration-clickup.md` where they describe exit codes or `partial`. In `SKILL.md` that includes the sentence "A stop prints its code and one plain sentence" and the error table, because a partial apply stops with no code (R1:F6).

Covers: REQ-1778002

Acceptance criteria:
- A test with a refused settle write shows exit code 1, a status line without the word `ok`, and `outcome: partial` in the result block and in `result.md`; it fails on the unchanged code.
- A complete apply and a dry run still exit 0, and the tests that call `apply` through `tests/skills/iteration_clickup/kit.py` are updated only where they expect the old code.
- `tests/skills/test_iteration_clickup_protocol.py` and `tests/commands/test_iteration_clickup_command.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1229

## Phase 3: Keep written texts and state the approval limit

## Task 5: Keep filled texts when the stub is prepared again

In `_texts` of `iterclick.py` and `make_stub` of `lib/items.py`, `texts --prepare` replaces a filled `texts.md` with an empty stub (C-0851). Carry over the filled what-and-why and acceptance lines of every item key that is still wanted (`read_text_file` already parses them); new items get the fill marker. Keep `refs/texts.md` true.

Acceptance criteria:
- A test fills the texts, runs `texts --prepare` again and finds the same text for the same item key; it fails on the unchanged code.
- A new item in the second run has the fill marker, a block for an item no longer wanted is gone, and the first line is `Status: incomplete` so `texts --check` must run again.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1229

## Task 6: Say in the module headers what the approval checks do not prove

Finding C-0861: both approval checks rest on values the calling agent supplies (`--by` is compared with the approver id from the team file, the approval line with a code the script printed, and an approver-only ruling only needs quoted words in its source). No stronger tie exists in the skill scripts today and this part adds none. State that plainly in the headers of `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`, `scripts/lib/rulings.py` and `scripts/lib/brief.py` of the planning skill, and in the approval section of the ClickUp skill's `SKILL.md`: the checks stop mistakes and stale previews, they do not prove a person sent the words; the protection is the skill's instructions and the account that is allowed to write.

Covers: REQ-1778002

Acceptance criteria:
- Each of the four headers and the ClickUp `SKILL.md` says the checks do not prove that a person approved; a test reads the four module docstrings for that statement and fails on the unchanged code.
- No check, stop code or behaviour changes, and the finding is recorded as open: the stronger tie (a stored chat message id or dashboard answer) is not built.

## Phase 4: Record the outcome of every finding

## Task 7: Write the finding outcome list for the pull request

Depends on: Task 6

Write `./artifacts/t7-findings.md`: one line for each of the 24 findings named in the Constraints, saying for part 1 findings other than C-0861 "fixed" with what changed and the test name, for C-0861 "limit documented, stronger tie not built, open" (R1:F7; a security finding to report before merge), and for the others "part 2" or "part 3" of issue 1778. The pull request body takes these lines, adds the commit id to each fixed line, and lists the empty previous-story titles from the current story list as a known note.

Covers: REQ-1778001, REQ-1778003, REQ-1778004, REQ-1778005

Acceptance criteria:
- The file holds exactly one line per C-number for all 24 findings, and no line says a finding moved to a follow-up issue.
- It records that no file was removed, moved or merged; if one was, it holds the `git grep -n -F` reference search made before the change and every hit was updated.
- It records the result of `uv run pytest tests/skills -q -k iteration`, `uv run pytest tests/commands -q -k iteration`, `make sync-dev && make verify-sync` and `make lint`, and that only files of this plan changed.
- It states that the pull request is opened with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude` and refers to issue 1778 with "Refs".
