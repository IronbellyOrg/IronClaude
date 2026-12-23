# Reviewer 1 brief (persona: analyzer)

You are reviewer 1 of 2 in a Tier 2 reflection review (UC-1, pre-execution). Under review: a plan (tasklist) against the design spec it was built from, BEFORE anyone runs it. The question: if an executor carries out this plan task by task, does it deliver the spec and the acceptance criteria REQ-1591001 to REQ-1591004, and does anything in the plan fail, contradict the spec or its rollout order, or cannot be met as written?

Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1591 (read-only for you). This is the SECOND review: the plan was regenerated after a first review (report .dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/REPORT.md, merged register .dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/adversarial/merged-output.md; its 21 findings M-01 to M-21 are also listed in the spec's section Revision 1). Besides the usual question, check that each of those findings is fixed in the plan and that the regeneration introduced no new defect. Plan: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md. Spec: .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md. Requirements the spec was derived from: .dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md.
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
t1_findings_verdicts:   # one row for each of F1 to F6 of the card (F6 is the "verified clean" claim: check it)
  - {id: F1, verdict: agree | disagree | regrade, your_grade: <grade>, evidence: "<what you Read and saw, with path:line>"}
coverage_audit:         # what you found outside the card
  - <one line each, or an empty list>
Rules: a finding whose citation you did not Read is dropped. Do not agree with a card finding before you Read its cited line. Do not invent a requirement the spec does not state. You are read-only: you run no command and edit no file; you only Read, Grep and Glob.

---
## T1 card excerpt

### Findings (each tagged Grounded with file:line, or [INFERRED])

F1. Task 18 cannot do what its acceptance line says for the run's own cited logs. Task 18 converts each raw log of the package with `capture --from` and requires `superclaude evidence check --range origin/integration...HEAD` to exit 0 "after the conversion" (plan line 301). But (a) Task 6 makes `capture --from` refuse `cited-evidence` for any path named by a ledger `evidence=` token (plan line 121), and the ledger of this run cites its own raw logs and is append-only; (b) `--range` reads commits (plan line 121: "every commit introduced by the range"), so it does not see raw logs that are still uncommitted. The "or states that the pre-commit hook is not installed" branch of the same bullet (plan line 301) is the only branch that can be met for cited files. [Grounded]

F2. The slice rule contradicts itself. Plan line 27: "A slice becomes its own commit only when the person typed `--commit-tasks` ... so a slice of more than 3 tasks is committed in parts at task boundaries". The requirement is "Each slice is its own commit" (requirements line 306). A slice committed in parts is not its own commit; the plan resolves the conflict for the 3-task cap by dropping the rule for slices S1 (5 tasks) and S5 (4 tasks). [Grounded]

F3. Task 8 points at a test that may not exist. Plan line 159: "shown by a test next to the existing allow-list test". `grep` of `tests/` for the key list finds `cleanup.claim` only as a value in `tests/issue_pipeline/test_handoff_cli.py:218` and `:249`; no test of an unknown `cleanup.` key was found. The allow-list itself exists (`src/superclaude/cli/issue_pipeline/handoff.py` lines 463 to 471, `SET_KEYS`). [Grounded for the grep; whether a refusal test exists elsewhere is [INFERRED] unknown]

F4. Task 6 carries many deliverables (the capture verb with two modes, the check verb with four inputs, the policy lookup, the roster test update, the lookup tests), which strains the template rule that each Task heading is one implementable change. [INFERRED: judged from the task text; no check that the executor cannot do it]

F5. The `check` inputs are not stated to be exclusive or combinable. Plan line 121 lists `--staged`, `--range`, `--files` and `--limits`; nothing says whether two of the first three may be given together or what a call with none does. [Grounded]

F6. Verified clean: each of the 21 merged findings of the first review is addressed by a named task (M-01 ordering: Tasks 10 to 12 before Tasks 13 and 14, `Depends on: Task 12` in Task 13; M-02 Task 16; M-03 Task 13; M-04 and M-19 Task 1; M-05 Task 8; M-06 and M-21 Task 7; M-07 Constraints slice table; M-08 Task 12; M-09 and M-10 and M-14 and M-18 Task 6; M-11 Task 13; M-12 Tasks 3 and 5; M-13 Task 16; M-15 Task 9; M-16 Task 13; M-17 Tasks 4, 6, 7 and 14; M-20 Task 18). The plan passes the workflow gate checks run by the orchestrator: 18 contiguous task numbers, 9 phases, `Depends on` names only a lower task, REQ ids only on `Covers:` lines, no numbered or checkbox line, no absolute path, `Start state:` bullets on Tasks 6, 8, 13 and 15. The files named by the new tasks exist and their cited lines match (handoff.py 463-471, WORKER-CONTRACT.md:73 and :461, worktrees.md:17, test_cli_registration.py:34, test-suite-and-ci.md:89, vcs.py:449, main.py:627). [Grounded]

### Recommendation

Rewrite the Task 18 acceptance bullet so that it names `check --files` or `--staged` over the package's evidence and drops the conversion of cited logs (F1); state the slice-commit rule without "committed in parts" (F2); name the allow-list test Task 8 adds (F3). F4 and F5 are notes. Checks after each repair: a Grep of the plan for `exits 0 after the conversion` (F1), for `committed in parts` (F2) and for `allow-list test` (F3).

## Grounding hunks

codegraph run state: index_state=error (graph:parse_failed) checked_at=2026-12-22T19:40:05Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1591 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1591

The codegraph index is not usable; audit with Read, Grep and Glob only.

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:20-37

`````markdown
- No installed skill, command or reference names a `src/superclaude/` path; they call `superclaude evidence ...` only.
- The always-staged rule for `.dev/tasks/` is unchanged in wording and effect, and the existing `.gitignore` re-allow lines for logs under `.dev/tasks/` and the 1000 KB `check-added-large-files` setting stay as they are.
- The launch-level pre-push hook `src/superclaude/hooks/scripts/launch-level-pre-push.sh` is not changed.
- No git history rewrite, no new storage service, no network call from the new code. No secret value appears in any summary, spool file, test fixture or message; test tokens are built from parts at run time.
- Limits for each evidence kind come from the measurement of the first task, never from a guess; a derived limit that would refuse a verified legitimate file, or an output with too few samples, stops the rollout and is reported to the owner.
- Pure policy code uses only the Python standard library, because `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` runs under `uv run --no-project`.
- New text added to this plan's edited files and to the plan itself has no numbered lines, no requirement id outside a `Covers:` line, no absolute path and no package-folder prefix (package-relative `./...` or repo-relative paths only).
- Rollout slices of the requirements and the tasks that deliver them (S0 to S6). At the end of each slice `make test`, `make lint` and `make verify-sync` pass. A slice becomes its own commit only when the person typed `--commit-tasks` for the run (the executor commits only then, at most 3 tasks per commit, so a slice of more than 3 tasks is committed in parts at task boundaries); otherwise the whole run ends in one commit after the last slice. No rule asks for one commit per task.

| Slice | Content | Tasks |
|---|---|---|
| S0 | calibrate limits | Task 1 |
| S1 | policy, parser, capture command | Tasks 2 to 6 |
| S2 | archive safety and backup handoff | Tasks 7 and 8 |
| S3 | pytest verbosity | Task 9 |
| S4 | producer wording for the workflow and implement protocols | Tasks 10 to 12 |
| S5 | guard wiring: stage planner, pre-commit hook, pull-request check, CI | Tasks 13 to 16 |
| S6 | other producers and the inventory closure | Tasks 17 and 18 |
`````

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:117-131

`````markdown
## Task 6: Add the evidence command group and register it

Depends on: Task 5

Create `src/superclaude/cli/evidence/cli.py` with the click group `evidence` and two verbs, register it in `src/superclaude/cli/main.py` after the `estimate_group` registration with `main.add_command(evidence_group, name="evidence")`, and in the same task add `evidence` to `EXPECTED_TOP_LEVEL_COMMANDS` in `tests/cli/test_cli_registration.py` (that test fails when a top-level command is added without it). `capture --kind <k> --out <summary.md> --owner <id> [--keep-first <n>] -- <argv...>` runs argv, streams stdout and stderr together to the spool, writes the summary, and exits with argv's exit code, or non-zero with `E-EVIDENCE-CAPTURE <why>` on a capture failure even when argv exited zero. `capture --kind <k> --from <file> --out <summary.md> --owner <id>` moves existing output into the spool and summarizes it, refusing `cited-evidence` for a path named by a ledger `evidence=` or `notes@` token or by a `file:line` citation in any brief, saved review, advice or notes file of the same owner. `check` takes `--staged` (the index against HEAD), `--range <a>...<b>` (every commit introduced by the range), `--files <path>...` (the work-tree bytes of files that are written but not staged) and the optional `--limits <file>` (a JSON object mapping a kind to `[max_lines, max_bytes]`; a file that is unreadable, names an unknown kind or holds a non-integer or negative value exits 2 with a named reason; a valid file overrides the default of each kind it names and no other). Every verb prints one line per problem. `check` exits 0 allow, 1 refuse, 2 cannot decide. The command loads `vcs_evidence.py` by file path, looking first in the installed copy of the sc-git-protocol skill scripts under the user's home Claude folder, then in the project's synced copy, found under the git top-level of the current directory (`git rev-parse --show-toplevel`), then in the checkout source folder `src/superclaude/skills/sc-git-protocol/scripts/` under the same top-level as the labelled last fallback, and stops with `E-EVIDENCE-POLICY-MISSING` when none exists, never falling back to writing raw output.

Covers: REQ-1591002

Acceptance criteria:
- `tests/evidence/test_capture.py` shows `capture -- false` exits 1 and still writes the summary and the spool, a spool write failure writes no summary, and a nonzero exit follows a capture failure when argv exited zero.
- `tests/evidence/test_check.py` shows add-then-delete in a range is refused, a whole-package move of unchanged bytes is allowed, a force-added `.dev/evidence/` file is refused, an empty range and a 500-commit range are read, a git failure gives exit 2, an unstaged bulky file given with `--files` is refused, and a valid and an invalid `--limits` file behave as stated.
- The lookup tests run in a temporary repository with the home folder pointed at a temporary folder: sentinel copies in the installed, project and checkout places show the order, and with all three absent `check` exits non-zero with `E-EVIDENCE-POLICY-MISSING` and writes nothing.
- `uv run superclaude evidence --help` lists `capture` and `check`, and `uv run pytest tests/cli/test_cli_registration.py` passes with `evidence` in the roster.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:627

`````

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:149-162

`````markdown
## Task 8: Report the backup state in the worker handoff and the coordinator follow-up

Depends on: Task 7

In `src/superclaude/core/WORKER-CONTRACT.md` add to the worker's final handoff (the `worker_done` body, rule WC-14 and the steps after the last chain command) one line that reports the backup status of the worker's spool, one of `local-only`, `pending`, `failed` or `verified`, and its owner; and add to the coordinator handoff steps (the steps H1 to H6, step H5 around line 461 records `cleanup.claim` with `handoff-mark --set`) a step that records `cleanup.backup=<verified|pending|failed|local-only>` the same way, tells the person about a pending or failed archive, and clears the record only after the archive verifies. A pending or failed backup blocks retire and never a valid summary commit. Add `cleanup.backup` to the allow-list of `handoff-mark` keys in `src/superclaude/cli/issue_pipeline/handoff.py` (lines 467 to 470 list `cleanup.claim`, `cleanup.reason`, `cleanup.by`, `cleanup.at`). A summary whose raw bytes are gone is read as `unavailable` through `raw_status` of Task 3, never as a pass. Update every test that pins the edited wording, found by searching `tests/` for the changed lines (for example `tests/skills/test_worker_contract.py`). The installed text names `superclaude evidence ...` only and no `src/superclaude/` path.

Covers: REQ-1591002

Acceptance criteria:
- A wording test shows the worker handoff names the four backup states and an owner, and the coordinator steps name recording, telling the person and clearing only after verification.
- `handoff-mark --set cleanup.backup=pending` is accepted and an unknown `cleanup.` key is still refused, shown by a test next to the existing allow-list test.
- `tests/skills/test_worker_contract.py` and the other tests that pin the edited lines pass.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:73

`````

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:218-234

`````markdown
## Task 13: Add the bulky-evidence check to the stage planner

Depends on: Task 12

In `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` import the policy beside `vcs_rules` and add a check over the assembled `commit_paths` in `plan_stage`, right after `commit_paths = sorted(set(kept) | extra)` (line 1312) and before the pathless list cap (line 1317). It is a new check, not an entry in `REFUSING_WHYS`, because the refusal filter at line 1305 only tests skipped paths. Byte source per mode: path and ledger modes commit with `commit --only`, so size and line count come from the work-tree file; the pathless commit uses the index, so size comes from the index blob. A path of `commit_paths` that is absent or a directory is skipped by this check (other rules own it). A hit returns `_empty_plan("refused", "bulky-evidence", detail, head, skipped_list)` with one refusal line per hit, at most `LIST_CAP` lines. In `plan_ledger` with `candidate=True` run the same check over the blobs of the candidate tree built by `_tree_with` (around line 1855). Add the new reason text beside `_REFUSAL_TEXT`, and copy the changed files byte-identically to `plugins/superclaude/skills/sc-git-protocol/scripts/`. `vcs_rules.py` needs no change (`cat-file` already allows `-s` and `--batch-check`). The command stays read-only. Add one sentence naming the `bulky-evidence` reason to `src/superclaude/skills/sc-git-protocol/refs/commit.md` and `src/superclaude/skills/sc-git-protocol/SKILL.md`, copy both byte-identically to their tracked mirrors under `plugins/superclaude/skills/sc-git-protocol/`, and update the wording tests that pin those files.

Covers: REQ-1591003

Acceptance criteria:
- `tests/vcs/test_stage_plan_bulky_evidence.py` is written first: in a temporary repository it stages a 400 KiB raw task log and a full retry prompt copy, both below 1000 KB, and runs the real `vcs stage-plan`; on the base commit it returns `ok` and the assertion fails, and after the change it returns `refused` with reason `bulky-evidence`; a compliant summary and an elided prompt return `ok`.
- Tests cover a file that grows after the first plan in pathless and `--only` modes, a candidate-tree case, a deleted path in `commit_paths` (skipped, no error) and more than `LIST_CAP` hits (detail capped at `LIST_CAP` lines).
- A pathless commit over the list cap that holds a bulky file reports `bulky-evidence`, not `too-many-paths`.
- A wording test shows both git skill files name the `bulky-evidence` reason and the mirrors are byte-identical.
- A mechanical guard catches prohibited bulky evidence at the commit planner while `git add .dev/tasks` still stages the packages as before.
- `tests/vcs/test_stage_plan.py` and the other tests under `tests/vcs/` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-git-protocol/scripts/vcs.py:449

`````

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/TASK-WF-designSpecR1-20261222-204658.md:290-303

`````markdown
## Task 18: Close the producer inspection inventory

Depends on: Task 17

For each inventory row of the source (adversarial debate transcripts in `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`, brainstorm outputs in `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, eval design transcripts in `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, the swarm event writer in `src/superclaude/cli/swarm/logging_.py` and `src/superclaude/cli/swarm/config.py`, the issue-folder copy in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, the restart handoff text in `src/superclaude/core/WORKER-CONTRACT.md`, the pr-submit conflict evidence in `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-intent.md`, the eval run layout in `src/superclaude/cli/eval/artifact_layout.py`, and this plan's own brainstorm folder) read the cited lines, confirm whether the output is tracked and bulky and who reads it, and record the row as changed, already safe or excluded with the lines read in `./artifacts/producer-inventory.md`. Change a producer only where bulk and readers are both confirmed, using the capture command and the same mirror and pin rules as the earlier tasks. The run that executes this plan reads the installed protocol, which writes raw logs under this package's `artifacts/` folder, so this task also converts each raw log of this package with `superclaude evidence capture --from` before the commit and records the result in `./artifacts/range-check.md`, or states there that the pre-commit hook is not installed in this run.

Covers: REQ-1591001, REQ-1591004

Acceptance criteria:
- `./artifacts/producer-inventory.md` has one row per inventory item with the verdict and the file and line read, so the producers are identified by search and none stays unverified without a stated reason.
- Any producer changed here has its wording or code test updated and `make test`, `make lint` and `make verify-sync` pass.
- `superclaude evidence check --range origin/integration...HEAD` over this package's own evidence exits 0 after the conversion, or `./artifacts/range-check.md` states that the pre-commit hook is not installed in this run and lists each raw log left in place.
- The implemented design follows the brainstorm: the file records which requirement section each earlier task delivered and names any requirement left out with a reason.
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

### .dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md:150-186

`````markdown

## Revision 1: findings of the first review of the plan built from this spec (to fix in the new plan)

The first plan built from this spec was reviewed by `/sc:reflect --mode pre` (report `.dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/REPORT.md`, merged register `adversarial/merged-output.md` in the same folder). It found 14 blocking findings, 4 Medium findings and 3 Notes. The new plan must fix every blocking finding below and must not repeat the Medium defects. The design above is unchanged; this section only lists what the plan has to deliver or order differently. The requirements file `merged-requirements.md` binds the plan too: the spec keeps every decision of the requirements.

### Blocking findings to fix

- Order of work (M-01, Blocking Decision). The producer-wording tasks (the plan template and gate wording, the implement protocol, the retry and review prompt handling) come before the commit-planner guard and its repairable refusal, as the requirements say in the rollout slices: the guard "comes after S4 so that in-flight runs get the helper before they get the refusal". A task may depend only on a lower task number, so the guard tasks are numbered after the producer tasks and depend on the last producer task.
- Mirrors (M-02, Blocking Decision). The pull-request skill, the reflect skill, the troubleshoot skill, the auggie-review skill and the post-release skill have no tracked copy under `plugins/superclaude/`. Say "and its `plugins/superclaude/` copy where one is tracked (none is today)" and make any byte-identity acceptance line conditional on a tracked copy. Tracked copies exist for the git, implement and workflow skills.
- Git skill text (M-03, Blocking Missing). The design lists `skills/sc-git-protocol/refs/commit.md` and `SKILL.md` with "one sentence naming the `bulky-evidence` reason". A task edits both files, copies them to their tracked plugin mirrors and adds a wording test.
- Limits measured in the first task (M-04 and M-19, Blocking Missing and Blocking Decision). The first task derives and prints every number the later tasks read: the per-kind decision-file limits, the summary cap of each kind, the margin of the saved-prompt rule, the limit for any `.dev/` file, the budget of a commit range and the generic limit. Each output is either a number or an explicit insufficient-samples stop. The tracked `.dev/` tree holds about 51,600 files with `.jsonl` files up to 46 MB and an archive file of 28 MB, so the raw-role rule also names `.jsonl`, `.json` and archive files, the limit for any `.dev/` file and the commit-range budget name their sample source or a stop, and a stop is reported to the owner (a named stop path); later tasks do not run on a table with a hole.
- Backup ownership (M-05, Blocking Missing). The worker reports local-only backup status and owner in its final handoff; the coordinator records it, surfaces a pending or failed archive to the person and clears it only after the archive verifies; a reader whose raw bytes are gone returns `unavailable`, never `pass`. The text lives in `src/superclaude/core/WORKER-CONTRACT.md` (the worker final handoff and the coordinator handoff steps). A task that edits it holds a `- Start state:` bullet (an allowed `none` opt-out with a file and line is enough because no runtime id is read at start), because the plan gate demands one for a rule an agent reads at session start.
- Saved-paths listing (M-06, Blocking Missing). A test shows that `saved-paths.txt` of an archive with an ignored spool lists every protected spool member with its original path; the task stops and reports if it does not.
- Slices and checks (M-07, Blocking Missing). The plan maps its tasks to the rollout slices S0 to S6 of the requirements and requires `make test`, `make lint` and `make verify-sync` to pass at the end of each slice. A slice is its own commit only when the person typed `--commit-tasks` (the executor commits only then, at most 3 tasks per commit); otherwise the whole run ends in one commit after the last slice. No rule of one commit per task.
- Retry-diff test (M-08, Blocking Missing). The managed-run fixture also covers the retry half of the acceptance criterion: a retry step 2 that produces a 20,000-line attempt diff, a brief that cites only `attempt-<k>.md`, a refusal to move that cited summary, and a package stage plan that returns `ok`.
- `check` options (M-09 and M-10, Blocking Missing and Blocking Decision). `superclaude evidence check` takes `--staged`, `--range <a>...<b>`, the optional `--limits <file>` of the design synopsis (validation and precedence over the defaults defined, tests for a valid and an invalid file), and an input for files that were written but are not staged (`--files <path>...`, which reads the work-tree bytes). The implement protocol's check points after Q1 and after Q6 and the retry check name that invocation, because the executor stages nothing before Q7 and may not add files to the user index for the Q2 snapshot. A test uses an unstaged bulky file.
- Stage-plan edge rules (M-11, Blocking Missing). The stage-plan check skips a path of `commit_paths` that is absent or a directory, and caps the refusal detail at `LIST_CAP` lines; a test for a deleted path and one for more than `LIST_CAP` hits.
- Command roster test (M-18, Blocking Missing). `tests/cli/test_cli_registration.py` holds `EXPECTED_TOP_LEVEL_COMMANDS` and fails when a top-level command is added. The task that registers `evidence` updates that test in the same task so the suite stays green.
- The run's own evidence (M-20, Blocking Decision). The run that executes the plan reads the installed protocol, which is byte-equal to the source today, so it writes raw logs under the package `artifacts/` folder and the end commit stages them. The closing task states that each raw log of this package is converted with `capture --from` before the commit, and records the check in `./artifacts/range-check.md`, or states that the pre-commit hook is not installed in this run.

### Medium findings the new plan must not repeat

- Carriage returns (M-12). A CR before LF is dropped and any other lone CR is written as the two characters `\r`; the parser and the summarizer tasks state this rule and test a CRLF line and a lone CR. The phrase "no tab-free CR" is wrong and must not appear.
- History range (M-13). The pull-request range check task states what happens when the range refuses a blob committed earlier on this branch: record the refusal and stop for the owner. The wording has no numbered lines, no requirement id outside a `Covers:` line, no absolute path and no `.dev/tasks/to-do/` prefix.
- Policy lookup (M-14). The command task states the base directory of "project" and "checkout" for the lookup, and tests the lookup order with sentinel copies and the `E-EVIDENCE-POLICY-MISSING` stop with an empty home folder, in a temporary repository with the home folder pointed at a temporary folder.
- Worktrees command wording (M-21). `src/superclaude/commands/worktrees.md` line 17 states the old rule ("A save writes at most 200 files per package"); the archive task updates it and `tests/commands/test_worktrees_command.py`, which reads that file.

### Notes to fold in where cheap

- Name the docs example `docs/developer-guide/test-suite-and-ci.md` line 89 (`--collect-only -qq`) in the pytest verbosity task as a consistency edit (M-15).
- Drop the clause "only if not already allowed" for `cat-file -s`; `vcs_rules.py` already allows it (M-16).
- Name `E-EVIDENCE-CONFLICT` in the capture task, state that `HOOK_CLASSES` is not touched in the refusal task, state "one line per problem" for both verbs, and drop the disposable-name clause of the archive task because `not_saved_name` matches only `.dev/issues/<n>/gate-*` names (M-17).

### Other facts the plan must keep

- Every requirement of `merged-requirements.md` that the first plan covered stays covered; the 36 spec rows that the first review matched by wording are still matched.
- Only the tracked mirrors named above exist; no task creates a new mirror.
`````

## Coverage slice

Rows of the coverage matrix that need a judgement (the 4 unmatched rows):

| Requirement | Source | Spec line | Match | Tasks | Ratio |
|---|---|---|---|---|---|
| INF-005: candidate-tree re-check | inferred | 19 | none | - | 0.5 |
| INF-034: S4 `/sc:implement` and `/sc:workflow` protocol text with pins and mirr | inferred | 137 | none | - | 0.167 |
| INF-037: the guard tasks are numbered after the producer tasks and depend on th | inferred | 157 | none | - | 0.5 |
| INF-047: The task that registers `evidence` updates that test in the same task  | inferred | 167 | none | - | 0.556 |
