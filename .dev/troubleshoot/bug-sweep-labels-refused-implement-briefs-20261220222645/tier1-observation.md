# Tier 1 observation

Parent-collected evidence (provenance: Read of the files named, this run; baseline test run in the same shell).

## Code reads

- src/superclaude/cli/sweep/classify.py:104-105 defines `_RESUME_CODE = "E-RESUME-NEEDED"` and `_RULING_HALT_CODES = ("E-HALT-QA", "E-NO-RULING")`. No constant names the four brief-refusal codes.
- :184-186 `_stop_codes` collects every `E-...` token from `contract.reason` and `contract.blocked_question`.
- :189-190 `_freeze_codes` returns every stop code except `E-RESUME-NEEDED`.
- :304-311 `_rule_waiting_signal`: a `failed` contract with any `_freeze_codes` is classified waiting kind b with evidence "frozen plan: ...".
- :528-540 `policy_of`: `failed` + any freeze code -> "frozen"; `blocked` + (any freeze code OR command contains "sc:implement") -> "frozen".
- :1105-1113 frozen worktrees are the worktrees of rows whose `policy_of` is "frozen"; :1140 stores the same value on each classified row; removal advice reads it through `_prepare_worktrees`/`removable` (:999-1023, :604-605).
- src/superclaude/core/WORKER-CONTRACT.md:355 says a contract whose STOP code is `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` or `E-PLAN-NOT-REVIEWED` is exempt from the freeze, whether `failed` or (panel FAIL) `blocked`; `E-NO-RULING` stays frozen; `E-NO-TASKS` is not exempt; an exempt record never replaces an earlier freezing record. Line 362 still says the sweep's label reads exempt rows as frozen (a documented gap this issue closes).

## Behaviour observed

- Existing tests pass: 19 passed (policy_of, resume-needed and FR-013 cases). tests/sweep/test_classify.py:453-455 cover E-QA-FAIL failed/blocked and a blocked `/sc:implement` with no code as frozen.
- No test names any of the four exempt codes.

## Reproduction by reading (no probe run needed)

A `failed` contract with reason "E-NO-SOURCE" -> `_freeze_codes` = ("E-NO-SOURCE",) -> `policy_of` = "frozen" and rule 4 = waiting b. A `blocked` contract with command containing "sc:implement" and reason "E-PLAN-NOT-REVIEWED" -> `implement` True -> "frozen" even with no other code.

## Captured failing-run output (arm: pre-fix HEAD acddaf156, command: uv run pytest artifacts/probe_policy.py -q -s, same shell, 2026-12-20T22:29Z)

Verbatim PROBE lines from artifacts/probe_before.txt:

    .dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_policy.py PROBE status=failed reason=E-NO-SOURCE -> policy=frozen class=waiting on a person rule=waiting_signal kind=b
    PROBE status=failed reason=E-SOURCE-MISSING -> policy=frozen class=waiting on a person rule=waiting_signal kind=b
    PROBE status=failed reason=E-LEGACY -> policy=frozen class=waiting on a person rule=waiting_signal kind=b
    PROBE status=failed reason=E-PLAN-NOT-REVIEWED -> policy=frozen class=waiting on a person rule=waiting_signal kind=b
    PROBE status=blocked reason=E-PLAN-NOT-REVIEWED -> policy=frozen class=could not determine rule=fallback kind=None
    PROBE status=blocked reason=E-NO-SOURCE -> policy=frozen class=could not determine rule=fallback kind=None
    PROBE status=failed reason=E-NO-RULING -> policy=frozen class=waiting on a person rule=waiting_signal kind=b
    PROBE status=failed reason=E-HALT-QA -> policy=frozen class=waiting on a person rule=waiting_signal kind=b
    PROBE status=blocked reason=E-HALT-QA -> policy=frozen class=waiting on a person rule=blocked_contract kind=a
    PROBE status=failed reason=E-NO-SOURCE E-QA-FAIL -> policy=frozen class=waiting on a person rule=waiting_signal kind=b
    PROBE status=failed reason=E-RESUME-NEEDED -> policy=None class=could not determine rule=fallback kind=None
    PROBE status=blocked reason=None -> policy=frozen class=could not determine rule=fallback kind=None
    ============================== 1 passed in 0.42s ===============================

A passing arm (control): status=failed reason=E-RESUME-NEEDED printed policy=None. CONTROL-PROOF: yes: src/superclaude/cli/sweep/classify.py:190 (the only code `_freeze_codes` drops today).
