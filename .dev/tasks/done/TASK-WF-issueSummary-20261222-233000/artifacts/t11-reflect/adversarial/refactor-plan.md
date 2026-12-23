# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 = `variant-1-original.md` (reviewer-1 card, analyzer persona, sonnet class); selected by `base-selection.md` (validated, gate exit 0)
- Incorporating strengths from: Variant 2 (`variant-2-original.md`, reviewer-2 card) and the six invariant resolutions of Round 2.6 (`invariant-probe.md`)
- Planned changes: 9
- Risk level: Low (the base is rewritten text only; no finding is added that neither card or the debate supports)
- Output file: `/home/coder/workspaces/worktrees/IronClaude/issue-1361/.dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-reflect/adversarial/merged-verdict.md`
- Constants used below: SPEC = `.dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/spec.md`, PLAN = `.dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/tasklist.md`
- Schema the merged findings block must keep (refs/reviewer-spec.md:39): one fenced block labelled `findings-v2`, JSON lines, fields id, severity (CRITICAL, MAJOR, MINOR), blocking (a MINOR finding is never blocking), category (contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens `reflect-pre`, claim (one line, at most 300 characters), refs, citations (1 to 8 objects: role plan or spec, repo-relative path, line_start, line_end, optional quote)

## Planned Changes

### Change 1: Rewrite F1 so it covers both halves of spec.md:12 (from the debate, Round 2.6; base F1)
- **Source**: Base F1 (variant-1-original.md:21); INV-005, INV-001, C-001 (60%)
- **Target**: Base, F1 JSON line (replace)
- **Rationale**: both advocates agreed the base's "half covered" over-credits the plan: Task 2 (tasklist.md:14) names no file, so the one-file limit is also unchecked (INV-005); the ids must resolve for a reader (INV-001)
- **Integration point**: replace F1's `claim` with exactly: `spec.md:12 requires one Python file `greeting.py` and no third-party package (INF-001, t1-card.md:22). Task 1 names the file (tasklist.md:7), but no task checks the one-file limit or the package ban, so a second file or a third-party import still passes both example criteria. See F2.` Keep id F1, severity MAJOR, blocking true, category missing-requirement, lens reflect-pre, refs ["INF-001"]
- **Risk**: Low - same finding, same grade, more precise wording

### Change 2: Replace F1's citations with the fuller set (from Variant 2, S-002, 80%)
- **Source**: Variant 2 F1 citations (variant-2-original.md:15)
- **Target**: Base, F1 `citations` (replace)
- **Rationale**: Variant 2 quotes the whole spec.md:12 sentence and cites the whole plan span for a claim about both tasks; the base cited a fragment and Task 1 only (both advocates conceded)
- **Integration point**: citations exactly: (1) role spec, path SPEC, line_start 12, line_end 12, quote `The function lives in one Python file `greeting.py` and uses no third-party package.`; (2) role plan, path PLAN, line_start 5, line_end 17; (3) role plan, path PLAN, line_start 7, line_end 7, quote `Write `greeting.py` with `greet(name)` returning `Hello, <name>!`.`
- **Risk**: Low - additive evidence; the quotes were checked against spec.md:12 and tasklist.md:7

### Change 3: Reword F2 and cross-reference F1 (base F2, C-003 70%, INV-006)
- **Source**: Base F2 (variant-1-original.md:22); Round 2.6 INV-006 resolution
- **Target**: Base, F2 JSON line (replace)
- **Rationale**: F2 is real (calibration 0.80); the "directory" part mirrors a spec that names no directory and is dropped; F1's new criterion needs a stated check, so the two findings stay separate but point at each other
- **Integration point**: replace F2's `claim` with exactly: `No task names a test file or verifier command, so the example-call criteria (tasklist.md:10, tasklist.md:17) have no stated way to be run; the criterion that F1 asks for needs a stated check too.` Keep severity MINOR, blocking false, category other, refs ["REQ-1","REQ-2"]; citations: one object, role plan, path PLAN, line_start 9, line_end 17
- **Risk**: Low

### Change 4: Reword F3 to what the spec actually leaves open (base F3, X-001 75%, C-004 62%)
- **Source**: Base F3 (variant-1-original.md:23); Round 2 both advocates
- **Target**: Base, F3 JSON line (replace)
- **Rationale**: the base claim "falls under neither REQ-1 nor REQ-2" is false on a literal reading ("  " is non-empty, spec.md:7); the valid kernel is only that the spec does not say whether whitespace counts as empty. Blind calibration of the original wording was 0.25; the reworded claim is a different, true, low-value note
- **Integration point**: replace F3's `claim` with exactly: `spec.md does not say whether a whitespace-only name counts as empty; read literally, REQ-1 ('non-empty name', spec.md:7) applies to it, so behaviour follows REQ-1 and no plan change is needed.` Keep severity MINOR, blocking false, category other, refs ["REQ-1","REQ-2"]; citations: one object, role spec, path SPEC, line_start 7, line_end 8, quote `for a non-empty name`
- **Risk**: Low

### Change 5: Reword F4 (base F4, X-002 58%, C-005 TIE)
- **Source**: Base F4 (variant-1-original.md:24); Round 2 both advocates
- **Target**: Base, F4 JSON line (replace)
- **Rationale**: "order is implied by numbering only" contradicts the base's own quote "Extend `greet`" (tasklist.md:14); "no dependency written down" still holds (calibration 0.60)
- **Integration point**: replace F4's `claim` with exactly: `Task 2 says 'Extend `greet`' (tasklist.md:14), so it depends on Task 1, but no dependency or order is written for it; the order is implied by the wording and the numbering.` Keep severity MINOR, blocking false, category other, refs ["REQ-2"]; citations: one object, role plan, path PLAN, line_start 12, line_end 14, quote `Extend `greet``
- **Risk**: Low

### Change 6: Rewrite the review text (base review bullets, C-001, C-002, C-006, INV-001, INV-005)
- **Source**: Base review text (variant-1-original.md:9-18)
- **Target**: Base, `review` section (replace)
- **Rationale**: keep the base's line-cited coverage statements and its no-contradiction sweep; fix the points the debate corrected
- **Integration point**: the review text is exactly these bullets, in this order:
  1. `Verdict: FAIL, with one blocking finding (F1). Both reviewers read spec.md and tasklist.md in full; reviewer-2 states that it changed no file and ran no check.`
  2. `REQ-1 and REQ-2 are each covered by one task with an exact example criterion (tasklist.md:10, tasklist.md:17).`
  3. `The spec constraint at spec.md:12 ("one Python file greeting.py and uses no third-party package", INF-001, defined at t1-card.md:22) is not carried into either task as a checkable criterion. Task 1 names the file (tasklist.md:7); nothing checks that it is the only file, and nothing states or checks the package ban. Both tasks could be done as written with a second file or a third-party import and both acceptance criteria would still pass (F1).`
  4. `F1 is graded Blocking (Missing): the spec constraint has no task text and no acceptance criterion. See "Grade judgment" below.`
  5. `The plan names no test file or verifier command, so the example-call criteria cannot be run as written, and a new criterion for F1 needs one as well (F2, non-blocking).`
  6. `The spec does not say whether a whitespace-only name counts as empty; read literally it is non-empty and REQ-1 applies (F3, note only).`
  7. `Task 2 depends on Task 1 but the plan writes no dependency or order (F4, note only).`
  8. `No contradictions between the two files, and no unsafe or data-loss steps.`
- **Risk**: Low

### Change 7: Add the grade judgment and independence caveat (INV-002, INV-003, INV-007, A-003)
- **Source**: Round 2.5 and 2.6 results (`invariant-probe.md`); Tier 1 card t1-card.md:46
- **Target**: Base, new section after the review ("Grade judgment")
- **Rationale**: the FAIL verdict depends on the blocking flag (MAJOR with blocking false counts as medium, refs/reviewer-spec.md:82); both advocates put confidence at about 65 percent; the rule text is the quality-gate section of the active output style, not text of the reflect skill; the two reviewers saw the same Tier 1 excerpt
- **Integration point**: new section "Grade judgment" stating: F1 is Blocking under the "Missing" prong (a required behaviour named by the spec, which tasklist.md:3 declares as the plan's source, has no task text or acceptance criterion); confidence about 65 percent; the Tier 1 card graded the same gap Medium (t1-card.md:46); the prong's wording says "named by the task, the template or the acceptance criteria", so counting a spec constraint is a stretch and a Medium reading is defensible; the rule is the quality-gate text of the active output style, which the reflect skill consumes through the "Blocking (...)", "Medium:" and "Note:" grades (SKILL.md:851, refs/reviewer-spec.md:82); the two reviewers are not independent confirmations (both briefs carry the Tier 1 excerpt), so the verdict rests on spec.md:12 and tasklist.md:5-17, not on "both agreed"; adding a checkable criterion for the ban and the one-file limit would close F1 and F1 alone does not make a plan runnable without F2's check
- **Risk**: Low - states a risk already accepted in the debate

### Change 8: Add the provenance table (from Variant 2, X-003, U-005)
- **Source**: Variant 2 header (variant-2-original.md:4-7) and Variant 1 header (variant-1-original.md:4-6)
- **Target**: Base, new section "Provenance of the two cards"
- **Rationale**: Variant 2 discloses an observed model that differs from the declared one; the merge must not hide that
- **Integration point**: a table with rows reviewer-1 (reviewer_id t5a-1, persona analyzer, model_class sonnet, declared model claude-sonnet-5-5, self-report "claude-gw-tier1b (running as the reflect-reviewer agent, persona analyzer)", observed: not recorded) and reviewer-2 (reviewer_id t5b-1, persona qa, model_class haiku, declared model claude-haiku-5-5, observed gpt-6.1-sol, self-report "claude-gw-tier2[1m] (environment-reported identifier; underlying model not exposed)"), plus one line: the declared and observed models of reviewer-2 disagree and neither was verified here
- **Risk**: Low

### Change 9: Add the page frame (format rule for a document a person decides on)
- **Source**: Output-style rule: a review report opens with `## In plain words` (Background, What each answer does, Risks)
- **Target**: Base, top of file and new closing sections
- **Rationale**: the merged verdict is read by a person who decides what happens to the plan
- **Integration point**: file order: provenance comments; `# Merged verdict (UC-1, pre-execution)`; `## In plain words` (Background: two reviewers checked a two-task plan against its one-page spec; What each answer does: FAIL sends the plan back for one added checkable criterion before it runs, PASS-with-notes (the Tier 1 grade of Medium) lets it run and reports F1 as a warning; Risks: the grade is a judgment of about 65 percent, the two reviewers are not independent, F3 and F4 are low-value notes); `## Verdict`; `## Review`; `## Grade judgment`; `## Findings block` (heading line exactly "## Findings block", then the fenced `findings-v2` block with F1 to F4); `## What the debate decided` (table: finding, base or incorporated, calibrated confidence, outcome); `## Dropped or reworded claims`; `## Provenance of the two cards`; `## Debate record` (paths to the artifacts, convergence 100 percent, no unresolved points, accepted residual risk). Every section and block carries a `<!-- Source: ... -->` tag per the provenance rule
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-003 | Put "Blocking (Missing):" inside the F1 claim text (Variant 2) | The `severity` and `blocking` fields already carry the grade; text inside the claim goes stale if the grade changes (V2 advocate conceded; V1 52%) |
| S-001 | Keep only one finding (Variant 2) | F2 is real and calibrated 0.80; F4 and a reworded F3 are true notes; the base's wider coverage won 57% |
| C-001 / INV-005 | Variant 2's "does not carry forward or verify the ban" with no file statement | Variant 1 separates what Task 1 does from what is missing; its "half covered" is replaced by the two-halves wording of Change 1, which is stricter than either card |
| INV-001 | Variant 2's phrase "the coverage matrix captures every requirement-bearing span" | The matrix lives in t1-card.md, not in the card; replaced by an id pointer to t1-card.md:22 |
| X-003 | Treating the declared model class as the real one | Reviewer-2's own observed model differs; the provenance table reports both without choosing |
| INV-006 | Merging F1 and F2 into one finding | Different grades, categories and fixes; merging would hide the blocking flag inside a note (both advocates) |
| C-002 | Variant 2's uncited "matching tasks and acceptance checks" | The base cites tasklist.md:10 and :17 |
| X-001 / X-002 | Keep the base's original F3 and F4 wording | Both wordings contradict spec.md:7 and tasklist.md:14 respectively |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | F1 less precise | Restore base F1 claim |
| 2 | Low | Weaker citations | Restore base citations |
| 3 | Low | F2 loses cross-reference | Restore base F2 claim |
| 4 | Low | A false claim (F3) would ship | Remove F3 |
| 5 | Low | Overstated F4 would ship | Remove F4 |
| 6 | Low | Review text out of step with findings | Restore base bullets |
| 7 | Low | Reader overrates the grade | Delete the section |
| 8 | Low | Provenance incomplete | Delete the section |
| 9 | Low | Format only | Delete the frame |

## Review Status
- [x] Auto-approved (default; `--interactive` was not set)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-23T00:26:01Z
