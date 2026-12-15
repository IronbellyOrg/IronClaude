# IronClaude v6.4.0 post-release record

This folder is the output of `/sc:post-release v6.4.0` for tag `v6.4.0` (commit `f06c16c616e3ad767b18319465cbd1cb9be7d78c`, version 6.4.0). The run is **additive**. The baseline is `docs/testing/master-51f0c9a1/` (anchor commit `51f0c9a13`); the previous tag is `v6.1.0`, and no `v6.2.0` or `v6.3.0` tag was made.

The run used the installed skill copy, which predates 6.4.0 and still writes hand-test guides. The 6.4.0 skill itself no longer does (`CHANGELOG.md`, "Breaking: `/sc:post-release` no longer writes hand-test guides"). The 36 guides here are therefore a deliberate, one-time output of the older skill; the older guide folders stay as history.

| File or folder | What it is |
|---|---|
| `post-release-report.md` | What was scanned, updated and created; the install run; the independent reviews; the honest gap list |
| `post-release-manifest.json` | Machine-readable record the next run diffs against (schema 2, `status: complete`, `tag: v6.4.0`) |
| `audit.log` | The `SC:POST-RELEASE:RUN` and `RESULT` headers of this run |
| `c-e2e-run.sh` | The end-to-end install script: new user, upgrade from a genuine 6.1.0, upgrade from a genuine 5.0.0, `./update.sh` from a clone, all in throwaway homes |
| `c-e2e-transcript.txt` | Output of the saved run. Every step ended as designed and the real home did not change; the last line reads `RESULT: GREEN` |
| `user/` | 16 human-run test guides for user-facing capabilities: D01 to D13 (supersede the `master-51f0c9a1` guides of the same ID) and D14 to D16 (new) |
| `sysop/` | 20 human-run test guides for operator-only capabilities: E01 to E12 (E11 is a pointer to the unchanged `master-51f0c9a1` guide) and E13 to E20 (new) |

Steps a guide marks `UNVERIFIED (not run: needs <x>)` need a Claude Code session, GitHub, Orca, org admin rights or a paid model; nobody has run them yet. Run the plain-host steps with the 6.4.0 tree: the `superclaude` and the installed `~/.claude` copies on an older host can be 6.1.0.

To repeat the install run, from the repository root with the tags `v6.4.0`, `v6.1.0` and `v5.0.0` present and a virtualenv at `.venv`:

```bash
bash docs/testing/v6.4.0/c-e2e-run.sh > /tmp/c-e2e-transcript.txt 2>&1
```

Do not edit files in your real `~/.claude` while it runs: the script never writes there, but its last check reports any change it sees, from anyone or anything, and ends `RESULT: RED` if it sees one. It deletes nothing outside the throwaway homes and prints the throwaway root (`ROOT=/tmp/ic64-e2e.<random>`) for you to remove by hand.
