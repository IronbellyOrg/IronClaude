# Reviewer 1 brief (persona: analyzer; UC-1 pre-execution audit)

You are a read-only reviewer. Do not run commands and do not edit files. Audit the plan against the spec and return one card as your reply text (the orchestrator saves it). Only Read, Grep and Glob.

Inputs (read all three first):
- Spec: /home/coder/workspaces/worktrees/IronClaude/issue-792/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121235/source.md
- Plan: /home/coder/workspaces/worktrees/IronClaude/issue-792/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121235/TASK-WF-issueSummary-20261203-121235.md
- Coverage matrix: /home/coder/workspaces/worktrees/IronClaude/issue-792/.dev/reflect/pre-issueSummary-20261203121449/artifacts/coverage-matrix.md

## Reflection card slice (from the first-pass card)
The first pass found 16/16 inferred spec requirements covered. It raised one risk to rule on: the plan (Task 1 and Task 2) treats all seven WC-4 keys as required in every contract, but WC-4 (src/superclaude/core/WORKER-CONTRACT.md line 34) says `blocked_question` is written when blocked and `reason` when failed. If a good `succeeded` contract normally omits those two keys, the plan would flag it as invalid. Decide whether this is a real defect in the plan.

## Grounding hunks
- Code under audit (read-only, current worktree): src/superclaude/cli/sweep/models.py (ContractRecord, near line 163), src/superclaude/cli/sweep/probes.py (`_contract_from_text` near line 827, `_read_contracts` near line 1970), src/superclaude/cli/sweep/classify.py (`_SETTLED_OUTCOMES` line 99, `classify` near line 394, `_contract_for` near line 595, `_rule_finished` near line 296), src/superclaude/cli/sweep/report.py (`NO_CONTRACT_HEADING` line 58, `_could_not_determine` near line 503).
- Contract rules: src/superclaude/core/WORKER-CONTRACT.md lines 33-34 (WC-4) and 62 (WC-5). Another example of a real worker contract: ~/.claude/skills/sc-workflow-protocol/refs/return-contract.md lines 55-69.
- Worktree root: /home/coder/workspaces/worktrees/IronClaude/issue-792 (codegraph is not fresh for this run: index_state stale; use Grep and Read only).

## Your job (analyzer lens)
1. Check that every claim in the plan about real code is true (file names, function names, line-level claims). Cite file:line you actually Read.
2. Check the plan against every requirement in the spec (source.md), look for missing or wrongly scoped requirements, and for acceptance criteria that cannot be satisfied or that contradict each other.
3. Rule on the first-pass risk above.

## Output (return exactly this shape)
```
reviewer: 1
persona: analyzer
verdict: <pass | pass-with-notes | fail>
confidence: <0.00-1.00>
findings:
  - id: F1
    label: <HIGH | MEDIUM | LOW>
    grade: <Blocking (Decision|Missing|Safety) | Medium | Note>
    claim: <one sentence>
    evidence: <file:line you Read>
    what_changes_if_corrected: <one sentence>
```
Grade rule: Blocking only if correcting the text would change a named decision, requirement, acceptance check or quoted number the plan rests on, or a required item is missing, or following the text would lose or expose data. Wording or form issues are Note. Do not invent findings; if you find nothing, say what you checked.
