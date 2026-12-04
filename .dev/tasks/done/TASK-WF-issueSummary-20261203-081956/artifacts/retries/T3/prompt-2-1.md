4244c301de410fdac58975a011d144e933ff0f18
Review one task for spec compliance.

Task brief: Task 3 (id T3): Test the loader's success and fail-closed behavior. Depends on Task 1 (the loader, complete). Create `tests/skills/test_coordinator_guide_load.py`, following `tests/skills/test_closeout_protocol.py`: a fake `orca` script in a pytest `tmp_path`, `HOME` pointing into it, no network. Cases: a nonempty guide passes through unchanged (exit 0); the fake exits 1 (exit 3); the command is absent, run with a `PATH` that points at a `tmp_path` directory holding only links to `bash` and `timeout`, so a real `orca` on the host cannot run (exit 3); the fake sleeps past `LOAD_GUIDE_TIMEOUT=1` (exit 3); empty output (exit 4); whitespace-only output (exit 4). In every case no new file appears in the working directory, and on a refusal standard output is empty.
AC ids:
T3.AC1: `uv run pytest tests/skills/test_coordinator_guide_load.py -v` passes with six cases covering success, non-zero exit, absent command, timeout, empty output and whitespace-only output.
T3.AC2: A refusal case asserts the `E-COORD-NO-GUIDE:` line is on standard error, standard output is empty, and the temporary working directory holds no new file.
Global constraints: No copy, excerpt or paraphrase of Orca's guide is stored under `src/superclaude/skills/sc-coordinator-protocol/` or `tests/`; the guide text lives only in the loader's standard output at run time. The two role headings `Handoff owner` and `Classify the role` may appear in the test file only as detection needles. The refusal code `E-COORD-NO-GUIDE` is provisional until issue 783 names its row; it lives only in the loader and the Wave 0 reference, never in the worker contract. Do not edit `src/superclaude/core/WORKER-CONTRACT.md` or `src/superclaude/hooks/scripts/launch-level-guard.sh`. Do not touch the Coder repository, and do not create or comment on a GitHub issue. Edit distributable primitives under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
Start sha: 4244c301de410fdac58975a011d144e933ff0f18
Diff against the start snapshot: One new untracked file, the only file changed by this task: `tests/skills/test_coordinator_guide_load.py` (131 lines; full contents are the diff; read it from disk at that path). Evidence for T3.AC1 (the orchestrator ran it after `ruff format`): `uv run pytest tests/skills/test_coordinator_guide_load.py -q` printed `7 passed` (re-run after the fix); `uv run ruff check` printed `All checks passed!`; `ruff format --check` printed `1 file already formatted`. The file has seven tests: the six cases of the AC plus one static check that the loader is executable and names the one command. Codegraph context: index_state: unresolved; checked_at: 2026-12-03T08:26Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-785; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-785. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: none (Q2b ran on the Grep/Read floor; the loader at `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh` is the code under test and is unchanged).
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/tests/skills/test_coordinator_guide_load.py b/tests/skills/test_coordinator_guide_load.py
index f12af17c6..baea024ee 100644
--- a/tests/skills/test_coordinator_guide_load.py
+++ b/tests/skills/test_coordinator_guide_load.py
@@ -87,7 +87,7 @@ def test_nonempty_guide_passes_through(tmp_path):
     _fake_orca(bin_dir, "printf 'first line\\nsecond line\\n'\n")
     result, work = _run(tmp_path, [bin_dir, *_system_path()])
     assert result.returncode == 0
-    assert result.stdout.rstrip("\n") == "first line\nsecond line"
+    assert result.stdout == "first line\nsecond line\n"
     assert result.stderr == ""
     assert list(work.iterdir()) == []
 
Earlier blocking findings of this start (empty on the first review):
F3.1 sev=blocking trigger=B1 ac=T3.AC1 at=tests/skills/test_coordinator_guide_load.py:90 anchor="a nonempty guide passes through unchanged (exit 0)" chk=y,n,n,y family=unchanged-output-assertion fix=Compare result.stdout directly with the complete fake output, including its final newline covers="a nonempty guide passes through unchanged (exit 0)" first=A1 origin=new: Stripping trailing newlines lets the success check pass when the loader changes the guide's output.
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
