R10.01 OK
R10.02 OK
R10.03 OK
R10.04 OK
R10.05 OK
R10.06 OK
R10.07 OK
R10.08 OK
R10.09 OK
R10.10 MISMATCH The guide says each wave of the wave skills says what must be ready before it starts and what it must produce, but src/superclaude/skills/sc-workflow-protocol/SKILL.md has Entry/Exit text only for Waves 0 and 1 (lines 47 and 63); Waves 2, 3, 4, 4R and 5 (lines 71-105) have none, and the adversarial steps are not waves.
R10.11 OK
R10.12 OK
R10.13 OK
R10.14 OK
R10.15 MISMATCH The evidence note "only individual skills use .superclaude/memory" is false: src/superclaude/modes/MODE_Task_Management.md:15-18 and :36, src/superclaude/agents/pm-agent.md:56-69, src/superclaude/commands/pm.md:12-16 and src/superclaude/skills/sc-pm-protocol/SKILL.md:45-54 also use it (the sentence itself is gone from the guide, but the cited reason is wrong).
R10.16 MISMATCH Grep of --compliance over src/superclaude also hits src/superclaude/skills/sc-validate-tests-protocol/classification-algorithm.yaml:480 ("user explicitly specifies tier with --compliance flag"), a skill file the evidence omits, so "No other command or skill uses the --compliance flag" is not supported as written.
R10.17 MISMATCH The quoted rule "The ONLY valid ... tier values" is at src/superclaude/commands/task.md:58 and :108; line 65 is the TIER: [STRICT|STANDARD|LIGHT|EXEMPT] template line, not that sentence (the four tier names themselves are correct).
R10.18 OK
R10.19 OK
R10.20 OK
R10.21 OK
R10.22 OK
R10.23 OK
R10.24 OK
R10.25 OK
R10.26 OK
R10.27 OK
R10.28 OK
R10.29 OK
R10.30 OK
R10.31 OK
R10.32 OK
R10.33 OK
R10.34 OK
R10.35 OK
R10.36 OK
R10.37 OK
R10.38 OK
R10.39 OK
R10.40 OK
R10.41 OK
R10.42 OK
R10.43 OK
R10.44 OK
R10.45 OK
R10.46 OK
R10.47 OK
R10.48 OK
R10.49 OK
R10.50 MISMATCH src/superclaude/core/RESEARCH_CONFIG.md (installed: listed in KNOWN_CORE_FILES) has "## MCP Integration" at line 135 with a table of Server / Role / Fallback (tavily -> native websearch, playwright -> tavily extraction, context7 -> tavily search) and line 133 "Server fallbacks are in the table below", so "No installed core file ... holds a fallback table" is false.
R10.51 OK
R10.52 OK
R10.53 OK
R10.54 OK
R10.55 OK
R10.56 OK
R10.57 OK
R10.58 OK
R10.59 OK
R10.60 OK
R10.61 OK
R10.62 OK
R10.63 OK
R10.64 MISMATCH "add exactly one token" is wider than src/superclaude/core/CODEGRAPH.md: line 14 adds two tokens (graph:version_mismatch plus graph:provenance_unproven) when the CLI version differs from the pin; the cited lines 28 and 32 do not say "exactly one".
R10.65 OK
R10.66 OK
R10.67 OK
R10.68 OK
R10.69 OK
R10.70 OK
R10.71 OK
R10.72 OK
R10.73 OK
R10.74 OK
R10.75 OK
R10.76 OK
R10.77 OK
R10.78 OK
R10.79 MISMATCH The new text "No framework file switches a persona on" (guide line 875) is still contradicted by src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:215-218, a framework file that picks personas itself when --personas is absent (a fixed list for --strategy enterprise, else a domain default), and by the guide's own third bullet.
R10.80 OK
R10.81 OK
R10.82 OK
R10.83 OK
R10.84 OK
R10.85 OK
R10.86 OK
R10.87 OK
R10.88 OK
R10.89 OK
R10.90 OK
R10.91 OK
R10.92 OK
R10.93 OK
R10.94 OK
R10.95 OK
R10.96 OK
R10.97 OK
R10.98 OK
R10.99 OK
R10.100 OK
C48 OK
C49 OK
C50 OK
C51 OK
C52 OK
C53 OK
C54 OK
C55 OK
C56 OK
C57 OK
C58 OK
C59 OK
UNROWED "(see section 5.6 for the refs pattern)" 794 (section 5.6 is the Skill-Authoring Checklist; the section titled "Size and the refs/ Pattern" is 5.4 at line 708)
UNROWED "the command carries an `## Activation` block" 846 (14 command files have no such block, for example agent.md, analyze.md, cleanup.md, design.md, document.md, explain.md, research.md, test.md; no row checks the claim across the commands that have a skill)
UNROWED "This repository uses persona names in three places" 875 (a count; persona text also appears in agents such as reflect-reviewer.md and security-engineer.md, in ISSUE-FULL.md and ISSUE-STANDARD.md, in MODE_Business_Panel.md and in many command files)
UNROWED "the Tier 2 waves (Waves 3 and 4)" 796
UNROWED "Commands and skills name the MCP servers they use in a `mcp-servers:` frontmatter line" 850 (23 skills do carry the line, but no row checks it)
