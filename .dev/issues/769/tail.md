
## Owner decisions, ranked

1. Do you publish pages (Artifacts) from person-started sessions? No: set `"enableArtifact": false` at user level after its live test (2.91 percent). Yes: step 2b only (about 0.24 percent) plus a launcher-scoped variable for worker sessions.
2. Settings scope for the key changes: tracked project `.claude/settings.json` (IronClaude only, all contributors, recommended for the cap) or `~/.claude/settings.json` (all projects; the cap saving rises from 0.72 to 1.07 percent, UNVERIFIED model).
3. May read-only reviewers run without your `CLAUDE.md` files (`omitClaudeMd`)? Tier 1 after a proof run (0.14 percent); Tier 2 only after the seeded-defect A/B (0.29 percent). Yes: they lose the freshness rules and need the hook copy. No: they keep both.
4. One combined agent-frontmatter PR (recommended) or separate PRs on the same files.
5. Is the `integration` branch workflow in the project `CLAUDE.md` Git Workflow still real (the PR rule bases on `master`)? Is the Orca project-id paragraph (dated 2026-11-02, "source unverified") still true? Stage 1 keeps both until you answer.
6. BMad skills (46 skills, 25 calls): leave, name-only, or remove from the main checkout; plus the 14 installed skills with no source here.
7. Release path for the hook and core-file changes through the Coder template (the template is the only update path).
8. May removed project `CLAUDE.md` text be archived in `docs/developer-guide/technical-architecture.md`?
9. Approve the codegraph paragraph trim and the routing-table cell trim (about 1,000 bytes) before the next install, or install as is (+1,070 tokens per session, 0.39 percent).
10. Drop `Skill` (later `Agent`, `Team*`) from `rf-qa`, `rf-qa-qualitative`, `rf-analyst`.
11. Who runs the live pilots (they need a real Claude session; the research agents may not run `claude`).
12. Accept one prompt-cache rebuild in sessions already running when a deny rule or switch appears.

## UNVERIFIED (none of these may drive a decision until proven)

- That `disallowedTools` removes the tool definitions (and, for `Skill`, the listing) from a subagent request; that `enableArtifact:false` removes all three Artifact definitions (if only one drops, the saving is about 1.6 percent).
- That `omitClaudeMd` is honoured by Claude Code 2.1.331 and also skips imports.
- That `skillListingBudgetFraction: 0.006` gives about 18,000 characters, and its effect on subagents.
- That `agent_type` arrives as `general-purpose` for general-purpose subagents (a temporary logging hook in a disposable session settles it).
- Cost weights (fresh 1.0, cache write 1.25, cache read 0.1, output 5.0) and the cache lifetime for our gateway; the "every later turn re-reads the whole prefix" model.
- Reach counts cover the whole history; recent weeks run fewer rf and audit agents, so S2.2, G2 and G3 would save less today (rank 5: 0.106 percent over 14 days).
- Whether the Artifact built-in skills leave the listing (counted as 0).

## Also found while measuring (not filed here)

- Repeated whole-conversation cache re-writes cost about 3.1 percent of the bill (1,117 re-writes of about 301,000 tokens); cause unknown; needs a separate read-only investigation.
- RTK and Headroom (tool-output compressors) save 0.07 to 0.45 percent on this fleet (ceiling 2.6 percent) and risk extra turns and cache busts: not recommended.

<!-- sc:issue:create template=issue-feature-simple -->
