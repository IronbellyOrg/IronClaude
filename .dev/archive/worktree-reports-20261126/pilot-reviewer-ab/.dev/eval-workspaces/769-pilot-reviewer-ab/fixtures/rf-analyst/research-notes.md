# Research notes: job retry behaviour

Topic: how failed jobs are retried and where jobs wait before running.
Scope tier: Standard (file-level coverage).

## EXISTING_FILES (key files; each must be covered by at least one research file)
- repo/jobs/runner.py
- repo/jobs/retry.py
- repo/jobs/queue.py

## Rules for research files
- Every finding cites file:line.
- A claim taken from documentation carries one tag: [CODE-VERIFIED], [CODE-CONTRADICTED] or [UNVERIFIED].
- Research files may add a section labelled ADJACENT for any other file they touch.
