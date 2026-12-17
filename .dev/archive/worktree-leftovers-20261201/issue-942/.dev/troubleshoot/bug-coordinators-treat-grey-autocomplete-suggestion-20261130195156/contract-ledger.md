# HC2 contract ledger: "empty prompt" (the predicate behind every send gate)

contract_token: the predicate "the worker's input box is empty" (also written "idle, empty prompt", "idle-prompt probe"). Discovery: Grep of src, docs, tests and ~/.claude/skills for `empty prompt|idle prompt|idle-prompt|idle, empty` (20 matches in 9 files), plus branch C, the architect card and Read of every long line. Paths relative to /home/coder/workspaces/worktrees/IronClaude/issue-942.

| contract_token | role | component_path | discovery_method | classification |
|---|---|---|---|---|
| empty prompt (S3) | consumer/evaluator | src/superclaude/core/WORKER-CONTRACT.md:124 | exact grep, Read | classified |
| S11 unknown, no typed input | consumer | WORKER-CONTRACT.md:132 | exact grep, Read | classified |
| idle, empty prompt (A3) | consumer | WORKER-CONTRACT.md:139 | exact grep, Read | classified |
| input veto, positive idle identification | consumer | WORKER-CONTRACT.md:141 | exact grep, Read | classified |
| an empty prompt (S12 eligibility) | consumer | WORKER-CONTRACT.md:174 (S12 row :133; protections :175-177) | exact grep, Read | classified |
| the idle-prompt probe (wake order) | consumer | WORKER-CONTRACT.md:321 | exact grep, Read | classified |
| idle, empty prompt (continuation of a person's move) | consumer | WORKER-CONTRACT.md:323 | exact grep, Read | classified |
| idle, empty prompt (Implement continuation) | consumer | WORKER-CONTRACT.md:324 | exact grep, Read | classified |
| restatement of S3 | doc restatement (not executed) | docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842 | exact grep, Read | classified (Draft doc; no definition) |
| restatement of A3 and veto | doc restatement | SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:864 | exact grep, Read | classified |
| restatement of wake order | doc restatement | docs/designs/issue-watcher-status-pipelines.md:178 | exact grep, Read | classified |
| restatement of continue.md send | doc restatement (cites the contract by stale line numbers 136-138) | docs/designs/issue-watcher-status-pipelines.md:193 | exact grep, Read | classified |
| pin of "idle-prompt probe shows an idle, empty prompt" | evaluator (test) | tests/skills/test_worker_contract.py:4007 | exact grep, Read | classified |
| pins of S12 "an empty prompt, no running tool and no pending ask" | evaluator (test) | test_worker_contract.py:230-247 | exact grep, Read | classified |
| pin of the idle-prompt order in the wake order | evaluator (test) | test_worker_contract.py:3916 | exact grep, Read | classified |
| `behind_ccsession` (reads `--screen --json`, keeps `tail`, searches shim markers) | consumer of the same read, different predicate | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1607-1626 | exact grep, Read | classified (not an empty-prompt consumer) |
| sweep probes (agentWait, terminal_state) | sibling pipeline | src/superclaude/cli/sweep/probes.py:521-587; classify.py:484-504 | grep, worker Read | classified (no screen, tail or draft field; read-only) |
| launch-level guard | sibling | src/superclaude/hooks/scripts/launch-level-guard.sh:500 | grep | classified (allow-lists the `terminal read` verb only) |
| swarm "empty prompt" | unrelated | src/superclaude/cli/swarm/commands.py (one match, "An explicitly accepted empty prompt is valid with the guard") | grep | dead/legacy_with_proof: it concerns a CLI argument for a swarm prompt, not a worker input box |
| installed skills under ~/.claude/skills | sibling | grep for the same terms: no match | exact grep | classified (no skill restates the probe) |
| tests/pipeline/test_process_stdin.py, tests/swarm/*.py | unrelated | one to two matches each | grep counts only (lines not read) | NOT classified: counted by grep, content not read |

Unclassified live consumers: none among executable gates. The last row is test code about process stdin and swarm prompts, not a consumer of the worker-input-box predicate; it is recorded as unread rather than asserted dead.

Rows: 21, at least the 20 grep matches plus the three non-matching siblings. Sibling and duplicate-evaluator sweep done: the predicate is restated at six executable gates (P1-P6) plus one probe wording; the fix defines it once and the six reference it.

HC2 status: PASS (ledger non-empty, every live consumer of the predicate classified, sibling pipelines swept). Caveat: the product path (what the live read returns) is still unobserved; that belongs to HC1.

## Run 2 note

Reused from run 1 (/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/contract-ledger.md). `git diff --stat HEAD -- src tests docs` is empty and HEAD is still aa48fb18e, so every row and line number still holds. The run 2 system-architect card re-checked the plugin mirrors and the installer: no `plugins/superclaude` or `.claude` copy of WORKER-CONTRACT.md exists (Glob), and install_core.py:28 and :59 deliver core files to ~/.claude. The last row (tests/pipeline/test_process_stdin.py, tests/swarm) stays unread, as before. HC2 status: PASS.
