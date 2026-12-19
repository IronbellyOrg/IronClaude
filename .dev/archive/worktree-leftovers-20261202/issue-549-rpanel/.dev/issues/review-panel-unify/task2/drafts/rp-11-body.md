<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** This is step 11 of 14 in a strict order under parent #PARENT (the one Review Panel issue that unifies #549 and #520); the workflow Wave 4 reaches reflect with default flags only, so it never reaches the panel engine. **Under D2-a, make Wave 4 pass the engine flag to reflect; do not start before D2 is answered on #PARENT. Under D2-b or D2-c this step closes as not planned, naming the owner's answer.** Wave 4 records `reflect_status` and `reflect_report_path` and stays advisory; quick depth passes `--depth quick` (PR #969, merged).

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D2 | How does workflow reach the panel? | `D2-a`: Wave 4 passes the engine flag to reflect (still through reflect, still advisory). `D2-b`: reflect defaults only; 520 AC4 recorded as not covered until reflect's default changes. `D2-c`: leave it (do nothing; RP-11 closes as not planned). | `D2-a`, because workflow reaches the panel only through reflect today (`sc-workflow-protocol/SKILL.md:91`) (Agent triage) | OPEN. Answer on the parent #PARENT, card D2. Blocks RP-11, RP-12 workflow leg. |

*Written 2026-12-01 by the Task 2 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-01 07:52 UTC), INFERRED (reasoned from verified facts or from the Task 1 reports, which were not re-read), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Under D2-a, Wave 4 passes the engine to reflect; still advisory; Wave 4R untouched (#903).
- G2: Quick depth keeps its merged behavior.
- N1: Do not edit `scripts/remediate.py` or `refs/remediation.md` (Wave 4R, PR #903). Wave 4 never edits the plan.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The workflow calls `/sc:reflect --mode pre` with defaults at `SKILL.md:91` | VERIFIED | `sed -n 91p src/superclaude/skills/sc-workflow-protocol/SKILL.md \| cut -c1-200` |
| F2 | PR #969 merged | VERIFIED (volatile) | `gh pr view 969 --repo IronbellyOrg/IronClaude --json state,mergedAt` |
| F3 | The workflow test file exists | VERIFIED | `ls tests/commands/test_workflow_command.py` |
| F4 | `origin/integration` was at commit `a84c7af6f` when this draft was written; the base branch of every child is `integration` | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |
| F5 | `.claude/*` is gitignored, so G-A must start with `make sync-dev` | VERIFIED | `sed -n 127p .gitignore` (prints `.claude/*`) and `sed -n 127,131p .github/workflows/test.yml` |

## What was tried

- **Tried and wrong.** Task 1 (impact report on #520, section 2) found 520 AC4's recording half done (PR #903) and its reach half open (INFERRED).
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** One prompt change in the workflow skill plus tests. Size S (INFERRED), diff under 150 changed lines. **Drawback:** Passing `--t2-engine panel` before D3 changes anything is only useful if reflect accepts it (RP-10). **Rollback:** Revert the one PR.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: src/superclaude/skills/sc-workflow-protocol/SKILL.md; src/superclaude/commands/workflow.md (only if it documents the flag); tests/commands/test_workflow_command.py; keep the diff under 150 changed lines (INFERRED estimate).
- Do not edit the tier file or panel templates (unless this step names them), reflect contract 1.9.0 stable fields, `tests/cli/reflect/test_verdict_mapping.py` expectations, Wave 4R code, or evidence folders from PRs #873, #886, #940.
- Related issues and pull requests:
  - PR #903, #969 (merged): Wave 4R and quick depth.
  - #520 (open): AC4 moves here.
  - #PARENT (open): the parent; this is step 11 of 14, blocked by #RP10.

## Done when

- [ ] `reflect_status` and `reflect_report_path` are still recorded; Wave 4 never edits the plan; the engine flag passed matches card D2: `uv run pytest tests/commands/test_workflow_command.py -q`.
- [ ] Under D2-b or D2-c: this issue closed as not planned with the owner's answer named, no file changed.
- [ ] G-A baseline gate passes (run in this order):
  - `make sync-dev`
  - `make verify-sync`
  - `make lint`
  - `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`
  - `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`
  Expected: no drift from `make sync-dev` or `make verify-sync`; `make lint` clean; pytest zero failures and zero errors; the `grep -c` line prints at least 38; plus RP-1's contract test once it exists. A failure on clean integration is checked against RP-1's record: pass means no new failures against that record.
- [ ] Tests, lint and sync pass (the G-A run above, output posted on #RP11). Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The last comment on #RP11 states what changed (PR link), the gate output with the integration commit, which old items it closed (for example "520 AC3") and anything that changes a later step.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Wave 4 records `reflect_status` and `reflect_report_path` and stays advisory; quick depth passes `--depth quick` (PR #969, merged). Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. Previous child closed with its gate output: `gh issue view NUM_RP10 --repo IronbellyOrg/IronClaude --json state,closedAt`: expect `CLOSED` and a last comment carrying its gate output; anything else means stop.
2. Its PR merged into integration: `gh pr view <PR number in the last comment of NUM_RP10> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit` then `git fetch origin` and `git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION`: expect `MERGED`, `baseRefName` `integration`, and `IN_INTEGRATION` printed. Any other output means stop.
3. Cards this step needs are answered on #PARENT: `gh issue view NUM_PARENT --repo IronbellyOrg/IronClaude --json body,comments`: cards D2 must show an Owner answer with date and words in the settled table; an agent pick is not an answer. If a needed card is unanswered, stop and ask the owner.
4. Open PRs that move gate inputs: `gh pr view 953 --repo IronbellyOrg/IronClaude --json state` and `gh pr view 951 --repo IronbellyOrg/IronClaude --json state`: both were OPEN on 2026-12-01; if one merged, re-run G-A on fresh `origin/integration` before claiming.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Case bans:
  - Never claim, comment on, edit or close #550 (only the close the owner grants under card D10-a).
  - No comment and no dependency edge on #877, #733, #734, #890 or any other linked issue.
  - No deletion of a worktree or branch without the owner's typed go.
  - Rebase onto `origin/integration` before pushing; edit `src/superclaude/`, never `.claude/` (run `make sync-dev`).
  - Open the PR only through `/sc:pr-submit --monitor 3`; pass `--repo IronbellyOrg/IronClaude` on every `gh` call; no Orca `--issue` or `--pr` flags; no other repository.
  - Do not edit Wave 4R code (`scripts/remediate.py`, `refs/remediation.md`).
  - Claim one sub-issue at a time with `/sc:issue --claim <N>`; never claim this step while the step before it is open (the blocked-by link enforces this).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether the flag name is exactly `--t2-engine` on the workflow path. Size estimate.

## [/AGENT]

<!-- issue-template: standard -->
