# Debate transcript (one round, two advocates; abbreviated, see audit.log)

Candidates: `candidate-findings.md` (M1 to M18). Prosecution advocate: reflect-reviewer on sonnet class (argues Blocking). Defense advocate: reflect-reviewer on opus class (argues downgrade). Each had to state the strongest version of the other side first and verify by Reading plan, spec and design lines. The text below is condensed by the orchestrator; positions and confidences are the advocates' own.

| Id | Prosecution (confidence) | Defense (confidence) | Orchestrator ruling and reason |
|---|---|---|---|
| M1 stale rule | BLOCKING Decision (0.45); falls to NOT REAL if "older" means receipts | MEDIUM (0.6): every ruling is a plan-writes input (REQ 512), freshness is judged by hashes and generation (plan 67, 100, 229); deadlock needs file-time comparison plus skipping identical writes, and the plan says neither | MEDIUM. Plan 280 copies the spec wording (source.md:9); a no-op rebuild does not raise the generation, so it is not a "last build". Residual defect: "older" is undefined. |
| M2 Task 24 acceptance | BLOCKING Decision (0.75) | BLOCKING Decision (0.7) | BLOCKING (Decision: acceptance check of Task 24). Plan 288 (depends on 6, 23), 294 (runs `ruling approve` and `brief`), 300 (Task 25 depends on 24 and builds both verbs, 302); an unregistered verb exits 2 (plan 104). Task 25's own acceptance (306) omits the unresolved-row refusal for `ruling approve`, so the case lives only in the unrunnable place. |
| M3 result file | BLOCKING Missing (0.5) | MEDIUM (0.5): the spec uses the same undefined term (source.md:12, 25); the coordinator's result file is defined outside the plan; confusing it with templates/build/result.md fails Task 26's nine-key test | MEDIUM. The plan is faithful to its source; the gap is real (no path, no writer, no check). |
| M4 plain `status` prints no block | BLOCKING Decision (0.55) | MEDIUM (0.55): plan 313 opens "Implement design section 12" and cites design 110; design 818 is in that section | MEDIUM. The plan never says plain `status` stays silent; it only fails to say it prints, and acceptance (316) tests only the final block. |
| M5 escalations producer | BLOCKING (0.55) | MEDIUM (0.65): outcome is always partial in I-1; the brief lists the stories; apply-plan rows are readable by `status` | MEDIUM. No named check rests on the lines; the plan states the requirement (257) but gives no producer. |
| M6 ledger continuation | MEDIUM (0.6) | MEDIUM (0.7) | MEDIUM |
| M7 blocker cases untested | BLOCKING (0.5) | MEDIUM (0.65): behaviour stated at 257, read side tested at 250, I-2 guard re-checks | MEDIUM. Behaviour is in the task; the design-required cases (design 884) are missing from acceptance (261). |
| M8 approve stale-review test | MEDIUM (0.55) | MEDIUM (0.6) | MEDIUM. E-ITER-LIVE-STALE belongs to `brief` only (REQ 982); the named but untested REVIEW-STALE on `ruling approve` (302 vs 306) stands. |
| M9 wave 9 hash record | MEDIUM (0.6) | NOTE (0.55): Task 4 records per-wave hashes (67), 302 says compare recorded hashes | NOTE |
| M10 ledger-row end checks | MEDIUM (0.6) | MEDIUM (0.6); the "accepted at the cap" part is not real (plan 293 tests it) | MEDIUM, limited to `ends_4()`/`ends_9()` ledger-row cases and the interim link-slice form (192, 195) |
| M11 link-dependencies.tsv | MEDIUM (0.6) | NOTE (0.7): REQ 503 says apply links writes it, Task 15 cites REQ 7.5 | NOTE |
| M12 restricted column | MEDIUM (0.5) | MEDIUM (0.65) | MEDIUM |
| M13 refresh record line | NOTE (0.45) | NOTE (0.65) | NOTE |
| M14 plan-facts as wave 5 input | MEDIUM (0.5) | MEDIUM (0.6) | MEDIUM |
| M15 strictest-member cases | MEDIUM (0.6) | MEDIUM leaning NOTE (0.6) | MEDIUM: design 891 refusal for `data-loss` and `missing-requirement` is untested (294, 306 test only `safety`) |
| M16 to M18 | not argued | not argued | NOTE (wording, labels, vacuous move test, one wrong plan line number in a reviewer card) |

Outcome: 1 Blocking (M2), 11 Medium (M1, M3, M4, M5, M6, M7, M8, M10, M12, M14, M15), Notes M9, M11, M13, M16, M17, M18.
