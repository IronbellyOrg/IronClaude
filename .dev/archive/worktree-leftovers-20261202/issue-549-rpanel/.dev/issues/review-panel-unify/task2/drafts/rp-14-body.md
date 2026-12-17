<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** This is step 14 of 14 in a strict order under parent #PARENT (the one Review Panel issue that unifies #549 and #520); #549's own transition items (AC4 final check, AC5, AC6, AC8) have no record, and the old branches and worktrees are unaccounted for. **Record evidence for those items under card D11, record the owner's D11 answer, and run Gate C; delete no worktree or branch without the owner's typed go. When this closes, #549 is closed per card D9 (D9-b).** Nothing here is built yet; #549 stays open until this closes.

**Decisions: 2 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D11 | Branch names and a unification worktree? | `D11-a`: repo rule `<login>/issue-<N>`, no standing worktree; `issue-549-rpanel` was a reporting worktree. `D11-b`: keep `feat_review-panel/<name>`. `D11-c`: create a standing unification worktree. `D11-d`: no answer; the repo rule applies (do nothing). | `D11-a`, because the repo branch rule applies until the owner answers (Agent triage) | OPEN. Answer on the parent #PARENT, card D11. Blocks RP-14 (RP-4 records the branch rule). |
| D9 | When does #549 close? | `D9-a`: now, the owner replacing its close rule with RP-14. `D9-b`: keep it open with the mapping comment until RP-14 closes, then close. `D9-c`: keep it open indefinitely. | `D9-b`, because #549's AC8 is the owner's own rule (Agent triage) | OPEN. Answer on the parent #PARENT, card D9. Blocks closing #549. RP-14 closing triggers closing #549 as this card says. |

*Written 2026-12-01 by the Task 2 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-01 07:52 UTC), INFERRED (reasoned from verified facts or from the Task 1 reports, which were not re-read), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Record evidence for #549 AC4 (final check), AC5, AC6 and AC8 under card D11; record the owner's D11 answer with date and words, as the owner replacing AC5 and AC8 where it says so.
- G2: Re-check the 13 commits from RP-1.
- G3: When this closes, close #549 per D9 (D9-b).
- N1: No worktree or branch is deleted without the owner's typed go.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | 13 commits were on `ironbelly/shadow-runs` and not in integration when this draft was written | VERIFIED (volatile) | `git log --oneline origin/integration..origin/ironbelly/shadow-runs \| wc -l` |
| F2 | #549 is open and its AC8 is the owner's own rule | VERIFIED (volatile) | `gh issue view 549 --repo IronbellyOrg/IronClaude --json state,title` |
| F3 | Worktrees are listed by Orca | INFERRED | `orca worktree list` |
| F4 | `origin/integration` was at commit `a84c7af6f` when this draft was written; the base branch of every child is `integration` | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |
| F5 | `.claude/*` is gitignored, so G-A must start with `make sync-dev` | VERIFIED | `sed -n 127p .gitignore` (prints `.claude/*`) and `sed -n 127,131p .github/workflows/test.yml` |

## What was tried

- **Tried and wrong.** Task 1 (impact report on #549, section 2) found AC5, AC6 and AC8 owner-set, so an agent dropping them would make "fully superseded" false (invariant probe INV-004; INFERRED).
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** One record file with the Gate C checklist; #549 closed afterwards per D9. Size S (INFERRED), diff under 150 changed lines. **Drawback:** Waits for the owner's typed go for any deletion. **Rollback:** Revert the one PR; reopen #549 if closed in error.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: .dev/research/review-panel-unify/rp-14-closeout-record.md (new; folder and name chosen by this draft, INFERRED); keep the diff under 150 changed lines (INFERRED estimate).
- Do not edit the tier file or panel templates (unless this step names them), reflect contract 1.9.0 stable fields, `tests/cli/reflect/test_verdict_mapping.py` expectations, Wave 4R code, or evidence folders from PRs #873, #886, #940.
- Related issues and pull requests:
  - #549 (open): closed per D9 when this closes.
  - #550 (open, linked only): its fate is card D10; this step never touches it.
  - #PARENT (open): the parent; this is step 14 of 14, blocked by #RP13.

## Done when

- [ ] Gate C, closeout checklist: `git log origin/integration..origin/ironbelly/shadow-runs` is empty, or each listed commit has a written reason.
- [ ] Evidence for #549 AC5, AC6 and AC8 is posted on #RP14, each item with the card D11 answer it relies on; the record file is not empty: `test -s .dev/research/review-panel-unify/rp-14-closeout-record.md`.
- [ ] `orca worktree list` output is posted on #RP14; the card D11 answer is quoted with date and words.
- [ ] G-A baseline gate passes (run in this order):
  - `make sync-dev`
  - `make verify-sync`
  - `make lint`
  - `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`
  - `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`
  Expected: no drift from `make sync-dev` or `make verify-sync`; `make lint` clean; pytest zero failures and zero errors; the `grep -c` line prints at least 38; plus RP-1's contract test once it exists. A failure on clean integration is checked against RP-1's record: pass means no new failures against that record.
- [ ] Tests, lint and sync pass (the G-A run above, output posted on #RP14). Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The last comment on #RP14 states what changed (PR link), the gate output with the integration commit, which old items it closed (for example "520 AC3") and anything that changes a later step.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing here is built yet; #549 stays open until this closes. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. Previous child closed with its gate output: `gh issue view NUM_RP13 --repo IronbellyOrg/IronClaude --json state,closedAt`: expect `CLOSED` and a last comment carrying its gate output; anything else means stop.
2. Its PR merged into integration: `gh pr view <PR number in the last comment of NUM_RP13> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit` then `git fetch origin` and `git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION`: expect `MERGED`, `baseRefName` `integration`, and `IN_INTEGRATION` printed. Any other output means stop.
3. Cards this step needs are answered on #PARENT: `gh issue view NUM_PARENT --repo IronbellyOrg/IronClaude --json body,comments`: card D11 must show an Owner answer with date and words in the settled table; an agent pick is not an answer. If D11 is unanswered, stop and ask the owner. Card D9 decides what happens to #549 after RP-14 closes; it is not needed to start.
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
  - Do not delete any worktree or branch; remove none with `orca worktree rm` or `git worktree remove`.
  - Claim one sub-issue at a time with `/sc:issue --claim <N>`; never claim this step while the step before it is open (the blocked-by link enforces this).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether the 13 commits landed under other hashes. Which worktrees exist at closeout time.

## [/AGENT]

<!-- issue-template: standard -->
