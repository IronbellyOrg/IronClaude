<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: variant-1-original (sonnet:analyzer) -->
<!-- Merge date: 2026-12-21 -->
<!-- Sources: variant-1-original.md (base), variant-2-original.md, debate-transcript.md, invariant-probe.md; applied per refactor-plan.md (12 changes) -->

# Merged review card: plan review for issue 1342 (reflect pre, reviewers 1 and 2)

## Verdict

<!-- Source: debate X-001, replacing the base verdict (variant-1 line 10) and the Variant 2 verdict (variant-2 line 10), per Change 1 -->
FAIL. Three blocking defects: a Task 11 acceptance check that cannot pass at its position (F1), a retire skip rule that contradicts the spec and Task 10 (F2), and no task acceptance for the spec's lint, type check and repository test gate (F3). Four MAJOR findings are not blocking (F4 to F7) and ten are MINOR (F8 to F17); none is CRITICAL. Plan file: .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md. Spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/source.md.

## Findings

<!-- Source: Base F1 (original, modified): regraded CRITICAL to MAJOR blocking per debate C-001 and A-001, Change 2 -->
**F1 (MAJOR, blocking): Task 11 asks for a test that needs code added later, in Task 13.**
- Task 11 acceptance requires "a retire test with skip through Setup.remove(skip=...)" (plan line 141).
- Setup.remove in tests/worktree_cleanup/test_removal.py:129-137 takes no skip argument; it calls wc.remove_worktree directly, and remove_worktree (scripts/worktree_cleanup.py:4149-4158) has no skip parameter.
- The plan adds skip to remove_worktree and _apply_removal only in Task 13 (plan line 160), and Task 11 never says to edit the Setup.remove helper, so the check cannot pass at Task 11 without pulling Task 13's signature change forward.
- MAJOR, not CRITICAL: no data loss or safety boundary is involved. Blocking because an acceptance check cannot pass at its position.

<!-- Source: Variant 2 F3 (variant-2 lines 21, 29, 40), strengthened by debate C-003 and A-003 and invariant probe INV-001, INV-002, INV-003; new per Change 3 -->
**F2 (MAJOR, blocking): Task 13 accepts and ignores a retire skip that matches nothing.**
- Plan line 160 says "A skip given to retire for a worktree with no .dev files is accepted and unused". Spec line 31 says "a skip that matches nothing refuses before anything is written", and design A9 (design line 153) says the same.
- On retire --as the save runs (scripts/worktree_cleanup.py:4201; the "nothing to save" return at 3830-3831 needs reason None), so plan line 160 also contradicts Task 10's refusal of an unmatched skip (plan line 126). The wording traces to tier2-system-architect-hypothesis.md line 70, a card that plan line 21 does not list as a design source. It changes a required behaviour, so it is blocking.
- Fix, per value: each --skip value that matches no enumerated candidate refuses with nothing written, on archive and retire, including when no save runs (the check sits outside archive_worktree) and when there are no candidates (the "nothing to save" return moves after skip matching, as design A16(b) at line 163 and note 7 at line 174 say).
- Acceptance rows needed: retire with no .dev files without --as, retire --as with no .dev files, archive with no candidates, and retire with only filtered .dev files. The plan must also say whether a dry run (scripts/worktree_cleanup.py:5211-5222, 5246-5248) checks skips.

<!-- Source: Base F2 (original, modified): narrowed and reframed with Variant 2 F1 (variant-2 lines 19, 27, 38) per debate C-002 and A-002 and invariant probe INV-006; moved from F2 to F3 per Change 4 -->
**F3 (MAJOR, blocking): the spec's lint, type check and repository test gate is in no task's acceptance.**
- Spec line 48 says "No new lint or type errors are introduced; the repository test and lint commands named by the Makefile and CLAUDE.md pass." The closing checks (plan lines 197-201) end with documentation and sync.
- No task's acceptance runs make lint (Makefile:48-50), make test (Makefile:13-15, the full suite) or mypy (configured at pyproject.toml:210-218, no Makefile target). The executor runs lint and type checks only as extras that never gate (sc-implement-protocol SKILL.md, Extras), so a spec line in no task's acceptance is never gated.
- Fix: acceptance bullets on the last task, not a new task (the plan template forbids a verification-only task, 00_mdtm_template_simple_task.md:18), worded against a start-of-run baseline: make lint and make test show no new failures, and mypy shows no new errors on the changed Python files. An absolute "passes" bullet could never pass if the repository is already red elsewhere, because spec line 47 limits the change to the listed files.

<!-- Source: Base F4 (original, modified): reason corrected per debate C-007 and invariant probe INV-009, INV-015, Change 5 -->
**F4 (MAJOR, not blocking): nothing says skipped and not-saved paths join the dropped set that retire clears.**
- Spec line 31 says skipped paths are "cleared at retire through the dropped registry"; spec line 33 says gate logs are "deleted at retire"; design note 7 (design line 174) requires the same.
- Task 10 takes both groups out of the candidates before the drop step (plan line 126), and Task 11 registers "the set built from the enumerated candidates" (plan line 137); no instruction puts skipped or not-saved paths into the dropped set that register_dropped and the clear step use. Task 10 also applies dropped_path_ok to dropped paths only and does not say whether a skipped path gets the same check before git clean.
- The late-drop test (plan line 152) does not pin gate logs into that set, because Task 12 records the not-saved gate log count separately (plan line 149). No acceptance bullet checks that a not-saved gate log is gone after retire.
- Not blocking: an untracked leftover makes git worktree remove refuse, so the worktree is kept (design line 161), and an ignored leftover is deleted with the worktree (design line 168), which matches the spec. No data is lost.

<!-- Source: Variant 2 F4 (variant-2 lines 22, 30, 41), regraded not blocking per debate C-004 and invariant probe INV-007; new per Change 6 -->
**F5 (MAJOR, not blocking): Task 6 stores a lookup-failure note that nothing displays.**
- Spec line 30 asks that an uncounted lookup failure "becomes a shown note". Task 6 stores it in a new notes field (plan line 86), and its acceptance checks only the stored note (plan line 89).
- table_row reads issues and failures only (scripts/worktree_cleanup.py:2303-2308); no task adds a reader of the notes field or a check on visible output.
- Not blocking: plan line 86 already shows the failed lookup "with state UNKNOWN", and table_row prints every issue as "#N STATE" (scripts/worktree_cleanup.py:2306), so the deliverable is present in substance.

<!-- Source: invariant probe INV-005; design line 162 (A15), verified by the orchestrator; new per Change 7 -->
**F6 (MAJOR, not blocking): Task 9 never says how much a unit weighs against SAVE_MAX_FILES.**
- Task 9 defines split_for_limit over units, "a unit is a plain file or a whole nested git folder" (plan line 115), but never says a unit weighs its file count, including the nested repo's .git files.
- Design A15 (design line 162) says so: a small nested repo can exceed the limit and is then dropped whole.
- No acceptance row (plan lines 118, 129) has one nested unit over the limit, so the goal at plan line 15 ("a save never writes more than SAVE_MAX_FILES files per package") is not pinned.
- Not blocking: the fix clarifies a definition, and the failure saves more, not less. Both reviewer cards missed it.

<!-- Source: invariant probe INV-013; Variant 2 F5 span for spec line 46; new per Change 8 -->
**F7 (MAJOR, not blocking): the positive case of spec line 46 is in no task's acceptance.**
- Spec line 46's positive half: an archive of a claimed worktree holding only the claim settings file and the sync-dev output styles prints VERIFIED or nothing to save.
- Task 1 checks only rule 5 and decide (plan line 34); no other task's acceptance covers that end-to-end archive.
- By the same logic that makes F3 a plan gap (debate A-002), this is a plan gap too. Not blocking, because Task 1's removable check pins the behaviour indirectly.

<!-- Source: Variant 2 F5 (variant-2 lines 23, 31, 42), narrowed per debate C-005; new per Change 10 -->
**F8 (MINOR): the coverage inventory misses or cuts short some spec lines.**
- The coverage inventory artifacts/inf-rows.json (lines 2-39) has no row for spec line 11 (no split archives) and quotes only part of spec lines 31, 34, 44 and 46.
- The spec line 27 span claimed by reviewer 2 is dropped: INF-002 (inf-rows.json line 3) covers it.
- This is a gap in the review's own evidence, not in the plan; F7 carries the plan-side part of line 46.

<!-- Source: Base F3 (original, modified): MANIFEST clause removed and regraded MINOR per debate C-006, Change 9 -->
**F9 (MINOR): Tasks 13 and 14 under-declare their dependencies.**
- Task 13 says Depends on: Task 10 only (plan line 158); its acceptance says retire --skip "clears it" (plan line 165), which needs the dropped registry of Task 11.
- Task 14 says Depends on: Task 10 (plan line 170); its acceptance says the file "is cleared at retire" (plan line 177), which needs Tasks 11 and 13.
- Execution order is unaffected, because tasks run in source order (sc-implement-protocol SKILL.md:118).

<!-- Source: Base F5 (original, modified): regraded MINOR per debate C-008, Change 9 -->
**F10 (MINOR): Tasks 10 and 14 both add outside-.dev files to the archive candidates.**
- Task 10 enumerates untracked_outside_dev "when reason is set" (plan line 126) and its tests rely on it (plan line 129). Task 14 says "In archive_worktree add untracked_outside_dev to the candidates when reason is set" (plan line 172). Current archive_worktree (scripts/worktree_cleanup.py:3820-3829) never reads that list.
- The plan does not say which task owns the change; until Task 14 adds the URL-password check, Task 10 saves those files with only the token and name checks.
- MINOR: the final state is correct; only ownership is unclear.

<!-- Source: invariant probe INV-010; new per Change 11 -->
**F11 (MINOR): Task 11's test name does not match its instruction.**
- Instruction (plan line 137): register_dropped refuses a path that is in the saved set. Acceptance (plan line 141): test_register_dropped_refuses_a_saved_a_tracked_or_a_foreign_path.
- The test name comes from design A10 (design line 154); design A15 (design line 162) moved the tracked and foreign refusals to where the set is built, not in the Runner.
- Fix: rename the test, or say that the tracked and foreign refusals are tested through the set-building step. Safety is still pinned by the Spy oracle (plan line 140).

<!-- Source: Base F6 (original), renumbered F12 per Change 9 -->
**F12 (MINOR): Task 16's Depends on list is incomplete.**
- Task 16 Depends on lists Tasks 6, 8, 13 and 14 (plan line 193).
- It documents behaviour from Tasks 2, 3, 5, 9, 10, 11 and 12 too (plan line 195).

<!-- Source: Base F8 (original), renumbered F13 per Change 9 -->
**F13 (MINOR): Task 11 cites the wrong line range for remove_worktree.**
- Task 11 says remove_worktree is at lines 4206 to 4449 (plan line 137); it starts at scripts/worktree_cleanup.py:4149, which Task 5 states (plan line 77). Line 4206 is the archive_worktree call inside it.
- Other remove_worktree line numbers checked are right: save register 4211, re-check 4247, scan 4325, clear guard 4412.

<!-- Source: Base F9 (original, modified): line count confirmed per debate C-012, renumbered F14 per Change 9 -->
**F14 (MINOR): worktrees.md has little room left under its line cap.**
- worktrees.md has 93 lines (wc -l and splitlines agree) against the 110-line cap (tests/commands/test_worktrees_command.py:293-294).
- Task 16 must fit the --skip option row, a Will Not bullet and about eight rule descriptions in 17 lines (plan line 195); the cap is already an acceptance check (plan line 199), but no fallback is stated.

<!-- Source: invariant probe INV-011; new per Change 11 -->
**F15 (MINOR): the new --skip option has no default.**
- Task 13 adds --skip PATH with action append and passes skip=args.skip (plan line 160) but sets no default, so a run without --skip passes None.
- archive_worktree's new skip parameter defaults to () (plan line 126); the existing --as option sets its default explicitly (scripts/worktree_cleanup.py:4612-4622).

<!-- Source: invariant probe INV-008; new per Change 11 -->
**F16 (MINOR): one IssueFacts rebuild would drop Task 6's notes.**
- assess rebuilds IssueFacts with two arguments when --as is given and the pull request lookup failed (scripts/worktree_cleanup.py:4795-4800), so the new notes field would be dropped on that path.
- Task 6 says only that IssueFacts((), ()) stays valid (plan line 90).

<!-- Source: invariant probe INV-004 with INV-002; new per Change 11 -->
**F17 (MINOR): Task 10 leaves the skip matching order and dry runs open.**
- Task 10 removes not-saved names and matches skips in one step with no order given (plan line 126); if not-saved names go first, a skip of an existing gate log matches nothing and refuses.
- Paths filtered out before enumeration (scripts/worktree_cleanup.py:3821-3829) also match nothing, so a skip of such a path refuses although the file exists.
- Dry runs return before any save or match (scripts/worktree_cleanup.py:5211-5222, 5246-5248), so a dry run cannot predict what --apply does with the same skip.

### Claims dropped or corrected in the debate

<!-- Source: debate-transcript.md "Claims dropped or downgraded"; new per Change 12 -->
- Base F7 ("Start state" lines are not checks) dropped: the plan template requires those opt-out bullets (00_mdtm_template_simple_task.md:19), which is what plan lines 163 and 198 hold.
- Base F3 clause "the MANIFEST records the skip (plan lines 165-166)" dropped: those lines do not mention MANIFEST.
- Base F2 clause "no task runs ... the four named test files" dropped: Tasks 2, 15 and 16 and the Constraints run them (plan lines 24, 50, 186-187, 199).
- Base F1 lowered from CRITICAL to MAJOR (still blocking).
- Base F5 lowered from MAJOR to MINOR.
- Reviewer 2 F4 lowered from blocking to not blocking.
- Reviewer 2 F5: the spec line 27 span dropped and the finding lowered from MAJOR to MINOR.
- Reviewer 2's table severities (MEDIUM) not used; the findings-block grades and the debate govern.
- The calibrator's count of 94 lines for worktrees.md is not supported; wc -l and splitlines both give 93.

### Checked and fine

<!-- Source: Base "Checked and fine" (variant-1 line 46, original), plus the Round 2.5 re-read (INV-014), per Change 12 -->
- Task 2 signature changes line up (gather_facts 1428, assess 4747, _assess_all 4820, _one_worktree 5146, re-check gather_facts 4247).
- tests/worktree_cleanup/test_pipeline.py has open_terminals(..., on_close=...) at line 27, and conftest.py has make_fake_proc at line 255.
- The _check_xargs change matches the saved-only check at scripts/worktree_cleanup.py:802-810; the .claude sync rules, the pinned usage substring (test_worktrees_command.py:202) and the resolve_selector change (4836-4853) are consistent.
- All consensus citations were re-read in Round 2.5 and none was wrong (INV-014).

### Not checked

<!-- Source: Base "Not checked" (variant-1 line 48, original, modified) plus the items Change 12 names -->
- Whether mypy and the full test suite are green today (needed for the baseline in F3).
- Whether the archive verb applies rule 5 before archive_worktree.
- The troubleshoot design files beyond the cited lines.
- Rows INF-020 onward of the coverage matrix (not in reviewer 1's brief), and the full test files behind the plan's line citations.

### Provenance

<!-- Source: debate X-002 and the variant headers (variant-1 lines 1-4, variant-2 lines 1-4); new per Change 12 -->
- Reviewer 1 (base, analyzer lens): pinned claude-sonnet-5-5, observed claude-gw-tier1b.
- Reviewer 2 (qa lens): the card pins claude-haiku-5-5 (variant-2 line 3), but its reviewer self-reports an OpenAI model (variant-2 line 45). Its findings were judged on their citations only, and it is not counted as the pinned Claude-class reviewer.
- Grades and wording follow the debate (debate-transcript.md), the Round 2.5 invariant probe (invariant-probe.md) and the 12 changes of refactor-plan.md.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 11 acceptance needs a retire test through Setup.remove(skip=...), but neither that helper nor remove_worktree takes skip; Task 13 adds skip later, so the check cannot pass at Task 11 without pulling Task 13's signature change forward.","refs":["INF-009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":141,"line_end":141,"quote":"a retire test with skip through Setup.remove(skip=...)"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":160,"line_end":160},{"role":"spec","path":"tests/worktree_cleanup/test_removal.py","line_start":129,"line_end":137},{"role":"spec","path":"scripts/worktree_cleanup.py","line_start":4149,"line_end":4158}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 13 accepts and ignores a retire skip when the worktree has no .dev files; spec line 31 and design A9 say a skip that matches nothing refuses before any write, and Task 10 refuses it on retire --as. Each unmatched skip value must refuse.","refs":["INF-008"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/source.md","line_start":31,"line_end":31,"quote":"a skip that matches nothing refuses before anything is written"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":160,"line_end":160,"quote":"A skip given to retire for a worktree with no .dev files is accepted and unused"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":126,"line_end":126},{"role":"spec","path":"scripts/worktree_cleanup.py","line_start":4201,"line_end":4201},{"role":"spec","path":"scripts/worktree_cleanup.py","line_start":3830,"line_end":3831},{"role":"spec","path":".dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/adversarial/merged-output.md","line_start":153,"line_end":153}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Spec line 48 requires no new lint or type errors and passing repository test and lint commands; no task's acceptance runs make lint, make test or mypy (configured in pyproject.toml, no Makefile target). Add baseline-relative bullets to the last task, not a new task.","refs":["INF-031"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/source.md","line_start":48,"line_end":48,"quote":"No new lint or type errors are introduced"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":197,"line_end":201},{"role":"spec","path":"Makefile","line_start":13,"line_end":15},{"role":"spec","path":"Makefile","line_start":48,"line_end":50},{"role":"spec","path":"pyproject.toml","line_start":210,"line_end":218}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No instruction says skipped and not-saved paths join the dropped set that register_dropped and the retire clear step use (spec lines 31, 33); Task 12 counts gate logs separately, and no bullet checks a not-saved gate log is gone after retire.","refs":["INF-009","INF-015"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/source.md","line_start":31,"line_end":31},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/source.md","line_start":33,"line_end":33},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":126,"line_end":126},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":137,"line_end":137},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":149,"line_end":149},{"role":"spec","path":".dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/adversarial/merged-output.md","line_start":174,"line_end":174}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 6 stores an uncounted lookup failure in a new notes field, but nothing displays notes (table_row reads issues and failures) and acceptance checks only the stored note; spec line 30 asks for a shown note. The UNKNOWN issue row itself is shown.","refs":["INF-006"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/source.md","line_start":30,"line_end":30,"quote":"becomes a shown note"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":86,"line_end":86},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":89,"line_end":89},{"role":"spec","path":"scripts/worktree_cleanup.py","line_start":2303,"line_end":2308}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 9 drops by unit but never says a unit weighs its file count, including a nested repo's .git files (design A15), and no acceptance row has one nested unit over the limit, so the goal that a save never writes more than SAVE_MAX_FILES files is not pinned.","refs":["INF-010","INF-011"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":15,"line_end":15},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":115,"line_end":115},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":118,"line_end":118},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":129,"line_end":129},{"role":"spec","path":".dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/adversarial/merged-output.md","line_start":162,"line_end":162}]}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Spec line 46's positive case (archive of a claimed worktree holding only the claim settings file and sync-dev output styles prints VERIFIED or nothing to save) is in no task's acceptance; Task 1 checks only rule 5 and decide.","refs":["INF-028"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/source.md","line_start":46,"line_end":46},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":34,"line_end":34}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The coverage inventory artifacts/inf-rows.json has no row for spec line 11 (no split archives) and quotes only part of spec lines 31, 34, 44 and 46; this is a gap in the review's evidence, not in the plan.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/source.md","line_start":11,"line_end":11},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/source.md","line_start":31,"line_end":31},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/source.md","line_start":34,"line_end":34},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/source.md","line_start":44,"line_end":46},{"role":"plan","path":".dev/reflect/pre-TASK-WF-remediationSourc-20261221-203714-20261221204130/artifacts/inf-rows.json","line_start":2,"line_end":39}]}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 13 and Task 14 declare Depends on Task 10 only, but their acceptance (retire clears skipped or outside-.dev files) needs Task 11's dropped registry; execution order is unaffected because tasks run in source order.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":158,"line_end":158},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":165,"line_end":165},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":170,"line_end":170},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":177,"line_end":177}]}
{"id":"F10","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 10 and Task 14 both tell the executor to add untracked_outside_dev to the archive candidates under a reason; the plan should say which task owns it, since until Task 14 those files are saved without the URL-password check.","refs":["INF-022"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":126,"line_end":126},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":172,"line_end":172},{"role":"spec","path":"scripts/worktree_cleanup.py","line_start":3820,"line_end":3829}]}
{"id":"F11","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 11's test name test_register_dropped_refuses_a_saved_a_tracked_or_a_foreign_path does not match its instruction, under which register_dropped refuses only saved paths; design A15 moved the tracked and foreign refusals to where the set is built.","refs":["INF-012"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":137,"line_end":137},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":141,"line_end":141},{"role":"spec","path":".dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/adversarial/merged-output.md","line_start":154,"line_end":154},{"role":"spec","path":".dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/adversarial/merged-output.md","line_start":162,"line_end":162}]}
{"id":"F12","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 16 Depends on lists Tasks 6, 8, 13 and 14 but documents behaviour from Tasks 2, 3, 5, 9, 10, 11 and 12 too.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":193,"line_end":195}]}
{"id":"F13","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 11 cites remove_worktree at lines 4206 to 4449, but the function starts at line 4149 (Task 5 says so) and line 4206 is the archive_worktree call inside it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":137,"line_end":137},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":77,"line_end":77},{"role":"spec","path":"scripts/worktree_cleanup.py","line_start":4149,"line_end":4149}]}
{"id":"F14","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"worktrees.md has 93 lines against the 110-line test cap, leaving 17 lines for the --skip row, the Will Not bullet and about eight rule descriptions; the cap is already an acceptance check, but no fallback is stated.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":195,"line_end":195},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":199,"line_end":199},{"role":"spec","path":"tests/commands/test_worktrees_command.py","line_start":293,"line_end":294}]}
{"id":"F15","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 13 adds --skip with action append and passes skip=args.skip but sets no default, so a run without --skip passes None where archive_worktree's skip defaults to (); the existing --as option sets its default explicitly.","refs":["INF-007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":160,"line_end":160},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":126,"line_end":126},{"role":"spec","path":"scripts/worktree_cleanup.py","line_start":4612,"line_end":4622}]}
{"id":"F16","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"assess rebuilds IssueFacts with two arguments when --as is given and the pull request lookup failed, so Task 6's new notes field would be dropped there; Task 6 says only that IssueFacts((), ()) stays valid.","refs":["INF-006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":90,"line_end":90},{"role":"spec","path":"scripts/worktree_cleanup.py","line_start":4795,"line_end":4800}]}
{"id":"F17","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 10 does not say whether skips are matched before not-saved names and the __pycache__ filter are removed, or whether dry runs check skips; a skip of an existing gate log or filtered path could refuse, and a dry run cannot predict --apply.","refs":["INF-008","INF-014"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261221-203714/TASK-WF-remediationSourc-20261221-203714.md","line_start":126,"line_end":126},{"role":"spec","path":"scripts/worktree_cleanup.py","line_start":3821,"line_end":3829},{"role":"spec","path":"scripts/worktree_cleanup.py","line_start":5211,"line_end":5222},{"role":"spec","path":"scripts/worktree_cleanup.py","line_start":5246,"line_end":5248}]}
```
