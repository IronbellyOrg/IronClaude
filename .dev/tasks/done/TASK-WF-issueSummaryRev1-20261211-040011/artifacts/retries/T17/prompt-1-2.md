5a760aa3c64b9f1e2042976d11dc7f4f7a62c2ef
Review one task for spec compliance.

Task brief: ## Task 17: Update any remaining current-behaviour mention of the entry step and run the full gate

Depends on: Task 16

Covers: REQ-1088001, REQ-1088003, REQ-1088005

Search the tracked tree (excluding `.dev/`, released changelog sections and `docs/testing/` run records) for `--entry-key`, `settle.sh entry`, the closeout meaning of `--issue-open`, `superclaude orchestrator report-entry` and "work report entry". The accuracy check, which ran on `origin/integration`, names `docs/user-guide/flags.md` (a `--entry-key` row near line 257), `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (near line 216) and `docs/testing/master-51f0c9a1/sysop/E10-coordinator-worker-contract-closeout.md`. In the planning checkout the first two files exist but hold no closeout or `--entry-key` text, and the third file is absent; on the real base they may hold it. For each hit that describes current closeout behaviour, rewrite it to the two-item flow; for a hit in a dated test record or in history, leave it. Do not touch `superclaude coordinator report-entry` text. Write the list of hits and the decision for each (edited, or left with the reason) to `./artifacts/t17-leftovers.md` (a path relative to this plan package). Then run the full gate for this change: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py tests/core tests/commands/test_routing_plugin_parity.py`, the full suite `make test`, `uv run ruff check`, `make sync-dev` followed by `make verify-sync`, and `diff -r src/superclaude/skills/sc-closeout-protocol plugins/superclaude/skills/sc-closeout-protocol`. If the checkout is behind `origin/integration` (the pull request step rebases onto it), run the searches and `make test` again after that rebase and record any new hit in the same artifact.

Acceptance criteria:
- `git grep -n 'report-entry\|orchestrator report' -- src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md plugins/superclaude` prints nothing (the coordinator's `report-entry` text sits under `sc-coordinator-protocol`, outside those paths).
- `./artifacts/t17-leftovers.md` lists every remaining hit with its decision, and no hit that describes current closeout behaviour is left.
- The pytest runs (including `tests/skills/test_worker_contract.py`), `make test`, ruff, `make verify-sync` and `diff -r` commands above pass with no difference between the `src` and `plugins` copies.

AC ids (source order):
T17.AC1: `git grep -n 'report-entry\|orchestrator report' -- src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md plugins/superclaude` prints nothing (the coordinator's `report-entry` text sits under `sc-coordinator-protocol`, outside those paths).
T17.AC2: `./artifacts/t17-leftovers.md` lists every remaining hit with its decision, and no hit that describes current closeout behaviour is left.
T17.AC3: The pytest runs (including `tests/skills/test_worker_contract.py`), `make test`, ruff, `make verify-sync` and `diff -r` commands above pass with no difference between the `src` and `plugins` copies.
Global constraints: 
- Scope is the removal of the entry step that the owner dropped on 2026-12-02. Do not add a replacement report surface, a new flag or a new item.
- Edit only `src/superclaude/`, `plugins/superclaude/`, `docs/`, `CHANGELOG.md` and `tests/`. The dev mirror folder that `make sync-dev` produces is never edited by hand and never staged.
- Every file under `src/superclaude/skills/sc-closeout-protocol/`, `src/superclaude/commands/closeout.md` and `src/superclaude/core/HOW-WE-WORK.md` has a byte copy under `plugins/superclaude/`. After each edit, copy the file to its twin with `cp -p` (this keeps the executable bit of the scripts) and confirm with `cmp`. The twin paths are `plugins/superclaude/skills/sc-closeout-protocol/<same relative path>`, `plugins/superclaude/commands/closeout.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- Line numbers in this plan were read at HEAD 8ba750f63 of the planning checkout, which is behind `origin/integration` (where the accuracy check was made). Search for the quoted text before each edit; the numbers are only a guide.
- Open issue 1053 edits the same design document (section 5.4, the `--match` paragraph) and the sentence "before any other read or write of the step" in `refs/settle.md`, `SKILL.md`, the `settle.sh` header and the design document. Leave that sentence and section 5.4 as they are. Change only entry-related text, so the two changes merge without a conflict.
- Keep numbered section ids of `docs/designs/sc-closeout.md` stable (leave section 5.3 as a short removal note rather than renumbering), because other documents cite sections 5.4 and 5.6.
- The coordinator's own `superclaude coordinator report-entry` text (in `src/superclaude/skills/sc-coordinator-protocol/`) is a different verb and stays untouched. A `report-entry` hit under a coordinator protocol copy is not a leftover of this change.
- Plain English, no em dashes or en dashes in any text the closeout scripts or tests scan (`tests/skills/test_closeout_protocol.py` checks the skill files for them).
- The word `entry` also has unrelated uses that stay: "escalations entry" in `refs/result.md` (lines near 27 and 29), "the never-as-worker entry" on the scope line of `PROVENANCE.md` (line near 84, both copies), and, in `tests/skills/test_closeout_protocol.py`, the permission fake (lines near 293 to 308), a scanner docstring (line near 2223) and `test_root_notice_has_entry_2` (lines near 4096 to 4102). Acceptance checks below name these as allowed.
- An acceptance check that runs tests names test files or exact test names. It never uses a bare `entry` selector, because `-k` also matches parametrize ids.
Start sha: 5a760aa3c64b9f1e2042976d11dc7f4f7a62c2ef
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261211-040011/artifacts/t17-leftovers.md b/.dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261211-040011/artifacts/t17-leftovers.md
new file mode 100644
index 000000000..21aa761f8
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261211-040011/artifacts/t17-leftovers.md
@@ -0,0 +1,44 @@
+# T17 leftovers: current-behaviour mentions of the closeout entry step
+
+Search run on 2026-12-11 over the tracked tree, excluding `.dev/`, `docs/testing/`, released changelog sections and the coordinator's own `report-entry` text. Patterns: `--entry-key`, `settle.sh entry`, `superclaude orchestrator report-entry`, "work report entry", `issue-open`, and every line that names closeout together with `entry`, `three items` or `all three`.
+
+## Acceptance search
+
+`git grep -n 'report-entry\|orchestrator report' -- src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md plugins/superclaude` prints nothing.
+
+## The three files named by the accuracy check
+
+| File | Result | Decision |
+|---|---|---|
+| `docs/user-guide/flags.md` | exists; no `--entry-key` row and no closeout text | nothing to edit |
+| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` | exists; no closeout text | nothing to edit |
+| `docs/testing/master-51f0c9a1/sysop/E10-coordinator-worker-contract-closeout.md` | absent in this checkout; `git grep` of `docs/testing` for `--entry-key` and `settle.sh entry` finds nothing | nothing to edit (a dated test record would be left in any case) |
+
+## Remaining hits
+
+| Where | What it is | Decision |
+|---|---|---|
+| `docs/designs/sc-closeout.md` lines 65, 355, 611, 636, 661 | D10, the 5.3 removal note, U1, the risk row and the 12.2 row 2, each marked dropped or superseded by issue 1088 | left: records of the owner's 2026-12-02 decision and of a past draft |
+| `tests/commands/test_closeout_command.py` lines 65, 75 and `tests/skills/test_closeout_protocol.py` lines 3252 to 3268 | the tests that assert the step and its flags are gone | left: they must name the removed text to prove it is absent |
+| `tests/skills/test_closeout_protocol.py` line 3257 | `settle.sh task ... --issue-open` must print `SETTLE_FAIL usage` | left: same reason |
+| `src/superclaude/commands/coordinator.md` line 32, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` line 34, `.../refs/return-contract.md` lines 3 and 5 | the coordinator's own work report entry (its `templates/entry.md`) | left: a different verb and file, owned by issue 716; the plan says not to touch it |
+| `src/superclaude/core/WORKER-CONTRACT.md` lines 459, 461, 471 and `docs/designs/issue-closeout-coordinator-route.md` line 139 | "entry line" in the coordinator's run note, and "all three hold" (three release conditions) | left: unrelated English uses |
+| `tests/skills/fixtures/issue_create/issue-771.json` | text of a fixture issue body that names the coordinator | left: a fixture, not closeout behaviour |
+| `tests/worktree_cleanup/test_rules.py` | the rule name `issue-open` of the worktree cleanup | left: a different feature |
+
+No hit that describes current closeout behaviour is left.
+
+## Gate run (2026-12-11, planning base HEAD 8ba750f63)
+
+| Command | Result |
+|---|---|
+| `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py` | 1574 passed |
+| `make test` (first run, before `make sync-dev` and with no pinned ruff in the virtual environment) | 17 failed, 11 errors: 26 tests that read the dev mirror folder and 2 that run `python -m ruff` |
+| `make sync-dev`, then `make verify-sync` | both exit 0, "All components in sync" |
+| `make install` (the repo's dev setup, which puts the pinned ruff 0.15.20 into the virtual environment) | exit 0 |
+| `uv run pytest tests/audit tests/cli/test_verify_sync_hooks.py tests/cli/eval/test_claude_process_adapter.py` after the sync and install | all pass (the 2 adapter tests passed after the install) |
+| `uv run ruff check` (whole repo) | All checks passed |
+| `make test` (second full run, after the sync and install; log `.dev/issues/1088/gate-make-test.log`) | 34737 passed, 70 skipped, 2 xfailed, 0 failed, exit 0 |
+| `diff -r src/superclaude/skills/sc-closeout-protocol plugins/superclaude/skills/sc-closeout-protocol`, and `cmp` of the command file and of `HOW-WE-WORK.md` with their plugin copies | no difference |
+
+The 28 first-run failures all came from the checkout state (no synced mirror, no pinned ruff), not from this change; none touches closeout. The branch is 46 commits behind `origin/integration` with no commit of its own; the pull request step rebases onto it, and the searches and `make test` are run again after that rebase (its result goes in the same report folder under `.dev/issues/1088/`).
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T17.AC3 at=artifacts/t17-leftovers.md:36 anchor="`make test`, ... pass" chk=amiss=y,false=n,harm=n,constraint=n family=gate-evidence fix=Run `make sync-dev`, then `make test` once on the final tree, and add a row to the gate table with its pass line. covers="the full suite `make test` ... pass": the only full `make test` on record ended "17 failed" and "make test exit=2"; the artifact records no passing full run.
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
