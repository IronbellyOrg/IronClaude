<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** This is step 2 of 14 in a strict order under parent #PARENT (the one Review Panel issue that unifies #549 and #520); nobody can see which code paths reach the review kernel, and the word "ledger" means four different things. **Write one docs-only entry-point document that names every live caller path with file and line, plus a glossary that separates the four meanings of "ledger".** No such document exists yet; no code changes in this step.

**Decisions: 0 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do. N/A: no open decision for this step.

*Written 2026-12-01 by the Task 2 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-01 07:52 UTC), INFERRED (reasoned from verified facts or from the Task 1 reports, which were not re-read), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Write one entry-point document against `src/superclaude/cli/review/` naming each live call path: spec-panel (`rules/prompts/document_review_loop_prompts.md:68-70`), reflect shadow (`sc-reflect-protocol/SKILL.md:338-349`), workflow via reflect (`sc-workflow-protocol/SKILL.md:91`), cli-eval indirectly via spec-panel (`sc-cli-eval-protocol/SKILL.md:85`).
- G2: State that cli-portify is removed (PR #629) and tasklist is retired (PR #632, PR #633).
- G3: Add a glossary separating the four "ledger" meanings, and note that `lint_cmd` and `estimate_cmd` are named in `cli/review/__init__.py` but absent.
- N1: No code, prompt or skill edits. Do not decide the finding model (card D1, RP-5).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The review kernel directory exists with 20 modules including `panel.py`, `findings.py`, `ledger.py`, `telemetry.py` | VERIFIED | `ls src/superclaude/cli/review/*.py \| wc -l` |
| F2 | The spec-panel prompt file exists at the cited path | VERIFIED (path only; line numbers INFERRED from Task 1) | `ls src/superclaude/rules/prompts/document_review_loop_prompts.md` |
| F3 | The reflect protocol documents `--t2-engine legacy \| shadow` and rejects `panel` | VERIFIED | `grep -n "t2-engine" src/superclaude/skills/sc-reflect-protocol/SKILL.md \| head -3` |
| F4 | The workflow call into reflect is at `SKILL.md:91` | VERIFIED | `sed -n 91p src/superclaude/skills/sc-workflow-protocol/SKILL.md \| cut -c1-160` |
| F5 | `origin/integration` was at commit `a84c7af6f` when this draft was written; the base branch of every child is `integration` | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |
| F6 | `.claude/*` is gitignored, so G-A must start with `make sync-dev` | VERIFIED | `sed -n 127p .gitignore` (prints `.claude/*`) and `sed -n 127,131p .github/workflows/test.yml` |

## What was tried

- **Tried and wrong.** Task 1 (cross-compare on #520, conflicts C4 and C5; impact report on #520, section 2) found #520 still lists cli-portify, `master` and a removed default-panel file (INFERRED). Four meanings of "ledger" were found in the #487 cross-compare, section 1, row 4 (INFERRED; the glossary must re-read the code).
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** One new document under `docs/reference/`, written from re-read code; every line number re-checked before it is cited. Size S (INFERRED), diff under 300 changed lines. **Drawback:** Line numbers go stale when callers move; the document dates each citation. **Rollback:** Revert the one PR; the file is new.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: docs/reference/review-panel-callers.md (new; name chosen by this draft, INFERRED); keep the diff under 300 changed lines (INFERRED estimate).
- Do not edit the tier file or panel templates (unless this step names them), reflect contract 1.9.0 stable fields, `tests/cli/reflect/test_verdict_mapping.py` expectations, Wave 4R code, or evidence folders from PRs #873, #886, #940.
- Related issues and pull requests:
  - #520 (open, to be closed as superseded by the parent): AC1a and AC6 move here.
  - PR #629, #632, #633 (merged): removals this document states.
  - #PARENT (open): the parent; this is step 2 of 14, blocked by #RP1.

## Done when

- [ ] The document names every live call path with file and line: `grep -c "SKILL.md\|spec-panel\|document_review_loop_prompts" docs/reference/review-panel-callers.md` is at least 4.
- [ ] The four "ledger" meanings are in a glossary section: `grep -n -i "ledger" docs/reference/review-panel-callers.md | head`.
- [ ] G-A baseline gate passes (run in this order):
  - `make sync-dev`
  - `make verify-sync`
  - `make lint`
  - `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`
  - `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`
  Expected: no drift from `make sync-dev` or `make verify-sync`; `make lint` clean; pytest zero failures and zero errors; the `grep -c` line prints at least 38; plus RP-1's contract test once it exists. A failure on clean integration is checked against RP-1's record: pass means no new failures against that record.
- [ ] Tests, lint and sync pass (the G-A run above, output posted on #RP2). Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The last comment on #RP2 states what changed (PR link), the gate output with the integration commit, which old items it closed (for example "520 AC3") and anything that changes a later step.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. No such document exists yet; no code changes in this step. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. Previous child closed with its gate output: `gh issue view NUM_RP1 --repo IronbellyOrg/IronClaude --json state,closedAt`: expect `CLOSED` and a last comment carrying its gate output; anything else means stop.
2. Its PR merged into integration: `gh pr view <PR number in the last comment of NUM_RP1> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit` then `git fetch origin` and `git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION`: expect `MERGED`, `baseRefName` `integration`, and `IN_INTEGRATION` printed. Any other output means stop.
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
  - Do not edit any `src/` or `tests/` file in this step.
  - Claim one sub-issue at a time with `/sc:issue --claim <N>`; never claim this step while the step before it is open (the blocked-by link enforces this).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Line numbers quoted from Task 1 until re-read. Whether cli-eval still reaches spec-panel at `sc-cli-eval-protocol/SKILL.md:85`. Owner of the `lint_cmd` and `estimate_cmd` leftovers.

## [/AGENT]

<!-- issue-template: standard -->
