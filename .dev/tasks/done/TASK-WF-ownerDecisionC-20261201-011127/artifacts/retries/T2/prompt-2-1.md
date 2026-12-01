fd84770efab1f511d590b816f14a254584e5ad0c
Review one task for spec compliance.

Task brief: ## Task 2: Call the writer from finish() and register its warning code

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, inside `finish()` (line 538), call the writer at function level, directly above the `try: write_record(...)` block and outside the `if real(str(source)) != real(str(dest)):` block that holds the copy (that block starts at line 564 and also holds the "not copied as is" note), so a claim run inside the issue worktree itself, where source equals destination, still gets the file. The call comes after the `if errors:` return, so a failed copy never reaches it. When the writer returns `refused`, call `out.note("W-WORKER-SETTINGS-FAILED", reason)`; never call `out.fail` and never change `out.status`. Add `"W-WORKER-SETTINGS-FAILED"` to `WARNING_ORDER` (line 230) directly after `"W-WORKTREE-COPY-FAILED"` and before `"W-ORIGIN-BASE-STALE"`; `Outcome.as_dict` (line 276) uses `WARNING_ORDER.index`, so an unlisted code would raise `ValueError`. In the module docstring paragraph that describes the `worktree` step (lines 23-40 at HEAD), add `git -C <wt> ls-files -- .claude/settings.local.json` and `git -C <wt> rev-parse` to the sentence that lists the only commands the step runs (lines 28-32), and add one sentence after "a reused worktree gets no `terminal` call." saying the step also writes the worker-only settings file and that a refusal is the non-fatal warning `W-WORKER-SETTINGS-FAILED`. The docstring has no code list, so nothing else there changes.

The executor runs no checksum command and does not work around the launch-level guard: the coordinator, which is not guard-bound, takes the before reading of the two owner files before `/sc:implement` is sent and records it in `./artifacts/t2-external-checksums.md` with a `date -u` timestamp; the coordinator takes the after reading after the worker reports done and records it in the same file, outside the plan's checks (N1). Do not run `superclaude install` at any point of this plan; `make sync-dev` writes only inside the repository `.claude/` folder, not `~/.claude`.

Acceptance criteria:
- `finish()` has two callers, `cmd_worktree` (calls at lines 676 and 737) and its inner `reuse_record` (call at line 652), so the file is prepared for a created worktree, a reused worktree and a worktree reused from the record when `orca worktree list` fails.
- When the copy step fails with errors (`W-WORKTREE-COPY-FAILED`, status `failed`), no settings file is written, because `finish()` returns before the call; a failed `write_record` after a successful settings write is a different path and keeps its own behaviour.
- The JSON keys printed by the `worktree` step are unchanged (`status`, `path`, `branch`, `match_key`, `warning`, `detail`, `tracked_files`, `tracked_known`); on the happy path `warning` stays `null`, so `test_fo18_exact_commands_and_no_forbidden_flag` in `tests/skills/test_issue_orca_worktree.py` still passes unedited, and the list of Orca calls it asserts is unchanged (the writer calls only `git`, never `orca`).
- `cmd_launch` (line 1739), `enforcement_preflight` (line 998) and `read_settings` (line 957) have no diff in this task, `git diff --name-only` for the whole change lists neither `~/.claude/settings.json` nor `src/superclaude/skills/ccsession-tag/ccsession-orca`, and the before reading file `./artifacts/t2-external-checksums.md` exists; the executor checks only these two points, and the after reading and its comparison are the coordinator's, outside the plan's checks (N1).
Global constraints: 
- Plan only until a person approves it: `/sc:implement` runs only after the coordinator relays the owner's approval of this plan's hash; nothing here is committed, pushed or posted, and no pull request is opened by the plan.
- Edit only the files a task names. Never edit `~/.claude/settings.json`, the installed `~/.claude/WORKER-CONTRACT.md` (the contract source is `src/superclaude/core/WORKER-CONTRACT.md`; `superclaude install` carries it to `~/.claude`) or `src/superclaude/skills/ccsession-tag/ccsession-orca`. Task 2 proves this with a checksum taken before and after the change.
- The file written into a worktree is `.claude/settings.local.json`. `.gitignore` line 127 (`.claude/*`, with `!.claude/settings.json` on line 128) ignores it; the planner confirmed that rule with `git check-ignore` when the plan was written, and the executor does not re-run it (Task 6 pins it inside pytest). It must never be staged. The only `.claude/` path that may ever be staged is `.claude/settings.json`; `make sync-dev` output under `.claude/` stays unstaged, and `make verify-sync` must pass before the end.
- Decision for the approver (consumer unknown): the "stays untracked" guarantee rests on this repository's `.gitignore` rule above, and the worktree step is written for the origin repository of a claim, which is this repository. In another repository without that rule the file would be untracked but not ignored; this plan does not add an ignore check to the writer, because every existing happy-path test builds a fixture repository without that rule and would then print a warning. Task 6 pins the rule in this repository instead.
- Keep the contract rule "send nothing when unsure" for person sessions and for any worker that still shows text in its input box: no line of `src/superclaude/core/WORKER-CONTRACT.md` is removed or reworded by this plan, and the lines holding the input veto and the idle, empty prompt gates stay byte-identical.
- Overlap with issue 949 (open, plan approved; per the source it also edits `orca_worktree.py` in its Tasks 10 to 12, the `enforce` subcommand and Wave 8): the order is that this change goes after 949's pull request or lands in separate code that touches none of 949's lines. Here the new code is one new function placed next to `write_record`, one added call inside `finish()`, one new entry in `WARNING_ORDER`, and appended tests and docs; `cmd_launch`, `enforcement_preflight`, `read_settings` and `install_l2` are not touched. When the first version of this plan was written, `git log origin/integration..ironbelly/issue-949` was empty and 949's plan was not readable from this worktree, so the line ranges 949 will edit are UNVERIFIED; Task 1's start condition therefore asks for evidence from 949's branch before any edit. Whoever lands second rebases on `origin/integration` and re-runs the test files named in Tasks 5 and 6.
- Workers already running when this change ships (issues 468, 942, 949 and 950) keep Claude Code's prompt suggestions until they are restarted: the file is read when a session starts, and the writer does not touch a running session. A worker started in a worktree that the worktree step did not prepare is not covered either.
- Facts from the official documentation (read by the coordinator on 2026-11-30, quoted in `./source.md`): `promptSuggestionEnabled` is a settings key allowed in user, project, local and managed files; `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `false` takes precedence over it, with off values `0`, `false`, `no`, `off` in any casing. NOT verified: whether one switch removes both the startup example and the next-prompt suggestion, the setting's default and complete allowed values, and whether a value in the settings `env` block is read before the suggestion feature starts. The plan writes the boolean `false` for the setting and the string `"false"` for the environment entry (settings `env` values are strings; this type choice is UNVERIFIED), and no document written by this plan states the result as established: the contract bullet says the file is intended to switch suggestions off, until the live check in Task 7 has been run.
- Decisions recorded by the planner, for the approver to accept or change: a failed or refused settings write is a warning (`W-WORKER-SETTINGS-FAILED`) and never changes the worktree `status`, matching the rule that every worktree-step failure is a warning (`src/superclaude/skills/sc-issue-protocol/SKILL.md`, Wave 7); the contract gets one bullet that states the coverage limit and does not require a coordinator to prepare other worktrees, because no step exists that prepares a worktree without an issue number and claim folder; an existing invalid or unsafe settings file is never rewritten.
- Not in scope: the technical reference and design documents that restate the worktree warning codes (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 547, 1411 and 1621, and `docs/designs/sc-issue-claim-pipeline-flag.md` line 287) are not pinned by tests and are a follow-up; a new subcommand that prepares worktrees made by other paths is not built; the definition of "empty prompt" proposed by the earlier troubleshoot report for issue 942 is a separate change.
- The live check in Task 7 needs a disposable Claude Code session and `orca terminal read`, which the launch-level guard forbids an executor session from running; Task 7 therefore writes the procedure and a person or an authorized coordinator runs it. Whether `orca agent launch` accepts a launch without `--prompt` is UNVERIFIED; Task 7 names the fallback.
Start sha: fd84770efab1f511d590b816f14a254584e5ad0c
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 3561791bc..d5463ea86 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -29,7 +29,9 @@ only these commands: ``git rev-parse --path-format=absolute --git-common-dir``,
 ``git fetch origin``, ``git rev-parse --verify origin/<B>``,
 ``orca worktree list``, ``orca worktree create`` (no link flag, no agent flag),
 ``git -C <wt> rev-parse --path-format=absolute --git-common-dir`` and
-``git -C <wt> ls-files .dev/issues/<N>``. Only Orca makes the worktree; this
+``git -C <wt> ls-files .dev/issues/<N>``, ``git -C <wt> ls-files --
+.claude/settings.local.json`` and ``git -C <wt> rev-parse`` (the worker settings
+check). Only Orca makes the worktree; this
 file never commits, pushes, stages or removes anything. The create has no agent
 because the claim must copy ``<D>`` into the worktree before its agent starts; a
 create without ``--agent`` makes Orca open one plain first terminal tab, so after
@@ -37,7 +39,9 @@ a successful copy of a newly created worktree it also runs ``orca terminal list
 --worktree path:<wt> --json`` and, only when that lists exactly one terminal with
 no agent, ``orca terminal close --terminal <handle> --tab --json``. Any reason it
 cannot close the tab is the non-fatal warning ``W-FIRST-TAB-LEFT``; it never
-changes ``status``, and a reused worktree gets no ``terminal`` call.
+changes ``status``, and a reused worktree gets no ``terminal`` call. The step also
+writes the worker-only ``.claude/settings.local.json`` (prompt suggestions off)
+into the worktree; a refusal is the non-fatal warning ``W-WORKER-SETTINGS-FAILED``.
 
 ``prompt --template <file> --level worktree|full [--submit] --number <N>
 --repo <owner/repo> [--source <D>] --out <file>`` renders ``launch-prompt.md`` from the four blocks of
@@ -235,6 +239,7 @@ WARNING_ORDER = [
     "W-WORKTREE-AMBIGUOUS",
     "W-WORKTREE-STALE",
     "W-WORKTREE-COPY-FAILED",
+    "W-WORKER-SETTINGS-FAILED",
     "W-ORIGIN-BASE-STALE",
     "W-FIRST-TAB-LEFT",  # cosmetic: an empty tab to close by hand, so it ranks last
 ]
@@ -636,6 +641,9 @@ def finish(
             return
         if named:
             out.note("W-WORKTREE-COPY-FAILED", "not copied as is: " + "; ".join(named))
+    settings_state, settings_why = prepare_worker_settings(wt)
+    if settings_state == "refused":
+        out.note("W-WORKER-SETTINGS-FAILED", settings_why)
     try:
         write_record(source, str(Path(wt).resolve()), status)
     except OSError as exc:


Codegraph context
index_state: fresh
checked_at: 2026-12-01T01:28:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-942
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-942
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (codegraph_callers, depth 1): finish() is called from cmd_worktree (two call sites) and its inner reuse_record; Outcome.as_dict uses WARNING_ORDER.index, which now lists the new code. cmd_launch, enforcement_preflight and read_settings are not edited. Fact about the before-reading file named in the AC: ./artifacts/t2-external-checksums.md is, by the plan, taken by the coordinator before /sc:implement is sent; at review time it is: not present on disk.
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
