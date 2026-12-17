# Candidate fixes (run 3, issue 468)

Calibrated confidence per card (independent grading, not the agents' self-reports): Tier 1 root-cause-analyst 0.58; Tier 2 root-cause-analyst 0.58; Tier 2 quality-engineer 0.30; Tier 2 system-architect 0.30.

| # | Fix | Proposed by | Verdict | Note |
|---|---|---|---|---|
| F1 | One named routine-check exemption in the output style (heartbeat-only batch, no decision, explicit coordinator assignment) written as a silent turn or as a new subsection beside the sweep exception, plus one contract bullet defining a heartbeat-only batch (run-notes line per message ID, ack, re-arm), with test pin changes | Tier 1 root-cause-analyst, Tier 2 quality-engineer, Tier 2 system-architect | consensus on the shape; **consensus on an unobserved variable** (assertion A5): no card observed a heartbeat-only wake of the model printing a table | Tier 2 root-cause-analyst proposes the same fix but gates it on the M1 probe |
| F2 | Contract-only (no style change) | Tier 2 system-architect (rejected) | rejected | pragmatic.md:22 and :25 bind every reply, so a contract bullet alone conflicts with the style |
| F3 | Orca-side coalescing or longer heartbeat interval | Tier 2 system-architect (out of scope) | out of scope | outside this repo; interval also moves Deadline W |
| F4 | Decision ledger as a separate feature | Tier 2 system-architect | separate feature | src/superclaude/cli/observe/questions.py never closes anything; issues 716-718 |
| F5 | Re-arm bullet for pointer prompts (run 2's conditional fix) | Tier 1 and run 2 | not the owner's target | removes prompts (16 to 0) but did not remove printed tables (0.55 to 0.49 per minute) |

split-pending: none. Wave 4 (adversarial debate) not invoked: one fix mechanism, no competing fixes for the same diagnosis; the unobserved variable is carried as a pending measurement (tasklist M1 clean count, M3 on the real wake path), not debated.
