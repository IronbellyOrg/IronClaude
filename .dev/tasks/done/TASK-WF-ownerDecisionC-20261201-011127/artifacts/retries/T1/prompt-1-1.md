cbbf0bd3951a6a87db368a103c318531e1848ac6
Review one task for spec compliance.

Task brief: ## Task 1: Add the worker settings writer to the worktree script

Start condition: from the worktree root run `git fetch origin`, then `git log origin/integration..origin/ironbelly/issue-949 --oneline -- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`. If it prints nothing, continue. If it prints commits, read their hunks against the lines this task adds (one new function after `write_record`, plus the call, the code entry and the docstring lines of Task 2): continue only when none of those hunks touch those lines, otherwise rebase on `origin/integration` after 949 merges and say so to the coordinator. If the branch `origin/ironbelly/issue-949` does not exist, say so to the coordinator and continue only on the coordinator's word. Also run `git diff HEAD origin/integration -- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`; when issue 949's pull request has merged and that diff is not empty, rebase on `origin/integration` before editing.

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, directly after `write_record` (defined at line 518 at HEAD aa48fb18e), add two module constants and one function. Reuse `atomic_write_text` (line 183), `first_symlink` (line 435) and `run` (line 132) as they are; add no new import beyond what the file already has.

- Constants: `SETTINGS_REL = (".claude", "settings.local.json")` and `SUGGESTION_ENV = "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"`.
- Function `prepare_worker_settings(wt: str) -> tuple[str, str]` returns `("written" | "unchanged" | "refused", reason)` and never raises: the whole body, including the read, the parse, the path checks, the mkdir and the write, sits inside one handler for `OSError`, `ValueError` (which covers `UnicodeDecodeError` and `JSONDecodeError`) and `RecursionError`, which returns `"refused"` with the error text.
- Refuse, writing nothing and returning the reason, when any of these holds: a component of the path below `wt` is a symlink (use `first_symlink(Path(wt), target)`); `git -C <wt> ls-files -- .claude/settings.local.json` fails or lists the path (the file is tracked or git cannot say); `wt` is the main checkout, shown when `git -C <wt> rev-parse --absolute-git-dir` and `git -C <wt> rev-parse --git-common-dir` (the second resolved against `wt` when it is relative) name the same folder, because a hand-edited `worktree.json` could otherwise aim the writer at the owner's own checkout; `.claude` exists and is not a directory; the existing file cannot be read or decoded or is not valid JSON; the parsed value is not an object; or the `env` entry exists and is not an object.
- Merge: start from the parsed object (or an empty one when the file is absent), set `promptSuggestionEnabled` to `false`, and set `env["CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"]` to the string `"false"`, creating `env` when missing. Every other key and every other `env` entry keeps its value and its position. These two keys are overwritten even when a person had set them differently, because the file is worker-only.
- Return `"unchanged"` without writing when the parsed file already holds both values exactly: compare with `is False` for the setting and `== "false"` for the environment entry, so a stored `0` or `0.0` does not count as `false`.
- Otherwise create `.claude` when missing (`mkdir(parents=True, exist_ok=True)`), record the mode of an existing file (`stat.S_IMODE`), write `json.dumps(data, indent=2) + "\n"` with `atomic_write_text`, which gets one optional keyword argument `mode` (default 0o644, so every existing caller behaves as before) that sets the temp file's mode before `os.replace`; pass the existing file's recorded mode when the file existed, so a narrower file is never published at 0644. Return `"written"`. A failure of the mkdir or the write returns `"refused"` with the error text (the helper removes its temp file on failure).

Acceptance criteria:
- For an absent file the function writes exactly this text and returns `written`:

```json
{
  "promptSuggestionEnabled": false,
  "env": {
    "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION": "false"
  }
}
```

- For a file such as `{"permissions": {"allow": ["Bash(ls)"]}, "env": {"FOO": "1"}}` the written result still holds `permissions` and `FOO` unchanged and adds the two keys; for an invalid, non-UTF-8 or non-object file the bytes on disk are unchanged and the function returns `refused` with a reason that names the file; an existing file with mode 0600 still has mode 0600 after the write; a stored `promptSuggestionEnabled` of `0` is rewritten to `false`.
- `atomic_write_text` (callers `cmd_prompt` line 805, `record_launch` line 1662, `write_record` line 518, `write_launch_result` line 244) is unchanged except for the one optional `mode` argument, and `read_settings` (caller `enforcement_preflight` line 998) is unchanged, so those callers behave as before; a file written by the new function parses with `read_settings` and carries no `disableAllHooks`, so `enforcement_preflight` (lines 1045-1055) adds no failure for it.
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
Start sha: cbbf0bd3951a6a87db368a103c318531e1848ac6
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 492571cfa..7e0c012a7 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -180,13 +180,14 @@ def parse_json(text: str) -> object | None:
         return None
 
 
-def atomic_write_text(path: Path, text: str) -> None:
+def atomic_write_text(path: Path, text: str, mode: int = 0o644) -> None:
     """Write ``text`` to ``path`` through a random, exclusive temp file and a rename.
 
     A fixed temp name next to the target could be a planted symlink that a plain
     ``write_text`` would follow. ``mkstemp`` creates a fresh name with O_EXCL, and
     ``os.replace`` swaps the directory entry, so a symlink or hard link at the
-    final name is replaced, never written through.
+    final name is replaced, never written through. ``mode`` is set on the temp
+    file before the rename, so the new file is never visible at a wider mode.
     """
     fd, tmp_name = tempfile.mkstemp(
         dir=path.parent, prefix=path.name + ".", suffix=".tmp"
@@ -194,7 +195,7 @@ def atomic_write_text(path: Path, text: str) -> None:
     try:
         with os.fdopen(fd, "w", encoding="utf-8") as handle:
             handle.write(text)
-        os.chmod(tmp_name, 0o644)
+        os.chmod(tmp_name, mode)
         os.replace(tmp_name, path)
     except BaseException:
         Path(tmp_name).unlink(missing_ok=True)
@@ -535,6 +536,70 @@ def write_record(source: Path, path: str, status: str) -> None:
     atomic_write_text(source / RECORD_NAME, json.dumps(record, indent=2) + "\n")
 
 
+SETTINGS_REL = (".claude", "settings.local.json")
+SUGGESTION_ENV = "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"
+
+
+def prepare_worker_settings(wt: str) -> tuple[str, str]:
+    """Switch Claude Code prompt suggestions off in the worker worktree ``wt``.
+
+    Merges ``promptSuggestionEnabled: false`` and ``env.CLAUDE_CODE_ENABLE_PROMPT_
+    SUGGESTION: "false"`` into ``<wt>/.claude/settings.local.json`` and returns
+    ``("written" | "unchanged" | "refused", reason)``. It never raises. It refuses,
+    and writes nothing, for a symlinked path component, a tracked file (or git
+    cannot say), the main checkout, a non-directory ``.claude``, a file that cannot
+    be read, decoded or parsed as a JSON object, and an ``env`` that is not an object.
+    """
+    target = Path(wt).joinpath(*SETTINGS_REL)
+    try:
+        bad = first_symlink(Path(wt), target)
+        if bad is not None:
+            return "refused", f"{bad} is a symlink, nothing was written through it"
+        listed = run(
+            ["git", "-C", wt, "ls-files", "--", "/".join(SETTINGS_REL)],
+        )
+        if not listed.ok or listed.out.strip():
+            return "refused", f"{target} is tracked in the worktree or git could not say"
+        dirs = run(
+            [
+                "git",
+                "-C",
+                wt,
+                "rev-parse",
+                "--path-format=absolute",
+                "--absolute-git-dir",
+                "--git-common-dir",
+            ]
+        ).out.split()
+        if len(dirs) == 2 and real(dirs[0]) == real(dirs[1]):
+            return "refused", f"{wt} is the main checkout, not a worker worktree"
+        if target.parent.exists() and not target.parent.is_dir():
+            return "refused", f"{target.parent} exists and is not a directory"
+        existed = target.exists()
+        data: object = {}
+        mode = 0o644
+        if existed:
+            data = json.loads(target.read_text(encoding="utf-8"))
+            mode = stat.S_IMODE(target.stat().st_mode)
+        if not isinstance(data, dict):
+            return "refused", f"{target} is not a JSON object (fix that file)"
+        env = data.get("env", {})
+        if not isinstance(env, dict):
+            return "refused", f"{target} has an env entry that is not an object"
+        if data.get("promptSuggestionEnabled") is False and (
+            env.get(SUGGESTION_ENV) == "false"
+        ):
+            return "unchanged", ""
+        data["promptSuggestionEnabled"] = False
+        env[SUGGESTION_ENV] = "false"
+        data["env"] = env
+        target.parent.mkdir(parents=True, exist_ok=True)
+        atomic_write_text(target, json.dumps(data, indent=2) + "\n", mode=mode)
+        return "written", ""
+    except (OSError, ValueError, RecursionError) as exc:
+        return "refused", f"{target}: {exc}"
+
+
 def finish(
     out: Outcome,
     row: dict | None,


Codegraph context
index_state: fresh
checked_at: 2026-12-01T01:28:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-942
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-942
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (codegraph_callers, depth 1): atomic_write_text is called by cmd_prompt (orca_worktree.py:~807), record_launch (~1664), write_record (~520) and write_launch_result (~246), each with two positional arguments; the new third parameter has a default, so they are unchanged. read_settings and enforcement_preflight are not edited.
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
