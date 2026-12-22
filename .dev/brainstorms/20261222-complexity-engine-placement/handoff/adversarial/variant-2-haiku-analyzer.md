# Parallel three-reader consensus for complexity judgments

## 1. Mechanism and example

Test three concurrent, independent readers: Haiku, Ember and Luna. This is an evaluation candidate, not a deployment decision. Keep the prior hybrid placement unchanged. Count directly observable facts once, then send identical cleaned evidence and only judgment questions to each reader. Freeze factor definitions and the mapping to Simple, Medium and Complex across treatments [P1, Requirements].

Require three valid answers per judgment factor. Accept an exact two-of-three factor score, then apply the frozen mapping once. Three different scores withhold the level. Do not vote on whole-issue levels. This majority rule experimentally changes the prior policy of withholding on any disagreement [P2, What makes a rating usable].

Counterexample, not a production formula: suppose either of two difficulty flags makes an issue Medium. Three readers answer (yes, no), (no, yes), and (no, no). Voting on final levels gives Medium; per-factor majority gives (no, no), hence Simple. Section 3 checks whether such a combined answer is supported and internally consistent.

## 2. Evidence and authority boundaries

At filing, use the complete eligible record available then. Keep one verified filing record and one current claim revision. At claim, map added, removed and edited evidence to all affected factors, reassess only those, and carry unaffected scores unchanged. Preserve old answers and each change reason. Hide earlier ratings, routes, hours, future evidence and reference answers from prediction readers [P1, Requirements; P2, Claiming the work].

A failed comment after creation remains an unresolved safety failure: preserve the error, independently establish whether creation succeeded, and mark incomplete evidence explicitly. This proposal does not claim that remedy works [P2, Filing]. Rating neither launches work nor changes approval, sizing or package authority.

## 3. Missing answers and shared mistakes

Reject duplicate, stale, missing or extra answers before voting. Check every cited passage in context, including negation. Apply frozen cross-factor consistency rules to the assembled scores; majority cannot settle a contradiction. Withhold on missing required evidence, unsupported decisive answers, unresolved contradictions, abstention, three-way ties, unavailable readers, or unknown, substituted or duplicate served models. Do not replace a failed reader silently.

A dissenting high score is retained, not automatically outvoted as harmless. If its cited evidence establishes a frozen severe-risk condition inconsistent with the proposed level, withhold pending resolution. Otherwise preserve dissent and measure its correctness. Shared errors remain possible even with unanimity. Earlier readers agreed on 11 of 12 levels but matched only 6 and 7 provisional labels; those labels were not independently established truth [S1, Totals; What it means].

## 4. Calls, delay and independence

Best case is zero model calls when counting suffices or claim evidence changes no judgment factor. Otherwise best and worst are three calls in one concurrent wave, with no sequential model wait and no automatic retry. Wait for all three or the frozen deadline. A timeout produces no usable level. Completion time is the slowest call plus preparation and validation; token work sums all three inputs and outputs. Neither latency nor savings has been measured.

The panel selects requested models; it does not prove who answered or received the evidence. Existing selection output records requested seats and models [S2, lines 686-727]; configuration explicitly warns that availability and served identity need separate evidence [S3, environments]. Require per-call identity and trusted delivery records. Use fresh isolated contexts, no shared replies, restricted reads, secret screening and demonstrated denial of reference-answer access. These controls are unverified. Maintain one rubric and combiner.

## 5. Paired comparison and reversal conditions

Use identical paired development cases and evidence for script-only, each individual reader, a stronger single-reader control, three-reader factor majority, final-level voting and withholding-on-disagreement. Reuse the same frozen independent replies when comparing combination rules. Compare individual readers on the same cases to isolate reader identity; compare each with the combined panel to isolate added readers. Repeat development cases to measure instability, not to select favorable answers.

Report exact accuracy separately at filing and claim, corrections versus regressions, severe underestimates, missing ratings, repeated-answer stability, latency and token work. Include code and knowledge work. Parallel consensus loses if a strong single reader matches accuracy and severe-miss protection with less work, if shared errors dominate, or if additional invalid or withheld results erase its gains. Development evidence alone selects one candidate [P3, steps 5-6].

## 6. Blind reference ratings and confirmation

Use two independent blind human raters. Each verifies completed work against the requested scope at filing and claim, without predictions or the other's answer. Resolve differences from verified evidence or record unresolved references before scoring. Keep shared work in one group and reference answers inaccessible to predictors.

Freeze rules, scorers, cases, group split and denominators before scored calls. Test the single development-selected candidate once on untouched groups. Require at least 80% exact separately at filing and claim, never pooled. Missing predictions count as misses against fixed totals. Preserve safeguards, prohibit automatic reruns, and report insufficient coverage as insufficient evidence. No experiment was run here; there is no success claim [P3, steps 2 and 6].

## References

- [P1] *Complexity engine: what it must do*, Requirements.
- [P2] *Where issue complexity ratings belong*, Filing, Claiming the work, What makes a rating usable, Proving what actually ran.
- [P3] *Consolidated approach*, Eight steps and required handoffs.
- [S1] `docs/reference/complexity-rescore-evidence.md`, Totals for all 12 holdout items; What it means.
- [S2] `src/superclaude/cli/review/panel.py`, selection result construction.
- [S3] `src/superclaude/cli/review/data/review-tiers.default.json`, environments.
