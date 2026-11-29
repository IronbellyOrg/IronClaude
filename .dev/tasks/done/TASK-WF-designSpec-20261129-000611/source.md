# Design: findings document for the five spec-panel variants (issue 877)

Grounding: index_state: fresh (checked_at 2026-11-28T22:55:11Z, worktree `/home/coder/workspaces/worktrees/IronClaude/issue-877`); codegraph tools used: `codegraph_status`, `codegraph_search` (`_has_corresponding_command`), `codegraph_node` with `symbolsOnly` (`src/superclaude/cli/review/ledger.py`). Each line cited below was read from the file after the graph answer.

- Type: architecture (a document and its evidence flow; no product code is designed)
- Format: spec
- Requirement source: `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md` (FR-1 to FR-17, C-1 to C-9, P-1 to P-6, OQ-1 to OQ-12). Every ID below refers to it.
- Baseline commit: `44e877319` on `origin/integration` (the branch `clayphi/issue-877` is based on it).

## 1. What is being designed

One decision document, `findings.md`, with five decision records, three cross-variant tables and an approval record, plus the evidence files it rests on. It is read by Clay, who approves, amends or rejects it. Nothing is promoted into `src/`, `tests/`, `docs/` or `plugins/` and no command is changed (C-1, C-2). The work ends with the document committed and presented, status pending.

## 2. Design decisions

**D-1. Where the document lives.** `.dev/research/spec-panel-variants-877/findings.md`, with working evidence in `.dev/research/spec-panel-variants-877/work/`.
Why: the merged requirements (section 8) say "under `.dev/issues/877/`", but the story says never to stage anything under `.dev/issues/`, and FR-14 needs the document committed before it is presented. `.dev/README.md` (decision guide, "Research notes or a decision memo") puts memos under `.dev/research/`. C-2 allows writing the findings under `.dev/`. This is a deliberate change to one sentence of the requirements; it is recorded as deviation V-1 in section 9.

**D-2. One file for the decision, many files for the evidence.** `findings.md` follows merged section 8 exactly (twelve sections in that order). Raw outputs (hashes, line counts, diffs, file lists) go to `work/` and are cited by path from `findings.md`. Decision records never embed a full diff; they cite `work/diff-<variant>.diff` and classify each hunk (FR-8).

**D-3. Read-only evidence collection.** Every evidence step is a read-only command (`sha256sum`, `wc -l`, `diff -u`, `grep -n`, `git ls-files`, `gh issue view --repo IronbellyOrg/IronClaude`). No archived test is run and no archived script is executed (OQ-12 option (b): compare the two constants by reading). The commands of one wave are batched under the repository's bash batching policy; their output is saved to `work/`.

**D-4. Order of work follows FR-4 and C-3.** Stoprule, ledger, diffgate, ponytail, armb; then the cross-variant tables; then summary and owner decisions. The ledger record cites the stoprule record.

**D-5. Outcomes are the four names of FR-3 and the definitions section.** keep-and-commit, fold, retire, iterate. The stoprule record's outcome is fixed by the owner's decision (keep-and-commit). The other four are the author's recommendations, which Clay approves or changes. The design does not pre-decide them.

**D-6. The approval gate is a three-state machine with one guard.**

```
 pending ──(Clay's own act, linked)──► approved
    │                              ► approved with amendments
    │                              ► rejected
    └── any change to a record, a manifest row or a named archived source returns the record to pending (FR-14)
```

The guard: the status leaves `pending` only with a link to Clay's comment, review or commit, or a quoted dated message with its source, naming the findings commit. The author never sets it alone. Implementation ends at `pending`.

**D-7. Stop points.** (a) After the plan is written: wait for Clay's go (story). (b) After `findings.md` is written and committed on the feature branch (FR-14: commit before presenting): present it and wait for Clay's go before any push or pull request, and before any promotion. A push or PR opens only with that go.

**D-8. The installer rule is stated as the code states it.** `_has_corresponding_command` (`src/superclaude/cli/install_skills.py:40-57`) returns true only when the name starts with `sc-`, a command file `<name without sc->.md` exists, and the command does not activate the skill by name; a skill for which it returns true is skipped by the installer. The merged requirement C-8 omits the last condition. The manifest check for a skill name therefore reads: strip `sc-`; if a command file of that name exists, check that it does not activate the skill by name. `sc-spec-panel-stoprule-protocol` gives `spec-panel-stoprule-protocol`, for which no command file exists, so it is installed; the check is recorded, not assumed.

## 3. Components

| # | Component | Path | Built from | Requirements |
|---|---|---|---|---|
| K1 | Workspace | `.dev/research/spec-panel-variants-877/{findings.md, work/}` | merged section 8 skeleton | D-1, D-2 |
| K2 | Evidence extracts | `work/anchors.txt`, `work/diff-<variant>.diff`, `work/product-paths-<variant>.txt`, `work/baseline-sections.txt` | read-only commands over the archive and `src/superclaude/commands/spec-panel.md` | FR-1, FR-8, FR-13 |
| K3 | Decision records (5) | `findings.md` section 5 | the twelve-field template (merged section 7) | FR-2, FR-3, FR-5 to FR-9, FR-11 |
| K4 | Cross-variant contract table and #549 port list | `findings.md` section 6 | rows from K3 | FR-9, FR-12 |
| K5 | Shared-model position table | `findings.md` section 7 | `src/superclaude/cli/review/ledger.py` (`SCHEMA = "review-ledger/1"`, line 17) and the variants' own schemas | C-5 |
| K6 | Promotion manifests | `findings.md` section 8 | `product-paths.txt` of each build, flagged NEW or EXISTING at the baseline commit | FR-13 |
| K7 | Owner decisions | `findings.md` section 2 | OQ-1 to OQ-12, with options and the author's recommendation | FR-14, C-5, OQ-9 to OQ-12 |
| K8 | Approval record | `findings.md` section 11 | status `pending`, date, commit | FR-14 |
| K9 | Evidence index | `findings.md` section 12 | every cited path and line | FR-10 |

## 4. Data flow

```
 archive (.dev/experiments/346-validation/phase5/final-bundle/…) ─┐
 mirror  (.dev/research/346-review-loop-experiments/exp346/…)   ──┤
 today's src/superclaude/commands/spec-panel.md @44e877319      ──┼─► K2 evidence extracts ─► K3 records ─► K4, K5, K6 tables ─► K7 owner decisions ─► K8 pending
 src/superclaude/cli/review/ledger.py (review-ledger/1)         ──┤                                   ▲
 research report axis 6.10, Q-38; FINAL-REPORT.md:42            ──┘                              K9 index (every claim graded)
 issues #733 #734 #731 #549 #520 #878 #890 (read-only gh view)  ──► consumers and constraints in K3, K5, K7
```

Each claim carries a grade (VERIFIED with path and line, UNVERIFIED, UNDECIDABLE-BY-EVIDENCE). Installed-state claims are never VERIFIED (FR-2). No figure from `.dev/eval-workspaces/tasklist-review-panel/` supports an outcome (C-4); such figures appear only in an excluded-evidence list in K9.

## 5. Work units (input to the plan)

| Unit | Does | Output | Done when |
|---|---|---|---|
| W0 | Create K1; confirm `git merge-base --is-ancestor 44e877319 HEAD`; confirm no file under `src/`, `tests/`, `docs/`, `plugins/` is modified (`git status --porcelain`) | skeleton `findings.md` with the twelve sections as headings and `pending` approval | skeleton exists; status porcelain is clean outside `.dev/` |
| W1 | Extract evidence (D-3): sha256 and `wc -l` of the five commands and the mirror copies; `product-paths.txt` listing and a NEW or EXISTING flag per row; `diff -u` of each variant command against today's command; section lines of today's command | K2 files | FR-1 acceptance recomputes to the stated prefixes; each diff file exists |
| W2 | Stoprule record (FR-2, 5, 8, 9, 13, 17; field 12 template) including the five #733 gate fields, the rubric sha256, the hunk classification, the 16-row reconciliation, the modules the copied tests import from outside the 16 rows, and OQ-12 (b) | stoprule record and manifest | every file has an archive and a target path; rubric full sha256 recorded; no hunk unclassified |
| W3 | Ledger record (FR-6) with the field map against `review-ledger/1` and the #520 statement; cites W2 | ledger record | map covers every top-level field of the variant schema |
| W4 | diffgate, ponytail, armb records (FR-7) | three records | each conditional statement present for its chosen outcome |
| W5 | Tables: contract dispositions (FR-9, twelve named contracts), port list (FR-12, three lists), shared-model position (C-5) | sections 6 and 7 | no pair missing or doubled; every contract in exactly one list |
| W6 | Manifests for each keep-and-commit or fold record (FR-13, D-8 skill-name check, #878 check named) | section 8 | every row flagged NEW or EXISTING; "missing" archive sources marked |
| W7 | Summary, decisions asked of the owner (OQ-1 to OQ-12, with the merged spec's recommendations unless the findings change them), risks, open questions, evidence index (FR-10), approval record `pending` (FR-14) | sections 1, 2, 3, 4, 9, 10, 11, 12 | summary table has five rows; every claim graded |
| W8 | Verification (section 7) and a fresh independent review of `findings.md` against the merged requirements | verification output saved in `work/verification.txt` | all checks pass or each failure is a recorded finding |
| W9 | Commit `findings.md` and `work/` on the feature branch (never anything under `.claude/` or `.dev/issues/`); stop (D-7b) | one commit | commit contains only `.dev/research/spec-panel-variants-877/**` and `.dev/tasks/**` |

## 6. Interfaces and consumers

- **Clay**: reads K7 first, then K3 records in order; answers by a linked act (D-6).
- **#549 plan**: reads K4's three lists; pending or retired contracts never appear as unconditional instructions (FR-12).
- **#733, #734, #731**: read the stoprule record (FR-5): the five gate fields, the exception for `stoprule.py`, the owner of `## Unattended mode` (#734), and the order question OQ-11.
- **#878**: its front-matter check runs over promoted command files; it is named on each manifest and is not run now because no command file is promoted (C-6).
- **Pull request**: after approval the decision table is copied into the PR body (FR-15); the story's "Decided for this work" block goes into the PR body as well.

## 7. Verification (read-only, saved to `work/verification.txt`)

1. Structure: `findings.md` has the twelve sections in order; each of five records has twelve numbered fields; every outcome is one of the four allowed names; the stoprule record's outcome is keep-and-commit.
2. Evidence: every row of the evidence index has a path; every VERIFIED claim cites path and line; `grep` finds no figure of `.dev/eval-workspaces/tasklist-review-panel/` outside the excluded-evidence list; no model-name or debate-ID text from the brainstorm appears.
3. Gate: `git diff --name-only 44e877319..HEAD` lists only `.dev/**`; `git status --porcelain` shows nothing under `src/`, `tests/`, `docs/`, `plugins/`, `.claude/`; no new `spec-panel-*` file exists outside `.dev/`.
4. Tables: FR-9 has no missing or doubled pair; every FR-12 contract is in exactly one list; every manifest row has NEW or EXISTING.
5. Approval: status is `pending`; no promotion commit exists.

## 8. Traceability

| Requirement | Design element |
|---|---|
| FR-1, FR-2 | W1, K2, K3 field 1, W7 evidence disclosure |
| FR-3, FR-4 | D-4, D-5, W2 to W4 |
| FR-5 | W2 |
| FR-6 | W3, K5 |
| FR-7 | W4 |
| FR-8 | W1 (diffs), W2 to W4 (classification) |
| FR-9, FR-12 | W5, K4 |
| FR-10, C-4 | section 4, K9, check 2 |
| FR-11 | iterate records only; each states its test (no iterate test is run) |
| FR-13, FR-16, FR-17 | W6 (manifests and proposed cases); no test is written or run now |
| FR-14, FR-15 | D-6, D-7, K8, W9 |
| C-1, C-2 | D-1, D-3, check 3 |
| C-5 | K5, K7 |
| C-6, C-7, C-8, C-9 | W6, D-8, W2 |
| OQ-1 to OQ-12 | K7 (asked, not answered here) |

## 9. Deviations from the merged requirements, and limits

- **V-1. Location.** The findings document goes under `.dev/research/spec-panel-variants-877/`, not `.dev/issues/877/` (D-1).
- **V-2. Installer rule wording.** C-8 is read as D-8 states it. The merged text is not edited; the findings document uses the exact rule.
- **V-3. Stop point.** FR-14 says the findings document is committed before it is presented. The design commits locally on the feature branch and presents it, then waits before any push or pull request (D-7b). This satisfies "commit before presented" and the story's "wait for Clay's go before any change".
- **Limit.** The variants' installed state and the issue's archive folder are not reachable from this machine; nothing about them is VERIFIED.
- **Limit.** Whether the copied stoprule tests pass at HEAD is UNVERIFIED (OQ-12); the design reads the two constants and does not run tests.
- **Not decided here.** The outcomes of ledger, diffgate, ponytail and armb, and the answers to OQ-1 to OQ-12. They are Clay's.

## Revision 1

- Replaces package: TASK-WF-designSpec-20261128-225701 (archived under .dev/tasks/archive/TASK-WF-designSpec-20261128-225701/)
- Review report: .dev/reflect/pre-designSpec-20261128230719/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
