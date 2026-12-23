## Rebuttals to the Variant 1 advocate

Path key: PLAN is `/home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/tasks/to-do/TASK-WF-designSpec-20261222-214430/TASK-WF-designSpec-20261222-214430.md`. SPEC is `source.md` in the same folder.

**1. C-001 measurement (about 85.9 bytes per entry, 235.5 packages per worktree). I reproduced it, but its claim that Task 9's fixture cannot pass needs a qualifier.**
- I read the live `/home/coder/workspaces/IronClaude/.dev/sweeps/latest.json` (1,215,114 bytes, 30 worktrees). It holds 7,066 package entries, an average of 235.53 per worktree (198 to 244).
- Entries average 85.94 bytes in compact JSON. The `worktrees` key is 624,094 bytes compact, about 20.8 KB per worktree. With default JSON separators that is about 22 KB, which matches the spec's 643,316 bytes for 29 worktrees.
- 100 worktrees times 235 entries times 85.9 bytes is 2.02 MB compact. That is already above the 1.75 MiB design budget (1,835,008) and about 96% of the 2 MiB cap (2,097,152) before any progress row. With default separators it is over the cap.
- The `rows` key, the session rows that are never dropped, adds 480,237 bytes at 30 worktrees. The sweep file at 100 worktrees would therefore be about 2.6 MB compact before any progress. That is a stronger point than the advocate made.
- Task 9's fixture (PLAN line 159) fixes no id length. A fixture entry `{"id":"p001","location":"to-do","state":"unfinished"}` is about 55 bytes, so 23,500 entries would be about 1.3 MB and could pass without step 2. So "Task 9 cannot pass" holds only for realistic ids. The advocate's own Round 2 admits this ("under about 57 bytes").
- The grade does not depend on the fixture. SPEC 4.6 step 2 (lines 203-205) is a required step that no task builds, and PLAN line 158 ("only the new `progress` key differs") forbids it. Blocking (Missing).
- Task 5's check (PLAN line 95) supplies a "1.2 MB rest" for 100 worktrees. 1.2 MB is the live file at 30 worktrees, so it is not a 100-worktree figure. This confirms the size path was never exercised against real row sizes.

**2. C-005 narrowed to the early-return half. I disagree with the framing "two sentences of the same task disagree", but I now lean Blocking on a different ground.**
- I read `probes.py:1402-1443`. Four exits (lines 1411, 1416, 1421, 1427) go through `_failed_worktree` and skip line 1429. That is confirmed.
- The two sentences do not contradict each other. PLAN line 106 pins the call to the success path, and the same line also says "when ... `git status` was not read, the worktree is `unknown`". The acceptance check at line 114 repeats it. That is an unspecified step, not a conflict.
- The real defect is what is missing. I grepped the plan for `None` handling. The only hits are the field declaration at line 106 and Task 11 (line 186) and Task 13 (line 214). No task says that a worktree whose `progress` stays `None` becomes an `unknown` row.
- Task 9 (PLAN line 153) builds the document from `result.worktrees[*].progress`, and its check says "no progress facts" gives byte-equal output. An unread worktree could therefore silently vanish from the discovered count and the unknown count instead of making coverage `partial`.
- The grading text, line 124, says to grade `Blocking (Missing)` when a step the plan leaves out makes a stated check fail. The line 122 carve-out "would happen anyway" does not apply, because nothing in the plan makes that happen.
- Blocking (Missing), confidence 55. This is the weakest of the Blocking grades. The counter-argument is that a natural implementation fixes it, and PLAN line 114 names the outcome.

**3. C-008 Blocking. I reject it, and I withdraw my own Round 1 grade.**
- Facts reproduced. `ledger.md` has exactly two markers, at lines 92 and 100. The fenced blocks hold the retry and halt forms and their two regexes (lines 102-103). The start (38), verdict (57), Ruling (71) and header (24) regexes sit in unmarked fences.
- PLAN line 45 says the test "asserts that every pattern in `progress.py` agrees with them". Line 53 says the test "fails when one pattern ... drifts". The word "every" is an overclaim.
- Task 2 does not claim a pin on all patterns beyond that sentence. The acceptance check at line 53 can be passed by editing the retry pattern. That falls under the line 124 exclusion "a check a wrong implementation could pass".
- The spec carries the same scope. SPEC line 104 says "retry and halt in the block that starts at :92" and "A pin test (T3) reads the `ledger-grammar-block` fenced text". WP1 (SPEC line 305) says the same. Only the word "every" is the plan's own.
- The advocate grades C-014 Medium because it is inherited from the spec, and C-008 Blocking although the pin scope is inherited too. That is inconsistent.
- My Round 1 ground, that PLAN line 22 makes the markers impossible to add, was wrong. The advocate is right that the test can read unmarked fences.
- Header and ARCHIVE omissions are mitigated, because Task 2 says it "follows section 4.2" and SPEC line 176 names them as bookkeeping records. At most a Note.
- Grade: Medium, confidence 55. The strongest counter is the line 119 clause that a wrong stated check changes a named acceptance check.

**4. C-014 as an inherited spec gap, Medium. Conceded on the grade, not on existence.**
- I grepped the plan folder for "older", "ahead", "30 s", "rollback", "last accepted" and "last good". Neither rule appears in the plan or in `source.md`. They appear only in `merged-requirements.md:211`.
- SPEC line 17 says the requirements win "where the two differ", and differences are listed in section 12. A silent omission is not a listed difference. I did not read section 12, so that last point is UNVERIFIED.
- The acceptance block REQ-1099001 to 006 names neither rule, so the Missing branch ("named by the task, template or acceptance criteria") is weak. Medium, kept in the report as an upstream gap. It should not be dropped.

**5. C-011 and C-015 Drop. Both conceded, with verification.**
- C-011: `quality-gates.md:22` says "Final verification belongs to the executor: no status field, no checkbox, no verification-only task". The template exception needs a start state named by the source's `## Launch contexts` block. `source.md` has none. WP8 has no files. A residual note that no task runs ruff on touched files is at most a Note.
- C-015: the template says to write a block ID "nowhere else" than a `Covers:` line, so a verbatim block would fail the plan gate. The block is already in `source.md`.

**6. Other points.**
- "The 48 callers" is UNVERIFIED on my side. The advocate withdrew its wording, and the count is not needed for the grade.
- C-009 as Medium. I read Makefile lines 519-523. Check 11 scans only `src/superclaude/cli/` for names owned by `contracts/__init__.py`, so the "because" in PLAN line 97 is unsupported.
- The check itself still passes, and line 124 excludes an absent or weak check. Medium is right. I do not agree it is Blocking under the line 119 "false reason" clause, because no outcome of the named check changes.
- C-010 should be Note or Medium, merged with C-005. The memo carrier question (a `Budget` field or a parameter) is a detail of the same function.
- C-007 Medium agreed. `test_render.py:2421-2447` is a guard on `view.<name>` reads in `_framed_ledger`, and Task 15 (PLAN line 243) calls it "registers". Task 15's checks (lines 247-251) do not promise "no edit", so it is passable, though it needs an allow-list edit or a band passed in another way.

## Updated assessment of Variant 1

- Its code reading is accurate. I reproduced C-004, C-006, C-007, the two-marker count, the Makefile scan scope, the four early-return lines and the sweep-file figures.
- Grading is closer to the text than Variant 2's blanket Blocking, but not consistent. C-008 is graded Blocking after its own rebuttal. C-014 is Medium for being inherited. Both are inherited or overclaim cases.
- Its Round 2 withdrawals (C-005 "cannot pass alone", the "file count" wording) were the right ones.
- Its Round 1 weakness list asserted C-011 and C-015 are not plan defects. That is confirmed.

## New evidence

1. The real sweep file would exceed the 2 MiB cap at 100 worktrees before any progress is added (about 2.6 MB compact, package lists about 2.02 MB). SPEC step 2 matters in production, not only in Task 9's test.
2. No task says what happens to a worktree whose `progress` is `None`. Task 9's "no progress facts, byte-equal" wording means unread worktrees can silently drop out of the counts.
3. SPEC line 104 and WP1 (line 305) pin only "the `ledger-grammar-block` fenced text". The overclaim "every pattern" (PLAN line 45) is Task 2's own wording. That is why C-008 should be Medium.
4. `test_cli_contract.py:1110-1132` has comments on `asks`, `safety_net` and `ask_coverage` ("issue 980: added after the first twelve; the schema version stays 1"). Earlier additive keys were added by editing this test. The plan's "no edit to any existing test" (PLAN lines 111, 130) therefore contradicts the repo's own precedent for an additive key. C-004 is strong.
5. Plan activity: grep for "active" in Task 10 (lines 166-177) finds nothing. The spec-run clause in SPEC 4.1 step 5 (lines 166-167) is in no task. Task 7 (PLAN line 121) covers bound packages only. C-006 is confirmed.

## Concessions

- C-011 is invalid (Drop). C-015 is invalid (Drop). Both Variant 2 findings F3 and F8.
- C-003 was over-graded: Medium. `jsonschema` is a runtime dependency, and Task 2's AST check (line 54) forbids only `superclaude.cli`, skill scripts and the observer.
- C-014 was over-graded: Medium.
- C-008 is Medium. My Round 1 reason was wrong.
- C-004 and X-001 go to Variant 1. C-006 to C-010 exist as Variant 1 said.
- Of my eight findings, F3 and F8 are invalid. F4 and F7 are over-graded to Medium. F1, F2, F5 and F6 stand as Blocking.
- Variant 1's C-001 qualifier is right: the "cannot pass" half is conditional on fixture entry size.

## Per-point positions

| id | position | evidence | confidence |
|---|---|---|---|
| S-001 | V1 | V1 names the confirmed ids. V2 uses the post-execution "Drift 8" taxonomy on a pre-execution card; its omitted table is the orchestrator's `card_note`. | 55 |
| S-002 | V1 | Per-finding grading matches grading text line 119. V2 blocked C-011 and C-015, which are invalid. V1 over-graded C-008. | 65 |
| S-003 | V1 | Code citations (test_cli_contract, test_render, ledger.md, Makefile) are what make F1, F6, F7 checkable. | 62 |
| C-001 | MERGE | SPEC 203-205, PLAN 90, 95, 158-159. My measure of the live file. V2's old-key point is added. | 85 |
| C-002 | MERGE | SPEC 306 against PLAN 153 and 161. Both cards agree. | 82 |
| C-003 | MERGE | PLAN 45 against 90, SPEC 76. No named check fails. | 60 |
| C-004 | V1 | `test_cli_contract.py:1110-1132`; PLAN 111, 130, 158; precedent in lines 1126-1128. | 85 |
| C-005 | V1 | `probes.py:1411, 1416, 1421, 1427`; PLAN 106 and 114; no None rule in the plan. Narrowed to the early-return half. | 55 |
| C-006 | V1 | SPEC 166-167; PLAN 121; Task 10 has no activity clause. | 80 |
| C-007 | V1 | `test_render.py:2421-2447`; PLAN 243 and 247-251; Medium. | 68 |
| C-008 | V2 on the grade (Medium); V1 on existence | Two markers (`ledger.md:92,100`). SPEC 104 pins the same scope. | 55 |
| C-009 | V1 | Makefile 519-523. Check 11 cannot see `contracts/progress.py` constants. | 62 |
| C-010 | V1 | `_read_worktree(path, budget)` has no memo slot (`probes.py:1402`). Trivial fix. | 62 |
| C-011 | NEITHER | `quality-gates.md:22`; template says final verification is executor-owned; no Launch contexts block. | 75 |
| C-012 | V2 | SPEC 138 lists the locator reads; PLAN 137 and 143 allow bound-package reads only. | 66 |
| C-013 | V2 | PLAN 45 (`parse_ledger(text)`) and 50 ("open 2"); total only in Task 3 (line 60). | 78 |
| C-014 | V2 on existence, Medium | Rules only in `merged-requirements.md:211`; absent from the plan and `source.md`. | 58 |
| C-015 | NEITHER | Template: block IDs on `Covers:` lines only. | 88 |
| X-001 | V1 | Same evidence as C-004. | 85 |
| X-002 | V1 (narrowed) | Same evidence as C-005; I agree on grade, not on framing. | 55 |
| X-003 | MERGE | Same as C-003; Medium. | 60 |
| X-004 | V1 | V2's fix would fail the plan gate. | 88 |

## Final grade proposal

| point id | grade | reason |
|---|---|---|
| C-001 | Blocking | SPEC 4.6 step 2 (shrink `worktrees[].packages`) is built by no task. PLAN 158 forbids the old-key change it needs. |
| C-002 | Blocking | SPEC 306 requires a recorded whole-sweep measurement inside 90 s; PLAN 153 and 161 time one function on a synthetic fixture with no pass line. |
| C-003 | Medium | PLAN 45 says stdlib only, PLAN 90 uses `jsonschema` and a schema file, SPEC 76 says "no I/O". No named check fails. |
| C-004 | Blocking | `test_cli_contract.py:1110-1132` pins 15 keys. A new `progress` key breaks it. No task edits the file. |
| C-005 | Blocking | No task creates an unknown row for an unread worktree with `progress` None. The hook at line 1429 skips four exits (borderline, 55). |
| C-006 | Blocking | The spec-run activity clause is in no task, so a brainstorm-only worktree is not active (REQ-1099001, 002). |
| C-007 | Medium | The guard at `test_render.py:2421-2447` is misdescribed as "registers". Passable through an allow-list edit or another route for the band. |
| C-008 | Medium | The pin test reaches 2 of 7 patterns. "Every" is an overclaim, and the check is passable. Scope inherited from the spec. |
| C-009 | Medium | The "because" in PLAN 97 is unsupported, since Check 11 cannot see `progress.py`. The named check itself is unaffected. |
| C-010 | Note | The memo has no stated carrier into `_read_worktree`, but a `Budget` field or a parameter fixes it. |
| C-011 | Drop | The template and gate bar a verification-only task, and no Launch contexts block exists. |
| C-012 | Blocking | Task 7's locator must read candidate packages. Task 8's allow-list allows bound-package reads only. |
| C-013 | Blocking | A ledger-only `parse_ledger(text)` cannot count an untouched task, so "open 2" cannot pass as declared. |
| C-014 | Medium | The time rules exist only in `merged-requirements.md:211`. Missing from the spec and the plan, and named by no acceptance item. |
| C-015 | Drop | A verbatim block would fail `quality-gates.md:30`. The block is already carried in `source.md`. |

Pairs to merge in the final report:
- C-004 with X-001, C-005 with X-002, C-003 with X-003, and C-015 with X-004. These are the same issue counted twice in the debate.
- C-005 with C-010: both concern how `read_progress_inputs` is reached from `_read_worktree`. Keep the Blocking grade for the hook half and a Note for the memo half.
- C-001 and C-002 are already merged across the cards. C-008 and C-013 are separate defects in the same task.

## Shared assumptions

- **A-001: ACCEPT.** I opened PLAN lines 1-36, 38-61, 62-84, 84-97, 98-145, 145-165, 166-176, 208-251, 255-267 and the SPEC ranges 12-19, 136-193, 194-205, 295-314. The quotes and the code ranges (`probes.py:1402-1443`, `test_cli_contract.py:1106-1145`, `test_render.py:2418-2448`, `ledger.md:86-110`, Makefile 514-526) match. The package folder is untracked, so no earlier snapshot exists to diff against.
- **A-002: QUALIFY.** The spec's figure is accurate (my measure: about 22 KB per worktree with default separators). The conclusion that Task 9 cannot pass without step 2 holds for realistic ids and fails for short fixture ids. The missing step stands regardless, and in production the sweep file already exceeds 2 MiB at 100 worktrees.
- **A-004: QUALIFY.** The rule is right as a default, but the text has more branches. These are the line 119 "stated reason false or unsupported" branch, the line 122 Medium-to-Blocking lift, and the line 124 Broken plan check with its exclusions (absent check, check a wrong implementation could pass, expected value tied to an open spec choice). "Something named rests on it" decides Medium versus Note (line 120). Read literally, "correcting the text would change a named check" would make almost every wording fix Blocking, and C-003, C-007, C-009 and C-008 show why that is too broad.

Not verified: SPEC section 12, the full test table of `merged-requirements.md`, `reviewer-spec.md:39`, the "48 callers" count, any real sweep timing, and whether a Task 9 fixture with realistic ids would in fact fail (I computed it; I did not run a fixture).
