- Added the "Updated 2026-12-03" block at the top | review of /tmp/fu/relevance/800.md
- Replaced "plan files are local, not pushed" (three places) with "on origin/integration" | git ls-tree origin/integration lists .dev/brainstorms/20261120-pr686-unify/spec/SPEC.md, DECISIONS.md, debates/*/VERDICT.md, spec/FOLLOW-UPS.md and .dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md; SPEC.md line 762 still holds the quoted 698 text
- Added a "Related issues" line for 771, 786, 792 (no merge decided) | issues 771, 786, 792 all OPEN
- Added a "Current contract text" line citing WORKER-CONTRACT.md lines 93, 178, 413, 420 and sc-closeout.md line 382 (D15) | src/superclaude/core/WORKER-CONTRACT.md:93,178,413,420 and docs/designs/sc-closeout.md:382 on origin/integration; PR 1012
- Added trigger wording (after the result is inspected and admitted, or after the post-merge finish) as an added bullet, original "What to build" kept | WORKER-CONTRACT.md:420
- Added the person's-yes bullet, as an open decision rather than a decided rule | WORKER-CONTRACT.md:420
- Added scope of the check (one Run, own project rows) | WORKER-CONTRACT.md:93; PR 1100 (issue 1094)
- Added the static contract test as the proof beside the original "Done when" | tests/skills/test_worker_contract.py (named by the review)
- Added that closeout never touches the terminal, so the step is the coordinator's | docs/designs/sc-closeout.md:382 (D15)
- Kept the name-clash warning and the worker-stop/worker-abandon ban; added the WORKER-CONTRACT.md line 178 citation next to "655 section 9" | WORKER-CONTRACT.md:178
- Added a re-check of Orca command names with orca help before building | classify/800.md next_action
- Added "Open decisions for the owner" with two questions
not applied: "Replace the local-only plan file references with pushed paths or drop them" | the files are on origin/integration (git ls-tree), so the paths stay and only the "not pushed" claim was corrected
not applied: stale line-number fixes for the 698 quote | SPEC.md line 762 still holds it, no change needed
not applied: verifying that worker-release, worker-retain and --terminal-state reclaimable exist in the installed Orca | not checked (no orca run); the text now says to re-check with orca help
open decisions: fold C19 into #771 or keep it separate (A fold, B separate)
open decisions: does terminal release need the person's yes in chat (A yes, B exempt as terminal accounting)
title: keep
