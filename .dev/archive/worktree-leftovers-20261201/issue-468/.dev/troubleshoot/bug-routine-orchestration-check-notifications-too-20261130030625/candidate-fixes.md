# Candidate fixes (Wave 3 index)

Cards: tier2-root-cause-analyst-hypothesis.md (calibrated 0.30), tier2-quality-engineer-hypothesis.md (0.50), tier2-system-architect-hypothesis.md (0.30). Tier 1 card tier1-hypothesis.md (0.30). All four calibrations: ESCALATE, low_confidence.

| # | Fix | Supporting agents | Verdict |
|---|---|---|---|
| F1 | WORKER-CONTRACT.md: heartbeat-only batch rule (type-based test, still update heartbeat record, one run-notes line per message ID, ack, re-arm the all-nine wait, no sweep, no printed output; a heartbeat-only delivery is not an empty wait) plus "keep the all-nine wait armed, no narrower wait"; pin the new wording in tests/skills/test_worker_contract.py; retire or repair .dev/codegraph-migration/orchestration/wait-actionable.sh | Tier 1, root-cause-analyst, quality-engineer, system-architect (all four propose the same edit set, with different extras) | consensus |
| F2 | pragmatic.md: add a coordinator exemption to the DONE / NEXT rule for routine batches | system-architect only | outlier (conflicts with pragmatic.md:25, "There is no general exemption for coordinators"; needs the person's decision) |
| F3 | Orca-side or settings-side: raise `orchestrationHeartbeatIntervalMinutes` (ceiling about 7 by the architect's arithmetic) or coalesce live heartbeats in Orca | system-architect, root-cause-analyst (as a risk note) | outlier (outside this repo) |
| F4 | Decision ledger (outstanding user decisions only) | system-architect, root-cause-analyst | separate feature (issues 716-718 line of work); not a fix for this symptom |

split-pending: none. The three Tier 2 cards do not assert different mechanisms for the same file:line: the root-cause card separates the pointer text (cause H-a) from the per-heartbeat wake (H-b), and the other two cards hedge H-b only as "if I'm wrong". The shared mechanism is unobserved in a controlled way, so its discriminator rows M1 and M2 stay in diagnosability-tasklist.md. Wave 4 (adversarial debate) skipped: consensus on F1, F2 to F4 are scope questions, not competing fixes for the same diagnosis.
