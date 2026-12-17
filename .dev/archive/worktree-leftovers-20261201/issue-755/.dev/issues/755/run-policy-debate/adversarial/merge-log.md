# Merge log: Orca Run policy (issue 755)

Base: Variant 1 (`adversarial/variant-1-sonnet-architect.md`). Plan: `adversarial/refactor-plan.md` (11 changes, auto-approved). Output: `/home/coder/workspaces/worktrees/IronClaude/issue-755/.dev/issues/755/run-policy-debate/merged-recommendation.md` (1135 words by `wc -w`, comments included; limit 1200).

Format note: the task asked for a decision document with six fixed sections, so the base's five sections (Position, Strongest arguments, Risks and mitigations, When to abandon, Unverified claims) were mapped onto them, not kept as headings. Position and abandon triggers went to Recommendation; Risks went to the table and rules; Unverified claims kept their own section.

## Per-change status

| # | Status | Where in the merged document | Note |
|---|---|---|---|
| 1 | Applied | Recommendation; table row "Unread inbox risk" | Claim narrowed to "unbound-inbox class"; the four named leftovers (stopped wait, unbound coordinator, unacked batch, fence) are stated. The base's "Strongest argument 1" has no heading of its own in the merged form, so the narrowing sits in the Recommendation. |
| 2 | Applied | Rules, "Stray-Run detector" | Allowed set = bound Run plus Runs already ledgered when the rule ships; legacy Runs named as invisible. |
| 3 | Applied | Recommendation; Rules, "Second Run" | Three preconditions plus cap of 2 labelled as a proposal. Abandon triggers folded into the Recommendation's "Revisit" sentence. |
| 4 | Applied | Rules, "Rollover"; INV-008 | No rollover with open workers; owner decision in chat. |
| 5 | Applied | Rules, "Unread-question age check"; INV-001 | N left unset; marked as needing code or a contract duty. |
| 6 | Applied | Rules, "Batches"; INV-022 | Written as a required contract line whose content waits on the owner or Orca; no answer invented. |
| 7 | Applied | Table row "Stuck batch"; Rules, "Batches" | Three causes. The unknown-type wording ("never silently acked", not "held") was not repeated as a hold claim. |
| 8 | Applied | Rules, "Restart" | Test is a precondition of the single-Run default as well. |
| 9 | Applied | Table row "Per-task history"; Rules, "Task titles" | One open title per issue number; closeout title use only without a dispatch id. |
| 10 | Applied | Rules, "Enforcement limit"; INV-030; table row "Enforcement" | States that detection is after the fact. |
| 11 | Applied | Rules, "Binding" | Three branches named. |

## Changes NOT being made (checked, not applied)

- V2 "many Runs by default under four conditions": not applied. Many Runs appear only as the comparison column, and the second-Run path is gated by Change 3.
- V2 "close and ledger-mark a Run done so the sweep skips it": not applied. The table says no done mark that the sweep honors was found.
- V2 "no worker in a Run without a live wait" as a standalone rule: not applied; it appears only inside the table's Many Runs cell ("one live wait per Run") and the second-Run precondition about two live waits.

## Other content kept or added

- Kept from base: "report a fenced or stuck consumer to the person at once; fix is `run-use` rebind" (Rules); unverified items from the base's list.
- Added from the supporting files without a plan number, as the task required: the six HIGH invariant items with a plain-words line and a resolver (INV-001, 003, 007, 008, 022, 030); S-002, C-005, X-002 with confidences from Round 2 (S-002 V1 55 / V2 52; X-002 V1 58 in R2A1, tie 50 in R2A2; C-005 R2A1 V1 55, R2A2 tie 50, summarised as "slight V1 edge or tie").
- UNVERIFIED labels kept: all six from the base, plus those V2 and the probe carried (two waits or two bindings, Run scope per project, cost, unopened-file line numbers, close or archive path). Inference labels kept. The cap of 2 is labelled a proposal.
- No Orca fact was added. Line numbers were left out of the document; the Round 2 files advise citing phrases, not lines (A-005).

## Post-merge check

- Structure: one H1, six H2 sections in the requested order; one table with the seven requested rows in the requested order; each section has one provenance comment; a header comment names Variant 1 as base. Pass.
- Internal references: change numbers in rules and comments (#1 to #11) all exist; INV-001/003/007/008/022/030 each appear once in Open items and are cited from Rules where relevant (INV-022 in Rules was removed from the body to save words and appears only in Open items, so the Rules bullet "Batches" carries the requirement itself). S-002 refers to Change 3, which is present. Pass.
- Contradictions: (1) The Recommendation says the rule is "a contract rule plus a phrase-pinned test, not new code", while the age check (Change 5) and any detector need code or a contract duty. The age-check bullet states that, but the Recommendation sentence is stronger than the whole rule set. Left as the plan wrote it; the orchestrator may want to add "except the detector and the age check". (2) S-002 is listed as unresolved while the merge writes the conditions in; the entry says so, so it is consistent. (3) The table says closeout and the observer "work unchanged" under one Run; INV-026 and INV-027 in the probe (MEDIUM and LOW, not in the plan) note this holds only while the caller is bound to the same Run. Not added, since the plan did not include them. No other contradiction found.
- Word count: 1135, under 1200. No emojis. No git or Orca command run.
