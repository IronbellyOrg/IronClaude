# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 (Round 1 parallel statements, Round 2 sequential rebuttals) plus Round 2.5 (invariant probe, `invariant-probe.md`); Round 3 skipped (depth standard)
- Convergence achieved: 80.95% (17 of 21 diff points: structural 4 + content 8 + contradictions 3 + shared assumptions 6; unique contributions are not debate points)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (Variant 1 advocate: haiku class; Variant 2 advocate: opus class). Advocates ran as the read-only `reflect-reviewer` agent type. The orchestrator and judge is the sonnet class.
- Omissions: none; both advocates answered A-001 to A-006 in Round 1.
- Note on how the figure is counted: a point counts as agreed when both advocates settle on which variant's position is stronger, not on the grade. Counted by final grade the figure is 15 of 21 = 71.4% (invariant INV-014). The protocol's own definition (agreement on the superior approach) is used for the status.

## Round 1: Advocate Statements

Full statements follow, as returned by the agents (formatting normalized). Round 1 ran in parallel.

### Variant 1 Advocate (haiku class, reviewer 1 card)

Citation key used by this advocate: P = the plan, S = source.md (the spec), Stages = `src/superclaude/cli/issue_pipeline/stage_steps.py`, Adoption = `src/superclaude/cli/issue_pipeline/approval_record.py`, Boundaries = `tests/issue_watch/test_module_boundaries.py`, Sweep = `src/superclaude/commands/sweep.md`, Executor = `src/superclaude/skills/sc-implement-protocol/SKILL.md`.

#### Position summary

Variant 1's three principal findings survive independent reading: unsupported stages can become candidates, the specified command-level read-only test is missing, and Task 8's blanket sweep-reference check conflicts with its no-change requirement. Variant 2 adds useful coverage, but its dependency findings contradict the actual executor's sequential-order rule, and several other findings confuse missing tests with missing required behavior.

#### Steelman

Variant 2's strongest argument is that a plan must translate explicit verification requirements into acceptance checks, rather than merely describe the intended implementation. That is correct for the command-level read-only test: S:131 expressly requires running the command with file-write functions guarded, whereas P:76 runs only `build` and guards process, socket, rename and removal operations.

Variant 2 also correctly identifies the false import-scan coverage statement and the duplicate-header ambiguity. The boundary test targets only the watcher package (Boundaries:33-34), and the existing next-steps checker rejects duplicate declarations rather than choosing one (Stages:109-114). Its broader coverage pass is valuable, even where its proposed grades or classifications need narrowing.

#### Strengths claimed

1. Variant 1 identifies a concrete candidate-selection error, not merely a testing preference. P:60 sends "any other stage" besides `implement` to the adoption reader after accepting raw next-steps declarations. The declaration patterns accept unrestricted text (Stages:68-69), while adoption paths apply only a syntactic stage check (Adoption:126-129); a missing row becomes `no-row` (Adoption:301-306). Thus `Stage: bogus` with `Level: none`, no usable prompt and no adoption row follows the planned path into `unadopted`. S:97 permits only `research`, `spec`, `plan` and `debug`. Correcting this changes the command's required output.
2. Variant 1's "Blocking (Missing)" classification best describes the read-only-test omission. The missing deliverable is a particular test required by S:131, not proof that the future command writes anything. Neither the helper-level snapshot test at P:76 nor the CLI cases at P:90 supplies that command-level guarded invocation. A snapshot of three directories does not substitute for guarding writes from the command's configuration and argument-handling path.
3. Variant 1 correctly treats Task 8 as a broken acceptance check. P:114 restricts all remaining sweep mentions to three categories, but Sweep:27-30 contains legitimate usage examples outside those categories. P:115 simultaneously forbids changing the sweep command. Narrowing the acceptance condition changes a named check; this is Blocking (Decision), not merely wording polish.
4. Variant 1 is right not to assert a runtime Regression from an unimplemented plan. Its findings concern what following the plan would produce or fail to verify. The available evidence establishes plan defects, not an observed write, crash or unauthorized worker start.

#### Weaknesses identified in the other variant

1. The dependency findings assume an execution order the actual executor forbids. Variant 2's D5 and D10 assume Tasks 8 or 9 can run before Task 7 based on their dependency declarations. Executor:115 says unmarked tasks execute sequentially in source order; P:96-128 contains no independent-task marking. Therefore Task 7 precedes Task 8, and both precede Task 9. Under this executor, these are not defects.
2. D2 overlooks the plan's broader sentence-removal requirement. P:100 explicitly requires "authorizes nothing", and P:104 requires removing each new sentence to make its test fail. Consequently, "there is no contract pin" is not established. However, D2's separate observation about the command printing no `approved` word remains valid: S:129,135 requires that safety property to be tested, and P:90 does not explicitly verify it.
3. D3 overstates the schema-testing gap as a missing implementation requirement. P:72 requires the whole output object of specification section 4.1 and explicitly names the schema identifier and counts object. P:60 names the disputed claim fields; P:72 also requires sorting. Those requirements have not disappeared. Additional exact-output tests would strengthen coverage, but S:151-158 does not require a golden-output test of every field. Grade the remaining test-strength concern Medium, not blocking.
4. D8 and D12 do not establish failures in the plan. D8 invents a future test name that might contain the old private name; P:34 specifies no such name. D12 asks for another CLI case even though P:75 already requires the oversized-worktree case at the discovery layer. Neither demonstrates missing required behavior or a required test.
5. D7 needs a more precise explanation of what the existing scan proves. Its scope criticism is correct, but this is not already a forbidden-process-import scan: Boundaries:197-199 generally allows standard-library imports, with a special restriction for `fcntl`. Merely extending its directory scope would not establish the proposed no-`subprocess` or no-`socket` guarantee.

#### Concessions

- Variant 1 missed the explicit no-`approved` safety-property test. I retain that part of Variant 2's D2 as Blocking (Missing), independently of the disputed contract-pin claim.
- Variant 1 missed the false import-scan coverage statement. Variant 2 is stronger on that factual point.
- Variant 1 should have explained the duplicate-header ambiguity more clearly. "Choose a line the same way" is misleading because the checker rejects duplicates (P:48; Stages:109-114). However, the specification does not define the new helper's duplicate policy, and no implementation was supplied. A particular stale-cache acceptance path remains hypothetical, not a demonstrated Regression.
- Variant 2's Task 4 "found sound" passage is narrower than the diff analysis suggests. Correctly describing the adoption reader does not itself assert that raw stage validation is sound. Variant 1 supplies missing analysis; it does not refute every statement in that passage.
- Neither card's calibration note justifies downgrading an expressly missing verification deliverable or an impossible named acceptance check merely because its repair is small.

#### Shared assumptions

- A-001 ACCEPT: The plan's acceptance blocks are binding inputs to per-task review; Executor:99-107 explicitly selects them. This does not mean every incidental phrase is an executable automated assertion.
- A-002 ACCEPT: S:129-131 expressly says the safety properties are tested and specifies the command-level read-only test; this is a requirement, not an illustrative suggestion.
- A-003 QUALIFY: Static reading establishes these textual contradictions and omissions. It does not establish runtime safety, test success, synchronization success or an actual crash.
- A-004 QUALIFY: The supplied specification drives the requested behavior, but it is not the only relevant authority. The actual executor determines task ordering, and the specification explicitly retains existing coordinator gates (S:97; Executor:115).
- A-005 QUALIFY: A missing expressly required test or an impossible named check can block. A merely stronger optional test does not automatically block; this distinction separates C-001 from most of D3.
- A-006 QUALIFY: I verified current on-disk text with Read. That does not prove an immutable HEAD snapshot or exclude concurrent changes; the supplied status also identifies the plan package as untracked.

#### Per-point positions

| Point | Stronger variant | Grade for the underlying defect | One-line evidence |
|---|---|---|---|
| C-001 | Variant 1 on classification; both on substance | Blocking (Missing) | S:131 requires a guarded command invocation; P:76 substitutes a helper invocation and lacks write guards. |
| C-002 | Tie | Blocking (Decision) | P:114-115 cannot both hold while legitimate sweep usage remains at Sweep:27-30. |
| C-003 | Variant 2 on identifying ambiguity; Variant 1 on not asserting a proven deviation | Note for the misleading instruction; no demonstrated runtime defect | P:48 says "choose"; Stages:109-114 rejects duplicates. No duplicate policy is defined at S:59. |
| C-004 | Variant 1 | Blocking (Decision) | P:60 permits raw non-`implement` stages into adoption lookup, contrary to the candidate whitelist at S:97. |
| C-005 | Variant 2, partially | Blocking (Missing) for the no-`approved` test; Medium for additional schema tests; contract-pin omission not established | S:129,135 versus P:90 establishes the missing safety test; P:60,72,100,104 already carries fields and sentence pins. |
| C-006 | Neither | Not a defect under the named executor | Executor:115 requires sequential source order for these unmarked tasks. |
| C-007 | Variant 2 | Medium (false coverage assurance, not proof of a forbidden import) | P:22 claims new-module coverage; Boundaries:33-34 targets only the watcher package. |
| C-008 | Neither overall; Variant 2 identifies a useful sorting question | D8/D12: not defects; D9: Note on unspecified ordering | P:23,72 leaves ordering of issue-less report rows unclear, but does not require a crashing sort implementation; P:75 already tests the oversized case. |
| X-001 | Variant 1 | Blocking (Missing) | The absent item is the explicit verification deliverable at S:131, not an observed safety violation. |
| X-002 | Variant 1 on candidate correctness | Blocking (Decision) | Correct adoption-reader mechanics do not validate the fallback's vocabulary: P:60; S:97; Adoption:126-129. |
| X-003 | Variant 1 on classification; Variant 2 on clarity | Note, not an established spec-relative behavior defect | S:59 leaves duplicate handling open; Stages:109-114 disproves only the claimed line-selection analogy. |

#### Advocate's own deviations table and notes

Five deviations asserted: (1) P:60 stage candidate, Blocking (Decision); (2) P:76 command-level read-only test, Blocking (Missing); (3) P:114 Task 8 blanket check, Blocking (Decision); (4) P:90 no test of the no-`approved` property, Blocking (Missing); (5) P:22 false import-scan coverage claim, Medium. The advocate's closing note: retain Variant 1's three blockers and add only the verified no-`approved` omission; Variant 2's dependency findings should not drive a repair because the executor supplies the order. No commands were run and no files were changed.

### Variant 2 Advocate (opus class, reviewer 2 card)

#### Position summary

Variant 2 (the qa card) is the stronger audit overall. I checked its four blocking findings and found each one real: D1 (the read-only test patches no file-write function), D2 (two safety statements have no test pinning them), D3 (the output schema is not pinned by any check) and D4 (the Task 8 check cannot pass). It also finds five Medium defects that Variant 1 never raises, and its coverage verdict maps each of the ten unmapped spec rows to plan lines. Its one real miss is Variant 1's R1: Task 4 can list an unsupported stage as an `unadopted` candidate. Variant 2 called Task 4 sound without testing that path, and I concede that point in full.

#### Steelman (of the other variant)

Variant 1 makes three findings, and all three hold up.

- R1 is correct, and Variant 2 missed it. Plan line 60 sends "any other stage" except `implement` to `adopt_show`. Spec line 97 allows only `research`, `spec`, `plan` and `debug` as unadopted candidates. `approval_record.py:39` accepts any stage matching `[a-z][a-z0-9-]{0,31}`, and `adopt_show` (`:301-307`) turns a missing row into `no-row`. So a `next-steps.md` with `Stage: bogus` and `Level: none` becomes an `unadopted` row, which the spec forbids. Its second half also holds: `_adoption_path` raises `ApprovalError('bad-stage')` (`approval_record.py:128`), and plan line 60 says what to do only for `no-row` and `row-invalid`. Plan line 48 (`declared`) also checks neither value against `stage_steps.STAGES` or `LEVELS` (`stage_steps.py:14-15`); a `Level: bogus` value falls between "none" and "governed" with no rule.
- R3 is correct: 74 `/sc:sweep` mentions across 20 files under `src/` and `docs/`, including `sweep.md:27-30`, make the second clause of plan line 114 impossible to satisfy.
- R2 is correct about the gap; its grade class, Blocking (Missing), arguably fits better than Variant 2's Decision, because spec line 131 names a test that the plan leaves out in substance.
- Its findings bundle the consequence, the evidence and the fix tightly, and it says plainly that it does not claim the unbuilt command writes anything.

Critique: its coverage is thin (3 findings, no coverage verdict, no check of the dependency declarations, the schema pins, the safety-property pins or the scan-scope claim in Constraints). Its stated confidence of 0.92 is well above the calibrator's 0.72.

#### Strengths claimed

1. D1 leads with the firmest part of spec line 131: it requires a test with "file-write functions patched to fail". Plan line 76 patches only `subprocess.run`, `subprocess.Popen`, `socket.socket`, `os.rename`, `os.replace`, `os.remove` and `os.unlink`; none of those writes a file. D1 also names the second gap: the snapshot is not said to be recursive, yet spec lines 47-48 show the files sit under `<W>/*/.dev/issues/N/`. Spec line 155 places "the read-only test of section 7 item 1" in `test_discover.py`, which weakens the "runs the command" half that R2 leans on but leaves the write-function half untouched.
2. D4 matches R3 and gives concrete counterexamples (`docs/designs/orchestrator-mode.md:1` and `:13`); its fix is a check someone can run: look only for sentences that put `result.md` or `stage.md` next to `/sc:sweep`.
3. D5 is a real ordering problem: Task 8 declares a dependency on Task 6 only (plan line 109), its check searches `src/` (plan line 114), and the offending sentences are in `WORKER-CONTRACT.md:445` and `:454`, which only Task 7 edits.
4. D7 catches a false claim in the Constraints: plan line 22 says the import-boundary scan covers "the new module", but the scan covers only `issue_watch` (`test_module_boundaries.py:33-34`, `:315`, `:323`). So "imports no `subprocess`, `socket`" (plan line 63) has nothing that checks it mechanically.
5. D6 is a plan instruction that cannot be carried out: plan line 48 says "choose a line the same way `check_next_steps` does", but `check_next_steps` never chooses a line; it refuses unless there is exactly one (`stage_steps.py:109-114`). Variant 1 cites the same lines but files the point under "could not verify".
6. D2 and D3 cover gaps Variant 1 never looks at. Spec line 129 says each safety property is "pinned by a test"; spec line 135 says the wake text states that the listing authorizes nothing and that the verb prints no `approved` word. The pins in plan line 104 cover only the `pending-list` name, its options and the step position; in the spec's wording (spec line 142) "authorizes nothing" shares a sentence with "names issues", so the plan's rule "removing each new sentence makes its pin fail" does not protect that clause. For D3, plan lines 75 and 90 check only that the arrays exist; nothing checks `sc-pending-list/v1`, the keys inside `counts` (spec line 93) or the sort order (spec line 117).
7. D8 and D9 are real, if small. D8: a natural test name such as `test_read_prompts_...` contains the substring `_read_prompts`, so the grep check at plan line 33 would trip on correct work. D9: plan line 23 gives `worktree-too-large` rows no `issue`, while plan line 72 sorts every list by issue, kind and path; a Python sort over mixed `None` and `int` keys raises `TypeError`.
8. The coverage verdict and U-009 are checked against the code: the launch-level guard pattern at `launch-level-guard.sh:577` does not match `pending-list`, so spec line 51 needs no action.

#### Weaknesses identified in the other variant

1. Missed findings: Variant 1 raises nothing for D2, D3, D5, D7, D8 or D9, and each is confirmed above.
2. No coverage mapping: it gives no per-row verdict on the unmapped spec rows.
3. R2 rests partly on the weaker reading of the spec ("runs the command" means the CLI); spec line 155 places the test in `test_discover.py`. The write-patch gap is still real.
4. D6 is misfiled: Variant 1 calls the duplicate-line point "not counted" and "could not verify", although `stage_steps.py:109-114`, which it cites itself, settles it.
5. The label column is misused: every row says MEDIUM while every grade is Blocking (form defect only, Note).
6. Its confidence is too high: self-confidence 0.92; the calibrator gives 0.72 and puts R3 at 0.30.

#### Concessions

- R1 is a real Blocking defect that my variant missed. Variant 2 checked only that `adopt_show` and `_read_row` behave as the plan says (`approval_record.py:206-222`, `:301-307`); it never asked whether the stage passed in is allowed, and it listed Task 4 as sound.
- D1's grade class: Blocking (Missing) fits D1 about as well as, or better than, Blocking (Decision). D1's suggested fix ("run the verb through `CliRunner`") goes beyond the spec, given spec line 155.
- D3 is the most debatable of my blocking findings: the schema is written out in the task text (plan lines 60 and 72), so an implementer is likely to produce it; the defect is that no check catches a wrong output. It stays Blocking under the reviewer rule, but the calibrator's downgrade is defensible.
- D5 depends on how tasks are run: running them in number order puts Task 7 before Task 8, so the check would pass.
- The label column is mostly blank (form defect).

#### Shared assumptions

- A-001: QUALIFY. Holds for D4/R3: a check that fails as written is Blocking under the broken-plan-check rule, however the executor applies it. It does not matter for C-001 and C-005, which are weak checks a wrong implementation passes; that is a defect whether the checks are read literally or by intent.
- A-002: QUALIFY. "File-write functions patched to fail" (spec line 131) is binding and stated explicitly. "Runs the command" is ambiguous, because spec line 155 places the test in `test_discover.py`. The pin requirement in spec line 129 is binding, even though the spec's own section 9 table leaves out the `approved` pin.
- A-003: ACCEPT. This is an audit of the plan before anything runs, so reading the files is the only possible method, and both cards say so.
- A-004: QUALIFY. `source.md` is the plan's declared source (plan line 3). The fourth correction, at `issue-closeout-coordinator-route.md:34`, shows the plan rightly follows the spec's intent beyond the literal "three places" (spec line 11): an authorized expansion, not a deviation.
- A-005: QUALIFY. A check that cannot pass is Blocking (Decision). A weaker check is Blocking only when a behaviour the spec states could be missing or wrong while the check passes (C-001, C-005). It is not Blocking for hygiene points such as D8 or D12.
- A-006: ACCEPT. I re-read the plan and the cited code; plan lines 22, 33, 48, 60, 72, 76, 104, 109 and 114 match, as do `stage_steps.py:109-114`, `approval_record.py:39,128,301-307`, `test_module_boundaries.py:33-34`, `launch-level-guard.sh:577` and `cycle.py:1993-2008`.

#### Per-point positions

| Point | Stronger variant | My grade for the defect | Evidence |
|---|---|---|---|
| C-001 | Variant 2 (on the substance of the fix) | Blocking (Missing) | Plan line 76 patches no write function; spec line 131 requires write functions patched. Spec line 155 weakens the "command" half for both cards. |
| C-002 | Neither (tie) | Blocking (Decision) | Plan line 114's second clause cannot pass: 74 `/sc:sweep` mentions in 20 files, e.g. `orchestrator-mode.md:1,13` and `sweep.md:27-30`. |
| C-003 | Variant 2 | Medium | Plan line 48's "choose a line" has no matching behaviour in `stage_steps.py:109-114`, and the plan has no duplicate-line test (plan line 51). |
| C-004 | Variant 1 | Blocking (Decision) | Plan line 60 plus `approval_record.py:39,128` let `Stage: bogus` become an `unadopted` row, against spec line 97; `bad-stage` is never handled. |
| C-005 | Variant 2 | Blocking (Missing) for D2; Blocking (Decision) for D3 (debatable) | Spec lines 129, 135, 142 versus the pins at plan line 104; spec lines 80, 93, 117 versus plan lines 75 and 90. |
| C-006 | Variant 2 | Medium (D5); Note (D10) | Plan line 109 depends on Task 6, but line 114 searches `src/`, where `WORKER-CONTRACT.md:445,454` change only in Task 7. |
| C-007 | Variant 2 | Medium | `test_module_boundaries.py:33-34,315,323` cover only `issue_watch`, yet plan line 22 says the scan covers the new module. |
| C-008 | Variant 2 | Medium (D8, D9); Note (D12) | Plan line 33's grep is a substring match; plan lines 23 and 72 combine a missing `issue` with sort-by-issue. |
| X-001 | Variant 1 on the grade class; Variant 2 on the fix | Blocking (Missing) | Both cards agree the defect is Blocking. A spec-named test leaves out its write patches. |
| X-002 | Variant 1 | Blocking (Decision) | Variant 2's "sound" note on Task 4 checked only how `adopt_show` behaves, never whether the stage passed in is allowed. |
| X-003 | Variant 2 | Medium | The plan instruction cannot be followed as written; it is a defect, not an unverifiable point. |

Files read by this advocate: the plan, the spec, `stage_steps.py`, `approval_record.py`, `test_module_boundaries.py`, `launch-level-guard.sh`, `cycle.py`, `sweep.md`, `orchestrator-mode.md`. Not checked: `tests/skills/test_coordinator_startup_contract.py`, `tests/issue_watch/test_no_text.py`; D9's `TypeError` is standard Python sort behaviour, not run.

## Round 2: Rebuttals

Round 2 ran sequentially: Variant 1 first, then Variant 2, which saw the Variant 1 rebuttal.

### Round 2 rebuttal: Variant 1 Advocate (haiku class)

Citation keys: P = the plan, S = source.md (the spec), E = `src/superclaude/skills/sc-implement-protocol/SKILL.md`, T = `src/superclaude/cli/issue_pipeline/stage_steps.py`, W = `src/superclaude/commands/sweep.md`, B = `tests/issue_watch/test_module_boundaries.py`.

#### Response to criticisms

1. Missed findings and coverage mapping: conceded. Variant 1's original card was incomplete. D7's false scan-coverage claim is real (P:22 versus B:33-34). But broader coverage does not establish every proposed grade: D5/D10 assume an execution order the named executor does not permit; D8 assumes an unwritten test name; D9 assumes an unwritten sort implementation.
2. Read-only test interpretation: rejects the opponent's claim that S:155 weakens "runs the command". A test's filename does not determine what it invokes. S:155 expressly incorporates section 7 item 1, which says to run the command (S:131). S:34 separately distinguishes the Click command from the helper. P:76 therefore omits both the public-command invocation and file-write guards. Even under the opponent's helper-only interpretation, the file-write guards remain explicitly missing.
3. Duplicate declarations: conceded that "could not verify" was misleading: T:109-114 conclusively rejects duplicates rather than choosing a line. Retains Note for the false analogy at P:48. Neither a duplicate-selection policy nor the alleged stale-cache acceptance path is established by the plan; the latter remains hypothetical.
4. Labels and confidence: confidence was overstated (conceded). MEDIUM labels do not contradict Blocking grades: labels and grades are separate axes.
5. Replies to Round 1 criticisms:
   - D2: removing a clause need not remove its whole sentence; P:104's sentence-removal test is not necessarily a clause-level pin (a test-strength concern). Separately, the no-`approved` property has no specified assertion at P:90: S:129,135 expressly require that property to be tested, making its missing verification Blocking (Missing).
   - D3: P:60,72 already require the fields, schema and ordering. Additional exact-output checks remain Medium, not an absent required deliverable.
   - D5/D10: E:97 ignores dependency metadata; E:115 requires sequential source order unless explicitly marked independent. These tasks are unmarked (P:96-128). Their `Depends on:` lines do not schedule execution. Neither finding survives under `/sc:implement`.
   - D8/D9/D12: no prescribed test name causes D8. D9 identifies an ordering ambiguity, not a mandated crash. P:75 already requires the oversized-worktree test; another CLI case is optional.
   - D7: accepted, with the qualification that B:197-199 generally allows standard-library imports. Extending scan scope alone would not prohibit process or socket imports.

#### Updated assessment

| Point id | Grade now | Evidence |
|---|---|---|
| C-001 / X-001 / R2 / D1 | Blocking (Missing) | S:131,155 require the guarded command test; P:76 supplies only `build` without file-write guards. |
| C-002 / R3 / D4 | Blocking (Decision) | P:114's blanket restriction rejects retained usage examples at W:27-30; P:115 prohibits changing them. |
| C-003 / X-003 / D6 | Note | P:48's analogy is false under T:109-114; no particular duplicate policy is otherwise mandated. |
| C-004 / X-002 / R1 | Blocking (Decision) | P:60 permits unsupported stages; correcting it changes candidate output required by S:97. |
| C-005 / D2 | Blocking (Missing) for no-`approved`; Medium for clause-level pin strength | S:129,135 require tested nonauthorization; P:90 lacks the output assertion, while P:100,104 provide partial contract coverage. |
| C-005 / D3 | Medium | P:60,72 specify the output; stronger schema tests are not separately named deliverables. |
| C-006 / D5 / D10 | Not defects under this executor | E:97,115 override dependency-based scheduling assumptions. |
| C-007 / D7 | Medium | P:22's coverage assurance contradicts B:33-34. |
| C-008 / D8 / D12 | Not demonstrated defects | P:34 prescribes no problematic test name; P:75 already tests the bound. |
| C-008 / D9 | Note | P:23,72 leave issue-less row ordering open without requiring an invalid sort key. |

R1 correction proposed: P:60 should explicitly validate header-derived levels and stages before classification or adoption lookup. Missing or unsupported values produce a closed report row, not a candidate; `none`/`implement` remains `stage-no-brief`; only `research`, `spec`, `plan`, `debug` reach adoption lookup. Add invalid and blank declaration cases. This changes required output, so it is not merely Medium.

#### New evidence

E:97 independently resolves the dependency debate, beyond E:115's ordering rule. S:115 itself contains the broad "otherwise" adoption branch, so R1 exposes an inconsistency between the spec's algorithm and its explicit whitelist at S:97; the correction reconciles them.

#### Final concessions

Variant 2 is stronger on coverage, scan scope and clause-level testing. Variant 1's advocate retains four blockers: R1, R2, R3 and the missing no-`approved` verification. No commands ran or files changed.

### Round 2 rebuttal: Variant 2 Advocate (opus class)

Path key: P = the plan, S = source.md (the spec), E = `src/superclaude/skills/sc-implement-protocol/SKILL.md`, AR = `src/superclaude/cli/issue_pipeline/approval_record.py`, SEC = `tests/issue_watch/test_security_invariants.py`, CLI = `src/superclaude/cli/issue_pipeline/cli.py`.

#### Response to criticisms

- Dependency claim (D5, D10): conceded. E:97 says to ignore `depends-on` fields. E:115 says tasks run in source order unless a task is marked `independent`, and no task in P:96-128 is marked. So Task 7 runs before Task 8, and Tasks 7 and 8 run before Task 9. Neither finding is a defect under this executor.
- D2: conceded down to Medium, both halves. The plan names the output exactly ("the whole output object of source section 4.1", P:72) and fixes the seven report words as one constant (P:23). An `approved` key could only appear if someone departed from the plan. The spec's own test table (S:155-157) has no `approved` case. So "prints no `approved` word" is true of the design, which makes the missing test Medium. The "authorizes nothing" clause is required by P:100; the pin at P:104 is per sentence, so it is weaker than it should be (Medium).
- D3: conceded, Medium. P:60 and P:72 specify the schema, the row fields and the sort order; the only gap is a stronger test.
- D7: accepts V1's qualification; stays Medium.
- D8: conceded, now a Note. P:34 prescribes no test name.
- D9: kept at Medium. Report rows have no `kind` or `path`, and `worktree-too-large` rows have no `issue` (P:23), so "sort every list by issue, kind and path" (P:72) has no defined meaning for the report list. Nothing named depends on the order of report rows, so it is not Blocking.
- D10 and D12: conceded. P:75 already tests the 500-name limit.
- D1, the "runs the command" half: conceded to V1. S:155 names the file where the test lives, not what the test calls.

#### Updated assessment

| Point | Grade now | Evidence |
|---|---|---|
| R2/D1 | Blocking (Missing) | S:131 requires file-write functions patched to fail; P:76 patches none of them. SEC:1135-1137 shows the write-sign scan matches only GitHub write verbs, so no check anywhere looks for file writes. |
| R3/D4 | Blocking (Decision) | P:114's check cannot pass while `src/superclaude/commands/sweep.md:27-30` stays, and P:115 forbids changing that file. |
| R1 | Blocking (Decision) | See settled point (c). |
| D2 (`approved` word) | Medium | The design is a closed schema (P:23, P:72); the spec's own test table omits this test (S:155). |
| D2 ("authorizes nothing" clause) | Medium | P:100 requires the clause; P:104 pins whole sentences, not this clause. |
| D3 | Medium | P:60 and P:72 specify the output. |
| D5/D10 | Not a defect | E:97, E:115. |
| D6 | Medium | See (d). |
| D7 | Medium | P:22 versus `tests/issue_watch/test_module_boundaries.py:33-34`. |
| D8, D12 | Note / not a defect | P:34, P:75. |
| D9 | Medium | P:23 versus P:72. |

#### Settled points

(a) Medium. S:129 says every safety property is "pinned by a test", but the spec's own test table (S:155) leaves this one out. The closed output object (P:72) and the fixed seven-word report set (P:23) make "no `approved` word" true of the design. A missing test for a property the design already guarantees is not "absent in substance".

(b) Blocking (Missing), on a narrow basis. Three things are missing: (1) the patch on file-write functions that S:131 names (`open` in write modes, `os.open`, `Path.write_*`, `os.mkdir`); P:76 patches only the remove and move calls; (2) the run of the command itself; (3) snapshot coverage: the snapshot covers only the state, approvals and worktrees folders (P:76) and is not said to be recursive, while discover also reads `<launch_cwd>/.dev/issues/N/` (P:60), and `launch_cwd` is the checkout that made the claim (S:21), which can sit outside all three folders. The read-only property is not true by design in the carve-out's sense: it depends on four modules the new code imports, and SEC:1135-1137 shows no static scan looks for file writes. The grade rests on item 1; items 2 and 3 alone would be Medium.

(c) R3/D4 is Blocking (Decision), not a wording problem: E:99-107 makes the acceptance block the thing per-task QA checks against, so a check that cannot pass stalls Task 8. R1 is also Blocking (Decision), with new evidence: `_need` uses `fullmatch` and raises `ApprovalError` with reason `bad-stage` (AR:61-63, AR:128, pattern at AR:39). P:60 says what to do only for `no-row` and `row-invalid`. So a header such as `Stage: Spec` gives an error the plan never handles: one malformed file aborts the whole listing, which breaks S:104 ("Per-item trouble is a report row"). Separately, `Stage: bogus` passes the pattern, finds no row, and becomes an `unadopted` candidate, which S:97 forbids.

(d) D3 is Medium (conceded). D6 is Medium, not a Note: P:48 cannot be followed, because `check_next_steps` refuses anything other than exactly one line and never chooses one (`stage_steps.py:109-114`). That leaves duplicate-line behaviour undefined in the agreement check of S:112 (a gap in substance). No named check depends on duplicates, so it is not Blocking.

#### Anything missed

1. `--config` is dropped from the plan's text (Medium, on the edge of Blocking). S:70 says `--config` works as it does for claim-status. P:86 says "the config path comes from `_config_for_repo(repo)` or `_DEFAULT_CONFIG`" and never says to use an explicit `--config`. The real pattern uses the explicit path first (CLI:888-889). No case in P:90 tests `--config`. "Argument handling follows `claim_status_command`" (P:86) probably rescues it, so graded Medium.
2. The `governed` array has no row fields defined (Note). P:60 gives fields only for `adopted` rows; S:71 and S:102 say nothing either.
3. Checked with no defect found: `cycle.load_config` does not read the approvers file (`src/superclaude/cli/issue_watch/cycle.py:293-321`), so the claim at P:86 is correct.

#### Final concessions

D5 and D10 are not defects under this executor; D2 and D3 drop to Medium; D8 is a Note and D12 is not a defect; V1 is right on R1 and on what the read-only test must run. Blockers kept: R1, R2/D1 (file-write patch) and R3/D4. Not checked: `tests/skills/test_coordinator_startup_contract.py` and the import scan at `tests/issue_watch/test_module_boundaries.py:197-199`.

## Round 2.5: Invariant Probe

See invariant-probe.md (27 findings; 1 HIGH unaddressed at probe time, cleared by refactor-plan.md Change 1).

## Scoring Matrix

Per-point results after Round 2. Confidence follows the protocol's calibration (unanimous 90-100, majority 60-89, split 50).

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 coverage verdict section | Variant 2 | 90% | V1's advocate conceded V2 is stronger on coverage (round2-variant1.md) |
| S-002 grade ladder | Variant 2 | 85% | V2 uses Blocking, Medium and Note; V1 grades all findings Blocking |
| S-003 label column | unresolved | 50% | V1: labels and grades are separate axes; V2: form defect |
| S-004 finding granularity | unresolved (not debated) | 50% | no advocate argued it |
| C-001 read-only test | Variant 1 on the class, both on substance | 92% | both advocates: Blocking (Missing); PLAN:76 patches no write call (SPEC:131) |
| C-002 Task 8 check | tie (defect confirmed) | 90% | both: Blocking (Decision); sweep.md:27-30 vs PLAN:114 |
| C-003 Task 3 duplicates | Variant 2 | 75% | PLAN:48 vs stage_steps.py:109-114; V1 keeps Note, V2 Medium |
| C-004 Task 4 stage validation | Variant 1 | 92% | V2's advocate conceded; approval_record.py:39,128 |
| C-005 pins and schema | split | 55% | V2 Medium for D2 and D3; V1 keeps no-`approved` as Blocking (Missing) |
| C-006 dependencies | neither (not a defect) | 95% | SKILL.md:97,115; both advocates |
| C-007 scan claim | Variant 2 | 88% | test_module_boundaries.py:33-34 |
| C-008 hygiene | split | 55% | D8, D12 not defects or Note; D9 Medium (V2) or Note (V1) |
| X-001 class of the Task 5 defect | Variant 1 | 85% | Blocking (Missing) |
| X-002 Task 4 sound or not | Variant 1 | 92% | conceded by V2's advocate |
| X-003 Task 3 treatment | Variant 2 on clarity | 70% | |
| A-001 to A-006 | n/a | 80% | answered by both advocates; QUALIFY and ACCEPT are compatible |

## Convergence Assessment

- Points resolved: 17 of 21
- Alignment: 80.95%
- Threshold: 80%
- Status: CONVERGED on the diff-point gate and the taxonomy gate (L1: C-002; L2: C-005, C-006, C-007; L3: C-001, C-003, C-004, C-008, all debated). BLOCKED_BY_INVARIANTS at probe time (one HIGH UNADDRESSED invariant, INV-022); cleared in `refactor-plan.md` Change 1 by a documented decision (reuse of the existing closed word `level-unknown`), see `invariant-probe.md`, "Gate evaluation".
- Unresolved points: S-003, S-004, C-005, C-008 (all form or grade-class disputes)
