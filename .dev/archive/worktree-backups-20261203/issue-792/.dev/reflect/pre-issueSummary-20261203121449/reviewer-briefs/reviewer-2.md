# Reviewer 2 brief (persona: qa; UC-1 pre-execution audit)

You are a read-only reviewer. Do not run commands and do not edit files. Audit the plan against the spec and return one card as your reply text (the orchestrator saves it). Only Read, Grep and Glob.

Inputs (read all three first):
- Spec: /home/coder/workspaces/worktrees/IronClaude/issue-792/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121235/source.md
- Plan: /home/coder/workspaces/worktrees/IronClaude/issue-792/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121235/TASK-WF-issueSummary-20261203-121235.md
- Coverage matrix: /home/coder/workspaces/worktrees/IronClaude/issue-792/.dev/reflect/pre-issueSummary-20261203121449/artifacts/coverage-matrix.md

## Reflection card slice (from the first-pass card)
The first pass found 16/16 inferred spec requirements covered. It raised these risks: (R1) the plan treats all seven WC-4 keys as required in every contract, though WC-4 (src/superclaude/core/WORKER-CONTRACT.md line 34) says `blocked_question` is written when blocked and `reason` when failed, so good succeeded contracts might be flagged invalid; (R2) Task 2 names the classify seam loosely (`classify` near src/superclaude/cli/sweep/classify.py:394, notes applied near line 408); (R3) an Orca outcome `partial` (in `_SETTLED_OUTCOMES`, classify.py:99) is never compared.

## Grounding hunks
- Code under audit (read-only, current worktree): src/superclaude/cli/sweep/models.py (ContractRecord near line 163), probes.py (`_contract_from_text` near line 827, `_read_contracts` near line 1970), classify.py (`classify` near 394, `_rule_finished` near 296, `_unique`), report.py (`_could_not_determine` near 503, how rows and notes print), and the existing tests under tests/sweep/ (test_classify.py, test_report.py, test_probes_allowlist.py, conftest.py).
- Contract rules: src/superclaude/core/WORKER-CONTRACT.md lines 33-34 (WC-4) and 62 (WC-5).
- Worktree root: /home/coder/workspaces/worktrees/IronClaude/issue-792 (codegraph not fresh for this run; use Grep and Read only).

## Your job (qa lens)
1. Can each task be implemented and checked as written? Are the acceptance criteria testable and consistent with the existing tests (named helpers or fixtures that really exist in tests/sweep/, e.g. builders in conftest.py)? Does any acceptance criterion require something the existing tests would break on?
2. Check the "unchanged valid classification" claims against the code: would adding a note to `classification.notes` change any existing report section, count, or JSON key (look at how notes are rendered and counted in report.py and elsewhere in src/superclaude/cli/sweep/)?
3. Look for missing edge cases in Task 4's table (for example `worker_status` values with different case, a non-mapping YAML file, a blocked_question that is only whitespace).

## Output (return exactly this shape)
```
reviewer: 2
persona: qa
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
