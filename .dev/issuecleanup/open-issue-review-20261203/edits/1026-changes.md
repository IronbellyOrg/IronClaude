- Added update block at top | review recommendation, date 2026-12-03
- Item 2: replaced "did not check" with the result: only sc-closeout-protocol and sc-spec-panel-stoprule-protocol define <skill base> among the 7 plugin skills; sc-issue-protocol has the same wording in src/ but no plugin twin | plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:26, plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md:11, src/superclaude/skills/sc-issue-protocol/SKILL.md:22, PR 1035
- Done-when 2 now names both plugin twins | same evidence
- Done-when 1 now covers the whole dist file list (rules folder, tests) | scripts/build_superclaude_plugin.py:76, :93-96
- Links: line reference 69-72 corrected to line 76 (folder copy); added PRs 1038, 1039, 1035 | scripts/build_superclaude_plugin.py:76, PRs 1035, 1038, 1039
- Pick-up note: added existing root .claude-plugin/plugin.json as a starting point and the root VERSION file (3.7, read at build script lines 25-27) | .claude-plugin/plugin.json, VERSION, docs/testing/v6.0.0/post-release-report.md:39
- Pick-up note: values are asked of the owner in chat or on the dashboard, not through a file | review recommendation, owner rule
- Added Related issues line (553, different subject, no overlap) | review
not applied: none (the original body has no template marker comment, so none was added or removed)
open decisions:
- Manifest values (name, author, homepage, license, repository, marketplace text): reuse .claude-plugin/plugin.json values or give new ones
- Root VERSION file: delete, update, or read the version from pyproject.toml
- Item 2 route: add plugin install location to the wording, or document no skill file lookups on plugin installs
unverified: whether ../SuperClaude_Plugin exists and holds manifests (outside the repo); the Claude Code plugin layout expectation for the templates
title: keep
