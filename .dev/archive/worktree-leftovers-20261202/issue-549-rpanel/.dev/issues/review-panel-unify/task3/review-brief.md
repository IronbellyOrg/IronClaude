# Review brief: Task 3 drafts (independent review)

You are an independent reviewer. You did not write these drafts. Find concrete defects; do not confirm the work. Return PASS or FAIL. A zero-finding result is valid if you say what you checked.

## Requirements the drafts must meet (from the owner's go, 2026-12-01)

Repo IronbellyOrg/IronClaude only. Decision being enacted: card D1 of #992 = `D1-a` (keep findings-v1 as the shared core), with the owner's condition: "D1-a with the caveat that the recommendations and findings are pursued": one end-state core finding format and a file-aware ledger, so the engine can later serve code review, Decide and adversarial debate.

Hard rules: plain English; no em or en dashes; never decide an owner-only choice (put it as an open card with a recommendation in the owning issue); never write the literal strings `sc:issue:claim` or `sc:issue:accuracy-check`; no writes planned on #550, #549, #520, #487, #877, #733, #734, #890; verify code facts against `origin/integration`; mark anything unverified UNVERIFIED.

1. Four follow-up issues, each a filled copy of the 921 Standard template (every section filled, no placeholders except `{{F1}}`-style number tokens, closing marker `<!-- issue-template: standard -->` last). Title prefix "[Review Engine]". None is a sub-issue of #992 and none joins #992's close rule.
   - F1: Phase 2, code review (pr-submit, implement QA, auggie-review) on the shared core, with the file-aware ledger `ledger/2` (path-aware spans, multi-file merge, path-aware same_defect).
   - F2: Decide as a required engine module (owner direction 2026-11-27): the engine edits the Decide spec proposes (lift `verify_cmd._check`, add a lens tuple entry). Link the spec's owner decision 10 rather than deciding it.
   - F3: Adversarial debate as an engine merge strategy (reflect's legacy debate and sc-adversarial-protocol as inputs).
   - F4: Parser consolidation: one parser; v2 stops importing private v1 names; reflect-only fields become an extension of the core format.
   - Proposed blocked-by edges, marked INFERRED in the body: F4 by #1002; F1 and F3 by #1009; F2 by #1002.
2. Additive edits to existing children (keep the Standard structure and every existing item):
   - #1001 RP-4: the plan must contain a Convergence section naming the end-state core finding format (v1 shared fields, round memory, optional validated citations, lens, reflect-only extension fields), the fate of each of the 7 v2 fields (self_confidence and channel have no consumer today), the 4 v1/v2 rule differences and where they are reconciled (RP-5), ledger/2 and its owner (F1), parser consolidation and its owner (F4). Plus a Gate P box: the plan fails review if that section is missing or relies on an unanswered card.
   - #1002 RP-5: citation validation in the core (cli/review), and one grading statement reconciling the 4 rule differences, each with a test (anchor optional when citations exist; prior lines refused; an empty block needs coverage proof; reflect_category forces MAJOR=blocking). Keep the existing "Reflect diff is empty" check.
   - #1006 RP-9: telemetry records the finding format, parser and ledger schema each run used; old records still validate.
   - #1009 RP-12: the cross-caller test asserts both callers parse through the core model and obey the grading statement.
3. #992 body edits, small (body limit 65,536 characters):
   - S9 row: add the owner's condition (date 2026-12-01, words "D1-a with the caveat that the recommendations and findings are pursued") and point to RP-4/5/9/12 and F1 to F4.
   - Out-of-scope line: replace "PR review as a future caller (no code, no owner)" and "the Decide module (a note recorded outside the repo, no issue; unverified)" with links to F1 and F2, and add F3 and F4.
   - Check line: "Does it keep D1 to D12 `OPEN` and never call a pick "decided"?" becomes "Does it keep every unanswered card `OPEN` (D2 to D12 today), record an answered card only with the owner's date and words, and never call a pick "decided"?".
   - Counts stay 11 open, 1 answered.
   - One new #992 comment summarising the findings behind the condition (substance in the comment, because the local evidence file is not in the repo).

## Inputs (read these yourself)

- Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/findings-v1-v2-cycles.md` (sections 5 to 9).
- Template: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task2/src/issue-921.txt`, lines 389-463 (Template T1 "Standard"). The children reword the header comment's marker sentence; that rewording is intended.
- Live bodies as of 2026-12-01: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task3/live/{992,1001,1002,1006,1009}.body.md` and `live/917.json` (the Decide issue; its comment part 2 holds the Decide spec's decisions 8, 9 and 10).
- The 2026-11-11 design: `.dev/brainstorms/20261111T182026-reflect-tier2-panel-replacement/merged-requirements.md` (O-5 at lines 342 and 553).
- The Decide spec (local, not in the repo): `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md`, lines 385-396 and 517-528.
- Code: use `git show origin/integration:<path>` in `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel` (run `git fetch origin` first). Key paths: `src/superclaude/cli/review/{findings.py,findings_v2.py,ledger.py,merge_cmd.py,verify_cmd.py,cluster.py,card_convert.py,manifest.py}`, `src/superclaude/skills/{sc-pr-submit-protocol,sc-implement-protocol,sc-auggie-review-protocol,sc-reflect-protocol,sc-adversarial-protocol}/`.

## Drafts to review

`/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task3/drafts/`: `titles.tsv`, `f1-body.md` to `f4-body.md`, `1001-body.md`, `1002-body.md`, `1006-body.md`, `1009-body.md`, `992-body.md`, `992-comment.md`. Compare each child and #992 draft with its live body (`diff live/N.body.md drafts/N-body.md`) to see the edits. `{{F1}}` to `{{F4}}` are number tokens filled after the issues are created.

## Grading

A finding is **Blocking** only if (Decision) correcting it changes a named decision, required behaviour, acceptance check or quoted number; or (Missing) a required item above is absent in substance; or (Safety) following the text would act outside the declared scope (for example a write on a forbidden issue, or an agent deciding an owner-only choice). Say which, name the affected item and give the evidence (file and line, or command output). Everything else is Medium (real but non-blocking) or Note (form only); those never fail the review. Check every code fact a draft tags VERIFIED by running its re-check command against `origin/integration`.

## Output

Write your report to `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task3/review-r{{ROUND}}.md`. Create it first as a stub with these headings, then fill each in place: `# Review r{{ROUND}}`, `## Verdict` (PASS or FAIL), `## Blocking findings`, `## Medium findings`, `## Notes`, `## What I checked`. Do not edit any draft and do not write to GitHub. Return only the report path.
