# Task

Give an unknown project scope the reason `scope_unknown`

Edit `SweepModule.output` in `src/superclaude/cli/sweep/module.py` (reasons are defined at lines 42-43, the decision at lines 330-337): add a constant `REASON_SCOPE = "scope_unknown"` and set it as the reason when `result.ctx.scope is None or not result.ctx.scope.known`, ahead of `coverage_incomplete` and `latest_not_written`, so a blind scan is `degraded` and not `success`. Do not change `project_scope` in `src/superclaude/cli/sweep/scope.py`, the Orca worktree filtering in `src/superclaude/cli/sweep/probes.py`, or report publication: the report and `latest.json` are still written for such a root. Extend `tests/sweep/test_module_stages.py` using its `world` fixture, whose root holds an empty `.git` folder (known scope) and must keep giving no reason.

Constraints:
- `--root` keeps its exact behaviour, so the old cron line works on the new build. Project scope in `src/superclaude/cli/sweep/scope.py` is not widened to the workspace, and old `engine-root` state and reports are not deleted.
- Nothing writes `.dev/sweeps/` into a foreign repository's `.git/info/exclude`; the source marks that write as needing the owner's decision, so it is not built and reports in foreign repositories may show as untracked files.

Acceptance criteria:
- A new test removes the fixture root's `.git` folder and shows `(out.ok, out.reason, out.exit_code) == (True, "scope_unknown", 0)` with `out.payload["report_path"]` an existing file and `latest.json` written under the root's `.dev/sweeps`.
- A new test with a `.git` pointer file of an unexpected shape also gives `scope_unknown`, and one with incomplete coverage on an unknown scope gives `scope_unknown`, not `coverage_incomplete`.
- The worker mapping in `src/superclaude/cli/engine/worker.py` (an `ok` result with a reason becomes `degraded`, lines 133-167) needs no edit; a new test in `tests/sweep/test_module_stages.py` or `tests/engine/test_worker.py` confirms the token `scope_unknown` passes its bounded-token check.
