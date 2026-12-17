# Evidence validation (persisted by the orchestrator on receipt, 2026-11-30T21:38Z)

Validator: evidence-validator agent (read-only). Report: REPORT.md in this directory.

- citations_total 11, citations_revalidated 11, citations_dropped 0.
- Verified: launch-level-guard.sh:781 (`*.claude/settings*` adds TAMPER; `LL_TT=$T` set at :443) and :823 (TAMPER denied at W, WA, F, FS); orca_worktree.py:197-198 (chmod 0o644, then os.replace); orca_worktree.py:1045-1048 (settings loop, read failure added to failures); plan:21, plan:28; source.md:7, 9, 11, 21, 24 (INF quotes INF-004, 007, 011, 012, 014 are exact substrings).
- 3(b): plan:67 and :167 contain `sha256sum ~/.claude/settings.json ~/.claude/WORKER-CONTRACT.md`. 3(c): the control is read at startup only (plan:157), the second read is of the prepared session only (plan:158). 3(f): the table has 3 Blocking, 9 Medium, 6 Note and 3 labelled HIGH, matching the merged findings file.
- Structural A-rules not run (no assertions_path). The harness flagged the agent output as instruction-shaped (settings-json); it held only findings.
