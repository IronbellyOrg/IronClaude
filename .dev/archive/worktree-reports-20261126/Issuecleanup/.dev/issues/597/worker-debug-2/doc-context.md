# Documentation Context Card
**Generated**: 2026-11-24T11:49:47Z
**Wave**: 1.5
**Scope**: src/superclaude/core
## Release context
None found in .dev/releases/current; .dev/releases/complete absent. Branch A used native search because Augment was not exposed to the restricted worker; parent Augment retrieval succeeded separately.
## Architectural docs consulted
Branch B inventory is in wave1_5-branch-B.md. All nine consulted files are current by the prescribed mtime/header procedure: parent stat returned epoch 1795473741 for every doc and core comparison file, with no stale status marker. This proves filesystem currency only, not effective loading in captured sessions.
- Core CLAUDE, RULES and RESEARCH_CONFIG assign Context7/Tavily strengths and preserve native fallbacks.
- HOW-WE-WORK distinguishes external research from local investigation and requires callable capability.
- The developer architecture/commands-skills-agents guides describe instructions rather than a framework-wide executable research router.
## Restrictions / decisions that constrain the fix
- src/superclaude/core/RULES.md:192: "Always use the most powerful tool for each task (MCP > Native > Basic)".
- src/superclaude/core/RULES.md:195: "Leverage specialized MCP servers for their strengths (morphllm for bulk edits, context7 for docs)".
- src/superclaude/core/RESEARCH_CONFIG.md:139-141 explicitly permits native websearch as Tavily fallback and Tavily search as Context7 fallback.
- Core CLAUDE advisory flags are hints, not universally accepted command flags.
- No source edit, install, new model session, commit, staging or outward action is authorized in this diagnostic task.
## Re-frame signals
- The existing MCP preference is not missing; the bounded candidate improvement is an explicit pre-delegation capability check in the always-loaded core instructions, not a new server/installer/research agent.
- Existing deep-research source already declares both proxy/direct Context7 and Tavily tools. Declaration is not proof of effective runtime exposure.
- The two current ordinary questions used research MCP tools without delegation. They are one current sample, not evidence that the historical delegated route is fixed or that a specific instruction change caused the difference.
