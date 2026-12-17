# Review brief: moving #1040 to #1043 onto the new Standard template

You are an independent reviewer. You did not write these drafts. Find concrete defects; do not confirm the work. Return PASS or FAIL. A zero-finding result is valid if you say what you checked.

## Requirement (owner, 2026-12-01)

Issues #1040, #1041, #1042 and #1043 on IronbellyOrg/IronClaude were filed on the older Standard template text (from issue 921). The owner asked to redraft all four onto the Standard template that merged into `origin/integration` at 21:19 UTC (commit `d5a99a088`, file `src/superclaude/core/ISSUE-STANDARD.md`), then post after the owner's go. The redraft must:

1. Follow the new template: every heading, the new header comment (with one intended change: the sentence about the literal markers is reworded so the literal strings `sc:issue:claim` and `sc:issue:accuracy-check` never appear), a **Priority.** line with exactly one of Urgent, High, Medium or Low and a reason naming the template's trigger, the **Steps** bullet with ordered "Step N:" lines naming files or components, an **Effort:** entry or its N/A form, and a Done-when box naming a test that fails without the change and passes with it. Priority, the plan and Done when are never N/A.
2. Change nothing else of substance: every other part of each live body stays as it is (decision cards, facts, goals, allowed files, bans).
3. Plain English, no em or en dashes; claims tagged VERIFIED, INFERRED or UNVERIFIED; no new unverified claim stated as fact.
4. The Priority picked must match the template's triggers given the facts in each body (the owner will see it with the go request).

## Inputs

- New template: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task3/redraft/ISSUE-STANDARD.origin-integration.md` (also `git show origin/integration:src/superclaude/core/ISSUE-STANDARD.md` in `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel` after `git fetch origin`).
- Live bodies as posted: `redraft/{1040,1041,1042,1043}.live.md`.
- Redrafts: `redraft/{1040,1041,1042,1043}-body.md`. Use `diff redraft/N.live.md redraft/N-body.md`.
- Code, for any new claim in the Steps or failing-test boxes: `git show origin/integration:<path>` (for example `src/superclaude/cli/review/findings.py`, `findings_v2.py`, `verify_cmd.py`, `ledger.py`, `merge_cmd.py`).

## Grading

Blocking only if (Decision) correcting it changes a named decision, required behaviour, acceptance check, priority or quoted number; (Missing) a required template part is absent in substance; or (Safety) the text would act outside its scope (for example a write on GitHub, or deciding an owner-only choice). Name which, the affected item and the evidence. Otherwise Medium or Note; those never fail the review. In particular check that each "fails without the change" claim is actually true against `origin/integration`.

## Output

Write `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task3/redraft/review-r{{ROUND}}.md`. Create it first as a stub with headings `# Redraft review r{{ROUND}}`, `## Verdict`, `## Blocking findings`, `## Medium findings`, `## Notes`, `## What I checked`, then fill each in place. Edit no draft, write nothing to GitHub, commit nothing. Read-only `gh` calls must pass `--repo IronbellyOrg/IronClaude`. Return only the report path and the verdict word.
