# Reviewer 1 brief (persona: analyzer; UC-1 pre-execution review)

You are a read-only reviewer. You may Read, Grep and Glob; you run no shell command and change no file. Return your whole card as your final message (the orchestrator saves it). Audit whether the TASKLIST (plan) correctly and completely implements the DESIGN, and whether the plan is safe and executable as written.

- Plan (tasklist): `.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/TASK-WF-designSpec-20261204-172756.md`
- Design (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/source.md`
- Requirements the design points to: `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md`
- Your lens: technical correctness of each task against the real code. For every task, check that the files, functions and line anchors it names exist and say what the task says they say, that the change it prescribes would work, that its acceptance criteria can be met, and that tasks do not break each other (order, dependencies, tests that go red between tasks).

Grading rule for each finding (by consequence, not by label): Blocking only if correcting it would change a named decision, required behaviour, acceptance check or quoted number the plan rests on (Decision), or a required deliverable/step is absent in substance (Missing), or following the plan would lose or expose data or break a safety boundary (Safety); give the affected task and evidence. A real defect nothing named rests on is Medium. A defect of form only (wording, a wrong label or line number on a true statement) is a Note. A zero-finding result is valid if you state what you checked. Every finding needs a `file:line` citation you Read yourself; findings you cannot ground are dropped. Mark claims you could not verify `[INFERRED]`.

Card shape: `## Verdict` (one line), `## Findings` (a table or list; each: id, grade, task, claim, evidence file:line, consequence), `## Checked and clean` (what you verified), and a last line `reviewer_model_self_report: <the model you run as>`.

## T1 card excerpt

Verbatim excerpt of the Tier 1 card (`artifacts/t1-card.md`), root-cause section:

- F1 (Medium) Task 15 stages "files under `src/`, `docs/`, `tests/` and `.dev/`" with an ambiguous clause ("of those folders' changed paths"). The reflect output folder `.dev/reflect/` is not git-ignored (`git check-ignore` printed nothing), so a broad `.dev/` add could stage review output. The task should list the staging paths explicitly.
- F2 (Medium) Task 6 deliberately leaves `tests/estimate/test_estimate_table.py -k shipped` and the apply test at lines 593 to 596 red until Task 13. Tasks 7 to 12 do not edit `refs/estimate.md`, so regeneration could run right after Task 6 and shorten the red window; a per-task executor review of Tasks 6 to 12 would otherwise see failing tests.
- F4 (Note) Task 1 carries nine new tests plus the end-to-end update; the size is large for one reviewable change but each test is named.
- No Regression-class finding; no requirement was found silently dropped.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T17:28:03Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1183 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1183

### src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1315-1319

```python
def _set_line(text: str, pattern: re.Pattern, line: str) -> tuple[str, bool]:
    """Replace the one line the pattern finds; leave the text alone otherwise."""
    if len(pattern.findall(text)) != 1:
        return text, False
    return pattern.sub(lambda _m: line, text, count=1), True
```

### src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1470-1500

```python
def _headline(
    phase: int, text: str, total: decimal.Decimal, word: str | None, state: dict
) -> tuple[str, dict]:
    """Apply the headline rules of the phase; return ``(text, headline)``."""
    if phase == 1:
        return text, {"source": "unchanged", "hours": None, "complexity": None}
    owner, evaluated, table = state["owner"], state["evaluated"], state["table"]
    hours, source = format_decimal(total), "total"
    if (
        phase == 3
        and evaluated is not None
        and not evaluated["thin"]
        and table["header"]["adopted_arm"] is not None
    ):
        hours, source = format_decimal(_dec(evaluated["active"]["p50"])), "class_p50"
    line = f"- Effort estimate: {hours} hours"
    text, hours_done = _set_line(text, _EFFORT_LINE, line)
    new_word = None
    if word == COMPLEX:
        new_word = "complex"
    elif word == NOT_COMPLEX and owner["band"] is not None:
        new_word = "simple" if total <= owner["band"] else "medium"
    word_done = False
    if new_word is not None:
        line = f"- Complexity: {new_word}"
        text, word_done = _set_line(text, _COMPLEXITY_LINE, line)
    headline = {
        "source": source,
        "hours": hours if hours_done else None,
        "complexity": new_word if word_done else None,
    }
```

### src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1540-1565

```python
    outcome = _outcome(status="ok", phase=phase)
    outcome["headline"] = {"source": "unchanged", "hours": None, "complexity": None}
    pieces, total, cause = _usable_breakdown(validated_data)
    usable, word, hint = _usable_word(classified_data)
    if pieces is None or total is None or not usable:
        cause = cause or "the classified result is unusable"
        outcome["basis"] = _with_copy(f"estimate job: {cause}", agent_copy)
        block_text = _block(phase, None, None, outcome["basis"], None)
        return _finish(summary, text, block_text, outcome)

    table, failure = _read_table(table_path, repo, root, constants_text, block)
    state = _look_up(outcome, table, failure, block, text, (word, hint), total)
    text, headline = _headline(phase, text, total, word, state)
    basis = state["basis"]
    if phase == 3 and headline["source"] == "total" and state["evaluated"]:
        basis = f"{NO_ADOPTED}; {basis}"
    basis = _with_copy(basis, agent_copy)
    projected = state["projected"]
    outcome.update(
        headline=headline,
        basis=basis,
        check=state["check"],
        projected_hours=None if projected is None else _num(projected),
    )
    block_text = _block(phase, pieces, format_decimal(total), basis, state["check"])
    return _finish(summary, text, block_text, outcome)
```

### src/superclaude/cli/estimate/estimate_table.py:50-69

```python
def definitions_hash(text):
    """SHA-256 (hex) of ``text`` with the fenced block that holds ``estimate_constants`` removed."""
    lines = text.splitlines(keepends=True)
    blocks, opened = [], None
    for i, line in enumerate(lines):
        if not line.lstrip().startswith(FENCE):
            continue
        if opened is None:
            opened = i
        else:
            blocks.append((opened, i))
            opened = None
    hits = [b for b in blocks if any(CONSTANTS_KEY in ln for ln in lines[b[0] : b[1]])]
    if len(hits) != 1:
        raise EstimateTableError(
            f"expected one fenced block holding {CONSTANTS_KEY}, found {len(hits)}"
        )
    start, end = hits[0]
    kept = "".join(lines[:start] + lines[end + 1 :])
    return build_dataset.sha256_bytes(kept.encode("utf-8"))
```

### src/superclaude/cli/estimate/estimate_table.py:119-125

```python
            "policies": {
                "gap_rule": policy["gap_rule"]["rule"],
                "idle_thresholds_s": built["idle_thresholds_seconds"],
                "primary_idle_s": None,
                "clock_end": None,
                "range_quantiles": list(policy["range_quantiles"]["illustration"]),
            },
```

### tests/estimate/test_estimate_table.py:111-125

```python
@needs_snapshot
def test_header_has_exactly_the_listed_fields(built):
    header = load(built)["header"]
    assert set(header) == HEADER_FIELDS
    assert set(header["policies"]) == POLICY_FIELDS
    assert header["schema_version"] == "1"
    assert header["source_commit"] == COMMIT
    assert header["adopted_arm"] is None
    assert header["policies"]["primary_idle_s"] is None
    assert header["policies"]["clock_end"] is None
    assert header["policies"]["range_quantiles"] == ["p25", "p50", "p75"]
    assert header["repositories_covered"] == ["IronbellyOrg/IronClaude"]
    manifest = json.loads((SNAPSHOT / "manifest.json").read_text())
    assert header["snapshot_date"] == manifest["raw_data_captured"]
    assert header["registry_sha256"] == manifest["registry_sha256"]
```

### tests/skills/test_issue_estimate_apply.py:1342-1354

```python
def test_phase_3_with_a_non_integer_p50_prints_a_plain_decimal(tmp_path):
    env = _write_env(tmp_path, adopted_arm="arm-a")

    def odd(data):
        entry = data["families"][0]["classes"][1]["by_threshold"][1]
        entry["active_hours"]["p50"] = 4.283611

    _edit_table(env, odd)
    _apply(env, 3)
    assert (
        _line(env.summary.read_text(), "Effort estimate")
        == "- Effort estimate: 4.283611 hours"
    )
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| Parsed ids T-01..T-10, T-12..T-14, T-16..T-20, T-23..T-27 (23) | coverage-run.txt | all 23 appear in the plan (exact) | plan, Tasks 1 to 12 |
| INF-002 route raise preconditions | Task 1 | covered (0.900) | source.md:44 |
| INF-005 call site after `_headline` | Task 1 | covered (0.882) | source.md:67 |
| INF-006..INF-009 header build contract | Task 5 | covered | source.md:73-79 |
| INF-010 Total branch keeps `format_decimal` | Task 3 | covered (0.706) | source.md:83 |
| INF-013 regeneration last among estimate.md edits | Task 7 (as Task 13 context) | covered (0.643) | source.md:131 |
| INF-001 `_raise_route` signature | none by rule (0.583) | unmatched by the lexical rule; Task 1 states the signature | source.md:36 |
| INF-011 base-relative jq acceptance | none by rule (0.583) | unmatched by the lexical rule; Task 13 carries the block | source.md:87 |
| INF-017 stale table falls back to the worker total | none by rule (0.545) | Task 6 acceptance mentions the expected failure | source.md:120 |
