# Scoring pass 2 (reverse order V4, V3, V2, V1)

## Summary

| Variant | Compl | Correct | Struct | Clarity | Risk | Invariant | Qual /30 | Floor (invariant >= 1) |
|---|---|---|---|---|---|---|---|---|
| V4 haiku-qa | 5 | 5 | 5 | 4 | 4 | 4 | 27 | pass |
| V3 sonnet-architect | 5 | 3 | 5 | 4 | 4 | 3 | 24 | pass |
| V2 haiku-analyzer | 5 | 5 | 5 | 5 | 4 | 4 | 28 | pass |
| V1 sonnet-scribe | 5 | 2 | 5 | 5 | 4 | 4 | 25 | pass |

Ranking: V2 (28) > V4 (27) > V1 (25) > V3 (24). Top: V2.

## CEV table (1 = MET, 0 = NOT MET; evidence in order V4 / V3 / V2 / V1)

| Criterion | V4 | V3 | V2 | V1 |
|---|---|---|---|---|
| Compl 1 R1-R11 | 1 sections 1-11 map to R | 1 sections 1-11 map to R | 1 sections 1-11 map to R | 1 sections 1-11 map to R |
| Compl 2 edge/failure | 1 "timed-out agent is failed stage" | 1 "second failure stops the run" | 1 "deleted comment ... named gap" | 1 "rewritten to OPEN ... downgraded" |
| Compl 3 dependencies | 1 "installed availability ... build-time check" | 1 review_ledger "UNVERIFIED ... fallback" | 1 "installed-only ... unverified, not required" | 1 "--owner-login"; ledger UNVERIFIED |
| Compl 4 success | 1 "script success and verifier PASS" | 1 "all cards passing" blind test | 1 "All seven questions ... one failed card FAIL" | 1 "blind reader passes and lint passes" |
| Compl 5 out of scope | 1 "authorizes no actual public write" | 1 "Decide never writes to GitHub" | 1 "adds no runtime implementation" | 1 "Not covered by this design" |
| Corr 1 no repo errors | 1 exemplar "not perfect literal schema fixture" | 0 exemplar must pass `pack` exit 0; user-level-first for agents | 1 evidence-validator pass-through noted correctly | 0 only ~/.claude paths (drops project copy); "ironbelly" login unverified |
| Corr 2 feasible | 1 tool-free sonnet blind reader | 1 haiku reader, script greps quotes | 1 eight contexts, five-card batches | 1 file-visibility isolation, haiku advocates |
| Corr 3 terminology | 1 labels and stages consistent | 1 labels consistent | 1 agent names consistent | 1 class/label used consistently |
| Corr 4 no contradictions | 1 none found | 1 none found | 1 sonnet/haiku counts match | 0 rebuttal picks rival from "judge's pre-score", judge comes after |
| Corr 5 supported | 1 estimates flagged "not measured" | 0 "4 to 6 times" vs 57 calls vs 5 | 1 estimates flagged not measurements | 0 stated 55 haiku/31 sonnet vs table about 65/26 |
| Struct 1 order | 1 definition of done to cost | 1 same | 1 same | 1 same |
| Struct 2 hierarchy | 1 numbered sections, tables | 1 | 1 | 1 |
| Struct 3 separation | 1 skill/agents/scripts split | 1 skill/agents/scripts table | 1 skill/agent/checker split | 1 split table |
| Struct 4 navigation | 1 numbered sections, failure table | 1 run folder, "section 3" refs | 1 numbered sections, controls table | 1 "see section 6" refs |
| Struct 5 spec conventions | 1 "shall" requirements, tests | 1 MUST, test plan | 1 "shall", tests, cost | 1 requirements plus fixtures |
| Clar 1 unambiguous | 1 "shall" with exact rules | 1 exact checks | 1 exact pass rules | 1 exact pass rules |
| Clar 2 concrete | 1 seven numbered assertions | 1 named files and scripts | 1 decisions.json, forty-claim example | 1 named scripts, fixtures |
| Clar 3 one-sentence sections | 1 | 1 | 1 | 1 |
| Clar 4 terms defined | 0 "ninth and seventeenth questions" unexplained | 0 Q9/Q11/Q17/Q18 undefined | 1 Q9, Q17 explained inline | 1 "Plain terms used below" |
| Clar 5 actionable | 1 build-time check, regression suite | 1 owner shows legend map first | 1 cheapest control, unbuilt note | 1 manual replay gate |
| Risk 1 three risks with prob and impact | 0 no probabilities | 0 no probabilities | 0 no probabilities | 0 no probabilities |
| Risk 2 mitigation | 1 failure-control table | 1 failure-control table | 1 root-cause table | 1 failure-control table |
| Risk 3 failure and recovery | 1 "two repair cycles ... blocked" | 1 one rewrite then stop | 1 "two correction cycles" | 1 two rewrites then "not ready" |
| Risk 4 external deps | 1 remote write race disclosed | 1 gh read-only, ledger fallback | 1 "inaccessible branch becomes gap" | 1 live GitHub replay |
| Risk 5 monitoring | 1 digest invalidation, actual run record | 1 blob id cache, Run facts | 1 100% claim disposition check | 1 quote re-fetch, searched-sources rule |
| Inv 1 boundaries 0/1/40 | 0 empty input only | 0 none | 0 forty only | 0 none |
| Inv 2 state, resume, re-entry | 1 "reuse ... input digests match" | 0 no resume or re-entry | 1 "ambiguous answer prompts clarification" | 1 what-if rerun by stage alone |
| Inv 3 guard gaps | 1 "missing legend does not permit guessing" | 1 invented legend line rejected | 1 unreadable record named gap | 1 second owner and unknown word noted |
| Inv 4 count divergence | 1 duplicate ids become aliases | 1 reader option count equals card | 1 omit one of forty rows test | 1 option count must match |
| Inv 5 interaction | 1 combined conditions tested together | 1 blocked-by vs AGENT-DEFAULT; FAILED re-judges pick | 1 combined dashboard scenarios | 1 downgrade DECIDED goes to debate |

Notes: every variant lacks probability-rated risks and 0/1/40 boundaries. Corr 1 judgments rest on the known repo facts supplied in the brief; V3 test 1 treats the exemplar as schema-conformant and V3/V1 ignore the project-first agent lookup.

