Implementer claims (attempt 3, brief 3):
- Reapplied the earlier diff; added `git restore --staged -- .dev` before any removal step (AC3), observed first as probe case C21.
- Staged variant of the other-commit removal test fails without the fix.
- t2-result.md quotes git behaviours case by case, picked by hand (AC8). The pick missed C06, and C21 was reworded.
