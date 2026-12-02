# RP-4 record: Review Panel unification plan, a decision record (issue 1001)

Written 2026-12-02 for step 4 of 14 under parent issue 992 (the one Review Panel issue that unifies the old issues 549 and 520). It reads `origin/integration` at `ef96fe409`. It is a document: no code, test, skill, prompt or default changes. Nothing was posted to GitHub.

**Labels.** Every decision below carries one of two labels.

- **Owner answer**: a card answer on issue 992, quoted with its date and the owner's words (section 2).
- **Plan decision**: made by this record because no card covers it. It is open to Gate P review (section 7) and is not an owner answer. Where a plan decision rests on an owner answer, the card is named.

No agent suggestion on a card is used as a decision. A missing card answer would have stopped this step; none is missing (all 12 cards are answered).

**Short names.** RP-n is child issue n of parent 992 (RP-5 is issue 1002, RP-6 is 1003, RP-7 is 1004, RP-9 is 1006, RP-10 is 1007, RP-12 is 1009, RP-13 is 1010, RP-14 is 1011). G-A is the deterministic baseline gate (section 7). G-Q1 and G-Q2 are blind-scored quality evals. `v1` and `v2` are the finding formats in `src/superclaude/cli/review/findings.py` and `findings_v2.py`.

## 1. Inputs and their state

| Input | State on 2026-12-02 | Path or link |
|---|---|---|
| RP-1 baseline and evidence accounting | merged (PR 1055) | `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` |
| RP-2 caller map and ledger glossary | merged (PR 1058) | `docs/reference/review-panel-callers.md` |
| RP-3 tasklist experiment inventory | **not merged**: PR 1064 is open; the file exists only on branch `origin/ironbelly/issue-1000` (read at `285549567`) | `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md` |
| Port list and OQ-7 (PR 940, merged) | read only | `.dev/research/spec-panel-variants-877/findings.md`, section "#549 port list" (line 516) and OQ-7 (line 117) |
| Cards D1 to D12 and the D1 condition | all answered | issue 992, first comment (2026-12-01) and comment "Why D1-a carries a condition" (2026-12-01) |

The owner lifted the rule that a step waits for the one before it to close (note in this issue's claim, 2026-12-02), so this record was written while PR 1064 was open. Everything it takes from RP-3 is marked pending that PR.

## 2. Owner card answers relied on

Quoted from the cards in the first comment on issue 992 and the settled table (rows S9 to S13) in its body. "Relied on" says where this record uses the answer.

| Card | Date | Owner's words | Meaning on the card | Relied on in |
|---|---|---|---|---|
| D1 | 2026-12-01 | "D1-a and add a note"; condition: "D1-a with the caveat that the recommendations and findings are pursued" | `findings-v1` plus `review-ledger/1` is the one shared model; `findings-v2` stays reflect's extension built on v1; a digest field lets stoprule's report map into the ledger | sections 3, 4 and Convergence |
| D2 | 2026-12-02 | "D2-B" | workflow relies on reflect's default engine only; #520 item 4 is recorded as not covered until reflect's default changes; RP-11 closes as not planned | section 5 |
| D3 | 2026-12-02 | "D3-B" | reflect's default engine flips to `panel` in RP-10 only after G-Q1 passes | section 5 |
| D4 | 2026-12-02 | "D4-A Drop it" | tasklist is not a caller of the panel; its designs enter only through RP-3 and RP-13 | sections 5 and 6 |
| D5 | 2026-12-02 | "D5-A" | `wonsol` stays the default and stays provisional; gates check only that the default pointer resolves (with the card's correction about `test_review_default_template.py:41`) | section 6 |
| D6 | 2026-12-02 | "D6-b" | the Fable and Tier 0 ban stays with issue 487; RP-8 closes as not planned | section 5 |
| D7 | 2026-12-02 | "D7-A" | quality evals run on the hand-run rig now, issue 487 later | section 5 |
| D8 | 2026-12-02 | "D8-A" | the headless-Claude backlog rule covers issue 487 only; the hand-run rig and reflect live runs are allowed | section 5 |
| D9 | 2026-12-02 | "D9-A Close it now" | #549 closes now; RP-14 carries its leftover items | section 6 |
| D10 | 2026-12-02 | "D10-A" | #550 closes as superseded once RP-3 and RP-13 close, on the owner's go at that time | section 6 |
| D11 | 2026-12-02 | "D11-A" | branches follow the repo rule `<login>/issue-<N>`; no standing unification worktree; RP-14 records these words as replacing #549 AC5 and AC8 | section 6 |
| D12 | 2026-12-02 | "D12-A" | issue 487 stays a sibling track; the telemetry format (RP-9) moves in; the Fable check part is moot under D6-b (the card marks that part INFERRED) | sections 3 and 5 |

**Later owner decisions** (given in chat on 2026-12-02 and relayed by the coordinator after this record's pull request opened; "relied on" is sections 4, 8 and the Convergence section for d4, and 6.5 for d5):

| Decision | Date | Owner's words | Meaning |
|---|---|---|---|
| d4 | 2026-12-02 | "d4 - yes" | The plan's own proposals stand as the owner's decisions: the OQ-7 owner and date named in section 4, and spec-panel carrying v2's optional `citations` and coverage fields as optional keys while the reflect-only fields stay in reflect's adapter (the Convergence section). This settles the suggestion that card D1 left open. |
| d5 | 2026-12-02 | "wonsol" | The template that spec-panel and the reflect panel engine both resolve is `wonsol` (card D5-a: `wonsol` stays the default panel, provisional). The reflect shadow's reflect-pre difference is to be removed by RP-10 and RP-12, not kept. |

## 3. The 11 port-list contracts (goal G1)

Source: `findings.md`, "#549 port list", List 1 (rows 1 to 11). Row 12 (fix audit) is in List 2 (excluded because its variant, ponytail, is a retire recommendation) and List 3 (undecided) is empty; this record leaves both as they are. "Port" means moving a contract's rule and check into the shared review stack, never copying a whole script. The #940 records still read "pending Clay's approval"; this record does not record that approval and does not change any variant's outcome.

Line numbers come from a Read on 2026-12-02; reread the symbol when they drift.

| # | Contract | Decision (all Plan decisions unless a card is named) | Carried by | Basis |
|---|---|---|---|---|
| 1 | owner counting-rule metrics | Port only the critical and major counts, as values computed from ledger rows (no new field). The outside-scope count has no counterpart in `review-ledger/1` and stays in stoprule's `count` command. | RP-5 (round-trip test compares the derivable counts) | D1-a; `findings.md` row 1 ("in part only") |
| 2 | fail-closed parsing | No port. The shared module already refuses a round in which no reviewer gave a valid block (`ledger.py:150-157`). RP-5 adds one refusal test for each case stoprule refuses that this check does not cover; which cases that is, RP-5 reads from `stoprule.py` (not listed here: UNVERIFIED). | RP-5 | `findings.md` row 2 |
| 3 | model provenance | The reviewer and grader model per call goes into the shared `review-telemetry/1` record. Stoprule's transcript check of the model stays inside stoprule. | RP-9 (telemetry); stoprule unchanged | D12-a ("D12-A": the telemetry format moves in) |
| 4 | sealed ledger | Add one optional digest field to `review-ledger/1`, plus a map from stoprule's prior statuses to the shared statuses. Additive only: a ledger without the field still loads, and only scripts write statuses. RP-5 chooses the field name and what the digest covers. | RP-5 | **Owner answer D1-a** ("a digest field lets stoprule's report map into the ledger"); `ledger.py:41-49` (`load` checks only the schema today) |
| 5 | review cap | No new code. RP-5 adds a test that the shared cap (`cap_reviews`, `ledger.py:38`, decided at `_decision`, `ledger.py:93-96`) and stoprule's cap (3 reviews, 2 fix cycles) agree. Reflect's `_REFLECT_MAX_REVIEWERS = 3` (`panel.py:73`) caps reviewers per round and is a different number; the test must not mix them. | RP-5 (and RP-7's "review cap 3" gate) | `findings.md` row 5 |
| 6 | frozen rubric | Not ported. The hashed rubric stays inside stoprule. Revisit only when OQ-7's end condition (c) is taken up (section 4). | none | `findings.md` row 6 ("for the #549 plan") |
| 7 | independent confirmation of blocking findings | Not ported. The blind grader and canary checks stay inside stoprule. If a shared blind grader is ever wanted, it is designed with adversarial debate as a merge strategy in issue 1042. | none (issue 1042 later) | `findings.md` row 7 |
| 8 | computed verdict | Not ported now. The shared verdict stays the `review merge` JSON; stoprule keeps its own computed verdict line. A shared report form that issue 733's gate can read is part of OQ-7's end condition (c) and is not built in this programme. | none | `findings.md` row 8 |
| 9 | computed re-review surface | Split. The part stoprule carries stays in stoprule. The part only diffgate carried folds into spec-panel's prose. No shared-stack code. | RP-6 (issue 1003) | `findings.md` row 9 |
| 10 | held-count disclosure | Fold into spec-panel's prose (one coverage line). Not a code port. | RP-6 | `findings.md` row 10 |
| 11 | fix map per hunk | Fold into spec-panel's prose: the reviser's fix map names the changed hunk. Not a code port. | RP-6 | `findings.md` row 11 |

Two facts the rows depend on and that changed after the port list was written:

- Stoprule is now committed in the repository (issue 1035): `src/superclaude/commands/spec-panel-stoprule.md`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/` (`scripts/stoprule.py`, 2,050 lines). It keeps its own sealed ledger and is not an adapter to `review-ledger/1` (RP-2 document, section "Sibling route: spec-panel-stoprule"). RP-7 is titled "Commit stoprule into the repo", so its scope needs a check when it is claimed (section 8).
- spec-panel's review-loop wording changed in issue 1048 (`f0dc30801`), so RP-6 reads the integration copy, not an older one.

## 4. Open question 7: stoprule's ledger and `review-ledger/1` (goal G2)

**The question** (`findings.md`, OQ-7, line 117): when and how does stoprule's ledger converge with `review-ledger/1`. PR 940 gave it to "the #549 plan owner", but issue 549 recorded no such owner and is now closed as not planned (row S10, owner answer "D9-A Close it now"). This record is that plan, so it names the owner and the date.

| Part | Decision |
|---|---|
| Option | (a) of OQ-7: the plan adds the digest field and a status map to the shared model, with (c) as the end condition: retire stoprule's own ledger once the shared stack carries a sealed ledger and a gate-readable report. Basis: **Owner answer D1-a** (the card names this as the end condition for conflict C520-1 and OQ-7). Option (b), never converge, is not chosen. |
| Owner (decided: owner decision d4, "d4 - yes", 2026-12-02) | The owner of parent 992, ironbelly, decides OQ-7. The child that builds the digest field and status map is RP-5 (issue 1002). Card D1 says that if RP-5's round-trip test cannot pass, the card is asked again, so the answer to a failed test is the owner's, not an agent's. |
| Date (decided: owner decision d4, "d4 - yes", 2026-12-02) | Named 2026-12-02 (the day of this record). Needed by the merge of RP-5, which carries the digest field and the round-trip test. No calendar deadline is set: the children run one at a time and a date cannot be promised for RP-5. The owner can add one. |
| End condition (c) | Not scheduled. It needs a shared gate-readable report (contract 8 in section 3) and is not built in this programme. Until it holds, conflict C520-1 has an owner and a trigger but stays open. |

No card names the OQ-7 owner; the plan named it and the owner confirmed it on 2026-12-02 ("d4 - yes"). The owner can still change either by a new decision.

## 5. Engine cutover, gate split and callers (goal G3)

### 5.1 Engine cutover order

Source: `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 4.3a "T2 engine selection" (lines 309-328) and the `--t2-engine` flag line (line 87).

| Step | State | What it means | Basis |
|---|---|---|---|
| 1 | `legacy` (today, default) | The panel code is never called; the Wave 3 reviewer rotation runs as before; contract 1.9.0 is unchanged. | SKILL.md line 311 |
| 2 | `shadow` (today, opt-in) | UC-1 only, after the final tier is 2: the panel runs offline for measurement; legacy and the Wave 4 debate stay authoritative; output goes under `<output>/panel/` and into telemetry. | SKILL.md lines 311-313 |
| 3 | `panel` opt-in | Today `--t2-engine panel` is rejected ("ships in Stage 3"). RP-10 (issue 1007) wires it as an opt-in engine. The default stays `legacy`. | line 87; D3-b |
| 4 | default flips to `panel` | Only inside RP-10 and only after G-Q1 passes. If G-Q1 cannot run or does not pass, the default stays `legacy` and RP-10 closes with no flip, as the parent's close rule says. | **Owner answer D3-b** ("D3-B") |

The order is one way: nothing skips a step. The five rules D1 to D5 of section 4.3a (depth, pin, budget and rubric decisions come before the engine flag; unsupported cells fall back to legacy) are kept and not reopened here. **Constraint recorded for RP-10 and RP-13:** `_REFLECT_MAX_REVIEWERS = 3` (`panel.py:73`) and `N_eff = min(--reviewers, alias count, 3)` mean a panel designs wider than 3 reviewers (the best-measured tasklist shapes were 7 wide) cannot run in reflect without changing that cap. This record does not change the cap.

**Workflow** (Owner answer D2-b, "D2-B"): workflow's Wave 4 relies on reflect's default engine only (`sc-workflow-protocol/SKILL.md`, line 91, as read in the RP-2 document). It reaches the panel only after step 4. Issue 520 item 4 is recorded as not covered until reflect's default changes, and RP-11 closes as not planned on the owner's go. RP-6's end-to-end test and RP-12's cross-caller test therefore assert workflow's documented path.

### 5.2 Gate split

| Kind | Gates | Blocks a merge? | Rules |
|---|---|---|---|
| Deterministic | G-A (section 7); G-contract (reflect contract 1.9.0 stable fields unchanged; in RP-5 `git diff origin/integration -- src/superclaude/cli/reflect src/superclaude/skills/sc-reflect-protocol` prints nothing); `panel_lint` clean on panel runs and verdict tests unchanged (RP-10); each child's own tests | Yes | Run on every code child. |
| Plan and closeout review | Gate P (this record, section 7); Gate C (RP-14) | Yes, for those two issues | Gate P is a `/sc:spec-panel` PASS plus the checklist in section 7. |
| Quality evals | G-Q1 (reflect `legacy` against `panel`, inside RP-10); G-Q2 (re-test of each proven #550 design in RP-13) | **No**, never | Re-grade the 44-defect ledger under the post-#582 consequence rule first; write the decision rule before the runs; a run on an unserved, substituted or unknown model is INVALID; a result under the minimum detectable effect is "inconclusive". Hosted on the hand-run rig `.dev/eval-workspaces/tasklist-review-panel/` (**Owner answer D7-a**, "D7-A"); the headless-Claude rule covers issue 487 only (**Owner answer D8-a**, "D8-A"). |

Consequence the owner should know: a quality drop could merge on deterministic gates alone. The one place a quality eval gates anything is the default flip (step 4), which is a separate owner-visible change, not a merge gate. Two cards close work as not planned: D6-b (RP-8) and D2-b (RP-11); issue 487 stays a sibling (**Owner answer D12-a**).

### 5.3 Callers and orchestrator-mode alignment

- **Live callers** (RP-2 document, caller table, verified against integration `1148b90fa`): spec-panel, reflect shadow, workflow (through reflect's default), cli-eval (through spec-panel). Stoprule is a sibling route with its own ledger. `superclaude review safety-scan` (implement) and `superclaude review fixcheck` (rf-qa) are helper routes, not panel routes.
- **Tasklist is not a caller** (**Owner answer D4-a**, "D4-A Drop it"). The command and skill are retired (PRs 632 and 633). Tasklist designs enter only through RP-3 and RP-13; none is discarded.
- **Orchestrator-mode alignment record.** Issue 520 carries one comment from 2026-11-13T16:19:06Z: "Ensure work on orchestrator mode aligns with this" (https://github.com/IronbellyOrg/IronClaude/issues/520#issuecomment-6858584902). Orchestrator mode today is the read-only sweep (issue 339, PR 539; `src/superclaude/cli/sweep`, `src/superclaude/cli/observe`; design `docs/designs/orchestrator-mode.md`). `git grep -n -E "cli\.review|superclaude review |cli/review"` over `src/superclaude/cli/sweep`, `src/superclaude/skills/sc-sweep-protocol` and `src/superclaude/commands/sweep.md` prints nothing on 2026-12-02, so no orchestrator-mode code or skill reaches the shared review code today. **Plan decision:** orchestrator mode reaches a review only through an existing caller (spec-panel through `superclaude review panel resolve` and `review merge`), never with its own ledger or finding format; RP-12's final caller document records "orchestrator mode: no route" as a row and updates it if that changes.

## 6. Branch rule, the 13 commits, the inventory, the fixture (goal G4)

### 6.1 Branch rule (Owner answer D11-a)

"D11-A" (2026-12-02): branches follow the repo rule `<login>/issue-<N>[-words]` (the rule in `src/superclaude/core/HOW-WE-WORK.md`, section "Worktrees and branches": at most 24 characters, but when the words do not fit they are dropped and `<login>/issue-<N>` is kept even when that is over 24, and a login with a run of 2 to 4 digits is left out of the branch name); there is no standing unification worktree; worktrees are made through Orca with an agent. `issue-549-rpanel` was a reporting worktree. RP-14 records these words as replacing #549 AC5 and AC8 (#549 closed as not planned under D9-a, "D9-A Close it now"; RP-14 carries its leftover items). **Plan decision:** this record creates no branch or worktree and deletes none.

### 6.2 The 13 commits on `origin/ironbelly/shadow-runs`

Source: RP-1 record, section 4 (`.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`), which re-derived 13 commits not on integration. `git log --oneline origin/integration..origin/ironbelly/shadow-runs` still counts 13 (checked 2026-12-02). **Plan decision for every row: no action.** RP-1 found every one "landed under another hash"; none needs a pull request and none is dropped.

| # | Commit | Landed as (RP-1) |
|---|---|---|
| 1 | `9874d63fb` reflect shadow steps pin the card model | `fc4b22402` (#581) |
| 2 | `c2e3347d3` reviewer brief names the findings heading | older blobs equal to `fc4b22402` (#581); edited later in `f2904292e` |
| 3 | `792cf8c52` shadow-run evidence, 5x3 model-combination experiment | `fc4b22402` (#581) |
| 4 | `50d4d2b9d` tech-research run 1 | `fc4b22402` (#581) |
| 5 | `ad8f57560` tech-research run 2 | `fc4b22402` (#581) |
| 6 | `f33c467b8` blocker-classification stage packages | `fc4b22402` (#581); 22 missing paths sit under `.dev/tasks/done/` or `archive/to-do/` |
| 7 | `6a148a1ec` blocker-classification cuts debate | `fc4b22402` (#581); 10 missing paths sit under `done/` or `archive/to-do/` |
| 8 | `80f8f73fa` owner approval of the plugin twin copy | line present in `OPEN-QUESTIONS.md`, last changed `64e8eacf2` (#582) |
| 9 | `7f87ad9f7` owner approval of open-question recommendations | blob equals `fc4b22402` (#581); edited later in `64e8eacf2` (#582) |
| 10 | `9a8149af3` stage 0 done | `fc4b22402` (#581) |
| 11 | `bccc449dc` safety-scan command (issue 552 stage 1) | `fc4b22402` (#581) |
| 12 | `58f8b9857` archive superseded stage 1 package | `64e8eacf2` (#582); 2 missing paths sit under `done/` or `archive/to-do/` |
| 13 | `8994079e8` handover note for stage 3 | `64e8eacf2` (#582) |

A drop of the branch is a separate owner decision that needs the owner's typed go; this record proposes none.

### 6.3 The durable place for the RP-3 inventory and the proven-design evidence

- **Decision.** The inventory lives at `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md`, next to the RP-1 record. It reaches integration when PR 1064 merges; until then it exists only on `origin/ironbelly/issue-1000` (read with `git show origin/ironbelly/issue-1000:.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md`). This record does not copy its contents, so there is one source. RP-13 reads it from that path.
- **What it says today** (read from the branch, pending PR 1064): 10 counted experiments, **0 proven, 9 not proven, 1 untested**; three of them (Recipe Ledger, Sweep Sheet, the narrowed severity rule) are recorded as not adopted; 3 older background rows are not counted. The adoption of `wonsol` is not proof: its confirming test did not meet its bar.
- **Evidence stays where it is.** The result and score files under `.dev/eval-workspaces/tasklist-review-panel/` and `.dev/research/346-review-loop-experiments/` are read only. Four items are lost everywhere that was searched (RP-1 section 5): `20261116-stronger-panel/EXPERIMENT-REPORT.md`, `lenses-wonsol.json`, `scoring-stronger*`, `runs-stronger*`.
- **Incorporation route for a proven design.** None is proven today, so RP-13 (issue 1010) closes "none proven" unless the inventory changes. If one becomes proven: RP-13 folds it into the shared core (not into a tasklist host), then re-tests it with G-Q2 against the 16-defect ground truth on the hand-run rig (Owner answers D7-a and D8-a). If a proven design needs a tasklist host, card D4 is asked again; it is not decided here (Owner answer D4-a).
- **Issue 550.** Closed as superseded once RP-3 and RP-13 close, on the owner's go at that time (**Owner answer D10-a**, "D10-A"). No agent writes on it.

### 6.4 The stoprule report fixture RP-5 uses

**Decision (Plan decision):** `tests/skills/fixtures/stoprule/ctl-r1/` (`review3-claims.jsonl`, `review3-expected.json`, `spec-v2.md`, `spec-v3.md`), with the review-2 report wrapped around it the way `scaffold_review2_report` does in `tests/skills/test_stoprule_script.py` (line 1901; its docstring says it is test scaffolding, not a control file).

- **Why.** It is the only committed fixture with real reviewer claims against real spec text and a recorded expected outcome (8 claims, each `anchored` against the earlier spec).
- **Limit.** All 8 claims have `prior: null`, so the fixture cannot exercise the status map of contract 4. RP-5 adds scaffolded `prior` records for that, marked as scaffolding.
- **Rejected.** `tests/review/fixtures/reflect_cards/synthetic-stoprule.yaml` is a reflect reviewer card in stoprule's card shape; its first line says it is "not copied from a run", and it has no ledger or seal. `tests/skills/fixtures/stoprule/spec-panel-armb-base.md` is the base document the static stoprule tests pin, not a report.
- **Not found.** No recorded stoprule report exists under `.dev/research/spec-panel-variants-877/` (it holds `findings.md` and `work/`).
- **Unproven.** Whether stoprule's report round-trips into `review-ledger/1` has not been run (card D1, "Unknowns"); RP-5's test settles it.

### 6.5 The default panel test (Owner answer D5-a)

"D5-A" (2026-12-02): `wonsol` stays the default and stays provisional. `tests/review/test_review_default_template.py:41` asserts `pnl.load_panel()["template_id"] == name == "wonsol"`. **Plan decision:** RP-5, the first code child, changes that assert to check only that the default pointer resolves to a packaged template (`== name`). The default itself does not change. **Owner decision d5, "wonsol" (2026-12-02):** the template that spec-panel and the reflect panel engine both resolve is `wonsol`. The reflect shadow's reflect-pre difference is to be removed by RP-10 (issue 1007) and RP-12 (issue 1009), not kept; this record changes no code for it. Other tests that name `wonsol` (`test_review_default_template.py:74`, `test_review_panel.py:360`, `test_review_panel_live7.py:44`) assert the same default and are not named in the card; RP-5 reads them and decides which still serve the owner's answer, and records the result in its pull request.

## Convergence

This section carries the owner's condition on card D1. **Owner answer D1-a** ("D1-a and add a note", 2026-12-01) with the condition "D1-a with the caveat that the recommendations and findings are pursued": the engine converges on one end-state core finding format and a file-aware ledger, so it can later serve code review, Decide and adversarial debate. The findings behind it are in the comment "Why D1-a carries a condition" on issue 992 (2026-12-01). Code facts below were read on `ef96fe409` on 2026-12-02. The choices of fate and placement in C1 to C3 were Plan decisions and are now the owner's decisions: owner decision d4, "d4 - yes" (2026-12-02), including spec-panel carrying `citations` and coverage as optional keys (section 2). RP-5 may still change one with a recorded reason.

### C1. The end-state core finding format

Plan decision: the core is `findings-v1`'s shared fields plus its round memory (the "prior" lines, the `review-ledger/1` ledger and the fix map), plus three optional parts that are checked when present: `citations` (file, line range, optional quote), `lens` and `coverage_rows`. The reflect-only fields are an extension of the core, not part of it. The shared private helpers `v2` imports from `v1` (`_HEAD_FINDINGS`, `_ID`, `CATEGORIES`, `SEVERITIES`, `_blocks_after`, `_check_flat`; `findings_v2.py:15-22`) become the core's public helpers, so the two parsers cannot drift apart silently.

### C2. The fate of each of v2's 7 extra fields

| Field | Fate | Reason |
|---|---|---|
| `citations` | optional core field, validated by one shared function (RP-5) | read by `verify-citations`, `review cluster` and the card converter; the newest and most useful part of v2 |
| `lens` | optional core field | clustering uses it to choose the primary citation |
| `coverage_rows` | optional core field | clustering and `verify-citations` read it; it is v2's proof of what a reviewer checked |
| `deviation_class` | reflect extension | reflect's after-the-work taxonomy (authorized, necessary, drift, regression) |
| `reflect_category` | reflect extension | reflect's plan-defect vocabulary mapped onto v1's categories |
| `self_confidence` | reflect extension, no core slot; delete it in #1043 if still unread | parsed at `findings_v2.py:178`; no reader outside `findings_v2.py` and its tests (`git grep -n -E "self_confidence\|channel_of" -- src` shows only that file) |
| `channel` | reflect extension, no core slot; delete it in #1043 if still unread | `channel_of` defined at `findings_v2.py:190`; same search result |

### C3. The 4 rule differences between v1 and v2

RP-5 (issue 1002) reconciles them with one written grading statement that places each, and one test each. Directions for RP-5 (Plan decisions confirmed by owner decision d4, "d4 - yes", 2026-12-02; RP-5 may change one with a recorded reason):

1. **Anchor.** v1 needs an exact quote (`anchor`); v2 makes it optional when citations exist. Direction: the core accepts a missing anchor only when at least one citation validates.
2. **Prior lines.** v1 accepts them; v2 refuses them, so v2 has no memory from round to round. Direction: the core keeps accepting them (the 3-review cap depends on that memory); a one-pass caller such as reflect sends none.
3. **Empty block.** v1 accepts an empty block as "no findings"; v2 needs proof of what the reviewer checked. Direction: an empty block is accepted as today unless the caller asks for coverage proof, in which case the proof is required.
4. **MAJOR grading.** v1 lets a MAJOR finding be non-blocking (consequence grading, PR 582); with `reflect_category` set, v2 makes every MAJOR blocking. Direction: consequence grading stays the core rule; the stricter reflect rule is confined to reflect's extension.

### C4. The file-aware ledger `ledger/2`

Today a ledger row stores a line span and no file (`ledger.py:196-197`), `review merge` reads one document (`merge_cmd.py:29-35`), and `same_defect` compares lines and requirement ids but never a file (`findings.py:367-378`), so two findings on line 10 of two files can count as one defect. That blocks any multi-file caller such as code review. **Owner of `ledger/2`: issue 1040** (code review, with `ledger/2`; open on 2026-12-02). RP-5's digest field is additive and must not stop a later `ledger/2`.

### C5. Parser consolidation

**Owner: issue 1043** (one findings parser; reflect's fields become an extension of the core; open on 2026-12-02). It also settles the two unread fields in C2. Related follow-ups, linked and not sub-issues of 992: issue 1041 (Decide's two engine edits, a `decide` lens and a shared hard-fail citation check) and issue 1042 (adversarial debate as an engine merge strategy), both open.

### Where the rest of the condition is carried

RP-5 (shared citation check, one grading statement, a test each), RP-9 (`review-telemetry/1` records the finding format, parser and ledger schema a run used; old records still validate) and RP-12 (the cross-caller test asserts both callers parse through the core model and obey the grading statement), as listed in the comment "Why D1-a carries a condition".

## 7. Gate P checklist and the G-A gate

### 7.1 Gate P checklist

- [x] Part 1: a `/sc:spec-panel` review of this file returns PASS. Result: `review: 1 of 3`, `verdict: PASS`, 0 blocking findings, run 2026-12-02 with `--mode critique --focus requirements,architecture` on the file with sha256 `889457702b9e6d4e7d435f1669883c2ba833b416a7e0e5b785bf2598137c6ce9`. Three reviewers in fresh contexts (panel `wonsol`, resolved with `--env anthropic-only` because the gateway slots have no launch method in this session: `claude-sonnet-5-5`, `claude-haiku-5-5` twice, two of them stand-ins), merged by `superclaude review merge`. Report: `.dev/issues/1001/spec-panel/spec-panel-review-1.md` (not staged). One Medium finding (L1) and follow-up notes are in `.dev/issues/1001/spec-panel/follow-up-candidates.md`. After the review, only this section 7.1 changed: the Part 1 result above and the last bullet below were reworded; later edits after the review are listed in section 7.3.
- [x] Part 2: goals G1 to G6 are covered and each card answer relied on is quoted with date and words.
  - [x] G1: one decision for each of the 11 port-list contracts (section 3).
  - [x] G2: the OQ-7 owner and date (section 4).
  - [x] G3: engine cutover order, gate split, orchestrator-mode alignment record (section 5).
  - [x] G4: branch rule D11-a, the fates of the 13 commits, the durable place for the RP-3 inventory, the incorporation route, the stoprule fixture (section 6).
  - [x] G5: every card answer quoted with date and words (section 2).
  - [x] G6: the Convergence section with all five items (C1 to C5).
- [x] Part 3: `grep -n "^## Convergence" .dev/research/review-panel-unify/rp-4-unification-plan.md` prints one line.
- [x] No agent suggestion is used as a decision: every decision in sections 3 to 6 and the Convergence section names a card or says "Plan decision", and the phrase for an agent's card suggestion (the two words "Agent" and "pick") appears nowhere in this file.

### 7.2 The G-A gate

Run 2026-12-02 in the worktree of issue 1001, on `ef96fe409` (equal to `origin/integration`), in this order. PR 953 and PR 951 were still OPEN.

| Step | Result |
|---|---|
| `make sync-dev` | exit 0 |
| `make verify-sync` | exit 0 |
| `make lint` | exit 0 |
| `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q` | exit 0, `1326 passed, 1 skipped, 5 warnings in 53.25s` |
| `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` | 38 (minimum 38) |

Against the RP-1 baseline (`0a1a8f8de`: 1325 passed, 1 skipped, 38): no new failures. The extra pass matches the RP-3 record's run (`57f45782d`: 1326 passed); it is not traced to a commit here. RP-1's contract test (`test_every_accepted_contract_version_has_a_passing_recorded_example`) is part of the `tests/cli/reflect` run above. Logs: `/tmp/rp4/ga1.log` to `ga4.log` (not kept in the repository).

Only this file changed: `git status --short` shows `.dev/research/review-panel-unify/rp-4-unification-plan.md` and the untracked claim folder `.dev/issues/1001/`.

### 7.3 Edits after the Gate P review (2026-12-02)

Made after the `verdict: PASS` review of the file with sha256 `889457702b9e...`; the spec-panel review was not re-run for them.

- Section 6.1: the branch-length wording now states HOW-WE-WORK.md's exception (words dropped, `<login>/issue-<N>` kept even over 24 characters). This fixes the one Augment review thread on PR 1067 (Low); Codex's code and security reviews found nothing.
- Sections 2, 4, 6.5, 8 and the Convergence section: record owner decisions d4 ("d4 - yes") and d5 ("wonsol"), both 2026-12-02.

## 8. Not decided here

- **Decided since this record was first pushed:** the optional-keys proposal (spec-panel carries `citations` and coverage as optional keys; reflect-only fields stay in reflect's adapter) and the OQ-7 owner and date (section 4) are now the owner's decisions: "d4 - yes", 2026-12-02 (section 2). RP-5 may still follow C1 to C3 or record why it did not.
- **RP-7's scope.** Stoprule is already committed (issue 1035), so RP-7 (issue 1004, "Commit stoprule into the repo") needs a scope check when claimed. Its gates (same sealed ledger gives the same verdict, review cap 3, justified `src/superclaude` grep hits) still make sense as checks.
- **Gate inputs may move.** PR 953 and PR 951 were open on 2026-12-02; if either merges, RP-5 re-runs G-A on a fresh `origin/integration`.
- **RP-3 is pending.** Section 6.3 quotes counts from the branch `origin/ironbelly/issue-1000` (PR 1064, open). If that PR changes the counts before it merges, this record's section 6.3 is the line to update.
- **Not read for this record:** the exit codes of `stoprule.py` (contract 2), which RP-5 reads; the full text of issue 992's child gates beyond the lines quoted here.
