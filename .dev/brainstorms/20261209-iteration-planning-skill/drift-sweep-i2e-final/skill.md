# Task 11 final reads, worker `skill` (SKILL.md with error-codes.json, command, user guide)

Sha256 of the texts at the start of this round (they matched the ledger sections): SKILL.md 37654ca58e6ace25b9d66c37d09e31e4f1ac582a6ae86d789e750fb9abf601fb; error-codes.json 92aa3c375f113afad7eb5e3ca37a92e2416553f1a024a67a310994213f26e42d; command 44e4b757aa4dd01e1a91455e86260869665432b686effe4ab5a4add53800a47f; guide file 59ff79c896f5e85bcca2b4e69fad63ae715c837df6d91df0895fbdd5a5cd9e1d.

## Carried leads (read in the code by this worker before any reader ran)

- Lead 1 (the `ready-check` Will Do bullet in SKILL.md line 175 and the command line 66 say "against what it can read of the watcher's rules"): HOLDS. `readycheck.py:192-193` (`judge`, check 9) returns the word `blocked` for a story with an open blocker or a blocker read that is not `ok`; `readycheck.py:344-364` (`check`) judges only a story whose `approved` row the journal last holds as `verified`. The guide already said "and for an open blocker or a blocker list it could not read"; the WATCH-NOT-READY row already named it. Changed: the SKILL.md bullet and the command bullet, with identical new wording ("... against what it can read of the watcher's rules and for an open blocker or a blocker list it could not read (the watcher's own settings ...)"). The guide sentence agrees. The boundary tests (`-k boundar`) pass after the edit (the bullets are still equal).
- Lead 2 (`--resume` row of the command line 36 and the guide line 487: "`--amend-config` moves the baseline of the team file"): HOLDS. `state.py:708-713` (`reset_config_baseline`) moves the config baseline only when `state["install"]` exists (a worker wave has recorded a baseline); `intake.py:681-705` (`amend`) returns `[]` before calling it when `config_diff` finds no changed key (`intake.py:687-689`). Changed: command and guide `--resume` row, same wording ("an `--amend-config` that takes in a changed key moves the baseline of the team file, once a worker wave has recorded one").
- Lead 3 (Will Not bullet on `Approved`, SKILL.md line 184 and command line 74): HOLDS as a complete-claiming reading. `apply.py:407-415` (`_execute`: closed issue is `skipped-closed` before any write), `apply.py:477-488` (`_approve`: a repeat run reads again and notes `already-correct` or `drift`), `apply.py:500-508` (a required row not good gives its state; a row marked restricted is `restricted`) are reasons for no write that the condition list does not name. Changed: both bullets got the same new sentence "That list is not complete: `apply --approved` also writes no `Approved` value for a closed issue, a row marked restricted, a required row that did not end well, or a story that an earlier run already approved."
- Lead 4 (SKILL.md line 94, wave 4 "G4, G5"): HOLDS IN PART. The column heading says these are the design's labels. No code defines a G4 (grep of the scripts and `cli/review`: `ledger_gate` at `review.py:324` names G5 and G10, `iterplan.py:1656` G8, `brief.py:207` G12). `state.ends_4` (`state.py:809-827`) runs `check links` ok, `apply links` ok, the repeat-safe test and, with slices, the links ledger gate. The note under the wave table attributed those checks to G4, which the code does not show. Changed: the note now says "the code defines no G4, and the checks wave 4 runs are the ones in its Ends when cell". The Gate cell keeps the design's labels (the column heading says so).
- Lead 5a (SKILL.md line 47, "the cards path"): HOLDS as a loose label. `workers.end_check` runs in waves 2, 3, 4 and 9. Changed: "that is the end-check path (`refs/cards.md` calls it the cards path)".
- Lead 5b (the WATCH-NOT-READY parenthetical names only `already-correct`): does NOT hold as a defect. The main clause says the row is judged only when its last state is `verified`; the parenthetical is a true example (`readycheck.py:350-357` puts every other state on the left-to-a-person list). Not changed (the two earlier N notes said the same).
- Lead 5c ("no verb reaches either internal guard with user input"): traced for `Gh.read` callers. HOLDS, no change. `gh.py:107-108` raises only for an empty or non-text argument list; every `Gh.read` call builds its list from literals and f-strings (`gh.py:289-377`: `api_text`, `api_json`, `api_json_optional`, `graphql`, `login`, `auth_status`, `read_with_date`; the callers in `intake.py`, `snapshot.py`, `live.py`, `qa.py`, `apply.py`, `cards.py`, `readycheck.py` pass f-strings), so the list is never empty and never holds a non-string. `branches.py:85-86` is reached only through `branches.resolve` from `intake.py:486` and `branches.py:127` with roles from `needed_roles` (checked earlier).
- Lead 6 (`intake.py:57` message "or lacks a scope this skill needs"): a code message; the skill text already says "no token scope is checked". No change. Open code question below.

Prompts of every reader: `.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts/final-<text>-read-<k>.md`; reports: `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e-reads/final-<text>-read-<k>.md` (`<text>` is `skill-A`, `skill-B`, `skill-C`, `command` or `guide`). The reports of the three SKILL.md regions A, B and C were saved verbatim (the long "what held" lists too). Pin blocks: `/tmp/i2e/pins-skill.md` (the tests were not touched).

## Final read: SKILL.md with data/error-codes.json (regions A, B, C)

Text: `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` and `data/error-codes.json` (38 rows against 38 entries; every error-row edit made in both; a script compared the 38 rows with the 38 entries cell by cell after the last edit: 0 differ).

Code read: whole functions of `readycheck.py` (`judge`, `check`, `read_story`), `state.py` (`install_hashes`, `check_install`, `reset_config_baseline`, `check_overwrite`, `ends_4`), `intake.py` (`amend`, `config_diff`, `check_auth`, `needed_roles`), `apply.py` (`_execute`, `_approve`, `requires`), `gh.py` (`validate`, `read`, `graphql`, `approved_refusals`), `branches.py` (`resolve`), `workers.py` (`start_wave`, `end_check`, `reset_wave`, `worker_ids_for`), `iterplan.py` (`_main`, `_error_result`, `_intake`, `_worker`, `_status`, `_apply`, `_qa_round`), `live.py` (`stale_reason`, `_digest`, `write`), `qa.py` (`plan_stale`), `workmap.py` (`build_tasks`), `closeout.py` (`close`), `config.py` (handoff roles).

Carried leads: see the section above (leads 1, 3, 4, 5a held and were edited; 2 held for the command and the guide; 5b did not hold as a defect; 5c holds, no change; 6 no change).

Held items per read (text line, code line, what the text said, what the code does, what changed):
- final read 1, A (O), OVERWRITE-REFUSED row: "a stop for this cause, at either place, marks the run stopped"; `state.py:687-705` marks the run stopped only for the installed-file hash, `workers.py:511-536` and `state.py:650-659` (foreign file, stub overwrite) leave `state["stopped"]` unset; the clause read as if all three causes mark it; changed to "an installed-file stop ... marks the run stopped (the other two causes do not)".
- final read 1, A (O), RUN-NOT-FOUND row: "`worker --end-check` makes none of these checks"; `iterplan.py:852` evaluates `_config_path(ctx)` before `workers.end_check`, and `_facts` (`iterplan.py:647-653`) raises RUN-NOT-FOUND when `facts.json` is missing; changed to "makes none of the argument checks in that list (it still needs `facts.json` ...)". The same reader noted the effect cell: a `status --stop` call that prints the block exits 0 (`iterplan.py:2513-2548`); the cell now says "and that call exits 0".
- final read 1, C (O), Rules bullet on `ruling approve`: "a later live read or ruling made it so"; `live.py:416-428` (`stale_reason`: no live read, or the map or the rulings digest changed after the newest read) and `qa.py:62-81` (`plan_stale`: a newer live read that `plan-writes` did not read); the map was missing; changed to the three causes by name.
- final read 2, A (O), OVERWRITE-REFUSED row: "when a wave records its start (at its first worker, or after a rebuild)"; `iterplan.py:1963-1965` calls `workers.reset_wave` in every `prepare qa` round that follows an earlier worker of the wave, so the start is recorded again there (`workers.py:254-263`); changed to "at its first worker, after a rebuild, or at a `prepare qa` round that follows an earlier worker of that wave".
- final read 2, B (O), LIVE-STALE row: "`apply` called with no `apply-plan.tsv` stops before any of these checks"; a plain `apply` (dry run, `iterplan.py:2381-2389`) makes none of the checks, only `apply --approved` (`apply.py:60-95`) does; changed to add ", and a plain `apply` (the dry run) makes none of these checks".
- final read 4 (command and guide reads 3 and 4) led to the Term table sentence: "Every built verb that has opened a run prints this folder as `dir=`" has exceptions in `_status` (`iterplan.py:2503-2537`: a refused `--final` by `closeout.check_lock`, a `ConfigError` from the saved team file, a `--stop` for a wait code or a code that prints no block, all return no run) and in `_intake` (`iterplan.py:557-613`: `res.run` stays `None` for every stop before `run = existing`); changed to name them. The Will Do sentence on `ready-check` was changed (the `drift` state of a later repeat, "while the issue is still approved", `apply.py:477-499`).
- final read 5, A (O), CONFIG-INVALID row: "an amend changes a key the run cannot take in"; `intake.py:654-678` (`config_diff`) refuses five named top-level keys and any change to `repositories` other than the `watched` switch; changed to list them.
- final read 6, A (O), CONFIG-INVALID row: "a repository field other than its `watched` switch"; `intake.py:667-676` strips only `watched` and compares the whole lists, so adding, dropping or reordering a repository is refused too; changed to "any change to the repositories other than a `watched` switch".
- final read 6, A (O), REPO-REFUSED row: the in-row journaling sat on the `Approved` write alone; `apply.py:395-402` (`Applier.execute`) journals every `GhError` raised inside a row as `failed`; changed to "a refusal raised inside an `apply` row is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`".

Events in order (SKILL.md sha256, error-codes.json sha256):
- edit 1 (SKILL b796ef986b4b9e1860404a98e326555f8f294f13ddabe9971793991b2b399321; JSON 92aa3c375f113afad7eb5e3ca37a92e2416553f1a024a67a310994213f26e42d): carried leads 1, 3, 4, 5a (Will Do bullet, Will Not bullet, gate note, "end-check path").
- final read 1: SKILL b796ef98..., JSON 92aa3c37...; A reported 2 (A=0, O=2, N=3), held 2; B reported 0 (N=2); C reported 1 (O=1, N=4), held 1.
- edit 2 (SKILL be1c1a23370f9a85f204e59232a381fa2b5ebc89a3c826425e0c4df017b7f2f3; JSON 47eb637b00897c2b2cbf67c526629d87cd03de77394a8158a78211c8bc591b87): the three held items above (installed-file stop, end-check and `facts.json`, stale clause) and the `dir=` sentence of the Term table (first form).
- final read 2: SKILL be1c1a23..., JSON 47eb637b...; A reported 1 (O=1, N=7), held 1; B reported 1 (O=1, N=2), held 1; C reported 0 (N=2).
- edit 3 (SKILL ca352ab0ab7c03438ff259b74574da10e75350360519184f3f1c25c87c02d7c2; JSON 0e4a7dc99e676334f76295aac4a818ac89e9bc89071cde20142dad5167d537ab): start moments (`prepare qa` rounds) and the plain `apply` clause.
- final read 3: SKILL ca352ab0..., JSON 0e4a7dc9...; A reported 0 (N=4), B reported 0 (N=4), C reported 0 (N=8). All three regions clean on the files as they stood.
- edit 4 (SKILL 0526e8c8bd0832684ba21ce7c3b08c28c025dc4d456680d30ae531cbc6870fe8; JSON unchanged 0e4a7dc9...): the Term table `dir=` exceptions and the Will Do repeat clause ("a later repeat journals it `drift`"), both from the command and guide reads.
- final read 4: SKILL 0526e8c8..., JSON 0e4a7dc9...; A reported 0 (N=2), B reported 0 (N=3), C reported 0 (N=4).
- edit 5 (SKILL d5e4ae54015db66f93eb6db36d30b694547e0cb6a65f6d25de9119d266d81c33; JSON unchanged): "while the issue is still approved" (the command read 4 found the `drift` clause unconditional).
- final read 5: SKILL d5e4ae54..., JSON 0e4a7dc9...; A reported 1 (O=1, N=2), held 1; B reported 0 (N=2); C reported 0 (N=3).
- edit 6 (SKILL e1b47fe378106998365015a9e86a8714cff34e946a676a26c4e9cc120527c720; JSON 871630055dc5b876a47a6834de146b5c50f8ca873b7f16b9de27559193e607cb): the CONFIG-INVALID key list.
- final read 6: SKILL e1b47fe3..., JSON 87163005...; A reported 2 (O=2, N=4), held 2; B reported 0 (N=2); C reported 0 (N=4).
- edit 7 (SKILL 02cc08432d2fe9e65b2fcf913703e62ba8ff1e2436f38ec3ad5b0e53fe5d090d; JSON 232e192c0b8baf33870d67f46d2895d0b4312b0b71ec1a2d13599be45829ce6b): the two held items of read 6.
- final read 7: SKILL 02cc0843..., JSON 232e192c...; A reported 0 (A=0, O=0, N=3), held 0; B reported 0 (N=4), held 0; C reported 0 (N=3), held 0.

Notes of the last reads not changed (wording only): the NOT-A-PERSON-SESSION exit cell `none` against `status --stop` for that code exiting 2; the ROLE-UNRESOLVED identity-file read happens only with a non-empty live default branch; the GH-AUTH code message "lacks a scope" (code message, text correct); the quoting sentence of the Term table after `message=` (`fmt_value` also quotes empty values and any whitespace); "five actors" counts the reviewer apart from the workers while the reviewer is an `iterplan-worker`; the wave 7 cell names `check map`, whose end check also needs `plan/map.json`; the `E-ITER-LIVE-STALE` clause "also in `prepare qa --target plan`" sits on one clause; `E-ITER-NO-OWNER` "a story" means a selected story.

LAST READ: final read 7 (all three regions, given the final files SKILL 02cc08432d2fe9e65b2fcf913703e62ba8ff1e2436f38ec3ad5b0e53fe5d090d and JSON 232e192c0b8baf33870d67f46d2895d0b4312b0b71ec1a2d13599be45829ce6b), 0 disagreements that hold in all three regions. Order: last edit (edit 7), then last read (read 7).

LEFT: none for the text. Open code questions: see the end of this file.

## Final read: command (`src/superclaude/commands/iteration-plan.md`)

Code read: as for SKILL.md plus `iterplan.py` `_intake`, `_status`, `_main`; `state.py` `stale_waves`, `next_wave`, `config_slice`; `workmap.py` `build_tasks`; `closeout.py` `close`, `CLICKUP_LINE`.

Carried leads: lead 1 (the `ready-check` Will Do bullet) HOLDS (`readycheck.py:192-193`); lead 2 (the `--resume` row) HOLDS (`state.py:708-713`, `intake.py:687-689`); lead 3 (the `Approved` Will Not bullet) HOLDS as a complete-claiming reading (`apply.py:407-415`, `477-508`). All three were edited first, in the same words as SKILL.md (the boundary tests, `-k boundar`, still pass).

Held items per read:
- final read 1 (A): "every built verb with a run prints the absolute run folder as `dir=`"; `iterplan.py:610-613` and `557-585`: `intake --run` returns `res.run = None` on every stop before `run = existing` (line 605); `iterplan.py:2503-2512` returns for a wait or a no-block `--stop` before any run is opened; changed (edit 2, first form).
- final read 2 (O), `--amend-config` row: omitted that an amend first runs the wave 0 checks (`iterplan.py:575-595`) and records one `config-change` ruling per changed key that makes later waves stale (`intake.py:681-705`, `state.py:296-314`, `590-604`); changed (edit 3). The reader also said the `--status` and ClickUp items; the ClickUp sentence was added to the intro after the guide read (`closeout.py:59`, `478-490`).
- final read 3 (A, O, O): (A) the `dir=` clause names only two exceptions; `_status` opens its own run and returns no run on every error path (`iterplan.py:2525-2548`: a refused `--final` `closeout.py:463-475`, a `ConfigError` from `config.lock.json`); changed to "a `status` call that does not end ok (...)" and the `--status` row now says "printed as `dir=` when the call ends ok". (O1) amend wait: `gather` returns the waits and `intake.amend` still runs (`iterplan.py:593-607`, `631-639`), so a branch-role wait comes after the file is taken in; changed ("a wave 0 stop ends the call before the file is taken in, but a branch-role wait comes after it is taken in"). (O2) "one a repeat `apply --approved` found already set holds `already-correct`": the next repeat journals `drift` (`apply.py:477-499`); changed (identical in SKILL.md).
- final read 4 (O): "a later repeat journals it `drift`" holds only while the approval is still set; with the approval removed the row is written again (`apply.py:500-558`); changed to "while the issue is still approved" (identical in SKILL.md and the guide).

Events in order:
- edit 1 (sha256 43b172fbeb2c5ad8948d995433140f95d8f67abdadac69586c889801187b3f5f): leads 1, 2, 3.
- final read 1: file sha256 43b172fb..., reported 1 (A=1, N=3), held 1.
- edit 2 (sha256 f3346c4225c631d35a2f1baf5d38743bac0f304490fe87e367b2be195b0dad7f): `dir=` clause.
- final read 2: f3346c42..., reported 1 (O=1, N=3), held 1.
- edit 3 (sha256 8b3f7cd4a3bcdeddadb7988181097889052a7e2b18689b59b73bda7048c7d4a8): `--amend-config` row clause, ClickUp sentence.
- final read 3: 8b3f7cd4..., reported 3 (A=1, O=2, N=3), held 3.
- edit 4 (sha256 58dffe48145338afe03896014b30d22db47b188b946fb9eda1220a7eab044c80): `dir=` exceptions, `--status` row, amend wait wording, repeat `drift` clause.
- final read 4: 58dffe48..., reported 1 (O=1, N=4), held 1.
- edit 5 (sha256 bf58aa627a744f35cb34ecabbf5ece074779df8e8c3669d1977567b02a392ae7): "while the issue is still approved".
- final read 5: bf58aa62..., reported 0 (A=0, O=0, N=2), held 0.

Notes not changed (wording only): `--take-over` removes the `.binding` file too; `--status` permission bits apply to every verb that opens a run; "writes the approved rows to the board" also writes issue assignees, the trigger label and the Approved field; "Waves 8 and 12 and the refresh" leaves `prepare place` and `prs` (no wave) unnamed; `/sc:coordinator` row "starts none of that"; `status --final` and `status --stop` read as command flags.

LAST READ: final read 5, 0 disagreements that hold (the file as it stands has sha256 bf58aa627a744f35cb34ecabbf5ece074779df8e8c3669d1977567b02a392ae7, unchanged since read 5). Order: last edit (edit 5), then last read (read 5).

LEFT: none for the text.

## Final read: guide (`docs/user-guide/commands.md`, lines 463 to 509)

The reader was given `<absolute path> (read ONLY the iteration-plan section, lines 463 to 509)`; the edits added no line.

Carried leads: lead 1 (the guide sentence already read "and for an open blocker or a blocker list it could not read": it agrees); lead 2 HOLDS (the `--resume` row, same wording as the command); no guide sentence matches lead 3.

Held items per read:
- final read 1 (O): "the host task the plan proposes ..., the one of that person with the most stories": `workmap.py:331` sorts by `(-count, feature order)`, so a tie goes to the feature listed first in `features`, `other` last (`workmap.py:278-279`); changed.
- final read 2 (O, O): (O1) ClickUp is another piece that is not built (`closeout.py:59`, `478-490`); a sentence was added. (O2) "up to three rounds": the cap is the ledger's `cap_reviews` (`qa.py:123`, `cli/review/ledger.py:63-64`); changed to "up to three rounds by default" in both places.
- final read 3 (A, O, O): the `dir=` clause (see the command), the amend wait (see the command), and (A) "Waves 8 ... and 12 ... and the refresh are not built yet: the run records ... and ends `partial`": only waves 8 and 12 write the record line and make the run `partial` (`vocabulary.json` `unbuilt_waves`, `intake.py:643-646`, `closeout.py:250-261`), the refresh only reports (`iterplan.py:672-676`, `1237-1244`); changed to two sentences.
- final read 4: reported 1 (O=1, N=2), held 0. The O said the list of rows that end without a write names some reasons and not the guard refusals of the `approved` row (`gh.py:661-755`, `apply.py:762-794`). The sentence says outright "this is not the full list"; nothing it states is wrong or complete-claiming, so no change. The edit after read 4 ("while the issue is still approved", `apply.py:500-558`) came from the command read 4 and was applied in the same words.

Events in order:
- edit 1 (sha256 e8a5d9cf6bb822b847a2e1c1af7dfefd26a9b3094dc46ef9f6d43a1db4374e56, whole file): lead 2 (`--resume` row), and the earlier `dir=`-free state of this round.
- final read 1: e8a5d9cf..., reported 1 (O=1, N=2), held 1.
- edit 2 (sha256 28528c3ea8da97019c99d1ab01cce8dd9b4377c1eadaeed2da7b8edd179362f7): the `dir=` clause (first form), the tie-break.
- final read 2: 28528c3e..., reported 2 (O=2, N=3), held 2.
- edit 3 (sha256 916d24f9b514469a995f6c79643870d27d41e9812b07df20517acb46ad83a67e): `--amend-config` row clause, "by default", ClickUp sentence.
- final read 3: 916d24f9..., reported 3 (A=1, O=2, N=4), held 3.
- edit 4 (sha256 12828ae8c17dd3ed40841b70af8f1590e74848703c5cfa2b32568be66b3e1e7a): `dir=` exceptions, `--status` row, amend wait wording, refresh sentence, repeat `drift` clause.
- final read 4: 12828ae8..., reported 1 (O=1, N=2), held 0 (not held, reason above).
- edit 5 (sha256 dabcf08e07793bf32a11053db388cd6b35fed244b6ad5d505c1877c48939c225): "while the issue is still approved".
- final read 5: dabcf08e..., reported 0 (A=0, O=0, N=4), held 0.

Notes not changed (wording only): `--status` permission bits (every verb that opens a run does it); "which can only read and fill one stub file" (the guard and the agent file were not in the readers' list); `ruling approve` with an `accept-findings` token at a plan review with no open Decision row gives APPROVAL-REFUSED rather than REVIEW-STALE; `status --final` on a run whose saved team file is invalid closes the run before the error (`iterplan.py:2527-2537`; see the open question).

LAST READ: final read 5, 0 disagreements that hold (the file as it stands has sha256 dabcf08e07793bf32a11053db388cd6b35fed244b6ad5d505c1877c48939c225, unchanged since read 5). Order: last edit (edit 5), then last read (read 5).

LEFT: none for the text.

## Open code questions (text and code differ, the code looks wrong against the text; nothing changed in the code)

1. Text: SKILL.md GH-AUTH row, "no token scope is checked"; code: `intake.py:53-59` (`check_auth`) raises with the message "gh is not signed in, or lacks a scope this skill needs", `gh.py:353-358` (`auth_status`) only runs `gh auth status`. The text matches the behaviour; the message names a check that does not exist. Decision for the owner: change the message, or add the scope check.
2. Text: SKILL.md `ruling approve` rule, "give the offset"; code: `iterplan.py:2262` accepts an `--at` with no UTC offset (`fromisoformat`), `apply.py:74-79` then compares it with an aware read time (an uncaught `TypeError`, no `ITERPLAN` line). Decision for the owner: reject an offset-less `--at` in `ruling approve`, or catch the error in `apply`. (Carried from the earlier round.)
3. Text: the `--status` rows of the command and the guide and the Term table, "printed as `dir=` when the call ends ok"; code: `iterplan.py:2525-2537`: `status --final` calls `closeout.close` (the lock is released, `result.md` and the record's first line are written) and only then `_write_status`, which raises `ConfigError` when `config.lock.json` no longer passes the rules; the call ends `E-ITER-CONFIG-INVALID` with no report and an already closed run. Nothing in the text says this; it is an order question in the code. Decision for the owner: check the saved team file before closing, or keep and document.
4. Text: SKILL.md WRITE-FAILED and WRITE-DRIFT rows, "outcome partial"; code: `closeout.py:155-219, 260-261`: a failure caused only by the count rule, with every journal row `verified` or `already-correct`, may leave no escalation item, so the outcome could read `complete` with exit 1. Not shown reachable. (Carried from the earlier round.)
