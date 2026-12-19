## [HUMAN]

**TL;DR.** The repo decides "how complex is this?" in several unconnected places: the `/sc:issue` claim rubric (hours and "more than one subsystem"), the GitHub Complexity field (set from `--depth`), and now the tier choice for the new issue templates (parent issue #921). The owner wants one reusable complexity evaluator for bugs, features, tasks, decisions and questions, with its factors defined first, and wants to know whether the existing Review Panel can host it and whether a decision model (Jev) plus a small evidence-gathering LLM can score it. **You are asked to approve the order and scope of that evaluation (3 decisions below).** Nothing is built, installed or run yet.

**Owner direction, 2026-11-27 (chat on issue 921, decision D2):** the template tier must follow complexity as well as scope, not the number of decisions: ten ultra simple decisions need no template, one ultra complex decision needs Full. The factors of complexity must be defined. Do not build a decisions-only evaluator: one reusable evaluator should score bugs, features, tasks, decisions and questions. Evaluate extending the Review Panel for it, with a panel of one Jev agent, or one Jev agent plus another LLM (for example Luna or Haiku) that gathers the evidence Jev needs. Brainstorm how a decision model like Jev works with an LLM.

**Decisions: 3 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | What is the first deliverable? | `D1-a`: a written scoring framework only (factors, scale, bands, labelled examples). `D1-b`: the framework plus a reference evaluator script. `D1-c`: leave it as it is. | `D1-a`, because the owner said Jev should be evaluated "once we have a proper scoring framework in place" (Inference from Owner direction) | OPEN. N/A: no dependency |
| D2 | Where would the evaluator live? | `D2-a`: extend the Review Panel (a panel template with a scorer slot and an evidence slot). `D2-b`: a new standalone component. `D2-c`: decide after the evaluation in this issue. | `D2-c`, because the owner asked for the Review Panel extension to be evaluated, not chosen (Inference from Owner direction) | OPEN. Depends on D1 |
| D3 | Who gathers the evidence Jev scores? | `D3-a`: a small LLM (Haiku or Luna) gathers it and writes the typed questions. `D3-b`: scripts gather the facts (`gh`, `git`, grep) and an LLM only phrases the questions. `D3-c`: scripts only, no LLM. | `D3-a`, with `D3-b` and `D3-c` kept as the baselines to beat (Agent triage: a proposed test design) | OPEN. Depends on D1 |

*Written 2026-11-27 by the coordinator session (an AI agent). Part of issue #921.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-11-27, UTC), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: Define the factors of complexity and a scoring scale that work for a bug, a feature, a task, a decision and a question.
- G2: Evaluate whether the Review Panel can host a complexity evaluator, and name the smallest change that would let it.
- G3: Brainstorm and design a measured comparison of ways a decision model (Jev) and an LLM can work together on this score.
- G4: Give issue #921 (decision D2) a tier rule written in terms of the factors.
- N1: Do not change the claim pipeline's current hours rule here; that is #721.
- N2: Do not install or live-test Jev here, and make no paid or data-sharing run without the owner's go.
- N3: Do not score or relabel existing issues.

**Facts** (re-run the command; "volatile" can change within hours).

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The claim rubric rates complexity by hours and subsystems: simple up to 4 hours in one area; medium over 4 and up to 16; complex over 16 hours, or more than one subsystem, or a security or data-migration change | VERIFIED | `sed -n 66,72p src/superclaude/skills/sc-issue-protocol/refs/claim.md` |
| F2 | The GitHub Complexity field is set from `--depth` (quick Simple, standard Medium, deep Complex), not from the issue text | VERIFIED | `sed -n 28,36p src/superclaude/skills/sc-issue-protocol/refs/labels.md` |
| F3 | Issue #721 reports four causes of a wrong estimate in claim: no per-piece hours breakdown, the detail worker is anchored on the first guess, "more than one subsystem" is undefined, and the 16-hour cut decides the launch level | VERIFIED, volatile | `gh issue view 721 --repo IronbellyOrg/IronClaude --json body --jq .body` |
| F4 | The Review Panel resolves a reviewer panel from a template: `@wonsol` (3 reviewers), `@classic` (4), `@live7` (7), with tiers and slots; tier 4 draws from GPT-6 Luna, Claude Haiku 5.5 and Grok 4.7 | VERIFIED | `sed -n 1,25p docs/reference/review-panel-live7.md` and `uv run superclaude review panel resolve --help` |
| F5 | Issue #520 (open) asks for a centralized Review Panel callable by spec-panel, workflow, reflect and other commands; #549 (open) merges related panel efforts | VERIFIED, volatile | `gh issue view 520 --repo IronbellyOrg/IronClaude --json title,state` |
| F6 | A Jev preflight pattern exists: #609 with steps #610 (closed), #611 (compare Jev with a keyword table on about 30 labelled prompts) and #612 (build only if Jev beats the table) | VERIFIED, volatile | `gh issue view 611 --repo IronbellyOrg/IronClaude --json title,state` |
| F7 | TypeSafe Jev is a "System One" decision model: it answers typed questions about text, images or state with calibrated probabilities, and is meant to replace prompt-and-parse steps and brittle heuristics | VERIFIED (skill description `typesafe:typesafe-ai`; no live call made) | the `typesafe:typesafe-ai` skill listing in a Claude Code session |
| F8 | Jev operations are documented in the repo | VERIFIED | `ls docs/docs-product/ops/jev-litellm-gateway-operational-guide.md` |

## What was tried

- **Tried and wrong.** N/A: nothing tried yet; this issue is the evaluation plan.
- **Rejected.** A decisions-only complexity scorer: the owner directed one evaluator for bugs, features, tasks, decisions and questions (Owner direction, 2026-11-27).
- **Proposed.** Three stages, in order. (1) Framework: candidate factors for the owner to confirm (Agent triage, not decided): reversibility, blast radius (repos, systems, people), evidence uncertainty (share of claims unverified), dependencies and overlaps (issues, PRs, decisions), outward action (push, merge, public post, spend), authority needed (owner-only or agent-ok), cost of waiting, time to verify or build (hours), precedent (novelty), number of options and how close they are. Each scored 0 to 3, combined into bands, with thresholds fitted to about 30 labelled items (the size #611 uses). (2) Panel: assess `superclaude review panel` and its template schema for a panel with an evidence slot (Haiku or Luna) and a scorer slot (Jev), plus the scripts-only and rules-only baselines. (3) Jev with an LLM, angles to brainstorm and test: (a) the LLM gathers evidence and writes typed questions, Jev returns probabilities, a fixed rule turns them into a band; (b) Jev scores first and the LLM explains; (c) LLM only; (d) rules only; measure agreement with owner-labelled examples. Drawback: three stages before any engine exists. Rollback: N/A: nothing changed yet. Steps: N/A: steps wait for D1.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: `integration` (the repo `CLAUDE.md`). Allowed files: N/A: no file changes yet (a framework document and a panel assessment would live under `docs/` after D1); keep any later diff small.
- `src/superclaude/cli/review/panel_cmd.py` and `docs/reference/review-panel-live7.md`: the Review Panel resolver and its templates. Read only.
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (rubric, lines 66 to 72) and `refs/labels.md` (Complexity field): where complexity is decided today. Do not edit here.
- `docs/docs-product/ops/jev-litellm-gateway-operational-guide.md`: how Jev is reached. Read only.
- Related issues: [#921](https://github.com/IronbellyOrg/IronClaude/issues/921) (parent; open; its decision D2 needs the tier rule from this), [#721](https://github.com/IronbellyOrg/IronClaude/issues/721) (open; claim complexity estimate; overlaps the evaluator), [#520](https://github.com/IronbellyOrg/IronClaude/issues/520) and [#549](https://github.com/IronbellyOrg/IronClaude/issues/549) (open; Review Panel; constrain where the evaluator can live), [#609](https://github.com/IronbellyOrg/IronClaude/issues/609), [#611](https://github.com/IronbellyOrg/IronClaude/issues/611), [#612](https://github.com/IronbellyOrg/IronClaude/issues/612) (open; the Jev-versus-table measurement pattern to reuse), [#553](https://github.com/IronbellyOrg/IronClaude/issues/553) (open; TypeSafe Jev plugin), [#463](https://github.com/IronbellyOrg/IronClaude/issues/463) (closed; Jev router research), [#920](https://github.com/IronbellyOrg/IronClaude/issues/920) (open; model combinations evaluation).

## Done when

- [ ] The owner has answered D1 to D3.
- [ ] A scoring framework document defines the factors, the 0 to 3 scale, the bands and a worked example for each of bug, feature, task, decision and question, with at least 30 labelled items in total: `ls docs/` shows the file and a reviewer re-scores 5 items to within one band.
- [ ] The Review Panel assessment says yes or no to hosting the evaluator and names the smallest change; it cites `uv run superclaude review panel resolve --help` and the template schema.
- [ ] The Jev-with-LLM brainstorm is recorded with a measurement plan, and one follow-up sub-issue exists for each mode worth testing.
- [ ] A tier rule for issue #921 decision D2 is written in terms of the factors and posted there after the owner's typed go.
- [ ] Only the allowed files changed: `git diff --cached --name-only`.

## Pick-up note

You are coming in blind. Nothing is built or run; this issue is an evaluation plan. Your first output is a recommendation to the owner (login `ironbelly`) on D1 to D3, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `sed -n 66,72p src/superclaude/skills/sc-issue-protocol/refs/claim.md`: the three-row rubric as F1.
2. `uv run superclaude review panel resolve --help`: lists `--template`, `--tiers`, `--env`, `--run-id`.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- You would call Jev or any paid model, share issue text with an external service, or install a plugin: ask first, and use public or synthetic examples only.
- You would change the claim pipeline's rubric or the GitHub Complexity field (that is #721 and the claim owner's work).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether Jev can score these questions at all (no live call made); that the candidate factors are the right ones (Agent triage); the size of the labelled set (about 30 is borrowed from #611); the owner's budget and data rules for Jev runs (a memory note says Jev may run on public fixtures within a cap; not re-read here).

## [/AGENT]

<!-- issue-template: standard -->
