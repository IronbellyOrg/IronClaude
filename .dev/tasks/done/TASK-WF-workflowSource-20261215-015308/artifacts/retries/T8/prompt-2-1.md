1dd165c477d50d1814665ae292b4fd350347d677
Review one task for spec compliance.

Task brief: ## Task 8: Delete the budget and file-count statements in the release-testing design

Covers: REQ-1379002

In `docs/designs/sc-release-testing.md`, make these edits and no others (the line numbers are those of the file before any edit, so find each place by its quoted words):
- Line 3: remove the two size remarks ("SKILL.md 127 lines" and "99 lines") and keep the names of the two model files.
- Line 13: delete the whole "Files" row of the comparison table.
- Line 14: remove the clause "about 650 lines in all against closeout's 1,575" and keep the rest of that row.
- Line 29: remove "(two of closeout's 13 files); all 11 files do work" and keep the statement that the skill has no `LICENSE` and no `PROVENANCE.md`.
- Lines 31 to 42: delete the third column "Budget (lines)" from the file table, its header cell, its separator cell and every row, and keep the first two columns.
- Line 44: delete the sentence "Script budgets are guidance, not a ceiling: the brief caps only SKILL.md (127) and the command (about 100)." and keep the rest of the paragraph, which begins "Which existing skills it models, and why".
- Line 236: remove the clause "so the skill stays at 11 files".
- Line 398: remove the line limit from the remark so it reads that two refs loaded per wave keep SKILL.md short, and drop "(the draft had three)" only if the sentence no longer makes sense without it.
Do not change line 19, the 49-row statements, the two-fix-cycle statements, any "about N lines" estimate for other pieces of work, or any description of what a file does.

Acceptance criteria:
- T8.AC1: A search of the file for "closeout: 13", "1,575", "Budget (lines)", "(127)", "under 110 lines", "stays at 11 files", "about 650 lines" and "127 lines" finds nothing.
- T8.AC2: The file table still has two columns on every row, the comparison table still has the same number of columns on every row, and a search for "49 rows" and for "2 fix cycles" finds the same lines as before.
- T8.AC3: `git diff --stat` for this file shows only deletions and edits inside the listed lines.
Global constraints: - Remove only the entries the inventory in ./source.md marks REMOVE (nine in tests, eight in the design text). Do not touch any entry marked KEEP: the 49-row filing bound, the 64 KB and list-size read bounds, the 200-character and output-line bounds, and the two-fix-cycle rule with its `pass_cap` refusal.
- Do not edit any skill, command, script or template under `src/superclaude/`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py`, `tests/skills/test_release_testing_coverage.py`, `docs/developer-guide/`, any `CLAUDE.md`, or anything under `.claude/`. The `.claude/` copies are generated and never staged.
- Keep every behavior test. A test that checks only a size or a file count is deleted whole; a test that also checks behavior loses only its size assertion and the values that become unused.
- Task-owned evidence goes under `./artifacts/` in this package. The decided inventory is `.dev/issues/1379/cap-inventory.md`, which is never staged, so Task 1 puts a copy in this package.
- Run every Python command through `uv run`, and never use `rm` in a command.
Start sha: 1dd165c477d50d1814665ae292b4fd350347d677
Diff against the start snapshot: diff --git a/docs/designs/sc-release-testing.md b/docs/designs/sc-release-testing.md
index 0a781cdac..49ab3062d 100644
--- a/docs/designs/sc-release-testing.md
+++ b/docs/designs/sc-release-testing.md
@@ -1,6 +1,6 @@
 # Design: the `release-testing` skill (command `/sc:release-testing`, skill `sc-release-testing-protocol`)
 
-Written 10 Dec 2026 by `/sc:design --type architecture --format spec`. Inputs: `.dev/brainstorms/20261210-release-testing/merged-requirements.md` (466 lines, 87 KB; cited as MR with its decision ids), the briefs `00-SHARED-CONTEXT.md` and `02-release-testing.md`, the identity-file design (cited as ID), and the models `sc-closeout-protocol` (SKILL.md 127 lines) and `commands/closeout.md` (99 lines). The briefs' folder is `/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/`. Roles are used for branches: development, staging, release (the remote is the typed name `origin`, not a role). Anything not checked is marked UNVERIFIED. Plain summary for the owner: `summary.md` in this folder.
+Written 10 Dec 2026 by `/sc:design --type architecture --format spec`. Inputs: `.dev/brainstorms/20261210-release-testing/merged-requirements.md` (466 lines, 87 KB; cited as MR with its decision ids), the briefs `00-SHARED-CONTEXT.md` and `02-release-testing.md`, the identity-file design (cited as ID), and the models `sc-closeout-protocol` and `commands/closeout.md`. The briefs' folder is `/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/`. Roles are used for branches: development, staging, release (the remote is the typed name `origin`, not a role). Anything not checked is marked UNVERIFIED. Plain summary for the owner: `summary.md` in this folder.
 
 Grounding: index_state: fresh (checked_at 2026-12-10T15:57:37Z, worktree_root `/home/coder/workspaces/worktrees/IronClaude/release-testing-skill`); codegraph tool used: `codegraph_status` only. The design adds new files and edits text and test constants, so every fact below was read with Read, Grep and `gh` or `git` help or a throwaway repo, not taken from the graph.
 
@@ -10,8 +10,7 @@ The merged requirements are right about what must be true. This design keeps eve
 
 | | Merged requirements (MR) | This design |
 |---|---|---|
-| Files | 12 in the skill folder plus the command | 11 in the skill folder plus the command (closeout: 13) |
-| Script subcommands | 10 (3 scripts) | 10 (3 scripts: the 9 of the 10 Dec design plus `file-tests.sh propose`, D4.6), about 650 lines in all against closeout's 1,575 |
+| Script subcommands | 10 (3 scripts) | 10 (3 scripts: the 9 of the 10 Dec design plus `file-tests.sh propose`, D4.6) |
 | Command flags | 2 (`--commit`, `--supersede`) | 2 (`--commit`, and `--team <path>` for the team file that proposes assignees, D4.6) |
 | Refusal tokens of `promote.sh` and `open` | 15 | 12 named (`no_staging`, `not_on_development`, `already_on_staging`, `version_not_ready`, `release_not_contained`, `staging_differs`, `checks_not_green`, `pr_head_moved`, `tree_differs`, `candidate_open`) and two added on 11 Dec for filing (`no_assignees`, `assignee_refused`; a failed set of a setting is an `UNSET` line with exit 1, not a refusal token), plus two generic (`git_old`, `gh_failed`); two stops that are not refusals: `NEXT open_pr` and `WAITING needs_approval` |
 | `check` tokens for `release` | 8 plus 3 exit codes | 4 plus 2 exit codes (unchanged by the 10 Dec scoring change, section 9) |
@@ -26,22 +25,22 @@ Three ideas shape it. (0) The catalogue is the shipped inventory, grouped, and a
 
 ## 1. Shape: files and size
 
-The command and skill pair follows `commands/<name>.md` plus `skills/sc-<name>-protocol/`. The skill is original work, so it has no `LICENSE` and no `PROVENANCE.md` (two of closeout's 13 files); all 11 files do work.
+The command and skill pair follows `commands/<name>.md` plus `skills/sc-<name>-protocol/`. The skill is original work, so it has no `LICENSE` and no `PROVENANCE.md`.
 
-| File (skill-relative, command first) | What it is | Budget (lines) |
-|---|---|---|
-| `commands/release-testing.md` | Thin command: usage, two options (`--commit`, `--team`), STOP rules, Will and Will Not, blocking `## Activation` | at most 95 |
-| `SKILL.md` | Waves 0 to 4, files table, repo and GitHub call rules, return contract, errors, Will Do and Will Not Do | at most 110 |
-| `refs/promote.md` | Wave 1: the six refusals of `check`, the run steps, how to drop a candidate, flow-back, where a fix's changelog line goes | 45 |
-| `refs/run.md` | Waves 2 to 4: who runs a row, evidence and grading, rerun rule, fix loop and its cap, waivers, record, `check` | 90 |
-| `templates/catalogue.md` | The catalogue (section 5): 31 lines of data, read by `file-tests.sh rows` and by the coverage test | 70 |
-| `templates/parent-body.md`, `templates/test-body.md` | Slot templates for the parent issue and each row issue; each has the 11 headings of `issue-feature-simple.md` (D4.4) | 20, 36 |
-| `templates/record.md`, `templates/result.md` | The fixed Release Candidate Record and the fixed result block | 30, 25 |
-| `scripts/promote.sh` | `check`, `run`, `merge` | 150 |
-| `scripts/file-tests.sh` | `propose`, `open`, `rows`: propose assignees from the team file (D4.6); file the parent and one issue per test with `gh issue create --type --label --parent`; then set every setting (assignee, Priority, Complexity, Project, Status, Iteration) by calling `issue_prepare.py` once per issue and read each back, a failed set being a stop (D4.5) | 260 |
-| `scripts/record.sh` | `result`, `build`, `post`, `check` | 260 |
-
-Script budgets are guidance, not a ceiling: the brief caps only SKILL.md (127) and the command (about 100). Which existing skills it models, and why: (1) `sc-closeout-protocol`, the main model: scripts do every read and every guarded write ("read first, write once, read back"), a hidden marker makes a rerun safe, the model writes only judgment, and one fixed result block is the only output. (2) `sc-issue-protocol`, for the body shape and the settings: a row issue keeps the 11 headings of `issue-feature-simple.md` (D4.4), among them `Acceptance Criteria` and `Test plan`, the headings that `/sc:issue --claim` (Acceptance Criteria) and `/sc:closeout` (Acceptance Criteria and Test plan) read. (3) `sc-pr-submit-protocol` is not modelled at all (a review state machine); the `--match-head-commit` merge line is taken from `docs/developer-guide/release-procedure.md` lines 99 and 181. `sc-sweep-protocol` is the other lean model and is not copied because this skill writes. That paragraph is about shape only; the comparison of ROLES (what already does each job) is section 21. The command is never-as-worker, for the same reasons as `/sc:closeout` and `/sc:issue` (opens issues, merges a PR, asks the owner), listed in `WORKER-CONTRACT.md:24` and `tests/skills/test_worker_contract.py:978`.
+| File (skill-relative, command first) | What it is |
+|---|---|
+| `commands/release-testing.md` | Thin command: usage, two options (`--commit`, `--team`), STOP rules, Will and Will Not, blocking `## Activation` |
+| `SKILL.md` | Waves 0 to 4, files table, repo and GitHub call rules, return contract, errors, Will Do and Will Not Do |
+| `refs/promote.md` | Wave 1: the six refusals of `check`, the run steps, how to drop a candidate, flow-back, where a fix's changelog line goes |
+| `refs/run.md` | Waves 2 to 4: who runs a row, evidence and grading, rerun rule, fix loop and its cap, waivers, record, `check` |
+| `templates/catalogue.md` | The catalogue (section 5): 31 lines of data, read by `file-tests.sh rows` and by the coverage test |
+| `templates/parent-body.md`, `templates/test-body.md` | Slot templates for the parent issue and each row issue; each has the 11 headings of `issue-feature-simple.md` (D4.4) |
+| `templates/record.md`, `templates/result.md` | The fixed Release Candidate Record and the fixed result block |
+| `scripts/promote.sh` | `check`, `run`, `merge` |
+| `scripts/file-tests.sh` | `propose`, `open`, `rows`: propose assignees from the team file (D4.6); file the parent and one issue per test with `gh issue create --type --label --parent`; then set every setting (assignee, Priority, Complexity, Project, Status, Iteration) by calling `issue_prepare.py` once per issue and read each back, a failed set being a stop (D4.5) |
+| `scripts/record.sh` | `result`, `build`, `post`, `check` |
+
+Which existing skills it models, and why: (1) `sc-closeout-protocol`, the main model: scripts do every read and every guarded write ("read first, write once, read back"), a hidden marker makes a rerun safe, the model writes only judgment, and one fixed result block is the only output. (2) `sc-issue-protocol`, for the body shape and the settings: a row issue keeps the 11 headings of `issue-feature-simple.md` (D4.4), among them `Acceptance Criteria` and `Test plan`, the headings that `/sc:issue --claim` (Acceptance Criteria) and `/sc:closeout` (Acceptance Criteria and Test plan) read. (3) `sc-pr-submit-protocol` is not modelled at all (a review state machine); the `--match-head-commit` merge line is taken from `docs/developer-guide/release-procedure.md` lines 99 and 181. `sc-sweep-protocol` is the other lean model and is not copied because this skill writes. That paragraph is about shape only; the comparison of ROLES (what already does each job) is section 21. The command is never-as-worker, for the same reasons as `/sc:closeout` and `/sc:issue` (opens issues, merges a PR, asks the owner), listed in `WORKER-CONTRACT.md:24` and `tests/skills/test_worker_contract.py:978`.
 
 ## 2. How it runs, step by step
 
@@ -233,7 +232,7 @@ Sums: commands 38, skills 30, agents 45, hooks 23, CLI 19 (counted from the S12
 | P1 | Plugin copy: the plugin is already stale (a `cmp` of every plugin file against its src twin on 10 Dec: 143 twins, 48 differ, among them `hooks.json`, 13 commands, 13 agents and 4 modes; it also lacks 16 commands, 23 skills, 25 agents and 5 hook scripts by design). So P1 does not demand equality: it compares against a baseline list `docs/testing/release/plugin-drift.md` (the 48 files and the counts 22, 7, 20, 15, written by the build) and fails on a file that differs and is not on the list, on a listed file that now matches (shrink the list), or on a changed count. `make build-plugin` is not a refresh: `scripts/build_superclaude_plugin.py` copies `plugins/superclaude/` to `dist/` and never reads `src/`, and it needs a `manifest/` folder that does not exist, so it would stop at its first read (`:16-18,76-77`; read, not run, because it writes `dist/`); the only refresh today is by hand. A second reader counted 47 of 131 twins (package markers left out), so the build states the counting rule. The ships-in-the-wheel fact (`pyproject.toml:85-87`) makes the drift shipped content. The baseline compare is a pytest (CI runs it on every pull request, which is when plugin and source change), and the row runs it plus the existing parity tests by path (`tests/commands/test_routing_plugin_parity.py`, `test_closeout_command.py`, which cover six commands, `sc-recommend` and `sc-closeout-protocol`). A refresh of the plugin is a separate decision. `paths`: `plugins/**`, `src/superclaude/commands/**`, `src/superclaude/skills/**`, `src/superclaude/agents/**`, `src/superclaude/hooks/**` (one glob each; the matcher is `git ls-files` pathspec, no brace expansion) | agent | checkout | no | diff output and the counts | the plugin is a second install path and drifts silently (inventory S1, S4) |
 | R1 | Review of the promotion pull request: the result block of `/sc:pr-submit --monitor 3 --frozen-head` (D3.3, section 19) for `status` and the run log path, and the run log events for the findings; each verified finding becomes a FINDING line. `paths`: none (a review of one pull request is never invalidated by a later fix). Grading: status `terminal_clean`, or `proposed` with no verified finding of Medium or higher, is `PASS`; `terminal_timeout` and `terminal_augment_no_response` (nobody reviewed, for instance Augment declined an oversized promotion pull request) are `PASS` with a Note; `terminal_halted` and `terminal_failed` are `SKIP` (read the cause); every verified Medium or higher finding is a `FINDING` graded by D6.2. A failed R1 reviews a merged, frozen pull request and cannot rerun: it is cleared by a waiver or by dropping the candidate | agent | the promotion PR | no | the result block | the owner's rule (10 Dec): every pull request goes through pr-submit |
 
-**D5.7 Where the step text lives.** `docs/testing/release/` (new, in the repo, not in the skill, so the skill stays at 11 files): a `README.md` that says how a row runs, one file per group (`G01-routing-help.md` ...), and two baseline lists (`plugin-drift.md` for P1, `a6-baseline.md` for A6). Each file is in the guide format of 5.0.0: a header with `covers:`, then `### Tier A`, `### Tier B`, `### Tier C`, each step `#### <kind>: <name>` or `#### Step N` with the three blocks `**Do:**` (fenced commands, one shell per tier), `**Expected result:**` (exact lines where a script can match them, the exit code made visible by `echo "exit=$?"`) and `**Result:**` (filled by the runner, not a checkbox). A step may say `reuse: docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md Steps 4 to 15 (Do blocks)` instead of copying commands that are still right; the entry then carries only a fresh Expected line for 6.x, because every `5.0.0` string, `file:line` citation and `transcript N-M` reference in the old guides is stale (`research/guides.md` section 7 lists them per guide). The 5.0.0 guides are never edited: `docs/testing/v6.0.0/README.md` calls them unchanged history. The agent opens the row's `steps` file (named in the row issue's `Test plan`) and runs the tiers in order, one shell per tier because the guides' Tier B helpers (`$E`, `run()`, `gate()`) are defined in the first step and used later. A Tier C entry is the text typed into a live session and the file or screen checked afterwards. A step only a person can do (D5.9) stays inside its `GnnC` row and is marked `[PERSON]` in the step file; the session posts the evidence the person pastes, the row's `Runner` line says `live`, and the row stays `MISSING` until that evidence is posted; `human` is the `Runner` of a row whose steps are all `[PERSON]` (none today).
+**D5.7 Where the step text lives.** `docs/testing/release/` (new, in the repo, not in the skill): a `README.md` that says how a row runs, one file per group (`G01-routing-help.md` ...), and two baseline lists (`plugin-drift.md` for P1, `a6-baseline.md` for A6). Each file is in the guide format of 5.0.0: a header with `covers:`, then `### Tier A`, `### Tier B`, `### Tier C`, each step `#### <kind>: <name>` or `#### Step N` with the three blocks `**Do:**` (fenced commands, one shell per tier), `**Expected result:**` (exact lines where a script can match them, the exit code made visible by `echo "exit=$?"`) and `**Result:**` (filled by the runner, not a checkbox). A step may say `reuse: docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md Steps 4 to 15 (Do blocks)` instead of copying commands that are still right; the entry then carries only a fresh Expected line for 6.x, because every `5.0.0` string, `file:line` citation and `transcript N-M` reference in the old guides is stale (`research/guides.md` section 7 lists them per guide). The 5.0.0 guides are never edited: `docs/testing/v6.0.0/README.md` calls them unchanged history. The agent opens the row's `steps` file (named in the row issue's `Test plan`) and runs the tiers in order, one shell per tier because the guides' Tier B helpers (`$E`, `run()`, `gate()`) are defined in the first step and used later. A Tier C entry is the text typed into a live session and the file or screen checked afterwards. A step only a person can do (D5.9) stays inside its `GnnC` row and is marked `[PERSON]` in the step file; the session posts the evidence the person pastes, the row's `Runner` line says `live`, and the row stays `MISSING` until that evidence is posted; `human` is the `Runner` of a row whose steps are all `[PERSON]` (none today).
 
 **D5.8 Selection and tiers.** Every row is selected for every candidate: no light set, no path-based selection, no 50-commit or version signal (the owner asked for full regression coverage on 10 Dec). The tier of a step decides who runs it: Tier A and B by an agent, Tier C in an interactive live Claude Code session (an agent session in the Coder test template, section 8, or in a stand-in, or a person), never by `claude -p`. There is no headless fallback, so a candidate with no interactive session leaves every `GnnC` row `MISSING` and needs the owner's waiver (D6.9 case 4).
 
@@ -395,7 +394,7 @@ Every part below passed this check or was cut (section 15). The 13 cross-cutting
 | Part | The failure it prevents | Why nothing cheaper does |
 |---|---|---|
 | `commands/release-testing.md` and `SKILL.md` | The protocol is skipped or improvised | The repo rule: the command's blocking `## Activation` loads the skill; this is the pair pattern |
-| `refs/promote.md`, `refs/run.md` | A 300-line SKILL.md that loads everything for every wave | Two refs loaded per wave keep SKILL.md under 110 lines (the draft had three) |
+| `refs/promote.md`, `refs/run.md` | A 300-line SKILL.md that loads everything for every wave | Two refs loaded per wave keep SKILL.md short (the draft had three) |
 | `templates/catalogue.md` | The test list hidden in code | A table is data a script reads; adding a test is adding a row |
 | `tests/skills/test_release_testing_coverage.py` | A shipped command, skill, agent, hook or CLI command with no regression check, silently, for ever | The existing enumerators stop at the command roster and the agent pins; nothing lists skills, hooks or the CLI roster (inventory S10); one test of five assertions runs in CI on every pull request |
 | `docs/testing/release/` step files | An agent improvising what a row means; the steps of 5.0.0 lost | The step text must live where the agent reads it; reuse by reference keeps it small (D5.7) |

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/designs/sc-release-testing.md b/docs/designs/sc-release-testing.md
index 4d369a048..49ab3062d 100644
--- a/docs/designs/sc-release-testing.md
+++ b/docs/designs/sc-release-testing.md
@@ -394,7 +394,7 @@ Every part below passed this check or was cut (section 15). The 13 cross-cutting
 | Part | The failure it prevents | Why nothing cheaper does |
 |---|---|---|
 | `commands/release-testing.md` and `SKILL.md` | The protocol is skipped or improvised | The repo rule: the command's blocking `## Activation` loads the skill; this is the pair pattern |
-| `refs/promote.md`, `refs/run.md` | A 300-line SKILL.md that loads everything for every wave | Two refs loaded per wave keep SKILL.md short |
+| `refs/promote.md`, `refs/run.md` | A 300-line SKILL.md that loads everything for every wave | Two refs loaded per wave keep SKILL.md short (the draft had three) |
 | `templates/catalogue.md` | The test list hidden in code | A table is data a script reads; adding a test is adding a row |
 | `tests/skills/test_release_testing_coverage.py` | A shipped command, skill, agent, hook or CLI command with no regression check, silently, for ever | The existing enumerators stop at the command roster and the agent pins; nothing lists skills, hooks or the CLI roster (inventory S10); one test of five assertions runs in CI on every pull request |
 | `docs/testing/release/` step files | An agent improvising what a row means; the steps of 5.0.0 lost | The step text must live where the agent reads it; reuse by reference keeps it small (D5.7) |

Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=docs/designs/sc-release-testing.md:397 anchor="drop \"(the draft had three)\" only if the sentence no longer makes sense without it" chk=n,n,n,y family=line-398-parenthetical fix=restore " (the draft had three)" after "keep SKILL.md short" first=start origin=new: the edit dropped "(the draft had three)" although the sentence reads correctly with it kept, so the conditional instruction did not allow dropping it.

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
