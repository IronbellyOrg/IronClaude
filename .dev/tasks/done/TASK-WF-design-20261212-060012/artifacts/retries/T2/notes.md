e982a1d32745e07809424255aa605be1b9395bf4
A2 r2-2 F3.1 minor scripts/release_prep.py:64,306 ac=T2.AC4 n,n,n,n _NOTES_PATH accepts a release-notes file of any version, so a change to another release's notes file is not reported as dirty; edge case, no AC test hits it.
A2 r2-2 F3.2 note scripts/release_prep.py:299-311 ac=T2.AC4 n,n,n,n staged .dev/tasks files count as tracked changes and refuse as dirty, as the brief's literal text says; the repo rule keeps .dev/tasks staged, so a prep branch with staged task files would refuse (design-level note for the orchestrator).
superseded A1 r1-1 F1.3 note scripts/release_prep.py:455 ac=T2.AC5 n,n,n,n the last line named three concrete commands (text now changed).
superseded A1 r1-1 F1.4 minor scripts/release_prep.py:301 ac=scope n,n,n,n only the new path of a rename was checked (fixed in the A2 fix pass).
