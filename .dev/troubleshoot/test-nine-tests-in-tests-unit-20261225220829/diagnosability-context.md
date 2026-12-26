# Diagnosability Context Card

**Issue**: Nine tests in tests/unit/test_ccsession_tag.py and tests/unit/test_ccsession_tiers.py fail in every full local test run but pass when the two files run alone
**failing_component**: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py (line 212 import, line 227 load) with src/superclaude/skills/ccsession-tag/models.py (lines 217-244)
**Verdict**: insufficient
**Complexity**: trivial (score 1: scope spans more than 2 files +1; no intermittent or performance wording; cause class Test infrastructure is not in the weighted list)
**Hard-stop fired**: false
**Round**: 0 of 3 (discriminator-required: no, so the counter was not incremented)
**Captured bytes (failing run)**: n/a (audit-time only)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | no | no timestamped signal in the failing path (Branch A); none reaches a sink (Branch B) |
| Where | partial | the pytest assertion names the failing test line, not the module that was swapped |
| Why   | no | `_read` (models.py:222) and the fallback (models.py:243) are silent; the proxy drops the source label (proxy line 227) |

## Branch A — Log-call inventory

Total: 15. Breakdown: logger_call 1, print 2, exception_handler 7, error_reporter_init 5 (the worker used this label for the import and the test call sites). Exception-handler richness: rich 0, minimal 2, silent 5. `degraded`: false.

## Branch B — Log-config reachability

Effective log level: pytest defaults (pyproject.toml:102-110); the proxy's audit() writes every line but is never called about the data source. Per-hit reachability: reaches_sink 0, filtered_out 3, unknown 0. `degraded`: false.

## Sufficiency rubric application

Row fired: S10 (no logger call, print or error reporter near the symptom site reports which module or data file was used). S14 was evaluated first and does not apply now: the disputed datum (which module `sys.modules["models"]` holds) was observed directly by the parent's temporary probe (tier1-observation.md, captured runs 1 and 2), so it is no longer missing from captured output.

## Implication for diagnosis confidence

The existing code gives no signal about which models module or data file the proxy used.
That gap was closed for this run by the parent's temporary pytest probe, which recorded the swap and the test that makes it.
The hypothesis therefore rests on an executed reproduction (2.25 s), not on the missing instrumentation.
Next step: proceed to hypothesis work; the tasklist is informational (the probe it describes already ran).

## Tasklist reference

.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/diagnosability-tasklist.md
