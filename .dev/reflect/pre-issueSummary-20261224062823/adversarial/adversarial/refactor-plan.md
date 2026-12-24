# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (`variant-1-original.md`)
- Incorporating from: Variant 2 and the invariant probe
- Planned changes: 5
- Risk level: Low (changes review text only; the implementation plan, spec and code are not touched)

The merged output is one findings list (id, grade, claim, citation, which card raised it), not a copy of the base card's layout. Grading rule: Blocking only if correcting it changes a decision, recommendation, required behaviour or acceptance check, a required deliverable or step is missing, or following it is unsafe; a real weakness nothing rests on is Medium; form only is Note.

Paths: PLAN = `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-062634/TASK-WF-issueSummary-20261224-062634.md`; SPEC = `source.md` in the same folder; GUIDE = `docs/designs/issue-watcher-setup.md`; CYCLE = `src/superclaude/cli/issue_watch/cycle.py`.

## Planned Changes (resulting findings)

### F1, Blocking (keep base F1). Raised by: card 1
- Claim: Task 5's acceptance check cannot pass as written. It requires every file the changed guide bullet names to exist in `src/superclaude/cli/issue_watch/`, but that bullet also names `issue-watcher-zero-setup-coder-handoff.md`, which is in `docs/designs/`, and the task does not ask to remove it. Smallest fix: "every function, Python file and reason code".
- Citation: PLAN:91, PLAN:85, GUIDE:875

### F2, Medium (from Variant 2, graded down from Blocking). Raised by: card 2
- Claim: no task runs the full test suite, lint, sync check or an allowed-file review that the issue summary's effort estimate lists. Not blocking: that line is an unmeasured estimate, the acceptance criteria are only the four points, and the planning rules give final checks to the executor. But the executor prefers checks limited to the task's files, so the full suite is not guaranteed. The sync check cannot be affected by these files.
- Citation: SPEC:25, SPEC:56-57, `~/.claude/skills/sc-workflow-protocol/refs/quality-gates.md:22`, `~/.claude/skills/sc-implement-protocol/SKILL.md:155-192`

### F3, Medium (base F4, raised from Note, widened by probe INV-006). Raised by: card 1
- Claim: when a config names the old shared list and has no `owner_account_id`, the report does not drop the account `gh` is signed in as, but the running watcher does. The report can then show a false loss line, miss a gain line, or (with launch-account approval off) show a gain the watcher refuses. The plan's guide wording "who can approve today" is then wrong for that account. The gap in the report existed before this plan. Smallest fix: a qualifying clause in the guide sentence.
- Citation: CYCLE:780 against CYCLE:1277-1279; CYCLE:691-692; GUIDE:132; PLAN:29, PLAN:85

### F4, Medium (new, probe INV-005). Raised by: neither card
- Claim: the sentence Task 5 asks for, "loss lines compare who can approve today with who could with role approval on", is true only for a config with role approval off; the "before" side is always computed with it off. Loss numbers are unaffected. Fix: start with "For a config with roles off". The fault-finder rated this low; the advocates did not debate it.
- Citation: PLAN:85, CYCLE:801-812, GUIDE:232

### F5, Note (base F2, lowered from Medium). Raised by: card 1
- Claim: the issue summary says a person must decide the report's meaning; the plan builds on Decide's high-confidence answer relayed by the coordinator and says it is not an owner decision. A memory note records the owner on 2026-12-24 letting Decide answer such questions, so no confirmation step is missing.
- Citation: SPEC:13, PLAN:23, `.dev/issues/1734/report-decision.md`, `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/decide-answers-live.md`

### F6, Note (base F3). Raised by: card 1
- Claim: the guide bullet Task 5 rewrites cites "line 23" of the handoff document for the scheduled job; the entry is on line 24. The issue asks only for the `dispatch.py` line numbers, so this is outside its scope.
- Citation: GUIDE:875, `docs/designs/issue-watcher-zero-setup-coder-handoff.md:24`

## Also carry into the merged output
A short "Checked and found sound" line: the Task 1 design for old shared list, local list and no list; the Task 2 reorder trials and seeded entry; the five pinned phrases; the comment renumbering. No tests were run by anyone.

## Changes NOT Being Made

| Diff Point | Non-Base Approach | Rationale |
|------------|-------------------|-----------|
| C-001 | Variant 2 graded the missing checks Blocking | Its own advocate withdrew that in Rounds 1 and 2 |
| X-001 | Variant 2: no confirmed blocking defect elsewhere | Withdrawn; F1 stands |
| S-001 | Coverage-audit layout | No effect on any finding |
| A-001 | Raise the fake command runner need | Routine; both advocates: not a finding |

## Risk Summary

| Change | Risk | Impact if Failed | Rollback |
|---|---|---|---|
| F1-F6 | Low | A wrong grade in the review list | Both original cards are kept unchanged |

## Review Status
- [x] Auto-approved (default)
- No separate analytical agent reviewed this plan.
