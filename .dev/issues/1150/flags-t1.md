# Flags decision

- Decided by: issue-worker-t1
- Depth: deep

Analysis note: /sc:analyze pass done with Glob/Grep/Read (codegraph not used). src/superclaude/hooks/ holds only hooks.json, README.md and a stub __init__.py; sc-troubleshoot-protocol has SKILL.md plus 17 refs, and SKILL.md and its refs repeat "non-negotiable" and the calibrator and validator agent names (21 hits in 6 files). I did not open remediate.py or WORKER-CONTRACT.md, so my choices rest on the description, the scout and these checks.

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Nothing is broken in existing code: the issue asks for a new guardrail design and a feasibility study, and the "bug" section describes a missing mechanism, not a defect to fix. |
| Type | hook | The preferred deliverable is Claude Code hooks (tool call, final-artifact write, stop) that call a shared core, and the repo's existing precedents (launch-level guard, freshness hook, orca worktree-create block) are hooks. |
| Issue type | Feature | Mode is feature and the area is not tests, so refs/labels.md gives Feature. |
| Complexity | Complex | Depth is deep: the work spans hooks, skills, the worker contract and a Jev evaluation, with a bypass analysis and a security study. |
