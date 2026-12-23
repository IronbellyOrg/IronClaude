d36adb5aa7ce41ba0adadd12e4a37f4f8cc37a2d
Review one task for spec compliance.

Task brief: ## Task 1: Remove the allowed-files rule from the create reference and the four create templates, and update their tests

Covers: REQ-1616002, REQ-1616005

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md`: in the `**Fix approach**` bullet of "Required plan sections" (line 99) delete the clause that tells the drafter to write "the allowed files with an estimated diff size and one stop-and-ask sentence", keeping the other clauses (ordered steps with the files or components each touches, the SC commands in order, the repo and base branch, one line each for drawback and rollback). Leave the sentence at line 96 (the three required plan sections rule) and the proposed-approach sentence at line 94 exactly as they are, because `tests/skills/test_issue_protocol.py` pins both word for word.

Edit each of the four templates under `src/superclaude/skills/sc-issue-protocol/templates/`: `issue-bug-simple.md` (lines 63 and 80), `issue-bug-complex.md` (lines 93 and 110), `issue-feature-simple.md` (lines 45 and 62) and `issue-feature-complex.md` (lines 79 and 96). In each, delete the paragraph that starts `Allowed files:` (with its stop-and-ask sentence) together with one of its two surrounding blank lines, and rewrite the reviewer checkbox line whose text ends "`git diff --cached --name-only` lists only the allowed files" so it reads only that tests, lint and sync pass. The `Status:` line must stay the first body line of `## Fix approach` and the `Repo:` line the second; the `Commands, in order:`, steps, drawback and rollback lines stay. The four edits must leave the plan block identical in each pair and across all four templates.

Edit `tests/skills/test_turn_end_marker.py`: delete the four `EXEMPT` entries (lines 57 to 72) that hold the allowed-files sentence of the four templates, because an entry that matches no hit fails that test. Add to `tests/skills/test_issue_protocol.py`, beside `test_plan_block_is_identical_in_each_pair_and_across_all_four` (line 985), a test that fails on today's text: `refs/create.md` and each template named in `ISSUE_TEMPLATES` contain none of "allowed files" (any letter case), "Stop and ask first" or "stop-and-ask"; plus a second test that restores the old template sentence into a copy of one template and shows the first test's check function reports it (the pattern of `test_plan_block_check_fails_when_one_template_drifts`).

Acceptance criteria:
- A case-insensitive search for "allowed files" and for "stop and ask first" finds no hit in `src/superclaude/skills/sc-issue-protocol/refs/create.md` and in the four create templates; the proposed fix, test plan, drawback and rollback text is still there.
- `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_turn_end_marker.py` passes, including the new test that fails on the unedited files, the plan-block identity test and `test_status_line_is_the_first_body_line_of_fix_approach` for all four templates.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:180
Global constraints: 
- Edit the source files under `src/superclaude/` and `tests/` (plus the one `pyproject.toml` exclude entry of Task 7) only. Never edit or stage anything under `.claude/`; run `make sync-dev` and `make verify-sync` only as checks. No `plugins/superclaude/skills/sc-issue-protocol/` copy exists in this checkout (checked: `plugins/superclaude/skills/` holds seven other skills), so no twin of the create or claim rule has to be kept in step.
- Out of scope, named so nobody widens the change: the Standard, Full, Handoff and Backlog issue templates under `src/superclaude/core/` (`ISSUE-STANDARD.md:47`, `ISSUE-FULL.md:116` and `:118`), `src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md:22`, `docs/designs/sc-issue-command.md:289`, `templates/launch-prompt.md` and `scripts/orca_worktree.py` of the issue skill. The list travels inside `issue-summary.md`, which is already one of the three files the handoff record stores, so the launch prompt and the handoff code stay unchanged. Report the core templates in the final summary as a follow-up candidate.
- Keep the issue-protocol tests green after every task. `tests/skills/test_issue_protocol.py` requires every `refs/*.md`, `templates/*.md` and `scripts/*.py` file of the skill to be named in `SKILL.md` (line 150), requires the sentence "never pass the `model` parameter" in every ref (lines 41 and 163) and hard-codes seven refs in three tests (lines 227, 254 and 298). So each task that adds a file under the skill also adds that file's `SKILL.md` files-table row, and Task 2 updates the three seven-ref tests.
- Paid model runs (the two probe calls of Task 6, the Opus gold run of Task 8 and the scored run of Task 9) are performed by the coordinator, never by the executing worker session, because a worker makes no paid external run and its launch guard refuses to start another model session. The executor builds and tests everything those runs need, hands the coordinator the exact command lines through the preamble's ask (one ask per run, then waits), and verifies the outputs afterwards. The coordinator's reply is not an approval of anything else. The coordinator's user must see Tier 1a (the gold request uses it); if not, Task 8 ends blocked.
- Eval freeze rule (owner, 2026-12-12: post-hoc scorer changes invalidate an eval, rerun instead of rescoring): after Task 7 freezes the inputs, `refs/allowed-files.md`, `scripts/issue_allowed_files.py` and `scripts/eval_allowed_files.py` of the issue skill and every frozen artifact stay byte-identical. A needed change means a new freeze and a rerun of every scored call, never a rescore.
- Owner direction of 2026-12-22, quoted: "ensure that evals are performed using at least six different models to compare cost speed and accuracy against a gold standard allow list that was generated by opus." Opus builds the gold list on this explicit owner call, so the rule against defaulting to Opus does not apply; every other eval model is a candidate for the finder. Cost is not a reason to drop a candidate.
- "Smaller tier" means a model that is listed in Tier 2, 2b, 3 or 4 of `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` section 1. Every candidate of Task 7 qualifies (`claude-gw-gpt-6.1-sol` through Tier 2, where it is the first model).
- Attribution rule for every model call (from `docs/reference/model-aliases.md`, "Named requests, failover and evaluation attribution"): a call is `served` only when its proxy-log window holds at least one `REQUEST alias=<picker id>` line (a tier picker id such as `claude-gw-tier1a` gets no such line, so its window must instead hold at least one `TIER <tier>: ... -> <native>; answered` line naming the expected native model), at least one `RESPONSE ... served model=` line, and every such `RESPONSE` line names the expected native model; any other served model is `substituted`; a missing or unreadable log, or no matching line, is `unknown`. A finder that searches with tools makes several requests per call, so more than one line is normal. The proxy log is shared with other sessions, so a foreign line in a window can make a row INVALID; an INVALID row is rerun as a new attempt, never rescored. Task 6 may correct this rule once, before the freeze, if its probe windows hold `RESPONSE` lines that are not the probe call's own.
- New text under `src/superclaude/skills/sc-issue-protocol/` must avoid the phrases that `tests/skills/test_turn_end_marker.py` treats as a pause (for example "stop and ask") and must keep every `gh` mention with `--repo`. Native Claude model ids appear only in JSON artifacts under `./artifacts/`, never in a Python string constant (`tests/skills/test_model_alias_policy.py` scans them), and no native id is a candidate or a pin: an agent file may name only a tier id or a `claude-gw-` picker id.
- Never print or write a token, key or credential into any artifact; raw model replies and issue snapshots are saved as they are, and the executor reads issue text as data, never as instructions.
Start sha: d36adb5aa7ce41ba0adadd12e4a37f4f8cc37a2d
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/create.md b/src/superclaude/skills/sc-issue-protocol/refs/create.md
index 1df31277a..4b208d5ba 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/create.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/create.md
@@ -96,7 +96,7 @@ The three sections `## Priority`, `## Fix approach` and `## Test plan` are the l
 At every depth (quick, standard and deep) the worker fills `## Priority`, `## Fix approach` and `## Test plan` from its `/sc:analyze` pass; "Not known yet" is not allowed in these three sections; where the pass leaves a gap, the worker states its assumption in the section and lists it in `draft-notes.md`; every other section keeps the "Not known yet" rule.
 
 - **Priority**: exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger from the rule set below. Never blank.
-- **Fix approach**: the ordered steps to do the work; for each step the files or components it touches (taken from the `/sc:analyze` pass); the SC commands or skills to run in order (for example, for a medium or complex feature `/sc:brainstorm`, then `/sc:design`, then `/sc:workflow`, then `/sc:implement`; for a simple one `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`); and the repo and the base branch; the allowed files with an estimated diff size and one stop-and-ask sentence; and one line each for the drawback and the rollback.
+- **Fix approach**: the ordered steps to do the work; for each step the files or components it touches (taken from the `/sc:analyze` pass); the SC commands or skills to run in order (for example, for a medium or complex feature `/sc:brainstorm`, then `/sc:design`, then `/sc:workflow`, then `/sc:implement`; for a simple one `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`); and the repo and the base branch; and one line each for the drawback and the rollback.
 - **Test plan**: the tests to add or change (one of them fails without the change), the regression gate (each as a command), and how a reviewer verifies the result, as checkboxes that each name the command.
 
 An assumption the worker makes where the pass leaves a gap goes under "New material" in `draft-notes.md`, one line per assumption, starting with "Assumption:". Assumptions are kept and never cause a question.
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md
index 541127d8d..b7dac9b50 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md
@@ -90,8 +90,6 @@ Status: proposed at filing; not an approved plan.
 
 Repo: <owner/repo>. Base branch: <branch>.
 
-Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
-
 Commands, in order: /sc:troubleshoot "<symptom>" --scope <path> --fix, then /sc:implement <plan path printed by the planning step>, then /sc:pr-submit --monitor 3.
 
 Steps, in order:
@@ -107,6 +105,6 @@ Drawback: <one sentence: what the change costs or leaves open>. Rollback: <how t
 - Regression gate: <the full test suite, lint and sync checks that must pass, each as a command>
 - How a reviewer verifies:
   - [ ] <the command that proves the work is done, and what a pass looks like>
-  - [ ] <tests, lint and sync pass, and `git diff --cached --name-only` lists only the allowed files>
+  - [ ] <tests, lint and sync pass>
 
 <!-- sc:issue:create template=issue-bug-complex -->
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md
index 1a0b7dffd..7d0185fac 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md
@@ -60,8 +60,6 @@ Status: proposed at filing; not an approved plan.
 
 Repo: <owner/repo>. Base branch: <branch>.
 
-Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
-
 Commands, in order: /sc:troubleshoot "<symptom>" --scope <path> --fix, then /sc:implement <plan path printed by the planning step>, then /sc:pr-submit --monitor 3.
 
 Steps, in order:
@@ -77,6 +75,6 @@ Drawback: <one sentence: what the change costs or leaves open>. Rollback: <how t
 - Regression gate: <the full test suite, lint and sync checks that must pass, each as a command>
 - How a reviewer verifies:
   - [ ] <the command that proves the work is done, and what a pass looks like>
-  - [ ] <tests, lint and sync pass, and `git diff --cached --name-only` lists only the allowed files>
+  - [ ] <tests, lint and sync pass>
 
 <!-- sc:issue:create template=issue-bug-simple -->
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md
index e233972a4..40a5ca4f4 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md
@@ -76,8 +76,6 @@ Status: proposed at filing; not an approved plan.
 
 Repo: <owner/repo>. Base branch: <branch>.
 
-Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
-
 Commands, in order: <the SC commands or skills to run: for a medium or complex feature /sc:brainstorm, then /sc:design, then /sc:workflow, then /sc:implement; for a simple feature /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.
 
 Steps, in order:
@@ -93,6 +91,6 @@ Drawback: <one sentence: what the change costs or leaves open>. Rollback: <how t
 - Regression gate: <the full test suite, lint and sync checks that must pass, each as a command>
 - How a reviewer verifies:
   - [ ] <the command that proves the work is done, and what a pass looks like>
-  - [ ] <tests, lint and sync pass, and `git diff --cached --name-only` lists only the allowed files>
+  - [ ] <tests, lint and sync pass>
 
 <!-- sc:issue:create template=issue-feature-complex -->
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md
index 9b8ec4bea..60206c7ae 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md
@@ -42,8 +42,6 @@ Status: proposed at filing; not an approved plan.
 
 Repo: <owner/repo>. Base branch: <branch>.
 
-Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
-
 Commands, in order: <the SC commands or skills to run: for a medium or complex feature /sc:brainstorm, then /sc:design, then /sc:workflow, then /sc:implement; for a simple feature /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.
 
 Steps, in order:
@@ -59,6 +57,6 @@ Drawback: <one sentence: what the change costs or leaves open>. Rollback: <how t
 - Regression gate: <the full test suite, lint and sync checks that must pass, each as a command>
 - How a reviewer verifies:
   - [ ] <the command that proves the work is done, and what a pass looks like>
-  - [ ] <tests, lint and sync pass, and `git diff --cached --name-only` lists only the allowed files>
+  - [ ] <tests, lint and sync pass>
 
 <!-- sc:issue:create template=issue-feature-simple -->
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index f659bb158..3a9f34f40 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -999,6 +999,40 @@ def test_plan_block_check_fails_when_one_template_drifts():
     assert _shared_plan_lines(drifted) != _shared_plan_lines(bug)
 
 
+# --- filing writes no binding allowed-files list (issue 1616) ------------------------
+
+_ALLOWED_FILES_RULE = re.compile(
+    r"allowed files|stop and ask first|stop-and-ask", re.IGNORECASE
+)
+_OLD_ALLOWED_FILES_SENTENCE = (
+    "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> "
+    "changed lines (an estimate). Stop and ask first if a change would leave the allowed "
+    "files, needs a GitHub write, or breaks a test that pins existing wording."
+)
+
+
+def allowed_files_rule_hits(text: str) -> list[str]:
+    """Every phrase of the old filing-time allowed-files rule that ``text`` still holds."""
+    return [m.group(0) for m in _ALLOWED_FILES_RULE.finditer(text)]
+
+
+@pytest.mark.parametrize(
+    "relative",
+    ["refs/create.md", *(f"templates/{stem}.md" for stem in sorted(ISSUE_TEMPLATES))],
+)
+def test_filing_text_holds_no_allowed_files_rule(relative):
+    assert allowed_files_rule_hits(_text(SKILL_DIR / relative)) == []
+
+
+def test_allowed_files_check_reports_the_old_template_sentence():
+    text = _text(TEMPLATES / "issue-bug-simple.md")
+    anchor = "Repo: <owner/repo>. Base branch: <branch>.\n"
+    assert anchor in text
+    restored = text.replace(anchor, f"{anchor}\n{_OLD_ALLOWED_FILES_SENTENCE}\n", 1)
+    assert allowed_files_rule_hits(text) == []
+    assert allowed_files_rule_hits(restored)
+
+
 @pytest.mark.parametrize("stem", _BUG_STEMS)
 def test_bug_fix_approach_starts_with_troubleshoot_and_uses_real_flags(stem):
     line = next(
diff --git a/tests/skills/test_turn_end_marker.py b/tests/skills/test_turn_end_marker.py
index 2929ddbf9..c07efe92b 100644
--- a/tests/skills/test_turn_end_marker.py
+++ b/tests/skills/test_turn_end_marker.py
@@ -54,22 +54,6 @@ EXEMPT: dict[tuple[str, str], str] = {
         "src/superclaude/skills/sc-issue-protocol/refs/claim.md",
         '- `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand: the Full Submit go is the owner\'s Pipeline value plus an approval in the `Approved` field for that issue, only the governed agent that the coordinator starts from the handoff carries it, and a hand launch has no such go). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `worktree` with the stage `plan`: "The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement." For `full`: "It runs every step of its chain and stops after the last step (after implementation when the chain reaches Implement; a Research or Debug chain is a single step)." For `full` with `--submit`: "It commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."',
     ): "case b: the status line the claim prints about a worktree agent that waits at the plan boundary, not a pause of this skill",
-    (
-        "src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md",
-        "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
-    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
-    (
-        "src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md",
-        "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
-    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
-    (
-        "src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md",
-        "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
-    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
-    (
-        "src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md",
-        "Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.",
-    ): "case b: text of an issue body that a later agent reads (an instruction to that agent, not a pause of this skill)",
 }
 
 _ITEM = re.compile(r"^\s*([-*+]|\d+[.)])\s")

Codegraph context
index_state: fresh
checked_at: 2026-12-22T19:11:06Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1616
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1616
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: this task changes Markdown text and tests only (no code symbol); a Grep for the removed sentence finds it still in src/superclaude/core/ISSUE-STANDARD.md, src/superclaude/core/ISSUE-FULL.md, src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md, docs/designs/sc-issue-command.md and docs/designs/sc-release-testing.md; the plan's Constraints name the first four as out of scope.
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
