# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
Status: complete
## Findings
none
## Checked
Read SKILL.md in full (165 lines) and compared each rule-bearing sentence, table row and cell with the code and data. Result: no sentence disagrees, and every file, ref, verb, flag, key and code it names exists.

- Inputs table and terms table:
  - Flags `intake --config/--iteration/--amend` (iterplan.py:533-549).
  - `worker --take-over/--root/--end-check` (iterplan.py:790-830). `--take-over` moves the lock and abandons started workers, restoring each stub from the backup (iterplan.py:837-848, workers.py:599-616, state.py:195-201).
  - `status --run/--final/--stop` (iterplan.py:2465-2548). The report carries "Resume at wave N" (closeout.py status_text, templates/build/status.md). `status` takes no run lock (needs_run=False, no state.hold).
  - `--root` defaults to "." (iterplan.py:815-818). `--session` names the lock holder (state.py:155-191). The default session is "session" or ITERPLAN_SESSION (iterplan.py:240-242).
  - `dir=` and `run=` are printed on every verb that has a run (iterplan.py:411-415).
  - The guard refuses a path starting with `~` (hooks/scripts/iterplan-worker-guard.sh:33,198).
  - The prompt file is `prompts/<worker id>.md` (iterplan.py:1000, 1144, 1346, 1944).
- Rules:
  - ITERPLAN line format (iterplan.py:215-227).
  - Exit 0/1/5, and the quiet-time `waiting` and `why=changing/deadline/reset` (iterplan.py:1083-1100, 1202, 1405-1420; state.py:747-762; cards.py:430-451).
  - Every wait line starts with `DECISION NEEDED:` (intake.py:590, qa.py:136, review.py:410, closeout.py:77, iterplan.py:2203, branches.py:53). Waits belong to waves 0, 4, 9, 10 and 11 per error-codes.json (ROLE-UNRESOLVED wave 0, REVIEW-CAP waves 4/9/10/11) and the brief wait in iterplan.py:2195-2203.
  - One replacement worker, then `E-ITER-WORKER-STALLED` (workers.py:371-374, 589-596).
  - Only a checker verb flips `Status: complete` (cards.py:430-451; iterplan.py:2075).
  - Rulings are append-only, with approver quotes for approver-only kinds (rulings.py:3-5, 224-284).
  - Resume continues at the first stale or unfinished wave (state.py:596-604).
  - `status --final` releases the lock (iterplan.py:2527-2536, state.py:204-207).
- Files table:
  - Every listed path exists on disk (find output). The 28 `scripts/lib` modules listed are exactly the modules present; all 6 `templates/build` files, 5 top-level templates, 4 prompts and 2 qa-checks files exist.
  - Each template is read by the code (iterplan.py:957, 1134, 1313, 1608, 1617; qa.py:216, 255; intake.py:603; brief.py:29).
  - `qa-reads.json` holds live reads per review target.
  - `team.example.json` is full of `<...>` placeholders, which config.py:47-48, 228-229 refuses.
- Waves table:
  - Verb-to-wave registrations match (iterplan.py register calls).
  - Waves 8 and 12 are the unbuilt ones (vocabulary.json unbuilt_waves [8,12]).
  - `prepare qa --target plan` requires a current `apply-plan.tsv` from `plan-writes` (qa.py:28, 63-80, 147), so `live` and `plan-writes` come before the wave 9 review.
- Return contract: nine keys, in this order (closeout.py:30-40, templates/build/result.md). Outcomes are complete, partial or stopped (closeout.py:41, 260-261). No block for usage stops, `E-ITER-NOT-A-PERSON-SESSION` or waits (closeout.py:42, 65-72; iterplan.py:2503-2512).
- Error table: all codes in data/error-codes.json appear in the table, with no extra or invented ones. For every row I compared the scenario, the stop/wait/not-a-stop behavior, and the "not raised in this version" notes with the `when` and `effect` text of error-codes.json. Waits are exactly the exit-5 codes (ROLE-UNRESOLVED, REVIEW-CAP).
- Will Do / Will Not Do:
  - `publish_skill` and `clickup_skill` are config fields (config.py:23-24, 71-73, 536-537).
  - Backlog counts as writable for Status only (writeplan.py:409). `move` and `assignee-remove` rulings are the only overwrites (writeplan.py:341-355, 483-509; release-pieces.json write_order).
  - The gh wrapper refuses any argument holding `orca` (error-codes.json REPO-REFUSED).
  - `set_approved()` is the only `Approved` writer (gh.py:559; error-codes.json).
  - `apply links` writes plan files only, never GitHub (iterplan.py:1442).
  - The result block is printed on every stop except the three named exceptions.

Code and data files read: scripts/iterplan.py, scripts/lib/{state,workers,closeout,writeplan,qa,config,rulings}.py (partly, by targeted reads and greps), scripts/lib/{gh,intake,branches,review,apply,render}.py (grep only), hooks/scripts/iterplan-worker-guard.sh, data/{error-codes,thresholds,vocabulary,release-pieces,qa-reads}.json, templates/build/{result,status}.md, templates/team.example.json, commands/iteration-plan.md (head and flag table, cross-check only). I did not read tsv-schemas.json in full; SKILL.md only calls it "table columns".

Sentence with partial verification only: the clause "rebuild from the wave the drift touches" for `E-ITER-LIVE-DRIFT` is guidance, not a code-decided rule. The data says only "not a stop; `live` exits 1". Not a disagreement.

## Counts
blocking=0 medium=0 note=0
