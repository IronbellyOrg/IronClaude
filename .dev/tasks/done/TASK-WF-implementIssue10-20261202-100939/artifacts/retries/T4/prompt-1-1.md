8268fbcb65205948e4607cbbc99c653c5b85a102
Review one task for spec compliance.

Task brief: ## Task 4: Update docs/reference/review-panel-callers.md to the shipped paths with rollback notes

Depends on: Task 1, Task 3

Edit the existing `docs/reference/review-panel-callers.md` in place (do not recreate it). Update the "Checked against" line (line 3, now `1148b90fab`) to the commit Task 1 recorded. Update the caller table rows for spec-panel, reflect and workflow to the paths that have shipped at that commit, using what `./artifacts/dependency-checkpoint.md` recorded: the reflect row describes the `panel` engine only if RP-10 merged, otherwise it keeps `legacy` and `shadow` and says `panel` is rejected; the workflow row keeps "defaults for every other flag" and states, in the owner's D2-b words, that workflow does not pass an explicit panel flag and that issue 520 item 4 is recorded as not covered until reflect's default changes. Add a short section "Cross-caller test" that names `tests/review/test_review_cross_caller.py`, lists which legs are executable and which are STATIC instruction checks (as Tasks 2 and 3 left them), and lists any leg still waiting on issue 1002 or 1007. Add a section "Rollback" with one entry per route in the caller table: how to undo this issue's change (revert the change to `docs/reference/review-panel-callers.md` and delete `tests/review/test_review_cross_caller.py`), and the existing controls the document can point to from source (for reflect the default `--t2-engine legacy`; for spec-panel the documented fallback that runs one reviewer when the `superclaude` command is not installed, described as a fallback and not as a switch). State that reverting this issue does not revert RP-5, RP-6 or RP-10 production behavior. Reword the sentence at line 5 that says the page "changes no code, skill, prompt, test, finding model or default engine" so it stays true now that this issue adds a test. Keep the glossary, the retired-surface list and the absent-command section; change a line number only after rereading its source at the checked commit. Before editing, run `git grep -n "review-panel-callers" -- tests src` and keep any text a test pins (none was found when this plan was written).

Acceptance criteria:
- The document contains the headings `Cross-caller test` and `Rollback`, the new commit SHA, and the sentence that issue 520 item 4 is not covered until reflect's default changes.
- Every `path:line` the edited rows cite matches the file at the checked commit (spot-check each cited line with a read; a mismatch is fixed or the line number is removed).
- `git diff origin/integration --stat -- docs/reference/review-panel-callers.md` lists only that file, and the sentence at line 5 no longer claims the page adds no test.

AC ids (cite as T4.ACk):
T4.AC1: The document contains the headings `Cross-caller test` and `Rollback`, the new commit SHA, and the sentence that issue 520 item 4 is not covered until reflect's default changes.
T4.AC2: Every `path:line` the edited rows cite matches the file at the checked commit (spot-check each cited line with a read; a mismatch is fixed or the line number is removed).
T4.AC3: `git diff origin/integration --stat -- docs/reference/review-panel-callers.md` lists only that file, and the sentence at line 5 no longer claims the page adds no test.
Global constraints: ## Constraints
- Only two repo paths may change: `tests/review/test_review_cross_caller.py` (new) and `docs/reference/review-panel-callers.md` (existing, from pull request 1058). The task package under `.dev/tasks/` and its `./artifacts/` folder are not counted: they are always staged. Nothing under `src/superclaude/` changes. A failure that needs a production change goes back to RP-5 (issue 1002), RP-6 (issue 1003) or RP-10 (issue 1007) and is reported, not fixed here.
- Do not fake the missing pieces and do not build them. At plan time RP-5 (pull request 1068), RP-6 (1070), RP-9 (1072) and RP-10 (1073) are open plan-only pull requests; reflect on `origin/integration` rejects `--t2-engine panel` and defaults to `legacy`. A mocked, skipped or text-only check is never reported as completed cross-caller evidence.
- Owner answer D2-b (https://github.com/IronbellyOrg/IronClaude/issues/992#issuecomment-7305142557): workflow keeps calling reflect with defaults. Add no explicit panel flag leg and no Wave 4R change. Issue 520 acceptance item 4 stays "not covered until reflect's default changes".
- Mocks may stand in for model output only. They never replace template resolution or finding parsing, the two boundaries under test.
- Keep reflect's stable contract 1.9.0 and its verdict expectations untouched (`tests/cli/reflect/test_verdict_mapping.py` keeps at least 38 `def test_` lines).
- Every `gh` command in this plan passes `--repo IronbellyOrg/IronClaude` (project rule: a fork's `gh` can default to the upstream parent). Never stage anything under `.claude/`. Post nothing on any issue; delete no worktree or branch.
- `./artifacts/` always means the artifacts folder inside this task package, never the project-root `artifacts/` folder.
- Owner decision d5 "wonsol" (given in chat to the coordinator, 2026-12-02): the cross-caller test asserts that spec-panel and the reflect panel engine both resolve `wonsol`; the reflect shadow's `reflect-pre` difference is an RP-10 matter, not the test's. There is no open template question for this issue.
- Owner approval (via the coordinator, 2026-12-02): live model runs that are part of this plan are always approved, with no extra go needed. This plan contains none. `/sc:implement` waits for the coordinator's send.
Start sha: 8268fbcb65205948e4607cbbc99c653c5b85a102
Diff against the start snapshot: diff --git a/docs/reference/review-panel-callers.md b/docs/reference/review-panel-callers.md
index 509ad95f7..c64836513 100644
--- a/docs/reference/review-panel-callers.md
+++ b/docs/reference/review-panel-callers.md
@@ -1,8 +1,8 @@
 # Review panel: caller map and entry points
 
-Checked against `origin/integration` at commit `1148b90fab69851192de71e8073d09910b3e5d26` on 2026-12-02. Line numbers drift, so every line range below sits beside a section or symbol name; reread the target when they disagree.
+Checked against `origin/integration` at commit `213dea05479e29f0ad3b5cb37dc5dabaf8ab8a56` on 2026-12-02 (after pull requests 1064 and 1067 merged). The files this page cites are unchanged since `1148b90fab`, so each cited line was reread and still holds. Line numbers drift, so every line range below sits beside a section or symbol name; reread the target when they disagree.
 
-This page shows how four callers (spec-panel, reflect shadow, workflow, cli-eval) reach the shared review helpers in `src/superclaude/cli/review/`, under which conditions, and who decides the verdict. It also explains the different meanings of "ledger" in this repository, the retired command surfaces and two optional review command modules that are named but absent. It documents; it changes no code, skill, prompt, test, finding model or default engine.
+This page shows how four callers (spec-panel, reflect shadow, workflow, cli-eval) reach the shared review helpers in `src/superclaude/cli/review/`, under which conditions, and who decides the verdict. It also explains the different meanings of "ledger" in this repository, the retired command surfaces and two optional review command modules that are named but absent. It documents, and it is checked by one test, `tests/review/test_review_cross_caller.py` (section "Cross-caller test"); it changes no code, skill, prompt, finding model or default engine.
 
 ## Shared CLI layer (`src/superclaude/cli/review/`)
 
@@ -23,10 +23,35 @@ Every row is an instruction that an agent follows, not a Python import: the kern
 | Caller | Checked chain | Condition | Who decides the verdict |
 |---|---|---|---|
 | spec-panel | `src/superclaude/commands/spec-panel.md`, section "Review-loop prompts (hard gate)" (lines 266-268) requires reading `src/superclaude/rules/prompts/document_review_loop_prompts.md`. Its section "Review panel" (line 68, text at line 70) tells the agent to run `superclaude review panel resolve`, `superclaude review merge` and `superclaude review ledger revise`. | Before any re-review and before writing or accepting a review or revise brief. If the `superclaude` command is not installed, one reviewer runs and the loop summary says so (same section). | The merged report and the ledger the scripts keep give the verdict and the Reviser brief ids (prompt, section "Review panel"). |
-| reflect shadow | `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 4.3a "T2 engine selection" (line 309). Shadow-mode steps (line 338 onward) run `review panel resolve` (step 1, line 340), `review manifest init` and `advance`, `review cluster` and `review verify-citations` (step 6, line 345). | UC-1 only, only after the final tier is 2 (line 313), and only with `--t2-engine shadow`. The default `legacy` never calls the panel (line 311). UC-2 accepts and ignores the flag (line 311). `--depth quick`, `--tier 1`, `--no-escalate` and a T1 run stopped by the rubric never read the flag (rule D1, line 317). | The legacy Tier 2 rotation and the Wave 4 debate stay authoritative; contract 1.9.0 is unchanged (line 311, line 338). Shadow only adds measurement under `<output>/panel/` and telemetry. |
-| workflow | `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, section "Wave 4 — Reflect" (line 87), invocation at line 91: `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` with defaults for every other flag and no `--remediate`. | Workflow has no direct arrow to the kernel. The call reaches reflect's default engine, which is `legacy`, so it does not call the panel. When the workflow depth is `quick` the call adds `--depth quick`, so the review stays in Tier 1 and never reaches the panel (line 91). The call is advisory (line 95). | Reflect's legacy engine and its stable contract. Workflow's own `status` is never changed by findings (line 95). |
+| reflect shadow | `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 4.3a "T2 engine selection" (line 309). Shadow-mode steps (line 338 onward) run `review panel resolve` (step 1, line 340), `review manifest init` and `advance`, `review cluster` and `review verify-citations` (step 6, line 345). | UC-1 only, only after the final tier is 2 (line 313), and only with `--t2-engine shadow`. The default `legacy` never calls the panel (line 311). The flag accepts only `legacy` and `shadow` (line 87): a `panel` engine is rejected until issue 1007 (RP-10, pull request 1073, open) merges. UC-2 accepts and ignores the flag (line 311). `--depth quick`, `--tier 1`, `--no-escalate` and a T1 run stopped by the rubric never read the flag (rule D1, line 317). | The legacy Tier 2 rotation and the Wave 4 debate stay authoritative; contract 1.9.0 is unchanged (line 311, line 338). Shadow only adds measurement under `<output>/panel/` and telemetry. |
+| workflow | `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, section "Wave 4 — Reflect" (line 87), invocation at line 91: `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` with defaults for every other flag and no `--remediate`. Workflow passes no explicit panel flag (owner answer D2-b); issue 520 item 4 is not covered until reflect's default changes. | Workflow has no direct arrow to the kernel. The call reaches reflect's default engine, which is `legacy`, so it does not call the panel. When the workflow depth is `quick` the call adds `--depth quick`, so the review stays in Tier 1 and never reaches the panel (line 91). The call is advisory (line 95). | Reflect's legacy engine and its stable contract. Workflow's own `status` is never changed by findings (line 95). |
 | cli-eval | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, section "W2 — Critique with the multi-expert panel (REUSE)" (line 81). The call is at lines 83-84: the `/sc:spec-panel` command with `@<stem>-spec.md --mode critique --focus requirements,architecture`. Line 85 only tells the agent to fold findings back, and line 86 adds the `--unattended` flags. | CREATE path only. spec-panel is command-only: there is no `sc:spec-panel` skill (lines 83-84), and under `--unattended` it runs as a command, never through the `Skill` tool (line 86). The route reaches the kernel indirectly, through the spec-panel row above. | Whatever the spec-panel route decides; cli-eval only folds the findings back into the design spec (line 85). |
 
+## Cross-caller test
+
+`tests/review/test_review_cross_caller.py` checks that the spec-panel and reflect routes reach the same shared review code. Run it with `uv run pytest tests/review/test_review_cross_caller.py -q -rs`. At the checked commit it gives 7 passed and 6 skipped.
+
+| Leg | What it checks | State |
+|---|---|---|
+| A | spec-panel resolves the `wonsol` panel template (owner decision d5) | executable |
+| B | reflect's `panel` engine resolves the same template (`wonsol`) | waits for issue 1007 (RP-10); skipped until reflect's skill has a `**Panel-mode steps` block |
+| C, spec-panel half | a findings-v1 report goes through `review merge` into a ledger | executable |
+| C, reflect half | a findings-v2 report goes through `findings_v2.parse_block` and `review cluster` | executable |
+| C-joint | both reports into one ledger | waits for issue 1002 (RP-5, pull request 1068, open) |
+| D | four grading rules: optional anchor when citations exist, prior lines refused in findings-v2, empty findings-v2 block needs assigned and observed coverage rows, `reflect_category` makes MAJOR blocking | waits for issue 1002; the cases skip until `GRADING_STATEMENT` exists. The owner ruled on 2026-12-02 ("approved to skip") to leave their outcome assertions until issue 1002 merges and the step is rerun |
+| E | workflow calls reflect with defaults and no engine flag; reflect's default engine is `legacy` | STATIC instruction-text check: it proves what the text says, not what an agent does |
+
+## Rollback
+
+To undo this issue's change, revert the edit to `docs/reference/review-panel-callers.md` and delete `tests/review/test_review_cross_caller.py`. Reverting this issue does not revert RP-5, RP-6 or RP-10 production behavior. Per route, the controls that exist in source:
+
+| Route | Control the source offers |
+|---|---|
+| spec-panel | When the `superclaude` command is not installed, one reviewer runs and the loop summary says so (fallback described in the caller table, not a switch). |
+| reflect shadow | The default `--t2-engine legacy` never calls the panel; drop the `shadow` value to return to it (SKILL.md section 4.3a). |
+| workflow | No control of its own: it passes only defaults to reflect, so it follows reflect's default engine. |
+| cli-eval | No control of its own: it reaches the kernel only through the spec-panel route. |
+
 ## Other helper routes (not panel-resolution routes)
 
 The four-row table covers the panel-resolution routes only. Four more files call other review helpers, and none of them resolves a panel (a search of `src/superclaude/**/*.md` for `superclaude review ` finds only these four, the prompt file and the reflect skill above):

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
