063a86bbfb60a59679d5b53df2c611968b6d9398
Review one task for spec compliance.

Task brief: 
## Task 4: Correct the sentence in `docs/eval/scratch-roots.md` and write the pull request notes

Depends on: Task 3

In `docs/eval/scratch-roots.md`, section "Why an allowlist (and not a denylist)", the sentence that ends "only the three named roots above (resolved symlink-free via `Path.resolve()`) are ever accepted" is wrong after Task 2. Replace the text in the brackets so the sentence says: the parent of each root is resolved, the root's own name is not, so a root that is itself a symbolic link is refused. Change no other sentence of the document.

Write `./artifacts/pr-notes.md` for the pull request text. It holds one line for each of the audit findings C-1047, C-0423 and C-0511 saying what changed, the lines `Refs IronbellyOrg/IronClaude#1829` and `Refs IronbellyOrg/IronClaude#1763`, one line saying that a developer who made `/tmp/eval-runs` or `.dev/eval-runs` a link to another disk is refused after this change and must use a real folder or a mount, and one line naming the two things not done (a link deeper inside a folder given with `--output-dir`; a folder replaced by a link after the check).

Acceptance criteria:
- `docs/eval/scratch-roots.md` no longer contains the words "resolved symlink-free via"; the corrected sentence names the three roots as before and says a root that is a link is refused.
- `./artifacts/t4-docs.log` holds the output of `uv run pytest tests/cli/eval/test_scratch_root_policy.py -q` after the edit, with every test passing (that file compares the document with the policy text in `src/superclaude/cli/eval/config.py`).
- `./artifacts/pr-notes.md` exists and holds the three finding lines, the two `Refs` lines, the line about linked allowed folders and the line about what is not done.
- (F2) Before the commit, `uv run pytest tests/cli/eval -q` and `make lint` pass, and `git status --porcelain --untracked-files=all` lists, outside `.dev/` and `./artifacts/`, only the seven files under Constraints. If the full run or `make lint` fails only in files outside those seven, edit nothing, record the failure in `./artifacts/pr-notes.md` and stop for the coordinator.
(AC ids: T4.AC1..T4.ACk, the bullets under 'Acceptance criteria:' in order.)

Global constraints: 
## Constraints

- Only these files change: `src/superclaude/cli/eval/config.py`, `src/superclaude/cli/eval/artifact_layout.py`, `tests/cli/eval/test_hard_guard_real_home.py`, `tests/cli/eval/test_scratch_root_allowlist.py`, `tests/cli/eval/test_symlink_attacks.py`, `tests/cli/eval/test_artifact_layout.py`, `docs/eval/scratch-roots.md`. Evidence goes under `./artifacts/`.
- `src/superclaude/cli/eval/isolation.py`, `src/superclaude/cli/eval/commands.py` and `src/superclaude/cli/eval/coverage.py` are not edited. The two checks in `isolation.py` change only through the shared helper.
- The tasks run in the order given (audit findings C-1047, then C-0423, then C-0511), so that no test points at the real home folder while the guard is being changed.
- No real evaluation run and no model call. No test in `tests/cli/eval/test_hard_guard_real_home.py` may read or write the real `~/.claude` (F2).
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q` and `make lint` run once, before the commit.
- Not part of this plan: a link deeper inside a folder given with `--output-dir` is still followed; a folder replaced by a link after the check; the path-safety pattern still uses `match` with `$`.
- Use `uv` for every Python command.

Start sha: 063a86bbfb60a59679d5b53df2c611968b6d9398
Diff against the start snapshot: 
diff --git a/docs/eval/scratch-roots.md b/docs/eval/scratch-roots.md
index 7d4547ff3..c3d2686f2 100644
--- a/docs/eval/scratch-roots.md
+++ b/docs/eval/scratch-roots.md
@@ -35,7 +35,8 @@ A misconfigured scratch root that resolves under `~/.claude/`,
 `/etc/`, `/var/lib/`, or any other location with non-eval state would let
 a buggy or malicious suite mutate the operator's real environment. The
 allowlist closes that surface by **defaulting to refusal**: only the
-three named roots above (resolved symlink-free via `Path.resolve()`) are
+three named roots above (the parent of each root is resolved, the root's
+own name is not, so a root that is itself a symbolic link is refused) are
 ever accepted.
 
 The same allowlist powers four layered defenses:

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-070922/artifacts/pr-notes.md ---
# Pull request notes: write guard (sub-issue 1829 of issue 1763)

## What changed, by audit finding

- C-1047: `tests/cli/eval/test_hard_guard_real_home.py` no longer reads or writes the developer's own `~/.claude`. Its fixture builds a stand-in home folder inside pytest's temporary folder and points `HOME` at it, so the tests run on every machine with no skip and no cleanup, and they now require that a refused setup adds no entry at all.
- C-0423: `_resolve_prefix` in `src/superclaude/cli/eval/config.py` resolves the parent of an allowed folder but not the folder's own name, so an allowed folder that is itself a symbolic link no longer allows the link's target. Three new tests cover it (two in `tests/cli/eval/test_scratch_root_allowlist.py`, one in `tests/cli/eval/test_symlink_attacks.py`).
- C-0511: the path-safety pattern in `src/superclaude/cli/eval/artifact_layout.py` refuses the names `.` and `..`, which named the folder shared by all evaluations and the run folder itself. `.hidden` and `a..b` stay accepted (new test in `tests/cli/eval/test_artifact_layout.py`).

Refs IronbellyOrg/IronClaude#1829
Refs IronbellyOrg/IronClaude#1763

## Behaviour change to know about

- A developer who made `/tmp/eval-runs` or `.dev/eval-runs` a link to another disk is refused after this change and must use a real folder or a mount.

## Not done

- Two things are not done: a link deeper inside a folder given with `--output-dir` is still followed, and a folder replaced by a link after the check is not detected.

## Other notes

- `docs/eval/scratch-roots.md` line 19 still says the repository root "anchors against process CWD via `Path.resolve()`"; after this change that wording is imprecise (the parent is resolved, the last name is not). The plan allowed one sentence of that document to change, so the line is left as it is.
- The sub-issue text says this change merges after part 1 (sub-issue 1828). The coordinator lifted that order: it is built on the current integration branch.
- Every other audit finding: out of scope for this run, stays recorded in issue 1703.

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-070922/artifacts/t4-docs.log ---
..................                                                       [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
18 passed, 1 warning in 1.82s

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-070922/artifacts/t4-full.log ---
........................................................................ [  5%]
........................................................................ [ 10%]
........................................................................ [ 15%]
........................................................................ [ 20%]
........................................................................ [ 25%]
........................................................................ [ 31%]
........................................................................ [ 36%]
....................s.s................................................. [ 41%]
........................................................................ [ 46%]
........................................................................ [ 51%]
........................................................................ [ 56%]
........................................................................ [ 62%]
.......s................................................................ [ 67%]
........................................................................ [ 72%]
........................................................................ [ 77%]
................................s....................................... [ 82%]
........................................................................ [ 87%]
........................................................................ [ 93%]
........................................................................ [ 98%]
.........................                                                [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1389 passed, 4 skipped, 1 warning in 28.69s

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-070922/artifacts/t4-lint.log ---
🔍 Checking architecture policy compliance...

=== Check 1/2: Bidirectional Command ↔ Skill Links ===
  ✅ [Check 1]: adversarial → sc-adversarial-protocol
  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
  ✅ [Check 1]: closeout → sc-closeout-protocol
  ✅ [Check 1]: coordinator → sc-coordinator-protocol
  ✅ [Check 1]: decide → sc-decide-protocol
  ✅ [Check 1]: git → sc-git-protocol
  ✅ [Check 1]: graph → sc-graph-protocol
  ✅ [Check 1]: impact → sc-impact-protocol
  ✅ [Check 1]: implement → sc-implement-protocol
  ✅ [Check 1]: init-lite → sc-init-lite-protocol
  ✅ [Check 1]: issue → sc-issue-protocol
  ✅ [Check 1]: iteration-clickup → sc-iteration-clickup-protocol
  ✅ [Check 1]: iteration-plan → sc-iteration-plan-protocol
  ✅ [Check 1]: pm → sc-pm-protocol
  ✅ [Check 1]: post-release → sc-post-release-protocol
  ✅ [Check 1]: pr-submit → sc-pr-submit-protocol
  ✅ [Check 1]: recommend → sc-recommend (utility skill; no -protocol suffix)
  ✅ [Check 1]: reflect → sc-reflect-protocol
  ✅ [Check 1]: release-pipeline → sc-release-pipeline-protocol
  ✅ [Check 1]: release-prep → sc-release-prep-protocol
  ✅ [Check 1]: release-split → sc-release-split-protocol
  ✅ [Check 1]: release-testing → sc-release-testing-protocol
  ✅ [Check 1]: release → sc-release-protocol
  ✅ [Check 1]: spec-panel-stoprule → sc-spec-panel-stoprule-protocol
  ✅ [Check 1]: swarm-wizard → sc-swarm-wizard-protocol
  ✅ [Check 1]: sweep → sc-sweep-protocol
  ✅ [Check 1]: task → sc-task-protocol
  ✅ [Check 1]: troubleshoot → sc-troubleshoot-protocol
  ✅ [Check 1]: validate-tests → sc-validate-tests-protocol
  ✅ [Check 1]: workflow → sc-workflow-protocol
  ✅ [Check 2]: sc-adversarial-protocol ← adversarial.md
  ✅ [Check 2]: sc-auggie-review-protocol ← auggie-review.md
  ✅ [Check 2]: sc-brainstorm-protocol ← brainstorm.md
  ✅ [Check 2]: sc-cleanup-audit-protocol ← cleanup-audit.md
  ✅ [Check 2]: sc-cli-eval-protocol ← cli-eval.md
  ✅ [Check 2]: sc-closeout-protocol ← closeout.md
  ✅ [Check 2]: sc-coordinator-protocol ← coordinator.md
  ✅ [Check 2]: sc-decide-protocol ← decide.md
  ✅ [Check 2]: sc-git-protocol ← git.md
  ✅ [Check 2]: sc-graph-protocol ← graph.md
  ✅ [Check 2]: sc-impact-protocol ← impact.md
  ✅ [Check 2]: sc-implement-protocol ← implement.md
  ✅ [Check 2]: sc-init-lite-protocol ← init-lite.md
  ✅ [Check 2]: sc-issue-protocol ← issue.md
  ✅ [Check 2]: sc-iteration-clickup-protocol ← iteration-clickup.md
  ✅ [Check 2]: sc-iteration-plan-protocol ← iteration-plan.md
  ✅ [Check 2]: sc-pm-protocol ← pm.md
  ✅ [Check 2]: sc-post-release-protocol ← post-release.md
  ✅ [Check 2]: sc-pr-submit-protocol ← pr-submit.md
  ✅ [Check 2]: sc-reflect-protocol ← reflect.md
  ✅ [Check 2]: sc-release-pipeline-protocol ← release-pipeline.md
  ✅ [Check 2]: sc-release-prep-protocol ← release-prep.md
  ✅ [Check 2]: sc-release-protocol ← release.md
  ✅ [Check 2]: sc-release-split-protocol ← release-split.md
  ✅ [Check 2]: sc-release-testing-protocol ← release-testing.md
  ✅ [Check 2]: sc-spec-panel-stoprule-protocol ← spec-panel-stoprule.md
  ✅ [Check 2]: sc-swarm-wizard-protocol ← swarm-wizard.md
  ✅ [Check 2]: sc-sweep-protocol ← sweep.md
  ✅ [Check 2]: sc-task-protocol ← task.md
  ✅ [Check 2]: sc-troubleshoot-protocol ← troubleshoot.md
  ✅ [Check 2]: sc-validate-tests-protocol ← validate-tests.md
  ✅ [Check 2]: sc-workflow-protocol ← workflow.md

=== Check 3/4: Command Size Limits ===
  ⚠️  WARN [Check 3]: brainstorm.md (214 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: reflect.md (315 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: spec-panel-stoprule.md (496 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: spec-panel.md (488 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: troubleshoot.md (226 lines, warn threshold 200)

=== Check 6: Activation Section Present (for paired commands) ===
  ✅ [Check 6]: adversarial.md has ## Activation
  ✅ [Check 6]: auggie-review.md has ## Activation
  ✅ [Check 6]: brainstorm.md has ## Activation
  ✅ [Check 6]: cleanup-audit.md has ## Activation
  ✅ [Check 6]: cli-eval.md has ## Activation
  ✅ [Check 6]: closeout.md has ## Activation
  ✅ [Check 6]: coordinator.md has ## Activation
  ✅ [Check 6]: decide.md has ## Activation
  ✅ [Check 6]: git.md has ## Activation
  ✅ [Check 6]: graph.md has ## Activation
  ✅ [Check 6]: impact.md has ## Activation
  ✅ [Check 6]: implement.md has ## Activation
  ✅ [Check 6]: init-lite.md has ## Activation
  ✅ [Check 6]: issue.md has ## Activation
  ✅ [Check 6]: iteration-clickup.md has ## Activation
  ✅ [Check 6]: iteration-plan.md has ## Activation
  ✅ [Check 6]: pm.md has ## Activation
  ✅ [Check 6]: post-release.md has ## Activation
  ✅ [Check 6]: pr-submit.md has ## Activation
  ✅ [Check 6]: reflect.md has ## Activation
  ✅ [Check 6]: release-pipeline.md has ## Activation
  ✅ [Check 6]: release-prep.md has ## Activation
  ✅ [Check 6]: release.md has ## Activation
  ✅ [Check 6]: release-split.md has ## Activation
  ✅ [Check 6]: release-testing.md has ## Activation
  ✅ [Check 6]: spec-panel-stoprule.md has ## Activation
  ✅ [Check 6]: swarm-wizard.md has ## Activation
  ✅ [Check 6]: sweep.md has ## Activation
  ✅ [Check 6]: task.md has ## Activation
  ✅ [Check 6]: troubleshoot.md has ## Activation
  ✅ [Check 6]: validate-tests.md has ## Activation
  ✅ [Check 6]: workflow.md has ## Activation

=== Check 8: Skill Frontmatter Completeness ===
  ✅ [Check 8]: sc-adversarial-protocol frontmatter complete
  ✅ [Check 8]: sc-auggie-review-protocol frontmatter complete
  ✅ [Check 8]: sc-brainstorm-protocol frontmatter complete
  ✅ [Check 8]: sc-cleanup-audit-protocol frontmatter complete
  ✅ [Check 8]: sc-cli-eval-protocol frontmatter complete
  ✅ [Check 8]: sc-closeout-protocol frontmatter complete
  ✅ [Check 8]: sc-coordinator-protocol frontmatter complete
  ✅ [Check 8]: sc-decide-protocol frontmatter complete
  ✅ [Check 8]: sc-git-protocol frontmatter complete
  ✅ [Check 8]: sc-graph-protocol frontmatter complete
  ✅ [Check 8]: sc-impact-protocol frontmatter complete
  ✅ [Check 8]: sc-implement-protocol frontmatter complete
  ✅ [Check 8]: sc-init-lite-protocol frontmatter complete
  ✅ [Check 8]: sc-issue-protocol frontmatter complete
  ✅ [Check 8]: sc-iteration-clickup-protocol frontmatter complete
  ✅ [Check 8]: sc-iteration-plan-protocol frontmatter complete
  ✅ [Check 8]: sc-pm-protocol frontmatter complete
  ✅ [Check 8]: sc-post-release-protocol frontmatter complete
  ✅ [Check 8]: sc-pr-submit-protocol frontmatter complete
  ✅ [Check 8]: sc-reflect-protocol frontmatter complete
  ✅ [Check 8]: sc-release-pipeline-protocol frontmatter complete
  ✅ [Check 8]: sc-release-prep-protocol frontmatter complete
  ✅ [Check 8]: sc-release-protocol frontmatter complete
  ✅ [Check 8]: sc-release-split-protocol frontmatter complete
  ✅ [Check 8]: sc-release-testing-protocol frontmatter complete
  ✅ [Check 8]: sc-spec-panel-stoprule-protocol frontmatter complete
  ✅ [Check 8]: sc-swarm-wizard-protocol frontmatter complete
  ✅ [Check 8]: sc-sweep-protocol frontmatter complete
  ✅ [Check 8]: sc-task-protocol frontmatter complete
  ✅ [Check 8]: sc-troubleshoot-protocol frontmatter complete
  ✅ [Check 8]: sc-validate-tests-protocol frontmatter complete
  ✅ [Check 8]: sc-workflow-protocol frontmatter complete

=== Check 9: Protocol Naming Consistency ===
  ✅ [Check 9]: sc:adversarial-protocol ends in -protocol
  ✅ [Check 9]: sc:auggie-review-protocol ends in -protocol
  ✅ [Check 9]: sc:brainstorm-protocol ends in -protocol
  ✅ [Check 9]: sc:cleanup-audit-protocol ends in -protocol
  ✅ [Check 9]: sc:cli-eval-protocol ends in -protocol
  ✅ [Check 9]: sc:closeout-protocol ends in -protocol
  ✅ [Check 9]: sc:coordinator-protocol ends in -protocol
  ✅ [Check 9]: sc:decide-protocol ends in -protocol
  ✅ [Check 9]: sc:git-protocol ends in -protocol
  ✅ [Check 9]: sc:graph-protocol ends in -protocol
  ✅ [Check 9]: sc:impact-protocol ends in -protocol
  ✅ [Check 9]: sc:implement-protocol ends in -protocol
  ✅ [Check 9]: sc:init-lite-protocol ends in -protocol
  ✅ [Check 9]: sc:issue-protocol ends in -protocol
  ✅ [Check 9]: sc:iteration-clickup-protocol ends in -protocol
  ✅ [Check 9]: sc:iteration-plan-protocol ends in -protocol
  ✅ [Check 9]: sc:pm-protocol ends in -protocol
  ✅ [Check 9]: sc:post-release-protocol ends in -protocol
  ✅ [Check 9]: sc:pr-submit-protocol ends in -protocol
  ✅ [Check 9]: sc:reflect-protocol ends in -protocol
  ✅ [Check 9]: sc:release-pipeline-protocol ends in -protocol
  ✅ [Check 9]: sc:release-prep-protocol ends in -protocol
  ✅ [Check 9]: sc:release-protocol ends in -protocol
  ✅ [Check 9]: sc:release-split-protocol ends in -protocol
  ✅ [Check 9]: sc:release-testing-protocol ends in -protocol
  ✅ [Check 9]: sc:spec-panel-stoprule-protocol ends in -protocol
  ✅ [Check 9]: sc:swarm-wizard-protocol ends in -protocol
  ✅ [Check 9]: sc:sweep-protocol ends in -protocol
  ✅ [Check 9]: sc:task-protocol ends in -protocol
  ✅ [Check 9]: sc:troubleshoot-protocol ends in -protocol
  ✅ [Check 9]: sc:validate-tests-protocol ends in -protocol
  ✅ [Check 9]: sc:workflow-protocol ends in -protocol

=== Check 10: Workspace Suffix Blocklist ===
  ✅ [Check 10]: no *-workspace directories under .claude/skills/

=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
  ✅ [Check 11]: no contract-constant duplications

=== Checks 5/7: NEEDS DESIGN (skipped) ===
  ℹ️  Check 5 (inline protocol detection) — pending design
  ℹ️  Check 7 (activation references correct skill) — pending design

=== Summary ===
  Errors:   0
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))
Running linter...
scripts/ruff.sh check .
All checks passed!

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan02WriteGuard-20261225-070922/artifacts/t4-status.log ---
 M docs/eval/scratch-roots.md
 M src/superclaude/cli/eval/artifact_layout.py
 M src/superclaude/cli/eval/config.py
 M tests/cli/eval/test_artifact_layout.py
 M tests/cli/eval/test_hard_guard_real_home.py
 M tests/cli/eval/test_scratch_root_allowlist.py
 M tests/cli/eval/test_symlink_attacks.py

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
