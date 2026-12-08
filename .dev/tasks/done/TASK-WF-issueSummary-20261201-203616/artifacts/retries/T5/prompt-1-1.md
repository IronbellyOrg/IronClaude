bd0a810e420d13dad6ca868477069da8fdadee35
Review one task for spec compliance.

Task brief: ## Task 5: Put the Lite body into the two stubs

Replace `src/superclaude/core/ISSUE-BACKLOG.md` with the Lite code block of comment 4 (1,151 characters) with the judge's changes of comment 10 section 7 applied: a Priority line with one line for each of Urgent, High, Medium and Low after the TL;DR; "who needs it" in the TL;DR; the bridge phrase `N/A: not known: <what was searched>` and the sentence "Priority, the plan and Done when are never N/A"; the closing marker `<!-- issue-template: lite -->` as the last non-empty line. Write `src/superclaude/core/ISSUE-HANDOFF.md` with the same body but its last `##` heading "Who it is for" (placeholder: the person or agent this is handed to) instead of "Pick-up note". Each file keeps exactly four `##` headings in the existing order with non-empty text directly under each, so the pin at `tests/cli/test_issue_body_templates.py:38-46` keeps passing unchanged. The file header comment names the tier choice by complexity and scope and points to `ISSUE-TIERS.md` (written in Task 8) for the factors. Do not point at `~/.claude/skills/sc-issue-protocol/refs/create.md`.

Acceptance criteria:
- T5.AC1: `uv run pytest tests/cli/test_issue_body_templates.py -q` passes with `_HEADINGS` unchanged.
- T5.AC2: A new parametrized test in `tests/cli/test_issue_body_templates.py` asserts the last non-empty line of each stub is `<!-- issue-template: lite -->` and that neither stub contains `<!-- sc:issue:`, "clickup", "SuperClaude-Org", "SuperClaude_Framework" or "IronbellyOrg".
- T5.AC3: A fresh subagent fills `ISSUE-HANDOFF.md` from a sample case into `./artifacts/t5-blind-fill-lite.md` with no help, keeps every heading and the marker, and leaves Priority filled.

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
Start sha: bd0a810e420d13dad6ca868477069da8fdadee35
Diff against the start snapshot: 
diff --git a/src/superclaude/core/ISSUE-BACKLOG.md b/src/superclaude/core/ISSUE-BACKLOG.md
index 9bfe6a040..bfb6ea8ce 100644
--- a/src/superclaude/core/ISSUE-BACKLOG.md
+++ b/src/superclaude/core/ISSUE-BACKLOG.md
@@ -1,11 +1,27 @@
+<!-- Lite issue body (a handoff or backlog task with one or a few small decisions). Copy to a temporary file, fill every placeholder (REQUIRED unless it says OPTIONAL) and keep every heading. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess. Priority, the plan and Done when are never N/A. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions: use Lite for simple, low-scope work (the factors and the tier table are in ~/.claude/ISSUE-TIERS.md). -->
+
+**TL;DR.** <REQUIRED. One sentence: what is needed, who needs it, and **what the reader must do**.>
+
+**Priority.** <REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:>
+- Urgent: data loss, a security exposure, or a broken release or gate with no workaround.
+- High: a documented command or gate fails, or other work is blocked.
+- Medium: degraded behaviour with a workaround, or a planned feature.
+- Low: cosmetic, wording or docs only.
+
+| Decision (OPTIONAL) | Options (reply code) | Agent's pick (authority) |
+|---|---|---|
+| D1: <question> | `D1-a` <option>; `D1-b` <option>; `D1-c` leave it | `D1-a` (<Owner answer or Agent-accepted default>) |
+
 ## What was tried
-<what has been tried so far, and what happened>
+<what has been tried so far, and what happened; tag each claim VERIFIED, INFERRED or UNVERIFIED>
 
 ## Relevant files and links
-<paths, links, branches, pull requests>
+<paths, links, branches, pull requests; for each fact you rely on, a read-only command that re-checks it>
 
 ## Done when
-<the condition that means this work is finished>
+- [ ] <the condition that means this work is finished, and the command that proves it>
 
 ## Pick-up note
-<what the next person or agent must know before starting>
+<what the next person or agent must know before starting, and what not to do without the owner's typed go>
+
+<!-- issue-template: lite -->

diff --git a/src/superclaude/core/ISSUE-HANDOFF.md b/src/superclaude/core/ISSUE-HANDOFF.md
index 0f97fe7b6..4ffb758d1 100644
--- a/src/superclaude/core/ISSUE-HANDOFF.md
+++ b/src/superclaude/core/ISSUE-HANDOFF.md
@@ -1,11 +1,27 @@
+<!-- Lite issue body (a handoff or backlog task with one or a few small decisions). Copy to a temporary file, fill every placeholder (REQUIRED unless it says OPTIONAL) and keep every heading. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess. Priority, the plan and Done when are never N/A. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions: use Lite for simple, low-scope work (the factors and the tier table are in ~/.claude/ISSUE-TIERS.md). -->
+
+**TL;DR.** <REQUIRED. One sentence: what is needed, who needs it, and **what the reader must do**.>
+
+**Priority.** <REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:>
+- Urgent: data loss, a security exposure, or a broken release or gate with no workaround.
+- High: a documented command or gate fails, or other work is blocked.
+- Medium: degraded behaviour with a workaround, or a planned feature.
+- Low: cosmetic, wording or docs only.
+
+| Decision (OPTIONAL) | Options (reply code) | Agent's pick (authority) |
+|---|---|---|
+| D1: <question> | `D1-a` <option>; `D1-b` <option>; `D1-c` leave it | `D1-a` (<Owner answer or Agent-accepted default>) |
+
 ## What was tried
-<what has been tried so far, and what happened>
+<what has been tried so far, and what happened; tag each claim VERIFIED, INFERRED or UNVERIFIED>
 
 ## Relevant files and links
-<paths, links, branches, pull requests>
+<paths, links, branches, pull requests; for each fact you rely on, a read-only command that re-checks it>
 
 ## Done when
-<the condition that means this work is finished>
+- [ ] <the condition that means this work is finished, and the command that proves it>
 
 ## Who it is for
-<the person or agent this is handed to>
+<the person or agent this is handed to, what they must know before starting, and what not to do without the owner's typed go>
+
+<!-- issue-template: lite -->

diff --git a/tests/cli/test_issue_body_templates.py b/tests/cli/test_issue_body_templates.py
index 3318ac2aa..6db4a8931 100644
--- a/tests/cli/test_issue_body_templates.py
+++ b/tests/cli/test_issue_body_templates.py
@@ -54,6 +54,47 @@ def test_body_file_names_no_execution_key_or_clickup(name):
     assert "clickup" not in text
 
 
+# Text no issue body file may carry: the watcher marker namespace, ClickUp, a repo name
+# (the files are used in other repositories, so repos are <owner/repo> placeholders).
+_FORBIDDEN_TEXT = (
+    "<!-- sc:issue:",
+    "clickup",
+    "execution key",
+    "superclaude-org",
+    "superclaude_framework",
+    "ironbellyorg",
+)
+_PRIORITY_LEVELS = ("Urgent", "High", "Medium", "Low")
+
+
+def _last_nonempty_line(text: str) -> str:
+    return [line for line in text.splitlines() if line.strip()][-1].strip()
+
+
+@pytest.mark.parametrize("name", sorted(_HEADINGS))
+def test_lite_stub_ends_with_its_marker_and_has_no_forbidden_text(name):
+    text = (_CORE / name).read_text(encoding="utf-8")
+    assert _last_nonempty_line(text) == "<!-- issue-template: lite -->"
+    assert [bad for bad in _FORBIDDEN_TEXT if bad in text.lower()] == []
+
+
+@pytest.mark.parametrize("name", sorted(_HEADINGS))
+def test_lite_stub_carries_priority_levels_and_the_bridge_phrase(name):
+    text = (_CORE / name).read_text(encoding="utf-8")
+    for level in _PRIORITY_LEVELS:
+        assert f"\n- {level}: " in text, level
+    assert "N/A: not known: <what was searched>" in text
+    assert "Priority, the plan and Done when are never N/A" in text
+    assert "who needs it" in text
+    assert "~/.claude/ISSUE-TIERS.md" in text
+
+
+def test_the_two_lite_stubs_differ_only_in_their_last_section():
+    backlog = (_CORE / "ISSUE-BACKLOG.md").read_text(encoding="utf-8")
+    handoff = (_CORE / "ISSUE-HANDOFF.md").read_text(encoding="utf-8")
+    assert backlog.split("## Pick-up note")[0] == handoff.split("## Who it is for")[0]
+
+
 def test_claude_md_has_exactly_one_issue_rule_line():
     all_lines = _CLAUDE.read_text(encoding="utf-8").splitlines()
     hits = [i for i, line in enumerate(all_lines) if "gh issue create" in line]


Codegraph context: index_state: fresh; checked_at: 2026-12-01T20:41:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: dependents of the two stubs are tests/cli/test_issue_body_templates.py, tests/cli/test_how_we_work_install.py (set equality, unchanged), src/superclaude/core/CLAUDE.md rule 10 (Task 9) and src/superclaude/cli/install_core.py (names unchanged). ~/.claude/ISSUE-TIERS.md is named in the stubs and is written by Task 8, so it does not exist yet by plan. Evidence: ./artifacts/t5-blind-fill-lite.md (fill of ISSUE-HANDOFF.md by a fresh agent). Test run: 78 passed for tests/cli/test_issue_body_templates.py, tests/cli/test_how_we_work_install.py and tests/commands/test_issue_command.py.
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
