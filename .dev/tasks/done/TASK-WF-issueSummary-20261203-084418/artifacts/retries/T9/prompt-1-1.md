2f26bdf333b55fbed5ffe488be79ac49f52ebecf
Review one task for spec compliance.

Task brief: 
T9 (source plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-084418/TASK-WF-issueSummary-20261203-084418.md)
Task 9: Put the new skill in the dual-surface lookup test and sync the dev copies

Depends on: Task 3

Edit `tests/skills/test_primitive_dual_surface_lookup.py`: add a test that every `~/.claude/skills/<name>/` path in `sc-coordinator-protocol/SKILL.md` and `src/superclaude/commands/coordinator.md` has its project `.claude/skills/<name>/` twin named in the same line, using the same regex style as `_ADV_PROJECT`. Then run `make sync-dev` so `.claude/` carries the new skill and command (gitignored; never stage them) and `make verify-sync` to confirm the copies match.

Acceptance criteria:
T9.AC1: `uv run pytest tests/skills/test_primitive_dual_surface_lookup.py -v` passes and fails if the project path is dropped from either file.
T9.AC2: `make verify-sync` exits 0, and `git status --short` shows no path under `.claude/` as staged.
Global constraints: 
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`; never stage anything under `.claude/` (the project rule in CLAUDE.md). Skill and command text uses installed paths only (`~/.claude/skills/sc-coordinator-protocol/...`, with the project `.claude/skills/...` copy named second); no `src/superclaude/` path appears in them.
- This item is the skeleton. Wave bodies belong to later items: wave 0 (load Orca's orchestration guide) to issue 785, the per-step verb column to issue 787, the blocks inside `SKILL.md` to issues 783 and 784, ref text to issues 786, 788 to 795 and 799 to 801. Each ref therefore holds only its heading, a one-line purpose, its commands, its template, its ending check and a line naming the owning issue, and is declared as scaffolding in its own text. No ref may carry a rule copied from the removed design text.
- Wave rules the skeleton must not contradict (SPEC FR-01, SEC-01, FR-35, OD-7, SEC-11): an assignment is not the trigger, no standing merge or close, a hand-back needs re-approval, no interrupt, no tag or publish. Wave names are labels taken from the plan flow in SPEC lines 140 to 158 and the S04 rows; later items may rename them with the table test still passing.
- Activation lives in the command file, not in `SKILL.md` (the issue's premise was wrong: no `SKILL.md` has an Activation heading, 25 command files do). The "Activation section" requirement is met by `commands/coordinator.md`, and the glossary line of decision D08 stays with that command.
- The command takes no flags in this item. The flags of SPEC FR-24 (`--wake`, `--hourly`, `--resume`, `--take`, `--sub`) arrive with their own items.
- The runtime kill-and-restart test of stub-first files (S04-F10 done-when, SPEC S15a) needs a running coordinator and is out of scope; this item makes the templates stub-first and tests that statically.
Start sha: 2f26bdf333b55fbed5ffe488be79ac49f52ebecf
Diff against the start snapshot: 
diff --git a/tests/skills/test_primitive_dual_surface_lookup.py b/tests/skills/test_primitive_dual_surface_lookup.py
index 5395cc663..d29eb046a 100644
--- a/tests/skills/test_primitive_dual_surface_lookup.py
+++ b/tests/skills/test_primitive_dual_surface_lookup.py
@@ -43,3 +43,39 @@ def test_persona_check_accepts_both_surfaces():
         re.search(r"(?<!~/)\.claude/agents/<persona>\.md", line)
         and "~/.claude/agents/<persona>.md" in line
     )
+
+
+_HOME_SKILL = re.compile(r"~/\.claude/skills/([a-z0-9-]+)/")
+_COORDINATOR_SITES = [
+    _SKILLS / "sc-coordinator-protocol" / "SKILL.md",
+    _SKILLS.parent / "commands" / "coordinator.md",
+]
+
+
+def _home_only_skill_lines(text: str) -> list[str]:
+    """Lines that name an installed skill path without its project `.claude/skills/<name>/` twin."""
+    bad = []
+    for line in text.splitlines():
+        for name in _HOME_SKILL.findall(line):
+            if not re.search(rf"(?<!~/)\.claude/skills/{re.escape(name)}/", line):
+                bad.append(line.strip())
+    return bad
+
+
+def test_coordinator_skill_and_command_name_both_surfaces_of_every_skill_path():
+    for path in _COORDINATOR_SITES:
+        text = path.read_text(encoding="utf-8")
+        assert _HOME_SKILL.search(text), (
+            f"{path.name}: expected an installed skill path"
+        )
+        assert _home_only_skill_lines(text) == [], f"{path.name}: home-only skill path"
+
+
+def test_a_home_only_skill_path_is_caught():
+    line = "Read `~/.claude/skills/sc-coordinator-protocol/SKILL.md` first."
+    assert _home_only_skill_lines(line) == [line]
+    both = (
+        line
+        + " The project `.claude/skills/sc-coordinator-protocol/SKILL.md` copy serves a dev checkout."
+    )
+    assert _home_only_skill_lines(both) == []

Evidence for the sync step: the package file ./artifacts/t9-test.log holds the sync and verify-sync output (verify-sync rc=0); nothing is staged (staged-count=0). The synced dev copies are ignored by the repository, so they are not in the diff above.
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
