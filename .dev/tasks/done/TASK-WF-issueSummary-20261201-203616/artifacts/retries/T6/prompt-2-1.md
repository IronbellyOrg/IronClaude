bd86e99709e057ccc8432bb1d02df17f8e76bbd4
Review one task for spec compliance.

Task brief: ## Task 6: Add ISSUE-STANDARD.md

Depends on: Task 5

Create `src/superclaude/core/ISSUE-STANDARD.md` from the Standard code block of comment 3 (4,687 characters) with the judge's changes of comment 10 section 7 applied: a Priority line (one line for each of Urgent, High, Medium and Low) after the TL;DR; the bridge phrase `N/A: not known: <what was searched>` with the sentence "Priority, the plan and Done when are never N/A"; "who needs it" in the TL;DR; optional hours with no Complexity word; an ordered Steps item labelled "a proposal until the owner answers"; "a test that fails without the change" in Done when; the sentence "nothing is posted, pushed or merged without the owner's typed go in chat"; the four Priority levels written into the file itself. Add `ISSUE-STANDARD.md` to `KNOWN_CORE_FILES` in `src/superclaude/cli/install_core.py` (the frozenset at the top of the file, kept in alphabetical order). The file ends with `<!-- issue-template: standard -->` as its last non-empty line and names the markers `sc:issue:claim` and `sc:issue:accuracy-check` only as bare words inside a "never write" sentence.

Acceptance criteria:
- T6.AC1: `uv run pytest tests/cli/test_how_we_work_install.py tests/cli/test_issue_body_templates.py -q` passes, including `test_known_core_set_matches_shipped` with the new name.
- T6.AC2: A new test asserts the file's last non-empty line is `<!-- issue-template: standard -->`, that it contains no `<!-- sc:issue:`, "clickup", "SuperClaude-Org", "SuperClaude_Framework" or "IronbellyOrg", that it has the four Priority level words, and that it contains "a test that fails without the change".
- T6.AC3: `install_core.install_core_files` copies the file byte for byte (extend the shipped-and-installed test's name list to cover it).
- T6.AC4: A fresh subagent fills the Standard template from a sample case into `./artifacts/t6-blind-fill-standard.md`, keeps every heading, fills Priority, the plan and Done when, and leaves the marker as the last line.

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
Start sha: bd86e99709e057ccc8432bb1d02df17f8e76bbd4
Diff against the start snapshot: 
diff --git a/src/superclaude/core/ISSUE-STANDARD.md b/src/superclaude/core/ISSUE-STANDARD.md
new file mode 100644
index 000000000..57e72c038
--- /dev/null
+++ b/src/superclaude/core/ISSUE-STANDARD.md
@@ -0,0 +1,77 @@
+<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess and never delete a part. Priority, the plan and Done when are never N/A. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (the factors and the tier table are in ~/.claude/ISSUE-TIERS.md). Never write the literal markers sc:issue:claim or sc:issue:accuracy-check in a comment. -->
+
+## [HUMAN]
+
+**TL;DR.** <REQUIRED. Three sentences in plain English: what is wrong or needed and who needs it, **what the reader is asked to do** (bold it), and what is built so far or what is not changing.>
+
+**Priority.** <REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:>
+- Urgent: data loss, a security exposure, or a broken release or gate with no workaround.
+- High: a documented command or gate fails, or other work is blocked.
+- Medium: degraded behaviour with a workaround, or a planned feature.
+- Low: cosmetic, wording or docs only.
+
+**Decisions: <n> open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do. Write "N/A: no open decision" instead of the table when there is none.
+
+| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
+|---|---|---|---|---|
+| D1 | <REQUIRED. The question in one plain sentence.> | `D1-a`: <option>. `D1-b`: <option>. `D1-c`: leave it as it is. | `D1-a`, because <reason> (<authority label>) | OPEN or ANSWERED (<date>, <the owner's words>). <"N/A: no dependency", or "moot unless D<m> is D<m>-a"> |
+
+*Written <date> by <who>.*
+
+## [/HUMAN]
+
+## [AGENT]
+
+**Tags.** VERIFIED (read the line or ran the read-only command beside it, <date and time, UTC>), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.
+
+**Goals and non-goals.**
+
+- G1: <REQUIRED. A goal in one line.>
+- N1: <REQUIRED. What not to do here, in one line, or "N/A: none".>
+
+**Facts** (re-run the command; add "volatile" to the tag when it can change within hours).
+
+| ID | Fact | Tag | Re-check (read-only) |
+|---|---|---|---|
+| F1 | <REQUIRED. One checkable statement.> | VERIFIED | `<command with the exact path or URL>` |
+
+## What was tried
+
+- **Tried and wrong.** <REQUIRED. What was tried, why it failed, with its tag; or "N/A: nothing tried".>
+- **Rejected.** <OPTIONAL. An idea ruled out, with one checkable reason; or "N/A: none".>
+- **Proposed.** <REQUIRED. The change in one bullet and its size. Add "Drawback:" (one sentence) and "Rollback:" (how to undo it, or "N/A: nothing changed yet"). Add "Effort:" in hours of active work if you know it (OPTIONAL; "N/A: not known: <what was searched>").>
+- **Steps (a proposal until the owner answers).** <REQUIRED. The ordered steps to do the work, one per line as "Step 1: ...", each with the files or components it touches.>
+
+## Relevant files and links
+
+- Repo: <owner/repo>. Base branch: <branch>. Allowed files: <REQUIRED. Exact repo-relative paths, or "N/A: no file changes">; keep the diff under <n> changed lines.
+- <path or link>: <OPTIONAL, repeat. What it is for here, and what must not be edited.>
+- Related issues and pull requests: <#number with its state and how it overlaps, or "N/A: none">.
+
+## Done when
+
+- [ ] <REQUIRED. A checkable condition with the command that proves it: `<command>`.>
+- [ ] <REQUIRED. Name a test that fails without the change and passes with it: `<command>`, or "N/A: no automated test fits, and the manual check is: <what to run and what a pass looks like>".>
+- [ ] <Tests, lint and sync pass: `<command>`. Only the allowed files changed: `git diff --cached --name-only`.>
+- [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/<owner/repo>/pull/`.
+
+## Pick-up note
+
+You are coming in blind. <REQUIRED. What is built and what is not, in one sentence.> Your first output is a recommendation to the owner (<login>) on the open decisions, in plain English, with evidence from "What was tried". Change no file until the owner answers in chat. Do not redo the investigation; re-verify only what you rely on.
+
+**Re-check first** (read-only; if an output differs from the fact list, say so and stop).
+
+1. `<command>`: <expected output, or what a changed output means>
+
+**Forbidden, and stop and ask the owner when:**
+
+- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
+- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
+- <OPTIONAL. Case bans: commands not to run, files not to edit, sessions not to touch; or "N/A: none".>
+- No secrets, tokens or personal data in the body, a diff or a comment.
+
+**Not verified (do not state as facts).** <REQUIRED. The list, matching the UNVERIFIED tags, or "N/A: all claims verified".>
+
+## [/AGENT]
+
+<!-- issue-template: standard -->

diff --git a/src/superclaude/cli/install_core.py b/src/superclaude/cli/install_core.py
index e81088342..937ad0f3d 100644
--- a/src/superclaude/cli/install_core.py
+++ b/src/superclaude/cli/install_core.py
@@ -22,6 +22,7 @@ KNOWN_CORE_FILES = frozenset(
         "HOW-WE-WORK.md",
         "ISSUE-BACKLOG.md",
         "ISSUE-HANDOFF.md",
+        "ISSUE-STANDARD.md",
         "PRINCIPLES.md",
         "RESEARCH_CONFIG.md",
         "RULES.md",

diff --git a/tests/cli/test_issue_body_templates.py b/tests/cli/test_issue_body_templates.py
index 6db4a8931..f287ab5eb 100644
--- a/tests/cli/test_issue_body_templates.py
+++ b/tests/cli/test_issue_body_templates.py
@@ -95,6 +95,47 @@ def test_the_two_lite_stubs_differ_only_in_their_last_section():
     assert backlog.split("## Pick-up note")[0] == handoff.split("## Who it is for")[0]
 
 
+# The new tier files (issue 921): each is a core file that ends with its neutral marker.
+_NEW_FILES = {
+    "ISSUE-STANDARD.md": "<!-- issue-template: standard -->",
+}
+
+
+@pytest.mark.parametrize("name", sorted(_NEW_FILES))
+def test_new_tier_file_is_shipped_installed_and_ends_with_its_marker(name, tmp_path):
+    assert name in install_core.list_core_files()
+    assert name in install_core.KNOWN_CORE_FILES
+    target = tmp_path / ".claude"
+    ok, message = install_core.install_core_files(target_path=target, force=False)
+    assert ok, message
+    assert (target / name).read_bytes() == (_CORE / name).read_bytes()
+    text = (_CORE / name).read_text(encoding="utf-8")
+    assert _last_nonempty_line(text) == _NEW_FILES[name]
+    assert [bad for bad in _FORBIDDEN_TEXT if bad in text.lower()] == []
+    assert "src/superclaude/" not in text and "/home/" not in text
+
+
+@pytest.mark.parametrize("name", sorted(_NEW_FILES))
+def test_new_tier_file_names_priority_levels_bridge_phrase_and_tiers_file(name):
+    text = (_CORE / name).read_text(encoding="utf-8")
+    for level in _PRIORITY_LEVELS:
+        assert f"\n- {level}: " in text, level
+    assert "N/A: not known: <what was searched>" in text
+    assert "Priority, the plan and Done when are never N/A" in text
+    assert "who needs it" in text
+    assert "~/.claude/ISSUE-TIERS.md" in text
+    assert "typed go in chat" in text
+
+
+def test_standard_file_has_a_proposal_steps_item_and_a_failing_test_check():
+    text = (_CORE / "ISSUE-STANDARD.md").read_text(encoding="utf-8")
+    assert "(a proposal until the owner answers)" in text
+    assert "a test that fails without the change" in text
+    assert "Complexity" not in text  # Complexity is a GitHub field set from the depth
+    for heading in ("## [HUMAN]", "## [AGENT]", "## Done when", "## Pick-up note"):
+        assert heading in text, heading
+
+
 def test_claude_md_has_exactly_one_issue_rule_line():
     all_lines = _CLAUDE.read_text(encoding="utf-8").splitlines()
     hits = [i for i, line in enumerate(all_lines) if "gh issue create" in line]


Codegraph context: index_state: fresh; checked_at: 2026-12-01T20:41:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (same dependents as the first review). ~/.claude/ISSUE-TIERS.md is written by Task 8, so it does not exist yet by plan. Evidence: ./artifacts/t6-blind-fill-standard.md. Test run after the fix: 81 passed.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/core/ISSUE-STANDARD.md b/src/superclaude/core/ISSUE-STANDARD.md
index c2551c793..57e72c038 100644
--- a/src/superclaude/core/ISSUE-STANDARD.md
+++ b/src/superclaude/core/ISSUE-STANDARD.md
@@ -51,7 +51,7 @@
 ## Done when
 
 - [ ] <REQUIRED. A checkable condition with the command that proves it: `<command>`.>
-- [ ] <REQUIRED. A test that fails without the change and passes with it: `<command>`, or "N/A: no automated test fits, and the manual check is: <what to run and what a pass looks like>".>
+- [ ] <REQUIRED. Name a test that fails without the change and passes with it: `<command>`, or "N/A: no automated test fits, and the manual check is: <what to run and what a pass looks like>".>
 - [ ] <Tests, lint and sync pass: `<command>`. Only the allowed files changed: `git diff --cached --name-only`.>
 - [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/<owner/repo>/pull/`.
 
diff --git a/tests/cli/test_issue_body_templates.py b/tests/cli/test_issue_body_templates.py
index af29ac1f4..f287ab5eb 100644
--- a/tests/cli/test_issue_body_templates.py
+++ b/tests/cli/test_issue_body_templates.py
@@ -130,7 +130,7 @@ def test_new_tier_file_names_priority_levels_bridge_phrase_and_tiers_file(name):
 def test_standard_file_has_a_proposal_steps_item_and_a_failing_test_check():
     text = (_CORE / "ISSUE-STANDARD.md").read_text(encoding="utf-8")
     assert "(a proposal until the owner answers)" in text
-    assert "A test that fails without the change" in text
+    assert "a test that fails without the change" in text
     assert "Complexity" not in text  # Complexity is a GitHub field set from the depth
     for heading in ("## [HUMAN]", "## [AGENT]", "## Done when", "## Pick-up note"):
         assert heading in text, heading
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T6.AC2 at=src/superclaude/core/ISSUE-STANDARD.md:87 anchor="it contains \"a test that fails without the change\"" chk=y,n,n,n family=ac2-literal-phrase fix=reword the Done-when placeholder so the lowercase string appears, and change the assertion at tests/cli/test_issue_body_templates.py:168 to the lowercase string covers="it contains \"a test that fails without the change\"" first=A1 origin=new: The file carries only the capitalised "A test that fails without the change", and the test asserts that capitalised form. The AC literal lowercase string is neither in the file nor in the test. The miss is only in case.
Saved-probe re-check hit locations (may be empty): src/superclaude/core/ISSUE-STANDARD.md:54:- [ ] <REQUIRED. Name a test that fails without the change and passes with it: `<command>`, or "N/A: no automated test fits, and the manual check is: <what to run and what a pass looks like>".>
tests/cli/test_issue_body_templates.py:133:    assert "a test that fails without the change" in text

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
