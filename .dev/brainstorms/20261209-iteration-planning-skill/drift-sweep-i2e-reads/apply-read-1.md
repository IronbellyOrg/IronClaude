sha256 of the file the reader was given: 701cca61dcfc1b191ea78b92438aaef9f6f3769c569ba690d43265ae53401243
reader prompt: ./artifacts/reader-prompts/apply-read-1.md

I found 5 places where the text disagrees with the code (4 omissions, 1 wrong statement) and 6 wording-only notes. Nothing I found is a safety problem. All paths below are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`. I call that `SKILL/`.

## Disagreements (A and O)

**1. O, COMPLETE-CLAIMING. Order step 3: "`apply --approved <id>` checks, in order: ..."**
- The list is presented as the whole sequence, but the code has a gate before all of it. `_apply` returns exit 1 with `status failed` and the message "there is no apply-plan.tsv: run plan-writes first". It has no E-ITER code, and it runs before the dry run and before `check_approved` (`SKILL/scripts/iterplan.py:2372-2378`).
- The text names no exit code for this case, and its order list starts at the approval row.

**2. O. Order step 3: "and the Project is the one intake recorded (`E-ITER-REPO-REFUSED`)"**
- `project_of` calls `intake.read_project` first (`SKILL/scripts/lib/apply.py:950`). That call raises E-ITER-PROJECT-FIELD with exit 2 when the Project does not resolve (`SKILL/scripts/lib/intake.py:152-155`). It raises the same code when the Iteration field is missing or is not an iteration field (`intake.py:186-192`).
- E-ITER-REPO-REFUSED (exit 4) comes only from the id comparison at `apply.py:952-957`. The text gives one code for the whole "Project check", so the other refusal is missing.

**3. A. Order step 2: "it reads every row's value"**
- Rows the config switched off get the verdict "off" with no read (`apply.py:234-236`).
- Rows of a closed issue get "closed" after the issue read only, with no value read (`apply.py:238-240`). `reader.current` is not called for them.
- Only the other rows get a value read (`apply.py:241`).

**4. O. Order step 5: "when the latest approval for this plan left out `approved` the reason is 'the approval line left out approved'"**
- The code uses that reason only when the story's approved row has no journal state at all (`st == "not run"`) and `_approval_left_out_approved` is true (`SKILL/scripts/lib/readycheck.py:350-356`).
- If the row has any earlier state (for example `failed` or `drift` from an earlier approval), the reason is "its approved row is <state>, so this run did not approve it".
- The parenthetical reads as unconditional.

**5. A/O. Journal states, last sentence: "the planned value settles it as `verified`, a third value as `drift`, and the plan-time value leaves it open ..."**
- (a) For assignee rows the code uses a set rule, not equality with the planned value. `resume` sets `done = cur == desired or _set_rule(...)` (`apply.py:660`). `_set_rule` says an `assignee-add` row is done once the login is in the set, even with other assignees, and an `assignee-remove` row once the login is gone (`apply.py:684-691`). So an open `assignee-add` intent with `[owner, someone else]` is journaled `verified`, not `drift`. The normal write path uses the same rule in `_landed` (`apply.py:815-843`). The text never states it, and says `verified` means "read back as planned".
- (b) The sentence gives three outcomes. The code has two more where the row stays unsettled and is decided later in its own order. One is a closed issue (`apply.py:657-658`, later `skipped-closed`). The other is a value that cannot be read now (`apply.py:662-663`).

**6. O (not complete-claiming). Journal states: "Besides a required row that did not end well, a guard refusal and a failed read, four cases end `failed` before any call"**
- The four pre-call cases are correct: `apply.py:763` (label missing), `apply.py:770` (not on the board), `apply.py:779` (iteration not on the board) and `apply.py:789-794` (not an option). The sentence is scoped to "before any call".
- The paragraph never says when a row ends `failed` after a call. The code has these cases:
  - A call that fails with something other than 403, 404 or a timeout (`apply.py:881-886`).
  - A read-back that still shows the old value (`apply.py:846-847`).
  - An assignee that is still assigned or was never assigned (`apply.py:824-842`).
  - A timeout where the value did not change (`apply.py:893-894`).
  - An approved read-back that shows the issue not approved (`apply.py:545-551`).

## Notes (N)

- **Order step 3, "A refusal writes nothing."** True for GitHub, the journal and the apply log. A refused `apply` still gets a `record.md` line and a receipt with status `refused` (`SKILL/scripts/iterplan.py:281-306`, called at `iterplan.py:417-418`).
- **Counts, first bullet: "the stories whose board Iteration equals their target must be the planned stories minus ...".**
  - This reads as set equality. The code only requires that each counted story is at its target (`apply.py:1021-1023`, `apply.py:1031-1033`).
  - A subtracted story that happens to be at the target is never flagged.
- **Counts, first bullet: "the title of its `move` ruling".** `iteration_moves` counts a `move` only when its value is not a person id (`SKILL/scripts/lib/selection.py:87`).
- **Order step 4: "never ran".** `requires` turns any state outside verified, already-correct, left-alone, restricted and skipped-closed into `failed` (`apply.py:386-393`). That includes `intent`, not only `failed`, `drift` and not run.
- **Not built: "the refresh".** The code that matches is `pull --refresh` (exit 2, `iterplan.py:672-675`). The text does not name the verb.
- **Constraints, last bullet: "with each run of whitespace folded to one space".** `snapshot.cell` also strips both ends (`SKILL/scripts/lib/snapshot.py:57-59`).

## What I compared and found equal

- **Constraints, kinds:** the eight kinds and the E-ITER-KIND-NOT-APPROVED refusal of a blocked-by plan (`apply.py:292-294`, `apply.py:88-94`).
- **Constraints, live and repeat runs:**
  - `apply` does not run `live`.
  - The newest live read must be later than the approval, and the write plan must be current (`apply.py:69-84`).
  - Each row is re-read before its write (`apply.py:405-423`).
  - A repeat run needs no new `live`.
- **Constraints, write values:**
  - `decide` writes only when the current value equals the plan-time value. Status `Backlog` is the one listed exception.
  - `move` and `assignee-remove` are the only writes over a set value (`apply.py:208-216`, `SKILL/scripts/lib/writeplan.py:200-217`, `writeplan.py:399-410`, `writeplan.py:510-521`).
- **Constraints, earlier-run rows and repeat runs:**
  - A row an earlier run journaled `verified` or `already-correct` is read again and goes `already-correct` or `drift` (`apply.py:432-448`).
  - The `approved` row an earlier run verified is read again (`apply.py:477-488`).
  - Watcher pieces of a story whose own `approved` row is verified are read again and never written (`apply.py:693-700`, `apply.py:449-458`).
  - The first-repeat-only paragraph holds for the third and later runs: drift on the watcher pieces and the `approved` row, `E-ITER-WRITE-DRIFT`, and wave 11 does not end (`apply.py:702-719`, `apply.py:489-499`, `verdict`, `SKILL/scripts/lib/state.py:901`).
  - The `already-correct` approved row can be written again, because it has no read-only branch (`apply.py:477-499`).
- **Constraints, guard:** every condition and its order match `approved_refusals` (`SKILL/scripts/lib/gh.py:661-755`).
  - Account, writer role, approval missing, hash and `without approved`.
  - Rule (a) on earlier rows, including the left-alone row that blocks nothing and states from earlier runs.
  - Rule (b) on the whole second: both times must be known, with 6 waits of 0.5 seconds (`apply.py:312-315`, `apply.py:569-581`).
  - Rules (c) to (g), and `set_approved` re-reading the account and raising `GhError`.
  - The first refusal is journaled `failed` (`apply.py:509-513`), and the already-approved and unreadable cases are journaled `drift` before the guard (`apply.py:489-499`).
- **Constraints, log text:** the apply log, the journal `detail` column, `restricted-writes.md` and `ready-check.md` all take GitHub text through `render.untrusted_title` (or `fenced`, which calls it) (`apply.py:377-381`, `apply.py:937-944`, `SKILL/scripts/lib/journal.py:39`, `readycheck.py:383`). The observed and desired columns go through `_v`.
- **Order step 1:** E-ITER-LIVE-STALE and exit 4 (`apply.py:69-84`).
- **Order step 3 sequence:** approval row, plan hash, live and plan-write staleness, newest live read later than the approval, blocking review row (exit 5), writer account, blocked-by kind, then the Project (`apply.py:60-95`, `apply.py:1066`).
- **Order step 4:**
  - Dropped and config-off rows are listed as "not run" (`apply.py:1072-1073`).
  - Rows run in plan order, with `intent`, one write, a read-back and the result.
  - The required-row rules: restricted and skipped-closed are inherited, failed, drift and not run give `failed` (`apply.py:384-393`).
  - The closed-issue check comes first and the approved-since-planning check second (`apply.py:407-420`).
  - `apply` exits 1 when a row ends `failed`.
- **Order step 5:**
  - `blocked` is the last check, with its own skip word (`readycheck.py:192-193`, release-pieces `own_skip_word`).
  - Only `verified` approved rows are judged.
  - The already-correct and "approved row is <state>" reasons match.
  - "the plan has no approved row for it" and the `plan-writes` reasons match (`readycheck.py:345-357`).
  - The `ReadOnly` wrapper matches the "reads only" claim.
- **Order step 6:**
  - The `ends_11` conditions: a clean `apply`, a clean `ready-check` whose file is newer than the journal, and an unchanged plan (`state.py:858-913`).
  - `status --final` does not require it, and unfinished work becomes an escalation with outcome `partial` (`SKILL/scripts/lib/closeout.py:222-261`, `closeout.py:478-490`).
- **Journal states:**
  - All seven states plus `intent` match the schema.
  - The 403 and 404 `restricted` rule, the timeout list and exit codes 124 and 125 (with "a deadline" a loose wording of `deadline exceeded`), and "never repeated" (`apply.py:296-301`, `apply.py:872-889`).
  - The `assignee-add` read-back-alone rule on timeout (`apply.py:822-829`).
  - Append-only, single-writer journal.
- **Counts and exit codes:**
  - The count-rule subtractions and their listing in the apply log (`apply.py:1005-1030`).
  - Exit 0, `E-ITER-WRITE-FAILED` and `E-ITER-WRITE-DRIFT`: the message, the drift count, and that FAILED wins (`apply.py:1037-1056`).
  - `E-ITER-WATCH-NOT-READY` names the first story and its word (`iterplan.py:2431-2442`), and the empty list exits 0.
  - `restricted-writes.md` content, and that `apply` writes it on every approved run that gets past the refusals.
- **Not built:**
  - `prepare place` and `prs` exit 2 with no wave (`iterplan.py:110-116`, `iterplan.py:320-338`).
  - Wave 8 and wave 12 verbs.
  - `pairs --new` and the `handoffs` and `refresh` targets of `prepare qa` and `check qa` (`iterplan.py:1237-1243`, `iterplan.py:1876-1879`).

## Not read, or not verified

- I read `keys.py`, `rulings.py` and `selection.py` only at the lines the text touches, not in full. I did not read `planrecord.py` (nothing in the text depends on it).
- I read only the relevant functions of `review.py`, `qa.py`, `intake.py`, `render.py`, `snapshot.py` and `closeout.py`, and the matching parts of `release-pieces.json` and `tsv-schemas.json`. I did not open `.dev/`, `tests/` or any design document.
- Not verified:
  - "wave 12 (publication and messages)" as a description. The code only shows `publish-prep` as unbuilt.
  - "wave R". The code only shows the `pairs --new` message.
  - The claim "An approval has no effect on any of them". I found no code path where an approval changes an unbuilt verb.
  - Exit 3 (GitHub read failures outside rows, such as in `project_of`, the writer read or the count-rule board read). The text does not claim a complete exit list for `apply`, so I did not count it as a disagreement.
