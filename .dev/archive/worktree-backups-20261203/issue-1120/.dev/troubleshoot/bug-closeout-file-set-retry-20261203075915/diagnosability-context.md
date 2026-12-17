# Diagnosability Context Card (issue 1120)

failing_component: src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh (same_sets and its retry, lines 150-199) and settle.sh reopen_guard (376-392)
diagnosability_verdict: sufficient
issue_complexity: non-trivial (two defects, one subsystem)
discriminator-required: no (producers.md has one surviving row, the datum is present in the captured output of the failing run, producer-count is known)
hard_stop: false

Audit line: branches A (log-call inspection) and B (log-config inspection) were NOT dispatched. Reason: the failing behaviour is a deterministic set comparison reproduced directly in the same shell (tier1-observation.md), so no log-based observation is needed. This is a skipped step, recorded in Grounding Gaps; 3-W's coverage: when yes (run captured), where yes (branch-landed.sh:171), why partial (the same-second reopen was read from source and not run live).
