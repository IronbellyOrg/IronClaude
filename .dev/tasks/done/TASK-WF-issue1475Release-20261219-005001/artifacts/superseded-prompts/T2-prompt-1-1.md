319343d6d24ad8f2c08cd4327f531e3178cbac50
Review one task for spec compliance.

Task brief:
## Task 2: Let the shared flag reader take a baseline

Edit `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, function `parse_flags`: add `--baseline` to the accepted names (line 95), to the branch-name value check that `development | staging | release | coder-ref` already share (line 113), and one assignment `baseline) BASELINE_ARG=$value ;;` (line 156 onward), with `BASELINE_ARG=""` in the State block (line 25 onward). No `need_set` change: the runner decides whether a row needs it. This is the only change to `common.sh`.

Dependents (all call `parse_flags` and must be unaffected): `scripts/record.sh`, `scripts/file-tests.sh`, `scripts/promote.sh`, `scripts/build-template.sh`.

Acceptance criteria:
- T2.AC1: `parse_flags "baseline" --baseline <tag>` sets `BASELINE_ARG`; a value that starts with a dash or holds `..` is refused with the same usage error as for `--development`.
- T2.AC2: The existing tests of the four scripts that source `common.sh` still pass: `uv run pytest tests/skills/test_release_testing_record.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_promote.py tests/skills/test_release_testing_build_template.py`.
- T2.AC3: Start state: none, launch path unchanged: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:95

Depends on: Task 1


Global constraints:

- Clay's "Build small" order of 18 Dec binds this plan: reuse what exists (`step_entries`, `load_steps`, `catalogue_rows`, `origin_repo`, `make_work`, `parse_flags`, the evidence form `record.sh result` checks, and `e2e-install.sh`), copy no stage logic, and add no framework, option, configuration file, module or test the issue does not ask for.
- Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The models for shape and size are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Tests cover script behaviour only: one small test per behaviour the issue names, added to an existing test file where one fits. No test pins prose, no test per error code, no broken copy tests, no edge case matrix.
- Prose says what the session does; rules live in the script. No new rules and no new rules file about how skills are designed.
- Plain English, plain ASCII punctuation (no em or en dashes) in every changed text. A script types no branch name and no version tag (`tests/skills/test_release_testing_e2e_install.py` checks the install script for both).
- The new `CHANGELOG.md` heading under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
- Edit under `src/superclaude/` and `docs/` only, never under `.claude/`; run `make sync-dev` and `make verify-sync` afterwards.
- Only the sub-issue 7 work: the runner does not run Tier C, `GnnC` rows, row `R1` or any `[PERSON]` step, and it decides no verdict.


Start sha: 319343d6d24ad8f2c08cd4327f531e3178cbac50

Diff against the start snapshot (produced by: git diff <start tree> <current tree>, untracked files included, the package folder .dev/tasks and .dev/issues left out; the repository root is the current directory):
```diff
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index 78fa6317e..6df5e356d 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -26,6 +26,7 @@ SUBCMD=""
 DEV=""
 STG=""
 REL=""
+BASELINE_ARG=""
 COMMIT=""
 PARENT_ARG=""
 PR=""
@@ -92,7 +93,7 @@ parse_flags() {
     SEEN_FLAGS=" "
     while [ $# -gt 0 ]; do
         case "$1" in
-            --development | --staging | --release | --commit | --parent | --pr | --team | --assignees | --row | --file | --decision | --repo | --head | --follow-up | --coder-repo | --coder-workflow | --coder-ref) ;;
+            --development | --staging | --release | --baseline | --commit | --parent | --pr | --team | --assignees | --row | --file | --decision | --repo | --head | --follow-up | --coder-repo | --coder-workflow | --coder-ref) ;;
             *) usage_error "unknown argument: $1" ;;
         esac
         name=${1#--}
@@ -110,7 +111,7 @@ parse_flags() {
         value=$2
         [ -n "$value" ] || usage_error "$1 needs a value"
         case "$name" in
-            development | staging | release | coder-ref)
+            development | staging | release | baseline | coder-ref)
                 [[ "$value" =~ ^[A-Za-z0-9._/-]+$ ]] && [[ "$value" != -* ]] && [[ "$value" != *..* ]] ||
                     usage_error "the value of $1 is not a branch name"
                 ;;
@@ -157,6 +158,7 @@ parse_flags() {
             development) DEV=$value ;;
             staging) STG=$value ;;
             release) REL=$value ;;
+            baseline) BASELINE_ARG=$value ;;
             commit) COMMIT=$value ;;
             parent) PARENT_ARG=$value ;;
             pr) PR=$value ;;
```
Codegraph context: index_state: absent; checked_at: 2026-12-19T00:53:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1475; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1475. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: no dependents outside the touched files were found by the orchestrator beyond the ones named in the task.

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
