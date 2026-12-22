# BMad v7 Independent Verification

## In plain words

Background: this checks the earlier BMad Method v7.2.1 scorecard and analysis against the actual downloaded source. The question is whether BMad already forces, by itself, a look at existing code, reuse, other teams' work and the issue backlog before brainstorming and spec writing, and checks the spec afterwards.
What each answer does: No answer needed. This file gives evidence; it makes no product choice.
Risks: nothing was run, so how often a model obeys each instruction is unknown; the verdict is FAIL on one narrow point (the scorecard calls a ticket check "script-enforced" when the script only reports) while the main conclusion, that BMad does not mechanically guarantee these things, holds.
Short answer: BMad has the theme in prompt text (existing-project check in `bmad-forge-idea`, a required "Codebase grounding" section in the epic design template, a "what to reuse" note in the build plan), but it is conditional, can be guessed in fast or headless mode, and has no step that searches issues or pull requests. The source does not support "BMad already covers all the objectives."

## Source scope

- Governing skeleton: `~/.claude/skills/sc-adversarial-protocol/refs/artifact-templates.md`, Section 5, Post-Merge Validation. This independent review adds the requested claim, counterevidence, finding and verdict sections around its structural, reference and contradiction checks.
- Inputs reviewed: `.dev/brainstorms/20261222-brainstorm-holistic-reuse/bmad/scorecard.md` and `.dev/brainstorms/20261222-brainstorm-holistic-reuse/bmad/bmad-v7-analysis.md`.
- Local identity check: `git -C /tmp/bmad-v7-analysis/src rev-parse HEAD v7.2.1^{commit}` returned `5b9138e610fb5f9d16e302b4be3f5f031f440864` for both. This verifies the local tag and checkout agree, not release publication time or whether newer remote tags exist.
- Read actual brainstorming, forge, facilitation and finalization instructions; coordinating-agent, architect and product-owner instructions; product-owner spec, slicing, board, validation and GitHub store configuration; recon codebase instructions; PRD and architecture templates; and repository-local hook configuration and guards. Further inspected source and search scope are named beside claims below.
- Static inspection only. No network, installation, downloaded skill invocation, downloaded script execution, or behavioral test. Prompt requirements are distinguished from independently checked script conditions. No claim here proves what a model would do at runtime.

## Verified claims

Paths below are under `/tmp/bmad-v7-analysis/src/` (v7.2.1, commit 5b9138e610fb5f9d16e302b4be3f5f031f440864). "S" is the scorecard, "A" is the analysis report.

### Three layers, kept apart

| Layer | What it is | Where BMad has it for the user's objectives |
|---|---|---|
| Opt-in facility | Exists, but nothing makes a run use it | `bmad-deep-recon` codebase mode (`skills/core-tools/bmad-facilitate/SKILL.md:64` only suggests it; `help/greenfield-vs-brownfield.md:33` says "or"); `bmad-project-context` (recommended, `:32`); `bmad-party-mode` Craftsman voice; `knowledge.py --search` over team-configured knowledge bases; empty customization hook slots (`persistent_facts = []`, `customize.toml:29`) that a team could fill |
| Mandatory prompt requirement | Text states it as a required step or completion condition, but the only checker is the model or a model-run reviewer | `bmad-forge-idea` read-the-files rule for an existing project (`SKILL.md:92`, conditional on the user saying so, `:47,54`); `arch-epic` required "Codebase grounding" section (`template-arch-epic.md:47-48`, unmarked so required per `bmad-facilitate/SKILL.md:46`) and done-when (`:38`); `bmad-build` step 2 investigate and write "what to reuse" (`step-02-plan.md:11,37`); Sofia "Read the code" before planning stories on an existing codebase (`slice.md:20-24`); breakdown validation "always" by fresh-context subagents (`validate.md:7`); Open Questions HALT (`step-02-plan.md:44`) |
| Script enforcement | A script exit code stops or fails the run | `recon_kit.py anchors` exits 1 on missing, incomplete, unknown-commit, subject-mismatch, pr-mismatch citations or unparsed citation text (`scripts/recon_kit.py:824-841`); `tickets.py` exits 1 or 2 only on malformed trees or store refusals (`scripts/tickets.py:3954-3959`). Nothing found that enforces reuse, extend, collaboration or backlog awareness |

### Claim-by-claim

| # | Claim in S or A | Result | Evidence |
|---|---|---|---|
| 1 | Tag v7.2.1 is commit 5b9138e6... | VERIFIED locally | `git rev-parse HEAD v7.2.1^{commit}` both print it; commit date 2026-12-06T20:32:07-06:00 (= 2026-12-07 UTC, matches A's "published 2026-12-07"). "Newer v7 tags: none" and "not a pre-release" came from a network call and are NOT verifiable offline; the shallow clone holds only the `v7.2.1` tag. |
| 2 | `bmad-brainstorming` has no step that reads the repo or issues | VERIFIED as "no required step"; "never looks at the repo" is too strong | Activation reads customization and config only (`bmad-brainstorming/SKILL.md:19-29`); opening says "read anything they point you to" (`:49`). `persistent_facts` can load `file:` entries (`:24`) but ships empty (`customize.toml:29`). `bmad-forge-idea`, which A lists in the same path, does require a file check when the idea changes an existing project (`SKILL.md:92`), so the path as a whole is conditional, not absent. |
| 3 | Brainstorm convergence has no reuse or prior-art move | VERIFIED | S cites `references/converge.md:13-18`; I did not re-read converge.md. Rest on S and A (UNVERIFIED by me). Finalize and wrap-up (`references/finalize.md:21-26`) hand the intent doc to Sofia or John with no existing-systems field. |
| 4 | Facilitator mode cannot raise prior art | VERIFIED with one exception | `references/mode-facilitator.md:5-6`: no ideas supplied, except one spark if the user directly asks. Partner and Ideate-for-me modes can supply ideas (`mode-autonomous.md:5`) but no step tells them to look. |
| 5 | PRD and architecture "read the code" lives in template comments, not required fields (except `arch-epic`) | VERIFIED with two additions | PRD `opening` and `inputs` comments (`template-prd.md:23,25`); `arch-spine` `stance`, `opening`, `inputs` (`template-arch-spine.md:20,22,24`); `arch-epic` required section (`:47-48`) and done-when (`:38`). Addition 1: PRD has a required "Shared nouns and seams" section naming each outside system, what crosses, and who owns the other side (`template-prd.md:48`), and a table of what stays, changes, is added and must not change when the work changes an existing product (`:42`). Addition 2: those are filled from what the user says; nothing checks them against code. |
| 6 | `bmad-build` records "what to reuse" in a Code Map, but the smallest route deletes it | VERIFIED | `step-02-plan.md:11,37`; oneshot route skips Code Map and Design Notes (`step-02-plan.md:19-22`; A cites `plan-template.md:59,100`, not re-read). |
| 7 | No step searches open, closed or in-progress issues or pull requests for the same area before design | VERIFIED over the whole `skills/` tree for GitHub command forms; narrower method than A states | A's stated grep scope is `skills/method/bmad-agent-po` (S line 53). I re-ran a pattern for `gh issue|gh pr (list|view)`, `--state all`, "search ... issues|tickets|pull requests", "duplicate|similar|related issues|tickets" across all of `skills/`. Hits: store `query` verb (`method/bmad-agent-po/config/github-ticketing.toml:63`), same file `:45,49,59,62`, historian `gh pr list --search <sha> --state merged` reached only through a cited commit (`core-tools/bmad-deep-recon/references/codebase-historian.md:5`), code-review `gh pr view` to find the review target (`method/bmad-code-review/step-01-gather-context.md:22`). None is a same-area, pre-design search. Not covered: `docs/` prose, and the creative, founder and toolsmith modules were pattern-searched but not read. A natural-language instruction with none of these words would not match. |
| 8 | Three build steps "tell the agent not to look for duplicates" | VERIFIED, scope is deferred-work entries only | `bmad-build/step-01-clarify-and-route.md:85`, `step-04-review.md:98`, `step-oneshot.md:96` each says so about appending an entry to `deferred-work.md`. It is not a ban on issue or PR discovery and is irrelevant evidence for issue awareness (see finding M5). |
| 9 | "BMad ships no harness hooks" | VERIFIED for the installable skills tree; the sentence is too wide | No file under `skills/` matches `hooks.json|PreToolUse|SessionStart|settings.json`; `core-tools/bmad/scripts/setup.py` has no hook, settings.json or tools/ reference. The repository does carry contributor hooks (`.claude/settings.json`, `.codex/hooks.json`, `.cursor/hooks.json`, `.agents/hooks.json`, `tools/hooks/`). I read `tools/hooks/checks/pre_tool.py` and `stop_gate.py`: they guard commits, pushes, PR base branch, edits to dogfood copies, lint and skill validation. Neither checks reuse, duplicates or existing code. |
| 10 | `tickets.py` `missing_context` / `trace` is "Enforced (script)" | CONTRADICTED by source | `cmd_trace` returns a dict that `main` prints; exit is 0 whatever `clean` says (`scripts/tickets.py:2714-2718,2403-2430,3946-3953`). Exit 1 or 2 arises only from `TicketError` or `StoreRefusal`. The requirement that `trace` report zero gaps is prose (`slice.md:58,117-119`, `validate-checks.md:7,27,30`). S line 65 lists this exit-code path as UNVERIFIED, yet S line 25 rates it Enforced; the source answer is "reports, does not block". |
| 11 | `recon_kit.py anchors` fails the run | VERIFIED, with a limit | Returns 1 when any code or history citation is `incomplete`, `missing`, `unknown-commit`, `subject-mismatch`, `pr-mismatch` or text is unparsed (`scripts/recon_kit.py:824-841`). `symbol_found` never fails the run (`:52` per S), so a line that exists but does not say what the claim says passes `anchors`; whether a claim is true is left to verifier subagents (prose, `references/codebase.md:27`). |
| 12 | Quick-depth review checks only "done when" in one line; hobby stakes run no reviewers | VERIFIED | `bmad-facilitate/references/finalize.md:9,15`. |
| 13 | Recon is blind to the planned change and plan folders | VERIFIED | `references/codebase.md:11,19`; historian reaches PRs only through cited commits (`codebase-historian.md:5`). |
| 14 | Most plan-document "read the code" instructions are inert in headless and fast modes | NOT STATED in S or A; source shows it | Fast mode drafts the full deliverable "tagging defaults [ASSUMPTION: ...]" (`bmad-facilitate/SKILL.md:72`); headless create infers "missing inputs as best guesses tagged [ASSUMPTION: ...]" (`references/headless.md:13`). A brownfield PRD or architecture can therefore be finished with unread code and a tag. |
| 15 | "Alternatives" requirement does not include extend-vs-new | CONTRADICTED in part | `template-solution-design.md:56` requires "at least two realistic options plus doing nothing or extending the status quo"; `template-tech-evaluation.md:22,26,35` always includes "building in-house or keeping the current tool" and asks "what already exists in the stack". Both are human-facing decision documents, not part of the default brainstorm-to-build path. |

## Counterevidence

The strongest evidence against "BMad does not do this", and the strongest evidence against "BMad does this", read from the same files.

### Evidence that BMad already has the theme, in mandatory prose

- Brownfield default is explicit: "The live code" is the source of truth (`skills/method/bmod-method/help/greenfield-vs-brownfield.md:16`), `bmad-build` "scans the codebase on every run" (`:35`), and `bmad-build` has a numbered step to investigate and keep "what to reuse, and what not to change" (`bmad-build/step-02-plan.md:11`) inside a workflow that says never skip steps (`workflow.md:76-82`, per A).
- `arch-epic` is the only template with a required section that records inspected code: "Live modules, existing data models, APIs, auth/telemetry conventions, and test patterns inspected in the repo" (`template-arch-epic.md:47-48`). Its `opening` says to read live code "before asking anything" (`:23`), and done-when says "Live repo seams are grounded in real modules" (`:38`). The finalize step runs a done-when check at every depth, Quick included (`bmad-facilitate/references/finalize.md:9,15`), and open markers must be gone (`:27`), so the section cannot stay blank, only filled or settled out.
- The architecture review rubric item 4 tells a reviewer to check named versions and conventions read-only against files or the web and to confirm "brownfield conventions are ratified rather than contradicted" (`doc-templates/rubric-architecture.md:6`). That is an after-spec check that can touch code, mandated in prose for architecture documents at Standard and Thorough depth.
- Sofia has a mandatory-prose "Read the code" step before slicing stories on an existing codebase, and a `Source conflict:` line plus a tell-the-user rule when code contradicts a requirement (`method/bmad-agent-po/references/slice.md:20-24`); touch points need an owner (`:54`); breakdown validation is "always" run by fresh-context subagents (`references/validate.md:7`) with a check that "Every unit the source touches is an epic, out of scope, or a touch point" (`validate-checks.md:55`). This is the closest BMad comes to an independent after-spec check with existing-system content, and it is mandatory prose.
- The PRD template has a required "Shared nouns and seams" section: each outside system, what crosses, who owns the other side (`template-prd.md:48`), and a brownfield table of what stays, changes, is added and must not change (`:42`).
- `bmad-forge-idea` says, for an existing project, "Do not accept a label or summary as proof. Find the relevant material yourself and check the user's claim against it" and "stop and resolve" on contradiction (`core-tools/bmad-forge-idea/SKILL.md:92`). This is a mandatory-prose pre-spec grounding rule inside an ideation skill, conditional on the user saying the idea changes an existing project (`:47,54`).
- `solution-design` and `tech-evaluation` force a "keep current / extend the status quo" option (`template-solution-design.md:56`, `template-tech-evaluation.md:22,35`).
- BMad names the failure mode itself: agent-built code "drifts toward duplication" (`help/artifact-lifetime.md:21` per A) and the retrospective has a "Duplication map" view (`bmad-retrospective/references/aggregate-views.md:10` per A).

### Evidence that none of it is a mechanical guarantee

- Every item above is prompt text. The only script gates that touch code claims are inside `bmad-deep-recon` (`anchors` exit 1) and they test that a citation resolves, not that the claim is true; `tickets.py trace` reports and exits 0 (claim 10, claim 11).
- Required sections can be finished by guess: fast mode and headless create tag defaults `[ASSUMPTION]` and move on (`bmad-facilitate/SKILL.md:72`, `references/headless.md:13`), and step-by-step may "settle out inapplicable sections silently" (`SKILL.md:71`).
- Review depth is chosen by stakes and the Quick tier runs no reviewers (`finalize.md:9,15`). At Standard, the "combined review-and-polish reviewer" can be handled "inline on small runs" (`finalize.md:15`), so it is not necessarily independent. At Thorough, the "fresh reader" reads only the document and companions (`finalize.md:18`), so it cannot check code; only the rubric walker can.
- No eval case targets any of this (A finding F13; per-case counts rest on A's one `uv run --no-project python -I` parse, which I did not rerun).
- No requirement anywhere in the brainstorm path to look at the repo, issues or pull requests before ideation begins; `bmad-brainstorming` ships `persistent_facts = []` (`customize.toml:29`).

### Opt-in versus required, for the three objectives named in the brief

| Objective | Opt-in facility | Mandatory prose | Script-enforced |
|---|---|---|---|
| Codebase, reuse, extend, collaboration, backlog awareness BEFORE brainstorm or spec | `bmad-deep-recon`, `bmad-project-context`, `knowledge.py` search | Forge-idea (existing project only); `arch-epic` Codebase grounding; PRD seams and existing-product table; Sofia "Read the code" (after the spec exists) | None |
| Independent check AFTER the spec | `bmad-review`, party mode | Fresh-context breakdown validation "always" (tickets only); architecture rubric item 4 (depth-tiered, may be inline) | `tickets.py trace` reports but exits 0; `anchors` only inside recon |
| Issue and PR search across open, closed and in-progress | Store `query` verb offers `gh issue list --search ... --state all` | None found | None found |

## Findings

Graded by what changes if the text is corrected. Blocking needs a named decision, missing deliverable or safety consequence. Nothing here is a safety finding.

### Blocking

**B1 (Decision). S rates script enforcement that the source does not have, and contradicts itself.**
- Where: S header line 15 (Enforced = "a script exit code or a mandatory HALT"); S C7 row (`tickets.py ... missing_context` "Enforced (script)"); S C1 row (recon "Enforced (script)"); S "Overall reading" ("id and file-path checks on ticket trees" listed as "the checked parts"). S line 65 ("What could not be verified") says the `trace` exit-code path is UNVERIFIED while S line 25 rates it Enforced.
- Source: `tickets.py trace` prints `clean: false` and exits 0 (`skills/method/bmod-method/scripts/tickets.py:2403-2430,2714-2718,3946-3953`). The "zero gaps" requirement is prose (`slice.md:58,117-119`; `validate-checks.md:7,27,30`).
- Consequence: the lead is choosing a recommendation on the difference between prose and script enforcement. The scorecard's own legend makes this row false, and the claim sits next to a line that says it was not verified. Correct to "script computes the gap list; the instruction to act on it is prose". The recon rating should say the script enforces citation existence, not claim truth (claim 11).
- Does not change the headline: BMad has no script enforcement of reuse, extend, collaboration or backlog awareness.

### Medium (real weaknesses, not blocking; none is rested on by a named decision)

**M1. "Never / anywhere / no ... exists" claims need scope.**
- S "Where BMad is weak": "Brainstorming never looks at the repo." Narrow to: `bmad-brainstorming` has no required repo step (it reads whatever the user points to, `SKILL.md:49`); `bmad-forge-idea` requires a file check for an existing project when the user says so (`SKILL.md:47,54,92`).
- S "No search of issues or pull requests for the same area, anywhere." The stated grep scope is `bmad-agent-po` only (S line 53). My wider pattern search over all `skills/` agrees, but it cannot see natural-language instructions without those words and did not cover `docs/` prose. Say "no such instruction found in the v7.2.1 skills tree by pattern search".
- A "Nothing in the spec path requires running [recon]" is supported (`greenfield-vs-brownfield.md:33`).

**M2. S C5 and A F10: "No template makes 'new standalone piece versus extend an existing one' a named comparison" is contradicted in part.** `template-solution-design.md:56` requires "doing nothing or extending the status quo" as one of the options; `template-tech-evaluation.md:22,35` requires a "building in-house or keeping the current tool" baseline and asks what already exists. Both are human-facing documents outside the default idea-to-build path, so the rating stays Advisory, but the sentence is false as written.

**M3. S C8 and A F6: "No step re-reads the existing code after a PRD or architecture is written to test its reuse or integration claims" overstates.** Architecture rubric item 4 tells a reviewer to verify read-only against files and to confirm brownfield conventions are ratified (`rubric-architecture.md:6`), and breakdown validation "always" runs fresh-context subagents (`validate.md:7`). Accurate version: the check exists in prose, is depth-tiered, may run inline at Standard, and never asks the reviewer to test whether a reuse claim is true. S correctly rates it Advisory; fix the absolute sentence.

**M4. S and A do not say that fast and headless modes allow required codebase sections to be guessed.** See claim 14. This is the clearest reason "mandatory prose" is weaker than it reads. It sharpens, and does not reverse, S's rating.

**M5. S C4 and A F1 cite the three "do not look for duplicates" lines as evidence in an issue-awareness finding.** They concern appending to `deferred-work.md` (`step-01-clarify-and-route.md:85`, `step-04-review.md:98`, `step-oneshot.md:96`) and say nothing about issues or pull requests. S's own cell words the scope correctly, but placing it in the Evidence column of C4 invites a reader to take it as a ban on discovery. Move it to a footnote.

**M6. A finding F3 and S C2 "PRD ... templates have no such field".** The PRD has a required seams section with outside systems and owners and a conditional existing-product table (`template-prd.md:42,48`). They are not a "considered existing pieces and why not reused" field, so the finding survives, but "no field" should read "no reuse field".

**M7. S C3 / A F8 "contract of an existing system is read only when a template comment says 'read the code'".** Also true that PRD seams and `slice.md:54` record owners from user input, and `slice.md:20-24` is a numbered "Read the code" rule for Sofia, not a template comment. Add it to the C3 evidence; the rating (Advisory) stands.

**M8. A line 25 "BMad ships no harness hooks".** The installable skills tree has none; the repo carries contributor hooks (`.claude/settings.json`, `.codex/hooks.json`, `.cursor/hooks.json`, `.agents/hooks.json`, `tools/hooks/`) that do not check reuse (`pre_tool.py`, `stop_gate.py` read in full). Change to "the installable skills contain no hooks, and the repository's own contributor hooks do not check reuse". I did not verify how a user's installed copy is produced beyond `setup.py` having no hook references.

### Notes (form only)

- N1. S C1 and A F4 cite `bmad-facilitate/SKILL.md:78` for settling out a required section. Line 78 covers `optional` and `include when` sections; the support for required sections is `:71` (step-by-step "settle out inapplicable sections silently"). The conclusion holds.
- N2. S table row for C7 and S "Overall reading" use "id and file-path checks" for `tickets.py`, which only compute a report (see B1).
- N3. A says Newer v7 tags: none, not a pre-release, published 2026-12-07: only the date is checkable offline (commit date 2026-12-07 UTC). The rest came from the network call.

## Post-Merge Validation

### Structural Integrity

- S and A both carry frontmatter with release and commit that match the local tag (claim 1). Both open with an "In plain words" section with Background, What each answer does, Risks, as the output style requires.
- S has the C1-C10 table, per-path summary, strengths, weaknesses, unverified list, overall reading and C9/C10 route section; A has method, inventory, per-pipeline findings and a severity table. No section is missing for the question asked here.
- Weakness: S "Overall reading" and A "What would change the reading" are the only recommendation-like text; both frame them as conditions, not a product choice for this project, as the brief required.

### Internal References

I re-opened every source file and line below; unmatched items are noted.

- Re-read and confirmed as cited: `bmad-brainstorming/SKILL.md:24,49`; `customize.toml:29`; `mode-facilitator.md:5-6`; `bmad-forge-idea/SKILL.md:47,54,88,92`; `bmad-facilitate/SKILL.md:46,58,64,71,72,78`; `finalize.md:9,15,18,27`; `template-arch-epic.md:23,38,47-48`; `template-arch-spine.md:20,22,24,41`; `template-prd.md:23,25,42,48`; `template-solution-design.md:56`; `template-tech-evaluation.md:22,26,35`; `rubric-architecture.md:6`; `slice.md:20-24,54,58,117-119`; `validate.md:7`; `validate-checks.md:7,8,27,30,55,70`; `github-ticketing.toml:45,49,59,62,63`; `step-02-plan.md:11,19-22,37,41,44`; `step-01-clarify-and-route.md:85`; `step-04-review.md:98`; `step-oneshot.md:96`; `codebase.md:11,17,19,27`; `codebase-historian.md:5`; `bmad-code-review/step-01-gather-context.md:22`; `tickets.py:2403-2430,2714-2718,3946-3959`; `recon_kit.py:824-841`; `tools/hooks/checks/pre_tool.py`, `stop_gate.py`.
- Cited by S or A and NOT re-read by me (carried as UNVERIFIED): `references/converge.md:13-18`; `plan-template.md:59,100`; `bmad-build/workflow.md:25-31,76-82`; `help/artifact-lifetime.md:21`; `bmad-retrospective/references/aggregate-views.md:10` and `workflow.md:96`; `bmad-agent-po/references/ticket.md`; `retired.toml`; v6 deep-dive file; `evals/` case counts; `docs/` pages.
- Broken or mis-cited: `bmad-facilitate/SKILL.md:78` for required sections (N1). No broken file paths found.

### Contradiction Re-Scan

- CONTRADICTION: `.dev/brainstorms/20261222-brainstorm-holistic-reuse/bmad/scorecard.md` line 25 (C7: ticket `context:` paths "Enforced (script)") versus the same file line 65 (exit-code path UNVERIFIED) versus source `tickets.py:3946-3953` (exit 0 on `clean: false`). Resolved by source: reports, does not block (B1).
- CONTRADICTION: scorecard C5 (`.../bmad/scorecard.md` line 23) and analysis F10 ("no template makes extend-vs-new a named comparison") versus `template-solution-design.md:56`. Resolved by source: partly false (M2).
- No contradiction between the scorecard and the analysis on ratings: C1 Advisory, C2 Advisory, C3 Advisory, C4 Absent for issues and PRs, C8 Advisory all agree with the analysis severity table.
- No new contradiction introduced by this review.

## Verdict

**FAIL** (one narrow blocking finding, B1). The headline conclusion survives: the source does not support the idea that BMad mechanically guarantees the objectives. B1 must be corrected for the lead to quote the scorecard's "Enforced" cells; M1 to M8 and N1 to N3 should be folded in but do not block.

### What the source supports about the question the lead asked

1. **Mandatory pre-brainstorm or pre-spec awareness of code, reuse, extend, collaboration, backlog.** Not guaranteed. BMad has the theme in prompt text at several places (forge-idea for existing projects, `arch-epic` Codebase grounding, PRD seams, `bmad-build` step 2, Sofia "Read the code") but each is prose, conditional or late in the flow, fast and headless modes allow guessing, and `bmad-brainstorming` has no such step. Nothing covers backlog awareness.
2. **After-spec independent check.** Partial and depth-tiered. Breakdown validation by fresh-context subagents is "always" (prose); architecture rubric item 4 can reach code but may run inline at Standard and not at all at Quick. No check tests whether a reuse claim is true. Script gates exist only for citation existence in recon and for tree integrity, and `tickets.py trace` does not stop a run.
3. **Issue and PR search across open, closed and in-progress.** No instruction found in the skills tree. A search verb exists in the store configuration but nothing tells an agent to use it for same-area discovery.
4. **Can the source support "BMad already accomplishes all of the user's objectives sufficiently to replace a medium-or-above brainstorm automatically"?** No. Objective 3 is absent, objective 1 is advisory or conditional, objective 2 is partial. Neither S nor A makes that claim; this note is only so it is not inferred from the "has the theme" evidence.

Two things the evidence does not settle, left open on purpose: how often a model follows each prose step (nothing was run, no evals exist), and whether a team could close the gaps with the shipped empty hook slots (`persistent_facts`, `checks.*`, `spec_before`) or a `rules.toml`; I read the slots but did not test them.
