# Issue 773: next steps (agent plan, 2026-12-08)

Source facts, read today: issue 773 body and comments, PR 1203 (merged 2026-12-04, `--prepare` landed), `.dev/issues/773/design.md` section 9.1 (the one live trial), `src/superclaude/skills/sc-issue-protocol/refs/prepare.md`, issues 777 and 722.

## What is really still open (checked, not copied from the closeout list)

| Acceptance criterion | State today |
|---|---|
| Record the answers on which setup items an agent may set and under which login | Clay's answer is recorded (2 Dec comment on 773: four writes yes, `Approved` stays with a person; login "accepted for now" via issue 722). The second person's own answer is NOT recorded anywhere. |
| Define where Project and field ids come from | Done in PR 1203 (defaults map, watcher-config cross-check, field and option ids read live). |
| One command does the permitted setup | Done in PR 1203, tested with fake GitHub replies. NOT yet tried against live GitHub (design section 9.1). |
| Command stops before `Approved` | Done in PR 1203 (tests pin it). |
| Small review of the whole chain | Clay's 2 Dec comment folds it into issue 777 (still OPEN, Ryan maps the chain). It must not be done twice here. |
| Known follow-up from the PR 1203 body | Open: later claim gates test the literal `--pipeline none`, so `--claim --prepare` with no `--pipeline` (level none) can be read as still creating a worktree. |

## Steps

1. **Fix the level-none wording gap (code).**
   - Files: `src/superclaude/skills/sc-issue-protocol/SKILL.md` (Wave 6/7/8 lines), `refs/claim.md` (Wave 6 step 4, Waves 7 and 8, Final output items 1 and 3), `commands/issue.md`, then `make sync-dev`.
   - Change: say once that a claim with `--prepare` and no `--pipeline` runs at level none and every "unless `--pipeline none`" gate applies to it too.
   - Show it: a new test in `tests/skills/test_issue_protocol.py` that fails if any of those gates names only the literal flag; `uv run pytest tests/skills tests/commands`, `make lint`, `make verify-sync`.

2. **Run the one live trial (design section 9.1) and record what GitHub did.**
   - Command: the `/sc:issue --create ... --prepare --prepare-status research --prepare-level worktree` run from design section 9.1, on one throw-away test issue in IronbellyOrg/IronClaude, then the repeat run (expect zero writes, four `already:` lines).
   - Show it: read back from GitHub with `gh` and GraphQL (not from the command output) the assignee, label, Status, Pipeline, and that `Approved` is unset; save the output to `.dev/issues/773/live-trial.md` with the login and its roles, whether the issue reached the Project by itself, and any `not set` lines. This answers open question 3 (can a login without admin rights make the writes).
   - Close the test issue afterwards (it is mine, created only for this). No model cost beyond the session; no budget cap applies.
   - If a write is denied, that is a recorded result, not a failure of the plan.

3. **Record the results on issue 773 and settle the two remaining criteria.**
   - Post one comment on issue 773 (marker `<!-- sc:773:trial-and-answers -->`): the live trial result, the status of the second person's answer (see decision below), and that the whole-chain review lives in issue 777 and is not repeated here. Only after the coordinator confirms the wording.
   - Show it: `gh issue view 773 --comments` shows the comment; the PR body lists each criterion with its evidence.

4. **Open the pull request.** `/sc:pr-submit --monitor 3` against IronbellyOrg/IronClaude, base integration, carrying steps 1 and the trial file. Report the PR number to the coordinator. No merge, no issue close.

## Decision needed from the owner

DECISION NEEDED: The second person's answer (the issue says "the owner and Ryan") on the four setup writes and the login is not recorded anywhere, and I cannot invent it. My recommendation: the coordinator asks the owner in chat for one yes or no on the 2 Dec answers (four writes, `Approved` stays with a person, shared login accepted for now), and records the reply on issue 773 as a comment. Yes: the criterion is met and the issue can close after the PR merges. No or a change: I adjust the command to whatever is answered before the PR opens.

## Not in this plan

Adding an issue to the Project (settled: report only), writing `Approved` or a grant row (never), and the whole-chain review (issue 777).
