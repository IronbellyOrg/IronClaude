# Round 1 advocate for Variant 2 (qa card, haiku)

Plan = /home/coder/workspaces/worktrees/IronClaude/issue-950/.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-004017/TASK-WF-planWorkPackageW-20261201-004017.md
All plan and test lines below were re-read in this round.

## 1. Steelman of Variant 1

- V1 checked more than V2. It confirmed the S12 row, the blank line and the `**Answers and acks.**` anchors, the `-k liveness-cap-row` count of exactly two tests, and that the Task 6 forbidden words do not occur in the S13 Response cell. Those checks are the reason to trust the plan's anchors.
- V1 grades by the rule. A diff acceptance line that the executor can read as "the increment" is a wording defect, not a broken plan. Plan lines 40 and 55 both say "for this task" / "this task shows", and that qualifier supports V1's reading.
- V1's fix for C-002 is concrete: six test names, each containing its `-k` substring.
- V1 reports its own limit: it did not read the whole 3,800-line test module (confidence 0.8). V2 ran nothing and says so.

## 2. Strengths of Variant 2

- V2 is the only card to test the claim "the same run proves the S13 edit left both rules intact" (plan line 121) against the code. `_check_rule` (test lines 856-867) checks only that each phrase is a substring of the text, and that `ident` and `phrases[0]` share a line. It cannot detect a changed WC-7 line that still contains the checked phrase.
- V2 cites the source requirement. Plan line 20 says "byte for byte unchanged", and V2 quotes addendum line 281 for the same wording.
- V2 gives a fix: compare protected lines against a baseline, and call the pins "phrase checks".
- V2 does not invent a defect for the `-k` selectors. Plan lines 100, 111 and 124 name the selector substrings, which makes the test names obvious.
- V2's table severity is MEDIUM for both findings. The prose "Blocking (Decision)" is the orchestrator's note, not a grade V2 earned.

## 3. Critique of Variant 1

- V1 F1 contradicts itself. Its claim says Task 2's "no other line" "cannot be met as written". Its consequence then says "the executor can read it as the increment". If the line can be met by one reading, it is not unmeetable. If it cannot, the grading rule makes it Decision-class. V1 also gives F1 a title about "addendum 3.2" that does not match its body.
- V1 F2 contradicts itself the same way. It says a mis-named test "selects 0 tests, and pytest then exits 5, which fails the check". It then says "no acceptance check changes". That combination fits a Note better than Medium.
- V1 looked at `_check_rule` (its line 32 of "Checked, no defect") and did not test plan line 121 against it. It missed the overclaim that `_check_rule` cannot support.
- V1's "Checked, no defect" list is 9 lines long, so absence of a finding is partly a depth claim. Its 0.8 confidence says the module was not fully read.

## 4. Grades on the five diff points

### C-001 Cumulative diff in Tasks 1 and 2: Medium, confidence 0.6 (Blocking 0.4)
- Line 19 says nothing is committed and line 25 says the executor does not stage. A plain `git diff -U0` after Task 2 therefore shows Task 1's added line as well (compare lines 40 and 55).
- Line 55 says "this task shows exactly one modified line ... and no other line". Read literally against HEAD, that fails.
- Line 40 and line 55 both say "this task", and the check only has to hold for the increment. I concede V1's point that nothing the plan rests on changes. No decision, number or boundary moves if the check is reworded.
- I hold Medium. Blocking would need the literal reading to be the only one, and "this task" does not support that.

### C-002 Unnamed tests behind the `-k` selectors: Note, confidence 0.6 (Medium 0.35)
- The selectors `s13_placement`, `cap_sentence` and `s13_read_only` (lines 100, 111, 124) appear in the plan and match the helper names on lines 97, 108 and 121.
- `-k` matches test names, not helpers, so the executor must put the substring in each test name. The plan says "two tests" per task, and the selector is the only name given.
- A form-level gap in the plan text. V1's Medium is defensible if "a named selector must be satisfiable by construction" counts as a defect. I do not think it does.

### C-003 "proves ... intact" at line 121: Medium, confidence 0.6 (Note 0.35)
- Line 121 says the phrase checks prove the rules intact. `_check_rule` (lines 861-867) checks phrase presence and line placement only, so it proves less than line 20 requires.
- It is not Blocking. Byte preservation is covered elsewhere in the plan. Line 40 requires "no deleted line", line 55 requires a diff with only the inserted sentence, and line 126 limits `git diff --name-only` to two files, which excludes `launch-level-guard.sh`. Following the plan does not lose data or break a boundary.
- It is a real overclaim in a statement the executor would repeat in a report, and V1 missed it. So Medium, not Note.
- I withdraw "Blocking (Decision)" for this point.

### X-001 (C-001 grade conflict): V1 is closer. Medium, 0.6
- The "cannot be met as written" test applies only if the literal reading is the sole one. Lines 40 and 55 say "for this task", so it is not the sole one.
- V2's own table said MEDIUM, so the conflict is mostly with V2's prose label.

### X-002 (C-002: unnamed tests can break `-k` vs satisfiable): both true, grade Note, 0.6
- It is satisfiable when the executor uses the selector as a name substring, which the plan implies.
- It fails only if the executor ignores the selector. That is an execution error, not a plan defect.

## Summary
- Where I hold ground: C-003 is a real finding and V1 missed it (U-004, High). The fix is to reword line 121 to say the run proves the checked phrases are present, and to rely on the diff checks for byte preservation.
- Where I concede to V1: C-001 and C-002 do not reach Blocking. Both are wording-level issues the executor can resolve without changing any named decision.
- Net: no Blocking finding stands in either card under the grading rule. V2 adds one Medium that V1 lacks (C-003), and V1 adds the verification depth.
