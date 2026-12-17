persona: refactorer
model_class: opus
model: opus (requested; the reviewer reported claude-gw-tier1a, so the class is not verified)

# Reviewer 3 card (saved from the reviewer's returned text)

| # | Grade | Claim | Evidence |
|---|-------|-------|----------|
| 1 | Blocking (Decision) | Task 2 edits WORKER-CONTRACT.md:463, but a test requires that line to match word for word the line built by `brief.build` from `worker-brief.txt:26`, and `brief.py:121-127` uses that exact string as the key it swaps at level `full-submit`. Changing 463 alone fails `test_fixed_lines_equal_the_contract_template_word_for_word` (so the plan's own checks fail); changing the template breaks the no-executable-change rule and the swap, and fails `test_brief.py:286-303`. Fix: leave 463 unchanged, add the qualifying sentence in prose next to the Full Submit variant at :468-473, and reword the acceptance check at plan:46. | WORKER-CONTRACT.md:463,468-473; tests/issue_pipeline/test_brief.py:28,275,388-408; src/superclaude/cli/issue_pipeline/brief.py:121-127; src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:26; plan:19,124,178 |
| 2 | Blocking (Decision) | Task 1 drops the lineage unit: each L4 restart creates a new Task and worker, so a per-worker count resets every restart and the cap of five is never reached. Fix: "five restarts per worker, counted across its lineage (line 188)". | plan:31,34; WORKER-CONTRACT.md:81,188,196,201; source.md:11,25 |
| 3 | Blocking (Decision) | The Never bullet at :442 sits in the same section as :406 ("a dead agent is not relaunched and a person decides") and :416. Task 1 keeps 406 but rewrites 442 into "forbid relaunching a worker that is not proven dead", which contradicts 406 for claimed-issue agents. Fix: limit the 442 change to the restart ladder (WC-6, L4) and state that claimed-issue agents (406, 416) stay with the person. | WORKER-CONTRACT.md:406,416,442; plan:23,24,31 |
| 4 | Medium | Task 1 removes a pinned string at test_worker_contract.py:443-449, Task 1:37 says Task 16 updates it, but Task 16 never says to replace that pin. | test_worker_contract.py:443-449; plan:37,174,178 |
| 5 | Medium | Task 16's Depends-on list leaves out Tasks 4, 5, 7, 11, 12, 13, 14 and 15. | plan:164,172,178 |
| 6 | Medium | No step fetches or rebases onto origin/integration (source.md:38). | source.md:38; plan:21 |
| 7 | Medium | The "stops after implementation" message from claim.md:191 also appears in docs/designs/sc-issue-claim-pipeline-flag.md:162; Task 15 narrows only claim.md and Task 8 does not list line 162. | claim.md:191; sc-issue-claim-pipeline-flag.md:162; plan:102,164 |
| 8 | Note | Task 14 quotes "acceptance pending" but lines 759 and 772 say "awaits your acceptance"; line 801 holds the retry-testing wording. | issue-watcher-setup.md:759,772,801; plan:154,158 |
| 9 | Note | The plugin-copy byte-identity test already exists (tests/commands/test_routing_plugin_parity.py:38). | that file:38; plan:174 |
| 10 | Note | Task 1's hunk list leaves out line 199. | plan:31,36; WORKER-CONTRACT.md:196-201 |

Sound (checked): Task 3 touches nothing pinned at HOW-WE-WORK.md:371-377; the plugin copy is byte-identical and tested; the Task 15 test and the tests at :2499-2536 do not conflict; Task 7 keeps APPROVER-RULE line 60 (pinned by test_release_docs.py:9-16); no task grants a new outward permission.

Verdict: FAIL with three blocking findings.

reviewer_model_self_report: claude-gw-tier1a (gateway tier name; the brief's "opus" class could not be confirmed)
