# Scoring brief (Step 3: hybrid scoring and base selection)

You are an independent EVALUATOR. You are not an advocate and you do not know which variant "should" win. Score the three variants in `/home/coder/workspaces/worktrees/IronClaude/release-packaging/.dev/brainstorms/20261211-release-packaging/adversarial/`: `variant-1-opus-architect.md` (A), `variant-2-sonnet-analyzer.md` (B), `variant-3-haiku-backend.md` (C). They are competing requirement specs for the question in `../seed-brief.md`. The debate record is `debate/` and `invariant-probe.md`; the diff points are in `diff-analysis.md`. Score the VARIANT FILES AS WRITTEN (not the later converged debate position): the debate is used only as evidence for facts you may check.

## Source requirements (for requirement coverage RC): the 7 things the owner's brief demands (`/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/05-release-packaging.md`, section "What the design must produce")
R1 the chosen packaging with the reasons the other candidates lost; R2 the exact command lines for a whole release in order; R3 for each phase: which skill or mode runs it, what stops it, what resumes it, what it hands on; R4 the smallest change to each of the four existing designs and to issues 1267, 1269 and 1270 (listed, not made); R5 what is reused from existing skills; R6 every cut ("Deliberately left out"); R7 every assumed answer (recommendation first, then what flipping does). Plus the shared rules of `00-SHARED-CONTEXT.md` section 3 (smallest design, size ceilings, role words, read only, UNVERIFIED marks).

## Quantitative layer (weight 0.50), five metrics, each in [0,1] with the computation shown
- RC (0.30) = requirements R1..R7 matched in the variant / 7 (a match needs a section that answers it, cite the heading).
- IC (0.25) = 1 - contradictions / claims. List every internal contradiction you find (a statement that conflicts with another statement in the same variant) and the count of scorable claims you counted (a rough count is fine, say how you counted).
- SR (0.15) = concrete statements / (concrete + vague) over the substantive sentences of the Decision, Prep and Edits sections (concrete: numbers, named files, tokens, line cites; vague: "as appropriate", "best practices", "etc.", "should consider").
- DC (0.15) = resolved internal references / total internal references (e.g. "section 5", "step 3", "see Prep").
- SC (0.15) = variant H2 sections / max H2 sections among the three.
- quant_score = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC.

## Qualitative layer (weight 0.50): 30 binary criteria, MET (1) or NOT MET (0), each with Claim-Evidence-Verdict. No partial credit. MET needs a cited quote or heading; no evidence means NOT MET.
Completeness: C1 covers all explicit requirements R1..R7; C2 addresses edge cases and failure scenarios; C3 includes dependencies and prerequisites; C4 defines success or completion criteria; C5 says what is out of scope.
Correctness: K1 no factual errors or unsupported claims (spot-check at least three cited facts by opening the cited file); K2 approaches are feasible under the stated constraints; K3 terminology is used consistently; K4 no internal contradictions; K5 claims are supported by evidence or reasoning in the document.
Structure: T1 logical ordering; T2 consistent hierarchy; T3 clear separation of concerns; T4 navigation aids (keys, cross references); T5 follows the 12-section format asked for.
Clarity: L1 unambiguous language; L2 concrete rather than abstract; L3 each section has a clear purpose; L4 terms defined on first use; L5 actionable next steps or decision points are clear.
Risk coverage: Q1 at least 3 risks with likelihood or impact; Q2 a mitigation for each; Q3 failure modes and recovery; Q4 external dependencies and their failure; Q5 a way to detect the risk (monitor, check, trigger).
Invariant and edge-case coverage: E1 empty, single and maximum cases of collections (for example no tags, two prep PRs, an empty changelog section); E2 state across components or restarts; E3 guard-condition gaps (missing validation); E4 count or off-by-one traps (version sorting, heading counts); E5 interactions when parts combine (for example a prep merge followed by development moving).
qual_score = criteria met / 30.

## Output (your own file only; stub first, then fill)
Tables: (1) quant metrics per variant with the computation detail; (2) the 30 criteria x 3 variants with verdict and evidence of at most 15 words each; (3) subtotals per dimension and qual_score per variant; (4) combined score = 0.50 quant + 0.50 qual per variant, with a ranking, the margin between first and second, and the edge-case floor check (a variant scoring under 1 of 5 on E1..E5 is ineligible as base). Plain English, no em or en dashes, read only (no commits, no GitHub writes), do not set a model on any agent and start none, 70 to 130 lines. Final reply: only the output path, the three combined scores and one status line. If one lookup takes more than 4 minutes, narrow it and move on.
