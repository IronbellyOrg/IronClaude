# Task

Refuse a regeneration that raises the label to Simple

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.2 (Regeneration). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; test in `tests/skills/test_workflow_remediation.py`.

Regeneration builds a new package without calling `place` (`refs/remediation.md` lines 109-112), so the label can change there. In `mark` (lines 900-970), in the regenerate branch that runs when `--supersedes`, `--route regenerate` and `--finding-counts` are given (lines 932-953), after `tasks_dir` is known (line 944): read the new package's `source.md` and the superseded package's `source.md` (found in `archive/` and then `to-do/`, as the `regenerations` lookup does at lines 946-952) with `_read_source_text` of Task 2 and parse each with `_complexity`, and refuse with `E-REMEDIATE-SOURCE` when the new value is true and the old value is false. A missing source file counts as false. A lowered or dropped label is accepted. Copy `remediate.py` to its plugin twin. `mark` has one caller, `main` (line 2045); the other keys `mark` writes are unchanged.

Test `test_mark_regenerate_refuses_label_raised_to_simple`: old package labelled complex and new package labelled simple gives `E-REMEDIATE-SOURCE` and writes nothing; the reverse (old simple, new complex) and equal labels are accepted.

Constraints:
- Keep the owner's stop of 2026-12-14 exactly as it is: route row R0, `mark --review-fail` writing `review_verdict: FAIL`, the gate refusal and the `/sc:implement` refusal. The proposal to replace the stop with a handoff (Option 3B in `./source.md` section 5) is an open owner decision (D-1) that Task 7 records in `refs/remediation.md`; no task builds it. No task changes `route`, `_gate_package` or `gate` in `remediate.py`.
- Keep the blocking categories Decision, Missing and Safety, the cap of 3 fix cycles and `contract_version: "1.1"`. A `Blocking (Safety):` finding is never regraded or downgraded. No key is added to any `return-contract.yaml`.

Acceptance criteria:
- A refused call leaves the new package's `return-contract.yaml` byte-identical to its state before the call.
