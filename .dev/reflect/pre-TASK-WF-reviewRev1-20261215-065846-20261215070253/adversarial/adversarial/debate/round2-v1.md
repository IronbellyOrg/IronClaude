# Round 2 debate: advocate for Variant 1 (reviewer-1), rebuttals

## Response to criticisms

Paths: Plan = `.dev/tasks/to-do/TASK-WF-reviewRev1-20261215-065846/TASK-WF-reviewRev1-20261215-065846.md`; Spec = `source.md` in the same folder; WVC = `tests/skills/test_worker_contract.py`; Script = `scripts/staging_parity.py`. Every cite below was re-read in this round.

### 1. C-003, the Task 9 parenthetical "(`gh pr create --head` pushes nothing)"

Which reading is the text as written? I concede the Variant 2 reading. Plan:187 reads: "add that at level 0 the local checkout may be rebased and the pull request head is not (`gh pr create --head` pushes nothing); use the words `the local checkout may be rebased at level 0; the pull request head is not`." Four things in the real files settle it.

1. The only fixed wording is the clause after "use the words". The Task 8 pin for the same line (Plan:165) tests only that clause, and Task 8 is the test-first twin of Task 9.
2. The spec asks for only that clause: Spec:203 (CR-11 row) says `Add "the local checkout may be rebased at level 0; the pull request head is not" to SKILL.md:376 and commands/pr-submit.md:127.` It does not ask for any command text.
3. The plan's own habit is that a parenthesis holds the reason or the evidence, not text to write. Plan:182 puts "(`_run_fallback` in `src/superclaude/pr_submit/fsm.py`, entered from `run_skill` on `declined`)" in brackets, and Plan:183 puts "(lines 8, 53 and 54)" in brackets. Nobody reads those as sentences to copy into SKILL.md. The same fact appears at Plan:64 ("`gh pr create --head` pushes nothing and the skill expects a published branch") in a docs file that is outside the audit roots (WVC:3129-3133 lists only skills, commands and agents).
4. Without the parenthetical, the added line carries no `git` or `gh` token, so the audit does not trip. SKILL.md:376 today reads "- With `--frozen-head`, at any `--monitor` value: edit, commit, push, reply, resolve, re-trigger a reviewer, toggle draft state or merge the base into the PR head." (no `gh pr`, no `git push`). `WRITE_VERB_RE` is at WVC:3137-3140 and the registry check at WVC:3194-3201, as I said in Round 1; with the narrow reading neither fires.

So Task 9's acceptance (Plan:191, "`tests/skills/test_worker_contract.py` pass") can pass as written. The rule says a task whose acceptance check cannot pass as written is Blocking; this one can. My Round 1 grade ("Blocking if written, Medium if dropped") graded the executor's choice, not the text. A grade has to attach to the text. I withdraw both parts.

What survives: the sentence is ambiguous, because nothing says "do not write the parenthetical into the file; it contains `gh pr`, which the write-verb audit flags". If an executor does write it, the test run in Task 9's own acceptance fails at once and names the line, so the error is self-correcting under `/sc:implement`'s QA loop. A wording ambiguity with a loud, cheap failure and no decision, destination, outcome or number resting on it is a defect of form.

**Final position C-003: Variant 2 is right on the grade (Variant 1 found the trap, which is worth a one-line clarification in the plan). Grade: Note. Not Blocking, not Medium.**

### 2. C-002 / X-001 / A-001, the P2 read command

I concede most of this. The Variant 2 advocate's three points hold against the real runbook:

- The mismatch pre-exists. Runbook line 136 (P2): "...with the same check names as the latest merged pull request into the development branch (today six: ...)" read with `gh api repos/IronbellyOrg/IronClaude/commits/<sha>/check-runs --jq '[.check_runs[].name]'`. Line 129 says the proof commit also hits the Boundary Guards and Contract path filters, so those runs are in that read too. That is true today, before Task 5. So my own A-001 answer ("not new") already conceded this, and "new" was the only thing that made it a defect of the plan's edit.
- Line 137 (P3) says "the same read". The shared read is by design: one listing, two rows, each row says which names to look for. P2 even lists the six names it expects, so a person can filter the eight (the CR-05 row at source.md:197 says "8 names against 6") down to the six. I cannot show that the broad listing stops anyone from checking the subset.
- No obligation: Spec CR-05 (source.md:197 and recommended change 3 at :224) names the script, the PASS line, the empty reference and two cases, and its ruling text says "the owner also reads P2 directly". Plan:120 says "Update the evidence row P2 ... to say the script compares the job names of the `Tests` workflow for equality"; Plan:126 is met by a sentence that says the same as the PASS text.

What I keep, and why not Rejected: Plan:120 opens that very row for edit and Plan:126 asks that "the P2 row ... and the PASS text of the script say the same thing". A one-clause pointer in the cell ("the six `Tests` names; the other names are P3's") would make the row read as one thing. That is a clarity improvement to a row the task already edits, not a missing repair. I no longer call it a substantive defect, so Medium is withdrawn.

On A-001: REJECT both halves of the premise as a Blocking or Medium obligation. The mismatch is old and the spec does not require the command to change. The variant 2 advocate and I now agree on the facts; we differ only between Rejected and Note, and I choose Note because Plan:126 literally mentions the row.

**Final position C-002 / X-001 / A-001: Variant 2 is superior on grade (its card's Blocking was wrong, and its Round 1 withdrawal was right; my Round 1 Medium was also too high). Grade: Note.**

### 3. C-004, the wrong rows in Task 13 (Plan:264)

I concede Note. Verified in the real files:

- Plan:264 says "`src/superclaude/commands/pr-submit.md` (the Options row for `--resume` and the Activation line for `--frozen-head`)".
- `src/superclaude/commands/pr-submit.md:58` is the `--frozen-head` Options row and ends "Type it with `--monitor 3` (the repo rule) and again with `--resume`." Line 62 is "| `--resume <jsonl>` | — | Reconstruct state from a write-ahead run-log. |" with no retype text. Line 117 is "- `--frozen-head`, when typed (it takes no value)." with none. Line 118, "- `--worktree <path>`, when typed (type it again with `--resume`).", must stay.
- `docs/user-guide/commands.md:635` is a "**Frozen head:**" paragraph, not a row.
- A grep for "again with" over `commands/pr-submit.md`, `docs/user-guide/commands.md` and `docs/user-guide/flags.md` finds the frozen-flag retype text only at pr-submit.md:58, in the commands.md:635 paragraph ("nothing records the flag for a resumed run, so type `--frozen-head` again with `--resume`") and in the flags.md:222 row (same sentence). The other hits are the `--worktree` text at pr-submit.md:59 and :118, which must stay (Plan:264, :270).

Why Note and not Medium: the deliverable is fixed by text that does not depend on the locator. Plan:256 pins "the same removal of the retype instruction holds in `src/superclaude/commands/pr-submit.md`, `docs/user-guide/commands.md` and `docs/user-guide/flags.md`" as a defect case that fails before and passes after; Plan:270 requires that no sentence of the six edited non-test files "still tells a person to retype `--frozen-head` for a resume". The pin and the acceptance check force the edit on line 58 whatever the locator says, so the named file, behaviour and outcome do not change when the locator is corrected. It is a wrong-place label on a clear intent. I held Medium only because the literal text points at lines 62 and 117 next to line 118; that is a wording risk, which the form-only clause says is a Note.

**Final position C-004: Variant 2 is right on the grade. Grade: Note. Variant 1's finding is true and worth keeping as a locator correction.**

### 4. C-006, Task 18's Depends-on line (Plan:331)

I concede that the failure scenario is unsupported for the declared executor, and I go further than the Variant 2 advocate's cite. The facts:

- Plan:331 says "Depends on: Task 17". Plan:319 says Task 17 depends on "Task 13, Task 16"; Plan:245 says Task 13 on "Task 10, Task 12"; Plan:301 says Task 16 on "Task 15". The closure never reaches Tasks 1 to 7 or Task 14 (Plan:276 gives 14 only "Task 3, Task 5"). So the statement "the declared chain is incomplete" is true.
- But `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md:97` says "Ignore MDTM fields (`depends-on`, `agent:`, `wave:`, `compliance:`) except `independent`." Line 89 says "Mix in document order", and line 115 says "Default sequential in source order... Unmarked = sequential." So `/sc:implement` does not read the Depends-on lines at all and runs Task 18 last, after Tasks 1 to 17 (Plan:329 is the last heading). The only matches for "depends on" in that skill folder are unrelated (`refs/qa.md:166`, `:299`; `refs/retry.md:33`).
- I looked for another consumer of the plan's `Depends on:` lines. I found none among the declared executors, and the plan names none. A scheduler that honoured only those lines is hypothetical.

So the acceptance check at Plan:340 (every FIXED row names a file and test in the diff) can pass under the declared executor, and nothing named rests on the label. The finding is a true statement about a label with no consequence. I withdraw Medium.

**Final position C-006: Variant 2 is right that there is no defect with consequence. Grade: Note (true but inert label; if the judge prefers Rejected for an unsupported failure scenario, I accept that).**

### 5. C-001, which card handled the Task 5 finding better

Both are Blocking (Decision: Task 5's own acceptance check at Plan:123 cannot pass as written, because Plan:116 files cases under "Preservation cases (they pass before and after)" that fail in the saved before-run that Plan:26 and Plan:123 require). I do not claim the grade differs. On which card handled it better:

**What Variant 2 does best.** Its PASS-text proof is the minimal, assumption-free one. Plan:116 requires the equal-sets PASS text to say how many `Tests` job names were equal; the unchanged Script prints `f"{len(got)} checks, the same names as the latest merged pull request; every workflow ran"` (Script:652-655). No fixture can change that string, so that case fails in the before-run. I concede this proof is the cleanest and alone sufficient for Blocking. I also concede that my "missing-job FAIL" case depends on how the test drives the fake: if an executor drives `check-runs` as well as jobs, the old one-way check already gives FAIL (Script:639, :650-651), so that case passes before.

**What Variant 1 adds, and why it is not an assumption-bound extra.** The moved cut-from case fails in the before-run on the plan's own wording, with no fixture choice. Plan:118 says the existing cases that override `check-runs` "have their overrides moved to the new job answers". The cut-from test is `test_a_check_added_to_development_after_the_cut_does_not_fail_a_cut_from_run`: its override is the `check-runs` answer for sha `e*40` (tests/identity/test_staging_parity.py:207-213), and its second half is `run_parity("--pr", "9", overrides=overrides)` then `assert statuses["ci-checks"] == "FAIL"` (:216-217). Once the override is moved to jobs, the unmodified Script reads `check-runs` for that sha (Script:576-581, :611, :636) and the healthy fake gives the same check names for every sha (tests/identity/conftest.py:155-156), so `lacking` is empty and the result is PASS, not FAIL. Plan:116 lists "the cut-from cut-off" as a preservation case and Plan:123 says "the two moved cases keep their intent" and pass before. That second proof stands on Plan:116, :118 and :123 alone. (The other moved case, the latest-merge-by-time test at tests/identity/test_staging_parity.py:172-184, asserts PASS, so it stays green before; I do not claim it fails.)

**Why it matters for the repair.** Variant 2's remedy ("keep old-endpoint answers compatible during the before-run when moving existing test cases") fixes the cut-from case, and Variant 1's remedy ("drive both answers, or list them as defect cases") reaches the same place. The two proofs together show the repair is three edits to Plan:116, not one: move the PASS-text pin to a defect case, state one driving rule for the fake, and keep the second moved case's old answer alive. Variant 2's card names one of the three. The side effect I flagged in Round 1 still holds and I keep it as a repair note: if both endpoints are driven for a new case, the empty-proof defect case passes before the fix (empty proof `check-runs` makes `want - got` non-empty at Script:639), so the defect/preservation labels must be assigned after the driving rule is chosen.

My Round 1 claims-string error (it lists "extra-name" among preservation cases; Plan:116 puts it under "Defect cases") and the wrong line cite (`:589-590`; the case is at :198-217) are Notes that do not touch the finding.

**Final position C-001: Variant 1 is superior on completeness (three failing cases, one of them proved from the plan's own text), Variant 2 is superior on the cleanest single proof; on balance Variant 1. Grade: Blocking (Decision) for both.**

## Updated assessment of Variant 2

What Variant 2 got right, and I now say so plainly:

- Its F1 is correct, Blocking, and the cleanest single proof that Task 5 cannot pass its required before-run (Script:652-655 against Plan:116, :123). It also placed the right fix on the table (keep old-endpoint answers meaningful in the before-run).
- Its Round 1 withdrawals were sound: the P2 command is not a Blocking obligation, and the coverage matrix is the review tool's artifact, not the plan.
- Its Round 1 reading of Task 9 (the plan fixes only the command-free clause) and its reading of Task 13 (Plan:256 and :270 force the right removal) both hold against the real text. Its executor check on Task 18 (SKILL.md:89, :97, :115) is correct and stronger than it said: line 97 tells the executor to ignore `depends-on` fields.
- On A-002 it is right that the defect-case labels depend on the fixture rule, and that the repair must say which rule.

What still counts against Variant 2:

- Its card graded the P2 command Blocking while tagging it MAJOR in the same block, and the spec does not require the command to change (source.md:197, :224). That over-grade was the only blocking-count difference between the cards, and it is gone after Round 1.
- It reported 3 findings against 7 and listed "shared-file ordering" as checked, yet missed the shared-file audit in `tests/skills/test_worker_contract.py` (WVC:3137-3140, :3194-3201), the wrong locator in Task 13 and the tracked design copy. Of those, Round 2 leaves one real Medium (the tracked design copy, C-005) and two Notes. The coverage gap is smaller than my Round 1 text claimed: two of the four misses were Notes once graded under the rule, and the Task 9 trap is a Note.
- Its Round 1 text still grades C-005 Medium and I agree; but that finding came from Variant 1's card, so it does not show that Variant 2's card found it.

Net: after the grading rule is applied exactly, both cards reach the same Blocking set (C-001 only), and Variant 1's remaining advantage is the one real Medium it alone raised (C-005), three Notes it alone raised (C-003, C-004, C-007) and a broader Task 5 proof. Variant 2's advantage is accuracy of grade and of citation (every V2 cite I checked is true; V1 has one wrong line cite and one mislabelled case in a claim string).

## New evidence

1. **The plan's parentheses are rationale, not text to write.** Plan:182 ("(`_run_fallback` in `src/superclaude/pr_submit/fsm.py`, entered from `run_skill` on `declined`)") and Plan:183 ("(lines 8, 53 and 54)") carry code names and line numbers the executor is not asked to put in the skill. This is what decides C-003 for the Variant 2 reading.
2. **The Task 8 pin matches the narrow reading.** Plan:165 pins only `the local checkout may be rebased at level 0; the pull request head is not` on the Will Not line; Spec:203 (source.md CR-11 row, line 203) asks for the same words and nothing else.
3. **No registry key exists for the Will Not line.** SKILL.md:376 has no `git` or `gh` token today, and the only `--frozen-head` text in `tests/skills/test_worker_contract.py` is in whole-line keys for other lines (WVC:3329 the Wave 0 plan gate bullet; WVC:4969 a release-skill line). So the narrow edit adds no new audit hit and needs no row.
4. **`/sc:implement` ignores `Depends on:` lines.** `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md:97`: "Ignore MDTM fields (`depends-on`, `agent:`, `wave:`, `compliance:`) except `independent`." With :89 ("Mix in document order") and :115 ("Default sequential in source order... Unmarked = sequential"), Task 18 runs last whatever its label says. This is stronger than the Round 1 cite and is why C-006 drops to a Note.
5. **The cut-from case fails in the before-run on the plan's own wording.** Plan:118 ("have their overrides moved to the new job answers"), the existing test at tests/identity/test_staging_parity.py:207-217 (the override is a `check-runs` answer for sha `e*40`; the second half asserts `FAIL` for `--pr 9`), the unmodified Script reading only `check-runs` (Script:576-581, :611, :636), and the healthy fake's one `check-runs` answer for every sha (tests/identity/conftest.py:155-156) together give PASS where the test wants FAIL. This needs no assumption about how the executor builds new cases.
6. **P2 shares its read by design.** docs/developer-guide/branch-protection.md:136 (P2 read: `check-runs --jq '[.check_runs[].name]'`) and :137 (P3: "the same read"); :129 says the proof commit also triggers the two path-filtered workflows. The mismatch the cards called a defect is the shared read, and it pre-dates the plan.
7. **Task 13's retype text, exact places.** commands/pr-submit.md:58 (Options row for `--frozen-head`), docs/user-guide/commands.md:635 (paragraph), docs/user-guide/flags.md:222 (row). Not at pr-submit.md:62 or :117. The `--worktree` retype text at pr-submit.md:59 and :118 must stay.
8. **The tracked release-testing design copy equals the other-branch text at line 540.** `git ls-files` lists `docs/designs/sc-release-testing.md`; its line 540 and `git show origin/clayphi/release-testing-skill:.dev/designs/20261210-release-testing/design.md` line 540 both begin "**D19.2 Decision: one new option, `--frozen-head`.**" and both say level 1 "waits for CI and reports". I compared the opening and the sentence in question only; byte equality of the two files is UNVERIFIED. The spec defers the correction ("when that design is next edited", source.md:203 CR-10 row, :231 item 10), which is why C-005 is Medium, not Blocking.

## Final per-point positions

Repeated defects count once. Blocking set after Round 2: C-001 only (with A-002 as part of it).

| point | superior | grade | rule clause | evidence path:line |
|---|---|---|---|---|
| S-001 card layout | tie | Rejected (a card layout is not a defect of the plan; V2's Note is also acceptable) | not a finding about the plan | variant-1-original.md:8-103; variant-2-original.md:8-45 |
| S-002 finding granularity | V1 on coverage only | Rejected as a separate finding (finding count is not a defect; the real extra finding is C-005, counted there) | duplicate of C-005 | see C-005 |
| C-001 Task 5 preservation cases cannot pass before the fix | V1 on completeness, V2 on the cleanest single proof; V1 on balance | Blocking | Decision: a task whose own acceptance check cannot pass as written (Plan:123, :26) | Plan:116, :118, :123; Script:576-581, :611, :636, :639, :652-655; tests/identity/conftest.py:155-156; tests/identity/test_staging_parity.py:207-217 |
| C-002 P2 read command prints all check runs | V2 (on grade) | Note | form: clarity of a shared read that pre-dates the plan; no named outcome or check needs a change | docs/developer-guide/branch-protection.md:129, :136-137; Plan:120, :126; source.md:197, :224 |
| C-003 Task 9 parenthetical vs write-verb audit | V2 (on grade); V1 found the trap | Note | form: ambiguity in a gloss; acceptance can pass as written; a wrong executor choice fails loudly | Plan:165, :182-183, :187, :191; source.md:203; WVC:3137-3140, :3194-3201; SKILL.md:376 |
| C-004 Task 13 names the wrong rows | V2 (on grade) | Note | form: wrong locator; Plan:256 and :270 force the right edit | Plan:256, :264, :270; src/superclaude/commands/pr-submit.md:58, :62, :117, :118; docs/user-guide/commands.md:635; docs/user-guide/flags.md:222 |
| C-005 tracked copy of the release-testing design | V1 | Medium | real defect in substance that nothing named rests on: spec defers the edit; OWNER-GATED needs "why code cannot" and a tracked file can be edited by code | docs/designs/sc-release-testing.md:540; Plan:307, :335, :340; source.md:203, :231 |
| C-006 Task 18 dependency chain | V2 (no consequence) | Note | form: true but inert label; the declared executor ignores `Depends on:` and runs in source order | Plan:245, :301, :319, :331; /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:89, :97, :115 |
| C-007 token test scope and "adds no new state" pin | V1 | Note | form: preservation advice; nothing the plan tells the executor to write carries a `gh` or `git` token | tests/pr_submit/test_static_grep.py:37-54, :958; Plan:262, :269 |
| C-008 coverage matrix omits Revision 1 | V1 | Rejected | unsupported as a plan defect: the matrix is the review tool's artifact, not part of the plan | .dev/reflect/pre-TASK-WF-reviewRev1-20261215-065846-20261215070253/artifacts/coverage-matrix.yaml; Plan:19, :114, :183, :187, :220, :234, :270 |
| C-009 citation accuracy and depth | V2 on accuracy, V1 on depth; tie | Note | form: a wrong line cite (tests/identity/test_staging_parity.py has 217 lines; the case is at :198-217) and a mislabelled word in a claim string | tests/identity/test_staging_parity.py:198-217; Plan:116 |
| X-001 grade of the P2 read-command finding | V2 on the final grade after its Round 1 withdrawal; V1 and V2 cards both over-graded | Note | same as C-002 | as C-002 |
| A-001 P2 command change required and mismatch new | tie | Note (REJECT the premise: not new, not required) | same as C-002 | docs/developer-guide/branch-protection.md:129, :136-137; source.md:197, :224 |
| A-002 defect-case list correctly classed | tie (QUALIFY) | Blocking, counted once inside C-001 | Decision: the defect and preservation labels must follow one stated fixture rule; holds as written only for jobs-only driving | Plan:114, :116, :123; Script:576-581, :611-613, :639; tests/identity/conftest.py:155-158 |
