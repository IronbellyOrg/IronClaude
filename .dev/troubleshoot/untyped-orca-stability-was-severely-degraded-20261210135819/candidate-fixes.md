# Candidate fixes (Wave 3 step 4)

| # | Fix | Proposed by | Verdict | Reason |
|---|---|---|---|---|
| F1 | Filter unknown-coverage rows to own/sibling projects (report.py + relay.py) | Tier 1 root-cause-analyst; endorsed by performance-engineer | outlier (refuted) | O15: the unknown rows are IronClaude-project transcripts; O16: all 76 fresh rows are the job's own relay sessions. The filter removes none of them. |
| F2 | Count only unknown rows active within the 6 h sweep window (report.py `_ask_coverage`) | system-architect | outlier (insufficient) | O16: 76 of 76 fresh unknown rows are relay sessions, so the gate still never closes; the card's own falsifier (a) fired. |
| F3 | Disable the ironclaude-ask-net automation (owner decision) until a working precheck fix ships through the Coder template | devops-architect | consensus-surviving (only viable fix) | Removes the 12 sessions/hour now; reversible with an Orca edit; needs the owner's go (WORKER-CONTRACT.md:155). |
| F4 | No new stability fix; the balloon change was the fix | performance-engineer | consensus with F3 on the stability part | O1, O4, O14: no kill, stall or unreachable event since the VM restart. |

Wave 4 decision: skipped. Only one viable fix (F3) survives the parent's direct observations O15/O16; F1 and F2 were decided by measurement, not debate (no split-pending cluster remains).

Parent-derived follow-up (not a card's proposal; needs a plan and the owner's decision because it changes the S14 coverage rule): exclude the ask-net job's own relay sessions from ask coverage (they are started by the automation, never run worker work, and their prompt record sits outside the 256 KiB tail), or read the head record of a cut transcript to recognise them. Without such a change any precheck fix keeps feeding itself.
