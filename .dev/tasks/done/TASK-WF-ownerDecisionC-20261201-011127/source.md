# Issue 942: owner decision of 2026-11-30 (input for /sc:workflow)

## Decision
The owner chose to turn Claude Code's prompt suggestions OFF for worker sessions (option C): a worker-only settings file written by this repository's claim and start steps into each worker worktree. Owner's words: "Turn suggestions off for worker sessions (promptSuggestionEnabled: false or CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false)" and, choosing the place, "C".

## What to plan (a plan only; no code edit)
1. Write `.claude/settings.local.json` into a worker worktree with `promptSuggestionEnabled` set to `false` and an `env` entry `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `false`. Merge into an existing file; never overwrite other keys; keep the file valid JSON; write it with a temp file and an atomic rename. The file must stay untracked (`.claude/` is gitignored except `.claude/settings.json`; check `.gitignore` and never stage it).
2. Where: the worktree step of `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (the step that creates or reuses `issue-<N>` and copies the claim folder in, before any agent starts), so it covers both the claim launch and the coordinator start path (`worktree` step, then `worker-start --worktree path:`). Also decide whether `/home/coder/.claude/WORKER-CONTRACT.md` needs one line saying a coordinator that starts a worker in a worktree it did not prepare must prepare it the same way (workers in worktrees not made by that step are not covered).
3. Do NOT edit `~/.claude/settings.json` (the owner's own sessions keep suggestions) and do NOT edit the `ccsession-orca` wrapper (it belongs to the Coder image).
4. Keep the contract rule "send nothing when unsure" for person sessions; this change does not remove it.
5. Tests: unit tests for the writer (new file, merge, existing keys kept, invalid existing JSON handled safely without data loss, idempotent re-run, atomic write, file stays untracked); a test on the worktree step that the file exists before the agent starts. Live check to put in the plan: start a fresh disposable session in a prepared worktree and read its screen with `orca terminal read --terminal <handle> --screen --json`; the earlier capture D1 shows a fresh unprepared session reads `❯ Try "refactor ccsession"`, so a prepared session should read a bare `❯`. Also a session after a multi-step turn should show no suggestion text.

## Facts from the official docs (code.claude.com, read 2026-11-30 by the coordinator)
- `promptSuggestionEnabled` is a documented settings key, allowed in any of user, project, local and managed settings files. It hides the grey prompt suggestions.
- `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION`: "Set to `false` to turn off prompt suggestions ... Takes precedence over the `promptSuggestionEnabled` setting". Off values: `0`, `false`, `no`, `off`, any casing.
- Two kinds of grey text: the startup example from git history, and next-prompt suggestions after a response. NOT verified: whether one switch removes both; the live check above settles it.
- Docs say suggestions are off by default in sessions that do not fetch feature flags (third-party provider or gateway); our sessions show them anyway, so do not rely on the default.
- Not verified: the setting's default value and complete allowed values (the docs page was truncated).

## Constraints and overlap
- Issue 949 (open, plan approved) also edits `orca_worktree.py` (its Tasks 10 to 12, the `enforce` subcommand and Wave 8). Name the overlap in the plan and state the order: this change goes after 949's pull request, or in a separate function that does not touch the same lines.
- Workers already running (468, 942, 949, 950) keep suggestions until restarted; say so in the plan.
- Evidence for the diagnosis: `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/SUMMARY.md`.
- No commit, push or pull request. Stop at the plan approval step.

## Regeneration: findings of the review of the first plan (cycle 1)

The first plan, TASK-WF-ownerDecisionC-20261130-204000, was reviewed at Tier 2 (report: `.dev/reflect/pre-ownerDecisionC-20261130204644/REPORT.md`, merged findings: `.dev/reflect/pre-ownerDecisionC-20261130204644/adversarial/merged-reviewer-findings.md`). It had 2 blocking, 6 HIGH-labelled and 11 Medium findings, so the route is regenerate. The new plan fixes these two blocking findings:
- MF-01: the live check must read the screen of a fresh session BEFORE any prompt is sent (an unprepared session also reads a bare `❯` after one finished turn, so a read after a turn cannot show that the startup text is gone), then again after a multi-step turn, and must pair the prepared session with an unprepared control session. Whether `orca agent launch` can start without `--prompt` is UNVERIFIED.
- MF-02: the check that nothing outside the repository was edited must be observable: a checksum of `~/.claude/settings.json` and of the installed `~/.claude/WORKER-CONTRACT.md` before and after, since `git diff --name-only` lists repository paths only.

The new plan also does not repeat these Medium findings of the first plan: the rewrite of an existing settings file forced mode 0644 (keep the old mode); "never raises" named only OSError (a non-UTF-8 file, ValueError and RecursionError must also be refused); the untracked guarantee relies on this repository's ignore rule (state it as a decision); a bad `worktree.json` could aim the writer at the main checkout (refuse it); the both-warnings test path was unnamed; the call's indent level in `finish()` was unstated; the contract bullet stated an unverified result and narrowed the input veto; the atomic-write test could not tell a rename from a copy; the test run list omitted consumer tests; the "continue before 949 merges" premise had no evidence; and the new `claim.md` paragraph would have separated a colon from its table.

## Revision 1

- Replaces package: TASK-WF-ownerDecisionC-20261130-211000 (archived under .dev/tasks/archive/TASK-WF-ownerDecisionC-20261130-211000/)
- Review report: .dev/reflect/pre-ownerDecisionC-20261130211708/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-ownerDecisionC-20261130-213517 (archived under .dev/tasks/archive/TASK-WF-ownerDecisionC-20261130-213517/)
- Review report: .dev/tasks/archive/TASK-WF-ownerDecisionC-20261130-213517/artifacts/rereview-1/re-review-card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
