# Reviewer 3 brief (persona: refactorer, class: opus alias)

You audit a PLAN (tasklist) against its SOURCE, before any code is written. You are read-only: use Read, Grep and Glob (and codegraph only when the run state below says fresh). Run no commands. Do not edit anything.

Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-053637/TASK-WF-issueSummary-20261204-053637.md
Source: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-053637/source.md
Repository root (read-only grounding root): /home/coder/workspaces/worktrees/IronClaude/issue-954

Your lens: structure and blast radius. Check the task order and every `Depends on:` line against what each task really needs from earlier tasks; check that the plan reuses what the codebase already has (helpers, constants, test fixtures) instead of duplicating it; check that no task breaks an existing module boundary (for example a module that documents "standard library only"), an existing test, or a repository rule stated in the plan's Constraints; check that a change to a shared type or function names its dependents; and look for work in the plan that the source did not ask for.

Grade each finding by what changes if the text is corrected:
- Blocking (Decision): correcting it changes a named decision, required behaviour, acceptance check or number the plan rests on, or a stated reason is false.
- Blocking (Missing): a required deliverable or step from the source is absent in substance.
- Blocking (Safety): following it would lose data, expose a secret or act outside scope.
- Medium: a real defect in substance that nothing named rests on.
- Note: wording, formatting or label only.
A label word like HIGH is information, not the grade. Report zero findings if you find none, and say what you checked. Do not invent findings.

Cite every finding as `path:line` after Reading that range. Tag any claim you did not confirm by Reading as [INFERRED].

Output: a card in markdown with sections `## Findings` (a table: id, grade, claim, citation), `## Checked and found sound` (what you verified), and `## Self-confidence` (0.00 to 1.00). End by returning the whole card text as your reply.

## T1 card excerpt

Candidate defects from Tier 1 (verify or refute each by Reading the live files):
- C1 (Task 8, plan line 126): Task 8 asserts the skipped-window coverage text that Task 6 produces, but declares `Depends on: Task 7` only, and Task 7 depends on Task 5, not Task 6. Check the whole dependency graph for the same kind of gap.
- C2 (Task 2, plan line 40): Task 2 imports the private helper `_check_root` from src/superclaude/cli/sweep/commands.py:91 and the constants `RUN_ID_RE`, `DISPATCH_ID_RE`, `CONTRACT_LIMIT` from src/superclaude/cli/sweep/probes.py. Check whether importing the sweep package from a new top-level CLI module creates an import cycle or a heavy import at `superclaude` start-up, given how src/superclaude/cli/main.py registers `sweep` (deferred import, see hunk below).
- C3 (Task 1, plan line 29): Task 1 adds new constants and a field to src/superclaude/cli/sweep/models.py, whose docstring says only the standard library is imported. The writer in Task 2 then imports from `superclaude.cli.sweep.models`. Check that this placement is sound and that the sweep's read-only claim is untouched.
- C4 (Task 9, plan line 141): the plan edits the removal bullet of src/superclaude/core/WORKER-CONTRACT.md line 292 and adds bullets. Check that the guard sentence at line 293 and every existing rule phrase pinned by tests/skills/test_worker_contract.py stay intact, and that the planned new `RULE_PHRASES` entry matches how that dictionary is shaped.
- C5 (Task 10, plan line 156): the live check needs Orca operations the plan executor may not be allowed to run; the plan says to stop as blocked.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T05:40:03Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-954 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-954

(The index reported pending reference resolution after an interrupted run, so caller rows can be missing. Treat every codegraph row as a lead, Read before citing, and never conclude "no callers" from an empty answer.)

### src/superclaude/cli/main.py:585-587

```python
from superclaude.cli.sweep import sweep_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports

main.add_command(sweep_group, name="sweep")
```

### src/superclaude/cli/sweep/models.py:173-185

```python
@dataclass(frozen=True)
class ContractRecord:
    path: Path
    worker_status: str | None = None
    blocked_question: str | None = None
    reason: str | None = None
    report_path: Path | None = None
    artifacts: tuple[Path, ...] = ()
    command: str | None = None
    # The contract file's st_mtime (aware UTC); the Waiting (a) age uses it (SP-15).
    mtime: datetime | None = None
    # The WC4_KEYS the file holds, sorted; None = not observed (never flagged for a missing key).
    keys_present: tuple[str, ...] | None = None
```

### src/superclaude/core/WORKER-CONTRACT.md:292-293

```markdown
- After a child's result is admitted, the coordinator merges the child branch into the feature branch, then removes the child with `orca worktree rm` and deletes its branch; a discarded experiment is removed without merging; a merge conflict is stopped and reported, never resolved automatically.
- It never removes a worktree or branch that holds unmerged commits, an open PR, uncommitted changes, an unfinished `/sc:implement` ledger, or a report it has not read, without the user's instruction. It never runs one managed package in two worktrees at once.
```

### src/superclaude/cli/sweep/classify.py:457-479

```python
def classify(row: SessionRow, ctx: SweepContext) -> Classification:
    """Walk ``RULES`` in order; the first rule that returns a value wins."""
    result = None
    for rule in RULES:
        result = rule.match(row, ctx)
        if result is not None:
            break
    if result is None:  # RULES ends with the fallback, which always matches
        result = _rule_fallback(row, ctx)
    notes = list(_blocked_contract(row)[1] + _exit_proof(row)[1] + result.notes)
    if row.orca is not None and row.orca.parent is not None:
        notes.append(NOTE_WC13)
    if row.last_activity is not None and row.last_activity > ctx.now:
        notes.append(NOTE_FUTURE)
    problems = contract_problems(row.contract, row.orca) if row.contract else ()
    if (
        problems
    ):  # a note only: the class, rule and evidence stay as the rules gave them
        notes.append(f"{NOTE_INVALID_CONTRACT} " + "; ".join(problems))
    result = replace(result, notes=_unique(notes))
    if row.transcript_readable is False:
        result = _force_unknown(result, (NOTE_TRANSCRIPT_UNREADABLE,))
    return result
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 new `contract keep` command (source.md:11) | Task 2 | covered | plan line 40 |
| INF-002 `--check` gate (source.md:11) | Task 3 | covered | plan line 55 |
| INF-005 register `contract` group (source.md:17) | Task 4 | covered | main.py:585-587 |
| INF-006 writer, receipt, `--check` (source.md:18) | Task 2, Task 3 | covered | plan line 40, 55 |
| INF-009 keep-at-admit and pre-removal gate text (source.md:21) | Task 9 | covered | WORKER-CONTRACT.md:292 |
| INF-010 `.dev/run-contracts/` ignore rule (source.md:22) | Task 4 | covered | .gitignore:256 |
| INF-011 tests (source.md:23) | Tasks 2 to 9 | covered | plan line 40-156 |
