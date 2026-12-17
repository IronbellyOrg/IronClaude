<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** The review engine has two finding parsers (`findings.py` for findings-v1 and `findings_v2.py` for findings-v2), and the v2 module works by importing v1's private helpers, so a change inside v1 can silently break v2, clustering and the card converter. **Merge them into one parser that reads the core finding format and checks reflect's extra fields as a registered extension of it, with every existing fixture parsing exactly as before.** Nothing is built; the owner kept findings-v1 as the shared core on 2026-12-01 (card D1 of #992, `D1-a`) with the condition that the formats converge, and this issue is that follow-up, not part of #992's close rule.

**Decisions: N/A: no open decision.** The end-state core format and the fate of each of v2's seven extra fields are set by RP-4's plan (#1001, Convergence section), and the four rule differences are reconciled by RP-5 (#1002); this issue implements what those settle. A choice those plans leave open goes back to the owner on #1001 or #1002, not here.

*Written 2026-12-01 by the Task 3 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it on `origin/integration` at `51fc62701`, 2026-12-01 21:15 UTC), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: One parser entry point for findings blocks; `findings_v2.py` (or its replacement) imports no private name from `findings.py`.
- G2: The fields RP-4's Convergence section marks reflect-only are checked as a registered extension of the core format, and every other v2 field gets the place that section gives it. Expected outcome, not settled here: `deviation_class`, `reflect_category` and the `reflect-pre` and `reflect-post` lens values as reflect's extension; `citations`, `lens` and possibly `coverage_rows` as optional core fields; `self_confidence` and `channel` as RP-4 decides (today nothing outside `findings_v2.py` and its tests reads them).
- G3: Behaviour-preserving: every existing findings-v1 and findings-v2 fixture gives the same result before and after (a golden test), and recorded reflect shadow runs still parse.
- N1: No change to reflect's contract 1.9.0, the cluster fingerprint, or the ledger schema.
- N2: No new finding fields.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `findings_v2.py` imports `_HEAD_FINDINGS`, `_ID`, `_blocks_after`, `_check_flat`, `CATEGORIES` and `SEVERITIES` from `findings.py` | VERIFIED | `sed -n 15,22p src/superclaude/cli/review/findings_v2.py` |
| F2 | Two block parsers exist | VERIFIED | `grep -n "^def parse_block" src/superclaude/cli/review/findings.py src/superclaude/cli/review/findings_v2.py` |
| F3 | Other modules import private names across the two: `card_convert.py` takes `_ID` from findings and `_check_citation` from findings_v2, `cluster.py` takes `_check_citation` from findings_v2, and `verify_cmd.py` calls `fv2._check_citation` through a module import | VERIFIED | `sed -n 57,62p src/superclaude/cli/review/card_convert.py`, `sed -n 64,65p src/superclaude/cli/review/cluster.py` and `grep -n -E "fv2\._" src/superclaude/cli/review/verify_cmd.py` |
| F4 | findings-v1 keeps unknown keys without checking them | VERIFIED | `sed -n 90,123p src/superclaude/cli/review/findings.py` (the checker `_check_finding` has no unknown-key check) and `sed -n 194,195p src/superclaude/cli/review/findings.py` (the whole object is kept) |
| F5 | `self_confidence` and `channel` have no reader outside `findings_v2.py` and its tests and fixtures | VERIFIED | `git grep -n -E "self_confidence\|channel_of" -- src tests` |
| F6 | Test files exist for both parsers and the converter | VERIFIED | `ls tests/review/test_review_findings.py tests/review/test_review_findings_v2.py tests/review/test_review_card_convert.py` |
| F7 | `origin/integration` was at `51fc62701` when this draft was written | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |

## What was tried

- **Tried and wrong.** PR #519 (2026-11-12) built findings-v2 as "a strict superset of findings-v1" by importing v1's helpers; the shipped checker refuses v1's prior lines, so the superset claim holds only for first-round finding lines (VERIFIED: `.dev/brainstorms/20261111T182026-reflect-tier2-panel-replacement/merged-requirements.md` and F1).
- **Rejected.** Keeping two parsers and only making the shared helpers public: it removes the private imports but leaves two parsers to drift (INFERRED).
- **Proposed.** One parser module with a core check and a small extension registry, a golden test over every existing fixture, and the private imports replaced. Size M (INFERRED); keep the pull request under 600 changed lines. **Drawback:** Touches the code every engine caller depends on, so the golden test is the safety net. **Rollback:** Revert the one pull request.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: src/superclaude/cli/review/findings.py; src/superclaude/cli/review/findings_v2.py; src/superclaude/cli/review/card_convert.py, src/superclaude/cli/review/cluster.py and src/superclaude/cli/review/verify_cmd.py (import lines and the private-name calls only); tests/review/test_review_findings.py; tests/review/test_review_findings_v2.py; one new golden test file under tests/review/ (name chosen in the pull request); keep the diff under 600 changed lines (INFERRED estimate).
- Do not edit `src/superclaude/cli/reflect/`, the reflect skill, `ledger.py`, or fixtures under `tests/review/fixtures/` (they are the golden inputs).
- Related issues and pull requests:
  - #992 (open): the Review Panel parent; this issue is a follow-up named in its out-of-scope line, not a sub-issue.
  - #1001 (RP-4, open): its plan names the end-state format, the fate of the seven v2 fields, and this issue as the owner of parser consolidation.
  - #1002 (RP-5, open): blocks this issue (proposed edge, INFERRED: the grading statement that reconciles the four rule differences should land before the parsers merge).
  - PR #519 (merged): added findings-v2.

## Done when

- [ ] One parser entry point; no private cross-import remains: `grep -n -E "import .*\b_[A-Za-z]|^\s+_[A-Za-z0-9_]+,?\s*$" src/superclaude/cli/review/findings_v2.py src/superclaude/cli/review/card_convert.py src/superclaude/cli/review/cluster.py` prints nothing (on 2026-12-01 it printed 7 lines: `card_convert.py:57`, `:61`, `cluster.py:65`, `findings_v2.py:16`, `:17`, `:20`, `:21`), and no module uses a private name of another through a module alias: `grep -rn -E "\b(fv2|fnd)\._[A-Za-z]" src/superclaude/cli/review/` prints nothing (on 2026-12-01 it printed one line, `verify_cmd.py:141`; `fv2` is the alias `verify_cmd.py` and `cluster_cmd.py` use for findings_v2).
- [ ] Every existing fixture parses with the same result as before (golden test): `uv run pytest tests/review -q`.
- [ ] Reflect-only fields are rejected on a block that does not declare reflect's extension, and accepted on one that does (paired tests).
- [ ] Tests, lint and sync pass: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect -q`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built; both parsers exist and v2 depends on v1's private helpers. Your first output is a recommendation to the owner (ironbelly) on any choice RP-4's plan or RP-5 left open, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `gh issue view 1002 --repo IronbellyOrg/IronClaude --json state`: expect `CLOSED`; if it is open, this issue is still blocked, so stop.
2. `gh issue view 1001 --repo IronbellyOrg/IronClaude --json state,comments`: the merged RP-4 plan's Convergence section names this issue as the owner of parser consolidation and gives the fate of each v2 field; follow it.
3. `sed -n 15,22p src/superclaude/cli/review/findings_v2.py`: expect F1 unchanged.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Case bans: no change to reflect or its contract; edit `src/superclaude/`, never `.claude/` (run `make sync-dev`); rebase onto `origin/integration` before pushing; pass `--repo IronbellyOrg/IronClaude` on every `gh` call and no Orca `--issue` or `--pr` flags; no comment or dependency edge on #550, #549, #520, #487, #877, #733, #734 or #890.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether recorded shadow runs outside `tests/` used `channel` or `self_confidence`. The size estimate. Whether the golden test can cover the recorded shadow runs or only the fixtures.

## [/AGENT]

<!-- issue-template: standard -->
