R05.01 OK
R05.02 OK
R05.03 OK
R05.04 OK
R05.05 OK
R05.06 OK
R05.07 OK
R05.08 MISMATCH Five commands have no `personas:` frontmatter line (src/superclaude/commands/business-panel.md, handoff.md, implement.md, release-pipeline.md, workflow.md; `grep -L '^personas:'`), and business-panel.md uses personas without one (lines 81-91 name Analyzer, Architect, Mentor, scribe), so "A command lists the personas it uses in its `personas:` frontmatter line" is wider than the evidence, which only shows adversarial.md, agent.md and analyze.md.
R05.09 OK
R05.10 OK
R05.11 OK
R05.12 OK
R05.13 OK
R05.14 OK
R05.15 OK
R05.16 OK
R05.17 OK
R05.18 OK
R05.19 OK
R05.20 MISMATCH The live installer accepts more than a SKILL.md: src/superclaude/cli/install_skill.py:104-117 (_is_valid_skill_dir) also accepts skill.md, implementation.md, or any top-level .ts/.js/.py/.json file; the cited SKILL.md prose (ccsession-tag/SKILL.md:11-12) is the only support, and the source code does not back "only installs a skill folder that has a SKILL.md".
R05.21 OK
R05.22 OK
R05.23 OK
R05.24 OK
R05.25 OK
R05.26 OK
R05.27 OK
R05.28 OK
R05.29 OK
R05.30 OK
R05.31 MISMATCH The git-ignored part holds (.gitignore:134-135, CLAUDE.md:16), but the same guide sentence (line 122) says "The one tracked file under `.claude/` is `.claude/settings.json`" and .gitignore:136-139 un-ignores `.claude/cache/sc-recommend-lookup.yaml` (the file exists on disk), so a second tracked file exists and the cited evidence does not cover it.
R05.32 OK
R05.33 OK
R05.34 OK
R05.35 OK
R05.36 OK
R05.37 OK
R05.38 OK
R05.39 OK
R05.40 OK
R05.41 OK
R05.42 OK
R05.43 OK
R05.44 OK
UNROWED "Section 10 and the appendices point at real files in the repository instead of copying them" 6 (Appendix A at guide line 2025 and Appendix B at line 2097 are copied templates, not pointers; check whether a later task rewrites them)
UNROWED "`@agent-<name>`, or a skill that delegates" 61 (Claude Code behaviour: starting an agent by @-mention, no row and no docs quote)
UNROWED "Its `## Activation` section tells Claude to load the skill `sc-adversarial-protocol`" 65 (name and path claim; I checked adversarial.md:145-148 and the skill folder, both fine, but no row)
