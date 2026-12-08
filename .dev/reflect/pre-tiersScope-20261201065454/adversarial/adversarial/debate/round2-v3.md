## Rebuttal: Variant 3 (opus:refactorer)

Citation key: **P** is the plan `.dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/TASK-WF-tiersScope-20261201-064958.md`; **S** is `source.md` in the same folder; **test** is `tests/skills/test_model_alias_policy.py`; **docs** is `docs/reference/model-aliases.md`. All paths are relative to the repo root `/home/coder/workspaces/worktrees/IronClaude/issue-916`.

What I read for this round (2026-12-01): the three Round 1 statements, `round2-v1.md`, `round2-v2.md`, the transcript, `diff-analysis.md`, `variant-3-original.md`, P and S. I checked these live files myself with Read, Grep and Glob: test lines 110-204 and 315-331; docs lines 1-55, plus Grep hits on lines 12, 43 and 140; `src/superclaude/skills/sc-reflect-protocol/SKILL.md` lines 342-345, 629-658 and 1215-1244, plus a Grep for the calibrator; `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md` lines 128-147; `src/superclaude/skills/sc-implement-protocol/refs/retry.md` lines 183-191, plus a Grep for the 12 names; `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` lines 410-416; `.dev/issues/916/sweep-callers.sh`; `.dev/reflect/pre-tiersScope-20261201065454/artifacts/calibration.yaml`; `coverage-matrix.md` rows 28-29; `src/superclaude/agents/README.md:1-3`; a Grep for "Sonnet" in the cleanup-audit skill and command; and a Glob of `plugins/superclaude/agents/*`. I ran no tests and no shell commands. I changed only this file.

### Response to Criticisms

1. **C-002 (my F7, README exclusion). I concede the reasoning and move the grade from Note to Medium.**
   - *The case for Note (V1), at its strongest.* No plugin README exists: the Glob of `plugins/superclaude/agents/*` shows 22 `.md` files plus `__init__.py` and no README. The source README starts with the heading "# SuperClaude Agents" (`src/superclaude/agents/README.md:1`), so `_frontmatter_value` returns None (test:124-125). The README a person would plausibly add is an index of the same kind, and None equals None, so that README passes.
   - *What I concede.* F7 said the outcome was certain ("a future one would compare 'no model line' with the source README's 'no model line'"). It is not. `_frontmatter_value` (test:122-131) returns any `model:` value found inside a `---` block, so a plugin README that carries such a block fails the plan's test. F7 also missed a second way to fail: P:91 fails any plugin file "whose source is missing", so a plugin README would also fail if the source README were ever removed. V2 and V1 are right that the reasoning was conditional.
   - *Why Medium and not Note.* Under the grade rule, Note means form only. The clause the plan drops ("README excluded", S:16) decides which files the test checks, and that is the test's behaviour, not its form. Nothing named rests on it today, so it is not Blocking.
   - *Consistency with C-008.* I grade C-008 (no guard against an empty folder) Medium, and it is the same kind of gap: a test-input boundary that passes today and misbehaves only on an input that does not exist yet. The grade rule has no rule that a hypothetical input makes a finding Note. If C-002 were Note, C-008 would have to be Note too, and all three advocates grade C-008 Medium. C-002 is the milder of the two, since it would fail loudly and name the file while C-008 would pass silently, so it sits at the low end of Medium.
   - *Fix.* Add one clause matching the sibling test's `path.name != "README.md"` (test:196), whose docstring gives the reason: "``README.md`` is an index, not an agent" (test:191).

2. **C-007 (my F5, developer guide line 414). I concede: Note, not Medium.**
   - The file is under `docs/developer-guide/`, which neither S:25 nor P:21 lets the executor edit. A plan cannot be faulted for keeping to the spec's own edit list.
   - Line 414 was wrong in two ways before this plan:
     - Ordinary agents may already name a gateway ID (`_model_allowed`, test:159-161).
     - Its example `claude-gw-tier3` is none of the worker pins. Docs:43 lists `claude-gw-tier2b`, `claude-gw-tier2` and `claude-gw-tier1b`.
   - This is also why C-007 and C-004 get different grades. The C-004 files (`tiers.md` and the cleanup-audit texts) are under `src/superclaude/`, which S:25 permits and P:21 narrows away, so the plan's narrowing causes C-004's gap. Nothing in the plan causes C-007's.
   - Keep it as a follow-up Note for the owner: one line in the pull request or a backlog issue.

3. **C-006 (my F2, docs lines 39 and 45). I concede line 45; line 39 alone carries the Medium.**
   - *Line 45.* It sits under "### Allow-list" (docs:41). It follows "`OWNER_MODEL_PINS` keeps `auggie-reviewer` and `eval-suite-author` at exactly `opus` … `sc-bare-review` keeps `sonnet`." In that place, "No production model field changes here" most naturally refers to those allow-list entries. The plan leaves all three alone (P:19), so the sentence stays true. I drop line 45 from the finding; at most it is a reminder to reread it during Task 8.
   - *Line 39.* It says "… cleanup-audit pin and issue-chain alias guards remain unchanged." Task 3 changes that guard's assertion and docstring (P:49; test:323-325). At its strongest, the other reading is that "remain unchanged" means "still exist". Read literally, though, the sentence is false after Task 3. P:104 sends the executor to lines 3, 33, 50 and 194 only, so nobody is pointed at line 39.
   - *Fix.* Add line 39 to Task 8's reading list. The grade stays Medium.

4. **C-004 (my F3) undercounts the cleanup-audit texts. I concede.**
   - A live Grep for "Sonnet" finds 8 lines in 3 files:
     - `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68, :95, :114`
     - `src/superclaude/skills/sc-cleanup-audit-protocol/templates/final-report.md:77, :78, :79`
     - `src/superclaude/commands/cleanup-audit.md:46, :56`
   - The card said "three" and named 68, 95 and `cleanup-audit.md:46`. My Round 1 statement added :114 and `final-report.md:77-79` but still missed `cleanup-audit.md:56`. The merged finding should list all eight.
   - The grade stays Medium, for three reasons:
     - The lines are out of date rather than plainly false. When the page was checked, tier 1b's first model was a Sonnet model: docs:140 records the parent on `claude-sonnet-5-5` under `TIER tier1b: T1bModel01`.
     - The guard checks only for "Haiku" (test:330), so it stays green while the texts are wrong.
     - All eight lines are under `src/superclaude/`, inside S:25.

5. **C-013 (my F9). I confirm "adapt, not rerun", and the concession is wider than I said in Round 1.**
   - `sweep-callers.sh:2` lists the 32 agents that were moved to `inherit` (`backend-architect` … `rf-team-lead`), not the 12. So F9's claim that it "already runs the same per-name sweep" is wrong on the names as well as on:
     - the folders: line 4 searches skills and commands only, reads `*.md` files only, and needs `subagent_type` or `agent` within 12 characters before the name;
     - the filter: line 5 keeps only hits with "model" on the same line;
     - the fixed `cd` on line 1.
   - What survives is a regex pattern to copy. It stays a Note.

6. **C-003 (my F8). I confirm Note.**
   - A Grep of `retry.md` for all 12 names finds 0 matches.
   - Lines 187 and 189 are the adviser's "Launch alias" rule and the advice-file header (`retry.md:187, :189`). S:17 itself says they are for `implement-retry-adviser`, "not one of the 12".
   - P:28's sweep covers `src/superclaude/skills`, which contains the file.
   - So the re-check is done in substance but not recorded. Fix: Task 1 records that lines 187 and 189 were read and launch only the adviser. It is not Blocking (Missing), because no part of the migration would change.

7. **S-001 and S-003. My concessions stand.**
   - *S-001.* The merged verdict line takes V2's form, "FAIL", and rests on C-001 alone, the only Blocking finding left after Round 2.
   - *S-003.* Every finding in the merged card gets V2's "What changes if corrected" field. Where a grade is Decision, the card also names the affected check, as V3's F1 does with its "Affected action" label (for C-001, the Task 8 acceptance grep).

8. **A-003 (asked in the brief). I confirm REJECT, Medium, and refine the finding.** Both other advocates now agree. The merged finding should name `refs/reflection-rubric.md:139` as well, as the same rule in a second place, not as a second caller. Details are in Shared Assumptions below.

### Updated Assessment of Variants 1 and 2

**V1 (Round 2).**
- *Strongest case.* Its concessions are exact, and its part-by-part test of the Task 8 pattern (round2-v1.md, response 3) is the clearest record of C-001. Its reading of §11.3 and of the rubric copy is accurate.
- *Where I agree.* C-001 Blocking (Decision); C-004 put down to the plan's narrowing; C-005 with no claim that anything fails; C-007 Note; C-009, C-010 and C-011 Reject; C-012 DROP; A-002 QUALIFY; A-003 REJECT at Medium.
- *Where I disagree: C-002.* V1 keeps Note. Yet V1 itself calls Medium "the tenable ceiling" and accepts that a README with `model:` frontmatter would fail. Its reason for Note is that the input is hypothetical, and that reason is not in the grade rule. Applied evenly, it would also make C-008 a Note, and V1 grades C-008 Medium.
- *Minor fact.* V1 says the plugin folder has "21 `.md` files and `__init__.py`". My Glob shows 22 `.md` files plus `__init__.py`: the 20 copies in Task 6, plus `workflow-reviser.md` and `implement-retry-adviser.md`. That matches P:81 and P:128 and does not affect V1's argument.

**V2 (Round 2).**
- *Strongest case.* V2 withdrew both of its Blocking grades because of the evidence, not under pressure. It reads C-002 correctly as an input boundary, so substance rather than form, and I now take its grade. It is also right that I stated the None-equals-None reasoning as if it always held.
- *Where I agree.* C-002 Medium; C-003 Note; C-006 resting on line 39; C-007 Note; C-013 as "adapt"; A-002 QUALIFY; A-003 REJECT at Medium with its UNVERIFIED limits.
- *Small differences.*
  - *X-002.* V2 says DROP and V1 says MERGE into C-005. Both reach the same result: the claim that the plan says "behaviour does not change" is rejected, because the sentence is at S:7 and the plan has none. The underlying risk lives in C-005. I record MERGE so that the reason for the rejection stays with C-005.
  - *C-012.* V2 keeps it as resolved history. I prefer to move it to the "rejected or not carried" list. INF-019 already settles it (`coverage-matrix.md:29`), and it concerns the review's own record, not the plan.

**V3 after Round 2 (my own card).**
- *What stands.* C-001 Blocking (Decision). C-004, C-006 (line 39 only), C-008 and C-005 (as a caveat about the spec's premise) at Medium. C-002 at Medium now that its reasoning is corrected. C-003, C-007 and C-013 as Notes.
- *What needed correcting.* The F7 reasoning, the F5 grade, line 45 in F2, the count in F3, and F9's claim that the script was "the same" sweep.

### New Evidence (not in Round 1)

1. **The plan's own standard covers §11.3.**
   - P:28 names §7.1 as a known caller that passes a per-call model. §7.1 is a table of model classes the reviewers rotate through (`sc-reflect-protocol/SKILL.md:639-645`), not a literal `model:` value.
   - §11.3 is the same kind of text for `confidence-calibrator`: a model class computed by a rule (`SKILL.md:1223-1232`).
   - If §7.1 counts as a caller, so does §11.3.
2. **The calibrator's model is picked the same way as a reviewer's.** `SKILL.md:344` (shadow-mode step 5) says "Apply the Fable and Tier 0 filter to the calibrator pick as to every reviewer." So the calibrator gets a model picked for each run, on the same footing as the reviewers. That line does not contain the name `confidence-calibrator`, so a sweep keyed to agent names cannot find it.
3. **The rubric holds a copy of the rule.** `refs/reflection-rubric.md:131-145` repeats the rule; line 139 is its `LET calibrator_model_class` line, and line 135 introduces it as "verbatim from spec lines 889-898". Line 133 names `confidence-calibrator` and "model class" on the same line. This is the same caller as §11.3, not a second one.
4. **This run shows the rule at work.**
   - The reviewer classes were sonnet, haiku and opus (`calibration.yaml:10, :17, :24`). No Claude class was left for the calibrator, so the run logged `calibrator_diversity: degraded` with the comment "calibrators ran as opus" (`calibration.yaml:30`).
   - `confidence-calibrator.md:6` says `model: sonnet`, so the class used was not the agent file's.
   - Whether opus was passed as an Agent-call `model` or set for the whole session is UNVERIFIED.
5. **How a non-alias class is launched is not shown.** Developer guide:414 says "The Agent call's `model` parameter accepts aliases only and overrides the frontmatter". That supports the override. But the class set at `SKILL.md:1227` includes `qwen`, `kimi` and `deepseek`, which are not aliases, so how a calibrator of one of those classes would be started is not shown (UNVERIFIED).
6. **Full count of the cleanup-audit texts:** 8 lines in 3 files (criticism 4).
7. **The part-1 sweep script names the wrong agents.** `sweep-callers.sh:2` lists the 32 `inherit` agents, not the 12.
8. **Line 414 was already out of date.** Its example `claude-gw-tier3` matches no worker pin (docs:43), more evidence that the line was stale before this plan.
9. **A second way a plugin README would fail.** P:91 also fails a plugin file "whose source is missing".
10. **The plugin folder today.** It holds 22 `.md` files plus `__init__.py` and no README (Glob).

### Shared Assumptions (final: A-001, A-002, A-003 ACCEPT/REJECT/QUALIFY + reason)

- **A-001: ACCEPT (unchanged).**
  - The Task 8 grep (P:107) is the plan's only mechanical proof that the sentences were rewritten, and it cannot match live docs:50 ("waiting for issue #932"). The grade rule counts a change to an acceptance check as Decision.
  - The task naming line 50 (P:104) makes a miss less likely, but it does not make the check able to catch one.
  - Merged into C-001 so it is not counted twice.
- **A-002: QUALIFY (unchanged).** The re-check is done in substance but not recorded:
  - `retry.md` lies inside the sweep's folders (P:28) and has 0 hits for the 12 names.
  - Lines 187 and 189 launch only the adviser (S:17).
  - The plan leaves no record that they were read.
  - Note, merged into C-003.
- **A-003: REJECT (unchanged), Medium.**
  - *Why the assumption fails.* The plan names §7.1 as a known caller, and that section is a rotation table. §11.3 is the same kind of computed per-call model choice, for `confidence-calibrator`, one of the 12 (S:14; `confidence-calibrator.md:6`). Neither S:17 nor P:28 names it (New Evidence 1 to 4).
  - *What the merged finding should cite:*
    - `src/superclaude/skills/sc-reflect-protocol/SKILL.md` §11.3, lines 1219-1233, as the required read;
    - `src/superclaude/skills/sc-reflect-protocol/refs/reflection-rubric.md:139` (the rule at 131-145), in the same inventory entry, as a copy of the rule and not a second caller;
    - `SKILL.md:344`, the line that filters the calibrator's model pick;
    - `SKILL.md:619`, the agent-roster line that pairs the name with "calibrator-model".
  - *Proposed fix.* "Task 1 also reads and cites §11.3 and its copy at `refs/reflection-rubric.md:139`. It records that on the reflect path (Waves 1D and 3C) `confidence-calibrator` is started with a model class computed for each call, so tier 1b does not apply there, as for `reflect-reviewer`. A computed or distant model choice counts as a per-call model, not as 'none found'."
  - *Why Medium and not Blocking:*
    - The inventory is still delivered, so nothing required is absent in substance.
    - P:28 already warns that the list may be incomplete.
    - The spec's own list of known callers also leaves out §11.3, so the plan follows the spec here.
    - No later task or acceptance check reads the inventory's content; Tasks 2 to 10 depend on Task 1 only for order (P:37).
  - *UNVERIFIED.*
    - The literal Agent-call argument (New Evidence 4 and 5).
    - Whether the proximity filter keeps the hit. "model" sits on the same line as the name at `SKILL.md:619` and within two lines of it at 1221, so it probably does. Even so, the executor's judgement decides whether the entry becomes "none found".

### Final Per-Point Positions

"Reject" means no defect in the plan remains for that claim. A MERGE on an X or A row adds no second finding.

| Point | Superior treatment | Proposed merged grade | Disposition (KEEP/MERGE/DROP) | Changed since Round 1? (yes/no + why) |
|---|---|---|---|---|
| S-001 | V2's explicit verdict line; its basis comes from the merged grades: FAIL on C-001 | n.a. | MERGE | no: Round 1 already merged V2's form with V3's basis |
| S-002 | V3 (widest checked coverage, not raw count) | n.a. | KEEP | no |
| S-003 | merge V2+V3: V2's "What changes if corrected" on every finding, plus V3's "Affected action" naming the check behind each Decision grade | n.a. | MERGE | yes: Round 1 said V2 alone; the merged card should also name the check a Decision grade rests on |
| S-004 | V3 (complete card with a checked section; V1's card was cut off) | n.a. | KEEP | no |
| C-001 | merge V1+V3: V3's issue-anchored pattern `wait(s\|ing)? for \[?issue #?932`, V1's line-by-line explanation | Blocking (Decision) | MERGE | no |
| C-002 | V2's input-boundary reading, with the present-file facts from V1 and V3 | Medium | MERGE | yes: Note to Medium; F7's None-equals-None reasoning holds only for some READMEs (test:122-131, P:91); the dropped clause decides the test's scope, which is substance; consistent with C-008 |
| C-003 | merge V2+V3: the re-check is missing from the record; the substance is covered | Note | MERGE | no |
| C-004 | merge V1+V3: `tiers.md:68`, the 8 cleanup-audit lines and the Haiku-only guard (test:330); caused by P:21 narrowing S:25 | Medium | MERGE | no (grade); the evidence list grows from 3 lines to 8 |
| C-005 | merge V1+V3: the premise is the spec's (S:7); V1's point that plugin `workflow-reviser` users are exposed; no failure claimed, the outcome is UNVERIFIED | Medium | MERGE | no |
| C-006 | V3, line 39 only | Medium | KEEP | yes: line 45 dropped, since it stays true in its allow-list context (docs:41-45, P:19); grade unchanged |
| C-007 | merge V1+V3: V3's fact that the line is stale, V1's follow-up grade | Note | MERGE | yes: Medium to Note; the file is outside S:25 and P:21, and line 414 was stale before this plan (test:159-161, docs:43) |
| C-008 | V3 (non-empty guard; precedent `tests/agents/test_tavily_tool_parity.py:51`) | Medium | KEEP | no |
| C-009 | V3 (line 186 is the function's `def`; "directly after" is right) | Reject | DROP | no |
| C-010 | V3 (the plan uses the live line 194) | Reject | DROP | yes: Round 1 gave V1's point a Note; S:18 calls 150 the line "at the time of writing" and P:104 uses 194, so the plan has no defect |
| C-011 | V3 ("or other keys" is true) | Reject | DROP | no |
| C-012 | V2 (sole raiser; settled by INF-019, `coverage-matrix.md:29`) | Note | DROP | yes: Round 1 said KEEP; it is already settled and concerns the review's own record, not the plan; list it under "not carried" |
| C-013 | V3, as "adapt, not rerun" | Note | KEEP | no (grade); claim corrected: the names, folders and filter all differ (`sweep-callers.sh:1-5`) |
| X-001 | V3 (S:25 allows `src/superclaude/`; P:21 allows only `src/superclaude/agents/`) | Medium | MERGE (into C-004) | no |
| X-002 | V3 (the sentence is at S:7; the plan has no such sentence) | n.a.: V1's claim is rejected and the risk is carried by C-005 at Medium | MERGE (into C-005) | yes, grade cell only: Round 1 put Medium on the row; the row is a contradiction settled for V3, and its grade is C-005's |
| X-003 | V3 (line 186 is the `def`; the body ends at 198) | Reject | DROP | no |
| A-001 | merge V1+V3: ACCEPT | Blocking (Decision) | MERGE (into C-001) | yes, disposition only: KEEP to MERGE, so it is not counted twice |
| A-002 | merge V2+V3: QUALIFY | Note | MERGE (into C-003) | yes, disposition only: KEEP to MERGE; stance and grade unchanged |
| A-003 | V3: REJECT; the computed per-call class for `confidence-calibrator` in §11.3 | Medium | KEEP | no (stance or grade); refined: also name `refs/reflection-rubric.md:139` (copy of the rule), `SKILL.md:344` and `:619` |
