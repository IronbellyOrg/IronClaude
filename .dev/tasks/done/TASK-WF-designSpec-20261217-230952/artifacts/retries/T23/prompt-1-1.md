73048f2b6c6c59f9875053a8f274b25ff6cf9b32
Review one task for spec compliance.

Task brief: ## Task 23: Build the bounded changed-file scan only if the review requires it

Depends on: Task 4, Task 19

Read the verdict line of `.dev/issues/1298/coverage/summary.md`. If it says "FR-040 not required", write `./artifacts/fr040-decision.md` with that verdict and the reason, change nothing else, and finish. If it says "FR-040 required", extend `src/superclaude/cli/sweep/probes.py` (the worktree state is read at `probes.py:1139-1180`, `WorktreeState.changed_paths`) with a scan that reads only uncommitted Markdown paths in each scanned worktree under `.dev/` but not under `.dev/tasks/done/` or `.dev/tasks/archive/`, at most 262,144 bytes per file and 40 files per worktree, follows no symlink, refuses any path outside the worktree, and reads each admitted file whole. A worktree whose status could not be read, or whose candidate files exceed the caps, is not scanned for file asks and the sweep adds `worktree:<path>` to `ask_coverage.excluded_rows` (`report.py:953`). Scan-only rows carry `row_id = worktree:<path>` and a string `project_key`; a row without both is rejected. Their id is `file1:<first 16 hex of sha256(worktree path, a NUL byte, relative path)>#<n>` and never the `ask1:<session>:` form (`store._excluded` at `store.py:96-101` reads that segment as a session). Add the tests of design section 3.2 and decision 4, including that a worktree with an unreadable status holding a pending scan-only row closes it as `coverage_excluded`, never `reply_observed`.

Acceptance criteria:
- When the verdict is "not required", `./artifacts/fr040-decision.md` exists and `src/superclaude/cli/sweep/probes.py` is unchanged.
- When the verdict is "required", the new tests pass, `tests/sweep/test_probes_allowlist.py` passes, and a chat ask in another session still closes normally.

AC ids (source order):
T23.AC1: When the verdict is "not required", `./artifacts/fr040-decision.md` exists and `src/superclaude/cli/sweep/probes.py` is unchanged.
T23.AC2: When the verdict is "required", the new tests pass, `tests/sweep/test_probes_allowlist.py` passes, and a chat ask in another session still closes normally.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: 73048f2b6c6c59f9875053a8f274b25ff6cf9b32
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/fr040-decision.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/fr040-decision.md
new file mode 100644
index 000000000..4dcfb4a5e
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/fr040-decision.md
@@ -0,0 +1,9 @@
+# FR-040 decision (Task 23)
+
+Verdict line of `.dev/issues/1298/coverage/summary.md` (section 8, line 179): **FR-040 not required**.
+
+Reason (from the same section, lines 177-181): every observed file-borne ask form, announced-file-ask (3 asks) and unannounced-write (6 asks), was a `Write` record of a Markdown path in a session log, and the number of forms captured by neither an announcement nor a `Write`/`Edit` record is none. The sweep's `Write`/`Edit` route (Task 18) therefore sees every observed form, and the bounded scan of uncommitted changed files would add no observed form.
+
+Limit of that verdict, quoted from the summary: the extractor only listed `Write`/`Edit` of Markdown paths, `AskUserQuestion`, marker lines, Orca asks and decision-keyword messages, so a file ask written by a Bash heredoc or by a non-Markdown path would not have reached the readers. That form is unobserved, not shown absent.
+
+Effect: no change is made. `src/superclaude/cli/sweep/probes.py` is not edited by this task, and no scan-only row, `worktree:<path>` exclusion or `file1:` id is added.


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the verdict line of `.dev/issues/1298/coverage/summary.md` (line 179) reads "FR-040 not required", so the task writes `./artifacts/fr040-decision.md` (the package file `.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/fr040-decision.md`) and changes nothing else; `src/superclaude/cli/sweep/probes.py` is listed in the diff paths and its diff is empty. No symbol changed, so no dependent is affected. The summary file is a private working file under `.dev/issues/1298/coverage/` and is not staged; the decision file quotes its verdict line and the limit sentence of section 8 and names counts only.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
