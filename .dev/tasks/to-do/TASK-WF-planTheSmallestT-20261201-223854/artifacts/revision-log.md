# Revision 1 log

- old package: TASK-WF-planTheSmallestT-20261201-205751
- new package: TASK-WF-planTheSmallestT-20261201-223854
- old plan sha256: 4c8b6fcb8db35618a3eb66cacc1142fd71d7624d903a6164f739c9a54313b5fd
- review report: .dev/issues/555/fresh-plan-20261201-2056/nested/reflect-1/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 1, "medium": 2, "note": 4}

## Fix map

# Plan revision record

## Scope and boundary
Restricted workflow-reviser edited only the private candidate for B-1, B-2 and M-1. Original plan hash 4c8b6fcb8db35618a3eb66cacc1142fd71d7624d903a6164f739c9a54313b5fd, review hash 479552c622aefed1df39bf31235e34509aad9062784f3e12718c722e849c497f and checkout digest 6b3ab0a682db638810621d01e783778af0f8b215338e1215af8cd84bac28c1be were identical before and after. Schema-min on private copy passed, two tasks. Native final delivery was missing; the completed reviser result was recovered from its recorded output. No product tests ran.

## Byte accounting
Private copy before: 10824 UTF-8 bytes. After: 11775 bytes. Net +951 bytes. Reviser returned approximate counts; parent measured exact changed-line replacement bytes using stdlib difflib (counts include unchanged text inside replaced lines): B-1 added 816/deleted 643; B-2 added 2635/deleted 2382; M-1 added 1715/deleted 1190. Three earlier accounting attempts failed on transcript content shape/repeated attempt records; no files were modified by those checks. The final line-diff measurement succeeded. These are measured line-replacement totals, not a claim of minimal substring counts.

## Fix map
```fixmap-v1
{"id":"B-1","action":"applied","reason":"Replaced the product-mutation-style negative control with a test-owned missing-artifact assertion-sensitivity control that never touches product code."}
{"id":"B-2","action":"applied","reason":"Expectations now use distinct worker indices and the shared first-model stub identity, with the fixture model list compared only against spec echoes."}
{"id":"M-1","action":"applied","reason":"Named a test-private TMUX_TMPDIR server routed through launch, wait, has-session, kill and finally, plus a variable-name allowlist acceptance check, labelled planned and not runtime verified."}
```
