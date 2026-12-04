# Reviewer 1 brief (persona: analyzer, class: sonnet alias)

You audit a PLAN (tasklist) against its SOURCE, before any code is written. You are read-only: use Read, Grep and Glob (and codegraph only when the run state below says fresh). Run no commands. Do not edit anything.

Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-053637/TASK-WF-issueSummary-20261204-053637.md
Source: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-053637/source.md
Repository root (read-only grounding root): /home/coder/workspaces/worktrees/IronClaude/issue-954

Your lens: does each task, as written, actually work against the real files? Find defects where following the task text would give a wrong outcome: a function signature that cannot be changed as described, a test that cannot be built as described, a regex that would match or miss real text, an acceptance criterion that cannot hold, an edit that would break a named existing test, a field or symbol the plan names that does not exist.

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
- C1 (Task 6, plan line 100): the plan fixes the rule `dispatch_started <= kept_at <= dispatch_ended + KEPT_AT_SLACK`, but the source says the coordinator runs the keep command "at admit" (source.md:11); the issue body on GitHub (issue 954, not the source file) adds that admit is when the coordinator opens the contract after `worker_done`. Admit can be long after `dispatch_ended`, so a small slack would refuse real copies. The only live measurement is Task 10, which runs last.
- C2 (Task 5, plan line 82): the brief-named `source_path` check goes through `_contract_candidates(obs)`. Relative candidates exist only when `obs.worktree_path` is known (models.py:75-91), and the fallback itself fires only when `_outside_reason` knows the worktree path (probes.py:2004-2012). The issue body on GitHub (issue 954; it is not in source.md) says 45 of 195 briefs name a relative path. If Orca drops the worktree path after removal, the fallback never fires.
- C3 (Task 7, plan line 114): the plan makes a kept copy finish only when `worker_status` is succeeded or partial and the Orca outcome equals `_STATUS_OUTCOME[worker_status]`. Check that this is consistent with `_rule_finished` and `_STATUS_OUTCOME`, that `_force_unknown` can be applied from `classify`, and that no earlier rule in `RULES` can still classify a kept `failed` copy as finished.
- C4 (Task 5): the plan adds `root: Path | None = None` to `_read_contracts` and passes `root.resolve()` from `collect`. Check that nothing else calls `_read_contracts` positionally in a way the new keyword breaks, and that deferring the `WORKTREE_GONE_REASON` row (so it is appended once) does not change the existing test at tests/sweep/test_probes_allowlist.py near lines 2540-2570.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T05:40:03Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-954 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-954

(The index reported pending reference resolution after an interrupted run, so caller rows can be missing. Treat every codegraph row as a lead, Read before citing, and never conclude "no callers" from an empty answer.)

### src/superclaude/cli/sweep/probes.py:2001-2058

```python
WORKTREE_GONE_REASON = "worktree removed: contract gone"


def _outside_reason(candidate: Path, obs: OrcaObservation) -> str:
    """Why a contract path lies outside the allowed roots: its worker's worktree is gone, or it is elsewhere."""
    if obs.worktree_path and _inside(candidate, Path(obs.worktree_path)):
        try:
            if not Path(obs.worktree_path).is_dir():
                return WORKTREE_GONE_REASON
        except OSError:
            pass
    return "outside root"


def _read_contracts(
    rows: list[OrcaObservation],
    paths: tuple[Path, ...],
    now: datetime,
    sources: list[SourceCoverage],
    budget: Budget | None = None,
) -> tuple[ContractRecord, ...]:
    allowed = tuple(paths)
    loaded: dict[Path, tuple[ContractRecord | None, str | None]] = {}
    records: dict[Path, ContractRecord] = {}
    for obs in rows:
        for candidate in _contract_candidates(obs):
            name = f"contract {obs.dispatch}"
            try:
                if candidate not in loaded:
                    if not any(_inside(candidate, base) for base in allowed):
                        loaded[candidate] = (None, _outside_reason(candidate, obs))
                    elif not candidate.exists():
                        loaded[candidate] = (
                            None,
                            "absent",
                        )  # not written yet: not a source
                    else:
                        loaded[candidate] = _contract(candidate, None, budget)
                record, reason = loaded[candidate]
                if reason == "absent":
                    continue
                if record is not None and record.mtime is not None:
                    records[candidate] = record
                    sources.append(
                        SourceCoverage(name, "read", _age(now, record.mtime), None)
                    )
                else:
                    sources.append(
                        SourceCoverage(
                            name, "unscanned", None, reason or "contract not readable"
                        )
                    )
            except (OSError, ValueError, OverflowError):
                # A contract that vanished or turned unreadable mid-sweep is one row.
                sources.append(
                    SourceCoverage(name, "unscanned", None, "contract not readable")
                )
    return tuple(records.values())
```

### src/superclaude/cli/sweep/probes.py:1251-1266

```python
def _contract_candidates(obs: OrcaObservation) -> tuple[Path, ...]:
    """Contract files an Orca row's own text names: a full path or a report folder."""
    found: dict[str, None] = {}
    for text in (obs.task_spec_text, obs.body_text):
        if not text:
            continue
        for match in _QUOTED_CONTRACT_RE.finditer(text):
            found[match.group(2)] = None
        # Blank the quoted paths so a slash after a space is not read as a new path.
        for match in _CONTRACT_PATH_RE.finditer(_QUOTED_CONTRACT_RE.sub(" ", text)):
            found[match.group(1)] = None
        for folder in report_folders(text, obs.worktree_path):
            found[f"{folder}/{CONTRACT_FILE}"] = None
        for relative in relative_contract_paths(text, obs.worktree_path):
            found[relative] = None
    return tuple(Path(p) for p in found)
```

### src/superclaude/cli/sweep/models.py:75-91

```python
def relative_contract_paths(text: str, worktree: str | None) -> tuple[str, ...]:
    """Contract files a brief names by a relative path, resolved against the worker's worktree.

    Absolute and normalized (no symlink is followed here; ``probes`` checks the allowed
    roots). With no absolute worktree path nothing is named, and a path with a ``..`` part
    is never taken. Probes and classify both call this, so the contract that is read is the
    contract that is attached.
    """
    if not worktree or not worktree.startswith("/"):
        return ()
    found: list[str] = []
    for match in _REL_CONTRACT_RE.finditer(_QUOTED_WITH_SPACE_RE.sub(" ", text)):
        raw = match.group(1)
        if ".." in raw.split("/"):
            continue
        found.append(os.path.normpath(os.path.join(worktree, raw)))
    return tuple(dict.fromkeys(found))
```

### src/superclaude/cli/sweep/classify.py:359-379

```python
def _rule_finished(row: SessionRow, ctx: SweepContext) -> Classification | None:
    orca, contract = row.orca, row.contract
    if orca is not None and orca.body_text is not None:
        lines = orca.body_text.splitlines()
        if lines and lines[0].startswith(_GUARD_REFUSED):
            evidence = f"Orca body_text first line starts with {_GUARD_REFUSED}"
            return _classification(C_FINISHED, "finished", evidence)
    if (
        _settled(orca)
        and orca is not None
        and contract is not None
        and contract.worker_status in _SETTLED_OUTCOMES
    ):
        evidence = (
            f"Orca outcome {orca.outcome}; parsed contract {contract.path} "
            f"worker_status {contract.worker_status}"
        )
        partial = "partial" in (orca.outcome, contract.worker_status)
        notes = (NOTE_PARTIAL,) if partial else ()
        return _classification(C_FINISHED, "finished", evidence, None, notes)
    return None
```

### src/superclaude/cli/sweep/classify.py:663-690

```python
def _contract_for(
    orca: OrcaObservation,
    contracts: tuple[ContractRecord, ...],
    all_rows: list[OrcaObservation],
) -> ContractRecord | None:
    """DESIGN names no key between a contract and its row; see the final report."""
    texts = [t for t in (orca.task_spec_text, orca.body_text) if t]
    # A report folder named in the text (``--report-dir <folder>``) names its contract.
    folders = {f for t in texts for f in report_folders(t, orca.worktree_path)}
    # A relative path in the brief names the same file probes read (issue 766).
    relative = {
        p for t in texts for p in relative_contract_paths(t, orca.worktree_path)
    }
    named = {
        c.path: c
        for c in contracts
        if str(c.path.parent) in folders
        or str(c.path) in relative
        or any(str(c.path) in t for t in texts)
    }
    if named:
        return next(iter(named.values())) if len(named) == 1 else None
    if orca.worktree_path is None:
        return None
    if sum(1 for r in all_rows if r.worktree_path == orca.worktree_path) != 1:
        return None
    under = [c for c in contracts if c.path.is_relative_to(Path(orca.worktree_path))]
    return under[0] if len(under) == 1 else None
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-003 sweep fallback reads kept copy by dispatch id after strict trust checks (source.md:11) | Task 5, Task 6 | covered | probes.py:2015 |
| INF-004 Orca outcome alone must never finish a row (source.md:11) | Task 7 | covered | classify.py:359 |
| INF-007 `_read_contracts` / `WORKTREE_GONE_REASON` fallback goes in probes.py (source.md:19) | Task 5 | covered | probes.py:2001 |
| INF-008 carry dispatch identity, enforce failed/blocked/conflict rules, show kept-copy source (source.md:20) | Task 1, Task 7, Task 8 | covered (matcher said none at 0.5) | models.py:173, classify.py:663 |
