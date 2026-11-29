start=df693f49e17b496e94dc21f6d644561102c6177b
# Task 2 spec-compliance QA

## AC marks
Initial review r1-2, tree=09bbe1dbad2fedeebaf06e25a26b80e56bde986b. The earlier invocation was cancelled before any review result because its actual prompt added two words to a fixed criterion. That input is preserved in t2-cancelled-actual-prompt.txt; prompt-1-2.md matched the actual replacement Agent.prompt byte for byte.

- T2.AC1 met: tests/skills/test_model_alias_policy.py:296-335 covers aliases and inherit, tier IDs, named IDs and the [1m] suffix. It also covers the rejected unknown tier or name, raw native IDs, and IDs in skill or command frontmatter. The guard at :338-344 covers exact pin mismatches. All of these pass in the independent run.
- T2.AC2 met: OWNER_MODEL_PINS at :34-37 is separate from ISSUE_WORKER_PINS at :27-31. _model_allowed checks it at :112-113, after the issue-worker pins at :110-111 and before the generic allowance at :114. The existence test is at :290-293, and :338-344 checks that any other alias or ID fails. ISSUE_WORKER_PINS and its existence test at :284-287 are unchanged.
- T2.AC3 unmet (F1.1): the location tuple and fixtures exist at :39-44 and :347-366, and the existing launcher and protocol text exceptions are kept at :46-49. But four fixtures that should reject neighboring paths and misleading file prefixes fail.
- T2.AC4 unmet (F1.1): t2-tests.log:41 records 4 failed. Alias, Python-native-ID, cleanup-audit and issue-chain tests pass, but the required command does not pass as a whole.

## Reviewer findings
F1.1 ac=T2.AC3 at=tests/skills/test_model_alias_policy.py:355-356,378-382 anchor="reject neighboring paths and misleading file prefixes" chk=amiss:y,false:n,harm:n,constraint:n family=location-fixture-scanner-reach fix=The scanner at :145-149 walks only the TIER_TEXT_DIRS subtrees, so agents-extra/example.md and agents.md (directly under src/superclaude) are never read. _gateway_text_allowed correctly returns False for them, but the pytest.raises(AssertionError) at :381 then fails with DID NOT RAISE. Either drop the scanner assertion for rows outside TIER_TEXT_DIRS (add a scanned flag per row and keep only the _gateway_text_allowed check for those two), or move the prefix cases to a scanned directory such as core/agents-extra/example.md. [covers="reject neighboring paths and misleading file prefixes"]: 4 parametrized cases fail, namely [claude-gw-tier2-agents-extra/example.md-False], [claude-gw-tier2-agents.md-False], [claude-gw-gpt-6.1-sol-agents-extra/example.md-False] and [claude-gw-gpt-6.1-sol-agents.md-False].

F1.2 ac=T2.AC4 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/artifacts/t2-tests.log:41 anchor="Existing reflect alias/default, Python-native-ID, cleanup audit pin and issue chain alias guards pass. Run uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_issue_worker_agents.py and tests/unit/test_ccsession_tiers.py" chk=amiss:y,false:n,harm:n,constraint:n family=location-fixture-scanner-reach fix=Fix F1.1, rerun the three test files, and replace t2-tests.log with the passing output. [covers="run uv run pytest ... record actual output under ./artifacts/"]: the recorded run ends with 4 failed, 435 passed, so the AC's run is not a pass. This is the same root cause as F1.1.

Reviewer scope observations, not defect findings: widening the scanner needle to claude-gw- matches the named-ID rule; no existing source outside the allow-list contains it. No production file changed. The reviewer independently ran the policy file: 4 failed, 130 passed.

## Parent derivation
Initial closed verdict: missing. Both outcome-missing answers have byte-present plan anchors at lines52-53; both flagged spans are new since Q0. Parent grades F1.1 and F1.2 blocking/B1, first=A1, origin=new. The Q5 correction adds only a scanner-root guard after the helper assertion, retaining both prefix fixtures and all in-root scanner checks. The family search and before/after output are preserved under retries/T2/probe-1-2.md. The failed log is preserved as negative evidence; the corrected run has a new t2-tests-fixed.log. A fresh exact-template re-review completed. The initial code snapshot was473f034a2a8c15a85a7f7b0b225247db812607f4; the final reviewed tree was repinned before the return to4c55f9823a888836daa65228e032883135f2d8f0 to include the completed test log. The delivery test code did not change between those snapshots.

## Correction review r1-3

Earlier findings:
F1.1 resolved
F1.2 resolved

Acceptance criteria:
- T2.AC1 met. `tests/skills/test_model_alias_policy.py:109-118` checks exact pins first, then aliases, then agent-only tier and named IDs with an optional `[1m]` suffix. `:296-335` accepts known IDs and rejects unknown, native and skill/command frontmatter IDs. `:338-344` fails exact-pin mismatches.
- T2.AC2 met. `:34-37` holds the opus map, separate from `ISSUE_WORKER_PINS` at `:27-31`. `:112-113` checks it right after the issue-worker pins and before the generic allowance. `:290-293` has the entry-existence test, and `:338-344` runs the exact-value check over both maps. The three issue-worker pins and their entry check at `:284-287` are unchanged.
- T2.AC3 met. `:347-366` covers agents, review data and the reserved eval slots path as allowed, and the launcher/protocol exceptions as allowed. It rejects neighboring paths and prefix lookalikes (`agents-extra`, `agents.md`, `data.json`, `slots-extra`, `slots.yaml`).
  - `:377` still asserts the location helper on every row.
  - `:378-379` skips the scanner only for rows whose first path part is outside `TIER_TEXT_DIRS` (`:76`). The scanner at `:145-149` never reads those paths, so the skip loses no real coverage.
  - Every other row still goes through the scanner at `:380-384`.
  - `:43` is marked UNVERIFIED, and no test requires that folder to exist.
- T2.AC4 met. I reran `uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_issue_worker_agents.py tests/unit/test_ccsession_tiers.py` and got 439 passed in 192s. The recorded `.dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/artifacts/t2-tests-fixed.log:19` shows the same 439 passed. The existing reflect alias/default, Python-native-ID, cleanup-audit pin and issue-chain guards (`:214-244`) are in that run.

Scope: the only tracked source change is `tests/skills/test_model_alias_policy.py`, plus the artifact log. No production files changed. `.dev/issues/915/` is untracked and not staged, as required.

No new findings.

## Final parent derivation

Both original blockers are resolved, every AC is met with citations, and no new finding exists. The parent closed verdict order gives compliant. No notes file is written for this clean final chain. Required tests439 passed (t2-tests-fixed.log:19); scoped ruff check passed (t2-lint.log). No configured scoped typecheck is required for this static test-only change. The original failed log and first review remain history, never passed off as green. Actual correction-review Agent.prompt matched the saved seven-slot prompt byte for byte.
