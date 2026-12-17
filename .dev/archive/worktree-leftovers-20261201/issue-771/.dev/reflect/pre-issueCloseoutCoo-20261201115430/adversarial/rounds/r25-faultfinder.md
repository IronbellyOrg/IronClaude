# Round 2.5: invariant probe (fault-finder)

Abbreviations: plan = TASK-WF-issueCloseoutCoo-20261201-114645.md, src = source.md, ct = src/superclaude/core/WORKER-CONTRACT.md, lp = sc-issue-protocol/templates/launch-prompt.md, twc = tests/skills/test_worker_contract.py, hww = src/superclaude/core/HOW-WE-WORK.md, wt = src/superclaude/commands/worktrees.md. Every quote was read on disk this round.

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: C-008's main premise, and D1 as a whole, assume a launched agent in the duties' scope can have a pull request number on its `pull_request:` line.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: The duties cover only watcher-claimed issues (ct:327 "apply only to an issue that the issue watcher claimed"). The coordinator starts those agents only through H1 to H10 (ct:334-344). No grant row is needed for that: "grant" appears in the duties only at ct:353, 356, 359, and never in H1 to H10. H3 does read approval, assignment and labels. So "no grant row + launched agent" is reachable. "+ pull request" is not, on today's route. ct:337 says "Level `full-submit` is refused here ... until the owner approves amendment A5", and `SUBMIT_AUTHORIZED = False` (src/superclaude/cli/issue_pipeline/handoff.py:527). At level full the agent must "open no pull request" (lp:34). At level worktree: "Do not run ... `/sc:pr-submit`" (lp:27). So every agent in scope writes `pull_request: none` (lp:74). Until A5 is approved, the notice and the merge check never fire. Off-route paths exist (the person types `/sc:pr-submit --monitor 3` in the agent session, allowed at ct:279), but no rule says how that number reaches `result.md`. r2-v1 and r2-v2 graded "without `--submit` there is no number" a Note. They did not see that `--submit` is always refused in scope.

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: the notice can fire on the normal path where a grant row exists.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: plan:35 makes the notice depend on "result file `.dev/issues/<N>/result.md` shows `outcome: succeeded`". ct:356: "Right after `complete` the coordinator renames `result.md` to `result.done`". plan:35 places only the number save "before `result.md` is renamed"; it does not place the notice in that order. The new duty also has no step in the Wake order, which must stay byte for byte (plan:22, ct:355). Suppose a coordinator runs Completion, then the rename, then the Post-merge bullet, in text order. It finds no `result.md` and sends zero notices. Even with the notice first, it fires only when the checks are green and the agent is idle at that same wake. After that the file is gone for good. So source:98 "produces one notice" fails on the normal path too, not only in C-008's no-grant-row repeat case. Severity: C-008 stays Blocking, but on a stronger premise than the one Round 2 recorded.

ID: INV-003
CATEGORY: sufficiency_challenge
ASSUMPTION: a notice mark keyed by pull request number, read from the run note or `result.done`, yields exactly one notice.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: A mark alone stops the repeats but not the zero-notice case of INV-002. The fix also needs four other parts:
- (a) the trigger reads the saved number, not `result.md`, so a later wake can still send the notice;
- (b) a named read for "checks green" (A-002; r2-v1 cites `gh pr checks --repo ... --json` in the pr-submit skill);
- (c) the save of the number must not wait for `complete`: with no grant row `complete` never runs (ct:353), so the run note gets no number, and `result.done` never exists, because the rename never happens;
- (d) the pull request is still open; otherwise a merged PR gets both the notice and the merge question.
With (a) to (c) the mark gives exactly one notice. Without (a) it gives at most one notice, and sometimes none.

ID: INV-004
CATEGORY: state_variables
ASSUMPTION: "asks nothing until it is fixed" (plan:39) includes asking later, once the pin or the lessons gap is fixed.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Cleanup has one trigger, "After a closeout whose issue item is `closed_now` or `already_closed`" (plan:39). No wake-time re-check exists, and the run note has no "cleanup pending" mark. source:98 requires: "after the person unpins it the next wake asks the delete question once". The plan's Task 7 group keeps only "a pinned worktree gives a notice and no question" (plan:130), so the second half is gone. Spec D4 step 1 (source:61) has no trigger either, so this is a spec gap that plan:19 bars the implementer from filling. A pinned worktree, or a missing Lessons comment, therefore ends cleanup for good. The C-001 fix pins the stop and not the resume.

ID: INV-005
CATEGORY: sufficiency_challenge
ASSUMPTION: Task 6 phrases pin the not-done worktree and idle checks and their "sends nothing" result (spec 5 item 3: "the worktree-exists and idle checks").
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: The only idle phrase in `not_done` is `idle-prompt probe` (plan:109). It occurs three times in the block: in the Notice "on the idle-prompt probe" (plan:35), in the Not-done check, and in "the same idle-prompt probe" (plan:37). Deleting the clause "and that its agent shows an idle, empty prompt on the idle-prompt probe; when either check fails it tells the person and sends nothing" keeps every phrase, so `_pm_problems` returns []. No phrase holds "sends nothing". So the Task 7 group "a missing worktree or busy agent sends nothing" (plan:130) cannot name a phrase that covers it. This is the same class of defect as C-001, and it is not in the consensus.

ID: INV-006
CATEGORY: sufficiency_challenge
ASSUMPTION: adding `tells the person and asks nothing until it is fixed` to `cleanup` makes the C-001 mutation fail.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: plan:39 holds "when either check fails it tells the person and asks nothing until it is fixed" once. The mutation `asks nothing until it is fixed` to `asks anyway` gives "tells the person and asks anyway". The phrase is then missing, `cleanup` goes into the result, and the result is not empty. The `old in block` precondition holds, because the substring occurs once. I traced the other 8 mutations of plan:129 as well. Seven fail on a phrase. "Archive before the question" fails only through the ordering check: `After the yes it runs` disappears and `find` returns -1. R3-6 still applies if `str.index` is used.

ID: INV-007
CATEGORY: guard_conditions
ASSUMPTION: a missing grant row "stops before closeout" (source:98) and nothing else needs stating.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The notice (plan:35), the `branch-landed.sh` read, the question and the mark (plan:36) all run without a grant row. Only the closeout run sits "under that issue's grant row". With no row, a person's yes cannot be acted on, and plan:36 does not say what the coordinator tells the person. The mark is already set "for that number", so the question is never asked again, even after the row is recorded. The person then has to type `/sc:closeout` themselves. This is the C-009 point; a Note understates it, because the mark makes the stop permanent.

ID: INV-008
CATEGORY: guard_conditions
ASSUMPTION: the merge-asked mark is safe when the yes never comes.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The mark is set when the question is asked (plan:36), and "the run-note mark makes a second wake ask nothing" (source:38). Silence keeps everything as it is, which is intended. Risk: after a coordinator restart the question is lost, and nothing re-asks it.

ID: INV-009
CATEGORY: count_divergence
ASSUMPTION: the guide section is at 492 words and Task 4 adds 7, under the 500 cap.
STATUS: ADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The test counts `len(_section().split()) <= 500` from the heading line (tests/core/test_how_we_work_worktree_policy.py:185-212). On disk, hww:357-366 hold 488 body words plus 4 heading words, which makes 492. The new text "(the coordinator may, after the person's yes)" adds 7 whitespace tokens, for a total of 499. Consequence for C-015: its fix sits on hww:365, inside the section, so it may add at most 1 net word unless other words are cut. The C-013 fix is at hww:304, outside the section, and has no cap.

ID: INV-010
CATEGORY: count_divergence
ASSUMPTION: wt stays at 110 lines or fewer.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `wc -l` gives 90. Task 3 changes 4 lines and adds 1, for 91 (tests/commands/test_worktrees_command.py:165).

ID: INV-011
CATEGORY: collection_boundaries
ASSUMPTION: "A later completion for the same issue replaces the saved number" (plan:35) is safe when `pull_request: none`.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: lp:74 allows `pull_request: <the number, or none>`, and lp:24 writes a new result for any stage a person starts in the session. Suppose a later `none` result replaces the saved number while pull request A is still open. A's merge is then never checked or asked. Neither plan:35 nor source:33 says whether `none` replaces the number. Nothing covers an issue with two open pull requests at once, because the run note holds only one number.

ID: INV-012
CATEGORY: collection_boundaries
ASSUMPTION: the walkthrough's "continued work completes with pull request B" has a producer.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The D3 instruction is `/sc:workflow` then `/sc:implement` only (plan:37), and it "never covers ... any push, merge or pull request". The `result` block of lp:69 is the last step of the launch run, so nothing makes the agent write a new `result.md` after a coordinator instruction. So both "a later completion" and B have no stated source, which leaves the two-PR case (source:98) untestable in practice. Its phrases are pinned anyway (plan:107).

ID: INV-013
CATEGORY: interaction_effects
ASSUMPTION: the new bullet leaves the existing `_duties()` tests passing.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `_leftover_rule_holds` uses `text.find` on the `_WO_STEPS` markers (twc:4015-4025). The new text holds none of them (plan:22), so the first occurrence is still in the Wake order. `_check_never_as_worker` keys on the bold "**Never-as-worker list**" (twc:906), and the new header uses lower-case "never-as-worker list", so the count stays at 1. Sub-bullets are indented, so `_bullet()` matches stay unique. "Leftover files" step 2 renames `result.md` on a person's move without `complete` (ct:355). The `result.done` fallback covers that case, provided C-002 puts the fallback into the gate.

ID: INV-014
CATEGORY: interaction_effects
ASSUMPTION: the not-done send respects the invariant that the only typing comes from the continuation bullets.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: twc:3804 comment: "the only typing is the two closed continuation bullets". The test only checks the literal `terminal send` (twc:3808-3810). The new sub-bullet types into a worker's terminal (the agent is started with `worker-start`, ct:342) but avoids the literal, so the invariant is weakened without a test failing. The planned name `test_post_merge_finish_types_nothing_and_adds_no_task` (plan:126) misdescribes the block.

ID: INV-015
CATEGORY: sufficiency_challenge
ASSUMPTION: C-006 (no re-estimate step) is Medium.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: source:105 says "Re-estimate before implementation; if the wake check needs more than a rule plus its tests, reclassify Complex." Under the literal consequence rule, a required step named by the spec is absent, which reads as Blocking. Medium holds only if the step is read as project management outside the deliverable. The grade should state which reading it uses.

ID: INV-016
CATEGORY: sufficiency_challenge
ASSUMPTION: the C-004 fix (pin Lessons, extend the ordering to lessons, unpin, list, question) is enough.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Each marker is unique in plan:39: "Lessons comment", "not pinned in Orca", "`/sc:worktrees list` for that worktree" and "Archive and then delete worktree". The same `find`-based ordering works. The notice half still waits on INV-002 and INV-003.

## Consensus facts refuted on disk

- C-008 premise "a launched agent with a pull request and no grant row" is not reachable on the contract's route today: `full-submit` is refused at H3 (ct:337, handoff.py:527 `SUBMIT_AUTHORIZED = False`), `full` opens no pull request (lp:34), and `worktree` bans `/sc:pr-submit` (lp:27). The logic holds; the precondition holds only after A5 or off-route.
- r2-v1 and r2-v2 "Without `--submit` there is no number" (Note): in the duties' scope `--submit` is never allowed today, so that is every case, not an edge case.
- No other consensus quote was found wrong. 492 words, 90 lines, `list` takes no worktree (wt:26, 36), hww:304 "For a person, never a worker", wt:49 and 74 "the person's arguments" / "the arguments the person typed" all hold.

## Grade changes recommended

- C-008: keep Blocking (Decision), but restate its main premise as INV-002 (zero notices on the normal grant-row path), with INV-001 (no producer of a pull request number until A5) as a second owner question. The no-grant-row repeat case is secondary and applies only after A5.
- Add INV-005 as Blocking (Missing), the same class as C-001 and C-004: pin the not-done idle check and "sends nothing".
- Add INV-004 to the C-008 owner ruling: spec D4 needs a re-check trigger and a pending mark, and it is Blocking (Missing) against source:98.
- C-009: Note to Medium (INV-007: once the mark is set, a yes with no grant row stops closeout for good).
- C-015: no grade change, but the fix has a 1-word budget (INV-009).
