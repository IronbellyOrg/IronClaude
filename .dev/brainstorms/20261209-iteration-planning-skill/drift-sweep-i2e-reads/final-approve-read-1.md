sha256 of the file the reader was given: 9bae6bf021c786ed582c74ab74fd9e6bc745a35dd1704791bf0c4b927b46f23a
reader prompt: ./artifacts/reader-prompts/final-approve-read-1.md

TO: team-lead
approve.md fresh read against the code: I found no sentence that states a wrong value, order, count, exit code, wave, error code or file (A), and no complete-claiming omission (O). I have three wording notes (N), listed below.

All paths below are under /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/ unless I give another root. "approve.md" means refs/approve.md there. I read the whole of live.py, writeplan.py, brief.py, rulings.py, review.py, qa.py, state.py, tables.py, keys.py, gh.py, error-codes.json, vocabulary.json and release-pieces.json. I also read the verbs `_live`, `_plan_writes`, `_brief`, `_ruling_approve`/`_approve`, `_apply` and the run-opening code in `_main` of scripts/iterplan.py, and the relevant parts of src/superclaude/cli/review/ledger.py.

DISAGREEMENTS (A and O)
None.

NOTES (N, wording only)

N1. approve.md:58, "An unresolved blocking row of either review is `E-ITER-REVIEW-CAP` (exit 5)", and "the unresolved blocking rows" in the check order.
- The code means only rows whose strictest category is safety, data-loss, missing-requirement or unreadable, in any status but `resolved`: review.py:390-396 and 259-268, with `is_strict` at review.py:267.
- An open Decision row of category `other` is also `blocking: true` in the ledger (review.py:351-362, qa.py:111-117), but it is not refused here. It is exactly what `accept-findings` may name.
- Step 4 (approve.md:10) spells the categories out, so this only reads loosely in the approval-line paragraph.

N2. approve.md:11, the list of what `ruling approve` records. It names time, approver, plan code, channel, relay name, `without`, `no-publish` and `accept-findings`.
- The row also holds `id` and the `line` itself (iterplan.py:2324-2339). The plan hash is named in the same sentence.

N3. approve.md:32 and 25, "already approved, or whose approval cannot be read".
- The code treats any non-empty value of the Approved field as "already approved". `approved_value` returns the option name (live.py:208-217), and writeplan.py:359-366 tests only `if live["approved"]`. The guard has the same test at gh.py:709.
- If that field can hold an option other than the approved one, the word "approved" is looser than the code. I could not tell from the code whether it can, so this is also under "not verified".

WHAT HELD (compared and found equal)

Step 1, `live`
- Its refusals match, in this order: config.lock.json and facts.json first (iterplan.py:1730), then `keys.tsv` missing gives `E-ITER-SNAPSHOT-COUNT` exit 1 (1731-1732, 656-665), then a missing manifest/selection/assignment/themes file gives exit 1 with only a message and no code (1733-1742, live.py:149-158).
- A failed GitHub read stops it before any `live/` write. The reads are in `live.read` (live.py:236-346) and the writes come afterwards (iterplan.py:1765).
- Exactly two reads are tolerated and recorded `unknown`: the blocked-by list (snapshot.py:125-134 and 299-304) and the trigger-label time (live.py:188-205, 329-331). The second-count failure is `E-ITER-SNAPSHOT-COUNT` after one re-pull (snapshot.py:230-256).
- The projection and the full read are written also when drift is found (iterplan.py:1765 before 1772). The projection is rewritten only on byte change (live.py:389-394). The full read is `live/<stamp>.json` and `.tsv`.
- Drift is exit 1 with `drift` and `first` in the printed line (1776). The full list is in the receipt errors (1777) and in the JSON `drift` field (live.py:373).
- The nine compared values are exactly state, assignees, board value, milestone, open blockers, blocker read, pull requests, carry and picked-up (live.py:19-32 and 139-143). The board value forms are an Iteration, `(no iteration)` and `(not on the board)` (live.py:33-34, 81-84).
- The planned-key set matches (live.py:39-58): map, else selection "in", plus issues of a `left` person, plus keys of an effective `move` ruling.
- The first read compares with the wave 1 snapshot and later ones with the previous projection (iterplan.py:1758-1760). Keys that left the plan keep their last row (live.py:384-388).
- "Not in the earlier read" can only arise against a kept projection, and an effective `move` key is exempt (live.py:125-145, 1763).
- "Opened since the snapshot" means in-scope repositories and keys missing from `keys.tsv`, and it is listed on every read (live.py:250-263).
- `--require-fresh` reads nothing and refuses with `E-ITER-LIVE-STALE` exit 4 when no read exists or the map or `rulings.tsv` hash differs. The whole rulings file is hashed, `config-change` rows included (live.py:349-355, 416-428; iterplan.py:1720-1729).

Step 2, `plan-writes`
- The refusal order is no map (exit 1), then `E-ITER-LIVE-STALE` (exit 4), then a planned story missing from the newest read (exit 1) (iterplan.py:1789-1819).
- `apply-plan.tsv` is rewritten only on byte change (tables.py:101-119).
- The result fields are rows, writes, re-reads, left-alone, approved rows, start-left, deferred and changed (iterplan.py:1826-1835).
- `apply-plan.tsv` is in the plan hash (state.py:261).

Step 4, `brief`
- Its check order matches: no map exit 1; stale live read or stale write plan with `E-ITER-LIVE-STALE` exit 4 (qa.py:62-81 lists every cause the text names); `refuse_while_blocking` with `E-ITER-REVIEW-CAP` exit 5 (review.py:399-411); plan review state with `E-ITER-REVIEW-STALE` exit 4; then the fresh-plan comparison with `E-ITER-LIVE-STALE` (iterplan.py:2123-2175).
- The accepted review states are pass, accepted-at-cap, or escalate with at least one open Decision row (2148-2151).
- The categories, the "any status but resolved" rule and the current-loop rule match (review.py:294-320 and 389-396; qa.py:89-99).
- The plan review and the links review are the two targets (review.py:34).
- A failed check exits 1 with no brief. A map or render refusal exits 1 with no code (iterplan.py:2177-2191).
- Unset HOME gives `E-ITER-WORKER-STALLED` exit 4 and no brief (brief.py:82-99, 108-125; workers.py:47-57, 131-144). A built brief exits 5 with one `DECISION NEEDED:` line carrying the exact line (iterplan.py:2192-2205).
- The brief content paragraph (approve.md:15) matches: first line, opening sentence, counts by kind, restricted rows, Left alone section only when a row is left alone, launch route per story with "manual, claim it by hand", watcher paragraph with one Pipeline line per watcher story, decisions, findings at cap, features and tasks, answer, the titles-are-data notice (template line 7) and the `move` note (brief.py:33-36, 232-254, 284-305, 386-403; templates/build/approval-brief.md).

Step 5, `ruling approve`
- The flags and the check order match exactly (iterplan.py:2211-2352): approver; relay name; `--relayed-by` on chat; `--at`; line form; run; plan code (`E-ITER-APPROVAL-STALE`); `E-ITER-LIVE-STALE` via `live.stale_reason` or `qa.plan_stale`; accept-findings tokens; blocking rows; plan review state; `approval-brief.md` first line.
- The `--at` check matches, and apply's later time comparison matches with no catch (iterplan.py:2262; apply.py:41-42, 74-84; iterplan.py:2380-2393 catches only BriefError and QaRefused).
- A `config-change` ruling does not change the plan code (state.py:320-331, 334-376), while a changed map or any other ruling does.

Line 13 (the opening of every verb)
- The `E-ITER-RUN-NOT-FOUND` (exit 2), `E-ITER-RUN-LOCKED` (exit 4) and stopped-run (exit 4) refusals match (state.py:109-116, 179-192, 716-723).
- `live` (not `--require-fresh`), `plan-writes` and `brief` read config.lock.json and facts.json. `ruling approve` reads config.lock.json first. A missing one is `E-ITER-RUN-NOT-FOUND` exit 2 (iterplan.py:190-204, 647-653).

The approval line
- The parsing matches: order of the parts, the quote allowance for relay only, the token form `links|plan:L<n>`, and the `without` kinds checked against the `write_kinds` names (brief.py:448-520; vocabulary.json write_kinds; config.py:31).
- Channels `chat` and `relay` are the only ones (iterplan.py:2219-2224).
- Every refusal named exits 4 except `E-ITER-REVIEW-CAP` (exit 5).
- An accept-findings token must be an open, blocking, non-strict row of a review in escalate state (review.py:365-386).
- A named set must cover every open Decision row (iterplan.py:2296-2303).

The write plan
- The row order matches (writeplan.py:28-39).
- The config refusal of the two blocked-by kinds matches (config.py:477-485).
- The switched-off rules match: switched-off Pipeline or Status still blocks `approved` when another value is set (writeplan.py:414-423); a switched-off iteration gives a moved story no row (483-490); a switched-off assignee add blocks `approved` unless the owner alone remains (441-446).
- The write, re-read and left-alone definitions match (193-217). The Status is writable over empty or Backlog (409). A ruled removal is always a write (282-300). A set Iteration is left alone but does not block, and the Decision for carried-over or owner-added stories is raised (247-272; brief.py:257-269).
- The move-ruling rows match: a board add plus the Iteration row, manual, no approved row, written over a set value (483-522; build 547-558; selection.py:80-89).
- The assignee rows match (274-355).
- The route rules match (87-96; 525-544, including a moved story still counted and deferred while the map holds it). The cap key is `trigger_label_warn_per_login` (thresholds.json line 8).
- Only a watcher story gets the four pieces, and an already approved or unreadable issue gets none and is listed (357-366).
- The Pipeline table matches row for row (104-129; level words in release-pieces.json). `Full Submit` is rulable (vocabulary.json pipeline_levels_rulable) and `None` is refused as a ruling (rulings.py:125-131).
- The Status table matches (release-pieces.json status_words; rulings.py:28, 132-134).
- The conditions that keep `approved` out match (writeplan.py:418-479), and the approved row comes last, requiring all other rows (466-479).

Ends when
- `ends_10` looks only at an approvals row with the current plan hash (state.py:850-855). G11 and G12 appear for wave 10 in SKILL.md:100.

NOT VERIFIED
- Whether the Approved field can hold any option other than the approved one (see N3).
- refs/review.md and the review procedure of step 3. Out of scope.
- apply.py beyond the approval-time comparison (apply.py:41-42, 74-84).
- config.py beyond lines 31-34 and 477-485; selection.py beyond `latest`, `iteration_moves`, `gate_kind`; workers.py beyond `home_dir` and `preflight` entry; planrecord.py, render.py, tsv-schemas.json.
- Python behaviour of `datetime.fromisoformat` on a date-only string. I read it as accepted on the 3.10 build the .pyc files show, but I did not run it.
- Exit code for a failed GitHub read in `live`. The text names none. Code gives exit 3 for `E-ITER-GH-READ` through the generic handler (gh.py:311-315, iterplan.py:406-407) but exit 1 for the board-spill case (snapshot.py:188-192; iterplan.py:1750-1756). Not a disagreement, since the text states no exit there.
-----
