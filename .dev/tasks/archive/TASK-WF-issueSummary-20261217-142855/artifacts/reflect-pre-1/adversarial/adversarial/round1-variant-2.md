# Round 1 statement: Variant 2 (reviewer-2-card, persona qa)

## Position summary

Variant 2 found real gaps that are worth keeping: the plan never runs lint or the broader tests, and Task 4 can finish with every behavior marked `not checked` while still claiming to cover REQ-1252004 and REQ-1252005. But I now think both of my "blocking" flags are too strong, and Variant 1 found a verified defect I missed (the stale statusline paragraph). The correct merged verdict is PASS with a short list of non-blocking fixes.

## Steelman of Variant 1

The strongest version of Variant 1: it is the only card that checked the plan against live files instead of only reading the plan and source. It confirmed every plan line number (defaults line 15, test lines 138 and 205, guide lines 451, 452, 609, changelog lines 5 and 7). It read `apply_settings_defaults` and confirmed the "no installer change" constraint is sound. It read the cached 5.3.3 hooks with line numbers. That work produced the best finding in either card: guide lines 517-524 promise a one-time statusline note on the first session, but in the 5.3.3 lead `activate()` exits at lines 33-36 when the mode is `off`, before the statusline step at line 74. I checked both files and the claim holds. Neither Task 4 nor Task 5 covers that paragraph (Task 5's second bullet stops at line 515).

Variant 1 also calibrates `blocking` against what the source itself says. The source says runtime acceptance "remains unchecked" (source.md:39) and the estimate tells the worker to "Assume the pinned plugin already supports off mode" (source.md:16). Given that, a plan that reads the pinned hooks is following the source, not dodging it. Its zero-blocking result is consistent with that. It also caught two small internal plan problems (Task 5 asserts behavior Task 4 never records; Task 2 says "no other assertion changes" while Task 3 adds a test in the same file).

What Variant 1 gets right that I did not: grounding, the statusline gap, and proportionate blocking.

## Strengths claimed

1. **The "not checked" escape hatch (V2.F2).** Plan line 75 lets each Task 4 section say `not checked`. All three could, and Task 4 would still pass while its `Covers:` line (plan line 67) claims REQ-1252004 and REQ-1252005. Variant 1 notes the missing "unverified" label but does not name this zero-evidence path. This is the sharpest edge case in either card.
2. **Unmapped verification work (V2.F1).** The matrix marks INF-005 unmapped (brief lines 33-36). The plan has no lint, no `make verify-sync` and no broad test run. Plan line 22 only says to use `uv run pytest`, and Task 3's last bullet (plan line 61) runs one file. Both cards agree the gap exists; only the blocking flag differs.
3. **Persona instruction followed (V2.F3).** The qa brief says to audit the matrix against the spec body. Variant 2 did, and found a real omission: source.md:14 ("optional backed-up migration") is absent from INF-001 to INF-005 (brief lines 16-36). It also correctly said the plan already covers it (plan line 92), so it did not inflate it.
4. **Accurate citations.** I checked plan 45-48, 58-61, 71-76, 92 and source 14, 16, 25, 60-61. All match.
5. **Honest limits.** The notes say plainly that nothing was run.

## Weaknesses identified in Variant 1

1. **Missing verdict.** The card has no explicit verdict line, so a reader has to infer PASS from "no blocking findings." (Minor; the required block does not need one.)
2. **F2 remedy is thin.** It says the final report should mark the two requirements unverified, but the plan has no final report step that would do it, and the card tags it "consumer-unknown" without saying which consumer. It does not mention that `not checked` is a permitted outcome for all three sections.
3. **F4 sits at MINOR despite the matrix.** The T1 matrix itself flagged INF-005 as the one unmapped item, and plan line 61 runs only one test file. Lint on the new Task 3 test code is a real CI risk. MINOR is defensible, but it leaves the lint and sync steps with no owner.
4. **F1 rests on the 5.3.3 lead, not 5.4.0.** The card says "likely." My check confirms the 5.3.3 behavior, but the pinned version is unread, so the finding is probable, not proven. The fix should be "read this in Task 4," not "rewrite the paragraph."
5. **F5 is weak.** Task 2's "no other assertion in the file changes" is plainly about Task 2's own edit; Task 3 depends on Task 2 and runs after it. The contradiction only appears if someone checks Task 2 against the final diff. A wording fix is cheap, but it is a nit.
6. **F3 partly restates existing text.** The bare `/ponytail` sentence is already in the guide (installation.md:541-544). Task 5 line 91 lists it as an addition, so the evidence chain is loose, but Task 5 is mostly keeping text that already exists.

## Concessions

1. **Blocking on V2.F1 was too strong.** Source line 16 sits in the block labeled "worker estimate, not measured" (A-001). I searched the repo for `PONYTAIL_DEFAULT_MODE`: the only code and test uses are the two stale assertions, the shipped default and the guide. No other test reads the default or the guide, so a full suite run would add little over the two named test files. And `/sc:implement` runs lint and tests as advisory extras after each task (sc-implement-protocol SKILL.md lines 177-189), so the gap is smaller than I said. My text "Source:16 explicitly requires all four kinds" overstated it.
2. **Blocking on V2.F2 was too strong.** The source itself says runtime acceptance is unchecked (source.md:39, 53) and tells the worker to assume support (source.md:16). Source line 27 says "verify its actual hooks", which reading the pinned hooks does. The plan also forbids running vendor code (plan line 71), a deliberate safety choice. The gap is real (REQ-1252004 and 005 are phrased as live-session outcomes), but the fix is an honest label, not a block.
3. **I missed the statusline defect.** I never read the guide or hooks, so I could not find it. It is real and should be kept (as Variant 1's F1).
4. **My deviation table is inconsistent with my findings block** (S-003, C-004). It uses `Drift`, a post-execution label, plus MEDIUM and LOW, while the block uses MAJOR and MINOR and different categories. The block is the machine-read part, but the table should not have carried a second, conflicting scale.
5. **My card's identity data is inconsistent** (C-005): header says haiku, self-report says "OpenAI GPT." This does not change the findings but lowers trust in provenance.
6. **My FAIL verdict is not supported** once the two blocking flags go.

## Shared assumptions

- **A-001: QUALIFY.** The estimate block (source.md:12-16) has real planning force: the plan maps p1 to p4 one-to-one onto Tasks 1 to 3, 5 and 6, and my own F3 relies on p3. But it is labeled "worker estimate, not measured," its test line says "requested installer tests," and none of its lines is a numbered acceptance criterion. So it can support a MINOR or non-blocking gap, not a blocking one. For F2, A-001 does not apply: its citations are source.md:25 and 60-61, which are body and criteria text.
- **A-002: QUALIFY.** `/sc:implement` does not guarantee a full suite, lint and sync gate, but it is not empty either. Its "Extras" section (SKILL.md lines 177-189) detects and runs lint (`make lint`, `ruff`) and tests (`make test`, `uv run pytest`) after the verdict, scoped to task files where possible, and says a failure "does not change the spec verdict." It lists no sync check. So naming the checks in a task is the only way they become required, but lint and tests partly happen anyway. That weakens the case for blocking.
- **A-003: QUALIFY.** The cards do need a shared meaning, since the brief only says a MINOR finding is never blocking. I propose: a finding is blocking only if the plan, executed faithfully, cannot satisfy a numbered source acceptance criterion, or would cause a defect (data loss, wrong shipped behavior). A missing advisory check, a stale doc paragraph, or a coverage-record defect is non-blocking. Under that rule V1.F4/V2.F1 are non-blocking. REQ-1252004 and 005 can only be met at source-read level, but the source accepts that, so V1.F2/V2.F2 are non-blocking with a required label.

## Per-point positions

| Point | Superior variant | One-line evidence |
|---|---|---|
| S-001 (card layout) | TIE | V2's table and notes add readability; V1's single block is cleaner; neither affects findings. |
| S-002 (explicit verdict field) | TIE | V2 states a verdict, but that FAIL rests on blocking flags I concede; V1 omits one. |
| S-003 (dual representation) | V1 | V2's table (MEDIUM, Drift) disagrees with its block (MAJOR, missing-requirement). |
| C-001 (runtime-check remedy) | V1 | V1's label remedy fits source.md:16, 27, 39; V2 names no feasible verification, though V2 alone spots the `not checked` path (plan:75). |
| C-002 (grounding depth) | V1 | V1 read the guide, installer and 5.3.3 hooks; I verified its statusline claim; V2 read only plan and source. |
| C-003 (coverage-matrix audit) | V2 | Brief persona line asks for it; V2 found the missing migration item (source:14 vs brief:16-36), V1 did not audit the matrix. |
| C-004 (deviation classification) | V1 | V2 labels a pre-execution audit with post-execution `Drift` and a different severity scale. |
| C-005 (identity metadata) | V1 | V1's header and self-report agree; V2 says haiku in the header and "OpenAI GPT" in the report. |
| X-001 (overall verdict) | V1 | No finding survives as blocking, so PASS; V2's FAIL (line 8) depends on conceded flags. |
| X-002 (full suite, lint, sync blocking) | V1 | Estimate-block source (A-001), no other consumers of the default, implement runs lint and tests as extras. |
| X-003 (runtime-check blocking) | V1 | source.md:16, 27, 39 accept hook reading; plan:71 forbids executing vendor code. |
| A-001 (estimate lines are requirements) | TIE | Both cards share it; real but weaker than numbered criteria. |
| A-002 (executor runs no final gate) | TIE | Both share it; partly false because of implement extras (SKILL.md:177-189). |
| A-003 (meaning of blocking) | TIE | Both lacked a shared rule; one is proposed above. |
| U-001 (statusline note stale) | V1 | Verified: installation.md:517-524 vs ponytail-activate.js:33-36 and 74; plan Task 5 range ends at line 515. |
| U-002 (Task 5 vs Task 4 scope) | V1 | Plan:91 lists bare `/ponytail` behavior; Task 4's three sections (plan:74) do not. |
| U-003 (Task 2 vs Task 3 wording) | V1 | Real but trivial: plan:46 vs plan:50-61. |
| U-004 (matrix omits migration) | V2 | Brief:16-36 has no migration item; plan:92 covers it, so it is a record defect only. |

## Finding dispositions

| Finding | Recommended disposition | Should blocking be true or false? | One-line reason |
|---|---|---|---|
| V1.F1 (statusline note goes stale) | kept | false | Verified at installation.md:517-524 and 5.3.3 activate hook lines 33-36 vs 74; plan Task 5 (lines 89-94) never touches it; 5.4.0 unread, so add it to Task 4 and Task 5. |
| V1.F2 (runtime checks only read, coverage marks them covered) | kept | false | Plan:67 covers REQ-1252004/005 with source reading only; source.md:16, 27, 39 accept that; merge in V2's point that plan:75 lets all three sections end `not checked`, and require a closeout label. |
| V1.F3 (Task 5 claims beyond Task 4 evidence) | kept | false | Plan:91 asserts bare `/ponytail` and `full`/`ultra`; Task 4 (plan:74) records three behaviors; MINOR wording fix. |
| V1.F4 (full suite, lint, sync not run) | kept | false | Source.md:16 and the INF-005 unmapped row; only plan:61 test runs; MINOR, add one lint and test run line. |
| V1.F5 (Task 2 vs Task 3 assertion wording) | kept | false | Plan:46 vs plan:50-61; trivial scope wording; could be dropped with little loss. |
| V2.F1 (full suite, lint, sync, was blocking) | downgraded | false | Same gap as V1.F4; estimate-block source (source:16), no other consumers of the default (repo search), implement extras run lint and tests. |
| V2.F2 (live-session checks replaced, was blocking) | downgraded | false | Gap is real (plan:71-76, `not checked` allowed) but the source accepts source-read evidence (source:16, 27, 39); fix is a required label, not a block. |
| V2.F3 (matrix omits migration requirement) | kept | false | Brief:16-36 lacks source:14's migration item; plan:92 covers it; harness record defect only, no plan edit needed. |

## Recommended overall plan verdict

**PASS.** No finding meets the proposed blocking rule. The plan maps all six numbered requirements to tasks, its line numbers are right, and its constraints (no installer change, pin untouched, no vendor code run) are sound. The merged result should still list these non-blocking fixes for a surgical edit: (1) add the statusline paragraph (guide 517-524) to Task 4's checks and Task 5's change list; (2) add a closeout rule that REQ-1252004 and REQ-1252005 are reported as "read from source only, not verified in a live session," and that an all-`not checked` Task 4 does not count as covered; (3) add one verification line running lint and the broader installer tests; (4) tie Task 5's bare `/ponytail` claim to Task 4 evidence; (5) scope Task 2's "no other assertion changes" wording to that step.
