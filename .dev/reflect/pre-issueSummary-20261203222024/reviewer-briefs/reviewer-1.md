# Reviewer 1 brief (persona: analyzer; UC-1 pre-execution review)

You review a PLAN before it is run. The plan is `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md` (repo-relative, working directory `/home/coder/workspaces/worktrees/IronClaude/issue-789`); its source request is `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/source.md`. Read both in full. You are read-only: you run no command and change no file; you return your card as your reply and the orchestrator saves it.

Your lens (analyzer): find defects in the plan itself. Look for a task that would produce wrong behaviour, a statement in the plan that the code contradicts, a pinned test the plan would break, a required deliverable that is missing, and any step that, if followed, loses data or leaves the repository inconsistent. Check every claim the plan makes about existing code by reading the cited file and line.

Grading of each finding (use exactly these grades):
- `Blocking (decision)`: correcting the plan would change a named task, an acceptance criterion or the quoted sentence the plan rests on, or the stated reason for it is false or unsupported.
- `Blocking (missing)`: a deliverable the source requires is absent in substance.
- `Blocking (safety)`: following the plan would lose or expose data, or act outside its declared scope.
- `Medium`: a real weakness that nothing named rests on.
- `Note`: wording, formatting or a wrong label on a true statement.
The label is information, the grade is by consequence. A zero-finding result is valid: then state what you checked and why you found no defect.

Return a markdown card with these parts, in order: `## Findings` (a table: id, grade, claim in one sentence, citation as `path:line`, verbatim quote of at most 2 lines from the cited place), `## Verdict` (PASS or FAIL: FAIL only when a Blocking finding exists), `## Checked` (the files and claims you checked), `## Self-reported confidence` (0.00 to 1.00).

## T1 card excerpt

Tier 1 findings on the plan's root-cause and defect surface (verbatim from the Tier 1 card):

- C1: The plan finds the design-note pin that the source does not mention. test_the_wake_order_text_is_the_same_in_the_duties_and_the_design_note requires the whole contract Wake order bullet to be a substring of the design note, so editing only WORKER-CONTRACT.md would fail that test. (tests/skills/test_worker_contract.py:4943)
- C2: The insertion point (inside step 1, after "so no walk and no send.", before "(2) Leftover files") keeps every pinned marker in order. _leftover_rule_holds only reads the markers (1) to (4), and the failed-read test only needs the existing phrase, which stays. (tests/skills/test_worker_contract.py:4879)
- C5: The sentence adds "noting it in the run note" as the way to make "once" hold. The run note is an existing per-issue record of the Wake order, but the source says no per-issue state file is added; whether the run note counts as such a file is not shown by the contract text. (src/superclaude/core/WORKER-CONTRACT.md:452)
- C6: The sentence stops steps 3 and 4 only. Step 2 (renaming leftover files) still runs for that issue, which sends nothing and advances nothing, so "stops further sends and advances" holds. (src/superclaude/core/WORKER-CONTRACT.md:453)
- C8: [INFERRED] The phrase 'an issue with a live worker' has no machine meaning in the contract; step 1 reads claim-status for each issue, so the sentence applies to every issue the coordinator reads.
- Risk: the new sentence text is stored three times (contract, design note, pin test constant) and must stay byte-identical.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T22:14:45Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-789 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-789

(index_state is not fresh: do not call codegraph; use Read, Grep and Glob only.)

### src/superclaude/core/WORKER-CONTRACT.md:453
```text
- **Wake order.** At each wake, for each issue, in this order: (1) read `claim-status`; if the read fails, do nothing else for that issue at this wake, so no walk and no send. (2) Leftover files: when the live Status differs from the run note while the note says In review (a person's move), rename an existing `stage.md` to `stage.done` and an existing `result.md` to `result.done`, once per move; the run note records the live Status it cleaned for. When the live Status is not Implement, rename an existing `continue.md` to `continue.done` and send nothing (M-01). Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4. (3) Stage progress, only when approval, assignment and labels still hold. (4) Continuations: the idle-prompt probe, then the send. A busy probe, a failed probe, a failed send or a wake with nothing to send ends at step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance.
```

### docs/designs/issue-watcher-status-pipelines.md:197
```text
- **Wake order.** (the same text as the contract bullet above, with the same step markers (1) to (4))
```
(Read line 197 of that file to see the exact text; the pin test requires the contract bullet text to be a substring of it.)

### tests/skills/test_worker_contract.py:4943-4945
```python
def test_the_wake_order_text_is_the_same_in_the_duties_and_the_design_note():
    wake = _bullet("- **Wake order.**")
    assert wake.removeprefix("- **Wake order.** ") in _DESIGN.read_text()
```

### tests/skills/test_worker_contract.py:4879-4889
```python
def _leftover_rule_holds(text: str) -> bool:
    """True only when the wake order states the leftover-file rule as a step of its own."""
    pos = [text.find(s) for s in _WO_STEPS]
    if -1 in pos or pos != sorted(set(pos)):
        return False
    step2 = text[pos[1] : pos[2]]
    return (
        "needs no send, no idle probe and no approval" in step2
        and _WO_ONCE in step2
        and "ends at step 4 and leaves the renames of step 2 done" in text[pos[3] :]
    )
```

### src/superclaude/cli/issue_pipeline/claim_status.py:78-87
```python
    @property
    def ok(self) -> bool:
        """True when the five gates hold; the Status never decides."""
        return (
            self.approval == ACCEPTED
            and self.assignee == "own"
            and self.labels == "ok"
            and self.edited_since_approval == "no"
            and self.state == "open"
        )
```

### src/superclaude/cli/issue_pipeline/cli.py:910-913
```python
    for line in result.lines():
        click.echo(line)
    if not result.ok:
        raise SystemExit(_EXIT_REFUSED)
```

### tests/issue_pipeline/test_claim_status.py:170-182
```python
def test_a_closed_issue_is_refused_although_every_other_gate_holds(
    home, monkeypatch
) -> None:
    """Issue 943: ``cycle._revalidate`` refuses a non-open issue, so must the verb."""
    world = make_world(home).issue(N, reread={"state": "closed"})
    out = check(world, monkeypatch, home, code=1)
    assert out["state"] == "closed"
    assert (out["approval"], out["assignee"], out["labels"]) == (
        "accepted",
        "own",
        "ok",
    )
    assert out["edited_since_approval"] == "no"
```

### tests/skills/test_worker_contract.py:4396-4406
```python
def test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt():
    section = _contract().split("### Issue pipeline duties", 1)[1].split("\n### ", 1)[0]
    # the only typing is the two closed continuation bullets, never the plan flow
    # or the wake order
    for bullet in section.splitlines():
        if bullet.startswith(("- **Route B", "- **Plan approval", "- **Wake order")):
            assert "terminal send" not in bullet
        if "terminal send" in bullet:
            assert bullet.startswith("- **Continuation of a person's move")
    assert "terminal send" in section
    assert "types nothing into a worker's terminal" in section
```

## Coverage slice

| Requirement (inferred row) | Quote (short) | Status | Matched task |
|---|---|---|---|
| INF-001 | claim-status read shows closed, reassigned or edited: report once, stop sends and advances | covered (containment 0.73) | Task 1 |
| INF-002 | Add that sentence to the Wake order in WORKER-CONTRACT.md | covered (1.00) | Task 1 |
| INF-004 | Do not add a body hash or a per-issue state file | unmapped by containment (0.43); stated in the plan Constraints | none |
| INF-008 | claim_status.py: no change expected | unmapped by containment (0.29); stated in the plan Constraints | none |
