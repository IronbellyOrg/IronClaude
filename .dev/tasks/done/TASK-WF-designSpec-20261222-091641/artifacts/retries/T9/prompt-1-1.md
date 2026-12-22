b86e50caff8e6c601927be8b77bd8f6653d8e70c
Review one task for spec compliance.

Task brief: ## Task 9: Write the retirement evidence file and run the three gates

Depends on: Task 4, Task 5, Task 6, Task 7, Task 8

Covers: REQ-1583002, REQ-1583003, REQ-1583004

Write `./artifacts/retirement-evidence.md` and run the gates in this order. First, list `git grep -l -F skill_template.md`, group the hits by scan key and record the count per group and the reason of each key, so every tracked file that still names the starter is accounted for as a test, a retained record or a captured transcript; state that outside `.dev/` only the two test modules, `docs/developer-guide/agent-dispositions.md`, `docs/releases/v6.1.0.md`, the six transcripts under `docs/testing/` (and `CHANGELOG.md` with decision 2 yes) still name it, that the two live tables and both fixtures no longer do, and that the three held stage 4 records are unchanged. Then run the targeted tests, `make lint`, `uv run ruff format --check tests/skills/test_review_severity_rule.py tests/unit/test_cli_install.py` (CI runs `ruff format --check src/ tests/`, which `make lint` does not), and one full `make test` alone in the background under the environment rules of the Constraints. The file also records the red evidence of Tasks 2 and 3 and the expected-red record of Task 4 by path, the optional installed-wheel run if it was made (otherwise the sentence that the duplicate payload was not exercised by an isolated wheel), the owner note, and the residual risks listed in section 10 of `./source.md` plus, if decision 2 was no, the installed copy left without a changelog note.

Acceptance criteria:
- T9.AC1: The tracked search for `skill_template.md` is resolved and explained: `./artifacts/retirement-evidence.md` lists every group with its count, and `uv run pytest tests/skills/test_review_severity_rule.py -k retired_template_names -q` passes with no unexplained hit, no stale key and no blank reason; both live tables and both fixtures are absent from the hit list.
- T9.AC2: The regression check that failed against the unchanged old state now passes after the selected cleanup: `uv run pytest tests/unit/test_cli_install.py tests/skills/test_review_severity_rule.py -k "retired" -q` passes, the red logs `./artifacts/t2-red.log` and `./artifacts/t3-red.log` show assertion failures from before the deletion, and the passing summary is saved in `./artifacts/t9-green.log`.
- T9.AC3: The regression gate passes: `make lint` exits 0, the ruff format check exits 0, `make verify-sync` exits 0 (rerun after any later edit to a synced folder; none is expected), and `make test` exits 0 with only its summary line and failure lines kept in `./artifacts/t9-full-test.log`. A failure that remains is shown to fail identically on a clean copy of `origin/integration`, named, and recorded in the evidence file; it is never called a pass.
- T9.AC4: `git status --porcelain` lists only the files of the Constraints, paths under `.dev/tasks/` (this plan's package and its archived predecessor), this issue's `.dev/` records and the reflect memory note `docs/memory/reflect/deviation-patterns-issue-1583.md`; nothing under `.claude/` is staged; no installer module, `Makefile` or `pyproject.toml` changed.
- T9.AC5: `./artifacts/retirement-evidence.md` has a residual-risk section naming each risk of section 10 of `./source.md`; when decision 2 was no it also names the installed copy left without a changelog note, which is the record Task 8 relies on.
(AC ids: T9.AC1 to T9.AC5; the plan file is .dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/TASK-WF-designSpec-20261222-091641.md)
Global constraints: ## Constraints

- Delete, do not replace. No new starter, redirect stub, alias or migration is added. No installer module changes: `src/superclaude/cli/install_templates.py`, `src/superclaude/cli/install_retired_files.py`, `pyproject.toml` and `Makefile` stay as they are. The retire step covers commands, skills and agents only, so an installed `~/.claude/templates/documents/skill_template.md` on upgraded workspaces stays; that is an accepted risk.
- Files this plan may change: `src/superclaude/templates/documents/skill_template.md` (deleted), `tests/skills/test_review_severity_rule.py`, `tests/skills/fixtures/review_severity_cap_edits.yaml`, `tests/skills/fixtures/review_severity_sweep_edits.yaml`, `tests/unit/test_cli_install.py`, `docs/developer-guide/review-severity-rule.md`; and only with the owner's yes: `.dev/review-severity-rule/cap-edits.yaml`, `.dev/review-severity-rule/sweep-edits.yaml` (owner decision 1) and `CHANGELOG.md` (owner decision 2).
- Not edited: `docs/developer-guide/agent-dispositions.md` (frozen audit snapshot), `docs/releases/v6.1.0.md` (published release record), the six install transcripts under `docs/testing/`, every other `.dev/` record, and the three held stage 4 records of issue 552 (the older and the revised plan `TASK-WF-blockerStage4-20261116-030206` and `TASK-WF-blockerStage4-20261117-170451` and the request `stage4-request.md` of the `BLOCKER-CLASSIFICATION-PROGRAM-20261115` folder): they check text inside the template, their review-cap check already prints 0 on today's tree, and issue 552 is closed with stage 4 held. They stay unchanged; their disposition goes into the reason text of the `.dev/tasks/` scan key and into the retirement evidence file.
- Issue 1572 (the skill creator, assigned to another person) is not touched in any way. Its work in progress could not be read when this plan was written. If it turns out to load, copy or name the old template, stop and record that as an open owner decision; nothing in this plan edits its files.
- Order matters. The new tests are added and run red before the template is deleted. The template is deleted (by `git rm` or plain removal) before the first `make sync-dev` of the implementation, because `make sync-dev` copies but never deletes and a leftover ignored copy `.claude/templates/documents/skill_template.md` makes `make verify-sync` fail (Makefile reverse loop) and with it `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero` inside `make test`. Never stage `.claude/` copies.
- The literal `skill_template.md` stays a plain string literal in the scan needle and in the absence test; never build it from pieces, or the exact scan keys of those two files go stale.
- Red evidence must come from assertion failures. An import error, collection error or missing fixture is not a valid red run.
- Test evidence goes under `./artifacts/`, the `artifacts/` folder of this plan's own package (never the project-root `artifacts/` folder). For any full test run keep only the summary line and the failure lines (issue 1591), never a whole verbose log.
- Environment: fix a red gate by fixing the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as 755), then run one full test run alone, in the background. When waiting on that run, wait on the process itself or bound the wait; a wait loop on a marker line must also stop when the test process is gone. A failure that remains must be shown to fail identically on a clean copy of `origin/integration` and be named in the evidence file.
- If the session's launch guard blocks a command that names a `.claude` path, check or remove the one generated file through the file tools or end the message with a `DECISION NEEDED:` line naming that exact file; never widen the removal to the directory.
- Plain English, no em or en dashes in any changed text (guide row, changelog bullet, test docstrings and comments).
Start sha: b86e50caff8e6c601927be8b77bd8f6653d8e70c
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/retirement-evidence.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/retirement-evidence.md
new file mode 100644
index 000000000..8b4169239
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/retirement-evidence.md
@@ -0,0 +1,77 @@
+# Retirement evidence for issue 1583 (the old skill starter template)
+
+## In plain words
+
+Background: the shipped starter `src/superclaude/templates/documents/skill_template.md` was deleted and not replaced. This file accounts for every tracked file that still names it, records the red proofs, the three gate results and the residual risks.
+What each answer does: no answer is needed. The owner's three answers (2026-12-22, chat, relayed) are in `./artifacts/owner-decisions.md`: delete now, update both live tables, no changelog note.
+Risks: an installed copy under `~/.claude/templates/documents/` stays on upgraded workspaces and nothing tells users (no changelog note); see the residual-risk section.
+
+## Tracked search for the retired file name
+
+Measured after all edits with the scan helper of `tests/skills/test_review_severity_rule.py` (`git grep -l -z -F -e <name>` over tracked files, which includes files staged in the index): 286 tracked files. Every one is explained by a key of `_RETIRED_TEMPLATE_HISTORY` (17 keys, each with at least one hit, none with a blank reason). The two edit fixtures and the two live tables are absent from the hit list.
+
+| Scan key | Hits | Reason |
+|---|---|---|
+| `tests/skills/test_review_severity_rule.py` | 1 | the scan names the starter as its needle and in its own notes (a test) |
+| `tests/unit/test_cli_install.py` | 1 | the install tests name the starter to prove it is gone (a test) |
+| `docs/developer-guide/agent-dispositions.md` | 1 | dated snapshot of the issue 572 audit; the column is stale in every row (retained record) |
+| `docs/releases/` | 1 | published release page of 6.1.0 that records the starter as shipped (retained record) |
+| `docs/testing/` | 6 | captured install output of release test runs (captured transcripts) |
+| `.dev/archive/` | 6 | archived worktree records |
+| `.dev/brainstorms/` | 6 | brainstorm records that discuss the starter |
+| `.dev/cleanup/bundle/` | 2 | cleanup audit evidence |
+| `.dev/codegraph-migration/evidence/` | 1 | migration evidence |
+| `.dev/designs/` | 1 | design research notes |
+| `.dev/estimation/dataset/` | 3 | estimation dataset rows |
+| `.dev/issuecleanup/` | 1 | open-issue review evidence |
+| `.dev/issues/` | 27 | per-issue work records |
+| `.dev/launch-level-observations/evidence/` | 1 | launch-level probe evidence |
+| `.dev/reflect/` | 56 | review run records |
+| `.dev/review-severity-rule/` | 9 | the rule's inventory and site notes (the two edit tables are excluded by the must-not-name list) |
+| `.dev/tasks/` | 163 | plan and ledger records (this plan's package and its archived predecessors included) |
+
+Outside `.dev/`, only the two test modules, `docs/developer-guide/agent-dispositions.md`, `docs/releases/v6.1.0.md` and the six transcripts under `docs/testing/` name the starter. `CHANGELOG.md` does not (decision 2 was no).
+
+Held stage 4 records of issue 552: the older and the revised plan (`TASK-WF-blockerStage4-20261116-030206`, `TASK-WF-blockerStage4-20261117-170451`) and the request `stage4-request.md` of `BLOCKER-CLASSIFICATION-PROGRAM-20261115` under `.dev/tasks/to-do/`. They check text inside the starter; their review-cap check already printed 0 on the unchanged tree; issue 552 is closed with stage 4 held. They are unchanged by this work (`git diff --stat HEAD` over the three paths is empty) and are covered by the `.dev/tasks/` key.
+
+## Red evidence (checks that failed against the unchanged tree)
+
+- Task 2, the package absence test and the install omission test: `./artifacts/t2-red.log` (two assertion failures that name the shipped path, the listing, the force-included copy, the baseline entry and the installer-written file).
+- Task 3, the whole-tree scan: `./artifacts/t3-red.log` (one assertion failure naming both fixtures, both live tables and the developer guide).
+- Task 4, expected red after the deletion and before Tasks 5 to 7: `./artifacts/t4-expected-red.log` (six failures, each in a named group that a later task cleared).
+- Note on the `test:pass` field of the Task 2 and Task 3 ledger lines: it refers to the existing tests of the module (`./artifacts/t2-existing-green.log`: 95 passed; the other 59 tests of the review-rule module passed), while the new test of each task was red by design at that point.
+
+## Installed-wheel run
+
+Not made. The duplicate payload (the force-included `_src` copy) was not exercised by an isolated wheel; in an editable install both paths resolve to the same file.
+
+## Owner note for the coordinator (not a decision)
+
+"Issue 552 is closed and its stage 4 was on hold. Two stage 4 plans and one stage 4 request in `.dev/tasks/to-do/` still check text inside `skill_template.md`, and their check for the review cap already fails today. Issue 1583 leaves them as they are. If you want stage 4 revived, say so and it gets its own issue; otherwise no answer is needed."
+
+## Residual risks
+
+1. Orphaned installed copies: the retire step covers commands, skills and agents only, so `~/.claude/templates/documents/skill_template.md` stays on workspaces that already installed it. Because decision 2 was no, no changelog note tells users they may delete it by hand (the installed copy left without a changelog note; Task 8 relies on this record).
+2. A stale generated copy `.claude/templates/documents/skill_template.md` can exist in other checkouts; `make sync-dev` copies but never deletes, so `make verify-sync` fails there until that one ignored file is removed. This worktree had no `.claude/templates/` folder.
+3. The scan's documented limits: a new plan or script inside an already keyed group, a new live reference inside an exact-key file, a name built from pieces, a future release page that tells readers to use the file, and an editable-only run for the duplicate wheel payload are not caught.
+4. Issue 1582 may touch the same developer guide (textual conflict only).
+5. The optional wheel run is the only evidence for the duplicate payload, and it was not made.
+6. Unrelated gate failures are recorded, not fixed; a failure that remains must be shown to fail identically on a clean copy of `origin/integration` and named (see the gate results).
+7. Issue 1572 (clayphi's skill creator): the owner ruled to delete without waiting; no skill creator source was read. If that work loads, copies or names the starter, it breaks and must be fixed on that issue.
+
+## Gate results
+
+All gates ran after the last product edit (the only later change was the environment fix below).
+
+| Gate | Result | Evidence |
+|---|---|---|
+| Targeted retirement tests (`-k retired`, both modules) | 3 passed | `./artifacts/t9-green.log` |
+| Whole-tree scan on the final tree (`-k retired_template_names`) | passed, no unexplained hit, no stale key, no blank reason | `./artifacts/t7-scan-green.log`, `./artifacts/t8-no-note.log` |
+| `make lint` | exit 0 | `./artifacts/t9-lint.log` |
+| `ruff format --check` on the two changed test modules | exit 0 (CI also runs it over `src/` and `tests/`; `make lint` does not) | `./artifacts/t9-lint.log` |
+| `make verify-sync` | exit 0, no `MISSING in src/superclaude/templates` line | `./artifacts/t9-lint.log` |
+| `make test`, one full run alone in the background | exit 0: 44969 passed, 91 skipped, 8 xfailed | `./artifacts/t9-full-test.log` |
+
+Environment fix and the first full run. The first full `make test` (before the fix) ended `5 failed, 44964 passed, 91 skipped, 8 xfailed`. All five were environment problems and not caused by this change: two scripts that git records as mode 755 (`src/superclaude/hooks/scripts/ask-format-check.sh`, checked by `tests/hooks/test_ask_format_check.py` and `tests/hooks/test_ask_format_check_registration.py`, and `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh`, checked by `tests/skills/test_release_testing_build_template.py`) had mode 700 in this worktree, and the dev dependency `ruff` was missing from the virtual environment (two tests in `tests/cli/eval/test_claude_process_adapter.py`). The fix was the environment rules of the plan: `chmod 755` on every tracked script that git records as 755 and `uv sync --extra dev`. The five tests then passed (253 passed in the four modules), and a second full run alone passed with nothing failing. No failure remains, so no comparison with a clean copy of `origin/integration` was needed. File modes are not content: `git status` shows no mode change.
+
+Not done: no installed-wheel run (see above).
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t9-full-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t9-full-test.log
new file mode 100644
index 000000000..66778d159
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t9-full-test.log
@@ -0,0 +1,2 @@
+==== 44969 passed, 91 skipped, 8 xfailed, 9 warnings in 3041.05s (0:50:41) =====
+make test exit: 0
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t9-green.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t9-green.log
new file mode 100644
index 000000000..b384fad1c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t9-green.log
@@ -0,0 +1 @@
+====================== 3 passed, 151 deselected in 37.95s ======================
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t9-lint.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t9-lint.log
new file mode 100644
index 000000000..b34c629c6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t9-lint.log
@@ -0,0 +1,5 @@
+make lint exit: 0
+All checks passed!
+2 files already formatted
+make verify-sync exit: 0
+✅ All components in sync.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
