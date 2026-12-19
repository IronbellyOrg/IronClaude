bcc99f3ef7243be7ae71cf59d0d40aa5d353e56f
F1.1 medium (follow-up): src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py:484 the note "ruling no longer applies" is also set when the GitHub read failed (rule 3) or a handled ruling won (rule 1), where the decided ruling was never shown stale. Design is silent on those two cases.
F1.2 medium (follow-up): rollover.py:239-243 _marker_found uses a substring test on the marker line, so a marker for a task whose id is a prefix of the checked id would count as found and skip a needed comment. ClickUp ids are normally of equal length; no test covers it.
F1.3 note: rollover.py:290 a parent reads close at preview when its children are only closing in this run. Already recorded in deviations.md line 55; re-read at apply time is C-2.
F1.4 note: rollover.py:36 the constant ACTIONS is never read.
