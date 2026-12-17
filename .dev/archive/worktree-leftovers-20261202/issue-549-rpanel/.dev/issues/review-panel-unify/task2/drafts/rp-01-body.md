<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** This is step 1 of 14 in a strict order under parent #PARENT (the one Review Panel issue that unifies #549 and #520); the programme has no recorded baseline: nobody has run the reflect and review tests together, and 13 research commits may be lost. **Define and run the G-A baseline gate once, add the contract-version test, and account for each of the 13 `ironbelly/shadow-runs` commits and the files issue #890 reports lost; delete nothing.** Nothing here is built yet; the old 36-test and 1.8.0 wording is dropped.

**Decisions: 0 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do. N/A: no open decision for this step.

*Written 2026-12-01 by the Task 2 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-01 07:52 UTC), INFERRED (reasoned from verified facts or from the Task 1 reports, which were not re-read), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Define G-A (the baseline gate, listed under Done when) and record its first run: counts and the integration commit.
- G2: Add a test that runs the reflect `panel_lint` check over the recorded 1.8.0 fixtures and one 1.9.0 contract (`CONTRACT_VERSIONS = ("1.8.0", "1.9.0")`).
- G3: Give each of the 13 `ironbelly/shadow-runs` commits not in integration a fate (landed under another hash, needs a PR, or drop with the owner's typed go) and mark each file #890 reports lost as found or lost.
- G4: Coordinate with open PR #953 (test-owned reflect fixtures).
- N1: Do not delete any worktree or branch, and do not cherry-pick or merge any of the 13 commits (RP-4 decides their fates in the plan; RP-14 re-checks).
- N2: Do not change the reflect contract or any verdict test expectation.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The contract check accepts two versions today | VERIFIED | `grep -n "CONTRACT_VERSIONS" src/superclaude/cli/reflect/panel_lint.py` |
| F2 | `test_verdict_mapping.py` has 38 test functions (the old figure 36 is dropped) | VERIFIED | `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` |
| F3 | 13 commits are on `origin/ironbelly/shadow-runs` and not in integration | VERIFIED (volatile) | `git log --oneline origin/integration..origin/ironbelly/shadow-runs \| wc -l` |
| F4 | A contract-lint test file already exists and may be extended | VERIFIED | `ls tests/cli/reflect/test_panel_contract_lint.py` |
| F5 | PR #953 is open; no test in G-A was run by the Task 1 reports, so "G-A passes today" is unknown until this step records it | VERIFIED (volatile) for #953; UNVERIFIED for G-A | `gh pr view 953 --repo IronbellyOrg/IronClaude --json state` |
| F6 | `origin/integration` was at commit `a84c7af6f` when this draft was written; the base branch of every child is `integration` | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |
| F7 | `.claude/*` is gitignored, so G-A must start with `make sync-dev` | VERIFIED | `sed -n 127p .gitignore` (prints `.claude/*`) and `sed -n 127,131p .github/workflows/test.yml` |

## What was tried

- **Tried and wrong.** Task 1 (impact report on #549, section 2) found the 13 commits unaccounted for and #890 reporting two reports and score folders in no branch (INFERRED; #890's claim UNVERIFIED by search). It also found no G-A test had ever been run (impact report on #520, section 6; INFERRED). An earlier G-A order ran `make verify-sync` alone on a clean worktree and got exit 2 with 184 MISSING lines; that is why `make sync-dev` comes first (invariant probe INV-003; INFERRED, not re-run here).
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** Add one contract test and one record file; run G-A and post counts. Size M (INFERRED), diff under 250 changed lines. **Drawback:** If G-A fails on clean integration, later steps cannot use a plain pass rule and must use "no new failures against RP-1's record" until the owner decides. **Rollback:** Revert the one PR (a test file and a record); nothing else changes.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: tests/cli/reflect/test_panel_lint_contract_versions.py (new; file name chosen by this draft, INFERRED); tests/cli/reflect/test_panel_contract_lint.py (extend instead, if simpler); .dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md (new record; folder and name chosen by this draft, INFERRED); keep the diff under 250 changed lines (INFERRED estimate).
- Do not edit the tier file or panel templates (unless this step names them), reflect contract 1.9.0 stable fields, `tests/cli/reflect/test_verdict_mapping.py` expectations, Wave 4R code, or evidence folders from PRs #873, #886, #940.
- Related issues and pull requests:
  - #953 (open): test-owned reflect fixtures; may move the reflect fixtures this test reads.
  - #890 (open, linked only): evidence defects; read it, never comment or add an edge.
  - #PARENT (open): the parent; this is step 1 of 14, blocked by nothing.

## Done when

- [ ] The contract test exists and passes: `uv run pytest tests/cli/reflect/test_panel_lint_contract_versions.py -q` (or the extended file).
- [ ] The record posted on #RP1 and #PARENT lists G-A counts and the integration commit hash; each of the 13 commits has a fate; each #890 lost file is marked found or lost: `test -s .dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`.
- [ ] No deletion happened: `git worktree list` and `git branch -a` are unchanged by this step.
- [ ] G-A baseline gate passes (run in this order):
  - `make sync-dev`
  - `make verify-sync`
  - `make lint`
  - `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`
  - `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`
  Expected: no drift from `make sync-dev` or `make verify-sync`; `make lint` clean; pytest zero failures and zero errors; the `grep -c` line prints at least 38; plus RP-1's contract test once it exists. This is the first run: post the counts and the integration commit on #RP1; if it fails on clean integration, record the failing test ids and tell the owner.
- [ ] Tests, lint and sync pass (the G-A run above, output posted on #RP1). Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The last comment on #RP1 states what changed (PR link), the gate output with the integration commit, which old items it closed (for example "520 AC3") and anything that changes a later step.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing here is built yet; the old 36-test and 1.8.0 wording is dropped. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. Previous child closed with its gate output: N/A: first step, no previous child.
2. Its PR merged into integration: `git fetch origin && git rev-parse --short origin/integration`: expect a commit; record it (it was `a84c7af6f` on 2026-12-01). A changed value only means integration moved: re-run G-A and post it.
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
  - Do not delete, move or rebase any of the 13 commits or their branch; the owner's typed go is needed for any drop.
  - Do not touch the tier file, panel templates, or `tests/cli/reflect/test_verdict_mapping.py` expectations.
  - Claim one sub-issue at a time with `/sc:issue --claim <N>`; never claim this step while the step before it is open (the blocked-by link enforces this).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether any G-A test passes at HEAD. The CLI entry for `panel_lint`. Whether the 13 commits landed under other hashes. #890's claims. Size estimate.

## [/AGENT]

<!-- issue-template: standard -->
