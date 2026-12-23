---
topic: "Issue 1591: agents commit too much log output; keep bulky evidence archived and backed up, commit only the summaries, and add a guard; account for .gitignore re-allowing .log under .dev/tasks, the existing 1000 KB pre-commit size check, and the PR 1610 pre-push guard as a model @.dev/issues/1591/issue-summary.md"
domain: architecture
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-12-22T18:25:00Z
---

# Seed Brief: issue-1591-evidence-guard

## Problem Statement

Agents commit whole test logs and copied retry prompts into pull requests. In the last 48 PRs, 95% of added lines (790,518 of 835,376) were under `.dev/`; full test logs were 68% and retry-prompt copies 12%. Causes: pytest `addopts` has `-v` (about 43,000 lines per full run); `/sc:implement` saves each gate run whole under `<pkg>/artifacts/` and `progress.md` cites line numbers in those logs; `.dev/tasks/` is always staged by owner rule; retry agents save their whole prompt. Trimming files after the fact (PR 1586, a clean-up PR) shrinks the working tree only; git history keeps the lines. The root fix must stop bulky evidence at the producer, archive and back up the full copy, and commit only a small summary.

## Known Context

- Always-staged rule: `CLAUDE.md` "`.dev/tasks/` Is Always Staged". It stays (out of scope). Staging is not committing. The files placed there may change.
- `.gitignore` lines 84-92: `*.log` and `logs/` are ignored, but `!.dev/tasks/**/logs/` and `!.dev/tasks/**/*.log` re-allow package logs on purpose (so the always-staged rule is not hidden by the ignore rules).
- `.pre-commit-config.yaml` line 30-31: `check-added-large-files --maxkb=1000` (per file, so a 4.8 MB log fails but many 400 KB copies pass; it also does not apply to PR-time, only to commits run through pre-commit).
- `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (PR 1610, issue 441/1143): a bash pre-push guard with stages P1 to P6 that refuses newly committed paths the ignore rules match, for governed sessions only; a model for a mechanical guard (identity gate, bounded git calls, one-line refusal codes).
- `/sc:worktrees archive` and `scripts/worktree_cleanup.py` already save `.dev` files to a private evidence repo and verify the copy byte for byte (issue 687, closed).
- Producers named by the issue and found by the claim: `sc-implement-protocol` refs (`managed-workspace.md:33-36`, `qa.md:367`, `retry.md`, `ledger.md`, `commit-step.md`), `sc-workflow-protocol`, `sc-pr-submit-protocol`, `sc-reflect-protocol`, `sc-troubleshoot-protocol`, `sc-issue-protocol`, and scripts that write logs into `.dev/`. The brainstorm must search again, not trust this list.
- Related: #687 (closed: evidence repo), #1224 (open: track decision-carrying artifacts, ignore logs), #1442 (open: pack older `.dev` data).
- Tests pin protocol wording (`tests/skills/test_implement_retry_citation.py`, `test_implement_saved_prompt_rule.py`, `test_workflow_criteria_citation.py`, `test_issue_protocol.py`).

## Constraints

- Do not change the always-staged rule for `.dev/tasks/`; the guard must coexist with it.
- Source of truth is `src/superclaude/`; `.claude/` is generated (`make sync-dev`); installed primitives must not name `src/superclaude/` paths.
- No secret may be written into any summary, archive or log copy.
- A summary must keep every line number or fact that a `progress.md` citation uses, or the citation must be rewritten to resolve against the summary or the archive.
- The archive adds an operational dependency (access, backup) that can fail; a failed archive must never lose the only complete copy and must not silently let a bulky file through.
- No historical clean-up of git history and no new storage service is in scope; roughly 1,000 changed lines is an estimate, not a limit.
- The `.gitignore` re-allow of `.log` under `.dev/tasks/` and the 1000 KB check were set deliberately; changes need a reason.

## Success Criteria

- The six issue points are each answered with a decision: (1) where full evidence goes, how it is backed up, how a summary points to it; (2) what a summary of a test run, lint run, review and retry must contain; (3) every producer, found by search; (4) the mechanical guard; (5) whether `-v` stays in `addopts`; (6) how this fits the always-staged rule.
- A full gate run produces a committed summary of tens of lines (header, failures, summary, result line, archive reference) instead of tens of thousands.
- A guard test that fails before the change and passes after rejects a staged bulky log or retry prompt copy and allows an approved summary.
- Citations in `progress.md` and the ledger still resolve (to the summary or through the archive reference).
- `make test`, `make lint`, `make verify-sync` stay green.

## Open Questions

- Archive target: reuse the evidence repo of `/sc:worktrees archive` (new dependency at implement time for every gate run, needs access from a governed worker) or a local archive folder outside git plus a later backup step?
- When is the archive written and by whom: by the producer at write time (a shared helper), or by a post-step before commit?
- Guard form: size cap, path rule (`artifacts/*.log`, `artifacts/retries/**/prompt-*.md`), file-kind rule, or a combination; where it runs (pre-commit, pre-push like #1610, CI) and how an agent that forgets is stopped.
- Does `-v` leave `addopts` (cuts the problem at the source, but changes failure diagnostics for every developer and CI), or is it overridden only for the gate command?
- Summary contract per run type, and how citation line numbers survive (keep cited lines, renumber, or cite the archive).
- What happens to the `.gitignore` re-allow of `.log` under `.dev/tasks/`?
- Is the guard's governed-only scope (as in #1610) acceptable, or must it also catch a person's commit?

## Enrichment Context

Full artifacts: `enrichment/codebase-context.md` (augment code search, tier primary), `enrichment/producer-search.md` (read-only producer search, 44 rows, measured sizes), `enrichment/research-deep.md` (Tavily deep research; Context7 unavailable, quota). Key facts, each read from a file this session:

- **Where the bulk comes from (measured, last 60 first-parent commits, `.dev/` adds):** `*.log` 531,166 lines in 555 files; `prompt-*` 192,637 lines in 601 files; `.md` 188,071; diff/patch 62,721; json 62,087. A full `make test` log is about 43,000 lines. The largest committed log is 5.16 MB (`.dev/tasks/done/TASK-WF-remediationSourc-20261222-034024/artifacts/t6-make-test-first-run.log`); it passed the 1000 KB `check-added-large-files` setting, so that check did not run or was skipped on that commit (UNVERIFIED which).
- **No skill says "tee make test".** The producer is plan wording: the task template (`sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:29`) gives `./artifacts/t2-test.log` as the example evidence file, and `managed-workspace.md:33` puts task-owned evidence under `<pkg>/artifacts/`. Retry files: `retry.md:58-61` (`review-<k>.md`, `approach-<k>.md`, `extras-<k>.log`), `qa.md:367` (`prompt-<k>-<j>.md`), `retry.md:229-235,441` (cited artifacts are MOVED, never deleted, into `retries/T<id>/artifacts-<k>/`). Other tracked producers: `.dev/reflect` (72 MB), `.dev/brainstorms` (79 MB), `.dev/eval-workspaces` (35 MB), `sc-reflect-protocol` verify logs (up to 50 KB per call), `sc-troubleshoot-protocol` hypothesis cards with raw output, `sc-post-release-protocol` transcripts. Already ignored (not a problem): `.dev/pr-monitor/`, `.dev/eval-runs/`, `.dev/sweeps/`, `.dev/run-contracts/`.
- **The `.gitignore` re-allow is the hole.** `*.log` is ignored at line 86, but `!.dev/tasks/**/*.log` and `!.dev/tasks/**/logs/` (lines 90-92) re-allow package logs. The #1610 pre-push guard (`launch-level-pre-push.sh`, stages P5/P6) refuses newly added paths that the ignore rules match, but only for governed sessions, so it does not see re-allowed logs. Correction to the producer-search agent, which reported no path rule in that hook: the hook has one, limited to ignored paths.
- **`/sc:worktrees archive` already backs up untracked and ignored `.dev/` files** (`scripts/worktree_cleanup.py`; evidence repo `IronbellyOrg/run-evidence`, local clone `~/workspaces/run-evidence`; 85 MiB parts; 200-file and 256 MiB limits; secret refusal; byte check against GitHub; prints VERIFIED). It runs only at the end of a worktree, never during a run or before a PR push, and a dispatched worker never runs it. It does not save tracked files. `gate-*.log` and `gate-*.txt` under `.dev/issues/<N>/` are deliberately dropped.
- **Tracked large non-log files exist with no producer in `src/`:** `.dev/tasks/done-archive/*.tgz` (18-29 MB), `.dev/issues/757/**/*.jsonl` (39 and 46 MB), 23 MB preservation-state JSON files; only a commit-time guard would catch them.
- **Pinning tests (change in step with any protocol edit):** `tests/skills/test_implement_saved_prompt_rule.py` (13 qa.md phrases; plugin copies byte-identical), `test_task_workspace_lifecycle.py:205,234,565,892-902` (managed-workspace tokens; retry step 0 names `extras-<k>.log`; qa.md says do not read retry folders), `test_implement_commit_rules.py:356`, `tests/commands/test_workflow_command.py:193`, `test_workflow_launch_context.py:58-100`, `test_workflow_remediation.py:1961`, `test_workflow_archive.py`, `tests/vcs/test_stage_plan.py:681,812`, `tests/worktree_cleanup/test_save_limit.py`. No test pins the `.gitignore` re-allow or the 1000 KB check. A plugin mirror (`plugins/superclaude/skills/...`) must stay byte-identical.
- **pytest:** `pyproject.toml:107-111` `addopts = ["-v", "--strict-markers", "--tb=short"]`. pytest's default `-r` is `fE`, so a quiet run (`-q`) still names every failed test; `-v` adds per-test lines and fuller assertion diffs. `--tb=short` is already set.
- **Research:** "Git preserves assurance state, not execution exhaust" (retention classes: ephemeral = not in git; referenced = manifest with SHA-256 only in git; durable = summary in git); LFS and DVC are pointer plus content hash, but logs belong in an artifact store, not LFS; client hooks are bypassable and server/CI checks are mandatory; GitHub push rulesets (path, size, extension) exist for private repos but need an owner settings change (availability UNVERIFIED); a history rewrite is out of scope.
- **Tool conflict noted:** `sc-brainstorm-protocol/SKILL.md` sets the deep token-budget multiplier at 350K per proposal (an estimate over 650K would STOP every deep run), while `refs/agent-spec-builder.md` sets 35K with 250K/350K thresholds. The ref value was used (about 126K estimated for 3 proposals); the SKILL value looks like a 10x typo.
