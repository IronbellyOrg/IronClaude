# Handoff for issue 942 (written 2026-11-30 by the launched worktree agent, at the coordinator's request)

Everything below was checked against disk at the time of writing unless marked UNVERIFIED.

## 1. Goal and GitHub state

- Issue 942, "[BUG] Coordinators treat Claude Code's autocomplete suggestion as unsent user text and do not prompt workers": https://github.com/IronbellyOrg/IronClaude/issues/942
- Type bug, complexity medium, effort estimate 8 hours (estimate, not measured). spec-route: design. Source: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/issues/942/issue-summary.md
- What it asks: tell an unaccepted grey suggestion apart from a real unsent draft in the coordinator's reading of a worker's input box, without overwriting a draft, interrupting a busy session or answering a person prompt; if the distinction cannot be shown reliably, send nothing. First inspect what the terminal read exposes, then clarify the shared guidance, change a detector only if one is identified, add written-rule regression checks, then an isolated terminal check.
- The issue text the owner gave to `/sc:issue --create` (/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/issues/942/description.md): "coordinators mistake the auto suggested autocomplete prompt (tab to type) as a half written prompt from the user and refuses to prompt worker agents"
- I have NOT read the live issue's Status, labels or comments in this session, and wrote nothing to GitHub or ClickUp. Current GitHub state is UNVERIFIED.
- Accuracy verdict from the claim step: out_of_date (line references stale; PR 944 added two more idle-prompt-gated continuation paths).

## 2. Branch, worktree, commits, pull requests

- Worktree path: /home/coder/workspaces/worktrees/IronClaude/issue-942
- Branch: ironbelly/issue-942, HEAD aa48fb18e (Merge pull request #946 from IronbellyOrg/ironbelly/issue-891-fup). No commits were made on this branch by this session.
- Pull requests opened by this session: none. result.md says `pull_request: none`.
- git status at the time of writing: ` M .dev/troubleshoot/diagnosability-rounds.json`, `?? .dev/issues/942/`, `?? .dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/` (and, after this handoff, `?? .dev/handoff/`).
- Nothing was staged, committed or pushed.

## 3. How the session started (the instructions in force)

- Launched by `/sc:issue --claim 942`, level worktree. Launch prompt: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/issues/942/launch-prompt.md. Its rules: run each step of next-steps.md in order by invoking its command through the Skill tool, never by hand or in a subagent; never merge, never push to master or main; only the coordinator writes to an issue, a label or a Project; follow the steps only up to the line "Plan boundary: after step 1"; do not run `/sc:implement`, `/task`, `git commit`, `git push` or `/sc:pr-submit`; when the plan exists print its path and "Waiting for approval"; last step, write .dev/issues/942/result.md with exactly three lines.
- next-steps.md (/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/issues/942/next-steps.md): step 1 `/sc:troubleshoot "Coordinators treat the grey autocomplete suggestion in a worker input box as unsent user text and do not prompt the worker" --fix --context .dev/issues/942/issue-summary.md --scope src/superclaude/core/WORKER-CONTRACT.md`; step 2 `/sc:implement <plan path printed by step 1>`. Written for model tier claude-gw-tier1b; this session ran on that tier.
- Launch-level guard (a hook in src/superclaude/hooks/scripts/launch-level-guard.sh, installed at ~/.claude/hooks/launch-level-guard.sh) blocked one Bash call that named `orca`: starting or messaging another session and typing into a terminal are forbidden at this level. This is why no live terminal capture was possible.

## 4. Decisions made (all mine, none by the owner; there are no owner quotes beyond the launch prompt and the handoff request)

1. Ran step 1 exactly as written; did not run step 2, because no plan path was printed (the skill offers its plan step only when the report status is `success`; this one is `partial`).
2. Used the Grep/Read floor: the code index was stale (an interrupted index run) and Augment/Auggie were unavailable; context7 was used once for Claude Code documentation; Tavily once (no useful result).
3. Wrote result.md with `outcome: partial`.
4. Replaced two worker-returned card timestamps that were in the future (13:20:00Z, 13:30:00Z) with `date -u` values, as the protocol requires.
5. Corrected the tasklist row D1: an absent `draft` field is not evidence of an empty prompt (Orca documents that fields other than handle, status, tail, truncated and nextCursor may be absent). Added rows D7 (busy session) and D8 (permission dialog).
6. Did not offer the Tier 3 remediation (`--fix`) because status was not `success`.
7. Edited one tracked file outside the new output directory: .dev/troubleshoot/diagnosability-rounds.json (added key `ironbelly/issue-942` / `isolated-terminal-suggestion-vs-draft-capture` = 1). The tool's own protocol requires it.

## 5. Progress and results

Report directory (all paths absolute): /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/

- REPORT.md: the final report. Status partial, tier reached 2, confidence 0.30, escalation reason low_confidence, Diagnosis UNDETERMINED, "No causal fix established".
- audit.log (with the SUMMARY footer), evidence-validation.md, candidate-fixes.md, doc-context.md, execution-locus.md, producers.md, behaviour-definitions.md, diagnosability-context.md, diagnosability-tasklist.md (rows D1-D8, all pending), diagnosability-rounds.json (snapshot), runtime-entrypoint-card.md, contract-ledger.md, unmask-sweep.md, four hypothesis cards (tier1-hypothesis.md, tier2-root-cause-analyst-hypothesis.md, tier2-system-architect-hypothesis.md, tier2-quality-engineer-hypothesis.md) each with a sibling *-calibration.md, wave1_5-branch-A/B/C.md, wave1_6-branch-A/B.md, tier1-observation.md, REPORT.md.draft.
- Other files: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/issues/942/result.md (the result file, three lines), and the earlier claim files in the same folder (issue-summary.md, next-steps.md, analysis/analyze-WORKER-CONTRACT.md, scout.md, accuracy-check.md, issue-body.md, and others).
- Source files read that matter: /home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/core/WORKER-CONTRACT.md (lines 124, 132, 139, 141, 171-179, 321-324); /home/coder/workspaces/worktrees/IronClaude/issue-942/tests/skills/test_worker_contract.py (pins at 4007, 3916, 241-247, 311, 345); /home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py (lines 1607-1626); docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (lines 842, 864); docs/designs/issue-watcher-status-pipelines.md (lines 178, 193).
- No source or test file in the repository was changed.

## 6. Findings

- The contract uses "empty prompt" or "idle, empty prompt" at six send gates (S3 :124, S11 :132, A3 :139, input veto :141, S12 eligibility :174, continuation :323-324 with :321 naming "the idle-prompt probe") and never defines it or names the read behind it.
- The input veto already sends nothing without a positive idle identification, so the reported hold-back is what the written rules produce when a suggestion is visible. It is a gap in the rules, not a violation of them.
- Claude Code documentation (fetched via context7): a suggestion shows only while the prompt box is empty, typing dismisses it, Enter before accepting does not send it; `promptSuggestionEnabled: false` or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false` turns suggestions off.
- `orca terminal read` (read-only `orca help`): `--screen` reads the rendered screen; `draft` is "UI-only composer text excluded from tail".
- No repository code classifies the prompt. The repository's only `--screen` reader (`behind_ccsession`) keeps `tail` and never reads `draft`; it is a launch-time ccsession check, not an idle check.
- A held-back message leaves no required record (the contract logs sends, not holds).
- Four calibrated cards converge on one proposal (consensus), each calibrated 0.30 because nothing was executed.

## 7. Verified and not verified

Verified (read from disk this session): the contract lines above; the test pin at test_worker_contract.py:4007; orca_worktree.py:1611 and :1617; the `orca help terminal read` text; the Claude Code documentation text (as returned by context7); that the evidence validator confirmed 9 of 11 citations in the report draft.

NOT verified:
- What `tail` and `draft` contain for a grey suggestion, for a real draft, or for both. Rows D1-D8 were never run.
- The text the incident coordinator actually saw. The incident was never captured. Version of Claude Code and Orca in that session, and how often it happens: unknown.
- Whether this repository's Claude Code version renders suggestions as the documentation says (the docs read were the desktop, VS Code and interactive-mode pages).
- The claim that WORKER-CONTRACT.md:165 "logs sends only" (weakly supported).
- The live GitHub issue state.
- No test suite, lint or sync check was run.

## 8. Anything running, queued or half-done

- Nothing is running. All background agents finished. No cron job, wait or watch was created.
- The pull-request flow was never started. Step 2 (`/sc:implement`) was not run because there is no plan.

## 9. Pending decisions and open questions (none was put to the owner; quoted in full here)

1. How to get the terminal evidence. Owner, coordinator or a person decides:
   - Option A: a person or an authorized coordinator runs rows D1-D8 of /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/diagnosability-tasklist.md on a disposable Claude Code session (never a worker or person session), saves the raw `orca terminal read --terminal <handle> --screen --json` output for each, then step 1 is re-run with those files. Effect: the definition can be written from facts, or the limit recorded if no field separates a suggestion from a draft.
   - Option B: skip the captures and write the contract definition anyway. Effect: it would rest on documentation only; the hardening check HC1 stays failed. I do not recommend it.
2. Follow-up candidates the protocol says the top-level session should ask about once: (a) optional pointers to the new definition in docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842 and :864 and docs/designs/issue-watcher-status-pipelines.md:178 and :193 (the latter cites the contract by stale line numbers 136 to 138); (b) a held-back message leaves no required record. Question: open an issue for these? Yes: the coordinator files them. No: they stay in REPORT.md under Follow-up tasks. I did not ask and filed nothing.
3. Whether to turn suggestions off for worker sessions (`promptSuggestionEnabled: false` or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false`). It is outside the issue's stated scope and I did not propose it; it becomes the better follow-up if D5 shows no field separates a suggestion from a draft.
4. An independent review (off-path, `/sc:reflect --mode post` or equivalent) is required by the hardening check and has not been done.

## 10. Rules in force in this repository

- UV only for Python (`uv run pytest`, never `python -m` or bare pip).
- Feature branches only; never commit to master or main. `.dev/tasks/` is always staged (`git add .dev/tasks`), never gitignored; staging is not committing. The project-root `artifacts/` is never staged.
- Never stage or commit anything under `.claude/` except `.claude/settings.json`. Edit `src/superclaude/` and run `make sync-dev` instead.
- Pull requests only through `/sc:pr-submit --monitor 3`, run by a person-typed line in an ordinary top-level session; the repository for every gh call is `IronbellyOrg/IronClaude`. Never interact with `SuperClaude-Org/SuperClaude_Framework`; never pass Orca `--issue` or `--pr` link flags for this repo.
- A worker or launched agent never merges, never pushes to master or main, and never writes to an issue, a label, a Project or ClickUp. Only the coordinator does, from the result file.
- Owner approvals are given in chat or by a dashboard response, never through files. Nothing is pushed, merged or posted without the owner's go.
- Never hardcode `src/superclaude/` paths in installed primitives (commands, skills, agents, hooks, core files).
- Worktrees are created only through Orca with an agent; do not use the EnterWorktree tool or `git worktree add`.
- Print full absolute file paths when listing files in chat (owner rule 2026-11-16).
- Output style: plain English, DONE / NEXT table first or last as the style defines, one question at a time with an answer line for each option.

## 11. Ordered next steps

1. Coordinator reads /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/issues/942/result.md (partial) and the report, then decides Option A or B in section 9 with the owner in chat.
2. If Option A: someone authorized runs D1-D8 on a disposable session and saves the JSON under a new folder in .dev/troubleshoot/ (for example .dev/troubleshoot/issue-942-captures/).
3. Re-run step 1 (`/sc:troubleshoot ... --fix --context .dev/issues/942/issue-summary.md --scope src/superclaude/core/WORKER-CONTRACT.md`) with the captured files named in the issue description or `--context`; this uses patch round 2 of 3 in .dev/troubleshoot/diagnosability-rounds.json.
4. If that report is `success`, accept the offered plan route and print the `/sc:implement <plan path>` line; stop at "Waiting for approval". A person approves only by running that line in the session.
5. After approval: `/sc:implement` edits src/superclaude/core/WORKER-CONTRACT.md and tests/skills/test_worker_contract.py; then `make sync-dev` if any `.claude/` copy is affected (the contract is a core file reaching ~/.claude through `superclaude install`), `uv run pytest tests/skills/test_worker_contract.py`, the full suite, lint, `make verify-sync`. No commit, push or `/sc:pr-submit` by the agent.
6. Write the final result.md again (three lines) at the end of the run.
