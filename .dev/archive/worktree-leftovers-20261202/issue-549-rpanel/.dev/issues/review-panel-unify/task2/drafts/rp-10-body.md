<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** This is step 10 of 14 in a strict order under parent #PARENT (the one Review Panel issue that unifies #549 and #520); reflect rejects `--t2-engine panel` today ("ships in Stage 3"), so the shared panel cannot be used by reflect. **Make `--t2-engine panel` work as an opt-in engine, leaving `legacy` the default; do not start before D3 is answered on #PARENT.** Stage 0 to 2 (measurement, dormant kernel, shadow) are merged (PR #519); the `panel` engine is not.

**Decisions: 3 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D3 | Does reflect's default engine change? | `D3-a`: keep `legacy`; a flip is a later issue. `D3-b`: flip in RP-10 only after G-Q1 passes. `D3-c`: stop at shadow, no `panel` engine (RP-10 closes as not planned). | `D3-a`, because no blind-scored result exists: the 15 shadow runs of #581 were not blind-scored (Agent triage) | OPEN. Answer on the parent #PARENT, card D3. Blocks RP-10. |
| D7 | Who hosts quality evals (G-Q1, G-Q2)? | `D7-a`: the existing hand-run rig now, #487 later. `D7-b`: wait for #487. `D7-c`: no quality evals; owner judgment recorded as an Owner ruling. `D7-d`: no answer (do nothing). | `D7-a`, because #487 has no code yet and the hand-run rig exists (Agent triage) | OPEN. Answer on the parent #PARENT, card D7. Blocks RP-13, G-Q1. Needed only under D3-b (G-Q1 host and headless rule). |
| D8 | Does the headless-Claude backlog rule cover #487 and the live runs here? | `D8-a`: #487 only. `D8-b`: #487, the hand-run rig and reflect live runs. `D8-c`: neither. `D8-d`: no answer; the default applies (do nothing). | none, because this is an owner fact (no pick; Agent triage) (Agent triage) | OPEN. Answer on the parent #PARENT, card D8. Blocks any G-Q run (RP-13, G-Q1); not part of the parent close rule. Needed only under D3-b (G-Q1 host and headless rule). |

*Written 2026-12-01 by the Task 2 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-01 07:52 UTC), INFERRED (reasoned from verified facts or from the Task 1 reports, which were not re-read), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: `--t2-engine panel` exists; `cli/reflect/` reaches `cli/review/` (a Python import, or the reason RP-4 records).
- G2: `legacy` stays default under D3-a; contract 1.9.0 unchanged; requested and effective engine written as today (`SKILL.md:453-454`).
- G3: Under D3-b only, the default flips after G-Q1 passes inside this step.
- N1: Under D3-a no default flip. Under D3-c this step closes as not planned.
- N2: Under D3-b, if D7 is b or c, or D8 is unanswered or answered b, close with the default left at `legacy`, no flip, G-Q1 not run, carried to #487, naming the owner's answer or "D8 unanswered on <date>".

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The skill says `panel` is rejected and the default is `legacy` | VERIFIED | `sed -n 87p src/superclaude/skills/sc-reflect-protocol/SKILL.md \| cut -c1-260` |
| F2 | Under `legacy` the panel code is never called | VERIFIED | `sed -n 311p src/superclaude/skills/sc-reflect-protocol/SKILL.md \| cut -c1-200` |
| F3 | `cli/reflect/` has `runner.py`, `commands.py`, `config.py`, `panel_lint.py`, `contract.py` | VERIFIED | `ls src/superclaude/cli/reflect/*.py` |
| F4 | The 15 shadow runs of #581 were not blind-scored | INFERRED from #520 comment of 2026-11-17 | `gh issue view 520 --repo IronbellyOrg/IronClaude --comments \| grep -n -i "blind" \| head` |
| F5 | `origin/integration` was at commit `a84c7af6f` when this draft was written; the base branch of every child is `integration` | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |
| F6 | `.claude/*` is gitignored, so G-A must start with `make sync-dev` | VERIFIED | `sed -n 127p .gitignore` (prints `.claude/*`) and `sed -n 127,131p .github/workflows/test.yml` |

## What was tried

- **Tried and wrong.** Task 1 (impact report on #520, section 2 and #549 cross-compare item 8) found no G-Q1 host: #487 has no code. Under D3-b with D7 b or c, or with D8 unanswered or answered b, G-Q1 cannot run, which is why this body carries a not-planned close (INFERRED).
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** Wire the panel engine behind the flag, with `panel_lint` over its output; G-Q1 only under D3-b. Size L (INFERRED), diff under 900 changed lines. **Drawback:** Large reflect change; the 36-case matrix cannot be rerun, so verdict tests are the guard. **Rollback:** Revert the one PR; `legacy` is untouched so nothing else moves.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: src/superclaude/cli/reflect/runner.py; src/superclaude/cli/reflect/commands.py; src/superclaude/cli/reflect/config.py; src/superclaude/skills/sc-reflect-protocol/SKILL.md; tests/cli/reflect/test_panel_contract_lint.py; tests/cli/reflect/test_panel_engine.py (new; name chosen by this draft, INFERRED); (the first four are INFERRED candidates; RP-4's plan names the final list, and any other file needs the owner's go); keep the diff under 900 changed lines (INFERRED estimate).
- Do not edit the tier file or panel templates (unless this step names them), reflect contract 1.9.0 stable fields, `tests/cli/reflect/test_verdict_mapping.py` expectations, Wave 4R code, or evidence folders from PRs #873, #886, #940.
- Related issues and pull requests:
  - PR #519 (merged): stages 0 to 2.
  - #549 (open): reflect thin module moves here.
  - #520 (open): AC3 moves here.
  - #PARENT (open): the parent; this is step 10 of 14, blocked by #RP9.

## Done when

- [ ] `panel_lint` is clean on panel-engine runs: `uv run pytest tests/cli/reflect/test_panel_contract_lint.py -q`.
- [ ] With `--t2-engine legacy` the panel code is never called: `uv run pytest tests/cli/reflect/test_panel_engine.py -q`; `tests/cli/reflect/test_verdict_mapping.py` unchanged.
- [ ] G-contract: `git diff origin/integration -- src/superclaude/cli/reflect/contract.py` shows no change to stable fields.
- [ ] Under D3-b only: G-Q1 passes (legacy against panel, concurrent baselines, blind scoring, a rule written first) before any flip; otherwise `legacy` stays default.
- [ ] G-A baseline gate passes (run in this order):
  - `make sync-dev`
  - `make verify-sync`
  - `make lint`
  - `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`
  - `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`
  Expected: no drift from `make sync-dev` or `make verify-sync`; `make lint` clean; pytest zero failures and zero errors; the `grep -c` line prints at least 38; plus RP-1's contract test once it exists. A failure on clean integration is checked against RP-1's record: pass means no new failures against that record.
- [ ] Tests, lint and sync pass (the G-A run above, output posted on #RP10). Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The last comment on #RP10 states what changed (PR link), the gate output with the integration commit, which old items it closed (for example "520 AC3") and anything that changes a later step.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Stage 0 to 2 (measurement, dormant kernel, shadow) are merged (PR #519); the `panel` engine is not. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. Previous child closed with its gate output: `gh issue view NUM_RP9 --repo IronbellyOrg/IronClaude --json state,closedAt`: expect `CLOSED` and a last comment carrying its gate output; anything else means stop.
2. Its PR merged into integration: `gh pr view <PR number in the last comment of NUM_RP9> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit` then `git fetch origin` and `git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION`: expect `MERGED`, `baseRefName` `integration`, and `IN_INTEGRATION` printed. Any other output means stop.
3. Cards this step needs are answered on #PARENT: `gh issue view NUM_PARENT --repo IronbellyOrg/IronClaude --json body,comments`: card D3 must show an Owner answer on #PARENT; only if the answer is D3-b, cards D7 and D8 as well (see the close rule for an unanswered D8); an agent pick is not an answer. If a needed card is unanswered, stop and ask the owner.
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
  - The reflect default engine stays `legacy` unless card D3 says otherwise.
  - Do not rerun the historical 36-case matrix; do not change verdict test expectations.
  - Claim one sub-issue at a time with `/sc:issue --claim <N>`; never claim this step while the step before it is open (the blocked-by link enforces this).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The exact files the engine change touches (RP-4's plan decides). Whether D8 covers reflect live runs. Size estimate.

## [/AGENT]

<!-- issue-template: standard -->
