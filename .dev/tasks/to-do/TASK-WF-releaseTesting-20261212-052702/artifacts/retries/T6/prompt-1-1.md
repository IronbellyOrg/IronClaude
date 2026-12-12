d789118f659bc504f9cb092ba3f102f6c58d29d3
Review one task for spec compliance.

Task brief: ## Task 6: Write the record and result templates

Depends on: Task 5

Covers D6.4, D9.1 and the `next:` decision of the packaging design. Create `templates/record.md` (first line `<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->` and the fenced block of D9.1: scorecard, commit, version, rows, coverage, passes, findings, follow_up, waivers, fixes, verdict, reasons, owner_decision, decided_by, decided_at) and `templates/result.md` (the fixed result block printed last by the skill; its key set ends with `next:`, which is `/sc:release X.Y.Z` after a line `RECORD ok` and otherwise `none`). Add one key-set test to `tests/skills/test_release_testing_templates.py` that reads both templates and pins their keys, including the closing key `next:`.

Acceptance criteria:
- The key-set test fails if `next:` is removed from the result template or is not its last key.
- The record template's keys equal the keys D9.1 lists (asserted).

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: d789118f659bc504f9cb092ba3f102f6c58d29d3
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/record.md b/src/superclaude/skills/sc-release-testing-protocol/templates/record.md
new file mode 100644
index 000000000..369c0c122
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/record.md
@@ -0,0 +1,19 @@
+<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->
+
+```
+scorecard: v1
+commit: {{COMMIT}}
+version: {{VERSION}}
+rows: {{ROWS}}
+coverage: {{COVERAGE}}
+passes: {{PASSES}}
+findings: {{FINDINGS}}
+follow_up: {{FOLLOW_UP}}
+waivers: {{WAIVERS}}
+fixes: {{FIXES}}
+verdict: {{VERDICT}}
+reasons: {{REASONS}}
+owner_decision: {{OWNER_DECISION}}
+decided_by: {{DECIDED_BY}}
+decided_at: {{DECIDED_AT}}
+```
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/result.md b/src/superclaude/skills/sc-release-testing-protocol/templates/result.md
new file mode 100644
index 000000000..793ca30a5
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/result.md
@@ -0,0 +1,17 @@
+<!-- stub: copy the block below, replace every {{SLOT}} with its value, and print the one filled block last; every key stays, none is added, and next is always the last key. next is /sc:release X.Y.Z only after a line RECORD ok, otherwise none. -->
+
+```
+status: {{STATUS}}
+candidate: {{CANDIDATE}}
+parent: {{PARENT}}
+promotion_pr: {{PROMOTION_PR}}
+passes: {{PASSES}}
+rows: {{ROWS}}
+verdict: {{VERDICT}}
+owner_decision: {{OWNER_DECISION}}
+record_check: {{RECORD_CHECK}}
+human_open: {{HUMAN_OPEN}}
+escalations: {{ESCALATIONS}}
+stop: {{STOP}}
+next: {{NEXT}}
+```
diff --git a/tests/skills/test_release_testing_templates.py b/tests/skills/test_release_testing_templates.py
index c4bb92268..02f4c2c9b 100644
--- a/tests/skills/test_release_testing_templates.py
+++ b/tests/skills/test_release_testing_templates.py
@@ -1,9 +1,13 @@
-"""Tests for the two issue body templates of the sc-release-testing-protocol skill.
+"""Tests for the templates of the sc-release-testing-protocol skill.
 
 The headings are read from the issue skill's create template at test time, so no
 heading list is copied here: a later change to that template fails these tests until
 ``parent-body.md`` and ``test-body.md`` follow it. ``template_problems`` is the one
 check; the second test runs it on a damaged copy and expects it to fail.
+
+The key sets of ``record.md`` and ``result.md`` are pinned from the fenced block of
+each file against a hard-coded list; ``key_problems`` is the check, and the result
+block must end with the key ``next``.
 """
 
 from __future__ import annotations
@@ -96,3 +100,93 @@ def test_check_fails_when_a_heading_is_removed(name, create_headings, tmp_path):
     ]
     copy.write_text("\n".join(damaged) + "\n", encoding="utf-8")
     assert template_problems(copy.read_text(encoding="utf-8"), create_headings, marker)
+
+
+# Keys of the record in design paragraph D9.1, in order.
+RECORD_KEYS = [
+    "scorecard",
+    "commit",
+    "version",
+    "rows",
+    "coverage",
+    "passes",
+    "findings",
+    "follow_up",
+    "waivers",
+    "fixes",
+    "verdict",
+    "reasons",
+    "owner_decision",
+    "decided_by",
+    "decided_at",
+]
+# Keys of the fixed result block; the design names only the last one, next.
+RESULT_KEYS = [
+    "status",
+    "candidate",
+    "parent",
+    "promotion_pr",
+    "passes",
+    "rows",
+    "verdict",
+    "owner_decision",
+    "record_check",
+    "human_open",
+    "escalations",
+    "stop",
+    "next",
+]
+RECORD_FIRST_LINE = (
+    "<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->"
+)
+
+
+def block_keys(text: str) -> list[str]:
+    """Keys (text before the first colon) of the lines in the first fenced block."""
+    keys, inside = [], False
+    for line in text.splitlines():
+        if line.startswith("```"):
+            if inside:
+                break
+            inside = True
+        elif inside and ":" in line:
+            keys.append(line.split(":", 1)[0])
+    return keys
+
+
+def key_problems(text: str, expected: list[str], last: str | None = None) -> list[str]:
+    """Return what is wrong with a template's key set; an empty list means it is right."""
+    keys = block_keys(text)
+    problems = []
+    if keys != expected:
+        problems.append(f"keys differ from the design: {keys}")
+    if last is not None and (not keys or keys[-1] != last):
+        problems.append(f"the last key is not {last}")
+    return problems
+
+
+def test_record_template_keys_equal_the_design_list():
+    text = (TEMPLATES / "record.md").read_text(encoding="utf-8")
+    assert text.splitlines()[0] == RECORD_FIRST_LINE
+    assert key_problems(text, RECORD_KEYS) == []
+
+
+def test_result_template_keys_end_with_next():
+    text = (TEMPLATES / "result.md").read_text(encoding="utf-8")
+    assert key_problems(text, RESULT_KEYS, last="next") == []
+
+
+@pytest.mark.parametrize("damage", ["drop", "move"])
+def test_key_check_fails_when_next_is_removed_or_not_last(damage, tmp_path):
+    source = TEMPLATES / "result.md"
+    copy = tmp_path / source.name
+    copy.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
+    assert key_problems(copy.read_text(encoding="utf-8"), RESULT_KEYS, "next") == []
+    lines = copy.read_text(encoding="utf-8").splitlines()
+    at = next(i for i, ln in enumerate(lines) if ln.startswith("next:"))
+    nxt = lines.pop(at)
+    if damage == "move":
+        lines.insert(at - 1, nxt)
+    copy.write_text("\n".join(lines) + "\n", encoding="utf-8")
+    problems = key_problems(copy.read_text(encoding="utf-8"), RESULT_KEYS, "next")
+    assert any("last key is not next" in p for p in problems)

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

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
