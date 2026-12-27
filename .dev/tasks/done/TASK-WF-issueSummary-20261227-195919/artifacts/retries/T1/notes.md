# T1 review notes and family probe
F1.3 sev=minor at=tests/conftest.py:194 ac=scope chk=n,n,n,n: the comment's count and line numbers of bare ReflexionPattern() calls are stale; the comment is corrected in task 2, which already edits it.
F2.1 sev=minor at=src/superclaude/pm_agent/reflexion.py:210 ac=scope chk=n,n,n,n: a JSON line that is a list or string now raises in the lookup; compare signatures before reading the row (done during task 2).
F2.2 sev=minor at=docs/memory/token_efficiency_validation.md:106 ac=scope chk=n,n,n,n: a sixth document still says the first stored row is returned (corrected during task 2).

Family probe for F1.1 and F1.2 (sentences describing the lookup), grep over the five documents: docs/user-guide/memory-system.md:3, docs/memory/README.md:7, docs/reference/pm-agent-autonomous-reflection.md:342 were stale; every other hit already says the row has a solution or is about something else.
