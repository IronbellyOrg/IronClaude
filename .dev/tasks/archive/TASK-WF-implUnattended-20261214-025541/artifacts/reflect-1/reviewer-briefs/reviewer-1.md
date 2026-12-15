## T1 card excerpt

Persona lens: ANALYZER (structure, feasibility, dependency order, root-cause of deviations). You audit whether the plan can be built in its stated order and whether its claims about the existing repository are true.

Slice of `t1-card.md` (verbatim):

- F1, Medium: Task 2 adds output keys `status` and `hint`, a fixed reasons order (`no-report, unreadable, not-stoprule, over-cap, FAIL, plan-changed, verifier-missing, tampered`) and maps a PASS report with `confirmed` above 0 to `tampered`; the issue (source.md:121 to 127) fixes none of these.
- F2, Medium: Task 3 adds an optional `--exclude-json` flag to `write` that UI-29 (source.md:143) does not list.
- F3, Medium: Task 4 maps `E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` to `failed`; the UI-08 table (source.md:66 to 77) does not list them.
- F4, Note: Task 7 does not say which of the gate and the existing `E-MANAGED-REVIEW-FAIL` check runs first.
- F5, Medium, [INFERRED]: Task 6 assumes the `_check_p1_set` superset rule and the count 24 keep the negative-test tables valid (`_P2_SET_DEFECTS`, test_worker_contract.py:2517 not read in full).
- Risk: Tasks 6 and 11 edit `tests/skills/test_worker_contract.py` (6250 lines); chain-map row WRK-05 stays open after this plan; issue 957 may add a second plan-hash gate.

Files you audit (Read them yourself; the paths are repo-relative to `/home/coder/workspaces/worktrees/IronClaude/issue-733`):

- The plan: `.dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/TASK-WF-implUnattended-20261214-025541.md`
- The spec snapshot: `.dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/source.md`

Output contract for your card: reply with ONE YAML document (no prose outside it) with these keys: `reviewer_id: 1`, `persona: analyzer`, `model_class`, `model_self_report` (one line), `verdict` (`PASS` or `FAIL`; FAIL only when at least one Blocking finding stands), `scope_checked` (what you read and checked, one paragraph), `findings` (a list; each: `id`, `grade` = `Blocking` | `Medium` | `Note`, `claim` (one or two sentences), `consequence` (what changes in the plan if corrected), `citations` (list of `path:line` that you re-Read), `tag` = `grounded` | `INFERRED`), `unverified_items` (list), `self_reported_confidence` (0.0 to 1.0). Grade by consequence: Blocking only when correcting it would change a named task, acceptance check, requirement coverage or safety behaviour the plan rests on, or when a required deliverable is missing, or when following the plan would break a safety boundary or lose data; name which. Wording and numbering slips are Note. A zero-finding result is valid only if `scope_checked` says what you checked and why no defect exists. Do not invent findings. Do not edit any file, run any shell command or run git.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-14T02:57:38Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-733 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-733 (note: 212958 references unresolved, treat caller rows as leads; Grep and Read are the floor)

### src/superclaude/skills/sc-implement-protocol/SKILL.md:54

```text
No other `E-*` codes besides the rows above, `E-RESUME-NEEDED` being the only one the retry ladder and the commit step's transient stops add (`E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` apply only with the flag or a `commits.md`; the managed rows apply only to managed plans; helper `E-ARCHIVE-*` codes pass through verbatim). Unreadable/binary with no text → `E-NO-TASKS`. Directory → `E-SOURCE-MISSING`. Informal prose is a valid 1-task source, not `E-NO-TASKS`.
```

### tests/skills/test_worker_contract.py:2500-2509

```python
def _check_p2_set(p1, p2, expect) -> None:
    assert len(p2) == 10, f"P2 lists {len(p2)} commands, not 10"
    assert len(set(p2)) == 10, "P2_COMMANDS has a duplicate"
    assert set(p1).isdisjoint(p2), f"P1 and P2 share {sorted(set(p1) & set(p2))}"
    both = set(p1) | set(p2)
    assert set(expect) == both, (
        f"UNATTENDED_EXPECT differs from P1 + P2: {sorted(set(expect) ^ both)}"
    )
    assert len(expect) == 23, f"UNATTENDED_EXPECT has {len(expect)} entries, not 23"
    for name in (*p1, *p2):
```

### tests/skills/test_worker_contract.py:2302-2309

```python
def _check_p1_set(commands, expect) -> None:
    assert len(commands) == 13, f"P1 lists {len(commands)} commands, not 13"
    assert len(set(commands)) == 13, "P1_COMMANDS has a duplicate"
    # The P2 entries arrive one task at a time, so `expect` may also hold any of
    # P2_COMMANDS; a name outside both sets, or a missing P1 name, fails.
    assert set(commands) <= set(expect) <= set(commands) | set(P2_COMMANDS), (
        f"UNATTENDED_EXPECT and P1_COMMANDS differ: {sorted(set(expect) ^ set(commands))}"
    )
```

### src/superclaude/core/WORKER-CONTRACT.md:343

```text
1. *Freeze.* A plan is frozen when its latest implement contract is `blocked`, or `failed` with any STOP code other than `E-RESUME-NEEDED`. It is also frozen when the ledger's first non-complete task has `halt` or `blocked` as its last record with no eligible Ruling after it. While a plan is frozen:
```

### src/superclaude/skills/sc-implement-protocol/refs/ledger.md:159-160

```text
| P | Latest verdict is `blocked`, and the task has no `retry` and no `halt` record | One fresh operator review of the tree as it stands, nothing reverted. `compliant` → `complete`. Otherwise append `blocked` and `halt review=2 reason=operator-review` → STOP `E-HALT-QA`. |
| H | A `halt` record exists | If the last record is a `blocked` after the latest `halt`, append `halt review=<k> reason=<r>` with r = `operator-review` → STOP. Otherwise one fresh operator review of the tree as it stands: `compliant` → `complete`; else `blocked`, then `halt review=<k> reason=<r>` with r = `operator-review` → STOP `E-HALT-QA`. |
```

### src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1538-1541

```python
        f"<!-- stoprule v1 review={begin['review']}/{begin['cap']} spec={begin['spec_sha'][:12]} rubric={begin['rubric_sha'][:12]} "
        f"confirmed={c['confirmed']} late={c['late']} minor={c['minor']} unconfirmed={c['unconfirmed']} reason={vrec['reason']} "
        f"pre_audit={vrec['pre_audit']} brief={vrec['brief']} grader_model={vrec['grader_model']} ratchet={vrec['ratchet']} "
        f"ledger={sha256_text(ledger_text(report_text))[:12]} -->"
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| UI-14 review loop unchanged | INF-014 | containment miss (0.448), cited by Task 6, Task 8 | source.md:95 |
| UI-22 outward actions named in a plan | INF-022 | containment miss (0.588), cited by Task 6 | source.md:113 |
| UI-26 no waiver flag | INF-026 | containment miss (0.474), cited by Task 2, Task 7 | source.md:129 |
| UI-27 idempotence and resume | INF-027 | containment miss (0.562), cited by Task 3, Task 4, Task 7 | source.md:133 |
| UI-28 launch levels, guard, ship gate | INF-028 | containment miss (0.429), cited by Task 6 | source.md:135 |
| UI-30 security constraints | INF-030 | containment miss (0.564), cited by Task 1, Task 2, Task 3 | source.md:148 |

Full matrix of 54 rows: `.dev/tasks/to-do/TASK-WF-implUnattended-20261214-025541/artifacts/reflect-1/artifacts/coverage-matrix.json`.
