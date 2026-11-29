start=df693f49e17b496e94dc21f6d644561102c6177b tree=09bbe1dbad2fedeebaf06e25a26b80e56bde986b
# Attempt 1 review

## AC marks
- T2.AC1 met: `tests/skills/test_model_alias_policy.py:296-335` covers aliases and `inherit`, tier IDs, named IDs and the `[1m]` suffix. It also covers the rejected unknown tier or name, raw native IDs, and IDs in skill or command frontmatter. The guard at `:338-344` covers exact pin mismatches. All of these pass in my run.
- T2.AC2 met: `OWNER_MODEL_PINS` at `:34-37` is separate from `ISSUE_WORKER_PINS` at `:27-31`. `_model_allowed` checks it at `:112-113`, after the issue-worker pins at `:110-111` and before the generic allowance at `:114`. The existence test is at `:290-293`, and `:338-344` checks that any other alias or ID fails. `ISSUE_WORKER_PINS` and its existence test at `:284-287` are unchanged.
- T2.AC3 unmet (F1.1): the location tuple and fixtures exist at `:39-44` and `:347-366`, and the existing launcher and protocol text exceptions are kept at `:46-49`. But four of the fixtures that should reject neighboring paths and misleading file prefixes fail.
- T2.AC4 unmet (F1.1): `:41` of the log records `4 failed`. Alias, Python-native-ID, cleanup-audit and issue-chain tests pass, but the required command does not pass as a whole.

## Findings
F1.1 sev=blocking trigger=B1 ac=T2.AC3 at=tests/skills/test_model_alias_policy.py:355-356,378-382 anchor="reject neighboring paths and misleading file prefixes" chk=amiss:y,false:n,harm:n,constraint:n family=location-fixture-scanner-reach fix=The scanner at `:145-149` walks only the `TIER_TEXT_DIRS` subtrees, so `agents-extra/example.md` and `agents.md` (directly under `src/superclaude`) are never read. `_gateway_text_allowed` correctly returns False for them, but the `pytest.raises(AssertionError)` at `:381` then fails with DID NOT RAISE. Either drop the scanner assertion for rows outside `TIER_TEXT_DIRS` (add a `scanned` flag per row and keep only the `_gateway_text_allowed` check for those two), or move the prefix cases to a scanned directory such as `core/agents-extra/example.md`. [covers="reject neighboring paths and misleading file prefixes"] first=A1 origin=new: 4 parametrized cases fail, namely `[claude-gw-tier2-agents-extra/example.md-False]`, `[claude-gw-tier2-agents.md-False]`, `[claude-gw-gpt-6.1-sol-agents-extra/example.md-False]` and `[claude-gw-gpt-6.1-sol-agents.md-False]`.

F1.2 sev=blocking trigger=B1 ac=T2.AC4 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/artifacts/t2-tests.log:41 anchor="Existing reflect alias/default, Python-native-ID, cleanup audit pin and issue chain alias guards pass. Run uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_issue_worker_agents.py and tests/unit/test_ccsession_tiers.py" chk=amiss:y,false:n,harm:n,constraint:n family=location-fixture-scanner-reach fix=Fix F1.1, rerun the three test files, and replace `t2-tests.log` with the passing output. [covers="run uv run pytest ... record actual output under ./artifacts/"] first=A1 origin=new: the recorded run ends with "4 failed, 435 passed", so the AC's run is not a pass. This is the same root cause as F1.1.

## Parent derivation
Both ac-outcome-missing anchors were Read back against plan lines52-53 and are byte-present. F1.1 flags fixture lines introduced by this task; F1.2 flags a new run log absent from Q0. Both first=A1, origin=new. The answers mechanically give blocking/B1. The reviewer used explicit named checklist keys rather than a four-letter tuple; values are preserved. T2.AC3 and T2.AC4 are unmet, so the closed verdict order gives missing. This first-review failure triggers the single Q5 in-place fix pass, not a halt or a ledger verdict. No minor/note finding was raised.

## Later correction review status (r1-3)

F1.1 resolved
F1.2 resolved

The independent correction review returned these statuses with all four ACs met and no new findings. Its full AC marks and the parent compliant derivation are persisted at ../../t2-qa.md under Correction review r1-3. The finished corrected run is ../../t2-tests-fixed.log:19 (439 passed). The first review and failed log above remain historical evidence.
