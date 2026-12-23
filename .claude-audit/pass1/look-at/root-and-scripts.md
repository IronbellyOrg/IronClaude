# Look at: root-and-scripts (10 files)

A person decides. Not a removal list.

- `POST-REFLECT-TASK.md` (batch 51): Root task record, status Blocked, dated June. Only reference is a sample string (tests/review/test_review_card_convert.py:338).
- `PROJECT_INDEX.json` (batch 04): stale index (says 4.3.5, project is 6.5.0); `src/superclaude/agents/repo-index.md:17` still says to maintain it.
- `PROJECT_INDEX.md` (batch 51): Repository index; README.md:225 calls it an old, unmaintained snapshot. Refresh, keep or remove?
- `package.json` (batch 04): old npm wrapper (4.1.7, upstream name); its postinstall runs `bin/install.js`, and `bin/` is missing.
- `repro/boundary_fork_repro.py` (batch 17): crash reproduction, no live referrers; `src/superclaude/cli/pipeline/process.py:213` still uses the reproduced pattern.
- `return-contract.yaml` (batch 01): looks like a stray run output committed at root; name is generic, so references can't prove this copy unused
- `scripts/ab_test_workflows.py` (batch 17): manual A/B tool, referenced only by `docs/memory/` notes; no code or test uses it.
- `scripts/analyze_workflow_metrics.py` (batch 17): manual metrics tool, referenced only by `docs/memory/` notes; no code or test uses it.
- `scripts/cleanup.sh` (batch 01): no live referrers; manual cleaner overlapping `make clean` (Makefile:73) but deletes more, including *.bak files
- `superclaude` (batch 67): two-line shortcut running `uv run superclaude`; no references (grep `\./superclaude` followed by space, quote or end: 0), but people may run it by hand.
