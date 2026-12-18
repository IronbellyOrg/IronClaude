b7e9eea9a85ffafd63b2a63a7311f2fb1b1d528c
Review one task for spec compliance.

Task brief: ## Task 12: Add the plain-words section to four templates (owner switch D1)

Depends on: Task 8

Read each template first and add an `## In plain words` section with `Background:`, `What each answer does:` and `Risks:` lines in the template's own placeholder syntax to: `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md`, `src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md`, `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md` (its machine-readable header at lines 9-15 stays first and the section is the first prose section after it), and `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md` (add the section only; its copy of the old marker sentence at line 171 is left unchanged). Find the tests that read each file with a Grep of the file name under `tests/` and run them. The issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md` and `ISSUE-BACKLOG.md` are not changed.

Acceptance criteria:
- Each of the four files holds the heading `## In plain words` exactly once with the three labelled lines, and the Task 8 template assertions for these four pass.
- Every existing test that reads one of the four files passes (names listed in `./artifacts/template-tests.md` with the command run).
- `git diff` of the four files shows only added lines.

AC ids (source order):
T12.AC1: Each of the four files holds the heading `## In plain words` exactly once with the three labelled lines, and the Task 8 template assertions for these four pass.
T12.AC2: Every existing test that reads one of the four files passes (names listed in `./artifacts/template-tests.md` with the command run).
T12.AC3: `git diff` of the four files shows only added lines.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: b7e9eea9a85ffafd63b2a63a7311f2fb1b1d528c
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md b/src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md
index 0173f5be6..e26bb3881 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md
@@ -3,6 +3,12 @@
 - Decided by: <user (taken as given) | issue-worker-t2 | issue-worker-t1>
 - Depth: <quick | standard | deep>
 
+## In plain words
+
+Background: <one plain sentence: what the issue to be filed is about>
+What each answer does: <one line per flag the person may change, saying what changing it would do; write "No answer needed." when the flags are settled>
+Risks: <what could go wrong if a flag is wrong, in plain words>
+
 | Field | Value | Reason |
 |---|---|---|
 | Mode | <feature | bug> | <one line> |
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md
index bba4272e4..d3416c778 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md
@@ -9,6 +9,12 @@ Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.
 - Effort estimate: <hours> hours
 - spec-route: <design | brainstorm> — <one-line reason> (design: Simple or Medium with a stated acceptance criterion; brainstorm: anything else, and always for Complex, which then hands off to `/sc:design`)
 
+## In plain words
+
+Background: <one or two plain sentences: what the issue is about and why it matters>
+What each answer does: <one line per decision the summary leaves open, saying what each answer would do; write "No answer needed." when none is open>
+Risks: <what could go wrong if the work goes ahead as summarized, in plain words>
+
 <!-- estimate:begin -->
 ## Effort breakdown (worker estimate, not measured)
 
diff --git a/src/superclaude/skills/sc-reflect-protocol/refs/report-template.md b/src/superclaude/skills/sc-reflect-protocol/refs/report-template.md
index 19d14a066..589db4541 100644
--- a/src/superclaude/skills/sc-reflect-protocol/refs/report-template.md
+++ b/src/superclaude/skills/sc-reflect-protocol/refs/report-template.md
@@ -41,6 +41,14 @@ Required fields (header is invalid if any are missing):
 - `citations_total / citations_revalidated / citations_dropped / citations_inferred` — see budget-policy band below.
 - `citation_budget_policy` — `full_reread` when `citations_total ≤ 20`; `sampled` otherwise.
 
+## In plain words
+
+The first prose section of the emitted report, directly after the header block and before every other section. At most 15 lines; the technical detail follows unchanged.
+
+Background: <one or two plain sentences: what was reviewed and why>
+What each answer does: <one line per decision the report leaves to a person, saying what each answer would do; write "No answer needed." when none is open>
+Risks: <what could go wrong if the report's recommendation is followed, in plain words>
+
 ## Inferred requirements (Pass 2) section (UC-1, D13)
 
 When Step 1B.0 Pass 2 emitted any `INF-NNN` rows, the report includes an `## Inferred requirements (Pass 2)` section rendering one table row per inferred requirement: `| INF id | Verbatim quote | Citation (file:line) | Match result |`. Rows the Wave-5 evidence-validator dropped (quote does not match the cited lines) are listed in a one-line POSTSCRIPT inside this section with the drop reason; dropped INF rows go here and NEVER to the Grounding Gaps section (Grounding Gaps is for report-claim gaps per its own rules). A dropped INF row counts as a dropped citation for the header's `citations_dropped` and therefore forces `status: partial` per the existing dropped-citation rule. The recompute scope is exactly: `coverage_pct_union`, `unmapped_requirements_union`, and `S_dev_density` are recomputed over the surviving union before the report finalizes (the parsed-only `coverage_pct` and `unmapped_requirements` are unaffected by INF drops). When Pass 2 emitted zero rows, the section is omitted entirely (do not emit an empty header). This section is distinct from `[INFERRED]`-tagged report claims below: INF rows are spec-extraction artifacts with load-bearing citations, not non-load-bearing inference chains.
diff --git a/src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md b/src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md
index e5620bc63..3df69ab60 100644
--- a/src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md
+++ b/src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md
@@ -29,6 +29,12 @@ The final deliverable of every `/sc:troubleshoot` invocation, regardless of tier
 
 <!-- Render the Diagnosability Caveat banner ONLY when `--depth deep` AND `diagnosability_verdict ∈ {insufficient, partial}`. Otherwise omit the banner block entirely. -->
 
+## In plain words
+
+Background: <one or two plain sentences: what broke and what was found>
+What each answer does: <one line per decision the report leaves to a person, saying what each answer would do; write "No answer needed." when none is open>
+Risks: <what could go wrong if the proposed fix is applied, in plain words>
+
 ## Summary
 
 2–4 sentences. State the symptom and the evidence-supported conclusion. When Diagnosis is UNDETERMINED/inconclusive, say no unique cause is established, name the missing observation and next discriminating action; do not present a candidate as the answer or recommend a causal fix. Otherwise state the supported diagnosis and proposed fix. Lead with limitations for partial, blocked or failed status, preserving the blocking/failure reason and execution restrictions.


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the task adds an `## In plain words` section (added lines only; `git diff` shows no removed line) to four templates: src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md, flags-decision.md, src/superclaude/skills/sc-reflect-protocol/refs/report-template.md and src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md. Dependents: a Grep of the file names under tests/ and src/ lists the readers; the scripts that read issue-summary.md (cli/issue_pipeline route_floor, brief, estimate records, issue_criteria append, estimate_lookup) read its bullet lines, the `estimate:begin/end` block and its end, and the new section sits after the bullet list and before the estimate block. The tests that read the four files were run and are listed with the command in the task package file artifacts/template-tests.md (path /home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/template-tests.md, not in the diff above): 2434 passed, 3 skipped, 1 failed; the one failure is tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified, which stages a settings file inside a throwaway repository under /tmp and fails there on this machine; it does not read the four templates. The Task 8 file tests/commands/test_plain_language_rule.py now has 20 passing tests and 2 failing ones (the closeout templates, Task 13). The troubleshoot template's old copy of the marker sentence (line 171 of the unedited file) is not edited.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
