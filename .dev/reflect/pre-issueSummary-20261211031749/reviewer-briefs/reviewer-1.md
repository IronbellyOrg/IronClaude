## T1 card excerpt

You are reviewer 1, persona analyzer (root cause and deviation lens). Mode: UC-1, a pre-execution review of a proposed tasklist against its driving spec. You are read-only: do not edit, write or run anything. Return your card as your final message (the orchestrator saves it).

Driving spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261211-031039/source.md
Tasklist under review: .dev/tasks/to-do/TASK-WF-issueSummary-20261211-031039/TASK-WF-issueSummary-20261211-031039.md
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1088 (checked out at HEAD 8ba750f63, behind origin/integration)

Your job: find concrete defects in the tasklist that would make an executor produce a wrong result or fail an acceptance check. Check every task against the real files it names (Read them; the line numbers in the tasklist are guides). Focus on: (a) edits that would leave the repository inconsistent (a test, a table label, a regex, a byte-identical copy or a cross-file pin that one task changes and another does not); (b) acceptance criteria that cannot pass as written; (c) steps in the wrong order; (d) text the tasks tell the executor to delete or keep that is wrong against the real file.

Grading rule for each finding (use exactly these labels): Blocking is allowed only when correcting the text would change a named decision, required behaviour, outcome or acceptance check the plan rests on, or a required step is absent, or following the text would lose data, expose a secret or act outside scope; name which one and the affected task. Medium is a real defect in substance that nothing named rests on. Note is wording, formatting, a wrong label or line number on a true statement. Never invent a finding: a zero-finding review is valid if you say what you checked.

Verbatim excerpt of the T1 card (deviations and risks):

F1 (blocking candidate) Task 4 acceptance says a search of refs/result.md and templates/result.md for `entry` finds nothing. refs/result.md:29 reads "An `escalations` entry is the fixed sentence ...".
F2 (blocking candidate) Task 6 acceptance says a search of PROVENANCE.md for `entry` finds only the owner-decision sentence. PROVENANCE.md:84 reads "the never-as-worker entry, the registration edits and the tests".
F3 (blocking candidate) Task 15 acceptance says a search of both test files for `entry`, `ENTRY`, `FAKE_ENTRY` and `issue-open` finds only tests that assert removal. Unrelated hits remain at tests/skills/test_closeout_protocol.py:293-308, 4096 and 1611.
F4 (note) Between Task 2 and Task 3 the `check` pattern reads the table label `both` before the table is renamed.
F5 (note) Task 16 runs make sync-dev and make verify-sync, which need the gitignored dev mirror.

Check these candidates yourself first (confirm or reject each with a Read), then look for others. Do not just agree with them.

Card format to return: a YAML document with keys verdict (PASS or FAIL, binary), checked (list of what you read, with paths), findings (list; each has id, grade, task, claim, citation as path:line, consequence), confidence (0.00-1.00), reviewer_model_self_report (one line stating the model you run as).

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-11T03:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1088 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1088

Use Read, Grep and Glob only (do not call codegraph tools: the index is not fresh).

### src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:129-160

```bash
cmd_check() {
    ...
    known=$(grep -E '^\| (issue|entry|task|all three|any) \| `[a-z_]+` \|' "$SETTLE_REF" |
        sed -E 's/^\| [a-z ]+ \| `([a-z_]+)` \|.*/\1/')
    for item in ISSUE ENTRY TASK; do
```

### tests/skills/test_closeout_protocol.py:3243-3248

```python
def test_check_knows_every_why_token_of_the_reference() -> None:
    text = (REFS_DIR / "settle.md").read_text(encoding="utf-8")
    tokens = re.findall(
        r"^\| (?:issue|entry|task|all three|any) \| `([a-z_]+)` \|", text, re.M
    )
    assert len(tokens) == len(set(tokens)) == 18
```

### tests/commands/test_closeout_command.py:115-124

```python
def test_boundaries_match_the_skill_will_do_and_will_not_do():
    ...
    assert will == skill_will
    assert will_not == skill_will_not
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| Tasks 1-2 settle.sh (entry removal, two-line check) | F4 | covered | settle.sh:129-160, 1133-1199 |
| Tasks 3-6 skill refs, templates, SKILL.md, PROVENANCE | F1, F2 | covered with acceptance defects | refs/result.md:29, PROVENANCE.md:84 |
| Tasks 7-10 command, routing guide, user guides, changelog | none | covered | commands/closeout.md, HOW-WE-WORK.md:297 |
| Tasks 11-12 design doc | none | covered | docs/designs/sc-closeout.md |
| Tasks 13-15 tests | F3 | covered with an acceptance defect | tests/skills/test_closeout_protocol.py |
| Task 16 sweep and gate | F5 | covered | Makefile sync-dev, verify-sync |
