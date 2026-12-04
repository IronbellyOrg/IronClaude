# Revision 3 log

- old package: TASK-WF-remediationPropo-20261204-174622
- new package: TASK-WF-remediationPropo-20261204-175027
- old plan sha256: 6d8bdfcfd48cc367ef8a09fe0c06b91b3881cf3dab78d81e9d16557d92504ab9
- review report: .dev/reflect/pre-remediationPropo-20261204173357/review-4-order.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 1, "note": 0}

## Fix map

fixmap-v1
F6 applied - coordinator order 2026-12-04: Task 1 base = explicit --base, else the repository's own default branch from origin/HEAD, never a hard-coded name; unset origin/HEAD with no --base refuses with E-PLAN-CONTRACT naming --base. Task 3 gains cases B1 to B4 (default branch main or trunk, origin/HEAD unset, explicit base wins, unresolvable explicit base). Task 4 passes the claim's recorded base when the prompt carries one; Task 6 passes the base Wave 0 already resolved.
