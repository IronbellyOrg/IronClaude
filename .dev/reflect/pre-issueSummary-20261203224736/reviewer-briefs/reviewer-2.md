# Reviewer 2 brief (persona: qa, class: opus alias)

You audit a PLAN (tasklist) against its SOURCE, before any code is written. You are read-only: use Read, Grep and Glob only. Run no commands. Do not edit anything.

Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/TASK-WF-issueSummary-20261203-223214.md
Source: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/source.md

Your lens (qa): coverage and acceptance. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix as a finding. Then check that every acceptance criterion in the plan is observable and could hold, that task dependencies are ordered correctly, and that no task conflicts with a Constraint or with another task.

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

Coverage (done by hand, source has no ID labels, 11 inferred rows): INF-001 to INF-011 mapped; INF-003 (no per-step lists, no refuse(argv)) and INF-009 (static check only) are covered by the plan's Constraints section, not by a task. coverage_pct_union = 9/11. Candidate defects from Tier 1 to verify or refute:
- C1 Note: Task 4 "a thirteenth table row added" needs eleven added rows.
- C2 Note: Task 5 acceptance `git status --short` list is not literally true (`.dev/issues/787/` is untracked).
- C3 Medium?: WORKER_ACTOR_RE is underspecified and could reject the legitimate coordinator `worker-start`.
- Observation: WORKER-CONTRACT.md lines 175 and 177 allow one `orca terminal send` into an idle worker terminal; the plan's deny list rejects every `terminal send` in the skill folder.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T22:37:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-787 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-787

(index_state is not fresh: do not call codegraph; Read, Grep and Glob only.)

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-223214/source.md:1-41 (whole spec body)

Read this file in full: it is 41 lines. It is the driving spec. The key sentences are on line 12 (what the issue asks for), line 24 (reuse existing test helpers), line 26 (neighbouring regression tests), line 33 (estimate assumption and open design choices).

### src/superclaude/core/WORKER-CONTRACT.md:175-177

```markdown
- A1b, within 1 minute of every reply, before any ack is seen: the coordinator reads the worker's screen ... Only when the probe positively shows an idle, empty prompt, it types ONE copy (the L2 nudge) with `orca terminal send --text "<copy>" --enter --wait-submit <s>`. ...
- A3, at 5 minutes, only when the probe positively shows an idle, empty prompt: type ONE copy into the terminal with `orca terminal send --text "<copy>" --enter --wait-submit <s>`, at most one per message ID.
```

### tests/commands/test_coordinator_command.py:83-90

```python
def check_boundaries(command: str, skill: str) -> None:
    will = _bullets(command, "**Will:**", "**Will Not:**")
    will_not = _bullets(command, "**Will Not:**", "## Activation")
    skill_will = _bullets(skill, "## Will Do", "## Will Not Do")
    skill_will_not = _bullets(skill, "## Will Not Do", "\n## ")
    assert will and will_not
    assert will == skill_will
    assert will_not == skill_will_not
```

### tests/skills/test_coordinator_startup_contract.py:50-76

check_ordering: reads SKILL.md, requires exactly one `## Wave N` heading (Wave 0), forbids dispatch verbs (`worker-start`, `task-create`, `dispatch`, `run-create`) in text before the Wave 0 heading, requires the first bash fence of Wave 0 to run load-guide.sh and the sentence "Waves 1 to 9 start only after Wave 0 succeeded." in the Wave 0 section.

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| INF-001 .. INF-011 (see t1-card.md in this run directory, "Coverage matrix") | C-01 .. C-11 | 9 matched, INF-003 and INF-009 constraint-only | .dev/reflect/pre-issueSummary-20261203224736/t1-card.md |
