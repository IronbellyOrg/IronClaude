7de664442d9adc82a59eb40b742f5ad5450ceee9
Review one task for spec compliance.

Task brief: T2 (Task 2: Regenerate the retired-file registry and extend its test)

Depends on: Task 1

After Task 1, run `uv run python scripts/gen_retired_install_data.py --tag v5.0.0 --tag v6.0.0 --tag v6.1.0` from the repository root; it rewrites `src/superclaude/cli/install_retired_data.py` so `RETIRED_AGENTS` also lists the six names with the sha256 of each file at the three tags (the pattern of pull requests 1192 to 1194). In `tests/cli/test_install_retired_files.py` extend `_REMOVED_IN_6_1_0_AGENTS` (line 170) from `("rf-task-builder", "rf-task-executor", "rf-team-lead")` to the nine names, so `test_retired_names_are_what_the_releases_removed` compares against the full list.

Acceptance criteria: (AC ids below are T2.AC1, T2.AC2, ... in order)
- [T2.AC1] `uv run python scripts/gen_retired_install_data.py --tag v5.0.0 --tag v6.0.0 --tag v6.1.0 --check` exits 0, and `RETIRED_AGENTS` in `src/superclaude/cli/install_retired_data.py` has exactly nine keys.
- [T2.AC2] `uv run pytest tests/cli/test_install_retired_files.py -q` passes, including `test_committed_data_equals_the_generator_output` and `test_retired_names_are_what_the_releases_removed`.
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: 7de664442d9adc82a59eb40b742f5ad5450ceee9
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/install_retired_data.py b/src/superclaude/cli/install_retired_data.py
index 9c046f84c..c9972ec72 100644
--- a/src/superclaude/cli/install_retired_data.py
+++ b/src/superclaude/cli/install_retired_data.py
@@ -29,8 +29,14 @@ RETIRED_COMMANDS = {
 
 # agent name (without .md) -> sha256 of the file at the tag(s)
 RETIRED_AGENTS = {
+    "business-panel-experts": ("ca02c3d674050c42864d09f530c98262f9cc195ae3d20ac34174f76de45ac39d",),
+    "frontend-architect": ("e048ac3b8d1e8394fefac505186f4100e0b9dcd93fa0d990dba160e28ad7767e",),
+    "learning-guide": ("d67b2036cd356d604d4c191d9cf361e3bd1abbf5e45a36d88996ff7cf76953e1",),
+    "rf-analyst": ("351f8162c002c37d4292e340ee370d771e5eae080fa9ec05677fe7e6de5502e9", "a3d714ecd1b6a96668949529dfe7a7bd8f0a3f70e71eacf05830e31855f89fbe",),
+    "rf-assembler": ("26cbb27c401bfb92a856f0e42f6486e13695b5bdf4881ffc1fa2cc8e8481250f", "3e2d8072a3506940cf82da4228f036a1dda1229630a7605a691c1a626274af3f",),
     "rf-task-builder": ("0da901a0c7b7985b6655a4981dc14c756005ea20f7dc81032381f284210e815d", "3c169d658b6268fe20333f5ef057f3721030cdf4c7ce3398e5ffbfeaf8e89127",),
     "rf-task-executor": ("05b222eed2e0f1996bcee01ac5bb3857f204772d6af99ab3f945daa5860760da", "b6ece787060b0a0332696804189f8fe20bf4835de1ac65314de5358ab9b21bde",),
+    "rf-task-researcher": ("00ccad6b5e99e3f060372daa510105345e998f1a2ba569a7e3edd31ec6011fb9", "f73067b244767a51d45e85d45a5b2bed3e9611aa8a97c4f0644de3c646ff6832",),
     "rf-team-lead": ("6c66b2812a0aac92ee4ab45fbf2c1aed8d7eda2e8d75e24f615cc98b3cb9501c", "a3142091d2ebc24a11fe837a1195dedbd775b0c5566aa96dad583c2d228dc0b2",),
 }
 
diff --git a/tests/cli/test_install_retired_files.py b/tests/cli/test_install_retired_files.py
index a765dead0..9723b3b2f 100644
--- a/tests/cli/test_install_retired_files.py
+++ b/tests/cli/test_install_retired_files.py
@@ -167,7 +167,17 @@ _REMOVED_IN_6_1_0_SKILLS = (
     "tech-reference",
     "tech-research",
 )
-_REMOVED_IN_6_1_0_AGENTS = ("rf-task-builder", "rf-task-executor", "rf-team-lead")
+_REMOVED_IN_6_1_0_AGENTS = (
+    "business-panel-experts",
+    "frontend-architect",
+    "learning-guide",
+    "rf-analyst",
+    "rf-assembler",
+    "rf-task-builder",
+    "rf-task-executor",
+    "rf-task-researcher",
+    "rf-team-lead",
+)
 
 
 @requires_tag

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:02:25Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1188
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1188
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependents outside the touched files were found.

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
