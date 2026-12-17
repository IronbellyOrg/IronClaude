persona: analyzer
model_class: opus (alias ANTHROPIC_DEFAULT_OPUS_MODEL = claude-gw-tier1a[1m])
reviewer: reviewer-1 (reflect-reviewer agent, read-only)
note: the reply reached the orchestrator truncated after the "What `ok` covers" bullet of the Checked part; the Self-reported confidence line did not arrive (recorded as not received). Findings and verdict are complete.

## Findings

| id | grade | claim | citation | quote (max 2 lines) |
|---|---|---|---|---|
| F1 | Medium | The plan does not check how the new stop interacts with the Post-merge finish duty. A merged pull request often closes its issue while the worker is still live. The new sentence would then tell the person "closed" once on every normal merge. Whether the hand-back instruction counts as a "step 4" send is also left open, and it uses the same send and idle-prompt probe as a step 4 continuation. If it does count, a closed issue's hand-back is held "until a later read shows none of the three". The plan's acceptance criteria do not depend on this, so it does not block. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md:29`; `src/superclaude/core/WORKER-CONTRACT.md:449` | "run no step 3 or 4 for that issue until a later read shows none of the three." / "through the same send and the same idle-prompt probe as the continuation of a person's move out of In review" |
| F2 | Note | Task 2's check that "the test fails when the sentence is removed" in a scratch copy does not name how to do it. The test reads the fixed `CONTRACT_PATH`, so the check needs the existing `_patched_copy` helper (or a monkeypatch). The statement is true; only how to do it is missing. | `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221223/TASK-WF-issueSummary-20261203-221223.md:48`; `tests/skills/test_worker_contract.py:4391` | "check by deleting the sentence in a scratch copy of the text, not in the repo file" / "_patched_copy(tmp_path, monkeypatch, text)" |

## Verdict

PASS (with notes). Neither finding blocks.

## Checked

- Plan and source (both read in full): every requirement in the source maps to a task: the one new Wake order sentence, the check that the three fake-`gh` cases show `ok` false, no body hash, no per-issue state file, and no change to `claim_status.py`.
- Line numbers and anchors the plan cites in the contract (`src/superclaude/core/WORKER-CONTRACT.md:453`): the Wake order bullet is at line 453, and "so no walk and no send." comes directly before "(2) Leftover files".
- Design note (`docs/designs/issue-watcher-status-pipelines.md:197`): section 14.5, line 197 holds the same bullet. The pin at `tests/skills/test_worker_contract.py:4943-4945` requires the contract bullet to be a substring of the design note. The plan's choice to edit both files is required, and it is correct.
- Existing pin tests in `tests/skills/test_worker_contract.py` that the new sentence could break: `_WO_STEPS` (4853-4858) and `_leftover_rule_holds` (4879-4889) only find the step markers (1) to (4), the new sentence contains none of them and goes before (2); the test at 4948 still finds its phrase; the test at 4989-5008 compares positions of `_WO_STEP2_NO_SEND` and of "the idle-prompt probe", the new sentence contains neither; line 4396 forbids "terminal send" in the Wake order bullet, the new sentence does not contain it; line 4938 forbids "Before it sends" in the design note, the new sentence does not contain it; the plan's claim that `_WO_LOAD_BEARING` (4865) only feeds the leftover-rule tests is true (4920-4940).
- Test names and line numbers the plan cites (`tests/skills/test_worker_contract.py`): the constants are at 4859 and 4861, and the test is at 4948. All are correct.
- Three fake-`gh` cases (`tests/issue_pipeline/test_claim_status.py`): the closed test is at line 170, the reassigned test at 238 and the edited test at 258. All three call `check(..., code=1)`, and `check` asserts the exit code at line 128.
- Exit code (`src/superclaude/cli/issue_pipeline/cli.py`): `claim_status_command` (line 877) exits with the refused code when `not result.ok` (lines 912-913).
- What `ok` covers (`src/superclaude/cli/issue_pipeline/claim_status.py`): `ok` covers state, assignee and edits (li... [truncated]

## Self-reported confidence

(not received: reply truncated)
