129bb34ba87e4b5d694358dd27cbb72fab3fe8be
Review one task for spec compliance.

Task brief: 
T6 (source plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-084418/TASK-WF-issueSummary-20261203-084418.md)
Task 6: Add the command tests for the Activation section

Depends on: Task 4

Create `tests/commands/test_coordinator_command.py`, modelled on `tests/commands/test_closeout_command.py` (reuse its `_bullets` and frontmatter helpers by copying them): frontmatter fields; the usage stop comes before `## Activation`; Activation names `> Skill sc:coordinator-protocol`, the do-not-proceed sentence and both skill paths; the command is at most 100 lines; no `src/superclaude/` path; no `Unattended mode` heading and the text says "never a worker"; the Will and Will Not bullets equal the skill's Will Do and Will Not Do bullets; the glossary line is present.

Acceptance criteria:
T6.AC1: `uv run pytest tests/commands/test_coordinator_command.py -v` passes.
T6.AC2: Removing the Activation section or changing one boundary bullet makes a test fail.
Global constraints: 
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`; never stage anything under `.claude/` (the project rule in CLAUDE.md). Skill and command text uses installed paths only (`~/.claude/skills/sc-coordinator-protocol/...`, with the project `.claude/skills/...` copy named second); no `src/superclaude/` path appears in them.
- This item is the skeleton. Wave bodies belong to later items: wave 0 (load Orca's orchestration guide) to issue 785, the per-step verb column to issue 787, the blocks inside `SKILL.md` to issues 783 and 784, ref text to issues 786, 788 to 795 and 799 to 801. Each ref therefore holds only its heading, a one-line purpose, its commands, its template, its ending check and a line naming the owning issue, and is declared as scaffolding in its own text. No ref may carry a rule copied from the removed design text.
- Wave rules the skeleton must not contradict (SPEC FR-01, SEC-01, FR-35, OD-7, SEC-11): an assignment is not the trigger, no standing merge or close, a hand-back needs re-approval, no interrupt, no tag or publish. Wave names are labels taken from the plan flow in SPEC lines 140 to 158 and the S04 rows; later items may rename them with the table test still passing.
- Activation lives in the command file, not in `SKILL.md` (the issue's premise was wrong: no `SKILL.md` has an Activation heading, 25 command files do). The "Activation section" requirement is met by `commands/coordinator.md`, and the glossary line of decision D08 stays with that command.
- The command takes no flags in this item. The flags of SPEC FR-24 (`--wake`, `--hourly`, `--resume`, `--take`, `--sub`) arrive with their own items.
- The runtime kill-and-restart test of stub-first files (S04-F10 done-when, SPEC S15a) needs a running coordinator and is out of scope; this item makes the templates stub-first and tests that statically.
Start sha: 129bb34ba87e4b5d694358dd27cbb72fab3fe8be
Diff against the start snapshot: 
diff --git a/tests/commands/test_coordinator_command.py b/tests/commands/test_coordinator_command.py
new file mode 100644
index 000000000..e30169cd2
--- /dev/null
+++ b/tests/commands/test_coordinator_command.py
@@ -0,0 +1,161 @@
+"""Static tests for the /sc:coordinator command file (issue 782, item C1).
+
+Enforcement type: STATIC (command file text). The Activation section lives in the
+command file, not in the skill's SKILL.md, so these tests read the command.
+Each check is a function of the command and skill text, so a negative test can break
+one thing and assert that the same check raises.
+"""
+
+import re
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parents[2]
+COMMAND = ROOT / "src/superclaude/commands/coordinator.md"
+SKILL = ROOT / "src/superclaude/skills/sc-coordinator-protocol/SKILL.md"
+
+GLOSSARY = (
+    "`Coordinator` is the working branch and worktree of the coordinator, "
+    "`coordinators` is its records branch, and the session is named `COORD-<RepoName>`."
+)
+
+
+def _command() -> str:
+    return COMMAND.read_text(encoding="utf-8")
+
+
+def _skill() -> str:
+    return SKILL.read_text(encoding="utf-8")
+
+
+def _frontmatter(text: str) -> dict:
+    head = text.split("\n---\n", 1)[0]
+    assert head.startswith("---\n")
+    fields = {}
+    for line in head[4:].splitlines():
+        key, _, value = line.partition(":")
+        fields[key.strip()] = value.strip()
+    return fields
+
+
+def _bullets(text: str, start: str, end: str) -> list[str]:
+    block = text.split(start, 1)[1].split(end, 1)[0]
+    return [ln[2:].strip() for ln in block.splitlines() if ln.startswith("- ")]
+
+
+# -- the checks --------------------------------------------------------------------
+
+
+def check_frontmatter(text: str) -> None:
+    fields = _frontmatter(text)
+    assert fields["name"] == "coordinator"
+    assert fields["version"]
+    assert fields["description"]
+    assert fields["category"] == "workflow"
+    assert fields["complexity"]
+    assert "mcp-servers" in fields
+    assert "personas" in fields
+    assert fields["argument-hint"] == '""'
+
+
+def check_usage_stop_before_activation(text: str) -> None:
+    stops = text.index("## STOP rules")
+    assert stops < text.index("## Activation")
+    rules = text[stops : text.index("\n## ", stops + 1)]
+    assert "any argument" in rules
+    assert "usage block" in rules and "no write" in rules
+
+
+def check_activation(text: str) -> None:
+    assert "\n## Activation\n" in text, "the command has no Activation section"
+    activation = text.split("## Activation", 1)[1]
+    assert "> Skill sc:coordinator-protocol" in activation
+    assert (
+        "Do NOT proceed with protocol execution using only this command file"
+        in activation
+    )
+    assert "~/.claude/skills/sc-coordinator-protocol/SKILL.md" in activation
+    assert ".claude/skills/sc-coordinator-protocol/SKILL.md" in activation
+
+
+def check_boundaries(command: str, skill: str) -> None:
+    will = _bullets(command, "**Will:**", "**Will Not:**")
+    will_not = _bullets(command, "**Will Not:**", "## Activation")
+    skill_will = _bullets(skill, "## Will Do", "## Will Not Do")
+    skill_will_not = _bullets(skill, "## Will Not Do", "\n## ")
+    assert will and will_not
+    assert will == skill_will
+    assert will_not == skill_will_not
+
+
+def check_text_rules(text: str) -> None:
+    assert len(text.splitlines()) <= 100
+    assert "src/superclaude/" not in text
+    assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
+    assert "never a worker" in text
+    assert GLOSSARY in text
+
+
+# -- positive tests -----------------------------------------------------------------
+
+
+def test_frontmatter_fields():
+    check_frontmatter(_command())
+
+
+def test_the_usage_stop_comes_before_activation():
+    check_usage_stop_before_activation(_command())
+
+
+def test_activation_names_the_skill_and_both_paths():
+    check_activation(_command())
+
+
+def test_boundaries_match_the_skill_will_do_and_will_not_do():
+    check_boundaries(_command(), _skill())
+
+
+def test_size_paths_unattended_worker_rule_and_glossary():
+    check_text_rules(_command())
+
+
+def test_the_command_takes_no_flags():
+    text = _command()
+    usage = text.split("## Usage", 1)[1].split("\n## ", 1)[0]
+    assert "/sc:coordinator\n" in usage
+    assert "--" not in usage
+
+
+# -- negative tests: break one thing and the check raises -----------------------------
+
+
+def test_removing_the_activation_section_fails():
+    text = _command()
+    broken = (
+        text.split("## Activation", 1)[0]
+        + "## Related Commands"
+        + text.split("## Related Commands", 1)[1]
+    )
+    with pytest.raises(AssertionError):
+        check_activation(broken)
+
+
+def test_changing_one_boundary_bullet_fails():
+    command = _command()
+    will = _bullets(command, "**Will:**", "**Will Not:**")
+    broken = command.replace(will[0], will[0] + " now", 1)
+    with pytest.raises(AssertionError):
+        check_boundaries(broken, _skill())
+
+
+def test_an_unattended_section_or_a_source_path_fails():
+    with pytest.raises(AssertionError):
+        check_text_rules(_command() + "\n## Unattended mode\n")
+    with pytest.raises(AssertionError):
+        check_text_rules(_command() + "\nsrc/superclaude/skills/x\n")
+
+
+def test_a_missing_glossary_line_fails():
+    with pytest.raises(AssertionError):
+        check_text_rules(_command().replace(GLOSSARY, "", 1))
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
