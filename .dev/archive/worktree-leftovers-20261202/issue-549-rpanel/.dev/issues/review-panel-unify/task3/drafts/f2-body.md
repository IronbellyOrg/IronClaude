<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** Decide (#917, a skill that turns open questions into decision packs) is a required module of the review engine by owner direction of 2026-11-27, and its spec's decision 10 was answered "yes, now": two small engine pull requests go before any Decide code. **Make those two engine edits: add `decide` to the engine's lens list, and lift `verify_cmd._check` (the engine's citation check) into a shared check with a hard-fail switch; first answer card D1 below on when they start.** Nothing is built; the spec said to file them under #549, which is now being replaced by #992, so by the owner's go of 2026-12-01 this standalone issue holds both pull requests; it is not a sub-issue of #992 and not part of #992's close rule.

**Decisions: 1 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do. The card IDs below belong to this issue, not to #992's cards or the Decide spec's numbered decisions.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Should these edits wait for RP-5 (#1002, step 5 of #992)? This issue is filed blocked by #1002 (an edge proposed on 2026-12-01, INFERRED), but decision 10 (owner, 2026-11-27, "yes, now") said the two pull requests go now, before any Decide code. | `D1-a`: keep the edge; both wait for RP-5, which builds citation checking into the core first. `D1-b`: remove the edge; both go now, and RP-5 reuses the shared check made here (RP-5's body says whichever lands first owns the function). `D1-c`: split: the lens edit goes now, the shared check waits for RP-5. | `D1-b`, because it follows the owner's earlier "yes, now" answer and still leaves one shared check, since RP-5 is told to reuse it (Agent triage) | OPEN. Removing the edge is a GitHub write that needs the owner's go. |

*Written 2026-12-01 by the Task 3 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it on `origin/integration` at `51fc62701`, 2026-12-01 21:15 UTC), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Pull request 1: add `decide` to `LENSES` in `findings_v2.py`, with a test that a `decide` finding line validates and that clustering of a `decide` finding behaves as written in the pull request (no primary citation role exists for it today).
- G2: Pull request 2: lift `verify_cmd._check` into one shared citation check with a `hard_fail` parameter, keeping its snapshot, path-boundary and cited-line checks; `review verify-citations` keeps today's behaviour (flag, not fail) by default.
- G3: Each pull request goes to the owner for review (Decide spec decision 8, owner, 2026-11-27, "I am the reviewer").
- N1: No Decide code (`review/decide/`), no Decide skill or agents; those stay in #917.
- N2: Do not change the cluster fingerprint, the reflect contract, or the meaning of the existing three lens values.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The lens list is the closed tuple `("spec", "reflect-pre", "reflect-post")` | VERIFIED | `sed -n 36p src/superclaude/cli/review/findings_v2.py` |
| F2 | No test asserts the tuple itself; tests use lens values only | VERIFIED | `grep -rn "LENSES" tests/review/` prints nothing; `sed -n 161,164p tests/review/test_review_findings_v2.py` |
| F3 | `PRIMARY_ROLES` has no `decide` entry, and the lookup falls back to an empty tuple | VERIFIED | `sed -n 67,71p src/superclaude/cli/review/cluster.py` and `sed -n 133p src/superclaude/cli/review/cluster.py` |
| F4 | `_check` is the citation checker in `verify_cmd.py` (missing-file, outside-root, unreadable, line-range and quote checks) | VERIFIED | `sed -n 42,73p src/superclaude/cli/review/verify_cmd.py` |
| F5 | The Decide spec's decisions 8, 9 and 10 are posted on #917 | VERIFIED | `gh issue view 917 --repo IronbellyOrg/IronClaude --json comments` (part 2 of 2, https://github.com/IronbellyOrg/IronClaude/issues/917#issuecomment-7224746992) |
| F6 | #917 lists "engine edits beyond the first slice" as out of its scope | VERIFIED | `gh issue view 917 --repo IronbellyOrg/IronClaude --json body` (section "Out of Scope") |
| F7 | `origin/integration` was at `51fc62701` when this draft was written | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |
| F8 | This issue, not #549 and not a sub-issue of #992, holds both pull requests: the owner's go of 2026-12-01 named this follow-up as the home of "the engine edits the Decide spec proposes" and barred writes on #549; this replaces the location part of decision 9 and keeps its intent that the parent's close rule stays unchanged | INFERRED | `gh issue view 992 --repo IronbellyOrg/IronClaude --json body` (out-of-scope line links this issue) |

## What was tried

- **Tried and wrong.** The Decide spec planned to file these edits under #549 (decision 9); on 2026-12-01 #549's work moved to #992 and agents may not write on #549, so the edits had no home (VERIFIED from F5 and #992's body). This issue is that home (F8).
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** Two pull requests, each small (INFERRED: under 150 changed lines each), each with tests. **Drawback:** `decide` gets no primary citation role, so its clustering fingerprint has no primary citation until a later change adds one (INFERRED from F3). **Rollback:** Revert either pull request; the default of the shared check keeps today's flag-only behaviour.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: src/superclaude/cli/review/findings_v2.py; src/superclaude/cli/review/verify_cmd.py; one new shared module under src/superclaude/cli/review/ only if the lifted check needs its own file (name chosen in the pull request); tests/review/test_review_findings_v2.py; tests/review/test_review_verify_citations.py; tests/review/test_review_cluster.py (only the `decide` clustering test of G1); tests/review/test_review_manifest.py (only the engine-edit guard check); keep each pull request under 150 changed lines (INFERRED estimate).
- Do not edit `src/superclaude/cli/reflect/`, the reflect skill, `cluster.py`'s fingerprint, or `manifest.py`'s stage tuple (pinned by `tests/review/test_review_manifest.py`).
- Related issues and pull requests:
  - #917 (open, claimed by clayphi on 2026-12-01): the Decide skill; its spec holds decisions 8, 9 and 10. Its claim's next step plans the Decide first slice, which may schedule these same two edits (see Re-check 1a). Linked only; nothing is written on it from here.
  - #992 (open): the Review Panel parent; this issue is a follow-up named in its out-of-scope line, not a sub-issue.
  - #1002 (RP-5, open): blocks this issue (proposed edge, INFERRED; see card D1); its core citation check and the shared check here must be one function.
  - #549 (open): named in decision 9; nothing is written on it.

## Done when

- [ ] A `decide` finding line validates and an unknown lens is still refused: `uv run pytest tests/review/test_review_findings_v2.py -q`.
- [ ] The shared check fails hard when asked and only flags by default, and `review verify-citations` output is unchanged on its existing fixtures: `uv run pytest tests/review/test_review_verify_citations.py -q`.
- [ ] The Decide spec's engine-edit guard (section 12 "Test plan", item 15, posted on #917: the default manifest output, the pinned stage tuple and the 13 recorded manifests are unchanged) holds: `uv run pytest tests/review/test_review_manifest.py -q`; if that test does not cover the recorded manifests, the pull request adds a check that does (UNVERIFIED which it covers today).
- [ ] Tests, lint and sync pass: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect -q`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built; the lens tuple and `_check` exist unchanged. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. Card D1's answer: if it is `D1-a`, `gh issue view 1002 --repo IronbellyOrg/IronClaude --json state` must print `CLOSED`, or stop. If it is `D1-c`, the same holds for pull request 2 only. If it is `D1-b`, or before pull request 2 under `D1-c`, check whether RP-5 already lifted the citation check (`git show origin/integration:src/superclaude/cli/review/verify_cmd.py | grep -n "^def _check"` prints nothing once it has moved, and RP-5's last comment on #1002 names the shared function) and reuse it instead of writing a second one.
1a. #917 (the Decide skill) was claimed by clayphi on 2026-12-01 and its next step is a plan for the Decide first slice: read that plan (read only, no write on #917) and, if it schedules the same two edits, stop and ask the owner which issue builds them.
2. `sed -n 36p src/superclaude/cli/review/findings_v2.py`: expect the three-value tuple; if `decide` is already there, G1 is done elsewhere, so stop and report.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Case bans: no Decide module code; no write on #917 or #549; edit `src/superclaude/`, never `.claude/` (run `make sync-dev`); rebase onto `origin/integration` before pushing; pass `--repo IronbellyOrg/IronClaude` on every `gh` call and no Orca `--issue` or `--pr` flags; no comment or dependency edge on #550, #520, #487, #877, #733, #734 or #890.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** What clustering does with a finding whose lens has no primary role beyond the empty lookup (F3). Whether `_check`'s quote check needs changes for Decide's quotes. The size estimates.

## [/AGENT]

<!-- issue-template: standard -->
