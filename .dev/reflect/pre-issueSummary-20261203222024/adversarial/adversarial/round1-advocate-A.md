# Round 1: Advocate for Variant A (persona: analyzer)

## Position

Variant A's verdict, PASS (with notes), is the right one. Variant B's only finding, QA-1, is a real wording inconsistency, but its grade is wrong. Fixing the Constraints line changes no decision, no behaviour and no acceptance check, because the plan already names the test file as an allowed change in three places. Variant A's Medium finding, F1, is a real interaction that nothing named in the plan rests on, and it is graded correctly.

## Steelman of Variant B

The strongest form of QA-1: "Edit only ... `src/superclaude/` and `docs/designs/`" (plan line 20) is an exclusive rule, and `tests/` falls outside it. An executor or a scope gate that reads Constraints literally could refuse the Task 2 edit of `tests/skills/test_worker_contract.py`, or flag it as drift. A plan that contradicts itself is a defect, and Variant A did not see it. Variant B is also right to say that nothing was executed (C-007), and its coverage-matrix audit (C-005) is a check that Variant A does not record separately.

## Strengths claimed

1. **The pin-test check is verified one test at a time (C-004, U-003).** Every pin that Variant A lists is where it says. `_WO_STEPS` is at `tests/skills/test_worker_contract.py:4853-4858`, `_leftover_rule_holds` at 4879-4889, `_WO_LOAD_BEARING` at 4865 (used only at 4920-4940), the "terminal send" ban at 4401-4402, "Before it sends" at 4938, the identity pin at 4943-4945 and the position test at 4989-5008. Variant B only says it "verified" the tests.
2. **F1 is a real interaction that the plan does not address (C-003, U-001).** The hand-back goes "through the same send and the same idle-prompt probe as the continuation of a person's move out of In review" (`src/superclaude/core/WORKER-CONTRACT.md:449`). Step (4) of the Wake order is "Continuations: the idle-prompt probe, then the send" (line 453). The new sentence stops "step 3 or 4" (plan line 29). So it is open whether a hand-back for a closed issue is held. No acceptance check depends on this, so Medium is the right grade.
3. **F2 points to the real mechanism (C-006, U-002).** `_bullet` reads `_duties()` from the fixed contract path (4868-4871), and the existing scratch-copy pattern is `_patched_copy(tmp_path, monkeypatch, text)` (4391). That only affects how the check is done, so Note is the right grade.
4. **Both grades follow the grading rule.** Each card's finding row states why it does not block ("The plan's acceptance criteria do not depend on this").
5. **The citations are correct.** The Wake order is at contract line 453, and "so no walk and no send." comes directly before "(2) Leftover files" (line 453). The test at 4948 holds the phrase the plan cites.

## Weaknesses identified in Variant B

1. **QA-1 fails the Decision test.** The plan names the test edit as required in the Goal ("a test pins that sentence", line 15), in Constraints ("Add one sentence and one pin test", line 19) and in Task 2 (line 43). Acceptance line 50 lists `tests/skills/test_worker_contract.py` by name as an allowed changed file. Correcting line 20 therefore changes no decision, behaviour or check. That makes it a Note on wording, or at most a Medium.
2. **QA-1 leaves out its own rebuttal.** It cites lines 20, 43 and 48, but not line 50, which states the allowed file set outright. The second clause of line 20 ("the `.claude/` copies are sync output") shows what the line is for: it separates the source copies from the sync copies, not source files from test files.
3. **Its label overrides the consequence.** The rule says "Label is information; the grade is by consequence." The consequence QA-1 names, that the plan "must explicitly permit" the edit, is already met at line 50.
4. **Its Checked section is thin (S-002).** It names files read without line numbers, so its claim that the "insertion point" is compatible cannot be traced to evidence.
5. **It misses the F1 interaction (C-003).** That is the only weakness of substance in the plan's behaviour.

## Concessions

- Variant A missed the inconsistency between line 20 and line 50. It should have reported it as a Note.
- Variant A's card arrived truncated (S-001). The bullet "What `ok` covers" and the confidence line are missing, so that part of its checking cannot be confirmed.
- Variant A does not say that nothing was executed (C-007). Variant B states this limit honestly.
- F1's "often" is not backed by evidence. Holding a hand-back for a closed issue may also be what the source wants ("stops further sends").

## Shared assumptions

- **A-001: ACCEPT.** Outside `.dev/`, a repository search for "so no walk and no send" finds only `src/superclaude/core/WORKER-CONTRACT.md`, `docs/designs/issue-watcher-status-pipelines.md` and `tests/skills/test_worker_contract.py`. There is no copy in `plugins/`. The `.claude/` copies are sync output, which plan line 20 already excludes from hand edits.
- **A-002: ACCEPT.** The run note already exists as a per-issue record ("The coordinator records, per issue, a run note", contract line 452), and other duties already keep their marks there (line 446). "noting it in the run note" therefore adds no new state file.
- **A-003: QUALIFY.** Step (1) reads `claim-status` "for each issue" (line 453), so the sentence covers every issue that is read. But `claim-status` does not report whether a worker is live. "with a live worker" holds only if liveness comes from the Orca read the coordinator already does. For an issue with no live worker, steps 3 and 4 send nothing anyway.

## Per diff point

- S-001: Variant B is better on form. A's truncation note is honest, but B's card is complete and A's confidence line is missing.
- S-002: Variant A is better. Its line-level Checked bullets can be traced. B's bullets cannot.
- C-001: Variant A is better. QA-1 is not Blocking under the rule because line 50 already permits the test edit. PASS (with notes) stands.
- C-002: Variant B is better at spotting the inconsistency, and Variant A is better at grading. The correct result is a Note, not Blocking.
- C-003: Variant A is better. F1 is a real interaction between the new stop and the hand-back send, correctly graded Medium.
- C-004: Variant A is better. It checks seven pins by line, and I confirmed every one of them.
- C-005: Variant B is slightly better. It records the matrix audit separately. A covers the same mapping in its Checked section.
- C-006: Variant A is better. It names the `_patched_copy` mechanism (line 4391), correctly graded Note.
- C-007: Variant B is better. Its statement that nothing was executed is an honest limit that A leaves out.
- X-001: Variant A is better. No finding meets the Decision, Missing or Safety test, so FAIL is unsupported.
