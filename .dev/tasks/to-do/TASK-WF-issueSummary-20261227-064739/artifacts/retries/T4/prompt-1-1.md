055a7aa148c404d03d6872e92481c1cb5acf2afe
Review one task for spec compliance.

Task brief: ## Task 4: Report one parallel run beside one serial run

Depends on: Task 3

With the code in its final state, run `make sync-dev`, then, each after the coordinator agrees, one `make test` and one serial `uv run --extra dev pytest` on the same commit and working tree. Run the two one after the other, with no other full run in this tree during either (F2). Write `./artifacts/t4-runs.md`: the commit, a hash of the uncommitted diff, the processor count, and for each run the exact command, the elapsed wall-clock time (for `make test`, both steps together), and the passed, failed, skipped and error counts, with every test whose result differs between the two named.

Covers: REQ-1969002

Acceptance criteria:
- `./artifacts/t4-runs.md` holds both runs with times and results from the same code state.
- A test file that fails only under parallel workers is either made isolated or added to `SERIAL_TESTS`, and named with its reason in `./artifacts/t4-runs.md`; a resulting code change means repeating the affected checks and both runs (F4).
- Every failure is shown to happen also without this change, or is fixed; none is hidden by an exclusion.
- The pull request body carries the two times and results.

AC ids:
T4.AC1: `./artifacts/t4-runs.md` holds both runs with times and results from the same code state.
T4.AC2: A test file that fails only under parallel workers is either made isolated or added to `SERIAL_TESTS`, and named with its reason in `./artifacts/t4-runs.md`; a resulting code change means repeating the affected checks and both runs (F4).
T4.AC3: Every failure is shown to happen also without this change, or is fixed; none is hidden by an exclusion.
T4.AC4: The pull request body carries the two times and results.
Global constraints: ## Constraints

- Exclude, skip or weaken no test to get a pass. The only file left out of the parallel step is one that the serial step runs.
- Do not change which tests the hosted checks run. The install and run lines of `.github/workflows/test.yml` and `.github/workflows/ci-trial.yml` stay as they are.
- Do not edit `CLAUDE.md` or `docs/developer-guide/technical-architecture.md`: their `make test` lines stay true and their text is hash-pinned.
- Ask the coordinator before each full run of the suite (`make test` or a bare `pytest`); at most two full runs at a time on this machine.
- File no follow-up issue.


Start sha: 055a7aa148c404d03d6872e92481c1cb5acf2afe
Diff against the start snapshot: diff --git a/Makefile b/Makefile
index aa0c42d2f5..564787700c 100644
--- a/Makefile
+++ b/Makefile
@@ -10,8 +10,10 @@ install:
 	@echo "✅ Installation complete!"
 	@echo "   Run 'make verify' to check installation"
 
-# Files that must not run beside other tests: left out of the parallel step, then run alone
-SERIAL_TESTS := tests/cli/test_verify_sync_hooks.py
+# Files that must not run beside other tests: left out of the parallel step, then run alone.
+# The first rewrites real files; the other two time out or miss a timing limit on a loaded machine.
+SERIAL_TESTS := tests/cli/test_verify_sync_hooks.py tests/engine/test_worker.py \
+	tests/hooks/test_launch_level_guard_speed.py
 
 # Run tests: a parallel step, then the serial files; both run even if the first fails
 test:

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
