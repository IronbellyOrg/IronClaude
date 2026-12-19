<!-- Merged by /sc:adversarial on 2026-12-03. Base: variant-1-original.md (user flags). Incorporated: variant-2-original.md (issue-worker-t1 flags). Plan: adversarial/refactor-plan.md, changes 1 to 4. -->
# Flags decision

<!-- Source: Base (original), Decided by line updated for the merge -->
- Decided by: user (taken as given), merged with issue-worker-t1's evidence by /sc:adversarial
- Depth: deep

<!-- Source: Variant 2, analysis note, merged per Change #1 -->
Analysis note from the independent worker (issue-worker-t1): /sc:analyze pass done with Glob/Grep/Read (codegraph not used). src/superclaude/hooks/ holds only hooks.json, README.md and a stub __init__.py; sc-troubleshoot-protocol has SKILL.md plus 17 refs, and SKILL.md and its refs repeat "non-negotiable" and the calibrator and validator agent names (21 hits in 6 files). I did not open remediate.py or WORKER-CONTRACT.md, so my choices rest on the description, the scout and these checks.

<!-- Source: Base (original) values and layout; Type reason replaced per Change #2; Complexity reason replaced per Change #3 -->
| Field | Value | Reason |
|---|---|---|
| Mode | bug | The user's flag: agents skip mandatory steps and nothing stops them, a defect in how protocols are enforced. |
| Type | core | The user's flag. The guardrail spans hooks, skills and the worker contract, the item 5 fallback has no hook, and the area decides nothing else (`refs/labels.md` line 26). |
| Issue type | Bug | derived from the mode and the area by the rule in `refs/labels.md` |
| Complexity | Complex | Follows depth (deep = Complex), and an independent sizing check agrees: five deliverables across hooks, skills, the worker contract, Jev and a security study. |

<!-- Source: Variant 2 (C-001, C-002) recorded as disagreement, appended per Change #4 -->
Disagreement for the pushback comment: the independent choice was mode feature and area hook, because the deliverable is a design with no code change and hooks are the preferred shape. The user's flags are kept per create.md line 38.
