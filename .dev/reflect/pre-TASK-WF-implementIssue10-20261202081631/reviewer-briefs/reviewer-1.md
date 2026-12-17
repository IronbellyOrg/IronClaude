## T1 card excerpt

persona: analyzer (root cause and deviation lens). model class: sonnet. mode: UC-1 (pre-execution: audit the tasklist against its spec; there is no diff).

Task: audit the tasklist `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/TASK-WF-implementIssue10-20261202-081159.md` against its spec `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/source.md`. Read both files in full. Return one reviewer card (markdown, no file writes): a short verdict (PASS or FAIL), a findings list where each finding states the wrong outcome an implementer following the plan as written would produce, one `file:line` citation per finding, and a grade (Blocking, Medium or Note) using the rule: Blocking only if following the stated text builds something wrong with no further assumption, or the plan contradicts itself, or a required deliverable is absent; Medium for a real weakness that needs an assumption; Note for form only. Tag any claim without a citation `[INFERRED]`. A zero-finding result is valid if you say what you checked. Do not edit anything and do not run commands.

Excerpt of the Tier 1 card for this persona (root cause lens):

- F1 [Medium]: Task 4 builds its own coordinator inside the test, so the "no fourth review" proof shows that the script exit-code contract (verdict exits 10, 10, 11) is obeyed by that driver, not that a real model coordinator obeys escalation.
- F2 [Medium]: Task 1 acceptance names `test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it` as "expected to fail" until Task 3, so Tasks 1 and 2 are not independently green.
- Check also: does Task 4's script (round 1 finding on A_S1, round 2 on A_S3, round 3 on A_S2) produce exit codes 10, 10, 11 with the real `review merge` and `review ledger` code?

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-02T08:12:17Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1003 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1003 (not fresh: use Read, Grep and Glob only)

### src/superclaude/cli/review/ledger.py:93-96

```python
def _decision(ledger: dict, verdict: str, n: int) -> str:
    if verdict == "PASS":
        return "PASS"
    return "REVISE" if n < ledger["cap_reviews"] else "ESCALATE"
```

### src/superclaude/cli/review/ledger_cmd.py:101-109

```python
def verdict_cmd(ledger_path) -> None:
    """Print the stored verdict of the last round; exit 0 PASS, 10 REVISE, 11 ESCALATE."""
    ledger = _load(ledger_path)
    try:
        v = led.verdict(ledger)
    except led.LedgerError as exc:
        raise click.ClickException(str(exc)) from exc
    click.echo(json.dumps(v, sort_keys=True))
    sys.exit(EXIT_BY_DECISION[v["decision"]])
```

### src/superclaude/cli/review/ledger.py:114-118

```python
    expected = len(ledger["rounds"]) + 1
    if n != expected:
        raise LedgerError(
            f"round {n} cannot be merged: the ledger expects round {expected}"
        )
```

### src/superclaude/cli/review/ledger.py:301-314

```python
def apply_revision(
    ledger: dict, old_text: str, new_text: str, fixmap: Sequence[dict]
) -> dict:
    """Apply a revision: move rows the fix map names as applied (and a hunk touches) to resolved_check; keep spans current."""
    if not ledger["rounds"]:
        raise LedgerError("no review round has been merged yet")
    n = ledger["rounds"][-1]["n"]
    expected = ledger["rounds"][-1].get("doc_sha256")
    if expected and sha256_text(old_text) != expected:
```

### tests/skills/test_review_brief_placement.py:129-138

```python
def test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it():
    # Plugin-only installs get no ~/.claude/rules; the plugin carries a byte copy.
    bundled = (
        _REPO / "plugins/superclaude/rules/prompts/document_review_loop_prompts.md"
    )
    assert bundled.read_bytes() == RULES_FILE.read_bytes()
```

### .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/TASK-WF-implementIssue10-20261202-081159.md:41

```text
- `tests/skills/test_review_brief_placement.py::test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it` is expected to fail until Task 3 mirrors the file; no other test in that file fails because of this edit.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-003: add the one end-to-end loop test | F1 | covered by Task 4 and Task 5 | plan Task 4 |
| INF-002: align the shared prompt file | F2 | covered by Tasks 1 to 3 | plan Task 1 |
