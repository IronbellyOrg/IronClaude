# Reviewer 1 brief (persona: analyzer, UC-1 pre-execution)

You audit a PLAN (tasklist) against its SPEC before any code is written. You are read-only: use Read, Grep and Glob only; never run commands, never edit files. Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-053833/source.md` (38 lines). Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-053833/TASK-WF-issueSummary-20261204-053833.md` (184 lines, 14 tasks, 6 phases). Working tree root: `/home/coder/workspaces/worktrees/IronClaude/issue-1102`.

Your lens: does the plan, if executed exactly as written, produce the outcome the spec asks for, and does every file, symbol, line number and test name the plan cites exist and say what the plan says? Look for wrong claims, missing steps, steps in the wrong order, and anything that would make an executor produce a wrong outcome.

Grade every finding by what changes if the flawed text is corrected:
- `Blocking (Decision)`: correcting it would change a named decision, required behaviour, acceptance check or quoted number that the plan rests on, or the stated reason for it is false.
- `Blocking (Missing)`: a deliverable, behaviour or step the spec names is absent in substance.
- `Blocking (Safety)`: following the plan would lose or expose data, break a safety boundary or act outside the declared scope.
- `Medium`: a real defect in substance that nothing named rests on.
- `Note`: wording, formatting, or a wrong label or line number on a true statement.
A zero-finding result is valid if you state what you checked. Do not invent findings. Tag a claim you cannot cite `[INFERRED]`; claims with no citation and no tag are dropped.

Return ONE YAML card as your final message with this shape (the orchestrator saves it; do not write files):

```yaml
reviewer: 1
persona: analyzer
verdict: pass | pass-with-notes | fail
self_confidence: <0.0-1.0>
checked: <one paragraph: what you read and verified>
findings:
  - id: A1
    grade: Blocking (Decision|Missing|Safety) | Medium | Note
    claim: <one or two sentences>
    citations: [<repo-relative file:line>, ...]
    consequence: <what changes if the text is corrected>
    inferred: false | true
reviewer_model_self_report: <the model you are running as, one line>
```

## T1 card excerpt

Verbatim from `.dev/reflect/pre-issueSummary-20261204054333/t1-card.md` (the orchestrator's first-pass findings; treat them as claims to confirm or refute, not as facts):

- F1 (Medium candidate): Task 14 never says which copy of the command and protocol the live run loads. The edited files live under src/superclaude/ and only reach the session through the installed copies or the sync-dev copies; the plan has no step that confirms the session's loaded command and protocol say default 4 before the run, so a run on a stale copy stops at two rounds and is recorded blocked for a reason unrelated to the feature. Evidence: tasklist line 175-182 (Task 14 body and criteria), source.md:30 (live evidence row), tasklist line 162-171 (Task 13 syncs the dev copies only). [INFERRED]: which copy wins at run time is not shown in any file I read.
- F4 (Note): none of Tasks 3, 4 or 5 mentions the repository guard that rejects new review-loop cap wording (tests/skills/test_review_severity_rule.py:310-358, pattern matches for example "max 4 fix cycles"); the plan's new wording ("default 4, hard cap 6", "remediation cycles") does not match it, so `make test` in Task 13 passes, but the constraint is unstated.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T05:40:24Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1102 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1102

### src/superclaude/pr_submit/fsm.py:30-33

```python
# Defaults (spec FR-1.1 / FR-2.3).
DEFAULT_MONITOR = 3
DEFAULT_MAX_ROUNDS = 2
HARD_CAP_MAX_ROUNDS = 5
```

### src/superclaude/pr_submit/fsm.py:45

```python
MAX_ROUNDS_ERROR = "--max-rounds hard cap is 5"
```

### src/superclaude/pr_submit/loop_guard.py:19-20

```python
DEFAULT_MAX_ROUNDS = 2
HARD_CAP_MAX_ROUNDS = 5
```

### src/superclaude/commands/pr-submit.md:47

```markdown
| `--max-rounds N` | 2 | Remediation cycles; hard cap 5 (reject >5). |
```

### src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:235

```markdown
| `--max-rounds` | No (default 2, hard cap 5) | Reject `> 5`. |
```

### src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md:18

```markdown
> user-facing label = `round_counter + 1`; `max_rounds=N` → exactly N pushes. Default 2, hard cap 5.
```

### src/superclaude/pr_submit/conflicts.py:974

```python
        if max_rounds - round_counter < 2:
```

### tests/skills/test_review_severity_rule.py:310-315

```python
CAP_REGRESSION = re.compile(
    r"(max(imum)?|after|up to) [3-9] (fix|fix-verify|correction) (cycles?|loops?|attempts?)"
    r"|(failing|failed) [3-9] fix cycles|max-[3-9]-cycles?|\b[3-9]-(fix-)?cycles?\b"
    r"|fix cycles?: [3-9]\b|after [3-9] failed cycles",
    re.IGNORECASE,
)
```

## Coverage slice

Rows you are responsible for (inferred requirements whose tasks change code, instructions or live evidence; quote and source line from source.md; matcher result is a deterministic word-overlap number and has false negatives):

| Requirement | Source line | Matcher result | Plan owner by orchestrator's manual read |
|---|---|---|---|
| INF-001 raise default from two to four | source.md:11 | none (0.5556) | Task 1, Task 2, Task 3, Task 4, Task 5, Task 9 |
| INF-002 allow explicit budget up to six instead of five | source.md:11 | none (0.3333) | Task 1, Task 2, Task 9, Task 10, Task 11 |
| INF-003 keep monitor levels and default three unchanged | source.md:11 | none (0.3636) | Constraints bullet 1, Task 3, Task 9 |
| INF-006 clamp is an oversized-PR decline, not reviewer silence | source.md:13 | none (0.5714) | Constraints bullet 2, Task 5 |
| INF-008 loop_guard independently declared constants | source.md:20 | none (0.5833) | Task 2 |
| INF-012 preserve decline fallback and one-round clamp | source.md:24 | none (0.5714) | Task 5 |
| INF-018 live evidence of a fourth default repair push | source.md:30 | none (0.5) | Task 14 |
| INF-020 regression gates | source.md:33 | none (0.375) | Task 13 |
