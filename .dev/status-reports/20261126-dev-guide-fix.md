# Dev guide fix report, 2026-11-26

PR: #880 https://github.com/IronbellyOrg/IronClaude/pull/880 (base integration, head docs/dev-guide-unattended-fix, commit b30b16076). Open, not merged.

## Changes
1. Guide lines 385, 1091, 1138: maintainer adds an entry to the UNATTENDED_EXPECT dict; UNATTENDED_COMMANDS is derived from its keys.
2. Line 1138: fake test name replaced by test_unattended_sections_match_the_listed_commands (exists, test_worker_contract.py:1039).
3. Line 976: 28 became 23 (P1_COMMANDS 13, P2_COMMANDS 10, UNATTENDED_EXPECT 23 entries, 23 command files with the heading). Line 977 "15 phase 1" became 13.
4. SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md row TD2 (line 1988): no longer calls guide lines 385/1091/1138 stale.

## Results
- uv run pytest tests/skills/test_worker_contract.py -q: 693 passed.
- make lint: passed.
- PR monitor (--monitor 3): Codex clean, Augment clean, no findings, 6 of 6 CI checks passed, mergeable. No fix rounds needed.
