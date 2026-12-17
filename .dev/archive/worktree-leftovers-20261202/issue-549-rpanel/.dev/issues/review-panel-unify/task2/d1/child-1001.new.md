<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** This is step 4 of 14 in a strict order under parent #992 (the one Review Panel issue that unifies #549 and #520); the programme has no single plan, although two issues each owe one (549 AC3) and the later code steps need agreed decisions. **Write the plan as a decision record that quotes each owner card answer with date and words; do not start until D1, D4 and D5 are answered on #992, and never write a pick in place of an answer.** Nothing here is built yet; this is a document, not code.

**Decisions: 3 open, 1 answered.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Which finding model is the one shared model? | `D1-a`: `findings-v1` plus `review-ledger/1` shared, `findings-v2` as reflect's extension, stoprule maps through a digest field. `D1-b`: `findings-v2` plus `review-panel/1`. `D1-c`: a new model all callers map to. `D1-d`: leave two models and reword 520 AC1 (do nothing). | `D1-a`, because it is the smallest change: the ledger gains one digest field and nothing already shipped is replaced (Agent triage) | ANSWERED (2026-12-01, the owner's words "D1-a and add a note"): `D1-a`. Recorded on the parent #992 as settled row S9 and on card D1. |
| D4 | Does tasklist stay a caller? | `D4-a`: drop it; designs enter only through RP-3 and RP-13. `D4-b`: restore a tasklist host first (a new issue). `D4-c`: leave unanswered (a applies to RP-4's wording, marked provisional). | `D4-a`, because the tasklist command and skill are retired (PR #632, PR #633) (Agent triage) | OPEN. Answer on the parent #992, card D4. Blocks RP-4. |
| D5 | Is `wonsol` (the 3-reviewer default panel) protected by a gate? | `D5-a`: provisional; gates pin determinism only. `D5-b`: protected; a test pins it as default. `D5-c`: leave it (a applies). | `D5-a`, because the evidence for `wonsol` is weak (PR #886 body, issue #890) (Agent triage) | OPEN. Answer on the parent #992, card D5. Blocks RP-4. |
| D11 | Branch names and a unification worktree? | `D11-a`: repo rule `<login>/issue-<N>`, no standing worktree; `issue-549-rpanel` was a reporting worktree. `D11-b`: keep `feat_review-panel/<name>`. `D11-c`: create a standing unification worktree. `D11-d`: no answer; the repo rule applies (do nothing). | `D11-a`, because the repo branch rule applies until the owner answers (Agent triage) | OPEN. Answer on the parent #992, card D11. Blocks RP-14 (RP-4 records the branch rule); until answered the repo rule applies and the plan marks it provisional. |

*Written 2026-12-01 by the drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-01 07:52 UTC), INFERRED (reasoned from verified facts or from the Task 1 reports, which were not re-read), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: One decision per contract of the 11-contract port list from #940 (`findings.md:516-546`).
- G2: Name the OQ-7 owner and date (open question 7 of PR #940: when stoprule's ledger converges with `review-ledger/1`).
- G3: Record the engine cutover order (legacy, shadow, panel; `SKILL.md:309-328`), the gate split (deterministic against quality) and the orchestrator-mode alignment record (#520 comment of 2026-11-13).
- G4: Record the branch rule (card D11), the fates of the 13 commits from RP-1, the durable place for the experiment inventory and proven-design evidence, the incorporation route for each proven design, and the stoprule report fixture RP-5 uses.
- G5: Quote each card answer relied on, with date and words.
- N1: Do not write a default in place of a missing card answer; a missing answer stops this step.
- N2: No code. Do not reword 520 AC1b.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The port list sits in the #940 findings file | VERIFIED (path); content INFERRED | `sed -n 516,520p .dev/research/spec-panel-variants-877/findings.md \| cut -c1-150` |
| F2 | The reflect engine text says legacy is the default and the panel code is never called under legacy | VERIFIED | `sed -n 311p src/superclaude/skills/sc-reflect-protocol/SKILL.md \| cut -c1-200` |
| F3 | `_REFLECT_MAX_REVIEWERS` is 3 (a constraint the plan must record) | VERIFIED | `grep -n "_REFLECT_MAX_REVIEWERS = " src/superclaude/cli/review/panel.py` |
| F4 | The stoprule report fixture source is not known yet | UNVERIFIED | `ls .dev/research/spec-panel-variants-877/` |
| F5 | `origin/integration` was at commit `a84c7af6f` when this draft was written; the base branch of every child is `integration` | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |
| F6 | `.claude/*` is gitignored, so G-A must start with `make sync-dev` | VERIFIED | `sed -n 127p .gitignore` (prints `.claude/*`) and `sed -n 127,131p .github/workflows/test.yml` |

## What was tried

- **Tried and wrong.** Task 1 (cross-compare on #549, section 5) lists six owner decisions open since 2026-11-24; a plan that treats picks as decided repeats that failure (INFERRED).
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** One plan file with a Gate P checklist in its own "Done when". Size M (INFERRED), diff under 500 changed lines. **Drawback:** The plan blocks on owner answers; D11 is listed here because the plan records the branch rule, but until answered the repo rule applies and the plan marks it provisional. **Rollback:** Revert the one PR; the plan is a new file.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: .dev/research/review-panel-unify/rp-4-unification-plan.md (new; folder and name chosen by this draft, INFERRED); keep the diff under 500 changed lines.
- Do not edit the tier file or panel templates (unless this step names them), reflect contract 1.9.0 stable fields, `tests/cli/reflect/test_verdict_mapping.py` expectations, Wave 4R code, or evidence folders from PRs #873, #886, #940.
- Related issues and pull requests:
  - #549 (open) AC3 and #520 (open) comment steps 2 and 3: absorbed here.
  - PR #940 (merged): port list and OQ-7.
  - #877 (open, linked only): mention in the plan if needed, never comment on it.
  - #992 (open): the parent; this is step 4 of 14, blocked by #1000.

## Done when

- [ ] Gate P part 1: `/sc:spec-panel` review of the plan file returns PASS (an agent-run review, not a test; post its report path on #1001).
- [ ] Gate P part 2, the plan's own checklist ticks every goal G1 to G5 above, and each card answer relied on is quoted with date and words.
- [ ] A missing card answer stopped the step and no default was written: `grep -n "Agent pick" .dev/research/review-panel-unify/rp-4-unification-plan.md` shows no pick used as a decision.
- [ ] G-A baseline gate passes (run in this order):
  - `make sync-dev`
  - `make verify-sync`
  - `make lint`
  - `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`
  - `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`
  Expected: no drift from `make sync-dev` or `make verify-sync`; `make lint` clean; pytest zero failures and zero errors; the `grep -c` line prints at least 38; plus RP-1's contract test once it exists. A failure on clean integration is checked against RP-1's record: pass means no new failures against that record.
- [ ] Tests, lint and sync pass (the G-A run above, output posted on #1001). Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The last comment on #1001 states what changed (PR link), the gate output with the integration commit, which old items it closed (for example "520 AC3") and anything that changes a later step.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing here is built yet; this is a document, not code. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. Previous child closed with its gate output: `gh issue view 1000 --repo IronbellyOrg/IronClaude --json state,closedAt`: expect `CLOSED` and a last comment carrying its gate output; anything else means stop.
2. Its PR merged into integration: `gh pr view <PR number in the last comment of 1000> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit` then `git fetch origin` and `git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION`: expect `MERGED`, `baseRefName` `integration`, and `IN_INTEGRATION` printed. Any other output means stop.
3. Cards this step needs are answered on #992: `gh issue view 992 --repo IronbellyOrg/IronClaude --json body,comments`: cards D1, D4, D5 must show an Owner answer with date and words in the settled table; D11 may be provisional (the repo rule applies until it is answered, and the plan marks it provisional); an agent pick is not an answer. If D1, D4 or D5 is unanswered, stop and ask the owner.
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
  - Do not write an Agent pick as a decision; a missing card answer stops this step.
  - Claim one sub-issue at a time with `/sc:issue --claim <N>`; never claim this step while the step before it is open (the blocked-by link enforces this).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The source of the recorded stoprule report. The owner and date for OQ-7 (PR #940 names "the #549 plan owner", which #549 does not record). Whether the 13 commits landed under other hashes.

## [/AGENT]

<!-- issue-template: standard -->

