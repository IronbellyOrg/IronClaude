---
topic: "Close the remaining gaps of the owner's 2026-12-02 decision that a coordinator's relay of the owner's own words counts as a Ruling (relay record content: quote, exact scope and date in the Ruling line's <what> field; limit to the coordinator that owns the worker; which agent records the Ruling in the coordinator's resume procedure). Owner decisions that bind the work are in .dev/issues/1078/issue-summary.md under 'Decided for this work (iteration 4)'. @.dev/troubleshoot/bug-coordinator-relay-owner-own-words-20261212012541/REPORT.md"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-12T01:44:30Z
---

# Seed Brief: coordinator-relay-owner-decision-gaps

The dialogue ran without a person (no `--interactive`): the Clarify and Validate answers below come from the troubleshoot report, the issue summary and the story's decided block, all read in this session.

## Problem Statement

Issue 1078 reported that a worker halted for a Ruling (`E-HALT-QA`, `E-NO-RULING`) refused the owner's approval because a coordinator had relayed it, so the owner had to type it into the worker's session. Commit ecea0ba3a (merged through PR 1227, per the claim's accuracy check) already put the relay into WC-3 as clause (c). The troubleshoot report (status partial, calibrated confidence 0.58) found that the owner's decision is still only partly written: the relay record does not have to carry scope and date in the same way in all places, nothing says a relay counts only from the coordinator that owns the worker, and the coordinator's resume procedure does not say which agent writes the Ruling line before its check. The work is a wording and pin-test change across the worker contract, two skill refs, their plugin mirrors and one test file; no code path is changed.

## Known Context

- WC-3 clause (c) (`src/superclaude/core/WORKER-CONTRACT.md:60`) already requires a relay to quote the person's words and name the exact scope, "recorded with ... the relaying coordinator's name, the person's quoted words and the time". Line 64 (Recording) says "and the date" after the dashboard alternative. `ledger.md:68` and `qa.md:256` name only the relayed words and the coordinator for the `<what>` field; the one relay example, `ledger.md:208`, has no date.
- WC-17 plan approval (`WORKER-CONTRACT.md:67`) takes the relay "as WC-3 defines it" and lists only the reply to the worker's own `ask`; WC-18 (`:393`) says a peer message never counts as the human's approval. The launch guard denies `--to` on a bound worker's `send` and `ask` (`launch-level-guard.sh:639-679`), but nothing checks who sent an inbound message and nothing checks who wrote a Ruling line (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:720`).
- The coordinator's "After an `/sc:implement` stop" procedure (`WORKER-CONTRACT.md:341-362`) lifts the freeze on "a confirmation as WC-3 defines it" (which includes a relay), but its pre-resume check requires the Ruling line to be in the ledger already and says the coordinator "never edits" it. Line 469 (Publish order) shows the coordinator already records a Ruling line in one other flow.
- The pin test `tests/skills/test_confirmation_channels.py` passes (11 tests) and pins the clause (c) string (`CHANNELS`), the never-counts list, the timing sentence and a rule that any line naming a coordinator's relay carries a negator; it pins no date and no owner limit. A wording change inside clause (c) breaks `CHANNELS[2]` and `CLAUSE_C_DEFINITION` until they move with it.
- Installed copies under `~/.claude/` on this host are identical to `src/superclaude/`. Plugin mirrors exist only for `ledger.md`, `qa.md` and the skill `SKILL.md`; the contract has none.
- Owner decisions for this story (issue summary, "Decided for this work (iteration 4)"): relay limited to the coordinator that owns the worker; an unattended run never writes a Ruling line itself (so #733's UI-20 stays); the agent in the resumed session records the Ruling from a relay carrying quote, scope and date; the owner records the exact new WC-3 sentence in the pull request so #733, #776 and #794 quote it; WC-17 and the typed `--commit-tasks` flag stay unchanged.

## Constraints

- Change only rule text and its pin test; no hook, script or CLI change (a worker-side sender check was not found and would be a new feature).
- WC-17 (`WORKER-CONTRACT.md:67`) and the typed `--commit-tasks` flag (`commit-step.md:117,122`) stay unchanged; the relay channel must not widen "grant row".
- The relay channel stays limited to the worker's own coordinator, never a peer coordinator (WC-18, issues 725 and 1091).
- A bare "approved", a file, silence, a generic go-ahead, another agent's opinion and a coordinator's own word or summary still never count.
- Installed primitives must not name `src/superclaude/` paths (project rule); `qa.md` text is also checked for that by the pin test.
- The edits must keep installed copies, plugin mirrors and `make verify-sync` consistent; the contract has no plugin mirror.
- The pinned strings of the existing test move together with any wording they pin.
- Base branch is `integration`.

## Success Criteria

- REQ-1078001 from the issue: the three channels all count as the person's confirmation for a Ruling, a grant row and a pass record in WC-3, `ledger.md`, `qa.md` and the plugin mirrors; the relay carries the person's quoted words (or the dashboard answer row id), the exact scope and the date, and the worker writes them into the `<what>` field of the Ruling line; the test pins the new rule and still fails on text that counts a file, silence, a generic go-ahead or another agent's own opinion; a worker halted for a Ruling no longer asks the owner to type into its own session.
- One new WC-3 sentence the owner can quote in the pull request.
- Every place that states what a relay record holds says the same (quote, exact scope, date) and the owner limit is written once and pointed to from the others.
- The coordinator's resume procedure names the agent that records a relayed Ruling before its check.

## Open Questions

- Where is the owning-coordinator limit written: a separate sentence next to the definition (leaves the pinned clause (c) string alone) or inside clause (c) (breaks the pin until it moves)? The drafted wording cited "the route of WC-17" but WC-17 lists only the reply to the worker's own `ask`; terminal-typed text is covered by no rule.
- Is the target "the date" or "the time" (line 60 says "the time", line 64 "the date")? The story says date.
- In the freeze procedure, which agent writes the Ruling line from a relay before the item 3 check, given that the coordinator "never edits" the ledger and a worker Task dispatched by a coordinator may carry `--unattended` (unobserved)? How does this fit "an unattended run never writes a Ruling line itself"?
- Does a relay from the worker's previous coordinator after a Run rebind count?
- A generic quote ("yes") where the coordinator, not the person, names the scope: counts or not?
- Are the doc-only edits in scope (architecture reference lines 719, 725 and 888; `HOW-WE-WORK.md:114`)?
- How is "the coordinator that owns the worker" made checkable when no mechanism reads a coordinator's name?

## Enrichment Context

Codebase enrichment ran (quality_tier: primary; two Augment searches plus the parent's direct reads); research enrichment was skipped (no external framework in the topic). Full artifact: `enrichment/codebase-context.md`. Summary: the three edit surfaces are `WORKER-CONTRACT.md` (WC-3 at lines 55-67, the freeze procedure at 341-362), `refs/ledger.md` and `refs/qa.md` of the implement skill with their plugin mirrors, and the pin test; the same relay rule is restated in `HOW-WE-WORK.md:114` and the architecture reference; no code change is needed or wanted. The search also returned archived research copies of the pre-PR-1227 rule, which are history, not source.
