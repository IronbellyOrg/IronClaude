# Base Selection (sc:adversarial Step 3: hybrid scoring)

## Metadata

- Judge: judge_identity = sonnet class (runtime model claude-gw-tier1b)
- judge_class_collision: true (all three debater classes, sonnet, haiku and opus, are the only classes available; the judge shares the sonnet class with V1)
- Variants: V1 = variant-1-original.md (analyzer, sonnet, PASS 0.88), V2 = variant-2-original.md (qa, haiku, PASS 0.94), V3 = variant-3-original.md (refactorer, opus, PASS 0.85)
- Subject: the plan `/home/coder/workspaces/worktrees/IronClaude/issue-788/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/TASK-WF-issueSummary-20261203-221811.md` against `source.md` beside it
- Inputs read: the three cards, diff-analysis.md, debate-transcript.md, invariant-probe.md, debate/round1-advocate-{1,2,3}.md, debate/round2-advocate-{1,2,3}.md, debate/round2.5-fault-finder.md. I also re-read the plan, source.md, handoff.py (ranges 148-153, 268-298, 445-495, 530-579, 592-651), approval_record.py (36-57, 122-130, 190-307), swarm/atomic.py:10-40, WORKER-CONTRACT.md:427-435, tests/issue_pipeline/test_handoff_crash.py:1-80, test_approval_record.py:146-167 and test_handoff.py:730-749. Nothing was run. A Bash spot-check was blocked by the launch-level guard, and Grep/Glob failed with `rg` EACCES, so I used Read only. The claim that `src/superclaude` has no reader of `by-dispatch/` is carried from round2.5-fault-finder.md and is not re-verified by me.

## Quantitative layer (50 percent)

Requirement set: the 12 diff points of diff-analysis.md (S-001, S-002, C-001 to C-007, X-001, A-001, A-002). No formal requirement IDs exist in the cards or the source, so the diff points are the stand-in requirement set. A point counts as addressed when the card holds a finding, an explicit check or an explicit statement on that point's subject. S-001 and S-002 are about the card's own layout and verdict block; every card has both, so all three count them as addressed, which changes no ranking.

### RC (requirement coverage, weight 0.30)

| Variant | Points addressed | Count | RC |
|---|---|---|---|
| V1 | S-001, S-002, C-001 (F1), C-002 (F2), C-003 (F3), C-007 (closing note), X-001 (F1) | 7 of 12 | 0.5833 |
| V2 | S-001, S-002, C-005 (INF-003 check), X-001 (its refusal claim, later falsified) | 4 of 12 | 0.3333 |
| V3 | S-001, S-002, C-001 (F1), C-003 (sound list "scope stays within the spec"), C-004 (F2), C-006 (closing note), C-007 ("plan order matches H6, H8, H9"), X-001 (F1) | 8 of 12 | 0.6667 |

Not addressed by any card: A-001, A-002 (surfaced only by the diff analysis and answered in the debate).

### IC (internal consistency, weight 0.25)

| Variant | Scorable claims | Contradictions | IC |
|---|---|---|---|
| V1 | 15 (summary 1, findings 3, held 10, note 1) | 1 (summary "no step passes vacuously" against F1 "a bare pytest.raises(ho.HandoffError) would also pass on an unrelated refusal"; V1's own Round 1 concession 2) | 0.9333 |
| V2 | 9 (summary 1, checked 4, counts 3, note 1) | 0 | 1.0000 |
| V3 | 12 (summary 1, findings 2, sound 8, note 1) | 0 | 1.0000 |

V2's refusal claim is wrong against the code, but that is an external error (scored under Correctness), not an inside-the-card contradiction.

### SR (specificity ratio, weight 0.15)

| Variant | Concrete | Vague | SR |
|---|---|---|---|
| V1 | 14 (F1 to F3 with file:line, 10 held items, the note with WORKER-CONTRACT.md:429) | 1 (the summary) | 0.9333 |
| V2 | 7 (3 plan-line checked items, 3 counts, the not-run note) | 2 (the summary; checked item 4 "no incompatible call ... was found") | 0.7778 |
| V3 | 11 (F1, F2, 8 sound items, the directory-risk note) | 1 (the summary) | 0.9167 |

### DC (dependency completeness, weight 0.15)

Internal references that resolve inside the card or its cited files.

| Variant | References | Resolve | DC |
|---|---|---|---|
| V1 | 26 (F1 4, F2 2, F3 3, held 15, note 1, plus the plan and source lines) | 26 (I re-read the helper, contract, atomic.py, plan and source ranges; the `__init__.py` and `test_start_fault.py` existence claims rest on the card and round1-advocate-1.md's Glob) | 1.0000 |
| V2 | 7 (plan 30-40, 49-60, 19-22, 60, source.md:7-11, "INF-003", "four coverage rows") | 5 (INF-003 and the coverage matrix live in reviewer-briefs/reviewer-2.md, outside the card and its cited files) | 0.7143 |
| V3 | 24 (F1 5, F2 2, sound 16, plan and source lines) | 24 (handoff.py:449-460 covers the `_FORWARD` and `_EXEC_WITH` tables, 639-641 is the intent guard, atomic.py:22-32 is the temp-file write) | 1.0000 |

### SC (section coverage, weight 0.15)

Top-level keys per card: V1 10 (persona, model_class, model, verdict, reviewer_confidence, reviewer_model_self_report, summary, findings, held, note); V2 13 (the same 8 plus checked, spec_units_audited, fully_covered, deviations, note); V3 10 (the same 8 plus sound, note). Maximum 13.

| Variant | Keys | SC |
|---|---|---|
| V1 | 10 of 13 | 0.7692 |
| V2 | 13 of 13 | 1.0000 |
| V3 | 10 of 13 | 0.7692 |

### quant = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC

| Variant | 0.30 RC | 0.25 IC | 0.15 SR | 0.15 DC | 0.15 SC | quant |
|---|---|---|---|---|---|---|
| V1 | 0.1750 | 0.2333 | 0.1400 | 0.1500 | 0.1154 | **0.8137** |
| V2 | 0.1000 | 0.2500 | 0.1167 | 0.1071 | 0.1500 | **0.7238** |
| V3 | 0.2000 | 0.2500 | 0.1375 | 0.1500 | 0.1154 | **0.8529** |

## Qualitative layer (50 percent): 30-criterion additive binary rubric

Method: two passes over the same 90 cells. Pass 1 walked V1, V2, V3; pass 2 walked V3, V2, V1, each re-reading the card cold. Both passes are mine, so the independence is limited to reading order and re-reading. The disagreements all come from the rule "no evidence found means NOT MET": pass 1 tended to credit a close fit and pass 2 held to the literal wording. Each disagreement was re-evaluated once with both pieces of evidence, and that verdict is final. In the table, `P1/P2/F` are pass 1, pass 2 and final; `M` is MET and `N` is NOT MET. A requirement of the source here means the four explicit requirements of source.md:11 and the plan's constraints (lost reply gives no second start; recovery through the adoption row and the `by-dispatch` pointer; no new code unless a gap; no second per-issue store).

### Completeness

| # | V | CLAIM | EVIDENCE | P1/P2/F |
|---|---|---|---|---|
| 1 | V1 | Covers all explicit requirements of the source | Held items on `adopt_create` refusals, `create_start_intent` False and the pointer cover the start refusal, recovery and (held 8) the file count; nothing on the no-new-code constraint. | M/N/**N** |
| 1 | V2 | same | "scope constraints: ... the plan prohibits another per-issue store, limits source changes to demonstrated gaps"; "the narrowed request (source.md:7-11) is addressed" | M/M/**M** |
| 1 | V3 | same | "scope stays within the spec (source.md:11): one test file, no second store, no live Orca call" plus the sound list on lost reply and recovery | M/M/**M** |
| 2 | V1 | Edge cases and failure scenarios | F1 "would also pass on an unrelated refusal such as bad-set-key"; "at revision 1 the helper returns conflict, handoff.py:609-610" | M/M/**M** |
| 2 | V2 | same | No evidence found beyond restating the plan's own lost-reply scenario (checked item 1) | M/N/**N** |
| 2 | V3 | same | F1 "the intent-exists path returns blocked and does not raise"; the closing note on a shared directory | M/M/**M** |
| 3 | V1 | Dependencies and prerequisites | "the first start-reserved mark passes every precondition ... (handoff.py:617-641)"; "tests/issue_pipeline/__init__.py exists; test_start_fault.py does not exist yet" | M/M/**M** |
| 3 | V2 | same | No evidence found | N/N/**N** |
| 3 | V3 | same | F2 "Task 2 depends on Task 1"; "the first start-reserved mark meets every precondition" | M/M/**M** |
| 4 | V1 | Success criteria | Summary "no Blocking or Medium finding; no step passes vacuously"; F1 suggestion `assert err.value.reason == "execution-key-misplaced"` | M/M/**M** |
| 4 | V2 | same | `spec_units_audited: 4`, `fully_covered: 4`, `deviations: 0` | M/M/**M** |
| 4 | V3 | same | Summary "The planned test can pass; no Blocking findings; two optional notes"; F1 suggestion | M/M/**M** |
| 5 | V1 | Out of scope stated | No evidence found (no statement of what was not run or not reviewed) | N/N/**N** |
| 5 | V2 | same | "no commands or tests were run; this review establishes plan adequacy, not implementation success" | M/M/**M** |
| 5 | V3 | same | "Not run; read-only review." in the closing note | N/M/**M** |

Completeness: V1 3, V2 3, V3 5.

### Correctness

| # | V | CLAIM | EVIDENCE | P1/P2/F |
|---|---|---|---|---|
| 1 | V1 | No factual errors | F3 "authorized expansion, not drift" names no authorizer (conceded, round2-advocate-1.md:8); F2 "Wrong citation" is stronger than "the range ends before the pointer body" (round2-advocate-1.md:7) | N/N/**N** |
| 1 | V2 | same | "would fail if the helper guards allowed another reservation" is false for the start-intent guard: the second mark is refused at handoff.py:479-481 before handoff.py:639-641 (conceded, round2-advocate-2.md:22) | N/N/**N** |
| 1 | V3 | same | Closing note "the file-count checks still pass but the no-second-store check proves less" is not shown; handoff.py:271-273, 292-294 and approval_record.py:126-129 make a shared base count the same or fail loudly (withdrawn, round2-advocate-3.md:11) | M/N/**N** |
| 2 | V1 | Feasible technical claims | The F1 suggestion is valid: `ApprovalError.reason` exists (approval_record.py:49-54) | M/M/**M** |
| 2 | V2 | same | "the helper implementations were read and no incompatible call ... was found" agrees with A-001 (ACCEPT, 95 percent) | M/M/**M** |
| 2 | V3 | same | F1 suggestion; sound items verified against handoff.py:617-641 and 548-578 | M/M/**M** |
| 3 | V1 | Consistent terminology | `uncertain`, `started`, `start-reserved`, "second wake", "Dispatch" used in one sense throughout (findings and held list) | M/M/**M** |
| 3 | V2 | same | "start-intent file", "Dispatch ids", "adoption row" used consistently across checked items | M/M/**M** |
| 3 | V3 | same | F1, F2 and the sound list use the helper names and states as in handoff.py:449-454 | M/M/**M** |
| 4 | V1 | No internal contradictions | Summary "no step passes vacuously" against F1 "a bare pytest.raises(ho.HandoffError) would also pass on an unrelated refusal" | M/N/**N** |
| 4 | V2 | same | No evidence of a contradiction in the card text | M/M/**M** |
| 4 | V3 | same | No evidence of a contradiction (F1, F2 and sound list agree) | M/M/**M** |
| 5 | V1 | Claims supported by evidence | Every finding has a `citations` list; every held item names file:line | M/M/**M** |
| 5 | V2 | same | Checked items cite plan lines only; no helper line although "the helper implementations were read" | N/N/**N** |
| 5 | V3 | same | F1 and F2 have `citations`; each sound item names file:line | M/M/**M** |

Correctness: V1 3, V2 3, V3 4.

### Structure

| # | V | CLAIM | EVIDENCE | P1/P2/F |
|---|---|---|---|---|
| 1 | V1 | Logical ordering | verdict, summary, findings, held, note (variant-1-original.md:2-43) | M/M/**M** |
| 1 | V2 | same | verdict, summary, findings, checked, counts, note (variant-2-original.md:2-18) | M/M/**M** |
| 1 | V3 | same | verdict, summary, findings, sound, note | M/M/**M** |
| 2 | V1 | Consistent hierarchy | Findings use id, grade, claim, citations; F2 and F3 omit the optional `suggestion` | M/N/**M** |
| 2 | V2 | same | Flat scalar keys plus one list | M/M/**M** |
| 2 | V3 | same | F1 and F2 share the same fields | M/M/**M** |
| 3 | V1 | Separation of concerns | Defects (findings) apart from verified facts (held) and the caveat (note) | M/M/**M** |
| 3 | V2 | same | Checked list apart from counts and note | M/M/**M** |
| 3 | V3 | same | Findings apart from the sound list and note | M/M/**M** |
| 4 | V1 | Navigation aids | Ids F1 to F3 and a `citations` list per finding | M/M/**M** |
| 4 | V2 | same | No ids; each checked item carries a plan-line range as locator | M/N/**M** |
| 4 | V3 | same | Ids F1, F2 and `citations` | M/M/**M** |
| 5 | V1 | Follows the card convention | Header keys persona, model_class, model, verdict, reviewer_confidence, reviewer_model_self_report, summary, findings | M/M/**M** |
| 5 | V2 | same | Same header keys; extra count keys added | M/M/**M** |
| 5 | V3 | same | Same header keys | M/M/**M** |

Structure: V1 5, V2 5, V3 5.

### Clarity

| # | V | CLAIM | EVIDENCE | P1/P2/F |
|---|---|---|---|---|
| 1 | V1 | Unambiguous language | F1 names the exact reason and revision; only the summary phrase "no step passes vacuously" is loose | M/N/**M** |
| 1 | V2 | same | "would fail if the helper guards allowed another reservation" does not say which guard; "the four coverage rows" points at an outside matrix | N/N/**N** |
| 1 | V3 | same | F1 says which guard is and is not reached | M/M/**M** |
| 2 | V1 | Concrete | file:line on 14 of 15 claims | M/M/**M** |
| 2 | V2 | same | `spec_units_audited: 4` names no units (accepted by advocates 2 and 3, round2-advocate-2.md:14, round2-advocate-3.md:8) | M/N/**N** |
| 2 | V3 | same | file:line on 11 of 12 claims | M/M/**M** |
| 3 | V1 | Each section has one purpose | findings, held, note | M/M/**M** |
| 3 | V2 | same | checked, counts, note | M/M/**M** |
| 3 | V3 | same | findings, sound, note | M/M/**M** |
| 4 | V1 | Terms defined | F1 "execution-key-misplaced (same-state write carrying execution keys)"; held 6 "by-dispatch/ctx_788 holding "<hid>\n"" | M/M/**M** |
| 4 | V2 | same | "spec units" and "coverage rows" are not defined in the card | N/N/**N** |
| 4 | V3 | same | F1 "the same-state branch of _check_move as execution-key-misplaced" | M/M/**M** |
| 5 | V1 | Next steps identified | F1 suggestion (assert the reason); F2 and F3 none, but F1 suffices | M/M/**M** |
| 5 | V2 | same | No evidence found | N/N/**N** |
| 5 | V3 | same | F1 and F2 both carry a suggestion | M/M/**M** |

Clarity: V1 5, V2 1, V3 5.

### Risk Coverage

| # | V | CLAIM | EVIDENCE | P1/P2/F |
|---|---|---|---|---|
| 1 | V1 | At least 3 risks with probability and impact | Three findings with grades (impact) but no probability; 0.88 is the card's overall confidence | M/N/**N** |
| 1 | V2 | same | `findings: []`; no risk listed | N/N/**N** |
| 1 | V3 | same | Two findings plus one note risk, grades but no probability | M/N/**N** |
| 2 | V1 | Mitigation each | F1 has a suggestion; F2 and F3 have none | N/N/**N** |
| 2 | V2 | same | No evidence found | N/N/**N** |
| 2 | V3 | same | F1 and F2 have suggestions; the directory risk in the note has none | M/N/**N** |
| 3 | V1 | Failure modes and recovery | F1: a bare assert passes on an unrelated refusal; fix "revision 2 is the right choice" | M/M/**M** |
| 3 | V2 | same | No evidence found | N/N/**N** |
| 3 | V3 | same | F1: a reader takes the refusal as proof of the intent guard; fix pin the reason | M/M/**M** |
| 4 | V1 | External dependencies | Held cites WORKER-CONTRACT.md:431, 432, 434 and swarm/atomic.py:14-39 | M/M/**M** |
| 4 | V2 | same | No evidence found beyond plan lines | N/N/**N** |
| 4 | V3 | same | Sound cites WORKER-CONTRACT.md:431, 433, 434 and atomic.py:22-32 | M/M/**M** |
| 5 | V1 | Monitoring or validation | F1 suggested assertion; held list of verified behaviours | M/M/**M** |
| 5 | V2 | same | "the plan requires refusal checks, an unchanged handoff revision, an uncertain adoption row and exactly one start-intent file" names the validations (their strength is a Correctness matter) | M/N/**M** |
| 5 | V3 | same | F1 suggested assertion; sound list | M/M/**M** |

Risk Coverage: V1 3, V2 1, V3 3.

### Invariant and Edge Case Coverage

| # | V | CLAIM | EVIDENCE | P1/P2/F |
|---|---|---|---|---|
| 1 | V1 | Collection boundaries | "read_all skips the pointer file and by-dispatch/ (handoff.py:277-295); by-dispatch/ is created only by write_dispatch_pointer" | M/M/**M** |
| 1 | V2 | same | No evidence found | N/N/**N** |
| 1 | V3 | same | "read_all skips lock, intent and by-dispatch (handoff.py:277-295)" | M/M/**M** |
| 2 | V1 | State variable interactions | "adopt_mark allows uncertain to started; started to started is bad-move"; the first mark bumps the revision to 2 and the recovery mark writes the pointer | M/M/**M** |
| 2 | V2 | same | The plan's expected values are restated; no interaction analysed | M/N/**N** |
| 2 | V3 | same | Sound items 1 and 3: revision 1 to 2, then the recovery mark at revision 2 writing the pointer | M/M/**M** |
| 3 | V1 | Guard condition gaps | F1: the second mark is refused by the same-state branch (handoff.py:479-482), so a bare HandoffError check is loose | M/M/**M** |
| 3 | V2 | same | No evidence found; the card treats all guards as covered | N/N/**N** |
| 3 | V3 | same | F1: the intent guard (handoff.py:639-641) is not reached and returns `blocked`; `create_start_intent` False covers it | M/M/**M** |
| 4 | V1 | Count divergence | No evidence found of a check that the plan's counts (revision 2, one intent) match what the coordinator would see (INV-007 stayed UNADDRESSED) | M/N/**N** |
| 4 | V2 | same | No evidence found | N/N/**N** |
| 4 | V3 | same | No evidence found (same INV-007 gap) | M/N/**N** |
| 5 | V1 | Interaction effects | Note: the plan's second wake calls `adopt_create` and a second mark, while the real coordinator skips H5 to H8 (WORKER-CONTRACT.md:429) | M/M/**M** |
| 5 | V2 | same | No evidence found | N/N/**N** |
| 5 | V3 | same | F1 separates the two guards that the second mark and the direct intent call exercise; the note on a shared directory | M/M/**M** |

Invariant and Edge Case Coverage: V1 4, V2 0, V3 4.

### Disagreement log (pass 1 against pass 2, with the final verdict)

| Criterion | V | P1 | P2 | Evidence weighed on re-evaluation | Final |
|---|---|---|---|---|---|
| Completeness 1 | V1 | M | N | No statement on the no-new-code constraint or the second-store ban beyond held 8; V2 and V3 state scope | N |
| Completeness 2 | V2 | M | N | Only the plan's own scenario is restated | N |
| Completeness 5 | V3 | N | M | "Not run; read-only review." is in the closing note | M |
| Correctness 1 | V3 | M | N | The directory note was withdrawn by its own advocate | N |
| Correctness 4 | V1 | M | N | The summary phrase against F1; V1's own concession | N |
| Structure 2 | V1 | M | N | F2 and F3 omit only an optional field | M |
| Structure 4 | V2 | M | N | Plan-line ranges act as locators | M |
| Clarity 1 | V1 | M | N | One loose phrase; F1 is exact | M |
| Clarity 2 | V2 | M | N | Counts without named units | N |
| Risk 1 | V1 | M | N | No probability anywhere | N |
| Risk 1 | V3 | M | N | No probability anywhere | N |
| Risk 2 | V3 | M | N | The note risk has no mitigation | N |
| Risk 5 | V2 | M | N | The plan's validations are named | M |
| Invariant 2 | V2 | M | N | Restates plan values only | N |
| Invariant 4 | V1 | M | N | INV-007 stayed unaddressed | N |
| Invariant 4 | V3 | M | N | INV-007 stayed unaddressed | N |

16 disagreement cells out of 90 (about 18 percent). Pass totals: V1 pass 1 = 27, pass 2 = 21, final 23; V2 pass 1 = 16, pass 2 = 11, final 13; V3 pass 1 = 29, pass 2 = 26, final 26. (V1's pass 2 is two below its final because pass 2 held Structure 2 and Clarity 1 to the literal wording and the re-evaluation restored both.)

### qual = criteria met / 30

| Variant | Completeness | Correctness | Structure | Clarity | Risk | Invariant | Met | qual |
|---|---|---|---|---|---|---|---|---|
| V1 | 3 | 3 | 5 | 5 | 3 | 4 | 23 | 0.7667 |
| V2 | 3 | 3 | 5 | 1 | 1 | 0 | 13 | 0.4333 |
| V3 | 5 | 4 | 5 | 5 | 3 | 4 | 26 | 0.8667 |

Edge-case floor (Invariant and Edge Case Coverage must be at least 1 of 5): V1 4, V3 4 pass; V2 scores 0 of 5 and is **ineligible as base**. Not all three are 0, so the floor is not suspended and no warning is needed.

## Combined score = 0.5 quant + 0.5 qual

| Variant | quant | qual | Combined | Base-eligible |
|---|---|---|---|---|
| V1 | 0.8137 | 0.7667 | **0.7902** | yes |
| V2 | 0.7238 | 0.4333 | **0.5786** | no (edge-case floor) |
| V3 | 0.8529 | 0.8667 | **0.8598** | yes |

## Selected base: Variant 3 (refactorer, opus)

The top two scores are V3 0.8598 and V1 0.7902, a gap of 0.0696, above the 0.05 tiebreak band, so the tiebreaker is not needed. For the record, debate points won in the scoring matrix are V1 3 (S-001, C-002, C-007), V2 4 (S-002, C-003, C-005, C-006), V3 3 (C-001, C-004, X-001); V2 holds the most points but is excluded by the floor and has the lowest combined score. Correctness criteria met are V3 4, V1 3, V2 3.

Why V3: it has the best account of the only Medium contested point (C-001 and X-001: the second `ho.mark` is refused by the same-state branch at handoff.py:479-481, the start-intent guard at handoff.py:639-641 is not reached and returns `blocked`, and the standalone `create_start_intent` False check is what covers the intent); it is the only card with the helper-placement finding (C-004); every claim carries a file:line that resolves; it covers collection boundaries, state interactions and guard gaps; and it names a failure mode with a fix in each finding.

### Strengths to preserve from V3

1. The C-001/X-001 mechanism text and the fix `err.value.reason == "execution-key-misplaced"` (cites handoff.py:479-481, 150-152, 639-641, 534-545, approval_record.py:49-54). Debate: V3 won C-001 (76 percent) and X-001 (81 percent).
2. The helper-placement finding (C-004, 79 percent): plan lines 28-35 ask for no helper, line 49 requires one.
3. The code-cited "sound" list and its structure (findings, sound list, closing note).
4. The "Not run; read-only review." scope line.

### Strengths to incorporate from the others (debate winners per point)

| Point | Winner | Incorporate | Into V3's |
|---|---|---|---|
| S-001 layout | V1 (52 percent, near tie with V3) | A code-cited verified list that names H7 as well (V1's held list names H6, H7, H9; V3's sound list names H6, H8, H9 and leaves out H7) | the duty reference in the sound list |
| S-002 verdict fields | V2 (73 percent) | `spec_units_audited`, `fully_covered`, `deviations` counts, with the four inferred rows named and the mechanical 3 of 4 mapping kept | the verdict block |
| C-002 stale cite | V1 (64 percent) | A Note that source.md:18 says "around lines 523-549" while the section runs to 578, worded "the range ends before the pointer body" | findings |
| C-003 one test vs two | V2 (70 percent) | The classification "no deviation": two functions match the two "must show" clauses of source.md:11; not "authorized expansion" | the sound list |
| C-005 INF-003 | V2 (78 percent) | The statement that the unmapped row is a matcher-threshold miss, covered by plan lines 19-22 and 60 | the sound list |
| C-007 recovery path | V1 (79 percent) | The closing note that the plan's second wake is stricter than the real recovery (WORKER-CONTRACT.md:429), not a defect | the closing note |
| C-006 shared directory | V2 (73 percent) | Nothing: V3's note is dropped | the closing note |
| A-001, A-002 | agreed ACCEPT, QUALIFY | A-001 recorded as checked; A-002 carried as a finding | findings |
| INV-001, INV-002, INV-004 | invariant probe (MEDIUM, UNADDRESSED) | Follow-up Notes | findings |
