# Notes 03: bmad-facilitate engine + method doc-templates (v7.2.1). Base /tmp/bmad-v7-analysis/src/skills/
All PRD/arch/UX/brief docs are templates run by core-tools/bmad-facilitate; agents (John pm, Winston architect, Sally ux, Mary analyst) call it (method/bmad-agent-pm/SKILL.md:26-27,52-60).

## Engine (core-tools/bmad-facilitate)
- SKILL.md:58 "Read every supplied input in full before asking questions" (inputs = what the caller/user supplied; templates name them in `inputs:` comment).
- SKILL.md:64 research subagents for "external facts"; "suggest bmad-deep-recon for deep research" (external research, not repo).
- SKILL.md:74 "Never invent or default required `inputs` or resolve contradictions silently." SKILL.md:92 "Tag every unconfirmed inference `[ASSUMPTION: ...]`". => C7 labelling of unconfirmed claims = ADVISORY text; finalize step 4 "Triage: walk standing [ASSUMPTION] tags and open questions; resolve blocking items" (references/finalize.md:30).
- references/finalize.md:5-11 Depth tiers: Quick (fast mode, lowest stakes: skip reconciliation, no skill subagents), Standard (one combined review-and-polish pass), Thorough (multi-part/high-blast-radius/regulated: per-source reconciliation subagents + parallel review subagents). Review = rubric walker + fresh reader + configured reviewers (finalize.md:17-19).
- finalize.md:27 step 1 structural check: zero `<!-- open -->` markers, no TBD/TODO placeholders, companions exist, lint hook. ENFORCED mechanically but only for completeness/format (section present and filled), not truth of content. `progress.py` emits next_phase finalize (SKILL.md:84-86).
- finalize.md:33 step 7 user read: share "three lowest-confidence decisions or standing assumptions".
- references/rubric-general.md:4 "Honest: what is unknown or inferred says so".

## Method guidance (method/bmod-method/doc-templates/guidance-method.md)
- :11 "When an upstream or parent document exists ... read it first and ask only for what this level adds or narrows." (inheritance from BMad parent docs only)
- :17-19 stakes: hobby -> light, "run no reviewers"; regulated -> ask not default.
- :48 spec_lint.py findings "advisory nudge".
- :50-52 "The level below": push detail down; review finding that grows scope goes to lower level/open questions.

## Templates (steering comments). Template comment `opening/inputs/stance` are instructions to the facilitating agent (SKILL.md:46: "template rules override this skill").
- template-prd.md:23 opening: "Whether this is a new product or a change to an existing one, which decides how much of what exists the document must respect."; :25 inputs: "For a change to an existing product, read the code or its architecture document before asking anything it answers." (ADVISORY, comment). done-when :29 has nothing on existing code.
- template-prd-epic.md:22 opening: "Read before asking anything: the parent PRD..., any architecture document, and the code built so far." ADVISORY. :24 inputs "the architecture document or the live code; tracker comments on the epic". done-when :28 nothing on existing code. (tracker comments on THE epic only.)
- template-prd-program.md:23 opening: "legacy modernization, net-new greenfield, or hybrid" + "existing architecture context to read first".
- template-brief.md:25 inputs: "Only the user knows the idea..." (no code step) analyst template. 
- template-arch-spine.md:20 stance: "on brownfield, inspect the codebase first and ratify live conventions." :22 opening "Read ... and live codebase before asking anything they already answer." :24 inputs "existing codebase". ADVISORY (comment). Section "Context and inherited invariants" :41 "note brownfield conventions ratified from code". Done-when :34 no codebase item.
- template-arch-epic.md:8 description "Epic tech design against live code"; :10 facilitation_order includes `codebase-grounding`; :19-21 "Design strictly for this epic against real shipped code"; :23 opening reads "live codebase modules touched by this epic before asking anything"; :47-48 section "## Codebase grounding": "Live modules, existing data models, APIs, auth/telemetry conventions, and test patterns inspected in the repo that this epic builds on or extends."; :38 done-when "Live repo seams are grounded in real modules". RECORDED in output; section required (finalize step 1 requires no open marker) unless settled-out. This is the strongest C1 hook, scoped to the architecture epic doc.
- template-arch-epic.md:73 "Spine impact" + :36 contract.yaml registered in Contract index; :51 "Story seam contracts" (concrete API endpoints/event schemas shared by stories or sibling epics) => C3 inside the epic, for contracts the epic itself defines.
- template-arch-spine.md:68-69 Contract index: "Pointer table for cross-epic contracts (Contract | Status | Owning epic | Canonical path)".
- rubric-architecture.md:6 item 4 "Reality and inheritance: named technologies, versions, and starters are web-verified or live-project-confirmed rather than asserted from training data ...; brownfield conventions are ratified rather than contradicted; ... AD-n IDs stay unique". Used by Review "rubric walker" (finalize.md:17), so it's a LLM review lens, depth-dependent.
- template-solution-design.md:6 description "technical RFC"; :35 done-when "at least two realistic alternatives are fairly weighed"; facilitation_order :9 includes `options-considered`. => C5 alternatives in RFC/decision-record/tech-evaluation (options-considered, "including build/keep-current").
- template-tech-evaluation.md:26 opening "what already exists in the stack"; :35 done-when "all serious candidates (including build/keep-current) were web-verified and scored".
- template-decision-record.md:10 options-considered.
- template-migration-plan.md:24 "Read any live schemas or existing architecture docs first."
- template-ux-epic.md:24 "affected shipped UI" read before asking; :14 lint.
- Lint hook: `lint: uv run spec_lint.py "{doc}"` on prd, prd-epic, prd-program, arch-epic, decision-record, ux-epic; guidance-method.md:48 says its findings are "advisory nudge". Content to check later: scripts/spec_lint.py (EARS/format).
