fbaf488bd19966f5cecd45ddca1e34d45455242c
Implementer claims (labeled; not evidence):
- Attempt 1 added an allow-list branch in launch-level-guard.sh for orchestration send and ask that reads the normalised words for --to (run:<id> only) and --run; plus a coordinator-side release helper (release.py, release-worker verb) that writes the session's .ok file (route A); plus hook and helper tests.
- Fix pass A2 added a dollar/brace/backtick check on the tamper text T after review 1 found shell-expansion bypasses (review-1.md).
- After review 2 (review-2.md) the executor, outside the ladder, also replaced that check in the working tree with LL_RE_SIMPLE, a regex requiring the raw command to be one line of plain words and quoted strings, and added tests; that change was NOT reviewed (the checkpoint tree includes it).
- Believed met: T14.AC1, AC2, AC4, AC5; AC3 (blocking --to dispatch:<other> and @all) believed met for plain forms; reviews showed word-view bypasses (brace, variable, continuation, glob).
