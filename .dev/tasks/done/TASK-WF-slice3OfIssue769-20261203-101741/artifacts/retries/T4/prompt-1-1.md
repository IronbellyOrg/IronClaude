000862ba41cf5001cda9b289935e03365c0ebcc1
Review one task for spec compliance.

Task brief: 
## Task 4: Update the freshness hooks guide and run the gates

Depends on: Task 2, Task 3

In `docs/user-guide/freshness-hooks.md` change the table row of `~/.claude/hooks/freshness-subagent-start.sh` (line 20) and the sentence of step 5 (lines 84 to 86, "Subagents receive the same canonical text synchronously at SubagentStart") so they say that the hook injects the policy only when the subagent would not already get it through CLAUDE.md, and name the conditions in one short list (general-purpose or an installed agent without `omitClaudeMd: true`, not Explore or Plan, the import line present); every doubtful case still gets the copy. Then run `make sync-dev` once, `uv run pytest tests/core tests/skills tests/agents tests/hooks tests/audit tests/cli/reflect tests/unit/test_cli_install.py tests/cli/test_install_hooks.py -q`, `uv run ruff check` and `uv run ruff format --check` on the two touched test files, and `make verify-sync`, each logged under `./artifacts/` (the pytest run takes about 17 minutes; run `tests/audit` as its own logged command if needed). Fix only failures caused by the edited files.

Acceptance criteria:
- T4.AC1: The two doc passages name the skip rule and the fail-safe, and no other line of the guide changes (`git diff --stat` for the file shows only those hunks).
- T4.AC2: The logs under `./artifacts/` show every gate command passing: zero failed and zero errors in each pytest outcome line, ruff check and format check clean, `make verify-sync` reporting all components in sync.
- T4.AC3: `git status` shows only the five files named in the Constraints, this package and no path under `.claude/`.
Global constraints: 
- Edit only `src/superclaude/hooks/scripts/freshness-subagent-start.sh`, `tests/hooks/test_freshness_subagent_start_policy.py`, `src/superclaude/core/CLAUDE.md`, `tests/core/test_codegraph_guide.py` and `docs/user-guide/freshness-hooks.md`. Do not touch `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh` (an older counter-only variant), `hooks.json` (the 1-second timeout stays; raising it is an open owner decision), the routing level table or any `.claude/` path.
- The hook stays fail-open and synchronous: it always exits 0, never blocks on a lock for more than the existing 0.2 seconds, and keeps counting every start in `~/.claude/state/bg-agents/<session>.txt` whatever it prints.
- Run Python only through `uv run`; no live model run. Do not stage anything under `.claude/` (edit `src/`, then `make sync-dev`).
- Work on branch `ironbelly/issue-769-hk3`, based on origin/integration.
Start sha: 000862ba41cf5001cda9b289935e03365c0ebcc1
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T10:18:54Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: none (Q2b: the task edits two passages of a user guide and runs gates).

diff --git a/docs/user-guide/freshness-hooks.md b/docs/user-guide/freshness-hooks.md
index 54ee4d88c..e47e5b6c9 100644
--- a/docs/user-guide/freshness-hooks.md
+++ b/docs/user-guide/freshness-hooks.md
@@ -17,7 +17,7 @@ After `superclaude install --force`:
 | `~/.claude/hooks/freshness-user-prompt.sh` | Per-turn envelope: `turn=`, `Δ=`, `git=dirty=…`, `bg=`. Conditional rendering (NFR-8) — minimal envelope when nothing fires. |
 | `~/.claude/hooks/freshness-pre-edit.sh` | **The gate.** Blocks `Edit` / `Write` calls against files not Read in the last 30 minutes. Exits `2` with a factual stderr message; the assistant retries by Reading then re-attempting. |
 | `~/.claude/hooks/freshness-post-read.sh` | Async tracker. Appends every successful `Read` to `~/.claude/state/reads.jsonl`. |
-| `~/.claude/hooks/freshness-subagent-start.sh` | Synchronous SubagentStart hook: increments the background-agent counter and injects `BASH_INSPECTION_POLICY.md` before the agent's first action. Fails open if policy injection is unavailable. |
+| `~/.claude/hooks/freshness-subagent-start.sh` | Synchronous SubagentStart hook: increments the background-agent counter and injects `BASH_INSPECTION_POLICY.md` before the agent's first action, unless the subagent already gets it through `CLAUDE.md` (see step 5). Fails open if policy injection is unavailable. |
 | `~/.claude/hooks/freshness-subagent-stop.sh` | Async background-agent counter decrement feeding `bg=N` in the per-turn envelope. |
 | `~/.claude/BASH_INSPECTION_POLICY.md` | Global behavioral policy: five or more known, independent serial Bash inspections become one bounded `/tmp` batch call. Imported by `~/.claude/CLAUDE.md`; no hard Bash counter is installed. |
 | `~/.claude/hooks/freshness-file-changed.sh` | **NOT registered in v1.** Script is copied to disk but the design's `FileChanged` registration was removed after live probing revealed Claude Code's matcher only accepts literal filenames, not regex. See "Known limitations" below. |
@@ -81,7 +81,14 @@ decision; `decision` ∈ `allow`/`block`; `reason` ∈ `recent_read` / `no_prior
    as ground truth for the turn.
 
 5. Main sessions load the Bash inspection policy through global `CLAUDE.md`.
-   Subagents receive the same canonical text synchronously at SubagentStart.
+   Subagents receive the same canonical text synchronously at SubagentStart,
+   except when they already get it through `CLAUDE.md`, so no second copy is
+   sent. The hook skips its copy only when all of these hold: the subagent is
+   `general-purpose` or an installed agent whose frontmatter has no
+   `omitClaudeMd` line or `omitClaudeMd: false`; it is not `Explore` or `Plan`;
+   and `~/.claude/CLAUDE.md` has the line `@BASH_INSPECTION_POLICY.md`. Any
+   doubt (missing or odd `agent_type`, malformed input, no frontmatter) still
+   sends the full copy.
    The policy is advisory execution guidance, not a permission or security
    gate; adaptive diagnostics and mutations remain individual calls.
 

Task-owned evidence files (full contents on disk):
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-sync-dev.log
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-lint.log
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-verify-sync.log
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-pytest-audit.log
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-pytest-rest.log
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-sync-dev.log:8:sync-dev rc=0
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-lint.log:2:All checks passed!
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-lint.log:4:2 files already formatted
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-verify-sync.log:212:✅ All components in sync.
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-verify-sync.log:213:rc=0
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-pytest-audit.log:108:======================= 1097 passed, 2 warnings in 3.57s =======================
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-pytest-audit.log:109:rc=0
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-pytest-rest.log:339:===== 10429 passed, 10 skipped, 2 xfailed, 5 warnings in 978.72s (0:16:18) =====
.dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t4-pytest-rest.log:340:rc=0
git status --short outside .dev/tasks:
M  docs/user-guide/freshness-hooks.md
M  src/superclaude/core/CLAUDE.md
M  src/superclaude/hooks/scripts/freshness-subagent-start.sh
M  tests/core/test_codegraph_guide.py
M  tests/hooks/test_freshness_subagent_start_policy.py
staged paths under .claude/: 0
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
