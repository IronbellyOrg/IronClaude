d849b0c199616381fcc9702d2e6054240d3848e8
Review one task for spec compliance.

Task brief: ## Task 4: Audit every told sentence and matrix row for claims the driver cannot back (R-4 audit)

Create the stub `.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md` first (a heading, the method in two sentences and an empty table header: code, claim, driver site or "not built in this version", verdict, what changes), then fill it one row at a time. Read the `told` and `meaning` of every code in `src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json`, its row in `refs/errors.md`, the Error handling table of `SKILL.md` (about lines 105 to 115) and the code table and failure matrix of `docs/designs/sc-iteration-clickup.md` (rows about 817 to 880). For every sentence that claims one of: retries ("after its retries"), that nothing was written or sent ("nothing was written", "nothing more was written", "nothing was sent", "nothing is sent twice"), that something is "marked incomplete", that "the other changes went on", or "after the time shown", find the driver site (`scripts/iterclick.py`, `scripts/lib/clickup_api.py`, `scripts/lib/journal.py`, `scripts/lib/approvals.py`) that makes it true or false, and write the verdict. Expected verdicts, to be confirmed by reading, not copied: `E-CLK-READ` "after its retries" is false (only a GET 429 is retried once; `clickup_api.py` about lines 172, 186 to 195 and 216 to 223); `E-CLK-RATE-LIMITED` "after the time shown" is true (`iterclick.py` about lines 801 to 802 adds `retry_after`); `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED` ("so nothing was written") and `E-CLK-DELETE-REFUSED` ("nothing was sent") belong to steps S5 to S8 and the C-0 probe that this version does not build (`SKILL.md` lines 29 to 30 and 77 to 80), so the driver cannot confirm them; the design (page lines 751, 755, 800, 838) says the refusal comes before that step's first call, which backs "this step wrote nothing" and "no delete was sent" but not "nothing was written" for the whole run (a stop at S7 comes after S6 wrote); `E-CLK-WRITE-UNKNOWN`, `E-CLK-WRITE-FAILED`, `E-CLK-DRIFT` and `E-CLK-DUPLICATE-FOUND` get their verdict from the design or the driver, whichever builds them. Record the audit's open items (a sentence that the driver cannot confirm and that the plan leaves) as "design-backed, driver not built".

Acceptance criteria:
T4.AC1: `.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md` has no placeholder marker left, a row for every code whose told sentence or matrix row carries one of the claim words above (each row names a driver file and line, or "not built in this version" with the design line that backs it), and a final list "to change" naming each sentence that Task 5 will reword and each that is left.
T4.AC2: No file other than the audit is changed by this task.
Global constraints: - The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1d.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-2.md`, section 5. Verify each cited line against the file before editing it: the verification's line numbers for `refs/return-contract.md` (151 to 156, 170 to 183) do not exist in the 127-line file; the real places are lines 50 and 52 and the blocks `handoff/features/*.md`, `cards/*`, `plan/*` and `handoff/*` (found by heading, not by line number).
- The driver is the truth: nothing under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` is edited, and neither is the planning skill (`src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, or the history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md`, the new audit and the new result file.
- No size number is a limit anywhere: a count may appear only as a measured fact, and a closed list is compared by name. No em dash or en dash; plain English.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Both design copies stay byte-identical to each other (the tracked `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` and the untracked copy in the planning worktree); the public page `docs/designs/sc-iteration-clickup.md` differs from them on purpose (names left out) and receives the same text edits.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`).
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 9). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the project's pinned ruff (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 8 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only, with `sha256sum` before and after.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md`.
- The plan review of C-1c fell back to one reviewer (finding M-5); the result file records that (Task 9). This plan's own review runs with full reviewers.
Start sha: d849b0c199616381fcc9702d2e6054240d3848e8
Diff against the start snapshot: diff --git a/.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md b/.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md
new file mode 100644
index 000000000..0469a33c5
--- /dev/null
+++ b/.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md
@@ -0,0 +1,258 @@
+# Audit of the told sentences and matrix rows (C-1d, Task 4)
+
+Method: four places were searched with one fixed case-insensitive pattern (given under "Search hits"): every `told` and `meaning` line of `src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json`, every code row of `refs/errors.md`, lines 103 to 115 of `SKILL.md` (the Error handling table) and lines 806 to 881 of `docs/designs/sc-iteration-clickup.md` (the stop, wait and finding definitions, the failure matrix, the exit-code line and the code table). Every hit got a row or a written reason, every other line of those places was read in full, and every row was checked against the driver lines it cites (`scripts/iterclick.py`, `scripts/lib/clickup_api.py`, `scripts/lib/approvals.py`, `scripts/lib/state.py`, `scripts/lib/gh_read.py`); where this version builds no verb that raises the code (S5 to S8 and the C-0 write half: `SKILL.md` lines 29 to 30, 62 and 77 to 80) the row says "not built in this version" and names the design line that backs the claim.
+
+## Rows
+
+| Row | Code or place | Claim | Driver site, or "not built in this version" with the design line | Verdict | What changes |
+|---|---|---|---|---|---|
+| R1 | `E-CLK-READ`, told (json 166, errors.md row, design 866) | "failed after its retries, so nothing more was written" | `clickup_api.py:172` (a GET has two attempts, a write one), `:216-221` (only a 429 whose wait is at most `MAX_WAIT_SECONDS`, line 36, sleeps and is tried once more); a network error (`:186-196`), an unreadable answer (`:199-202`), a 5xx or another 4xx (`:222-224`) raise at the first failure; a stop writes the run's own files (`iterclick.py:1005-1008`) and no write to ClickUp exists in this version | false: only a 429 within the maximum wait is retried; "nothing more was written" is true of ClickUp only | Task 5 rewords the told sentence to "A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again." in the data and in `refs/errors.md` |
+| R2 | `E-CLK-READ`, meaning (json 165) | "the run stops, at S9 as at every other step" | `iterclick.py:799-803` (`_as_stop` turns a ClickUp error into a stop), `:3337-3339` (`_duplicate_scan` lists the scope with no catch) | true (corrected in C-1c) | none |
+| R3 | `E-CLK-RATE-LIMITED`, told (json 158, design 817 told cell) | "run resume after the time shown" | `iterclick.py:799-803` (`_as_stop` adds `retry_after` from `error.retry_at`; `:980` puts it in the stop record), `clickup_api.py:219` and `:253` (the two reachable raises carry the time); `:203` raises without it but is `pragma: no cover` and cannot be reached; the two direct `_stop_for` raises at `iterclick.py:348` and `:422` belong to the C-0 read probe (`probe`, line 600), not to a step the code lists, and carry no time | true for the steps the code lists (S0, S1, S6 to S9); the probe's own reads show no time | none |
+| R4 | `E-CLK-RATE-LIMITED`, meaning (json 157) | "HTTP 429 that the helper's rule does not absorb" | `clickup_api.py:216-221` (a GET 429 with a wait of at most 60 seconds waits and is tried once more; a second 429, a write, or a longer wait raises), `:252-253` (a stored pause over 60 seconds raises) | true | none |
+| R5 | `E-CLK-WORKER-STALLED`, meaning and design rows 829 and 868 (json 182, 183) | "failed twice, or the planning skill's worker verb refused"; "the worker is replaced once"; "a refused preflight never falls back to an unguarded writer" | `iterclick.py:2548-2573` (`_give_back`: the first failure of a job is given back once, the second raises the stop; a cause other than a failed check raises at once for job 2); called at `:2660`, `:2674`, `:2676`; a refusal of the worker verb (`ended["ok"]` false for a cause other than the guard not running) raises at once at `:2642-2643` and is never given back | true | none |
+| R6 | `E-CLK-TEXT-CHECK`, told and meaning, and design row 869 (json 190, 191) | "failed the rule shown twice" | `iterclick.py:2548-2557` (job 2 with `cause == "check"` raises the code with the first failure's item and rule, and `failures=len(failures)`) | true | none |
+| R7 | `E-CLK-PAGE-CAP` (json 149, 150; design rows 819 and 864; `SKILL.md:111`) | S1: stop; S9: "the duplicate scan is marked incomplete instead"; "no duplicate can be ruled out" | `iterclick.py:1577` (`read` raises the stop), `:3337-3339` and `:3403` (`_duplicate_scan` does not stop: `scan` carries `complete: False`), `:3689` and `:3719` (`finish` prints "scan incomplete" and sets `"scan": "incomplete"`), `clickup_api.py:285-307` (`list_tasks` returns `complete` False at `max_pages`) | true | none |
+| R8 | `E-CLK-NOT-A-PERSON-SESSION`, told (json 11) and `SKILL.md:105` | "so it did not run"; "Stop at once, run nothing and print no block" | not built in this version as a verb: it is a rule for the session (`SKILL.md:48`, `commands/iteration-clickup.md:89`), and no script names the code; no verb runs when the session stops there | true by the protocol text; the driver has no site | none |
+| R9 | `E-CLK-RUN-LOCKED` (json 26, `SKILL.md:107`, design 849) | "a lock is never removed for its age, only a take-over moves it" | `state.py:232` ("A lock that exists is `E-CLK-RUN-LOCKED` whatever its age"), `iterclick.py:2953` (a held lock without `--take-over` is left as found) | true | none |
+| R10 | `E-CLK-APPROVAL-STALE`, told (json 207, errors.md row) | "so nothing was written" | the told sentence is about the approve-time check (S6 to S8), which is not built in this version (design page 751, "before its first call", backs "this step wrote nothing"); but `approvals.py:59` (`_strip_bytes`: no block, two blocks or an end before its begin) and `:125` (`digest`: an owner file cannot be read) raise the code, and the built `preview` verb reaches both (`iterclick.py:2856` `approvals.digest`, `:2871` `check_codes_only_in_block` through `strip_block`) after it wrote `preview.json` and the owner files (`:2847`, `:2852`) | false as a whole-run reading; the sentence means no ClickUp write (a stop also writes `record.md` and `state.json`, design page 1062); on the `preview` path the sentence ("the files you approved have changed") does not describe the refusal at all | Task 5 rewords the told sentence to "... so this step wrote nothing; ..." in the data and in `refs/errors.md`; the `preview` path is an open item (outside the plan's edit list) |
+| R11 | `E-CLK-NOT-APPROVED`, told (json 215, errors.md row) and design row 872 | "so nothing was written" | not built in this version (S6 to S8 and the probe's cleanup); design page 800 ("before any call") backs "this step wrote nothing" | false as a whole-run reading, as R10 | Task 5 rewords the told sentence to "... so this step wrote nothing; ..." in the data and in `refs/errors.md` |
+| R12 | `E-CLK-DELETE-REFUSED`, told (json 223, errors.md row) | "nothing was sent" | not built in this version (the C-0 write half); design page 755 ("all before the `DELETE` is sent") backs "no delete was sent"; the probe's earlier reads and its create were sent | false as worded | Task 5 rewords the told sentence to "... no delete was sent, so remove it by hand." in the data and in `refs/errors.md` |
+| R13 | `E-CLK-DELETE-REFUSED`, meaning (json 222), design rows 838 and 873, and the "nothing is deleted" of row 839 | "Nothing is sent."; "sends nothing"; "so nothing is deleted" | not built in this version; the subject of each sentence is the `DELETE` (design pages 755, 783, 838 and 873) | true as scoped | none (a different tense from "nothing was sent", so Task 6's phrases do not match them) |
+| R14 | `E-CLK-WRITE-UNKNOWN`, told and meaning, and design rows 820, 837 and 839 (json 239, 240; errors.md row) | "never resent automatically"; "Nothing is sent twice"; "an `intent` with no later event is settled by the reconcile on resume, so nothing is sent twice" | not built in this version (S6 to S8, the C-0 write half); design page 820 (no answer after a POST: "stops the write step; on resume the reconcile settles it") and 837 (`reason=unexpected`); the outer catch that prints `reason=unexpected` is built (`iterclick.py:853`, `:1025`) and sends nothing | design-backed, driver not built | none |
+| R15 | `E-CLK-WRITE-FAILED`, told, and design rows 810 and 816 (json 248; errors.md row) | "the other changes went on"; "other rows go on" | not built in this version (S6 to S8); design page 810 ("Finding. Not a stop: the run goes on") and 816 ("that row is not done ... other rows go on") | design-backed, driver not built | none |
+| R16 | `E-CLK-DRIFT`, told (json 256; errors.md row) and design rows 822 and 823 | "so it was left alone"; "that change is not written"; "the `update-text` row is never sent" | not built in this version (S6 to S8; `drift` in the driver is the live-assignee list of `iterclick.py:3134-3176`, which writes nothing); design page 810 and rows 822 and 823 | design-backed, driver not built | none |
+| R17 | `E-CLK-DUPLICATE-FOUND`, told, and design rows 810, 836 and 878 (json 264; errors.md row; `SKILL.md:115`) | "Nothing is deleted"; "deletes nothing"; "never delete it" | `iterclick.py:3242` ("deletes nothing"), `:3337-3339` and `:3403` (the scan only lists; `finish` prints the lists), no `DELETE` call exists outside the C-0 probe; the finding does not stop the run (`SKILL.md:115`; `finish` outcome `partial`) | true | none |
+| R18 | Design page 808 (stop definition) | "nothing more is written in this run" | `iterclick.py:1005-1008` (a stop writes `result.md`, and a `--plan-run` start writes its contract); the next sentences of the same paragraph name the result block and that contract | loose but qualified by the same paragraph; the design's own definition, not a told sentence | none (not in the plan's edit list) |
+| R19 | Design failure-matrix row 817 (rate limit, HTTP 429) | "a read waits once ... and retries once"; "a `PUT` is not retried"; "the helper never retries a write"; "a second 429 on a read, or a wait over 60 seconds: the stop and the earliest retry time in `state.json`" | `clickup_api.py:172` (writes get one attempt), `:216-221` (a GET waits and is tried once more), `:218` and `:252-253` (a second 429 or a wait over `MAX_WAIT_SECONDS` raises at once), `iterclick.py:801-802` and `:980` (the retry time goes into the stop record) | true | none |
+| R20 | `E-CLK-AUTH` (json 85; design row 818) | "makes no further call; at S0 this is before any preview" | `iterclick.py:331-333` (`_stop_for` raises the stop at once), `clickup_api.py:214-215` (a 401 or 403 raises `auth`), `iterclick.py:1462-1467` (intake: the first ClickUp call, before the preview verb) | true | none |
+| R21 | `E-CLK-READ`, design matrix row 821 | "no write follows a failed read" | a stop ends the verb (`iterclick.py:799-803`); no write to ClickUp exists in this version; the run's own files are still written (`:1005-1008`, R18) | true for ClickUp, and the design's own definition (page 808, R18) covers the run's own files | none |
+| R22 | `E-CLK-READ` and `E-CLK-RATE-LIMITED` code-table rows 865 and 866, and the exit-code line 843 | "stop (in S9 a note only)"; "a GET failed after its retries; in S9 the duplicate scan is marked incomplete instead"; "3 a read failed after its retries" | as R1, R2 and R7: at S9 a rate limit and a failed read are stops (`iterclick.py:799-803`, `:3337-3339`); only the page cap is a note (R7); `SKILL.md:111` and the data say the same | false (retries; S9) | Task 7 changes the kind cell of both rows to `stop`, rewrites the meaning cell of row 866 and the exit-code sentence, in the page and in the tracked copy |
+| R23 | Design pages 499, 843 and 1062 (exit code 3 and `E-CLK-READ` sentences) | "after its retries" (and, at 499, "(ClickUp or GitHub), nothing written") | `clickup_api.py:172, :186-196, :216-224` for ClickUp; GitHub reads: `gh_read.py:80-93` (three tries, None after the third), `iterclick.py:1613-1620` ("never a stop"); `:1005-1008` for what a stop writes | false (retries, GitHub, "nothing written") | Task 7 rewords the places, in the page and in the tracked copy |
+| R24 | `E-CLK-NO-TOKEN`, design row 826 (json 53) | "stops before any read" | `iterclick.py:1418-1419` (intake step 2 raises before `_needs_plan_skill`, before `client.get_user` at `:1462`) | true | none |
+| R25 | `E-CLK-NEEDS-PLAN-SKILL`, design row 830 (json 77) | "stops at S0, before any read" | `iterclick.py:1267-1276` and `:1420` (intake step 3, before `:1462`) | true | none |
+| R26 | `E-CLK-LIST`, design row 827 (json 92, 93) | "stops at S0, before any listing" | `iterclick.py:1309-1322` (`_check_list` raises) called at `:1467` after the user read at `:1462` and before any task listing (`read` is the first verb that lists tasks, `:1629`) | true | none |
+| R27 | `E-CLK-WRITER`, design row 835 (json 108, 109) | "stops at S0, before any listing" | `iterclick.py:1462-1466` (the raise follows the user read, before `_check_list` at `:1467` and any task listing) | true | none |
+| R28 | `E-CLK-PREVIOUS-MISSING`, design row 831 (json 132, 133) | "stops at S0, before any listing" | `iterclick.py:1363-1392` and `:1494` (intake step 11 raises; intake lists no tasks) | true | none |
+| R29 | `E-CLK-ITERATION-KEY`, design row 832 (json 124, 125) | "makes no run folder and no index line" | `state.py:633-654` (the conflict is raised at `:633`, before the `_append` at `:654`), `iterclick.py:1431` (`iteration_key`) before `:1432` (`new_run`) | true | none |
+| R30 | `E-CLK-STATE-INVALID`, design row 833 (json 116, 117) | "no write for that iteration"; "the run's own iteration goes on and that part is listed as not built" | `journal.py:351` and `:916` (refused before anything is appended), `inputs.py:644`; `iterclick.py:3298` (another iteration that cannot be read does not stop the run's own) | true for the causes the row names (the state folder and the records); the same code is also raised by `approvals.py` through the built `preview` verb after its writes (R31) | none |
+| R31 | `SKILL.md:110` (A run file or the state folder cannot be read) | "when `read` stops, it writes no `live/` file, and when `preview` stops, it writes none of its files" | `iterclick.py:1633-1634` (`read` writes the ClickUp file last, nothing when a read stops it); but `preview` writes `preview.json`, `changes.json`, `handmade.json` (`:2840-2847`) and the owner files (`:2849-2852`) and only then can raise `E-CLK-APPROVAL-STALE` or `E-CLK-STATE-INVALID` at `:2856` (`approvals.digest`, `approvals.py:104`, `:125`) and `:2871` (`approvals.py:59`, `:95`) | true for `read`; false for a `preview` stop after the first write (a defensive refusal of its own file, reachable only when an owner file has no single approval-lines block) | not changed here: `SKILL.md` is outside the plan's edit list; an open item for the result file |
+| R32 | `E-CLK-UNMAPPED-MATCH`, design rows 834 and 874 (json 231, 232; `SKILL.md:114`) | "creates nothing; no push line while one exists"; a finding in S2, the stop in S6 | `lib/preview.py:794-799` (the finding is listed in part 4 of the preview), `iterclick.py:1695`; S2 is read only; the stop in S6 and the push line are not built in this version (design 834 and 874) | true for S2; design-backed for S6 | none |
+| R33 | `E-CLK-AMBIGUOUS`, design row 828 (no hit text in json) | "no create; waits for one `adopt` ruling" | `lib/preview.py:789-793` (a finding of S2 in a `--plan-run` start); no create exists in this version; rulings are not built | true; design-backed for the wait after S5 | none |
+| R34 | Design row 824 (a mapped item not found or not readable) | "neither is proof of deletion. An old item: no action. A current item: no create row by itself" | `iterclick.py:1592-1596` (`read` records `missing` or `inaccessible`), `lib/preview.py:821` and `:843` (part 4 lists the item and says a replacement needs a recreate ruling, "not built") | true; the tombstone event of the row is not built (S6 to S8) | none |
+| R35 | Design row 825 (a rollover applied in part) | "never a second comment"; `--resume` reads each task again | not built in this version (S6 to S8 apply); design page 825 | design-backed, driver not built | none |
+| R36 | `SKILL.md:106` usage row | "nothing is written and no block is printed" | `iterclick.py:3723-3724` (`_check_usage`: "each one prints usage and writes nothing") | true | none |
+| R37 | `SKILL.md:111` read row | "when `read` stops, no `live/` file is written"; the S9 sentence | `iterclick.py:1633-1634` (as R31); the S9 sentence as R7 and R22 | true | none |
+| R38 | `SKILL.md:114` approvals row | "a message that asks for an approval or a write is answered with the fixed sentence of `refs/approve.md` and no verb runs" | no verb named approve or apply is registered (`@register` at `iterclick.py:1192, 1408, 1629, 2173, 2685, 2774, 2992, 3130, 3576`); the sentence is a rule for the session | true by the protocol text and the registered verbs | none |
+| R39 | `templates/build/status.md:3` | "Nothing was written to ClickUp or GitHub" | the `status` verb is read only (`READ_ONLY = ("status",)` in `iterclick.py`; `SKILL.md:62`, `:68`) | true | none |
+| R40 | Design page 880 | "no other code is added" | prose about the count of codes, no behaviour | not a claim of the five kinds (listed for the ledger) | none |
+
+## Search hits
+
+The one pattern, case-insensitive, searched with `grep -n -i -E` over exactly the places below: `retr|twice|nothing|none|never|\bno\b|not |writ|wrote|\bsen[dt]\b|delet|call|before any|before the first|incomplete|went on|goes on|go on|time shown|left alone`. Scope: the `told` and `meaning` lines of the data file, the code rows of `refs/errors.md`, lines 103 to 115 of `SKILL.md`, and lines 806 to 881 of the design page. Each hit line has one outcome: a row of the table above, or an "excluded" reason in one clause. The three reasons are: X1 (a state or a condition is named, none of the five claim kinds), X2 (the matched word is used in another sense), X3 (about the text of a message or about asking the person, not a write, send, retry, incomplete mark or resume time); each excluded line below spells its reason out.
+
+### `data/error-codes.json` (the `told` and `meaning` lines)
+
+| Line | Matched | Outcome |
+|---|---|---|
+| json:10 | never | row R8 |
+| json:11 | not | row R8 |
+| json:18 | no | excluded: names a state or a condition, none of the five claim kinds |
+| json:19 | no | excluded: names a state or a condition, none of the five claim kinds |
+| json:26 | writ, never | row R9 |
+| json:35 | no | excluded: names a state or a condition, none of the five claim kinds |
+| json:36 | not | excluded: names a state or a condition, none of the five claim kinds |
+| json:43 | never | excluded: about the text of a message or about asking the person, not a write, send, retry, incomplete mark or resume time |
+| json:53 | not, never | excluded: about the text of a message or about asking the person, not a write, send, retry, incomplete mark or resume time |
+| json:61 | not | excluded: names a state or a condition, none of the five claim kinds |
+| json:68 | not | excluded: names a state or a condition, none of the five claim kinds |
+| json:69 | not | excluded: names a state or a condition, none of the five claim kinds |
+| json:77 | not | excluded: names a state or a condition, none of the five claim kinds |
+| json:85 | not, writ | excluded: names a state or a condition, none of the five claim kinds |
+| json:92 | not | excluded: names a state or a condition, none of the five claim kinds |
+| json:93 | not | excluded: names a state or a condition, none of the five claim kinds |
+| json:100 | no | excluded: names a state or a condition, none of the five claim kinds |
+| json:101 | no | excluded: names a state or a condition, none of the five claim kinds |
+| json:108 | not, writ | excluded: names a state or a condition, none of the five claim kinds |
+| json:109 | writ | excluded: names a state or a condition, none of the five claim kinds |
+| json:117 | not | excluded: names a state or a condition, none of the five claim kinds |
+| json:125 | send | excluded: names a state or a condition, none of the five claim kinds |
+| json:132 | no | excluded: names a state or a condition, none of the five claim kinds |
+| json:133 | not, none | excluded: names a state or a condition, none of the five claim kinds |
+| json:140 | no | excluded: names a state or a condition, none of the five claim kinds |
+| json:141 | nothing | excluded: the matched word is used in another sense |
+| json:150 | no | row R7 |
+| json:157 | not | row R4 |
+| json:158 | time shown | row R3 |
+| json:166 | retr, nothing, writ | row R1 |
+| json:182 | twice | row R5 |
+| json:183 | writ, not, no | row R5 |
+| json:190 | twice | row R6 |
+| json:191 | writ, twice | row R6 |
+| json:198 | not | excluded: names a state or a condition, none of the five claim kinds |
+| json:199 | not, sent | excluded: names a state or a condition, none of the five claim kinds |
+| json:207 | nothing, writ | row R10 |
+| json:214 | no | excluded: names a state or a condition, none of the five claim kinds |
+| json:215 | no, nothing, writ, send | row R11 |
+| json:222 | delet, not, nothing, sent | row R13 |
+| json:223 | not, delet, nothing, sent | row R12 |
+| json:231 | no | excluded: names a state or a condition, none of the five claim kinds |
+| json:232 | no | excluded: names a state or a condition, none of the five claim kinds |
+| json:239 | no, sent, never, call | row R14 |
+| json:240 | not, sent, nothing, twice | row R14 |
+| json:247 | call | excluded: names a state or a condition, none of the five claim kinds |
+| json:248 | call, went on | row R15 |
+| json:256 | left alone | row R16 |
+| json:263 | twice | excluded: names a state or a condition, none of the five claim kinds |
+| json:264 | twice, nothing, delet | row R17 |
+
+Hit lines: 50 of 64 `told` and `meaning` lines.
+
+### `refs/errors.md` (the code table rows)
+
+| Line | Matched | Outcome |
+|---|---|---|
+| errors.md:7 | none, no, not | rows R8 (the sentences of error-codes.json:10, 11) |
+| errors.md:8 | no | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:18, 19) |
+| errors.md:9 | writ | rows R9 (the sentences of error-codes.json:26) |
+| errors.md:10 | not | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:35, 36) |
+| errors.md:12 | no, not, never | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:53) |
+| errors.md:13 | not | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:61) |
+| errors.md:14 | not | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:68, 69) |
+| errors.md:15 | not | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:77) |
+| errors.md:16 | call, not, writ | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:85) |
+| errors.md:17 | not | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:92, 93) |
+| errors.md:18 | no | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:100, 101) |
+| errors.md:19 | writ | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:108, 109) |
+| errors.md:20 | not | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:117) |
+| errors.md:21 | send | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:125) |
+| errors.md:22 | not, none | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:132, 133) |
+| errors.md:23 | nothing | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:140, 141) |
+| errors.md:24 | no | rows R7 (the sentences of error-codes.json:150) |
+| errors.md:25 | time shown | rows R3, R4 (the sentences of error-codes.json:157, 158) |
+| errors.md:26 | retr, nothing, writ | rows R1 (the sentences of error-codes.json:166) |
+| errors.md:28 | writ, not, no | rows R5 (the sentences of error-codes.json:182, 183) |
+| errors.md:29 | writ, twice | rows R6 (the sentences of error-codes.json:190, 191) |
+| errors.md:30 | writ, delet, not, sent | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:198, 199) |
+| errors.md:31 | nothing, writ | rows R10 (the sentences of error-codes.json:207) |
+| errors.md:32 | no, nothing, writ, send | rows R11 (the sentences of error-codes.json:214, 215) |
+| errors.md:33 | delet, not, nothing, sent | rows R12, R13 (the sentences of error-codes.json:222, 223) |
+| errors.md:34 | no | excluded: names a state or a condition, none of the five claim kinds (the sentences of error-codes.json:231, 232) |
+| errors.md:35 | writ, not, sent, nothing, twice | rows R14 (the sentences of error-codes.json:239, 240) |
+| errors.md:36 | writ, call, went on | rows R15 (the sentences of error-codes.json:247, 248) |
+| errors.md:37 | left alone | rows R16 (the sentences of error-codes.json:256) |
+| errors.md:38 | twice, nothing, delet | rows R17 (the sentences of error-codes.json:263, 264) |
+
+Hit lines: 30 of 32 code rows.
+
+### `SKILL.md` lines 103 to 115
+
+| Line | Matched | Outcome |
+|---|---|---|
+| SKILL.md:105 | nothing, no | row R8 |
+| SKILL.md:106 | none, before any, nothing, writ, no | row R36 |
+| SKILL.md:107 | no | row R9 |
+| SKILL.md:108 | no, writ, never | excluded: about the text of a message or about asking the person, not a write, send, retry, incomplete mark or resume time |
+| SKILL.md:109 | not | excluded: names a state or a condition, none of the five claim kinds |
+| SKILL.md:110 | not, writ, no, none | row R31 |
+| SKILL.md:111 | not, no, writ, incomplete | row R37 |
+| SKILL.md:113 | call, not | excluded: names a state or a condition, none of the five claim kinds |
+| SKILL.md:114 | writ, not, delet, no | row R38 |
+| SKILL.md:115 | writ, not, never, delet | row R17, R15, R16 |
+
+Hit lines: 10 of 13.
+
+### `docs/designs/sc-iteration-clickup.md` lines 806 to 881
+
+| Line | Matched | Outcome |
+|---|---|---|
+| design:808 | nothing, writ, none | row R18 |
+| design:809 | send, no, none | excluded: names a state or a condition, none of the five claim kinds |
+| design:810 | not, goes on, writ, no | row R15, R17 |
+| design:816 | call, not, go on, writ | row R15 |
+| design:817 | no, nothing, retr, not, never, writ, time shown | row R19 |
+| design:818 | no, call, before any, not, writ | row R20 |
+| design:819 | nothing, no, not, incomplete | row R7 |
+| design:820 | no, sent, writ, nothing, twice | row R14 |
+| design:821 | no, writ | row R21 |
+| design:822 | not, writ, never | row R16 |
+| design:823 | never, sent | row R16 |
+| design:824 | not, delet, no, never | row R34 |
+| design:825 | nothing, not, writ, never | row R35 |
+| design:826 | no, before any, call, writ, never | row R24 |
+| design:827 | before any, not | row R26 |
+| design:828 | no | row R33 |
+| design:829 | never, writ | row R5 |
+| design:830 | not, before any | row R25 |
+| design:831 | not, no, before any, none | row R28 |
+| design:832 | no, send | row R29 |
+| design:833 | not, writ, no, goes on | row R30 |
+| design:834 | no, before the first, nothing | row R32 |
+| design:835 | writ, call, before any | row R27 |
+| design:836 | twice, delet, nothing, never | row R17 |
+| design:837 | no, nothing, sent, twice | row R14 |
+| design:838 | delet, not, before any, no, writ, sent, call, nothing | row R13 |
+| design:839 | no, writ, delet, nothing | row R13, R14 |
+| design:843 | retr | rows R22, R23 |
+| design:847 | none, no, never | row R8 |
+| design:848 | no | excluded: names a state or a condition, none of the five claim kinds |
+| design:849 | writ, never | row R9 |
+| design:850 | no | excluded: names a state or a condition, none of the five claim kinds |
+| design:851 | never | excluded: about the text of a message or about asking the person, not a write, send, retry, incomplete mark or resume time |
+| design:852 | no | excluded: names a state or a condition, none of the five claim kinds |
+| design:854 | not | excluded: names a state or a condition, none of the five claim kinds |
+| design:856 | call | excluded: names a state or a condition, none of the five claim kinds |
+| design:857 | not | excluded: names a state or a condition, none of the five claim kinds |
+| design:858 | no | excluded: names a state or a condition, none of the five claim kinds |
+| design:859 | writ, not | excluded: names a state or a condition, none of the five claim kinds |
+| design:862 | no | excluded: names a state or a condition, none of the five claim kinds |
+| design:863 | no | excluded: names a state or a condition, none of the five claim kinds |
+| design:865 | not | row R22 |
+| design:866 | retr, incomplete | row R22 |
+| design:868 | twice | row R5 |
+| design:869 | twice | row R6 |
+| design:870 | writ, delet, not | excluded: names a state or a condition, none of the five claim kinds |
+| design:872 | no | row R11 |
+| design:873 | delet, not, no, writ, nothing, sent | row R13 |
+| design:874 | no | row R32 |
+| design:875 | writ, no, sent, never, call | row R14 |
+| design:876 | writ, call | row R15 |
+| design:878 | twice | row R17 |
+| design:880 | delet, no, call, none, never, writ, not | row R40 |
+
+Hit lines: 53 of 68 non-blank lines.
+
+
+## Lines read in full with no hit
+
+Every other line of the four places was read in full once, so that a claim the pattern misses would still be found. None holds a claim of the five kinds, except the one named at the end.
+
+- `error-codes.json` lines 27, 44, 52, 60, 76, 84, 124, 174, 175, 206 and 255 (told and meaning of codes that state a condition). Lines 116, 149 and 165 are the meanings of `E-CLK-STATE-INVALID`, `E-CLK-PAGE-CAP` and `E-CLK-READ`; they are covered by rows R30, R7 and R2.
+- `refs/errors.md` rows of `E-CLK-CONFIG-INVALID` (line 11) and `E-CLK-AMBIGUOUS` (line 27).
+- `SKILL.md` lines 103, 104 (the table header) and 112 (the text-step row: it says what a later verb does after the cause `install-changed` and where `resume` starts; no write, send, retry or incomplete claim).
+- Design page lines 806, 812, 814, 815, 841, 845 and 846 (headings and table headers), and the code-table rows 853, 855, 860, 861, 867, 871 and 877 (a condition in the meaning cell).
+- Read outside the four places, because the plan's Tasks 5 and 7 touch them: design page lines 499 and 1062 (exit-code and `E-CLK-READ` sentences, row R23) and `templates/build/status.md:3` (row R39).
+- Found by reading: design line 864 (`E-CLK-PAGE-CAP`, "stop (in S9 a note only)") is a "marked incomplete" claim in other words; row R7 covers it, and it is true.
+
+## To change
+
+Sentences that Task 5 rewords, in `data/error-codes.json` and `refs/errors.md` together (rows R1, R10, R11, R12):
+
+- `E-CLK-READ` told: "A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again."
+- `E-CLK-APPROVAL-STALE` told: "so nothing was written" becomes "so this step wrote nothing".
+- `E-CLK-NOT-APPROVED` told: "so nothing was written" becomes "so this step wrote nothing".
+- `E-CLK-DELETE-REFUSED` told: "nothing was sent" becomes "no delete was sent".
+
+Design text that Task 7 corrects, each in the page and in the tracked copy (rows R22, R23): the exit-code sentences at page lines 499, 843 and 1062, and the code-table rows 865 (`E-CLK-RATE-LIMITED`) and 866 (`E-CLK-READ`).
+
+Stay because the driver backs them (rows R2, R3, R4, R5, R6, R7, R9, R17, R19, R20, R21, R24, R25, R26, R27, R28, R29, R30, R32, R33, R34, R36, R37, R38, R39).
+
+Stay because the design backs them and this version builds no verb that raises them, the C-0 write half and S5 to S8 (rows R8, R13, R14, R15, R16, R35).
+
+Stay, qualified by their own paragraph or not a claim (rows R18, R40): the stop definition at design page 808, and the count paragraph at page 880.
+
+False and left, recorded as an open item (row R31): `SKILL.md:110`, "when `preview` stops, it writes none of its files". The driver contradicts it for a stop after the first write, and `SKILL.md` is outside the plan's edit list (Task 5 edits the data and `refs/errors.md`).
+
+Note on the sentence "so this step wrote nothing": it means nothing was written to ClickUp. A stop also writes the run folder's own files (`record.md`, `state.json`, `result.md`, and the contract on a `--plan-run` start; `iterclick.py:1005-1008`, design page 1062). The words are the ones the C-1d spec orders (`source.md`, R-4).
+
+Not changed, recorded as open: the `E-CLK-APPROVAL-STALE` refusal that the built `preview` verb can raise through `approvals.py:59` and `:125` (rows R10 and R31), which the told sentence and the code's `steps` field ("S6 to S8, probe --cleanup") do not describe; `refs/read.md:35` ("ClickUp answered 429 and the helper's wait and one retry did not get past it" is false when the wait is over the maximum: `clickup_api.py:216-219` raises at once with no wait; outside the plan's edit list, plan review finding M5); the stop of the C-0 read probe, whose own reads carry no resume time (row R3); the second scan table of Task 2 (`state.py` with `clickup/return-contract.yaml`), which differs from the spec's one-entry table because the spec's table fails on `state.py:781` (a deviation for the result file).
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F2.6 sev=blocking trigger=B1 ac=T4.AC1 at=src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:110 anchor="a row for every code whose told sentence or matrix row carries one of the claim words above" chk=y,n,n,n family=audit-coverage fix=add an audit row for SKILL.md:110 ("when `preview` stops, it writes none of its files"): false for a preview stop after the first write (iterclick.py:2847 and :2852 write the machine files and owner files, then :2856 `approvals.digest` and :2871 `check_codes_only_in_block` can raise E-CLK-APPROVAL-STALE or E-CLK-STATE-INVALID); name the sentence on the list of sentences to change or on the open-items line first=A1 origin=late: the audit omitted the row in the A1 tree and the A1 review did not flag it. (The reviewer called it F3.1; the parent numbers it F2.6 so that ids of attempt 2 are not reused. Parent read-back: SKILL.md:110 is a nothing-written claim, the category the AC names, and the audit already holds rows for the same kind of sentence at SKILL.md:106 and :111.)
Saved-probe re-check hit locations (may be empty): .dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:15
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:24
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:27
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:30
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:44
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:45
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:47
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:153
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:158
.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md:234
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py:35
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py:46
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py:70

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
