# Round 2: advocate for Variant 1 (analyzer)

## Response to criticisms

Words used below. "Plan" is `TASK-WF-issueSummary-20261225-022538.md`, the plan under review. "Source" is its `source.md`. "Worker rules" is `src/superclaude/core/WORKER-CONTRACT.md`. "Guide" is `docs/user-guide/commands.md`. A "Run" is Orca's record that groups the workers, and `run-use` is the command that binds a session to it. "Reviewer rules" is `src/superclaude/agents/reflect-reviewer.md`, the standing instructions of the plan-review agent. A finding "blocks" when the plan should not be carried out until it is fixed.

The strongest case against Variant 1: it passed one part of the plan as consistent that cannot pass its own check, and it treated reusing a Run and rebinding to it as the same thing. Both criticisms are correct.

| Criticism of Variant 1 | Answer |
|---|---|
| It missed the stricter resume case. | **Conceded.** Worker rules line 105 allows reuse of a bound Run, but line 106 says that after every restart or resume the coordinator rebinds with `run-use`. "The outcome is the same when a Run is bound" (Variant 1 line 21) does not hold after a resume, which plan line 65 covers. |
| Its "template removal is consistent" result stops before the generated copy. | **Conceded.** `sync-dev` in the `Makefile` only copies, `verify-sync` compares the skill folders with `diff -rq`, and `.claude/skills/sc-coordinator-protocol/templates/entry.md` exists in this checkout. So plan line 101 would fail here. |
| The Run id finding cites a ruling that is not one. | **Conceded on the citation.** `.dev/decisions/issue-716.jsonl` line 4 is a flagged `unverified_source` event holding a session summary. **Also conceded:** Variant 1's "will ever be added" overstates plan line 54. **Not conceded:** the point. Plan line 54 replaces "waits for issue 786" (`src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md:34`) with "no Run id field is added", so nothing records the field as pending any more. "Read from Orca" is a reason not to store it, not a reason not to print it, and source line 72 lists it as printed. The accuracy check's row 6 ("done, smaller", no Run id) supports not building it now. Fix: say the field is left out of this plan, without presenting the no-storage rule as the reason. |
| The dropped-item contradiction confuses cleanup with rebuilding. | **Conceded.** Plan line 92 says "Remove those mentions and nothing else". Drop Variant 1 F6. |
| The proxy port finding shows a documentation gap, not an impossible step. | **Partly conceded.** "Cannot be followed without guessing" is too strong: a ccsession worker's port is in its `ANTHROPIC_BASE_URL` (see New evidence). The gap stands, because neither plan line 74 nor the worker rules say so. Grade it minor. |
| Listing Runs only when none is bound is a minor mismatch. | Agreed by both sides. Fix it in the same edit as the resume gap: always run `run-current` and `run-list`, and after a restart or resume also `run-use`. |
| The guide correction should be narrow. | **Accepted.** Say which parts are built and do not claim the coordinator is complete. The required change is that plan lines 111 and 114 stop requiring `watch` in the placeholder list. |

## Updated assessment of Variant 2 after its defence

Variant 2's two blocking findings hold after both rounds and are the strongest findings about Task 2 (the Run step) and Task 4 (removing mentions of dropped commands). Variant 1 adds the third blocker (the guide) and the test and port gaps.

- **Resume without rebind (Variant 2 F1): upheld.** Its defence narrows it correctly: the plan does say "apply the Run rule" (line 54) and names rebinding in line 58, so the defect is that line 65 expects plain reuse and the text checks cannot tell the two apart. It still blocks, because an acceptance line has to change.
- **Leftover template copy (Variant 2 F2): upheld.** This checkout already holds the generated copy. A checkout without one would still get it, because Task 2 runs `make sync-dev` before Task 4 deletes the source (plan lines 54 and 88).
- **Coverage note (Variant 2 F3): not a plan finding.** The defence shows the table error is real, but the table is in the reviewer's brief (`artifacts/reflect-pre/reviewer-briefs/reviewer-2.md`, lines 5 and 240-272). Pass it to whoever keeps the coverage score, not to the plan's author.
- **Departure categories: half a defence.** The reviewer rules do ask for the four categories (lines 21-26), which my Round 1 did not credit. The same file defines them for an audit of completed work (line 15), and the brief for this review asks for different block categories. "Regression" may be kept only if read as "the plan would weaken an existing rule".
- **One finding graded two ways: I withdraw this.** Reviewer rules line 122 says the HIGH, MEDIUM, LOW column "is a label, not the grade". "MEDIUM" in the table and blocking in the findings block do not contradict each other. A form fault remains: the table cell for F2 does not start with its blocking grade, as line 122 asks.
- **Adherence total "27 of 30": do not carry it forward.** The defence concedes this.

## New evidence

1. **A definition of "blocking" exists.** Both Round 1 statements, mine included, said there was no common one. Reviewer rules lines 117-122 define it: correcting the text would change a decision, required behaviour or acceptance check, or a stated reason is false or unsupported (Decision); a required item is absent (Missing); or data, secrets or a safety boundary are at risk (Safety). The two briefs do not repeat it, and only Variant 2's card visibly uses its "Blocking (...)" wording, so it is a rule for the merge to apply, not proof that both reviewers used it. Applying it:
   - Blocking: the guide check (Variant 1 F1), the resume check (Variant 2 F1), the leftover copy (Variant 2 F2).
   - Not blocking: the weak test pin (Variant 1 F4), because plan line 77 separately requires both clauses when the bullet is built. Also the port gap and the `run-list` mismatch.
   - Arguable: the Run id reason (Variant 1 F2). The "stated reason is unsupported" clause at line 119 could be read to block it. I keep it non-blocking because the accuracy check (`.dev/issues/716/accuracy-check.md`, row 6) independently records the result block without a Run id, and I ask that the sentence be fixed in the same pass.
2. **Neither card raised the skill-file deletion rule (a note, not a blocker).** Worker rules line 446 (the section on checks before a coordinator acts, WC-21) says a coordinator must ask the person before it admits a worker's change that deletes a skill file the issue text does not name, and must hold that change out of the merge until answered. Task 4 deletes `templates/entry.md` (plan line 92). Searches for `entry.md` found no match in the source, and under `.dev/issues/716/` only `analysis/analyze-sc-coordinator-protocol.md:14`, which is not the issue text. The rule does not say whether a template counts as a "skill file". The plan should note that the pull request may be held on this question.
3. **The port can be found.** `src/superclaude/skills/ccsession-tag/ccsession:1394` sets `ANTHROPIC_BASE_URL="http://127.0.0.1:$CC_SHIM_PORT"` for the session, and `README.md:852` in the same folder says the base port 4010 gets an offset in some setups. So the new bullet can name the worker session's `ANTHROPIC_BASE_URL` as the source of the port. I did not test how a coordinator would read it from a live worker, and a worker not started through ccsession may have no local proxy.
4. **The resume gap has a named failure.** Source line 74 records that every orchestration change fails with `consumer_fenced` (Orca refusing a session that no longer holds the Run) until `run-use` rebinds. The source itself marks this as unchecked against today's Orca. It supports keeping Variant 2 F1 blocking.

## Per-point positions

Ids starting with S are about layout, C about content, X are contradictions and A are assumptions both cards share. Line numbers in this table are in the named card unless another file is given.

| Id (topic) | Superior variant | Reason |
|---|---|---|
| S-001 (headings) | Variant 2 | Headed sections are easier to cite (Variant 2 lines 15, 23, 31, 36). |
| S-002 (organization) | both | Variant 1 shows at once what blocks (lines 10, 17); Variant 2's table ties each row to evidence (lines 17-21). |
| S-003 (verdict) | Variant 2 | It states a FAIL verdict with counts (line 13). |
| S-004 (passing evidence) | Variant 1 | Named checks can be re-tested (lines 24-28), which is how its one short check was caught. |
| C-001 (which defects block) | both | The plan has three blockers: two from Variant 2 and one from Variant 1. |
| C-002 (departure categories) | Variant 2 | The reviewer rules ask for them (lines 21-26), though they are written for completed work (line 15). |
| C-003 (severity) | Variant 1 | One scale plus a blocking flag is easier to merge; Variant 2's two columns are allowed but need reviewer rules line 122 to be read. |
| C-004 (coverage count) | Variant 1 | It counts the 27 issue items (line 25); Variant 2's 30 includes a gap in its own brief, and its "27 adherent" is disputed. |
| C-005 (tests that miss behaviour) | both | The resume check gap and the opening-words test gap are both real; the first matters more. |
| C-006 (stated limits) | Variant 1 | It names what it did not read (line 30). |
| C-007 (remedies) | Variant 1 | It gives a fix for its blocker (line 15). |
| C-008 (calibration scores) | neither | Each calibrator saw only its card (line 44 of each card), so no file was checked. |
| X-001 (rebind after resume) | Variant 2 | Worker rules line 106 requires `run-use` after every resume. |
| X-002 (template removal) | Variant 2 | The stale generated copy makes `make verify-sync` fail. |
| X-003 (other items adherent) | Variant 1 | Its test gap, port gap and Run id reason are real defects, though its dropped-item point is withdrawn. |
| X-004 (two grades on one finding) | Variant 2 | Label and grade are different things under reviewer rules line 122; Variant 1 takes no position. |
| A-001 (accuracy check statuses are right) | neither | Neither card tested them. Use them as the scope baseline only (`accuracy-check.md` lines 5-7 say not all merged pull requests were read). |
| A-002 (the Run rule applies in full) | Variant 2 | It applies worker rules line 106, and plan line 54 itself says "apply the Run rule". I did not read the original ruling on issue 786. |
| A-003 (no owner answer needed) | both | All three blockers are plan edits, and none answers the open questions at plan lines 20-22. |
| A-004 (one meaning of "blocking") | Variant 2 | Its wording follows the definition at reviewer rules lines 117-122, which the merge should apply to both cards. |

Not done in this round: no test, no git command, no live Orca check, no reading of issue 786 on GitHub.
