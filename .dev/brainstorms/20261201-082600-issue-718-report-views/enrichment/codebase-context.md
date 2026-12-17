# Codebase context (Tier 1: augment_code_search, plus Grep and file reads; quality_tier: primary)

- `src/superclaude/cli/observe/`: adapter.py, collector.py, commands.py, export.py, keys.py, parse.py, questions.py, render.py, sanitize.py, snapshot.schema.json, terminal.py, theme.py, view.py. `sanitize.py` drops control/format/surrogate characters and escape forms (modes `line` and `block`). `commands.py` holds two passed gates: QUESTION_GATE_PASSED and QUESTION_LINK_PASSED (the Decision Desk question-to-session link exists). Nothing in this package reads report entries.
- `grep report-entry|report_entry|orca://` in `src/`: only `sc-closeout-protocol` (SKILL.md:21, refs/settle.md:99, scripts/settle.sh:1037, 1042). `superclaude orchestrator report-entry` is absent; closeout escalates `surface_absent`.
- No `agent-work-report` skill under `src/superclaude/skills`; only in tag `archive/pr-684-agent-work-report`.
- SPEC lines (`.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`): FR-46 (257), FR-48 (259), FR-80 (263), S16 row (500), L-11 (364), Appendix B PR 684/700 rows (393, 464, 777-778), owner decision 1 (786).
- Sanitizer comparison table in the technical reference notes four sanitizers; the observer one is the strictest for terminal display.
- Design prior art for observer screens: `.dev/issues/409/bmad/ux-orca-observer/EXPERIENCE.md` (Decision Desk, affected-session inspector), `.dev/design/orca-observer-20261106/`.
