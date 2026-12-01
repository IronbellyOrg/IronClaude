# Re-measurement output (2026-12-01)

```text
PART 1: open issues 147
 shapes {'free-form': 7, 'Expected-behavior': 10, 'AC-heading': 56, 'AC-heading(no checkbox)': 2, 'Done-when': 72}
 Done-when / AC content kinds {('AC', 'checkbox'): 56, ('DW', 'prose'): 17, ('DW', 'bullets'): 40, ('DW', 'checkbox'): 15}
 issues with both headings 0
 by type {('other', 'free-form'): 7, ('bug', 'Expected-behavior'): 10, ('other', 'AC-heading'): 56, ('other', 'AC-heading(no checkbox)'): 2, ('other', 'Done-when'): 61, ('bug', 'Done-when'): 11}
PART 2: tier_decision.yaml files 7541 | in a pre layout 5118 | distinct by content 193
  ('issue-derived', 'parsed-sparse') 5
  ('issue-derived', 'tier2') 5
  ('issue-derived', 'total') 5
  ('no-source', 'parsed-sparse') 144
  ('no-source', 'tier2') 168
  ('no-source', 'total') 180
  ('workflow-other', 'parsed-sparse') 8
  ('workflow-other', 'tier2') 8
  ('workflow-other', 'total') 8
  Tier 2 runs by recorded fired_rule_number (as written by the run, not recomputed): {'None': 42, '0': 14, '5': 16, '4': 80, 'null_override': 1, 'override-depth-deep': 1, '6': 23, '8': 4}
  ALL: sparse 157 tier2 181
```

Script: remeasure.py in this folder. Inputs: gh issue list output (open issues at the time of the run) and a find over /home/coder/workspaces. History: the first pass found only 38 distinct pre runs because it matched two folder layouts; variant 1 of the brainstorm pointed out a third layout (.dev/reflect/pre-<task>-<ts>/) and a moved-package lookup was added. A later pass added the Expected Behavior heading (9 bugs were first counted as free-form). The fired_rule_number line is as recorded by each run; the invariant probe and variant 2 showed that a recorded number can be wrong (the issue 926 run recorded 5 where row 4 was the first match), so read it as indicative.
