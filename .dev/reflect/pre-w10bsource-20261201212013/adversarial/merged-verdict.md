# Merged verdict: reviewer cards 1 and 2 on plan TASK-WF-w10BSource-20261201-211753

**Verdict: FAIL. 4 Blocking rows** (M1, M2, M3, M4); 5 Medium; 3 Note.

Base: reviewer-2-card (qa, opus-class). Debate run inline (fallback_mode true); see adversarial/debate-transcript.md. Paths below: plan = `.dev/tasks/to-do/TASK-WF-w10BSource-20261201-211753/TASK-WF-w10BSource-20261201-211753.md`, source = same folder `source.md`, setup = `docs/designs/issue-watcher-setup.md`, fu1 = `docs/designs/issue-pipeline-fu1.md`.

## Findings (deduplicated)

| Row | Card ids | Final grade | Rule | Claim | Evidence (re-checkable) | Cards disagreed? |
|---|---|---|---|---|---|---|
| M1 | R1-1, R2-1 (T1-F1) | Blocking | Decision (acceptance check and acceptance reference rest on a false premise) | Task 2 cites fu1 line 18 as "the owner's acceptance quote" for the worker row and checks that line 18 "holds the owner's acceptance quote". Line 18 is the sentence the owner is told to send, still with `#<N>`; nothing records it was sent. Corrected, row 1's acceptance reference reads "none recorded" and the worker gets no section 14.2 pass | plan:44, plan:48; fu1.md:16-18, fu1.md:150; setup.md:634, 656, 657, 660 | No (both Blocking) |
| M2 | R1-3 | Blocking | Safety (following the text breaks the plan's own boundary; no-secret claim at write time unverified) | Plan forbids printing the `--settings` JSON but prescribes the raw `ps -o args= -p <pid>` read, which prints it for every process (all carry `--settings`). The 21:27 check found no secrets, but argv can carry CC_CLAUDE_FLAGS content and the process set changes, so the claim stays open | plan:22, plan:23, plan:30; setup.md:645; orchestrator fact (c) | Yes: card 2 did not raise it; card 2's advocate conceded Blocking (Safety) |
| M3 | R1-6 (T1-F4) | Blocking | Decision (wrong check used as an acceptance check) | `grep -c "dangerously-skip-permissions"` prints a line count, also counts the required `--allow-dangerously-skip-permissions` line, and cannot show "only as the literal flag name, never with a value" | plan:34, plan:35 | Yes: card 2 graded T1-F4 Note; resolved Blocking by the definition's acceptance-check sentence |
| M4 | R1-5, R2-7 (T1-F5) | Blocking | Decision (wrong check used as an acceptance check) | `git diff --stat origin/integration -- src tests` compares the working tree with a moving ref (false fail when integration moves) and does not list untracked files (false pass when a new src/ or tests/ file is added, the violation plan:19 forbids). Should compare against the start commit and include untracked files | plan:75, plan:19; invariant probe INV-001 | Yes: card 2 Medium; resolved Blocking (INV-001 plus the acceptance-check sentence; a moving integration branch is the normal state, not an unusual one) |
| M5 | R1-2, R2-3 | Medium | Conditional defect, nothing named rests on it | Task 3 prescribes the live result ("every process carries the exact token", none carries other modes) and plan:59 assumes one or two tokens per process; row 4 freezes "16 live processes". Only wrong if a process has an unusual token count; the context table is never a verdict source | plan:23, plan:44, plan:56, plan:59, plan:61; fact (e) | Yes: card 1 Blocking; resolved Medium by the conditional rule (card 1 itself calls it conditional) |
| M6 | R1-4, R2-6 (INF-021) | Medium | Real defect, nothing named rests on it | The section 7 conflict list and amend request belong in the planner's report to the coordinator (fact (d)), so they are not a Missing deliverable of this plan; the plan never says whose report carries them, so the coverage row looks matched when it is not | source.md:75-84; plan (no task carries it); fact (d) | Yes: card 1 Blocking (Missing); resolved Medium by fact (d) |
| M7 | R2-2 | Medium | Real defect, nothing named rests on it | Row 1 timestamp is a date only where the field requires timestamp with timezone; the plan:47 check passes it. Write "date only; time and timezone not recorded" | plan:44, plan:47; setup.md:631; fu1.md:152 | No (card 1 silent) |
| M8 | R2-4 | Medium | Conditional, nothing named rests on it | Task 1 header states "`enabled` stays `false`" but no step reads it; the automatic path can set it true | plan:30; setup.md:660, setup.md:739 | No (card 1 silent) |
| M9 | R2-5 | Medium | Real defect, nothing named rests on it | "No commit, no push. Do not stage `.dev/issues/`." from the source status line is not carried into the plan's constraints; nothing in the plan instructs a commit, so not Safety | source.md:3; plan:17-24 | No (card 1 silent) |
| M10 | R1-7 (T1-F2) | Note | Form: wrong citation on a true statement | Source says a "second approver" grep finds the R19 and FU-6 rows; it finds nothing. The conclusion (the sentence is gone) is true, and conflict item 3 is not among the items the coordinator is asked to amend | source.md:80, source.md:84; setup.md:679, setup.md:706; fact (b) | Yes: card 2 (via T1 check) Medium; resolved Note |
| M11 | R2-8 | Note | Form | The plan:21 paraphrase of the never-take-a-verdict-from list omits two items; Task 1 copies the full list, so the file is not affected | plan:21, plan:30; setup.md:645 | No (card 1 silent) |
| M12 | T1-F3 (assessed by both) | Note | Form | plan:35 "no `--settings` JSON text appears" reads as in tension with row 1's required quote `--settings {...}` (an elision, not content) | plan:35, plan:44; fu1.md:152 | Yes: card 1 "not a defect", card 2 Note; orchestrator ruled Note (wording tension only) |

Not a row: T1-F6 (PR body as evidence of the owner decision); card 1 refuted it (source.md:68-73 requires exactly that citation, plan:70 follows it), card 2 did not raise it.

## Disagreements and how they were resolved

1. M2 (Safety): only card 1 found it. Resolved Blocking: the print of the `--settings` JSON happens on every read (fact (c)), and the definition keeps an unverified safety claim open.
2. M3 (grep -c check): card 1 Blocking, card 2 Note. Resolved Blocking: "a wrong ... check used as an acceptance check blocks even if the recommendation stays the same".
3. M4 (git diff check): card 1 Blocking, card 2 Medium ("only the command changes"). Resolved Blocking: same sentence, plus the probe's untracked-file false pass.
4. M5 (prescribed live result): card 1 Blocking, card 2 Medium. Resolved Medium: conditional on an unusual per-process token count the plan does not name as expected; card 1 called it conditional itself.
5. M6 (section 7 list): card 1 Blocking (Missing), card 2 Medium. Resolved Medium: fact (d) puts the list in the planner's report, not in this plan's deliverables.
6. M10 (false grep evidence): card 2 Medium (via T1 check), card 1 Note. Resolved Note: wrong citation on a true statement; nothing named rests on item 3.
7. M12 (`{...}` quote): card 1 not a defect, card 2 Note. Orchestrator ruled Note; the only point not converged in debate (convergence 13 of 14).

## Follow-up candidates (Medium rows)

- M5: word Task 3's report and the plan:59 check from the write-time read (allow zero or more than two tokens); drop the fixed "16" from row 4 or mark it as the write-time count.
- M6: state in the plan (or the planner's report) that the six-item conflict list and the amend request for items 1, 2, 5 and 6 go in the planner's report to the coordinator, and confirm that report carries them.
- M7: row 1 timestamp reads "2026-11-17, date only; time and timezone not recorded".
- M8: read `enabled` at write time before writing "stays `false`", or reword the header to "gates stay closed" only.
- M9: add "No commit, no push. Do not stage `.dev/issues/`." to the plan's constraints.
