# Notes 01: core-tools brainstorming and deep-recon (v7.2.1, commit 5b9138e)
Paths relative to /tmp/bmad-v7-analysis/src/skills/core-tools/

## bmad-brainstorming
- SKILL.md:10 purpose = generate "far more and far better ideas"; no step reads repo. SKILL.md:49 opens with "what are we brainstorming, and what's the goal"; "read anything they point you to" (user-supplied only). 
- customize.toml:22-29 persistent_facts empty by default; comment: "repo-wide context belongs in AGENTS.md (see bmad-project-context), which every skill already sees". Optional `file:{project-root}/**/project-context.md`. => C1 Advisory-by-delegation at best (hope that AGENTS.md exists); not a step.
- mode-facilitator.md:5 "You do not supply ideas" (agent forbidden to propose in facilitator mode) => agent cannot raise "this exists already".
- converge.md:13-18 convergence moves (Affinity, Impact-Effort, NUF "New, Useful, Feasible", MoSCoW). No "exists already / reuse" move. NUF "Feasible" is score 1-10, not a check.
- finalize.md:21 intent doc "drop straight into a downstream skill (bmad-agent-po, bmad-agent-pm)"; no field for existing-system / prior-art.
- headless.md:23 `context` input = file paths or text the caller gives.
- Verdict: C1 Absent (no step), C2 Absent, C4 Absent, C5 Absent for architecture/placement (techniques compare ideas, not placements), C6 Present as ideas log (ideas.py add --type direction/decision) but no effect-on-design check.

## bmad-deep-recon (the only repo-reading skill in core-tools)
- SKILL.md:12 four services incl "Codebase, which researches this repository"; description line 3 "research the codebase", "research how X works here", "why is X built this way". On demand, not invoked by brainstorm/PRD flow (grep later).
- SKILL.md:17 "research firewall": project context (tickets, briefs, PRDs, code, memory) "shapes what to ask, never what is true". Inadmissible as evidence.
- codebase.md:9 roles: locators, analyzer, historian, verifiers. codebase.md:11 questions must NOT state intent: "how does a job run end?", not "where would cancellation go?". codebase.md:17 excludes plans/specs/stories/tickets dirs from search. codebase-analyzer.md:5 "A document that plans a change still to be made (a spec, story or ticket) is not evidence". => deliberately blind to the planned feature and to other specs; does not look for overlap.
- codebase.md:17 lists existing run folders and ADRs by title; opens one only when the ask names it ("a document in context gets repeated whether or not it still holds"). => prior-docs awareness is title-listing only.
- codebase.md:27 `recon_kit.py anchors` re-finds every citation ("exits 0"); verifiers re-check claims; verdict verified/disputed/overturned/unverified. => ENFORCED evidence discipline within this skill (script exit code + "A question is done when anchors exits 0 and each of its refs has a verifier's line").
- codebase.md:31 "Decisions found" proposes ADRs from history.
- codebase-historian.md:5 follows commit -> PR -> linked issue, "only through a commit you cite". Issue/PR reading is bounded to cited commits, not a search of open/in-flight issues.
- codebase.md:3 output "with no recommendation in it". It does not decide reuse.
- Codebase mode has plan gate (codebase.md:13) = one human stop.
