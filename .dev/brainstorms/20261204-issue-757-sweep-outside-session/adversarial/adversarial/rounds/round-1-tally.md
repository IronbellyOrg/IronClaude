# Round 1 tally (orchestrator, per-point agreement)

Rule used: unanimous = the three advocates pick the same base approach; majority = at least 2 of 3 pick the same base approach; split = no majority. HYBRID rows count as the approach they build on. Advocate picks are in `round-1-advocate-A.md`, `-B.md`, `-C.md`, section 6 and 7. "Dissent" names the advocate who disagrees and why; those points go to Round 2.

| Point | Level | A-adv | B-adv | C-adv | Result | Winner basis | Dissent / residual |
|---|---|---|---|---|---|---|---|
| S-001 | L2 | B | B | B+C labels | unanimous | B evidence table | none |
| S-002 | L2 | A package + seam | B module in check() | C command boundary, no plugin framework | majority | separate `coord-watch` command and package; no generic plugin framework yet | B dissents (module in `check()`) |
| S-003 | L2 | A+B | A+B | A | unanimous | A's exact text, B's edit set, rewrite the WC-16 trigger sentence, test only replaced sentences | none (A conceded the identical-text test fails as written) |
| S-004 | L1 | hybrid | hybrid | hybrid | unanimous | B + C + A sections combined | none |
| C-001 | L2 | A cron | B precheck primary | C cron | majority | system cron `coord-watch` primary | B dissents; LC1 gate for precheck sender |
| C-002 | L3 | A latest.json input | B in-memory | B+C in-memory | majority | in-memory payload input, own baseline file with C's recovery rules | A dissents (fresh `latest.json`) |
| C-003 | L3 | `--from` | `--from` | `--from` | unanimous | recorded coordinator handle, receiver checks payload, never sender | none |
| C-004 | L2 | B phases | B phases | B phases | unanimous | three phases in one issue, reserved change kinds | none |
| C-005 | L2 | 5/15/3-45 | 5/15/3-45 | approved waits, tested health | majority | 5-min tick, 3 and 45 min waits, 15-min health pending a 5-minute T3 re-run | C wants owner approvals kept unless confirmed replaced |
| C-006 | L2 | ask-net sweep via latest.json | ask-net payload in-process | new shared collector, no publish | majority on principle | one producer: no second sweep | mechanism split; C wants collection/publication split (see X-004) |
| C-007 | L3 | hybrid | hybrid | hybrid | unanimous | B's sized budget fact, three outcomes, carry-forward, new ids wake | none |
| C-008 | L3 | hybrid | A | hybrid | unanimous | positives at once; class change and disappearance after 2 complete scans | none |
| C-009 | L3 | `[SWEEP-CHANGE]` | `[SWEEP-CHANGE]` | `[COORD-WATCH]` | majority | `[SWEEP-CHANGE]` first-line marker | C dissents; id format open |
| C-010 | L3 | coalesce + persist pending | no queue, combined event | immutable ordered queue | majority | coalesce into one combined event, persist before send | C dissents: coalescing can overlap after an uncertain send |
| C-011 | L3 | untouched | asks-only | own codes for cron command | unanimous | ask precheck exit code unchanged; cron command has its own codes | none |
| C-012 | L2 | hybrid | hybrid | C | majority | status on start/wake/timeout plus independent alarm as owner-gated item | channel for alarm UNVERIFIED |
| C-013 | L3 | B | B | B + no duplicate publish | unanimous | pass after wake; on timeout only while a worker runs or the net is lapsed | none |
| C-014 | L3 | C | C+A | C | unanimous | C's recovery rules plus every current decision wakes once after reset | none |
| C-015 | L2 | B | B | B | unanimous | "does NOT save" paragraph, cold-cache claim marked UNVERIFIED | none |
| X-001 | L2 | A cron | hybrid precheck | C cron | majority | cron primary | same as C-001 |
| X-002 | L2 | keep | extend | retire after gates | majority | ask net is kept; not retired in this spec | C dissents |
| X-003 | L2 | 5/15 | 5/15 | keep approvals unless confirmed | majority | proposals 5/15 need the owner's confirmation in chat | C wants recorded approvals preserved by default |
| X-004 | L3 | B reading | B reading | literal no report | majority | goal read as "no new coordinator-facing output" | C dissents: brief says "no new report file"; needs owner confirmation |
| X-005 | L3 | coalesce | combine | immutable | majority | coalesce | same as C-010 |
| X-006 | L3 | B | B | hybrid | unanimous | B's timeout rule | none |
| X-007 | L3 | B | B | B | unanimous (code-verified) | budget already sized from the worker count | none |
| X-008 | L3 | A | B | B | majority | side-effect send possible with time and exception guards; moot if cron is primary | A dissents |
| A-001 | L3 | QUALIFY | QUALIFY | QUALIFY | unanimous | savings claimed for idle hours only; measure wakes per hour busy and idle | none |
| A-002 | L3 | QUALIFY | QUALIFY | REJECT | majority | QUALIFY: new rows and decisions primary, class change secondary, id-churn fixtures | C: reject; fixtures required either way |
| A-003 | L3 | QUALIFY | QUALIFY | QUALIFY | unanimous | persistence is a release gate with a restart test | none |
| A-004 | L3 | QUALIFY | REJECT (one caller) | QUALIFY | majority | pin scope, Run, window, profile; mismatch = degraded, never a change | B: baseline only from own caller |

Counts: unanimous 16 of 31 (52%); majority-or-better 31 of 31 (100%). The skill's convergence metric counts majority as agreed, so the computed convergence after Round 1 is 1.00 against the 0.75 threshold. The strict figure is reported beside it in the transcript.

Taxonomy coverage after Round 1: L1 (S-004) covered, L2 covered, L3 covered. No forced round.

Round 2 focus (contested clusters, each with a dissent): K1 scheduler and fate of the ask net (C-001, X-001, X-002, X-008); K2 pending event semantics (C-010, X-005); K3 quiet-tick report versus the ask coverage check (X-004, C-006); K4 input source (C-002, S-002); K5 cadence approvals (C-005, X-003); K6 wake marker and id (C-009); K7 contract text consistency (S-003).
