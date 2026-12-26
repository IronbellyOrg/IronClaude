d1e45952846ad8ba32231bcdd5fd9b8844b7db26 tree=bdc630d391984f28f1e0b33eab817a500f91f417
Task 5 review, attempt 1. Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1766`; `PKG` means `.dev/tasks/to-do/TASK-WF-part05Source-20261226-113658`.

**Earlier blocking findings:** none (first review).

**Acceptance criteria**
- **T5.AC1 met:** `PKG/artifacts/t5-failing.md:1`, `PKG/artifacts/t5-failing.md:220`. The 16 failures and 6 passes account for all 22 cases of the nine tests. The 6 passes are the allowed guards: 2 up-to-date cases, 2 dry-run key cases and 2 no-key cases.
- **T5.AC2 met:** `PKG/artifacts/t5-passing.md:8` shows 92 passed, 1 skipped. The diff does not touch the two dry-run tests at `tests/cli/test_install_mcp_cli.py:214` and `tests/cli/test_install_mcp_cli.py:236`.
- **T5.AC3 met:** `prompt_for_api_key` has no match in any Python file under `src/`. The key variable's value is only tested for being non-empty (`src/superclaude/cli/install_mcp.py:725`), and the command holds the reference text (`src/superclaude/cli/install_mcp.py:1298`).
- **T5.AC4 met:** `src/superclaude/cli/install_mcp.py:1298`, `src/superclaude/cli/install_mcp.py:1374-1376`, `tests/cli/test_mcp_honest_results.py:382-383`.
- **T5.AC5 met (does not apply):** `PKG/artifacts/t1-proof.md:1` reads `proof: succeeded`, and no `t5-not-built.md` exists.
- **T5.AC6 met:** `src/superclaude/cli/main.py:331`; no runtime id is read at start.

**Findings**

F1.1 ac=scope at=src/superclaude/cli/install_mcp.py:76 anchor=src/superclaude/cli/install_mcp.py:728 chk=n,n,n,n family=key-hint fix=add the server's `api_key_description` to the missing-key text, or delete the two unused fields: With the key question removed, nothing reads `api_key_description`. Installing `tavily` on its own no longer tells the user where to get a key (https://app.tavily.com); the missing-key text shows only `export TAVILY_API_KEY="<your key>"`.

F1.2 ac=scope at=src/superclaude/cli/install_mcp.py:40 anchor=PKG/artifacts/t1-proof.md:40 chk=n,n,n,n family=proof-comment fix=say what was observed (the server got the value when the variable was set, and the literal text when it was not): The comment says Claude Code 2.1.358 "fills in" the `${NAME}` value. The proof record says its runs do not rule out that an inherited variable of the same name simply wins. The user sees the same behaviour either way.

**What I checked**
- The order inside `install_mcp_server`: the up-to-date exit, then the readiness check, then the dry-run return, the removal and the add.
- The three key states of an older entry and their messages.
- The "old registration is gone" text on all three ways the add can fail.
- The secret-masking function is unchanged.
- The nine new tests against the task text.
- The three tests changed on purpose, the two test helpers and the home-folder fixture.
- The "install all" loop.

I ran no test; pass and fail counts come from the saved summaries, not the raw logs. A launch-level guard hook blocked my attempt to also send this through `SendMessage`, so this final message is the only copy.
