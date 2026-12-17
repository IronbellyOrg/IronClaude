# Final position, part 3 (skills listing)

Inline, one agent. I did not re-read the other four CROSS-EXAM files; I judge S1 to S9 on my own evidence.

## 1. S1 to S9

- S1 agree. The table must also carry `tools` for allowlisted agents, because `tests/agents/test_tavily_tool_parity.py` and `test_codegraph_rosters.py` read them; keep those two passing unchanged.
- S2 agree. Step (3): Skill goes on every agent without a tools list except `debate-orchestrator` (6 real `sc-adversarial-protocol` calls) and `merge-executor` (2 workflow calls). Step (5) rf reviewers: `rf-qa` 2, `rf-qa-qualitative` 2, `rf-task-researcher` 5 calls, all incidental harness skills (`artifact-design`, `claude-api`, `orca-cli`); `rf-analyst` 0.
- S3 agree (rank 1's number, not mine).
- S4 agree. Add: the removable part is the listing above its names floor (about 5.3k of 30k characters stay), so the whole-listing ceiling is about 2.1 percent, ours about 1.5.
- S5, S6, S8, S9 no objection; outside my evidence.
- S7 agree. One more reason: the pilot below uses an untracked file, so nothing is committed until proven.

## 2. Issue section (paste-ready)

**Lower the skills-listing cap (settings only; no skill, command or agent text changes)**

What: add `"skillListingBudgetFraction": 0.006` to the tracked `.claude/settings.json` (IronClaude checkouts only) after the pilot passes. Names of all skills and commands stay listed; only descriptions of the least-invoked ones drop. Do not set `skillListingMaxDescChars` and do not rewrite descriptions (see 3b). Never use `disable-model-invocation`, `user-invocable: false` or `skillOverrides` of `user-invocable-only` or `off` on our entries: the docs say Claude then cannot invoke them, and commands and workers call protocols through the Skill tool.

Saving per Claude-model session that carries the listing (cap about 24k / 18k / 12k characters): about 2.2k / 4.4k / 6.6k tokens; share of the whole bill 0.5 / 1.2 / 1.7 percent. Added to Skill removal from agents (combined change set): 0.7 / 1.5 / 2.0 percent in total, not the sum of the two (the agent saving shrinks about 40 percent once the cap is lower).

Risk: the model auto-picks rarely used skills less often (77 of 145 of our entries were never called). Exact-name calls and typed `/sc:` commands are unaffected. Likelihood medium, severity low.

Gate: pilot passes (3a); the table test of S1 and a new `tests/skills/test_listing_invocability.py` pass (every `Skill <name>` in `src/superclaude/commands/*.md` resolves to a skill directory or frontmatter `name:`; no hiding flag in `src/superclaude`).

Measure: re-run `s8_detail.py` on later sessions; median `sysmsg:skills` characters per model, and median start-up tokens, main and subagent separately.

Rollback: delete the key (live reload).

## 3. Extra tasks

**(a) Pilot.** Setting names: `skillListingBudgetFraction` (number above 0, at most 1, default 0.01), alternative fixed count `SLASH_COMMAND_TOOL_CHAR_BUDGET` (docs). Run in one disposable interactive session, same model as the baseline, either with `claude --settings '{"skillListingBudgetFraction":0.006}'` (session-only) or an untracked `.claude/settings.local.json`. The person running it must show, from that session's first request in the transcript:
1. The length of the "The following skills are available" block is about 18,000 characters (accept 17,000 to 19,000) against the same-model baseline (30,025 median on Claude models; 25,591 on some others). This is the number that proves it worked. If it is not near 60 percent of the baseline, compute `0.01 x 18,000 / (block length at 0.01)` and repeat, or switch to the fixed-count variable.
2. Every skill and command name still appears (compare with `ls ~/.claude/skills ~/.claude/commands/sc`).
3. The 20 most-called entries (`size-table.md`) still show descriptions.
4. `/sc:brainstorm` loads its protocol; one command-to-command Skill call succeeds.
5. Start-up tokens fall by about 4,000 on a Claude model. Only then commit the key.

**(b) Step B (rewriting 22 descriptions).** Dropped from the plan. It saves about nothing under the cap and carries pinned-test risk (closeout ending, `/sc:help`). It would only matter with a 400-character limit, and I now also drop that key: the harness removes whole descriptions of unused skills, which is gentler than truncating trigger text at the end of used ones. Optional later, for quality only. The one fix to keep: the installed `sc:agent` copy has no description (source has one), so a reinstall refreshes it.

## 4. Open owner decisions, ranked

1. Scope: project `.claude/settings.json` only (recommended) or every project via `~/.claude/settings.json`.
2. Accept that rarely used skills lose their description (names stay).
3. rf reviewers: remove `Skill` from `rf-qa`, `rf-qa-qualitative`, `rf-analyst`, `rf-task-researcher` (zero protocol use).
4. BMad (46 skills, 25 calls): leave, name-only, or remove from the main checkout; and the 14 installed skills with no source here.
5. Who runs the pilot (needs a live Claude session; I may not run `claude`).
