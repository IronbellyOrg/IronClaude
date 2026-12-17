c4fe22ebc8d4012816c2ac834fd45ea44de2a889
Review one task for spec compliance.

Task brief: ## Task 5: Write the issue body templates

Depends on: Task 4

Covers D4.4. Create `templates/parent-body.md` and `templates/test-body.md` in the skill folder. Each has the 11 headings of `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md` in order (including the full heading `Components Affected (from /sc:analyze)`), filled with the cells D4.4 lists, the two visible lines `Runner:` and `Safety:` above the first heading for a row body, then the row (or candidate) marker and last the closing marker `<!-- sc:issue:create template=issue-feature-simple -->`. The body carries no commit sha. Slot syntax is the single-brace placeholders the closeout templates use. Add `tests/skills/test_release_testing_templates.py` with the heading test: it reads the headings from the create template in the repo and asserts both templates have them in order and end with both markers.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_templates.py -q` passes and fails when a heading is removed from a template copy (asserted on a temporary copy).
- The budgets of the design are kept (parent body 20 lines, test body 36 lines).

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: c4fe22ebc8d4012816c2ac834fd45ea44de2a889
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md b/src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md
new file mode 100644
index 000000000..50cdb2fb0
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md
@@ -0,0 +1,20 @@
+## Feature Summary
+Release candidate {{COMMIT}} (a development commit), promoted to {{STAGING}} for testing. This issue is the lock and the state of the run; its sub-issues are the test rows.
+## Problem Statement
+## User Story
+## Proposed Solution
+Run `/sc:release-testing`: it files one test issue per catalogue row, runs them, and posts the Release Candidate Record here.
+## Acceptance Criteria
+- [ ] Every row is PASS or has a recorded owner waiver, and no Blocking finding is open.
+- [ ] The record is posted with verdict PASS and the owner's GO, and `record.sh check` prints `RECORD ok`.
+## Out of Scope
+## Components Affected (from `/sc:analyze`)
+## Related Issues/PRs
+## Priority
+High: the release is blocked until this candidate is tested.
+## Fix approach
+## Test plan
+- [ ] The newest comment is the record; it names the staging head and the status of every row.
+{{ASSIGNEES}}
+<!-- sc:release-testing candidate X={{COMMIT}} -->
+<!-- sc:issue:create template=issue-feature-simple -->
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md b/src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md
new file mode 100644
index 000000000..f6c8de887
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md
@@ -0,0 +1,28 @@
+Runner: {{RUNNER}}
+Safety: {{SAFETY}}
+## Feature Summary
+{{CHECK}}: one regression check of the release candidate, run on one commit.
+## Problem Statement
+What breaks for users if this check is missing: {{COVERS}}.
+## User Story
+As the release owner I want this check so that the go or no-go rests on evidence.
+## Proposed Solution
+Run the step file `{{STEPS}}` ({{TIERS}}) where it says, in a throwaway HOME; read its hazards first.
+## Acceptance Criteria
+{{CRITERIA}}
+## Out of Scope
+Test only the commit named in the evidence line; never use the real HOME; push, merge and tag nothing; write nothing to the upstream repository.
+## Components Affected (from `/sc:analyze`)
+Covers: {{COVERS}}. Paths: {{PATHS}}.
+## Related Issues/PRs
+Parent: #{{PARENT}}. Promotion pull request: #{{PROMOTION_PR}}; no search is run.
+## Priority
+{{PRIORITY}}: {{PRIORITY_REASON}}
+## Fix approach
+Status: proposed at filing; not an approved plan. Repo: {{REPO}}. Base branch: {{STAGING}}. Allowed files: none, a row edits nothing.
+Commands: run `{{STEPS}}`. Step: on a FAIL file a bug issue (the fix loop in `refs/run.md` of the skill). Drawback: one run of the row. Rollback: none, it only reads.
+## Test plan
+- Tests to run: {{TESTS}}
+- How a reviewer verifies: [ ] the `RESULT` line is PASS and each `FINDING` follows the evidence form and rubric of `refs/run.md`.
+<!-- sc:release-testing row={{ROW}} parent={{PARENT}} -->
+<!-- sc:issue:create template=issue-feature-simple -->
diff --git a/tests/skills/test_release_testing_templates.py b/tests/skills/test_release_testing_templates.py
new file mode 100644
index 000000000..c4bb92268
--- /dev/null
+++ b/tests/skills/test_release_testing_templates.py
@@ -0,0 +1,98 @@
+"""Tests for the two issue body templates of the sc-release-testing-protocol skill.
+
+The headings are read from the issue skill's create template at test time, so no
+heading list is copied here: a later change to that template fails these tests until
+``parent-body.md`` and ``test-body.md`` follow it. ``template_problems`` is the one
+check; the second test runs it on a damaged copy and expects it to fail.
+"""
+
+from __future__ import annotations
+
+import re
+from pathlib import Path
+
+import pytest
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SKILLS = REPO_ROOT / "src" / "superclaude" / "skills"
+CREATE_TEMPLATE = SKILLS / "sc-issue-protocol" / "templates" / "issue-feature-simple.md"
+TEMPLATES = SKILLS / "sc-release-testing-protocol" / "templates"
+
+CLOSING_MARKER = "<!-- sc:issue:create template=issue-feature-simple -->"
+SHA_40 = re.compile(r"\b[0-9a-fA-F]{40}\b")
+
+# name -> (file, line budget, regex of the line just above the closing marker)
+BODIES = {
+    "parent": (
+        TEMPLATES / "parent-body.md",
+        20,
+        r"<!-- sc:release-testing candidate X=\{\{COMMIT\}\} -->",
+    ),
+    "test": (
+        TEMPLATES / "test-body.md",
+        36,
+        r"<!-- sc:release-testing row=\{\{ROW\}\} parent=\{\{PARENT\}\} -->",
+    ),
+}
+
+
+def headings_of(text: str) -> list[str]:
+    return [line for line in text.splitlines() if line.startswith("## ")]
+
+
+def template_problems(text: str, expected: list[str], marker: str) -> list[str]:
+    """Return what is wrong with a body template; an empty list means it is right."""
+    problems = []
+    if headings_of(text) != expected:
+        problems.append("headings differ from the create template or are out of order")
+    lines = [line for line in text.splitlines() if line.strip()]
+    if not lines or lines[-1] != CLOSING_MARKER:
+        problems.append("the last non-empty line is not the closing marker")
+    if len(lines) < 2 or not re.fullmatch(marker, lines[-2]):
+        problems.append(
+            "the line above the closing marker is not the row or candidate marker"
+        )
+    if SHA_40.search(text):
+        problems.append("a 40-hex commit sha is in the template")
+    return problems
+
+
+@pytest.fixture(scope="module")
+def create_headings() -> list[str]:
+    headings = headings_of(CREATE_TEMPLATE.read_text(encoding="utf-8"))
+    assert len(headings) == 11
+    return headings
+
+
+@pytest.mark.parametrize("name", sorted(BODIES))
+def test_body_template_keeps_the_create_headings_and_markers(name, create_headings):
+    path, budget, marker = BODIES[name]
+    text = path.read_text(encoding="utf-8")
+    assert template_problems(text, create_headings, marker) == []
+    assert len(text.splitlines()) <= budget
+
+
+def test_test_body_has_runner_and_safety_above_the_first_heading():
+    lines = BODIES["test"][0].read_text(encoding="utf-8").splitlines()
+    first = next(i for i, line in enumerate(lines) if line.startswith("## "))
+    above = lines[:first]
+    assert any(line.startswith("Runner:") for line in above)
+    assert any(line.startswith("Safety:") for line in above)
+
+
+@pytest.mark.parametrize("name", sorted(BODIES))
+def test_check_fails_when_a_heading_is_removed(name, create_headings, tmp_path):
+    path, _, marker = BODIES[name]
+    copy = tmp_path / path.name
+    copy.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
+    assert (
+        template_problems(copy.read_text(encoding="utf-8"), create_headings, marker)
+        == []
+    )
+    damaged = [
+        ln
+        for ln in copy.read_text(encoding="utf-8").splitlines()
+        if ln != create_headings[6]
+    ]
+    copy.write_text("\n".join(damaged) + "\n", encoding="utf-8")
+    assert template_problems(copy.read_text(encoding="utf-8"), create_headings, marker)

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md b/src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md
index 349a539c1..f6c8de887 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md
@@ -15,7 +15,7 @@ Test only the commit named in the evidence line; never use the real HOME; push,
 ## Components Affected (from `/sc:analyze`)
 Covers: {{COVERS}}. Paths: {{PATHS}}.
 ## Related Issues/PRs
-Parent: #{{PARENT}}. The promotion pull request is named in the parent; no search is run.
+Parent: #{{PARENT}}. Promotion pull request: #{{PROMOTION_PR}}; no search is run.
 ## Priority
 {{PRIORITY}}: {{PRIORITY_REASON}}
 ## Fix approach

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md:18 anchor="filled with the cells D4.4 lists" chk=n,n,n,y family=d44-cell-related fix=add a slot such as {{PROMOTION_PR}} to the Related line and drop the sentence "The promotion pull request is named in the parent" covers="filled with the cells D4.4 lists" first=A1 origin=new: the row's Related Issues/PRs cell does not name the promotion pull request that D4.4 lists (design.md:132); orchestrator read D4.4 and the template line and confirmed

Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md:18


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
