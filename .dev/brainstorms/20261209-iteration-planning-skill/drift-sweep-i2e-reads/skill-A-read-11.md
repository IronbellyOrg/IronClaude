sha256 of the file the reader was given: 3aff3b585ed95959d3d081899d13220c4c0a7ed6101083111202399aa9d86100 (SKILL.md); c8c048ada511dddf806399ad9d670654705bac755e46214ee76ca6419d056099 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-A-read-11.md

Round 11, SKILL.md region A (error table rows 1 to 19) read against the code: I found no A (text states something wrong) and no O (text omits a condition), and the JSON entries match the table cells. Only N notes below.

Base path used below: S = /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol

DISAGREEMENTS (A and O)
None verified. Every raise site I found for the 19 codes is named in its row, and every exit code, wave and effect I checked matches.

NOTES (N, wording only)
1. E-ITER-WRITER, "the gh login is not the configured writer". The login comparison ignores letter case (S/scripts/lib/intake.py:67, S/scripts/lib/gh.py:667). The REPO-REFUSED and REPO-RENAMED rows state their case rule; this row is silent. A reader could think "Alice" vs "alice" is refused. It is not.
2. E-ITER-GH-AUTH, "`gh auth status` fails". The read is tried 3 times before it counts as failed (S/scripts/lib/gh.py:294-315, 353-358). The row does not say so. The row's "(no token scope is checked)" is correct. The code's own message says "or lacks a scope this skill needs" (S/scripts/lib/intake.py:57), which is wrong, but that is the code and not the row.
3. E-ITER-REPO-REFUSED, "a missing or doubled `--repo`". This applies only to `gh issue`, `gh pr` and `gh repo` calls (S/scripts/lib/gh.py:137-152, 175-194). API calls carry the repo in the path. The `orca` check is a case-insensitive substring test on all arguments joined (gh.py:122). The row reads fine for both.
4. E-ITER-REPO-REFUSED, "at wave 11 when the configured Project is not the one intake recorded". The code also refuses when intake recorded no Project id (S/scripts/lib/apply.py:952). Intake always records one (intake.py:562), so a reader never meets that arm.
5. E-ITER-NO-REVIEW-ENGINE. "superclaude review merge, ledger or fixcheck is not available" is tested as: each name must appear as plain text in the stdout of `superclaude review --help` (S/scripts/lib/intake.py:314-316). Wording only. All three commands exist in src/superclaude/cli/review.
6. E-ITER-SNAPSHOT-COUNT, "`status` writes this into its report". The report gets the failure message ("The live read failed: ...") but not the code text (S/scripts/lib/closeout.py:392-401). The status exit is 0 as stated.
7. E-ITER-OVERWRITE-REFUSED, team file hash "moves the recorded hash". The hash moves only if a wave start already recorded install hashes (S/scripts/lib/state.py:708-713). Before the first worker wave there is nothing recorded to move.

WHAT HELD (compared and equal)
Row 1 NOT-A-PERSON-SESSION: no driver raise site (only NO_BLOCK and a docstring in closeout.py:4, 42); exit none; no block.
Row 2 RUN-NOT-FOUND: every raise site is in the row. Checked: state.py:61, 66, 112; iterplan.py:195, 203, 519, 651; workers.py:246, 293, 319, 325, 337, 343, 350, 367, 378. The status carve-out holds (iterplan.py:2478-2484 catches StateError). `status --stop` without --run, or with an existing run, prints the block (iterplan.py:2513-2524, 2525-2548; NO_BLOCK is only USAGE and NOT-A-PERSON). `worker --end-check` makes no argument checks and gives WORKER-STALLED for a wave with no start record (workers.py:478-481). The prompt-reuse rule matches workers.py:375-381.
Row 3 USAGE: no verb or first word starting with a dash, unknown verb, argparse flag errors and bad values, and the required-flag errors all give exit 2 (iterplan.py:231-237, 365-381, 404-405). KeysError and TablesError have no code, so they print E-ITER-USAGE with exit 1 (keys.py:16-22, tables.py:20-24, iterplan.py:309-317).
Row 4 CONFIG-MISSING: only config.py:109, raised in `intake`; exit 2.
Row 5 CONFIG-INVALID: all raise sites are in the row (config.py _bad, iterplan.py:581, intake.py:662 and 672, branches.py:66, 86, 89, gh.py:108). The in-scope-only claim holds (intake.py:355-363, 478-492). `config.lock.json` revalidation holds (iterplan.py:199-204; a ConfigError escapes, only a JSON error becomes RUN-NOT-FOUND). The "empty or non-text gh read call" guard is in gh.validate only.
Row 6 GH-AUTH: exit 4, wave 0, a missing gh gives rc 127 and a timeout rc 124 (gh.py:66-82), no scope check.
Row 7 WRITER: wave 0 (intake.py:62-77) and wave 11 (apply.py:86, gh.py:667-672). Inside an apply row a refusal is journaled failed (apply.py:509-513, 518-524) and the verdict is exit 1 WRITE-FAILED (apply.py:1037-1049). The approver case is never a verb stop because read_writer checks only the login.
Row 8 REPO-REFUSED: every listed refusal matches gh.py:105-285, 392-438, 440-474, 520-611, intake.py:95-101 and 131-138, and apply.py:948-959. Journaling inside a row matches.
Row 9 REPO-UNREADABLE: intake.py:88-94, exit 3.
Row 10 REPO-RENAMED: name compare ignores case, node id compare only against the recorded value, owner checked first (intake.py:95-115).
Row 11 PROJECT-FIELD: intake.py:152-193, also at wave 11 through project_of (apply.py:948-959). The "only makes a repository not watcher-ready" parenthetical matches resolve_release (intake.py:239-283).
Row 12 NO-ITERATION: intake.py:204-224 (title not on board, or none starts after today).
Row 13 ROLE-UNRESOLVED: needed roles (intake.py:355-363, vocabulary roles_needed_in_scope = daily), resolution order (branches.py:76-112), exit 5 wait (iterplan.py:631-639). branch-role is an approver-only kind.
Row 14 NO-REVIEW-ENGINE: PATH miss, `--version` failure, `review --help` failure or missing name (intake.py:287-325); exit 2.
Row 15 RUN-LOCKED: no lock, other session, folder exists (state.py:131, 169, 184, 188, 198); `status` takes no lock (needs_run=False, iterplan.py:2551); `status --final` rule matches closeout.py:463-475.
Row 16 GH-READ: three tries (gh.py:24, 288-315); the unknown-instead reads match intake.py:392-398 and 437-438, snapshot.py:125-134, live.py:188-205; the uncaught reads match qa.py:487-492 (plan target only, data/qa-reads.json) and readycheck.py:225-230; approver folder listing uncaught (intake.py:374-376); status catch (closeout.py:392-401); apply row catch and resume skip (apply.py:395-402, 655-663); Date header only in apply (gh.py:366-385, apply.py:569-581); page spill: pull and live give exit 1 (iterplan.py:685-694, 1750-1756), apply gives exit 3 outside a row (apply.py:1078-1079, 1092; _main KNOWN_ERRORS), failed inside a row.
Row 17 RULING-INVALID: exit 2, exit 4 for a missing quote in both approver cases (rulings.py:250-259).
Row 18 SNAPSHOT-COUNT: pull count and board total after two attempts (snapshot.py:229-256); carryover (iterplan.py:713-727); ongoing (744-768); the no-snapshot verbs carryover, ongoing, prepare, live (iterplan.py:656-665, 717, 748, 928, 1732); exit 1.
Row 19 OVERWRITE-REFUSED: stub overwrite (state.py:650-659, worker_started states), run-file change and new file at end-check (workers.py:510-536), install hash set of six items (state.py:663-678), check at wave start and end-check against the last recorded baseline (workers.py:235-262, 499-509; state.py:687-705), run marked stopped (state.py:696-705), later verbs and `worker --take-over` refused (state.py:716-723, iterplan.py:394-396), `status` does not hold the lock, amend baseline move (intake.py:654-705, state.py:708-713).
JSON entries: all 19 entries have the same text, wave and exit as the table cells (exit null for NOT-A-PERSON-SESSION is the "none" cell). I compared them by reading, not by running the test.

NOT VERIFIED / NOT READ
I did not run anything. Not read in full: iterplan.py lines 960-1706, 1850-1868 and 2000-2100 (cards, links, select, assign, map and check qa verbs; the code-name grep found no raise site of these 19 codes there); state.py 330-540 and 770-end (wave end checks); apply.py after line 1100; snapshot.py after line 570; the lib modules assignment, brief, cards (partly), links, mapcheck, themes, workmap, writeplan, render, planrecord, journal, review and qa (partly), src/superclaude/cli/review/ledger.py (no E-ITER code in it). A grep of the lib modules brief, qa, review, cards, links, mapcheck, readycheck, render, selection, themes, assignment, journal, planrecord, workmap, writeplan found none of the 19 codes. The command file src/superclaude/commands/iteration-plan.md:91 states the NOT-A-PERSON stop (seen by grep only).
