# Next steps for issue 774 (agent plan, 2026-12-08)

Base: origin/integration at 199aa3860 (branch ironbelly/issue-774, fast-forwarded). Docs-only scope, no behaviour change.

## What I found is still open

PR 1156 landed almost every text change. I re-read the current files and found:

- Done and visible on disk: live-status header `docs/designs/issue-watcher.md:3` (no "never run live", cron `* * * * *` read on 2026-12-03); cadence in `issue-watcher.md:15` and the coder handoff cron block; contract restart rule `src/superclaude/core/WORKER-CONTRACT.md:205-207` (5 restarts, no hourly limit); R19 accepted at `docs/designs/issue-watcher-setup.md:984`; W15 link at `issue-watcher-setup.md:896+` (section 14.1); routing guide and its plugin copy are identical; outward-action wording qualified in `orchestrator-mode.md:11` and the architecture reference.
- Open 1: nothing pins the header and cadence wording. The only watcher docs test (`tests/docs/test_watcher_docs_wording.py`) checks "never run live" is gone, not that the cadence and "no schedule is installed" statements are right. This is why the closeout could not show them fixed.
- Open 2: `make verify-sync` failed locally. CI runs `make sync-dev` first and is green on integration, so the local failure is most likely a stale gitignored `.claude/` copy, not a real drift. I will confirm this, not assume it.
- Open 3: the full-suite and lint evidence from 2026-12-03 sits in an untracked-at-the-time log (`post-rebase-checks.log`, staged) and ends with the verify-sync error. A fresh green run is needed.

## Steps (3 tasks, so no /sc:workflow)

1. Confirm verify-sync is only a stale local copy.
   - Command: `make sync-dev && make verify-sync`.
   - Shown by: verify-sync exits 0. If it still fails, I read the first drift line and report it to the coordinator before changing anything. `.claude/` stays unstaged.

2. Pin the header and cadence wording with tests.
   - File: `tests/docs/test_watcher_docs_wording.py`. Add checks that `docs/designs/issue-watcher.md` and `docs/designs/issue-watcher-zero-setup-coder-handoff.md` do not say "no schedule is installed" and do state the `* * * * *` entry read on 2026-12-03 as one host's evidence, and that `docs/designs/issue-watcher.md` header still says `enabled` ships as `false`.
   - Shown by: the new tests pass on the current text, and a temporary revert of the header line makes them fail (checked once by hand, not committed).
   - Text edits only if a check shows a real stale sentence. Allowed: `docs/designs/issue-watcher.md`, `issue-watcher-zero-setup-coder-handoff.md`. Not touched: `issue-watcher-setup.md` runbook (W15 owns it).

3. Acceptance-criteria evidence table.
   - File: `.dev/issues/774/criteria-evidence.md`, one row per acceptance criterion of the issue with file:line or command output.
   - Shown by: every row cites a line I read this session or a command run this session. Any row that cannot be shown stays marked open and goes to the coordinator.

4. Checks, then the pull request.
   - Commands: `uv run pytest tests/docs/test_watcher_docs_wording.py tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py -v`, then `uv run pytest`, `make lint`, `make sync-dev`, `make verify-sync`.
   - Stage `.dev/tasks` and `.dev/issues/774` only; never `.claude/` except `.claude/settings.json`.
   - Open with `/sc:pr-submit --monitor 3 --head ironbelly/issue-774 --base integration`, repo IronbellyOrg/IronClaude. No merge, no issue close.

## Not doing

No runbook rewrite (717 W15), no fixtures, no code behaviour, no cron edits. No relabelling of historical rows in the backlog requirements.

## Open question for the owner

None. If step 3 finds a criterion that is not met in the text, I will send it to the coordinator as a line starting "DECISION NEEDED:" with a recommendation.
