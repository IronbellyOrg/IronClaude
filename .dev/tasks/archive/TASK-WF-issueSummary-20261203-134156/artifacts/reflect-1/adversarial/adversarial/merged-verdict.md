<!-- Merged by adversarial protocol. Base: Variant 3 (variant-3-original.md). Incorporated: Variant 1, Variant 2. Plan: refactor-plan.md (Changes 1-8). -->

# Merged verdict (issue 774 plan review)

| # | Grade | Claim | Evidence |
|---|-------|-------|----------|
<!-- Source: Variant 3 finding 2 (base, unchanged); also raised by Variant 1 finding 1; debate 3 of 3 Blocking -->
| C-001 | Blocking (Decision) | Task 1 drops the lineage unit: each L4 restart creates a new Task and worker, so a per-worker count resets every restart and the cap of five is never reached. Fix: "five restarts per worker, counted across its lineage (line 188)". | plan:31,34; WORKER-CONTRACT.md:81,188,196,201; source.md:11,25 |
<!-- Source: Variant 1 finding 2 and Variant 2 finding 2, Change 1 (replaces Variant 3 finding 10, graded Note); debate 2 of 3 Blocking -->
| C-002 | Blocking (Decision) | Task 1 tells the executor to edit line 199, but its acceptance check allows hunks only in the L4 row, the budget bullet and the Never bullet. Line 199 is none of those, so the acceptance check names three places and the task requires a fourth edit. Fix: allow the line 199 hunk. | plan:31,36; WORKER-CONTRACT.md:199; source.md:25 |
<!-- Source: Variant 3 finding 4 (base, grade Medium kept); Change 1 not applicable. Dissent from Variant 1 finding 3 (Blocking, Missing); debate 2 of 3 Medium -->
| C-003 | Medium | Task 1 removes a pinned string at test_worker_contract.py:443-449, Task 1:37 says Task 16 updates it, but Task 16 never says to replace that pin. Dissent: variant 1 graded this Blocking (Missing), because Task 16 requires `make test` to pass while the pin fails. | test_worker_contract.py:443-449; plan:37,174,178 |
<!-- Source: Variant 3 finding 6 (base, grade Medium kept), Change 5. Dissent from Variant 1 finding 4 and Variant 2 finding 1 (Blocking, Missing); debate 2 of 3 Medium -->
| C-004 | Medium | No step fetches or rebases onto origin/integration (source.md:38). Dissent: variants 1 and 2 graded this Blocking (Missing), because a step asked for by source.md:38 is absent. | source.md:38; plan:21 |
<!-- Source: Variant 3 finding 5 (base, unchanged); also Variant 1 finding 5; debate 3 of 3 Medium -->
| C-005 | Medium | Task 16's Depends-on list leaves out Tasks 4, 5, 7, 11, 12, 13, 14 and 15. | plan:164,172,178 |
<!-- Source: Variant 1 finding 6, Change 2 -->
| C-006 | Medium | Task 6 replaces "never run live" with "live, with a minute schedule", but source.md:45 says successful cycles were not checked. Suggested: "a `* * * * *` schedule was read on one host; successful cycles not verified". | plan:85,90; source.md:34,45 |
<!-- Source: Variant 1 finding 7, Change 3 -->
| C-007 | Medium | Task 1 is silent on the cause classes and the same-class rule at :201; the pin at test_worker_contract.py:449 depends on the answer. | plan:31; WORKER-CONTRACT.md:201; test_worker_contract.py:449 |
<!-- Source: Variant 3 finding 1 (base, unchanged); debate 3 of 3 Blocking -->
| C-008 | Blocking (Decision) | Task 2 edits WORKER-CONTRACT.md:463, but a test requires that line to match word for word the line built by `brief.build` from `worker-brief.txt:26`, and `brief.py:121-127` uses that exact string as the key it swaps at level `full-submit`. Changing 463 alone fails `test_fixed_lines_equal_the_contract_template_word_for_word` (so the plan's own checks fail); changing the template breaks the no-executable-change rule and the swap, and fails `test_brief.py:286-303`. Fix: leave 463 unchanged, add the qualifying sentence in prose next to the Full Submit variant at :468-473, and reword the acceptance check at plan:46. | WORKER-CONTRACT.md:463,468-473; tests/issue_pipeline/test_brief.py:28,275,388-408; src/superclaude/cli/issue_pipeline/brief.py:121-127; src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:26; plan:19,124,178 |
<!-- Source: Variant 3 finding 3 (base, unchanged); debate 3 of 3 Blocking, caveat recorded -->
| C-009 | Blocking (Decision) | The Never bullet at :442 sits in the same section as :406 ("a dead agent is not relaunched and a person decides") and :416. Task 1 keeps 406 but rewrites 442 into "forbid relaunching a worker that is not proven dead", which contradicts 406 for claimed-issue agents. Fix: limit the 442 change to the restart ladder (WC-6, L4) and state that claimed-issue agents (406, 416) stay with the person. | WORKER-CONTRACT.md:406,416,442; plan:23,24,31 |
<!-- Source: Variant 2 finding 3, Change 4. Grade Medium by debate 2 of 3; dissent recorded -->
| C-010 | Medium | The Constraints say "Documentation and docstring edits only" and "Edit `src/superclaude/` and the repo docs only", but Tasks 15 and 16 change Python test assertions. Make test-only changes an explicit exception. Dissent: variant 2 graded this Blocking (Decision), because the plan template says a per-task reviewer sees only that task and the Constraints. | plan:19-20,164,174; source.md:37-39 |
<!-- Source: Variant 3 finding 7 (base, unchanged); debate 3 of 3 Medium -->
| C-011 | Medium | The "stops after implementation" message from claim.md:191 also appears in docs/designs/sc-issue-claim-pipeline-flag.md:162; Task 15 narrows only claim.md and Task 8 does not list line 162. | claim.md:191; sc-issue-claim-pipeline-flag.md:162; plan:102,164 |
<!-- Source: Variant 3 finding 8 (base, unchanged) -->
| C-012 | Note | Task 14 quotes "acceptance pending" but lines 759 and 772 say "awaits your acceptance"; line 801 holds the retry-testing wording. | issue-watcher-setup.md:759,772,801; plan:154,158 |
<!-- Source: Variant 3 finding 9 (base, unchanged) -->
| C-013 | Note | The plugin-copy byte-identity test already exists (tests/commands/test_routing_plugin_parity.py:38). | that file:38; plan:174 |
<!-- Source: Variant 1 finding 9, Change 6 -->
| C-014 | Note | Task 12 acceptance "changes only those lines" conflicts with the prose about the issue 772 overlap; Task 11 asks to check lines 105-106 without an acceptance criterion. | plan:130-142 |
<!-- Source: Variant 1 finding 8, Change 6 -->
| C-015 | Note | Task 2 says line 463 claims "the coordinator performs every outward action"; the line actually reads "Outward actions: none; the coordinator performs every push, PR, comment, install and paid run." The Full Submit variant already exists at :468-472. | plan:43,46; WORKER-CONTRACT.md:77,463,468-472 |
<!-- Source: Variant 2 finding 4, Change 6 -->
| C-016 | Note | The coverage matrix omits the end-of-work restart boundary (source.md:45); the plan already covers it in Constraints (plan:25). | source.md:45; plan:25 |

## Shared assumptions

<!-- Source: diff-analysis.md A-001 and debate-transcript.md, Change 7 -->
- A-001 (QUALIFY): The plan's line numbers (baseline 55ee4b49b) are still valid at the commit the executor will edit. True today (HEAD equals baseline), not checked for the executor's checkout; no step fetches origin/integration.
<!-- Source: diff-analysis.md A-002 and debate-transcript.md, Change 7 -->
- A-002 (QUALIFY): "Five restarts per worker" is the owner's exact wording and "per worker" has one meaning. The plan and source say it, the verbatim owner answer was not opened; state the lineage unit so the fix for C-001 holds either way.

## Verdict

<!-- Source: Change 8 (replaces the base verdict paragraph) -->
FAIL. Four Blocking findings (C-001, C-002, C-008, C-009), seven Medium, five Note.

Counts: blocking=4 medium=7 note=5
