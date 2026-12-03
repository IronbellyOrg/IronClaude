02f00a8f92226da0af017c3d67d85f93d7cc7f5f
Review one task for spec compliance.

Task brief: 
## Task 2: Pin agent bodies by hash

Depends on: Task 1

In the same file `tests/agents/test_agent_frontmatter_policy.py`, add a dict mapping each `src/superclaude/agents/<name>.md` (not `README.md`) to the sha256 hex digest of its body, meaning the file text after the closing `---` line of the frontmatter, read as UTF-8. Compute the digests from the files as they are now and write them into the test as literals. Add one parametrized test that recomputes each digest and fails with a message naming the agent and saying that a body edit needs the issue 769 owner's yes before the pin is refreshed. Add a second test that fails when an agent file exists without a pin, or a pin has no file, so a new or deleted agent is a conscious change. Frontmatter is outside the hash, so Task 1's frontmatter rules and the issue 916 model lines are unaffected.

Acceptance criteria:
- T2.AC1: `uv run pytest tests/agents/test_agent_frontmatter_policy.py -q` passes and covers every agent file in `src/superclaude/agents/` (the count in the test equals the number of `*.md` files there minus `README.md`).
- T2.AC2: Changing one character in a body held in memory changes its digest and fails the comparison (one negative test on an in-memory string).
- T2.AC3: `git diff --stat` shows no change outside the two new test files.
Global constraints: 
- Tests only: create `tests/agents/test_agent_frontmatter_policy.py` and `tests/core/test_project_claude_md_absolute_rules.py`. Edit no file under `src/superclaude/agents/`, `plugins/superclaude/agents/` or `CLAUDE.md`, and no existing test.
- Pin the state of the branch as it is now (it equals origin/integration at 806810a3a). Do not fix, trim or "improve" anything the tests find.
- No live model run. Run Python only through `uv run`. Do not stage anything under `.claude/`.
- Style follows the neighbouring tests: plain pytest functions, `Path(__file__).resolve().parents[2]` for the repo root, a regex frontmatter reader like the one in `tests/agents/test_workflow_reviser_readonly.py`.
- Every pin carries a failure message that says what changed and that the change needs the owner's yes in the issue 769 thread before the pin is refreshed.
Start sha: 02f00a8f92226da0af017c3d67d85f93d7cc7f5f
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T08:13:02Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: none (Q2b ran: the task adds module-level pins and tests to the new file and changes no existing symbol).

diff --git a/tests/agents/test_agent_frontmatter_policy.py b/tests/agents/test_agent_frontmatter_policy.py
index 49bd2e839..584658ecf 100644
--- a/tests/agents/test_agent_frontmatter_policy.py
+++ b/tests/agents/test_agent_frontmatter_policy.py
@@ -6,6 +6,7 @@ them needs the issue 769 owner's yes before the table below is edited.
 
 from __future__ import annotations
 
+import hashlib
 import re
 from pathlib import Path
 
@@ -214,3 +215,90 @@ def test_extra_memory_project_line_is_detected() -> None:
 def test_yaml_list_tools_are_read() -> None:
     fm = "name: x\ntools:\n  - Read   # note\n  - Skill\nmodel: inherit"
     assert _items(fm, "tools") == ["Read", "Skill"]
+
+
+# --- body pins: sha256 of the text after the closing `---` of the frontmatter ---
+# The frontmatter is outside the hash, so the `model:` lines of issue 916 do not matter.
+
+_BODY_SHA256 = {
+    "audit-analyzer": "e66772f34d3e60d907b3c20e6a302c0ba40c6a8a541105c1db350e41b19ddd23",
+    "audit-comparator": "64d5757eae93aea50641ccd7c7961529e717ead6463f25649938b4dbaff19bc8",
+    "audit-consolidator": "a6ea78d5b5ede90a642cfcd8ea6c7871f3677ae1cda13e7253f8c750b3c310c2",
+    "audit-scanner": "a5cc7a0ae15128d78b4b56082b6a04c4dbdef4eea68f6c3445e1891ee319d0b9",
+    "audit-validator": "5b0f1a7d6fac8c54dceae5cc74dda770fff6551e360d30fcf6f0d7b0d35ea07c",
+    "auggie-reviewer": "7c8640e4f2213dddde74817f08dd281da0d089db4866eed593eb0d4094304e64",
+    "backend-architect": "b3ea59305ca332d9d8d2d0326e09ce997de885167051e2bf52fae8e52496d961",
+    "business-panel-experts": "e7c1bcc530fb9bb891dca482c7ed0118e7c1973650822de40b9f6f0fc172774e",
+    "confidence-calibrator": "6ae391699c53c6ab9fa3d4db6d663b62f7f10056628256df974a7e975514abfc",
+    "debate-orchestrator": "30d0e4e7f646db05646c48af643cf7258707b787f7487cf5ca356518795ee99d",
+    "deep-research-agent": "398da94ac36a1018c1ac61f34aff417e737bf2f318c61177f8b5607e74df1d58",
+    "deep-research": "7f0fb49af990a9aee5132e5ee737a756dccb7191c607e6eb43881bbfd4105e82",
+    "devops-architect": "9aa0ae1329611824a71473b34191f5a8f6394082a5c403d9dfa5c733a1c216f2",
+    "eval-docs-loader": "3899059ce135ecdf86ae67181d730861e72761529fcb5528ac3e9fe4ce63bef4",
+    "eval-run-reporter": "e96646d2fe03e0331177aaad5c157f4c36cfb720c707180ceab97127faed0a45",
+    "eval-suite-author": "e2d33832f8d257bb6a869c3c687c0ca83177cfe8c8286035c6c9a547250f6ff5",
+    "evidence-validator": "474b3471081c4d5170b990b4ca9bb380239e4abeb3528cde8b531b2eb49bc69b",
+    "finding-grader": "33baca0c1d0163e4285326ca6a9d84e88af8f6dd7b7a4ad77f322da56dc66166",
+    "frontend-architect": "048a938cc4755a429ee14a9ff72d731a6527e76b70bb5b400c27035141f8a845",
+    "implement-retry-adviser": "eabf519feba5e9eb673df8177bd2d39605016c47a392482399b2022afa0411d3",
+    "issue-estimator": "718e479688419a6c12ee85c9070857d6f3e4f5ffd4b6de3e378d848c667e40ab",
+    "issue-judge-t1": "c6a345d61c5d2aeb2dbb74103dbc6e871adff466a060061f42ec25e35b5a3588",
+    "issue-judge-t2": "e7dee4d6be870d2c66e8fa45a72cbc739415e84c69b7e618a6f0a3b7d3962a9d",
+    "issue-judge-t3": "e4a0b69b6ea5977f9e149f933be46e51a3af55dee5788fb0a4e645386e273ce4",
+    "issue-worker-t1": "630da100a5d174b2dffd8970a7328adddc07f3fd41274ee2ed2629bb39babc10",
+    "issue-worker-t2": "156a63725e914ea125ad6bab669702fcee850631225f3b1b095df340d8edfb90",
+    "issue-worker-t3": "62adc5064594d37c733bcc96347c43cf8f4d46667af36bd88cdfdc503b554f80",
+    "learning-guide": "8042276a727a0846b50c5199987455f2ca8581e3c80ad09c5937fb72b7777b57",
+    "merge-executor": "faf63228a7d7198c88ab39a6ea4afcf4b5f2231d2fb503f65325d45a7047f433",
+    "performance-engineer": "29222cebdc4b7a6287d7ef95e1f81edf07246db21ebd45f372a1b8750e9b98b8",
+    "pm-agent": "de1a86fe3e3199dadff1a7db3eb2462111cf628ad598625eeca25d409fd36d1b",
+    "python-expert": "a1569f6415eb03d608f8ead3405dbc07d7b7fa56506120e21598ffebea4c2114",
+    "quality-engineer": "1a8fc15ad749d87f5dfff01dbd687a8654f61c334ece0e9ca62cc528cee030c7",
+    "refactoring-expert": "7c25ff7fe24759da847ae3a210a7b6f5981e57cbff0fdf9d4673d1e9eeff86ab",
+    "reflect-reviewer": "b54c9b45a7faf8903b6318002ee58a2e14df941ba6fde2f9ec36d68a2988a115",
+    "repo-index": "d87d317bca699811b7e71ba7c7565178d651322795f5570a9ddb85778843a9e5",
+    "requirements-analyst": "ff8ce4da3a648a5d23650f250a0c7f0866b36f0cfc8d7b81cd6b30a376ae0627",
+    "reuse-auditor": "7b6e91be4a00082b086249170caced7511c7eb0508aa916aa893946838ded07e",
+    "rf-analyst": "29fcd73a75d596f8c3976b9665f3aa4ec3b86b3ea4a496a27f7965ae3822ef33",
+    "rf-assembler": "e4687fc9061b9c9756439534bd624c5bf24b387eeda9662429a34804395882db",
+    "rf-qa-qualitative": "be94f9ee32ae3ea540d0d87e5de6daed7c2b17fb500960d62637735c057fbbd9",
+    "rf-qa": "3ad238604f68039cecc820fa413fd3196111f99ba4c35dca24a7df62dd351dd7",
+    "rf-task-builder": "af6fb7997f6ccdaa175883c7d6ffb51b27dd35225c7fc417c5a36f1455e2d122",
+    "rf-task-executor": "b0e0e802c4931de238db179352b35809f273eea841fd731cbe8461f1b01f9b24",
+    "rf-task-researcher": "14200105d76ad6daed93190079f6521131d657fb112276ae3698641e3b4ddd74",
+    "rf-team-lead": "ee2fdc3199d3f642e25135f27a00308f7298fd6c1dcd0822fadae8acdcc4aaf7",
+    "root-cause-analyst": "102d1e2d5893572fa9c776f248864fd783900fcc0809690416454f9b74841aa5",
+    "security-engineer": "65ed915eb893bff8e2ef553e3151d239a561afac762958aeb2a05cf290e6f35a",
+    "self-review": "d6c683372c918b6699703ee27001087b2d675c144a6fc6d5de1c0a771cfccc5f",
+    "socratic-mentor": "f89e0f24170e0d586c9c0ac2a8f35f33a03c17341a3fd93f22f7a0a30b65aab4",
+    "system-architect": "3d6c894f89c93466eb7f23b019048ba61ad01ad9e0501a6f8d21e602f8d8864c",
+    "technical-writer": "06eb72075b6fc30378a1199abeed4ec2d6ff532ce31c38f41d6573760e611ed9",
+    "troubleshoot-analyst": "b1c6249ec7b7f9ab2eace44783c84fae769fcbec8f80108f6168c35560505e2f",
+    "workflow-reviser": "809017050aeb5dacd58be051561e1658e8b15df0591a40d683209689823e9e30",
+}
+
+
+def _body_sha256(text: str) -> str:
+    return hashlib.sha256(_split(text)[1].encode()).hexdigest()
+
+
+def test_every_agent_file_has_a_body_pin_and_every_pin_a_file() -> None:
+    files = set(_agent_names(_AGENT_DIRS["src"]))
+    pins = set(_BODY_SHA256)
+    assert files == pins, (
+        f"unpinned agents: {sorted(files - pins)}; pins without a file: "
+        f"{sorted(pins - files)}; {_OWNER_YES}"
+    )
+
+
+@pytest.mark.parametrize("name", sorted(_BODY_SHA256))
+def test_agent_body_is_unchanged(name: str) -> None:
+    text = _read("src", name)
+    assert text is not None, f"src/superclaude/agents/{name}.md is missing"
+    assert _body_sha256(text) == _BODY_SHA256[name], (
+        f"{name}: the agent body changed; {_OWNER_YES}"
+    )
+
+
+def test_body_pin_detects_a_one_character_edit() -> None:
+    assert _body_sha256(_SAMPLE) != _body_sha256(_SAMPLE.replace("body", "bodz"))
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
