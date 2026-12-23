# Codebase context (Wave 2A, quality_tier: primary via augment code search, branch master)

Source: `mcp__litellm__augment_code-augment_code_search`, two queries. Full producer search by a read-only agent: `producer-search.md` in this folder (fallback-free; written by a subagent, may land after this file).

## Verified facts

- Evidence repo already exists: `scripts/worktree_cleanup.py` constants `EVIDENCE_REPO_DEFAULT = "IronbellyOrg/run-evidence"`, `EVIDENCE_DIR_DEFAULT = "~/workspaces/run-evidence"`, `DEFAULT_OUT = "~/.local/state/worktree-cleanup"`, `ARCHIVE_PART_BYTES = 85 MiB` (GitHub refuses over 100 MB; ignored archives are split into parts).
- `archive_worktree(...)` (scripts/worktree_cleanup.py ~2274): saves untracked files under `<repo>/<author>/<date>_pr<N>_<subject>/files/`, ignored files in `ignored.tar.gz` (split into parts), writes `MANIFEST.md` and `saved-paths.txt`, checks for secrets (stops and names the file, never prints the value), verifies the saved copy against GitHub and prints VERIFIED. A folder is never overwritten (`-r2`, `-r3` suffix). It removes nothing.
- It archives **untracked and ignored** `.dev/` files of a *merged, finished worktree* (pull-request level, after merge). It does not archive tracked files and is not a per-run call.
- `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:33`: task-owned evidence lives under `<pkg>/artifacts/` and is cited as `./artifacts/<file>:<line>` in `evidence=`; retry files live under `<pkg>/artifacts/retries/` (briefs flat `T<id>_brief-<n>.md`, others in `T<id>/`); a failed attempt's cited artifacts are moved, never deleted, to `retries/T<id>/artifacts-<k>/`.
- A plugin mirror exists: `plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` (same text). Any protocol edit must also land in `plugins/superclaude/` (check how it is generated; `make build-plugin`).
- `.pre-commit-config.yaml`: per-file check `check-added-large-files --maxkb=1000`; per-file exclusions for `.dev/tasks/**` fixtures show that evidence files are intentionally committed in some packages (issue 501).
- Pattern for a repo-local guard: `scripts/precommit_block_claude_mirrors.sh` (pre-commit `repo: local`, `language: script`, `pass_filenames: false`, `files:` regex) and `scripts/precommit_verify_bare_review_sync.sh`.
- Pattern for a pure decision module plus thin I/O: `src/superclaude/pr_submit/merge_guard.py` ("only DECIDES, no I/O").
- Local guard model: `src/superclaude/hooks/scripts/launch-level-pre-push.sh` P5/P6: candidate paths = `git log --diff-filter=A --name-only` over the push range; ignore decision with `git check-ignore --no-index --stdin -z`; refuses if an added path is ignored and not already published; bounded per-call timeouts and a 30 s total.
