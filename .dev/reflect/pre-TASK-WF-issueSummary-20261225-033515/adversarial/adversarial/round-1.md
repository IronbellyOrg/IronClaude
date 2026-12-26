# Round 1: Advocate Statements

## Variant 1 Advocate (default model, no persona)

#### Position summary
Variant 1 (the analyzer card) is the stronger review: it checks the plan against the code and finds nine blocking gaps that Variant 2 (the qa card) reports as adherent. Variant 2's single finding is real and missing from Variant 1, so it must be merged in.

#### Steelman of Variant 2
Variant 2 does the job the review is named for: it walks every spec requirement against the acceptance checks of the covering task. That method caught a direct contradiction Variant 1 missed. The spec says "A flag is needed to write or remove anything" (REQ-1442007). Plan line 87 gives `pack` a `--write` flag but lets `restore <item>` write with none, and plan line 94 accepts that. I confirmed both lines. The finding is cheap to fix and needs no knowledge of tool behaviour. Its weakness is that a text-to-text check cannot see where the plan's statements about the code are false.

#### Strengths claimed
1. **Correctness against code.** F2 holds on the lines I opened: `scripts/worktree_cleanup.py:1644-1645` records any nested `.git` file, and `:2511-2512` returns "holds another checkout". Plan line 135 (Task 7) changes neither.
2. **False plan statement caught.** Plan line 220 says the push rule is one "which the check of Task 7 enforces". Line 135 covers only `decide/shadow/` and changed or untracked files (F1).
3. **Checks that cannot fail.** Plan line 196 passes if "the removal keeps the worktree or saves the work". F3 shows the scratch clone is kept regardless.
4. **Coverage.** F9 holds: plan line 238 converts the seven `.tgz` files and names no index or README update. F7's test exists as cited (`tests/unit/test_shadow_results_rules.py:11-16`, expects exit code 1).
5. **Honest limits.** It names which findings rest on tool knowledge (F2, F5, F7, F8).

#### Weaknesses identified in Variant 2
1. **Unsupported adherence claim.** "Fully adherent in the written plan: 22" lists no units and reports no code read. F1, F2 and F9 contradict it with evidence.
2. **Inconsistent labelling.** The table says Drift and MEDIUM. The findings block says contradiction, MAJOR and blocking.
3. **Wrong category.** "Drift" belongs to a review of finished work. This is a pre-execution plan review, so the finding is a plan-spec contradiction.
4. **Narrow surface.** It reports nothing on Tasks 5 to 14, where the data-loss risks sit.

#### Concessions
- Variant 1 missed the restore write-flag gap entirely.
- F5, F7, part of F2 and part of F8 rest on untested git and pre-commit behaviour. They need a run before they count as confirmed.
- Variant 1 has no deviations table or per-requirement tally, so it cannot show which requirements it judged adherent.
- Its line citation for F3 (`:1373-1380`) points at the URL parser, not at the "not our repo" decision itself. I did not open `:2377-2378`.
- It did not check all of the roughly 250 test files that mention `.dev`.

#### Per-point positions
- **S-001:** Both must be kept. Use Variant 1's prose findings plus Variant 2's table as an index.
- **S-002:** Variant 1. A checked and not-checked list is verifiable, and a bare count is not.
- **C-001:** Variant 1. Reading the code is what exposed F1 to F4.
- **C-002:** Both must be kept. The verdict is FAIL on ten blocking findings: Variant 1's nine plus Variant 2's one.
- **C-003:** Variant 1. Its prose and findings block agree, and Variant 2's do not.
- **C-004:** Variant 2. Its finding is correct on plan lines 87 and 94, and Variant 1 has nothing here.
- **X-001:** Variant 1. Its findings are cited, while Variant 2's "22 adherent" has no listed evidence.

#### A-001 response
**QUALIFY.** The gates are real (plan line 21 and the "Stop and ask" paragraphs), but they do not make these defects safe to defer.
- The owner's layout decision rests on Task 11's result (plan line 188), and F3 says that test cannot fail. A broken gate cannot protect the later phases.
- F1, F2, F4 and F8 are missing steps. An owner's go does not add them.
- Lower-stakes items can wait for a later plan: F10, F11, F12, and F9 if the conversion go is withheld.

Not checked: I ran no git or pre-commit command, and I did not open `remediate.py`, `probes.py`, the evidence `cli.py`, or the other pinning tests in F6. Those claims stand on Variant 1's citations alone.

## Variant 2 Advocate (default model, no persona)

#### Position summary
Variant 2 (the quality-assurance reviewer's card) holds the only finding about the restore command writing files without a write flag, and I confirmed that finding against the plan and spec. It must be kept. Its claim that the rest of the plan is fully adherent does not survive Variant 1's evidence.

#### Steelman of Variant 1
Variant 1 (the analyzer reviewer's card) tests the plan against the real code, not only against the plan's own acceptance bullets. That is the right method for the later phases, where the question is whether moving `.dev` into a submodule breaks existing checks. It gets these right:
- Its citations are precise, and the two I spot-checked hold. Plan line 220 does say "which the check of Task 7 enforces". `tests/unit/test_shadow_results_rules.py` lines 14 and 23 do run `git check-ignore` and require "always staged".
- It states which findings rest on tool knowledge and not on a file read (F2, F5, F7, F8).
- Its labels agree between prose and findings block.

#### Strengths claimed
1. **The finding is correct.** Spec line 60 says "A flag is needed to write or remove anything." Plan line 87 gives `pack` a `--write` guard but defines `restore <item>` as "brings one item back to its old path", with no flag.
2. **It catches a check that permits forbidden behaviour.** Plan line 92 tests the no-write rule only for `plan` and `pack`. Plan line 94 requires that restore "recreates the item". A faithful executor would therefore build the violation and pass.
3. **It is in the only ungated part of the scope it could bite soonest.** Task 4 is in Phase 2, far ahead of the submodule move, and Variant 1 missed it entirely (diff point C-004).
4. **The fix is concrete.** The card says restore without the flag must leave the filesystem unchanged, and with the flag must recreate the item.

#### Weaknesses identified in Variant 1
1. **Coverage gap in Phase 2.** It reports "Phase 1 ... looks sound" and nine blockers "in Phases 2 to 4", yet never examines whether every writing subcommand is guarded.
2. **Four blockers are unverified.** F2, F5, F7 and F8 rest on "my knowledge of git, not from a run". F5 names a cached hook file it chose not to open.
3. **Severity may be overstated.** F7 (one test's exit code) and F9 (index not updated) are marked blocking, although both sit behind owner stop-and-ask points (plan lines 205, 236).
4. **No requirement-by-requirement account.** It never states which of the 19 criteria are covered, so its silence on REQ-1442007 was invisible.

#### Concessions
- "Fully adherent in the written plan: 22" and "No additional substantive coverage gap was established" are wrong. Variant 1's F1, F4, F6 and F9 show real gaps, and Variant 2 read no code.
- The "23 units ... four inferred coverage rows" are never listed, so the count cannot be checked.
- The labels conflict: the table says Drift and MEDIUM, the findings block says contradiction, MAJOR and blocking. Drift is also a category for finished work, a poor fit for a plan review.
- The spec sentence sits in the criterion about the default run, so a reader could argue restore is an explicit user action. I think the word "anything" settles it, but it is a judgment.

#### Per-point positions
- **S-001:** Both must be kept. Variant 2's table is the required template shape; Variant 1's prose carries the reasoning.
- **S-002:** Variant 1. It names what was and was not checked; Variant 2 gives an unlisted count.
- **C-001:** Variant 1. Checking against code is the stronger surface for the submodule tasks.
- **C-002:** Both must be kept. The verdicts rest on disjoint findings.
- **C-003:** Variant 1. Its labels are consistent; use Variant 2's findings-block values (MAJOR, blocking).
- **C-004:** Variant 2. Confirmed at plan lines 87 to 94 against spec line 60.
- **X-001:** Variant 1. Variant 2's "22 adherent" claim is refuted by cited code.

#### A-001 response
QUALIFY. A defect in a gated task still blocks if the task's own acceptance checks would pass with the defect in place, because the stop-and-ask point asks the owner a different question and will not catch it. Variant 2's finding and Variant 1's F1, F3, F4 qualify. Defects in Phases 4 and 5 that depend on the layout answer (plan line 205 says another layout needs "a new plan") should be recorded as non-blocking for today.

Not checked: I ran nothing, and I did not open the cleanup script, the plan gate or the pre-commit hook, so Variant 1's F1 to F5 and F8 are taken from its citations, not from my own read.
