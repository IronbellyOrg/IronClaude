# Look at: source-other (28 files)

A person decides. Not a removal list.

- `src/superclaude/cli/audit/wiring_whitelist.yaml` (batch 01): empty lists; packaged (tests/unit/test_cli_install.py:73), but no production code sets whitelist_path to load it
- `src/superclaude/cli/eval/pty/CHECKLIST.md` (batch 58): review checklist for vendored code absent from its folder; required by `tests/unit/test_cli_install.py:73`; first review (2026-08-20) unrecorded.
- `src/superclaude/cli/eval/pty/PROVENANCE.md` (batch 58): describes never-landed vendored `ptytest` code and licence (folder holds only two documents); cited by `NOTICE:22`.
- `src/superclaude/cli/review/data/review-panel.decide-eval-small2.json` (batch 04): named only by `.dev/decide-eval` study files; `tests/review/decide/eval/test_freeze.py:117` copies it by wildcard. [Spot-check correction: files under .dev/tasks/ name it too, and it can be picked by name.]
- `src/superclaude/cli/review/data/review-panel.decide-eval-solo-t3.json` (batch 04): named only by `.dev/decide-eval` study files; `tests/review/decide/eval/test_freeze.py:117` copies it by wildcard.
- `src/superclaude/cli/review/data/review-panel.reflect-enterprise.json` (batch 04): only `tests/review/test_review_reflect_templates.py:17` names it; no skill or code selecting it found. [Spot-check correction: docs/testing/v6.4.0/user/D14-review-cli.md:142 also names it, and any packaged panel can be picked by name.]
- `src/superclaude/cli/review/data/review-panel.reflect-lite.json` (batch 04): only `tests/review/test_review_reflect_templates.py:18` names it; described as variant arm only.
- `src/superclaude/cli/review/data/review-panel.reflect-post-x2.json` (batch 04): only `tests/review/test_review_reflect_templates.py:20` names it; no skill or code selecting it found.
- `src/superclaude/cli/review/data/review-panel.reflect-post.json` (batch 04): only `tests/review/test_review_reflect_templates.py:19` names it; no skill or code selecting it found.
- `src/superclaude/examples/deep_research_workflows.md` (batch 60): Example not installed; only the package file-list test names it (tests/unit/test_cli_install.py:113).
- `src/superclaude/examples/tdd_template.md` (batch 60): Possibly superseded by `templates/documents/tdd_template.md`; contents not compared. Package test names it (test_cli_install.py:113).
- `src/superclaude/hooks/README.md` (batch 60): Stale: says edit hooks in `plugins/` and copy to `src/`, opposite of the project rule that `src/` is source.
- `src/superclaude/mcp/MCP_Airis-Agent.md` (batch 60): Server guide; no installer or runtime reader found. Named by package test and technical-architecture.md:493.
- `src/superclaude/mcp/MCP_Auggie.md` (batch 60): Server guide; no installer or runtime reader found. Only the package file-list test names it.
- `src/superclaude/mcp/MCP_Context7.md` (batch 60): Server guide; no installer or runtime reader found. Named by package test and a release-testing file pattern.
- `src/superclaude/mcp/MCP_Mindbase.md` (batch 60): Server guide; no installer or runtime reader found. Named by package test and technical-architecture.md:493.
- `src/superclaude/mcp/MCP_Morphllm.md` (batch 60): Server guide; no installer or runtime reader found. Only the package file-list test names it.
- `src/superclaude/modes/MODE_Brainstorming.md` (batch 60): Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:138).
- `src/superclaude/modes/MODE_Business_Panel.md` (batch 60): Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:138).
- `src/superclaude/modes/MODE_DeepResearch.md` (batch 60): Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:138).
- `src/superclaude/modes/MODE_Task_Management.md` (batch 60): Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:139).
- `src/superclaude/modes/MODE_Token_Efficiency.md` (batch 60): Mode file, never installed (contributing-code.md:75); package test names it (test_cli_install.py:140).
- `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md` (batch 60): Referenced (ib_agent_core.md:977), but describes another project's ("Rigorflow") layout and wrongly claims automatic loading.
- `src/superclaude/rules/core/agent_discipline_hook.md` (batch 60): Installed with the rules, but no hook or file reads it; only test_cli_install.py:151 names it.
- `src/superclaude/rules/core/anti_sycophancy.md` (batch 60): Likely wrong content: byte-identical to the anti-hallucination rules file. Still referenced (test_review_severity_rule.py:477).
- `src/superclaude/scripts/README.md` (batch 61): listed at `tests/unit/test_cli_install.py:165`, but outdated: omits the `ic` launcher and mentions a future v5.0.
- `src/superclaude/skills/sc-adversarial-protocol/refs/agent-specs.md` (batch 08): shipped, pinned by `test_cli_install.py:178`, but its own SKILL.md never names or loads it.
- `src/superclaude/skills/sc-bare-review/refs/templates/bare-review-output.md` (batch 61): only the install list (`test_cli_install.py:187`) names it; code reads a separate copy (`bare_review.py:35`).
