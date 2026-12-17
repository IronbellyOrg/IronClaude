# Round 1 statement: Variant 1 (reviewer-1-card, persona analyzer)

## Position summary

Variant 1 found the one plan gap that touches a shipped deliverable (the installation guide's statusline paragraph goes stale), and it set `blocking` correctly: none of its five findings stops the plan from meeting REQ-1252001, 002, 003 or 006, and the two disputed gaps (full suite/lint/sync, and runtime checks) are either not an acceptance criterion or are disclosed by the plan and by the source itself. Variant 2 should lose its two `blocking: true` flags, but it deserves credit for the coverage-matrix check and for stating a clear verdict.

## Steelman of Variant 2

The strongest form of Variant 2's argument is this. The source says plainly what must be verified: line 25 says "verify that a fresh session and its subagents receive no Ponytail rules until the user activates Ponytail manually", and REQ-1252004 and REQ-1252005 (source lines 60-61) are written as runtime outcomes ("In a fresh session... no `PONYTAIL MODE ACTIVE` context appears", "`/ponytail lite` turns Ponytail on in that session"). Task 4 (plan lines 65-77) reads source code and never starts a session, and its acceptance (plan line 75) lets the artifact say `not checked`. So every Task 4 acceptance line can pass while the two requirements are never verified. Meanwhile the coverage slice still labels both "covered". A QA reviewer is right to refuse to let a "covered" label stand on that.

Variant 2 is also right that source line 16 lists "full suite, lint and sync checks" and that no task names them. The coverage matrix itself marks INF-005 "unmapped". Its F3 is also correct: the matrix's inferred list (brief lines 16-36) has no entry for the "optional backed-up migration" in source line 14, while the plan covers it at plan line 92. And its explicit "Verdict: FAIL" line is easier for a downstream consumer to read than a verdict you must derive.

What it gets right: the two gaps are real, they are correctly cited (I checked source lines 16, 25, 60-61 and plan lines 45-48, 58-61, 71-76 against the files), and the coverage-matrix audit is a genuine value-add that Variant 1 skipped.

## Strengths claimed

1. **Every citation was checked against live files and holds.** Variant 1's audit (lines 9-20) says it read the files. I re-checked its hook claims in the cached 5.3.3 hooks: `ponytail-activate.js` exits on `off` at lines 33-36, the codebase map is at line 66, the statusline nudge section starts at line 73-74; `ponytail-subagent.js` exits on `off` at lines 20-22; `ponytail-mode-tracker.js` line 117 turns bare `/ponytail` into `full` when the default is `off`. Its plan citations (Task 2 acceptance line 46, Task 3 lines 50-61, Task 4 lines 65-77, Task 5 lines 81-101) all match the plan text.
2. **V1.F1 is a real, unique defect in a deliverable.** `docs/getting-started/installation.md` lines 517-524 tell readers "the first session on the workspace gets a one-time note" about the statusline badge. In the 5.3.3 lead that note is emitted after the `off` early exit (activate lines 33-36 versus the nudge at 73-74), so under the new `off` default a new user would not see it. Task 5's change list (plan lines 87-94) names lines 451-453, 504-515, 537-547 and the band paragraph, and never the 517-524 paragraph. Task 4 has only three sections (plan line 74), none of which covers the statusline. Variant 2 never read the guide or the hooks, so it could not find this. It is hedged ("likely") because only 5.3.3 was read, which is why it is not blocking.
3. **Correct `blocking` calibration on the full-suite gap (V1.F4).** Source line 16 sits inside the block headed "Effort breakdown (worker estimate, not measured)" (source lines 9-21). The six acceptance criteria are the script-written REQ lines 57-62, and none says "full suite". REQ-1252002 asks that "updated installer tests pass", which Task 2 (plan lines 47-48) and Task 3 (plan line 61) schedule. The source's own "regression gate" (cheatsheet row for `tests/unit/test_cli_install.py`, source line 36) is the installer integration test, and Task 2 runs it (plan line 48). The `sync` check has nothing to check: `make sync-dev` copies `skills, agents, commands, hooks, templates`, and no task touches those. Variant 1 rated it MINOR and non-blocking.
4. **The runtime gap (V1.F2) is framed as the plan can achieve it.** The source says "Current-pin runtime acceptance remains unchecked because only v5.3.3 is cached locally" (source line 39) and "No tests, fresh-session checks... ran" (source line 53), and it tells the planner to "verify its actual hooks" (source line 27). The plan's constraint (plan line 71) forbids installing or executing vendor code. So source reading is the planned, disclosed substitute, and plan line 76 makes the artifact say so in plain words. Variant 1 flags the residue that is left (the coverage slice still says "covered", and `not checked` is allowed) without declaring the plan impossible.
5. **Single, consistent representation.** Variant 1 has one findings block with one severity scale. Variant 2 carries two (see Weaknesses 3).
6. **Smaller unique finds.** V1.F3 (plan line 100 "no sentence stronger than Task 4's evidence" versus plan line 91 asserting `/ponytail full`, `/ponytail ultra` and bare `/ponytail` while Task 4 line 74 records only three behaviors) is accurate, though minor.

## Weaknesses identified in Variant 2

1. **It treats an estimate line as an acceptance criterion.** V2.F1 says source line 16 "explicitly requires all four kinds of verification" and marks it MAJOR and blocking. Line 16 is the p5 row of a "worker estimate, not measured" block, and the block's own check line says the estimate is "outside the class range" (source line 20). The acceptance criteria are the six REQ lines (57-62). V2 also accepted the brief's INF-005 without questioning where it came from, even though its own audit says it checked "the five inferred requirements in the supplied coverage matrix" (V2 line 12).
2. **Its blocking logic does not match its own evidence.** For V2.F1, the plan still meets REQ-1252002. For V2.F2, the plan discloses the limit on plan line 76 and the source anticipates it (source lines 39, 53, 100). Neither gap leaves a requirement unmeetable by the plan as designed. A blocking flag should mean the plan cannot reach the source's criteria or would ship something false or destructive.
3. **Two scales and two taxonomies in one card.** The deviation table (V2 lines 18-22) says MEDIUM, MEDIUM, LOW and labels all three rows "Drift". The findings block (V2 lines 31-33) says MAJOR, MAJOR, MINOR with categories `missing-requirement`, `missing-requirement`, `other`. "Drift" is a post-execution label (the reflect skill reserves the four-way taxonomy for UC-2, completed work); nothing has been executed, so nothing can have drifted. Row 3 calls a defect in the review brief's matrix "Drift", which is not a plan deviation at all.
4. **No grounding beyond the plan and source.** V2's notes (line 26) say nothing was run, and it cites no hook or guide lines. So it cannot weigh how serious the runtime gap really is (do the hooks do what the plan expects?) and it missed the statusline defect entirely.
5. **Identity metadata does not match.** Header says `model_class: haiku`, `model: claude-haiku-5-5`; the self-report says "OpenAI GPT; exact model identifier is not available" (V2 lines 3, 36). That does not change any finding, but it lowers confidence in how the card was produced.
6. **V2.F3 is about the review brief, not the plan.** The plan already covers the migration text (plan line 92), so no plan edit follows from it.

## Concessions

1. **No explicit verdict line.** Variant 1's card has none (S-002). A consumer has to count `blocking: true` objects. Variant 2's line is clearer in form even though its content is wrong.
2. **V1.F2 wording is loose.** "consumer-unknown" is unexplained, and the sentence "Nothing makes the final report mark them unverified" is only half right: plan line 76 does make the artifact say so, and plan lines 100 and 117 limit the guide and changelog wording. The real residue is narrower: the coverage slice's "covered" label and the `not checked` escape in plan line 75. V2 is right that this escape is a hole. It is the closest call in the debate; I hold it at non-blocking, but the fix is one clause.
3. **V1.F5 is weak.** Task 2's "no other assertion in the file changes" (plan line 46) is a Task-2-scoped check, and Task 3 runs after it (plan line 54). Only an invented final-diff check would conflict. I downgrade it to a note.
4. **V1.F1 rests on the 5.3.3 lead only.** The plan itself says the pinned v5.4.0 is the real evidence (plan line 71). So F1 stays a hedged, non-blocking MAJOR.
5. **U-004 is valid.** The matrix did omit the backed-up migration requirement (source line 14). Variant 1 did not audit the matrix (C-003).
6. **V1.F3 overlaps existing text.** The guide already says bare `/ponytail` switches on at `full` when the default is `off` (guide lines 541-543), so Task 5 is partly "keep". It stays MINOR.

## Shared assumptions

- **A-001 (estimate-block lines carry requirement force): QUALIFY.** They are the worker's record of what the issue asked to be verified ("Run the requested installer tests..."), so they are a legitimate prompt for a finding. They are not acceptance criteria: the criteria block (source lines 55-63) holds only REQ-1252001 to 006, is "written by script", and none mentions a full suite, lint or sync. Treat them as MINOR-level coverage hints, never as blocking requirements. That is consistent with how V1.F4 and V2.F3 should both be rated.
- **A-002 (the executor runs no final full-suite, lint or sync gate unless a task names it): QUALIFY.** It is partly false. `~/.claude/skills/sc-implement-protocol/SKILL.md` lines 175-189 ("Extras (after verdict, never the gate)") detect and run lint (`ruff`, `make lint`) and tests (`make test`, `uv run pytest`), preferring "the cheapest command scoped to this task's files", and record `lint=` and `test=` per task. A failed extra "does not change the spec verdict". So lint and tests do get an advisory run, a full-suite run is not guaranteed, and the sync check has nothing to check because no synced directory is touched. The omission is real but small, and it cannot be blocking.
- **A-003 (shared meaning of `blocking`): QUALIFY.** The brief only says a MINOR finding is never blocking. I propose this rule for the merge: a finding is blocking only if, with every task executed faithfully and every acceptance line passing, a source acceptance criterion (a REQ line) would still be unmet or false without the plan disclosing it, or the plan would cause data loss or a false shipped statement. Under that rule F4 is not blocking (no REQ names it), F1 is not blocking (hedged, one paragraph, fixable at review of Task 5), and F2 is not blocking because the plan discloses the substitution (plan line 76) and the source states the gap (source line 39). If the merge picks a stricter rule ("any REQ not shown satisfied at runtime"), V2.F2 would become blocking and the verdict would flip; I flag that as the single decision that matters.

## Per-point positions

| Point | Superior variant (V1, V2 or TIE) | One-line evidence |
|---|---|---|
| S-001 | TIE | The brief requires only the findings block; V1's audit adds checked facts, V2's extra sections add a second view that disagrees (see S-003). |
| S-002 | V2 | V2 line 8 states a verdict and V1 has none, but V2's verdict (FAIL) rests on two overstated blocking flags (X-001). |
| S-003 | V1 | V1 uses one scale; V2's table says MEDIUM/LOW and "Drift" while its block says MAJOR/MINOR and `missing-requirement` (V2 lines 18-22 vs 31-33). |
| C-001 | V1 | Source lines 39, 53, 100 say runtime acceptance is unchecked and the plan discloses source-reading at line 76; V2 is right about the `not checked` escape at plan line 75. |
| C-002 | V1 | V1 verified plan line numbers, the guide, `apply_settings_defaults` and the 5.3.3 hooks (activate 33-36, subagent 20-22, tracker 117); V2 ran nothing and read no hook. |
| C-003 | V2 | V2 audited the coverage matrix against the spec and found the omitted migration requirement (source line 14); V1 did not. |
| C-004 | V1 | "Drift" is a post-execution label and V2 applies it to three pre-execution items, one of which is a matrix defect and not a plan deviation. |
| C-005 | TIE | Both cards' header model differs from their self-report; V2's differs by vendor, V1's only in naming; neither changes a finding. |
| X-001 | V1 | Zero findings meet the blocking rule in A-003; plan lines 26-61 and 81-101 satisfy REQ-1252001, 002, 003, 006. |
| X-002 | V1 | Source line 16 is in a "worker estimate, not measured" block; the REQs (source lines 57-62) do not name a full suite; plan lines 47-48 and 61 schedule the REQ-1252002 tests. |
| X-003 | V1 | The plan discloses source-only verification (plan line 76) and the source anticipates it (source line 39); closest call, fix is one clause in Task 4's acceptance. |
| A-001 | TIE | Both cards share the assumption; the right answer is QUALIFY (hint, not criterion). |
| A-002 | TIE | Both share it; `sc-implement-protocol/SKILL.md` lines 175-189 run advisory lint and tests, so it is partly false for both. |
| A-003 | TIE | The brief gives no rule; the merge must adopt one, and my proposal makes X-002 and X-003 non-blocking. |
| U-001 | V1 | Guide lines 517-524 versus activate lines 33-36 and 73-74; Task 5 (plan lines 87-94) does not list that paragraph. |
| U-002 | V1 | Plan line 91 asserts `/ponytail full`, `ultra` and bare `/ponytail`, but Task 4's behavior list (plan line 74) records only three behaviors. |
| U-003 | V1 | Real wording clash but task-scoped and ordered (plan lines 46, 54); low value, I downgrade it. |
| U-004 | V2 | Brief lines 16-36 lack an entry for source line 14's backed-up migration; plan line 92 already covers it, so it is a record defect only. |

## Finding dispositions

| Finding | Recommended disposition (kept / downgraded / dropped) | Should blocking be true or false? | One-line reason with plan/source line evidence |
|---|---|---|---|
| V1.F1 | kept (MAJOR) | false | Guide lines 517-524 describe a first-session statusline note that the 5.3.3 hook skips under `off` (activate lines 33-36 before 73-74); Task 5's list (plan lines 87-94) omits it; only the lead was read, so it is hedged. |
| V1.F2 | kept (MAJOR), merged with V2.F2, wording tightened to "add one clause making the final report list REQ-1252004 and 005 as source-read only" | false | Plan line 76 discloses source-only reading and source lines 39, 53 and 100 state the runtime gap; the remaining hole is `not checked` at plan line 75 and the "covered" label. |
| V1.F3 | kept (MINOR) | false | Plan line 100 ("no stronger than Task 4's evidence") cannot be applied to the `/ponytail full`, `ultra` and bare claims at plan line 91 while Task 4 line 74 lists three behaviors. |
| V1.F4 | kept (MINOR), merged with V2.F1 | false | Source line 16 is in a "worker estimate, not measured" block, no REQ names it, REQ-1252002 is scheduled (plan lines 47-48, 61), and `sc-implement-protocol` extras already run lint and tests advisory. |
| V1.F5 | downgraded (to a note) | false | Plan line 46 is a Task 2 check and Task 3 runs after it (plan line 54); only an invented final-diff check would clash. |
| V2.F1 | downgraded (MAJOR to MINOR), merged with V1.F4 | false | Same evidence as V1.F4; a MAJOR blocking flag on an estimate line is not supported by the REQ list at source lines 57-62. |
| V2.F2 | kept as MAJOR, merged with V1.F2 | false | Right about the `not checked` escape (plan line 75); wrong that the plan "replaces" the check silently, since plan lines 71-76 and source lines 39, 53, 100 state it. |
| V2.F3 | kept (MINOR, informational) | false | Brief lines 16-36 omit source line 14's backed-up migration; plan line 92 covers it, so no plan edit follows; fix the matrix, not the plan. |

## Recommended overall plan verdict

**PASS** (with advisory findings). The plan maps all six REQs to tasks, its line citations are accurate, and its design choices (no installer code change, a preservation test that cannot pass on the shipped default alone, evidence-first documentation) are sound; none of the eight findings meets the blocking rule I propose in A-003. The plan should still be tightened before execution at low cost: add one clause to Task 4's acceptance (plan lines 73-77) so the final report lists REQ-1252004 and REQ-1252005 as verified by source reading only, make Task 4 or Task 5 cover the statusline paragraph at guide lines 517-524, and optionally add an advisory `uv run pytest` and `ruff` run to the closing task. If the merge adopts a stricter blocking rule under A-003 (any REQ not shown satisfied by a live session), V2.F2 alone would flip the verdict to FAIL, and that is the one decision I would put to the owner.
