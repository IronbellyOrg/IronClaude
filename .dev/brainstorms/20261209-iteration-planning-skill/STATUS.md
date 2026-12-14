# STATUS: iteration-planning-skill design (one line per phase; updated after every phase)

Resumed 2026-12-10 14:50 UTC (8:50 AM Central) after the Coder restart. Design only: nothing built, committed, pushed or written to GitHub.

| Phase | State | Evidence |
|---|---|---|
| 1 Read sources, procedure-review.md | DONE (before restart) | procedure-review.md 72 KB, digests A-H |
| 2a Seed brief, codebase context | DONE (before restart) | seed-brief.md, enrichment/codebase-context.md |
| 2b Adversarial variants | DONE 2026-12-10 15:10 UTC. variant-3 (haiku backend) was whole (347 lines). variant-1 (opus architect) was cut off after section 3 and variant-2 (sonnet analyzer) after section 7: both completed in place from their placeholders, sections 1 to 13 each, no placeholder line left | nested/adversarial-1/adversarial/variant-{1,2,3}-*.md (126 KB, 123 KB, 53 KB) |
| 2c Adversarial step 1 diff analysis | DONE 15:25 UTC: 159 differences (S 12, C 97, X 23, U 22, A 15 of which 5 promoted); 137 debate points | adversarial/diff-analysis.md (83 KB) |
| 2d Adversarial steps 2 to 5 debate, scoring, refactor plan, merge | DONE 11:50 Central, 10 Dec. Debate 2 rounds (94.2 then 100 percent), invariant probe 38 findings, scoring A 0.933 B 0.898 C 0.863 (base A), refactor plan 82 changes all applied by 3 merge workers, independent re-scan found 3 blocking and 13 medium (all fixed), script validation PASS. Both adversarial return-contract.yaml files written (success) | adversarial/merged-output.md, merge-log.md, merge/ |
| 2e merged-requirements.md + brainstorm return-contract.yaml | DONE 11:52 Central (1,142 lines, 213 KB) | merged-requirements.md, return-contract.yaml |
| 3 design-spec.md | DONE 12:30 Central, 10 Dec. 789 lines, 108 KB, 19 sections; name-set check against the merged requirements PASS (design-checks/check_design_vs_requirements.py: waves, 31 verbs, templates, 14 gates, 35 codes, 29 config fields, pointers). Decisions D1 to D21; three departures from the requirements (approval channels follow WC-3, blocked-by writes default off, three build increments) | design-spec.md, design-parts/, design-checks/ |
| 4 Independent review (max 2 fix cycles) | DONE 12:45 Central: round 1 FAIL (2 blocking), fix 1, round 2 FAIL (1 blocking), fix 2, round 3 FAIL (1 blocking: B3-1, no check before a worker starts that the guard hook can run). Cap reached: no fourth review, nothing changed after round 3 except one review-state line at the top of design-spec.md. Open finding goes to the person | review/review-1.md, review-2.md, review-3.md, fix-log-1.md, fix-log-2.md |
| 5 result.md | DONE 12:50 Central: skill in plain English, decisions, open questions with recommendations, review verdict FAIL with the open finding and my recommendation | result.md |

## Revision 2 (Clay's decisions, brief `iteration-planning-skill-revision-2.md`, started 2026-12-10 13:05 Central)

| Phase | State | Evidence |
|---|---|---|
| R2-1 Release pieces from the code (D-B) | DONE 13:30 Central: three research agents, 120 KB of cited evidence | release-pieces-parts/ |
| R2-2 release-pieces.md assembled | DONE 13:40 Central (23 rows; seven pieces written for a watcher story: board add, Iteration, assignee, trigger label, Pipeline, Status, Approved; Priority, milestone and the rest stay out with evidence). Design section column being filled by R2-4 | release-pieces.md |
| R2-3 Worker writes a file; B3-1 five fixes; safest shape (D-A) | DONE 13:20 Central: driver creates each stub, worker fills it with Edit under a guard (not Write); preflight, hashes, onFailure block, return-text option removed | review-r2/fix-log-r2-A.md |
| R2-4 Design, requirements note, check script updated (D-B, D-C) | DONE 14:00 Central: design 1,046 lines; ten write kinds in a fixed order, Approved last by the approver's own account; new subsections 7.1 (Pipeline level rule), 11.1 (release pieces in order, ready-check), 11.2 (why this skill may write Approved); code E-ITER-WATCH-NOT-READY (36 codes); decisions DV6 to DV8; Q17 to Q20; check script PASS; release-pieces.md complete | review-r2/fix-log-r2-B.md |
| R2-5 Fresh review | DONE 2:10 PM Central: first review FAIL (1 blocking R2-1), fixed once with 5 mediums and notes, final review PASS (0 blocking, 4 medium, 6 notes); B3-1 closed; all 24 release rows covered | review-r2/review-r2-1.md, review-r2-2.md, fix-log-r2-fix.md |
| R2-6 result-r2.md | DONE 2:15 PM Central | result-r2.md |

## Revision 3 (Clay: epics are theme groups, never a person; brief `iteration-planning-skill-revision-3.md`, started 2026-12-10 3:45 PM Central)

| Phase | State | Evidence |
|---|---|---|
| R3-1 Worked example (5 features, 12 tasks, 19 themes, 129 stories, 17 ClickUp items) derived from published Iteration 4 files | DONE | r3-example.md, design-checks/derive_r3_example.py; matches the 3c table exactly (Ryan 4 tasks 45 stories, Clay 5 and 60, William 3 and 24) |
| R3-2 Design and name check changed (feature = theme group, task = person x feature, theme = fine category, owner file; brief 3d amends 3c amends 3b amends 3: GitHub text stays full, ClickUp items short, push is an open question only) | DONE | review-r3/revise-brief-3c.md, revise-brief-3d.md, log review-r3/revise-log.md |
| R3-3 One fresh review (one fix cycle, then one more review) | DONE | review 1 FAIL (R3-1), fixed (review-r3/fix-log-r3-1.md); review 2 PASS 0 blocking (review-r3/review-r3-2.md) |
| R3-4 result-r3.md | DONE | result-r3.md written 4:25 PM Central |
