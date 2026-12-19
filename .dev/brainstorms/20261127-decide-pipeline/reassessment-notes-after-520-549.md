# Notes: re-assess the Decide spec when GitHub issues 520 and 549 are closed

Written 2026-11-27. Spec: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md`. Dependency assessment this rests on: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md` (its facts were checked on 2026-11-27: the checkbox counts and the PR 861 state were re-read from GitHub by the orchestrator; the rest is the assessor's reading and is marked as such there).

## Why this matters
The owner's direction of 2026-11-27 makes Decide a module of the review engine (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/`). The engine is being unified by issue 520 (Centralized Review Panel) and issue 549 (Review-Panel Merged Efforts, the programme tracker). The assessment judged Decide's dependence on them soft: Decide can start with additive engine edits, but several spec statements about the engine will go stale once the unification lands.

## Baseline on 2026-11-27 (what "not closed" looks like)
| Fact | Value |
|---|---|
| Issue 520 | OPEN, no assignee, 0 of 6 acceptance boxes ticked, no sub-issues |
| Issue 549 | OPEN, no assignee, 0 of 8 boxes ticked, 1 sub-issue (issue 550, open). Boxes 1, 2 and 7 are done in fact but never ticked; box 3, the unification plan, is the real gap and is not written |
| Engine code changed since 2026-11-12 | Only pull request 519 (kernel) plus severity work (581, 582) and data files |
| Lens list | still a closed tuple at `findings_v2.py` line 36 (spec, reflect-pre, reflect-post) |
| Manifest stages | still the fixed 9-name tuple at `manifest.py` lines 39 to 49, pinned by tests |
| Reflect shadow-mode exit gate | failed 2026-11-13 (13 of 20 runs); 15 run folders in this checkout |
| Reflect `--t2-engine panel` | rejected until "Stage 3" (reflect skill line 87) |
| Result contract | now 1.9.0 (the issue text still says 1.8.0) |
| Model dispatch for gateway models | "not defined yet" (`review-tiers.default.json`) |
| Resolver defect D11 (re-admits a used model) | present; ignored for now by owner direction |
| PR 861 (the cleanup findings files) | CLOSED, not merged; the files exist only in commit 05ef7aac0 |

## When to re-assess
1. **Full trigger:** both issues 520 and 549 are CLOSED.
2. **Early triggers (re-check only the matching spec rows):** any pull request that touches `manifest.py`, `findings_v2.py`, `verify_cmd.py`, `panel.py`, `ledger.py` or the review data files; the unification plan appears (549 box 3); the model-id issues from 2026-11-27 (agent calls accepting ccsession ids, and its refactor sub-issue) change the model policy; the engine gets a defined dispatch for gateway models.

## Check that they are really closed (commands to run)
```
gh issue view 520 --repo IronbellyOrg/IronClaude --json state,closedAt,body
gh issue view 549 --repo IronbellyOrg/IronClaude --json state,closedAt,body
gh api repos/IronbellyOrg/IronClaude/issues/549/sub_issues
git fetch origin && git show origin/master:src/superclaude/cli/review/lenses.py
git show origin/master:src/superclaude/cli/review/manifest.py | sed -n 30,60p
uv run python scripts/reflect_shadow_exit.py
```
Closed means: every box ticked with evidence; the unification plan file exists; a new unification worktree exists (`orca-ide worktree list`) and the two old ones are gone; `lenses.py`, `data/lenses/`, `brief.py` and `audits.py` exist; the manifest accepts a profile-declared stage list; the exit script prints PASS with at least 20 runs; reflect line 87 no longer rejects the panel engine; issue 520 has a closing pull request and its body is corrected (1.9.0, no cli-portify).

## What to re-verify in the spec, by section
| Spec section | Re-check |
|---|---|
| 0 glossary (D11, Review engine) | Is D11 fixed or still ignored? Does the engine have a new name for its parts? |
| 11 table "Decide is a module of the review engine" | Each row: manifest stage list (planned as M1-12), lens registry (M1-04), shared citation check (M1-06, M1-21; the plan flags, Decide wants hard fail), per-card repair cap (not planned), dispatch per model (deliberately undefined, owner item O-2). Replace "the module work includes X" by "uses X" where the engine now has it |
| 11 model policy | Still aliases only, or ccsession ids (owner decision 7 and the two model-id issues)? |
| 12 test plan | Do the pinned engine tests (manifest states, lens tuple) still pass with the `decide` lens? Add engine-level tests for any new engine edit |
| 14 risks | Re-rate "The Decide module depends on the unfinished review engine" (now High and High); re-rate the collision and pinned-test risks |
| 15 open items and decisions | Close or restate decisions 6 (sequencing) and 7 (model configuration); drop unverified items that were checked |
| 16 references | Add the unification plan and the final engine file names |

## Procedure
1. Run the checks above and update the baseline table with today's values and the date.
2. Re-run the reuse audit: spawn the `reuse-auditor` agent (read-only, `model: sonnet` in its file) on the 14 components C1 to C14 listed in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/reuse-audit.md`, pointing at the new engine code, and save the result next to the old one.
3. Edit sections 11, 12, 14 and 15 as above and re-run the mechanical checks used on 2026-11-27: no em or en dashes, the word Opus only in "never used" statements, sections 0 to 16 present, every internal reference resolves.
4. Show the owner the changes in chat before any GitHub action.

## If the owner picks the Decide-led first slice (decision 6)
The assessment recommends it: Decide adds the five engine changes as additive edits (a `decide` entry in the lens tuple, a shared quote check with a hard-fail parameter, a profile stage list that keeps the default list and old manifests valid, a Decide-only per-card cap, and its own `models.jsonl`) and files them under issue 549 as a sub-issue or named step so the engine owner sees them. Then, at each engine merge that touches the same files, re-check for collisions and rebase. If the owner picks waiting, Decide is blocked until the unification plan exists, which has no date.

## Related issues to watch
Issue 550 (tasklist experiment designs, sub-issue of 549), 552 (severity programme), 531 (Shadow Run Module), 489 (eval tiers for Tier 2b), 487 (reusable eval framework), and the two model-id issues filed on 2026-11-27 (numbers in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/DONE.txt` once that session finishes).
