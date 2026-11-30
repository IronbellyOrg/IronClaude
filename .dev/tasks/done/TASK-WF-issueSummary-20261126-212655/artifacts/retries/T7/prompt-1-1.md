1550410205f08c44f7e9b0aba660585c25ef434b
Review one task for spec compliance.

Task brief: (Task 7 of the plan; AC ids T7.AC1, T7.AC2, ... in order of the Acceptance criteria list)
## Task 7: Add the implement stage to the claim command and skill flags

Depends on: Task 2

Edit `src/superclaude/commands/issue.md`: the `argument-hint` (line 9), the `--stage` row of the Options table (line 45) and the STOP rule at line 62 accept `implement` as a fifth value (`research`, `spec`, `plan`, `implement`, `debug`) and say that `implement` runs `/sc:implement` on the issue's existing tasklist. Make the matching flag text edits in `src/superclaude/skills/sc-issue-protocol/SKILL.md` (found with a search for `research|spec|plan|debug`). Update `tests/commands/test_issue_command.py` (the prompt tests at lines 131 and 152 and the stage-value assertions) and `tests/skills/test_issue_protocol.py`.

Acceptance criteria:
- `/sc:issue --claim 9 --pipeline full --stage implement` parses; `--stage implement` with `--create` still stops with `E-CLAIM-ONLY-FLAG`; an unknown stage lists the five allowed values.
- The `argument-hint`, the Options table and the STOP list name the same five values; `tests/commands/test_issue_command.py` and `tests/skills/test_issue_protocol.py` pass.

Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: 1550410205f08c44f7e9b0aba660585c25ef434b
Diff against the start snapshot:
diff --git a/src/superclaude/commands/issue.md b/src/superclaude/commands/issue.md
index 03a9a88a7..31345886b 100644
--- a/src/superclaude/commands/issue.md
+++ b/src/superclaude/commands/issue.md
@@ -6,7 +6,7 @@ category: workflow
 complexity: advanced
 mcp-servers: [litellm, auggie, codegraph]
 personas: [analyzer]
-argument-hint: "--claim <number|url> [--pipeline worktree|full|none] [--submit] [--stage research|spec|plan|debug] | --create \"<description>\" [--depth quick|standard|deep] [--mode feature|bug] [--type <type>]"
+argument-hint: "--claim <number|url> [--pipeline worktree|full|none] [--submit] [--stage research|spec|plan|implement|debug] | --create \"<description>\" [--depth quick|standard|deep] [--mode feature|bug] [--type <type>]"
 ---
 
 # /sc:issue: GitHub Issue Claim and Create
@@ -42,7 +42,7 @@ Explicit only: the user types `/sc:issue --claim ...` or `/sc:issue --create ...
 | `--type` | create | chosen by a worker when omitted | `cicd`, `command`, `skill`, `agent`, `hook`, `cli`, `core`, `docs`, `tests`, `install`, `other` | Area of the change; a feature in `tests` gets the issue type Test, otherwise the area is recorded in `flags.md`; no label is applied for it |
 | `--pipeline` | claim | `full` or `worktree`, picked from the issue | `worktree`, `full`, `none` | How far the launched agent goes. Omitted means the level is picked from the issue: a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree` (the rule is in the skill, `refs/claim.md`). `worktree` and `full` create the worktree and launch an agent; `none` creates no worktree and launches no agent |
 | `--submit` | claim | off | no value | Only with `--pipeline full` (an explicit `--pipeline full` is still required): the agent also commits, pushes a feature branch to `origin` and runs `/sc:pr-submit --monitor 3`. Never merges |
-| `--stage` | claim | none (the recommended chain) | `research`, `spec`, `plan`, `debug` | The Project Status the issue is in; the issue watcher sends it. Step 1 of the next steps becomes that stage's command, and the claim skips `/sc:recommend` (`recommend.md` says so; without `--stage` the claim still runs it) (`/sc:research`, `/sc:design` or `/sc:brainstorm`, `/sc:workflow`, `/sc:troubleshoot`; `--fix` only with `--pipeline full`). Valid with every `--pipeline` value; the launched agent's last step is writing `.dev/issues/<N>/result.md` |
+| `--stage` | claim | none (the recommended chain) | `research`, `spec`, `plan`, `implement`, `debug` | The Project Status the issue is in; the issue watcher sends it. Step 1 of the next steps becomes that stage's command, and the claim skips `/sc:recommend` (`recommend.md` says so; without `--stage` the claim still runs it) (`/sc:research`, `/sc:design` or `/sc:brainstorm`, `/sc:workflow`, `/sc:implement` on the issue's existing tasklist, `/sc:troubleshoot`; `--fix` only with `--pipeline full`). Valid with every `--pipeline` value; the launched agent's last step is writing `.dev/issues/<N>/result.md` |
 
 There is no repository option (the repo is always `origin`), no dry-run option and no preview option.
 
@@ -59,7 +59,7 @@ A person who types `--claim` with no `--pipeline` gets the picked level, and an
 - A `--pipeline` value that is not `worktree`, `full` or `none`, or `--pipeline` with no value: STOP and list those three values.
 - `--submit` with a value, without `--pipeline full`, or with no `--pipeline`: STOP `E-SUBMIT-NEEDS-FULL` ("--submit needs --pipeline full").
 - `--stage` together with `--create`: STOP `E-CLAIM-ONLY-FLAG` ("--stage applies to --claim only").
-- A `--stage` value that is not `research`, `spec`, `plan` or `debug`, or `--stage` with no value: STOP and list those four values.
+- A `--stage` value that is not `research`, `spec`, `plan`, `implement` or `debug`, or `--stage` with no value: STOP and list those five values.
 
 ## Examples
 
diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index a0e35e22c..efa00c585 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -14,7 +14,7 @@ mcp-servers: [litellm, auggie, codegraph]
 
 Two modes, chosen by the command (`~/.claude/commands/sc/issue.md`), which has already validated the flags:
 
-- **`--claim <number|url>`**: assign an existing issue of the origin repo to the current user on GitHub and, when one exists, on its ClickUp task; check whether the issue text is still accurate; write a summary cheatsheet and the next-step prompt; post two marked comments; then, unless `--pipeline none` (which creates no worktree, launches no agent and ends after the comments), create or reuse the Orca worktree `issue-<N>`, copy `.dev/issues/<N>/` into it and launch one agent there at the level `--pipeline` names: `worktree` plans and waits for approval, `full` also implements without a commit or a push, `full` with `--submit` also commits, pushes a feature branch and opens a PR through `/sc:pr-submit --monitor 3`. With no `--pipeline` the claim picks `full` or `worktree` from the issue (the rule is in `refs/claim.md`, Wave 5). Nothing ever merges. With `--stage research|spec|plan|debug` (the watcher's prompt carries it, one stage per Project Status) the first step of `next-steps.md` is that stage's command and the launch prompt names it; the launched agent's last step is writing `.dev/issues/<N>/result.md` (three lines: `outcome`, `artifacts`, `pull_request`), because only the coordinator writes to an issue, a label or a Project. This skill never runs a step of `next-steps.md` itself (B2).
+- **`--claim <number|url>`**: assign an existing issue of the origin repo to the current user on GitHub and, when one exists, on its ClickUp task; check whether the issue text is still accurate; write a summary cheatsheet and the next-step prompt; post two marked comments; then, unless `--pipeline none` (which creates no worktree, launches no agent and ends after the comments), create or reuse the Orca worktree `issue-<N>`, copy `.dev/issues/<N>/` into it and launch one agent there at the level `--pipeline` names: `worktree` plans and waits for approval, `full` also implements without a commit or a push, `full` with `--submit` also commits, pushes a feature branch and opens a PR through `/sc:pr-submit --monitor 3`. With no `--pipeline` the claim picks `full` or `worktree` from the issue (the rule is in `refs/claim.md`, Wave 5). Nothing ever merges. With `--stage research|spec|plan|implement|debug` (the watcher's prompt carries it, one stage per Project Status; `implement` runs `/sc:implement` on the issue's existing tasklist) the first step of `next-steps.md` is that stage's command and the launch prompt names it; the launched agent's last step is writing `.dev/issues/<N>/result.md` (three lines: `outcome`, `artifacts`, `pull_request`), because only the coordinator writes to an issue, a label or a Project. This skill never runs a step of `next-steps.md` itself (B2).
 - **`--create "<description>"`**: turn a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label, and post it. GitHub only: no ClickUp task and no self-assignment (B6).
 
 For issues filed through `/sc:issue --create`, its four templates replace the `ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md` instruction of rule 10 in the distributed `CLAUDE.md`; rule 10 itself is unchanged and still governs issues filed without `/sc:issue`.
diff --git a/tests/commands/test_issue_command.py b/tests/commands/test_issue_command.py
index 456d916ce..00c0d17a7 100644
--- a/tests/commands/test_issue_command.py
+++ b/tests/commands/test_issue_command.py
@@ -96,14 +96,17 @@ def test_st1_options_table_lists_exactly_the_eight_flags():
     )
 
 
-STAGES = ["research", "spec", "plan", "debug"]
+STAGES = ["research", "spec", "plan", "implement", "debug"]
 
 
-def test_r23_stage_option_is_claim_only_with_the_four_stages():
+def test_r23_stage_option_is_claim_only_with_the_five_stages():
     row = _options_rows()["--stage"]
     assert row[1] == "claim"
     assert re.findall(r"`([a-z]+)`", row[3]) == STAGES
-    assert "--stage research|spec|plan|debug" in _frontmatter()["argument-hint"]
+    assert (
+        "--stage research|spec|plan|implement|debug" in _frontmatter()["argument-hint"]
+    )
+    assert "`/sc:implement` on the issue's existing tasklist" in row[4]
 
 
 def test_r23_stage_stop_rules_follow_the_submit_rule():
@@ -116,6 +119,9 @@ def test_r23_stage_stop_rules_follow_the_submit_rule():
     assert submit < stage_create < stage_value
     assert "`--stage` together with `--create`: STOP `E-CLAIM-ONLY-FLAG`" in rules
     assert "with no value" in rules[stage_value:]
+    value_line = rules[stage_value:].splitlines()[0]
+    assert re.findall(r"`([a-z]+)`", value_line) == STAGES
+    assert "those five values" in value_line
 
 
 @pytest.mark.parametrize("stage", STAGES)
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 44c705f6f..534cbd694 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -1180,6 +1180,13 @@ def test_stage_claim_skips_recommend_and_plain_claim_keeps_it():
     assert "a `--stage` claim never calls it" in claim
 
 
+def test_the_skill_flag_text_lists_the_five_stages_with_implement():
+    skill = _text(SKILL)
+    assert "`--stage research|spec|plan|implement|debug`" in skill
+    assert "`implement` runs `/sc:implement` on the issue's existing tasklist" in skill
+    assert "--stage research|spec|plan|debug" not in skill
+
+
 # --- the blocked-by check of the claim (issue 848) ------------------------------------
 # Static tests of the written contract in the skill text. They do not show that a live
 # model follows it.

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents listed in the Q2b section below, if any.
Q2b (Grep floor): dependents outside the diff: scripts/orca_worktree.py STAGES (Task 9), refs/claim.md, templates/next-steps.md, refs/chains.md (Task 8) still list four stages by design; later tasks own them.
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
