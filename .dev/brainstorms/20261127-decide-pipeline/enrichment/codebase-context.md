# Enrichment: codebase context for Decide (quality_tier: primary, Augment search plus git and ls reads, 2026-11-27)

## Decision record legend (the pipeline must parse it)
Source: `git show origin/integration:.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md`, line 79.
States: ANSWERED = the owner answered; ACCEPTED = the debated recommendation accepted for the agent (reversible, no grant); OPEN = needs the owner; OPEN, SHRUNK; TRIMMED (default applies) = labelled a default, never an owner answer; DEFERRED = waits for a named event; MOOT = overtaken.
Line 77: the triage that cut 11 questions to 3 "was an agent recommendation after a three-way debate, not an owner answer".
Implication: the legend is in the record's own prose, not machine-readable; the pipeline needs a per-record legend map (state word to authority label) that is read from the record and shown on the card, and any state word not in the map is labelled unverified.

## Reusable pieces already in the repo
- `src/superclaude/skills/sc-adversarial-protocol` (debate and merge), `src/superclaude/skills/sc-issue-protocol` (tiered workers, orchestrator does all GitHub writes).
- Tiered worker pattern: `src/superclaude/agents/issue-worker-t1.md` pins `model: claude-gw-tier1b`, no `model` parameter at spawn; tools Read, Grep, Glob, Write, Bash; writes only under `.dev/issues/`.
- Installed only (not in this worktree's src, found by the search under `.dev/experiments/346-validation/phase5/final-bundle/builds/`): `sc-review-ledger/scripts/review_ledger.py` (script is the only ledger writer, atomic ingest, 3-review cap) and `sc-spec-panel-stoprule-protocol/scripts/stoprule.py` plus `agents/finding-grader.md` (model sonnet, tools Read, reads no files, replies JSON lines only, blind to the document under review).
- Debate precedent: the five files under `.dev/issues/409/alignment-review-20261127/debates/` (single agent, self-debate; weak).

## Gaps
- No existing script validates a decision pack's fields or authority labels.
- No existing blind-reader test agent.
- Whether the installed-only skills can be depended on from a new skill: UNVERIFIED (check `~/.claude/skills/` at build time; the dual-surface rule in CLAUDE.md applies).
