R15.01 OK
R15.02 OK
R15.03 OK
R15.04 OK
R15.05 OK
R15.06 OK
R15.07 OK
R15.08 OK
R15.09 OK
R15.10 OK
R15.11 MISMATCH The evidence says a grep -c for the four heading texts finds them in six skills "only", but that search also counts hits in sc-brainstorm-protocol, sc-post-release-protocol, sc-reflect-protocol, sc-release-split-protocol and sc-task-protocol SKILL.md (only a search anchored to heading lines gives the six).
R15.12 OK
R15.13 OK
R15.14 OK
R15.15 OK
R15.16 OK
R15.17 OK
R15.18 MISMATCH "ends that interface with an ## Activation section" is false for the cited src/superclaude/commands/brainstorm.md (## Unattended mode at line 148 and ## Boundaries at line 161 follow ## Activation at line 141), the B1 template itself puts both after Activation (guide lines 1437-1457), and guide section 1.2 counts boundaries as part of the interface.
R15.19 OK
R15.20 OK
R15.21 OK
R15.22 OK
R15.23 OK
R15.24 OK
R15.25 OK
R15.26 OK
R15.27 OK
R15.28 OK
R15.29 OK
R15.30 OK
R15.31 OK
R15.32 OK
R15.33 OK
R15.34 OK
R15.35 OK
R15.36 OK
R15.37 OK
R15.38 OK
R15.39 OK
R15.40 OK
R15.41 OK
R15.42 OK
R15.43 OK
R15.44 OK
R15.45 OK
R15.46 OK
R15.47 OK
R15.48 OK
R15.49 OK
R15.50 OK
R15.51 OK
R15.52 OK
R15.53 MISMATCH "that test" is test_every_agent_has_an_explicit_model_outcome, which only checks that a model value exists (tests/skills/test_model_alias_policy.py:190-202); the accepted values (_model_allowed, :156-165) are enforced by a different test, test_frontmatter_model_is_an_alias_when_present (:172-186).
R15.54 OK
R15.55 MISMATCH The evidence says the file is named in the docstring at tests/skills/test_model_alias_policy.py:7, but it is at line 8 (line 7 is "The data/text exceptions below...").
R15.56 OK
R15.57 OK
R15.58 OK
R15.59 OK
R15.60 OK
R15.61 OK
R15.62 OK
R15.63 OK
R15.64 OK
R15.65 OK
R15.66 OK
R15.67 OK
R15.68 OK
R15.69 OK
R15.70 OK
R15.71 OK
R15.72 OK
R15.73 OK
R15.74 OK
R15.75 OK
R15.76 OK
R15.77 MISMATCH The installer skips no skill folder today: the only sc-<name> folder with a matching command is sc-recommend, which src/superclaude/commands/recommend.md:60 activates by name, so install_skills.py:40-59 keeps it; the evidence shows a skip rule, not that any folder is left out.
R15.78 OK
R15.79 OK
R15.80 OK
R15.81 OK
R15.82 OK
R15.83 OK
R15.84 OK
R15.85 MISMATCH "The ## Activation section at the end of the interface" is false for the cited brainstorm.md, where ## Unattended mode (line 148) and ## Boundaries (line 161) follow it; also "Its > Skill sc:<name>-protocol line" does not hold for /sc:recommend, whose line is > Skill sc-recommend (recommend.md:60, and guide section 1.3 says so).
R15.86 MISMATCH "A skill or a person starts it" leaves out starters that guide section 4.4 lists: delegation by a command and Claude's own choice from the agent's description.
R15.87 OK
R15.88 OK
R15.89 OK
R15.90 OK
R15.91 OK
R15.92 OK
R15.93 OK
R15.94 OK
R15.95 OK
R15.96 MISMATCH "Commands, skills and agents run from it in every project" is wider than the installer evidence and false for agents in a checkout with a project copy, which wins over the installed one (guide sections 1.5 and 4.4).
R15.97 OK
R15.98 OK
R15.99 OK
R15.100 OK
R15.101 OK
R15.102 OK
R15.103 OK
R15.104 OK
R15.105 OK
R15.106 OK
R15.107 OK
R15.108 OK
R15.109 OK
R15.110 OK
R15.111 OK
R15.112 OK
R15.113 MISMATCH "to run one /sc: command" is wrong for a brief with several commands: guide section 7.7 says a worker runs the Command: lines of its brief and each chained Command:, and WORKER-CONTRACT.md line 277 gives each command its own Command: line in run order (WC-14), although line 5 of the contract says one command.
R15.114 OK
R15.115 OK
R15.116 MISMATCH The evidence says the term has no source outside the guide in docs, but it is in docs/developer-guide/contributing-code.md:66, technical-architecture.md:5, README.md:3 and documentation-index.md:282 (and guide section 1.1 still defines it).
R15.117 MISMATCH The evidence says no file under src/superclaude has the 50-token figure, but sc-reflect-protocol/SKILL.md:1839 states "SKILL.md only (~50 tokens via Claude Code skill loader)"; and grep -ri 'lazy load' also hits agents/performance-engineer.md:44, so "shows only per-step ref loading" is false.
R15.118 MISMATCH The evidence says the term occurs only in documentation_expert_worker_prompt.md:220, but it is also in src/superclaude/templates/documents/GFxAI_Master_Documentation_Template.md:285 and supplemental-doc-creation-checklist.md:65.
R15.119 OK
R15.120 OK
R15.121 OK
UNROWED "If the command accepts `--unattended`, add the `## Unattended mode` section and the two flag rows from B1." 1521
UNROWED "Paths in the source column are relative to the repository root." 1586
UNROWED "A term that another definition uses has its own row." 1616
