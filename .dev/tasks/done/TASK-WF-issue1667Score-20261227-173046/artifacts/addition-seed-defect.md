# Addition to the approved plan (coordinator, 2026-12-27, sent while building)

"fix the other medium too, a hand-started run with the seed-defect option must never fill a scored cell (mark it in the run records and have score.py leave it out), with a failing-first test. Stay within the 520 cap."

Done as: run.py writes `seeded` into started.json and run.json (Task 2), judge.py copies it into the record, score.py and schedule.py treat a seeded record as not counting. The plan text and its hash are unchanged.
