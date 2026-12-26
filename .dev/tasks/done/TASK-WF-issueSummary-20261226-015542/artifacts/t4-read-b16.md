FILE: src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md
LINES: 712
RANGES: 1-500, 501-712
PLACES:
- 59 | Ask for more detail before a deep investigation when the description is too short and no scope is supplied. | "ask the user to add detail first."
- 588 | Ask whether to start the remediation plan and wait for the answer. | "Ask one yes/no question. Wait."
- 593 | Ask whether to revise the plan after review findings or proceed unchanged. | "If reflect flags issues, ask the user whether to refactor"
- 664 | Present a deeper rerun or a differently focused rerun after a review blocker. | "recommend rerun with `--depth deep` or different focus"
- 667 | Stop and ask for more detail when a deep investigation lacks sufficient input. | "STOP at Wave 0; ask user to add detail"

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/agent-assertions.md
LINES: 46
RANGES: 1-46
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/calibrator-eval-cases.md
LINES: 81
RANGES: 1-81
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/contract-enumeration.md
LINES: 30
RANGES: 1-30
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/diagnosability-audit.md
LINES: 403
RANGES: 1-403
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/doc-discovery.md
LINES: 176
RANGES: 1-176
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/effective-input-proof.md
LINES: 27
RANGES: 1-27
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/environment-deltas.md
LINES: 22
RANGES: 1-22
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
LINES: 91
RANGES: 1-91
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/hardening-output-contract.md
LINES: 73
RANGES: 1-73
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/hypothesis-card-template.md
LINES: 182
RANGES: 1-182
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/pipeline-hardening-closure.md
LINES: 63
RANGES: 1-63
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/primitive-differential.md
LINES: 58
RANGES: 1-58
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/probe-packs/read-parse.md
LINES: 10
RANGES: 1-10
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/remediation-handoff.md
LINES: 161
RANGES: 1-161
PLACES:
- 48 | Ask whether to build the remediation plan. | "Proceed with sc:workflow?  [yes / no]"
- 111 | Ask whether to revise the reviewed plan or proceed unchanged. | "refactor the plan before running, or proceed as-is? [refactor / proceed]"
- 142 | Present validation findings for the user to choose whether to revert, patch, or accept. | "Issues → surface them; do not auto-fix. The user decides whether to revert, patch, or accept."
- 159 | Stop after a review blocker and offer to rebuild the plan with that blocker addressed. | "Stop at Phase B; surface blocker; offer to re-build with the blocker addressed"

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md
LINES: 331
RANGES: 1-331
PLACES:
- 119 | Present the choice between generating a remediation plan and applying the fix manually. | "or apply manually."
- 174 | Present manual application or rerunning to generate a plan. | "Apply the fix manually, or re-run with `/sc:troubleshoot --fix <args>` to generate a plan."
- 175 | Present removing the escalation restriction or requesting a deeper investigation. | "Re-run without `--no-escalate` (or with `--depth deep`) to enable Tier 2 fan-out."
- 177 | Await approval to start the remediation chain, with manual application as the alternative. | "Reply **yes** to proceed to the remediation chain (`sc:workflow` plan route), or apply the fix manually."

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/runtime-entrypoint-verification.md
LINES: 47
RANGES: 1-47
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/triage-checklist.md
LINES: 80
RANGES: 1-80
PLACES:
- none

FILE: src/superclaude/skills/sc-troubleshoot-protocol/refs/unmask-and-sweep.md
LINES: 52
RANGES: 1-52
PLACES:
- none
