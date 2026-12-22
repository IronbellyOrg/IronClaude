be079ea8ce31770c5578b329f2354710c0baf8af
Review one task for spec compliance.

Task brief: ## Task 9: Document the version source in `CONTRIBUTING.md`

Depends on: Task 2

In `CONTRIBUTING.md`, section "Pre-PR local checks" (lines 34 to 48): change "run these three commands" to four; replace `uv run ruff check src/ tests/` in the code block (line 39) with `scripts/ruff.sh check src/ tests/` and add the line `scripts/ruff.sh format --check src/ tests/` after it; update the first bullet (line 46) to name the launcher and add a bullet that explains the format check. Add these four statements in plain sentences: the ruff version lives only in `.ruff-version`; CI and pre-commit read the same file through `scripts/ruff.sh`; outside the Coder workspace a contributor needs only `uv` and `bash` and gets the same ruff version as CI (the first run downloads that version once into the uv cache, and later runs use the cache); when the Coder ruff version is bumped, IronClaude changes first (one pull request that changes `.ruff-version` and reformats with that version), and Coder follows. Add one sentence that the literal command `uv run ruff format --check src/ tests/` equals the gate only while the ruff on PATH equals `.ruff-version`, and that a bare `ruff` or `uv run ruff` is not a supported gate.

Covers: REQ-618003, REQ-618005, REQ-618006

Acceptance criteria:
- `grep -n 'ruff-version' CONTRIBUTING.md` hits the new sentences, `grep -n 'scripts/ruff.sh format --check src/ tests/' CONTRIBUTING.md` hits the code block, and `grep -n 'uv run ruff format --check' CONTRIBUTING.md` hits the sentence about the literal command.
- The text states what a contributor outside Coder gets (only `uv` and `bash`, same version as CI, first-use download) and which repository changes first on a bump (IronClaude first).
- The rest of the file (the PR-target section from line 50 and everything after it) is unchanged.

AC ids (source order):
T9.AC1: `grep -n 'ruff-version' CONTRIBUTING.md` hits the new sentences, `grep -n 'scripts/ruff.sh format --check src/ tests/' CONTRIBUTING.md` hits the code block, and `grep -n 'uv run ruff format --check' CONTRIBUTING.md` hits the sentence about the literal command.
T9.AC2: The text states what a contributor outside Coder gets (only `uv` and `bash`, same version as CI, first-use download) and which repository changes first on a bump (IronClaude first).
T9.AC3: The rest of the file (the PR-target section from line 50 and everything after it) is unchanged.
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
Start sha: be079ea8ce31770c5578b329f2354710c0baf8af
Diff against the start snapshot: 
diff --git a/CONTRIBUTING.md b/CONTRIBUTING.md
index f332e5fe8..9bf3e0643 100644
--- a/CONTRIBUTING.md
+++ b/CONTRIBUTING.md
@@ -33,20 +33,24 @@ git switch --detach origin/integration
 
 ### Pre-PR local checks
 
-Before opening a PR, run these three commands from the repo root:
+Before opening a PR, run these four commands from the repo root:
 
 ```bash
-uv run ruff check src/ tests/
+scripts/ruff.sh check src/ tests/
+scripts/ruff.sh format --check src/ tests/
 uv run pytest tests/<changed-area>/ -v
 make verify-sync
 ```
 
 What each one checks:
 
-- `uv run ruff check src/ tests/` — Ruff lint over the whole source + tests tree. Catches new F-class, E-class, I-class, N-class, and W-class violations introduced by your branch.
+- `scripts/ruff.sh check src/ tests/` — Ruff lint over the whole source + tests tree. Catches new F-class, E-class, I-class, N-class, and W-class violations introduced by your branch.
+- `scripts/ruff.sh format --check src/ tests/` — Ruff format check over the same tree. It changes no file; run `scripts/ruff.sh format src/ tests/` to apply the formatting it asks for. CI runs this same check and fails the PR when it is red.
 - `uv run pytest tests/<changed-area>/ -v` — Pytest for the specific subtree your PR modifies (e.g. `tests/audit/` if you touched audit code). Faster than the full suite; catches functional regressions in the area you changed.
 - `make verify-sync` — Drift check between `src/superclaude/` (source of truth for skills/agents/commands) and `.claude/` (the synced dev copies). If you edit `src/superclaude/skills/`, `src/superclaude/agents/`, or `src/superclaude/commands/`, run `make sync-dev` before this check.
 
+The ruff version lives only in `.ruff-version` at the repository root. CI and pre-commit read the same file through `scripts/ruff.sh`, so a local run, a commit hook and CI all format alike. Outside the Coder workspace you need only `uv` and `bash`, and you get the same ruff version as CI: the first run downloads that version once into the uv cache, and later runs use the cache. When the Coder ruff version is bumped, IronClaude changes first (one pull request that changes `.ruff-version` and reformats with that version), and Coder follows. The literal command `uv run ruff format --check src/ tests/` equals the gate only while the ruff on your PATH equals `.ruff-version`; a bare `ruff` or `uv run ruff` is not a supported gate.
+
 ### Opening a PR
 
 This repository is a fork. PRs go to `IronbellyOrg/IronClaude`, never to the upstream parent `SuperClaude-Org/SuperClaude_Framework`. A bare `gh pr create` in a fork targets the parent repository by default.
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t9-checks.log b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t9-checks.log
new file mode 100644
index 000000000..3ad8bf189
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/artifacts/t9-checks.log
@@ -0,0 +1,16 @@
+== ruff-version sentences ==
+52:The ruff version lives only in `.ruff-version` at the repository root. CI and pre-commit read the same file through `
+== launcher format line in the code block ==
+40:scripts/ruff.sh format --check src/ tests/
+48:- `scripts/ruff.sh format --check src/ tests/` — Ruff format check over the same tree. It changes no file; run `scr
+== literal command sentence ==
+52:The ruff version lives only in `.ruff-version` at the repository root. CI and pre-commit read the same file through `
+== text checks ==
+1
+1
+== sections after the PR-target heading identical to start ==
+ CONTRIBUTING.md | 10 +++++++---
+ 1 file changed, 7 insertions(+), 3 deletions(-)
+== format check (Markdown in scope) ==
+1 file already formatted
+rc=0

Codegraph context
index_state: fresh
checked_at: 2026-12-22T04:12:32Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-618
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-618
call codegraph only when index_state: fresh, never to widen scope
Q2b: no symbol definition, signature or behaviour was changed by this task, so there is no dependent to list.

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
