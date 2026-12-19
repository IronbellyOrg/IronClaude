<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: <reason>" when a part has nothing to say; never guess and never delete a part. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (factors: issue #923). Never write the literal claim or accuracy-check markers of the issue command in a comment. -->

## [HUMAN]

**TL;DR.** The review engine has two ways to combine reviewers' findings (`review merge` into the ledger, and `review cluster`, which groups the same defect and marks disagreements "disputed"), while adversarial debate (`sc-adversarial-protocol`) lives only inside reflect's legacy Tier 2 path. **Add debate as an engine merge strategy: define how disputed findings go into a debate and how its result comes back in the shared finding format, so any caller can use it; first answer card D1 below on what the debate acts on.** Nothing is built; reflect's legacy debate stays authoritative and unchanged, and this issue is a follow-up the owner asked for when answering card D1 of #992 (`D1-a`, 2026-12-01), not part of #992's close rule.

**Decisions: 2 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do. The card IDs below belong to this issue, not to #992's cards.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | What does the engine's debate strategy act on? | `D1-a`: only clusters that `review cluster` marks disputed; agreed findings skip the debate. `D1-b`: every cluster. `D1-c`: whole reviewer reports, as `sc-adversarial-protocol` compares 2 to 10 artifacts today. `D1-d`: leave debate inside reflect only. | `D1-a`, because the clusterer already finds the disagreements, so debate is spent only where reviewers disagree, and the output stays one finding per cluster in the shared format (Agent triage) | OPEN. Blocks G1 and G2. |
| D2 | Which caller uses the strategy first (G3)? | `D2-a`: reflect's Tier 2 in shadow mode, recorded only, so no verdict changes. `D2-b`: spec-panel's review loop. `D2-c`: no caller yet; ship the contract and engine step only. | `D2-a`, because reflect already runs a debate today, so the two results can be compared side by side without changing any verdict (Agent triage) | OPEN. Blocks G3 only. |

*Written 2026-12-01 by the Task 3 drafting agent.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it on `origin/integration` at `51fc62701`, 2026-12-01 21:15 UTC), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: A written input and output contract for a debate strategy: what goes in (per card D1), what comes back (findings in the end-state core format named by RP-4's plan, #1001), and how the run manifest's existing `debated` stage records it.
- G2: A deterministic engine step that prepares the debate input and checks the debate output against that contract; the agents (debate-orchestrator, merge-executor) stay in the skill, because the engine CLI runs no agents (INFERRED).
- G3: One caller uses it behind a flag that is off by default, with a recorded test run.
- N1: Do not change reflect's legacy Wave 4 debate, its contract 1.9.0, or `sc-adversarial-protocol`'s existing modes; they are inputs, not targets.
- N2: Do not change the default merge of any caller.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | Reflect Tier 2 merges through `sc-adversarial-protocol` in Wave 4 | VERIFIED | `sed -n 161,163p src/superclaude/skills/sc-reflect-protocol/SKILL.md` |
| F2 | Under the default engine `legacy` the panel code is never called; in shadow mode the legacy debate stays authoritative | VERIFIED | `sed -n 311p src/superclaude/skills/sc-reflect-protocol/SKILL.md` and `sed -n 338p` of the same file |
| F3 | The run manifest's stage list already has a `debated` stage | VERIFIED | `sed -n 40,53p src/superclaude/cli/review/manifest.py` |
| F4 | `review cluster` marks a cluster disputed when findings disagree (for example on `deviation_class`) | VERIFIED | `grep -n "disputed" src/superclaude/cli/review/cluster.py \| head` |
| F6a | `docs/reference/review-panel-callers.md` does not exist yet; RP-2 (#998) creates it, and RP-12 (#1009), which blocks this issue, updates it | UNVERIFIED until RP-2 closes | `ls docs/reference/review-panel-callers.md` |
| F5 | `sc-adversarial-protocol` is a skill for 2 to 10 artifacts with the `debate-orchestrator` and `merge-executor` agents | VERIFIED | `ls src/superclaude/skills/sc-adversarial-protocol/ src/superclaude/agents/debate-orchestrator.md src/superclaude/agents/merge-executor.md` |
| F6 | `origin/integration` was at `51fc62701` when this draft was written | VERIFIED (volatile) | `git fetch origin && git rev-parse --short origin/integration` |

## What was tried

- **Tried and wrong.** The 2026-11-11 design kept the debate in reflect ("reflect keeps briefs, blind calibration, the evidence gate, the rubric, the debate and the contract builder", line 23), so the engine never gained a debate strategy (VERIFIED: `.dev/brainstorms/20261111T182026-reflect-tier2-panel-replacement/merged-requirements.md`, architecture C).
- **Rejected.** N/A: none beyond the options in the decision table above.
- **Proposed.** A contract document plus one engine step and its tests, then one caller behind an off-by-default flag. Size M to L (INFERRED); keep each pull request under 600 changed lines. **Drawback:** Debate costs model calls; an unbounded strategy could multiply review cost, so the contract needs a cap. **Rollback:** Revert the pull requests; the flag is off by default, so no caller changes.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration`. Allowed files: one new engine module under src/superclaude/cli/review/ (name chosen in the pull request) and its command registration in src/superclaude/cli/review/__init__.py; tests/review/ (new test file); docs/reference/review-panel-callers.md (a section on the strategy; the file is expected from RP-2, #998, see F6a, UNVERIFIED); the caller's skill file for G3 only; keep each pull request under 600 changed lines (INFERRED estimate).
- Read, do not edit: src/superclaude/skills/sc-adversarial-protocol/, src/superclaude/skills/sc-reflect-protocol/SKILL.md, src/superclaude/cli/reflect/.
- Related issues and pull requests:
  - #992 (open): the Review Panel parent; this issue is a follow-up named in its out-of-scope line, not a sub-issue.
  - #1009 (RP-12, open): blocks this issue (proposed edge, INFERRED: the strategy should build on the unified core after the cross-caller test).
  - #1001 (RP-4, open): its plan names the end-state core finding format the debate output must use.

## Done when

- [ ] The contract document exists and names input, output, cap and the manifest stage: `grep -n -i "debate" docs/reference/review-panel-callers.md`.
- [ ] The engine step refuses a debate output that does not match the contract and accepts one that does (paired tests in the new test file): `uv run pytest tests/review -q`.
- [ ] One caller runs it behind an off-by-default flag, and a run without the flag is unchanged (test named in the pull request).
- [ ] Tests, lint and sync pass: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect -q`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built; reflect's legacy debate and `sc-adversarial-protocol` exist and are not to be changed. Your first output is a recommendation to the owner (ironbelly) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `gh issue view 1009 --repo IronbellyOrg/IronClaude --json state`: expect `CLOSED`; if it is open, this issue is still blocked, so stop.
2. `gh issue view 1001 --repo IronbellyOrg/IronClaude --json state,comments`: the merged RP-4 plan names the end-state core finding format; use it for the debate output.
3. `sed -n 40,53p src/superclaude/cli/review/manifest.py`: expect the `debated` stage; if the stage list changed, say so and stop.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Case bans: no change to reflect, its contract or `sc-adversarial-protocol`; edit `src/superclaude/`, never `.claude/` (run `make sync-dev`); rebase onto `origin/integration` before pushing; pass `--repo IronbellyOrg/IronClaude` on every `gh` call and no Orca `--issue` or `--pr` flags; no comment or dependency edge on #550, #549, #520, #487, #877, #733, #734 or #890.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** That `docs/reference/review-panel-callers.md` exists (F6a; if it does not, stop and ask the owner where the contract goes). That the engine CLI cannot run agents (G2 relies on this; it is read from how the skills split the work, not from a stated rule). Which caller should use the strategy first. The size estimates.

## [/AGENT]

<!-- issue-template: standard -->
