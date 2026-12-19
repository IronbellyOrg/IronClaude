# Handoff 1: /sc:troubleshoot

Command: /sc:troubleshoot "issue 517 @.dev/issues/517/issue-summary.md" --unattended --report-dir .dev/issues/517/worker-debug
Task ID: task_780b88b78131  Dispatch ID: ctx_6af0c7a181c7
worker_status: partial (Tier 1 stop, confidence 0.92; Wave 1.5/1.6/1.7 done inline; live wording not re-observed)
Deliverables: .dev/issues/517/worker-debug/REPORT.md, return-contract.yaml
Decision: root cause is the missing request-local skip in _forward_tier (proxy:956-962); recommended fix mirrors #738 image skip, no cooldown. Skip vs effort rewrite left to the owner.
Applied coordinator message IDs: none received.
Next Command: line: none (send worker_done).
