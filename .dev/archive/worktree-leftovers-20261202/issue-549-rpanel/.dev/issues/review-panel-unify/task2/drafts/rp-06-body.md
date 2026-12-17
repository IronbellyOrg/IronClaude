<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** This is step 6 of 14 in a strict order under parent #PARENT (the one Review Panel issue that unifies #549 and #520); the spec-panel review loop has no single test that drives review 1, revision, review 2 and escalation, and the diffgate variant is not folded into its prose. **Fold diffgate into spec-panel prose, add the held-count disclosure and fix map per hunk, and add one end-to-end loop test.** The review cap of 3 and escalation text already exist (`spec-panel.md:261`); the combined test does not.

**Decisions: 0 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do. N/A: no open decision for this step.

*Written 2026-12-01 by the Task 2 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-01 07:52 UTC), INFERRED (reasoned from verified facts or from the Task 1 reports, which were not re-read), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Fold diffgate into spec-panel prose; add held-count disclosure and the fix map per hunk (`findings.md:533-534`).
- G2: One test drives review 1, revision, review 2, escalation at review 3, and no review 4.
- N1: Do not redo the third-review escalation (done; see Facts). Do not port stoprule (RP-7).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The spec-panel cap text exists (at most 2 fix cycles, 3 reviews, then escalate) | VERIFIED | `sed -n 261p src/superclaude/commands/spec-panel.md \| cut -c1-120` |
| F2 | Only `spec-panel.md` exists in `src/superclaude/commands` for spec-panel; diffgate, ledger and stoprule variants are installed-only | VERIFIED | `ls src/superclaude/commands \| grep -i spec-panel` |
| F3 | Review-cap test file exists | VERIFIED | `ls tests/skills/test_spec_panel_review_loop.py` |
| F4 | `origin/integration` was at commit `a84c7af6f` when this draft was written; the base branch of every child is `integration` | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |
| F5 | `.claude/*` is gitignored, so G-A must start with `make sync-dev` | VERIFIED | `sed -n 127p .gitignore` (prints `.claude/*`) and `sed -n 127,131p .github/workflows/test.yml` |

## What was tried

- **Tried and wrong.** Task 1 (impact report on #520, section 2) found 520 AC2 mostly done: escalation and cap tests exist (`test_review_ledger.py:277, :476`; `test_spec_panel_review_loop.py:117`; INFERRED). Only the folds and the single loop test are the residue.
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** Edit spec-panel prose and the shared prompt file; add one loop test through the CLI helpers. Size M (INFERRED), diff under 400 changed lines. **Drawback:** Folding prose changes a live command; the loop test is the guard. **Rollback:** Revert the one PR.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: src/superclaude/commands/spec-panel.md; src/superclaude/rules/prompts/document_review_loop_prompts.md; tests/review/test_review_loop_end_to_end.py (new; name chosen by this draft, INFERRED); tests/skills/test_spec_panel_review_loop.py; keep the diff under 400 changed lines (INFERRED estimate).
- Do not edit the tier file or panel templates (unless this step names them), reflect contract 1.9.0 stable fields, `tests/cli/reflect/test_verdict_mapping.py` expectations, Wave 4R code, or evidence folders from PRs #873, #886, #940.
- Related issues and pull requests:
  - #520 (open): AC2 residue moves here.
  - PR #940 (merged): diffgate fold outcome.
  - #877 (open, linked only): never comment.
  - #PARENT (open): the parent; this is step 6 of 14, blocked by #RP5.

## Done when

- [ ] The diffgate fold, the held-count disclosure and the fix map per hunk are present in the spec-panel prose (`src/superclaude/commands/spec-panel.md` and `src/superclaude/rules/prompts/document_review_loop_prompts.md`); the pull request description lists where each one sits.
- [ ] One test runs first review, revision, re-review and escalation at review 3 and starts no fourth review: `uv run pytest tests/review/test_review_loop_end_to_end.py -q`.
- [ ] G-A baseline gate passes (run in this order):
  - `make sync-dev`
  - `make verify-sync`
  - `make lint`
  - `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`
  - `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`
  Expected: no drift from `make sync-dev` or `make verify-sync`; `make lint` clean; pytest zero failures and zero errors; the `grep -c` line prints at least 38; plus RP-1's contract test once it exists. A failure on clean integration is checked against RP-1's record: pass means no new failures against that record.
- [ ] Tests, lint and sync pass (the G-A run above, output posted on #RP6). Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The last comment on #RP6 states what changed (PR link), the gate output with the integration commit, which old items it closed (for example "520 AC3") and anything that changes a later step.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. The review cap of 3 and escalation text already exist (`spec-panel.md:261`); the combined test does not. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. Previous child closed with its gate output: `gh issue view NUM_RP5 --repo IronbellyOrg/IronClaude --json state,closedAt`: expect `CLOSED` and a last comment carrying its gate output; anything else means stop.
2. Its PR merged into integration: `gh pr view <PR number in the last comment of NUM_RP5> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit` then `git fetch origin` and `git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION`: expect `MERGED`, `baseRefName` `integration`, and `IN_INTEGRATION` printed. Any other output means stop.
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
  - Edit `src/superclaude/`, never `.claude/`; run `make sync-dev` after.
  - Claim one sub-issue at a time with `/sc:issue --claim <N>`; never claim this step while the step before it is open (the blocked-by link enforces this).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Which PR added the AC2 escalation. The `findings.md:533-534` text until re-read. Size estimate.

## [/AGENT]

<!-- issue-template: standard -->
