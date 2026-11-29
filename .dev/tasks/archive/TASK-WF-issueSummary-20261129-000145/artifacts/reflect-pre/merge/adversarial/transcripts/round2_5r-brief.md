# Invariant Resolution Round Brief (after Round 2.5, parallel)

A = /home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial

## Why this round runs

The Round 2.5 fault-finder (A/invariant-probe.md) left 10 items UNADDRESSED, one of them HIGH (INV-017). Under the protocol's invariant gate a HIGH UNADDRESSED item blocks convergence until the flagged items are addressed in a subsequent debate round or acknowledged as accepted risk (sc-adversarial-protocol SKILL.md, invariant_probe_gate block_message). The orchestrator does not accept risk on the debaters' behalf, so this round asks each advocate to address the flagged items. The fault-finder then re-checks independently.

## Scope

- Respond only to the 10 UNADDRESSED items: INV-002, INV-004, INV-008, INV-010, INV-012, INV-013, INV-015, INV-017, INV-019, INV-020. Each row of A/invariant-probe.md states the gap and, in most rows, what would make the correction sufficient.
- This round is about the wording of the merged card's corrections, labels and locations for findings that already exist. It is NOT a place for new findings about the plan (lead rule 10), and it does not reopen grades settled in Round 2 (A/scoring/convergence-round2.md) unless an item shows a grade cannot stand; say so explicitly if you think that.
- Lead rules still bind (A/debate-rules.md): in particular rule 5 (the headless `claude -p` hold is not lifted or routed around), rule 4 (skills and commands stay alias-only; only agent files and the named data folders take IDs), rule 2 (no replacement slot location), rule 6 (no #916 migrations), rule 8 (labels).
- Read the invariant-probe rows and every repository line you rely on yourself.

## Output: exactly one file, your assigned path

STUB FIRST (headings plus `<!-- TODO -->`), then fill.

```markdown
# Invariant Resolution: Advocate for Variant <N> (<persona>)

## Responses
| INV | Response | Correction wording the merged card should carry (or counter-evidence) | Evidence (full path:line) |
|---|---|---|---|
| INV-002 | ACCEPT/REJECT/QUALIFY | ... | ... |
... one row each for INV-002, INV-004, INV-008, INV-010, INV-012, INV-013, INV-015, INV-017, INV-019, INV-020

## Notes
<anything the re-check must know; "none" if nothing>
```

Response meanings: ACCEPT = the fault-finder's stated gap is real and the merged card should carry the remedy it names (write the wording). QUALIFY = the gap is real but the remedy needs a change (write your wording and why). REJECT = the gap is not real or the remedy would break a rule or a settled point (give counter-evidence).

For INV-008 state one concrete label rule for merged rows whose source cards gave different labels, and the resulting label for C-001, C-002, C-003, C-008 (and any other merged row).

Write only your assigned file. No product edits, no git, no mutating Bash, no network, no headless claude. Return only the path and a one-line status.
