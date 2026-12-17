---
source: adversarial/merged-output.md
convergence_score: 0.96
brainstorm_status: PASS
adversarial_status: partial
adversarial_status_reason: "Round 2 convergence was blocked by five HIGH invariants (INV-001 to INV-005); each became a required change in adversarial/adversarial/refactor-plan.md (r3, review PASS) and was re-checked in merge-log.md"
known_gap: "Under card D3-b with D7 b or c, G-Q1 has no host; the filed RP-10 issue adds a not-planned close for that case"
---

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant A (opus:scribe) -->
<!-- Merge date: 2026-12-01 -->

# Requirements spec: one parent issue for the re-usable Review Panel (merged)

<!-- Source: Base (original, modified): authority labels and owner facts updated per Change #1; evidence register rewritten with full paths per Change #18; terms glossed at first use per Change #16 -->
## How to read this spec (audit conventions)

The scribe lens asks one thing of every line: can a reader who was not here see where it came from, who decided it, and how to check it again? So this spec keeps four habits.

1. **Evidence keys.** Every claim cites a source by key and section. Each key maps to a full absolute path. The six Task 1 reports and the issue copies live in one folder, `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/`:
   - `IR549`: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/issue-549-pr-impact.md`
   - `IR520`: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/issue-520-pr-impact.md`
   - `IR487`: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/issue-487-pr-impact.md`
   - `CC549`: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/issue-549-cross-compare.md`
   - `CC520`: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/issue-520-cross-compare.md`
   - `CC487`: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/issue-487-cross-compare.md`
   - `I<N>`: the issue copy under `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task2/src/`, as `issue-<N>.json` (body) or `issue-<N>.txt` (comments). `I921` is `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/issues/review-panel-unify/task2/src/issue-921.txt`.
   - `SEED`: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/seed-brief.md`.
   - `PROBE`: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/adversarial/adversarial/invariant-probe.md` (the invariant probe; INV-001 to INV-005 are its blocking items).

   The Task 1 reports live in a working checkout, not on a branch. A parent issue on GitHub therefore quotes repo paths and PR links, not these paths. File and line numbers such as `panel.py:80-134` are quoted from those reports, which read origin/integration `2eba2d81f` on 2026-12-01. This spec did not re-read source files; the facts it takes from the probe and from the orchestrator's read-only API checks are marked as such.
2. **Authority labels** (from the issue 921 template, `I921` part 1, "Labels and classes"). Only *Owner answer*, *Owner ruling* and *Owner direction* may be called decided. Everything this spec proposes is an *Agent pick* or *Inference*. The owner answers in scope are those of 2026-12-01, given through the coordinator, and they are recorded as the settled rows S1 and S2 in section "Open owner decisions". They also fix three facts used throughout: GitHub writes go only to #549, #520, #487 and new issues; each of #549, #520 and #487 gets a comment that links the replacement; an old issue is closed only if it is fully superseded.
3. **UNVERIFIED** marks anything not found in the sources. Size estimates are INFERRED, not measured.
4. **Terms, defined once here.**
   - **parent** is the new issue this spec proposes. **RP-n** is a new sub-issue in execution order, RP-1 to RP-14. **G-A** is the deterministic baseline gate and **G-contract** the reflect contract check (section "Gates"). **G-Q1** and **G-Q2** are the quality evals. **card Dn** is an owner decision card, D1 to D12. **S1** and **S2** are settled owner answers.
   - **OQ-7** is open question 7 of PR #940: when and how stoprule's ledger converges with `review-ledger/1`. PR #940 gives its owner role to the #549 plan owner (`IR549` section 3).
   - **C520-1** is conflict 1 in `CC520`: stoprule's sealed ledger and report do not map to `review-ledger/1` or `review-panel-resolution/1`.
   - **AC1b** is the part of #520's acceptance criterion 1 that asks for one shared finding model; **AC1a** is the entry-point document part.
   - **wonsol** is the 3-reviewer default panel template (`data/review-default.json` selects it).
   - **Fable / Tier 0** is the model family and tier-file class that #487 scope item 3 forbids in product panels. Today only `reflect-*` templates are checked (`panel.py:80-134`).
   - **L1 to L6** are the six layered done-checks of the issue 921 Standard template: focused test, sync, wider tests, lint, hygiene, review (`I921` lines 229 to 234).


<!-- Source: Base (original, modified): recommendation, reasons and title kept; template row now cites owner answer S1 (Change #1); close rule replaced (Change #4) -->
## Parent shape

**Recommendation (Agent pick, no card): file a NEW parent issue; do not promote #549 or #520 by editing it in place.** It is not a card because no card may block the creation of the parent it lives in (Change #1, X-003).

Rationale, each point checkable:

1. **Audit trail.** #549 and #520 carry dated owner notes and three rounds of review (2026-11-14 to 2026-12-01, `I549`, `I520`). Rewriting either body in place leaves the old text only in GitHub's edit history, where agents do not look. A new parent leaves both as frozen records that the parent links, item by item.
2. **Template.** Both bodies use the `/sc:issue` feature-simple template (`I549`, `I520` body markers). The owner chose the 921 Full template for the parent (owner answer S1). A Full body replaces every heading anyway, so "promote and edit" is a full rewrite under an old number.
3. **Close rules conflict.** #549 closes on a process event (new worktree exists, old ones deleted; `I549` AC8). #520 closes on feature adoption (`I520` comment 2026-11-24, step 5). One issue cannot hold both as one rule (CC549 section 2, K9). A new parent can state one rule and put the process event in its own sub-issue (RP-14).
4. **Cards must be the first comment.** <!-- Source: Variant B section "Parent shape" reason 1, merged per Change #1 (U-010, X-004) --> The 921 Full template says the decision-cards comment is posted as the first comment (`I921` lines 321 to 323; the body links it by heading). #549 and #520 already carry 6 and 5 comment blocks (`IR549` section 1, `IR520` section 1), so neither can satisfy the template in place.

Counter-argument recorded: CC520 section 5.A recommends making #549 the parent, because it already tracks the programme and owned #550. That saves one issue and one re-parenting call. This spec rejects it for reasons 1 to 4.

**Title (proposed):** `Review Panel: one re-usable panel for spec-panel, reflect and workflow (unifies #549 and #520)`

**Template (Owner answer S1, 2026-12-01):** 921 Full for the parent, 921 Standard for every child. Each issue is filed by copying its template to a temporary file, filling every section in the copy, and running `gh issue create --repo IronbellyOrg/IronClaude --title "<title>" --body-file <the copy>`. Keep "Done when" inside the first 20,000 characters of the parent body, because `/sc:closeout` reads only that much (`I921` judge review, section 8, item 2; INFERRED there, script not run).

<!-- Source: Base (original, modified): close rule rewritten per Change #4 (resolves C-028, INV-002, B-2, B-3) -->
### Close rule (proposed, one rule, written into "Done when")

> Close the parent when (a) every new child RP-1 to RP-14 is closed, either completed with its gate output posted or closed as not planned with the owner's answer named; the allowed not-planned closes are RP-8 under D6-b, RP-10 under D3-c, RP-11 under D2-b or D2-c, RP-13 "none proven", and RP-13 as not planned with the re-test not run and carried to #487 when D7 is b or c or D8 is still unanswered (naming the owner's answer or "D8 unanswered on <date>"); under D3-b, if D8 is unanswered, RP-10 closes with the default left at `legacy`, no flip and G-Q1 not run, carried to #487 the same way; (b) RP-12's cross-caller check passes on origin/integration (its workflow leg only under D2-a); (c) every card except D8 is answered, or marked moot by the owner in chat with the reason; (d) #550 is handled as card D10 says; and (e) RP-12's caller document carries rollback notes for the shipped paths. #487 and card D8 are not required. Closing the parent does not claim a default change: under D3-a reflect's default stays `legacy` and no blind-scored result is claimed.

Why (c) is in the rule: a parent that closes with open cards loses the record of what was never decided. That is the failure this programme already shows (CC549 section 5, owner decisions a to f, open since 2026-11-24). D8 is exempt because it is an owner fact about #487, and the rule must not wait on #487.

<!-- Source: Variant C (U-019), merged per Change #11 -->
### Maintainability boundary

The shared kernel owns panel resolution, finding semantics, lifecycle, policy checks and the telemetry format. Callers own their inputs and results. The ground-truth defect set is distinct from a run's finding ledger. Add only the compatibility mappings and checks that present callers need, not a new plugin framework (`IR520` sections 1 to 2; `CC487` section 1, rows 1 to 5).

<!-- Source: Variant B (S-013), merged per Change #17 -->
### Parent body composition

The parent body follows 921 Full.

- `[HUMAN]` block: TL;DR, case table, flow diagram, assumed-versus-true table, decision index, settled table S1 to Sn, checks, glossary.
- `[AGENT]` block: read order, quick reference with goals and non-goals, fact register F1 to Fn with recheck commands, what was tried with timeline and root causes, relevant files A to G, Done when, pick-up note.
- First comment: decision cards D1 to D12 (section "Open owner decisions").

<!-- Source: Variant B (RC1 to RC5, U-009), merged per Change #10; sub-issue and card ids adapted by the Change #3 id map -->
### Root causes (fills section 4 of the 921 Full body)

The shape follows from five causes, each tied to evidence. Editing three bodies would fix symptoms only.

| # | Root cause | Evidence | What the shape does about it |
|---|---|---|---|
| RC1 | Facts in the bodies outran the code, so gates are written against things that no longer exist (contract 1.8.0, `master`, cli-portify, tasklist, `data/review-panel.default.json`). | CC549 section 2 K4 and K5; CC520 section 2 C4 and C5; IR520 sections 2 and 4 | The parent carries a dated fact register (921 Full has one). Old bodies get a pointer comment, not a repair. Each child re-checks its facts at claim time. |
| RC2 | One deliverable (the unification plan, 549 AC3) is owed to two issues and nobody owns it. PR #940 names "the #549 plan owner" for OQ-7, but #549 records no such owner. | CC549 section 1 row 2; IR549 section 5 Q4; CC520 section 1 row 14 | RP-4 is the plan, a decision record, and it names the OQ-7 owner and date. |
| RC3 | Two close rules on one programme: #549 closes on worktrees (process), #520 on adoption (feature). One issue cannot honor both. | CC549 section 2 K9 | The parent has the feature close rule. The worktree work shrinks to RP-14, whose own gate is a checklist. |
| RC4 | Quality gates were assumed to come from #487, which has no code and an unanswered owner gate. A plan that makes #487 a prerequisite stalls everything. | IR487 section 2 (nothing built) and section 5 Q1; CC549 section 4 R2 | Deterministic gates carry the build. Quality evals run on a hand-run rig (card D7) and never block a merge. #487 stays a sibling (card D12). |
| RC5 | Evidence was lost because a worktree was deleted before its inventory existed. | IR549 section 2 AC6 row (#890 says two reports and score folders are in no branch; not verified by search) | Evidence accounting is RP-1, the first child. Nothing is deleted without the owner's typed go. |


<!-- Source: Base (original, modified): table and comments rebuilt for the 14 new children, #550 moved, #549 kept open under card D9, #731 added, write order added per Changes #9 and #19 -->
## Disposition of existing issues

Rule used: an old issue is closed only when it is fully superseded, meaning every item in it is mapped (done with a PR, moved to a named sub-issue, kept elsewhere, or dropped with a reason). The mapping is posted on the old issue before it closes, so the old issue is a complete pointer, not a dead end (SEED, success criterion 4; owner fact of 2026-12-01). Writes go only to #549, #520, #487 and new issues.

| Issue | Disposition | Reason (evidence) |
|---|---|---|
| #549 "Review-Panel Merged Efforts" | **Not fully superseded while its owner-set AC8 is pending.** Comment with the item map; #550 removed from its sub-issue list; stays open (card D9). An agent closes it only under D9-a, or when RP-14 closes under D9-b. | Tracker role moves to the parent. AC1, AC2 and AC7-link are done (IR549 section 2). AC3 moves to RP-4. AC4 research half (accounting of the 13 commits) moves to RP-1 and its final check to RP-14. AC5, AC6 and AC8 move to RP-14. P2 gates move to RP-1. AC7 inventory half moves to RP-3, fold-in and re-test to RP-13. The reflect thin module moves to RP-10. P1 pin, `master` target, 1.8.0 and 36-test wording are dropped (section "Dropped as stale"). AC5, AC6 and AC8 are owner-set, so an agent dropping them would make "fully superseded" false (PROBE INV-004). |
| #520 "Centralized Review Panel" | **Fully superseded: comment with the item map, then close as not planned, as the last write.** | Every AC maps: AC1a to RP-2, AC1b to RP-5, AC2 residue to RP-6, AC3 to RP-10, AC4 to RP-11 (per card D2), AC5 caller checks to RP-12, AC6 to RP-2 (IR520 section 2; CC520 section 5.D). AC2 escalation and four AC5 behaviours are done (IR520 section 2). Its close rule came from a backlog review, not from the owner, and moves to the parent. |
| #487 "Re-useable Spec-Task Eval Framework" | **Kept open as a sibling, linked from the parent** (card D12). Comment names what moved and what stays. | Different product (an experiment rig, `superclaude lab`), XL, no code, and its own unanswered owner gate on the headless-Claude backlog rule (IR487 sections 1 and 5; `I487` comments 2026-11-17 and 2026-11-24). Making it a child would hold the parent open on that gate (CC549 section 4, R2). Moved into the parent: the Fable/Tier 0 check (RP-8) and the shared telemetry format (RP-9). Staying in #487: scope 1, 2, the Opus part of 3, the dollar part of 4 beyond the shared fields, 5 to 9, preflight, acceptance 1 to 3, open questions; the headless-Claude question is card D8 on the parent. |
| #550 "Record, fold in and re-test proven tasklist experiment designs" | **Moved under the parent (owner answer S2). Linked, never claimed, commented, edited or closed by an agent.** Its fate is card D10. | Claim and closeout both write comments on it (PROBE INV-001), and the owner allows only the move. Its inventory is a plan input (`I520` comment 2026-11-24, step 2) and is cheap and urgent (evidence loss, #890; IR549 section 2 AC6). The work is done by RP-3 (inventory) and RP-13 (record, fold in, re-test). Results are posted on RP-3, RP-13 and the parent, never on #550. |
| #890 (wonsol evidence defects) | **Linked from the parent only.** No comment, no dependency edge. | Reports a counting defect, a report that cannot be rebuilt and lost files (IR549 section 4, item 20). Body read by IR549 only; claims UNVERIFIED by search. |
| #877 (spec-panel variants) | **Linked from the parent only.** Mentioned in RP-7's body only; no comment, no dependency edge. | Its findings and owner outcomes of 2026-11-29 landed in PR #940 (IR549 section 3). Its current state was not read (UNVERIFIED). |
| #489 (eval-framework tiers) | **Linked from the parent only.** Its harness half stays with #487. | Product side done (tier2b, live7 in code); only the ab5 harness half is open (CC487 section 3, row 4). |
| #733, #734, #878 | **Linked from the parent only.** RP-7 mentions #733 and #734 in its body only. | Wait on stoprule's computed verdict (PR #940 body, per CC549 section 3, item 1). They are not part of the panel. |
| #731, #531, #552 | **Linked from the parent only.** | #552 is the severity programme carried by #581 and #582; #531 not read (UNVERIFIED overlap with #487, CC487 section 1 row 9). #731 is added to the linked list per #549's 2026-12-01 suggested related-list edit. |

**Comments to post** (drafts; posting needs the owner's typed go; plain text, links filled in when the parent number exists). Each comment on #549, #520 and #487 links the replacement.

- **On #549:** "Replaced in part by #PARENT, which supersedes this tracker with ordered sub-issues RP-1 to RP-14 and gates. #550 now sits under #PARENT. Mapping of every item: AC1 done (PR #581); AC2 done, status partial (PR #581); AC3 (the unification plan) moves to RP-4; AC4 tasklist half done (PR #873), research half (accounting of the 13 `ironbelly/shadow-runs` commits) moves to RP-1 and its final check to RP-14; AC5, AC6 and AC8 move to RP-14 and remain the owner's rules; AC7 link done, inventory moves to RP-3, fold-in and re-test move to RP-13; P2 gates rewritten as G-A in RP-1 (contract 1.9.0, 38 verdict tests); reflect thin module moves to RP-10. Dropped as stale: 1.8.0 byte-identical wording, 36-test count, merge to `master`, tasklist thin module, the run-2 pin. Full table: #PARENT body, section 'Relevant files and links' E. This issue stays open until RP-14 closes (card D9 on #PARENT)."
- **On #520:** "Superseded by #PARENT. AC1a and AC6 move to RP-2, AC1b (one finding model) to RP-5 after card D1, AC2 residue to RP-6, AC3 to RP-10, AC4 to RP-11 under card D2 (if the owner answers D2-b or D2-c, AC4 is recorded on the parent as not covered, with the owner's words), AC5 caller checks and the 'same model' check to RP-12. Done and not redone: AC2 third-review escalation (`commands/spec-panel.md:261`, tests in `tests/review/test_review_ledger.py`), the four AC5 behaviours, AC4's `reflect_*` recording. Dropped: cli-portify (PR #629), `data/review-panel.default.json` (now `review-default.json`, PR #623), contract 1.8.0 (now 1.9.0). The orchestrator-mode alignment asked for on 2026-11-13 moves to RP-4 as a named plan section. The feature close rule moves to the parent. Closing as not planned (superseded)."
- **On #487:** "Linked from #PARENT as a sibling track, not a sub-issue (card D12). Moved into #PARENT: the one Fable/Tier 0 check for all panel templates (RP-8, if the owner answers card D6 that way), and the shared telemetry record `review-telemetry/1` with served-model identity per call, token lane and the reconciliation check (RP-9, scope per card D12); `lab` extends that record. Staying here: scope 1, 2, the Opus ceiling and `opus_roles_allowed` (scope 3), dollar fields beyond the shared ones (scope 4), scope 5 to 9, preflight, acceptance 1 to 3 and the open questions. The headless-Claude question is card D8 on #PARENT; #PARENT does not wait on it. Suggested edit 6 of the 2026-12-01 impact comment (the 'Blocks' line for `src/superclaude/core/HOW-WE-WORK.md:266`) is noted here. Spec Part E premises are stale (`cli/sprint/` removed by PR #632, the companion script by PR #656), and the spec file lives on a branch; see the 2026-12-01 impact comment."
- **On #550:** none. The owner moves it and allows no edit or comment on it (owner answer S2).

### Write order (owner answer S1 and S2; PROBE INV-004)

1. Search for an existing parent by title before creating one.
2. Create the parent.
3. Post the decision-cards comment first, so it is the first comment.
4. Create RP-1 to RP-14 in order, each after a search by title. Link each as a sub-issue of the parent and add its blocked-by edge on the child before it (RP-2 to RP-14; edges only between new issues).
5. Move #550: remove it from #549's sub-issue list and add it to the parent's. Nothing is written on #550 itself.
6. Edit the parent body to fill in the child numbers.
7. Post the comments on #549, #520 and #487 and read each back.
8. Close #520 last.

Checks on every write: check every body with `wc -m` (at most 65,536 characters) and keep "Done when" inside the first 20,000 characters of the parent. `gh issue create --body-file` sets no Type, Complexity or mode label; none is added (task constraint). If the sub-issue API fails, fall back to a task list of links in the parent body and report it.

API facts (orchestrator, GitHub REST docs and read-only calls, 2026-12-01): sub-issue add is `POST /repos/IronbellyOrg/IronClaude/issues/{parent}/sub_issues` with `sub_issue_id` set to the numeric issue id (not the issue number); sub-issue remove is `DELETE /repos/IronbellyOrg/IronClaude/issues/{parent}/sub_issue`; blocked-by add is `POST /repos/IronbellyOrg/IronClaude/issues/{n}/dependencies/blocked_by` with `issue_id`, written on the blocked issue. #550 has id 6392138041 and its parent today is #549. Fact refresh: PR #969 was MERGED 2026-12-01T06:44Z; PRs #953 and #951 were OPEN. On filing day the orchestrator records the `origin/integration` commit it read and re-reads every fact it quotes.


<!-- Source: Base (original, modified): table rebuilt to 14 new children in the merged order per Change #2 (Variant A RP-1 to RP-12, Variant B S1 to S11, Variant C S07, PROBE INV-001); ids follow the Change #3 map -->
## Sub-issues in execution order

**Order rationale (one line per principle).** Facts and evidence first, because every later step cites them (RP-1 to RP-3); the baseline gate suite and evidence accounting before any plan, so each later PR is checked against one recorded baseline and the accounting exists before reflect work (RP-1); the caller map early (RP-2); the plan before code, because #520's own reviews put the per-caller split after the plan (`I520` comments 2026-11-17 step 2, 2026-11-24 step 2; RP-4); the finding model before any port, because #940's 11 contracts and stoprule's promotion read the ledger shape (CC549 section 3, item 1; RP-5 before RP-6 and RP-7); the telemetry format in the shared kernel before the reflect engine (RP-9); callers in the order spec-panel (RP-6), reflect (RP-10), workflow (RP-11), because workflow reaches the panel only through reflect (`sc-workflow-protocol/SKILL.md:91`, IR520 section 2); quality re-tests and process closeout last (RP-13, RP-14). Decision-only steps are NOT sub-issues: they are cards on the parent, so every decision lives in one place with its options and the owner's words (921 Full design). A sub-issue that needs a card lists it under "Depends on" and may not start until the card is answered, except where its row says it can close without the card (RP-13).

All sub-issues use the 921 Standard template (owner answer S1) and also carry its layered checks L1 to L6. Base branch is `integration` (PR #824; CC549 K5). Each child is one PR through `/sc:pr-submit --monitor 3`. The chain is strict: each child RP-n (n at least 2) is blocked by RP-(n-1), by a GitHub blocked-by link between new issues. Sizes are INFERRED (S under a day of agent work, M one to two days, L more); RP-9 has no source estimate.

| # | ID and title | Scope: what it does (old items absorbed) | Depends on | Base | Size | Ends with a gate |
|---|---|---|---|---|---|---|
| 1 | **RP-1** Baseline gate suite and evidence accounting | Define G-A (section "Gates"). Add a test that runs the reflect `panel_lint` contract check (`src/superclaude/cli/reflect/panel_lint.py:187-190`, `CONTRACT_VERSIONS = ("1.8.0", "1.9.0")`) over the recorded 1.8.0 fixtures and one 1.9.0 contract. Record the first G-A run at its integration commit. Account for each of the 13 `ironbelly/shadow-runs` commits not in integration and for the files #890 reports lost. Coordinate with open PR #953 (test-owned reflect fixtures). (Absorbs 549 P2, AC4 research half (accounting), 549 2026-11-24 step 3) | nothing | `integration` | M | **G-A first run recorded**, contract test added, 13 commits each with a fate, no deletion |
| 2 | **RP-2** Caller map, entry-point document and "ledger" glossary (docs only) | One entry-point document against `src/superclaude/cli/review/` naming each live call path: spec-panel via `rules/prompts/document_review_loop_prompts.md:68-70`; reflect shadow via `sc-reflect-protocol/SKILL.md:338-349`; workflow via reflect `sc-workflow-protocol/SKILL.md:91`; cli-eval indirectly via spec-panel (`sc-cli-eval-protocol/SKILL.md:85`). State cli-portify removed (#629) and tasklist retired (#632, #633). A glossary that separates the four "ledger" meanings (CC487 section 1, row 4). Note `lint_cmd` and `estimate_cmd` are named in `cli/review/__init__.py` but absent (IR520 section 5, Q6). (Absorbs 520 AC1a, AC6 with cli-eval indirect and cli-portify removed, the Components lists of 549 and 520) | RP-1 | `integration` | S | Document names every live call path with file and line; G-A |
| 3 | **RP-3** Tasklist experiment inventory (a NEW issue doing #550's inventory; #550 is linked, never claimed) | One row per experiment after `6c0984326`, class proven / not proven / untested, with evidence path. Record Recipe Ledger and Sweep Sheet as not adopted (PR #873) and #890's caveats. Posted on RP-3 and summarized on the parent only. (Absorbs 549 P1, P5, AC7 inventory half, 550 ACs 1, 2 and 6; not 550 AC3, which needs the plan) | RP-2 | `integration` | M | `test -e` over every evidence path, or "lost" marked; class counts posted |
| 4 | **RP-4** Unification plan, a decision record | Card answers quoted with date and words; one decision per contract of the #940 port list (11; `findings.md:516-546`); OQ-7 owner and date; engine cutover order (legacy, shadow, panel; `SKILL.md:309-328`); the gate split (deterministic against quality); orchestrator-mode alignment record (`I520` 2026-11-13); branch rule (card D11); the fates of the 13 commits from RP-1; the durable place for the experiment inventory and the proven-design evidence, and the incorporation route for each proven design (550 ACs 3 and 4; 549 comment 2026-11-24, Dependencies); the stoprule report fixture RP-5 uses. (Absorbs 549 AC3, P2, P4; 520 comment steps 2 and 3; 550 AC3, naming the place) | RP-3; cards D1, D4, D5 | `integration` | M | **Gate P (plan review)**: see Gates |
| 5 | **RP-5** One shared finding model in code | Implement card D1: for the Agent pick, `findings-v1` plus `review-ledger/1` stay the shared model, `findings-v2` stays the reflect extension built on v1, and `ledger.py` gains a digest field so stoprule's report maps to `review-ledger/1` (end condition of C520-1 and OQ-7; `findings.md:103, 119-121, 554`). One shared grading statement carries consequence grading and `review fixcheck` (PR #582). Must not touch `cli/reflect/`. Stop rule: if the round-trip test cannot pass, card D1 is asked again; no agent rewords 520 AC1b. (Absorbs 520 AC1b) | RP-4; card D1 | `integration` | M | **Round-trip and refusal tests, reflect diff empty, G-contract, G-A** |
| 6 | **RP-6** Spec-panel prose folds and end-to-end loop test | Fold diffgate into spec-panel prose; held-count disclosure; fix map per hunk (`findings.md:533-534`). One test drives review 1, revision, review 2, escalation at review 3, and no review 4. (Absorbs 520 AC2 residue) | RP-5 | `integration` | M | **End-to-end loop test, G-A** |
| 7 | **RP-7** Commit stoprule into the repo | Port the command, skill, `stoprule.py` and the `finding-grader` agent from installed-only copies to `src/superclaude/` through the 11-contract port list (`findings.md:516-546`). Mentions #733, #734 and #877 in its body only; no dependency edge or comment on them. (Absorbs the #940 "stoprule keep-and-commit" outcome) | RP-6; card D1 | `integration` | L | **Same sealed ledger gives the same verdict, review cap 3, justified `src/superclaude` grep hits, G-A** |
| 8 | **RP-8** One Fable/Tier 0 check for every panel template | Move the check out of `reflect-*` only (`panel.py:80-134`, `:249-254`; docstring "Generic panels are not checked", `panel.py:87`). Decide the tier file's `claude-fable-5-1` entries (`review-tiers.default.json:17,23,38`). Update `tests/review/fixtures/panel-golden-packaged-tiers.json` in the same PR. The Opus ceiling stays in #487. Under card D6-b this child closes as not planned. (Absorbs 487 scope 3 (Fable half) and acceptance 4 for product panels) | RP-7; card D6 | `integration` | S | **Every packaged template on both environments can never resolve to Fable; tests fail on old code; golden hashes updated; G-A** |
| 9 | **RP-9** Shared telemetry record | `src/superclaude/cli/review/telemetry.py` (`review-telemetry/1`) stays the one format. Add served-model identity per call, token lane and the reconciliation check; dollar fields optional. #487's `lab` extends this record. Scope follows card D12. (Absorbs 487 scope 4, shared part) | RP-8; card D12 | `integration` | not sized | **Validation tests for the new fields; old records still validate; G-A** |
| 10 | **RP-10** Reflect `panel` engine, opt-in | `--t2-engine panel` exists; `cli/reflect/` reaches `cli/review/` (Python import, or the reason RP-4 records). `legacy` stays default under D3-a. Under D3-b the default flips in RP-10 only after G-Q1 passes, and RP-10 hosts G-Q1. Contract 1.9.0 unchanged. Under D3-c this child closes as not planned. Write the requested and effective engine as today (`SKILL.md:453-454`). (Absorbs 520 AC3, 549 reflect thin module) | RP-9; card D3 | `integration` | L | **`panel_lint` clean on panel runs, `legacy` never calls the panel, verdict tests unchanged, G-contract, G-A; G-Q1 only under D3-b** |
| 11 | **RP-11** Workflow reach | Under D2-a, Wave 4 passes the engine to reflect so a standard or deep workflow run reaches the panel through reflect, still advisory, Wave 4R untouched (#903, `SKILL.md:95`), quick depth as merged in PR #969. Under D2-b or D2-c this child closes as not planned with the owner's answer named. (Absorbs 520 AC4) | RP-10; card D2 | `integration` | S | **`tests/commands/test_workflow_command.py`, G-A** |
| 12 | **RP-12** Cross-caller integration check and final caller document | One test shows spec-panel and reflect (`panel` engine) resolve the same panel template and parse one finding model. The workflow leg is required only under D2-a; under D2-b or D2-c the test asserts workflow's documented path (reflect default engine, no panel) and 520 AC4 is recorded on the parent as "not covered, owner answer D2 (date, words)". RP-2's document is updated to the shipped paths with rollback notes. (Absorbs 520 AC5 caller checks, 520 AC1 "same model") | RP-11; card D2 (workflow leg only) | `integration` | M | **Cross-caller test, G-A** (parent close condition b) |
| 13 | **RP-13** Fold in and re-test proven designs | Depends on cards D7 (host) and D8 (headless rule) only when RP-3 finds a proven design. If RP-3 finds none proven, this child closes "none proven" with the inventory link, without waiting for either card. If D7 is b or c, or D8 is unanswered when it is claimed, it closes as not planned (re-test not run), naming the owner's answer or "D8 unanswered on <date>", and the re-test is carried to #487. Otherwise, for each RP-3 design classed proven: record it in the durable place RP-4 named, fold it in by RP-4's route, and re-test against the same 16-defect ground truth (G-Q2). Results go on RP-13 and the parent, never on #550. (Absorbs 550 ACs 3 (recording), 4 and 5) | RP-12; cards D7 and D8 only if a design is proven | `integration` | M to L | **G-Q2, or "none proven"** |
| 14 | **RP-14** Closeout of #549's transition items | Record evidence for #549 AC4 (final check), AC5, AC6 and AC8 under card D11. The owner's D11 answer, with date and words, is recorded as the owner replacing AC5 and AC8 where it says so. No worktree or branch is deleted without the owner's typed go. When RP-14 closes, #549 is closed per card D9. (Absorbs 549 AC4, AC5, AC6, AC8) | RP-13; card D11 | `integration` | S | **Gate C (closeout checklist)** |
| none | **#550 (existing)** | Moved under the parent, linked, never claimed, commented, edited or closed by an agent. Its work is done by RP-3 and RP-13. Its fate is card D10. | not in the chain | not applicable | not applicable | none |

Not a sub-issue, on purpose: PR review as a future caller (549 Feature Summary). It has no code and no owner (IR549 section 2); the parent lists it under "Out of scope".


<!-- Source: Base (original, modified): two kinds of gate kept; G-A rewritten to start with `make sync-dev` and G-contract added (Change #5); per-child table extended to 14 children (Change #6); quality-eval hygiene appended (Change #7) -->
## Gates

Two kinds, kept apart on purpose. **Deterministic gates** give the same answer on every run and decide whether a PR may merge. **Quality evals** are measured, blind-scored runs on live models; they decide only whether a default changes or a design is adopted, never whether code merges. Reason: #487, the only planned host for quality evals, has no code and an unanswered owner gate (IR487 sections 1 and 5), and a deterministic gate that waited for it would stall the programme (CC549 section 3, item 8; R2). No test listed here was run by the Task 1 reports (IR520 section 6), so "passes today" is UNVERIFIED until RP-1 records it.

### Deterministic gates

<!-- Source: Base (original, modified): G-A block replaced; `make sync-dev` first per Change #5 (Variant B G-base; PROBE INV-003) -->
**G-A, baseline gate (defined and first recorded by RP-1; every later code child re-runs it):**

```bash
make sync-dev
make verify-sync
make lint
uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q
grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py
```

Passes when: `make sync-dev` and `make verify-sync` report no drift; `make lint` is clean; the pytest run has zero failures and zero errors; the `grep -c` line prints at least 38 (38 test functions on 2026-12-01, IR549 section 2; the old "36" is dropped); plus RP-1's contract test once it exists (`panel_lint` accepts the recorded 1.8.0 fixtures and one 1.9.0 contract; `panel_lint.py:187-190`, `CONTRACT_VERSIONS = ("1.8.0", "1.9.0")`). `make sync-dev` comes first because `.claude/*` is gitignored (`.gitignore:127`) and CI runs `make sync-dev` before `make verify-sync` (`.github/workflows/test.yml:127,131`); the probe ran `make verify-sync` alone in a clean worktree and got exit 2 with 184 MISSING lines (PROBE INV-003). If RP-1 finds failures on clean integration, it records the failing test ids and tells the owner; later gates pass on "no new failures against RP-1's record" until the owner decides.

<!-- Source: Variant B (G-contract, S-006), merged per Change #5 -->
**G-contract (checked in RP-5 and RP-10):** `git diff origin/integration -- src/superclaude/cli/reflect/contract.py` shows no change to stable fields (contract 1.9.0, held; IR549 section 2). In RP-5 the wider reflect diff must be empty: `git diff origin/integration -- src/superclaude/cli/reflect src/superclaude/skills/sc-reflect-protocol` prints nothing. The historical 36-case matrix is not rerun without its fixture set (`I549` comment 2026-11-24, step 3).

<!-- Source: Base (original) -->
Named test files inside G-A, so a reader can see what it protects (all cited by IR520 section 2): `tests/review/test_review_panel.py:294` (byte-identical resolution), `test_review_ledger.py:153, :277, :345, :476` (revision, rounds 1 to 3, no-valid-block refusal, escalation), `test_review_telemetry.py:111`, `test_review_fixcheck.py`, `test_review_panel_exclusion.py`, `test_review_panel_reflect_profile.py`, `test_review_default_template.py`; `tests/cli/reflect/test_shadow_skill_contract.py`, `test_shadow_exit_script.py`, `test_verdict_replay_script.py`; `tests/skills/test_spec_panel_review_loop.py:117` (review cap).

<!-- Source: Base (original, modified): table extended from 11 to 14 children with Variant B gates G2, G4, G5, G6 per Change #6 -->
**Per sub-issue gates (each is G-A plus the item named):**

| Sub-issue | Extra deterministic check | Passes when |
|---|---|---|
| RP-1 | G-A first run; the contract test; the 13-commit accounting | G-A output (counts and the integration commit hash) posted on RP-1 and copied into the parent fact register; contract test added; each of the 13 commits has a fate (landed under another hash, needs a PR, or drop with the owner's typed go); each file #890 reports lost is marked found or lost; no deletion |
| RP-2 | Document review plus G-A | The document names every live call path with file and line |
| RP-3 | `test -e` loop over every evidence path in the inventory | No blank row; every path exists or is marked "lost"; class counts posted |
| RP-4 | **Gate P, plan review:** `/sc:spec-panel` review of the plan file (agent-run review, not a test) and a checklist in the plan's own "Done when" | Review verdict PASS; the plan names a decision for each of the 11 port-list contracts, the engine cutover order, both gate kinds, the OQ-7 owner and date, the 13-commit fates from RP-1, the durable place for the experiment inventory and the incorporation route, and the stoprule report fixture RP-5 uses; it quotes each card answer it relies on with date and words. A missing card answer stops RP-4 (no default is written in its place) |
| RP-5 | New tests in `tests/review/` for the mapping chosen by card D1; reflect diff; G-contract | A recorded stoprule report (named by RP-4; source UNVERIFIED today, look under `.dev/research/spec-panel-variants-877/`) round-trips into `review-ledger/1` with the digest field; a report that cannot map is refused with a named error (paired negative test); reflect diff empty; G-contract |
| RP-6 | New end-to-end loop test through the CLI helpers | First review, revision, re-review and escalation at review 3 run in one test; no fourth review starts |
| RP-7 | Ported stoprule tests (existence UNVERIFIED); `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` | The same sealed ledger gives the same computed verdict; review cap equals spec-panel's 3; every grep hit is justified under the repo's rule on hardcoded `src/superclaude` paths in installed primitives |
| RP-8 | New tests in `tests/review/` plus the golden fixture | Every packaged template (`classic`, `live7`, `wonsol`, the six `reflect-*`) on both environments (`anthropic-only` and `gateway`) can never resolve to Fable; the tests fail on old code and pass on new; `tests/review/fixtures/panel-golden-packaged-tiers.json` hashes updated in the same PR if the tier file changed (PR #941 did this for three) |
| RP-9 | Record validation tests for the new fields | New fields validate; old records still validate |
| RP-10 | `panel_lint` over panel-engine runs; G-contract; G-Q1 only under D3-b | Panel-engine runs lint clean against 1.9.0; with `--t2-engine legacy` the panel code is never called (as `SKILL.md:309-328` states today); verdict tests unchanged; G-contract |
| RP-11 | `tests/commands/test_workflow_command.py` | `reflect_status` and `reflect_report_path` still recorded; Wave 4 never edits the plan; the engine flag passed matches card D2 |
| RP-12 | New cross-caller test (conditional leg as in the RP-12 row) | Spec-panel and reflect (`panel` engine) resolve the same template and parse one finding model in one test; the workflow leg only under D2-a; the document carries rollback notes |
| RP-13 | G-Q2, or "none proven" | Each proven design keeps its recorded effect under the pre-registered rule, or the child closes "none proven" or as not planned as its row says |
| RP-14 | **Gate C, closeout checklist** | 13-commit fates (`git log origin/integration..origin/ironbelly/shadow-runs` is empty, or each listed commit has a written reason); `orca worktree list` output posted; card D11 answer quoted |

### Quality evals (never block a merge)

<!-- Source: Base (original, modified): G-Q1 now runs only inside RP-10 under D3-b (Change #3 map, Change #7) -->
- **G-Q1, reflect engine comparison** (runs inside RP-10 only under D3-b): legacy against panel on the same inputs, baselines run concurrently (stored baselines drift: "the same design cost 0.53x tokens when re-run", `I487` body, Why), blind ledger scoring, a decision rule written before the runs. Any run whose served model is unserved, substituted or unknown is INVALID and excluded (PR #941 note in `review-tiers.default.json`; `model-aliases.md:144`, IR487 section 3). Passes when the pre-registered rule says the panel is not worse. The 15 shadow runs of #581 do not count: they were not blind-scored (`I520` comment 2026-11-17).
- **G-Q2, #550 designs re-test** (RP-13): each proven design re-run inside the unified panel against the same 16-defect ground truth with blind judges (`I550` Proposed Solution 4). Passes when the design keeps its recorded effect under the pre-registered rule; a miss is posted on RP-13 and the parent, never on #550, and the design is not adopted.
- **Human override record.** If the owner keeps a design that missed its bar (as with `wonsol`, PR #886), the override is written into the parent's settled table as an *Owner ruling*, never as a gate pass (CC487 section 5; IR487 section 5, Q5).
- **Host:** card D7. Agent pick: the existing hand-run rig (`.dev/eval-workspaces/tasklist-review-panel/`, `.dev/research/346-review-loop-experiments/`), with #487 as a later upgrade (CC487 section 3, row 3).

<!-- Source: Variant B (Q1, U-015) and Variant A (G-Q1, G-Q2), merged per Change #7 -->
**Hygiene before any G-Q run:**

1. Card D8 is answered. Without it no G-Q run starts (RP-13 and RP-10 then close as the close rule says).
2. The 44-defect ledger is re-graded under the post-#582 consequence rule first (it counted 20 blocking under the older rule; CC549 section 4, R11).
3. The bar and the minimum detectable effect are fixed in the issue before any run. A result under the minimum detectable effect is reported as "inconclusive", not as "no difference" (`I487` Why: "n=6 runs could not separate any design from the baseline").
4. A run is INVALID on an unserved, substituted or unknown served model. This check needs RP-9's served-model field per call.


<!-- Source: Base (original, modified): #550 row corrected to "moved under the parent" and PR #969 row added per Change #13 -->
## Already done (do not redo)

Each row is linked, not redone. A sub-issue that touches one of these cites the row and re-checks only what it relies on.

| Item | PR | Evidence |
|---|---|---|
| Shared kernel `src/superclaude/cli/review/` (panel, findings, ledger, telemetry; 20 modules) | https://github.com/IronbellyOrg/IronClaude/pull/490, https://github.com/IronbellyOrg/IronClaude/pull/498 | `panel.py`, `telemetry.py`, `ledger.py` first added in `9163bd1c7` (#498) (IR487 section 3b); group registered `cli/main.py:590` (IR520 section 2) |
| Reflect Stage 0 to 2: measurement, dormant kernel, shadow engine; `legacy` stays default | https://github.com/IronbellyOrg/IronClaude/pull/519 | `manifest.py` added in `d2d8a2d16`; `SKILL.md:87` (IR520 section 2) |
| Shared document-review prompts and hard gate for spec-panel | https://github.com/IronbellyOrg/IronClaude/pull/484 | `I520` comment 2026-11-24, Related PRs |
| Consequence-based grading and `review fixcheck` | https://github.com/IronbellyOrg/IronClaude/pull/582 | `fixcheck.py` added in `64e8eacf2` (IR487 section 3b) |
| `wonsol` as default panel (provisional); evidence kept; owner kept it after the confirm test missed its bar | https://github.com/IronbellyOrg/IronClaude/pull/623, https://github.com/IronbellyOrg/IronClaude/pull/886 | `data/review-default.json` selects `wonsol` (IR520 section 2); #886 body (IR549 section 3) |
| Run-2 research report and run-1/run-2 merge (status `partial`: 14 open points, 7 HIGH invariants) (549 AC1, AC2) | https://github.com/IronbellyOrg/IronClaude/pull/581 | `RESEARCH-REPORT-review-panel-unification-run2.md`, `MERGED-review-panel-unification.md` lines 1 to 40 (IR549 section 2) |
| Tasklist branch fully in integration; Recipe Ledger not adopted, Sweep Sheet stopped (549 AC4 tasklist half; P1 commits reachable) | https://github.com/IronbellyOrg/IronClaude/pull/873 | tip `f255fd221` in integration (IR549 section 2) |
| Spec-panel variant outcomes: stoprule keep-and-commit, diffgate fold, ledger, ponytail, armb retire; port list and OQ-7 handed to the plan | https://github.com/IronbellyOrg/IronClaude/pull/940 | `.dev/research/spec-panel-variants-877/findings.md:516-560` (IR549 section 3) |
| Workflow Wave 4R repairs on a copy; Wave 4 records `reflect_*` and stays advisory (520 AC4 recording half) | https://github.com/IronbellyOrg/IronClaude/pull/903 | `sc-workflow-protocol/SKILL.md:91, :95` (IR520 section 2) |
| Workflow passes `--depth quick` to reflect at quick depth (merged 2026-12-01) | https://github.com/IronbellyOrg/IronClaude/pull/969 | State from the orchestrator's read-only call on 2026-12-01 (MERGED 2026-12-01T06:44Z); IR520 section 3 had it open |
| Reflect contract kept at 1.9.0; dead attribute removed; verdict tests 37 to 38 | https://github.com/IronbellyOrg/IronClaude/pull/889 | IR549 section 3 |
| Base branch is `integration` everywhere | https://github.com/IronbellyOrg/IronClaude/pull/824 | `cli/reflect/config.py` default (IR549 section 3) |
| Tier models current (glm-5.4, qwen4-max; tiers file 1.3.0); named models are not pins | https://github.com/IronbellyOrg/IronClaude/pull/947, https://github.com/IronbellyOrg/IronClaude/pull/941 | `review-tiers.default.json` (IR549 section 3) |
| Served-model proof rule for gateway models (INVALID on substitution) | https://github.com/IronbellyOrg/IronClaude/pull/935, https://github.com/IronbellyOrg/IronClaude/pull/960, https://github.com/IronbellyOrg/IronClaude/pull/964 | `model-aliases.md:66, :144, :156` (IR487 section 3) |
| cli-portify removed (drops a 520 caller) | https://github.com/IronbellyOrg/IronClaude/pull/629 | `docs/user-guide/cli-groups.md:24` (IR520 section 2) |
| Tasklist command and skill retired (drops a 549 module) | https://github.com/IronbellyOrg/IronClaude/pull/632, https://github.com/IronbellyOrg/IronClaude/pull/633 | `install_retired_data.py:25, :72` (IR549 section 2) |
| 520 AC2 third-review escalation, no fourth review | PR not identified in the sources (UNVERIFIED) | `commands/spec-panel.md:261`; `tests/review/test_review_ledger.py:277, :476`; `tests/skills/test_spec_panel_review_loop.py:117` (IR520 section 2) |
| 520 AC5 four behaviours: deterministic resolution, revision transitions, no-valid-block refusal, telemetry validation | Kernel PRs above (#498, #582); exact PR per test UNVERIFIED | `test_review_panel.py:294`, `test_review_ledger.py:153, :345`, `test_review_telemetry.py:111` (IR520 section 2) |
| #550 created as a sub-issue of #549 (549 AC7 link half); to be moved under the parent (owner answer S2; write order step 5) | none (issue link) | sub-issues API returns #550 under #549 today (IR549 section 2) |


<!-- Source: Base (original, modified): ids follow the Change #3 map; rows appended from Variant B per Change #14 (stacked-PR decision, 2026-11-26 findings link, 487 Part E premises, `/sc:issue --create` route) -->
## Dropped as stale

Each dropped item is listed so that nobody restores it from an old body. "Drop" means the parent does not carry it; the old text stays readable on the old issue.

| Item (where it was written) | Why dropped | Evidence |
|---|---|---|
| "Reflect contract 1.8.0 byte-identical gate" (#549 P2, Out of Scope; #520 Problem Statement) | Frozen contract is 1.9.0; 1.8.0 survives only as recorded fixtures that `panel_lint` still accepts (G-A and G-contract) | `SKILL.md:706-709`; `panel_lint.py:187-190` (IR549 section 2; CC520 C4) |
| "36-test verdict matrix" (#549 P2) | 38 tests today (37 before #889); the 36-case fixture set is not recorded; #549's own 2026-11-24 review says do not rerun it without that set | `test_verdict_mapping.py` count (IR549 section 2); `I549` comment 2026-11-24, step 3 |
| "Merge to `master`" (#549 P3, AC4); "fetched `origin/master`" (#520 Components) | PRs target `integration`; `master` takes release PRs | PR #824 (IR549 section 3; CC520 C5) |
| Thin tasklist module (#549 Feature Summary) | Command and skill retired; tasklist enters only as #550 designs through RP-3 and RP-13, pending card D4 | `install_retired_data.py:25, :72`, PR #633 (IR549 section 2) |
| cli-portify as a caller (#520 AC6, Proposed Solution, Components) | Removed in 6.0.0 | PR #629, commit `956f49642` (IR520 section 2) |
| `data/review-panel.default.json` (#520 Components) | File gone; default is `review-default.json` pointing to `wonsol` | `panel.py:447-462` (IR520 section 2) |
| Run-2 pin to `6c0984326` and "fold `c44c98a77` in eventually" as git work (#549 P1; #550 AC6) | Both commits are in master; what remains is documentation, carried by RP-3 | `git merge-base --is-ancestor` (IR549 section 2) |
| "#520 still describes #519 as open" (#549 comments 2026-11-14, 2026-11-24) | #520's body now says merged | `I520` body (CC549 section 1, row 8) |
| "Inventory complete before the tasklist worktree is deleted" as a deadline (#550 AC2) | Deadline passed: #890 reports the worktree already deleted; the evidence is now protected by PRs #873 and #886, minus the files #890 lists as lost | IR549 section 2, AC6 (claim of #890 UNVERIFIED by search) |
| Model names GLM 5.3, Qwen 3.8 in research text and #487's spec | Replaced by glm-5.4, qwen4-max | PR #947 (IR487 section 2) |
| `feat_review-panel/<name>` branch names (#549 P4) | Conflicts with the repo rule `<login>/issue-<N>[-words]`; no such branch exists. Dropped unless card D11 keeps it as an exception | `git branch -r` (IR549 section 2); repo branch rule (IR549 section 4, item 9) |
| #546 and IronbellyOrg/Coder#505 as related (#549, #550) | #546 judged unrelated by #549's 2026-11-24 review; Coder#505 is in another repo and was not read | `I549` comment 2026-11-24 |
| Arms built from retired spec-panel variants (#487 registry) | Variants retired or folded; kept here only as a note for #487's comment, not parent scope | PR #940 (IR487 section 3a) |
| Stacked-PR decision (#549 P4) | Not needed: children run one at a time, each from `integration` after the previous one merged (seed constraint). The old branches are merged or accounted for in RP-1 | `I549` P4; SEED constraints |
| The 2026-11-26 findings link as evidence | PR #861 is closed unmerged; the link resolves only while that commit stays reachable. Do not cite it as evidence | IR549 section 6 |
| #487 spec Part E premises: `cli/sprint/` scheduler, `eval_workflow_vs_task_builder.py` companion | Deleted by PR #632 and PR #656. Used only in the #487 comment; restore from git history before reuse | IR487 section 2, "Stale premises" |
| `/sc:issue --create` as the route for 921 templates | The owner chose the copy-then-fill route with `gh issue create --repo IronbellyOrg/IronClaude --body-file` (owner answer S1) | Owner answer 2026-12-01 |


<!-- Source: Variant B / Variant C (C-031), merged per Change #15 as a new short section -->
## Out of scope

Not in the parent and not a sub-issue. Anything here needs its own issue and its own owner go.

- PR review as a future caller (no code, no owner; IR549 section 2).
- The `lint_cmd` and `estimate_cmd` leftovers named in `cli/review/__init__.py` (IR520 section 5, Q6; owner UNVERIFIED).
- The Decide module (memory note only, no issue; UNVERIFIED).
- #489's harness half (the ab5 harness update stays with #487).
- The reflect default flip under D3-a: a later issue, after G-Q1.
- #487's retained scope (see section "Disposition of existing issues", #487 row).


<!-- Source: Base (original, modified): cards D1 and D11 of the base replaced by settled rows S1 and S2 (Change #1); card set rebuilt to D1 to D12 per Change #3 (Variant A cards D2 to D10, Variant B D1 to D12, Variant C D1 to D6, PROBE) -->
## Open owner decisions

### Settled by the owner (not cards)

| ID | Settled answer | Label | Date |
|---|---|---|---|
| S1 | The parent uses the 921 Full template and every child uses 921 Standard. Each issue is filed by copying the template to a temporary file, filling every section in the copy, and running `gh issue create --repo IronbellyOrg/IronClaude --body-file <the copy>` (rule 10 route). | Owner answer | 2026-12-01 |
| S2 | #550 moves under the parent: it is removed from #549's sub-issue list and added to the parent's. No edit and no comment is made on #550. Writes go only to #549, #520, #487 and new issues; each of #549, #520 and #487 gets a comment that links the replacement; an old issue is closed only if it is fully superseded. | Owner answer | 2026-12-01 |

### Cards

All twelve cards are **OPEN**. Each "pick" is the agents' suggestion (*Agent pick* or *Inference*), never a decision. They go in the parent's first comment in the 921 card format. Each card has a do-nothing option and, when filed, a default line ("If you wait or do not answer: ...") that states what the do-nothing option or the stated default means; it names the child it blocks, and only the owner may answer it or mark it moot; agents never set a card Decided. The owner answers one card per message by reply code, and an agent records the exact words and date (`I921` part 2; SEED, Constraints).

| Card | Question | Options (a, b, c, d) | Agents' pick | Blocks |
|---|---|---|---|---|
| D1 | Which finding model is the one shared model? | a `findings-v1` + `review-ledger/1` shared, `findings-v2` as reflect's extension, stoprule maps through a digest field; b `findings-v2` + `review-panel/1`; c a new model all callers map to; d leave two models and reword 520 AC1 (do nothing) | a | RP-4, RP-5, RP-7 |
| D2 | How does workflow reach the panel? | a Wave 4 passes the engine flag to reflect (still through reflect, still advisory); b reflect defaults only, 520 AC4 recorded as not covered until reflect's default changes; c leave (do nothing: RP-11 closes as not planned) | a | RP-11, RP-12 workflow leg |
| D3 | Does reflect's default engine change? | a keep `legacy`; a flip is a later issue; b flip in RP-10 only after G-Q1 passes; c stop at shadow, no `panel` engine (RP-10 closes as not planned) | a | RP-10 |
| D4 | Does tasklist stay a caller? | a drop; designs only via RP-3 and RP-13; b restore a tasklist host first (new issue); c leave unanswered (default a applies to RP-4's wording, marked provisional) | a | RP-4 |
| D5 | Is `wonsol` (the 3-reviewer default panel) protected by a gate? | a provisional: gates pin determinism only; b protected: a test pins it as default; c leave (default a) | a | RP-4 |
| D6 | Where does the Fable/Tier 0 ban live? | a one check for all templates plus the tier-file entries; Opus ceiling stays in #487; b leave all policy to #487 (RP-8 closes as not planned); c a plus the Opus ceiling on `reflect-*` templates | a | RP-8 |
| D7 | Who hosts quality evals (G-Q1, G-Q2)? | a the existing hand-run rig now, #487 later; b wait for #487; c no quality evals, owner judgment recorded as an Owner ruling | a | RP-13, G-Q1 |
| D8 | Does the headless-Claude backlog rule cover #487 and the live runs here? | a #487 only; b #487, the hand-run rig and reflect live runs; c neither | none (owner fact) | any G-Q run (RP-13, G-Q1). Not part of the parent close rule; carried to #487 when RP-13 (or RP-10 under D3-b) closes as not planned |
| D9 | When does #549 close? | a now, the owner replacing its close rule with RP-14; b keep it open with the mapping comment until RP-14 closes, then close; c keep it open indefinitely | b (AC8 is the owner's own rule) | closing #549 |
| D10 | What happens to #550? | a close #550 as superseded once RP-3 and RP-13 close (a write the owner grants then); b leave #550 open, excluded from the parent close rule; c the owner closes it now | a | parent close rule (d) |
| D11 | Branch names and a unification worktree? | a repo rule `<login>/issue-<N>`, no standing worktree; `issue-549-rpanel` was a reporting worktree; b keep `feat_review-panel/<name>`; c create a standing unification worktree | a (until answered, the repo rule applies) | RP-14 |
| D12 | How does #487 relate to the parent? | a sibling; only the Fable check (RP-8) and the telemetry format (RP-9) move in; b make #487 a sub-issue; c also move the spec refresh and tier data in | a | RP-9 scope |

**Suggested answer order:** D1, D4, D5, D11 (RP-1 to RP-4 need them), then D6, D12, D3, D2, D7, D8, then D9, D10.

**Old-to-new id map** (so a reader of an earlier variant can follow): base RP-1 to RP-2; base RP-2 (#550) to RP-3 (new issue) and the #550 row; base RP-3 to RP-4; base RP-4 merged into RP-1; base RP-5 to RP-5; base RP-6 split into RP-6 and RP-7; base RP-7 to RP-8; new RP-9; base RP-8 to RP-10; base RP-9 to RP-11; base RP-10 to RP-12; base RP-11 to RP-13; base RP-12 to RP-14. Cards: base D2 to D1, D3 to D2, D4 to D4, D5 to D6, D6 to D3, D7 to D7, D8 to D12, D9 to D5, D10 to D11; base D1 and D11 are settled (S1, S2); D8, D9 and D10 are new. Gate P text "stops RP-3" became "stops RP-4".


<!-- Source: Base (original, modified): claim rule now enforced by blocked-by links; #550 never claimed; rebase and G-A re-run added per Change #8 -->
## Coordinator instructions

These go into the parent's Pick-up note and are repeated, shortened, in each sub-issue's Standard "Pick-up note".

**Claim rule.** One sub-issue at a time, in table order. Every child RP-n (n at least 2) is created with a GitHub blocked-by link on RP-(n-1) (edges only between new issues), so `/sc:issue --claim <N>` (no `--repo` flag) refuses an out-of-order claim. Claim with `/sc:issue --claim <N>` (it assigns the issue, writes a summary and launches an agent in a new Orca worktree; check `~/.claude/commands/sc/issue.md` for the exact flags). Never claim RP-(n+1) while RP-n is open. **#550 is never claimed, commented, edited or closed by an agent**, except the close the owner grants under card D10-a.

**Preconditions before claiming RP-n** (all must hold; say which failed and stop if one does):

1. Every card in RP-n's "Depends on" is answered by the owner (Owner answer, with date and words, in the parent's settled table). An agent pick is not an answer. The exception is RP-13, which can close without cards D7 and D8 when no design is proven (see its row).
2. RP-(n-1) is closed, and its last comment carries its gate output.
3. Any PR named in "Depends on" or in the child's body is merged or closed. PR #969 merged on 2026-12-01; #953 and #951 were open that day, so re-check them.

**How to verify the previous step** (read-only; run before the claim, paste the output into the claim comment):

```bash
gh issue view <prev> --repo IronbellyOrg/IronClaude --json state,closedAt
gh pr view <prev-pr> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit
git fetch origin
git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION
```

Expected: issue `CLOSED`; PR `MERGED` with `baseRefName` `integration`; `IN_INTEGRATION` printed. Then re-run G-A on a fresh checkout of origin/integration. A G-A failure on clean integration is reported to the owner and blocks the claim, except that RP-1's recorded failing test ids are the baseline: later gates pass on "no new failures against RP-1's record" until the owner decides.

**Base branch.** `integration` for every sub-issue (PR #824). Rebase onto `origin/integration` before pushing, per the repo CLAUDE.md pre-PR check 2. Every child re-runs G-A. Branch names follow card D11.

**PRs.** Only through `/sc:pr-submit --monitor 3`, which opens against `IronbellyOrg/IronClaude`; check that the returned URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`. Never touch SuperClaude-Org; pass `--repo IronbellyOrg/IronClaude` on every `gh` call; no Orca `--issue` or `--pr` flags for this repo.

**Do not touch** (unless the claimed sub-issue names the file as allowed):

- `src/superclaude/cli/review/data/review-tiers.default.json` and the panel templates: moved three times since 2026-11-24 (CC549 section 3, item 9). Only RP-8 may touch template validation and the tier file, and it must update the golden fixture in the same PR.
- Reflect contract stable fields (1.9.0) and `tests/cli/reflect/test_verdict_mapping.py` expectations: changing them is a contract change that needs its own card.
- The reflect default engine (`legacy`), unless card D3 says otherwise.
- Workflow Wave 4R code (`scripts/remediate.py`, `refs/remediation.md`): owned by issue 703 work (PR #903).
- Evidence folders from PRs #873, #886, #940 under `.dev/`: read only; RP-3 links them, never edits them.
- Anything of #487 (`superclaude lab`, its spec): separate track.
- #877, #733, #734 and the other linked issues: no comment and no dependency edge from any child.
- `.claude/` except `.claude/settings.json`, and `~/.claude/`: edit `src/superclaude/`, then `make sync-dev`.
- No worktree or branch is deleted for RP-14 without the owner's typed go.

**Recording rule (the scribe's rule).** When a sub-issue closes, its last comment states: what changed (PR link), the gate output (counts and the integration commit), which old issue items it closed (by their IDs in this spec, for example "520 AC3"), and anything found that changes a later sub-issue. The coordinator then updates the parent's sub-issue index and fact register in the same pass. A sub-issue that closes without that comment is reopened. Results for #550's work are posted on RP-3, RP-13 and the parent, never on #550.


<!-- Source: Base (original, modified): 13 base risks kept, ids updated by the Change #3 map, converted to a table per Change #12 (Variant B S-011 format; likelihood and impact are INFERRED ratings added for the table); rows 14 to 19 merged from Variant B R12, Variant C U-020 and U-021, Variant B U-016 and the probe MEDIUM items -->
## Risks

Format: a table of risk, likelihood, impact, evidence and mitigation. Likelihood and impact (L low, M medium, H high) are INFERRED ratings, not measured.

| # | Risk | Likelihood | Impact | Evidence | Mitigation |
|---|---|---|---|---|---|
| 1 | **Decisions drift into "decided" without the owner.** Trigger: an agent writes a pick into the plan as fact. | M | H | CC549 section 5 lists six owner decisions open since 2026-11-24 | RP-4's Gate P fails a plan that relies on an unanswered card; the parent close rule (c) requires every card but D8 answered or marked moot by the owner |
| 2 | **The restructure breaks the write limit.** Trigger: a write to #550 or to any issue other than #549, #520, #487 and new issues. | L | H | SEED, Constraints; owner answer S2 | #550 is moved and never written on; write order section lists every write; card D10 covers the only later write (a close the owner grants) |
| 3 | **A second ledger shape lands before the model decision.** Trigger: #877 work commits stoprule before RP-5. | M | H | CC549 R5, R8; `findings.md:546, 554` (`stoprule.py` 2,050 lines) | RP-7 waits on RP-5 and RP-6 in the strict chain; #877 is mentioned in RP-7's body only |
| 4 | **Quality claims rest on weak evidence.** Trigger: a plan or gate treats `wonsol` or the severity test as proven. | M | M | PR #886 body; #890 (CC549 R4) | Card D5 pick keeps `wonsol` provisional; quality evals never gate merges; #890 linked |
| 5 | **Silent model failover corrupts quality evals.** Trigger: a G-Q run served by a substituted model. | M | H | PR #941 note; `model-aliases.md:129, :144` (CC549 R3; CC487 section 4, risk 5) | INVALID rule in the G-Q hygiene list; RP-9 adds the served-model field the check needs |
| 6 | **Gate baseline is not green today.** Trigger: G-A fails on clean integration because no Task 1 report ran tests. | M | H | IR520 section 6 | RP-1 records the first run and the failing test ids; failures are reported to the owner before any later code child; later gates pass on "no new failures against RP-1's record" |
| 7 | **Open PRs move the gate surface.** Trigger: #953 (test-owned reflect fixtures) or #951 (adversarial scoring) merges mid-programme. PR #969 (workflow quick depth) merged on 2026-12-01 and is now an input fact. | M | M | IR549 section 3; orchestrator read-only check 2026-12-01 | RP-1 names #953; the claim check re-runs G-A on fresh integration; on filing day the facts are re-read |
| 8 | **Lost research commits.** Trigger: 13 `ironbelly/shadow-runs` commits, including reflect fixes `c2e3347d3` and `9874d63fb`, never reach integration, and RP-10 rebuilds or contradicts them. | M | M | IR549 section 2, AC4 | RP-1 gives each commit a fate before any reflect work (RP-10), not only at closeout; RP-14 re-checks |
| 9 | **Parent body too long for closeout.** Trigger: a Full body near 50,000 characters puts "Done when" past the first 20,000 characters that `/sc:closeout` reads. | M | M | `I921` judge review, section 8 (INFERRED there) | "Done when" placed early; `wc -m` check on every body (at most 65,536 characters); cards live in the first comment |
| 10 | **#487 moves under the parent's feet, or the reverse.** Trigger: `lab` defines its own slot map and telemetry, or RP-5 or RP-9 changes formats #487 reads. | M | M | CC487 section 4, risks 1, 7, 8; CC520 section 4 | Card D12 and the #487 comment name `review/` as the owner of shared formats; RP-8 holds the one policy check and RP-9 the one telemetry format |
| 11 | **"Ledger" means four things.** Trigger: wrong-file edits or wrong claims in later bodies. | M | L | CC487 section 1, row 4; risk 12 | RP-2's glossary |
| 12 | **Rebase target disagreement.** The repo CLAUDE.md says rebase onto `origin/integration`; an older owner note seen outside the sources (a 2026-11-17 memory entry saying "rebase on master before PR") predates PR #824. UNVERIFIED which one the owner wants. | L | M | PR #824; repo CLAUDE.md pre-PR check 2 | The coordinator asks once before RP-1's PR |
| 13 | **Owner capacity.** Twelve cards land on one owner. | H | M | CC487 section 4, risk 6 (three XL or L issues share the same owners) | The suggested answer order; only D1, D4, D5 and D11 are needed before RP-4; RP-13 can close without D7 and D8 |
| 14 | **Reflect reviewer cap of 3 against 7-wide designs.** Trigger: a proven design from RP-13 needs a wider reflect panel. | L | M | CC487 section 2, contradiction 4 (`_REFLECT_MAX_REVIEWERS` is 3; generic panels allow 1 to 8; the best-measured shapes are 7 wide) | RP-4 and RP-13 record the cap as a constraint; lifting it is a separate decision |
| 15 | **#487 spec exists only on a branch.** Trigger: the #487 comment or any child relies on its text. The spec file lives on branch `346Claude-ab-experiment-artifacts`; its current reachability is UNVERIFIED. | M | L | `I487` body, Full specification and context; IR487 section 6 | The #487 comment names the stale premises only; no child edits the spec; reachability is checked before any later spec edit |
| 16 | **Headless-Claude rule may also stop reflect live runs.** Trigger: card D8 is answered b. | M | M | CC487 section 4, risk 11 (UNVERIFIED) | Card D8; RP-10 under D3-b and RP-13 close as the close rule says and carry the work to #487 |
| 17 | **`make verify-sync` without `make sync-dev` is red by construction.** Trigger: any agent runs the old G-A order on a clean checkout. | H | M | PROBE INV-003 (exit 2, 184 MISSING lines); `.gitignore:127`; `.github/workflows/test.yml:127,131` | G-A starts with `make sync-dev` |
| 18 | **Open PRs #953 and #951 shift gate inputs** (PR #969 merged 2026-12-01). Trigger: either merges between RP-1 and a later child. | M | M | Orchestrator read-only check 2026-12-01 | Every child re-runs G-A; the coordinator re-reads PR states at claim time |
| 19 | **Closeout reads only the first 20,000 characters of the parent body.** Trigger: "Done when" is placed late. | M | M | `I921` judge review, section 8 | See risk 9: "Done when" inside the first 20,000 characters, checked with `wc -m` and a position check before filing |


<!-- Source: Base (original, modified): list updated for the new children and the facts the orchestrator re-read on 2026-12-01 -->
## Not verified

Do not state these as facts: whether any G-A test passes at HEAD; the CLI entry for `panel_lint`; the state of #877, #531, #733, #734, #878; #890's claims; which PR added the AC2 escalation; whether the 13 `shadow-runs` commits landed under other hashes; whether `/sc:issue --claim` takes exactly that flag form; size estimates and the likelihood and impact ratings; the source of the recorded stoprule report RP-5 uses; whether stoprule's own tests exist to be ported; the Decide module note. Facts taken from the orchestrator (API shapes, PR #969 merged, #953 and #951 open, #550 id and parent) were read on 2026-12-01 and must be re-read on filing day.

