---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-072926
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Never start the estimate agent with a name (issue 1961)

Source: ./source.md
Goal: The claim rules forbid passing `name` when the estimate agent is started, say why, and name a named start as a cause of a missing `guard.log`; a test fails if that text is removed.

## Constraints

- Design choice: write the rule only. Do not register the estimate guard in any settings file, do not change `.claude/settings.json`, any installer hook list, or the guard script.
- Do not edit `src/superclaude/agents/issue-estimator.md` (its text is pinned by a hash in `tests/agents/test_agent_frontmatter_policy.py`).
- Do not edit `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`: the shipped estimate table stores a hash of that file's text outside its constants block, so a prose edit would make the table stale.
- The existing phrase "never pass the `model` parameter" stays word for word (`tests/skills/test_issue_protocol.py`).
- No file under `.claude/` is staged. Source of truth is `src/superclaude/`.

## Phase 1: Claim rule

## Task 1: Add the no-name rule and the new cause to the claim text

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, Wave 4 step 4b:
- in item `c.`, after the sentence that forbids the `model` parameter, add one sentence: "Never pass the `name` parameter either: in an interactive session with agent teams on, a named spawn from the main conversation starts as a team member, and the guard hook declared in the agent's own file does not run for it."
- in item `d.`, change the causes list to "(possible causes: estimator started outside the root, the agent was started with a name, hook disabled, or workspace not trusted)".

In `src/superclaude/skills/sc-issue-protocol/SKILL.md`, claim-mode item 5, change the estimator parenthesis to "(never pass the `model` parameter, and never a `name`)".

Update the pinned causes string in `test_the_claim_defines_the_repository_root_and_the_checkout_text` of `tests/skills/test_issue_estimate_claim_wiring.py` to match. Then run `make sync-dev`.

Covers: REQ-1961001

Acceptance criteria:
- `refs/claim.md` item `c.` says the `name` parameter is never passed, with the reason in that one sentence; item `d.` lists "the agent was started with a name" as a possible cause.
- `SKILL.md` item 5 carries the same ban and keeps the phrase "never pass the `model` parameter".
- `uv run pytest tests/skills/test_issue_estimate_claim_wiring.py tests/skills/test_issue_protocol.py tests/skills/test_issue_estimate_constants.py -q` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:90

## Phase 2: Regression check

## Task 2: Add a test that fails when the no-name rule is removed

Depends on: Task 1

In `tests/skills/test_issue_estimate_claim_wiring.py`, add one test beside the other step 4b text tests. It reads Wave 4 of `refs/claim.md` with the existing `_wave` helper and asserts the whole no-name sentence (rule and reason) added by Task 1. In the same test, assert that claim-mode item 5 of `SKILL.md` holds "and never a `name`".

Covers: REQ-1961002

Acceptance criteria:
- The new test passes on the current text.
- With the no-name sentence removed from `refs/claim.md` the new test fails, and with it restored it passes; the observed failing and passing results are summarized in `./artifacts/t2-test.md`.

## Phase 3: Documentation

## Task 3: Correct the two documents that describe when the guard runs

Depends on: Task 1

`docs/user-guide/freshness-hooks.md` (the `estimate-agent-guard.sh` item) and `docs/developer-guide/technical-architecture.md` (the `estimate-agent-guard.sh` lines of the hooks tree) both say the guard runs only while the agent runs. Add to each a short statement that it does not run when, in an interactive session with agent teams on, the agent is started with a `name` from the main conversation, so the claim never passes one.

Covers: REQ-1961004

Acceptance criteria:
- Both documents state the named-start exception and change nothing else.
- `make verify-sync` and `make lint` pass.

## Phase 4: Recorded finding

## Task 4: Record whether agent-file hooks run for a named subagent

Depends on: Task 1

Write `./artifacts/t4-named-hooks.md` with one sentence for the pull request body, and its sources: (a) https://code.claude.com/docs/en/sub-agents (a named spawn from the main conversation launches as a teammate when agent teams are on in an interactive session, unless it is a fork or passes `isolation`; in `-p` and SDK sessions a named agent runs as an ordinary subagent with its own hooks); (b) https://code.claude.com/docs/en/agent-teams, section "Use subagent definitions for teammates" (the list of definition parts applied to a teammate does not include `hooks`); (c) the observed runs in `./source.md` (named starts on Claude Code 2.1.351 left no `guard.log`, unnamed ones did). The sentence must say what was observed and must not claim the documentation states that hooks are skipped. The pull request body carries the sentence.

Covers: REQ-1961003

Acceptance criteria:
- `./artifacts/t4-named-hooks.md` holds exactly one finding sentence, both documentation links and the observed runs, and separates what the documentation says from what was observed.
