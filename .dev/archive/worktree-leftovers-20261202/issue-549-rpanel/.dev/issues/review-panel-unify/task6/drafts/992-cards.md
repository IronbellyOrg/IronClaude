## 🗳️ Decision cards D1 to D12

The index, the settled table and the label legend are in the issue body (`[HUMAN]` block). Answer one card per message by its code (for example `D1-a`). If a card here and the body disagree about a decision (options, labels, class, state), this card wins; about the value of a fact, the body's fact register wins.

**On every card below these are N/A:** digest (no card file; revision r1, 2026-12-01, source: the parent body); option defenders (the debate record names advocates per variant, not per option); confidence (no source gives one); an owner label (all 12 cards are answered: `D1-a` on 2026-12-01, settled row S9; `D4-a`, `D5-a` and `D9-a` on 2026-12-02, settled rows S11, S12 and S10; the other eight on 2026-12-02, settled row S13; the other owner answers are S1 to S4 of 2026-12-01, in the settled table). Conflicts: the debate disagreed on D1 (whether stoprule's ledger maps to the shared model: "maps in part") and on D2 and D3 together (INV-005, a check that the two picks agree); there is no conflict on D4 to D12. Every "pick" is the AI agents' suggestion, not yours.

**Under every answer:** an answer only records your choice, plus the local edits a card names. No agent pushes, merges, posts to GitHub, writes to #550, or deletes a worktree or branch without your typed go.

Short codes used on the cards: **RP-n** is child issue n of this parent (RP-1 to RP-14, links `#997` to `#1011`). **G-A** is the baseline test gate every code child runs. **G-Q1** and **G-Q2** are blind-scored quality evals that never block a merge. **Source names** are the reports in `.dev/issues/review-panel-unify/` (for example `issue-520-cross-compare.md`) and the debate record in `.dev/brainstorms/20261201-review-panel-unify-issues/adversarial/adversarial/`.

<details>
<summary><b>D1</b> · Which finding model is shared · <code>ANSWERED: D1-a</code></summary>

**✅ Owner answer.** `D1-a`, given in chat on 2026-12-01 ("D1-a and add a note"). Class: Decided. Label: Owner answer. Scope: option a exactly as written in the Options table below (`findings-v1` plus `review-ledger/1` shared; `findings-v2` stays reflect's extension; a digest field maps stoprule in). Not part of this answer: the agents' suggestion that spec-panel may also carry findings-v2's `citations` and coverage fields as optional keys while the reflect-only fields (`reflect_category`, `deviation_class`) stay in reflect's adapter; RP-4 (#1001) may propose it, and it stays an Agent triage item until you answer it. Next: RP-4 plans the digest field; RP-5 (#1002) builds it; if RP-5's round-trip test cannot pass, this card is asked again. The options, labels and facts below are unchanged from the filed card.

**🆔 Identity.** Asked as "Which finding model is the one shared model?"

**❓ Need.**
- **Choice:** pick the single finding and ledger format that spec-panel, reflect and stoprule all read and write.
- **Why now:** on 2026-11-24 the review of #520 listed this choice as a hard prerequisite for every adapter, for stoprule's promotion (PR #940) and for #487's scoring inputs, and it has stayed open since (`issue-549-cross-compare.md` section 5; `issue-520-cross-compare.md` section 2, item 2).
- **Affected:** RP-4 (#1001, the plan), RP-5 (#1002, the code), RP-7 (#1004, stoprule commit); #520 acceptance item 1b; `src/superclaude/cli/review/` and `findings.md:103, 119-121, 554`.
- **Cost of waiting:** RP-4, RP-5 and RP-7 cannot start, and a second ledger shape could land before the decision (risk 3 in the spec).

**🏷️ Conflicts.** Two sources differ on whether stoprule's sealed ledger maps to `review-ledger/1`. `findings.md:554` and `issue-549-cross-compare.md` K3 say it "maps in part"; `issue-520-cross-compare.md` conflict C520-1 says it may not map fully. This may not be a proven conflict (Inference): "in part" and "not at all" can both be true of different fields. RP-5's round-trip test would settle it; neither source ran it.

**📚 Context.** *Words used:* **finding model** = the agreed fields of one review finding and its ledger row; **`findings-v1` / `findings-v2`** = the two finding formats in code, v2 being reflect's richer one; **`review-ledger/1`** = the ledger format spec-panel uses; **stoprule** = the spec-panel variant whose verdict a script computes from a sealed ledger; **digest field** = one extra ledger field that lets stoprule's report map in; **C520-1** = conflict 1 in the #520 comparison report; **OQ-7** = open question 7 of PR #940, when stoprule's ledger converges with the shared one. *Needs first:* nothing.

| Premise | Authority label | Source |
|---|---|---|
| 1. #520 acceptance item 1b asks for one shared finding model | Agent triage | `issue-520-pr-impact.md` section 2 |
| 2. PR #940 gives OQ-7 to "the #549 plan owner", but #549 records no such owner | Agent triage | `issue-549-pr-impact.md` section 3 |
| 3. No test has shown whether stoprule's recorded report round-trips into `review-ledger/1` | Unverified | spec, "Not verified" |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Keep `findings-v1` plus `review-ledger/1` as the shared model; `findings-v2` stays reflect's extension built on v1; a digest field maps stoprule in | Smallest change; reflect's code stays untouched; names the end condition for C520-1 and OQ-7 | Stoprule maps only "in part"; RP-5's test may fail | Yes · Yes |
| **b.** Make `findings-v2` plus `review-panel/1` the shared model | One richer model for everyone | Spec-panel and stoprule must move to v2; reflect contract risk | Yes, before RP-5 code · Yes |
| **c.** Build a new model that all callers map to | Clean slate | A third format; most work; delays RP-5 | Yes, before RP-5 code · Yes |
| **d.** Leave two models and reword #520 acceptance item 1 (do nothing) | No code | The ledger split stays; stoprule promotion has no home | Yes · Yes, owner only |

**⭐ Pick (agents').** **a**, because it is the smallest change that still gives one shared model. Beats b: touches reflect. Beats c: adds a third format. Beats d: leaves the split. Uncertainty: stoprule's mapping is unproven until RP-5's round-trip test runs.

**🔍 Unknowns.** Where the recorded stoprule report RP-5 would use is kept (look under `.dev/research/spec-panel-variants-877/`); whether stoprule's own tests exist.

**🔗 Effects.** Blocks RP-4, RP-5, RP-7. Touches #520 (superseded by the parent) and PR #940 (merged; its OQ-7). RP-5 must leave `src/superclaude/cli/reflect/` unchanged. Permission: N/A.

**🔀 Would flip.** RP-5's round-trip test cannot pass → **d** or a re-ask (trigger: the test fails with a named refusal; resolves: you, by asking again; no agent rewords #520 item 1b).

**🗨️ Response.** *Question:* which shared model: a (v1 plus ledger/1, digest field), b (v2 plus panel/1), c (a new model), or d (leave two, reword)?
- `D1-a` (v1 shared): records a; RP-4 and RP-5 plan the digest field; does not start any code.
- `D1-b` (v2 shared): records b; RP-5 is planned on v2; does not touch reflect.
- `D1-c` (new model): records c; RP-4 must design it; does not choose its fields.
- `D1-d` (leave two): records d; RP-5 closes with the reworded item named; does not merge anything.

If you wait or do not answer: RP-4, RP-5 and RP-7 stay blocked and the card stays open; no agent picks a model.

</details>

<details>
<summary><b>D2</b> · How workflow reaches the panel · <code>ANSWERED: D2-b</code></summary>

**✅ Owner answer.** `D2-b`, given in chat on 2026-12-02 ("D2-B", in one message with the other seven answers). Class: Decided. Label: Owner answer. Scope: workflow relies on reflect's default engine only; #520 item 4 is recorded as not covered until reflect's default changes; RP-11 closes as not planned with these words. The options, labels and facts below are unchanged from the filed card.

**🆔 Identity.** Asked as "How does workflow reach the panel?"

**❓ Need.**
- **Choice:** decide whether the workflow command's review step is changed to pass the panel engine to reflect.
- **Why now:** on 2026-12-01 PR #969 merged (workflow now passes `--depth quick` to reflect at quick depth), and workflow still reaches the panel only through reflect (`sc-workflow-protocol/SKILL.md:91`; `issue-520-pr-impact.md` sections 2 and 3).
- **Affected:** RP-11 (#1008), the workflow leg of RP-12 (#1009); #520 acceptance item 4; `sc-workflow-protocol/SKILL.md`; `tests/commands/test_workflow_command.py`.
- **Cost of waiting:** RP-11 and the workflow leg of RP-12 cannot start, and the parent cannot close with this card open.

**🏷️ Conflicts.** D2 and D3 interact (debate check INV-005). Under D2-b workflow reaches the panel only if reflect's default engine changes, and D3-a keeps that default at `legacy`. So D2-b with D3-a means workflow never reaches the panel, and #520 item 4 is recorded as not covered. This is a consequence of the two picks, not a source disagreement (Inference).

**📚 Context.** *Words used:* **panel** = the shared review kernel in `src/superclaude/cli/review/`; **reflect** = the audit command that checks finished work against its spec; **engine flag** = reflect's `--t2-engine` choice between `legacy` and `panel`; **Wave 4** = workflow's advisory review step; **advisory** = it reports and never edits the plan. *Needs first:* nothing (read with D3).

| Premise | Authority label | Source |
|---|---|---|
| 1. Wave 4 records `reflect_status` and `reflect_report_path` and stays advisory; Wave 4R repairs run on a copy (PR #903) | Agent triage | `issue-520-pr-impact.md` section 2 |
| 2. Reflect's `panel` engine is opt-in today | Agent triage | `issue-549-pr-impact.md` section 2 |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Wave 4 passes the engine flag to reflect (still through reflect, still advisory) | Closes #520 item 4 without changing reflect's default | Small edit to a skill other work reads (Wave 4R is off limits) | Yes · Yes |
| **b.** Rely on reflect's default only; record #520 item 4 as not covered until reflect's default changes | No workflow edit | Workflow never reaches the panel while D3-a holds | Yes · Yes |
| **c.** Leave it (do nothing): RP-11 closes as not planned | No work | Same gap as b, with no record of why | Yes · Yes |

**⭐ Pick (agents').** **a**. Beats b: b depends on a D3 flip you may never grant. Beats c: c records nothing. Uncertainty: none beyond the D3 interaction.

**🔍 Unknowns.** None found.

**🔗 Effects.** Blocks RP-11 and RP-12's workflow leg. Touches PR #969 (merged), PR #903 (merged, Wave 4R). Under b or c, RP-12's test asserts workflow's documented path instead. Permission: N/A.

**🔀 Would flip.** D3 answered b → **b** becomes workable (trigger: reflect's default flips after G-Q1; resolves: you). Otherwise N/A: no sensitivity step was run, and a flip would have to remove the need for a workflow edit.

**🗨️ Response.** *Question:* should workflow pass the engine flag: a (yes, through reflect), b (reflect default only, record not covered), or c (leave it)?
- `D2-a` (pass the flag): records a; RP-11 edits Wave 4 only; does not change reflect's default.
- `D2-b` (default only): records b; RP-11 closes as not planned with your words; #520 item 4 is recorded as not covered.
- `D2-c` (leave): records c; RP-11 closes as not planned; nothing else changes.

If you wait or do not answer: RP-11 and RP-12's workflow leg stay blocked and the card stays open.

</details>

<details>
<summary><b>D3</b> · Does reflect's default engine change · <code>ANSWERED: D3-b</code></summary>

**✅ Owner answer.** `D3-b`, given in chat on 2026-12-02 ("D3-B", in one message with the other seven answers). Class: Decided. Label: Owner answer. Scope: reflect's default engine flips to `panel` in RP-10 only after the blind-scored comparison G-Q1 passes. The options, labels and facts below are unchanged from the filed card.

**🆔 Identity.** Asked as "Does reflect's default engine change?"

**❓ Need.**
- **Choice:** decide whether reflect keeps `legacy` as its default engine, flips to `panel` after a quality test, or stops at shadow mode.
- **Why now:** reflect's default is `legacy` today (`SKILL.md:87`, read 2026-12-01), and the 15 shadow runs of #581 were not blind-scored, so they prove nothing about quality (`#520` comment 2026-11-17).
- **Affected:** RP-10 (#1007), G-Q1, `src/superclaude/cli/reflect/`, the reflect skill; D2 and D7 interact.
- **Cost of waiting:** RP-10 cannot start. The default stays `legacy` in code regardless.

**🏷️ Conflicts.** D3 and D2 interact (INV-005, see D2). Under D3-b the flip needs G-Q1, which needs a host (D7) and the headless-Claude rule answered (D8). If D7 is b or c, or D8 is unanswered or answered b (naming your answer or "D8 unanswered on <date>"), RP-10 closes with the default left at `legacy`, G-Q1 not run, and the work carried to #487.

**📚 Context.** *Words used:* **`legacy`** = reflect's current engine; **shadow** = the panel engine run beside legacy without changing results; **`panel` engine** = reflect through the shared kernel, opt-in; **G-Q1** = the blind-scored legacy-against-panel comparison; **blind-scored** = the judges do not know which engine produced which result. *Needs first:* D7 and D8 only if you answer b.

| Premise | Authority label | Source |
|---|---|---|
| 1. `--t2-engine panel` exists; `legacy` is default | Agent triage | `issue-520-pr-impact.md` section 2 |
| 2. Reflect contract 1.9.0 stays unchanged either way | Agent triage | `issue-549-pr-impact.md` section 2 |
| 3. Quality evals never block a merge | Inference | spec, "Gates" |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Keep `legacy`; any flip is a later issue (also the do-nothing choice) | No quality risk; parent closes without a default claim | The panel stays opt-in | Yes · Yes |
| **b.** Flip in RP-10 only after G-Q1 passes | Panel becomes default with evidence | Needs a host (D7) and D8; may stall RP-10 | Yes · Yes, owner only |
| **c.** Stop at shadow; no `panel` engine (RP-10 closes as not planned) | Least code | Throws away the opt-in engine already built | Yes · Yes |

**⭐ Pick (agents').** **a**. Beats b: G-Q1 has no host today (#487 has no code). Beats c: the opt-in engine is cheap to keep. Uncertainty: RP-10's wiring of reflect to the kernel is not yet designed (RP-4 records it).

**🔍 Unknowns.** Whether any G-A test passes at HEAD (RP-1 records it); whether D8 covers reflect live runs (`issue-487-cross-compare.md` section 4, risk 11).

**🔗 Effects.** Blocks RP-10. Touches #487 (carries the re-test if RP-10 closes under b without a host) and PR #581 (merged). Permission: N/A.

**🔀 Would flip.** D7 is a and D8 is answered a → **b** (trigger: G-Q1 can run; resolves: you, after reading its result). Otherwise N/A: no sensitivity step was run; a flip would need a blind-scored result.

**🗨️ Response.** *Question:* should reflect's default engine stay `legacy` (a), flip after G-Q1 (b), or stop at shadow (c)?
- `D3-a` (keep legacy): records a; RP-10 wires the opt-in engine only; does not flip anything.
- `D3-b` (flip after G-Q1): records b; RP-10 hosts G-Q1 and flips only on a pass; does not run G-Q1 without D7 and D8.
- `D3-c` (stop at shadow): records c; RP-10 closes as not planned; does not remove the engine already built.

If you wait or do not answer: RP-10 stays blocked, reflect's default stays `legacy`, and the card stays open.

</details>

<details>
<summary><b>D4</b> · Does tasklist stay a caller · <code>ANSWERED: D4-a</code></summary>

**✅ Owner answer.** `D4-a`, given in chat on 2026-12-02 ("D4-A Drop it"). Class: Decided. Label: Owner answer. Scope: option a as written in the Options table below: tasklist is not a caller of the panel; its designs enter only through RP-3 (#1000) and RP-13 (#1010); the #550 designs are not discarded. Next: RP-4 (#1001) records it. The options, labels and facts below are unchanged from the filed card.

**🆔 Identity.** Asked as "Does tasklist stay a caller?"

**❓ Need.**
- **Choice:** decide whether the retired tasklist command stays a planned caller of the panel.
- **Why now:** the tasklist command and skill were retired by PRs #632 and #633 (`install_retired_data.py:25, :72`, read 2026-12-01), yet #549 still names a tasklist module.
- **Affected:** RP-4 (#1001) wording; RP-3 and RP-13 (the #550 experiment designs); #549 Feature Summary.
- **Cost of waiting:** RP-4 cannot start (an agent pick is not an answer).

**🏷️ Conflicts.** N/A: no conflict

**📚 Context.** *Words used:* **caller** = a command that runs the shared panel; **#550 designs** = tasklist review experiments to be inventoried, folded in and re-tested. *Needs first:* nothing. *Premises:* tasklist is retired (Agent triage, `issue-549-pr-impact.md` section 2); the designs survive only as #550 work (Agent triage, `issue-549-pr-impact.md` section 4).

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Drop it as a caller; its designs come in only through RP-3 and RP-13 | Matches the code; no host to build | Tasklist ideas wait on the inventory | Yes · Yes |
| **b.** Restore a tasklist host first (a new issue) | Keeps tasklist as a caller | Large new work; reverses PRs #632 and #633 | Yes · Yes, owner only |
| **c.** Leave unanswered (do nothing; default a applies to RP-4's wording, marked provisional) | Keeps moving | Wording stays provisional | Yes · Yes |

**⭐ Pick (agents').** **a**. Beats b: b restores what was just retired. Beats c: c leaves RP-4 provisional. Uncertainty: N/A: none.

**🔍 Unknowns.** Which #550 designs are proven (RP-3 finds out).

**🔗 Effects.** Blocks RP-4. Touches #550 (moved under the parent; no write) and PRs #632 and #633 (merged). Permission: N/A.

**🔀 Would flip.** A proven design needs a tasklist host → **b** (trigger: RP-3 classes a design proven; resolves: you).

**🗨️ Response.** *Question:* drop tasklist (a), restore a host first (b), or leave it with a provisional default (c)?
- `D4-a` (drop): records a; RP-4 says tasklist is not a caller; does not discard the #550 designs.
- `D4-b` (restore a host): records b; a new issue is needed first; does not file it.
- `D4-c` (leave): records c; RP-4 uses a as provisional wording; does not make it final.

If you wait or do not answer: RP-4 stays blocked and the card stays open.

</details>

<details>
<summary><b>D5</b> · Is wonsol protected or provisional · <code>ANSWERED: D5-a</code></summary>

**✅ Owner answer.** `D5-a`, given in chat on 2026-12-02 ("D5-A"). Class: Decided. Label: Owner answer. Scope: option a: `wonsol` stays the default and stays provisional. **Correction (2026-12-02):** option a's text "gates pin determinism only" did not match today's code, because `tests/review/test_review_default_template.py:41` already asserts the default `== "wonsol"`. Under this answer RP-4 (#1001) plans changing that assert so the gates check only that the default pointer resolves to a packaged template; the default itself does not change. The options, labels and facts below are otherwise unchanged from the filed card.

**🆔 Identity.** Asked as "Is `wonsol` (the 3-reviewer default panel) protected by a gate?"

**❓ Need.**
- **Choice:** decide whether a test pins `wonsol` as the default panel, or the gates only pin that resolution is deterministic.
- **Why now:** `data/review-default.json` selects `wonsol` (read 2026-12-01); you kept it in PR #886 after its confirm test missed its bar, and #890 reports evidence defects.
- **Affected:** RP-4 (#1001) text; the gates in `tests/review/test_review_default_template.py`; panel templates.
- **Cost of waiting:** RP-4 cannot start.

**🏷️ Conflicts.** N/A: no conflict

**📚 Context.** *Words used:* **`wonsol`** = the 3-reviewer default panel template; **provisional** = may be replaced later; **protected** = a test fails if the default changes. *Needs first:* nothing.

| Premise | Authority label | Source |
|---|---|---|
| 1. `wonsol` is the default by PR #623 and was kept after PR #886's test missed its bar | Agent triage | `issue-549-pr-impact.md` section 3 |
| 2. #890 reports a counting defect and lost files in the evidence | Unverified | `issue-549-pr-impact.md` section 4 (#890 not read by search) |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Provisional: gates pin determinism only | Evidence is weak (#890); keeps room to change | Default can change without a failing test | Yes · Yes |
| **b.** Protected: a test pins it as default | Stable default | Locks in a choice with weak evidence | Yes · Yes |
| **c.** Leave (do nothing; default a applies) | No decision | RP-4 wording stays provisional | Yes · Yes |

**⭐ Pick (agents').** **a**. Beats b: the evidence is weak. Beats c: c leaves wording unfixed. Uncertainty: #890's claims are unchecked.

**🔍 Unknowns.** Whether #890's lost files can be found.

**🔗 Effects.** Blocks RP-4. Touches PRs #623 and #886 (merged) and #890 (linked only). Permission: N/A.

**🔀 Would flip.** A blind-scored result confirms `wonsol` → **b** (trigger: G-Q run passes; resolves: you).

**🗨️ Response.** *Question:* is `wonsol` provisional (a), protected by a test (b), or left (c)?
- `D5-a` (provisional): records a; RP-4 says gates pin determinism only; does not change the default.
- `D5-b` (protected): records b; RP-4 plans a pinning test; does not write it.
- `D5-c` (leave): records c; RP-4 uses a provisionally; does not final it.

If you wait or do not answer: RP-4 stays blocked and the card stays open.

</details>

<details>
<summary><b>D6</b> · Where the Fable and Tier 0 ban lives · <code>ANSWERED: D6-b</code></summary>

**✅ Owner answer.** `D6-b`, given in chat on 2026-12-02 ("D6-b", in one message with the other seven answers). Class: Decided. Label: Owner answer. Scope: the Fable and Tier 0 ban stays with #487; RP-8 closes as not planned; the tier file is not touched. The options, labels and facts below are unchanged from the filed card.

**🆔 Identity.** Asked as "Where does the Fable/Tier 0 ban live?"

**❓ Need.**
- **Choice:** decide whether one check in the panel code bans Fable and Tier 0 models for every packaged template, or the ban stays in #487.
- **Why now:** on 2026-12-01 only `reflect-*` templates are checked (`panel.py:80-134`; "Generic panels are not checked", `panel.py:87`), and the tier file holds `claude-fable-5-1` entries at lines 17, 23, 38 and 40.
- **Affected:** RP-8 (#1005); `src/superclaude/cli/review/panel.py`; `review-tiers.default.json`; `tests/review/fixtures/panel-golden-packaged-tiers.json`; #487 scope item 3.
- **Cost of waiting:** RP-8 cannot start, and a generic panel could resolve to Fable.

**🏷️ Conflicts.** N/A: no conflict

**📚 Context.** *Words used:* **Fable / Tier 0** = the model family and tier-file class that #487 scope item 3 forbids in product panels; **packaged template** = a panel template shipped with the code (`classic`, `live7`, `wonsol`, six `reflect-*`); **Opus ceiling** = #487's cap on Opus use. *Needs first:* nothing.

| Premise | Authority label | Source |
|---|---|---|
| 1. The tier file changed three times since 2026-11-24 | Agent triage | `issue-549-cross-compare.md` section 3, item 9 |
| 2. #487 has no code | Agent triage | `issue-487-pr-impact.md` section 2 |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** One check for all templates plus the tier-file entries; Opus ceiling stays in #487 | Closes the gap now; small | Must update the golden fixture in the same PR | Yes · Yes |
| **b.** Leave all policy to #487 (RP-8 closes as not planned) | No work here | #487 has no code and an open gate | Yes · Yes |
| **c.** As a, plus the Opus ceiling on `reflect-*` templates | Covers Opus too | Moves #487 scope here | Yes · Yes |

**⭐ Pick (agents').** **a**. Beats b: #487 cannot deliver soon. Beats c: the Opus ceiling belongs in #487. Uncertainty: N/A: none.

**🔍 Unknowns.** None found.

**🔗 Effects.** Blocks RP-8. Touches #487 (comment names what moved) and PR #941 (merged; it changed the golden hashes). Permission: N/A.

**🔀 Would flip.** #487 ships its policy code first → **b** (trigger: #487 merges a check; resolves: you).

**🗨️ Response.** *Question:* one ban check for all templates (a), leave it to #487 (b), or also the Opus ceiling here (c)?
- `D6-a` (one check): records a; RP-8 adds the check and updates the golden fixture; does not add an Opus cap.
- `D6-b` (leave to #487): records b; RP-8 closes as not planned; does not touch the tier file.
- `D6-c` (check plus Opus ceiling): records c; RP-8 also caps Opus on `reflect-*`; does not edit #487.

If you wait or do not answer: RP-8 stays blocked and the card stays open.

</details>

<details>
<summary><b>D7</b> · Who hosts quality evals · <code>ANSWERED: D7-a</code></summary>

**✅ Owner answer.** `D7-a`, given in chat on 2026-12-02 ("D7-A", in one message with the other seven answers). Class: Decided. Label: Owner answer. Scope: quality evals run on the existing hand-run rig (`.dev/eval-workspaces/tasklist-review-panel/`) now, #487 later. The options, labels and facts below are unchanged from the filed card.

**🆔 Identity.** Asked as "Who hosts quality evals (G-Q1, G-Q2)?"

**❓ Need.**
- **Choice:** decide where blind-scored quality evals run: the existing hand-run rig, #487 later, or nowhere.
- **Why now:** on 2026-12-01 #487 has no code and an unanswered owner gate (`issue-487-pr-impact.md` sections 1, 2 and 5); the hand-run rig exists under `.dev/eval-workspaces/tasklist-review-panel/`.
- **Affected:** RP-13 (#1010) when a design is proven; G-Q1 and G-Q2; D3-b.
- **Cost of waiting:** no quality eval can start. RP-13 can still close "none proven" if RP-3 finds none.

**🏷️ Conflicts.** N/A: no conflict

**📚 Context.** *Words used:* **G-Q1** = reflect engine comparison; **G-Q2** = re-test of proven #550 designs against the 16-defect ground truth; **hand-run rig** = scripts in `.dev/eval-workspaces/` and `.dev/research/346-review-loop-experiments/` run by a person; **Owner ruling** = your recorded judgment in place of a measured result. *Needs first:* nothing; no quality-eval run starts until D8 is answered.

| Premise | Authority label | Source |
|---|---|---|
| 1. Quality evals never block a merge | Inference | spec, "Gates" |
| 2. A run on an unserved or substituted model is INVALID | Agent triage | `issue-487-pr-impact.md` section 3 |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** The existing hand-run rig now; #487 later | Works today; no wait | Manual and slower | Yes · Yes |
| **b.** Wait for #487 | One proper host | #487 has no code; open gate | Yes · Yes |
| **c.** No quality evals; your judgment recorded as an Owner ruling | Fastest | No measured evidence | Yes · Yes, owner only |
| **d.** No answer (do nothing) | No commitment | Evals cannot start | Yes · Yes |

**⭐ Pick (agents').** **a**. Beats b: b stalls on #487. Beats c: c gives no evidence. Beats d: d blocks evals. Uncertainty: D8 may forbid even the hand-run rig.

**🔍 Unknowns.** Whether D8 covers the hand-run rig.

**🔗 Effects.** Blocks RP-13 (only when a design is proven) and G-Q1. Touches #487 (carries the re-test when RP-13 or RP-10 closes as not planned). Permission: N/A.

**🔀 Would flip.** D8 answered b → **b or c** (trigger: the rule covers the hand-run rig; resolves: you).

**🗨️ Response.** *Question:* quality evals on the hand-run rig now (a), wait for #487 (b), none with your ruling (c), or no answer (d)?
- `D7-a` (hand-run rig): records a; evals may run once D8 allows; does not start any run.
- `D7-b` (wait for #487): records b; RP-13, and RP-10 under D3-b, close as not planned naming your answer, re-test carried to #487; does not build #487.
- `D7-c` (no evals): records c; your judgment is recorded as an Owner ruling; RP-13, and RP-10 under D3-b, close as not planned naming your answer; does not claim a gate pass.
- `D7-d` (no answer): leaves the card open; nothing changes.

If you wait or do not answer: no quality eval starts and the card stays open; RP-13 still closes "none proven" if RP-3 finds no proven design.

</details>

<details>
<summary><b>D8</b> · Does the headless-Claude rule cover live runs · <code>ANSWERED: D8-a</code></summary>

**✅ Owner answer.** `D8-a`, given in chat on 2026-12-02 ("D8-A", in one message with the other seven answers). Class: Decided. Label: Owner answer. Scope: the headless-Claude backlog rule covers #487 only; the hand-run rig and reflect live runs are allowed. The options, labels and facts below are unchanged from the filed card.

**🆔 Identity.** Asked as "Does the headless-Claude backlog rule cover #487 and the live runs here?"

**❓ Need.**
- **Choice:** state which runs the headless-Claude backlog rule forbids. This is a fact only you hold, so the agents give no pick.
- **Why now:** #487's gate on this rule has been unanswered since its comments of 2026-11-17 and 2026-11-24 (`issue-487-pr-impact.md` section 5, Q1).
- **Affected:** any G-Q run (RP-13 and G-Q1 under D3-b); #487. It is not part of the parent close rule.
- **Cost of waiting:** no quality eval can start; if D8 stays unanswered or you answer b, RP-13, and RP-10 under D3-b, close as not planned and carry the work to #487.

**🏷️ Conflicts.** N/A: no conflict

**📚 Context.** *Words used:* **headless-Claude backlog rule** = your rule limiting unattended Claude runs (its text is not in these sources); **live run** = a run on real models, not a test with fakes; **hand-run rig** = see D7. *Needs first:* nothing. *Premises:* the rule's text and scope are unknown to the agents (Unverified, `issue-487-cross-compare.md` section 4, risk 11).

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** The rule covers #487 only | Hand-run rig and reflect live runs stay allowed | None known | N/A · Yes, owner only |
| **b.** The rule covers #487, the hand-run rig and reflect live runs | Strict reading | G-Q runs cannot start; work carried to #487 | N/A · Yes, owner only |
| **c.** The rule covers neither | No limit here or in #487 | Reverses your earlier note on #487 | N/A · Yes, owner only |
| **d.** No answer, default applies (do nothing) | No commitment | Every G-Q run stays blocked | Yes · Yes |

**⭐ Pick (agents').** None: this is your fact, not a design choice. Uncertainty: N/A: none.

**🔍 Unknowns.** The rule's exact words and date.

**🔗 Effects.** Blocks every G-Q run. Touches #487 (its own gate). Permission: N/A.

**🔀 Would flip.** N/A: no sensitivity step was run; a flip would have to remove your own fact.

**🗨️ Response.** *Question:* does the rule cover #487 only (a), also the hand-run rig and reflect live runs (b), neither (c), or no answer (d)?
- `D8-a` (#487 only): records a; evals on the hand-run rig may run once D7 allows; does not start one.
- `D8-b` (wider): records b; RP-13, and RP-10 under D3-b, close as not planned and carry the re-test to #487; does not cancel #487.
- `D8-c` (neither): records c; no limit applies; does not start any run.
- `D8-d` (no answer): leaves the card open.

If you wait or do not answer: every G-Q run stays blocked, the card stays open, and the parent close rule does not wait on it; RP-13, and RP-10 under D3-b, close as not planned naming "D8 unanswered on <date>".

</details>

<details>
<summary><b>D9</b> · When #549 closes · <code>ANSWERED: D9-a</code></summary>

**✅ Owner answer.** `D9-a`, given in chat on 2026-12-02 ("D9-A Close it now"). Class: Decided. Label: Owner answer. Scope: option a as written in the Options table below: #549 closes now, and RP-14 (#1011) replaces #549's own close rule (AC8) and still records AC4, AC5, AC6 and AC8 under card D11. Next: #549 is closed as not planned with a comment pointing to #992 and #1011. The options, labels and facts below are unchanged from the filed card.

**🆔 Identity.** Asked as "When does #549 close?"

**❓ Need.**
- **Choice:** decide whether #549 closes now, closes when RP-14 closes, or stays open indefinitely.
- **Why now:** on 2026-12-01 #549's items AC1, AC2 and the AC7 link are done, but its AC5, AC6 and AC8 (worktree and branch work) are pending and are your own rules (`issue-549-pr-impact.md` section 2).
- **Affected:** #549; RP-14 (#1011); the comment on #549.
- **Cost of waiting:** #549 stays open and no agent closes it.

**🏷️ Conflicts.** N/A: no conflict

**📚 Context.** *Words used:* **AC** = acceptance criterion; **tracker role** = #549 as the issue listing the programme's work, which moves to the parent. *Needs first:* nothing.

| Premise | Authority label | Source |
|---|---|---|
| 1. AC5, AC6 and AC8 are owner-set | Agent triage | `issue-549.json` body, acceptance list |
| 2. An old issue is closed only if fully superseded | Owner answer (2026-12-01, S4) | settled table |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Close now; you replace #549's close rule with RP-14 | Tidy tracker | Drops AC8 before it is met | Yes, reopen · Yes, owner only |
| **b.** Keep open with the mapping comment until RP-14 closes, then close | Keeps your AC8 rule | One more open issue for a while | Yes · Yes |
| **c.** Keep open indefinitely (do nothing) | No work | Never closes | Yes · Yes |

**⭐ Pick (agents').** **b**, because AC8 is your own rule. Beats a: a drops it unasked. Beats c: c never closes. Uncertainty: N/A: none.

**🔍 Unknowns.** None found.

**🔗 Effects.** Gates the close of #549. Touches RP-14. Permission: you type the go for the close write.

**🔀 Would flip.** You decide RP-14 replaces AC5 to AC8 → **a** (trigger: your words in chat; resolves: you).

**🗨️ Response.** *Question:* close #549 now (a), close it when RP-14 closes (b), or keep it open (c)?
- `D9-a` (close now): records a; an agent may close #549 after your typed go; does not close anything else.
- `D9-b` (after RP-14): records b; #549 gets the mapping comment and stays open; closes when RP-14 closes.
- `D9-c` (stay open): records c; #549 stays open; no close write.

If you wait or do not answer: #549 stays open and the card stays open.

</details>

<details>
<summary><b>D10</b> · What happens to #550 · <code>ANSWERED: D10-a</code></summary>

**✅ Owner answer.** `D10-a`, given in chat on 2026-12-02 ("D10-A", in one message with the other seven answers). Class: Decided. Label: Owner answer. Scope: #550 is closed as superseded once RP-3 and RP-13 close, with the owner's go at that time. The options, labels and facts below are unchanged from the filed card.

**🆔 Identity.** Asked as "What happens to #550?"

**❓ Need.**
- **Choice:** decide the fate of #550 after RP-3 and RP-13 do its work.
- **Why now:** on 2026-12-01 you moved #550 under the parent with no edit and no comment (owner answer S2); its inventory work is done by RP-3 (#1000) and RP-13.
- **Affected:** #550; parent close rule item (d).
- **Cost of waiting:** #550 stays open and the parent cannot close until you answer or mark the card moot.

**🏷️ Conflicts.** N/A: no conflict

**📚 Context.** *Words used:* **superseded** = every item of the old issue is done or mapped elsewhere. *Needs first:* nothing. *Premises:* S2 (Owner answer, 2026-12-01: #550 moved, no edit or comment); #550's claim and closeout both write comments, so agents cannot claim it (Agent triage, debate probe INV-001).

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Close #550 as superseded once RP-3 and RP-13 close (a write you grant then) | Complete mapping first | Needs your later go | Yes, reopen · Yes, owner only |
| **b.** Leave #550 open, excluded from the parent close rule | No write | An open issue stays after the work | Yes · Yes |
| **c.** You close it now | Immediate | Work not yet done | Yes, reopen · Yes, owner only |

**⭐ Pick (agents').** **a**. Beats b: b leaves a stale issue. Beats c: c closes before RP-3 and RP-13. Uncertainty: N/A: none.

**🔍 Unknowns.** None found.

**🔗 Effects.** Touches #550 (never written on by an agent), RP-3, RP-13. Permission: for a, you type the go when RP-3 and RP-13 are closed.

**🔀 Would flip.** RP-13 closes "none proven" → **b** (trigger: nothing left to supersede; resolves: you).

**🗨️ Response.** *Question:* close #550 when RP-3 and RP-13 close (a), leave it open (b), or close it now yourself (c)?
- `D10-a` (close later): records a; an agent may close #550 after your typed go; does not write earlier.
- `D10-b` (leave open): records b; the parent close rule excludes #550; does not edit it.
- `D10-c` (you close now): records c; you close it; agents write nothing.

If you wait or do not answer: #550 stays open and untouched and the card stays open.

</details>

<details>
<summary><b>D11</b> · Branch names and a unification worktree · <code>ANSWERED: D11-a</code></summary>

**✅ Owner answer.** `D11-a`, given in chat on 2026-12-02 ("D11-A", in one message with the other seven answers). Class: Decided. Label: Owner answer. Scope: branches follow the repo rule `<login>/issue-<N>`; no standing unification worktree; RP-14 records these words as replacing #549 AC5 and AC8. The options, labels and facts below are unchanged from the filed card.

**🆔 Identity.** Asked as "Branch names and a unification worktree?"

**❓ Need.**
- **Choice:** decide the branch naming rule and whether a standing unification worktree exists.
- **Why now:** on 2026-12-01 no `feat_review-panel/<name>` branch exists (`git branch -r`, `issue-549-pr-impact.md` section 2), and the repo rule is `<login>/issue-<N>[-words]`.
- **Affected:** RP-14 (#1011); #549 AC5 and AC8; every child's branch name.
- **Cost of waiting:** RP-14 cannot start. Until you answer, the repo rule applies.

**🏷️ Conflicts.** N/A: no conflict

**📚 Context.** *Words used:* **repo rule** = branch `<login>/issue-<N>[-words]`, worktrees made through Orca; **`issue-549-rpanel`** = the reporting worktree used for this review. *Needs first:* nothing. *Premises:* the repo rule is in CLAUDE.md (Agent triage); #549 P4 asked for `feat_review-panel/<name>` (Agent triage, `issue-549.json`).

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Repo rule `<login>/issue-<N>`; no standing worktree; `issue-549-rpanel` was a reporting worktree | Matches the repo; no extra worktree | Drops #549 P4's naming | Yes · Yes |
| **b.** Keep `feat_review-panel/<name>` | Matches #549 P4 | Breaks the repo rule | Yes · Yes, owner only |
| **c.** Create a standing unification worktree | One shared place | Conflicts with one-child-at-a-time | Yes · Yes, owner only |
| **d.** No answer, default applies (do nothing) | None | RP-14 stays blocked | Yes · Yes |

**⭐ Pick (agents').** **a** (until answered, the repo rule applies). Beats b: b breaks the rule. Beats c: c adds a worktree nobody needs. Beats d: d blocks RP-14. Uncertainty: N/A: none.

**🔍 Unknowns.** Whether the 13 `ironbelly/shadow-runs` commits landed under other hashes (RP-1 checks).

**🔗 Effects.** Blocks RP-14. Touches #549 AC5 and AC8. Permission: no worktree or branch is deleted without your typed go.

**🔀 Would flip.** N/A: no sensitivity step was run; a flip would have to remove the repo rule.

**🗨️ Response.** *Question:* use the repo branch rule (a), keep `feat_review-panel/<name>` (b), create a standing worktree (c), or no answer (d)?
- `D11-a` (repo rule): records a; RP-14 uses it and records your words as replacing AC5 and AC8 where you say so; deletes nothing.
- `D11-b` (keep old names): records b; RP-14 records the exception; creates no branch.
- `D11-c` (standing worktree): records c; a worktree must be made through Orca with an agent; does not make it.
- `D11-d` (no answer): the repo rule applies; the card stays open.

If you wait or do not answer: the repo rule applies, RP-14 stays blocked and the card stays open.

</details>

<details>
<summary><b>D12</b> · How #487 relates to the parent · <code>ANSWERED: D12-a</code></summary>

**✅ Owner answer.** `D12-a`, given in chat on 2026-12-02 ("D12-A", in one message with the other seven answers). Class: Decided. Label: Owner answer. Scope: #487 stays a sibling track; the telemetry format (RP-9) moves in. The Fable check part is moot because D6-b leaves that check with #487 (INFERRED). The options, labels and facts below are unchanged from the filed card.

**🆔 Identity.** Asked as "How does #487 relate to the parent?"

**❓ Need.**
- **Choice:** decide whether #487 is a sibling track, a sub-issue, or also gives up its spec refresh and tier data.
- **Why now:** on 2026-12-01 #487 has no code, its spec lives on a branch, and its own owner gate is unanswered (`issue-487-pr-impact.md` sections 1, 2 and 5).
- **Affected:** RP-9 (#1006) scope; RP-8; the comment on #487; the parent close rule.
- **Cost of waiting:** RP-9's scope cannot be fixed.

**🏷️ Conflicts.** N/A: no conflict

**📚 Context.** *Words used:* **sibling** = linked but not a child; **`lab`** = #487's planned `superclaude lab` experiment rig; **`review-telemetry/1`** = the shared record of model, tokens and cost per call. *Needs first:* nothing.

| Premise | Authority label | Source |
|---|---|---|
| 1. #487 is a different product (an experiment rig), size XL | Agent triage | `issue-487-pr-impact.md` section 1 |
| 2. A sub-issue would hold the parent open on #487's gate | Inference | `issue-549-cross-compare.md` section 4, R2 |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Sibling; only the Fable check (RP-8) and the telemetry format (RP-9) move in | Parent does not wait on #487 | Two tracks to keep aligned | Yes · Yes |
| **b.** Make #487 a sub-issue | One tracker | Holds the parent on #487's gate | Yes · Yes, owner only |
| **c.** Also move the spec refresh and tier data in | More done here | Grows scope; spec exists only on a branch | Yes · Yes |
| **d.** No answer, default applies (do nothing) | None | RP-9 scope unset | Yes · Yes |

**⭐ Pick (agents').** **a**. Beats b: b stalls the parent. Beats c: spec reachability is unverified. Beats d: d leaves RP-9 unscoped. Uncertainty: the spec branch's reachability.

**🔍 Unknowns.** Whether branch `346Claude-ab-experiment-artifacts` is still reachable.

**🔗 Effects.** Blocks RP-9's scope. Touches #487 (comment only, after your go), #489 (linked only). Permission: N/A.

**🔀 Would flip.** #487 ships code first → **b** (trigger: #487 gets a merged PR; resolves: you).

**🗨️ Response.** *Question:* is #487 a sibling (a), a sub-issue (b), also moved in more (c), or no answer (d)?
- `D12-a` (sibling): records a; RP-9 covers the shared fields only; does not edit #487.
- `D12-b` (sub-issue): records b; #487 is added as a child; does not hold other children.
- `D12-c` (also move spec and tier data): records c; RP-9 grows; does not edit the spec.
- `D12-d` (no answer): leaves the card open.

If you wait or do not answer: RP-9's scope stays open and RP-9 stays blocked; the card stays open.

</details>

<!-- issue-template: decision-cards -->




