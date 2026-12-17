<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** This is step 5 of 14 in a strict order under parent #992 (the one Review Panel issue that unifies #549 and #520); stoprule's sealed ledger and report may not map fully to `review-ledger/1` or `review-panel-resolution/1` (maps in part, `findings.md:554`; conflict C520-1). **Implement the finding model the owner chose in card D1 (agent pick: `findings-v1` plus `review-ledger/1`, a digest field added to the ledger); do not start before D1 is answered on #992.** Nothing here is built yet. The shared kernel (`findings.py`, `ledger.py`) already exists; reflect code must not be touched.

**Decisions: 0 open, 1 answered.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Which finding model is the one shared model? | `D1-a`: `findings-v1` plus `review-ledger/1` shared, `findings-v2` as reflect's extension, stoprule maps through a digest field. `D1-b`: `findings-v2` plus `review-panel/1`. `D1-c`: a new model all callers map to. `D1-d`: leave two models and reword 520 AC1 (do nothing). | `D1-a`, because it is the smallest change: the ledger gains one digest field and nothing already shipped is replaced (Agent triage) | ANSWERED (2026-12-01, the owner's words "D1-a and add a note"): `D1-a`. Recorded on the parent #992 as settled row S9 and on card D1. |

*Written 2026-12-01 by the Task 2 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-01 07:52 UTC), INFERRED (reasoned from verified facts or from the Task 1 reports, which were not re-read), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Implement card D1. For the agent pick: `findings-v1` plus `review-ledger/1` stay shared, `findings-v2` stays reflect's extension on v1, and `ledger.py` gains a digest field so a stoprule report maps to `review-ledger/1`.
- G2: One shared grading statement carries consequence grading and `review fixcheck` (PR #582).
- G3: A recorded stoprule report round-trips into `review-ledger/1`; a report that cannot map is refused with a named error.
- N1: Must not touch `src/superclaude/cli/reflect/` or `src/superclaude/skills/sc-reflect-protocol`.
- N2: Stop rule: if the round-trip test cannot pass, card D1 is asked again on #992; no agent rewords 520 AC1b.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The ledger schema string is `review-ledger/1` | VERIFIED | `grep -n "^SCHEMA" src/superclaude/cli/review/ledger.py` |
| F2 | `findings-v1` is parsed in `findings.py`; a `findings_v2.py` module also exists | VERIFIED | `grep -n "findings-v1" src/superclaude/cli/review/findings.py \| head -2 && ls src/superclaude/cli/review/findings_v2.py` |
| F3 | Reflect contract is 1.9.0 and must not change | INFERRED from Task 1 | `git diff origin/integration -- src/superclaude/cli/reflect/contract.py` |
| F4 | The stoprule report fixture is named by RP-4's plan | UNVERIFIED | `gh issue view 1001 --repo IronbellyOrg/IronClaude --json state` |
| F5 | `origin/integration` was at commit `a84c7af6f` when this draft was written; the base branch of every child is `integration` | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |
| F6 | `.claude/*` is gitignored, so G-A must start with `make sync-dev` | VERIFIED | `sed -n 127p .gitignore` (prints `.claude/*`) and `sed -n 127,131p .github/workflows/test.yml` |

## What was tried

- **Tried and wrong.** Task 1 (cross-compare on #520, C520-1, and cross-compare on #549, section 3 item 1) found stoprule's ledger maps to neither existing shape and that #940's 11 contracts read the ledger shape (INFERRED). The three other options (v2 plus `review-panel/1`, a new model, two models) are card D1-b to D1-d.
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** Add the digest field and mapping in `ledger.py` with new tests in `tests/review/`. Size M (INFERRED), diff under 600 changed lines. **Drawback:** Callers outside the review kernel (stoprule, RP-7) are not yet ported, so the mapping is tested on a recorded fixture only. **Rollback:** Revert the one PR; reflect is untouched, so nothing downstream moves.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: src/superclaude/cli/review/ledger.py; src/superclaude/cli/review/ledger_cmd.py (only if the mapping needs a CLI path); src/superclaude/cli/review/findings.py (only if D1 changes the shared grading statement; RP-4's plan narrows this); tests/review/test_review_ledger.py; tests/review/test_review_stoprule_roundtrip.py (new; name chosen by this draft, INFERRED); tests/review/fixtures/ (the recorded stoprule report RP-4 names); keep the diff under 600 changed lines (INFERRED estimate).
- Do not edit the tier file or panel templates (unless this step names them), reflect contract 1.9.0 stable fields, `tests/cli/reflect/test_verdict_mapping.py` expectations, Wave 4R code, or evidence folders from PRs #873, #886, #940.
- Related issues and pull requests:
  - #520 (open): AC1b moves here.
  - PR #940 (merged): OQ-7 and the port list.
  - PR #582 (merged): consequence grading and fixcheck.
  - #992 (open): the parent; this is step 5 of 14, blocked by #1001.

## Done when

- [ ] Round-trip test: the recorded stoprule report maps into `review-ledger/1` with the digest field: `uv run pytest tests/review/test_review_stoprule_roundtrip.py -q`.
- [ ] Paired negative test: a report that cannot map is refused with a named error (same file).
- [ ] Reflect diff is empty: `git diff origin/integration -- src/superclaude/cli/reflect src/superclaude/skills/sc-reflect-protocol` prints nothing.
- [ ] G-contract: `git diff origin/integration -- src/superclaude/cli/reflect/contract.py` shows no change.
- [ ] G-A baseline gate passes (run in this order):
  - `make sync-dev`
  - `make verify-sync`
  - `make lint`
  - `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`
  - `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`
  Expected: no drift from `make sync-dev` or `make verify-sync`; `make lint` clean; pytest zero failures and zero errors; the `grep -c` line prints at least 38; plus RP-1's contract test once it exists. A failure on clean integration is checked against RP-1's record: pass means no new failures against that record.
- [ ] Tests, lint and sync pass (the G-A run above, output posted on #1002). Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The last comment on #1002 states what changed (PR link), the gate output with the integration commit, which old items it closed (for example "520 AC3") and anything that changes a later step.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing here is built yet. The shared kernel (`findings.py`, `ledger.py`) already exists; reflect code must not be touched. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. Previous child closed with its gate output: `gh issue view 1001 --repo IronbellyOrg/IronClaude --json state,closedAt`: expect `CLOSED` and a last comment carrying its gate output; anything else means stop.
2. Its PR merged into integration: `gh pr view <PR number in the last comment of 1001> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit` then `git fetch origin` and `git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION`: expect `MERGED`, `baseRefName` `integration`, and `IN_INTEGRATION` printed. Any other output means stop.
3. Cards this step needs are answered on #992: `gh issue view 992 --repo IronbellyOrg/IronClaude --json body,comments`: cards D1 must show an Owner answer with date and words in the settled table; an agent pick is not an answer. If a needed card is unanswered, stop and ask the owner.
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
  - Do not edit anything under `src/superclaude/cli/reflect/` or the reflect skill.
  - Do not reword 520 AC1b; if the round-trip cannot pass, stop and ask card D1 again.
  - Claim one sub-issue at a time with `/sc:issue --claim <N>`; never claim this step while the step before it is open (the blocked-by link enforces this).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** The source of the recorded stoprule report (look under `.dev/research/spec-panel-variants-877/`). Which file holds the shared grading statement. Size estimate.

## [/AGENT]

<!-- issue-template: standard -->

