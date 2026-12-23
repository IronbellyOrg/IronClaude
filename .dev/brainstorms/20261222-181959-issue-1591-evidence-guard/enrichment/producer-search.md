# Producer search: bulky evidence in .dev/ and PRs (issue 1591)

Read-only search, 2026-12-22. Source of truth: src/superclaude/. Rows carry file:line read in this session; UNVERIFIED marks gaps.

## Producers

| file:line | what it tells agent/code to write | where it lands | bulky? | change needed |
|---|---|---|---|---|
| src/superclaude/skills/sc-implement-protocol/refs/retry.md:58-61 | On each failed attempt write `review-<k>.md`, `approach-<k>.md`, `extras-<k>.log` (raw Q6 lint/typecheck/test output) | `<pkg>/artifacts/retries/T<id>/` (managed, tracked via `.dev/tasks`) or `.dev/implement/<slug>/retries/` | yes: `extras-<k>.log` is raw gate output | route `extras-*.log` to archive; keep a 1-line summary + hash in `review-<k>.md` |
| .../sc-implement-protocol/refs/retry.md:23 | Layout list of retry files incl. `attempt-<k>.diff`, `revert-<k>.log`, `prompt-<k>-<j>.md`, `notes.md` | same per-task folder | yes (diffs, prompts) | decide which of these stay committed |
| .../sc-implement-protocol/refs/retry.md:441, 229-235 | Revert block MOVES a failed attempt's cited `./artifacts/*` files to `retries/T<id>/artifacts-<k>/` (never deleted) | `<pkg>/artifacts/retries/T<id>/artifacts-<k>/` | yes: whole evidence files kept per attempt | archive instead of keep-in-package; moves are the reason files accumulate |
| .../sc-implement-protocol/refs/qa.md:367 (also SKILL.md:122, qa.md:317, 181) | Orchestrator saves the EXACT reviewer prompt as `<retries>/T<id>/prompt-<k>-<j>.md`, line 1 = start sha | `<pkg>/artifacts/retries/T<id>/prompt-*.md` | yes: full prompt incl. `{diff}` slot | archive; FINAL compare (qa.md:297) needs a hash/template-id instead of file text |
| .../sc-implement-protocol/refs/qa.md:374 + managed-workspace.md:37 | Defective saved prompt moved (never deleted) to `<pkg>/artifacts/superseded-prompts/` + `README.md` | `<pkg>/artifacts/superseded-prompts/` | yes | archive |
| .../sc-implement-protocol/refs/managed-workspace.md:33 | Task-owned evidence and delegate output live under `<pkg>/artifacts/`, cited as `./artifacts/<file>:<line>` in ledger `evidence=` | `<pkg>/artifacts/` | yes | citation form must keep working for archived logs (see ledger.md:51,248,259) |
| .../sc-implement-protocol/refs/managed-workspace.md:34 | Delegates (`sc:adversarial`, `sc:reflect`) write under `<pkg>/artifacts/<name>/`, `reflect/<mode>-<runid>/` | `<pkg>/artifacts/<name>/` | yes (whole delegate output trees) | archive delegate trees; commit return-contract + report only |
| .../sc-implement-protocol/refs/ledger.md:51, 248, 259 | Ledger tokens `notes@./artifacts/retries/T<id>/notes.md:<a>-<b>` and `evidence=./artifacts/<file>:<line>`; example `./artifacts/t1-test.log:3` | `progress.md` ledger citing files | no (cites) | citation scheme needs an archive-aware form |
| .../sc-implement-protocol/refs/qa.md:75 | "Copied log value" rule: delivered text quoting a saved log or command-output file must be a substring of an anchor line in it | reads saved logs | no | the rule assumes the log is on disk in the package |
| .../sc-implement-protocol/refs/qa.md:311 | FINAL reviewer reads `path:line` evidence from current files AND the package's `./artifacts/` logs | package `artifacts/` | no | FINAL must be able to read archived logs or accept summaries |
| .../sc-implement-protocol/refs/commit-step.md:151 | Saves first 40 lines of a commit-hook refusal to `commit-refused-<n>.log` | `<pkg>/artifacts/commit-refused-<n>.log` or `<run-dir>/` | small (40 lines) | low priority |
| .../sc-implement-protocol/SKILL.md:87 | Record codegraph run state and `graph:*` tokens in `codegraph.md` | `<pkg>/artifacts/codegraph.md` | no (small) | none |
| .../sc-implement-protocol/SKILL.md:155, 184-186 | Q6 EXTRAS: run lint/typecheck/tests; ledger records `lint=`/`test=` tokens only | ledger line | no | none; raw output only lands via retry.md:61 or when a task AC names a log |
| .../sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:29 (also :24, quality-gates.md:22) | Template tells the plan author: evidence/generated output a task owns goes under `./artifacts/` e.g. `./artifacts/t2-test.log`; example `evidence: ./artifacts/t4-lc2.log` | task ACs in every generated plan | yes (plans prescribe `.log` evidence files) | change template wording so evidence ACs cite summary files, raw logs go to archive |
| .../sc-workflow-protocol/SKILL.md:29,41,65 | Writes `<pkg>/artifacts/codegraph-grounding.md` | `<pkg>/artifacts/` | no (small) | none |
| .../sc-workflow-protocol/scripts/remediate.py:61-64, 1044 | Writes `artifacts/plan.diff`, `prior-findings.md`, `old-plan.md`, `revision-log.md` per plan revision | `<pkg>/artifacts/` | medium (old plan copies, diffs) | candidate for archive; `prior-findings.md` is read by later gates (remediate.py:1471, 2100) so keep or summarise |
| .../sc-pr-submit-protocol/refs/loop-guard.md:77-84 | Default output dir `<repo>/.dev/pr-monitor/pr-<N>-<ts>/` holds run JSONL, `validation/round-<N>/` (per-round stdout/stderr + exit codes), `troubleshoot/round-<N>/` (prompts/outputs) | `.dev/pr-monitor/` | yes | already gitignored (`.gitignore:257`); not committed; PR body is the other channel (see Gaps) |
| .../sc-pr-submit-protocol/refs/conflict-intent.md:18-21, 97 | `collect-conflict-evidence.sh --out <cycle_dir><n>/` writes stage files, `diff-ours.txt`, `diff-theirs.txt`, `log.txt`, `resolution.md`; "every attempt's record and evidence directories stay in the output dir" | `<output-dir>/sync/<cycle_id>/a<attempt>/` | yes | under `.dev/pr-monitor/` so ignored |
| .../sc-pr-submit-protocol/SKILL.md:375-380 | VAL gates run `uv run pytest`, `make test`, `make lint`, `ruff format --check`, `make verify-sync`; output goes to `validation/round-<N>/` | `.dev/pr-monitor/.../validation/` | yes | already ignored; nothing tells the agent to paste it into the PR |
| .../sc-reflect-protocol/SKILL.md:581-583 | Verification runs capture stdout/stderr (cap 50 KB each), appended to `<output>/verify-logs/invocations.yaml` with `stdout_path`/`stderr_path` | `<output>` = `.dev/reflect/<mode>-<slug>-<ts>/` by default (commands/reflect.md:100) | yes (up to 50 KB per call) | `.dev/reflect` is tracked (72 MB in this tree) |
| .../sc-troubleshoot-protocol/SKILL.md:210 | CI job log fetched to `<output-dir>/job-<id>.log` before reading a verdict | `.dev/troubleshoot/<slug>-<ts>/` (commands/troubleshoot.md:56) | yes (CI job logs) | `*.log` is gitignored (`.gitignore:86`), so job logs are not committed; rest of the folder is |
| .../sc-troubleshoot-protocol/SKILL.md:531, 543, 645; refs/hypothesis-card-template.md:24,124 | Evidence section cites `file:line`; hypothesis cards embed "captured stdout/stderr" of executed reproducers; `*.stream.jsonl`, `<output-dir>/artifacts/**` | `.dev/troubleshoot/<run>/` | yes | cards embed raw output; cited `file:line` points inside those files |
| .../sc-auggie-review-protocol/SKILL.md:180, 299 | `> <output-dir>/auggie-raw-<chunk>.json 2>> <output-dir>/auggie-stderr.log`; `audit.log` with every invocation | `.dev/reviews/<target-slug>-<ts>/` (commands/auggie-review.md:55) | yes (raw JSON) | raw JSON tracked unless output dir is ignored |
| src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:59, 309-310 | `adversarial/` holds six artifacts incl. `debate-transcript.md`, cited by later steps | `.dev/brainstorms/<ts>-<slug>/` (commands/brainstorm.md:62) | medium (debate transcripts) | `.dev/brainstorms` is tracked (79 MB in this tree); candidate for archive of transcripts |
| src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:95; templates/run-report.md:37 | "Capture the merged design + transcript" under `.dev/eval-workspaces/cli-eval/design/`; per-eval `logs.jsonl`, `tty.transcript` named in the run report | `.dev/eval-workspaces/` (outside this search by brief); `.dev/eval-runs/` (`.gitignore:246`) | yes | eval-runs already ignored; eval-workspaces is not |
| src/superclaude/skills/sc-post-release-protocol/SKILL.md:253, 304; templates/post-release-report.md:56 | Capture the install transcript; report holds "the full e2e validation transcript"; cites a saved transcript path | `<output-dir>/post-release-report.md` and a transcript file | yes (full transcript inside the report) | commit a summary + transcript path, not the transcript |
| src/superclaude/skills/sc-issue-protocol/refs/chains.md:65 | Save `/sc:recommend` output verbatim to `.dev/issues/<N>/recommend.md` | `.dev/issues/<N>/` (tracked) | small | none |
| src/superclaude/core/WORKER-CONTRACT.md:111, 471 | Coordinator runs `/sc:handoff <log> --output <path>` to save a prior agent's session log into a handoff document before a restart | handoff document (path set per brief; default UNVERIFIED) | possibly | confirm handoff size rules; not read in full |
| src/superclaude/commands/implement.md:60, 62 | Inline prompt persisted to `.dev/implement/<slug>/source.md`; legacy ledger under `.dev/implement/` | `.dev/implement/<slug>/` (tracked, legacy) | small | none |
| scripts/worktree_cleanup.py:81-82 | Cleanup treats `.dev/issues/<N>/gate-*.log` and `gate-*.txt` as gate output "never saved, deleted at retire" | `.dev/issues/<N>/gate-*.{log,txt}` | yes | NO producer in src/, scripts/, .github/, Makefile names these files (only the cleanup script and its tests do): the convention exists only as a delete rule. `*.log` is ignored by `.gitignore:86`, `*.txt` is not |
| Makefile:547-571 | `make eval-skill` and `make reflect-eval` create `.dev/eval-workspaces/<name>/` and `iterations/<ts>/` and run a grader into it | `.dev/eval-workspaces/sc-reflect/iterations/<ts>/` | yes (grader output) | eval-workspaces is tracked (35 MB) |
| src/superclaude/cli/eval/artifact_layout.py:76 | `RUN_DIR_PREFIX = .dev/eval-runs`, per-run `<date>/<run-id>/` | `.dev/eval-runs/` | yes | already ignored (`.gitignore:246`) |
| src/superclaude/cli/swarm/config.py:47 | `DEFAULT_OUTPUT_DIR = .dev/swarm-state` | `.dev/swarm-state/` | unknown | no `.gitignore` line names it; UNVERIFIED whether another pattern ignores it |
| src/superclaude/cli/contract.py:4, 202; src/superclaude/cli/sweep/commands.py:143 | Copy worker return contracts to `.dev/run-contracts/`; sweep reports to `.dev/sweeps/` | `.dev/run-contracts/`, `.dev/sweeps/` | no | both ignored (`.gitignore:263,265`) |
| (no producer found) `.dev/tasks/done-archive/*.tgz`, `.dev/issues/757/**/s8-all.jsonl`, `.dev/experiments/346-validation.tgz` | Tracked files of 10-46 MB (measured below); no skill, command or script in src/, scripts/ or Makefile names them | hand-made | yes | origin UNVERIFIED; only a commit-time guard would catch them |
| sc-cleanup-audit-protocol, sc-release-*, sc-closeout-protocol, sc-sweep-protocol, sc-impact-protocol, sc-graph-protocol | Searched for tee, redirect, log, transcript, stdout wording: no instruction to save bulky command output found (matches were `audit.log` or one-line stdout contracts) | n/a | no | none; sc-release-* output paths not read in full (UNVERIFIED) |

## Existing guards and archive

- `.pre-commit-config.yaml:30-31`: `check-added-large-files` with `--maxkb=1000`, no `exclude`. Measured: tracked `.dev/tasks/done/TASK-WF-remediationSourc-20261222-034024/artifacts/t6-make-test-first-run.log` is 5,158,081 bytes, so this guard did not stop it. Whether pre-commit is installed in worker worktrees, or the commit skipped it, is UNVERIFIED (a probe of the hooks folder was blocked by the launch-level guard).
- `.pre-commit-config.yaml:142-162`: the only local hooks are `block-claude-generated-mirrors` and `verify-bare-review-mirror-matches-src`. `default_stages: [commit]` at line 165. Nothing checks `.dev/` size, `.log` or `prompt-*`.
- `.gitignore:85-86`: `logs/`, `*.log`. `.gitignore:89`: `!.dev/releases/**/artifacts/**/fixture-*.log`. `.gitignore:90-92`: `!.dev/tasks/**/logs/` and `!.dev/tasks/**/*.log` re-allow (comment: "the log rules above must not hide package evidence"). This is why `<pkg>/artifacts/*.log` is committed. `.gitignore:272` ignores only `.dev/releases/**/results/phase-*-task-*-output.txt` (its comment cites the 1 MB threshold). Lines 246, 257, 261, 263, 265 ignore `.dev/eval-runs/`, `.dev/pr-monitor/`, `.dev/sprint-state/`, `.dev/sweeps/`, `.dev/run-contracts/`.
- `src/superclaude/hooks/scripts/launch-level-pre-push.sh:1-17`: a push guard for protected refs (main, master, integration, staging) and the full-submit branch rule; it has no size or path rule. No stage list was found in it (grep).
- `src/superclaude/hooks/scripts/reject-workspace-writes.sh:1-25`: PreToolUse deny for `.claude/skills/*-workspace/**` only. `worker-stop-guard.sh` mentions `.dev` only in comments (lines 9, 11).
- `.github/workflows/`: boundary-guard.yml, ci-trial.yml, contract3-generator-constraint-lint.yml, test.yml. A grep for maxkb, large, size, `du -`, `wc -c` found nothing. `test.yml:59,108,187` and `ci-trial.yml:84` use `actions/upload-artifact@v4` (logs go to Actions artifacts, not into the repo).
- `pyproject.toml:107-111`: pytest `addopts = ["-v", "--strict-markers", "--tb=short"]`. `-v` lists every test; inference (UNVERIFIED) that this is why a full `make test` log is about 43,000 lines.
- `src/superclaude/cli/audit/gitignore_checker.py` (imported by tests/audit/test_gitignore_checker.py:10): flags files tracked despite `.gitignore` patterns; whether it is wired to a hook is UNVERIFIED (not read).
- `scripts/worktree_cleanup.py` (archive verb), read:
  - Lines 13-14, 2605-2611: only untracked and ignored files under `.dev/` (and `.superclaude/`) are saved; tracked files are not (already in git). Saved into a clone of the evidence repo as `ignored.tar.gz` plus `saved-paths.txt` and `MANIFEST.md`; branch `main`, 3 push attempts.
  - Lines 33-34, 69-71, 5143-5145: the evidence repo is named by `RUN_EVIDENCE_REPO` (default `IronbellyOrg/run-evidence`); local clone `RUN_EVIDENCE_DIR` (default `~/workspaces/run-evidence`); `GH_TOKEN` is used for the push; out dir default `~/.local/state/worktree-cleanup`.
  - Limits: `ARCHIVE_PART_BYTES` 85 MiB per part (line 75), `SAVE_MAX_FILES` 200 per package (line 79), `SAVE_MAX_BYTES` 268435456 for one read (line 228). Under the save limit only paths under `.dev` or `.superclaude` may be dropped (`_DROPPABLE_TOPS`, ~line 2896) and small reports (`.md .txt .json .yaml .patch`, up to 1 MiB) rank first (~lines 2892-2893).
  - Verification: `ArchiveResult.verified` holds the `VERIFIED` line (line 2656), after the copy is checked against GitHub (docstring line 14); per-path SHA-256 digests are re-checked at removal (lines 2657-2658). Secrets: name regex `SECRET_NAME_RE` (line 2617) and token regexes (lines 2623-2635) refuse the save.
  - `NOT_SAVED_NAME_GLOBS = ("gate-*.log", "gate-*.txt")` (line 82) under `.dev/issues/<digits>/`: never saved.
  - `src/superclaude/commands/worktrees.md:15, 19, 39, 43`: `archive <worktree>` runs only the save step, prints `VERIFIED`, writes to the evidence repo without `--apply`, removes nothing; a dispatched worker never runs it (line 19). It runs only when a worktree ends, so it cannot route evidence during a run or before a PR push.
- `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py:311-316, 396`: the package helper moves `<pkg>` from `to-do/` to `done/`, refuses a symlinked `artifacts/retries` or `artifacts/superseded-prompts`, and requires `files=` evidence paths to start `./artifacts/` with no `..`. No size rule (grep for st_size and MAX found none in the script).
- `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:36`: `.dev/tasks/` is always staged (`git add .dev/tasks`), never gitignored, never untracked. A size guard therefore cannot simply ignore `.dev/tasks/**/artifacts`.

## Pinning tests

| file:line | what it pins |
|---|---|
| tests/skills/test_implement_saved_prompt_rule.py:32-56 | `qa.md` wording of the saved-prompt rule (13 phrases, e.g. "after the start-sha header", "### Defective saved prompt (recovery)", "next unused `j` of the same `k`"); :74 `superseded-prompts/` named in managed-workspace.md; :85-92 plugin copies byte-identical |
| tests/skills/test_task_workspace_lifecycle.py:205, 234 | managed-workspace.md contains `<pkg>/artifacts/`, `./artifacts/<file>:<line>` and "include the package root so `./artifacts/` tokens resolve" |
| tests/skills/test_task_workspace_lifecycle.py:565 | retry.md step 0 names `review-<k>.md`, `approach-<k>.md`, `extras-<k>.log` before the `blocked` line and says "The order is evidence, then `blocked`." |
| tests/skills/test_task_workspace_lifecycle.py:892-902 | exact qa.md sentence: do not read the retry folders (`.dev/implement/<slug>/retries/`, `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`; a citation into either makes the verdict `cannot-verify` |
| tests/skills/test_implement_commit_rules.py:356 | qa.md Managed FINAL: evidence "taken from the current files and the package's `./artifacts/` logs, not copied from the ledger" |
| tests/commands/test_workflow_command.py:193 | task template authoring comment contains `./artifacts/`, `repo-relative`, `executor-owned` |
| tests/skills/test_workflow_launch_context.py:58, 68, 77, 100 | workflow wording "changes no file outside `./artifacts/`"; bullet shape `evidence: ./artifacts/t4-lc3.log`; example `./artifacts/t4-lc2.log` |
| tests/skills/test_workflow_remediation.py:1961 | remediation text `- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)` |
| tests/skills/test_implement_retry_revert.py (72 hits of `retries/T`, `artifacts`) | revert block moves cited `./artifacts/*` into `retries/T<id>/artifacts-<k>/`; not read in detail |
| tests/skills/test_workflow_archive.py:60, 505, 519, 807-881 | archive helper keeps `artifacts/evidence.txt`, real-directory rule for `superseded-prompts`, brief paths `./artifacts/retries/T1_brief-<n>.md` |
| tests/vcs/test_stage_plan.py:681, 812-813 | staging plan treats `artifacts/retries/T1/q0-head` and `q0-branch` as package paths |
| tests/worktree_cleanup/test_save_limit.py:45-69, 459, 867 | `NOT_SAVED_NAME_GLOBS == ("gate-*.log", "gate-*.txt")` and the gate-file drop behaviour |
| tests/cli/test_contract_keep.py:462 | reads the repo `.gitignore` (pins the `.dev/run-contracts/` rule; not read further) |

No test was found that pins `.gitignore:90-92` (the `*.log` re-allow) or `check-added-large-files`.

## Largest added .dev files

Window: last 60 first-parent commits (8f6e5411d 2026-12-22 back to cfd11596a 2026-12-19), `git log --first-parent -m --diff-filter=A --numstat -- .dev`. No binary adds in the window. All paths below start `.dev/tasks/`.

| lines | file | PR commit |
|---|---|---|
| 45,207 | done/TASK-WF-remediationSourc-20261222-034024/artifacts/t6-make-test-first-run.log (5.16 MB) | 2ffd02943 |
| 44,629 | done/TASK-WF-remediationSourc-20261222-034024/artifacts/t6-make-test.log | 2ffd02943 |
| 43,741 | done/TASK-WF-remediationSourc-20261220-231023/artifacts/t6-make-test.log | df16811e5 |
| 43,639 | done/TASK-WF-remediationSourc-20261221-212935/artifacts/t16-gate-test.log | 7e5d1c376 |
| 43,432 / 43,423 / 43,419 / 43,171 | done/TASK-WF-remediationSourc-20261218-205846/artifacts/ t5-, t5b-, t4-, t5c-make-test.log | 4a96e487a |
| 43,188 / 43,138 | done/TASK-WF-remediationSourc-20261221-012341/artifacts/ t6-make-test-run1.log, t6-make-test.log | a6b379db9 |
| 42,407 | done/TASK-WF-designSpecRev1-20261217-230307/artifacts/t4-gate.log | 5aad4d07a |
| 11,005 / 6,852 / 4,653 | done/TASK-WF-designSpec-20261217-230952/artifacts/retries/T4/attempt-4.diff, attempt-3.diff, attempt-2.diff (attempt-4 is 255 KB) | 2bdfdd859 |
| 10,301 | done/TASK-WF-remediationSourc-20261222-031036/artifacts/t4-pytest.log | 677393a54 |
| 3,291 | to-do/TASK-WF-designSpec-20261217-222719/artifacts/retries/T9/prompt-1-1.md | 7ba439aad |

Added lines by kind in the window (`.dev/` adds only): `*.log` 531,166 lines in 555 files; `prompt-*` 192,637 in 601; `*.md` 188,071 in 2,163; diff or patch 62,721 in 179; `*.json` 62,087 in 244; `*.txt` 20,720 in 550. By directory: `.dev/tasks/done` 816,839 lines; `tasks/archive` 84,701; `tasks/to-do` 34,008; the next largest is `.dev/brainstorms/20261222-060229-ci-py310-speedup` at 10,493. Full `make test` logs (about 43,000 lines each) and saved retry prompts and diffs dominate.

Whole tree at HEAD (stat of 51,634 tracked `.dev` files): `.dev/tasks/done` 283 MB, `tasks/to-do` 173 MB, `.dev/issues/757` 102 MB (two `.jsonl` of 39 and 46 MB under `worker-brainstorm/startup-trim/scripts/`), `tasks/done-archive` 89 MB (three `.tgz`, 18 to 29 MB), `.dev/archive/worktree-reports-20261126` 76 MB, `.dev/design/orca-observer-20261106` 53 MB. By kind: `*.md` 369 MB, `*.jsonl` 210 MB, `*.json` 157 MB, `prompt-*` 59 MB (2,200 files), `*.log` 49 MB (2,095 files), `*.diff` 18 MB. One package (`TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/`) holds four 23 MB `*preservation-state.json` files and a 26.6 MB `validation/full/943411-outcomes.jsonl`.

## Gaps and unverified

- The line that makes a task run `make test` into a log is plan wording: the task template (`00_mdtm_template_simple_task.md:29`) gives `./artifacts/t2-test.log` as the example, and the executor rule (`managed-workspace.md:33`) puts task-owned evidence under `<pkg>/artifacts/`. I found no skill line that says "tee make test"; the producer is the generated plan's acceptance criteria plus those two rules.
- Whether pre-commit runs for workers (installed hooks, skipped hooks) is UNVERIFIED; the hooks-folder probe was blocked by the launch-level guard.
- Not read in full: sc-release-*, sc-coordinator-protocol, sc-sweep-protocol, sc-iteration-* output paths; `src/superclaude/pr_submit/run_log.py` (writes `.dev/pr-monitor`, ignored); `scripts/release_prep*.py`, `merged_pr_log.py`, `reflect_*` scripts (1-10 write-pattern hits each, not examined).
- Origin of the `.dev/tasks/done-archive/*.tgz` weekly archives is UNVERIFIED (no writer found in src/, scripts/, Makefile).
- The PR-body channel was only skimmed (`sc-pr-submit-protocol/SKILL.md:346-368`): I found no instruction to paste gate logs into a PR body; replies cite `applied_edits` and a fix SHA only (SKILL.md:360).
- `.dev/swarm-state/` ignore status UNVERIFIED.
- `.claude/` mirrors were not searched; `.dev/archive`, `.dev/tasks/done` and `.dev/eval-workspaces` content was measured, not read.
