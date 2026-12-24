Persona: analyzer. Lens: root cause and design. Does the plan fix the real fault without breaking existing behaviour, and what cases does its rename and new-test design miss?
Grade a finding Blocking (blocking true) only if correcting the plan would change a required behaviour, outcome or acceptance check, a required step is missing, or following it would lose or expose data. A real weakness that nothing named rests on is severity MAJOR with blocking false. Wording is MINOR. Zero findings is a valid result; say what you checked.

## T1 card excerpt

## Structure and root cause (analyzer lens)

The fault is at `scripts/ci_selection.py:1121-1132`: a one-sided id is accepted by the expected file or a ledger row without reading its result. The plan changes that loop only. `load_expected` (`scripts/ci_selection.py:970-985`) and `check_compare` (`:1033-1140`) keep their signatures; their only callers are `_cmd_check` (`:1209`, `:1214`) and tests.

## Risks and findings

- T1-1 (Medium): the new-test rule is judged per compared entry, so a skipped test that moved to another lane is refused too, even with a `move` ledger row. The plan states this limit under Constraints. The ledger holds no `move` row today.
- T1-2 (Medium): a renamed file needs one rename line per test id; a whole-file rename line is not offered, and the issue asks only for id pairs.
- T1-3 (Note): a plain id whose parameter holds ` -> <path>.py::` would be read as a rename. No recorded test id contains ` -> `.


End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-24T06:32:39Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1691 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1691

### scripts/ci_selection.py:658-678

```python
def row_covers(row: dict, nodeid: str) -> bool:
    """True when the ledger row names the node id, or names its file in ``files``."""
    return nodeid in (row.get("node_ids") or []) or nodeid.split("::", 1)[0] in (
        row.get("files") or []
    )


def row_covers_file(row: dict, path: str) -> bool:
    return path in (row.get("files") or []) or any(
        n.startswith(path + "::") for n in (row.get("node_ids") or [])
    )


def approves(row: object) -> bool:
    """True for a row that approves a loss: a known action other than ``keep``. A malformed row (no
    action, an unknown one, not a mapping) approves nothing, whatever else it names."""
    return (
        isinstance(row, dict)
        and row.get("action") in ACTIONS
        and row.get("action") != "keep"
    )
```

### scripts/ci_selection.py:970-985

```python
def load_expected(path: str | Path) -> dict[str, str]:
    """The expected-differences file: one entry per line (a whole test file path or a full node id), an optional
    reason after the first tab; blank lines and lines that start with ``#`` are skipped. Returns entry -> reason."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise InputError(
            f"cannot read the expected-differences file {path}: {exc}"
        ) from exc
    entries: dict[str, str] = {}
    for line in text.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        entry, _, reason = line.partition("\t")
        entries[entry.strip()] = reason.strip()
    return entries
```

### scripts/ci_selection.py:1033-1140

```python
def check_compare(
    baseline_dir: Path,
    candidate_dir: Path,
    table: dict,
    rows: list[dict],
    expected: dict[str, str] | None = None,
) -> tuple[list[str], list[str]]:
    """Compare the collected tests and outcomes of a candidate with a baseline; returns (problems, notes).

    The lanes that share a ``group`` form one entry named after the group: its candidate side merges the
    records of every lane artifact of the group, its baseline side is the folder ``ci-record-<group>`` when it
    exists and the merged lane artifacts otherwise. A lane without a group is compared as one entry. Every
    difference needs a non-keep ledger row, except a one-sided difference of an ``expected`` entry (a whole file
    path or a full node id), which is returned as a note; a changed outcome is never expected."""
    from tests.ci_support import record as recorder

    expected = expected or {}
    problems: list[str] = []
    notes: list[str] = []
    used: set[str] = set()
    units: dict[str, list[dict]] = {}
    for lane in table["lanes"]:
        units.setdefault(lane.get("group") or lane["name"], []).append(lane)
    for unit, members in units.items():
        grouped = any(lane.get("group") for lane in members)
        label = f"lane group {unit}" if grouped else f"lane {unit}"
        cand_folders = [(m["name"], candidate_dir / m["artifact"]) for m in members]
        single = baseline_dir / f"ci-record-{unit}"
        single_baseline = grouped and (single / "record.json").is_file()
        if single_baseline:
            base_folders = [(unit, single)]
        else:
            base_folders = [(m["name"], baseline_dir / m["artifact"]) for m in members]
        # a record folder of the group that the table does not name (an eight-shard baseline against a
        # seven-shard table) would be ignored and its tests could vanish unnoticed
        extra = (
            _extra_group_records(
                members, [] if single_baseline else [baseline_dir], candidate_dir
            )
            if grouped
            else []
        )
        if extra:
            problems.append(
                f"{label}: record folders that the lane table does not name (a different shard count?): {_listed(extra)}"
            )
            continue
        absent = [
            f"{folder.name}/record.json"
            for _, folder in (*base_folders, *cand_folders)
            if not (folder / "record.json").is_file()
        ]
        if absent:
            where = "the baseline or the candidate folder"
            problems.append(
                f"{label}: record.json is missing in {where}: {_listed(absent)}"
                if grouped
                else f"{label}: record.json is missing in {where}"
            )
            continue
        before, doubled_before = _merge_group_outcomes(recorder, base_folders)
        after, doubled_after = _merge_group_outcomes(recorder, cand_folders)
        if doubled_before or doubled_after:
            problems.append(
                f"{label}: ids with an outcome in two lane records: {_listed(doubled_before + doubled_after)}"
            )
            continue
        not_run = sorted(i for i, o in before.items() if o == recorder.NOT_RUN)
        if not_run:
            problems.append(
                f"{label}: the baseline holds {len(not_run)} not-run id(s) ({_listed(not_run)}) and is rejected as a comparison input"
            )
            continue
        # (node id, text, one-sided): the id stays whole, because a parameter of an id can itself contain ": "
        differences = [
            (i, f"{i}: only in the baseline", True)
            for i in sorted(set(before) - set(after))
        ]
        differences += [
            (i, f"{i}: only in the candidate", True)
            for i in sorted(set(after) - set(before))
        ]
        differences += [
            (i, f"{i}: {before[i]} became {after[i]}", False)
            for i in sorted(set(before) & set(after))
            if before[i] != after[i]
        ]
        unexplained = []
        for nodeid, text, one_sided in differences:
            entry = next(
                (e for e in (nodeid, nodeid.split("::", 1)[0]) if e in expected), None
            )
            if one_sided and entry is not None:
                used.add(entry)
                notes.append(
                    f"expected: {nodeid} ({expected[entry] or 'no reason given'})"
                )
            # a keep row says the test still runs in two lanes, so it explains no removed or changed test
            elif not any(approves(row) and row_covers(row, nodeid) for row in rows):
                unexplained.append(text)
        if unexplained:
            problems.append(
                f"{label}: differences with no ledger row: {_listed(unexplained)}"
            )
    notes.extend(
        f"unused expected entry: {entry}" for entry in expected if entry not in used
    )
    return problems, notes
```

### tests/ci_support/record.py:48-71

```python
def _item_outcome(phases: dict[str, tuple[str, bool]]) -> str:
    """The outcome of one item from its setup, call and teardown reports (outcome, wasxfail)."""
    setup, call, teardown = (
        phases.get("setup"),
        phases.get("call"),
        phases.get("teardown"),
    )
    if setup and setup[0] == "failed":
        return "error"
    if setup and setup[0] == "skipped":
        if teardown and teardown[0] == "failed":
            return "error"  # a finalizer of an earlier fixture failed after a later fixture skipped the item
        return "xfailed" if setup[1] else "skipped"
    if call is None:
        return NOT_RUN
    if call[0] == "failed":
        return "failed"
    if call[0] == "passed":
        result = "xpassed" if call[1] else "passed"
    else:
        result = "xfailed" if call[1] else "skipped"
    if teardown and teardown[0] == "failed":
        return "error"
    return result
```

### .dev/tasks/to-do/TASK-WF-issueSummary-20261224-063239/TASK-WF-issueSummary-20261224-063239.md:1-92

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-063239
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Compare the results of renamed tests and refuse new tests that did not pass

Source: ./source.md
Goal: `scripts/ci_selection.py check --phase compare` no longer accepts a renamed test whose result changed, or a new test that did not pass, because a name was listed as expected.

## Constraints

- Change only the compare phase of `scripts/ci_selection.py` (`load_expected`, `check_compare`, their docstrings and the compare help text), its tests in `tests/ci_support/test_selection_check.py`, and the compare sentence of `docs/developer-guide/test-suite-and-ci.md`. Another branch edits the same script at the same time.
- Do not edit `tests/ci_support/ledger.yaml`.
- A ledger row that accepts a changed result under an unchanged name keeps doing so.
- Keep the signatures of `load_expected` (returns entry to reason) and `check_compare`.
- A rename pair applies inside one compared entry (one lane or lane group). A test renamed across entries is not paired; if its new result is not `passed` the comparison fails.
- The new-test rule is per compared entry, as "only in the candidate" already is: a test that did not pass and moved to another lane is refused too. The ledger holds no `move` row today.

## Phase 1: Rename lines are read

## Task 1: Read rename lines from the expected-differences file

In `scripts/ci_selection.py`, next to `load_expected` (line 970), add one small helper that splits an entry of the form `old-id -> new-id` into its two ids and returns nothing for any other entry. Both sides must be full node ids (a `.py` path followed by `::`), so that a plain id with ` -> ` inside a parameter stays a plain entry. `load_expected` keeps returning entry to reason, so a rename line is one entry keyed by the whole `old-id -> new-id` text. It raises `InputError` when two different rename lines use the same old id or the same new id, because two old tests must never be accepted as one new test. Update its docstring.

Add tests in `tests/ci_support/test_selection_check.py` beside `test_the_expected_file_is_read_with_a_tab_before_the_reason`.

Acceptance criteria:
- A rename line with and without a tab reason is read, and the helper returns its two ids.
- A plain node id whose parameter holds ` -> ` and a plain whole-file entry are not treated as renames.
- A file with two rename lines that share an old id, or share a new id, raises `InputError` (the command exits 2).
- The existing test of `load_expected` passes unchanged, and `_cmd_check` (line 1214) needs no change.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:1151

## Phase 2: Paired results are compared

## Task 2: Compare the two results of each rename pair

Depends on: Task 1

In `check_compare` (`scripts/ci_selection.py:1033`), a rename pair applies to a compared entry when the old id is only in its baseline and the new id is only in its candidate. An applied pair replaces the two one-sided differences and marks the expected entry as used. Equal results give one note naming both ids with the reason. Different results are one difference, `old-id -> new-id: <old result> became <new result>`, reported like a changed result under an unchanged name: the expected file never accepts it, and a ledger row that approves a loss and covers either id still does. A pair that does not apply stays an "unused expected entry" note, and the ids are compared as before.

Covers: REQ-1691002

Acceptance criteria:
- A pair with the same result (`passed` to `passed`, and `skipped` to `skipped`) gives no problem and one note that names both ids, and the command exits 0.
- A pair going from `passed` to `skipped` is a problem whose text names both ids and both results.
- A pair going from `skipped` to `passed` is a problem without a ledger row and accepted with one.
- A pair whose old id is still in the candidate, or whose new id is already in the baseline, is listed as unused and hides no difference.
- The existing compare tests pass unchanged, including `test_an_expected_file_does_not_cover_a_changed_outcome_or_an_unlisted_file`.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:1151

## Phase 3: New tests that did not pass are refused

## Task 3: Refuse a candidate-only result other than passed

Depends on: Task 2

In `check_compare`, a test that is only in the candidate, or is the new id of an applied rename pair with a different result, and whose result is not `passed`, is a problem that neither the expected file (by id or by whole file) nor a ledger row can accept. The only accepted non-passing new test is the new id of an applied rename pair with the same result. Word the problem line so that it stays true when a ledger row exists (it must not say "no ledger row" for these). Update the `check_compare` docstring, the compare paragraph of `CHECK_EPILOG` (line 1248) and the `--expected` help (line 2040).

Add tests in `tests/ci_support/test_selection_check.py` beside the expected-file tests.

Covers: REQ-1691001, REQ-1691003, REQ-1691004

Acceptance criteria:
- With the old and new ids listed as two plain lines, a test going from `passed` to `skipped` under a new name makes the command exit 1, and its output names both ids (the old one on its expected note, the new one on the failure line).
- With the same two ids paired by a rename line, the command exits 1 and the failure line names both.
- A new test that did not pass fails when its id is listed, when its whole file is listed, and when a ledger row that approves a loss covers it; a pair going from `passed` to `failed` also fails with a ledger row.
- A new test that passed and is listed as expected is still a note and not a problem.
- `uv run pytest tests/ci_support/test_selection_check.py` passes.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:1151

## Phase 4: The guide matches the tool

## Task 4: Describe rename lines and the result rules in the developer guide

Depends on: Task 3

In `docs/developer-guide/test-suite-and-ci.md`, rewrite the compare part of the `check` bullet (line 88). Say how to write `old-id -> new-id` with the optional tab and reason, that the two results are compared inside one lane or lane group, that the expected file never accepts a changed result while a ledger row still can, and that a new test that did not pass is refused whatever the expected file or the ledger says, unless a rename line pairs it with an old test with the same result. Remove the unqualified claim "a changed outcome is never accepted".

Covers: REQ-1691005

Acceptance criteria:
- Every sentence about compare in that bullet is true of the code after Task 3.
- The bullet shows the rename line format.
- No other section of the guide changes.
```

## Coverage slice

| Requirement | Task |
|---|---|
| REQ-1691001 | 3 |
| REQ-1691002 | 2 |
| REQ-1691003 | 3 |

