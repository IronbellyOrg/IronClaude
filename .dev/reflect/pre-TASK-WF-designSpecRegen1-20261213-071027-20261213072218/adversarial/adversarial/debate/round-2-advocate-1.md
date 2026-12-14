# Round 2 advocate statement: Variant 1 (analyzer card, 7 findings), rebuttal

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1319` unless they start with `/`. Short names as in Round 1: "Plan" = `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md`; "Source" = `source.md` in that folder; "MR" = `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`; "REF" = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`; "Test file" = `tests/skills/test_workflow_remediation.py`. Every line cited below was read in this round (REF 57-68 and 78-95, Plan 1-40, 75-86, 100-142, 165-195, 262-317, Source 134-137 and 253, MR 214-217, 238-243, 280-283, 300-303, Test file 1150-1180, and the Depends-on lines of the whole Plan).

## Response to criticisms

**Weakness 1: "F3 is labelled `missing-requirement` while the body concedes it is covered."**
Conceded on the label. The card's own text says "Task 12 says 'apply MR sections 4.3 and 6', so the edit is covered by reference" (`variant-1-original.md` F3), so the category `missing-requirement` is wrong. The right category is a covered-by-reference edit with no enumeration and no pin. I do not concede the grade. My Round 1 table already graded C-005 Medium on the ground "covered by reference, so not Missing; no check catches it, so more than a Note", and the other advocate reaches the same grade. New counter-evidence that the by-reference cover is weak: the same pointer is wrong at another place. Task 12 says "apply MR sections 4.3 and 6", and MR section 6 says "REF section 5 `:83` unchanged" (MR:302), while Plan:187 and Source:253 rewrite line 83. A literal executor of "MR section 6 word for word" would therefore leave line 83 alone. So the pointer cannot be trusted to carry lines 90 and 91 either, and MR:282 lists `:90`, `:91` but not `:83`, which shows MR's own line list is not reliable. An enumerated edit is what protects those lines.

**Weakness 2: "F4 is weaker than graded."**
Conceded in Round 1 and again here: Note. Two more facts support the other advocate. Plan:173 gives the file range "reviser brief lines 59-67" and requires the Medium brief to use "the text of MR section 4.2 word for word"; MR:242 (`:67` Output: "one line per id in the brief") sits in MR 4.2 next to the brief text (MR:241) and the fix-map check (MR:243), and Task 11 names that check. REF:67 as it stands ("one line per blocking id", read at REF:67) stays true for the blocking pass. One precision I keep: Plan:173 says "apply MR section 6", and MR section 6 does not list `:67` (MR:282 lists 3, 19, 23, 28, 31, 57, 66, 84, 88, 93, 90, 91). So `:67` is reachable only through the 4.2 pointer. That makes it a stale-wording Note, not a defect nothing reaches.

**Weakness 3: "F5 relies on an execution model Variant 1 does not state."**
Partly conceded, partly rebutted.
- Conceded: the card did not say which model it used, and under strict numeric order (18 before 21) the bullet passes. I should have stated the model.
- Rebutted with evidence from the plan's own Depends-on lines (I read all 19 of them). They form a graph and not a chain: Task 4 has no Depends line, Task 5 depends on Task 2 (Plan:92), Task 7 depends on Task 1 only (Plan:117), Task 3 on Task 2 (Plan:66), Task 10 on 3, 5, 6 (Plan:156), Task 18 on Task 4 only (Plan:267). If the plan meant numeric order, none of those lines would be needed. A plan that declares a graph has to be read as a graph: Task 7 could run before Tasks 5 and 6, and Task 18 could run after Task 21. In that reading Task 21 (Plan:308, nine dependencies, none reaching Task 18: 8, 9, 10, 12, 13, 14, 15, 19, 20 lead to 11, 16, 17, 14, 4, and not 18) runs `tests/skills/test_worker_contract.py` (Plan:313) before the O8 text it needs exists.
- The grade stays Medium (a missing edge, one added word cures it, no named check changes). I agree with the other advocate's fix (add Task 18 to Task 21's Depends on). I do not think the plan needs a sentence stating the execution model: the Depends lines already are the model.

**Weakness 4: "Variant 1 uses MR as authority for lines 90 and 91 but misses that MR contradicts the spec on line 83."**
Conceded as a miss in the card (it was in my Round 1 concessions). The consistency charge does not hold, and this round shows why. MR is not uniformly stale: on lines 90 and 91 MR:303, MR:216 and Source step 9 (Source:136) all say the same thing, so MR binds there. On line 83 MR disagrees with itself: MR:302 says line 83 is "unchanged", but MR:216 lists `REF:83,88,90,91` as the four lines that carry the repeat rule, and MR:282 omits 83. Source:253 (final per Plan:19) says line 83 is rewritten. So the rule "MR binds where it agrees with Source" (my A-003 QUALIFY) is applied the same way on both lines. I accept the other advocate's A-003 qualification, which says the same.

**Weakness 5: "F2 gives no fix direction."**
Conceded for the card. I accept the other advocate's two fixes and add one precision on Task 6.
- Task 19 bullet 3 (Plan:287): drop it, or reword it to "the dispositions are written in task 21". Task 21's last bullet (Plan:316) already requires `pr-notes.md` to hold every listed item, and Plan:310 lists the dispositions as the first item.
- Task 6 bullets 1 and 2 (Plan:109-110): remove them and let Task 8 carry them. Task 8's bullet 2 (Plan:136) already holds the CLI, no-write and inconsistent-state tests "including the old-package case with `regenerations: 3`", and its bullet 3 (Plan:137) runs `-k "test_route or cli or reader or package"`. Nothing is lost. The alternative (name the helpers so Task 2 can call them directly) is larger and rewrites Task 2. Task 6 keeps its `cmp` bullet (Plan:111) and can add "the module imports and `-k test_route` is not made worse", which Task 7 shows is passable (Plan:122).

**Their grading proposals.**
- C-005 Medium: agreed. C-006 Note: agreed (my own Round 1 table already said Note). C-007 Medium: agreed grade, see Weakness 3 for the model point. C-010 Note: agreed, no plan fix. X-001 Medium: agreed grade, I differ on the shape of the finding (below).
- Their C-001/C-002 "winner" notes: accepted. Their statement that the brief's "MR line 301" is at line 302: confirmed, MR:302.

## Updated assessment per point

| id | grade | fix |
|---|---|---|
| C-005 | Medium (widened, see X-001) | In Task 12 (Plan:187) name REF lines 90 and 91 beside line 88, and give the wording: the link flags repeat only when the final package is the regenerated package itself (MR:303, Source:136). Add one Task 4 pin that fails if a sentence of section 5 or 6 still tells the caller to repeat `--supersedes <old-id> --route regenerate --finding-counts` unconditionally. Relabel the category: not `missing-requirement`. |
| C-006 | Note | None required. Optionally add "REF line 67" to Task 11's file list. |
| C-007 | Medium | Add Task 18 to Task 21's `Depends on` (Plan:308). |
| C-010 | Note, and not a plan defect | No plan change. Put it in the report's limits section as an audit-instrument note (coverage inventory skips Source:243 and half of Source:247; the plan covers both in Tasks 3, 10, 11, 15). |
| X-001 | Medium, merged with C-005 as one finding on "unconditional repeat of the link flags" (REF 83 last sentence, 90, 91) | See below. |

### X-001: decision

Is "REF line 83 is rewritten by task 12 but with no replacement wording and its last sentence stays false" the right defect statement? Yes, with two precisions.

What I read:
- REF:83 has two parts the new rule touches. Part one: "so the counter is on the new package when `route` reads it". Part two, the last sentence: "The final verdict call of section 6 repeats these flags unchanged (the counter comes from the superseded package, so a repeat writes the same value) and, on `escalate`, adds `--review-fail --open-blockers <id,id,...>`."
- Plan:187 (Task 12) names only part one for line 83: it "no longer says the counter is on the new package 'when `route` reads it' (`route` does not read `regenerations`; it stays for audit)". It gives verbatim text for line 84 and for the line 93 trigger, and an exact replacement description for line 88. For line 83 it gives no replacement wording. Task 12 says nothing about the last sentence of line 83, or about lines 90 and 91.
- Plan:79 (Task 4) rewrites the pin at Test file 1158-1169 "to the rewritten sentences of task 12". For line 83 there is no sentence to pin, so the Task 4 pin can only become an absence check on the part-one clause (Test file:1166). The part-two sentence is not pinned either way: the only pin on the repeat idea, Test file:1168 ("repeats the link flags unchanged"), reads section 6 only, so it covers line 88 and not line 83 (whose words are "repeats these flags unchanged").
- Source:136 (step 9): the link flags repeat "only when the final package is the regenerated package itself (they would overwrite `remediation_route` and `supersedes` of a placed package, `:644-652`)". After that rule, the part-two sentence of line 83 is false for any later placed package. Source:253 says lines 83 and 88 keep sentences "the new rule makes false (the counter is read by `route`; the final `mark` always repeats the link flags)" and that the protocol-text task "rewrites both lines". The second false sentence ("always repeats") is literally the part-two sentence of line 83.
- Precision 1: Task 12 does give the intent for part one ("`route` does not read `regenerations`; it stays for audit"). So "no replacement wording" is true in the sense that there is no sentence to copy, unlike lines 84 and 93, not in the sense that nothing is said.
- Precision 2: the defect is not only line 83. The unconditional "repeat" appears on four REF lines, 83, 88, 90 and 91, and MR:216 itself lists exactly `REF:83,88,90,91`. Task 12 reaches 88 fully, 83 in part, and 90 and 91 not at all. That is one defect, with one repair: enumerate all four lines in Task 12 and pin the new condition once.

Grade, by the grading rule:
- Blocking only if correcting it changes a named decision, acceptance check or number the plan rests on, or a required deliverable is absent, or there is a safety harm. None applies:
  - No named check changes. Task 12's acceptance (Plan:191) says "the rewritten pins of task 4 for lines 83, 88 and the stop definition pass". That passes whether or not the part-two sentence is fixed, because no pin reads it. Adding wording adds a check; it does not alter one the plan rests on.
  - No deliverable is absent. Source:253 requires lines 83 and 88 to be rewritten, and Task 12 rewrites both.
  - The harm is in protocol text read by a later worker, and it is the same exposure as C-005 (REF 90 and 91). Both advocates grade C-005 Medium. The same grade has to follow for the same exposure.
- Not a Note: this is more than wording. A literal reader of line 83 or 90 or 91 on a later placed package writes the regenerate link flags over `remediation_route` and `supersedes` (`remediate.py:644-652`, MR:216), and no test fails.
- So Medium. Neither card needs to be Blocking on it, and no plan task, number or check needs to change except the one added enumeration and pin.

MR vs Source on line 83: the plan follows Source (Plan:19), MR:302 is the stale statement, and it contradicts MR:216 and MR:282. That is not a plan defect. An optional one-line note in Task 12 ("Source:253 overrides MR:302 for line 83") is harmless but not needed, since Task 12 already says line 83 changes.

## Remaining disagreements

- Grades: none. Both advocates now grade C-001 and C-002 Blocking, C-003 and C-004 not defects, C-005 Medium, C-006 Note, C-007 Medium, C-008 and C-009 Note, C-010 Note and not a plan defect, X-001 Medium.
- Fix: three small differences.
  1. X-001 shape. The other advocate keeps X-001 as its own finding and asks the plan to say that Source overrides MR. I propose one merged finding with C-005 (REF 83 last sentence, 90, 91) because the repair is one enumeration and one pin. If the panel keeps two findings, both stay Medium. With ten Medium findings needed to trigger a regeneration at a first review, one or two more Mediums cannot change a route, so this is about report clarity only.
  2. C-007 basis. They say it is a defect only under a graph order and ask the plan to state the model. I say the plan's Depends lines already declare a graph (evidence above), so no extra sentence is needed. Same grade, same one-word fix.
  3. C-005 label. They accept that `missing-requirement` is the wrong label. I agree. The merged finding should use another category.

## New evidence

1. MR:216 lists the four REF lines that carry the repeat rule as `REF:83,88,90,91`, while MR:282 omits 83 and MR:302 says 83 is "unchanged". So MR is internally inconsistent on line 83, which makes the Source the only consistent authority and shows that "apply MR section 6" is an unreliable pointer for line lists. Not in Round 1.
2. Source:136 (step 9) is the spec-level statement of the rule for lines 83 (last sentence), 88, 90 and 91; Round 1 cited MR for it and not Source.
3. The pin at Test file:1168 asserts "repeats the link flags unchanged" in section 6 only (`sec6`, split at Test file:1167). Line 83 sits in section 5 and uses different words ("repeats these flags unchanged"), so no pin reads it. Confirmed by reading the test, not inferred.
4. Task 12 gives verbatim text for line 84 and the line 93 trigger but only a negative constraint for line 83; Task 4's pin for line 83 therefore has no wording to pin (Plan:79, :187).
5. The Depends-on lines of the whole plan are a graph, not a chain (Task 4 has none; Task 7 depends on Task 1 only; Task 18 on Task 4 only). This answers the execution-model objection to C-007.
6. Task 8's acceptance (Plan:136-137) already holds every Task 6 check that cannot pass at Task 6, so relocating Task 6 bullets 1 and 2 loses nothing; and Task 21's last bullet (Plan:316) already holds the Task 19 `pr-notes.md` check.
7. `-k "test_route"` (Plan:122) does not select the CLI tests such as `test_cli_route_validates_the_package` (the string "test_route" is not in "test_cli_route_..."), which is how Task 7 avoids the same trap that Task 6 falls into. I read this from the test names in Plan:55; I did not run pytest.
