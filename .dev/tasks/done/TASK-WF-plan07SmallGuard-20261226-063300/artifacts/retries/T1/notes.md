678cf178668616820a29e8fcbf9a7c79056e4e2b
A1 r1-1 F1.1 note ./artifacts/run.sh:19 ac=scope n,n,n,n The run script also deletes every __pycache__ folder under src and tests, including ones that existed before the run; these are untracked compiled caches that Python rebuilds, so no data is lost.
