# Live helper probe (workflow Wave 1, 2026-12-22)

Run by the planning session with two Agent-tool helpers (general-purpose). Scratch evidence stays outside the package at `.dev/issues/1361/probe/claude-helper/` and `.dev/issues/1361/probe/helper-2/` in the issue worktree (not tracked).

## Result

- Helper 1 (model alias `claude-gw-tier1b[1m]`): Write of a new `REPORT.md`, `Findings.md` and `summary-20261222.md` was NOT refused. `mv REPORT.md.draft REPORT.md` (overwrote the file Write had made) and `cp reflect-draft.md FINDINGS.md` (a new file) produced the refused-prefix names with identical sha256 (`2408b094...5234` for the copy). Edit of the existing `REPORT.md` succeeded.
- Helper 2 (Agent model `sonnet`, fresh empty folder): Write of `REPORT.md` and `SUMMARY.md` was NOT refused. After removing both, `mv diagnosis.md.draft REPORT.md`, `cp notes-draft.md ANALYSIS-final.md` and `uv run python -c "os.replace(...)"` to `SUMMARY.md` each created the refused-prefix name as a NEW file with content equal to the draft (sha256 `4fdbc441...2996` for the copy and the replace). Read and Edit of the new `REPORT.md` succeeded.
- The only refusal seen was a user hook that blocks bare `python3` (not the Write-name rule); `uv run python` worked.

## What this settles and what it does not

- The rule of issue 1361 asks whether a script or shell rename creates the final name with content intact inside a helper. Observed: yes, by `mv`, `cp` and `os.replace`, in both helpers, for a new file. Option B (allowed draft, then script publication) is chosen on that evidence.
- NOT reproduced: the baseline refusal itself. In this session's helpers a direct Write of `REPORT.md` succeeded, so the probe cannot show that the script path beats a refusal. The refusal was observed earlier in saved transcripts (11 transcripts, 12 refused writes, per the issue).
- NOT probed: a GPT-backed tier 2 helper and an Orca-session helper. The planning session cannot start either. Task 1 of the plan repeats the probe in both helper types and stops the work when a script rename is refused there.
- The helper that ran `uv run` created `.venv/` in the worktree root; it is gitignored.
