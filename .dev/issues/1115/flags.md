# Flags decision

- Decided by: issue-worker-t1 (mode and depth taken as given from the user; type chosen)
- Depth: deep

| Field | Value | Reason |
|---|---|---|
| Mode | feature | Given by the user (`--mode feature`). The description asks for new shared capability, not a defect fix. |
| Type | cli | Chosen. Every item on the unification list (citation re-read gate, snapshot and hash drift guard, finding ledger, review loop with fix cap, tier decision, merge judge model rule, per-caller configuration) lands as shared code and configuration in `src/superclaude/cli/review/` (panel.py 727 lines, ledger.py, verify_cmd.py, merge_cmd.py, findings.py, manifest.py, fixcheck.py, plus the `data/review-panel.*.json` presets). The command file `src/superclaude/commands/spec-panel.md` (488 lines) and the skill `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (2007 lines) are the two callers and only need to switch on the shared pieces. `src/superclaude/rules/prompts/document_review_loop_prompts.md` (74 lines) is a small prompt file. The eval suite measures the shared layer per caller. Also touches: command (spec-panel), skill (sc-reflect-protocol), core rules prompts, tests (the eval suite), docs (`docs/reference/review-panel-callers.md`). |
| Issue type | Feature | The mode is feature and the area is cli, not tests, so the rule in `refs/labels.md` gives Feature (never Task). |
| Complexity | Complex | Deep depth means Complex. The work spans a brainstorm, design, two callers, the shared layer and a before and after eval suite. |
