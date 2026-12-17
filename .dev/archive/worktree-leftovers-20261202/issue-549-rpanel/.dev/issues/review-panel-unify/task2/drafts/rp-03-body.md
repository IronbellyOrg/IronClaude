<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** This is step 3 of 14 in a strict order under parent #PARENT (the one Review Panel issue that unifies #549 and #520); proven tasklist experiment designs are not listed anywhere, and evidence for them may be lost (see #890). **Build the inventory: one row per experiment after commit `6c0984326`, classed proven, not proven or untested, with an evidence path. Post results here and on #PARENT only; never on #550.** Nothing here is built yet. This issue does #550's inventory work; #550 itself is linked and is never claimed, commented, edited or closed. It does not absorb 550 AC3.

**Decisions: 0 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do. N/A: no open decision for this step.

*Written 2026-12-01 by the Task 2 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-01 07:52 UTC), INFERRED (reasoned from verified facts or from the Task 1 reports, which were not re-read), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: One row per experiment after `6c0984326`, class proven / not proven / untested, with an evidence path.
- G2: Record Recipe Ledger and Sweep Sheet as not adopted (PR #873) and the caveats of #890.
- G3: Post the class counts on #RP3 and a summary on #PARENT.
- N1: Do not absorb 550 AC3 (naming the durable place); that needs the plan and belongs to RP-4. Never post results on #550.
- N2: Do not edit the evidence folders of PRs #873, #886, #940; read only.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | #550 is open and, until the owner's move is made, a sub-issue of #549 | VERIFIED (volatile) | `gh issue view 550 --repo IronbellyOrg/IronClaude --json state,title` |
| F2 | Commit `6c0984326` is in the history of integration | UNVERIFIED | `git merge-base --is-ancestor 6c0984326 origin/integration && echo IN_INTEGRATION` |
| F3 | PR #873 (tasklist branch, Recipe Ledger not adopted) and PR #886 (wonsol evidence) are the evidence PRs | INFERRED from Task 1 | `gh pr view 873 --repo IronbellyOrg/IronClaude --json state,mergedAt` |
| F4 | `origin/integration` was at commit `a84c7af6f` when this draft was written; the base branch of every child is `integration` | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |
| F5 | `.claude/*` is gitignored, so G-A must start with `make sync-dev` | VERIFIED | `sed -n 127p .gitignore` (prints `.claude/*`) and `sed -n 127,131p .github/workflows/test.yml` |

## What was tried

- **Tried and wrong.** Task 1 (impact report on #549, section 2, AC6 and AC7) found the tasklist branch fully in integration and #890 reporting lost files (INFERRED; #890 UNVERIFIED by search). The old deadline "inventory before the tasklist worktree is deleted" has passed; it is dropped as stale.
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** One inventory record file under `.dev/`, with a `test -e` check over every evidence path. Size M (INFERRED), diff under 400 changed lines. **Drawback:** Some evidence is lost already; those rows are marked "lost", not guessed. **Rollback:** Revert the one PR; the record is a new file.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: .dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md (new; folder and name chosen by this draft, INFERRED); keep the diff under 400 changed lines (INFERRED estimate).
- Do not edit the tier file or panel templates (unless this step names them), reflect contract 1.9.0 stable fields, `tests/cli/reflect/test_verdict_mapping.py` expectations, Wave 4R code, or evidence folders from PRs #873, #886, #940.
- Related issues and pull requests:
  - #550 (open): linked, never claimed or commented; its fate is card D10.
  - #890 (open, linked only): evidence defects.
  - PR #873, #886, #940 (merged): evidence sources, read only.
  - #PARENT (open): the parent; this is step 3 of 14, blocked by #RP2.

## Done when

- [ ] Every evidence path in the inventory exists or is marked "lost": run a `test -e` loop over the path column of .dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md; no blank row.
- [ ] Class counts (proven, not proven, untested) are posted on #RP3 and summarized on #PARENT, and nothing was posted on #550.
- [ ] G-A baseline gate passes (run in this order):
  - `make sync-dev`
  - `make verify-sync`
  - `make lint`
  - `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`
  - `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`
  Expected: no drift from `make sync-dev` or `make verify-sync`; `make lint` clean; pytest zero failures and zero errors; the `grep -c` line prints at least 38; plus RP-1's contract test once it exists. A failure on clean integration is checked against RP-1's record: pass means no new failures against that record.
- [ ] Tests, lint and sync pass (the G-A run above, output posted on #RP3). Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The last comment on #RP3 states what changed (PR link), the gate output with the integration commit, which old items it closed (for example "520 AC3") and anything that changes a later step.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing here is built yet. This issue does #550's inventory work; #550 itself is linked and is never claimed, commented, edited or closed. It does not absorb 550 AC3. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. Previous child closed with its gate output: `gh issue view NUM_RP2 --repo IronbellyOrg/IronClaude --json state,closedAt`: expect `CLOSED` and a last comment carrying its gate output; anything else means stop.
2. Its PR merged into integration: `gh pr view <PR number in the last comment of NUM_RP2> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit` then `git fetch origin` and `git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION`: expect `MERGED`, `baseRefName` `integration`, and `IN_INTEGRATION` printed. Any other output means stop.
3. Cards this step needs are answered on #PARENT: N/A: this step needs no card.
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
  - Do not edit evidence folders from PRs #873, #886, #940.
  - Do not post results on #550.
  - Claim one sub-issue at a time with `/sc:issue --claim <N>`; never claim this step while the step before it is open (the blocked-by link enforces this).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether commit `6c0984326` is reachable. #890's claims about lost files. Which experiments exist until the inventory is built.

## [/AGENT]

<!-- issue-template: standard -->
