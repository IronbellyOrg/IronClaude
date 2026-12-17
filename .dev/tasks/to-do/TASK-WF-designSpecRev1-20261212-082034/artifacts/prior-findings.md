```yaml
contract_version: 1.9.0
status: partial                      # four claims dropped by the evidence gate (see "Dropped claims"); a dropped claim forces partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.81          # mean of the three calibrated card scores (0.82, 0.78, 0.83), calibrator-derived
citations_total: 156                 # 50 report citations + 106 inferred-requirement rows
citations_revalidated: 156
citations_dropped: 4
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report: plan TASK-WF-designSpecRev1-20261212-065133 (UC-1, pre-execution review)

Verdict: **FAIL.** The plan has 2 open Blocking findings, 8 Medium findings and 16 Notes (blocking 2, label_high 3, medium 8, note 16). Only Blocking findings produce a FAIL, and they are the ones the workflow repair step acts on. With B <= 3, H <= 5 and M <= 9 the repair route the routing rule gives is `surgical` (an edited copy of the plan), with margins of 1, 2 and 1.

Citation shorthand used below, each a file in this checkout or the installed skills:

- P = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-065133/TASK-WF-designSpecRev1-20261212-065133.md` (the plan under review)
- S = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-065133/source.md` (the design the plan implements, with the binding section "Revision 1" from S:528 to the end)
- T = `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` (the task template)
- SK = `~/.claude/skills/sc-implement-protocol/SKILL.md` (the executor)
- QA = `~/.claude/skills/sc-implement-protocol/refs/qa.md`
- MW = `~/.claude/skills/sc-implement-protocol/refs/managed-workspace.md`
- RM = `~/.claude/skills/sc-workflow-protocol/refs/remediation.md`
- LG = `~/.claude/skills/sc-implement-protocol/refs/ledger.md`
- LP = `.dev/issues/1272/launch-prompt.md`

Full finding text, fixes (with the exact Edit strings) and every evidence line: `.dev/reflect/pre-designSpecRev1-20261212065451/adversarial/merged-output.md` (blocks B1, B2, M1 to M8, N1 to N16).

## How this review was done

- Tier 1 (one grounded reviewer) graded the plan 3 of 5, and the rubric escalated to Tier 2 (rule 4: the plan touches three domains). The Tier 1 check of the earlier review found 14 of its 15 findings resolved and 1 open.
- Tier 2 ran three reviewers (analyzer, qa, refactorer) on the legacy rotation; the shared review panel could not pin its models behind the gateway, so `t2_engine_effective` is `legacy`. Each card was graded blind by a calibrator (calibrated confidence 0.82, 0.78 and 0.83).
- The three cards were merged with the adversarial protocol (standard depth): 32 debate points, an invariant probe of 19 items, two scoring passes, base selection (variant 3, the refactorer card, scored 0.8519 against 0.7825 and 0.7769) and a merge.
- Limits that matter. The calibrator shares a model class with a reviewer (`calibrator_diversity: degraded`). The advocates and scorers of the debate share the session's model class, so their agreement (28 of 32 points graded alike) is weaker evidence than agreement across classes. All three reviewer self-reports of the underlying model are "unknown", and no finding rests on one. INV-002 (the archive-gate half of B1) and INV-011 (finding M8) came from the probe after the debate and were not tested by any advocate.
- Facts about the executor, read in this run: tasks run in document order, `Depends on:` lines are ignored (SK:97), and the run stops at the first task that does not complete (SK:154-156: "Only if complete (compliant, or non-compliant plus operator Ruling). Else STOP."). After the first `T<id>: start` line any change to the plan or the source stops the run with `E-PLAN-CHANGED` (MW:44). So every fix is a text edit made before Task 1 starts, and none moves a task.

## Blocking findings

### Finding B1: the file-time order check of Task 5 fails on a correct outcome and at the archive gate

- **Location:** P:108 (Task 5, second acceptance bullet); the report is completed later at P:211 (Task 12)
- **Mapped tasklist items:** Task 5 (`Covers:` REQ-1272001) and Task 12 (P:211)
- **Spec section:** the per-gate decision of Revision 1 (S:536), which lets each gate ship as the full form, a one-liner or NO ADOPTION
- **Grade:** Blocking (Decision): a named acceptance check of the plan fails on a correct outcome in two of the three outcomes the plan allows, and at the archive gate in the third. S:537 covers wording pins only, so this finding does not rest on it.
- **Evidence:** P:108 "the report's modification time is earlier than that of the skill file"; P:104 edits the skill file "in the form the brainstorm entry selects", and P:111 "the skill file is unchanged" for the one-liner and NO ADOPTION, so the report Task 5 has just filled is then the newer file. In the full form the check is true when Task 5 ends, but P:211 "Complete `.dev/issues/1272/eval-report.md`" makes the report the newer file again; QA:311 returns `issues` "when an AC is unmet at the end state", and `issues` at the archive gate stops the run with `E-ARCHIVE-BLOCKED` (MW:55, SK:50).
- **Fix:** Two Edit calls on Task 5. Delete the order clause from the decision-section bullet (P:108), and put it into the full-form bullet (P:109) with "when this task ends" and the saved log `./artifacts/t5-order.log` named as the evidence. The one-liner and NO ADOPTION outcomes are then judged by the unchanged-file bullet (P:111). No task is moved or renumbered. The exact Edit strings are in merged-output.md under B1.
- **Merged confidence:** 0.85 for the core (P:108 against P:111, graded by all three advocates); 0.70 for the archive-gate half (single source, the probe). The grade stays Blocking even if that half were refuted.

### Finding B2: the Grep of Task 3 and of Task 11 for `run-current` cannot pass while the same file holds the mutations

- **Location:** P:75 (Task 3, fourth acceptance bullet) and P:198 (Task 11, second acceptance bullet); the bodies are P:69 and P:194
- **Mapped tasklist items:** Task 3 (`Covers:` REQ-1272005) and Task 11 (REQ-1272005, REQ-1272007)
- **Spec section:** S:327 and S:512 (the token is banned in the detector source); S:329-330 (mutations M1 and M2 use the token)
- **Grade:** Blocking (Decision): a named acceptance check of Task 3 (which every later task of the kit rests on) and of Task 11 cannot pass as written without hiding the token.
- **Evidence:** P:75 "a Grep of `.dev/issues/1272/eval/replay.py` for `run-current` finds nothing"; P:69 puts "the six mutations M1 to M6" and the writer in that same file, while saying only "The detector source must not contain the token `run-current`"; S:329 M1 renames `run-current` to `lane-current` and S:330 M2 adds `run-current` to the corrected example, so the mutation code has to hold the token; S:327 "No detector contains the token `run-current`". P:198 words the same Grep ("a Grep shows the detectors hold no `run-current`") without naming a file, and P:194 builds the test module from "the detectors and mutations"; the repair therefore names the marker lines there too, so the copied module cannot be read as a whole-file Grep (the grade rests on the Task 3 half alone). A third trap: S:323 words the fifth detector as flagging a diff that adds `run-current`, so a worker who copies it literally breaks the check inside the detector region.
- **Fix:** Two Edit calls. Wrap the five detector functions between the marker lines `# BEGIN DETECTORS` and `# END DETECTORS`, let the mutations and the writer sit outside them, scope both Greps to the lines between the markers, and state that the id-read test of the fifth detector uses `--run`, `--id` and `run_id` only. The exact Edit strings are in merged-output.md under B2.
- **Merged confidence:** 0.60. The grade would fall to Medium only if a worker could pass P:75 as written without hiding the token, and P:69 gives no such way.

## Route

The rule of RM:19-21 gives `surgical` for this run: B = 2 is at most 3, H = 3 is at most 5 and M = 8 is at most 9. The margins are 1 on B, 2 on H and 1 on M (a ninth Medium is the last one inside; a tenth would give `regenerate`). A regenerate already ran for this source, so a breach would give `escalate`, not a second regenerate (RM:23).

Sensitivity: finding M1 was graded Medium, but one advocate held Blocking (the grade is contested). If a re-review graded M1 Blocking, B would be 3 and M 7: still `surgical`, with no margin left on B. H counts the three findings the Tier 1 card labels HIGH (B1, M1 and B2), whatever their grade (RM:12). The count was applied by hand from merged-output.md `## Counts`; the repair step must run `remediate.py route` on those counts (RM says to run the rule with the script).


## Medium findings (follow-up candidates, never repaired by the route)

Each row has a full block with evidence in `merged-output.md` under the same id.

| Id | Where | What is wrong | Merged confidence |
|---|---|---|---|
| M1 | Task 10 (P:178) and Task 12 (P:211) | Task 10 says it "never ends blocked for a missing go, so the tasks after it still run", but with the go unrecorded Task 8 ends blocked (P:150) and the executor stops there (SK:154-156); Tasks 9 to 12 never start, so Task 10's skip branch and Task 12's `partial` sentence describe a state a run reaches only after a recorded Ruling. The grade is contested (one advocate held Blocking). The fix is two text edits; a reorder and a skip-and-record fix were rejected | 0.58 |
| M2 | Tasks 8 and 9 (P:150, P:165) | both end blocked when the go line is unreplaced, in every branch, though with NO ADOPTION (for Task 9 also the one-liner) neither file is edited; the run halts one task early | 0.68 |
| M3 | Task 3 inputs (P:69, P:72-74), Task 1 (P:38, P:43) | Task 3 runs on inputs (the corrected plan, the one-row synthetic sources, the negatives of T6 to T12 and T16, the carve-out case, the three T18 inputs) that no task creates or records | 0.64 |
| M4 | Task 1 (P:38, P:42) | the 980 plan that holds the labelled Tasks is not pinned, and the answer-key file has no name | 0.73 |
| M5 | Task 5 (P:104), Task 6 (P:121, P:124) | Task 5 sends the brainstorm one-liner into the design command in Task 6, but Task 6 follows the design entry alone; the two entries can disagree | 0.67 |
| M6 | Task 4 (P:88) | "A0 has no files: it is the checked-out text at each first-parent snapshot", while the default P:19 binds is that A0 follows HEAD's primitives from the isolated personal HOME (S:391) | 0.61 |
| M7 | Task 10 (P:178) | the insert "in the line format of the neighbouring questions" collides with the numbered Validate and Probe lists (`socratic-templates.md:48-56`, same in the other two domains): it makes a second "11." or needs a renumber the task does not state, and its checks cannot see a duplicate number | 0.78 |
| M8 | Task 11 (P:194), S:307, S:352 | case T19 written as an absolute "`git status --porcelain .dev/tasks/done` prints nothing" (S:307; S:352 expects "no change") fails in the launch prompt's regression gate (LP:24, which runs after the last step), because the archive gate moves the package into that folder (MW:70) | 0.60 |

## Note findings

| Id | What | Merged confidence |
|---|---|---|
| N1 | the diff-size step of Task 11 can trim and re-run, and has a `DECISION NEEDED:` fallback; the Tier 1 claim that it cannot be carried out is not shown | 0.58 |
| N2 | S:539 calls the question-bank edit "its own final task" and Task 10 is tenth of twelve; it is the last task that edits an existing product file, so only the word "final" is open (INF-088) | 0.50 |
| N3 | the ALT-G4 mark ("marked in the file as written by this task") against "only its one-liner": a wording wrinkle in a conditional branch | 0.68 |
| N4 | "results file" and the report "timestamp" are not defined; a workable reading exists | 0.77 |
| N5 | the rehearsal stage outputs under `runner/` have no file names; naming them would invent paths | 0.58 |
| N6 | `Fixes` is gated on the replay, the rehearsal and the report only, without the launch prompt's own qualifier; the launch prompt's rule is known, so no behaviour changes | 0.72 |
| N7 | the red-before check of Task 11 does not say where the parent-commit copies are written; pins must be functions of a text argument | 0.80 |
| N8 | `make sync-dev` and `make verify-sync` run only inside Task 11, which ends blocked without the go; the card's claim that a missing sync fails the commit is contradicted by `.pre-commit-config.yaml` | 0.62 |
| N9 | Task 7 does not say whether the Launch contexts block goes before or after the existing reviewer comment under `## Testing Methods` | 0.80 |
| N10 | "The timestamp of `eval-report.md`" in Task 3's order bullet reads as the recorded UTC field; a wording ambiguity, folded with N4 | 0.55 |
| N11 | a halt at Task 5 does not resume by re-running Task 5 (after a `blocked` line the ledger resume rows P and H run one fresh operator review of the tree as it stands, LG:159-160; S:426 marks resume UNVERIFIED); the operator resumes with a fix instruction, not a bare Ruling | 0.65 |
| N12 | the test module's fixtures come from an untracked kit folder, and Task 11 does not say they are copied into `tests/skills/fixtures/launch_contexts/` | 0.55 |
| N13 | "exactly three scored decoys, so 9 runs" follows S:399 while S:313 lists more kinds; the divergence is S's | 0.55 |
| N14 | the row count of block K1 is not stated (S:343 gives two rows) | 0.50 |
| N15 | a rerun after a plan change starts from the same untracked kit folder, so "before any detector file exists" and "no results file exists" could not pass; outside the current run | 0.55 |
| N16 | an equality pin (the three template copies byte-equal) cannot be red against the parent copies, so the red-before check applies to the text pins only | 0.55 |

## Coverage (Tier 1 matrix)

- Parsed requirement ids: 10 of 10 matched (`coverage_pct` 1.0, parsed-only).
- Inferred requirements (Pass 2): 106 valid rows; 40 matched by the containment rule; `coverage_pct_union` 0.431 and `S_dev_density` 0.569, with `coverage_degraded: parsed-sparse` (the spec holds far more requirement-bearing sentences than numbered ids).
- Semantic review of the 66 unmapped inferred rows: 59 covered by a task, 2 gaps, 5 not a deliverable. The two gaps are INF-076 (go-free tasks sit behind go-gated tasks, now finding M1) and INF-088 ("final" question-bank task, now note N2). The five non-deliverables are INF-006, INF-033, INF-041, INF-055 and INF-075.
- Prior findings check: 14 of the 15 findings of the earlier review are resolved in this plan and 1 is open (the earlier M3, Task 12's `partial` sentence that a run cannot reach; it is carried as M1 here). None regressed.
- Wave 5 re-check of all 106 inferred rows (quote against the cited spec line): 106 of 106 survive, 0 dropped; the union fields are unchanged. INF-057 was removed earlier, at emission, because it overlapped a parsed span at line 424.

## Inferred requirements (Pass 2)

Every row is a verbatim quote of one spec line. The Match result column says whether the quote was found at the cited line when re-checked in Wave 5 and how the row stands in the coverage review.

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | No change to the brainstorm stable return contract. Nothing under `.claude/` is staged. | S:20 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-002 | Otherwise the section holds exactly one line: `Launch contexts: not applicable, <reason>`. | S:81 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-003 | The not-applicable line is invalid when the spec holds an angle-bracket placeholder whose text names an id or a Run, session, dispatch or automation | S:83 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-004 | exactly one of `person`, `worker-start`, `automation`: what starts the process | S:104 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-005 | exactly one of `fresh`, `resumed`, `restarted`, `same`: the session the process runs in | S:105 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-006 | `arg: <flag>` (the caller passes it; that caller must itself be a row or out of scope with a reason) | S:108 | quote found at the cited line (Wave 5 re-check); not a deliverable (Tier 1) |
| INF-007 | An `Id source` cell that is blank, says `assumed`, holds `UNVERIFIED`, or does not start with one of the five prefixes is a HIGH open item. | S:118 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-008 | So is a blank Zero, One or Many cell on a row whose source is a lookup (`cmd:` or `code:`), and a Binding of `unknown`. | S:118 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-009 | So is a row whose Source scope is `host` and whose One cell uses the id without a project filter (the 755 class). | S:118 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-010 | A missing source is reported, never filled: a source cell may hold only a command or line that was read in this run. | S:118 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-011 | For a row with an `arg:` source the exact cell is `n/a: no lookup`. | S:122 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-012 | A `not run` result is never written on the bullet; it is a result in the evidence file, and the bullet carries `issue: #<N>` or `issue: pending coordinator`. | S:160 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-013 | a non-withdrawn id of N is absent from S; N holds a block or a not-applicable line and S holds neither | S:168 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-014 | a non-withdrawn row of S has zero owning bullets, or more than one; a bullet's copied cells differ from the row; an `LC-` id on any other plan line; a bullet names an id S does not hold; an evidence path that does not match the task number | S:169 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-015 | Line 1: `LC-<n> result: works\|not run\|not applicable`. Line 2: `argv: <exact command>`. | S:176 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-016 | Backward rule: every `./artifacts/t<N>-lc<n>` named in the plan has row `LC-<n>` in the source. | S:176 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-017 | Never write a source you did not read. | S:199 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-018 | After the copy, every `LC-` id of `seed-brief.md` must appear in `merged-requirements.md` under `## Launch contexts`. | S:203 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-019 | The restore never touches the frontmatter `adversarial_status` line (line 309; recorded risk RK-4). | S:205 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-020 | Change it only by adding rows (next free `LC-` number) or by withdrawing rows (`withdrawn: <reason>` in the Id source cell, the reason citing a `file:line` or an owner ruling). Never renumber or delete a row. | S:215 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-021 | Restore any missing row with the cell note `restored from <input file>`, and list each restored row in the output. | S:219 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-022 | A `## Task N:` that adds or changes a CLI command or flag, an automation or its prompt, a hook, or a rule an agent reads at session start holds at least one `- Start state:` bullet in its `Acceptance criteria:`, whether or not `source.md` holds a Launch contexts block. | S:232 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-023 | any other `none` text is a STOP `E-GATE`. | S:232 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-024 | every row whose Id source is not `withdrawn:` is on exactly one `Start state:` bullet inside the `Acceptance criteria:` of a `## Task N:` body | S:233 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-025 | no `LC-` id appears on any other plan line | S:233 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-026 | then `source.md` must hold the same: either the same not-applicable line, or a block holding every `LC-` id of that file that is not marked `withdrawn:` there. Otherwise STOP `E-GATE` and name the missing ids. | S:234 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-027 | If `source.md` holds `Launch contexts: not applicable` and also an angle-bracket placeholder whose text names an id or a Run, session, dispatch or automation, STOP `E-GATE`. | S:235 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-028 | One exception, a final task that runs the shipped command unchanged in a named start state and changes no file outside `./artifacts/`, is delivery evidence; it is defined at template line 18. | S:241 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-029 | Replace line 18 with, verbatim: | S:243 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-030 | Final whole-plan verification and archiving are executor-owned: no status field, checkbox, or verification-only task. | S:245 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-031 | Write an `LC-` id nowhere else in the plan. | S:249 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-032 | The comment keeps the words `executor-owned`, `./artifacts/` and `repo-relative`, which `tests/commands/test_workflow_command.py` pins | S:251 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-033 | a `not run` result is a visible deferral, never a pass. | S:255 | quote found at the cited line (Wave 5 re-check); not a deliverable (Tier 1) |
| INF-034 | Insert under `## Testing Methods` (line 60), verbatim: | S:259 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-035 | The base-branch line (line 35) is untouched, so `tests/core/test_default_branch_agreement.py` stays green. | S:270 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-036 | `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` \| byte-equal copy (`tests/commands/test_workflow_command.py:84`) \| allowed product file | S:280 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-037 | `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` \| byte-equal mirror (`test_workflow_command.py:93-103`, `test_workflow_criteria_citation.py:122-127`) \| OPEN: O-1 | S:282 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-038 | `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` \| byte-equal mirror \| OPEN: O-1 | S:283 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-039 | `tests/skills/test_launch_contexts.py` (new, the one new test file) \| detectors, mutations, replay, wording pins (section 6) \| OPEN: O-1 | S:284 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-040 | `tests/skills/fixtures/launch_contexts/` (new) \| corrected fixtures, answer key, synthetic cases \| OPEN: O-1 | S:285 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-041 | repo-scan test inside the new test module \| applies C1 to C3 to every on-disk package that holds a block \| OPEN: O-11 | S:286 | quote found at the cited line (Wave 5 re-check); not a deliverable (Tier 1) |
| INF-042 | `src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md` \| the one-line alternative for gate G1, only if it wins \| OPEN: O-1 (otherwise reported, not shipped) | S:287 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-043 | `.dev/issues/1272/eval/`, `.dev/issues/1272/eval-report.md` \| eval kit and report (not product files) \| none | S:288 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-044 | The owner's scope go (O-1) is recorded in the plan's `## Constraints` before any file outside the six allowed product files changes. | S:290 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-045 | Decoys are never chosen by the detector they test. | S:313 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-046 | The decision rule and thresholds of 6.8 are written into `.dev/issues/1272/eval-report.md`, with the commit id, before the first run. | S:360 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-047 | a cell whose hash does not match its arm is void; one unscored canary cell per arm proves which text loaded. | S:391 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-048 | A cell still mixed after 5 runs is `unstable`: fix the cause and rerun the cell; two unstable rounds stop the eval and go to the owner. | S:396 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-049 | A1 detects 3 of 3 runs on every discriminating case and accepts the corrected pass case (K1) 3 of 3. | S:398 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-050 | A1 raises a false HIGH in at most 1 of 9 decoy runs, plus zero false flags on K1. | S:399 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-051 | `flips` = cases whose pass^3 differs between the two AA blocks. | S:400 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-052 | (A1 defect cases passed) minus (ALT defect cases passed) is at least max(2, flips + 1). | S:401 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-053 | Adoption rule, per gate: adopt the full form for a gate only if TH-1, TH-2 and TH-4 hold. | S:403 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-054 | Thresholds are never lowered after the first result, and their timestamp is earlier than the first `results.json` entry. | S:403 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-055 | Never run against the host: `orchestration send`, `run-use`, `run-create`, `worker-start`, `orca automations create`, `superclaude asks relay` (including `--check`), `superclaude sweep run`. | S:409 | quote found at the cited line (Wave 5 re-check); not a deliverable (Tier 1) |
| INF-056 | Files under `.dev/issues/1272/eval/runner/` are written only by the named runner. No task writes, creates or edits a file there. | S:420 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-058 | The seed-brief template holds the `sc:launch-contexts` markers around `## Launch contexts` with the eleven columns in the order of 4.2. | S:498 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-059 | Brainstorm step 5a states the Id source prefixes, the three triggers and four sessions, the Source scope values, the HIGH rule (including `unknown` Binding and the host-wide trigger), | S:499 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-060 | Wave 3 restores dropped `LC-` rows without changing the return contract, and the Edit permission row names the restore. | S:500 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-061 | `design.md` carries the block with stable ids (Key behaviors bullet), compares ids and restores missing rows at Validate, re-reads each cited source, and lists the block in its Output. | S:501 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-062 | The Schema-min bullet of 5.3, clauses (a) to (d) in that order, is in `quality-gates.md` after the `Covers:` line, and line 22 carries the exception sentence. | S:502 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-063 | The template line-18 carve-out and the line-14 `Start state:` rule are in all three copies, byte-equal. | S:503 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-064 | DET-1 rejects the 980 spec for the unsourced ids at lines 248 and 243, and `brainstorm-decision.md:39`. | S:504 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-065 | DET-2 rejects 755 Task 2 and 1094 Tasks 3 and 4 per the answer key, with or without a block, and accepts the corrected fixtures. | S:505 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-066 | Every negative of T6 to T12 and T16 is rejected with a named problem. | S:506 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-067 | No file under `.dev/tasks/done/` changes; the input pins hold; a second run gives a byte-identical `results.json`. | S:507 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-068 | The PR template carries the Launch contexts table under `## Testing Methods`, with the `not run` to `#N` rule, | S:508 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-069 | The eval report records E1 to E5 (E3 scored), the arms with their first-parent snapshots and canary cells, 3 runs per cell (5 for E5) and the escalation rule, | S:509 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-070 | The rehearsal (E5) shows one unsourced id as a `HIGH LC-` line in the spec, a `Start state:` bullet in the plan, an evidence file or `not run` at QA, and a row in the PR body. | S:510 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-071 | The full suite, `make lint` and `make verify-sync` pass, and no `.claude/` path is staged. | S:511 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-072 | Mutations M1 to M6 behave as stated, and the detector source holds no `run-current`. | S:512 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-073 | DET-3, DET-4 and DET-5 reject their cases. | S:513 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-074 | The plan's `## Constraints` record the owner's scope go (O-1) and the runner-folder line of 7.1; when the runner's results are missing, the outcome is `partial` and the pull-request line is `Refs`, never `Fixes`. | S:514 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-075 | This section binds the new plan. It changes no requirement and no acceptance criterion of the sections above; where it disagrees with an earlier sentence about the shape of the plan, this section wins for the plan. | S:530 | quote found at the cited line (Wave 5 re-check); not a deliverable (Tier 1) |
| INF-076 | Executor facts the plan must respect. `/sc:implement` runs tasks in document order, ignores `Depends on:` lines, and stops at the first blocked task. | S:532 | quote found at the cited line (Wave 5 re-check); gap, finding M1 |
| INF-077 | Once the first task has started it also stops with `E-PLAN-CHANGED` on any change to the plan or to this source. | S:532 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-078 | So an ordering fix is a placement in the plan, and a go that arrives after the first task started needs a new package. | S:532 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-079 | The first task that edits product text (the brainstorm task) opens with a step, before any product edit, that reads the two runner files and writes one decision per gate (brainstorm, design, workflow gate, pull-request table) into `.dev/issues/1272/eval-report.md`: full form, one-liner or NO ADOPTION, with the cells and the rule of section 6.8 that decided it. | S:536 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-080 | Later tasks read that entry for their gate instead of "the form the adoption table selects". | S:536 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-081 | The report-finishing task confirms the entries are unchanged and records any later difference. | S:536 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-082 | Every acceptance check that pins wording applies only to the form selected for its gate. | S:537 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-083 | For the full form the pins of sections 5.1 to 5.5 apply. For the one-liner only that gate's single line applies. | S:537 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-084 | For NO ADOPTION no file changes and the report says so. The workflow-gate task and its mirror, the three template copies and the test module each name these three branches, and the red-before-the-change check runs only on pins that exist. | S:537 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-085 | The real-host line (GR) is kept in every branch. | S:537 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-086 | One Constraints bullet, in executor terms and with no requirement id: when a task halts or ends blocked, the outcome of the run is `partial`, the pull-request line is `Refs` and never `Fixes`, and the final message carries a `DECISION NEEDED:` line naming the blocked task. | S:538 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-087 | The instruction to skip the submit steps stays with the coordinator. | S:538 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-088 | The edit of `src/superclaude/skills/sc-brainstorm-protocol/refs/socratic-templates.md` is its own final task with its own `Covers:` line. | S:539 | quote found at the cited line (Wave 5 re-check); gap, note N2 |
| INF-089 | It applies only when the brainstorm decision is the one-liner and the owner go is recorded; otherwise it records "skipped, not applicable" or "skipped, go not recorded" and does not edit or block. It is never part of the brainstorm task. | S:539 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-090 | The sentence appended to the final-verification line of the gate file ends "it is defined in the task template's authoring comment", with no template line number, and the plan says this differs on purpose from the verbatim sentence of section 5.3 (which cites template line 18, a line the template insert moves to 19). | S:540 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-091 | The test module pins that same sentence. This file is not edited. | S:540 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-092 | The Constraints say the owner go is recorded before the first task starts, that any edit of the plan or of this source after that stops the run with `E-PLAN-CHANGED`, and that a go which arrives later needs a new package. | S:541 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-093 | No sentence presents a mid-run replacement of the not-recorded line as a way to resume. | S:541 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-094 | M1: the worked example row in the pull-request comment shows `#N` only; `issue: pending coordinator` stays out of the example row. | S:545 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-095 | M2: the pull-request table task needs no owner go and no runner file beyond the decision step, so it sits right after the design task and before every go-gated task. | S:546 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-096 | M3: the report-finishing task says that while the owner go is not recorded the run ends `partial` and the report stays scaffolding with the missing items listed. | S:547 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-097 | M4: the order check between the report timestamp and the results files sits in the replay-checker task (log `./artifacts/t3-order.log`); the report-skeleton task keeps only the statement that no results file exists yet. | S:548 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-098 | M5: the Constraints carry the two re-estimated hour counts of risk RK-5, taken from the worker's effort breakdown in `.dev/issues/1272/issue-summary.md`: about 10.5 hours for product plus Phase 1 test work (rows p1, p2, p4, p5, p6, p7, p8 and p10) and about 6 hours for the runner's model and host work (rows p3 and p9). | S:549 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-099 | The test task measures the drafted product diff of the six allowed product files against 250 changed lines, and records the result and, if exceeded, the trimming step and a `DECISION NEEDED:` line. | S:549 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-100 | M6: the replay-checker task asserts that each of the three T18 cases is rejected with a named problem (log `./artifacts/t3-t18.log`), and says that the source has no explicit C1 carry case, so none is asserted and the gap is reported as open. | S:550 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-101 | M7: the report-finishing task requires the canary-cell result per arm, the sha256 of every staged primitive per cell, and the rule that a cell whose hash differs from its arm is listed as void and left out of the decision. | S:551 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-102 | M8: each task names every source section it needs. | S:552 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-103 | The replay-checker task names sections 4.3, 4.6, 4.8 and 6.3, 6.4 and clauses (a) and (b) of 5.3; the cases task lists the false-none tasks (980 Tasks 2, 3, 5, 6, 7, 9 and 11); the arm task keeps the canary line in a separate `CANARY.txt` outside the byte comparison; the report-finishing task names sections 6.6 to 6.9 and the report list of 7.6. | S:552 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-104 | M9: the report-finishing task says the real-host line (GR) is kept whatever the outcome, that the source names no destination file for it, and that the report lists it as an open item without naming a file. | S:553 | quote found at the cited line (Wave 5 re-check); matched by containment |
| INF-105 | A requirement id appears only on `Covers:` lines. This section names none. | S:557 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-106 | No numbered line and no checkbox line, fenced code included. | S:558 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |
| INF-107 | Each edit of an existing file re-reads the range it changes first. | S:559 | quote found at the cited line (Wave 5 re-check); covered by a task (Tier 1 review) |

Postscript: no row was dropped at Wave 5. INF-057 was removed earlier, at emission in Wave 1B, because it overlapped a parsed span at line 424; it was never an emitted row and is not counted as a citation.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 156` = 0.00

Confidence caveats on individual findings (not inference tags) are stated in each finding's merged confidence above.

## Dropped claims (evidence gate)

Two independent validator passes re-read the citations of the draft: 50 distinct report citations (49 `file:line` cites or ranges, plus `.pre-commit-config.yaml` as a whole file) and 106 inferred-requirement rows, 156 in all. The row pass found all 106 quotes verbatim on the cited lines. The report pass found 44 of the 50 cites verified and 6 cites, in 4 claims, extrapolated (the cited lines are real, but they do not say what the claim said). The 4 claims were dropped and reworded to what the lines say, which forces `status: partial`. No claim was found unfounded.

| Drop | Original claim text | Why it was dropped | What the report says now |
|---|---|---|---|
| D1 (finding B2) | P:198 "has the same defect" as P:75 | P:198 says only "a Grep shows the detectors hold no `run-current`"; it names no file and no whole-module Grep | P:198 words the same Grep without naming a file; the repair names the marker lines there too; the grade rests on the Task 3 half alone |
| D2 (note N11) | a halt at Task 5 does not resume by re-running Task 5, "a limit carried from S:421 and S:426" | S:421 folds the wait into Task 5 and S:426 marks resume UNVERIFIED; neither says a halted Task 5 is not re-run | the claim now rests on LG:159-160 (ledger resume rows P and H); S:426 is cited only as the UNVERIFIED mark |
| D3 (recommendation R-003) | skip-and-record would archive the package with four requirements undelivered (MW:48-55, MW:70) | those lines give the archive-gate mechanics (pass moves the package, issues stops it) and do not say such a package would pass FINAL | the reason is cut back to what MW:70 supports; the report says the cited lines do not settle it |
| D4 (finding M8) | S:352 and P:194 say T19 prints nothing and the package moves to `done/` | "prints nothing" is S:307; S:352 expects "no change"; the move into `done/` and the regression gate are not in the cited lines | the row cites S:307, S:352, LP:24 and MW:70 for the parts they hold |

`merged-output.md` carries the same four claims in its original wording (B2 Evidence, N11, M1 and M8); its `## Review-process notes` now records the four drops, and the wording of this report prevails.

Budget policy note: the template ties `full_reread` to 20 or fewer citations; this run re-read all 156, so `citations_revalidated` equals `citations_total` and the policy field says `full_reread`.

## Recommendations

### Recommendation R-001: Keep the order check of Task 5 to the full form and judge it when Task 5 ends

- **File:** `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-065133/TASK-WF-designSpecRev1-20261212-065133.md` (Task 5, acceptance bullets at P:108 and P:109)
- **Change:** Delete the modification-time clause from the decision-section bullet; add it to the full-form bullet as "when this task ends, the report's modification time is earlier than that of the skill file" with `./artifacts/t5-order.log` named as the evidence and later edits of the report said not to change it. The one-liner and NO ADOPTION outcomes stay checked by the unchanged-file bullet.
- **Verifier:** a Grep of the plan for `t5-order` gives exactly one hit, in the full-form bullet; walk the three outcomes through Task 5 and no bullet fails on a correct one; no task is moved or renumbered.
- **Linked deviation(s):** B1
- **Priority:** P0

### Recommendation R-002: Scope the `run-current` Grep to marked detector lines

- **File:** the same plan (Task 3, fourth acceptance bullet at P:75; Task 11, second acceptance bullet at P:198)
- **Change:** Name the marker lines `# BEGIN DETECTORS` and `# END DETECTORS` around the five detector functions in both bullets; the mutations and the writer sit outside them and may hold the token; the Grep covers the lines between the markers only; the id-read test of the fifth detector uses `--run`, `--id` and `run_id` only.
- **Verifier:** a Grep of the plan for `# BEGIN DETECTORS` gives two hits (Task 3 and Task 11), each bullet naming both markers; the plan-gate Grep for numbered or checkbox lines still gives 0 hits.
- **Linked deviation(s):** B2
- **Priority:** P0

### Recommendation R-003: Drop the false clause at P:178 as a follow-up

- **File:** the same plan (Task 10 body at P:178; Task 12 body at P:211)
- **Change:** Replace "so the tasks after it still run" with a statement that Task 10 is reached only when the tasks before it did not end blocked, and say in Task 12 that its `partial` sentence applies when a recorded Ruling let the run go on. Do not reorder the tasks (Task 12 depends on Task 11), and do not make the go-gated tasks skip-and-record (every task would then complete and the run would reach the archive gate, MW:70, where the FINAL review decides; the cited lines do not settle that it would pass with four requirements undelivered, so the reason given is only that the rule would hide the missing go).
- **Verifier:** a Grep of the plan for `so the tasks after it still run` gives 0 hits; no sentence says a task runs after a blocked one without a Ruling.
- **Linked deviation(s):** M1
- **Priority:** P1

## Degraded components and run notes

- `t2_engine_effective: legacy` (the gateway cannot pin the panel's models); `calibrator_diversity: degraded`; executor class unknown (`executor_class_resolved: false`) and the session's class collides with reviewer 1; all three reviewer self-reports are "unknown"; the model vendor is a single family (`t2_vendor_diversity: single`, warn only).
- The launch guard of this session refused messaging peer agents, so each debate round ran on fresh agents that read the earlier rounds from disk.
- The notification channel truncated the three reviewer cards, so they were saved from the agent transcripts.
- A shell `cp` was used to snapshot the package's `source.md` (this note is carried from the run brief; it is not recorded in `audit.log`).
- The skip-submit instruction of S:422 covers only a halt at the first Phase 2 task ("If `/sc:implement` halts at the first Phase 2 task, skip the submit steps"); a halt at a later task falls under the partial-outcome rule in the plan's Constraints (P:21).
- Medium findings M1 to M8 are listed as follow-up candidates; no issue was created (this run writes nothing to GitHub). The three finding ids found only by the probe (INV-002, INV-011 and the Notes N10 to N16) were not tested by any advocate.
