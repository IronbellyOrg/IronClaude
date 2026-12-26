11e77e07fd56d9a92001dabe78538cee56352ad2
A1 r1-1 F1.1 minor .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:216 ac=T3.AC3 n,n,n,n the damaged-archive test checks that save raises an error naming the file but not that the file is gone; the code does remove it (cases.py:156). first=A1 origin=new
A1 r1-1 F1.2 minor .dev/eval-workspaces/exp-subtract-first/cases.py:165 ac=scope n,n,n,n export never checks that dest is new; given an existing repository it would keep its remotes and run a hard reset there. No test or caller in this diff passes such a path. first=A1 origin=new
