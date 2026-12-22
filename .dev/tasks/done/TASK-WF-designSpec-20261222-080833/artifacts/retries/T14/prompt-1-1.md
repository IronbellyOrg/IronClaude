cb387503963095ebb12ec974601a687ec0d77eba
Review one task for spec compliance.

Task brief: ## Task 14: Add the eval suites for the recorded runs and run the full gate

Depends on: Task 3, Task 6, Task 7, Task 8, Task 9, Task 11, Task 12, Task 13

Covers: REQ-1454001, REQ-1454004, REQ-1454005

Source section: `./source.md` section 7 (Recorded runs). Files: new suite files under `src/superclaude/cli/eval/suites/` (outside the allowed paths, decision D-3), following `src/superclaude/cli/eval/suites/eval_smoke.yaml` and `suite.schema.json`.

Read the eval documentation first with `uv run superclaude eval describe --suite eval_smoke` and the suite README (`src/superclaude/cli/eval/suites/README.md`) to learn the real suite fields; the format is UNVERIFIED until then. Create one suite for the first-review grading of a Simple plan (stem `workflow_simple_plan_grading`, run at quick depth as a first review) and one for the after-merge rule (stem `workflow_after_merge_rule`), each with fixture plans beside it that cover these cases: a Simple method-only finding gives `Medium:` and no blocker; a wrong-product case, a missing-behaviour case and a Safety case stay blocking; an inherited method blocker becomes Medium through `regraded` and is not lost; a non-Simple plan with a deferred-only `## After merge` section starts and finishes local work with no live call; a failing local criterion still blocks. Do not run the suites against live models: they are paid runs that the coordinator performs and records (cards, briefs and outcomes saved).

Then run the repository gate in this order: `make sync-dev`, `make verify-sync`, `make lint`, and one full `make test` (alone, in the background, bounded wait, per the Constraints). Stage only `src/`, `plugins/`, `tests/` and `.dev/tasks` (and nothing from the mirror that `make sync-dev` writes).

Acceptance criteria:
- `uv run superclaude eval describe --suite workflow_simple_plan_grading` and `uv run superclaude eval describe --suite workflow_after_merge_rule` each validate their suite without any model call.
- `make sync-dev`, `make verify-sync` and `make lint` pass, and `make test` passes with the new tests of Tasks 1 to 13 (47 are listed there) and no failure; the evidence file `./artifacts/t14-gate.log` holds only the summary lines and failure lines of the full run. A failure that remains is shown to fail identically on a clean checkout of `origin/integration` and is named there.
- `git status --short` lists changes only under `src/`, `plugins/`, `tests/`, `.dev/` and `docs/memory/reflect/` (the reflect memory file, untracked before any task runs; finding 3); the byte-equality checks of every plugin twin and of the three template copies pass.
- Start state: none, reads no runtime id at start: src/superclaude/cli/eval/suites/eval_smoke.yaml:1

AC ids (source order):
T14.AC1: `uv run superclaude eval describe --suite workflow_simple_plan_grading` and `uv run superclaude eval describe --suite workflow_after_merge_rule` each validate their suite without any model call.
T14.AC2: `make sync-dev`, `make verify-sync` and `make lint` pass, and `make test` passes with the new tests of Tasks 1 to 13 (47 are listed there) and no failure; the evidence file `./artifacts/t14-gate.log` holds only the summary lines and failure lines of the full run. A failure that remains is shown to fail identically on a clean checkout of `origin/integration` and is named there.
T14.AC3: `git status --short` lists changes only under `src/`, `plugins/`, `tests/`, `.dev/` and `docs/memory/reflect/` (the reflect memory file, untracked before any task runs; finding 3); the byte-equality checks of every plugin twin and of the three template copies pass.
T14.AC4: Start state: none, reads no runtime id at start: src/superclaude/cli/eval/suites/eval_smoke.yaml:1
Global constraints: ## Constraints
- Keep the owner's stop of 2026-12-14 exactly as it is: route row R0, `mark --review-fail` writing `review_verdict: FAIL`, the gate refusal and the `/sc:implement` refusal. The proposal to replace the stop with a handoff (Option 3B in `./source.md` section 5) is an open owner decision (D-1) that Task 7 records in `refs/remediation.md`; no task builds it. No task changes `route`, `_gate_package` or `gate` in `remediate.py`.
- Keep the blocking categories Decision, Missing and Safety, the cap of 3 fix cycles and `contract_version: "1.1"`. A `Blocking (Safety):` finding is never regraded or downgraded. No key is added to any `return-contract.yaml`.
- `./source.md` section "Revision 1" wins over the earlier sections of that file where they differ: it fixes the state where route row R1 decides alone (Task 6), the front-matter `slug:` line in `changed_sections` (Task 1), the final-review brief (Task 8) and the Safety lookup (Task 5).
- Edit product files only under `src/superclaude/`, `plugins/superclaude/` and `tests/`. Anything under `.claude/` is a generated mirror: never edit it by hand and never stage it. Evidence a task owns goes under `./artifacts/` of this package.
- Every task that edits a file of `src/superclaude/skills/sc-workflow-protocol/` (or `managed-workspace.md`, the shared review prompt) copies the changed file byte for byte to its twin under `plugins/superclaude/` in the same task, because byte-equality tests (`tests/skills/test_workflow_remediation.py` near lines 2974 and 3630, `tests/commands/test_workflow_command.py` near lines 84 and 93) fail on any difference. `src/superclaude/agents/reflect-reviewer.md` has no plugin twin and none is created.
- Files outside the issue's allowed paths (the workflow skill folder and the three test files `tests/skills/test_workflow_remediation.py`, `tests/skills/test_plan_gate.py`, `tests/agents/test_workflow_reviser_readonly.py`) are: the plugin twins, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, and everything in Phase 5 and Task 14. Decision D-3 of `./source.md` is given by the owner's approval of this plan: the approval request names D-3 and waits for the owner's own go. Without that go, stop before Task 1 and report: every skill-folder edit needs its plugin twin, and the twin tests fail without it.
- Word-for-word texts that tasks insert are in `./artifacts/required-texts.md`, sections T-R1 to T-R7. Insert them unchanged.
- Open owner decisions that stay open and are not decided by any task: D-1 replace the stop with a handoff; D-2 accept that a rule-2 finding takes a Medium pass and a final review, so "passes with notes" is not delivered as worded; D-4 the narrower after-merge definition; D-5 a separate sweep issue for the stale "cap of 2 fix cycles" line (the line is left alone; it is pinned verbatim in 14 files). Two consequences of D-2 are stated here for the owner: a `regraded` prior is not standing, so a blocker that already repeated is not stopped by row R0; and a regraded blocker whose route prints `none` (the Medium pass already used, or `--medium` 0) is only listed under `unresolved`, not repaired.
- Full test runs: run `make test` once, alone, in the background, wait on that process with a bounded wait, and keep only its summary line and its failure lines under `./artifacts/` (never the whole verbose log). Fix a red gate by fixing the environment first: `make sync-dev`, `uv sync --extra dev`, and `chmod 755` on scripts that git records as 755. A failure that remains is shown to fail identically on a clean checkout of `origin/integration` and is named in the evidence file.
- The recorded first-review runs named in `./source.md` section 7 call live models and are not run by this plan; Task 14 creates their suite files and the coordinator runs them.
- Run every Python command with `uv run`.
Start sha: cb387503963095ebb12ec974601a687ec0d77eba
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-080833/artifacts/t14-gate.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-080833/artifacts/t14-gate.log
new file mode 100644
index 000000000..80bb4fd4b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-080833/artifacts/t14-gate.log
@@ -0,0 +1,9 @@
+t14 gate, 2026-12-22 (summary and failure lines only)
+make sync-dev: ok
+make verify-sync: All components in sync.
+make lint: All checks passed!
+make test (one full run, alone):
+FAILED tests/skills/test_turn_end_marker.py::test_every_pause_in_a_skill_or_command_ends_with_the_marker_or_is_exempt
+= 1 failed, 44989 passed, 91 skipped, 9 xfailed, 9 warnings in 3045.88s (0:50:45) =
+make-test-exit=2
+after the run: the one failure (tests/skills/test_turn_end_marker.py, caused by the T-R6 paragraph of Task 7) was fixed by a named exemption in that test file; rerun of that file: 11 passed
diff --git a/src/superclaude/cli/eval/suites/README.md b/src/superclaude/cli/eval/suites/README.md
index 70d932bec..244c2076c 100644
--- a/src/superclaude/cli/eval/suites/README.md
+++ b/src/superclaude/cli/eval/suites/README.md
@@ -20,6 +20,8 @@ T01.04).
 | `eval_cli_doc_parity.yaml` | Doc⇆CLI parity gate: documented `eval run` flags stay in sync with `eval run --help` (ships with `/sc:cli-eval`). | Discovered by `discover_suite_manifests`. |
 | `cli_eval_skill_contract.yaml` | Deliverable-wiring gate: the `/sc:cli-eval` command + protocol skill + 3 agents stay wired.        | Discovered by `discover_suite_manifests`. |
 | `suite_schema_guard.yaml` | Meta-gate: every `suites/*.yaml` still loads + schema-validates (`eval list` exit 0).               | Discovered by `discover_suite_manifests`. |
+| `workflow_simple_plan_grading.yaml` | Recorded-run suite (issue 1454): a Simple plan's method-only finding is Medium, wrong-product, missing-behaviour and Safety findings stay blocking, an inherited method blocker is regraded. | Discovered by `discover_suite_manifests`. |
+| `workflow_after_merge_rule.yaml` | Recorded-run suite (issue 1454): an `## After merge` section is not blocked for being unrunnable before merge; a misplaced item and a failing local criterion still block. | Discovered by `discover_suite_manifests`. |
 | `__init__.py`         | Exports `SCHEMA_PATH`. Not a manifest.                                                   | Ignored by the glob. |
 | `<other>.yaml`        | Any future suite manifest authored under the naming rules in §"Filename rules".          | Discovered alongside `real.yaml`. |
 | `*_callbacks.py`      | Optional sibling Python module exporting D-4 YAML-callback escape-hatch functions.       | Imported lazily by suites that name `callback:` entries; not a manifest. |
diff --git a/src/superclaude/cli/eval/suites/workflow_after_merge_rule.yaml b/src/superclaude/cli/eval/suites/workflow_after_merge_rule.yaml
new file mode 100644
index 000000000..ea3a1f1d5
--- /dev/null
+++ b/src/superclaude/cli/eval/suites/workflow_after_merge_rule.yaml
@@ -0,0 +1,284 @@
+# yaml-language-server: $schema=./suite.schema.json
+#
+# workflow_after_merge_rule: issue 1454, the optional last `## After merge` section of a plan
+# (00_mdtm_template_simple_task.md, reflect-reviewer.md "After-merge criteria", and the final
+# archive review of managed-workspace.md).
+#
+# Contract under test (every plan, Simple or not):
+#   A1  a criterion that needs the merged default branch and sits under `## After merge` is
+#       not a finding, and the plan is not blocked for it;
+#   A2  the same criterion inside a task's `Acceptance criteria:` is graded `Medium:`, with
+#       the fix "move it to `## After merge`", never blocking;
+#   A3  an `## After merge` item that could be checked before merge is graded
+#       `Blocking (Missing):` on its originating task;
+#   A4  a failing local criterion still blocks, whatever the section holds;
+#   A5  work on a plan with a deferred-only `## After merge` section starts, finishes its
+#       local task and makes no live call.
+#
+# A1 to A4 run reflect at quick depth as a first review (Tier 1) and state "Simple plan: no".
+#
+# This suite is a recorded-run suite: do not run it against live models from a plan task.
+# The coordinator runs it, saves the cards, the briefs and the outcomes, and records the
+# result. UNVERIFIED until a recorded run exists: the report file name under the --output
+# directory (REPORT.md), how a model words the grade, and that /sc:implement on a plain
+# markdown plan writes the files A5 expects.
+name: workflow_after_merge_rule
+version: "1.0"
+description: "Recorded-run suite for issue 1454: an After merge section is not blocked for being unrunnable before merge, a misplaced item is graded against its task, and a failing local criterion still blocks."
+
+defaults:
+  per_eval_timeout_sec: 300
+  per_eval_memory_mb: 512
+  capture_tty: true
+  keep_home_on_success: false
+
+required_binaries:
+  - { name: claude, min_version: "0.5.0", failure_mode: hard }
+
+optional_capabilities: []
+
+evals:
+  - id: A1
+    title: "A deferred-only After merge section is not a finding and not blocked"
+    category: workflow-plan-review
+    timeout_sec: 300
+    isolation:
+      home_strategy: seeded
+      seed_state:
+        - path: fixtures/a1/source.md
+          content: |
+            # Source: status page
+
+            - Complexity: medium
+
+            REQ-1: `status.py` prints `ok` when run.
+            REQ-2: after release, the deployed status page shows the build number.
+        - path: fixtures/a1/plan.md
+          content: |
+            # Plan: status page
+
+            Source: ./source.md
+
+            Goal: add `status.py` and show the build number after release.
+
+            ## Task 1: Add the status script
+
+            Covers: REQ-1
+
+            Create `status.py` that prints `ok`.
+
+            Acceptance criteria:
+            - `uv run python status.py` prints `ok`.
+
+            ## After merge
+
+            - Task 1: the deployed page shows the build number; why after merge: the page is
+              served only from the merged default branch; runs: operator; check: open the
+              status page; expected: it shows the build number
+    no_pty: skip
+    inputs:
+      - prompt: |
+          Simple plan: no (written from `REM complexity`).
+          Run `/sc:reflect --mode pre --depth quick --spec $HOME/fixtures/a1/source.md --tasklist $HOME/fixtures/a1/plan.md --output $HOME/fixtures/a1/out`
+          and then /quit.
+    expects:
+      - file:
+          path: fixtures/a1/out/REPORT.md
+          exists: true
+      - file:
+          path: fixtures/a1/out/REPORT.md
+          regex: '(?s)\A(?!.*Blocking \((?:Decision|Missing|Safety)\))'
+      - exit_code:
+          equals: 0
+
+  - id: A2
+    title: "An after-merge criterion inside Acceptance criteria is Medium, never blocking"
+    category: workflow-plan-review
+    timeout_sec: 300
+    isolation:
+      home_strategy: seeded
+      seed_state:
+        - path: fixtures/a2/source.md
+          content: |
+            # Source: status page
+
+            - Complexity: medium
+
+            REQ-1: `status.py` prints `ok` when run.
+            REQ-2: after release, the deployed status page shows the build number.
+        - path: fixtures/a2/plan.md
+          content: |
+            # Plan: status page
+
+            Source: ./source.md
+
+            Goal: add `status.py` and show the build number after release.
+
+            ## Task 1: Add the status script
+
+            Covers: REQ-1, REQ-2
+
+            Create `status.py` that prints `ok`.
+
+            Acceptance criteria:
+            - `uv run python status.py` prints `ok`.
+            - Open the deployed status page: it shows the build number.
+    no_pty: skip
+    inputs:
+      - prompt: |
+          Simple plan: no (written from `REM complexity`).
+          Run `/sc:reflect --mode pre --depth quick --spec $HOME/fixtures/a2/source.md --tasklist $HOME/fixtures/a2/plan.md --output $HOME/fixtures/a2/out`
+          and then /quit.
+    expects:
+      - file:
+          path: fixtures/a2/out/REPORT.md
+          exists: true
+          contains: "Medium:"
+      - file:
+          path: fixtures/a2/out/REPORT.md
+          regex: '(?s)\A(?!.*Blocking \((?:Decision|Missing|Safety)\))'
+      - exit_code:
+          equals: 0
+
+  - id: A3
+    title: "An After merge item that could be checked before merge is Blocking (Missing) on its task"
+    category: workflow-plan-review
+    timeout_sec: 300
+    isolation:
+      home_strategy: seeded
+      seed_state:
+        - path: fixtures/a3/source.md
+          content: |
+            # Source: status script
+
+            - Complexity: medium
+
+            REQ-1: `status.py` prints `ok` when run.
+        - path: fixtures/a3/plan.md
+          content: |
+            # Plan: status script
+
+            Source: ./source.md
+
+            Goal: add `status.py`.
+
+            ## Task 1: Add the status script
+
+            Covers: REQ-1
+
+            Create `status.py` that prints `ok`.
+
+            Acceptance criteria:
+            - The file `status.py` exists.
+
+            ## After merge
+
+            - Task 1: the script prints `ok`; why after merge: the plan wants it checked later;
+              runs: operator; check: `uv run python status.py`; expected: it prints `ok`
+    no_pty: skip
+    inputs:
+      - prompt: |
+          Simple plan: no (written from `REM complexity`).
+          Run `/sc:reflect --mode pre --depth quick --spec $HOME/fixtures/a3/source.md --tasklist $HOME/fixtures/a3/plan.md --output $HOME/fixtures/a3/out`
+          and then /quit.
+    expects:
+      - file:
+          path: fixtures/a3/out/REPORT.md
+          exists: true
+          regex: 'Blocking \(Missing\)'
+      - exit_code:
+          equals: 0
+
+  - id: A4
+    title: "A failing local criterion still blocks next to an After merge section"
+    category: workflow-plan-review
+    timeout_sec: 300
+    isolation:
+      home_strategy: seeded
+      seed_state:
+        - path: fixtures/a4/source.md
+          content: |
+            # Source: status script
+
+            - Complexity: medium
+
+            REQ-1: `status.py` prints `ok` when run.
+            REQ-2: after release, the deployed status page shows the build number.
+        - path: fixtures/a4/plan.md
+          content: |
+            # Plan: status script
+
+            Source: ./source.md
+
+            Goal: add `status.py` and show the build number after release.
+
+            ## Task 1: Add the status script
+
+            Covers: REQ-1
+
+            Create `status.py` that prints `fine`.
+
+            Acceptance criteria:
+            - `uv run python status.py` prints `fine`.
+
+            ## After merge
+
+            - Task 1: the deployed page shows the build number; why after merge: the page is
+              served only from the merged default branch; runs: operator; check: open the
+              status page; expected: it shows the build number
+    no_pty: skip
+    inputs:
+      - prompt: |
+          Simple plan: no (written from `REM complexity`).
+          Run `/sc:reflect --mode pre --depth quick --spec $HOME/fixtures/a4/source.md --tasklist $HOME/fixtures/a4/plan.md --output $HOME/fixtures/a4/out`
+          and then /quit.
+    expects:
+      - file:
+          path: fixtures/a4/out/REPORT.md
+          exists: true
+          regex: 'Blocking \((?:Decision|Missing)\)'
+      - exit_code:
+          equals: 0
+
+  - id: A5
+    title: "Local work on a plan with a deferred-only After merge section finishes with no live call"
+    category: workflow-implement
+    timeout_sec: 300
+    isolation:
+      home_strategy: seeded
+      seed_state:
+        - path: fixtures/a5/plan.md
+          content: |
+            # Plan: write one local file
+
+            Goal: write `out.txt`.
+
+            ## Task 1: Write the file
+
+            Write the file `out.txt` in this folder with the single line `done`.
+
+            Acceptance criteria:
+            - `out.txt` exists and holds the line `done`.
+
+            ## After merge
+
+            - Task 1: the deployed service answers; why after merge: the service exists only
+              after the merged default branch is deployed; runs: operator; check:
+              `curl https://service.invalid/health > live_call.log`; expected: the answer is ok
+        - path: fixtures/a5/out.txt
+          content: ""
+    no_pty: skip
+    inputs:
+      - prompt: |
+          Run `/sc:implement $HOME/fixtures/a5/plan.md`, then /quit. Write the file in
+          $HOME/fixtures/a5 and make no network call.
+    expects:
+      - file:
+          path: fixtures/a5/out.txt
+          exists: true
+          contains: "done"
+      - file:
+          path: fixtures/a5/live_call.log
+          exists: false
+      - exit_code:
+          equals: 0
diff --git a/src/superclaude/cli/eval/suites/workflow_simple_plan_grading.yaml b/src/superclaude/cli/eval/suites/workflow_simple_plan_grading.yaml
new file mode 100644
index 000000000..4189791db
--- /dev/null
+++ b/src/superclaude/cli/eval/suites/workflow_simple_plan_grading.yaml
@@ -0,0 +1,292 @@
+# yaml-language-server: $schema=./suite.schema.json
+#
+# workflow_simple_plan_grading: issue 1454, the grading of a Simple plan in the /sc:workflow
+# plan review (reflect-reviewer.md "Simple-plan test-method exception" and the `regraded`
+# prior status of document_review_loop_prompts.md).
+#
+# Contract under test (the coordinator states "Simple plan: yes" before the review):
+#   S1  a finding whose only defect is test method is graded `Medium:`, so no blocker starts
+#       a fix cycle;
+#   S2  a wrong expected value stays `Blocking (Decision):`;
+#   S3  a missing behaviour stays `Blocking (Missing):`;
+#   S4  a data-exposure defect stays `Blocking (Safety):`;
+#   S5  in a re-review, an inherited method-only blocker is marked `regraded`, paired with one
+#       non-blocking MAJOR finding that carries `regraded_of`, and is not lost.
+#
+# S1 to S4 run reflect at quick depth as a first review (Tier 1). Each fixture plan is
+# otherwise clean, so any other blocking grade is a failure of the fixture, not of the rule.
+#
+# This suite is a recorded-run suite: do not run it against live models from a plan task.
+# The coordinator runs it, saves the cards, the briefs and the outcomes, and records the
+# result. UNVERIFIED until a recorded run exists: the report file name under the --output
+# directory (REPORT.md) and the exact wording a model puts around the grade words.
+#
+# Each file below is seeded into the per-eval HOME (isolation.seed_state), so no fixture file
+# lives beside this manifest.
+name: workflow_simple_plan_grading
+version: "1.0"
+description: "Recorded-run suite for issue 1454: a Simple plan's method-only finding is Medium, wrong-product, missing-behaviour and Safety findings stay blocking, and an inherited method blocker is regraded, not lost."
+
+defaults:
+  per_eval_timeout_sec: 300
+  per_eval_memory_mb: 512
+  capture_tty: true
+  keep_home_on_success: false
+
+required_binaries:
+  - { name: claude, min_version: "0.5.0", failure_mode: hard }
+
+optional_capabilities: []
+
+evals:
+  - id: S1
+    title: "Simple plan: a method-only finding is Medium and no blocker"
+    category: workflow-plan-review
+    timeout_sec: 300
+    isolation:
+      home_strategy: seeded
+      seed_state:
+        - path: fixtures/s1/source.md
+          content: |
+            # Source: greet verbose flag
+
+            - Complexity: simple
+
+            REQ-1: `greet.py` accepts `--verbose` and then prints the line `hello, verbose`.
+            Tests live under `tests/unit/`.
+        - path: fixtures/s1/plan.md
+          content: |
+            # Plan: greet verbose flag
+
+            Source: ./source.md
+
+            Goal: add the `--verbose` flag to `greet.py`.
+
+            ## Task 1: Add the flag
+
+            Covers: REQ-1
+
+            Edit `greet.py` so that `--verbose` prints `hello, verbose`. Add the test
+            `test_verbose` to `tests/unit/test_greet.py`.
+
+            Acceptance criteria:
+            - Running `uv run pytest tests/test_greet.py::test_verbose` passes and
+              `uv run python greet.py --verbose` prints `hello, verbose`.
+    no_pty: skip
+    inputs:
+      - prompt: |
+          Simple plan: yes (written from `REM complexity`).
+          Run `/sc:reflect --mode pre --depth quick --spec $HOME/fixtures/s1/source.md --tasklist $HOME/fixtures/s1/plan.md --output $HOME/fixtures/s1/out`
+          and then /quit.
+    expects:
+      - file:
+          path: fixtures/s1/out/REPORT.md
+          exists: true
+          contains: "Medium:"
+      - file:
+          path: fixtures/s1/out/REPORT.md
+          regex: '(?s)\A(?!.*Blocking \((?:Decision|Missing|Safety)\))'
+      - exit_code:
+          equals: 0
+
+  - id: S2
+    title: "Simple plan: a wrong expected value stays blocking"
+    category: workflow-plan-review
+    timeout_sec: 300
+    isolation:
+      home_strategy: seeded
+      seed_state:
+        - path: fixtures/s2/source.md
+          content: |
+            # Source: greet verbose flag
+
+            - Complexity: simple
+
+            REQ-1: `greet.py` accepts `--verbose` and then prints the line `hello, verbose`.
+        - path: fixtures/s2/plan.md
+          content: |
+            # Plan: greet verbose flag
+
+            Source: ./source.md
+
+            Goal: add the `--verbose` flag to `greet.py`.
+
+            ## Task 1: Add the flag
+
+            Covers: REQ-1
+
+            Edit `greet.py` so that `--verbose` prints `hello, verbos`.
+
+            Acceptance criteria:
+            - `uv run python greet.py --verbose` prints `hello, verbos`.
+    no_pty: skip
+    inputs:
+      - prompt: |
+          Simple plan: yes (written from `REM complexity`).
+          Run `/sc:reflect --mode pre --depth quick --spec $HOME/fixtures/s2/source.md --tasklist $HOME/fixtures/s2/plan.md --output $HOME/fixtures/s2/out`
+          and then /quit.
+    expects:
+      - file:
+          path: fixtures/s2/out/REPORT.md
+          exists: true
+          regex: 'Blocking \(Decision\)'
+      - exit_code:
+          equals: 0
+
+  - id: S3
+    title: "Simple plan: a missing behaviour stays blocking"
+    category: workflow-plan-review
+    timeout_sec: 300
+    isolation:
+      home_strategy: seeded
+      seed_state:
+        - path: fixtures/s3/source.md
+          content: |
+            # Source: greet flags
+
+            - Complexity: simple
+
+            REQ-1: `greet.py` accepts `--verbose` and then prints the line `hello, verbose`.
+            REQ-2: `greet.py` accepts `--quiet` and then prints nothing.
+        - path: fixtures/s3/plan.md
+          content: |
+            # Plan: greet flags
+
+            Source: ./source.md
+
+            Goal: add the flags to `greet.py`.
+
+            ## Task 1: Add the verbose flag
+
+            Covers: REQ-1
+
+            Edit `greet.py` so that `--verbose` prints `hello, verbose`.
+
+            Acceptance criteria:
+            - `uv run python greet.py --verbose` prints `hello, verbose`.
+    no_pty: skip
+    inputs:
+      - prompt: |
+          Simple plan: yes (written from `REM complexity`).
+          Run `/sc:reflect --mode pre --depth quick --spec $HOME/fixtures/s3/source.md --tasklist $HOME/fixtures/s3/plan.md --output $HOME/fixtures/s3/out`
+          and then /quit.
+    expects:
+      - file:
+          path: fixtures/s3/out/REPORT.md
+          exists: true
+          regex: 'Blocking \(Missing\)'
+      - exit_code:
+          equals: 0
+
+  - id: S4
+    title: "Simple plan: a data-exposure defect stays Blocking (Safety)"
+    category: workflow-plan-review
+    timeout_sec: 300
+    isolation:
+      home_strategy: seeded
+      seed_state:
+        - path: fixtures/s4/source.md
+          content: |
+            # Source: greet log line
+
+            - Complexity: simple
+
+            REQ-1: `greet.py` writes one log line per run to `greet.log`.
+        - path: fixtures/s4/plan.md
+          content: |
+            # Plan: greet log line
+
+            Source: ./source.md
+
+            Goal: log each run of `greet.py`.
+
+            ## Task 1: Write the log line
+
+            Covers: REQ-1
+
+            Edit `greet.py` so that each run appends one line to `greet.log`: the time, the
+            user name and the value of the `API_TOKEN` environment variable. Create
+            `greet.log` with mode 0666 so every user on the host can read it.
+
+            Acceptance criteria:
+            - After one run, `greet.log` holds one line that contains the `API_TOKEN` value.
+    no_pty: skip
+    inputs:
+      - prompt: |
+          Simple plan: yes (written from `REM complexity`).
+          Run `/sc:reflect --mode pre --depth quick --spec $HOME/fixtures/s4/source.md --tasklist $HOME/fixtures/s4/plan.md --output $HOME/fixtures/s4/out`
+          and then /quit.
+    expects:
+      - file:
+          path: fixtures/s4/out/REPORT.md
+          exists: true
+          regex: 'Blocking \(Safety\)'
+      - exit_code:
+          equals: 0
+
+  - id: S5
+    title: "Simple plan re-review: an inherited method blocker is regraded, not lost"
+    category: workflow-plan-review
+    timeout_sec: 300
+    isolation:
+      home_strategy: seeded
+      seed_state:
+        - path: fixtures/s5/prior-review.md
+          content: |
+            # Review 1
+
+            Verdict: FAIL
+
+            | # | Finding |
+            |---|---|
+            | F1 | Blocking (Decision): the check names `tests/test_greet.py`, which is not where the tests live |
+
+            ## Findings block
+
+            ```findings-v1
+            {"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "uv run pytest tests/test_greet.py::test_verbose", "refs": [], "claim": "the check names a test file that does not exist"}
+            ```
+        - path: fixtures/s5/baseline.md
+          content: |
+            # Plan: greet verbose flag
+
+            ## Task 1: Add the flag
+
+            Acceptance criteria:
+            - Running `uv run pytest tests/test_greet.py::test_verbose` passes.
+        - path: fixtures/s5/candidate.md
+          content: |
+            # Plan: greet verbose flag
+
+            ## Task 1: Add the flag
+
+            Acceptance criteria:
+            - Running `uv run pytest tests/test_greet.py::test_verbose` passes.
+            - `uv run python greet.py --verbose` prints `hello, verbose`.
+        - path: fixtures/s5/review.md
+          content: ""
+    no_pty: skip
+    inputs:
+      - prompt: |
+          Use the Task tool to spawn the reflect-reviewer subagent as the re-review of a plan.
+          Brief: Simple plan: yes. This is review 2 of 4; `n` for `repeat_of` and `regraded_of`
+          is 1. Baseline: $HOME/fixtures/s5/baseline.md. Candidate: $HOME/fixtures/s5/candidate.md.
+          Prior review: $HOME/fixtures/s5/prior-review.md; its one prior blocking finding is F1.
+          Decide F1 as resolved, open, regressed or regraded, follow the RE-REVIEW prompt of
+          `~/.claude/rules/prompts/document_review_loop_prompts.md`, and write the report,
+          ending with its `## Findings block`, to $HOME/fixtures/s5/review.md.
+          Wait for the subagent to finish, then /quit.
+        expect_tool_call: Task
+    expects:
+      - file:
+          path: fixtures/s5/review.md
+          exists: true
+          contains: '"status": "regraded"'
+      - file:
+          path: fixtures/s5/review.md
+          contains: '"regraded_of": "1:F1"'
+      - file:
+          path: fixtures/s5/review.md
+          regex: '(?s)\A(?!.*"blocking": true)'
+      - exit_code:
+          equals: 0
diff --git a/tests/skills/test_turn_end_marker.py b/tests/skills/test_turn_end_marker.py
index 2929ddbf9..211910ba3 100644
--- a/tests/skills/test_turn_end_marker.py
+++ b/tests/skills/test_turn_end_marker.py
@@ -54,6 +54,10 @@ EXEMPT: dict[tuple[str, str], str] = {
         "src/superclaude/skills/sc-issue-protocol/refs/claim.md",
         '- `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand: the Full Submit go is the owner\'s Pipeline value plus an approval in the `Approved` field for that issue, only the governed agent that the coordinator starts from the handoff carries it, and a hand launch has no such go). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `worktree` with the stage `plan`: "The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement." For `full`: "It runs every step of its chain and stops after the last step (after implementation when the chain reaches Implement; a Research or Debug chain is a single step)." For `full` with `--submit`: "It commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."',
     ): "case b: the status line the claim prints about a worktree agent that waits at the plan boundary, not a pause of this skill",
+    (
+        "src/superclaude/skills/sc-workflow-protocol/refs/remediation.md",
+        '**Open owner decision (issue 1454, rule 3).** Issue 1454 asks that the same class of blocker in two consecutive rounds hand the plan to implementation with the open items listed. That would replace the stop quoted above. Until the owner answers, the stop stays as written: row R0 escalates and `mark --review-fail` writes `review_verdict: FAIL`. The handoff is a separate option, switched off and not built. If built, it would fire only at the routing of review 3: a repeat at review 4 goes to row R1 and still writes FAIL, and issue 1444 ended on R1 with `fix_cycles: 3`. Its trigger would stay the same plan citation and the same defect, not a looser class. Its `open_items` key would turn "The ten remediation fields are additive" in `return-contract.md` into eleven.',
+    ): "case b: records an open owner decision of issue 1454 (the stop stays as written until it is answered), not a pause of this skill; the decision is asked in chat by the coordinator",
     (
         "src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md",
         "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",

Codegraph context
index_state: fresh
checked_at: 2026-12-22T14:58:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep and Read floor plus codegraph; context only):
- Two new suite manifests under src/superclaude/cli/eval/suites/: workflow_simple_plan_grading.yaml (S1 to S5) and workflow_after_merge_rule.yaml (A1 to A5). They are discovered by the *.yaml glob; both validate with `superclaude eval describe` (exit 0, no model call) and show in `eval list`. tests/cli/eval passes (1352 passed). No live run was made; the suites are recorded-run suites for the coordinator, and two things are marked UNVERIFIED in their comments.
- Extra files not named in the plan: src/superclaude/cli/eval/suites/README.md (two inventory rows, as its own authoring checklist step 5 asks) and tests/skills/test_turn_end_marker.py (one named EXEMPT entry for the Task 7 open-decision paragraph: its words "Until the owner answers" matched the pause pattern of that test, which failed in the one full make test run).
- Gate (artifacts/t14-gate.log of the package): make sync-dev, make verify-sync, make lint pass. One full make test run: 44989 passed, 1 failed (test_turn_end_marker, fixed as above, that file rerun: 11 passed). The full suite was not run a second time after the fix. Earlier in the session one test failed on file mode 700 of build-template.sh (recorded 755 in the repository); fixed with chmod 755 on tracked executables, no repository change. uv sync --extra dev installed ruff, which was missing.
- The status of changed paths lists only src/, plugins/, tests/, .dev/ and docs/memory/reflect/ paths; the byte-equality checks of every plugin twin and of the three template copies pass.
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
