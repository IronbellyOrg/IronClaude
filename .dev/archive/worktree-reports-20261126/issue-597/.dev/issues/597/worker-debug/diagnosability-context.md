# Diagnosability Context Card

**Issue**: issue 597 conversational research bypasses available research MCP tools
**failing_component**: src/superclaude/core/CLAUDE.md (instruction boundary, not a localized runtime emitter)
**Verdict**: insufficient
**Complexity**: trivial (score 1: inspected surface spans more than two files; no trace, performance, security or intermittent signal established)
**Hard-stop fired**: true (capture-capability stop, not insufficient-times-nontrivial branch)
**Round**: 1 of 3
**Captured bytes (failing run)**: n/a (audit-time only)

## 3-W's coverage
| W | Answerable | Evidence |
|---|---|---|
| When | no | No timestamped failing-session tool trace supplied. |
| Where | partial | Core instruction gap located; actual historical selector runtime unknown. |
| Why | no | No effective delegate roster, first-call event, error or fallback reason captured. |

## Branch A: Log-call inventory
Zero executable log-call hits in the inspected Markdown surfaces; degraded=true because retrieval was unavailable to the restricted analyst. Report-writing instructions are not runtime event captures. This is not a repository-wide absence-of-logging claim.

## Branch B: Log-config reachability
Five adjacent capture/configuration sites returned: eval adapter, pipeline adapter, eval lifecycle logging, Auggie-only hook, PTY test transcript sink. No Branch A hit had reachability to assess; effective historical settings unknown. degraded=true. These mechanisms support future capture, not reconstruction of an absent historical run.

## Sufficiency rubric application
S14 does not apply: no observed filtering/substitution of the disputed datum established. S10 matches the inspected instruction surfaces (no executable logger/print/reporter). Both branches used native fallback. Missing failing-run datum triggers discriminator-required=yes. The source-only instruction gap is not an observed runtime cause. Emitter search found no usable route to the historical choices in supplied artifacts, so capability-verdict=blocked and status=blocked by S1.6.4 precedence, independent of trivial complexity. Unknown permission alone was not treated as refusal.

## Implication for diagnosis confidence
Existing artifacts establish instruction text, not the historical routing events.
When and why are missing; a static capability roster cannot prove a live lookup.
No causal hypothesis or calibrated causal confidence is produced on this hard-stop path.
Supply a provenance-bound original transcript or authorize a separately scoped captured current run.
Do not automatically rerun, install tools, edit source or infer a universal native-tool default.

## Tasklist reference
.dev/issues/597/worker-debug/diagnosability-tasklist.md
