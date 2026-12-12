0dedcebcc192eccf0b4ae2955cf9e294740a247c
Review one task for spec compliance.

Task brief: 
## Task 1: Add the --frozen-head flag and the early clamp to the argument parser

Covers the parsing part of D19.6 and issue 1276 criterion 1. In `src/superclaude/pr_submit/fsm.py` add `frozen_head: bool = False` to `SkillArgs` (class at line 58), add `--frozen-head` as a `store_true` argument in `build_arg_parser` (line 82), and in `parse_args` (line 124) set the returned `monitor` to `min(ns.monitor, 1)` and `conflict_max_tier` to 0 when the flag is set; level 0 stays 0 and no value is accepted. Add four tests to `tests/pr_submit/test_skill_parse.py`, in the style of `test_merge_guard_default_and_choices`: `test_frozen_head_default_off`, `test_frozen_head_clamps_monitor_to_one`, `test_frozen_head_forces_conflict_tier_zero`, `test_frozen_head_takes_no_value`.

Acceptance criteria:
- T1.AC1: `parse_args([]).frozen_head` is False and `SkillArgs().frozen_head` is False; the flag does not change the default monitor of 3 or the default conflict tier when absent.
- T1.AC2: `parse_args(["--monitor", m, "--frozen-head"]).monitor` is 1 for m in 3, 2 and 1, and 0 for m = 0; the default monitor with the flag also gives 1.
- T1.AC3: `parse_args(["--frozen-head", "--conflict-max-tier", "2"]).conflict_max_tier` is 0, also for tier 1.
- T1.AC4: `parse_args(["--frozen-head", "x"])` and `parse_args(["--frozen-head=1"])` raise SystemExit, and the takes-no-value test fails if the flag is removed from the parser.
- T1.AC5: `uv run pytest tests/pr_submit/test_skill_parse.py -k frozen_head` passes all four tests, and the existing parse tests (34 uses of `parse_args` and `SkillArgs` in that file) still pass unchanged.
Global constraints: 
## Constraints

- Scope is design section 19 (D19.1 to D19.6, with separable item PS-1b) and nothing else. Sources, in the order they were read: the closed design `.dev/designs/20261210-release-testing/design.md` section 19, section 12 items PS-1 and PS-1b, section 15 rows 26 and 27 (what was cut) and `summary.md` section 4, all in the release-testing-skill worktree; the brainstorm `.dev/brainstorms/20261210-release-testing/merged-requirements.md`; the pr-submit research `.dev/designs/20261210-release-testing/research/pr-submit.md` section 8 candidate A; the issue 1276 body, whose acceptance criteria name the 10 tests. Line numbers in the research are from 10 Dec and have moved; this plan uses the lines read in this checkout on 11 Dec.
- Do not re-add cut items: no hook that blocks a push, no replies or resolves on a frozen pull request, no rule keyed on a branch name, no new state or event that records a finding and opens a fix pull request. The clamp is a protocol rule the model follows, not a mechanical block.
- Do not reword the existing Wave 4, Wave 6 or Wave 6b bullets of the pr-submit skill, the existing Wave 0 plan gate bullet or the Wave 0 merge-guard bullet: tests pin them. New text goes in new bullets, rows and lines.
- `src/superclaude/pr_submit/fsm.py` is the reference model that tests call; the model-run waves live in the skill prose. `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` must stay free of shell and version-control tokens (`test_tn50_core_pure_no_gh_git_tokens` stays green unchanged).
- No edit to `CLAUDE.md`, `docs/developer-guide/release-procedure.md` or any release-testing file. No run-log event, state or persisted field is added, so nothing records the flag for a resumed run.
- Edit only under `src/superclaude/`, `docs/user-guide/` and `tests/pr_submit/`. `.claude/` copies come from `make sync-dev` only and are never staged.
- The pull request is opened later by `/sc:pr-submit --monitor 3` (not frozen), targeting integration and naming issue 1276 in the body; no gate or validator file is touched, so no Generator-Constraint section is expected.
Start sha: 0dedcebcc192eccf0b4ae2955cf9e294740a247c
Diff against the start snapshot: 
diff --git a/src/superclaude/pr_submit/fsm.py b/src/superclaude/pr_submit/fsm.py
index 5cd69f7e1..b63c22cdb 100644
--- a/src/superclaude/pr_submit/fsm.py
+++ b/src/superclaude/pr_submit/fsm.py
@@ -41,6 +41,10 @@ DEFAULT_CONFLICT_MAX_TIER = 0
 # Issue #375: at --monitor 3 the merge guard holds the PR as a draft while a fix
 # cycle runs. The flag is accepted and inert below ordinal 3; ``off`` disables it.
 DEFAULT_MERGE_GUARD = "draft"
+# `--frozen-head` (issue 1276): the PR head must not change, so the effective monitor
+# ordinal is capped at 1 (read, verify, report; no edit, push, reply or draft change)
+# and the conflict tier is forced to 0, before any gate is compared.
+FROZEN_HEAD_MAX_MONITOR = 1
 
 POLL_INTERVAL_ERROR = "minimum is 30 seconds"
 MAX_ROUNDS_ERROR = "--max-rounds hard cap is 6"
@@ -72,6 +76,7 @@ class SkillArgs:
     pr: int | None = None
     conflict_max_tier: int = DEFAULT_CONFLICT_MAX_TIER
     merge_guard: str = DEFAULT_MERGE_GUARD
+    frozen_head: bool = False
 
     @property
     def armed(self) -> bool:
@@ -118,6 +123,7 @@ def build_arg_parser() -> argparse.ArgumentParser:
         choices=["draft", "off"],
         default=DEFAULT_MERGE_GUARD,
     )
+    parser.add_argument("--frozen-head", dest="frozen_head", action="store_true")
     return parser
 
 
@@ -140,8 +146,12 @@ def parse_args(argv: list[str]) -> SkillArgs:
         raise ValueError("--max-rounds must be >= 0")
     if ns.pr is not None and ns.pr < 1:
         raise ValueError("--pr must be a positive PR number")
+    monitor, conflict_max_tier = ns.monitor, ns.conflict_max_tier
+    if ns.frozen_head:
+        monitor = min(monitor, FROZEN_HEAD_MAX_MONITOR)
+        conflict_max_tier = 0
     return SkillArgs(
-        monitor=ns.monitor,
+        monitor=monitor,
         max_rounds=ns.max_rounds,
         poll_interval=ns.poll_interval,
         timeout=ns.timeout,
@@ -153,8 +163,9 @@ def parse_args(argv: list[str]) -> SkillArgs:
         output_dir=ns.output_dir,
         resume=ns.resume,
         pr=ns.pr,
-        conflict_max_tier=ns.conflict_max_tier,
+        conflict_max_tier=conflict_max_tier,
         merge_guard=ns.merge_guard,
+        frozen_head=ns.frozen_head,
     )
 
 
diff --git a/tests/pr_submit/test_skill_parse.py b/tests/pr_submit/test_skill_parse.py
index 4c6c4171d..6f3c82e7d 100644
--- a/tests/pr_submit/test_skill_parse.py
+++ b/tests/pr_submit/test_skill_parse.py
@@ -136,3 +136,40 @@ def test_merge_guard_default_and_choices():
             parse_args(["--merge-guard", bad])
     with pytest.raises(SystemExit):
         parse_args(["--merge-guard"])
+
+
+def test_frozen_head_default_off():
+    """Issue 1276: `--frozen-head` is off by default and leaves every other default
+    (monitor 3, conflict tier 0) alone."""
+    assert parse_args([]).frozen_head is False
+    assert SkillArgs().frozen_head is False
+    args = parse_args([])
+    assert (args.monitor, args.conflict_max_tier) == (DEFAULT_MONITOR, 0)
+
+
+@pytest.mark.parametrize(("requested", "effective"), [(3, 1), (2, 1), (1, 1), (0, 0)])
+def test_frozen_head_clamps_monitor_to_one(requested, effective):
+    """Issue 1276: a requested level 3, 2 or 1 becomes 1 and level 0 stays 0; the
+    returned arguments keep `frozen_head` True."""
+    args = parse_args(["--monitor", str(requested), "--frozen-head"])
+    assert (args.monitor, args.frozen_head) == (effective, True)
+    # no --monitor means the default level 3, which the flag also clamps to 1
+    assert parse_args(["--frozen-head"]).monitor == 1
+
+
+@pytest.mark.parametrize("tier", [0, 1, 2])
+def test_frozen_head_forces_conflict_tier_zero(tier):
+    """Issue 1276: a requested conflict tier is forced to 0 when frozen, and left
+    alone when the flag is absent."""
+    frozen = parse_args(["--frozen-head", "--conflict-max-tier", str(tier)])
+    assert frozen.conflict_max_tier == 0
+    assert parse_args(["--conflict-max-tier", str(tier)]).conflict_max_tier == tier
+
+
+def test_frozen_head_takes_no_value():
+    """Issue 1276: the flag is a switch. Plain `--frozen-head` must parse and give True
+    (this part fails when the flag does not exist); a value is rejected."""
+    assert parse_args(["--frozen-head"]).frozen_head is True
+    for bad in (["--frozen-head", "x"], ["--frozen-head=1"], ["--frozen-head=true"]):
+        with pytest.raises(SystemExit):
+            parse_args(bad)

Codegraph context
index_state: fresh (graph:unresolved: caller rows are leads; dependents below come from Grep and Read)
checked_at: 2026-12-11T20:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
projectPath: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: src/superclaude/pr_submit/__init__.py:69 and :142 re-export `parse_args` by name only (unchanged, still valid; SkillArgs gains a defaulted field so every existing call stays valid). Other `parse_args` hits under src/ belong to unrelated scripts. Tests that build SkillArgs or call parse_args: 18 files under tests/pr_submit/ (all use the existing fields).
Evidence log (package artifact, cite as ./artifacts/t1-test.log:<line>): /home/coder/workspaces/worktrees/IronClaude/release-frozen-head/.dev/tasks/to-do/TASK-WF-implementIssue12-20261211-192428/artifacts/t1-test.log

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
