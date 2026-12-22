eddca6e5354766407b5e3b584e4a0261cdb49a78
Review one task for spec compliance.

Task brief: ## Task 8: Document the Coordinator rule in the README and finish the repository checks

Depends on: Task 7

Covers: REQ-925004

In `src/superclaude/skills/ccsession-tag/README.md`:
- Add one row to the launch table (lines 458-469): a launch in a folder named `Coordinator` with no name and no resume (a prompt does not matter), no question, name `COORD-<RepoName>` (below).
- Extend the sentence after the table (line 471, "The rows above describe a launch with no `CCSESSION_NAME`.") so it says the Coordinator row wins over the automatic-name rows (prompt, `--prefill` and the no-terminal row) and never over a name, a resume option, a chosen `--session-id`, print mode, autostart off or a tab reopen. This overrides `./source.md` line 235, which wrongly lists `--session-id` among the rows the Coordinator row wins over (MF4).
- Add a subsection `#### The Coordinator folder: COORD-<RepoName>` after the `CCSESSION_NAME` subsection (it ends at line 528). It states: the exact folder rule (the real folder, after symlinks; any folder named `Coordinator` counts, also one nested inside an ordinary worktree) (MF7); the name and that `<RepoName>` is the last part of the origin address; the precedence list; that the saved conversation resumes and a new one starts if it is gone; that a second live copy is refused with exit status 75 and a message holding the process id; how liveness is read (the current user's process list, whole words `--name <name>` or `--resume <saved id>`); the six limits (a tab Orca reopens skips the holder check (MF8), a `/rename` keeps the old name in the argument list, two launches in the same instant can both pass, a stray command text holding the same two words also matches, another process-id namespace is invisible, the process listing on macOS is unverified because `ps -U` may omit a process with no controlling terminal, and no `-x` is added until a macOS host checks it) (MF9); that `CCSESSION_NAME` and `--name` are the override and are not guarded; that a repo without a network origin keeps the old behavior; that two repos whose origin ends in the same name share one check; that a supervised worker started with a prompt and no `CCSESSION_NAME` inside the Coordinator folder also takes the coordinator's name (workers normally run in their own worktrees); that an unreadable process list warns and starts; and that the session is agent-named, so `ccsession --here --agents` or `orca terminal list` shows it while the ordinary list does not; and, as the Coder-side precondition, that the guard only helps if Coder's helper passes no `CCSESSION_NAME` or `--name` and does not retry in a loop on exit 75 (MF8).
- Add `test_readme_states_coordinator_rule` to `tests/unit/test_ccsession_tag.py`: the README contains `COORD-<RepoName>` and `already running`.

Design source: `./source.md` sections 7 and 9.

Acceptance criteria:
- The README note near the `CCSESSION_NAME` section documents the rule: a session started in the Coordinator folder is named `COORD-<RepoName>`, a relaunch resumes it, and a second live copy is refused; `test_readme_states_coordinator_rule` passes.
- The README states the Coder-side acceptance wording: a session started by Coder's helper shows as `COORD-<Repo>` in `orca terminal list` and in `ccsession --here --agents`, and a restart leaves no second conversation. This rewords the issue's `ccsession --here` check, because the session stays agent-named; the owner has not ruled on it (MF5).
- `make sync-dev`, `make verify-sync` and `make lint` succeed, `uv run pytest tests/unit/test_ccsession_tag.py -v` passes in full, and `git status --short` shows no staged path under `.claude/`.

AC ids (source order):
T8.AC1: The README note near the `CCSESSION_NAME` section documents the rule: a session started in the Coordinator folder is named `COORD-<RepoName>`, a relaunch resumes it, and a second live copy is refused; `test_readme_states_coordinator_rule` passes.
T8.AC2: The README states the Coder-side acceptance wording: a session started by Coder's helper shows as `COORD-<Repo>` in `orca terminal list` and in `ccsession --here --agents`, and a restart leaves no second conversation. This rewords the issue's `ccsession --here` check, because the session stays agent-named; the owner has not ruled on it (MF5).
T8.AC3: `make sync-dev`, `make verify-sync` and `make lint` succeed, `uv run pytest tests/unit/test_ccsession_tag.py -v` passes in full, and `git status --short` shows no staged path under `.claude/`.
Global constraints: - Owner decision (2026-12-22, chat, quoted in `./source.md` section 1): "925 - yes resume, refuse 2nd copy". Resume the saved conversation; refuse a second live copy; never fall back to an automatic name when a holder is found.
- Edit only `src/superclaude/skills/ccsession-tag/ccsession`, `src/superclaude/skills/ccsession-tag/ccsession-orca`, `src/superclaude/skills/ccsession-tag/README.md` and `tests/unit/test_ccsession_tag.py`. `src/superclaude/` is the source of truth: run `make sync-dev` afterwards and never stage a `.claude/` path.
- No lock, no new state file, no change to ccsession's own resume code (`ccsession` lines 2502-2568), no guard inside `ccsession --name`, and no change to which sessions the ordinary list shows (the session stays agent-named, so `ccsession --here --agents` shows it). The issue words Coder's check as `ccsession --here`, which hides an agent-named session, so this plan checks `ccsession --here --agents` instead; showing Coordinator launches in the ordinary list is the owner's decision, not this plan's (MF5).
- The new wrapper block must never prompt or wait: Orca fails a supervised worker whose Claude is not ready within 60 seconds (`ccsession-orca` header, lines 38-40).
- Explicit names and resume choices keep their behavior: `CCSESSION_NAME`, Claude `--name` / `-n` / `--name=`, resume options, `--session-id`, print mode, `CCSESSION_AUTOSTART=0`, no-session launches and the plain-tab reopen all stay ahead of the new default.
- Run Python through `uv run`; never `python -m` or bare `pip`.
Start sha: eddca6e5354766407b5e3b584e4a0261cdb49a78
Diff against the start snapshot: diff --git a/src/superclaude/skills/ccsession-tag/README.md b/src/superclaude/skills/ccsession-tag/README.md
index bbf21ce7a..f3c522efa 100644
--- a/src/superclaude/skills/ccsession-tag/README.md
+++ b/src/superclaude/skills/ccsession-tag/README.md
@@ -463,6 +463,7 @@ What each launch does:
 | Claude's own `--name`, `-n` or `--name=` | No | Left for Claude as given; nothing is added |
 | `--resume`, `-r`, `--continue`, `-c`, `--fork-session`, `--from-pr` | No | None: the session names itself |
 | A tab Orca relaunches after a restart, with a recorded session | No | The tab's own session is reopened (below) |
+| A launch in a folder named `Coordinator`, with no name and no resume option (a prompt does not matter) | No | `COORD-<RepoName>` (see "The Coordinator folder" below) |
 | No terminal and no task or name (a worker start with nothing given) | No (nobody to ask) | An automatic name |
 | `-p` / `--print` (print mode) | No | None: the run is untagged |
 | `CCSESSION_AUTOSTART=0` | No | None: the launch is untagged |
@@ -476,6 +477,11 @@ launch that starts a new session. Do not combine it with a resume option (with
 `--resume` arguments) or with Claude's own `--name` (Claude would get two
 `--name` arguments).
 
+The Coordinator row wins over the automatic-name rows (a prompt, `--prefill`,
+and the no-terminal row). It never wins over a name (`CCSESSION_NAME`,
+`--name`), a resume option, a `--session-id` you chose, print mode,
+`CCSESSION_AUTOSTART=0`, or a tab Orca reopens.
+
 `--fork-session` and `--from-pr` are resume options like `--resume`, so they
 skip the question and get no name. `--session-id` starts a new session under an
 id you choose: it carries a task, so it skips the question and is auto-named.
@@ -527,6 +533,73 @@ argument, or `CCSESSION_NAME`). Without either, on a terminal the worker waits
 for the question until the time limit; with no terminal it is auto-named at
 once.
 
+#### The Coordinator folder: COORD-<RepoName>
+
+A session started in a folder named `Coordinator` is named
+`COORD-<RepoName>`, so that a restart reopens the same conversation and a
+second copy of it cannot start.
+
+- **The folder rule.** The real folder (after symlinks) is named exactly
+  `Coordinator`, with that capital letter. Any folder with that name counts,
+  also one nested inside an ordinary worktree.
+- **The name.** `<RepoName>` is the last part of the repo's `origin` address
+  (`https://github.com/acme/Shop.git` gives `COORD-Shop`). A repo with no
+  network `origin` (none, a `file://` address, or not a git repo) keeps the old
+  behavior: the launch is handled as if this rule did not exist. Two repos
+  whose `origin` ends in the same name share one name, so they share one check.
+- **What it never overrides.** A name (`CCSESSION_NAME`, `--name`), a resume
+  option, a `--session-id` you chose, print mode, a launch that starts no
+  session, `CCSESSION_AUTOSTART=0`, and a tab Orca reopens after a restart (that
+  tab reopens its own session). A prompt does not matter: it is passed to Claude
+  as usual, and no question is asked. So a supervised worker started with a
+  prompt and no `CCSESSION_NAME` inside the Coordinator folder also takes the
+  coordinator's name (workers normally run in their own worktrees).
+- **A relaunch resumes.** If a saved conversation has this name, it resumes
+  (with the `Resuming '<name>'` line). If its conversation is gone, a new one
+  starts under the name.
+- **A second live copy is refused.** If the name is already running,
+  `ccsession-orca` exits with status 75 and Claude is not started. The message
+  says `'COORD-<RepoName>' is already running` and holds the process id. Go to
+  that terminal, end that process if it is stale, or use another name.
+- **How "running" is read.** One look at the current user's process list, for a
+  command holding the whole words `--name <name>` (or `--name=<name>`), or
+  `--resume <saved id>` (or `--resume=<id>`, `-r <id>`) of the saved label of
+  that name. The checking process and its parent are skipped.
+  `ccsession --name-holder <name>` runs the same check by hand: it prints the
+  process id and exits 0, exits 1 when the name is free, and exits 2 when it
+  cannot tell. `ccsession --repo-name` prints the `<RepoName>`.
+- **An unreadable process list warns and starts.** When the list cannot be read
+  (no `ps`, `ps` fails, an empty list, or no row for the check's own process),
+  the launch prints `cannot check whether '<name>' is already running; starting
+  it anyway` and starts.
+- **The override.** `CCSESSION_NAME` and `--name` give a different name and are
+  not guarded. They are the way out when a second copy is wanted.
+- **Where it shows.** The session is agent-named (nobody typed the name), so
+  `ccsession --here --agents` and `orca terminal list` show it, while the
+  ordinary `ccsession --here` list does not.
+
+Limits of the holder check:
+
+1. A tab Orca reopens after a restart skips the check (it takes the reopen path
+   above).
+2. `/rename` inside the session does not change the argument list, so the
+   check still sees the old name.
+3. Two launches in the same instant can both pass.
+4. A command that merely holds the same two words (for example an editor open
+   on a file, or a shell line that quotes them) also matches.
+5. A process in another process-id namespace (a container, another login) is not
+   visible.
+6. The process listing on macOS is not verified: `ps -U` may leave out a process
+   that has no controlling terminal. No `-x` is added until a macOS host checks
+   it.
+
+For Coder: a session started by Coder's helper should show as `COORD-<Repo>` in
+`orca terminal list` and in `ccsession --here --agents`, and a restart leaves no
+second conversation. This rewords the issue's `ccsession --here` check, because
+the session stays agent-named; the owner has not ruled on that wording. The
+guard only helps if Coder's helper passes no `CCSESSION_NAME` or `--name` and
+does not retry in a loop on exit status 75.
+
 #### Known exception
 
 Claude Agent Teams starts its teammates from inside Claude Code, without

diff --git a/tests/unit/test_ccsession_tag.py b/tests/unit/test_ccsession_tag.py
index 2918f9e99..6d380c176 100644
--- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -7889,3 +7889,10 @@ def test_name_holder_and_repo_name_direct(tmp_path: Path, case: str) -> None:
     else:
         # cannot tell: a ps that fails, prints nothing or has no row for the helper, or an empty name
         assert (result.returncode, result.stdout) == (2, "")
+
+
+def test_readme_states_coordinator_rule() -> None:
+    """The README documents the Coordinator folder rule and the refusal."""
+    readme = (SKILL_DIR / "README.md").read_text()
+    assert "COORD-<RepoName>" in readme
+    assert "already running" in readme

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T03:48:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-925
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-925
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: unchanged from the first review; the README is documentation only and the new test is called by nothing. This second review changes no product file. It adds two evidence files, both finished and readable now: `.dev/issues/925/regression-ccsession-tests.txt` (the whole-file run: `557 passed in 259.58s`, `exit: 0`, `finished: 2026-12-22T04:35:12Z`) and `.dev/issues/925/regression-checks.txt` (`make sync-dev` rc=0, `make verify-sync` rc=0 with "All components in sync", `make lint` "All checks passed!", the new test passed, and an empty list of staged paths, so no path under `.claude/` is staged).
Delta diff from the previous reviewed tree (empty on the first review): (empty: no product file changed since the first reviewed tree; only the two evidence files under .dev/issues/925/ were completed)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T8.AC3 at=.dev/issues/925/regression-ccsession-tests.txt:1-2 anchor="`uv run pytest tests/unit/test_ccsession_tag.py -v` passes in full" chk=y,n,n,n family=ac3-whole-file-run-unverified first=A1 origin=new: the evidence file held only the command line and a start time because the run was still going when the first review read it.
Saved-probe re-check hit locations (may be empty): probe ac3-whole-file-run-unverified: .dev/issues/925/regression-ccsession-tests.txt:22 `exit: 0`; :23 `finished: 2026-12-22T04:35:12Z`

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
