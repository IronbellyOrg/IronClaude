# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-26T00:52:39Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-322
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-322
- access: mcp
- tokens: none
- Note: the plan changes one Markdown file. Markdown is not indexed, and the hook scripts are shell files read as evidence, so the files below were resolved with Glob, Grep and Read.

## Resolved symbols

No code symbol is changed. Files the source names, confirmed present in this checkout:

- `src/superclaude/hooks/hooks.json` (registrations read at lines 84-165 and 231-249)
- `src/superclaude/hooks/scripts/` holds 22 files: `ask-format-check.sh`, `auggie-flag-clear.sh`, `block-bare-python.sh`, `block-detached-background.sh`, `codegraph-session-start.sh`, `estimate-agent-guard.sh`, `freshness-file-changed.sh`, `freshness-post-read.sh`, `freshness-pre-edit.sh`, `freshness-session-start.sh`, `freshness-subagent-start.sh`, `freshness-subagent-stop.sh`, `freshness-user-prompt.sh`, `launch-job-identity.sh`, `launch-level-guard.sh`, `launch-level-pre-push.sh`, `pragmatic-subagent.js`, `reject-workspace-writes.sh`, `require-orca-worktree-agent.sh`, `run-ledger-record.sh`, `sc-recommend-phase0.sh`, `worker-stop-guard.sh`
- `.claude/settings.json` (project registration of `reject-workspace-writes.sh`, lines 3-12)
- `CLAUDE.md` (Orca worktree rules, lines 139-154)
- `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`, `.dev/README.md`
- `.dev/issues/322/issue.json` (field `body`: the design text of 2026-10-28, 44599 characters)
- `docs/designs/` exists; `docs/designs/worktree-write-boundary.md` does not exist yet

Folders outside the checkout that the hook scripts write to (Grep of the scripts directory):

- `$HOME/.claude/state` (freshness scripts, `auggie-flag-clear.sh`), with `$HOME/.claude/state/worker-stop` (`worker-stop-guard.sh:49`), `$HOME/.claude/state/ask-check` (`ask-format-check.sh:47`) and `$HOME/.claude/state/launch-level` (`launch-job-identity.sh`)
- `$HOME/.claude/logs` (`freshness-pre-edit.sh:9`, `freshness-session-start.sh:9`, `freshness-user-prompt.sh:9`, `auggie-flag-clear.sh:11`)
- `${XDG_STATE_HOME:-$HOME/.local/state}/superclaude` (`codegraph-session-start.sh:27`, `run-ledger-record.sh:60`)
- the system temporary folder through `mktemp`, with the fallback `/tmp/tcc-$$-$RANDOM.txt` (`freshness-pre-edit.sh:47`)

## Dependents

None. The one delivery file is a new Markdown document; no code, test or installed primitive reads it. An empty result here comes from Grep for `worktree-write-boundary` in the checkout, not from a graph answer.

## Pre-check

Run with Glob, Grep and Read (the plan names no code symbol, and Markdown and shell evidence files are outside the graph's use here).

- Tasks 1 to 4: the delivery file `docs/designs/worktree-write-boundary.md` does not exist yet (Task 1 creates it); `docs/designs/` exists.
- Files named as inputs exist: `.dev/issues/322/issue.json`, `src/superclaude/hooks/hooks.json`, the 22 files in `src/superclaude/hooks/scripts/`, `.claude/settings.json`, `CLAUDE.md`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`, `.dev/README.md`.
- Line references confirmed by Grep: `CLAUDE.md` 139 to 154 (worktree rules), `freshness-pre-edit.sh:47` (`mktemp`), `freshness-session-start.sh:73` (memory folder), `worker-stop-guard.sh:49`, `ask-format-check.sh:47`, `codegraph-session-start.sh:27`, `run-ledger-record.sh:60`.
- Dependents no task names: none found (Grep for `worktree-write-boundary` outside `.dev/` returns nothing).
- Count: 4 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
