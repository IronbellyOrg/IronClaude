c94b6a8c691465b58105319c04f9b11f698cfaa9
Review one task for spec compliance.

Task brief: ## Task 5: Run the repository checks, replay failures on a real clone of the base, and write the PRE-EXISTING block

Depends on: Task 3, Task 4

Covers R-009.

Run, from the worktree root, and save the combined output to `./artifacts/t5-checks.log`: `uv run pytest tests/skills/test_spec_panel_diffgate_fold.py tests/skills/test_spec_panel_review_loop.py tests/skills/test_review_severity_mapping.py tests/skills/test_review_loop_extension.py tests/skills/test_review_severity_rule.py tests/review tests/commands tests/recommend tests/core -q`, `make lint`, `make sync-dev` then `make verify-sync` (`make sync-dev` writes under `.claude/`, which is never staged), and the #878 front-matter check on both command copies (the first line is `---` and a later line is `---`: `awk 'NR==1{ if ($0!="---") exit 1; next } /^---$/{f=1; exit} END{exit !f}' <file>` exits 0 for each).

For each failing check, not only pytest (MF-2), replay it on the base with the same command form on the branch and on the base: a pytest failure by its node id alone; `make lint`; `make sync-dev` then `make verify-sync` as one pair, in that order (the clone has no `.claude/` until `make sync-dev` has run there); the front-matter awk command on the clone's copy of each command file (`$T/base/src/superclaude/commands/spec-panel.md` and `$T/base/plugins/superclaude/commands/spec-panel.md`). Base method, one shell block with `MB` read and guarded: `T=$(mktemp -d)`; `git clone -q --no-hardlinks --no-checkout "$PWD" "$T/base"`; `git -C "$T/base" checkout -q --detach "$MB"` (never name `origin/integration` inside the clone: there it is the worktree's local branch); copy `uv.lock` into `$T/base`; run the replay inside `$T/base` (for pytest, `uv run --frozen pytest <node id> -q`); remove the clone last with `rm -rf -- "${T:?}"`. A `git archive` extraction is not used: it has no `.git` and no `uv.lock`, and `tests/skills/test_review_severity_rule.py` (lines 35 to 44) runs `git ls-files` with `check=True`. Label a failure "also fails on the base" by check type (MF-2). Pytest: only when the base run exits 1 and the node id was collected there (exit 2, 4 or 5, or an uncollected id, such as the new fold test that does not exist at the base, means branch-only) and the branch's failure lines are a subset of the base's failure lines. A `make` check (`make lint`, or the `make sync-dev` then `make verify-sync` pair): only when the base output holds a recipe-error line (a line starting `make: ***`) and the branch's failure lines are a subset of the base's failure lines; the exit status is not the test, because GNU make exits 2 on a failed recipe. The awk check: only when it exits 1 on the clone's copy of that command file.

The log ends with a fixed block: a line `BASE: <full sha>` and then one line `PRE-EXISTING: <node id or check command>` (MF-2: a node id for pytest, the failing command for any other check) for every failure labelled "also fails on the base"; the pull request body quotes this block ("in the pull request body"). A failure only on this branch is fixed inside the allowed files, or written to `.dev/issues/877/blocker.md`, and the task stops.

Acceptance criteria:
- [T5.AC1] `./artifacts/t5-checks.log` shows each of `make lint`, `make verify-sync` and both front-matter checks either passing or listed as `PRE-EXISTING:` in the `BASE:` block (MF-2), and ends with the `BASE:` block.
- [T5.AC2] Every pytest failure in the log appears either as a `PRE-EXISTING:` line (MF-2: for a pytest node the base replay exited 1 and collected it; for a `make` check the base output held a recipe-error line; for the awk check the base replay exited 1) or as fixed; any number of pre-existing failures is allowed, none is excluded by name, and none is labelled pre-existing from a pytest replay that exited 2, 4 or 5.
- [T5.AC3] `git status --short` lists no path under `.claude/` as staged.
Global constraints: - Files that may change: the two command files above, one new test file `tests/skills/test_spec_panel_diffgate_fold.py`, and expectation lines in existing tests only where one fails because of the new wording (the wording below keeps every phrase those tests pin, so no such edit is expected). The files of this package (its `artifacts/` folder and progress ledger) change as well.
- Edit only Review Loop bullets 5 and 6 in each command copy. Bullets 1 to 4 and 7, the `## Review-loop prompts (hard gate)` section and the `## Unattended mode` section stay byte-identical. No new section, flag, ledger or helper program. Nothing from the Diffgate archive is copied.
- The plugin copy is already out of step with the source copy (it has no `## Unattended mode` section and `--unattended` appears on 1 line there against 4 in the source copy). Record that difference in the test; do not bring the rest of the plugin copy in step.
- `src/superclaude/rules/prompts/document_review_loop_prompts.md` and its `fixmap-v1` block are not edited.
- Five cases exist only for the archived Diffgate program and are not written, in the plan and in the test docstring: stale baseline, duplicated finding id, out-of-order review, edit spanning a section boundary, incorrect fix mapping. A prose fold has nothing to run them against.
- The tests are static text checks of both command copies. They do not claim that a model obeys the prose.
- Never stage anything under `.claude/` (the output of `make sync-dev`). The pull request goes to `IronbellyOrg/IronClaude`, base `integration`. Pull request 1035 is merged and is not touched.
- The base commit is named only as the output of `git merge-base HEAD origin/integration` (today `ca3435a9b`), never by the moving ref alone. Every shell call starts a fresh shell, so no variable survives from one call to the next: each block that needs the base locates the package with `PKG=$(ls -d .dev/tasks/*/TASK-WF-foldDiffgate2-20261202-000932 | head -n 1)`, reads `MB=$(cat "$PKG/artifacts/base-sha.txt")` and stops unless `: "${MB:?}"` and `git cat-file -e "$MB^{commit}"` both succeed.
- Never use the git stash or `git worktree add`. A temporary directory is made with `T=$(mktemp -d)` and removed only with `rm -rf -- "${T:?}"`, and only after the thing it protects has been verified.
- A check that fails also on the base commit is reported as pre-existing, not marked invalid. A failure only on this branch is fixed inside the allowed files or written to `.dev/issues/877/blocker.md`.
Start sha: c94b6a8c691465b58105319c04f9b11f698cfaa9
Diff against the start snapshot: 
--- new file since the start snapshot: .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t5-checks.log ---
== main pytest run
tests/commands/test_graph_command.py ................................... [ 55%]
.................                                                        [ 56%]
tests/commands/test_help_command.py ......                               [ 56%]
tests/commands/test_help_text_fixes.py .................                 [ 57%]
tests/commands/test_impact_command.py .................................. [ 59%]
...............................................                          [ 62%]
tests/commands/test_issue_command.py ................................... [ 64%]
......................                                                   [ 65%]
tests/commands/test_pragmatic_plain_english.py .....                     [ 66%]
tests/commands/test_research_command.py ..                               [ 66%]
tests/commands/test_routing_plugin_parity.py ......                      [ 66%]
tests/commands/test_sweep_command.py ................................... [ 68%]
........................................................................ [ 72%]
..............                                                           [ 73%]
tests/commands/test_workflow_command.py .......................          [ 74%]
tests/commands/test_worktrees_command.py .............                   [ 75%]
tests/recommend/test_best_model.py ........                              [ 76%]
tests/recommend/test_cache.py ...............                            [ 77%]
tests/recommend/test_cli_registration.py ....                            [ 77%]
tests/recommend/test_dispatch.py ...............                         [ 78%]
tests/recommend/test_eval_pipeline.py .....                              [ 78%]
tests/recommend/test_plugin_eval.py ........                             [ 78%]
tests/recommend/test_routing_refresh.py ................................ [ 80%]
........................................................................ [ 85%]
.......................................                                  [ 87%]
tests/recommend/test_telemetry.py .........                              [ 87%]
tests/core/test_claude_md_routing_block.py ......                        [ 88%]
tests/core/test_claude_md_worktree_rule.py .....                         [ 88%]
tests/core/test_codegraph_guide.py ...............                       [ 89%]
tests/core/test_default_branch_agreement.py .                            [ 89%]
tests/core/test_how_we_work_routing_table.py ........................... [ 90%]
...................................                                      [ 93%]
tests/core/test_how_we_work_worktree_policy.py ......................... [ 94%]
........................................................................ [ 98%]
...........                                                              [ 99%]
tests/core/test_orca_session_launch_guidance.py .....                    [ 99%]
tests/core/test_research_config.py ....                                  [ 99%]
tests/core/test_research_routing_rule.py ...                             [100%]

======================= 1714 passed, 1 skipped in 17.03s =======================
main-pytest-exit=0
== make lint

=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
  ✅ [Check 11]: no contract-constant duplications

=== Checks 5/7: NEEDS DESIGN (skipped) ===
  ℹ️  Check 5 (inline protocol detection) — pending design
  ℹ️  Check 7 (activation references correct skill) — pending design

=== Summary ===
  Errors:   0
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))
Running linter...
uv run ruff check .
All checks passed!
make-lint-exit=0
== make sync-dev
🔄 Syncing src/superclaude/ → .claude/ for local development...
✅ Sync complete.
   Skills:    29 directories
   Agents:    54 files
   Commands:  37 files
   Hooks:     20 files
   Templates: 52 files
make-sync-dev-exit=0
== make verify-sync
  ✅ modularization-template-review/pipeline-complete_report_template.md
  ✅ modularization-template-review/qa-source-fidelity_template.md
  ✅ modularization-template-review/qa-research-depth_report_template.md
  ✅ modularization-template-review/web-research_template.md

=== Installer Registration ===
  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js

=== Hooks Cross-Consistency ===
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
make-verify-sync-exit=0
front-matter src/superclaude/commands/spec-panel.md exit=0
front-matter plugins/superclaude/commands/spec-panel.md exit=0
== staged paths under .claude/ (expect none)
none
== result: every check passed (main pytest exit 0 with 1714 passed and 1 skipped; make lint, make verify-sync and both front-matter checks exit 0); no failure exists, so no base replay in a clone was needed and no PRE-EXISTING line is written
BASE: ca3435a9bd91feccad28811a70d9d692baa1887e

--- end of .dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000932/artifacts/t5-checks.log ---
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
