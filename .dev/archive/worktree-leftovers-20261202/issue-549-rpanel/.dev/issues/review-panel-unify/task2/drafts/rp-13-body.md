<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** This is step 13 of 14 in a strict order under parent #PARENT (the one Review Panel issue that unifies #549 and #520); proven tasklist experiment designs from RP-3 are not recorded, folded in or re-tested under the unified panel. **Read RP-3's inventory first: if no design is proven, close this issue "none proven" with the inventory link and no wait on D7 or D8; otherwise record, fold in and re-test each proven design (G-Q2).** Nothing here is built yet. Results go on #RP13 and #PARENT, never on #550.

**Decisions: 2 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D7 | Who hosts quality evals (G-Q1, G-Q2)? | `D7-a`: the existing hand-run rig now, #487 later. `D7-b`: wait for #487. `D7-c`: no quality evals; owner judgment recorded as an Owner ruling. `D7-d`: no answer (do nothing). | `D7-a`, because #487 has no code yet and the hand-run rig exists (Agent triage) | OPEN. Answer on the parent #PARENT, card D7. Blocks RP-13, G-Q1. Needed only if RP-3 finds a proven design. |
| D8 | Does the headless-Claude backlog rule cover #487 and the live runs here? | `D8-a`: #487 only. `D8-b`: #487, the hand-run rig and reflect live runs. `D8-c`: neither. `D8-d`: no answer; the default applies (do nothing). | none, because this is an owner fact (no pick; Agent triage) (Agent triage) | OPEN. Answer on the parent #PARENT, card D8. Blocks any G-Q run (RP-13, G-Q1); not part of the parent close rule. Needed only if RP-3 finds a proven design. |

*Written 2026-12-01 by the Task 2 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-01 07:52 UTC), INFERRED (reasoned from verified facts or from the Task 1 reports, which were not re-read), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: For each design RP-3 classed proven: record it in the durable place RP-4 named, fold it in by RP-4's route, re-test it against the same 16-defect ground truth with blind judges (G-Q2).
- G2: Post results on #RP13 and #PARENT, never #550.
- N1: Cards D7 and D8 are needed only when a design is proven.
- N2: Closes: (a) "none proven" with the inventory link; (b) as not planned, re-test not run, carried to #487, if D7 is b or c, or D8 is unanswered (when claimed) or answered b, naming the owner's answer or "D8 unanswered on <date>".

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The re-test ground truth is 16 defects and the older 44-defect ledger must be re-graded under the post-#582 rule first | INFERRED from the spec (#550 body, #549 R11) | `gh issue view 550 --repo IronbellyOrg/IronClaude --json body -q .body \| grep -n -i "16" \| head` |
| F2 | Hand-run rig folders exist for the re-test | VERIFIED | `ls .dev/research/346-review-loop-experiments \| head -3` |
| F3 | Reflect reviewer cap is 3, narrower than 7-wide designs | VERIFIED | `grep -n "_REFLECT_MAX_REVIEWERS = " src/superclaude/cli/review/panel.py` |
| F4 | `origin/integration` was at commit `a84c7af6f` when this draft was written; the base branch of every child is `integration` | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |
| F5 | `.claude/*` is gitignored, so G-A must start with `make sync-dev` | VERIFIED | `sed -n 127p .gitignore` (prints `.claude/*`) and `sed -n 127,131p .github/workflows/test.yml` |

## What was tried

- **Tried and wrong.** Task 1 (cross-compare on #549, section 4 R2, R11) found that quality gates were assumed to come from #487, which has no code (INFERRED), so G-Q runs use the hand-run rig under D7-a. A result under the minimum detectable effect is "inconclusive", not "no difference" (#487 body, Why; INFERRED).
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** Record, fold in and re-test per design, or close with a one-line comment. Size M to L (INFERRED), diff under 300 changed lines for the record. **Drawback:** Blind-scored live runs cost money and need D8's answer; an INVALID run (unserved, substituted or unknown served model) is excluded. **Rollback:** Revert the one PR; a design that missed its bar is not adopted.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: .dev/research/review-panel-unify/rp-13-proven-designs-retest.md (new; name chosen by this draft, INFERRED); the durable place and fold-in files RP-4's plan names (list them in the claim comment before any edit); N/A if "none proven"; keep the diff under 300 changed lines (INFERRED estimate).
- Do not edit the tier file or panel templates (unless this step names them), reflect contract 1.9.0 stable fields, `tests/cli/reflect/test_verdict_mapping.py` expectations, Wave 4R code, or evidence folders from PRs #873, #886, #940.
- Related issues and pull requests:
  - #550 (open): linked, never claimed or commented; its fate is card D10.
  - #487 (open, sibling): receives the carried re-test when this closes as not planned.
  - #PARENT (open): the parent; this is step 13 of 14, blocked by #RP12.

## Done when

- [ ] G-Q2: each proven design keeps its recorded effect under the pre-registered rule, bar and minimum detectable effect fixed before any run; a miss is posted on #RP13 and #PARENT.
- [ ] Or "none proven": the close comment links RP-3's inventory with the class counts.
- [ ] Or not planned (D7 is b or c, or D8 is unanswered or answered b): the close comment names the owner's answer or "D8 unanswered on <date>" and says the re-test is carried to #487.
- [ ] G-A baseline gate passes (run in this order):
  - `make sync-dev`
  - `make verify-sync`
  - `make lint`
  - `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`
  - `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`
  Expected: no drift from `make sync-dev` or `make verify-sync`; `make lint` clean; pytest zero failures and zero errors; the `grep -c` line prints at least 38; plus RP-1's contract test once it exists. A failure on clean integration is checked against RP-1's record: pass means no new failures against that record.
- [ ] Tests, lint and sync pass (the G-A run above, output posted on #RP13). Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The last comment on #RP13 states what changed (PR link), the gate output with the integration commit, which old items it closed (for example "520 AC3") and anything that changes a later step.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing here is built yet. Results go on #RP13 and #PARENT, never on #550. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. Previous child closed with its gate output: `gh issue view NUM_RP12 --repo IronbellyOrg/IronClaude --json state,closedAt`: expect `CLOSED` and a last comment carrying its gate output; anything else means stop.
2. Its PR merged into integration: `gh pr view <PR number in the last comment of NUM_RP12> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit` then `git fetch origin` and `git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION`: expect `MERGED`, `baseRefName` `integration`, and `IN_INTEGRATION` printed. Any other output means stop.
3. Cards this step needs are answered on #PARENT: `gh issue view NUM_PARENT --repo IronbellyOrg/IronClaude --json body,comments`: cards D7, D8 must show an Owner answer with date and words in the settled table; an agent pick is not an answer. RP-13 is the exception: it may close "none proven" without D7 and D8.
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
  - Never post results on #550.
  - Hygiene before any G-Q run: D8 answered; the 44-defect ledger re-graded under the post-#582 rule; bar and minimum detectable effect fixed first; INVALID on unserved, substituted or unknown model.
  - Claim one sub-issue at a time with `/sc:issue --claim <N>`; never claim this step while the step before it is open (the blocked-by link enforces this).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether any design is proven (RP-3 decides). Whether D8 covers the hand-run rig. Size estimate.

## [/AGENT]

<!-- issue-template: standard -->
