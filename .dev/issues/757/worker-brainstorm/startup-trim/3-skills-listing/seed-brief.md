---
topic: "Reduce the start-up token cost of our entries in the Claude Code skills listing (skill and command descriptions, sc-*-protocol skills, BMad skills) without making any skill undiscoverable or uninvocable; weigh risks first, accept more tokens for less risk"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-11-25
run_mode: unattended, one agent, inline (owner-authorised substitution for agent fan-out)
---

# Seed Brief: skills-listing start-up cost

Socratic dialogue was answered from the lead's brief and the measurements (no person present; `--interactive` is refused under `--unattended`).

## Problem Statement
Our entries in the skills listing cost a median 7,802 tokens per session where present (fleet mean 4,952; 1.85 percent of the bill, 0.72 main + 1.13 subagent). Cut that without making any skill undiscoverable or uninvocable.

## Known Context
- Measured in this run: the whole listing is capped at about 30,0xx characters in Claude-model sessions (max seen 30,594) and 25,591 in some other models. Our entries are about 21,200 of those characters (median). Their natural, uncut size is about 36,400 characters (145 entries: 33,183 description characters plus 3,199 for names and list marks). Everything else (harness built-ins 7.8k, plugins 2.3k) brings the natural total to about 46.5k, so about 16k characters are already dropped each session by the harness.
- Docs (code.claude.com, skills and settings reference): every name is always listed; over budget the harness drops descriptions of the least-invoked skills; budget default is 1 percent of the context window (`skillListingBudgetFraction`, or `SLASH_COMMAND_TOOL_CHAR_BUDGET` as a fixed count); each entry's description plus when_to_use is capped at 1,536 characters (`skillListingMaxDescChars`); `skillOverrides` takes on, name-only, user-invocable-only, off; `disable-model-invocation: true` removes the description from context and Claude cannot invoke the skill on its own.
- Usage (unique Skill-tool call ids over all transcripts): 3,243 calls, 2,910 to our entries; 90 percent of those go to 20 of 145 entries; 77 entries were never called (15,855 description characters). Both name forms of a protocol skill are used (`sc-x-protocol` and `sc:x-protocol`).
- Subagents: 6,884 sessions carry the listing; only 215 (3.1 percent) ever call Skill; 3,870 are general-purpose (harness, no repo lever), about 3,000 are custom agents.

## Constraints
- Owner rule: lower risk beats fewer tokens.
- Project ABSOLUTE RULE: `/sc:<command>` must invoke its protocol skill; commands call each other through the Skill tool (worker contract WC-7), so no skill may become model-uninvocable.
- Edit `src/superclaude`, then `make sync-dev`; never stage `.claude/` mirrors except `.claude/settings.json`.

## Success Criteria
- Every skill and command stays invocable by the exact name its command file uses.
- Measured listing size falls in the transcripts; no new Skill-call errors.

## Open Questions
- How the harness maps 1 percent of the window to characters (UNVERIFIED).
- Whether `disallowedTools: Skill` removes the listing from a subagent (UNVERIFIED; the measured link is Skill-tool presence).
