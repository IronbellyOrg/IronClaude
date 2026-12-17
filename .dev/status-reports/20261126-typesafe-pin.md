# TypeSafe pin: status report, 2026-11-26

**PR:** 882, https://github.com/IronbellyOrg/IronClaude/pull/882 (into integration, branch feat/553-typesafe-skill-pin, head 8edf75e9c2599b032da5ac6c6ad92acff38f159b). Open, not merged, mergeable and CLEAN. URL verified as IronbellyOrg/IronClaude.

**Pin re-verified:** git ls-remote showed v0.6.2 = 302eea662c54bca6730873fe245bec1d69ebc23d as the newest tag (v0.5.7 is the only other).

## Files changed (3, one commit 8edf75e9c)
- /home/coder/workspaces/worktrees/IronClaude/typesafe-pin/src/superclaude/cli/user_settings_defaults.json: typesafe entry in the catalog after ponytail; `typesafe@ironclaude: true` in enabledPlugins.
- /home/coder/workspaces/worktrees/IronClaude/typesafe-pin/tests/cli/test_install_user_setup.py: new pinned-defaults test (key order, sha, enabled flag), new install-at-pin and update-from-old-pin test, extended install test, existing-user test excludes both catalog plugins, opt-out test also opts out of typesafe (the catalog is now written while either plugin is on).
- /home/coder/workspaces/worktrees/IronClaude/typesafe-pin/docs/getting-started/installation.md: TypeSafe paragraph (skill text only, no key shipped, asks before any live request, opt-out line).
- install_user_setup.py needed no change: the catalog install is generic and `_RENAMED_PLUGINS` only names ponytail.

## Results
- `uv run pytest tests/cli/test_install_user_setup.py -q`: 57 passed. `make lint`: passed. ruff format check on the test file: clean.
- PR reviewers: Augment clean, Codex clean (code and security), 0 threads, no fixes needed.
- CI: first run had one failure, tests/skills/test_closeout_protocol.py::test_a_not_done_verdict_never_completes_a_title_matched_task (Python 3.10 job; 1 failed, 25279 passed). It is outside this diff, passes locally (244 passed in that file), and integration CI is green. I re-ran the failed job once (no push); all 6 checks then passed. Treat that test as possibly flaky.

## Not verified
- Whether Renovate proposes a bump for the entry; whether Claude Code accepts the pin for a repo whose marketplace uses source "./".
- Not merged by me. No fix commits or extra pushes were made.
