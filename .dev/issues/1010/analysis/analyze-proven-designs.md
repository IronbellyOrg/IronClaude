# Summary: #1010 proven-designs analysis

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1010
- Type: feature
- Complexity: simple (remaining none-proven evidence and closeout work in one area)
- Effort estimate: 2 hours
- spec-route: design — the inventory-backed none-proven close condition is explicit.

## What the issue asks for

This focused `/sc:analyze` pass follows the installed command's discover, scan, evaluate and recommend flow, with no depth flag. It covers the allowed RP-13 record, RP-3 inventory, RP-4 fold-in route and current shared-panel constraints. The outcome is a research finding, not an implementation: the inventory contains no proven design, so the issue's explicit none-proven close rule applies.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `origin/integration` at `ef96fe409731e7b41fad154bcd8bc71e208511c8` | Refreshed comparison source. `git show` was used rather than trusting the older working tree. |
| `.dev/research/review-panel-unify/rp-13-proven-designs-retest.md` | Allowed new record, absent on integration; file changes expressly N/A for none proven. |
| `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md` on `origin/ironbelly/issue-1000` | Open PR #1064; primary branch evidence. Rows 1-10 independently counted, not merely copied from the total. |
| `.dev/research/review-panel-unify/rp-4-unification-plan.md` on `origin/ironbelly/issue-1001` | Open PR #1067; sections 5.2 and 6.3 define eval constraints, durable inventory, read-only evidence and shared-core route. |
| `src/superclaude/cli/review/panel.py` | Reflect cap is three reviewers; wider historical designs cannot simply be run through reflect. No cap change needed now. |
| RP-4's named core `findings.py`, `findings_v2.py`, `ledger.py` under `src/superclaude/cli/review/` | Conditional fold-in destinations, not a presently authorized patch. A qualifying design would need its actual files listed before edits. |
| Merged RP-1 record and severity-test `RECALL-CORRECTION.md` | Baseline, lost-input accounting and corrected recall interpretation. |
| Parent #992, cards D4/D7/D8 | Settled owner decisions: no tasklist caller, hand-run rig now, headless backlog rule on #487 only. |

## Analysis

### Method and tool availability

Codegraph: index_state=fresh, checked_at=2026-12-02T10:16:21Z; degraded: graph:unlisted

Readiness was checked once: no init/index process was reported; CLI `codegraph status` identified this worktree and reported an up-to-date index; version was 1.6.2. Access is `cli`; no codegraph MCP lookup tools or Augment/auggie tools are exposed in this worker's tool list. Per the analyze command, discovery and scans therefore used the file/search/read floor, with `git show` for remote-ref content. The graph indexes this older working tree, not the requested remote comparison, and Markdown evidence is not graph-indexed. No graph initialization or index mutation was performed.

### Discovery and evidence checks

- GitHub #1010 is OPEN and its Project Status is Research. It has no comments at lookup. No tasklist exists for this issue; the dispatch states that fact, local task-package filename lookup found none, and integration task content had no RP-13/1010 match. This is appropriate stage context, not a defect.
- Refreshed integration contains the RP-1 record but not the RP-3 inventory, RP-4 plan or RP-13 record. GitHub confirms PRs #1064 and #1067 are OPEN and target integration. Their documents were read from their respective remote branches and are not described as merged deliverables.
- Inventory counted experiments: rows 1-6 and 8-10 are **not proven** (9); row 7 Sweep Sheet is **untested** (1); none is **proven** (0). Total: 10. Background B1/B2 are not proven, B3 untested; excluded from the headline count. Even including background there are still zero proven designs.
- Recipe Ledger's exploratory lead did not survive frozen holdout. Wonsol's confirming test did not meet the frozen effect/bound rule. Default adoption is not proof. These are inventory classifications; no raw results or confidence intervals were recomputed here.
- PR #1052's merged correction intersects covered blocking IDs with answer-key blocking IDs. Corrected recall is S 0.058 and Z0 0.025 rather than the archived 0.117/0.075. Found-fraction failure and non-adoption are unchanged. Lost stronger-panel inputs remain lost; archival text is not a rebuilt joint report.
- Parent #992's decision-card comment records dated Owner answers, not agent defaults: D4-a “D4-A Drop it,” D7-a “D7-A,” D8-a “D8-A.” They preserve designs via RP-3/RP-13, select the hand-run rig and permit those live runs, without starting one.
- The owner has lifted the predecessor-closure rule according to the current dispatch. Parent S6 and issue pickup instructions still retain old sequential wording. This lifting was not found in fetched parent comments, so its authority is the current owner instruction supplied in this task, not an invented GitHub comment. No #1009-closed/#1074-merged prerequisite is imposed here.

### Prioritized findings

| Severity | Finding | Effect and minimum response |
|---|---|---|
| Medium | Pickup text still demands predecessor closure and calls resolved facts unknown. | Could wrongly stop a research claim or ask answered D7/D8 again. Use settled parent answers and the supplied lifted-order instruction; preserve branch/merge distinctions. |
| Medium | A branch-only inventory could be mistaken for merged evidence, or a provisional default for proven improvement. | State OPEN PR #1064 and exact 0/9/1 counts, with inventory link and exclusions. Do not adopt a design or run G-Q2 without a qualifying proven member. |
| Low | Generic implementation gate/PR checklist coexists with an explicit close-comment alternative. | Do not invent implementation work for an empty proven class. State what was and was not run; any separately requested fresh gate needs its own integration commit and output. |

No runtime performance issue or new security vulnerability was established by this document-focused pass. No source patch was made or reviewed, and this is not a security audit. Conditional live tests would spend money and require model-provenance checks; the current route spends no live-model budget.

### Recommended remaining route

1. Recheck inventory counts and PR #1064's state at the moment of closeout. Use the merged inventory if available; otherwise identify the branch evidence explicitly. No owner card requires waiting for D7 or D8 on the none-proven route.
2. The owner-authorized owning agent/coordinator posts on **both #1010 and #992**: “RP-13: none proven. RP-3 counted 0 proven, 9 not proven and 1 untested (10 total); three background rows excluded. No fold-in or G-Q2 re-test was run.” Add the inventory link and PR #1064, disclosing OPEN/branch-only status if applicable. Then close #1010 as none proven only through the owner-authorized action. No write on #550.
3. No new tasklist, implementation PR, core edit, historical evidence rewrite or live evaluation is needed for that finding. The current 2-hour/simple estimate covers only this remaining research/closeout area, not permission or merge waiting time.
4. If the inventory changes to include a proven design, stop using this estimate. Record it in RP-4's durable location, list the exact fold-in files, incorporate into the shared core, and re-test with G-Q2. Ask D4 again if it needs a tasklist host. Regrade the 44-defect ledger first; freeze the rule, bar and minimum detectable effect before running; use blind judges against the 16-defect ground truth and exclude unserved/substituted/unknown served models. Do not silently widen reflect's cap.

### Validation and limits

Completed read-only checks: remote refresh, issue/parent cards and project status, open PR states/bases/files, branch inventory and plan, merged baseline and recall correction, current cap/ignore/CI files, task lookup, and screening of the 48 returned recent merged PRs. Individual PR file lists at 100 entries were not assumed exhaustive; targeted evidence reads establish the main result independently. No new deterministic gate, lint, sync, pytest, raw experiment rerun, blind scoring, GitHub post, closure, stage change, commit or push was performed. No missing experiment inputs were reconstructed.

Related input: [accuracy check](../accuracy-check.md). This file is an orchestrator input, not permission to perform the outward actions it describes.
