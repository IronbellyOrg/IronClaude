de3b43729f84cb2f3c720ddb26952b5a1d15a758
Review one task for spec compliance.

Task brief: ## Task 2: Add the steps-check verb

Depends on: Task 1

In `src/superclaude/cli/issue_pipeline/cli.py` add a `steps-check` click command beside `handoff_create_command`, with options `--next-steps <path>`, `--stage`, `--level`, per design spec section 3.3. It reads the file once into memory, runs `check_next_steps` on that snapshot, hashes the same snapshot, prints `ok sha256=<64 hex>` and exits 0, or prints `refused:<reason>` and exits 1 through `_run_record`. A missing file gives `next-steps-missing`. `_run_record` catches only `ApprovalError`, so raise a subclass or map the reasons to `ApprovalError`, keeping the printed form. The verb writes no file and takes no lock.

Acceptance criteria:
T2.AC1: `uv run superclaude issue-pipeline steps-check --next-steps <path> --stage plan --level worktree` prints `ok sha256=<hex>` for a valid file, where `<hex>` equals the sha256 of the file bytes.
T2.AC2: A bad file prints `refused:<reason>` with exit code 1; a missing path prints `refused:next-steps-missing`.
T2.AC3: Existing verbs of `cli.py`, including `handoff-create`, behave as before.
Global constraints: ## Constraints
- Design spec: `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` is the authority for wording and behavior; its section numbers are cited per task. `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md` is secondary context (R-D1 Full sentence, R-T1 relaunch line).
- No change to `src/superclaude/cli/issue_watch/cycle.py`, `record.py`, `launch.py`, the `END_STATUS` and `STAGE_MOVES` tables, or `orca_worktree.py`.
- Edit installed primitives at their source under `src/superclaude/` (never `.claude/`), then run `make sync-dev`. Never stage anything under `.claude/`. Primitives must not name `src/superclaude/...` paths for another primitive to read.
- Full Submit through the coordinator stays refused until amendment A5, and the ship gate is not changed. The five other out-of-date sentences go to issue 774 and are not touched here.
- The two UNVERIFIED items of the source (what a real stage claim writes into `next-steps.md`; the Pipeline field option text on the Project board) stay marked UNVERIFIED; no text may call Full verified end to end.
- Use `uv run` for every Python command. Make no commit, push or pull request in this plan; the submit step belongs to the caller.
Start sha: de3b43729f84cb2f3c720ddb26952b5a1d15a758
Diff against the start snapshot: ### src/superclaude/cli/issue_pipeline/cli.py
diff --git aa/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 00a80fe16..21a0ef14f 100644
--- aa/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -29,6 +29,7 @@ from . import (
     reads,
     release,
     stage_predicates,
+    stage_steps,
 )
 
 _EXIT_REFUSED = 1
@@ -260,6 +261,30 @@ def handoff_create_command(
     _run_record(action)
 
 
+@issue_pipeline_group.command("steps-check")
+@click.option("--next-steps", "next_steps", required=True, type=click.Path())
+@click.option("--stage", required=True, type=click.Choice(stage_steps.STAGES))
+@click.option("--level", required=True, type=click.Choice(stage_steps.LEVELS))
+def steps_check_command(next_steps: str, stage: str, level: str) -> None:
+    """Print `ok sha256=<hex>` of the checked bytes, or `refused:<reason>`; writes nothing."""
+    reason: str | None
+    try:
+        data = Path(next_steps).read_bytes()  # read once: check and hash the same bytes
+    except FileNotFoundError:
+        data, reason = b"", stage_steps.MISSING
+    except OSError:
+        data, reason = b"", stage_steps.UNREADABLE
+    else:
+        reason = stage_steps.check_bytes(data, stage, level)
+    if reason is not None:
+
+        def refuse() -> dict[str, Any]:
+            raise approval_record.ApprovalError(reason)
+
+        _run_record(refuse)
+    click.echo(f"ok sha256={hashlib.sha256(data).hexdigest()}")
+
+
 @issue_pipeline_group.command("handoff-show")
 @_HANDOFF_DIR
 @_ISSUE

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
