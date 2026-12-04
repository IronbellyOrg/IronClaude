# Reviewer 1 brief (persona: analyzer, class: haiku alias)

You audit a PLAN (tasklist) against its SOURCE, before any code is written. You are read-only: use Read, Grep and Glob only. Run no commands. Do not edit anything.

Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/TASK-WF-issueSummary-20261203-223214.md
Source: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/source.md

Your lens: does each task, as written, actually work against the real files? Find defects where following the task text would give a wrong outcome: a test that cannot be built as described, a regex that would match or miss the real skill text, an acceptance criterion that cannot hold, an edit that would break a named existing test.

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
- C1 Note: Task 4 asks for "a thirteenth table row added" but the real table has two rows.
- C2 Note: Task 5 acceptance says `git status --short` lists only four paths plus the plan package, but `.dev/issues/787/` is already untracked.
- C3 Medium?: WORKER_ACTOR_RE is described only by example phrases; the wave-2 table row says "Start the worker" before the command and "the worker is running" after it.
- Observation: refs/watch.md line 6 holds a partial command "`orca orchestration` check and wait"; Task 1 rewords it.
- Observation: WORKER-CONTRACT.md lines 175 and 177 allow one `orca terminal send` into an idle worker terminal by the coordinator; the plan's deny list rejects every `terminal send` in the skill folder.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T22:37:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-787 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-787

(index_state is not fresh: do not call codegraph; Read, Grep and Glob only.)

### src/superclaude/skills/sc-coordinator-protocol/SKILL.md:55-70

```markdown
Run the waves in order. Each ref is read only when the session reaches that wave; no wave body lives in this file. The commands named in a wave row are the planned ones; a verb marked "not built" in its ref does not exist yet.

| Wave | Name | Ref | Commands | Template | Ends when |
|---|---|---|---|---|---|
| 0 | Load the orchestration guide | `refs/orca-guide.md` | `bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh` | none | the loader exited 0 and the guide text is in context, or startup stopped on exit 3 or 4 |
| 1 | Wake and adopt | `refs/wake.md` | `superclaude coordinator wake-check`, `state`, `wake-ack` | none | the issue state is saved and the ack is written after it |
| 2 | Start the worker | `refs/start-worker.md` | `orca orchestration worker-start`, `superclaude coordinator state` | none | the worker is running and its pending launch file is gone |
...
The wave names are labels taken from the plan flow; a later item may rename a wave as long as its row still names an existing ref, a template or `none`, and an ending check.
```

### src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh:17

```bash
out=$(timeout "$limit" orca skills get orchestration 2>/dev/null)
```

### src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:6

```markdown
Commands: `superclaude coordinator answer-check`, `superclaude coordinator escalate`, `orca orchestration` check and wait (SPEC FR-26, FR-37; verbs not built yet).
```

### tests/skills/test_coordinator_protocol.py:195-205

```python
def check_codes(skill_dir: Path) -> None:
    text = _skill_md(skill_dir)
    table = _section(text, "## Error handling", "\n## ")
    in_table = set(re.findall(r"^\| `(E-[A-Z-]+)` \|", table, re.M))
    assert in_table and all(c.startswith("E-COORD-") for c in in_table)
    seen: set[str] = set()
    for path in [skill_dir / "SKILL.md", *_files(skill_dir)]:
        seen |= set(E_TOKEN_RE.findall(path.read_text(encoding="utf-8")))
    assert seen == in_table, (
        f"E- tokens and the error table differ: {sorted(seen ^ in_table)}"
    )
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-001 add one allowed-command table (Task 1) | C-01 | covered | plan Task 1 |
| INF-002 extend skill-text tests (Tasks 2, 3) | C-02 | covered | plan Tasks 2 and 3 |
| INF-004 deny list (Task 3, Task 5) | C-03 | covered | plan Tasks 3 and 5 |
| INF-005 coordinator worker-start must pass (Task 3, Task 5) | C-04 | covered | plan Task 3 |
| INF-006 loader script is scanned (Task 2, Task 4) | C-05 | covered | plan Tasks 2 and 4 |
