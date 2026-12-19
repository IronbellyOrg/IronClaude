# Evidence validation (persisted by the orchestrator on receipt, 2026-11-30T21:09Z)

Validator: evidence-validator agent (read-only). Report: REPORT.md in this directory.

- citations_total 19, citations_revalidated 19, citations_dropped 0.
- Verified: orca_worktree.py:197, :966, :372, :569, :564; .gitignore:127; WORKER-CONTRACT.md:124 (a table row, the S3 idle-prompt row, supports the gate); claim.md:109 (colon, table at :111); plan:26; source.md:4, 7, 8, 9, 10, 11, 17, 21, 22, 24.
- INF quotes: 15 of 15 verbatim substrings; none dropped.
- Claim 4(a): plan line 147 launches with `--prompt "Reply with the single word: ready"`, waits until idle, then captures; no capture before the first prompt. Confirmed.
- Claim 4(b): plan line 70 uses `git diff --name-only` for "any file outside the repository". Confirmed.
- Structural A-rules not run (no assertions_path).
- The harness flagged the agent output as instruction-shaped (settings-json); it contained no instruction, only the findings above.
