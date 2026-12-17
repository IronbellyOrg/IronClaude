692711c8a33171d69799053589580e3b4a0724b6
Review one task for spec compliance.

Task brief: ## Task 1: Fix `S/refs/map.md` (F1, F2, F3 and the approver-only list) and read it until a read finds none

Edit `S/refs/map.md` against `S/scripts/lib/mapcheck.py` (every `map_N` function and the runner), `workmap.py`, `rulings.py`, `assignment.py`, `state.py` and the `build map` and `check map` verbs of `S/scripts/iterplan.py` (`Ctx.config`, lines near 190 to 204). Items to re-read and fix where they hold:

- Line 57, a session `dependency` ruling "adds a hard edge that lanes and start lines use": the edge is added only when the ruling value fully matches the key form held at `workmap.py:33`, and any other value is ignored without a message (`workmap.py:665-667`); `S/refs/select.md:5` already says so. In the same sentence the approver-only ruling list omits `include`, `move` and `theme-owner`; read the whole sentence against `rulings.py` and make it match.
- Line 65 Stops: after the three codes it says no code of this wave raises `E-ITER-ROUTE-MISSING` or `E-ITER-NO-OWNER`; `build map` and `check map` can also stop with `E-ITER-RUN-NOT-FOUND` (no `config.lock.json`, exit 2), `E-ITER-CONFIG-INVALID`, `E-ITER-USAGE` for a missing `--run`, and exit 1 with `E-ITER-USAGE` for a table refusal. Read the raise sites and write the list from the code, comparing with the list at `S/refs/select.md:47`.
- Line 44, MAP-17: "a text the build shortened on purpose is exempt" must say the exemption is a fixed set of exact texts (`mapcheck.py:362-402`: issue references with a long title, the iteration name, the carry-over `remaining` and `why` notes, the left-out `detail`, plus the fenced `...` before its closing sign), and that another text the build shortens is not exempt.

Acceptance criteria:
- `S/refs/map.md` states each of the four items above as the code at the named lines does, and the ledger holds a `map.md` section with the code read, the order of events and each item marked held or not held with the reason.
- The ledger section shows that the last independent read came after the last edit of `S/refs/map.md` and reported no Blocking disagreement, or that five reads in a row each still reported some, with what is left and why. The count of every read is listed in order.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes after the pins that this task changed were updated in the same task; a pinned phrase removed from a copy of the ref still fails the test meant to catch it.
- `S/refs/map.md` holds no number written as a limit and no wide dash.

AC ids: T1.AC1, T1.AC2, T1.AC3, T1.AC4 (in source order, one per acceptance bullet)
Global constraints: - `S` below means `src/superclaude/skills/sc-iteration-plan-protocol`. The ledger is `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md` (a stub exists, first line `Status: STUB`). The verification is `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-3.md` (sections 2, 7 and 8). The brief is `.dev/brainstorms/20261209-iteration-planning-skill/build-i2e-brief.md`; where it differs from this plan, the brief wins.
- Fix the TEXT, never the code. Editable: the refs under `S/refs/`, `S/SKILL.md`, `S/data/error-codes.json` (every error-row edit is made in the `SKILL.md` table and in the JSON together, because a test compares them both ways), `src/superclaude/commands/iteration-plan.md`, `docs/user-guide/commands.md`, the two design copies `docs/designs/sc-iteration-plan.md` and `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (patched in place by hand, only where a sentence there states what the text now corrects), and tests. The only Python files that may change are tests. If a text disagrees with code that looks wrong against the design, change neither and put the question in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md` under the heading "Open code questions for the design owner".
- A cited line of the verification is a lead, not a fact. Each task re-reads the cited code lines itself, records in the ledger whether the item holds, and fixes only what holds. A report that does not hold is recorded with the reason and left alone. A statement the code does not show is deleted or written as "not stated", never guessed. A claim about a message, exit code or wave is read at the raise site, not copied from another ref.
- No size number anywhere as a limit. A count may appear only as a measured fact. Where a value lives in `S/data/*.json` or in a code constant, name the key or the constant and never copy the number. "Three review rounds" stays (it is the review engine's own cap).
- The independent read loop, which every task that edits a text runs. Edit the text. Then spawn a fresh read-only `reflect-reviewer` agent (a new agent for every read, never a continued one). Its prompt names only the file to read and the code files and functions the file names, and asks it to read every row, cell and sentence against the whole function it names and list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file (mark an omission COMPLETE-CLAIMING when the text reads as the whole rule; give text line, code line and what is wrong; say what it compared and found equal). The prompt never holds the task's notes, the verification's tables, earlier reads or a list of what changed. Wording that changes no condition is a note. The task re-reads the code line itself for each reported disagreement and fixes the text of each one that holds. Any edit of the text after a read, however small, means a new fresh read. The text is done only when its latest read came after its latest edit and reported no Blocking disagreement. Do not stop at three reads if the last read still finds one; stop only when a read finds none, or when five reads in a row each still find some, and then write down exactly what is left and why. The reader prompt files are saved next to the ledger entries' evidence under `./artifacts/` of this package.
- Ledger entry per text, appended stub-first to the ledger: the text, the code read, then one line per event in order ("edit", "read k: sha256 of the file the reader was given, N disagreements reported, H held" (M2) with each held one as text line, code line, what the text said, what the code does, what changed), a mark on the read that was last, and what is left. The first line of the ledger changes from `Status: STUB` to `Status: complete` only in the last task that appends to it. A text edit forced after Task 11 (by a failing test or sweep in Task 12 or Task 13) reopens the read loop for that text and the ledger entry before that task finishes (M6).
- A task that changes or removes a sentence that a test pins updates that pin in the same task (the pinned phrase lists and their paired negatives keep failing when the phrase is removed) and runs the file's tests before it finishes. The ClickUp skill's tests import eight names from `tests/skills/test_iteration_plan_protocol.py`: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`. Each stays importable with the same meaning.
- Never run a live GitHub or ClickUp write; never write to GitHub except pushing the branch. Never stage anything under `.claude/` (edit `src/`, run `make sync-dev`, then `make verify-sync`). Do not edit a finished plan package or the I-2d package. Plain English, no em dashes, no wide dashes in the skill text. `uv run` only; ruff is pinned at 0.15.20.
Start sha: 692711c8a33171d69799053589580e3b4a0724b6
Diff against the start snapshot: 
diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
index 428fabc5c..e808a558a 100644
--- a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
@@ -5,3 +5,58 @@ Status: STUB
 Per ref, one section, appended as the work proceeds. Each section holds: the code read; the order of events ("edit", "read k"); one line per read (number of disagreements reported, how many held, what changed for each: text line, code line, what the text said, what the code does, what changed); a mark on the read that was last; what is left and why.
 
 <!-- sections are appended below, one per ref -->
+
+## map.md
+
+Text: `src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md`. Reader report files: `drift-sweep-i2e-reads/map-read-1.md` to `map-read-15.md` (plus `map-read-10-aborted.md`, a read cut short by the worker and not counted). Reader prompts: `.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts/` (`reader-prompt-template.md` and `map-fills.md`, which gives the FILE and CODE values of reads 1 to 15; the filled prompts of reads 1 to 9 were not saved when sent, a deviation the result file names).
+
+Code read (whole functions): `scripts/lib/mapcheck.py` (every `map_N`, `bounded_forms`, `check`, `CHECKS`), `scripts/lib/rulings.py` (`add`, `_check_value`, the kind lists), `scripts/lib/workmap.py` (`load_inputs` edge building near lines 640 to 670, `build_tasks`, `sort_tuple`, lanes, start lines, write intents, the constant `KEY`), `scripts/lib/state.py` (`open_run`, `hold`, `refuse_if_stopped`, `check_install`, `ends_6`, `ends_7`, `safe_join`), `scripts/lib/assignment.py` (the candidate test the MAP checks use), `scripts/lib/config.py` (`validate`, the task id loop), `scripts/lib/tables.py` and `keys.py` (the error classes), `scripts/lib/planrecord.py` and `render.py` (the render refusal), `data/vocabulary.json` (ruling kind lists), `scripts/iterplan.py` (`Ctx.config`, `_main`, `_error_result`, `_build_map`, `_check_map`, `_facts`, `ruling_context`, `_ruling_add`).
+
+Items of the task:
+- Line 57, session `dependency` ruling "adds a hard edge": HOLDS. `workmap.py:665-667` adds the edge only when `KEY.fullmatch(value.strip())` (`KEY` at `workmap.py:33`); another value is ignored without a message; `rulings.py:197-221` accepts any non-empty value. Changed: the sentence now says the story named by the key waits for the story named by the value, only for a full story-key value, and otherwise nothing happens.
+- Line 57, approver-only list omits `include`, `move`, `theme-owner`: HOLDS. `data/vocabulary.json` `ruling_kinds_approver_only` holds ten kinds (`include`, `move`, `theme-owner`, `branch-role`, `pipeline`, `release-status`, `launch`, `assignee-remove`, `feature`, `task-merge`); `rulings.py:250-254` enforces it. Changed: the list is now the ten; the session kinds are the seven of `ruling_kinds_session` (the old text omitted `dependency` from the session list and `config-change`); the six approver-or-cited kinds are stated with the quoted-words rule (`rulings.py:255-259`); any person of the config may be `--by` for a kind that is not approver-only (`rulings.py:247-249`).
+- Line 65 Stops: HOLDS. `Ctx.config` (`iterplan.py:190-204`) raises `E-ITER-RUN-NOT-FOUND` (exit 2) for a missing or non-JSON `config.lock.json`; `config.validate` raises `ConfigError` (`E-ITER-CONFIG-INVALID`, exit 2) which is not a `ValueError` so it is not remapped; `_main` raises `UsageError` for a missing `--run` (`E-ITER-USAGE`, exit 2); `TablesError` and `KeysError` have no `code`, so `_error_result` (`iterplan.py:309-317`) reports `E-ITER-USAGE` with exit 1; `open_run` (`state.py:109-112`) and `safe_join` raise `E-ITER-RUN-NOT-FOUND`; `hold` raises `E-ITER-RUN-LOCKED` (exit 4); `E-ITER-OVERWRITE-REFUSED` only through a stored stop (`state.py:696`) because neither verb declares `writes`. Changed: the Stops section is now a list from the code, with the exit 1 cases without a code (wave 6 not ended, a cycle, a render or template failure, a missing or stale map, a failed check).
+- Line 44 MAP-17 exemption: HOLDS. `mapcheck.py:362-402`: the exemption is the exact strings of `bounded_forms` (issue reference with a long title, the iteration name, the carry-over `remaining` and `why`, the selection `detail`, each also with the bar replaced by a slash) plus the `...` before the fence close; everything else matching `...` or the ellipsis character fails. Changed: the row says so.
+- Further items that the readers found and that held, each fixed in the text: task id collision is refused first by the config check (`config.py:430-439`, exit 2) and again by `build map` (`workmap.py:310-317`, exit 1, no code) (reads 1); a `task-merge` ruling counts only while key and value equal a current proposal (`workmap.py:338-345`) (read 2); `build map` also stops with exit 1 on a render or template failure (`iterplan.py:1622-1623`) (read 2); MAP-21 units (read 3); `ruling add` refusals are not all listed, only the ones that decide the map (reads 3, 4, 5); MAP-17 fails any other ellipsis (read 4); MAP-19 drops problems holding the word `dash` (read 4); kind and priority wording when the field is absent or empty (read 4); `PLAN.md` holds a left-out count by reason in section 8 and story counts in the task and theme tables (read 5); dependents count once per kind (read 5); `assignee-remove` checks the `assignees` column of `ongoing.tsv` (read 6); MAP-7 tests only an earlier owner still in the config, the live read wording of MAP-2, merge-scope ordering within one owner (read 7); Complexity outside the three sorts after Complex (read 8); start lines take the closed state from `select`'s view, and the check runner catches only five kinds while the driver reports known errors (read 9).
+- Further items of reads 10 to 15, each re-read in the code and fixed in the text: MAP-16 `Feature` prefix test; `PLAN.md` section 12 count of stories without a Priority; MAP-2 board iteration order (`keys.tsv`, `board.tsv`, live read); a self-edge fails MAP-4; MAP-13 write access is the stricter of config and live read, an unknown or missing live read leaves the config value; "wide dash" is the em dash and the en dash only; write intents `assignee-remove` need a login assigned now in `issues.tsv` and not the owner's (reads 10 to 15).
+- Not changed, reader notes (N): "older than the run's files" is a byte comparison; "followed at once" allows whitespace; MAP-10 "open" has no filter in the code; notes on the approver wording of line 11 and line 13 (the build step does not read the author; `ruling add` and MAP-23 do).
+
+Events in order:
+- edit 1 (sha256 9d3d954694a7abb3cb5474ebc080c56ccaecb25a3458a886f896ccb4f672a860)
+- read 1: file sha256 9d3d954694a7abb3cb5474ebc080c56ccaecb25a3458a886f896ccb4f672a860, reported 3 (A=0, O=3, N=5), held 3, changed: task id collision sentence (line 11 and Stops), authorship of the approver-or-cited kinds (line 57), the no-state-file case of `E-ITER-RUN-NOT-FOUND`
+- edit 2 (sha256 780883623a42020cb1ab0fedb30037e86c90f91be3c206f52818e2009e79951e)
+- read 2: file sha256 780883623a42020cb1ab0fedb30037e86c90f91be3c206f52818e2009e79951e, reported 2 (A=0, O=2, N=4), held 2, changed: `task-merge` ruling must still equal a proposal; `build map` exit 1 on a render or template failure
+- edit 3 (sha256 c926273017e1cb01903aa7c88dbc5446574e61a943f3a596e01c3bc70e121115)
+- read 3: file sha256 c926273017e1cb01903aa7c88dbc5446574e61a943f3a596e01c3bc70e121115, reported 2 (A=0, O=2, N=6), held 2, changed: MAP-21 units; `ruling add` closed sets (and the "no header row" wording of the Stops table case, from note N2)
+- edit 4 (sha256 b2182c04dc587f1a623bd42b6ae87ad5f8b399601b099276a1f5ab5638f190fc)
+- read 4: file sha256 b2182c04dc587f1a623bd42b6ae87ad5f8b399601b099276a1f5ab5638f190fc, reported 4 (A=1, O=3, N=4), held 4, changed: kind and priority wording (A-1 held as an ambiguity: the default applies only to an absent field); MAP-17 plain search; MAP-19 `dash` filter; `ruling add` enumeration
+- edit 5 (sha256 57b82dd25854fed803e63357a4fd82ce132e49c1d00f5993f200ac806031b24d)
+- read 5: file sha256 57b82dd25854fed803e63357a4fd82ce132e49c1d00f5993f200ac806031b24d, reported 3 (A=1, O=2, N=7), held 3, changed: `PLAN.md` has count tables; dependents count once per kind; the `ruling add` list replaced by a statement that not all checks are listed
+- edit 6 (sha256 7d0bf207e849cb9510a99b758cfa55c2e582730324e18740d828dab9ffef509c)
+- read 6: file sha256 7d0bf207e849cb9510a99b758cfa55c2e582730324e18740d828dab9ffef509c, reported 1 (A=0, O=1, N=6), held 1, changed: `assignee-remove` login checked against `ongoing.tsv`
+- edit 7 (sha256 72b913d0ab7a2cb4860ef52949c5b6971bb26f2e3d38583aaece7dac41ef2462)
+- read 7: file sha256 72b913d0ab7a2cb4860ef52949c5b6971bb26f2e3d38583aaece7dac41ef2462, reported 1 (A=0, O=1, N=2), held 1, changed: MAP-7 earlier owner still in the config; MAP-2 live read wording (from N-1); merge-scope ordering within one owner (from N-2)
+- edit 8 (sha256 d3710bbd1bbee08c25bf0de39659ca0e711f1a46bb67d762034889af9a6a6d68)
+- read 8: file sha256 d3710bbd1bbee08c25bf0de39659ca0e711f1a46bb67d762034889af9a6a6d68, reported 1 (A=0, O=1, N=4), held 1, changed: Complexity missing or outside the three
+- edit 9 (sha256 a3d2189dca16466e53544dc4708a127f909f5842719a99f5f5189070d651814b)
+- read 9: file sha256 a3d2189dca16466e53544dc4708a127f909f5842719a99f5f5189070d651814b, reported 2 (A=0, O=2, N=5), held 2, changed: the state source of "closed story" in start lines; the check runner catches only five kinds, the driver reports known errors
+- edit 10 (sha256 4c9fbf44842269269b90d6bee999b1fba43940ec392ba04a278762f1ebbcbe48)
+- (attempt at read 10 aborted: the worker sent the reader a status message and it stopped early, so it is not counted; saved as `map-read-10-aborted.md`)
+- read 10: file sha256 4c9fbf44842269269b90d6bee999b1fba43940ec392ba04a278762f1ebbcbe48, reported 3 (A=0, O=3, N=4), held 3, changed: MAP-16 row, the `Feature` prefix test drops a line whose first cell starts with `Feature` (`mapcheck.py:346-352`); `PLAN.md` section 12 also counts stories without a valid Priority proposal (`planrecord.py:389-406`); MAP-2 board iteration comes from `keys.tsv`, then `board.tsv`, then the live read (`selection.py:333-347`)
+- edit 11 (sha256 7fc8831bfb54c3a8247048413213263c3e24648758b3a6e910ea411841b85fcf)
+- read 11: file sha256 7fc8831bfb54c3a8247048413213263c3e24648758b3a6e910ea411841b85fcf, reported 1 (A=0, O=1, N=8), held 1, changed: MAP-4 row, an edge of a story to itself is left out of the lanes (`workmap.py:139-143`, `207`) and fails MAP-4 (`mapcheck.py:84-97`, no `from != to` guard; no edge source refuses it, `workmap.py:619-637`, `665-667`)
+- edit 12 (sha256 4d2b21c8eeca452bdda5289b48df8348212ce40268a6ecbd015847590d07ee96)
+- read 12: file sha256 4d2b21c8eeca452bdda5289b48df8348212ce40268a6ecbd015847590d07ee96, reported 1 (A=0, O=1, N=4), held 1, changed: MAP-13 row, write access is the stricter of the config and the live read (`assignment.py:107`, `selection.py:113-119`)
+- edit 13 (sha256 596f46905f079f6d8fc7d7b472a449097648f911953055aeafc5f3929995c138)
+- read 13: file sha256 596f46905f079f6d8fc7d7b472a449097648f911953055aeafc5f3929995c138, reported 1 (A=0, O=1, N=6), held 1, changed: "wide dash" is only the em dash and the en dash (`render.py:15-18`, `118`; `mapcheck.py:410`; `planrecord.py:83`; `workmap.py:74`), in line 18 and the MAP-18 row
+- edit 14 (sha256 fa70f3a572628ea1e6f15eaee8bd08f5875092e32cbec828469d79061f1e908a)
+- read 14: file sha256 fa70f3a572628ea1e6f15eaee8bd08f5875092e32cbec828469d79061f1e908a, reported 1 (A=0, O=1, N=5), held 1, changed: MAP-13 row, a live read that is unknown or missing leaves the config value (`selection.py:113-119`)
+- edit 15 (sha256 ca0f2ce9c620f7fdb6a59a2211005ba274ccbce0fee0247a9ca391c909ef7bbd)
+- read 15: file sha256 ca0f2ce9c620f7fdb6a59a2211005ba274ccbce0fee0247a9ca391c909ef7bbd, reported 1 (A=0, O=1, N=3), held 1, changed: write intents, an `assignee-remove` needs a login that `issues.tsv` lists as assigned now, not the owner's, named by the ruling for that story (`workmap.py:410-452`, `612-615`); the ruling itself is checked against `ongoing.tsv` at `ruling add` (line 57)
+- edit 16 (sha256 69ad3fcfdb3d9008ade3d772d509f3fc1cf5bd72995c7d4e0f48bf3cb2297288)
+
+Test pins changed (same task, `tests/skills/test_iteration_plan_protocol.py`): in `REF_PHRASES["map.md"]` the pins for the task id collision (two pins), `E-ITER-ROUTE-MISSING`, kind and priority ordering, Complexity ordering, the dependents count, the count block and the live read wording (reworded again at edit 11 to "takes the board iteration from `keys.tsv`, replaced by `board.tsv` and then by the live read when those have one"); in `MAP_CONDITIONS["MAP-21"]` the pin for the time units. No pin was added or removed. Results after edit 16: `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` 728 passed; with `tests/commands/test_iteration_plan_command.py` and `tests/skills/test_iteration_plan_return_contract.py` 855 passed.
+
+LAST READ: read 15, 1 disagreement that holds. The five-reads exception applies (reads 10 to 15, six in a row, each still reported some that held: 3, 1, 1, 1, 1, 1; read 10 was the first read of edit 10 and it held three). The text was edited once more after read 15 (edit 16, the write intents sentence of line 13) to fix that one, and that last edit has not been read. Order of events at the end: last read (read 15), then last edit (edit 16).
+
+LEFT: (1) edit 16 is unread: one sentence (line 13, the `assignee-remove` condition: a login that `issues.tsv` lists as assigned now, not the owner's, named by the approver's ruling for that story). (2) Every read since read 5 found one to four low-impact omissions at the edge of what a sentence claims; none was a wrong statement (A=0 in every read from read 6 on). The reads keep finding one more edge case per read in checks that are complete-claiming at the cell level, and the later ones were all in the rows MAP-4, MAP-13, MAP-16, MAP-18, the write intents sentence and the PLAN.md counts. Notes the readers repeated and that were not changed (N): "older than the run's files" is a byte comparison; `owner_history` also holds the current owner; MAP-3's parenthesis is the failure message and the whole of sections 1 and 5 is compared; line 10 is broader than line 14 (line 14 states the exceptions); the dependents count has no `from != to` filter. (3) Two files feed the same assignee question and differ: `ruling add` checks the login of an `assignee-remove` ruling against `ongoing.tsv` (`iterplan.py:426-443`) while `build map` reads the assigned logins from `issues.tsv` (`workmap.py:612-615`); the text now names each file at its sentence, and no code was changed. (4) One open code question is returned in the worker report for the result file: `rulings.py:160-166` checks a `person` ruling against candidates only when the context supplies them, and `iterplan.py:428` always supplies an empty map, so the candidate check never fires through `ruling add`. The text of `map.md` no longer says anything about it.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
index 7d7e01175..e4051e7e7 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
@@ -8,18 +8,18 @@ Two verbs, no worker, both pure functions of the run's files: the same inputs al
 What the map holds:
 
 - Lanes per owner: the connected pieces of one owner's stories over the `hard`, `partial`, `planned-order` and `merge-scope` edges, each in topological order. An edge between two owners never shares a lane; it becomes a start check "between people".
-- Features and tasks: one task per person and feature that has a story of theirs, named `<feature id>-<person id>`. A `task-merge` proposal exists for a task that holds fewer stories than `tasks.min_stories` in the config (none when it is 0 or unset), and only into that person's largest task (ties go to the feature listed first in the config); the largest task itself never gets a proposal, even when it is below the minimum. The task id must also be unique: the build refuses a task id that two different pairs of feature and person would share. A merge takes effect only with the approver's `task-merge` ruling.
-- Story order in a lane: a story comes after its prerequisites; among stories that are free to go first, the order is the card's priority proposal (Urgent, High, Medium, Low), then its kind (gap-closer, enhancement, bug-fix, docs, test, chore, decision), then the story with the most direct dependents (counted as `hard`, `partial` and `planned-order` edges that point to it from a story of the plan, any owner, so a dependent with two edges to it counts twice), then the board's Complexity (Simple, Medium, Complex), then the size (smallest first), then the key. A story with no Priority proposal, or one outside the four, sorts after Low; a card with no kind counts as `chore` and a kind outside the list sorts last; a story with no Complexity on the board sorts after Complex; a size outside the list sorts last. Two stories joined by a merge-scope link are ordered by that same key unless that would close a cycle. Lanes are listed by their best story.
-- Write intents: only the assignee changes the plan needs. An `assignee-add` for a story whose owner is not assigned yet, and an `assignee-remove` only for a login the approver's `assignee-remove` ruling names; every other login that is assigned stays and becomes a start check. Each intent says whether the writer account lacks write access to the repository and who could make the write instead. The other board writes are planned at wave 10, not here.
-- Start lines: a story starts now only when nothing blocks it. Blocking is the story before it in its lane (the start line names it only when the story has no `hard` or `planned-order` prerequisite of the same owner; otherwise it names that prerequisite), a `hard` or `planned-order` prerequisite that is not planned (an outside item), a prerequisite of another owner (a start check "between people"), a world state, or another assigned login. Edges to a closed story are ignored, a `completion` or `conditional` edge only adds a note, a `partial` edge adds a note and, when the other story has another owner, a start check "between people", and for a merge-scope pair across two owners only the later story waits.
+- Features and tasks: one task per person and feature that has a story of theirs, named `<feature id>-<person id>`. A `task-merge` proposal exists for a task that holds fewer stories than `tasks.min_stories` in the config (none when it is 0 or unset), and only into that person's largest task (ties go to the feature listed first in the config); the largest task itself never gets a proposal, even when it is below the minimum. The task id must also be unique: the config check refuses a team file in which two different pairs of feature and person (every configured feature and `other`, with every person) would share a task id (`E-ITER-CONFIG-INVALID`, exit 2), and `build map` refuses a task id that two pairs would still share (exit 1, no error code). A merge takes effect only with the approver's `task-merge` ruling whose key and value still equal a proposal of the current build (a ruling that no longer matches is skipped without a message).
+- Story order in a lane: a story comes after its prerequisites; among stories that are free to go first, the order is the card's priority proposal (Urgent, High, Medium, Low), then its kind (gap-closer, enhancement, bug-fix, docs, test, chore, decision), then the story with the most direct dependents (counted as `hard`, `partial` and `planned-order` edges that point to it from a story of the plan, any owner, so a dependent with two edges of different kinds to it counts twice, while edges of one kind between the same two stories count once), then the board's Complexity (Simple, Medium, Complex), then the size (smallest first), then the key. A story whose Priority proposal is empty or outside the four sorts after Low; a card with no `kind` field counts as `chore` and a kind value outside the list (an empty one too) sorts last; a story whose Complexity on the board is missing or outside Simple, Medium and Complex sorts after Complex; a size outside the list sorts last. Two stories of one owner joined by a merge-scope link are ordered by that same key unless that would close a cycle. Lanes are listed by their best story.
+- Write intents: only the assignee changes the plan needs. An `assignee-add` for a story whose owner is not assigned yet, and an `assignee-remove` only for a login that `issues.tsv` lists as assigned to the story now, that is not the owner's and that the approver's `assignee-remove` ruling for that story names (compared without letter case); every other login that is assigned and is not the owner's stays and becomes a start check. Each intent says whether the writer account lacks write access to the repository and who could make the write instead. The other board writes are planned at wave 10, not here.
+- Start lines: a story starts now only when nothing blocks it. Blocking is the story before it in its lane (the start line names it only when the story has no `hard` or `planned-order` prerequisite of the same owner; otherwise it names that prerequisite), a `hard` or `planned-order` prerequisite that is not planned (an outside item), a prerequisite of another owner (a start check "between people"), a world state, or another assigned login. Edges to a closed story are ignored (the state is the one `select` sees: `keys.tsv`, replaced by the live read when one exists), a `completion` or `conditional` edge only adds a note, a `partial` edge adds a note and, when the other story has another owner, a start check "between people", and for a merge-scope pair across two owners only the later story waits.
 - Also in `plan/map.json`: each theme with its feature, reason and proposed owner, the owners each story has had in earlier builds (the previous `plan/map.json` is an input of the build), the task-merge proposals and merges, and a `problems` list.
-- Counts: `plan/map.json` holds the counts of stories, tasks, features and lanes, and per owner the stories and the lanes that start now, and the stories by size over all owners. Each overview repeats its owner's story count, size counts and lane counts. `PLAN.md` has no count block.
+- Counts: `plan/map.json` holds the counts of stories, tasks, features and lanes, and per owner the stories and the lanes that start now, and the stories by size over all owners. Each overview repeats its owner's story count, size counts and lane counts. `PLAN.md` carries none of these counts as a block; it holds a count of the left-out issues by reason (section 8) and a story count in its task and theme tables; when a story has no valid Priority proposal, section 12 also says how many.
 
-Owner-facing text goes through `lib/render.py`: every issue and pull request is named as repository, number and title, never as a bare number, and no wide dash is used. `build map` first rewrites a bare `#123` to `number 123`, a bare `PR 123` to `pull request 123` and a wide dash to a hyphen, and refuses (exit 1, nothing written) when a bare number is still left in the text; MAP-19 repeats the bare-number test over the written texts (MAP-18 tests the dashes).
+Owner-facing text goes through `lib/render.py`: every issue and pull request is named as repository, number and title, never as a bare number, and no wide dash is used (a wide dash is the em dash or the en dash; no other character is tested or rewritten). `build map` first rewrites a bare `#123` to `number 123`, a bare `PR 123` to `pull request 123` and a wide dash to a hyphen, and refuses (exit 1, nothing written) when a bare number is still left in the text; MAP-19 repeats the bare-number test over the written texts (MAP-18 tests the dashes).
 
-MAP-2 (every story is open and on the board in this iteration, the ending one or none) reads the state of a story from the snapshot's `keys.tsv` (a live read does not change it, as it does for `select`, and a story `keys.tsv` does not hold counts as open), takes the board iteration from the live read when one exists, and honours an approver's `include` ruling for a story still on an older iteration, as select rule 3 does; a later `exclude` or `move` ruling overrules it.
+MAP-2 (every story is open and on the board in this iteration, the ending one or none) reads the state of a story from the snapshot's `keys.tsv` (a live read does not change it, whereas for `select` it does, and a story `keys.tsv` does not hold counts as open), takes the board iteration from `keys.tsv`, replaced by `board.tsv` and then by the live read when those have one (a story the live read finds off the board or without an iteration then has none), and honours an approver's `include` ruling for a story still on an older iteration, as select rule 3 does; a later `exclude` or `move` ruling overrules it.
 
-A failed MAP check prints one result line with the number of problems and the first one, which starts with its check id (`MAP-1` to `MAP-26`); every problem, one per line with its check id, is in the `errors` list of that call's receipt file in the run's `receipts/` folder. Any MAP check can also fail with the problem `the check could not read the map` and the name of the error (a `KeyError`, `IndexError`, `TypeError`, `ValueError` or `StopIteration` inside the check, for example a key missing from `plan/map.json` or from another run file, or a value of the wrong type): that is a failure of that check, not a crash. An error of any other kind is not caught. Fix the cause in an earlier wave, rerun from there, then `build map` again. Never edit `plan/map.json` or `PLAN.md`.
+A failed MAP check prints one result line with the number of problems and the first one, which starts with its check id (`MAP-1` to `MAP-26`); every problem, one per line with its check id, is in the `errors` list of that call's receipt file in the run's `receipts/` folder. Any MAP check can also fail with the problem `the check could not read the map` and the name of the error (a `KeyError`, `IndexError`, `TypeError`, `ValueError` or `StopIteration` inside the check, for example a key missing from `plan/map.json` or from another run file, or a value of the wrong type): that is a failure of that check, not a crash. An error of any other kind is not caught by the check runner (the driver still reports a known error, such as a table or key error, with its own code and exit, as under Stops). Fix the cause in an earlier wave, rerun from there, then `build map` again. Never edit `plan/map.json` or `PLAN.md`.
 
 ## The 26 checks
 
@@ -28,24 +28,24 @@ A failed MAP check prints one result line with the number of problems and the fi
 | `MAP-1` | The selected issues, the stories of the map and the assignment rows are the same set. |
 | `MAP-2` | Every story is open (by `keys.tsv`). Its board iteration is empty, the plan's iteration or the ending one; an issue the approver's include ruling put in is exempt from this iteration test, not from the open test. |
 | `MAP-3` | Sections 1 and 5 of `PLAN.md` equal what `plan/map.json` rebuilds (story, link, start line, lane, gate). |
-| `MAP-4` | Two stories of one owner joined by a lane edge (hard, partial or planned-order) sit in one lane, the prerequisite first. |
+| `MAP-4` | Two stories of one owner joined by a lane edge (hard, partial or planned-order) sit in one lane, the prerequisite first. An edge of a story to itself is left out of the lanes and fails this check. |
 | `MAP-5` | A story that starts now is first in its lane and waits for nothing (no earlier story, no other person, no outside item, no world state, no assignee check); a story that waits for a world state names who settles it. |
 | `MAP-6` | The start line of a story makes only its owner the actor; the people named in a between-people check and the writer of an assignee check are the exceptions. The test is a plain substring match of every other configured person's name over the whole start text, so a resolver or a scope that holds such a name fails too. |
-| `MAP-7` | A story that changed owner during the run no longer shows the earlier owner's name on any `PLAN.md` line that holds the story's reference (not only its row), except inside a between-people mention. Only `PLAN.md` is tested, not the overviews. |
+| `MAP-7` | A story that changed owner during the run no longer shows the earlier owner's name on any `PLAN.md` line that holds the story's reference (not only its row), except inside a between-people mention. Only `PLAN.md` is tested, not the overviews, and only for an earlier owner who is still in the config. |
 | `MAP-8` | For each dependency between two planned stories, the dependent story is named in section 4 or 5 of `PLAN.md`; for each overlap between two planned stories, both issues are named in section 7. |
 | `MAP-9` | The gate of a story in the map is its card's gate, a gate other than none shows in section 11 of `PLAN.md`, and no gate sits on a selected issue that is outside the map. |
 | `MAP-10` | A recommended answer to an open question never decides a gate (tested only when the story's gate is not `none`) and never says to start now against the story's start line (tested for every story in the map). |
 | `MAP-11` | A between-people start check names the real owner of the story it waits for. |
 | `MAP-12` | Every planned `assignee-remove` has an approved `assignee-remove` ruling; the owner of each story is assigned or planned to be; every other assigned login stays only with a ruled removal or a start check. |
-| `MAP-13` | The owner of each story is active, has write access to its repository, has every capability the card needs and, for a person on a light load, the story fits the light profile (the owner must pass the candidate test of `assign`, except that the `shared-scope` exclusion of the light profile is not tested here). |
+| `MAP-13` | The owner of each story is active, has write access to its repository (the stricter of the config and the live read; a live read that is unknown or missing leaves the config value), has every capability the card needs and, for a person on a light load, the story fits the light profile (the owner must pass the candidate test of `assign`, except that the `shared-scope` exclusion of the light profile is not tested here). |
 | `MAP-14` | A story given to someone other than its area owner got there by a person ruling or by picked-up work, or the area owner is not a candidate (tested as in MAP-13, without the light profile's `shared-scope` exclusion). |
 | `MAP-15` | The link slices have no problems and an `apply links` dry run changes no file (it passes when the run has no link slices, and is skipped when the check has no run folder). |
-| `MAP-16` | Each overview's story count, lane counts (and how many start now), size counts match the map (the `By size` line is found by a plain substring test, so extra text after the expected counts passes), the number of table rows equals the owner's story count (the rows are counted, not compared), and every owner of a story has an overview. |
-| `MAP-17` | Every story has a number to link and a repository the config names, and no note is cut off with an ellipsis (a text the build shortened on purpose is exempt, and so is a fenced worker text that ends in `...` before its closing sign). |
-| `MAP-18` | No dash wider than a hyphen appears in `PLAN.md` or an overview. |
-| `MAP-19` | The owner-facing texts pass the render rules of `lib/render.py` (every issue named as repository, number and title). |
+| `MAP-16` | Each overview's story count, lane counts (and how many start now), size counts match the map (the `By size` line is found by a plain substring test, so extra text after the expected counts passes), the number of table rows equals the owner's story count (the rows are counted, not compared), a line whose first cell starts with `Feature` is taken for the header and is not counted (so a row whose feature name starts with `Feature` is missed), and every owner of a story has an overview. |
+| `MAP-17` | Every story has a number to link and a repository the config names, and no note is cut off with an ellipsis (`...` or `…`). The exemption is a fixed set of exact texts, each only in the shortened form the build wrote (and the same form with each bar replaced by a slash, for a table cell): the reference of an issue with a long title, the iteration name, the `remaining` and `why` notes of a carry-over row, and the `detail` of a selection row; and a fenced worker text that ends in `...` before its closing sign is exempt too. Any other text the build shortens is not exempt. The test is a plain search for `...` or `…` over `PLAN.md` and every overview after the exempt texts are taken out, so any other ellipsis fails, one in a title or a note that nobody cut off too. |
+| `MAP-18` | No dash wider than a hyphen (the em dash or the en dash, no other character) appears in `PLAN.md` or an overview. |
+| `MAP-19` | The owner-facing texts pass the render rules of `lib/render.py` (every issue named as repository, number and title). A problem whose message holds the word `dash` is left out, because MAP-18 owns the dashes; a bare number whose surrounding words hold `dash` (as in `dashboard`) is therefore not reported here. |
 | `MAP-20` | Every time in the texts (a stamp of the form `2026-12-12 05:56` or `2026-12-12T05:56`, with optional seconds and offset) is followed at once by its zone label, a short name and the zone in brackets, and the zone is the configured one. |
-| `MAP-21` | No number with a time unit (minutes or min, hours or hr, days, weeks, months, or h, d, w after a number; a decimal such as 1.5 hours counts) is used as a reason. The texts read are the detail and reason of each selection row, the detail of each assignment row, the reason of each ruling in force, the `fit-reason` field of the card of each story in the map (no other card field), and the answer of each question. |
+| `MAP-21` | No number with a time unit (minute, hour, day, week or month, singular or plural, `min`, `mins`, `hr`, `hrs`, or a single h, d or w after a number, in any letter case; a decimal such as 1.5 hours counts) is used as a reason. The texts read are the detail and reason of each selection row, the detail of each assignment row, the reason of each ruling in force, the `fit-reason` field of the card of each story in the map (no other card field), and the answer of each question. |
 | `MAP-22` | No branch name of 3 or more characters that the run knows (the role branches of the repositories in the facts and the branches in `ongoing.tsv`) appears in `PLAN.md` or an overview; the one allowed place is a `PLAN.md` line of the form `- <text> is <text> (from <text>)`, which the generated branch-role lines have, and an overview has no allowed place. The test is a plain substring match, so a short branch name fails on any word that contains it. |
 | `MAP-23` | Every ruling in force has a known kind, a reason, a source and a known person (or the session) as author; a ruling kind only the approver may record is recorded by the approver and its source carries the approver's quoted words. |
 | `MAP-24` | Each lane holds stories of its one owner. |
@@ -54,7 +54,7 @@ A failed MAP check prints one result line with the number of problems and the fi
 
 ## Rulings that change it
 
-Only the approver can record `feature`, `task-merge`, `assignee-remove`, `pipeline`, `release-status`, `launch` and `branch-role`. The session can record `goal`, `route`, `scope`, `note` and `start` with a cited source. `data/vocabulary.json` lists the kinds and who may record each; `ruling add` refuses a value outside its list. A `task-merge` ruling names the small task and the host proposed by the last `build map`, with the reason `small-task`; a `feature` ruling needs the reason `approver-choice`; an `assignee-remove` ruling names a login assigned on the issue; a session `dependency` ruling adds a hard edge that lanes and start lines use.
+Only the approver can record `include`, `move`, `theme-owner`, `branch-role`, `pipeline`, `release-status`, `launch`, `assignee-remove`, `feature` and `task-merge`: the author is the approver and the source carries the approver's quoted words (MAP-23 tests both). Every other kind can be recorded by the session or by any person of the config (`--by`). The vocabulary lists `dependency`, `route`, `scope`, `note`, `start`, `goal` and `config-change` as session kinds. For `exclude`, `person`, `umbrella-real-work`, `gate`, `answer` and `card`, a record made as the approver needs the approver's quoted words as the source. Every ruling needs a key, a reason and a source. `data/vocabulary.json` lists the kinds and who may record each; `ruling add` refuses a kind outside the list, the retired kind `assignee-keep`, and any key, value, `--by` or `--supersedes` that breaks a check of `add` and `_check_value` in `rulings.py`; this ref does not list all of those checks, only the ones below that decide the map. A `task-merge` ruling names the small task and the host proposed by the last `build map`, with the reason `small-task`; a `feature` ruling needs the reason `approver-choice`; an `assignee-remove` ruling names a login that the `assignees` column of `ongoing.tsv` lists for the story (compared without letter case; with no `ongoing.tsv` every such ruling is refused). A `dependency` ruling makes the story its key names wait, by a hard edge that lanes and start lines use, for the story its value names, but only when the value has fully the form of a story key such as `ABC-12`: a value of another form is ignored without a message (`ruling add` accepts any non-empty value).
 
 ## Ends when
 
@@ -62,4 +62,12 @@ Only the approver can record `feature`, `task-merge`, `assignee-remove`, `pipeli
 
 ## Stops
 
-`E-ITER-RULING-INVALID` (from `ruling add`), `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`. A cycle among one owner's stories makes `build map` fail with exit 1 and the message `<person>: a cycle among <keys>`, with no error code; no code of this wave raises `E-ITER-ROUTE-MISSING` or `E-ITER-NO-OWNER`. A task id that two pairs of feature and person would share also makes `build map` fail with exit 1 and no error code (the problem names both pairs).
+`E-ITER-RULING-INVALID` is raised by `ruling add`, not by `build map` or `check map`. Both verbs can stop with these codes:
+
+- `E-ITER-RUN-LOCKED` (exit 4): the run has no lock, or another session holds it.
+- `E-ITER-OVERWRITE-REFUSED` (exit 4): only when the run already holds a stop, because neither verb checks a file it writes.
+- `E-ITER-RUN-NOT-FOUND` (exit 2): no run folder (or a folder without `state.json`, or a path that leaves the run folder), a run without `config.lock.json` or with one that is not readable JSON, or a run without `facts.json`.
+- `E-ITER-CONFIG-INVALID` (exit 2): a `config.lock.json` that is readable but breaks a rule of the config.
+- `E-ITER-USAGE` (exit 2): `--run` is missing or an argument is wrong. A table of the run that a verb reads and that has no header row, has another header than its schema, has a row of the wrong width or a cell outside its closed list, and a broken key rule, are also reported with `E-ITER-USAGE`, but with exit 1.
+
+Exit 1 with no error code: `build map` when wave 6 has not ended; a cycle among one owner's stories (the message `<person>: a cycle among <keys>`); `build map` when an owner-facing text still breaks a render rule (a bare issue or pull request number or a wide dash) or a template field is left unfilled, with nothing written; `check map` when `plan/map.json` or `PLAN.md` is missing or the map is stale, and when a MAP check fails. No code of this wave raises `E-ITER-ROUTE-MISSING` or `E-ITER-NO-OWNER`. A task id that two pairs of feature and person would share is refused first by the config check (`E-ITER-CONFIG-INVALID`, above); when a pair still reaches the build, `build map` fails with exit 1 and no error code (the problem names both pairs).
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index b511bcd33..82276dede 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -459,7 +459,7 @@ MAP_CONDITIONS = {
         "is followed at once by its zone label, a short name and the zone in brackets",
     ],
     "MAP-21": [
-        "minutes or min, hours or hr",
+        "minute, hour, day, week or month, singular or plural",
         "a decimal such as 1.5 hours counts",
         "the detail of each assignment row",
         "the reason of each ruling in force",
@@ -1031,9 +1031,9 @@ REF_PHRASES: dict[str, list[str]] = {
     ],
     "map.md": [
         "fewer stories than `tasks.min_stories` in the config (none when it is 0 or unset)",
-        "the build refuses a task id that two different pairs of feature and person would share",
+        "the config check refuses a team file in which two different pairs of feature and person",
         "then the size (smallest first)",
-        "`PLAN.md` has no count block",
+        "`PLAN.md` carries none of these counts as a block",
         "every problem, one per line with its check id, is in the `errors` list",
         "It refuses with exit 1 when `plan/map.json` or `PLAN.md` is missing",
         "the dependent story is named in section 4 or 5 of `PLAN.md`",
@@ -1043,29 +1043,29 @@ REF_PHRASES: dict[str, list[str]] = {
         "that the run knows (the role branches of the repositories in the facts and the branches in `ongoing.tsv`)",
         "Every ruling in force has",
         "`task-merge` ruling names the small task and the host proposed by the last `build map`",
-        "with no error code; no code of this wave raises `E-ITER-ROUTE-MISSING`",
+        "No code of this wave raises `E-ITER-ROUTE-MISSING` or `E-ITER-NO-OWNER`",
         "for a merge-scope pair across two owners only the later story waits",
         "Any MAP check can also fail with the problem `the check could not read the map`",
         "An error of any other kind is not caught",
         "`build map` first rewrites a bare `#123` to `number 123`",
         "reads the state of a story from the snapshot's `keys.tsv`",
-        "takes the board iteration from the live read when one exists",
+        "takes the board iteration from `keys.tsv`, replaced by `board.tsv` and then by the live read when those have one",
         "the largest task itself never gets a proposal, even when it is below the minimum",
-        "a card with no kind counts as `chore` and a kind outside the list sorts last",
-        "with no Priority proposal, or one outside the four, sorts after Low",
-        "a story with no Complexity on the board sorts after Complex",
+        "a card with no `kind` field counts as `chore` and a kind value outside the list (an empty one too) sorts last",
+        "Priority proposal is empty or outside the four sorts after Low",
+        "a story whose Complexity on the board is missing or outside Simple, Medium and Complex sorts after Complex",
         "a size outside the list sorts last",
         "a story `keys.tsv` does not hold counts as open",
-        "a live read does not change it, as it does for `select`",
+        "a live read does not change it, whereas for `select` it does",
         "refuses (exit 1, nothing written) when a bare number is still left in the text",
         "MAP-19 repeats the bare-number test over the written texts (MAP-18 tests the dashes)",
         "otherwise it names that prerequisite",
         "from another run file, or a value of the wrong type",
         "a `KeyError`, `IndexError`, `TypeError`, `ValueError` or `StopIteration` inside the check",
-        "so a dependent with two edges to it counts twice",
+        "so a dependent with two edges of different kinds to it counts twice",
         "the start line names it only when the story has no `hard` or `planned-order` prerequisite of the same owner",
         "a `partial` edge adds a note and, when the other story has another owner, a start check",
-        "also makes `build map` fail with exit 1 and no error code (the problem names both pairs)",
+        "`build map` fails with exit 1 and no error code (the problem names both pairs)",
     ],
     "select.md": [
         "It refuses (exit 1, nothing written) unless wave 4 ended, and when an issue has no card",

Note: 16 new read-report files under .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e-reads/ (one per independent read, named <ref>-read-<k>.md) are left out of this diff to keep it readable; read them from disk when you need them. They are evidence files of the ledger section.


Codegraph context
index_state: fresh
checked_at: 2026-12-15T21:51:35Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changes skill text and test pin lists, no code symbol, so no dependent outside the diff was listed.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
index 73c56b728..e808a558a 100644
--- a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
@@ -8,7 +8,7 @@ Per ref, one section, appended as the work proceeds. Each section holds: the cod
 
 ## map.md
 
-Text: `src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md`. Reader report files: `drift-sweep-i2e-reads/map-read-1.md` to `map-read-15.md` (plus `map-read-10-aborted.md`, a read cut short by the worker and not counted).
+Text: `src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md`. Reader report files: `drift-sweep-i2e-reads/map-read-1.md` to `map-read-15.md` (plus `map-read-10-aborted.md`, a read cut short by the worker and not counted). Reader prompts: `.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts/` (`reader-prompt-template.md` and `map-fills.md`, which gives the FILE and CODE values of reads 1 to 15; the filled prompts of reads 1 to 9 were not saved when sent, a deviation the result file names).
 
 Code read (whole functions): `scripts/lib/mapcheck.py` (every `map_N`, `bounded_forms`, `check`, `CHECKS`), `scripts/lib/rulings.py` (`add`, `_check_value`, the kind lists), `scripts/lib/workmap.py` (`load_inputs` edge building near lines 640 to 670, `build_tasks`, `sort_tuple`, lanes, start lines, write intents, the constant `KEY`), `scripts/lib/state.py` (`open_run`, `hold`, `refuse_if_stopped`, `check_install`, `ends_6`, `ends_7`, `safe_join`), `scripts/lib/assignment.py` (the candidate test the MAP checks use), `scripts/lib/config.py` (`validate`, the task id loop), `scripts/lib/tables.py` and `keys.py` (the error classes), `scripts/lib/planrecord.py` and `render.py` (the render refusal), `data/vocabulary.json` (ruling kind lists), `scripts/iterplan.py` (`Ctx.config`, `_main`, `_error_result`, `_build_map`, `_check_map`, `_facts`, `ruling_context`, `_ruling_add`).
 
diff --git a/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts/map-fills.md b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts/map-fills.md
new file mode 100644
index 000000000..20bfa1f3b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts/map-fills.md
@@ -0,0 +1,9 @@
+Reader prompts of the independent reads of `refs/map.md` (Task 1).
+
+Each reader prompt is `./reader-prompt-template.md` with only the two placeholders filled: FILE is `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md` and CODE is the list below. Nothing else was added to a reader prompt. For reads 1 to 9 (the first worker) the filled text was not saved when it was sent; this file records the two values from the brief the worker was given, and the exact text is the template with these two values. For reads 10 to 15 (the second worker) the CODE list is the one given in its brief. Reads from Task 2 on save the full filled prompt per read in this folder.
+
+CODE, reads 1 to 9 (all under `src/superclaude/skills/sc-iteration-plan-protocol/`): `scripts/lib/mapcheck.py` (every `map_N` function and the runner), `scripts/lib/assignment.py`, `scripts/lib/rulings.py`, `scripts/lib/workmap.py`, `scripts/lib/state.py`, `scripts/iterplan.py` (the `build map` and `check map` verbs and `Ctx.config`, the shared run opening).
+
+CODE, reads 10 to 15 (same root): `scripts/lib/mapcheck.py` (every `map_N` function and the runner), `scripts/lib/assignment.py`, `scripts/lib/rulings.py`, `scripts/lib/workmap.py`, `scripts/lib/state.py`, `scripts/iterplan.py` (the `build map` and `check map` verbs, `Ctx.config` and the shared run opening), `scripts/lib/config.py`, `scripts/lib/tables.py`, `scripts/lib/keys.py`, `data/vocabulary.json`.
+
+The read that was aborted by a status message to the reader (`map-read-10-aborted.md`) is not counted.
diff --git a/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts/reader-prompt-template.md b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts/reader-prompt-template.md
new file mode 100644
index 000000000..b6f7f6ae8
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts/reader-prompt-template.md
@@ -0,0 +1,12 @@
+You are an independent, read-only reader of one text of a skill. You have not seen how the text was written or changed, and you must not ask. Work from /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2 and use absolute paths. Do not edit or run anything. The code is the only authority.
+
+Text to read: {FILE}
+Code to read against (read the WHOLE function each sentence names, not only the lines it cites): {CODE}
+
+Job: read every row, cell and sentence of the text against the code it names. Do not open `.dev/`, `tests/` or any design or planning document. For each place where the text
+- omits a condition the code enforces (mark it COMPLETE-CLAIMING when the text reads as the whole rule),
+- states a condition the code does not enforce,
+- or misstates a value, order, count, exit code, wave, error code, file or the set of things a list names,
+report: the text line (quote the words), the code `file:line`, and exactly what is wrong. Label each report A (text states something wrong), O (text omits something) or N (wording only: it changes no condition a reader would act on). Also list what you compared and found equal (the sentences with no disagreement), so a clean read is evidence.
+
+Rules: report only what you verified in the code; a doubt you could not verify is listed under "not verified", never as a disagreement. Do not suggest wording. Do not report the same defect twice. Return plain text: first the disagreements (A and O) with their evidence, then the notes (N), then the list of what held, then what you did not read.

Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e-reads/map-read-15.md:2 anchor="The reader prompt files are saved next to the ledger entries' evidence under `./artifacts/` of this package." chk=n,n,n,y family=reader-prompt-files-not-saved fix=save the template and each filled reader prompt under the package artifacts: reader prompts exist only in /tmp

Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
