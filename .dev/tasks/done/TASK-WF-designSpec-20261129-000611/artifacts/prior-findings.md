# Reflect report: plan TASK-WF-designSpec-20261128-225701 (UC-1, pre-execution)

```yaml
contract_version: 1.9.0
status: partial   # forced: evidence-validator dropped 1 citation (PLAN:175 in M1)
mode: pre
tier_reached: 2
confidence_calibrated: 0.80   # mean of the two blind calibrations (0.83 reviewer 1, 0.76 reviewer 2 = 0.795, rounded); Tier 1 card was 0.77
citations_total: 109
citations_revalidated: 109
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread   # all 109 re-read although the sampled band starts above 20; stricter than the policy
coverage_degraded: parsed-sparse
```

Paths used below (repository-relative):

| Alias | Path |
|---|---|
| PLAN | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/TASK-WF-designSpec-20261128-225701.md` |
| SRC | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md` |
| MR | `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md` |
| IS | `.dev/issues/877/issue-summary.md` (untracked) |
| QA | `src/superclaude/skills/sc-implement-protocol/refs/qa.md` |

## Verdict

FAIL: 2 Blocking, 6 Medium, 4 Note.

Both Blocking findings are absent requirements, not wrong ones: the plan never schedules the design's independent review of `findings.md` (M1), and it drops the requirement that a reviewer can open every cited path while its own inputs cite an untracked file (M2). Neither needs a design change. Both are repaired by adding acceptance lines to Tasks 17, 18 and 19.

Basis: Tier 2 (two reviewers, opus analyzer and haiku qa, executor class sonnet excluded), calibrated 0.83 and 0.76, merged by `/sc:adversarial` Mode A with convergence 0.89 and base variant reviewer 1 (0.912 against 0.731). Full merged card: `.dev/reflect/pre-designSpec-20261128230719/adversarial/merged-output.md`.

Grading rule used: Blocking carries Decision, Missing or Safety; Medium is a real defect in substance that nothing named rests on; Note is form only.

## Deviations and findings

### M1. Blocking (Missing): The W8 independent review of `findings.md` is absent from Task 18

- **Claim:** Design unit W8 calls for "a fresh independent review of `findings.md` against the merged requirements" (SRC:81). Task 18 runs only the SRC section 7 checks (PLAN:232) and its acceptance lines are mechanical (PLAN:236-238); Task 19 depends on Task 18 (PLAN:244) and commits at once (PLAN:246). The implement run's own final review cannot stand in: it is the archive gate and judges acceptance lines and Constraints at the end state (QA:309, QA:311).
- **Evidence:** SRC:81, PLAN:232, PLAN:236-238, PLAN:244, PLAN:246, QA:309, QA:311.
- **Fix:** Task 18 acceptance gains: a read-only reviewer with fresh context compares `findings.md` with MR sections 5 to 8 and SRC section 9, records each unmet requirement in `.dev/research/spec-panel-variants-877/work/independent-review.md`, each is fixed or listed under "Decisions asked of the owner", the order is review, fixes, re-run of the section 7 checks, then saving `work/verification.txt`, and the file exists before Task 19 starts.

### M2. Blocking (Missing): "A reviewer can open every cited path" is dropped from the plan's checks

- **Claim:** FR-10 ends "A reviewer can open every cited path at `44e877319` or later" (MR:124). The design check (SRC:95) and Task 18 (PLAN:236) only test that each evidence-index row "has a path". The plan's own inputs reach the gap: Task 17 copies MR's recommendations (SRC:80, PLAN:221), and MR's OQ-11 recommendation cites `.dev/issues/877/issue-summary.md:46` (MR:305), which reads "#877 comes first, then #734" (IS:46). That folder is untracked and PLAN:21 forbids staging it. Restating the line "as a quote with its issue number" does not repair it: #877 is not among the seven issues Task 6 saves (PLAN:90).
- **Evidence:** MR:124, MR:305, IS:42-43, IS:46, SRC:80, SRC:95, PLAN:21, PLAN:90, PLAN:221, PLAN:232, PLAN:236, PLAN:249.
- **Fix:** Task 17 copies each line that exists only under `.dev/issues/` (OQ-11's line and any other) with its source name into a committed file under `.dev/research/spec-panel-variants-877/work/`, cited there as UNVERIFIED. Task 18 acceptance: every evidence-index path is written from the repository root without `:line` and not in `./` form, is tracked or lies under a folder Task 19 stages, and is not under `.dev/issues/`; stated locations (installed files, the unread archive folder) are not index rows. Task 19 acceptance: every index path is listed by `git ls-tree -r --name-only HEAD` at the findings commit, not "at `44e877319` or later", because `.dev/tasks/to-do/` folders move.

### M3. Medium: Task 15's acceptance line reaches forward to Task 17

- **Claim:** PLAN:201 requires every #520 conflict row to appear in "Decisions asked of the owner", a section Task 17 fills (PLAN:219) and that is still a bare heading when Task 15 ends (PLAN:32). A per-task reviewer judges each line against that task's diff (QA:27-29), so it may fail Task 15. Medium: PLAN:201's parenthetical and Task 17's acceptance (PLAN:225) already cover it.
- **Evidence:** PLAN:32, PLAN:201, PLAN:219, PLAN:225, QA:27-29.
- **Fix:** Reword PLAN:201 to "each conflict row is listed by variant in the shared-model table"; leave the cross-check to PLAN:225.

### M4. Medium: Task 19 stages the brainstorm folder that design unit W9 does not list

- **Claim:** Task 19 stages `.dev/brainstorms/20261128-212100-spec-panel-variants-877/` (PLAN:246, PLAN:249), but W9 limits the commit to `.dev/research/spec-panel-variants-877/**` and `.dev/tasks/**` (SRC:82), and the deviation list (SRC:120-127) does not record it. The plan is the right side: MR is cited throughout and must be openable (MR:124). It crosses no safety boundary (PLAN:21 forbids only `.claude/` and `.dev/issues/`).
- **Evidence:** PLAN:21, PLAN:246, PLAN:249, SRC:82, SRC:120-127, MR:124.
- **Fix:** Add the brainstorm folder to W9's commit list (SRC:82) and record it as a deviation in SRC section 9.

### M5. Medium: "`git log origin/integration..HEAD` ... nothing was pushed" cannot show that nothing was pushed

- **Claim:** PLAN:250 says that listing "shows the new commit and nothing was pushed". It shows commits `origin/integration` lacks, pushed or not. The same line's "`git status --porcelain` shows no staged path under `.claude/` or `.dev/issues/`" is vacuous after the commit; `git show --name-only` (PLAN:249) is the real guard. The do-not-push instruction (PLAN:246) stands regardless (SRC:38).
- **Evidence:** PLAN:246, PLAN:249, PLAN:250, SRC:38.
- **Fix:** Rewrite PLAN:250: the listing shows only that the commit exists; `git branch -r --contains HEAD` prints nothing; `git ls-remote --heads origin clayphi/issue-877` prints nothing or is recorded as `not checked: no network`.

### M6. Medium: The return-to-pending rule and "per-variant amendments" are missing from Task 18

- **Claim:** FR-14 says the approval record holds status, date, per-variant amendments and the commit approved, and that any later change to a record, a manifest row or a named archived source returns the record to pending (MR:162); the design's gate has the same guard (SRC:33). Task 18's approval-record content (PLAN:232) and acceptance (PLAN:238) carry neither. Medium: the first-presentation acceptance at MR:163 is met and implementation ends at pending (SRC:36).
- **Evidence:** MR:162, MR:163, SRC:33, SRC:36, PLAN:232, PLAN:238.
- **Fix:** Add "per-variant amendments (empty while pending)" and the return-to-pending rule to PLAN:232, and to PLAN:238 that the approval record states the rule.

### M7. Medium: The superiority-claim citation rule has no per-record check

- **Claim:** FR-10 requires any claim that a variant beats today's spec-panel to cite `.dev/experiments/346-validation/phase5/FINAL-REPORT.md:42` ("Convergence not proven; no validated winner") and research row Q-38, and say why the claim still holds (MR:123-124). In PLAN, `Q-38` and `FINAL-REPORT` appear only at PLAN:232, once, at document level; no record task and no line of Task 18's acceptance (PLAN:235-238) ties a record's claim to both citations. Medium: the rule fires only when a record makes such a claim and no input makes one.
- **Evidence:** MR:123-124, PLAN:232, PLAN:235-238, `.dev/experiments/346-validation/phase5/FINAL-REPORT.md:42`.
- **Fix:** Add to the acceptance of Tasks 9 to 12 and Task 18: a record claiming a variant beats today's spec-panel cites `FINAL-REPORT.md:42` and row Q-38 in the same record and says why the claim still holds, or makes no such claim.

### M8. Medium: Task 3 diffs the working tree, not the baseline commit

- **Claim:** Task 3 diffs the working-tree `src/superclaude/commands/spec-panel.md` (PLAN:55); FR-8 asks for the file at the baseline commit (MR:112). PLAN:32 only checks that `44e877319` is an ancestor of HEAD, and PLAN:237 is anchored on `44e877319`. Today the two are identical (HEAD and `origin/integration` are both `44e877319`), so the defect shows only if HEAD moves.
- **Evidence:** PLAN:32, PLAN:55, PLAN:237, MR:112.
- **Fix:** Task 3 diffs each variant against `git show 44e877319:src/superclaude/commands/spec-panel.md`.

### M9. Note: D-8 omits that the installer also deletes an installed copy

- **Claim:** D-8 says a skill served by a command "is skipped by the installer" (SRC:40); the installer also removes an existing installed copy (`src/superclaude/cli/install_skills.py:90-98`). Nothing planned reaches that branch: its conditions (`src/superclaude/cli/install_skills.py:52-59`) need a command file named after the skill, and none of the planned skills has one.
- **Evidence:** SRC:40, `src/superclaude/cli/install_skills.py:52-59`, `src/superclaude/cli/install_skills.py:90-98`.
- **Fix:** Add "and an installed copy is removed" to SRC:40.

### M10. Note (disputed): Task 16 does not say the #878 check is not run now

- **Claim:** SRC:89 says the check "is not run now"; Task 16 names the check and calls each manifest "that plan's input and not work done now" (PLAN:208). The second reviewer refuted it; nothing rests on it.
- **Evidence:** SRC:89, PLAN:208.
- **Fix:** One sentence in Task 16.

### M11. Note: PLAN:79 calls base lines 256 to 262 "today's hard-gate text"

- **Claim:** Today's hard gate is at `src/superclaude/commands/spec-panel.md:266-268`; lines 256 to 264 are the Review Loop. MR:112 uses the same wording.
- **Evidence:** PLAN:79, `src/superclaude/commands/spec-panel.md:256-268`, MR:112.
- **Fix:** Rewrite as "(today's lines 266 to 268; stoprule replaced base Review Loop lines 257 to 262)".

### M12. Note: The Constraints list of evidence commands reads as complete

- **Claim:** PLAN:22 lists `sha256sum`, `wc -l`, `diff -u`, `grep`, `git ls-files`, `git cat-file`, `gh issue view`; the tasks also use `git merge-base`, `git status` (PLAN:32), `test -f` (PLAN:66), `ls` (PLAN:106), `find` (PLAN:151), `git diff` (PLAN:237), `git show` (PLAN:249) and `git log` (PLAN:250).
- **Evidence:** PLAN:22, PLAN:32, PLAN:66, PLAN:106, PLAN:151, PLAN:237, PLAN:249-250.
- **Fix:** Add "for example" before the list at PLAN:22.

## Regrades and disagreements

- Tier 1 card findings: F1 became M3 (Blocking to Medium, both calibrators and both advocates), F2 M4 (Medium kept; the second reviewer's Safety grade rejected: the folder is under `.dev/`, the commit is local), F3 M5 (Medium kept), F4 M9 (Medium to Note), F5 M1 (Medium to Blocking, Missing), F6 M10 (Note, disputed).
- New in Tier 2: M2 (reviewer 1 only; first fix withdrawn after the invariant probe showed it contradicts PLAN:232), M6, M7 (found in the debate), M8 (invariant probe).
- The second reviewer filed every row as "Drift" and mixed two severity scales (a Blocking label with a MEDIUM or HIGH column on 4 of 5 rows); this report uses the single grading scale and no deviation category, because UC-1 outputs a coverage matrix and gap registry, not the UC-2 taxonomy.
- Test used to separate M2 (Blocking) from M7 (Medium): is the requirement absent in substance from the plan, and is its trigger already present in the plan's own inputs? M2 yes and yes; M7 present at document level (PLAN:232) and nothing in the inputs makes a superiority claim.

## Checked and fine

- `src/superclaude/commands/spec-panel.md` holds `## Review Loop` (256), `## Review-loop prompts (hard gate)` (266) and `## Unattended mode` (453), as MR and Task 3 expect.
- `src/superclaude/cli/review/ledger.py` has `SCHEMA = "review-ledger/1"` at line 17; the variant ledger script has `SCHEMA` at 34, `CAP_REVIEWS = 3` at 35 and `new_state` at 443, no `new_ledger`, as Task 8 says.
- `tests/skills/test_review_severity_rule.py:237-238` define the cap constants the archived stoprule test imports (Task 7).
- The four `product-paths.txt` files hold 26 (diffgate), 19 (ledger), 10 (ponytail) and 16 (stoprule) rows; `docs/designs/spec-panel-review-loop.md` and `tests/recommend/test_routing_refresh.py` exist.
- `src/superclaude/cli/install_skills.py:40-57` matches D-8's three conditions.
- Counts hold: 19 tasks in 8 phases, twelve headings in Task 1, OQ-1 to OQ-12, R-1 to R-10.
- Promotion manifests describe later promotion, not current copying; approval stays pending and is never set by the author alone.

## Coverage

30 inferred requirements (Pass 2); 24 matched by the deterministic containment rule, 6 unmapped by it and dispositioned by content (INF-005, 010, 016, 020, 024, 025: covered by a plan Constraint or by Tasks 2 to 4, 13 to 15, 18 and 19; INF-024 and INF-025 are M4 and M10). `coverage_pct_union` 0.80 (parsed-only `coverage_pct` is null: Pass 1 found no labelled IDs). The coverage matrix omits the FR-14 return-to-pending rule (SRC:33); that gap is M6 and the matrix omission itself is a note about the review tool, not about the plan.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Nothing is promoted into `src/`, `tests/`, `docs/` or `plugins/` and no command is changed (C-1, C-2). | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:12` | Task 16 (containment 0.7273) |
| INF-002 | `.dev/research/spec-panel-variants-877/findings.md`, with working evidence in `.dev/research/spec-panel-variants-877/work/`. | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:16` | Task 1 (containment 0.9091) |
| INF-003 | `findings.md` follows merged section 8 exactly (twelve sections in that order). | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:19` | Task 1 (containment 0.8) |
| INF-004 | Decision records never embed a full diff; they cite `work/diff-<variant>.diff` and classify each hunk (FR-8). | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:19` | Task 9 (containment 0.6154) |
| INF-005 | Every evidence step is a read-only command (`sha256sum`, `wc -l`, `diff -u`, `grep -n`, `git ls-files`, `gh issue view --repo IronbellyOrg/IronClaude`). | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:21` | unmapped by containment (best Task 6, 0.45); dispositioned by content |
| INF-006 | No archived test is run and no archived script is executed (OQ-12 option (b): compare the two constants by reading). | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:21` | Task 7 (containment 0.6923) |
| INF-007 | Stoprule, ledger, diffgate, ponytail, armb; then the cross-variant tables; then summary and owner decisions. | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:23` | Task 18 (containment 0.7273) |
| INF-008 | The stoprule record's outcome is fixed by the owner's decision (keep-and-commit). | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:25` | Task 9 (containment 0.875) |
| INF-009 | the status leaves `pending` only with a link to Clay's comment, review or commit, or a quoted dated message with its source, naming the findings commit. | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:36` | Task 18 (containment 0.7143) |
| INF-010 | The author never sets it alone. Implementation ends at `pending`. | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:36` | unmapped by containment (best Task 18, 0.5714); dispositioned by content |
| INF-011 | present it and wait for Clay's go before any push or pull request, and before any promotion. | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:38` | Task 19 (containment 0.6667) |
| INF-012 | The manifest check for a skill name therefore reads: strip `sc-`; if a command file of that name exists, check that it does not activate the skill by name. | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:40` | Task 7 (containment 0.75) |
| INF-013 | Installed-state claims are never VERIFIED (FR-2). | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:67` | Task 5 (containment 0.8571) |
| INF-014 | No figure from `.dev/eval-workspaces/tasklist-review-panel/` supports an outcome (C-4); such figures appear only in an excluded-evidence list in K9. | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:67` | Task 18 (containment 0.6471) |
| INF-015 | Create K1; confirm `git merge-base --is-ancestor 44e877319 HEAD`; confirm no file under `src/`, `tests/`, `docs/`, `plugins/` is modified (`git status --porcelain`) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:73` | Task 1 (containment 0.8235) |
| INF-016 | Extract evidence (D-3): sha256 and `wc -l` of the five commands and the mirror copies; `product-paths.txt` listing and a NEW or EXISTING flag per row; `diff -u` of each variant command against today's command; section lines of today's command | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:74` | unmapped by containment (best Task 3, 0.5556); dispositioned by content |
| INF-017 | Stoprule record (FR-2, 5, 8, 9, 13, 17; field 12 template) including the five #733 gate fields, the rubric sha256, the hunk classification, the 16-row reconciliation, the modules the copied tests import from outside the 16 rows, and OQ-12 (b) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:75` | Task 7 (containment 0.7188) |
| INF-018 | Ledger record (FR-6) with the field map against `review-ledger/1` and the #520 statement; cites W2 | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:76` | Task 9 (containment 0.8462) |
| INF-019 | diffgate, ponytail, armb records (FR-7) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:77` | Task 18 (containment 1.0) |
| INF-020 | Tables: contract dispositions (FR-9, twelve named contracts), port list (FR-12, three lists), shared-model position (C-5) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:78` | unmapped by containment (best Task 9, 0.5556); dispositioned by content |
| INF-021 | Manifests for each keep-and-commit or fold record (FR-13, D-8 skill-name check, #878 check named) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:79` | Task 16 (containment 0.9286) |
| INF-022 | Summary, decisions asked of the owner (OQ-1 to OQ-12, with the merged spec's recommendations unless the findings change them), risks, open questions, evidence index (FR-10), approval record `pending` (FR-14) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:80` | Task 1 (containment 0.7083) |
| INF-023 | Verification (section 7) and a fresh independent review of `findings.md` against the merged requirements | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:81` | Task 13 (containment 0.7273) |
| INF-024 | Commit `findings.md` and `work/` on the feature branch (never anything under `.claude/` or `.dev/issues/`); stop (D-7b) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:82` | unmapped by containment (best Task 19, 0.5714); dispositioned by content |
| INF-025 | #878**: its front-matter check runs over promoted command files; it is named on each manifest and is not run now because no command file is promoted (C-6). | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:89` | unmapped by containment (best Task 16, 0.5); dispositioned by content |
| INF-026 | Structure: `findings.md` has the twelve sections in order; each of five records has twelve numbered fields; every outcome is one of the four allowed names; the stoprule record's outcome is keep-and-commit. | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:94` | Task 18 (containment 0.8421) |
| INF-027 | Evidence: every row of the evidence index has a path; every VERIFIED claim cites path and line; `grep` finds no figure of `.dev/eval-workspaces/tasklist-review-panel/` outside the excluded-evidence list; no model-name or debate-ID text from the brainstorm appears. | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:95` | Task 18 (containment 0.8519) |
| INF-028 | Gate: `git diff --name-only 44e877319..HEAD` lists only `.dev/**`; `git status --porcelain` shows nothing under `src/`, `tests/`, `docs/`, `plugins/`, `.claude/`; no new `spec-panel-*` file exists outside `.dev/`. | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:96` | Task 18 (containment 0.8261) |
| INF-029 | Tables: FR-9 has no missing or doubled pair; every FR-12 contract is in exactly one list; every manifest row has NEW or EXISTING. | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:97` | Task 7 (containment 0.7333) |
| INF-030 | Approval: status is `pending`; no promotion commit exists. | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/source.md:98` | Task 1 (containment 0.8333) |

Postscript: no INF row was dropped; all 30 quotes matched verbatim at their cited lines, so the union coverage figures stand. The one dropped citation is not an INF row.

## Evidence-validator result

- 109 citations re-read in full (64 in M1 to M12, 15 in Checked and fine, 30 in the table above); 108 held, 1 dropped.
- Dropped: `PLAN:175` as evidence for M1. Line 175 is the body of Task 13 (the cross-variant contract table), not an independent-review step; the claim that the word "independent" appears in PLAN only there came from a reviewer card and was not repeated in this report. M1 stands on SRC:81, PLAN:232, PLAN:236-238, PLAN:244, PLAN:246, QA:309 and QA:311, all of which held.
- Imprecise but held: PLAN:219 (the dependency line; the text that Task 17 fills the owner section is at PLAN:221), SRC:120-127 (off by at most one line), QA:27-29, IS:42-43 (no claim rests on it).

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 109` = 0.00

## Recommendations

### Recommendation R-001: Add the W8 independent review to Task 18

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261128-225701/TASK-WF-designSpec-20261128-225701.md` (Task 18 acceptance, lines 232-238)
- **Change:** Add the review step, its output file `work/independent-review.md`, the order review, fixes, re-run checks, save `work/verification.txt`, and the "exists before Task 19" line.
- **Verifier:** `grep -n 'independent-review' <plan>` shows the line in Task 18's acceptance; re-run `/sc:reflect --mode pre` finds no W8 gap.
- **Linked deviation(s):** M1
- **Priority:** P0

### Recommendation R-002: Make "every cited path opens" a check, and commit what OQ-11 cites

- **File:** same plan (Tasks 17, 18 and 19 acceptance, lines 221, 236, 249)
- **Change:** Copy `.dev/issues/` lines into a committed `work/` file graded UNVERIFIED; require root-relative index paths that are tracked or staged and not under `.dev/issues/`; check them with `git ls-tree -r --name-only HEAD` at the findings commit.
- **Verifier:** the three acceptance lines name the check; after implementation `git ls-tree -r --name-only HEAD` lists every path in the evidence index.
- **Linked deviation(s):** M2
- **Priority:** P0

### Recommendation R-003: Fix the Medium findings in the same pass

- **File:** same plan, plus `source.md` for M4 and M9
- **Change:** M3 reword PLAN:201; M4 add the brainstorm folder to SRC:82 and SRC section 9; M5 rewrite PLAN:250; M6 add the pending rule to PLAN:232 and PLAN:238; M7 add the citation line to Tasks 9 to 12 and 18; M8 diff against `git show 44e877319:...` in Task 3. Medium findings do not trigger the workflow repair route; apply them with the blocking repairs on the same copy only if the owner of the plan wants them (they are listed as follow-up candidates).
- **Verifier:** re-read each cited line after the edit.
- **Linked deviation(s):** M3, M4, M5, M6, M7, M8
- **Priority:** P1

### Recommendation R-004: Correct the three labels

- **File:** same plan and `source.md`
- **Change:** M9 add "and an installed copy is removed" (SRC:40); M10 one sentence in Task 16; M11 relabel PLAN:79; M12 "for example" at PLAN:22.
- **Verifier:** re-read the four lines.
- **Linked deviation(s):** M9, M10, M11, M12
- **Priority:** P2

## Notes on this run (disclosed deviations)

- Tier 1 hypothesis card was written inline by the orchestrator (no root-cause-analyst sub-agent), as the protocol's fallback allows.
- Reviewer and calibrator agents had no Write tool; the orchestrator saved their returned text.
- The adversarial merge ran through the `debate-orchestrator` agent, not the `sc-adversarial-protocol` Skill call; it took one gate-resolution round beyond depth standard.
- Reviewer 2's own text says an OpenAI model; its identity is requested-pinned, not verified. All models are `claude-gw-*` aliases, so `t2_vendor_diversity: single` (warning only).
- The orchestrator is the plan author and the executor class is sonnet; the calibrator is also sonnet, so the executor, reviewer and calibrator classes are not pairwise disjoint (only three Anthropic classes exist).
