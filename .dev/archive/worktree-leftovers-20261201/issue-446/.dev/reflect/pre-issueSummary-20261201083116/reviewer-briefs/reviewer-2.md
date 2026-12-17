# Reviewer 2 brief (persona: qa)

## T1 card excerpt

Persona lens: qa. You are a read-only UC-1 (pre-execution) reviewer. Audit whether the TASKLIST would, if executed exactly, satisfy the SPEC. You run no commands and edit nothing. Return your card as your final message in this shape: a verdict line (PASS or FAIL), a findings list where each finding has a grade (Blocking (decision|missing|safety), Medium, or Note), a one-line claim, and a file:line citation, then a 'Checked and found no defect' list. Grade Blocking only when correcting the text would change a named decision, a required behaviour or an acceptance check, or a required deliverable is absent. Wording-only problems are Notes. A zero-finding result is valid if you state what you checked.

QA focus: acceptance criteria. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Also check that every acceptance criterion is observable and that the named test commands and phrases would pass or fail as the plan says.

## Requirement extraction (Step 1B.0)

Pass 1 (ID_REGEX `R-|REQ-|SPEC-|T-`): 0 parsed rows. `WC-9`, `WC-5`, `#446` do not match the pattern.
Pass 2 (inference): 8 rows. Each quote is verbatim from source.md line 11 unless noted.

| id | quote | citation | matched task | method |
|---|---|---|---|---|
| INF-001 | "A worker should wait 1, then 2, then 3, then 4 seconds, re-checking after each wait and continuing as soon as the lock disappears" | source.md:11 | Task 1 | containment |
| INF-002 | "if it remains after about 10 seconds, report `blocked` with its actual path and its age from modification time" | source.md:11 | Task 1 | containment |
| INF-003 | "Never delete, move or edit the lock" | source.md:11 | Task 1 | containment |
| INF-004 | "do not increase the bound for long hooks or add environment changes to Orca calls" | source.md:11 | Task 1 (Constraints repeat it) | containment |
| INF-005 | "Add a contract test for those requirements" | source.md:11 | Task 2, Task 3 | containment |
| INF-006 | "align the technical reference's repeated rule" | source.md:11 | Task 4, Task 5 | containment |
| INF-007 | "perform the requested sync, lint and targeted-test checks during implementation" | source.md:11 | Task 3 (lint, pytest), Task 5 (sync-dev, verify-sync) | containment |
| INF-008 | "WC-5 maps a blocked worker to a failed lifecycle outcome ... Keep mapping unchanged." | source.md:19 | Task 1 acceptance, Constraints | containment |

## Coverage

- coverage_pct (parsed-only): null (parsed_total 0)
- coverage_pct_union: 1.0 (8 of 8)
- unmapped_requirements_union: []
- S_scope 5 tasks (3 repo files), S_domains 3 (code-contract docs, tests, docs), S_dev_density 0.0
- coverage_degraded: parsed-sparse (inferred_count 8 > parsed_count 0), so the Tier 1 stop is forbidden (Step 1B.2b)

## Grounded observations

- The WC-9 sentence the plan replaces is on src/superclaude/core/WORKER-CONTRACT.md:46 (re-read this run).
- RULE_PHRASES["WC-9"] is at tests/skills/test_worker_contract.py:124; `_check_rule` at :891; the two parametrized tests at :1047 and :1276 iterate every entry, so Task 2 needs no new test code.
- docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:713 holds the only `index.lock` mention; citations on lines 712 and 713 are already one line off (the plan's Task 5 covers this).
- No plugins/ or .claude/ copy of WORKER-CONTRACT.md exists (grep of Makefile, plugins/**, tests).

## Risks noticed

- Task 3's "WC-9 section only" test depends on how the section is delimited; the plan names the delimiter (next line starting `- **WC-`), which is a text-parse assumption.
- Task 5 asks to re-point citations that were already wrong before this change; the plan limits it to WC-9 and the touched sentences.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T08:29Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-446 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-446 (note: 187345 pending references from an interrupted index, caller edges may be incomplete; prefer Grep and Read)

Files to Read yourself (repo-relative to the worktree root):
- .dev/tasks/to-do/TASK-WF-issueSummary-20261201-082915/TASK-WF-issueSummary-20261201-082915.md (the TASKLIST under review)
- .dev/tasks/to-do/TASK-WF-issueSummary-20261201-082915/source.md (the SPEC)

### src/superclaude/core/WORKER-CONTRACT.md:42-46
```markdown
- **WC-9. No outward action from a worker; local commits only by grant.** Under `--unattended` every outward default (push, merge into a shared branch, PR, GitHub post, install on a shared or real target, VM, paid external run) is off, and no brief can turn it on (decision D4); the coordinator performs those actions (section 4).
  - The only git write a brief may authorize is the worker session's end-of-Task local commit, made only when (1) the brief quotes, word for word, the user's instruction naming a local commit for that Task, (2) the worker runs alone in its own child worktree created by Orca (WC-11), and (3) the command has exited with `worker_status: succeeded`. Per-task commits inside `/sc:implement` (K3) are not part of this grant: they are delivered as `/sc:implement --commit-tasks`, typed by the person in an ordinary attended session, and they fall only at the commit positions Q8a, R0 and L0, between a task's `complete` line and the next task's start, and never while a member of a parallel batch lacks `complete`. `--commit-tasks` is refused under `--unattended` (`E-COMMIT-PRECONDITION reason=unattended`), and the pins it adds under `refs/superclaude/implement/` stay within the refs the last bullet of this rule allows.
  - The worker then reads coordinator follow-ups, refuses on a detached HEAD, the default branch or any path outside its report directory, `report_path`, `artifacts` and `.dev/tasks`, stages with `git add -- <paths>` plus `.dev/tasks`, commits with `git commit --only -- <paths>` and never `--no-verify`, never pushes, and gives the commit ID in its `worker_done` body; a refused or failed commit is reported as WC-5 states. A command's own commit step stays off under `--unattended`.
  - Outside that grant a worker never runs `git add` (including `git add .dev/tasks`), never commits, never moves HEAD and never touches a remote: the coordinator stages `.dev/tasks` (section 4). The skills that stage it themselves (`~/.claude/skills/sc-implement-protocol/refs/managed-workspace.md`, `~/.claude/skills/sc-implement-protocol/refs/ledger.md`, `~/.claude/skills/sc-workflow-protocol/SKILL.md`) defer that staging under `--unattended`.
  - `/sc:implement`'s private-index snapshots, its `refs/superclaude/implement/` refs and its revert stay allowed. A worker that finds `index.lock` in its worktree reports `blocked` with the path.
```

### tests/skills/test_worker_contract.py:123-125
```python
    "WC-8": ("WC-8", ["No Orca fan-out from inside a command"]),
    "WC-9": ("WC-9", ["No outward action from a worker; local commits only by grant"]),
    "WC-10": (
```

### tests/skills/test_worker_contract.py:891-902
```python
def _check_rule(text: str, rule: str) -> None:
    if rule.startswith("api-error-"):
        heading = "**API-error continuation.**"
        assert text.count(heading) == 1, "API-error rule must have one owned subsection"
        text = text.split(heading, 1)[1].split("**The resume note.**", 1)[0]
    ident, phrases = RULE_PHRASES[rule]
    for phrase in phrases:
        assert phrase in text, f"{rule}: missing phrase {phrase!r}"
    if ident is not None:
        assert any(
            ident in line and phrases[0] in line for line in text.splitlines()
        ), f"{rule}: {ident} is not stated on the line carrying {phrases[0]!r}"
```

### tests/skills/test_worker_contract.py:1276-1283
```python
@pytest.mark.parametrize("rule", sorted(RULE_PHRASES))
def test_rule_check_fails_when_rule_removed(rule, tmp_path, monkeypatch):
    text = _contract()
    for phrase in RULE_PHRASES[rule][1]:
        text = text.replace(phrase, "")
    _patched_copy(tmp_path, monkeypatch, text)
    with pytest.raises(AssertionError):
        _check_rule(_contract(), rule)
```

### docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:713 (the only index.lock mention; one long line)
```markdown
   - **Local-commit grant (the only git write a brief may authorize; `:42-45`).** Three conditions must hold: (1) the brief quotes, word for word, the user's instruction naming a local commit for that Task; (2) the worker runs alone in its own child worktree created by Orca (WC-11); (3) the command has exited with `worker_status: succeeded`. Procedure (`:43`): the worker reads coordinator follow-ups, refuses on a detached HEAD, the default branch or any path outside its report directory, `report_path`, `artifacts` and `.dev/tasks`, stages with `git add -- <paths>` plus `.dev/tasks`, commits with `git commit --only -- <paths>`, never uses `--no-verify`, never pushes, and gives the commit ID in its `worker_done` body. A refused or failed commit gives `--outcome failed` with a body whose first sentence reads `worker_status: succeeded; commit not made` and the reason (WC-5, `:59`). A worker that finds `index.lock` in its worktree reports `blocked` with the path (`:45`). Outside the grant a worker never runs `git add` (including `git add .dev/tasks`), never commits, never moves HEAD and never touches a remote; the coordinator stages `.dev/tasks` (`:44`). The brief slot `Local commit:` is `not authorized` (the template default) or `authorized` followed by the quoted instruction (`:291`, `:302`). Per-task commits inside `/sc:implement` wait for issue #326 (K3) (`:42`). NORMATIVE; no hook enforces any of it (re-read 2026-11-12).
```

### .dev/tasks/to-do/TASK-WF-issueSummary-20261201-082915/source.md:1-39 (whole spec body, qa persona)
```markdown
# Summary: #446 WC-9: retry index.lock for about 10 s before a worker reports blocked

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/446
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`; at most 4 hours in one area: worker-contract wording and its regression checks)
- Effort estimate: 2 hours
- spec-route: design — Simple change with explicit acceptance criteria: four bounded waits, no lock mutation, persistent-lock path plus age, and contract regression coverage.

## What the issue asks for

Change the worker contract so a brief git index lock does not immediately stop a worker. A worker should wait 1, then 2, then 3, then 4 seconds, re-checking after each wait and continuing as soon as the lock disappears; if it remains after about 10 seconds, report `blocked` with its actual path and its age from modification time. Never delete, move or edit the lock, and do not increase the bound for long hooks or add environment changes to Orca calls. Add a contract test for those requirements, align the technical reference's repeated rule, and perform the requested sync, lint and targeted-test checks during implementation. The retry is still missing on integration; outdated details are source locations and PR/review context, not the requested behavior.

## Relevant files and systems (cheatsheet)

Source locations refer to integration at `6cc2e8291258e25d6fce531a72137ee8a7b0002e`, not this older Coordinator checkout.

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md:42–46` | Canonical WC-9; immediate index-lock blocking is at :46. Replace that sentence with the bounded observational wait and safe reporting rule, preserving existing git-write restrictions. |
| `src/superclaude/core/WORKER-CONTRACT.md:61` | WC-5 maps a blocked worker to a failed lifecycle outcome; explains the cost of a brief false block. Keep mapping unchanged. |
| `tests/skills/test_worker_contract.py` | Static contract tests. :124 pins only the WC-9 heading; `_check_rule` (:891–902), positive checks (:1047–1049) and mutation-negative checks (:1276–1283) are the pattern to extend. No index-lock pin exists. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:713` | Repeats immediate blocking and old contract-line citations. Align the lock sentence and affected citations with the revised rule. |
| `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | Listed conditionally; neither mentions `index.lock`, so no retry edit is currently needed. Avoid unrelated routing-guide changes. |
| `.dev/issues/339/analysis/inv-005-orca-index-lock.md` | Historical evidence now available on integration as well as the original branch. :49–61 records git experiments; :99–113 explains impact and the separate contract retry. It does not independently establish the body's pre-commit-hook experiment. |
| `.dev/issues/339/handoff-brainstorm.md:8` | Records the confirmed 10-second follow-up and #446. |
| Worker session and linked-worktree git directory | Normative worker instruction, not a lock service or Orca patch. Report the real lock path; linked worktrees need not store the index under a literal `.git/` directory. Age is a hint, not proof a writer has crashed. |
| `src/superclaude/skills/sc-git-protocol/refs/safety.md` and `scripts/vcs.py` in that skill | Adjacent lock safety/helper on integration, not this feature's target. Preserve lock refusal; do not expand into helper retry or attended commit recovery. |
| `Makefile` and `tests/skills/test_worker_contract.py` | Implementation verification: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/skills/test_worker_contract.py`. No command is reported as already passing. Follow repository rules for canonical edits and generated copies. |
| Issues #339 and #534 | Both remain open; #534 excludes this retry. No open blocked-by relationship was returned for #446. No need to wait for the whole orchestration feature. |
| PRs #584, #585 and #861 | #584/#585 changed approval wording, not locks. #861 contains review artifacts but is CLOSED and unmerged, contrary to scout; its findings file is absent from integration. None completes #446. |

The two-hour estimate covers canonical wording, focused positive/negative regression checks, reference alignment and requested verification. It assumes the normative-rule approach is retained: no new lock manager, git helper changes or live Orca experiments. This is one area of work, not a multi-subsystem implementation, security change or data migration.

## Analysis

- [Scoped analysis of WC-9, contract tests and repeated documentation](analysis/analyze-WORKER-CONTRACT.md)
- [Accuracy check, corrected PR #861 status and verification limits](accuracy-check.md)

Analysis followed the installed `/sc:analyze` command without a depth flag. Codegraph/Auggie MCP tools were unavailable; the pass used Grep, Read and immutable git objects. No source edits, tests, builds, synchronization or GitHub writes ran.
```

## Coverage slice

| id | quote | citation | matched task | method |
|---|---|---|---|---|
| INF-001 | "A worker should wait 1, then 2, then 3, then 4 seconds, re-checking after each wait and continuing as soon as the lock disappears" | source.md:11 | Task 1 | containment |
| INF-002 | "if it remains after about 10 seconds, report `blocked` with its actual path and its age from modification time" | source.md:11 | Task 1 | containment |
| INF-003 | "Never delete, move or edit the lock" | source.md:11 | Task 1 | containment |
| INF-004 | "do not increase the bound for long hooks or add environment changes to Orca calls" | source.md:11 | Task 1 (Constraints repeat it) | containment |
| INF-005 | "Add a contract test for those requirements" | source.md:11 | Task 2, Task 3 | containment |
| INF-006 | "align the technical reference's repeated rule" | source.md:11 | Task 4, Task 5 | containment |
| INF-007 | "perform the requested sync, lint and targeted-test checks during implementation" | source.md:11 | Task 3 (lint, pytest), Task 5 (sync-dev, verify-sync) | containment |
| INF-008 | "WC-5 maps a blocked worker to a failed lifecycle outcome ... Keep mapping unchanged." | source.md:19 | Task 1 acceptance, Constraints | containment |
