130d1e29fed85c329dd24d1acdd88a7c9ec763c7
Review one task for spec compliance.

Task brief: ## Task 7: Add the launch row to the worker brief template

In `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` add a section `[launch]` after `[debug]` (line 29-30) holding two lines: `Launch prompt: read .dev/issues/{N}/launch-prompt.md in this worktree and follow it. It replaces the Command: lines of this brief.` and `Report: when its result step is done, send worker_done with --report-path .dev/issues/{N}/result.md.` Leave `[head]` (lines 8-17) and `[marker]` (lines 18-19) untouched: `test_fixed_lines_equal_the_contract_template_word_for_word` (`tests/issue_pipeline/test_brief.py:252`) pins the head lines to section 5 of `src/superclaude/core/WORKER-CONTRACT.md`. Rewrite the header comment (lines 1-7: "a coordinator's worker at level none", "No row runs /sc:implement, a commit or a push") to say that the `launch` row runs the chain of the rendered launch prompt, which can include `/sc:implement` and, at level `full-submit`, a commit and a push. `build` in `brief.py` does not read the new section until Task 8.

Acceptance criteria:
- The template holds a `[launch]` section after `[debug]` with exactly the two launch lines, and the `[head]` and `[marker]` sections are byte-identical to before.
- Level `none` briefs are unchanged: `uv run pytest tests/issue_pipeline/test_brief.py -v` passes without any edit to that file, `test_golden_brief_per_allowed_status` (line 64) and `test_fixed_lines_equal_the_contract_template_word_for_word` (line 252) included.
- The two launch lines name only the issue number placeholder `{N}` and add no issue text (the closed-input rule in the `brief.py` docstring holds).

AC ids: T7.AC1, T7.AC2, T7.AC3 (in the order of the Acceptance criteria bullets)
Global constraints: ## Constraints

- Owner decisions already applied (source Section 1): no initial agent exists; the claim terminal is closed only by a recorded identity after it is proven stopped, otherwise `cleanup-blocked` is recorded and escalated; `full --submit` moves to the coordinator but stays refused until amendment A5 is approved; the coordinator starts the work agent with `adopt-create`, `pending`, `brief.build` and `worker-start`.
- Out of scope: level `none` behaviour (its brief output stays byte-identical), the watcher under `src/superclaude/cli/issue_watch/` (its prompt and argv are already pinned by `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py`), the adoption-row contract of `src/superclaude/cli/issue_pipeline/approval_record.py`, and removal of the `launch` subcommand of `orca_worktree.py`.
- Edit only under `src/superclaude/`, `tests/` and `docs/designs/`, plus the two living documents that Task 14 names (`docs/user-guide/commands.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`) and (M-F2) the plugin guard mirror `plugins/superclaude/hooks/scripts/launch-level-guard.sh`. Run `make sync-dev` before running tests that read the installed copies. Never add `.claude/` paths to a commit.
- Installed primitives (`refs/`, `SKILL.md`, `commands/`, `WORKER-CONTRACT.md`) never tell an agent to read a `src/superclaude/...` path; they use `~/.claude/...` installed paths or the `superclaude` CLI.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` is a standalone script run with `uv run --no-project python`; package code under `src/superclaude/cli/` cannot import it. The handoff module therefore carries its own copy of the hard-link exclusive create pattern of `publish_no_replace` (`orca_worktree.py:1166-1201`). This corrects Section 3.2.5 of the source, which names `publish_no_replace` for reuse.
- Handoff folder locking reuses `approval_record.init_dir` (creates the folder 0700 and its `lock` file 0600) and `approval_record._Guard` (flock, `lock-held` refusal); new CLI verbs follow the existing style: a positional directory, one JSON result on stdout, `refused:<reason>` with exit 1 for a closed refusal, `lock-held, retry` with exit 75.
- A Run id, a Dispatch id or an approval event is never taken from a file the claim writes: the coordinator reads them from Orca (`worker-list`) and from the watcher store (read-only).
- Still unverified and not assumed by any task: whether the launch-level guard accepts a coordinator-started agent at stage `implement` or level `full-submit`, where a session obtains its own terminal handle, whether a claim can read the watcher's `dispatch.json`, and which worktree holds the claim session that step H4 counts (source Section 3.1 puts the claim in the Coordinator worktree, while step H4 counts agents in the issue worktree). Task 14 records all four as open in the claim documentation.
- Deliberate deviations from the source, each repeated in the task that carries it: Task 2 checks an identical `handoff_id` (`already`) before rule L (`blocked`); Task 3 allows the closed keys to be written without a state change, applies `sets` together with the transition, allows `handed-off` to `settled` for an `outcome` of `failed` or `blocked` (a person's decision; the source table has no such row), and refuses `start-reserved` for an `outcome` other than `ready`; Task 4 has `mark(start-reserved)` create the start intent itself, so the coordinator never creates it (source step H7 says it does, and no verb creates an intent alone); Task 1 lets the three worktree fields be null for a `failed` or `blocked` record.
- Coordinator-side checks: steps H2 to H10 are contract text. The plan verifies them by the text test of Task 18 and by the record-side tests of Tasks 2 to 6. The live scenarios of source Section 4 (AC-12, AC-1, AC-7, INV-001, INV-009, INV-010, INV-016, INV-018) need a running Orca and cannot be unit tested without a new decision API that the source does not specify, so Task 12 lists them as observations of the ship gate (OB-H1), where the source also puts them. No task invents such an API.
- Per-task checks: a task that edits an installed primitive, a script or a document ends with `make sync-dev` and `make verify-sync` passing, and a task that edits Python code also keeps `make lint` clean. The plan has no verification-only task; the whole-plan run of the source gates (`uv run pytest`, `make lint`, `make verify-sync`) is named in the acceptance criteria of the last task and is otherwise the executor's.
Start sha: 130d1e29fed85c329dd24d1acdd88a7c9ec763c7
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
index 2fca0630d..6425ca9b3 100644
--- a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
+++ b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
@@ -1,10 +1,12 @@
-# Worker brief template for a coordinator's worker at level none (issue pipeline, plan Tasks 7 and 11).
-# One row per allowed Status (research, spec, plan, debug); the spec row has two routes, chosen from
-# the `spec-route:` line of issue-summary.md. Slots: {N} (a validated issue number) and {STAGE} (one
-# of the four closed stage words) only. The five fixed lines below are copied from section 5 of
-# src/superclaude/core/WORKER-CONTRACT.md; a test keeps the two copies equal. The Worktree line
-# differs on purpose: the coordinator fills the path of the worktree the claim script made. No row
-# runs /sc:implement, /task, a commit or a push. The debug row has no --fix.
+# Worker brief template for a coordinator's worker (issue pipeline, plan Tasks 7 and 11).
+# One row per allowed Status (research, spec, plan, debug) at level none; the spec row has two routes,
+# chosen from the `spec-route:` line of issue-summary.md. Slots: {N} (a validated issue number) and
+# {STAGE} (one of the four closed stage words) only. The five fixed lines below are copied from
+# section 5 of src/superclaude/core/WORKER-CONTRACT.md; a test keeps the two copies equal. The
+# Worktree line differs on purpose: the coordinator fills the path of the worktree the claim script
+# made. The four level none rows run no /sc:implement, /task, a commit or a push, and the debug row
+# has no --fix. The launch row (governed levels) runs the chain of the rendered launch prompt, which
+# can include /sc:implement and, at level full-submit, a commit and a push.
 [head]
 Guard: before running anything, check every Command: line below under the brief guard in ~/.claude/WORKER-CONTRACT.md; on a refusal run nothing and send worker_done --outcome failed with a body starting "guard refused:".
 Chain: run every Command: line in one turn without stopping between them (WC-14); write a handoff file after each (WC-15); send ack lines for coordinator answers (WC-12).
@@ -28,3 +30,6 @@ Command: /sc:design .dev/issues/{N}/worker-spec/merged-requirements.md --type ar
 Command: /sc:workflow .dev/issues/{N}/issue-summary.md --depth standard --handoff none --unattended --report-dir .dev/issues/{N}/worker-plan
 [debug]
 Command: /sc:troubleshoot "issue {N} @.dev/issues/{N}/issue-summary.md" --unattended --report-dir .dev/issues/{N}/worker-debug
+[launch]
+Launch prompt: read .dev/issues/{N}/launch-prompt.md in this worktree and follow it. It replaces the Command: lines of this brief.
+Report: when its result step is done, send worker_done with --report-path .dev/issues/{N}/result.md.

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
