# Notes 10: scale routing and process weight (C9, C10). Base /tmp/bmad-v7-analysis/src/
## Routing rules read
- docs/start/how-bmad-works.md:73-85 route table; :75 typo/label edit -> "Ask your AI coding tool directly with no BMad skill needed".
- skills/method/bmad-build/customize.toml:33 route="auto"; :37-44 route_selection: estimate lines; "100 lines or fewer: oneshot. Otherwise: full. If the change touches more than five files and is not simple or mechanical, consider upgrading to full."; :105 review="quick" default (auto maps oneshot->quick, full->thorough only when review="auto", :101-103).
- bmad-build/workflow.md:25-31 scope standard 900-1600 token plan, single goal; "Neither limit is a gate."; step-01:79-91 multi-goal check HALT, offers Split.
- bmad-build/plan-template.md:59 and :100 and :38,47,69: Code Map, Design Notes, Boundaries, Tasks sections "Delete this section if route is oneshot".
- bmad-build/step-02-plan.md:5 "No intermediate approvals"; checkpoint 1 plan approval exists only when route != oneshot (step-02:35 `{% if workflow.route != "oneshot" %}`).
- method/bmod-method/help/altitudes.md:10-23 four altitudes by blast radius/coupling; help/greenfield-vs-brownfield.md:38 "Size alone never pushes a brownfield change up a tier".
- po workflow.md:63-68 intake sizes "from its blast radius"; slice.md:3-10 "The altitude comes from the work itself, never from team size or time".
- bmad-facilitate references/finalize.md:5-11 Depth tiers Quick/Standard/Thorough; guidance-method.md:13-19 stakes (hobby: "run no reviewers").
- Architect SKILL.md:41 "One story fitting existing repo patterns: bmad-build (no architecture document)".
- evals/core-tools/bmad/cases.json: 118 cases incl ids alt-trivial-typo, alt-standalone-story, alt-standalone-epic, alt-initiative, alt-program (routing tests; grading method not read: UNVERIFIED).

## SMALLEST route
(a) No BMad: typo/label edit (how-bmad-works.md:75): 0 steps, 0 artifacts.
(b) Smallest BMad route: `/bmad-build <intent>` auto->oneshot (~100 lines or fewer, scenarios/make-a-small-change.md:23):
 - step files: step-01, step-02, step-oneshot = 3 (+ workflow.md).
 - artifacts: 1 plan-<slug>.md (status draft->in-progress->built), optional deferred-work.md entries (no duplicate check), 1 local commit (step-oneshot.md:108). Code Map and Design Notes deleted from plan on oneshot (plan-template.md:59,100).
 - agent runs: investigation subagents "When you can" (step-02:11) >=0; review: 1 quick-lens subagent by default (customize.toml:115-127); implementation in-session (no impl subagent). So >=1 subagent launch.
 - human stops: none by design (step-02:5), except dirty-tree HALT (step-01:78), multi-goal HALT (:79-91), Open Questions HALT (step-02:44), HALT on fix not simple (step-oneshot:86-87).

## MEDIUM route (one capability, 3 stories, brownfield; start-in-an-existing-codebase.md:10)
 - Plan: Sofia SPEC -> epic-<slug>.md + .memlog.md + tickets/tickets.toml; optional John prd-epic; slice; validate (fresh-context subagents, validate.md:3, validate.md:7 "always" on draft breakdown); refine epic; 3 story-*.md. Optional ux-epic (+EXPERIENCE.md), arch-epic (+contract.yaml).
 - Build per story: bmad-build full: step-01..05 (5 step files), 1 plan file, >=1 implementation subagent (customize.toml:85-99), 1 quick review subagent by default (:105), plan-approval checkpoint (step-02:46-68).
 - Epic end: bmad-retrospective (1 retro file; invokes bmad-review lenses; git_evidence.py pre-pass; aggregate views), Sofia close.
 - Count (3 stories, default config, minimum named by step text): documents 10 (epic, memlog, tickets.toml, 3 stories, 3 plans, retro) +up to 5 optional (prd-epic, ux-epic, EXPERIENCE.md, arch-epic, contract.yaml); subagent launches >=10 (1 validation, 3x(1 impl+1 review), 3 bmad-review lenses in retro per retrospective/workflow.md:85) ; human approvals: scope confirm, slice draft, per story plan approval (3), mark done (3), retro verdict, close = ~10. Not a token estimate.

## LARGEST route
 - Program/initiative with team: docs/scenarios/plan-a-feature-as-a-team.md 12 numbered steps; docs/plan/plan-inside-an-organization.md:54-64 five formal sign-offs (PRFAQ verdict, PRD validation, shared architecture review, story breakdown approval, retrospective verdict) each "blocks" next stage (:58-64).
 - Artifacts (initiative with 2 epics, S stories; scenario :160): PRD, initiative file (+memlog, tickets.toml), 2 epic files (+memlog, tickets.toml each), ux-system (DESIGN.md + EXPERIENCE.md), arch-spine, [optional per epic: prd-epic, ux-epic+EXPERIENCE.md, arch-epic+contract.yaml], S story files + S plan files, 2 retrospectives. = about 12 planning docs before any story + 2S + 2. Add program layer: program-*.md, prd-program (or charter), arch-enterprise, one nested initiative set per child; PRFAQ upstream with Mary. (Program counts UNVERIFIED beyond template/doc listing: plan-inside-an-organization.md read only by outline.)
 - Human sign-offs: 5 formal (:54-64).
