fb7d7e9104b9a42d73271adb93c7a3523e0fd1a5
Review one task for spec compliance.

Task brief: ## Task 27: Freeze the threshold constants from the coverage numbers

Depends on: Task 4, Task 24

Read `.dev/issues/1298/coverage/summary.md`. In `src/superclaude/cli/sweep/ask_format.py` set `LIMITS` (`T1_words`, `T4_effect_words`, `T7_context_chars`) to the values the review supports, or keep 3, 3 and 600 if it supports them, in one change, and record in `./artifacts/limits-freeze.md` the old and new values, the heuristic precision figure (the heuristic may be proposed for blocking only at precision 0.8 or more; this work never blocks on it), the T8 flag share, and the hook cost target of 50 ms for the shell filter (an estimate, not measured here). Update the tests of Task 6 and Task 24 if a value changes.

Acceptance criteria:
- `./artifacts/limits-freeze.md` exists with the three constants, the figures from the summary and a one-line statement that no value was changed after the review without a recorded reason.
- `uv run pytest tests/cli/test_ask_format.py tests/hooks/test_ask_format_check.py -v` passes after the freeze.

AC ids (source order):
T27.AC1: `./artifacts/limits-freeze.md` exists with the three constants, the figures from the summary and a one-line statement that no value was changed after the review without a recorded reason.
T27.AC2: `uv run pytest tests/cli/test_ask_format.py tests/hooks/test_ask_format_check.py -v` passes after the freeze.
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
Start sha: fb7d7e9104b9a42d73271adb93c7a3523e0fd1a5
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/limits-freeze.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/limits-freeze.md
new file mode 100644
index 000000000..41918e114
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/limits-freeze.md
@@ -0,0 +1,24 @@
+# Threshold freeze (Task 27)
+
+Source of the figures: `.dev/issues/1298/coverage/summary.md` (the slice 0 review of 50 frozen session logs; a private working file, never staged). Only counts are quoted here.
+
+## The three constants
+
+`LIMITS` in `src/superclaude/cli/sweep/ask_format.py` (line 42):
+
+| Constant | Check | Old value | New value | Reason |
+|---|---|---|---|---|
+| `T1_words` | T1: the question has fewer than this many words | 3 | 3 | unchanged |
+| `T4_effect_words` | T4: an option effect has fewer than this many words | 3 | 3 | unchanged |
+| `T7_context_chars` | T7: the Context line is empty or longer than this many characters | 600 | 600 | unchanged |
+
+Reason for keeping all three: the review measured the sweep's reports of asks, the heuristic and the plain-words flag (T8); it did not measure how long a question, an option effect or a Context line is, because the 50 logs predate the ask block and hold no `Context` or option-effect fields to measure. The review therefore gives no evidence for a different value, and the three stay the estimates of the design (design section 4, decision 7). `ask_format.py` is not edited by this task, so the tests of Task 6 and Task 24 need no change.
+
+## Figures from the summary
+
+- Heuristic (the unmarked-ask heuristic of the hook): 16 hits among 2,915 final messages without a marker; 12 of the 16 are labelled asks, so precision is 12/16 = 0.75 (summary section 5). Recall is 12 of 129 unmarked asks = 0.09.
+- Promotion bar: the heuristic may be proposed for blocking only at precision 0.8 or more. The measured 0.75 does not meet it, and this work never blocks on the heuristic: it only writes a `heuristic` log line.
+- T8 flag share (internal code without a plain explanation): 87 of 233 real asks flagged = 0.37 (marker, selection and dispatch asks 47 of 95 = 0.49; unmarked-chat asks 31 of 129 = 0.24; file asks 9 of 9). The rule uses the pattern and the 60-character window of the design (summary section 6).
+- Hook cost target: 50 ms for the shell filter. This is an estimate of the design and was not measured here.
+
+No value was changed after the review without a recorded reason (none was changed).


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task writes one file, `.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/limits-freeze.md` (24 lines), and keeps `LIMITS` in `src/superclaude/cli/sweep/ask_format.py` (line 42, values 3, 3 and 600) unchanged, so no symbol changes and no dependent is affected; `src/superclaude/cli/sweep/ask_format.py` is listed in the diff paths and its diff since the start of this task is empty. The figures in the artifact come from `.dev/issues/1298/coverage/summary.md` sections 5 and 6 (precision 12 of 16 = 0.75, recall 12 of 129, T8 share 87 of 233 = 0.37); the summary is a private working file and the artifact quotes counts only. The reason for keeping the three values is that the summary holds no measurement of question, option-effect or Context lengths. `uv run pytest tests/cli/test_ask_format.py tests/hooks/test_ask_format_check.py -q` gives 127 passed.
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
