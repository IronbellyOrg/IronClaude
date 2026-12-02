f78e35d35ea3f347a54c26286dd61cfc97fdd203
Review one task for spec compliance.

Task brief: ## Task 2: Update the design-table copy of the chain rows

Depends on: Task 1

Edit `docs/designs/sc-issue-command.md`. Change the `Bug, simple` row (line 245) and the note about `--depth quick` with `--fix` (line 250) to the same new text as Task 1, and add one line directly after the existing "Superseded 2026-11-18" note (line 253): `- Superseded 2026-12-01: the Bug, simple row no longer runs `--depth quick` and hands a `REPORT.md` to `/sc:implement`; it runs `--fix` and hands the plan path, like the medium row (issue 921, review of pull request 1044).` Change nothing else in that file.

Acceptance criteria:
- T2.AC1: `docs/designs/sc-issue-command.md` has the new `Bug, simple` row, the new note and the new "Superseded 2026-12-01" line, and `git diff` of that file shows only those three places.
- T2.AC2: The `Bug, simple` row of the design table and the `Bug, simple` row of `src/superclaude/skills/sc-issue-protocol/refs/chains.md` read the same after the leading whitespace of the table is ignored.
- T2.AC3: The tests under `tests/docs` and `tests/skills/test_issue_protocol.py` still pass.

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-followup2Source-20261201-223849/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- Edit only `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `docs/designs/sc-issue-command.md`, `tests/skills/test_issue_protocol.py` and `CHANGELOG.md`; run `make sync-dev` after editing; never stage anything under `.claude/` (except `.claude/settings.json`) or `.dev/issues/`.
- No row of the chain table may contain both `--depth quick` and `--fix`.
- Leave the `Bug, medium` and `Bug, complex` rows, the feature rows and the stage chains unchanged.
- Leave `tests/skills/test_issue_worker_agents.py:464` alone unless it fails: it holds a parser-probe string, not a pin on the row.
Start sha: f78e35d35ea3f347a54c26286dd61cfc97fdd203
Diff against the start snapshot: 
diff --git a/docs/designs/sc-issue-command.md b/docs/designs/sc-issue-command.md
index b1130c52d..f0dcd3da5 100644
--- a/docs/designs/sc-issue-command.md
+++ b/docs/designs/sc-issue-command.md
@@ -242,15 +242,16 @@ These are the default rows `refs/chains.md` carries and passes to `/sc:recommend
 | Feature, simple | `/model claude-gw-tier2` | 1. `/sc:brainstorm "<topic> @<S>" --depth quick --models opus,sonnet` (no `--handoff`)<br>2. `/sc:workflow <brainstorm dir>/merged-requirements.md --depth quick --handoff none`<br>3. `/sc:implement <plan path printed by step 2>` |
 | Feature, medium | `/model claude-gw-tier1b` | 1. `/sc:brainstorm "<topic> @<S>" --blind --models opus,sonnet`<br>2. `/sc:design <brainstorm dir>/merged-requirements.md --type <architecture\|api\|component\|database> --format spec`<br>3. `/sc:workflow <design doc> --depth standard --handoff none`<br>4. `/sc:implement <plan path>` |
 | Feature, complex | `/model claude-gw-tier1b` | 1. `/sc:brainstorm "<topic> @<S>" --depth deep --research deep --codebase --blind --models opus,sonnet`<br>2. `/sc:design <merged-requirements.md> --type <...> --format spec`<br>3. `/sc:workflow <design doc> --depth deep --handoff none`<br>4. `/sc:implement <plan path>` |
-| Bug, simple | `/model claude-gw-tier2` | 1. `/sc:troubleshoot "<symptom>" --depth quick --context <S> --scope <scope>`<br>2. `/sc:implement <REPORT.md path printed by step 1>` |
+| Bug, simple | `/model claude-gw-tier2` | 1. `/sc:troubleshoot "<symptom>" --fix --context <S> --scope <scope>` (plan route: after the report it offers to build the `/sc:workflow` package; the user accepts, and it then prints the `/sc:implement` command)<br>2. `/sc:implement <plan path printed by step 1>` |
 | Bug, medium | `/model claude-gw-tier1b` | 1. `/sc:troubleshoot "<symptom>" --fix --context <S> --scope <scope>` (plan route: after the report it offers to build the `/sc:workflow` package; the user accepts, and it then prints the `/sc:implement` command)<br>2. `/sc:implement <plan path printed by step 1>` |
 | Bug, complex | `/model claude-gw-tier1b` | 1. `/sc:troubleshoot "<symptom>" --depth deep --fix --context <S> --scope <scope>` (MDTM route: after the report it offers to build the task file with `task-builder`; the user accepts, and it then prints the `/task` command)<br>2. `/task <task file path printed by step 1>` |
 
 Notes:
-- `--depth quick` with `--fix` is a STOP in `/sc:troubleshoot`, so the simple bug row has no `--fix` and hands the report to `/sc:implement` (issue body: "Hand the output directly off ... /sc:implement").
+- `--depth quick` with `--fix` is a STOP in `/sc:troubleshoot`, so no bug row combines them: the simple bug row runs at the default depth with `--fix`, like the medium row, and plans through `/sc:workflow` before `/sc:implement` (the same route as the Commands line of the two bug templates).
 - `/sc:troubleshoot --depth deep` STOPs on a description under 10 words without `--scope`; the rows always pass `--scope`.
 - `/sc:brainstorm --models` defaults to `opus,sonnet,haiku`, rotated across proposals, and takes aliases only. Every brainstorm row passes `--models opus,sonnet` so no proposal runs on the `haiku` alias, which on this workspace resolves to `glm-5.3` (section 6), below T2 (B14). Aliases cannot name a picker ID, so this is the closest the chain can get to B14 inside a brainstorm; the session tier itself is pinned by the `/model` line (default D25). Superseded by #384: the chains use the default models; see `docs/reference/model-aliases.md`.
 - Superseded 2026-11-18: the Feature, simple row no longer starts with `/sc:brainstorm`; it is `/sc:workflow <S> --depth quick --handoff none`, then `/sc:implement <plan path printed by step 1>`, because the issue summary already states the requirements.
+- Superseded 2026-12-01: the Bug, simple row no longer runs `--depth quick` and hands a `REPORT.md` to `/sc:implement`; it runs `--fix` and hands the plan path, like the medium row (issue 921, review of pull request 1044).
 - `/sc:design --type` is chosen per issue by `/sc:recommend` from the four values the command accepts.
 
 ## 10. Output files and templates

diff --git a/.dev/tasks/to-do/TASK-WF-followup2Source-20261201-223849/artifacts/t2-tests.log b/.dev/tasks/to-do/TASK-WF-followup2Source-20261201-223849/artifacts/t2-tests.log
new file mode 100644
index 000000000..ecf60ce76
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followup2Source-20261201-223849/artifacts/t2-tests.log
@@ -0,0 +1,15 @@
+== diff of the design doc: changed places
+@@ -245 +245 @@ These are the default ro
+@@ -250 +250 @@ Notes:
+@@ -253,0 +254 @@ Notes:
+ docs/designs/sc-issue-command.md | 5 +++--
+ 1 file changed, 3 insertions(+), 2 deletions(-)
+== the simple rows read the same in chains.md and the design doc
+SAME_ROW
+== old text left in the design doc (expect none)
+0
+0
+== tests
+...............                                                          [100%]
+
+============================= 510 passed in 1.77s ==============================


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
