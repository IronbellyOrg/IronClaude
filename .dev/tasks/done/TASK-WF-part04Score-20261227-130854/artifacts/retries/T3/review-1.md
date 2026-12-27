e8302522763e9bcba5bada7b45f9ca2c61e8a14c 0a0c4e8a2198ad6eb730b16f5e17788653243079
| T3.AC1 | met | T:247-312, T:314-387, T:396-404; R:160-161 |
| T3.AC2 | met | T:328-335; R:256-258, R:264-265 |
| T3.AC3 | met | R:174-176, R:25-31; T:389-404 |
| T3.AC4 | met | T:407-417; R:27-29, R:170, R:195, R:208 |
| T3.AC5 | met | R:186-191; T:365-370 |
| T3.AC6 | met | A/t3-red.md:2-4; A/t3-green.md:2-8 |

F1.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/result.py:180 anchor="No count is computed in two places." chk=n,n,n,y family=duplicate-count fix=compute the number of planted scored cases once in `render` and pass it to both `_warnings` and `_rule` covers="No count is computed in two places." first=A1 origin=new: the number of planted scored cases is worked out twice with the same expression.
F1.2 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/result.py:15 anchor=.dev/eval-workspaces/exp-find-then-disprove/SPEC.md:56 chk=n,n,n,n family=limits-wording fix=add one limit line first=A1 origin=new: the limits do not name the narrowed judgment "this line is shown in the diff".
