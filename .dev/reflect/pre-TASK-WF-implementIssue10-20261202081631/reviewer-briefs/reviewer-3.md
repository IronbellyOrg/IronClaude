## T1 card excerpt

persona: refactorer (structure and technical-debt lens). model class: opus. mode: UC-1 (pre-execution: audit the tasklist against its spec; there is no diff).

Task: audit the tasklist `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/TASK-WF-implementIssue10-20261202-081159.md` against its spec `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/source.md`. Read both files in full. Return one reviewer card (markdown, no file writes): a short verdict (PASS or FAIL), a findings list where each finding states the wrong outcome an implementer following the plan as written would produce, one `file:line` citation per finding, and a grade (Blocking, Medium or Note) using the rule: Blocking only if following the stated text builds something wrong with no further assumption, or the plan contradicts itself, or a required deliverable is absent; Medium for a real weakness that needs an assumption; Note for form only. Tag any claim without a citation `[INFERRED]`. A zero-finding result is valid if you say what you checked. Do not edit anything and do not run commands.

Excerpt of the Tier 1 card for this persona (structure lens):

- F2 [Medium]: Task 1 acceptance depends on a test that stays red until Task 3, so Tasks 1 and 2 are not independently green.
- F5 [Note]: Task 3 asks the implementer to remove the held-count line by hand from a tracked file and restore it.
- Risk: the plugin prompt copy is outside the issue's allowed-files list; brief lines are pinned by regex tests (no double quote inside a quoted brief).
- Check also: do the edits planned in Tasks 1 and 2 respect every pin in `tests/review/test_review_rules_text.py` and `tests/skills/test_review_prompt_overrides.py`? Could a simpler plan (fewer tasks, mirror in the same task as each edit) satisfy the source?

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-02T08:12:17Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1003 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1003 (not fresh: use Read, Grep and Glob only)

### tests/review/test_review_rules_text.py:34-42

```python
def test_insertions_a_b_c_follow_their_brief_lines():
    ls = lines()
    for prefix, ins in (
        ('- First-review brief: "', INS_A),
        ('- Re-review brief: "', INS_B),
        ('- Revise brief: "', INS_C),
    ):
        i = next(n for n, line in enumerate(ls) if line.startswith(prefix))
        assert ls[i + 1] == ins, prefix
```

### tests/skills/test_review_prompt_overrides.py:66-73

```python
def _briefs(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    found = {}
    for label in ("First-review brief", "Re-review brief", "Revise brief"):
        m = re.search(rf'- {label}: "([^"]+)"', text)
        assert m, f"{path.name} has no quoted {label}"
        found[label] = m.group(1)
    return found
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

### src/superclaude/rules/prompts/document_review_loop_prompts.md:66

```text
The reviser ends its output with `## Fix map`: one fenced code block whose info string is `fixmap-v1`, one JSON object per line, `{"id": "L3", "action": "applied", "reason": "<one sentence>"}`, with action applied or rejected, one line per blocking id in the brief.
```

### src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:66

```text
- Brief: the REVISE prompt and fix map of `~/.claude/rules/prompts/document_review_loop_prompts.md` (project copy second: `.claude/rules/prompts/document_review_loop_prompts.md`), reused as written and never edited.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-002: align the shared prompt file | F2 | covered by Tasks 1 to 3 | plan Task 3 |
| INF-004: allowed files incl. plugin mirror | F5 | covered by Constraints and Task 3 | plan Constraints |
