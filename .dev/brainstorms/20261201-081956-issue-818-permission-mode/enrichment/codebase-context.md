# Codebase context (quality_tier: fallback_1, native Read/Grep on the working tree at 6cc2e8291)

Sources read directly: `.dev/issues/818/analyze-issue_watch.md`-style analysis (`.dev/issues/818/analysis/analyze-issue_watch.md`), `launch.py`, `cli.py`, `cycle.py`, `defaults.py`, `docs/designs/issue-watcher-setup.md` section 14, the ccsession script, and issues 753, 722, 823 on the fork.

| Fact | Evidence |
|---|---|
| Launch argv has no permission flag; `GOVERNED_LEVELS_ALLOWED = True` | `src/superclaude/cli/issue_watch/launch.py:49`, `launch_argv` at `:145` (the analysis cites 48 and 144; the file has moved by one line) |
| `check-config` prints one warning today: `approver_is_launch_account` | `src/superclaude/cli/issue_watch/cli.py:201-224` |
| `validate_approvers` accepts any count of ids (needs at least one) | `src/superclaude/cli/issue_watch/cycle.py:~321` |
| Built-in approver logins are two | `src/superclaude/cli/issue_watch/defaults.py:28` |
| Runbook says the session "runs in its default, interactive mode" and tells the owner to "Record the mode you saw" and "Do not add a second approver before FU-6" | `docs/designs/issue-watcher-setup.md` section 14.2 |
| ccsession starts Claude with `--dangerously-skip-permissions` unless `CCSESSION_PERMISSIONS=default` | `src/superclaude/skills/ccsession-tag/ccsession:143-164` |
| #753 (open): every maintainer and admin must always be allowed to approve; #722 (open): owner and AI helpers share one login; #823 (open, W15): update the runbook after the live test | `gh issue view` on 2026-12-01 |

Tension found: the runbook's "default, interactive mode" claim can be false when the launched `claude` goes through ccsession without `CCSESSION_PERMISSIONS=default`. Whether it does is UNVERIFIED and is exactly what the live test must read.
