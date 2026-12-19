# Tier 1 card (UC-1, inline orchestrator card; hypothesis_source: inline-fallback)

Verdict: the plan covers all 16 inferred requirements (coverage_pct_union 1.00). Two risks need a reviewer ruling.

## Findings

R1 (Medium, grounded). Task 1 and Task 2 treat all seven WC-4 keys as required on every contract. WC-4 in src/superclaude/core/WORKER-CONTRACT.md (line 34) says `blocked_question` is written "when blocked" and `reason` "when failed". The workflow command's own worker contract (~/.claude/skills/sc-workflow-protocol/refs/return-contract.md lines 59-67) marks `reason` as "only when failed". So a good succeeded contract normally has no `reason` and no `blocked_question`. If the plan flags every missing one of the seven keys, every good succeeded contract is flagged invalid, which contradicts "accept a good contract" (source.md:12). The source text says "the seven owner-listed WC-4 keys" and that the rule "does not require every conditional value to be nonempty" (source.md:14), which can be read either way.

R2 (Low, grounded). Task 2 names the seam as "the function at the seam where `notes=_unique(notes)` is applied" in src/superclaude/cli/sweep/classify.py. The function `classify` is at classify.py:394 and `replace(result, notes=_unique(notes))` is at classify.py:408 (grep). The plan does not name the join point where a row's `contract` is attached (classify.py:923 `_contract_for`), which is where the Orca row and contract are both known; `classify(row, ctx)` takes a SessionRow that already holds both, so this is likely fine.

R3 (Low, grounded). Orca outcome `partial` is in `_SETTLED_OUTCOMES` (classify.py:99). The plan compares only `succeeded` and `failed` outcomes, so an Orca `partial` is never flagged. WC-5 says the worker sends only succeeded or failed, so an Orca `partial` would itself be unexpected; the plan leaves it unchecked.

## Self-reported confidence: 0.80
