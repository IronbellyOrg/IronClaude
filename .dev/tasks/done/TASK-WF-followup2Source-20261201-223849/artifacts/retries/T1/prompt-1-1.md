748d9f70e5e857e5dd44dec30b12e040c098313b
Review one task for spec compliance.

Task brief: ## Task 1: Unify the simple-bug row and its note in chains.md, with a test

Edit `src/superclaude/skills/sc-issue-protocol/refs/chains.md`. Replace the `Bug, simple` row (line 14) with the row `| Bug, simple | `/model claude-gw-tier2` | 1. `/sc:troubleshoot "<symptom>" --fix --context <S> --scope <scope>` (plan route: after the report it offers to build the `/sc:workflow` package; the user accepts, and it then prints the `/sc:implement` command)<br>2. `/sc:implement <plan path printed by step 1>` |` (plain backticks), which is the `Bug, medium` row of line 15 with the `/model claude-gw-tier2` tier line kept. Replace the note on line 21 with: `- `--depth quick` with `--fix` is a STOP in `/sc:troubleshoot`, so no bug row combines them: the simple bug row runs at the default depth with `--fix`, like the medium row, and plans through `/sc:workflow` before `/sc:implement` (the same route as the Commands line of the two bug templates).` Add one test to `tests/skills/test_issue_protocol.py` directly after `test_feature_simple_row_plans_directly_from_the_summary` (line 1002), using the existing `chain_rows` helper on the text of `chains.md`: each of the rows starting `| Bug, simple |`, `| Bug, medium |` and `| Bug, complex |` contains `--fix` and `/sc:implement <plan path printed by step 1>`, and no row of the table contains both `--depth quick` and `--fix`.

Acceptance criteria:
- T1.AC1: `src/superclaude/skills/sc-issue-protocol/refs/chains.md` has the new `Bug, simple` row exactly as given, with the tier line `/model claude-gw-tier2`, and the new note in place of the old one; the `Bug, medium` and `Bug, complex` rows are byte for byte unchanged.
- T1.AC2: The new test in `tests/skills/test_issue_protocol.py` passes and fails when `--fix` is removed from the simple row or when `--depth quick` is put back into it.
- T1.AC3: `test_every_chain_flag_exists_in_its_command`, `test_brainstorm_steps_have_no_handoff_and_use_default_models`, `test_feature_simple_row_plans_directly_from_the_summary` and `tests/skills/test_issue_worker_agents.py` still pass, and `make sync-dev` then `make verify-sync` report in sync.

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-followup2Source-20261201-223849/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- Edit only `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `docs/designs/sc-issue-command.md`, `tests/skills/test_issue_protocol.py` and `CHANGELOG.md`; run `make sync-dev` after editing; never stage anything under `.claude/` (except `.claude/settings.json`) or `.dev/issues/`.
- No row of the chain table may contain both `--depth quick` and `--fix`.
- Leave the `Bug, medium` and `Bug, complex` rows, the feature rows and the stage chains unchanged.
- Leave `tests/skills/test_issue_worker_agents.py:464` alone unless it fails: it holds a parser-probe string, not a pin on the row.
Start sha: 748d9f70e5e857e5dd44dec30b12e040c098313b
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/chains.md b/src/superclaude/skills/sc-issue-protocol/refs/chains.md
index 8f383e74d..0840066fa 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/chains.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/chains.md
@@ -11,14 +11,14 @@ These are the default rows passed to `/sc:recommend` as the suggested route. `/s
 | Feature, simple | `/model claude-gw-tier2` | 1. `/sc:workflow <S> --depth quick --handoff none`<br>2. `/sc:implement <plan path printed by step 1>` |
 | Feature, medium | `/model claude-gw-tier1b` | 1. `/sc:brainstorm "<topic> @<S>" --blind`<br>2. `/sc:design <brainstorm dir>/merged-requirements.md --type <architecture\|api\|component\|database> --format spec --output <brainstorm dir>/design-spec.md`<br>3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to <brainstorm dir>/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)<br>4. `/sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none`<br>5. `/sc:implement <plan path>` |
 | Feature, complex | `/model claude-gw-tier1b` | 1. `/sc:brainstorm "<topic> @<S>" --depth deep --research deep --codebase --blind`<br>2. `/sc:design <merged-requirements.md> --type <...> --format spec --output <brainstorm dir>/design-spec.md`<br>3. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to <brainstorm dir>/design-spec.md` (project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` when the installed one is missing; on failure print "criteria handoff unchecked" and continue)<br>4. `/sc:workflow <brainstorm dir>/design-spec.md --depth deep --handoff none`<br>5. `/sc:implement <plan path>` |
-| Bug, simple | `/model claude-gw-tier2` | 1. `/sc:troubleshoot "<symptom>" --depth quick --context <S> --scope <scope>`<br>2. `/sc:implement <REPORT.md path printed by step 1>` |
+| Bug, simple | `/model claude-gw-tier2` | 1. `/sc:troubleshoot "<symptom>" --fix --context <S> --scope <scope>` (plan route: after the report it offers to build the `/sc:workflow` package; the user accepts, and it then prints the `/sc:implement` command)<br>2. `/sc:implement <plan path printed by step 1>` |
 | Bug, medium | `/model claude-gw-tier1b` | 1. `/sc:troubleshoot "<symptom>" --fix --context <S> --scope <scope>` (plan route: after the report it offers to build the `/sc:workflow` package; the user accepts, and it then prints the `/sc:implement` command)<br>2. `/sc:implement <plan path printed by step 1>` |
 | Bug, complex | `/model claude-gw-tier1b` | 1. `/sc:troubleshoot "<symptom>" --depth deep --fix --context <S> --scope <scope>` (after the report it offers to build the `/sc:workflow` package; the user accepts, and it then prints the `/sc:implement` command)<br>2. `/sc:implement <plan path printed by step 1>` |
 
 Criteria carry rule. The rows are only a suggestion and `/sc:recommend` makes the final pick, so claim Wave 5 step 2 applies `--output` and the append to every `/sc:design` step of the final `next-steps.md` chain, stage chains included, and the planning step after it reads `<design file>`. When the chain has no brainstorm step, the design file is `.dev/issues/<N>/design-spec.md`. The append replaces any block already in the design file, so a resumed or repeated chain leaves one block. The script lookup is the installed `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first, then the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py`; when neither exists or the script exits non-zero, print "criteria handoff unchecked" and continue. No carry is needed for the simple feature row or the watcher's plan stage, because those plan from the summary itself, which already holds the block. The bug rows plan through `/sc:troubleshoot`, which does not carry the block into its plan yet, so a bug plan has no `REQ-` IDs to cite.
 
 Notes:
-- `--depth quick` with `--fix` is a STOP in `/sc:troubleshoot`, so the simple bug row has no `--fix` and hands the report to `/sc:implement` (issue body: "Hand the output directly off ... /sc:implement").
+- `--depth quick` with `--fix` is a STOP in `/sc:troubleshoot`, so no bug row combines them: the simple bug row runs at the default depth with `--fix`, like the medium row, and plans through `/sc:workflow` before `/sc:implement` (the same route as the Commands line of the two bug templates).
 - `/sc:troubleshoot --depth deep` STOPs on a description under 10 words without `--scope`; the rows always pass `--scope`.
 - The brainstorm model list defaults to `opus,sonnet,haiku`, rotated across proposals, and takes aliases only; the brainstorm rows use these defaults. In a ccsession tier workspace the launcher sets each `ANTHROPIC_DEFAULT_*_MODEL` for a tier the owner may use, so those aliases map to the `tier1a`, `tier1b` and `tier2` picker ids (`claude-gw-` prefix); an alias for a tier the owner may not use keeps its inherited value, and outside a tier workspace the aliases keep Claude Code's meaning (`docs/reference/model-aliases.md`). The session tier itself is pinned by the `/model` line (default D25).
 - `/sc:design --type` is chosen per issue by `/sc:recommend` from the four values the command accepts.

diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 53ade7a14..3388eaf30 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -1010,6 +1010,17 @@ def test_feature_simple_row_plans_directly_from_the_summary():
     assert "`/sc:implement <plan path printed by step 1>`" in row
 
 
+def test_every_bug_row_plans_and_no_row_pairs_quick_depth_with_fix():
+    """Review finding of PR 1044: the simple-bug row must agree with the bug templates' plan route."""
+    rows = chain_rows(_text(REFS / "chains.md"))
+    for label in ("| Bug, simple |", "| Bug, medium |", "| Bug, complex |"):
+        row = next(r for r in rows if r.startswith(label))
+        assert "--fix" in row, label
+        assert "`/sc:implement <plan path printed by step 1>`" in row, label
+    for row in rows:
+        assert not ("--depth quick" in row and "--fix" in row), row
+
+
 def test_default_level_is_full_and_only_worktree_waits_for_a_person():
     skill = _text(SKILL)
     assert "`full` also implements without a commit or a push" in skill

diff --git a/.dev/tasks/to-do/TASK-WF-followup2Source-20261201-223849/artifacts/t1-tests.log b/.dev/tasks/to-do/TASK-WF-followup2Source-20261201-223849/artifacts/t1-tests.log
new file mode 100644
index 000000000..134be3f83
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followup2Source-20261201-223849/artifacts/t1-tests.log
@@ -0,0 +1,26 @@
+1 file left unchanged
+== edited files
+...............                                                          [100%]
+
+============================= 452 passed in 1.21s ==============================
+== medium and complex rows unchanged against the start of this plan
+ src/superclaude/skills/sc-issue-protocol/refs/chains.md | 4 ++--
+ 1 file changed, 2 insertions(+), 2 deletions(-)
+-| Bug, simple | `/model claude-gw-tier2` | 1. `/sc:troubles
++| Bug, simple | `/model claude-gw-tier2` | 1. `/sc:troubles
+== mutation 1: --fix removed from the simple row
+=========================== short test summary info ============================
+FAILED tests/skills/test_issue_protocol.py::test_every_bug_row_plans_and_no_row_pairs_quick_depth_with_fix
+====================== 1 failed, 333 deselected in 1.65s =======================
+== mutation 2: --depth quick put back into the simple row
+=========================== short test summary info ============================
+FAILED tests/skills/test_issue_protocol.py::test_every_bug_row_plans_and_no_row_pairs_quick_depth_with_fix
+====================== 1 failed, 333 deselected in 1.96s =======================
+restored-identical
+
+============================= 452 passed in 1.19s ==============================
+All checks passed!
+1 file already formatted
+== sync
+
+✅ All components in sync.


Codegraph context: index_state: fresh; checked_at: 2026-12-01T22:40:23Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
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
