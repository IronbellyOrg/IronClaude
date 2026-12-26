f6791b65da2bd848b050f1b28101febab6194be9
A1 r1-1 F1.2 minor .dev/eval-workspaces/exp-finding-followups/collect.py:60 ac=scope n,n,n,n wall_seconds raises ValueError on Python 3.10 for the record's own time form (run here with Python 3.10 on "2026-12-26T13:11:31.699Z"), while pyproject.toml:16 allows 3.10. The test run of this task used 3.11 and passes.
