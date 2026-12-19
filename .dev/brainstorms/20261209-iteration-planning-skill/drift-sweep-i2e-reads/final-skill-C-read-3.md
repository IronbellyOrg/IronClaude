sha256 of the file the reader was given: SKILL.md ca352ab0ab7c03438ff259b74574da10e75350360519184f3f1c25c87c02d7c2; error-codes.json 0e4a7dc99e676334f76295aac4a818ac89e9bc89071cde20142dad5167d537ab
reader prompt: ./artifacts/reader-prompts/final-skill-C-read-3.md

REGION C ROUND 3 (SKILL.md outside the 38-row error table). Result: no A (states something wrong) and no O (omits an enforced condition) that I could verify. 8 N notes. Held list and not-verified list follow.

A and O: none.

NOTES (N, wording only)
N1. Wave 0 cell "repositories read (owner, name and fork parent checked)": the code also checks the repository node id when a run is resumed (lib/intake.py:109-115, E-ITER-REPO-RENAMED). The error table covers it. No condition a reader acts on changes.
N2. Rules bullet 2 "`status` adds the result block": `status --stop <wait code>` (iterplan.py:2504-2506) and `status --stop <code that prints no block>` (iterplan.py:2507-2512) print no block. The Return contract paragraph states this correctly (closeout.py:70-72).
N3. Rules bullet "fixes no other skill or command": the code fixes the `superclaude` command (data/vocabulary.json review_engine; lib/intake.py:287-325) and `gh`. The defaults "iteration-clickup" and "pr-submit" sit in lib/config.py:23-24, and the parenthetical about the config loader defaults covers them. The intended reading (publish and ClickUp skills only from config) holds.
N4. Rules bullet 7, the E-ITER-LIVE-STALE list: lib/qa.py:65-73 also makes the plan stale when there is no ok `plan-writes` receipt or when a file `plan-writes` read has changed since. The text lists the other causes and the table row has these two.
N5. Intro "each of which fills one stub file": workers.register_worker (lib/workers.py:323, iterplan.py:801-806) accepts several `--stub` values. Every built wave registers one stub per worker.
N6. Wave 4 cell, "and the links review ledger passes": lib/state.py:825 requires the ledger only when plan/links/slices.tsv exists. A run with no slices and no `no-pairs` line cannot reach that branch, because `check links` fails first (iterplan.py:1389-1395).
N7. Files table, "named here and missing / on disk and not named": the folder listing holds scripts/__pycache__/*.pyc and scripts/lib/__pycache__/*.pyc, which the table does not name. I did not open the test, so I cannot say whether it ignores byte-code caches (state.tree_hash does, state.py:227).
N8. `<checkout>` term, "--root ... defaults to the current folder": true for every verb that has `--root` (prepare, prepare merge, pairs, prepare qa, brief, worker; default "."). Verbs without the flag are not named by the text.

WHAT HELD (compared and equal)
Frontmatter and intro
- Wave range 0-7 plus live, plan review, brief, apply --approved, ready-check, close; 8 and 12 unbuilt (vocabulary.json unbuilt_waves [8,12]; state.py:842,916). Writes to GitHub only after the recorded line (apply.check_approved apply.py:60-95).
- Five actors; run leaves record, plan files, ledgers, approval-brief.md, apply journal, result block.
- "Never overwrites a set value, except the Iteration a move ruling names and a login an assignee-remove ruling names; Backlog counts as not set": writeplan.py:4-7, 283-300, 409, 483-521.
- Command loads the skill first; worker start stops with E-ITER-NOT-A-PERSON-SESSION; no driver code raises it (grep: only closeout.py NO_BLOCK and a docstring); no --unattended anywhere.
Inputs table
- Command forms and first driver calls match commands/iteration-plan.md Usage, Options and STOP rules (--config refused with --resume; --refresh not built; --take-over and --amend-config need --resume).
- worker --take-over: moves lock first (state.take_over state.py:195), then abandon_started restores stubs from the wave backup (workers.py:599-616) and calls pointer_dir, which raises E-ITER-WORKER-STALLED with no HOME (workers.py:51-57) after the lock moved.
- intake --run --amend (iterplan.py:533-551, 586-590). status result line carries wave= and next= and report=status/<stamp>.md (iterplan.py:2538-2547; closeout.py:417-421 "Resume at wave").
Term table
- DEFAULT_RUN_ROOT (config.py:21), run folder <run root>/<run-id> (state.create_run), Run expands "~" (state.py:80-81), guard refuses "~" (iterplan-worker-guard.sh:198).
- dir= printed by every verb that opened a run (iterplan.py:411-415); intake --run stops before reads end print none (iterplan.py:610-613 with run None); status --stop for a wait code or no-block code prints no dir (iterplan.py:2504-2512).
- The five unregistered verbs (prepare place, build handoffs, check handoffs, publish-prep, prs) print only message= (iterplan.py:320-338); double-quoting of space, quote, equals (iterplan.py:208-212); pull --refresh, pairs --new, prepare qa / check qa --target handoffs|refresh print message then run= dir= (iterplan.py:673-676, 1237-1243, 1876-1880, 2013-2017).
- apply --approved line: run= is the count len(keep) (apply.py:1097-1100; iterplan.py:2394-2399), run name only on refusals (setdefault, iterplan.py:413).
- --session fallback order (iterplan.py:240-242). <checkout>: preflight copy rule (workers.py:182-200, byte-identical to user copy or shipped src copy, else E-ITER-WORKER-STALLED), guard always from home hooks folder (workers.py:147).
Rules
- Exit codes 0-5 (iterplan.py:11-12, RECEIPT_STATUS 278); ruling list prints rows before the ITERPLAN line (iterplan.py:494-503).
- Replacement rule: failed_jobs_stall (workers.py:589-596) on a `replaced` row; register_worker on a replaced stub (workers.py:371-374); check qa uses worker_ids_for >= 2, every state (workers.py:636-642; iterplan.py:2055-2060); neither sets state "stopped".
- Stub rule: five Status: incomplete templates only (grep); flips only in cards.flip_when_quiet, check qa (iterplan.py:2073-2081), closeout.close (closeout.py:488-489). No Status line in the build templates.
- Approval paragraph: all four flags required, choices chat|relay (iterplan.py:2211-2231); NOT-APPROVER, relay-without-name, relayed-by on chat, ISO check with Z replaced (iterplan.py:2245-2266); exact line, other run, accept-findings token (brief.parse_line brief.py:454-520; review.acceptance_problems review.py:365-386); old plan code (iterplan.py:2275-2280); missing or old brief (2309-2319); stale plan (live.stale_reason live.py:416-428, qa.plan_stale qa.py:62-81); blocking rows via refuse_while_blocking (review.py:399-411); review not passed, escalate case with every open Decision row named (iterplan.py:2295-2308). Naive --at: apply.py:41-42,74-79 compares aware read_at with a naive time, TypeError not in KNOWN_ERRORS (iterplan.py:61-71,404-407), so no ITERPLAN line.
- Writes list and pointer files under ~/.local/state/superclaude/iteration-plan/pointers (workers.py:60-68); run root created (state.py:124); Approved only through set_approved (gh.py:557-562, 758-774).
- Resume bullet: receipts carry input hash for waves with registered verbs 0-7, 10, 11 (iterplan.py register calls; state.py:500-529); 8/12 by record line, 9 by ledger_gate, 13 by record and result (state.py:842-846, 920-924); next_wave state.py:596-604; release_lock only in close (state.py:204-208; closeout.py:490); hold refuses a run with no lock (state.py:182-185).
Files table
- Every path in the table exists and every file in the folder (other than __pycache__) is named: 16 refs, 29 lib files, 6 data files, templates (5 class A, 4 prompts, 2 qa-checks, 6 build, team.example.json) all match the listing.
- team.example.json holds "<...>" placeholders that validate refuses (config.py:224-229). Prompt marker @@NAME@@ (cards.py:149-152); class A markers {{RF_PLACEHOLDER:..}}. journal.py is the only file that names apply-journal.tsv (grep). apply-dry.md, apply-log.md, restricted-writes.md, ready-check.md writers match (apply.py:36-37,270,915; readycheck.py:29,386). "38 error codes": 38 "code" entries.
Waves table
- Wave 0 cell: check_auth, read_writer, read_repositories (owner, name, fork parent), read_project (Iteration field type), pick_iteration, branch roles (waits), check_review_engine (intake.py:454-583); ends_0 state.py:775-779.
- Wave 1: snapshot.pull second count and board total (snapshot.py:237-252); ends_1 state.py:782-789.
- Waves 2, 3, 5, 6, 7 match ends_2, ends_3, ends_5, ends_6, ends_7 (state.py:792-839). Wave 3 rule list matches themes.check_text (themes.py:205-305): theme size, one theme per key, one feature and reason, listed/meaning/none rules, evidence, partial scope, conditional condition, end keys, self-wait, cycle kinds.
- Wave 4 matches ends_4 and links.repeat_safe (state.py:809-827; links.py:419-429). Wave 9 matches review.loop_state / ledger_gate (review.py:294-326) and qa.loop_hash (config slice at wave 10, live/plan-facts.tsv, keys.tsv; qa.py:89-99). Wave 10 matches ends_10. Wave 11 matches ends_11 (state.py:858-913), including the refused-attempt exclusion (refusals have no extra.approval) and the journal-less case.
- Wave 8/12 unbuilt; wave 13 outcome partial from unbuilt_waves (closeout.py:102-103, 250-255, 260-261).
- Gate sentence: only docstrings mention G8, G12, G5/G10; no code defines G4 (grep).
- live and plan-writes before plan review: qa.candidate_parts for plan includes apply-plan.tsv and prepare qa --target plan refuses on plan_stale (iterplan.py:1902-1910).
Four waits
- Branch role: one explanation line per unresolved role, then DECISION NEEDED naming repository:role (intake.py:586-592; branches.py:45-54).
- Review cap: qa.check_cap (cap_reviews else 3, or last decision ESCALATE; qa.py:120-140; ledger.py:64,122); refuse_while_blocking wait lists rows. Approval wait line: iterplan.py:2203. Exit 5 codes in error-codes.json are exactly ROLE-UNRESOLVED and REVIEW-CAP.
Return contract
- Nine keys in order, outcomes (closeout.py:30-41; templates/build/result.md); block printed only by status (iterplan.py:2499-2548); no-block codes (closeout.py:42,65-72).
Exit-code sentence and "none" meaning match error-codes.json (exit null only for NOT-A-PERSON-SESSION).
Will Do / Will Not Do
- Match commands/iteration-plan.md Boundaries. apply --approved refusals list: approval row (apply.py:45-57), plan hash (63-68), live/plan stale and live read later than approval (69-84), blocking rows (85), writer (86), blocked-by kinds (88-94), Project check (apply.py:1066). Approved guard conditions: gh.py:661-755 (account, writer role, approval, plan hash, kind dropped, (a) rows, (b) whole second, (c) already approved or unreadable, (d) rule yes and owner not writer, (e) kind on, (f) blockers, hard prerequisites, read ok, (g) owner only assignee). ready-check judges only `verified` approved rows (readycheck.py:344-365, 388).

NOT VERIFIED
- Anything in refs/*.md (outside the assignment) and the test that compares the Files table and the error table with disk and JSON.
- That the guard script confines workers as described, beyond the `~` refusal line (iterplan-worker-guard.sh:192,198).
- superclaude review engine behaviour beyond cap_reviews and ESCALATE (cli/review/ledger.py:64,122).
- Applier internals for the sentence "also writes no Approved value for a closed issue, a row marked restricted, a required row that did not end well" (apply.py:384-415 read only by grep; the guard conditions (a)-(g) are verified).
- Selection, assignment, workmap and mapcheck rules behind the wave 5-7 cells beyond the end-check functions and the verb call sites.
- "names no person, repository, organization or branch in any file of the skill": not searched.
