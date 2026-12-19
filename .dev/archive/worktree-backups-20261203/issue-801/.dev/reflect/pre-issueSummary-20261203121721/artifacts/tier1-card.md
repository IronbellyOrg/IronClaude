# Tier 1 card (UC-1, orchestrator, grounded)

mode: pre | spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-121700/source.md | tasklist: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-121700/TASK-WF-issueSummary-20261203-121700.md
codegraph: index_state=fresh (pending-resolution warning), checked_at 2026-12-03T12:17Z; contract is Markdown, so Grep and Read floor used (no degraded token).

## Step 1B.0 requirement extraction
Pass 1 (labeled IDs): 0 parsed IDs (the spec labels nothing with T-NNN or SPEC-NNN).
Pass 2 (inferred, quote-pinned, citations into source.md):
- INF-001 source.md:12 "The coordinator must escalate before accepting a worker change that deletes a skill or agent file the issue does not name" -> Task 1
- INF-002 source.md:12 "escalate a worker's question only after checking the issue text, code, docs and a web search in that order" -> Task 2
- INF-003 source.md:12 "Write the question rule together with WC-18 without weakening its read-only peer or human-approval limits" -> Task 3
- INF-004 source.md:12 "No delete boundary, refuse list, transcript cap, row-number table or live fixture build belongs here" -> Constraints, Task 1 and Task 2 criteria
- INF-005 source.md:19 "Existing WC-18 phrase/mutation and section-boundary checks must keep passing after wording changes" -> Task 3 and Task 5 criteria

coverage_pct (parsed) = null; coverage_pct_union = 5/5 = 1.00; unmapped_requirements_union = []
Step 1B.2b: inferred_count 5 > parsed_count 0 -> coverage_degraded: parsed-sparse -> T1 stop forbidden, route to Tier 2.

## Grounded observations
- WC-21 is unused in the repo (Grep): the new number is free. WC-18 section ends at the "Answering side" paragraph, directly before "### Issue pipeline duties" (WORKER-CONTRACT.md lines 361-388, Read this run).
- tests/skills/test_worker_contract.py line 1648 scans the WC-18 section (to "### Issue pipeline duties") for the word "may": the plan's WC-21 placement falls inside that scan and Constraint 4 respects it.
- test_scope_rule_sits_directly_before_wc18 (line 1684) holds WC-19 directly before WC-18: the plan places WC-21 after WC-18, so this stays true.
- WRITE_VERB_RE (line 2731) classifies literal `git merge` and `gh pr` strings in command and agent text; plan text avoids them.
- Candidate weakness A: Task 3 puts the WC-18 peer question "as part of the code and docs checks", which may blur the stated order (issue text, code, docs, web search).
- Candidate weakness B: Task 1 adds "hold that change out of the merge and out of the next step", which the source does not say.
- Candidate weakness C: Task 4 uses `-k "escalate"`, which also selects unrelated tests whose names contain "escalate".

confidence (self): 0.80
