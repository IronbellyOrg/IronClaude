481b5cb9a25f77312cfd6bff83160a0c63e4fd34
Review one task for spec compliance.

Task brief: ## Task 1: Correct the role-value sentence and the row-expansion comments

C-0957: state one role-flag exception list, confirmed against each script (the scripts win), in three places: the `<skill base>` paragraph of `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, the `Resolve <R>` bullet of the same file, and that bullet in `src/superclaude/commands/release-testing.md`. The list: `preflight.sh`, `build-template.sh` and `live-session.sh` take no role flag; `run-test.sh` and `record.sh check` take only `--staging`. Update the quoted sentence in `tests/commands/test_release_testing_command.py`. C-0838: in `scripts/file-tests.sh` keep the one `Expansion` header paragraph that matches the code, delete the other and finish its cut-off sentence; in `scripts/common.sh` correct the `select_rows` comment that names a `GnnC` row.

Acceptance criteria:
- T1.AC1: All three places state the same exception list, it matches the scripts, and `tests/commands/test_release_testing_command.py` and `tests/skills/test_release_testing_protocol.py` pass.
- T1.AC2: No comment in the two scripts describes a `GnnC` row that the code does not make.
- T1.AC3: Start state: none, launch path unchanged: src/superclaude/commands/release-testing.md:63
- T1.AC4: `./artifacts/outcomes-part2.md` has a line for C-0957 and for C-0838.
Global constraints: - One pull request against `integration` on `IronbellyOrg/IronClaude`; its body says `Refs IronbellyOrg/IronClaude#1782`.
- Each task records one line per statement it handles in `./artifacts/outcomes-part2.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). No follow-up issues are filed. These lines go into the pull request body, where each `fixed` line also names its commit id. A security statement left open is marked `SECURITY OPEN`.
- Read the real code first. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.
Start sha: 481b5cb9a25f77312cfd6bff83160a0c63e4fd34
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-releaseTestP2-20261227-181755/artifacts/outcomes-part2.md b/.dev/tasks/to-do/TASK-WF-releaseTestP2-20261227-181755/artifacts/outcomes-part2.md
new file mode 100644
index 0000000000..2d0b265461
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-releaseTestP2-20261227-181755/artifacts/outcomes-part2.md
@@ -0,0 +1,4 @@
+# Outcomes, Part 2
+
+- C-0957: fixed. The role-flag exceptions are stated alike in `sc-release-testing-protocol/SKILL.md` (two places) and `src/superclaude/commands/release-testing.md`; test `tests/commands/test_release_testing_command.py` quotes the new sentence.
+- C-0838: fixed. `scripts/file-tests.sh` keeps one `Expansion` paragraph, with the sentence on when a row is for a human moved into it; the `select_rows` comment in `scripts/common.sh` no longer names a `GnnC` row. `docs/testing/release/a6-baseline.md` rows moved with the removed lines; `tests/skills/test_release_testing_baselines.py` passes.
diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index f55dc67923..538fc2aa4d 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -29,13 +29,13 @@ src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:72
 src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:290
 src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:294
 src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:300
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:133
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:214
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:300
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:130
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:211
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:297
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:334
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:337
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:340
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:498
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:501
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:504
 src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh:41
 src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:215
 src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:216
diff --git a/src/superclaude/commands/release-testing.md b/src/superclaude/commands/release-testing.md
index 8dbf6aea92..46c5eea1df 100644
--- a/src/superclaude/commands/release-testing.md
+++ b/src/superclaude/commands/release-testing.md
@@ -60,7 +60,7 @@ One fixed result block, printed last and also after a stop (a stop of the skill,
 ## Boundaries
 
 **Will:**
-- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/preflight.sh` and `scripts/build-template.sh`.
+- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/preflight.sh`, `scripts/build-template.sh` and `scripts/live-session.sh` (no role flag) and `scripts/run-test.sh` and `scripts/record.sh check` (only `--staging`).
 - Read GitHub before every write; rerun safely after an interruption.
 - File every issue unassigned, and ask the owner nothing before filing.
 - Wait for pull requests in the background instead of stopping, and run the same command again when one lands.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index 61e191361a..e5ffc12131 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -14,7 +14,7 @@ mcp-servers: []
 
 The command (`~/.claude/commands/sc/release-testing.md`) has validated the arguments: the optional `--commit <sha>`, `--fast` (file and run only the catalogue rows whose safety column is yes), `--coder-repo <owner/repo>` and `--coder-workflow <file>`. Running it is the owner's "promote now", and nothing is asked before anything is filed: every issue is filed unassigned. The session waits for pull requests instead of stopping, files an issue for each Medium finding, and posts GO itself on a PASS verdict. The one stop for the owner is the escalation after two failed fix rounds. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run.
 
-`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of the `PREFLIGHT` line; every script command takes them except `scripts/preflight.sh`, `scripts/build-template.sh` and `scripts/live-session.sh` (no role flag) and `scripts/run-test.sh` (only `--staging`).
+`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-release-testing-protocol/` when installed; the project `.claude/skills/sc-release-testing-protocol/` copy in a dev checkout). Read skill files from the installed copy first and the project copy second. Every `scripts/...` path below is relative to `<skill base>`; run each script from the repo root. `ROLES` in a command line means `--development <role value> --staging <role value> --release <role value>`, the three values of the `PREFLIGHT` line; every script command takes them except `scripts/preflight.sh`, `scripts/build-template.sh` and `scripts/live-session.sh` (no role flag) and `scripts/run-test.sh` and `scripts/record.sh check` (only `--staging`).
 
 ## Files of this skill
 
@@ -165,7 +165,7 @@ A refusal is not a STOP code: it has a token, and the token has its own row belo
 
 ## Will Do
 
-- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/preflight.sh` and `scripts/build-template.sh`.
+- Resolve `<R>` from `origin` only, and pass the three role values to every script except `scripts/preflight.sh`, `scripts/build-template.sh` and `scripts/live-session.sh` (no role flag) and `scripts/run-test.sh` and `scripts/record.sh check` (only `--staging`).
 - Read GitHub before every write; rerun safely after an interruption.
 - File every issue unassigned, and ask the owner nothing before filing.
 - Wait for pull requests in the background instead of stopping, and run the same command again when one lands.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index a0977343cb..132a33952c 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -471,7 +471,7 @@ tests_mode() {
 }
 
 # select_rows: run after expand_rows and read_subs. Full mode changes nothing. Fast mode keeps in
-# ROWS_JSON only the rows whose safety is yes (a Gnn goes with its GnnC row). Before that it
+# ROWS_JSON only the rows whose safety is yes. Before that it
 # refuses mode_conflict when a sub-issue of the running login under the parent carries the row
 # marker of an expanded row whose safety is not yes: a fast parent never files one, so its mode
 # line was edited after filing or an older copy filed it. It refuses bad_catalogue when no row is
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
index b5561c38ed..1d4f33956a 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
@@ -69,16 +69,13 @@
 #   issue type Test, the label enhancement or the helper is missing.
 #   Expansion: a group row Gnn becomes one row with the Tier A and B entries of its step file,
 #   then its Tier C entries; its Runner is live when the step file at X has a '#### ' entry under
-#   '### Tier C', else agent. Every other row is taken as it is, with
+#   '### Tier C', else agent. Every other row is taken as it is, with the entry
+#   '#### row: <id>' of its step file. A row is human by the rule of human_rows in common.sh: its
+#   Runner line is human, its title carries '(human)' and its Complexity is Complex.
 #   Fast parent (the mode line of open): only the catalogue rows whose safety is yes are filed,
 #   set and counted (select_rows in common.sh), so a rerun or a resume files the same rows. A
 #   sub-issue of the login that already holds the row marker of a row whose safety is not yes
 #   refuses mode_conflict before anything is created; a full parent files every row.
-#   Expansion: a group row Gnn becomes Gnn (the Tier A and B entries of its step file, run by an
-#   agent) and, when the step file at X has a '#### ' entry under '### Tier C', GnnC (the Tier C
-#   entries, run in a live session, Complexity Complex). Every other row is taken as it is, with
-#   the entry '#### row: <id>' of its step file. A row is human by the rule of human_rows in
-#   common.sh: its Runner line is human, its title carries '(human)' and its Complexity is Complex.
 #   Per row: the sub-issues of the parent (gh api repos/<R>/issues/<P>/sub_issues --paginate),
 #   only those written by the running login, are searched for the line
 #   '<!-- sc:release-testing row=<id> parent=<P> -->'; found: 'EXISTS <id> #<n>'; else
diff --git a/tests/commands/test_release_testing_command.py b/tests/commands/test_release_testing_command.py
index 076f133461..ef64374bb6 100644
--- a/tests/commands/test_release_testing_command.py
+++ b/tests/commands/test_release_testing_command.py
@@ -254,7 +254,9 @@ def test_the_boundaries_carry_the_template_build_and_its_exceptions():
     ) in will
     assert (
         "Resolve `<R>` from `origin` only, and pass the three role values to every script "
-        "except `scripts/preflight.sh` and `scripts/build-template.sh`."
+        "except `scripts/preflight.sh`, `scripts/build-template.sh` and "
+        "`scripts/live-session.sh` (no role flag) and `scripts/run-test.sh` and "
+        "`scripts/record.sh check` (only `--staging`)."
     ) in will
     assert (
         "Start a fourth pass on one candidate, or write to the Coder repo other than the one "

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
