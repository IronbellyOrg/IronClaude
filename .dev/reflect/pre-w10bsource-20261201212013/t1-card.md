# Tier 1 reflection card (UC-1, orchestrator pass, grounded)

Spec: .dev/tasks/to-do/TASK-WF-w10BSource-20261201-211753/source.md (94 lines). Tasklist: .dev/tasks/to-do/TASK-WF-w10BSource-20261201-211753/TASK-WF-w10BSource-20261201-211753.md (86 lines, 5 tasks, 3 phases).
Author note: the orchestrator also authored the plan under review, so this card is self-review and is exactly the kind the Tier 2 reviewers exist to check.

## Coverage / acceptance (qa slice)

- Pass 1 parsed IDs: 0 (the spec has no R-/REQ-/SPEC-/T- labels). Pass 2 inferred rows: 27 (INF-001 to INF-027), every quote verified verbatim against its cited source.md line by script (.dev/reflect/pre-w10bsource-20261201212013/artifacts/coverage-run.json).
- Containment matching (threshold 0.6): 23 of 27 matched, coverage_pct_union 0.8519. coverage_pct (parsed-only) is null. coverage_degraded: parsed-sparse (inferred 27 > parsed 0).
- Unmatched rows: INF-010 (never take a verdict from X list, source.md:20), INF-012 (session id "unavailable", source.md:20), INF-023 (no secret printed, source.md:89), INF-025 (grep live-test links, source.md:91). INF-010, INF-012 and INF-023 are carried by plan Constraints (plan lines 21 to 22) and Task acceptance text, which the task-only matcher does not search. INF-025 is carried by Task 5 acceptance (plan line 86) in different words.
- Suspect match: INF-021 (source.md:84, "The coordinator should ask the owner to amend items 1, 2 and 5 and 6 on the issue") matched Task 2 at ratio 0.6364 by incidental word overlap. No task or constraint carries the section 7 conflict list or the amend request. It was written as a note for the final report to the coordinator, not for the implementer, but the plan never says so.
- F1 [Medium]: plan Task 2 and source.md:57 and source.md:44 call docs/designs/issue-pipeline-fu1.md:18 "the owner's quote" / "the line that holds the owner's acceptance quote". Line 18 is the sentence the owner is told to copy into chat, still containing the placeholder "#<N>" (fu1.md:14 to 18); fu1.md:150 says the acceptance "is given in chat" and nothing in the file records that it was given. Runbook section 14.1.2 (setup.md:634) asks for "the line of fu1 that covers this kind, or none", so citing line 18 as the covering line is allowed, but calling it a recorded owner quote overstates it.
- F2 [Medium]: source.md:80 says a grep of "second approver" on 2026-12-01 finds only the R19 and FU-6 rows. Re-run today, `grep -n -i "second approver\|second-approver" docs/designs/issue-watcher-setup.md` finds nothing, and the same over docs/designs finds nothing. The conclusion (the sentence is gone) is true; the stated evidence is false.
- F3 [Note]: plan Task 1 acceptance (plan line 35) says no `--settings` JSON text appears, while Task 2 row 1 evidence (plan line 44) must quote the repo text "--settings {...}". `{...}` is an elision, not JSON content, but the two lines read as in tension.
- F4 [Note]: plan Task 1 acceptance (plan line 35) uses `grep -c "dangerously-skip-permissions"`, which counts lines and also matches `--allow-dangerously-skip-permissions`, which the file must legitimately contain (line 34). The check cannot prove "only as the literal flag name".

## Deviations / risk register (analyzer slice)

- F5 [Medium]: plan Task 4 acceptance (plan line 75) uses `git diff --stat origin/integration -- src tests` printing nothing as the proof that no code changed. The branch tracks origin/integration, so any later fetch that moves integration makes this check fail without any local change.
- F6 [Medium]: Task 4 cites the merged pull request body (agent-written, source.md:69) as the evidence of an owner decision. The primary evidence is chat and is not in the repo; the task says so (plan line 70) but offers no second repo-visible record other than the closeout comment on issue 818 (2026-12-01T21:12:32Z, also agent-written).
- Risk: the plan writes a partial live-test record before the live test. Runbook section 8.5 (setup.md:266) says the record exists after the test passed and was committed. A partial file named exactly like the gate file could be read as the gate artifact. Mitigated by Task 1 (header says the test has not run) and by no code reading the file (repo grep: only docs name it).
- No regression candidates (docs-only plan).

## Structural (refactorer slice)

- S_scope 5 tasks, one new file; S_domains 1 (docs) plus a read-only check against src and tests (counts as 1); S_dev_density 4/27 = 0.1481 (no missing implementations).
- Task 3 mixes two unrelated outputs (context table and launch-code facts). Acceptable under the one-file constraint; not a defect.
- Stale neighbour: docs/designs/issue-watcher.md:775 says the live-test record "is written by the owner during FU-1", which section 14.1.2 contradicts. Outside this plan's scope (plan line 20 forbids touching other docs); report to the coordinator.

## Self-assessed state

Self-reported confidence is not used for routing; the calibrator re-grades this card blind.
