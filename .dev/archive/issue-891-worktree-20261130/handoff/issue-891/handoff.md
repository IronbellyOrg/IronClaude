# Handoff: issue 891 session (written 2026-11-30)

Written at the request of the coordinator COORD-IronClaude, authorized by the owner in chat on 2026-11-30. This session is replaced by a new one. Nothing in this file was changed in code, GitHub or ClickUp; it only records state.

## 1. Goal and the issue's GitHub state

- Issue 891: "[FEATURE] Add Implement Status to the trigger and claim pipeline and move issues through the pipeline". URL: https://github.com/IronbellyOrg/IronClaude/issues/891. State read on 2026-11-30 at 18:52 UTC: OPEN, labels `enhancement` and `issue-watch:trigger`, assignee `ironbelly`.
- The goal: the issue watcher can launch an issue at the new Project Status `Implement`, and the Research, Spec, Plan, Implement, Full, Full Submit and Worktree pipelines move the Project Status step by step, ending at `In review`.
- The work for the issue is merged (two pull requests below). The issue is still open. Whether to close it, or what remains, is the owner's decision and was never made in this session.
- Follow-up issue 943 (OPEN): "claim-status does not check that the issue is open (gap left from issue 891)". Filed in this session; not worked on.

## 2. Branch, worktree, commits, pull requests

- Worktree: `/home/coder/workspaces/worktrees/IronClaude/issue-891` (made through Orca by the coordinator, not by this session). Branch: `ironbelly/issue-891-fup`, HEAD `d50de8e6e5e130248821b8a336d7f17d2aa4f5d9`, pushed to `origin` (the fork `IronbellyOrg/IronClaude`). The checkout has no uncommitted tracked changes. It has six untracked paths, all under `.dev/` (listed in section 4).
- PR 944 (MERGED 2026-11-30T02:49:42Z): "feat: add Implement Status and stepwise Status movement to the issue pipeline (issue 891)". Branch `ironbelly/issue-891`. Merge commit on integration: `ab94754f3`.
- PR 946 (MERGED 2026-11-30T12:11:50Z): "fix: require an approver's Status move to re-arm an Implement claim, and count a same-second claim marker (PR 944 follow-up)". Branch `ironbelly/issue-891-fup`, commit `d50de8e6e`. Merge commit on `origin/integration`: `aa48fb18e`. The owner told the session "Closed and merged" and the session confirmed the merge on GitHub.
- Both PRs targeted the fork `IronbellyOrg/IronClaude`, base `integration`. Nothing was ever pushed to or opened against `SuperClaude-Org/SuperClaude_Framework`.
- This local branch is not rebased on the newer `origin/integration` (which holds `8920e4c9b` and later). No further work is pending on the branch.

## 3. What the work did

PR 944: the Status `Implement`, the previous-Status record (`seen_status`), re-arm of a `claimed` entry (`rearmed`), the `advance` and `claim-status` coordinator verbs, level-none refusal, the design note section 14 in `docs/designs/issue-watcher-status-pipelines.md`.

PR 946 (this session's last work), two fixes for review findings that arrived after PR 944's round cap:

1. Codex security finding: a person's move to Implement re-armed an already claimed, approved issue even when the person was not an allow-listed approver. Now `cycle._rearm` reads the issue's `ProjectV2ItemStatusChangedEvent` items (`github.status_events`, `predicates.StatusEvent`) and re-arms only when the newest event of the configured Project is a non-automated move to Implement by a `User` whose database id is an approver. Otherwise the new closed skip reason `implement_mover_unauthorized` (65 audit reasons, was 64); an unreadable read ends `events_unreadable`. Scope is the re-arm path only.
2. Augment finding: the re-arm time is stored in whole seconds, so `_hit` now compares a claim marker `>=` the re-arm time instead of `>`.

Files changed (all under the worktree): `src/superclaude/cli/issue_watch/{audit,cycle,github,predicates}.py`; `tests/issue_watch/{conftest,test_audit,test_cycle,test_github,test_predicates,test_security_invariants}.py`; `docs/designs/issue-watcher-status-pipelines.md` (sections 14.2 and 14.6).

## 4. Files that matter (absolute paths)

- Plan that was executed and archived: `/home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/tasks/done/TASK-WF-followUpToMerged-20261130-030950/` (plan, `source.md`, `progress.md` ledger, `return-contract.yaml`, `artifacts/` with `t1-test.log` to `t6-regression.log`, `retries/T1..T6/` with saved review prompts and notes).
- Superseded first plan, archived: `/home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/tasks/archive/TASK-WF-followUpToMerged-20261130-025728/`.
- PR 944 plan, archived done: `/home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/tasks/done/TASK-WF-issueSummary-20261126-212655/`.
- Pre-execution review of the follow-up plan (REPORT, reviewer cards, adversarial merge, re-review): `/home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/reflect/pre-followUpToMerged-20261130030500/` (untracked).
- PR monitor run logs (gitignored): `/home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/pr-monitor/pr-946-*/monitor-run-946.jsonl` and `.dev/pr-monitor/pr-944-20261129T220421Z/monitor-run-944.jsonl`.
- Issue working files (untracked): `/home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/issues/891/`.
- Other untracked `.dev/` paths that this session did not create and did not touch: `.dev/brainstorms/20261126-coordinator-ledger-db/`, `.dev/reflect/pre-issueSummary-20261126180855/`, `.dev/reflect/pre-issueSummary-20261126182725/`, `.dev/reflect/pre-issueSummary-20261126191132/`.
- Design note: `/home/coder/workspaces/worktrees/IronClaude/issue-891/docs/designs/issue-watcher-status-pipelines.md`.

## 5. Decisions and the owner's words

I have only these owner messages in this session, quoted exactly: "Yes to all" (file the `claim-status` follow-up issue and commit; done as issue 943), "Yes" (open the PR; PR 944), "Apply" (apply three verified troubleshoot fixes), "Merged.  Create new branch, fix both findings in follow up pr" (the follow-up PR 946), "Closed and merged" (2026-11-30, after PR 946). Earlier: "Check". The earlier turns before this session's summary were not re-read for this file.

Design decisions made by the session, not asked of the owner: the actor rule covers the re-arm path only (stated in the design note); the coordinator's own moves are told apart by the advance marker, not the actor, because the coordinator and the watcher share one `gh` login; `>=` is justified because an earlier run's marker cannot share the re-arm second.

## 6. What is verified and what is not

Verified in this session: the focused suites passed at the end (`uv run pytest tests/issue_watch tests/issue_pipeline tests/skills/test_worker_contract.py tests/commands/test_issue_command.py`: 4662 passed), `make lint` and `make verify-sync` passed, `tests/hooks/test_launch_level_observations.py` shows the ship gate `GOVERNED_LEVELS_ALLOWED = True` untouched; PR 946's Augment and Codex reviews were clean and all 6 CI checks passed; GitHub shows both PRs merged.

Not verified: nothing was tried against a live issue or Project (all tests use fake `gh` runners). The live field set of `ProjectV2ItemStatusChangedEvent` was not re-checked in this session (the issue text says it was verified on issue 891). Every reviewer in this session ran on Sonnet or Haiku (low model diversity). The ship-gate end-to-end launch of Implement on a real issue has not been observed by this session.

## 7. Anything running, queued or half-done

Nothing is running. The session's background tasks all finished; one monitor (id `bt5pwoe5f`, a wait for reviewers) was reported stopped when the old session ended and is not needed. Nothing is half-done. Temporary files in `/tmp` were removed.

## 8. Open questions and decisions waiting on the owner

None was asked and left unanswered in this session. Things the owner may want to decide (these are suggestions, not asked questions):

- Close issue 891, or keep it open for the remaining work? Yes: the issue is closed (for example through `/sc:closeout`). No: it stays open.
- File an issue for the four Medium follow-ups left unfixed on purpose in PR 946: (a) operator docs `docs/designs/issue-watcher.md:15` and `docs/designs/issue-watcher-setup.md:181` still say a person's move re-arms with no approver rule; (b) `docs/designs/issue-watcher-status-pipelines.md` section 14.10 states the per-cycle read count without the new Status events read, and the test helper `_approval_calls` was tightened for it; (c) a refused mover leaves the entry `claimed`, so each cycle repeats two reads for it (call-budget effect not measured); (d) wording notes, including stale line references in design sections 14.2. Yes: an issue is filed with the backlog template. No: they stay recorded only in the PR 946 body and in `.dev/reflect/pre-followUpToMerged-20261130030500/REPORT.md`.
- Issue 943 (`claim-status` does not check that the issue is open) is open and unscheduled.

## 9. Rules in force (CLAUDE.md and the owner's standing rules)

- UV only for Python: `uv run pytest`, `uv run python`; never `python -m`, bare `pip` or `python script.py`.
- Feature branches only; never commit to master or main. `.dev/tasks/` is always staged (`git add .dev/tasks`); never gitignore it or leave it untracked. The project-root `artifacts/` folder is never staged.
- Never stage or commit anything under `.claude/` except `.claude/settings.json`; edit `src/superclaude/` and run `make sync-dev`, then `make verify-sync`.
- PR target is the fork `IronbellyOrg/IronClaude`, base `integration`, never the upstream `SuperClaude-Org/SuperClaude_Framework`. Always `/sc:pr-submit --monitor 3` to open a PR; `gh pr create` only with `--repo IronbellyOrg/IronClaude`. Never pass Orca link flags (`--issue`, `--pr`) for this repo. After opening, verify the URL names `IronbellyOrg/IronClaude`.
- Owner approval is needed before any push, merge, GitHub or ClickUp post, or issue creation; approvals come through chat only (or a dashboard response once shipped), never through a file. A person's "yes" in chat counts; a coordinator relay does not.
- Worktrees are created only through Orca by the coordinator with an agent in them; this session never creates one. Do not use `EnterWorktree`.
- No Artifacts. Never pick Opus automatically.
- When listing files in chat, give the full absolute path.
- Never hardcode `src/superclaude/` paths inside installed primitives.

## 10. Ordered next steps

1. Wait for the coordinator's instruction. This session's assigned work (PR 944 and PR 946) is complete and merged.
2. If asked to continue: first read this file, then `git status` and `gh issue view 891 --repo IronbellyOrg/IronClaude` to see what changed since 2026-11-30.
3. For any new change: start from `origin/integration` on a new branch created by the coordinator through Orca (the old branch `ironbelly/issue-891-fup` is merged and should not be reused), edit under `src/superclaude/`, `tests/`, `docs/`, and open the PR with `/sc:pr-submit --monitor 3`.
4. Possible candidates only if the owner asks: close issue 891; file the follow-up issue for the four Medium items; work issue 943.
