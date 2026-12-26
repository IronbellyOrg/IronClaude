e55d1d639756ddef3500aaf60c351ea099cf2c57 tree=6eae69aab3c622def4868cbe42fdee77face6b07
F1.1 resolved

T7.AC1 met `docs/user-guide/mcp-installation.md:129` (also `:139-149`, checked against `src/superclaude/cli/install_mcp.py:1230-1244`, `:1288-1298`, `:1514-1535` and `src/superclaude/cli/main.py:357-358`)
T7.AC2 met `docs/user-guide/mcp-installation.md:142-143` (only the placeholder value; the next section starts at `:151`)
T7.AC3 met `./artifacts/t1-proof.md:1` (it reads `proof: succeeded`, so this condition does not apply)

New findings: none.

What I checked, all under `/home/coder/workspaces/worktrees/IronClaude/issue-1766`:
- **The installer never asks for a key:** the only two `click.prompt` calls (`install_mcp.py:1469`, `:1474`) are the action and server menus.
- **The registration holds the variable name, not the key:** `install_mcp.py:1298` passes `NAME=${NAME}`, and the names match `:66` and `:75`.
- **Keep the variable exported:** this matches the installer's own message at `install_mcp.py:1374-1376`.
- **Variable not set:**
  - A new server is not registered (`:1292-1297`), and an older registration is kept (`:1239-1244`).
  - An up-to-date server still succeeds (`:1230-1235`).
  - The other selected servers are still processed (`:1514-1529`).
  - A failure ends with exit code 1 (`main.py:357-358`).
  - A dry run only reports the problem (`:1243`, `:1296`, `:731-736`).
- **A typed key is left alone:** `:1230-1235`. Exporting the variable, removing the server and installing again matches the code.
- **Removed text:** the old sentence about being asked for keys and the prompt example are both gone.

I did not use git or run any test or installer, so "no line outside the section changed" rests on the diff in the review brief. I did not re-test that Claude Code reads the variable when it starts the server. My attempt to also send this review to `team-lead` was blocked by the session's launch guard, so this reply is the only copy.
