9aff44b1ea1e343d65f563e5617a6e522fa27e72
Review one task for spec compliance.

Task brief: T4 (Task 4: Update the frontmatter policy test)

Depends on: Task 3

Edit `tests/agents/test_agent_frontmatter_policy.py`: remove `business-panel-experts`, `frontend-architect` and `learning-guide` from `_ARTIFACT_BLOCKED` (lines 25, 28, 29) and change the comment above it from "The 20 agents" to the new count (17); set `_MEMORY_PROJECT` (line 47) to `frozenset()` because rf-task-researcher was the last agent with `memory: project`, and rename `test_memory_project_only_on_rf_task_researcher` (line 172) and reword its message so it says no agent carries `memory: project`; change `_RF_WITHOUT_SKILL` (line 52) to `("rf-qa", "rf-qa-qualitative")`; delete the six entries of `_BODY_SHA256` (business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler, rf-task-researcher); and refresh the `rf-qa` pin (line 290) to the sha256 of the body of `src/superclaude/agents/rf-qa.md` after Task 3, taken with the test's own `_body_sha256` rule (text after the closing `---` of the frontmatter).

Acceptance criteria: (AC ids below are T4.AC1, T4.AC2, ... in order)
- [T4.AC1] `uv run pytest tests/agents -q` passes, including `test_every_agent_file_has_a_body_pin_and_every_pin_a_file` (45 pins, 45 agent files) and `test_agent_body_is_unchanged[rf-qa]`.
- [T4.AC2] `git grep -n -w -e business-panel-experts -e frontend-architect -e learning-guide -e rf-analyst -e rf-assembler -e rf-task-researcher -- tests/agents` prints nothing, and the `_ARTIFACT_BLOCKED` comment count equals the tuple length.
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: 9aff44b1ea1e343d65f563e5617a6e522fa27e72
Diff against the start snapshot: 
diff --git a/tests/agents/test_agent_frontmatter_policy.py b/tests/agents/test_agent_frontmatter_policy.py
index eb93794e3..0e2bef0ee 100644
--- a/tests/agents/test_agent_frontmatter_policy.py
+++ b/tests/agents/test_agent_frontmatter_policy.py
@@ -19,14 +19,11 @@ _AGENT_DIRS = {
 }
 
 _ARTIFACT_TOOLS = frozenset({"Artifact", "ArtifactComments", "ArtifactData"})
-# The 20 agents with no `tools:` list that must keep the three Artifact tools out.
+# The 17 agents with no `tools:` list that must keep the three Artifact tools out.
 _ARTIFACT_BLOCKED = (
     "backend-architect",
-    "business-panel-experts",
     "debate-orchestrator",
     "devops-architect",
-    "frontend-architect",
-    "learning-guide",
     "merge-executor",
     "performance-engineer",
     "pm-agent",
@@ -44,12 +41,12 @@ _ARTIFACT_BLOCKED = (
 )
 # `Skill` in disallowedTools would hide the whole skills listing; never on these three.
 _SKILL_ALLOWED_IN_LIST = ("debate-orchestrator", "merge-executor", "quality-engineer")
-_MEMORY_PROJECT = frozenset({"rf-task-researcher"})
+_MEMORY_PROJECT = frozenset()
 _OMIT_CLAUDE_MD = frozenset(
     {"audit-comparator", "audit-validator", "evidence-validator"}
 )
 _REPO_RULES_HEADING = "## Repo Rules (IronClaude)"
-_RF_WITHOUT_SKILL = ("rf-analyst", "rf-qa", "rf-qa-qualitative")
+_RF_WITHOUT_SKILL = ("rf-qa", "rf-qa-qualitative")
 _OWNER_YES = "the change needs the issue 769 owner's yes before the pin is refreshed"
 # The plugin mirror has no copy of these two agents; any other missing copy is a failure.
 _NO_PLUGIN_COPY = ("debate-orchestrator", "merge-executor")
@@ -139,7 +136,7 @@ def test_artifact_tools_stay_disallowed(root: str, name: str) -> None:
 
 @pytest.mark.parametrize("root", list(_AGENT_DIRS))
 def test_no_other_agent_carries_all_three_artifact_tools(root: str) -> None:
-    """The 20 named agents are the whole set, not a floor."""
+    """The 17 named agents are the whole set, not a floor."""
     holders = {
         name
         for name in _agent_names(_AGENT_DIRS[root])
@@ -147,12 +144,12 @@ def test_no_other_agent_carries_all_three_artifact_tools(root: str) -> None:
     }
     extra = holders - set(_ARTIFACT_BLOCKED)
     assert not extra, (
-        f"{root}: agents outside the 20 now hold all three Artifact tools in "
+        f"{root}: agents outside the 17 now hold all three Artifact tools in "
         f"disallowedTools: {sorted(extra)}; {_OWNER_YES}"
     )
     if root == "src":
         assert holders == set(_ARTIFACT_BLOCKED), (
-            f"src: expected exactly the 20 named agents, got {sorted(holders)}; "
+            f"src: expected exactly the 17 named agents, got {sorted(holders)}; "
             f"{_OWNER_YES}"
         )
 
@@ -169,11 +166,11 @@ def test_skill_is_not_disallowed_on_three_agents(name: str) -> None:
 
 
 @pytest.mark.parametrize(("root", "name"), _CASES)
-def test_memory_project_only_on_rf_task_researcher(root: str, name: str) -> None:
+def test_no_agent_carries_memory_project(root: str, name: str) -> None:
     text = _read(root, name)
     assert text is not None
     assert _has_memory_project(text) == (name in _MEMORY_PROJECT), (
-        f"{root} {name}: `memory: project` belongs only on {sorted(_MEMORY_PROJECT)}; "
+        f"{root} {name}: `memory: project` is allowed on no agent {sorted(_MEMORY_PROJECT)}; "
         f"{_OWNER_YES}"
     )
 
@@ -207,7 +204,7 @@ def test_omit_claude_md_agents_keep_the_repo_rules_block(name: str) -> None:
 
 
 @pytest.mark.parametrize("name", _RF_WITHOUT_SKILL)
-def test_three_rf_agents_have_no_skill_tool(name: str) -> None:
+def test_rf_qa_agents_have_no_skill_tool(name: str) -> None:
     text = _read("src", name)
     assert text is not None
     tools = _items(_split(text)[0], "tools") or []
@@ -253,7 +250,6 @@ _BODY_SHA256 = {
     "audit-validator": "5b0f1a7d6fac8c54dceae5cc74dda770fff6551e360d30fcf6f0d7b0d35ea07c",
     "auggie-reviewer": "7c8640e4f2213dddde74817f08dd281da0d089db4866eed593eb0d4094304e64",
     "backend-architect": "b3ea59305ca332d9d8d2d0326e09ce997de885167051e2bf52fae8e52496d961",
-    "business-panel-experts": "e7c1bcc530fb9bb891dca482c7ed0118e7c1973650822de40b9f6f0fc172774e",
     "confidence-calibrator": "6ae391699c53c6ab9fa3d4db6d663b62f7f10056628256df974a7e975514abfc",
     "debate-orchestrator": "30d0e4e7f646db05646c48af643cf7258707b787f7487cf5ca356518795ee99d",
     "deep-research-agent": "398da94ac36a1018c1ac61f34aff417e737bf2f318c61177f8b5607e74df1d58",
@@ -264,7 +260,6 @@ _BODY_SHA256 = {
     "eval-suite-author": "e2d33832f8d257bb6a869c3c687c0ca83177cfe8c8286035c6c9a547250f6ff5",
     "evidence-validator": "474b3471081c4d5170b990b4ca9bb380239e4abeb3528cde8b531b2eb49bc69b",
     "finding-grader": "33baca0c1d0163e4285326ca6a9d84e88af8f6dd7b7a4ad77f322da56dc66166",
-    "frontend-architect": "048a938cc4755a429ee14a9ff72d731a6527e76b70bb5b400c27035141f8a845",
     "implement-retry-adviser": "eabf519feba5e9eb673df8177bd2d39605016c47a392482399b2022afa0411d3",
     "issue-estimator": "718e479688419a6c12ee85c9070857d6f3e4f5ffd4b6de3e378d848c667e40ab",
     "issue-judge-t1": "c6a345d61c5d2aeb2dbb74103dbc6e871adff466a060061f42ec25e35b5a3588",
@@ -273,7 +268,6 @@ _BODY_SHA256 = {
     "issue-worker-t1": "630da100a5d174b2dffd8970a7328adddc07f3fd41274ee2ed2629bb39babc10",
     "issue-worker-t2": "156a63725e914ea125ad6bab669702fcee850631225f3b1b095df340d8edfb90",
     "issue-worker-t3": "62adc5064594d37c733bcc96347c43cf8f4d46667af36bd88cdfdc503b554f80",
-    "learning-guide": "8042276a727a0846b50c5199987455f2ca8581e3c80ad09c5937fb72b7777b57",
     "merge-executor": "faf63228a7d7198c88ab39a6ea4afcf4b5f2231d2fb503f65325d45a7047f433",
     "performance-engineer": "29222cebdc4b7a6287d7ef95e1f81edf07246db21ebd45f372a1b8750e9b98b8",
     "pm-agent": "de1a86fe3e3199dadff1a7db3eb2462111cf628ad598625eeca25d409fd36d1b",
@@ -284,11 +278,8 @@ _BODY_SHA256 = {
     "repo-index": "d87d317bca699811b7e71ba7c7565178d651322795f5570a9ddb85778843a9e5",
     "requirements-analyst": "ff8ce4da3a648a5d23650f250a0c7f0866b36f0cfc8d7b81cd6b30a376ae0627",
     "reuse-auditor": "7b6e91be4a00082b086249170caced7511c7eb0508aa916aa893946838ded07e",
-    "rf-analyst": "9abef19f139141e54dd2903aa411a6f20683b8a7cd564dcdea327215bd4b7276",
-    "rf-assembler": "116928241d71202d8c719bb5d4e9806fb92354fb085834d3223ab40a6ae8192f",
     "rf-qa-qualitative": "15f542d42ef045481823586a23ff731fea465ede8222134a0700905dcdbbf5b0",
-    "rf-qa": "63eaff71e19e4465c1d71864d56a5f6ebc93ce8af43d42b5212448dfd186afe3",
-    "rf-task-researcher": "a781cf6ca080c545cb80cde452af42025f08ff70cd8b773085087d00993e46b0",
+    "rf-qa": "e98007428e03bb0ae06ee623a0cf76e442fdeb0010ce4810fca9494696310909",
     "root-cause-analyst": "102d1e2d5893572fa9c776f248864fd783900fcc0809690416454f9b74841aa5",
     "security-engineer": "65ed915eb893bff8e2ef553e3151d239a561afac762958aeb2a05cf290e6f35a",
     "self-review": "d6c683372c918b6699703ee27001087b2d675c144a6fc6d5de1c0a771cfccc5f",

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
