# Reviewer 2 brief (persona: qa; UC-1 pre-execution review)

You review a PLAN before it is run. The plan is `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md` (repo-relative, working directory `/home/coder/workspaces/worktrees/IronClaude/issue-789`); its source request is `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/source.md`. Read both in full. You are read-only: you run no command and change no file; you return your card as your reply and the orchestrator saves it.

Your lens (qa): coverage and acceptance. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check that every acceptance criterion in the plan can actually be run and would fail if the work were wrong: name a command that cannot pass as written, a criterion no task can satisfy, or a test the plan says exists but does not.

Grading of each finding (use exactly these grades):
- `Blocking (decision)`: correcting the plan would change a named task, an acceptance criterion or the quoted sentence the plan rests on, or the stated reason for it is false or unsupported.
- `Blocking (missing)`: a deliverable the source requires is absent in substance.
- `Blocking (safety)`: following the plan would lose or expose data, or act outside its declared scope.
- `Medium`: a real weakness that nothing named rests on.
- `Note`: wording, formatting or a wrong label on a true statement.
The label is information, the grade is by consequence. A zero-finding result is valid: then state what you checked and why you found no defect.

Return a markdown card with these parts, in order: `## Findings` (a table: id, grade, claim in one sentence, citation as `path:line`, verbatim quote of at most 2 lines from the cited place), `## Verdict` (PASS or FAIL: FAIL only when a Blocking finding exists), `## Checked` (the files and claims you checked), `## Self-reported confidence` (0.00 to 1.00).

## T1 card excerpt

Tier 1 findings on the coverage and acceptance surface (verbatim from the Tier 1 card):

- coverage: parsed_requirements 0, inferred_requirements 8, matched_by_containment 5, unmapped_by_containment [INF-004, INF-007, INF-008], coverage_pct_union 0.625, S_dev_density 0.375. The three unmapped rows are negative or no-change requirements (no body hash or state file; no change to claim_status.py; coordinator skill text). The plan states each of them in its Constraints and in the Task 1 body, which the containment rule does not read because it compares only against task items.
- C3: The three ok-false cases already exist and assert exit code 1, and claim_status_command exits 1 exactly when `not result.ok`, so no new claim-status test is needed. (src/superclaude/cli/issue_pipeline/cli.py:912)
- C4: ClaimStatus.ok is false for state closed, assignee other and edited_since_approval yes, so the new sentence matches what the read reports. (src/superclaude/cli/issue_pipeline/claim_status.py:78)
- C7: The coordinator skill's wake.md is a placeholder with no Wake order text, so the source's "may need to agree" row needs no edit. (src/superclaude/skills/sc-coordinator-protocol/refs/wake.md:3)
- Recommendation R2: state in Task 2 that the exact sentence is copied, not retyped, between the three places; verifier: the containment test at tests/skills/test_worker_contract.py:4943 passes.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-03T22:14:45Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-789 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-789

(index_state is not fresh: do not call codegraph; use Read, Grep and Glob only.)

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/source.md:1-25
```text
# Summary: #789 Coordinator C8: Record the issue body hash at handoff and re-read the issue on every status pass

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/789
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`)
- Effort estimate: 2 hours
- spec-route: design — Simple, and the issue states its acceptance criterion (one Wake order sentence plus one test)

## What the issue asks for

After the 2026-12-03 shrink, one thing: when the coordinator's `claim-status` read at a wake shows that an issue with a live worker is closed, assigned to someone other than the own login, or edited since approval, the coordinator reports it to the person once and stops further sends and advances for that issue. Add that sentence to the Wake order in `WORKER-CONTRACT.md`, and make sure a test with a fake `gh` shows `claim-status` ok is false for a closed, a reassigned and an edited issue (those three cases mostly exist already). Do not add a body hash or a per-issue state file: both were dropped.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md:453` | Wake order: the new sentence goes here |
| `src/superclaude/cli/issue_pipeline/claim_status.py` | The read that reports state, assignee and `edited_since_approval`; no change expected |
| `tests/issue_pipeline/test_claim_status.py:170, 238, 258` | Existing closed, reassigned and edited cases; check they assert `ok` is false, add what is missing |
| `tests/skills/test_worker_contract.py` | Pins contract sentences; a pin for the new sentence belongs here |
| `src/superclaude/skills/sc-coordinator-protocol/` | Coordinator skill text that may need to agree with the new Wake order sentence |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
```

### tests/issue_pipeline/test_claim_status.py:238-268
```python
def test_a_reassigned_issue(home, monkeypatch) -> None:
    world = make_world(home).issue(N, assignees=["someone-else"])
    out = check(world, monkeypatch, home, code=1)
    assert out["assignee"] == "other" and out["approval"] == "accepted"


def test_a_removed_trigger_label(home, monkeypatch) -> None:
    world = make_world(home)
    world.issue(N, labels=[world.config.approval_label])
    out = check(world, monkeypatch, home, code=1)
    assert out["labels"] == "missing_trigger" and out["approval"] == "accepted"


def test_a_removed_approval_label(home, monkeypatch) -> None:
    world = make_world(home, approval_label="plan-approved")
    world.issue(N, labels=[world.config.trigger_label])
    out = check(world, monkeypatch, home, code=1)
    assert out["labels"] == "missing_approval" and out["approval"] == "not_approved"


def test_an_edit_after_the_approval(home, monkeypatch) -> None:
    world = make_world(home).issue(
        N,
        edits={
            "comments": [
                {"id": 77, "author": "a-person", "created_at": LATER, "edited_at": None}
            ]
        },
    )
    out = check(world, monkeypatch, home, code=1)
    assert out["edited_since_approval"] == "yes" and out["approval"] == "accepted"
```

### tests/skills/test_worker_contract.py:4853-4868
```python
_WO_STEPS = (
    "(1) read `claim-status`",
    "(2) Leftover files",
    "(3) Stage progress",
    "(4) Continuations",
)
_WO_STEP2_NO_SEND = "Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4."
_WO_ONCE = "once per move"
_WO_CLOSING = (
    "A busy probe, a failed probe, a failed send or a wake with nothing to send ends at "
    "step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance."
)
_WO_LOAD_BEARING = [_WO_STEP2_NO_SEND, _WO_ONCE, _WO_CLOSING]


def _bullet(start: str) -> str:
    found = [ln for ln in _duties().splitlines() if ln.startswith(start)]
```

### src/superclaude/core/WORKER-CONTRACT.md:453
```text
- **Wake order.** At each wake, for each issue, in this order: (1) read `claim-status`; if the read fails, do nothing else for that issue at this wake, so no walk and no send. (2) Leftover files: when the live Status differs from the run note while the note says In review (a person's move), rename an existing `stage.md` to `stage.done` and an existing `result.md` to `result.done`, once per move; the run note records the live Status it cleaned for. When the live Status is not Implement, rename an existing `continue.md` to `continue.done` and send nothing (M-01). Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4. (3) Stage progress, only when approval, assignment and labels still hold. (4) Continuations: the idle-prompt probe, then the send. A busy probe, a failed probe, a failed send or a wake with nothing to send ends at step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance.
```

## Coverage slice

| Requirement (inferred row) | Quote (short) | Status | Matched task |
|---|---|---|---|
| INF-001 | claim-status read shows closed, reassigned or edited: report once, stop sends and advances | covered (containment 0.73) | Task 1 |
| INF-002 | Add that sentence to the Wake order in WORKER-CONTRACT.md | covered (1.00) | Task 1 |
| INF-003 | a test with a fake gh shows claim-status ok is false for closed, reassigned, edited | covered (0.79) | Task 2 |
| INF-004 | Do not add a body hash or a per-issue state file | unmapped by containment (0.43); stated in the plan Constraints | none |
| INF-005 | existing cases: check they assert ok is false, add what is missing | covered (0.75) | Task 2 |
| INF-006 | test_worker_contract.py pins contract sentences; a pin belongs here | covered (0.62) | Task 2 |
| INF-007 | coordinator skill text may need to agree with the new sentence | unmapped by containment (0.56); stated in the Task 1 body | none |
| INF-008 | claim_status.py: no change expected | unmapped by containment (0.29); stated in the plan Constraints | none |
