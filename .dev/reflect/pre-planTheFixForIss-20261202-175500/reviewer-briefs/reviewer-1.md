# Reviewer 1 brief (persona: analyzer, UC-1 pre-execution audit of a tasklist)

You are a read-only reviewer. Audit the tasklist against its spec. Do not edit any file. Do not run shell commands. Return findings as your reply; the orchestrator saves them. Read only the files named below.

Spec: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/source.md` (49 lines).
Tasklist: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/TASK-WF-planTheFixForIss-20261202-174248.md` (15 tasks, 7 phases).

Output format: a short card with these sections in order: `## Verdict` (one line: sound / sound with fixes / unsound), `## Deviations` (a table: id, tasklist location, spec location, class from Authorized expansion / Necessary deviation / Drift / Regression-of-spec, grade Blocking (decision, missing or safety, say which) or Medium: or Note:, evidence), `## Calibrated self-confidence` (0.00 to 1.00), `## Findings block` is NOT required in this run. Cite `file:line` for every claim, re-Read the lines before citing; tag a claim without a citation `[INFERRED]`. A finding is Blocking only if correcting it would change a named decision, recommendation, acceptance check or required step the plan rests on (Decision), a required step is absent (Missing), or following the plan would lose or expose data, break a safety boundary or act outside the declared scope (Safety). Wording, labels and line-number slips on true statements are Note. Report at most 8 findings. State plainly if you find none and what you checked.

## T1 card excerpt

From `.dev/reflect/pre-planTheFixForIss-20261202-175500/t1-card.md` (analyzer slice: root-cause and deviation candidates):

- R1. Task 1 makes the build choice, but Tasks 5 to 11 name a transcript-marker design. If Task 1 selects another mechanism, Tasks 5 to 8 and 11 name the wrong files.
- R2. The owner's go for contract edits (Task 1) gates Tasks 2, 9 and 11, but Task 11 depends on Task 7 only and edits the contract too.
- R3. Task 5 assumes a transcript record shape the prior brainstorm marks UNVERIFIED.
- R4. Task 14's failure path can edit product files beyond Tasks 5 to 11.
- R6. No task covers the coordinator playbook text that tells a coordinator to relay an ask.
- R7. No task says where the ask id is minted on the Dispatch channel.

## Grounding hunks

codegraph run state: index_state=stale-edges checked_at=2026-12-02T17:43Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-980 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-980 (do not call codegraph; use Read, Grep, Glob)

### .dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/source.md:1-49
Read the whole spec file.

### .dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/TASK-WF-planTheFixForIss-20261202-174248.md:1-200
Read the whole tasklist file.

### src/superclaude/core/WORKER-CONTRACT.md:55-70 and :129-150
The worker ask rules (WC-3, WC-17, WC-14) and the sweep state table S0 to S13 the plan edits.

### src/superclaude/cli/sweep/classify.py:346-356 and src/superclaude/cli/sweep/models.py:166-178
The `RULES` tuple and the `TranscriptTail` dataclass Tasks 5 and 6 edit.

## Coverage slice

| Requirement | Card ID | Status | Grounding |
|---|---|---|---|
| INF-001 both channels, one id per ask | Task 2, 6, 9 | covered (R7 open) | source.md:17 |
| INF-002 marker in contract, launch prompt, pinned by test | Task 2, 3, 4 | covered | source.md:18 |
| INF-003 claimed sessions bound to the Run, stated delivery time | Task 9, 10 | covered | source.md:19 |
| INF-004 safety net not tied to one session | Task 11 | covered | source.md:20 |
| INF-010 brainstorm fixes a measurable delivery limit | Task 1 | covered | source.md:30 |
| INF-013 contract edits need the owner's go | Task 1 | covered (R2 open) | source.md:44 |
