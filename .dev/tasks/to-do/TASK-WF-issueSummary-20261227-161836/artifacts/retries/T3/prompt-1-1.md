59dd0bc38b59ca2ccaf31bc0b928d7bf8485d873
Review one task for spec compliance.

Task brief: ## Task 3: Fix the scope lines and the summary template of the cleanup audit

In `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md` (C-0939), remove the two inline commands that use `${0:-.}` (`Files in scope`, `File types`) and say that both come from the output of `scripts/repo-inventory.sh` on the parsed target in the discover step. Make the same change to the same two lines of `src/superclaude/commands/cleanup-audit.md` (R2:M5). In `templates/pass-summary.md` of the same skill (C-0940), add a `REVIEW` row to the aggregate table.

Acceptance criteria:
- T3.AC1: `SKILL.md` and `commands/cleanup-audit.md` (R2:M5) hold no `${0` text, and name the script as the source of the file count and file types.
- T3.AC2: The aggregate table of `templates/pass-summary.md` has a `REVIEW` row.
- T3.AC3: `tests/skills` tests that read the two files still pass.
- T3.AC4: `./artifacts/outcomes-part1.md` has a line for C-0939 and for C-0940.
Global constraints: - Delivery is in four parts, one per phase below, each with its own pull request. One `/sc:implement` run delivers exactly one part: it runs only that phase's tasks, stops at the end of the phase and leaves this package open for the next part. The first run delivers Part 1. The request that starts `/sc:implement` names that phase's task numbers as its scope (R2:M9). Each part's pull request is opened after its implement run ends, with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude`, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/` (R2:M3).
- Each task records one line per statement it handles in `./artifacts/outcomes-part<phase number>.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). The owner ordered on 2026-12-27 that no follow-up issues are filed, so `known note` replaces the issue's "moved to a named follow-up issue". These lines go into the pull request body of the part, where each `fixed` line also names its commit id (R2:M4).
- A security statement left open as a known note is marked `SECURITY OPEN` on its line.
- Most statements were not re-read by the audit report: read the real code first, and record `not a defect` with the line when the statement does not hold. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.
Start sha: 59dd0bc38b59ca2ccaf31bc0b928d7bf8485d873
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
index fdfdf31be7..1daa345c5c 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md
@@ -6,3 +6,5 @@
 - C-0786: fixed. Same script, header states the EXCLUDE form and blank patterns are dropped; test `test_blank_exclude_line_does_not_empty_the_list`.
 - C-0787: fixed. Same script classifies the list once; test `test_test_files_and_top_level_folders_are_classified` covers the single-pass output.
 - C-0733: fixed. `sc-release-testing-protocol/scripts/common.sh` filters by author with a 10000 limit and keeps standard error out of the JSON; tests `test_open_finds_the_parent_among_more_than_500_open_issues` and `test_open_ignores_a_warning_gh_prints_on_standard_error` in `tests/skills/test_release_testing_file_tests.py`.
+- C-0939: fixed. `sc-cleanup-audit-protocol/SKILL.md` and `commands/cleanup-audit.md` take the file count and types from `repo-inventory.sh`; wording change, no new test.
+- C-0940: fixed. `sc-cleanup-audit-protocol/templates/pass-summary.md` has a REVIEW row; wording change, no new test.
diff --git a/src/superclaude/commands/cleanup-audit.md b/src/superclaude/commands/cleanup-audit.md
index 6c470bf9ac..72ec8dd09f 100644
--- a/src/superclaude/commands/cleanup-audit.md
+++ b/src/superclaude/commands/cleanup-audit.md
@@ -22,8 +22,7 @@ personas: [analyzer, architect, devops, qa, refactorer]
 ## Target Scope
 
 - Target: $ARGUMENTS
-- Files in scope: !`find ${0:-.} -type f -not -path '*/.git/*' -not -path '*/node_modules/*' | wc -l`
-- File types: !`find ${0:-.} -type f | sed 's/.*\.//' | sort | uniq -c | sort -rn | head -10`
+- Files in scope and file types: taken from the output of the cleanup-audit skill's `scripts/repo-inventory.sh` run on the parsed target path in the discover step.
 
 ## Usage
 
diff --git a/src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md b/src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md
index 987331ec73..8cf1fd403e 100644
--- a/src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md
@@ -44,8 +44,7 @@ argument-hint: "[target-path] [--pass surface|structural|cross-cutting|all] [--b
 ## Target Scope
 
 - Target: $ARGUMENTS
-- Files in scope: !`find ${0:-.} -type f -not -path '*/.git/*' -not -path '*/node_modules/*' | wc -l`
-- File types: !`find ${0:-.} -type f | sed 's/.*\.//' | sort | uniq -c | sort -rn | head -10`
+- Files in scope and file types: taken from the output of `scripts/repo-inventory.sh` run on the parsed target path in the Discover step.
 
 ## Behavioral Flow
 
diff --git a/src/superclaude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md b/src/superclaude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md
index 7d7a485729..c92f4bc140 100644
--- a/src/superclaude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md
+++ b/src/superclaude/skills/sc-cleanup-audit-protocol/templates/pass-summary.md
@@ -12,6 +12,7 @@
 | Category | Count | % of Total |
 |----------|-------|-----------|
 | DELETE | N | % |
+| REVIEW | N | % |
 | CONSOLIDATE | N | % |
 | MOVE | N | % |
 | FLAG | N | % |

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
