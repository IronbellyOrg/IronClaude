1e469367585250909d70b45f6c75abcc76e818b0
Review one task for spec compliance.

Task brief: ## Task 12: Write the decision record and the Coder-change description

Depends on: Task 11

Write `./artifacts/decision-record.md` in this package. It is the text the pull request body, the coordinator's issue comment and the final result file point to. Sections: the chosen option and why (one tracked `.ruff-version`, read through one launcher; "ruff on PATH with no pin" rejected because CI has no Coder image; a `ruff==` pin in `pyproject.toml` rejected because pre-commit and the Coder image build cannot read an optional-dependency list); the pin sites and what happened to each (`pyproject.toml` dev extra removed, `.pre-commit-config.yaml` replaced, `uv.lock` untracked so no edit, the "must equal" comments deleted); how CI learns the version and what a contributor outside Coder gets; the twelve flagged Markdown files (six present and reformatted at 0.17.7 together with `repro/boundary_fork_repro.py`, six no longer exist); the release order on a Coder ruff bump (IronClaude first: one pull request changes `.ruff-version` and reformats at that version, it merges to `integration` and reaches `master`; Coder second); the three disagreement windows (gates none; bare `ruff` on a workspace PATH until the image is rebuilt; a feature branch cut before a bump, aligned by the mandatory pre-PR rebase); and the matching change in the private Coder repository, described and not made (its image build installs the version in IronClaude's `.ruff-version` as the ruff on PATH and fails if `ruff --version` differs; its Renovate stops bumping ruff; open: how Coder fetches the file and whether a read token is needed, and whether the image pre-warms the uv cache). Under the heading "Open items" the record holds these named items: the owner's confirmation of the direction of the version flow (if "Coder-derived" means Coder writes `.ruff-version` into IronClaude, only the release order flips); first use of a version needs PyPI; the two ruff tests (`tests/cli/eval/test_ban_import_rule.py`, `tests/cli/eval/test_claude_process_adapter.py`) now need `uvx` and a cached or downloadable ruff 0.17.7; `scripts/ruff.sh` needs bash, and a CRLF `.ruff-version` is accepted by the launcher but not by the skill text `$(cat .ruff-version)` (known limit: the file is written with LF and Windows hosts are unsupported); the criterion text for the literal `uv run ruff format --check src/ tests/` command needs amending on the issue; and the publishing step's expected observations: both format checks are run again after the mandatory rebase onto `origin/integration` (a newly merged Markdown file can be flagged), and the `lint` job log on the pull request shows `scripts/ruff.sh` for both ruff steps at ruff 0.17.7.

Covers: REQ-618001, REQ-618002, REQ-618003, REQ-618006

Acceptance criteria:
- `./artifacts/decision-record.md` exists and has a heading for each of: chosen option and reason, pin sites, CI and outside-Coder contributor, flagged Markdown files, release order, matching Coder change, open items.
- The open items list names each of: the owner's confirmation of the direction of the version flow, the first-use download, the two tests' dependency on `uvx`, the CRLF known limit, the criterion text of the literal command, the re-run of both format checks after the rebase, and the expected `lint` job log on the pull request.
- The record states which repository changes first when the Coder ruff version is bumped (IronClaude first, Coder second) and that CI and the workspaces therefore never disagree on a gate.
- The record names the untracked `uv.lock`, the six missing files, and that the Coder repository was not edited.
- No file outside `./artifacts/` is created or changed by this task.

AC ids (source order):
T12.AC1: `./artifacts/decision-record.md` exists and has a heading for each of: chosen option and reason, pin sites, CI and outside-Coder contributor, flagged Markdown files, release order, matching Coder change, open items.
T12.AC2: The open items list names each of: the owner's confirmation of the direction of the version flow, the first-use download, the two tests' dependency on `uvx`, the CRLF known limit, the criterion text of the literal command, the re-run of both format checks after the rebase, and the expected `lint` job log on the pull request.
T12.AC3: The record states which repository changes first when the Coder ruff version is bumped (IronClaude first, Coder second) and that CI and the workspaces therefore never disagree on a gate.
T12.AC4: The record names the untracked `uv.lock`, the six missing files, and that the Coder repository was not edited.
T12.AC5: No file outside `./artifacts/` is created or changed by this task.
Global constraints: ## Constraints

- Edit installed skill and template text under `src/superclaude/` only, then run `make sync-dev`; the copies under `.claude/` are generated, ignored by git, and must never be staged.
- Do not add an `exclude` for Markdown or for any other new path to `[tool.ruff.format]` in `pyproject.toml`; leave the `[tool.ruff]`, `[tool.ruff.format]` and `[tool.ruff.lint]` tables (lines 175 to 220) unchanged.
- Do not edit the private Coder repository; the matching Coder change is only described in the decision record of the last task.
- Do not add a guard test file for the version source, and do not add an environment variable or any second place that names a ruff version.
- The `/sc:pr-submit` skill text must not name `scripts/ruff.sh`: the skill is installed into other projects that have neither the script nor the version file.
- The ruff version is `0.17.7`, the version the Coder workspace has today (`ruff --version` prints `ruff 0.17.7`); every reformat in this plan is produced by that version through the launcher.
- Dated records that quote 0.15.20 (`docs/designs/issue-watcher.md` lines 97 and 841, `docs/testing/v6.0.0/post-release-report.md` line 141) and `scripts/dependency_baseline.txt` stay unchanged.
- `uv.lock` is not tracked (it is ignored by `.gitignore`), so it has no edit.
- Every acceptance check below must be able to pass at the point where its own task ends: a check that needs the result of a later task is placed in that later task. The full-suite run and the format-gate runs are therefore in the last file-changing task.
- No task commits anything, and no task stages anything except the one `git add scripts/ruff.sh` of Task 2's mode check (D-1). The step that publishes the work stages every changed path, `scripts/ruff.sh` and `.ruff-version` included, and never a path under `.claude/`.
Start sha: 1e469367585250909d70b45f6c75abcc76e818b0
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/decision-record.md b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/decision-record.md
new file mode 100644
index 000000000..1023f00d1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/decision-record.md
@@ -0,0 +1,85 @@
+# Decision record: one ruff version source for IronClaude (issue 618)
+
+## In plain words
+
+Background: IronClaude used to name its ruff version (the Python and Markdown code formatter) in three places, all at 0.15.20, while the Coder workspace has 0.17.7. The two disagree on how Markdown files are formatted, so the same file passed in one place and failed in another. This change makes one tracked file, `.ruff-version`, the only place that names a version, and one small script, `scripts/ruff.sh`, the only way this repository runs ruff.
+What each answer does: No answer is needed to merge. One thing wants the owner's confirmation before merge: the direction of the version flow (see "Open items", item 1). Yes: nothing changes. No: only the release order flips (Coder writes `.ruff-version` and IronClaude follows).
+Risks: the first use of a version downloads ruff once (network needed); one installed template placeholder gains a space (`{{SC_PLACEHOLDER:data_model_code}}` becomes `{{SC_PLACEHOLDER: data_model_code}}`); the matching Coder change is described here and made elsewhere.
+
+Evidence for every statement below is in this package's `artifacts/` folder (`t2-checks.log` to `t11-make-test.log`) and in `progress.md`.
+
+## Chosen option and reason
+
+One tracked file, `.ruff-version`, holding `0.17.7`, read through one launcher, `scripts/ruff.sh`, which runs `uvx ruff@<that version>` and passes every argument through. CI, `make lint`, `make format`, the pre-commit hook, the two ruff tests and the `/sc:pr-submit` format gate all end up on that version.
+
+Rejected:
+- "ruff on PATH with no pin": CI has no Coder image, so CI would need its own ruff and the two could drift again.
+- A `ruff==` pin in `pyproject.toml`: pre-commit and the Coder image build cannot read an optional-dependency list, so a third place would still name a version.
+
+Markdown stays in the formatter's scope (owner, 2026-12-22: "618 - reformat the six markdown files then and proceed without excluding markdown files"). No `exclude` for Markdown was added to `[tool.ruff.format]`; that table is byte-identical to before (`t7-checks.log`).
+
+## Pin sites
+
+| Site | What happened |
+|---|---|
+| `pyproject.toml` dev extra, `ruff==0.15.20` and its four comment lines | removed, nothing added in its place (an unpinned `ruff` entry would put a floating ruff in `.venv/bin`) |
+| `.pre-commit-config.yaml`, `astral-sh/ruff-pre-commit` at `v0.15.20` | replaced by a local hook that runs `scripts/ruff.sh format --force-exclude`; the "rev must equal the pyproject pin" comment is deleted |
+| `uv.lock` | not tracked (`.gitignore` lists it; `git ls-files uv.lock` prints nothing), so it has no edit. A local copy exists on disk and stays untracked |
+| `.github/workflows/test.yml` `lint` job | both ruff steps call `scripts/ruff.sh`; step names unchanged |
+| `Makefile` `lint` and `format` | call `$(RUFF)` = `scripts/ruff.sh` |
+| the two ruff tests | call the launcher instead of `uv run ruff` and `python -m ruff` |
+| `/sc:pr-submit` VG-4 text and the `run_validation_gates` docstring | name both forms: `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has `.ruff-version`, else `uv run ruff format --check src/ tests/`; the skill text names no repository script |
+
+Dated records that quote 0.15.20 (`docs/designs/issue-watcher.md`, `docs/testing/v6.0.0/post-release-report.md`) and `scripts/dependency_baseline.txt` are unchanged by design.
+
+## CI and outside-Coder contributor
+
+CI learns the version from the checked-out `.ruff-version`, through `scripts/ruff.sh`. It needs no credential for the private Coder repository. `astral-sh/setup-uv` already provides `uvx` in the `lint` job.
+
+A contributor outside Coder needs only `uv` and `bash` and gets the same ruff version as CI. The first run downloads that version once into the uv cache; later runs use the cache. `CONTRIBUTING.md` and `.github/workflows/README.md` say so.
+
+## Flagged Markdown files
+
+The issue names twelve files. Six exist and were flagged at ruff 0.17.7; they were reformatted together with one Python file, `repro/boundary_fork_repro.py` (layout only, its syntax tree equals the one at `HEAD`):
+
+- `src/superclaude/examples/release-spec-template.md`
+- `src/superclaude/templates/documents/release-spec-template.md`
+- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`
+- `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`
+- `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`
+- `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`
+
+Six named files no longer exist: `src/superclaude/skills/sc-cli-portify-protocol/refs/code-templates.md`, `src/superclaude/skills/sc-cli-portify-protocol/refs/pipeline-spec.md`, `src/superclaude/skills/sc-roadmap-protocol/refs/adversarial-integration.md`, `src/superclaude/skills/sc-roadmap-protocol/refs/extraction-pipeline.md`, `tests/roadmap/fixtures/recurrence/dispatch_reachability/skipped_verification_step_case.md` and `tests/roadmap/fixtures/recurrence/retry_contract/retry_loop_no_terminal_case.md`. They needed no edit.
+
+Result: `scripts/ruff.sh format --check src/ tests/` flagged 6 files before and exits 0 now; `scripts/ruff.sh format --check .` flagged 7 and exits 0 now (`t11-format.log`, `t11-checks.log`). Ruff 0.17.7 changed only the Python code blocks inside the Markdown files plus one text change: the placeholder above, at `examples/release-spec-template.md:142` and `templates/documents/release-spec-template.md:140`. Nothing else in the repository names `SC_PLACEHOLDER` (searched outside `.dev`, `.claude` and `.git`), and each template still has 57 matching lines.
+
+Test evidence: the full suite (`make test`, run alone, in the background) ran twice on this tree. The first run ended 3 failed, 44594 passed; all three failures were file-mode tests: two tracked scripts (`src/superclaude/hooks/scripts/ask-format-check.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh`) were mode 700 on disk while git records 100755. They were restored with `chmod 755` (an environment fix; no git diff). The second run passed: 44597 passed, 91 skipped, 8 xfailed, exit 0. Because the second run passed, no failure remained to compare with a clean copy of `origin/integration`.
+
+## Release order
+
+When the Coder ruff version is bumped, IronClaude changes first and Coder follows:
+1. One IronClaude pull request changes `.ruff-version` and reformats the repository with that version. It merges to `integration` and reaches `master`.
+2. Then Coder's image build installs the version that IronClaude's `.ruff-version` names.
+
+So CI (which reads `.ruff-version`) and the workspaces never disagree on a gate. There are three windows of disagreement, none of which touches a gate:
+- Gates: none. CI, `make lint`, pre-commit and VG-4 all read the same file.
+- A bare `ruff` on a workspace PATH disagrees until the Coder image is rebuilt. It is not a supported gate (`CONTRIBUTING.md` says so).
+- A feature branch cut before a bump is aligned by the mandatory pre-PR rebase onto `origin/integration`.
+
+## Matching Coder change
+
+Described only. The private Coder repository (IronbellyOrg/Coder) was not edited by this change.
+
+The matching change there: its image build installs the version named in IronClaude's `.ruff-version` as the `ruff` on PATH, and fails the build if `ruff --version` prints a different version; its Renovate configuration stops bumping ruff, because the version now comes from IronClaude. Open for Coder to decide: how Coder fetches the file (and whether a read token is needed), and whether the image pre-warms the uv cache with that version.
+
+## Open items
+
+1. Direction of the version flow (owner confirmation). This change makes IronClaude's `.ruff-version` the source and Coder the follower. If "Coder-derived" in the issue means Coder writes the version into IronClaude, only the release order flips; the launcher, the file and the checks stay.
+2. First use of a version needs the network: `uvx` downloads ruff from PyPI once into the uv cache.
+3. The two ruff tests (`tests/cli/eval/test_ban_import_rule.py`, `tests/cli/eval/test_claude_process_adapter.py`) now need `uvx` on PATH and a cached or downloadable ruff 0.17.7. The venv no longer holds ruff.
+4. CRLF known limit: the launcher accepts a CRLF `.ruff-version`, but the skill text `$(cat .ruff-version)` does not. The file is written with LF, and Windows hosts are unsupported.
+5. The issue's criterion text names the literal command `uv run ruff format --check src/ tests/`. That command equals the gate only while the ruff on PATH equals `.ruff-version`; the criterion text needs amending on the issue (the coordinator posts it).
+6. Re-run both format checks after the mandatory rebase onto `origin/integration`: a Markdown file merged there since the branch was cut can be flagged.
+7. Expected observation on the pull request: the `lint` job log shows `scripts/ruff.sh` for both ruff steps, at ruff 0.17.7.
+8. Task 2's second shellcheck form in the plan (`uvx shellcheck-py --severity=warning`) names no executable; the primary form `uvx pre-commit run shellcheck --files scripts/ruff.sh` passed and was used. Minor plan wording only.
+9. One Medium follow-up recorded by the plan's final review and not repaired: the plan did not name the byproducts that Task 11 removes after `make test`; none were found (`git status` showed only the task's own changes).
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t12-checks.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t12-checks.log
new file mode 100644
index 000000000..4ee272f18
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t12-checks.log
@@ -0,0 +1,30 @@
+== decision record exists ==
+9468 Dec 22 06:17 /home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/decision-record.md
+== headings ==
+3:## In plain words
+11:## Chosen option and reason
+21:## Pin sites
+35:## CI and outside-Coder contributor
+41:## Flagged Markdown files
+58:## Release order
+69:## Matching Coder change
+75:## Open items
+== open items named ==
+Direction of the version flow: 1
+First use of a version needs the network: 1
+need `uvx`: 1
+CRLF known limit: 1
+literal command: 1
+Re-run both format checks after the mandatory rebase: 1
+`lint` job log: 1
+== release order and statements ==
+27:| `uv.lock` | not tracked (`.gitignore` lists it; `git ls-files uv.lock` prints nothing), so it has no edit. A local copy exist
+52:Six named files no longer exist: `src/superclaude/skills/sc-cli-portify-protocol/refs/code-templates.md`, `src/superclaude/skil
+60:When the Coder ruff version is bumped, IronClaude changes first and Coder follows:
+64:So CI (which reads `.ruff-version`) and the workspaces never disagree on a gate. There are three windows of disagreement, none 
+71:Described only. The private Coder repository (IronbellyOrg/Coder) was not edited by this change.
+== files changed since the task-12 snapshot, tree against tree ==
+.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/decision-record.md
+.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/retries/T12/q0-head
+.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t12-checks.log
+.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/progress.md

Codegraph context
index_state: fresh
checked_at: 2026-12-22T04:12:32Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-618
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-618
call codegraph only when index_state: fresh, never to widen scope
Q2b: this task creates a new Markdown file under the package's artifacts folder and changes no symbol, so there is no dependent to list. The facts the record states can be checked against the live files and the logs in the same artifacts folder (t2-checks.log to t11-make-test.log, t11-make-test-run1.log), the package's progress.md, and .ruff-version, scripts/ruff.sh and pyproject.toml in the checkout.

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
