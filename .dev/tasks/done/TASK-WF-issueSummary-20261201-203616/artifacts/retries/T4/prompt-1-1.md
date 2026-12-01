186d4b303bfc647d1020c5ab3109e87a6cd6b53d
Review one task for spec compliance.

Task brief: ## Task 4: Update the template pins in tests and the design doc

Depends on: Task 2, Task 3

In `tests/skills/test_issue_protocol.py` update `_BUG_SIMPLE_BODY` and `BUG_COMPLEX` (around lines 48 to 73) so the simple bug heading list gains `Root Cause (from /sc:analyze)` and `Acceptance Criteria` in the positions the new template uses, and `BUG_COMPLEX` is that list plus only its added block (no "For Development Team (Root Cause Analysis)"). Update the feature heading lists and the plan-block checks (around lines 746 to 845) for any heading the new feature texts changed. Add new tests: the plan block is byte-identical in all four templates; both bug templates name `/sc:troubleshoot` and every `--flag` they use exists in `src/superclaude/commands/troubleshoot.md`; the first "Tests to add or change" item of both bug templates asks for a test that fails today. In `docs/designs/sc-issue-command.md` update the section table (around lines 281 to 288, bug rows at 283 and 284) and the note on the plan block to list the new headings and say the plan block now carries allowed files with a diff estimate, a stop-and-ask sentence, drawback and rollback.

Acceptance criteria:
- T4.AC1: `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py tests/skills/test_issue_estimate_filter.py -q` passes, and the new tests fail when one plan-block character is changed in one template (try it once, then undo it).
- T4.AC2: `docs/designs/sc-issue-command.md` section table matches the four template heading lists in the tests (Grep for "Root Cause Analysis" in that file finds no remaining claim about a complex-only root-cause heading).
- T4.AC3: `tests/skills/fixtures/issue_create/issue-*.json` fixtures still load in the existing tests (the fixtures and `scripts/estimate_filter.py` are not edited).

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- The "Decided for this work" section of `./source.md` is the agreed spec; nothing in it waits for an owner answer. Where the summary says Recommendation, follow it.
- The final texts of the four `/sc:issue` templates and the base texts of the new family live in comments of GitHub issue 921, not on disk. Read them with `gh issue view 921 --repo IronbellyOrg/IronClaude --json comments --jq '.comments[<n minus 1>].body'` (comment n of the thread is array index n minus 1): comments 1 to 4 are Full part 1, Full part 2, Standard and Lite (each inside a four-backtick markdown fence); comments 6 to 9 are bug simple, bug complex, feature simple and feature complex; comment 10 is the judge review (section 7 lists the changes to apply to the new family); comment 11 is the five bug gaps; comment 12 is the tier rule. This is a read-only GitHub call. Never post, edit or label anything on GitHub.
- Edit only under `src/superclaude/`, `tests/`, `docs/` and `CHANGELOG.md`. Never edit `~/.claude/`, never hand-edit or stage anything under `.claude/` (git-ignored; `make sync-dev` regenerates it), and add no plugin copy of any issue file (`tests/cli/test_issue_body_templates.py` forbids one).
- Leave untouched: the sentence at `src/superclaude/skills/sc-issue-protocol/refs/create.md:82` (pinned byte for byte by `tests/skills/test_issue_worker_agents.py:34-40` and `tests/skills/test_issue_protocol.py:837`), the template table rows of `src/superclaude/skills/sc-issue-protocol/SKILL.md`, the three `src/superclaude/agents/issue-worker-t{1,2,3}.md` files, the Priority rule set table in `refs/create.md`, and `scripts/estimate_filter.py`.
- Out of scope: any scoring script or code that reads the complexity framework (issue 923 and its consumers), unifying the two unknown-value phrases (`Not known yet` in the `/sc:issue` templates, `N/A: <reason>` in the new family), and editing worker agents.
- No new core file may name the upstream repo, the fork repo, `clickup`, or contain `<!-- sc:issue:` in any form. Repo names in the templates are placeholders such as `<owner/repo>`.
- Find lines by text, not by number: PRs 966, 967, 968 and 1017 moved lines in `SKILL.md`, `commands/issue.md`, `refs/create.md` and `docs/designs/sc-issue-command.md`.
- Run Python through `uv run` only.
Start sha: 186d4b303bfc647d1020c5ab3109e87a6cd6b53d
Diff against the start snapshot: 
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index c4fba2477..8e6a6a818 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -50,10 +50,12 @@ _BUG_SIMPLE_BODY = [
     "Environment (OS, version)",
     "Current Behavior",
     "Expected Behavior",
+    "Acceptance Criteria",
     "Steps to Reproduce",
     "Impact Assessment (Severity, Blast Radius)",
     "Error Messages",
     "Codebase Context (from `/sc:analyze`)",
+    "Root Cause (from /sc:analyze)",
     "Related Issues",
 ]
 BUG_SIMPLE = _BUG_SIMPLE_BODY + PLAN_SECTIONS
@@ -67,7 +69,6 @@ BUG_COMPLEX = (
         "Logs and Stack Trace",
         "Attempted Solutions",
         "Proposed Solution",
-        "For Development Team (Root Cause Analysis)",
     ]
     + PLAN_SECTIONS
 )
@@ -845,6 +846,108 @@ def test_issue_template_has_no_clickup_text(stem):
     assert "clickup" not in _text(TEMPLATES / f"{stem}.md").lower()
 
 
+# --- the plan block and the bug-template rules (issue 921) ---------------------------
+
+_BUG_STEMS = ["issue-bug-simple", "issue-bug-complex"]
+_FEATURE_STEMS = ["issue-feature-simple", "issue-feature-complex"]
+# The two lines of the plan block that differ on purpose between a bug and a feature.
+_BUG_ONLY_LINE_STARTS = ("Commands, in order:", "- Tests to add or change:")
+
+
+def plan_block(text: str) -> list[str]:
+    """The lines from ``## Priority`` up to the closing marker line."""
+    lines = text.splitlines()
+    start = lines.index("## Priority")
+    end = next(
+        i for i, line in enumerate(lines) if line.startswith("<!-- sc:issue:create")
+    )
+    return lines[start:end]
+
+
+def _shared_plan_lines(block: list[str]) -> list[str]:
+    return [line for line in block if not line.startswith(_BUG_ONLY_LINE_STARTS)]
+
+
+def test_plan_block_is_identical_in_each_pair_and_across_all_four():
+    blocks = {s: plan_block(_text(TEMPLATES / f"{s}.md")) for s in ISSUE_TEMPLATES}
+    assert blocks["issue-bug-simple"] == blocks["issue-bug-complex"]
+    assert blocks["issue-feature-simple"] == blocks["issue-feature-complex"]
+    shared = {s: tuple(_shared_plan_lines(b)) for s, b in blocks.items()}
+    assert len(set(shared.values())) == 1
+
+
+def test_plan_block_check_fails_when_one_template_drifts():
+    bug = plan_block(_text(TEMPLATES / "issue-bug-simple.md"))
+    drifted = [
+        line + " (changed)" if line.startswith("Drawback:") else line for line in bug
+    ]
+    assert drifted != bug
+    assert _shared_plan_lines(drifted) != _shared_plan_lines(bug)
+
+
+@pytest.mark.parametrize("stem", _BUG_STEMS)
+def test_bug_fix_approach_starts_with_troubleshoot_and_uses_real_flags(stem):
+    line = next(
+        x
+        for x in _text(TEMPLATES / f"{stem}.md").splitlines()
+        if x.startswith("Commands, in order:")
+    )
+    assert (
+        line.removeprefix("Commands, in order:").strip().startswith("/sc:troubleshoot ")
+    )
+    missing = []
+    for part in line.removeprefix("Commands, in order:").split(", then "):
+        command = part.strip().split()[0]
+        source = _text(COMMANDS / f"{command.removeprefix('/sc:')}.md")
+        missing.extend(f"{command} {f}" for f in _FLAG.findall(part) if f not in source)
+    assert missing == []
+
+
+@pytest.mark.parametrize("stem", _FEATURE_STEMS)
+def test_feature_commands_line_keeps_the_generic_route(stem):
+    line = next(
+        x
+        for x in _text(TEMPLATES / f"{stem}.md").splitlines()
+        if x.startswith("Commands, in order:")
+    )
+    assert "/sc:workflow" in line and "troubleshoot" not in line
+
+
+@pytest.mark.parametrize("stem", _BUG_STEMS)
+def test_bug_test_plan_asks_for_a_test_that_fails_today(stem):
+    line = next(
+        x
+        for x in _text(TEMPLATES / f"{stem}.md").splitlines()
+        if x.startswith("- Tests to add or change:")
+    )
+    assert "a test that fails on today's code" in line
+    assert "written before the fix" in line
+    assert "a manual check only when no automated test fits" in line
+
+
+@pytest.mark.parametrize("stem", _BUG_STEMS)
+def test_bug_templates_share_root_cause_and_acceptance_criteria(stem):
+    text = _text(TEMPLATES / f"{stem}.md")
+    found = headings(text)
+    assert found.count("Root Cause (from /sc:analyze)") == 1
+    assert "For Development Team (Root Cause Analysis)" not in found
+    assert found[found.index("Expected Behavior") + 1] == "Acceptance Criteria"
+    lines = text.splitlines()
+    body = lines[lines.index("## Acceptance Criteria") + 1 :]
+    assert next(x for x in body if x.strip()).startswith("- [ ] ")
+
+
+@pytest.mark.parametrize("stem", _BUG_STEMS)
+def test_bug_version_line_does_not_assume_this_repo(stem):
+    line = next(
+        x
+        for x in _text(TEMPLATES / f"{stem}.md").splitlines()
+        if x.startswith("- Version:")
+    )
+    assert "SuperClaude" not in line
+    assert "of the repo this bug is in" in line
+
+
 # --- next-step chains -------------------------------------------------------------
 
 

diff --git a/docs/designs/sc-issue-command.md b/docs/designs/sc-issue-command.md
index 39e436fdb..b1130c52d 100644
--- a/docs/designs/sc-issue-command.md
+++ b/docs/designs/sc-issue-command.md
@@ -280,12 +280,12 @@ The four issue-body templates, adapted from GFxAI `.dev/proj_mgmt/clickup-integr
 
 | Template | Sections, in order |
 |---|---|
-| `issue-bug-simple.md` | Bug Summary; Environment (OS, version); Current Behavior; Expected Behavior; Steps to Reproduce; Impact Assessment (Severity, Blast Radius); Error Messages; Codebase Context (from `/sc:analyze`); Related Issues; Priority; Fix approach; Test plan |
-| `issue-bug-complex.md` | all of the simple sections before Priority, plus Frequency; User Impact; Business Impact; Cascading Effects; Logs and Stack Trace; Attempted Solutions; Proposed Solution; For Development Team (Root Cause Analysis); then Priority; Fix approach; Test plan |
+| `issue-bug-simple.md` | Bug Summary; Environment (OS, version); Current Behavior; Expected Behavior; Acceptance Criteria; Steps to Reproduce; Impact Assessment (Severity, Blast Radius); Error Messages; Codebase Context (from `/sc:analyze`); Root Cause (from /sc:analyze); Related Issues; Priority; Fix approach; Test plan |
+| `issue-bug-complex.md` | all of the simple sections before Priority, plus Frequency; User Impact; Business Impact; Cascading Effects; Logs and Stack Trace; Attempted Solutions; Proposed Solution; then Priority; Fix approach; Test plan (the root-cause section is shared with the simple template; the complex template only adds a block) |
 | `issue-feature-simple.md` | Feature Summary; Problem Statement; User Story; Proposed Solution; Acceptance Criteria; Out of Scope; Components Affected (from `/sc:analyze`); Related Issues/PRs; Priority; Fix approach; Test plan |
 | `issue-feature-complex.md` | all of the simple sections before Priority, plus Success Metrics; Architecture Impact; Dependencies; Documentation Needs; Alternatives Considered; Impact Analysis (Blast Radius, Integration Impact); Risks & Mitigation; Effort Estimate (hours) and Complexity; then Priority; Fix approach; Test plan |
 
-The last three sections of all four templates, Priority, Fix approach and Test plan, are not from GFxAI: they are required at every depth so that an issue arrives with its plan already written and whoever picks it up only executes (issue 651). The rules for them are in `refs/create.md`.
+The last three sections of all four templates, Priority, Fix approach and Test plan, are not from GFxAI: they are required at every depth so that an issue arrives with its plan already written and whoever picks it up only executes (issue 651). The rules for them are in `refs/create.md`. The plan block now also carries the allowed files with an estimated diff size and a stop-and-ask sentence, one line each for the drawback and the rollback, and a test plan whose first item fails without the change, with the regression gate as commands and the reviewer's checks as checkboxes that name their command (issue 921). The block is the same in the two bug templates and in the two feature templates; a bug template differs from a feature template in two lines only: its commands start with `/sc:troubleshoot`, and its first test item is a test that fails on today's code. A test pins this in `tests/skills/test_issue_protocol.py`.
 
 Every posted template ends with its hidden marker line (`<!-- sc:issue:claim -->`, `<!-- sc:issue:accuracy-check -->`, `<!-- sc:issue:create-review -->`, `<!-- sc:issue:create template=<name> -->`).
 


Codegraph context: index_state: fresh; checked_at: 2026-12-01T20:41:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: tests/skills/test_issue_protocol.py has no importers beyond pytest; the design doc is prose. Evidence files: ./artifacts/t4-tests.log (pass run) and ./artifacts/t4-mutation.log (one phrase of the plan block changed in issue-feature-simple.md, then restored byte-identical to ./artifacts/t2-comment8.md). Orchestrator note on a plan inconsistency, for you to judge and not to accept on trust: the Task 3 reviewer recorded that the plan says the plan block is byte-identical across all four templates while Task 3 requires the Commands line and the first Tests bullet to differ in the two bug templates; the new test follows the reading identical within each pair and across all four except those two lines, and docs/designs/sc-issue-command.md says so.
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
