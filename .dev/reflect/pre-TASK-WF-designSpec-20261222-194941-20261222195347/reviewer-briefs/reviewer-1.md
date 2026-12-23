# Reviewer 1 brief (persona: analyzer)

You are reviewer 1 of 2 in a Tier 2 reflection review (UC-1, pre-execution). Under review: a plan (tasklist) against the design spec it was built from, BEFORE anyone runs it. The question: if an executor carries out this plan task by task, does it deliver the spec and the acceptance criteria REQ-1591001 to REQ-1591004, and does anything in the plan fail, contradict the spec or its rollout order, or cannot be met as written?

Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1591 (read-only for you). Plan: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md. Spec: .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md. Requirements the spec was derived from: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md.
Your lens: root cause and deviation. Look for tasks that contradict the spec or the requirements, ordering and dependency errors, false statements about the repository, and acceptance lines that cannot pass.
## How to grade
Grade every finding by what changes if the flawed text is corrected, never by a label.
- Blocking (state which limb and the affected action): Decision (correcting it would change a named decision, recommendation, order, destination, required behaviour, acceptance check or quoted number the plan or a later task rests on; an acceptance line that cannot be met as written counts here); Missing (a required deliverable, section, behaviour or step named by the spec, the requirements or the acceptance criteria is absent in substance); Safety (following the text would lose or expose data or a secret, break a safety boundary, or act outside the declared scope).
- Medium: a real defect in substance that nothing named rests on.
- Note: a defect of form only (wording, a wrong label or line number on a true statement).
Unknown is not no: if you cannot establish who consumes a flawed item, say `consumer-unknown` and keep your own grade.

## What to return
Return ONLY one YAML document (no prose outside it) with these keys:
reviewer_model_self_report: <one line naming the model you are running as>
findings:            # at most 12, most severe first
  - id: R<N>-1
    grade: Blocking(Decision) | Blocking(Missing) | Blocking(Safety) | Medium | Note
    claim: <one or two sentences>
    citations:       # 1 to 4; every one must be Read by you before you write it
      - {path: <repo-relative>, line_start: <n>, line_end: <n>, quote: "<verbatim, at most 200 chars>"}
    affected_action: <what an executor or a later task does wrongly because of this>
    fix: <one concrete edit: file, task number, the change>
t1_findings_verdicts:   # one row for each of F1 to F12 of the card (F10 is the "verified clean" claim: check it)
  - {id: F1, verdict: agree | disagree | regrade, your_grade: <grade>, evidence: "<what you Read and saw, with path:line>"}
coverage_audit:         # what you found outside the card
  - <one line each, or an empty list>
Rules: a finding whose citation you did not Read is dropped. Do not agree with a card finding before you Read its cited line. Do not invent a requirement the spec does not state. You are read-only: you run no command and edit no file; you only Read, Grep and Glob.

---
## T1 card excerpt

### Findings (each tagged Grounded with file:line, or [INFERRED])

F1. Task 15 points at a plugin mirror that does not exist, and its acceptance line cannot be met. Plan line 233: "Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` ... and its `plugins/superclaude/` copy"; plan line 239: "both skill copies are byte-identical". `ls plugins/superclaude/skills` lists no pr-submit, reflect, troubleshoot, auggie or post-release directory (artifacts/verify_refs.out lines 64-69: "NOT-TRACKED-IN-PLUGINS skills/sc-pr-submit-protocol/SKILL.md"). Task 16 (plan line 249) correctly says "where a copy is tracked"; Task 15 does not. [Grounded]

F2. A file the design names is edited by no task. Spec line 113: "`skills/sc-git-protocol/refs/commit.md` and `SKILL.md` | one sentence naming the `bulky-evidence` reason". Grep of the plan for `refs/commit.md` and `sc-git-protocol/SKILL` returns no match. Both files exist and both have tracked plugin mirrors (artifacts/verify_refs.out lines 54-55). Task 9 edits only `scripts/` of that skill. [Grounded]

F3. The plan's order contradicts the requirements' rollout order and its stated reason. Requirements line 312-313 (merged-requirements.md): "S4 `/sc:implement` and `/sc:workflow` producers ... S5 Guard wiring. The stage-plan check ... It comes after S4 so that in-flight runs get the helper before they get the refusal." Spec line 137 has the same order (S4 then S5). The plan puts the stage-plan guard (Task 9, plan lines 144-158) and the repairable refusal (Task 10) in Phase 6, before the protocol wording of Tasks 11-13 (Phase 7). Between Task 9 and Task 13 the executor of this very plan still writes raw `.log` evidence under the old wording. [Grounded for the order; the harm to this run is [INFERRED]: it depends on which copy of the git helper the executor loads after `make sync-dev`]

F4. Task 8 misses two `-qq` mentions. `tests/ci_support/test_selection_check.py:661` runs `--collect-only -qq` (it reads `record.json`, not stdout lines, so it still passes) and `docs/developer-guide/test-suite-and-ci.md:89` shows `ARGS="--collect-only -qq"` as the example that Task 8 changes in the Makefile comment (Makefile:25). Plan lines 133-140 name neither. [Grounded; impact on tests is nil, the doc example goes stale]

F5. The design's open fact is never checked. Spec line 141: "Open facts not checked in this design: ... whether `saved-paths.txt` lists each member of `ignored.tar.gz`". Requirements line 314 (S6) asks for "a test confirming that `saved-paths.txt` lists spool members". Grep of the plan for `saved-paths` returns nothing. The summary's `raw:` pointer (REQ-1591002) is only resolvable by a reader if the archive lists the spool members. [Grounded]

F6. Task 3 carries a garbled rule. Plan line 62: "the summary holds no tab-free CR". Requirements line 107 states the rule: "a CR before LF is dropped and any other lone CR is written as the two characters `\r`". The word "tab-free" has no source and an implementer cannot test it. [Grounded]

F7. Task 6 omits `[--limits <file>]` of the `check` verb (spec line 65). The requirements never mention `--limits` (0 hits), so the design added it; with no task naming it, its reader (the policy's limits table) is unspecified. [Grounded]

F8. Task 9 says to allow `cat-file -s` and `--batch-check` in `vcs_rules.py` "only if they are not already allowed"; they already are (`vcs_rules.py:199`: `"cat-file": _spec(["-e", "-t", "-s", "-p", "--batch", "--batch-check", "--buffer"])`). The clause is vacuous. [Grounded]

F9. Gate is only at the end. Requirements line 306: "Each slice is its own commit and passes `make test`, `make lint` and `make verify-sync` on its own." The plan states `make test` / `make lint` only at Task 8 (plan line 140) and Task 17 (plan line 266); the Constraints (plan line 19) require only `make sync-dev` and `make verify-sync`. [Grounded]

F10. Verified clean: every file named by a task exists (artifacts/verify_refs.out lines 1-50); every cited line matches the file (pyproject.toml:107-111, ci_selection.py:1139-1140, test_serial_guard.py:32, Makefile:25, .gitignore:85-92, .pre-commit-config.yaml:140, vcs_plan.py:1312 and 1317 and 1856 and 2349, worktree_cleanup.py:77-79 and 2966 and 4321, commit-step.md:145 and 152, retry.md:26 and 58 and 69, SKILL.md of implement 140-157, main.py:627); the two pinned test ids of Task 8 exist (test_selection_trials.py:211, test_serial_guard.py:54); the tracked plugin mirrors named for Tasks 2, 3, 9, 10, 11, 12, 13 exist. [Grounded]

F11. The range check of Task 15 may refuse this branch's own history. Plan line 240: "The CI job passes on the current branch history, shown by running the same command locally". Rule E3 (plan line 47: "any `.dev/` file over a calibrated size") and rule E1 (plan line 47) cover every `.dev/` path, and the branch the executor commits will carry `.dev/tasks/` package evidence and any `.dev/` file the run adds. Nothing in the plan says how the executor handles a legitimate large `.dev/` file of this branch. [INFERRED: depends on the limits Task 1 derives]

F12. Task 6 loads the policy from the installed copy before the checkout copy (plan line 105: "looking first in the installed copy ... then the project's synced copy ... then the checkout source folder"). During this run the installed copy can be older than the checkout copy that Tasks 2 and 3 edit, so the new `check` verb can run a stale or absent policy. [INFERRED; the lookup order itself is Grounded at plan line 105 and spec line 68]

### Recommendation

Repair F1, F2 and F3 before `/sc:implement`; add the saved-paths check (F5) and a per-task gate sentence (F9); reword F6; F4, F7 and F8 are notes. Checks after each repair: a Grep of the plan for `sc-git-protocol/refs/commit.md` (F2), for `saved-paths` (F5), for `tab-free` (F6) and for `plugins/superclaude/` in Task 15 (F1); and Task 9 listed after Task 13 in the plan (F3).

## Grounding hunks

codegraph run state: index_state=error (graph:parse_failed) checked_at=2026-12-22T19:40:05Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1591 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1591

The codegraph index is not usable; audit with Read, Grep and Glob only.

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:144-170

`````markdown
## Task 9: Add the bulky-evidence check to the stage planner

Depends on: Task 3

In `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` import the policy beside `vcs_rules` and add a check over the assembled `commit_paths` in `plan_stage`, right after `commit_paths = sorted(set(kept) | extra)` (line 1312) and before the pathless list cap (line 1317). It is a new check, not an entry in `REFUSING_WHYS`, because the refusal filter at line 1305 only tests skipped paths. Byte source per mode: path and ledger modes commit with `commit --only`, so size and line count come from the work-tree file; the pathless commit uses the index, so size comes from the index blob. A hit returns `_empty_plan("refused", "bulky-evidence", detail, head, skipped_list)` with one refusal line per hit. In `plan_ledger` with `candidate=True` run the same check over the blobs of the candidate tree built by `_tree_with` (around line 1855). Add the new reason text beside `_REFUSAL_TEXT`, allow the git verbs needed (`cat-file -s`, `--batch-check`) in `vcs_rules.py` only if they are not already allowed, and copy the changed files byte-identically to `plugins/superclaude/skills/sc-git-protocol/scripts/`. The command stays read-only.

Covers: REQ-1591003

Acceptance criteria:
- `tests/vcs/test_stage_plan_bulky_evidence.py` is written first: in a temporary repository it stages a 400 KiB raw task log and a full retry prompt copy, both below 1000 KB, and runs the real `vcs stage-plan`; on the base commit it returns `ok` and the assertion fails, and after the change it returns `refused` with reason `bulky-evidence`; a compliant summary and an elided prompt return `ok`.
- Tests cover a file that grows after the first plan in pathless and `--only` modes, and a candidate-tree case.
- A pathless commit over the list cap that holds a bulky file reports `bulky-evidence`, not `too-many-paths`.
- A mechanical guard catches prohibited bulky evidence at the commit planner while `git add .dev/tasks` still stages the packages as before.
- `tests/vcs/test_stage_plan.py` and the other tests under `tests/vcs/` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-git-protocol/scripts/vcs.py:449

## Task 10: Make an uncited bulky-evidence refusal repairable

Depends on: Task 9

In `_retry_decision` of `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` (around line 2349) treat a previous refusal with reason `bulky-evidence` like `hook-rewrite-evidence`: a retry is allowed without a product re-review when the product paths equal the accepted tree, and a refusal with reason `bulky-evidence-cited` (a cited path changed after it was cited) is never retried automatically. Update `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md` (the refusal rule near line 145 and the retry rule near line 152) and its plugin copy so the executor repairs an uncited path with `superclaude evidence capture --from` and a later flagged run retries, while a cited path stops with `E-COMMIT-REFUSED reason=bulky-evidence-cited` and the owner choices. Update the pinning tests named by the changed wording.

Acceptance criteria:
- `tests/vcs/` gains a test showing reconcile names `retry` after a `bulky-evidence` refusal once the file is replaced by a summary, and `stop-unsettled` after `bulky-evidence-cited`.
- The sidecar `refused` line grammar accepts both reasons without a regex change, shown by a parse test.
- `tests/skills/test_implement_commit_rules.py` and the commit-step wording tests pass with the updated text, and both copies of `commit-step.md` are byte-identical.

`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:229-241

`````markdown
## Task 15: Add the pull-request range check and the CI job

Depends on: Task 6

Add an offline job `evidence-guard` to `.github/workflows/test.yml` for `pull_request` into `master`, `integration` and `staging` that checks out with `fetch-depth: 0`, installs the project, and runs `superclaude evidence check --range origin/${{ github.base_ref }}...HEAD` with no secrets and no archive credentials. Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (the Wave 0 pre-PR checks near line 328) and its `plugins/superclaude/` copy so the pre-PR checks run `superclaude evidence check --range origin/integration...HEAD` before the first push and stop with `E-EVIDENCE-GUARD` and the refusal lines on a refusal. State in the skill text that the job protects a merge only when the repository owner makes it a required check. Update the pr-submit wording tests that pin the pre-PR check list.

Covers: REQ-1591003

Acceptance criteria:
- A workflow test parses `.github/workflows/test.yml` and shows the job exists, has `fetch-depth: 0`, and uses no `secrets.` reference.
- A wording test shows the pr-submit pre-PR text names the range check and the stop code, and both skill copies are byte-identical.
- The CI job passes on the current branch history, shown by running the same command locally and recording the exit code in `./artifacts/range-check.md` through `superclaude evidence capture`.
- A mechanical guard also runs in CI so the rule holds even when an agent forgets it.
`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:58-70

`````markdown
## Task 3: Add the summary header parser and consistency check

Depends on: Task 2

In `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` (and its plugin copy) add `parse_summary_header(text)` returning a header mapping or a HeaderError. The header lines, in order after any caller-kept first lines, are `argv:`, `exit code:` (a number or `none`), `result:` (`pass`, `fail`, `error`, `interrupted` or `not-run`), `complete:` (`yes` or `no`), `summary:` (`kind=`, `kept=`, `of=`, `truncated=`) and `raw:` (`.dev/evidence/<owner>/<file> sha256=<64 hex> bytes=<n> lines=<n> redactions=<n|unknown>`). Consistency checks: `complete: no` never pairs with `result: pass`; `exit code: none` only with `result: not-run` or `interrupted`; counts are non-negative integers; the file ends with exactly one line feed; the summary holds no tab-free CR. Kept blocks open with `@@ raw <a>-<b> sha256=<hex>` using one-based inclusive line ranges.

Covers: REQ-1591002

Acceptance criteria:
- `tests/vcs/test_evidence_policy.py` gains cases: a summary whose header pairs `complete: no` with `result: pass` is refused, and a pytest run with exit code 5 is accepted only as `result: not-run`.
- A summary without a final line feed, with a malformed `raw:` hash, or with a range where `a` is greater than `b` is rejected with a named reason.
- The workflow launch-evidence shape (first line the launch result line, second line `argv:`) is accepted when those two lines precede the header, and the typed `result:` line never replaces the first launch line.
- Both module copies stay byte-identical and `make verify-sync` passes.
`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md:133-140

`````markdown
## Task 8: Remove default verbosity with its collection callers

In `pyproject.toml` remove `"-v"` from `addopts` (lines 107 to 111), keeping `--strict-markers` and `--tb=short`. In the same change update `scripts/ci_selection.py` (the `_collect` command at line 1140 and its docstring at line 1139) and `tests/ci_support/test_serial_guard.py` (the collection call near line 32) from `-qq` to `-q`, and the example comment near line 25 of `Makefile` to `--collect-only -q`, because those callers read node ids only because `-v` from `addopts` cancels one `-q`. Leave `.github/workflows/test.yml` pytest calls unchanged; they pass `-v` themselves.

Acceptance criteria:
- `tests/ci_support/test_selection_trials.py::test_the_real_collection_returns_one_id_per_line` and `tests/ci_support/test_serial_guard.py::test_collection_succeeds_without_the_worker_variable_and_lists_every_test` pass with `-v` gone from `addopts`.
- A quiet `uv run pytest` run still lists every failed test id in its short summary, shown by one test that runs a failing sample under a temporary config.
- `make test` passes in full and a grep of `scripts/`, `tests/`, `Makefile` and `.github/` finds no consumer of per-test result lines that this change breaks.
`````

### .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md:304-314

`````markdown
## 13. Rollout slices (dependency order)

Each slice is its own commit and passes `make test`, `make lint` and `make verify-sync` on its own. Closes: C-012.

1. **S0 Calibrate per kind (read-only).** Measure each registry kind separately from verified non-raw examples only, excluding `*.log`, `gate-*`, `t*-lc*` and any file with pytest result lines (`::` followed by PASSED, FAILED, ERROR or SKIPPED); include the workflow kinds `old-plan.md`, `prior-findings.md`, `plan.diff`. Set each summary cap, each kind limit, the generic decision-file limit, E2's margin, E3 and the E5 range budget, and record the numbers in the plan. Stop and report when a derived limit would refuse a verified legitimate file, would not refuse the raw fixtures, or is not below the median of the excluded raw files where that population exists; report insufficient samples rather than inventing a threshold. Closes: INV-024, C-007.
2. **S1 Kernel and policy.** Add `src/superclaude/evidence/` and the `superclaude evidence` CLI group (`capture`, `check`), the pure policy module beside the git helper, FR-001 to FR-013, FR-021 and their unit tests. The behavioural red test (AC-02) is written first and its failure on the base commit is recorded. Closes: C-013.
3. **S2 Archive safety (FR-019, FR-027).** Never-drop, weight 1 per owner folder, skip protection, reworded messages, and the backup-ownership handoff. This must land before any producer writes to the spool. Closes: X-006, INV-011.
4. **S3 pytest `-v` (FR-020)** together with both collection callers and the `Makefile:25` example. Run the full suite. Closes: INV-020.
5. **S4 `/sc:implement` and `/sc:workflow` producers** (P1 to P8, P13, FR-022 to FR-026) with their wording, pinning tests (section 14) and plugin mirrors. This is the bulk of the measured lines.
6. **S5 Guard wiring.** The stage-plan check (FR-016, AC-02 turns green), the pre-commit hook (FR-014) and the `/sc:pr-submit` range check (FR-017); then the CI job (FR-015), advisory for one week, after which the owner makes it required (Q2). It comes after S4 so that in-flight runs get the helper before they get the refusal.
7. **S6 Other producers (P9 to P12)** with their tests, the closing of inventory rows P15 to P23, plus a test confirming that `saved-paths.txt` lists spool members.
`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:98-115

`````markdown
## 6. Producer changes (protocol text, source of truth `src/superclaude/`)

Rows P1 to P14 of the requirements, grouped by file so each file is edited once:

| File | Edits |
|---|---|
| `skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` | line 20 and 29 (R): evidence file is the `.md` summary written by `capture`; examples renamed |
| `skills/sc-implement-protocol/refs/managed-workspace.md` | lines 33-34 (R): evidence is a summary; delegate raw output goes to the spool |
| `skills/sc-implement-protocol/SKILL.md` | G0 text after Q1, after Q6 |
| `skills/sc-implement-protocol/refs/retry.md` | step 0 (lines 58-61 (V)): `extras-<k>.md`; step 2 (line 69 (V)): `attempt-<k>.md` through `capture`, replacing the 256 KiB cut; line 73 (V): adviser citations name `.md`; line 26 exception |
| `skills/sc-implement-protocol/refs/qa.md` | saved prompt (line 367, R): elided copy; one sentence that an elision line is slot content; line 374-379 (R): resend rule and superseded globs |
| `skills/sc-implement-protocol/refs/commit-step.md` | line 145 and 152 (V): `bulky-evidence` repairable, `bulky-evidence-cited` stops |
| `skills/sc-implement-protocol/refs/ledger.md` | example at line 259 (R) |
| `skills/sc-reflect-protocol/SKILL.md`, `skills/sc-troubleshoot-protocol/SKILL.md`, `skills/sc-auggie-review-protocol/SKILL.md`, `skills/sc-post-release-protocol/SKILL.md` | lines in P9 to P12 (R): raw output to the spool |
| `skills/sc-pr-submit-protocol/SKILL.md` | G4 range check |
| `skills/sc-git-protocol/refs/commit.md` and `SKILL.md` | one sentence naming the `bulky-evidence` reason |

Every edit is made in `src/superclaude/` first; `make sync-dev` then `make verify-sync`; the `plugins/superclaude/` mirror files named by the pinning tests stay byte-identical. No primitive names a `src/superclaude/` path (CLAUDE.md rule); skills name `superclaude evidence ...` only. Rows P15 to P23 stay an inspection list closed in the plan.
`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md:135-141

`````markdown
## 10. Order of work (slices)

S0 calibrate limits (read-only measurement script and recorded numbers); S1 K1, K2, K3 and the red test; S2 A1 archive change; S3 `-v` with both collection callers; S4 `/sc:implement` and `/sc:workflow` protocol text with pins and mirrors, G0; S5 G2/G2b, G1, G4, then G3; S6 other producers. Each slice passes `make test`, `make lint`, `make verify-sync` on its own.

## 11. Risks and open items

Same as requirements section 15 and 17. Open facts not checked in this design: whether pre-commit is installed for workers; whether the CI job becomes a required check (owner setting); whether `saved-paths.txt` lists each member of `ignored.tar.gz`; exact S0 limits. The design does not depend on the first two.
`````

## Coverage slice

Rows of the coverage matrix that need a judgement (3 unmatched, 3 matched only by a loose word overlap):

| Requirement | Source | Spec line | Match | Tasks | Ratio |
|---|---|---|---|---|---|
| INF-005: candidate-tree re-check | inferred | 19 | none | - | 0.5 |
| INF-018: `bulky-evidence-cited` is excluded and stays an owner stop. | inferred | 58 | none | - | 0.4 |
| INF-019: superclaude evidence check   --staged | --range <a>...<b> [--limits <f | inferred | 65 | containment | T6 | 0.875 |
| INF-029: one sentence naming the `bulky-evidence` reason | inferred | 113 | containment | T9 | 0.6 |
| INF-034: S4 `/sc:implement` and `/sc:workflow` protocol text with pins and mirr | inferred | 137 | none | - | 0.111 |
| INF-035: Each slice passes `make test`, `make lint`, `make verify-sync` on its  | inferred | 137 | containment | T2 | 0.714 |
