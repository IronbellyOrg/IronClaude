# Who reads the constant registry

Search: `grep -rnw -I <name> src --exclude-dir=__pycache__`, leaving out `src/superclaude/contracts/__init__.py`.

- `ID_PATTERNS`: `src/superclaude/tools/arch_lint.py`
- `CONVERGENCE_THRESHOLDS`: `src/superclaude/tools/arch_lint.py`
- `GATE_FIELD_NAMES`: `src/superclaude/tools/arch_lint.py`
- `THRESHOLDS`: `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/themes.py`, `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py`, `src/superclaude/tools/arch_lint.py`
- `UnaddressedInvariant`: `src/superclaude/tools/arch_lint.py`
- `AdversarialReturn`: `src/superclaude/tools/arch_lint.py`
- `RETURN_CONTRACTS`: `src/superclaude/tools/arch_lint.py`
- `ROADMAP_ENTITY_ID_FAMILIES`: `src/superclaude/tools/arch_lint.py`
- `TOOL_WRITE_ROADMAP_ID_FAMILIES`: `src/superclaude/tools/arch_lint.py`
- `roadmap_ids_pattern`: `src/superclaude/tools/arch_lint.py`

`src/superclaude/tools/arch_lint.py` is the lint itself. The `THRESHOLDS` hits under `skills/sc-iteration-plan-protocol/scripts/lib/` are a separate name those scripts load from their own JSON file, not this registry.
The only other imports of `superclaude.contracts` under `src/` are of its `progress` submodule (`cli/observe/sweepfile.py`, `cli/sweep/probes.py`, `cli/sweep/report.py`, `cli/sweep/models.py`).
Outside `src/`, `tests/contracts/test_arch_lint.py` reads the constants and `Makefile` Check 11 runs the lint.
