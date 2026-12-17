<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** This is step 7 of 14 in a strict order under parent #992 (the one Review Panel issue that unifies #549 and #520); the stoprule command, skill, script and `finding-grader` agent exist only as installed copies, not in the repo. **Port them into `src/superclaude/` through the 11-contract port list, so the same sealed ledger gives the same verdict; do not start before D1 is answered on #992.** The installed copies exist under `~/.claude/` (command, skill with `scripts/stoprule.py`, agent); the repo has none of them yet.

**Decisions: 0 open, 1 answered.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Which finding model is the one shared model? | `D1-a`: `findings-v1` plus `review-ledger/1` shared, `findings-v2` as reflect's extension, stoprule maps through a digest field. `D1-b`: `findings-v2` plus `review-panel/1`. `D1-c`: a new model all callers map to. `D1-d`: leave two models and reword 520 AC1 (do nothing). | `D1-a`, because it is the smallest change: the ledger gains one digest field and nothing already shipped is replaced (Agent triage) | ANSWERED (2026-12-01, the owner's words "D1-a and add a note"): `D1-a`. Recorded on the parent #992 as settled row S9 and on card D1. |

*Written 2026-12-01 by the Task 2 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-01 07:52 UTC), INFERRED (reasoned from verified facts or from the Task 1 reports, which were not re-read), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Port the command, skill, `stoprule.py` and the `finding-grader` agent into `src/superclaude/` through the port list (`findings.md:516-546`).
- G2: Same sealed ledger gives the same computed verdict; review cap 3 equals spec-panel's cap.
- G3: Every `src/superclaude` grep hit in installed primitives is justified.
- N1: #733, #734 and #877 may be mentioned in this body only: no comment, no dependency edge on them.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The stoprule command, skill (with `scripts/stoprule.py`) and agent exist as installed copies only | VERIFIED | `ls ~/.claude/commands/sc/spec-panel-stoprule.md ~/.claude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py ~/.claude/agents/finding-grader.md` |
| F2 | The repo has no stoprule files | VERIFIED | `ls src/superclaude/commands/spec-panel-stoprule.md src/superclaude/skills/sc-spec-panel-stoprule-protocol src/superclaude/agents/finding-grader.md` |
| F3 | `stoprule.py` is about 2,050 lines | INFERRED from #940 findings | `wc -l ~/.claude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` |
| F4 | Stoprule tests exist to be ported | UNVERIFIED | `ls tests/skills \| grep -i stoprule` |
| F5 | `origin/integration` was at commit `a84c7af6f` when this draft was written; the base branch of every child is `integration` | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |
| F6 | `.claude/*` is gitignored, so G-A must start with `make sync-dev` | VERIFIED | `sed -n 127p .gitignore` (prints `.claude/*`) and `sed -n 127,131p .github/workflows/test.yml` |

## What was tried

- **Tried and wrong.** Task 1 (cross-compare on #549, risks R5 and R8) warned that a second ledger shape landing before the model decision would split the programme; that is why RP-5 comes first (INFERRED).
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** Copy the four artifacts into `src/superclaude/`, adapt per the port list, add tests, run `make sync-dev`. Size L (INFERRED), diff under 3,000 changed lines. **Drawback:** Large diff; `stoprule.py` alone is about 2,050 lines. **Rollback:** Revert the one PR; installed copies under `~/.claude/` keep working.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: src/superclaude/commands/spec-panel-stoprule.md (new); src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md (new); src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/ (new; the installed refs files); src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py (new); src/superclaude/agents/finding-grader.md (new); tests/skills/test_spec_panel_stoprule.py (new; name chosen by this draft, INFERRED); keep the diff under 3000 changed lines (INFERRED estimate).
- Do not edit the tier file or panel templates (unless this step names them), reflect contract 1.9.0 stable fields, `tests/cli/reflect/test_verdict_mapping.py` expectations, Wave 4R code, or evidence folders from PRs #873, #886, #940.
- Related issues and pull requests:
  - #733, #734, #877 (open): mentioned here only; no comment, no edge.
  - PR #940 (merged): the port list and keep-and-commit outcome.
  - #992 (open): the parent; this is step 7 of 14, blocked by #1003.

## Done when

- [ ] The same sealed ledger gives the same computed verdict: `uv run pytest tests/skills/test_spec_panel_stoprule.py -q`, review cap equals 3.
- [ ] Every hit is justified under the repo rule on hardcoded paths in installed primitives: `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`.
- [ ] G-A baseline gate passes (run in this order):
  - `make sync-dev`
  - `make verify-sync`
  - `make lint`
  - `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`
  - `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`
  Expected: no drift from `make sync-dev` or `make verify-sync`; `make lint` clean; pytest zero failures and zero errors; the `grep -c` line prints at least 38; plus RP-1's contract test once it exists. A failure on clean integration is checked against RP-1's record: pass means no new failures against that record.
- [ ] Tests, lint and sync pass (the G-A run above, output posted on #1004). Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The last comment on #1004 states what changed (PR link), the gate output with the integration commit, which old items it closed (for example "520 AC3") and anything that changes a later step.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. The installed copies exist under `~/.claude/` (command, skill with `scripts/stoprule.py`, agent); the repo has none of them yet. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. Previous child closed with its gate output: `gh issue view 1003 --repo IronbellyOrg/IronClaude --json state,closedAt`: expect `CLOSED` and a last comment carrying its gate output; anything else means stop.
2. Its PR merged into integration: `gh pr view <PR number in the last comment of 1003> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit` then `git fetch origin` and `git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION`: expect `MERGED`, `baseRefName` `integration`, and `IN_INTEGRATION` printed. Any other output means stop.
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
  - No comment and no dependency edge on #877, #733, #734, #878.
  - Never write a `src/superclaude/...` path as an instruction to read another primitive; use the installed path.
  - Claim one sub-issue at a time with `/sc:issue --claim <N>`; never claim this step while the step before it is open (the blocked-by link enforces this).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether stoprule's own tests exist to be ported. The state of #877, #733, #734, #878. Size estimate.

## [/AGENT]

<!-- issue-template: standard -->

