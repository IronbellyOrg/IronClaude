46d2c2ea4e6956939b9292fd6344f5ae60e2ecad
Review one task for spec compliance.

Task brief: ## Task 1: Add the `ccsession --repo-name` fast path

Covers: REQ-925001

In `src/superclaude/skills/ccsession-tag/ccsession`, add a `--repo-name` arm to the fast-path `case "${1:-}"` that starts at line 890 (beside `--key` at 891 and `--check-name` at 895). The arm runs the existing `repo_name` function (line 243) and prints its result followed by a newline with exit status 0. When `repo_name` fails (no network origin, a local path or `file://` origin, unsafe characters, not a git repository) the arm exits 1 with no output on standard output or standard error. The arm sits before the argument loop so the flag never reaches `claude`. Add one line for `--repo-name` to the usage comment at the top of the file, next to the `--check-name` entry at lines 102-103. Reuse `origin_id`; add no new parsing. Design source: `./source.md` section 4.1.

Acceptance criteria:
- In a scratch git repository whose origin is `https://github.com/Org/Repo.git` (and again for `git@github.com:Org/Repo.git`), `ccsession --repo-name` prints `Repo` and exits 0; the same text is what the folder rule later uses as `<RepoName>` in `COORD-<RepoName>`.
- With no origin, with a `file://` origin, and outside any git repository, `ccsession --repo-name` exits 1 and writes nothing to standard output or standard error.
- `ccsession --check-name`, `--key` and `--auto-name` behave as before, and `tests/unit/test_ccsession_tag.py::test_help_lists_all_commands_and_profiles` (line 195) still passes.
- Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/ccsession:890

AC ids (source order):
T1.AC1: In a scratch git repository whose origin is `https://github.com/Org/Repo.git` (and again for `git@github.com:Org/Repo.git`), `ccsession --repo-name` prints `Repo` and exits 0; the same text is what the folder rule later uses as `<RepoName>` in `COORD-<RepoName>`.
T1.AC2: With no origin, with a `file://` origin, and outside any git repository, `ccsession --repo-name` exits 1 and writes nothing to standard output or standard error.
T1.AC3: `ccsession --check-name`, `--key` and `--auto-name` behave as before, and `tests/unit/test_ccsession_tag.py::test_help_lists_all_commands_and_profiles` (line 195) still passes.
T1.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/ccsession:890
Global constraints: - Owner decision (2026-12-22, chat, quoted in `./source.md` section 1): "925 - yes resume, refuse 2nd copy". Resume the saved conversation; refuse a second live copy; never fall back to an automatic name when a holder is found.
- Edit only `src/superclaude/skills/ccsession-tag/ccsession`, `src/superclaude/skills/ccsession-tag/ccsession-orca`, `src/superclaude/skills/ccsession-tag/README.md` and `tests/unit/test_ccsession_tag.py`. `src/superclaude/` is the source of truth: run `make sync-dev` afterwards and never stage a `.claude/` path.
- No lock, no new state file, no change to ccsession's own resume code (`ccsession` lines 2502-2568), no guard inside `ccsession --name`, and no change to which sessions the ordinary list shows (the session stays agent-named, so `ccsession --here --agents` shows it). The issue words Coder's check as `ccsession --here`, which hides an agent-named session, so this plan checks `ccsession --here --agents` instead; showing Coordinator launches in the ordinary list is the owner's decision, not this plan's (MF5).
- The new wrapper block must never prompt or wait: Orca fails a supervised worker whose Claude is not ready within 60 seconds (`ccsession-orca` header, lines 38-40).
- Explicit names and resume choices keep their behavior: `CCSESSION_NAME`, Claude `--name` / `-n` / `--name=`, resume options, `--session-id`, print mode, `CCSESSION_AUTOSTART=0`, no-session launches and the plain-tab reopen all stay ahead of the new default.
- Run Python through `uv run`; never `python -m` or bare `pip`.
Start sha: 46d2c2ea4e6956939b9292fd6344f5ae60e2ecad
Diff against the start snapshot: diff --git a/src/superclaude/skills/ccsession-tag/ccsession b/src/superclaude/skills/ccsession-tag/ccsession
index d0a4baaf5..c36a3d506 100755
--- a/src/superclaude/skills/ccsession-tag/ccsession
+++ b/src/superclaude/skills/ccsession-tag/ccsession
@@ -101,6 +101,9 @@
 #                             written
 #   ccsession --check-name <name>
 #                             Exit 0 when <name> is a valid session name, else 1
+#   ccsession --repo-name     Print the repo's name (the last part of its network
+#                             origin) and exit 0; print nothing and exit 1 when the
+#                             repo has no network origin or is not a git repo
 #   ccsession-orca [<claude args>]
 #                             Orca's Claude command: asks for a session name only
 #                             when Claude starts with no task, no name and no
@@ -897,6 +900,16 @@ case "${1:-}" in
     # CCSESSION_NAME with it before using it).
     if validate_label "${2:-}" >/dev/null 2>&1; then exit 0; else exit 1; fi
     ;;
+  --repo-name)
+    # Print the repo's name (last segment of its network origin) and exit 0, or
+    # print nothing and exit 1 (no network origin, a local path, unsafe text, not
+    # a git repo). Before the argument loop, so the flag never reaches claude.
+    if rn=$(repo_name 2>/dev/null) && [ -n "$rn" ]; then
+      printf '%s\n' "$rn"
+      exit 0
+    fi
+    exit 1
+    ;;
   --auto-name)
     # Before the argument loop below: task text such as --model or --tier=x is
     # text here, never an option of ccsession.

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T03:48:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-925
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-925
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the bash files `ccsession` and `ccsession-orca` are not indexed (graph:empty); the Grep floor found no other reader of the new `--repo-name` flag, and the existing fast-path arms (`--key`, `--check-name`, `--auto-name`) are untouched.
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
