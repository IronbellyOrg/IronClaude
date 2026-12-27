a4953a948db31cd28b5d04982f83eb11e5483f94
Attempt 2: added a value read-back test, turned a request timeout into a failed read, and saved a failing run by copying the pre-task collect.py to a temporary folder. The temporary folder was not on the import path, so the run failed on the import of collect and showed nothing about the new checks.
Not done: a failing run that imports the pre-task code (set PYTHONPATH to the temporary folder).
