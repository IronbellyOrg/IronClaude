# Requirements Spec: Issue 1591, Bulky Evidence Out of Commits (analyzer variant)

Status: proposal for the adversarial comparison. Persona: analyzer (root cause first). Date: 2026-12-22.
Every repo claim cites `file:line` read in this session; anything not read is marked UNVERIFIED. Skill paths are under `src/superclaude/skills/` unless given in full.

## 1. Root cause, traced from evidence

The 5.16 MB file `.dev/tasks/done/TASK-WF-remediationSourc-20261222-034024/artifacts/t6-make-test-first-run.log` (5,158,081 bytes, 44,403 `PASSED` lines, added by commit `f203627ea`) is the worked example. It reached a commit through the links below; every requirement names the link it cuts.

| ID | Cause (mechanism) | Evidence read this session |
|---|---|---|
| C1 | pytest prints one line per test by default, so a full run is about 44,000 lines | `pyproject.toml:107-111` `addopts = ["-v", "--strict-markers", "--tb=short"]`; `Makefile:14-16` `test:` runs bare `uv run pytest`; the log starts `make test` / `uv run pytest` and holds 44,403 `PASSED` lines |
| C2 | Plan wording tells plan authors to save task evidence as whole log files in the package, and the evidence-file shape requires "the output" | `sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:29` ("goes under ./artifacts/ ... e.g. ./artifacts/t2-test.log"); `:20` ("A `works` file then holds an exit code line ... and the output") |
| C3 | Citations are line numbers inside those files, so the whole file must stay for a citation to resolve | `sc-implement-protocol/refs/managed-workspace.md:33` (`./artifacts/<file>:<line>`); `refs/ledger.md:248,259`; the package's own review cites the tail: `artifacts/reflect/post-hc5/REPORT.md:50` cites `t6-make-test.log:44628-44629` and `t6-make-test-first-run.log:45205` |
| C4 | The retry ladder multiplies files: raw Q6 output per attempt, an exact copy of each reviewer prompt with its filled slots, and every cited artifact moved (never deleted) per failed attempt | `refs/retry.md:58-61` (`extras-<k>.log`, "the raw Q6 output"); `refs/qa.md:367` (exact prompt as `prompt-<k>-<j>.md`); slots `{task_brief}`, `{diff}`, `{delta_diff}`, `{prior_findings}` at `qa.md:324-330`; `refs/retry.md:441` (moves to `artifacts-<k>/`) |
| C5 | Everything in a package is staged, and the ignore rules re-allow logs there on purpose | `CLAUDE.md:37`; `managed-workspace.md:36`; `.gitignore:86` ignores `*.log`, `.gitignore:90-92` re-allows `.dev/tasks/**/logs/` and `.dev/tasks/**/*.log` |
| C6 | No mechanical check runs on the commit or PR path: the 1000 KB check is configured, but nothing installs or runs pre-commit | `.pre-commit-config.yaml:30-31` (no exclude); grep finds no `pre-commit` in `Makefile` and none under `.github/`; `refs/commit-step.md:162` forbids `--no-verify` and `SKIP=`, so a protocol bypass is unlikely and the likeliest cause is an uninstalled hook. UNVERIFIED: a probe of the shared hooks folder was refused by the launch-level guard this session |
| C7 | The launch-level pre-push guard checks only paths the ignore rules match, and only for governed sessions; re-allowed logs are not ignored, so it passes them by design | `src/superclaude/hooks/scripts/launch-level-pre-push.sh:7-8` (ordinary push exits 0 at once); `:642-647` (P5 added paths); `:661-677` (P6 refuses only `check-ignore` matches) |
| C8 | The commit helper every protocol commit uses has refusal rules, none on size or kind | `sc-git-protocol/scripts/vcs_plan.py:1017` `REFUSING_WHYS = (DEV_COPY_PATH, OUTSIDE_REPO, PATH_UNREPRESENTABLE)`; refusal at `:1305-1310`; used by `/sc:implement` (`commit-step.md:133`) and `/sc:git` (`sc-git-protocol/refs/commit.md`, grep hit) |

Why later trimming cannot help: pull requests land as merge commits (recent `git log`: "Merge pull request #1619"), so every branch commit enters `integration` history and a later delete leaves the lines there.
Why the 1000 KB check is not enough even when installed: it is per file. The mean committed gate log in the window is about 960 lines (531,166 lines in 555 files, `producer-search.md:103`) and the mean retry prompt copy about 280 lines (98,702 in 355 files, issue body table); both pass 1000 KB. C6 explains the 5 MB outlier; C1 to C4 make the volume.

## 2. Chosen design

**Capture at the producer; keep the full copy in an ignored local folder that the existing worktree archive already backs up; commit a fixed-shape summary carrying a hash pointer; refuse bulky evidence in the commit helper every protocol commit passes through; make a CI range check the mandatory backstop.**

1. New CLI verb `superclaude evidence capture` (proposed; does not exist). It runs a command, or reads an existing output file, writes the full bytes to `.dev/evidence/<owner-id>/<stem>-<UTC stamp>-<sha8>.<ext>` (never overwriting), and writes the summary into the package (cuts C1-C3).
2. One new ignore line `.dev/evidence/`. It sits outside `.dev/tasks/`, so the always-staged rule and the re-allow at `.gitignore:90-92` stay as they are (C5).
3. `scripts/worktree_cleanup.py` already saves untracked and ignored `.dev/` files to the evidence repo and verifies the copy (`:10-15`, `:4232-4247`); one change: files under `.dev/evidence/` are never dropped by the save limit (backup).
4. `vcs stage-plan` gains the refusal reason `bulky-evidence` (C8); a pre-commit local hook and a required CI job call the same pure rule (C6, C7).
5. `-v` leaves `addopts` (C1).

### Rejected alternatives

| Alternative | Why rejected (evidence) |
|---|---|
| A. Push each full log to the evidence repo at capture time | Every gate would need network, a token and a push from inside a worker. A full-submit governed session may push only its own branch (`launch-level-pre-push.sh:10-12`); the L1 guard classes any git push form as PUSH (`launch-level-guard.sh:725-726`); `/sc:worktrees` is for a person or the coordinator only (`commands/worktrees.md:19`). It adds a failure mode to every gate for a backup that already runs at worktree end |
| B. Remove the `.gitignore` re-allow so package logs become ignored | Silent: `vcs_plan.py:1178-1181` skips an ignored path without refusing, so evidence vanishes with no message and `./artifacts/x.log:N` citations stop resolving in review. Contradicts the reason at `.gitignore:90` and "never gitignore it" at `CLAUDE.md:37` |
| C. Git LFS | Server, quota and clone-time dependency for disposable output; logs belong in an artifact store (`research-deep.md` finding 3) |
| D. Guard only in CI | The bulky commit already exists, and the agent may not amend, reset or rebase (`commit-step.md:162`); with merge commits it enters history once merged |
| E. Add a size stage to the launch-level pre-push hook | Governed-only (`:7-8`), so a person's push is not checked; it refuses after the commit exists (same flaw as D); the hook is a versioned security boundary (`:2`, version 5). Its P5 listing (`:647`, `log -c --no-renames --diff-filter=A`) is reused as the model for the CI range scan |

## 3. Functional requirements

### Point 1: where the full evidence goes, its backup, the pointer (cuts C3, C4)

- **FR-001** `superclaude evidence capture` writes the full bytes to `.dev/evidence/<owner-id>/<stem>-<UTC yyyymmddThhmmssZ>-<sha8>.<ext>`, created exclusively (an existing file is never replaced). `<owner-id>` is the package folder name (`TASK-...`, stable when the package moves from `to-do/` to `done/`) or, for a producer without a package, the basename of its run folder.
- **FR-002** Two modes: `capture --summary <path> -- <command...>` runs the command and returns its exit code as its own; `capture --summary <path> --from <file>` moves an existing output file into `.dev/evidence/` (a move, so the only copy is never deleted) and summarizes it. `--kind test|lint|check|review|retry-extras|prompt|transcript` selects the point 2 contract.
- **FR-003** `.gitignore` gains `.dev/evidence/` with a comment naming issue 1591. No ignore line is added inside `.dev/tasks/`.
- **FR-004** The backup is the existing worktree archive: `archive_worktree` already saves ignored `.dev/` files, checks secrets and verifies the copy against GitHub (`worktree_cleanup.py:4232-4247`, `:10-15`). Change: a path under `.dev/evidence/` is never put in the dropped set by `split_for_limit` (`:2966-2984`; today every `.dev` path is droppable, `:2895`). When it cannot fit, the save fails closed with a reason naming `.dev/evidence/`, and the worktree is kept.
- **FR-005** The pointer is summary line 4: `full: .dev/evidence/<owner-id>/<file> sha256=<64 hex> bytes=<n> lines=<n>`. It resolves locally while the worktree exists; after the archive, through the evidence repo folder whose `saved-paths.txt` keeps the original path (`worktree_cleanup.py:4570`), verified by the plain SHA-256 of the extracted file.
- **FR-006** If capture cannot write or hash the full copy, it prints `E-EVIDENCE-CAPTURE <why>`, writes no summary and exits non-zero. It never falls back to writing full output into the package.
- **FR-007** No secret in a summary: capture scans the summary bytes with the token patterns now at `worktree_cleanup.py:2623-2635`, writes nothing on a match, names only the file, exits non-zero. The pattern tuple moves to one package module that both `worktree_cleanup.py` and capture import (authored once). The full copy is still scanned by the archive's existing refusal.

### Point 2: summary contracts (cuts C1-C4, keeps C3's citations working)

Common header: line 1 `evidence-summary: v1 kind=<kind>`; line 2 `argv: <exact command>` or `source: <path>`; line 3 `exit code: <n>` (`none` for `--from` without one); line 4 the FR-005 pointer. Excerpt blocks follow, each opened by `--- full lines <a>-<b> ---`, lines copied verbatim, so the "Copied log value" rule (`qa.md:75`) applies unchanged. **FR-010** caps every summary at 400 lines and 64 KiB; overflow becomes one line `omitted: <n> lines (see full)`.

| FR | Kind | Must contain after the header |
|---|---|---|
| FR-011 | test (pytest) | session header up to the `collected` line; every `FAILED`/`ERROR` line; the `short test summary info` section; the first 20 `--tb=short` failure blocks; the final result line (`=== N passed, ... in Xs ===`) and any `rc=` line after it |
| FR-012 | lint / check | the count line (ruff `Found N errors`), the first 50 diagnostic lines, the last 5 lines |
| FR-013 | review | the review report (verdict, findings with `path:line`) committed whole within FR-010; raw tool output (`auggie-raw-<chunk>.json`, raw reviewer replies) goes through `--from` |
| FR-014 | retry-extras | `extras-<k>.log` becomes `extras-<k>.md` with the test or lint contract |
| FR-015 | prompt | `prompt-<k>-<j>.md` committed slot-elided: line 1 the start sha (unchanged), line 2 `slots: elided`, template lines verbatim, each slot body (`{task_brief}`, `{global_constraints}`, `{diff}`, `{delta_diff}`, `{prior_findings}`, `{recheck_list}`, `qa.md:324-330`) replaced by `{<slot>} sha256=<hex> lines=<n>`; full prompt to `.dev/evidence/`. FINAL compares only lines outside the slots (`qa.md:297`), so it still works |
| FR-016 | retry files kept whole | `review-<k>.md`, `approach-<k>.md`, `notes.md`, briefs (decision-carrying, small); `attempt-<k>.diff` whole under 64 KiB, else `--from` with a `git diff --stat` excerpt |
| FR-017 | transcript | first and last 30 lines, every line matching `error|fail|refused` (any case), the result line |

- **FR-018** New citations point at summary lines (`./artifacts/<stem>.md:<line>`). FR-011 keeps every line the observed citations target (the failure-count and result lines cited at `REPORT.md:50`). Committed packages keep their citations (no rewrite).
- **FR-019** The FINAL reviewer (`qa.md:311`) reads summaries in `./artifacts/`; when an AC needs a line no summary holds, it may read the `full:` path while it exists. A full copy gone after the archive is not `issues` when the summary holds the AC's evidence.

### Point 3: producers to change (by search; rows re-read this session unless marked)

| FR | Producer, file:line | Change |
|---|---|---|
| FR-020 | `pyproject.toml:107-111` | drop `-v` (point 5) |
| FR-021 | `sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20,24,29` | evidence ACs name `./artifacts/<stem>.md` made by capture; the `works` shape says "the summary", not "the output"; examples become `.md` |
| FR-022 | `sc-implement-protocol/refs/managed-workspace.md:33,36` | command output is captured; full copies live in `.dev/evidence/<pkg-id>/`, never in `<pkg>/artifacts/` |
| FR-023 | `refs/retry.md:23,46,58-61,73` | `extras-<k>.md` (FR-014); it survives the revert like the log did, so adviser citations keep working |
| FR-024 | `refs/qa.md:297,367,374` | saved and superseded prompts slot-elided (FR-015) |
| FR-025 | `refs/qa.md:311` | FINAL reads summaries (FR-019) |
| FR-026 | `refs/ledger.md:259` | example becomes `./artifacts/t1-test.md:5` |
| FR-027 | `sc-reflect-protocol/SKILL.md:581-583` | per-call `stdout_path`/`stderr_path` files go to `.dev/evidence/<run>/`; `invocations.yaml` keeps path plus sha256 |
| FR-028 | `sc-auggie-review-protocol/SKILL.md:180,299` | raw JSON and stderr under `.dev/evidence/<run>/`; `audit.log` keeps one line per call |
| FR-029 | `sc-post-release-protocol/SKILL.md:253,304` | report holds a transcript summary (FR-017) and the pointer, not the full transcript |

No change (verified): `commit-step.md:151` (40-line refusal log); `/sc:pr-submit` logs under `.dev/pr-monitor/`, ignored at `.gitignore:257`; `sc-troubleshoot-protocol/SKILL.md:210` job logs are `*.log` outside `.dev/tasks`, ignored at `.gitignore:86`; `sc-workflow-protocol/scripts/remediate.py:61-64` plan copies and diffs that later gates read, left to the size rule. UNVERIFIED (from `producer-search.md`, not re-read): troubleshoot hypothesis cards with raw output, `Makefile:547-571` eval workspaces, brainstorm debate transcripts, `.dev/swarm-state/`; the size rule covers them. Tracked bulky files with no producer (`.dev/tasks/done-archive/*.tgz`, `.dev/issues/757/**/*.jsonl`) are caught only by the guard.

### Point 4: the mechanical guard (cuts C6, C7, C8)

- **FR-030** One pure decision module (proposed `sc-git-protocol/scripts/vcs_evidence.py` beside `vcs_plan.py`, no I/O, the "only decides" pattern of `src/superclaude/pr_submit/merge_guard.py` per `codebase-context.md`). Input per path: repo path, byte size, first two lines (prompt files only), and whether its blob is already in the base tree. First match wins:
  - `EV-LOG`: under `.dev/`, suffix `.log`, over 64 KiB.
  - `EV-PROMPT`: matches `.dev/**/retries/**/prompt-*.md` and line 2 is not `slots: elided` (any size).
  - `EV-SIZE`: under `.dev/`, over 512 KiB (`.tgz`, `.jsonl`, big diffs and JSON).
  - `EV-BIG`: anywhere, over 1000 KB (the existing limit, made mandatory in CI).
  - Exemption: a blob already in the base tree passes (the archive helper's package move re-adds old files; legacy logs must not block it).
- **FR-031** `vcs stage-plan` evaluates every path the commit will contain (the commit set plus the package paths commit step 5 stages, `commit-step.md:133,137`) and returns `refused`, reason `bulky-evidence`, detail `<path>: <code> <bytes>; run: superclaude evidence capture --from <path> --summary <summary path>`. It fires before any commit exists, so the agent fixes it without amend or reset (`commit-step.md:162`).
- **FR-032** `.pre-commit-config.yaml` gains a `repo: local` hook `block-bulky-evidence` (shape of `:140-147`) calling the same module on staged `.dev/` files, for a person who installed pre-commit.
- **FR-033** A CI job on `pull_request` to `master`, `integration`, `staging` (as in `.github/workflows/test.yml:4-7`) lists every path added or modified by every commit of `base..head` (P5 model, `launch-level-pre-push.sh:647`, with `--diff-filter=AM`) and applies the rule to blob sizes. It checks each commit, not just the tip, because merge commits carry branch history. One line per hit; non-zero exit.
- **FR-034** Kept on purpose: `check-added-large-files --maxkb=1000` (`.pre-commit-config.yaml:30-31`); the re-allow at `.gitignore:90-92` (a staged bulky file is refused loudly, an ignored one vanishes silently, alternative B); `launch-level-pre-push.sh` (alternative E), whose P6 already refuses a force-added `.dev/evidence/` path for governed sessions once FR-003 lands.

### Point 5: pytest `-v`

- **FR-040** Remove `"-v"` from `addopts` (`pyproject.toml:108`); keep `--strict-markers` and `--tb=short`. pytest's default `-r fE` still lists every failed and errored test id (`research-deep.md` finding 1). CI output is unchanged because CI passes `-v` itself (`.github/workflows/test.yml:55,104,183`). Rejected: keep `-v` and add `-q` to gate commands only; that relies on every plan remembering it, which is cause C2.

### Point 6: the always-staged rule

- **FR-050** `CLAUDE.md:35-37` and `managed-workspace.md:36` keep the rule word for word. Staging still adds all of `.dev/tasks/`; what changes is what producers write there (summaries) and that a commit holding a bulky file is refused. `managed-workspace.md:36` gains one sentence: command output is captured before staging, so the package holds only summaries.

## 4. Non-functional requirements

- **NFR-001** The stage-plan check uses `lstat` sizes and at most two lines per prompt file: under 2 s for 5,000 paths. The CI job: under 60 s on a 50-commit PR.
- **NFR-002** Capture and stage-plan use no network and no token. Every failure is closed: no summary, no commit, worktree kept.
- **NFR-003** Messages name the file and the rule code, never file content.
- **NFR-004** Installed primitives reach the helper through the `superclaude` CLI, never a `src/superclaude/` path; plugin mirrors stay byte-identical (`tests/skills/test_implement_saved_prompt_rule.py:19` pins the plugin copy).
- **NFR-005** A full gate summary is tens of lines: 4 header lines, about 10 session-header lines, the failures, the result line.

## 5. Acceptance criteria

- **AC-1** A full `make test` through capture yields a summary of at most 400 lines whose line-4 hash equals the SHA-256 of the `.dev/evidence/` file.
- **AC-2** A staged 200 KiB `.dev/tasks/to-do/P/artifacts/t1-test.log` makes `vcs stage-plan` return `refused`, reason `bulky-evidence`; a compliant summary and a slot-elided prompt return `ok`.
- **AC-3** A non-elided `prompt-1-1.md` under `artifacts/retries/T1/` is refused at any size.
- **AC-4** The CI job fails on a PR whose first commit adds a 5 MB log and whose second deletes it.
- **AC-5** A package move whose files are already in the base tree passes all three guard points.
- **AC-6** `archive_worktree` never lists a `.dev/evidence/` file as dropped; over the limit it fails naming `.dev/evidence/`.
- **AC-7** `addopts` has no `-v`; `make test`, `make lint`, `make verify-sync` pass.
- **AC-8** A ledger citation `./artifacts/t1-test.md:<n>` written after capture points at the result line.

## 6. Rollout slices (dependency order)

1. **S1 pytest default**: FR-040. Independent; the largest single cut (C1).
2. **S2 capture and backup**: FR-001 to FR-007, FR-010 to FR-017 (CLI verb, shared secret patterns, `.gitignore` line, never-drop in `worktree_cleanup.py`).
3. **S3 protocol wording**: FR-018, FR-019, FR-021 to FR-026, FR-050, with their pinning tests and plugin mirrors in the same slice, then `make sync-dev`. Lands before S4 so plans written after it pass the guard.
4. **S4 commit-time guard**: FR-030 to FR-032.
5. **S5 CI backstop**: FR-033; the owner makes it a required check (OQ-1).
6. **S6 other producers**: FR-027 to FR-029.

## 7. Test plan

- **T-G1 (fails before the change)** new `tests/vcs/test_stage_plan_bulky_evidence.py`, built like `tests/vcs/test_stage_plan.py`: temporary repo, managed package, staged 200 KiB `artifacts/t1-test.log`, run `stage-plan`. Before S4 it returns `ok`, so the assert on `refused`/`bulky-evidence` fails; after S4 it passes. Same file: summary `ok`, elided prompt `ok`, full prompt refused, moved legacy blob `ok`.
- **T-G2** rule-module unit tests at each boundary (64 KiB, 64 KiB + 1, 512 KiB + 1, 1000 KB + 1).
- **T-G3** CI scan script on a fixture range (add, then delete) refuses.
- **T-C1** capture: a pytest output fixture with 2 failures gives the FR-011 blocks, right hash and byte count, passed-through exit code, no overwrite on repeat, secret-pattern refusal, `E-EVIDENCE-CAPTURE` on an unwritable folder.
- **T-A1** `tests/worktree_cleanup/test_save_limit.py`: `.dev/evidence/` units are never dropped.
- **T-P1** pinning tests changed with S3: `tests/skills/test_task_workspace_lifecycle.py:565` (`extras-<k>.log`), `tests/skills/test_workflow_launch_context.py:100` (`./artifacts/t4-lc2.log`), `tests/skills/test_implement_saved_prompt_rule.py` (wording, plugin copies), `tests/commands/test_workflow_command.py:193` (line UNVERIFIED, from producer-search).
- **Regression gate**: `make test`, `make lint`, `make verify-sync`.

## 8. Risks and rollback

| Risk | Mitigation |
|---|---|
| Plans written before S3 still name `.log` evidence and are refused after S4 | S3 lands first; the refusal names the fixing command; `--from` moves, so nothing is lost |
| The full copy is only on local disk until the worktree archive | Accepted: gate output is reproducible; the archive fails closed (FR-004) and retire removes nothing unsaved (`worktree_cleanup.py:10-15`) |
| The 200-file save limit (`worktree_cleanup.py:79`) blocks retire of a heavy worktree once `.dev/evidence/` is never-drop | Fail closed beats silent loss; OQ-3 |
| A later review needs a line the summary dropped | The pointer and hash reach the full copy; FR-019 allows reading it |
| Removing `-v` surprises someone reading local output | Failures still listed; `-v` on the command line restores names; CI unchanged |
| Threshold false positive on a legitimate large `.dev/` file | Base-tree exemption for existing content; tune thresholds (OQ-2) |

Rollback: each slice reverts alone. Reverting S4/S5 removes the guard; S2's `.dev/evidence/` files and their archived copies stay, and every committed summary keeps its pointer. No history is rewritten either way.

## 9. Non-goals

- No history rewrite and no clean-up of merged logs (the PR 1586 trimming stays separate).
- No new storage service: the existing evidence repo and `/sc:worktrees archive` are reused.
- The `.dev/tasks/` always-staged rule and its wording stay unchanged.
- No change to the launch-level pre-push hook, the 1000 KB setting or the `.gitignore` re-allow.

## 10. Open questions (each with a recommended answer)

- **OQ-1** Make the CI job a required check on `integration` and `master`? A repository setting, not code. Recommended: yes; otherwise it is advisory like `boundary-guard.yml`, whose header says it "cannot block a merge".
- **OQ-2** Thresholds 64 KiB (`.log`) and 512 KiB (any `.dev/` file)? Recommended: start there. FR-010 caps summaries at 64 KiB, so a compliant summary always passes; review after two weeks of CI output.
- **OQ-3** Should `.dev/evidence/` count toward `SAVE_MAX_FILES` at all, given ignored files are saved inside one `ignored.tar.gz`? Recommended: fail closed now; move the exemption to issue 1442 (packing older `.dev` data). The reason for the 200 limit (issue 1342 item 6) was not read: UNVERIFIED.
- **OQ-4** GitHub push rulesets as a server-side path and size rule? Recommended: not in this issue; availability here is UNVERIFIED and it is an owner setting.
- **OQ-5** Does the stage-plan commit set already include the package paths staged at commit step 5? UNVERIFIED. Recommended: the guard checks the union (FR-031), correct either way.
- **OQ-6** Did commit `f203627ea` skip pre-commit, or was the hook never installed? UNVERIFIED (probe refused). Recommended: the design does not depend on it, since FR-031 and FR-033 do not rely on pre-commit; the owner can list the shared hooks folder to close it.
