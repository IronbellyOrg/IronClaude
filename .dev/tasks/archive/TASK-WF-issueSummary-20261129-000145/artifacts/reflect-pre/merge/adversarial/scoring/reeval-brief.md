# Position-Bias Re-evaluation Brief (scoring-protocol.md A.5)

A = /home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/merge/adversarial

Two independent evaluations (Pass 1 in order V1, V2, V3; Pass 2 in order V3, V2, V1) disagree on the six criterion-variant pairs below. For each pair: two independent evaluations disagree on this criterion for this variant. Re-evaluate the criterion with both pieces of evidence. Your verdict is FINAL.

Read first: A/scoring/qual-brief.md (the literal criterion reading for a reflect UC-1 reviewer card, and the CEV rule: MET needs a specific quote or line from the variant, otherwise NOT MET), /home/coder/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md section A.2, the variant files A/variant-{1,2,3}-original.md, and any line either pass cites (read it yourself; if a pass cites a rule or template, check that the rule really applies to this criterion as written).

## The six disagreements (both passes quoted verbatim from A/scoring/qual-pass-1.md and A/scoring/qual-pass-2.md)

1. C4 Defines success/completion criteria, V3
   - Pass 1 (MET): "Met (narrowly): no correction section, but F6 states a correction and how it is checked." Evidence: V3:20 "Update all instances of same hash, not just key; planned tests catch mismatch." Other findings imply fixes without success conditions (reviewer-3-calibration.md:15).
   - Pass 2 (NOT MET): "Only F6 states a correction with a checkable condition; none of the four Blocking findings (F1-F4) that carry the FAIL verdict says what would resolve it, and there is no correction section." Evidence: V3:20 is the only correction; V3:15-18 state gaps only. Searched: header, Deviations, Adherence summary, Notes.
2. K1 No factual errors or hallucinated claims, V1
   - Pass 1 (NOT MET): F5 calls the reserve harmless, which the lines do not support (V1:19 "Harmless reserve"; PLAN:46 acceptance check; PLAN:55 documentation; STORY:41 "UNVERIFIED"; all three Round 2 advocates rejected "harmless", transcripts/round2-advocate-1.md:17-19, :136); and V1:24 "Reviewer header said three Medium but table has four" while V1:9 reads only "**Total deviations:** 6".
   - Pass 2 (MET): every finding's facts match the cited lines (ccsession-models.json:130-147 no Terra, :160 has it; Ember only at review-tiers.default.json:13; Makefile:126-130 copies only, :218-226 flags extras; test_implement_launch_alias.py:29-30 "lacks fable"; SPEC:363 slots under .dev/evals/). The header-count remark is scored under K4.
3. T5 Follows conventions of the artifact type, V3
   - Pass 1 (MET): same header fields and table columns (V3:3-9 header; V3:13 table header).
   - Pass 2 (NOT MET): has the reviewer-card skeleton, but its Adherence summary gives no adherent count, which the reviewer-card template requires ("Spec units audited: N", "Fully adherent: N", ~/.claude/agents/reflect-reviewer.md:89-92). Evidence: V3:24.
4. R4 Considers external dependencies and their failure scenarios, V1
   - Pass 1 (MET, narrowly): considers the external eval-framework layout and the failure an existence requirement would cause (V1:19); names downstream consumers (V1:16 "#916/#917 consume route from PR").
   - Pass 2 (NOT MET): names Claude Code discovery and the Agent schema only as unverified (V1:28); no failure scenario stated for either. Searched V1:15-20, Adherence summary, Notes.
5. E1 Addresses boundary conditions for collections (empty, single-element, maximum size), V3
   - Pass 1 (MET): identifies members wrongly inside and outside the ID collection under each source (V3:18), checked against ccsession-models.json:130-147, :143-146, :167-168 and review-tiers.default.json:11-13.
   - Pass 2 (NOT MET): raises the slots folder only as a wrong location; no empty, single-element or maximum case identified. Searched V3:15-20, Adherence summary, Notes.
6. E2 Handles state variable interactions across component boundaries, V2
   - Pass 1 (NOT MET): its finding is a missing probe question, not shared state; V2:15's proxy-versus-gateway point concerns behaviour at two hops, not a state variable. Searched V2:15, :19, :23-25, :29.
   - Pass 2 (MET): the same request state (model in no allowed tier) is handled by two components, the local proxy and the downstream gateway, and the card says one does not establish the other (V2:15 "Reading local forwarding is not downstream acceptance.").

## Output: exactly one file, A/scoring/qual-reeval.md

STUB FIRST, then fill. Use exactly this row shape (the orchestrator parses it mechanically; the last cell is exactly `MET` or `NOT MET`):

```markdown
# Position-Bias Re-evaluation (final verdicts)

| Criterion | Variant | Reasoning (which pass's evidence holds and why) | Evidence (variant quote or line) | Verdict |
|---|---|---|---|---|
| C4 Defines success/completion criteria | V3 | ... | ... | MET/NOT MET |
| K1 No factual errors or hallucinated claims | V1 | ... | ... | MET/NOT MET |
| T5 Follows conventions of the artifact type | V3 | ... | ... | MET/NOT MET |
| R4 Considers external dependencies and their failure scenarios | V1 | ... | ... | MET/NOT MET |
| E1 Addresses boundary conditions for collections | V3 | ... | ... | MET/NOT MET |
| E2 Handles state variable interactions across component boundaries | V2 | ... | ... | MET/NOT MET |
```

Write only that file. No product edits, no git, no mutating Bash, no network, no headless claude. Return only the path and a one-line status.
