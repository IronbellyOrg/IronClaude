# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel, Round 2 sequential) plus Round 2.5 invariant probe; Round 3 not applicable at depth standard
- Convergence achieved: 100% of diff points (15 of 15); status BLOCKED_BY_INVARIANTS (INV-001, HIGH, UNADDRESSED)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (V1 sonnet, V2 haiku, V3 opus; one advocate per card, run as general-purpose agents of the card's model class)
- Operationalization of "agreement" (this run): a diff point is agreed when at least 2 of 3 advocates give the same winner AND, for finding points (C-NNN, X-NNN), at least 2 of 3 give the same disposition and grade. Winner "all-equal" and "none" count as positions. Per-point agreement is recomputed after each round.
- Weighting: points are scored for the final matrix by calibrated per-finding confidence (artifacts/calibration.yaml), not by advocate self-report.

## Round 1: Advocate Statements

### Variant 1 Advocate (sonnet)
**Position**: V1 has the best-supported evidence for the Blocking finding (C-001) and is the only card that names the method gap behind it (C-002). V3 is wider on coverage (C-003, C-004), conceded. The final set should be F1 from all three cards plus V3's two gate findings.

**Steelman of V2**: The minimal, correct reading. The one finding that changes a required check is that Task 1's acceptance bullet requires a false sentence. It names the right counterexample, the right requirement (spec item 5, row INF-008), reconciles its own labels, and keeps live proof out of scope.

**Steelman of V3**: Broadest and best-evidenced. Finds both counterexamples, then finds two real gaps between the plan's gates and CI, gives spot-check evidence of no break today, and has the fullest disclosure of unfinished checks.

**Strengths claimed**:
1. F1 rests on the most direct lines: `retry.md:187` ("the call's `model` is `opus` for every adviser") and `:189` (`launch` is "the Agent `model` value actually passed").
2. F1 carries the troubleshoot-analyst counterexample with four consistent cites (`SKILL.md:39`, `:406`, `:414`; `commands/troubleshoot.md:55`), all hold.
3. F1's fix ("list callers with file and line, say the list may be incomplete") closes the problem.
4. F2 gives the cause of F1: a literal `model: "<alias>"` Grep cannot see computed per-call values; no other card says this.
5. All V1 cites checked hold; F3 and F4 are accurate Notes.

**Weaknesses identified**:
1. V2 gives no fix text and no second counterexample; its `retry.md:100` cite shows only the agent type, not the model override.
2. V3's `retry.md:71` is a pointer ("model choice: Model ladder"), not the rule; the operative lines are `:172`, `:176-179`, `:187`.
3. V3 F2 overstates "about 16 files" in `tests/audit/` (advocate counted about eight test files there; loose, finding still holds because CI runs the full suite).
4. V3's "the live proof could pick one of them" is speculation, no effect on grade.
5. V2 and V3 do not name why the inventory method failed.

**Concessions**: V1 missed the CI gap; V1 F2 is [INFERRED] and the advocate's quick Grep found no further counterexample, so Medium at best; V1 F3/F4 are Notes and V3's F4 is broader; V1 sampled only nine agents, V3 checked all 49.

**Citation checks**: all V1 cites CONFIRMED. V2 `retry.md:100` CONFIRMED but weak (agent type only). V3 `retry.md:71` WRONG-LINE for the override rule (use `:172` or `:187`). All other V3 cites CONFIRMED (`:172`, `:176-179`, `model-aliases.md:180`, `test.yml:47`, `:106`, `.pre-commit-config.yaml:126-134`, `Makefile:48-50`, `test_diagnostic_worker_contract.py:33-43`, `sc-implement-protocol/SKILL.md:97`, `:115`, plan line 110 / `model-aliases.md:17`).

**Shared assumptions**: A-001 ACCEPT. A-002 ACCEPT with qualification (`_frontmatter_value` at `test_model_alias_policy.py:117-126` reads the head split on `"\n---\n"` and matches any key named `model`, even indented; today `^model:` hits exactly 17 files, so greps and helper agree now; latent fragility only). A-003 REJECT (`make lint` skips `ruff format --check`; pytest covers three directories where CI runs everything).

**Point verdicts (R1)**:

| Point | Winner | Finding | Grade | Conf | Evidence |
|---|---|---|---|---|---|
| S-001 | all-equal | N/A | N/A | 90 | All three FAIL on F1 |
| S-002 | V3 | N/A | N/A | 70 | V3 five findings, two verified gate gaps |
| S-003 | V2 | N/A | N/A | 65 | Only card stating category-to-grade reconciliation |
| S-004 | V3 | N/A | N/A | 65 | Most specific unfinished-check list |
| C-001 | V1 | KEEP | Blocking | 92 | retry.md:187/189, SKILL.md:406/414, troubleshoot.md:55 confirmed |
| C-002 | V1 | KEEP | Medium | 60 | Explains missed callers; partly inferred |
| C-003 | V3 | KEEP | Medium | 75 | Task 11 three directories vs CI full pytest; "about 16" loose |
| C-004 | V3 | KEEP | Medium | 85 | test.yml:106 vs Makefile:48-50 |
| C-005 | all-equal | MERGE | Note | 75 | Both Task 9/Task 8 and Task 6/Task 8 gaps real; depends-on ignored (SKILL.md:97, :115) |
| C-006 | all-equal | MERGE | Note | 75 | Line 17 is launcher tiers; lines 3, 50, 150 stay true; pin wording to line 33 |
| X-001 | V1 | MERGE | Note | 80 | Line sets complementary; :71 weak, :100 agent type only |
| X-002 | V2 | N/A | N/A | 55 | Live proof speculative, no grade effect |
| A-001 | all-equal | N/A | N/A | 88 | ACCEPT |
| A-002 | all-equal | N/A | N/A | 75 | ACCEPT (qualified) |
| A-003 | V3 | N/A | N/A | 85 | REJECT |

### Variant 2 Advocate (haiku)
**Position**: V2 proves the Blocking finding with the shortest complete evidence chain: Task 1 requires a false inventory conclusion and the retry protocol contradicts it. Keep it, merge V1/V3's second counterexample, assess their secondary findings separately.

**Steelman of V1**: Strengthens the inventory finding with two affected agents; its request for a broader caller check protects against replacing one unsupported "only" with another; correctly spots the Task 9 dependency mismatch.

**Steelman of V3**: Broadest verification review (omitted dependent tests, separate CI formatting check, evidence that source-order execution defuses the incomplete depends-on labels), cautious disclosure that spot checks found no break.

**Strengths claimed**: (1) F1 joins agent selection (`retry.md:100`), explicit launch-model instruction (`:187`) and the false acceptance bullet (plan line 32); no runtime inference needed for the textual contradiction. (2) Separates the assigned MEDIUM label from the consequence-based Blocking grade; calibrated F1 0.90 equals V1's. (3) Respects the source boundary: live proof is outside the plan.

**Weaknesses identified**: (1) V1's explanation of why the caller was missed is plausible, not established; F2 largely overlaps F1. (2) V3's omitted-tests finding shows reduced coverage, not a demonstrated regression: Medium, not Blocking. (3) V3 mistakes an instruction to read contextual line 17 for a wrong replacement pointer; Task 9 correctly names line 33 as the replacement target. (4) V3's live-proof consequence is conditional.

**Concessions**: V2 misses the second confirmed override, the formatting gap and the dependency/documentation notes; "Drift" is less important than the proven acceptance defect; no tests or external checks ran.

**Citation checks**: all cited lines CONFIRMED, including `retry.md:71` (named adviser, delegates model choice), `:100`, `:172`, `:176-179`, `:187`, `:189`, `SKILL.md:39/:406/:414`, `commands/troubleshoot.md:55`, `model-aliases.md:3/:17/:33/:50/:150/:180`, `test.yml:47/:106`, `.pre-commit-config.yaml:126-134`, `Makefile:48-50`, `test_diagnostic_worker_contract.py:33-43`, `test_severity_floor_unweakened.py:145-151`, `test_dnsp_all_agents_fail_bypass.py:376-394`, plan lines 28, 32, 75, 81, 97, 104, 108, 110, 113, 132, `sc-implement-protocol/SKILL.md:97/:115`.

**Shared assumptions**: A-001 ACCEPT. A-002 QUALIFY (helper is frontmatter-only; whole-file greps are not equivalent in general; no body-level `model:` match in this checkout). A-003 REJECT (silence from V2 is not an assertion of parity).

**Point verdicts (R1)**:

| Point | Winner | Finding | Grade | Conf | Evidence |
|---|---|---|---|---|---|
| S-001 | all-equal | N/A | N/A | 99 | Same Blocking defect |
| S-002 | V2 | N/A | N/A | 90 | One decisive finding avoids conflating volume with severity |
| S-003 | V2 | N/A | N/A | 95 | Explicit consequence-based reconciliation |
| S-004 | V3 | N/A | N/A | 90 | Most specific disclosure |
| C-001 | V2 | KEEP | Blocking | 95 | Agent selection and explicit launch model contradict required exclusivity |
| C-002 | V1 | MERGE | Medium | 60 | Belongs with C-001; search-cause explanation inferred |
| C-003 | V3 | KEEP | Medium | 70 | Dependent tests omitted; no break demonstrated |
| C-004 | V3 | KEEP | Medium | 90 | Lint does not perform CI's formatting check |
| C-005 | V1 | KEEP | Note | 90 | Task 9 names Task 8's test; sequential run prevents failure |
| C-006 | V1 | KEEP | Note | 85 | Narrow wording; V3's pointer error claim does not hold |
| X-001 | V2 | MERGE | Blocking | 95 | All citation sets support one finding |
| X-002 | V2 | DROP | N/A | 95 | Live proof outside plan |
| A-001 | all-equal | N/A | N/A | 95 | False required conclusion meets Blocking rule |
| A-002 | none | N/A | N/A | 90 | Scope support only |
| A-003 | V3 | N/A | N/A | 95 | Local and CI checks differ |

### Variant 3 Advocate (opus)
**Position**: V3 should anchor the merged result: strongest backing for the one Blocking finding (two confirmed counterexamples, docs corroboration, exact fixes for lines 28 and 32) and the only card to find the two gaps between local gates and CI (C-003, C-004).

**Steelman of V1**: Same two counterexamples, plus why they were missed; its fix adds "may be incomplete", safer than V3's fixed list; its C-006 point matters (plan line 113 wording could be read as requiring a change to `model-aliases.md:3`, which stays true).

**Steelman of V2**: Tight, coverage-focused; ties the finding to coverage-matrix row INF-008 (confirmed at `artifacts/coverage-matrix.md:18`); only card to reconcile its MEDIUM label with Blocking; correctly frames live proof as outside the plan.

**Strengths claimed**: (1) `retry.md:172` "Every adviser on the primary ladder is launched on `opus`", the table at `:176-179`, and `model-aliases.md:180` show the adviser `inherit` line is always overridden, not sometimes. (2) C-003/C-004 are V3's alone and every citation holds (`test.yml:47`, `:106`, `Makefile:50`, `test_diagnostic_worker_contract.py:33-43`). (3) C-005 is the fullest "Depends on" finding and justifies Note via `SKILL.md:97`, `:115`. (4) Advocate's Grep finds exactly 17 agent files with `^model:`, one line each, matching V3's 32. (5) V3 discloses unswept callers.

**Weaknesses identified**: (1) V2 misses the troubleshoot-analyst counterexample (explicit at `SKILL.md:414`), has one finding, implicitly accepts A-003; self 0.97 vs calibrated 0.72. (2) V1 raises no CI gap; F2 is [INFERRED] and the advocate's Grep found no per-call model beside any of the other 30 agents. (3) V1's F3 covers only Task 9.

**Concessions**: V3's X-002 consequence is outside the plan (`source.md`: "Live proof is a later step by the agent, outside the plan"); V3 did not cite `retry.md:187` and its `:71` cite is indirect; V3 did not raise C-002 as a finding, V1's "may be incomplete" is the better fix; V1's C-006 ambiguity point outweighs V3's pointer point; the pre-commit ruff-format hook partly mitigates C-004, so it is borderline Medium/Note.

**Citation checks**: all cited lines CONFIRMED; `retry.md:71` CONFIRMED but indirect.

**Shared assumptions**: A-001 ACCEPT. A-002 QUALIFY (holds today; helper reads only frontmatter and strips each key, greps scan the whole file at line start; an indented or body `model:` line could make them disagree; helper-based test is authority). A-003 REJECT.

**Point verdicts (R1)**:

| Point | Winner | Finding | Grade | Conf | Evidence |
|---|---|---|---|---|---|
| S-001 | V3 | N/A | N/A | 60 | V3 also states what holds |
| S-002 | V3 | N/A | N/A | 65 | Five graded findings incl. two CI-gate gaps |
| S-003 | V2 | N/A | N/A | 60 | Only card reconciling label with grade |
| S-004 | V3 | N/A | N/A | 65 | Names unswept callers |
| C-001 | V3 | KEEP | Blocking | 90 | SKILL.md:414, retry.md:172/:187 confirmed; adopt V1's "may be incomplete" |
| C-002 | V1 | MERGE | Medium | 65 | [INFERRED]; fold into C-001 fix |
| C-003 | V3 | KEEP | Medium | 75 | test.yml:47 vs plan:132 |
| C-004 | V3 | KEEP | Medium | 70 | test.yml:106; pre-commit partly mitigates |
| C-005 | V3 | MERGE | Note | 85 | Merge V1 F3 and V3 F4 |
| C-006 | all-equal | MERGE | Note | 80 | Plan:110 pointer wrong; plan:113 wording pin to line 33 |
| X-001 | V1 | MERGE | Blocking | 80 | All three line sets confirmed; :187/:189 most direct |
| X-002 | V2 | N/A | N/A | 70 | source.md says live proof is outside the plan |
| A-001 | all-equal | N/A | N/A | 85 | ACCEPT |
| A-002 | none | N/A | N/A | 70 | QUALIFY |
| A-003 | V3 | N/A | N/A | 85 | REJECT |

### Round 1 agreement tally (orchestrator)

| Point | R1 winners (V1, V2, V3 advocates) | Disposition / grade | Agreed after R1 |
|---|---|---|---|
| S-001 | all-equal, all-equal, V3 | N/A | yes (2/3 all-equal) |
| S-002 | V3, V2, V3 | N/A | yes (2/3 V3) |
| S-003 | V2, V2, V2 | N/A | yes (3/3) |
| S-004 | V3, V3, V3 | N/A | yes (3/3) |
| C-001 | V1, V2, V3 | KEEP / Blocking x3 | NO (winner split 1-1-1; disposition unanimous) |
| C-002 | V1, V1, V1 | KEEP, MERGE, MERGE; Medium x3 | yes (winner 3/3; disposition 2/3 MERGE) |
| C-003 | V3, V3, V3 | KEEP / Medium x3 | yes |
| C-004 | V3, V3, V3 | KEEP / Medium x3 (V3 concedes borderline Note) | yes |
| C-005 | all-equal, V1, V3 | MERGE, KEEP, MERGE; Note x3 | NO (winner split 1-1-1) |
| C-006 | all-equal, V1, all-equal | MERGE, KEEP, MERGE; Note x3 | yes (2/3 all-equal) |
| X-001 | V1, V2, V1 | MERGE x3 (into C-001) | yes (2/3 V1) |
| X-002 | V2, V2, V2 | N/A / DROP | yes |
| A-001 | all-equal x3 | ACCEPT x3 | yes |
| A-002 | all-equal, none, none | ACCEPT-qualified, QUALIFY, QUALIFY | yes (2/3 QUALIFY) |
| A-003 | V3, V3, V3 | REJECT x3 | yes |

Round 1 convergence: 13 of 15 = 86.7%. Open items carried into Round 2: C-001 winner; C-005 winner; C-002 keep-vs-merge; C-004 Medium-vs-Note borderline; C-006 sub-claim (is the "line 17" pointer wrong? V3 yes, V2 no); X-001 whether `retry.md:71` supports the override claim (V1 WRONG-LINE, V2/V3 "indirect"); A-002 qualification wording; V3's "about 16 files" count.
Taxonomy coverage after Round 1: L1 points debated: S-001..S-004, C-004, C-006; L2: C-001, C-002, C-003, C-005, S-002, X-001, X-002, A-001; L3: A-002, A-003 (both answered by all three advocates). Gate satisfied, no forced round.

## Round 2: Rebuttals (sequential: V1, then V2, then V3; same advocate agents resumed with their Round 1 context)

### Variant 1 Rebuttal (sonnet)
- **To "F2 overlaps F1 and the cause is only inferred" (V2) and "F2 is [INFERRED], no further counterexample" (V3)**: conceded most of it. The advocate re-swept `subagent_type` dispatches of the 32 agent names in `src/superclaude/**/*.md`; the only hits are `rf-team-lead.md:61`, `:68`, `:75` dispatching `rf-task-*` agents, and `rf-team-lead.md` has no `model` text, so no third override. F2 shows no defect beyond F1, but supplies the method clause for F1's fix.
- **To "F3 covers only Task 9" (V3)**: true, but V3's F4 misses the Task 9 to Task 8 link (plan line 108 depends on Task 6 while line 113 names Task 8's test); the merged Note needs both.
- **Updated view**: V2 is the minimal correct finding but misses troubleshoot-analyst; V3 is the broadest; V3's "about 16 files" is loose; V3's C-006 pointer claim is valid and V2's rebuttal of it is wrong.
- **New evidence**: plan line 110 says to read "line 17" first; `model-aliases.md:17` is the launcher tier-access paragraph; the relevant paragraph is lines 31-35 with line 33 the sentence to replace. `model-aliases.md:3` says "still owns the agent-file migration", so plan line 113's check ("no longer says issue 916 'owns migration'") can be read literally against line 3.
- **Open items**: (a) V1 and V3 co-equal on C-001; merged F1 lists `implement-retry-adviser`, `troubleshoot-analyst`, `merge-executor`; adviser cites `retry.md:172`, `:176-179`, `:187`, `:189`, `model-aliases.md:180`; analyst cites `SKILL.md:39`, `:406`, `:414`, `commands/troubleshoot.md:55`; fix edits plan lines 28 and 32 and adds a per-agent-name sweep clause, "list may be incomplete" and keeps the environment-variable risk. (b) C-002 folds into F1's fix; "list may be incomplete" alone is not enough because it lets an executor repeat the pattern Grep that missed two callers. (c) C-004 Medium. (d) C-005 one Note: Task 6 (lines 75, 81), Task 8 (line 97), Task 9 (lines 108 vs 113); no effect in file order (`SKILL.md:97`, `:115`). (e) V3's line-17 claim valid, harmless, Note, merged with the plan line 113 wording point. (f) `retry.md:71` indirect only.

| Point | Winner | Finding | Grade | Conf |
|---|---|---|---|---|
| S-001 | all-equal | N/A | N/A | 90 |
| S-002 | V3 | N/A | N/A | 72 |
| S-003 | V2 | N/A | N/A | 70 |
| S-004 | V3 | N/A | N/A | 75 |
| C-001 | all-equal | KEEP | Blocking | 93 |
| C-002 | V1 | MERGE | Medium | 65 |
| C-003 | V3 | KEEP | Medium | 75 |
| C-004 | V3 | KEEP | Medium | 78 |
| C-005 | V3 | MERGE | Note | 80 |
| C-006 | all-equal | MERGE | Note | 80 |
| X-001 | V1 | MERGE | Note | 82 |
| X-002 | V2 | DROP | N/A | 75 |
| A-001 | all-equal | N/A | N/A | 88 |
| A-002 | none | N/A | N/A | 75 |
| A-003 | V3 | N/A | N/A | 88 |

### Variant 2 Rebuttal (haiku)
- **To "one counterexample only; no fix text; missed troubleshoot-analyst; calibrated 0.72 vs self 0.97"**: one counterexample disproves "only"; conceded breadth and missing fix text, not correctness. `retry.md:100` establishes agent identity and `:187` its model argument, the pair is sufficient. Asks that per-finding calibration (V2 F1 = 0.90) be used, not aggregate 0.72 or self-report 0.97. V2's silence on CI gates does not assert local/CI parity.
- **Updated view**: V1 best anchors F1's merged wording; V3 contributes genuine Medium verification gaps and the fuller dependency Note.
- **New evidence**: plan line 110 says replace line 33, then "Read the surrounding paragraph and line 17 first"; `model-aliases.md:17` describes launcher access, `:33` holds the exact quoted replacement sentence. This is contextual reading, not a mistaken replacement coordinate.
- **Open items**: (a) V1 wins completeness and direct evidence; merged F1 amends plan lines 28 and 32, inventories `merge-executor`, `implement-retry-adviser`, `troubleshoot-analyst` with verified callers, distinguishes documented dispatch from observed runtime, avoids claiming exhaustiveness without a per-agent sweep. (b) Fold C-002. (c) C-004 Medium: an automatic commit formatter mitigates but does not equal the plan's local gate. (d) Merge Task 6/8/9 dependency omissions into one Note. (e) Keep V1's acceptance-scope ambiguity as a Note; drop V3's pointer-error subclaim. (f) `retry.md:71` is confirmed indirect context, not wrong-line; `:187/:189` direct.

| Point | Winner | Finding | Grade | Conf |
|---|---|---|---|---|
| S-001 | all-equal | N/A | N/A | 99 |
| S-002 | V3 | N/A | N/A | 85 |
| S-003 | V2 | N/A | N/A | 95 |
| S-004 | V3 | N/A | N/A | 90 |
| C-001 | V1 | KEEP | Blocking | 95 |
| C-002 | V1 | MERGE | Medium | 65 |
| C-003 | V3 | KEEP | Medium | 70 |
| C-004 | V3 | KEEP | Medium | 90 |
| C-005 | V3 | MERGE | Note | 90 |
| C-006 | V1 | KEEP | Note | 90 |
| X-001 | V1 | MERGE | Blocking | 95 |
| X-002 | V2 | DROP | N/A | 95 |
| A-001 | all-equal | N/A | N/A | 95 |
| A-002 | none | N/A | N/A | 90 |
| A-003 | V3 | N/A | N/A | 95 |

### Variant 3 Rebuttal (opus)
- **To the criticisms**: `retry.md:71` points to the ladder, it is not the rule, and not WRONG-LINE (rule is at `:172`, `:176-179`, `:187`; V3 cited `:172` and `:176-179`). The "about 16" count holds: 17 `test_*.py` files in `tests/audit` name one of the 32 agent paths or the agents directory; `test_agent_regression.py:16-21` opens agent files by name; some only mention a path in a docstring (`test_evidence_bound_tb_add_8.py:11`, `test_hidden_input_guard.py:12`), so "read" is looser than "mention"; V1's "about eight" is too low. Live-proof consequence conceded and dropped. No separate C-002 finding: conceded. C-006 pointer: partly conceded, line 33 is correctly named as the sentence to replace, but the "read line 17 first" pointer points at text unrelated to the edit.
- **C-004**: withdraws its Round 1 "borderline Note". Advocate reports (not a card citation, not checked by the orchestrator) that the shared git hooks folder `/home/coder/workspaces/IronClaude/.git/hooks` holds only `pre-push` and `pre-push.launch-level`, `core.hooksPath` is unset, the Makefile has no pre-commit target, and pre-push never runs ruff, so the ruff-format hook at `.pre-commit-config.yaml:130-134` is not enforced locally and `test.yml:106` is the only formatting check. Stays Medium.
- **Updated view**: V1 wins C-001 (most direct citations, safest fix wording, cause of the miss). V2 is right on X-002 and on the replacement target in C-006 but found one finding and misses troubleshoot-analyst.
- **Open items**: (a) V1 wins; merged F1 as V1 describes, Blocking. (b) C-002 MERGE. (c) Medium. (d) one Note covering Task 6 (lines 75, 81), Task 8 (line 97), Task 9 (line 108 against 110 and 113). (e) Line-17 pointer is wrong in what it points at (line 17 does not bear on the edit; useful context would be lines 3, 50, 150), no effect on the replaced line; merge with V1's plan line 113 ambiguity as one Note. (f) Keep Medium for C-003: `test_diagnostic_worker_contract.py:33-43` parses troubleshoot-analyst, plan line 132 runs three directories while CI runs the full suite (`test.yml:47`).

| Point | Winner | Finding | Grade | Conf |
|---|---|---|---|---|
| S-001 | all-equal | N/A | N/A | 80 |
| S-002 | V3 | N/A | N/A | 70 |
| S-003 | V2 | N/A | N/A | 70 |
| S-004 | V3 | N/A | N/A | 75 |
| C-001 | V1 | KEEP | Blocking | 90 |
| C-002 | V1 | MERGE | Medium | 75 |
| C-003 | V3 | KEEP | Medium | 75 |
| C-004 | V3 | KEEP | Medium | 85 |
| C-005 | all-equal | MERGE | Note | 80 |
| C-006 | V1 | MERGE | Note | 75 |
| X-001 | V1 | MERGE | Blocking | 85 |
| X-002 | V2 | DROP | N/A | 90 |
| A-001 | all-equal | N/A | N/A | 90 |
| A-002 | none | N/A | N/A | 75 |
| A-003 | V3 | N/A | N/A | 90 |

### Round 2 agreement tally (orchestrator)

| Point | R2 winners (V1, V2, V3 advocates) | Disposition / grade | Agreed after R2 |
|---|---|---|---|
| S-001 | all-equal x3 | N/A | yes (3/3) |
| S-002 | V3 x3 | N/A | yes (3/3) |
| S-003 | V2 x3 | N/A | yes (3/3) |
| S-004 | V3 x3 | N/A | yes (3/3) |
| C-001 | all-equal, V1, V1 | KEEP / Blocking x3 | yes (2/3 V1; disposition 3/3) |
| C-002 | V1 x3 | MERGE x3 (Medium), folded into C-001 fix | yes |
| C-003 | V3 x3 | KEEP / Medium x3 | yes |
| C-004 | V3 x3 | KEEP / Medium x3 | yes |
| C-005 | V3, V3, all-equal | MERGE / Note x3 | yes (2/3 V3) |
| C-006 | all-equal, V1, V1 | MERGE, KEEP, MERGE; Note x3 | yes (2/3 V1; pointer sub-claim 2 of 3 accept, V2 disputes) |
| X-001 | V1 x3 | MERGE x3 into C-001 | yes |
| X-002 | V2 x3 | DROP x3 | yes |
| A-001 | all-equal x3 | ACCEPT x3 | yes |
| A-002 | none x3 | QUALIFY x3 | yes |
| A-003 | V3 x3 | REJECT x3 | yes |

Round 2 convergence: 15 of 15 = 100%. Threshold 80%: met. Round 3 is not applicable at depth standard.

## Round 2.5: Invariant Probe

Run by one independent fault-finder agent (opus class); full table in `invariant-probe.md`. Result: 10 findings, 6 UNADDRESSED (1 HIGH: INV-001; 3 MEDIUM: INV-002, INV-006, INV-008; 2 LOW), 4 ADDRESSED. None was raised by a card.

Gate: `count(HIGH + UNADDRESSED) = 1`, so the invariant-probe gate BLOCKS convergence regardless of the 100% diff-point agreement. Status: BLOCKED_BY_INVARIANTS. Depth standard allows no Round 3 and no user is present to accept the risk, so INV-001 is carried as an unaddressed invariant (return contract `unaddressed_invariants`, status `partial`). INV-002, INV-006 and INV-008 are MEDIUM warnings and do not block.

## Scoring Matrix

Confidence = 0.5 x mean of the three Round 2 advocate confidences + 0.5 x highest calibrated per-finding confidence of the cards that raised the point (calibration.yaml). Points no card raised (S-, A-, X-002) use the advocate mean only. Weighted by calibrated confidence, not by self-reported confidence (V2 self 0.97 vs calibrated 0.72 overall, 0.90 on F1).

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | none (all-equal) | 90% | All three return FAIL on the same F1; wording differs only |
| S-002 | V3 | 76% | Five graded findings including two verified CI-gate gaps; V2 has one |
| S-003 | V2 | 78% | Only card that reconciles its category and label with the consequence-based grade; form only |
| S-004 | V3 | 80% | Most specific list of unfinished checks |
| C-001 | V1 (V3 co-contributes) | 91% | Both counterexamples confirmed by all advocates (`retry.md:172,176-179,187,189`; `SKILL.md:39,406,414`; `commands/troubleshoot.md:55`; `model-aliases.md:180`); V1 has the most direct lines and the safest fix wording; V3 has the fix naming plan lines 28 and 32; V2 has one counterexample. Calibrated F1: V1 0.90, V2 0.90, V3 0.85 |
| C-002 | V1 | 64% | Folded into the C-001 fix as a per-agent-name sweep clause; advocate re-sweep found no third override; calibrated 0.60 |
| C-003 | V3 | 72% | Plan line 132 runs three directories, CI runs the full suite (`test.yml:47`); no break shown; "about 16" count approximate |
| C-004 | V3 | 85% | `test.yml:106` runs `ruff format --check`; `Makefile:48-50` lint is `ruff check` only |
| C-005 | V3 | 87% | One Note: Task 6, Task 8 and Task 9 "Depends on" gaps; harmless in file order (`SKILL.md:97`, `:115`) |
| C-006 | V1 | 86% | One Note: acceptance wording at plan line 113 vs lines 3, 50, 150 (V1) plus the line-17 pointer at plan line 110 (V3; V2 advocate disputes) |
| X-001 | V1 | 89% | Line sets complement each other; `retry.md:71` is indirect context, `:100` shows agent type only; `:172`, `:176-179`, `:187`, `:189` are direct |
| X-002 | V2 | 87% | Live proof is outside the plan (`source.md`); V3's consequence sentence dropped |
| A-001 | none (ACCEPT) | 91% | A false required sentence in an acceptance bullet changes a required acceptance check |
| A-002 | none (QUALIFY) | 80% | Helper reads only frontmatter, greps scan whole files; agree today (17 hits); probe INV-005 confirms |
| A-003 | V3 (REJECT) | 91% | CI runs the full suite and `ruff format --check`; the plan's local gates do not |

Points won (decided points only, 12): V3 = 6 (S-002, S-004, C-003, C-004, C-005, A-003); V1 = 4 (C-001, C-002, C-006, X-001); V2 = 2 (S-003, X-002). Undecided (no winner): S-001, A-001, A-002.

## Convergence Assessment
- Points resolved: 15 of 15
- Alignment: 100% (diff-point agreement)
- Threshold: 80%
- Taxonomy coverage: L1 5 points, L2 8, L3 2, all covered, no forced round
- Invariant gate: BLOCKED (INV-001 HIGH UNADDRESSED)
- Status: BLOCKED_BY_INVARIANTS (agreement >= threshold and taxonomy covered, but a HIGH UNADDRESSED invariant exists)
- Unresolved diff points: none
- Unresolved invariants: INV-001
