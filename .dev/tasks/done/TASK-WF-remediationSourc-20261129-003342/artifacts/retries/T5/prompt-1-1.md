d1057f31148245eadc401ada75740ef5a0aab953
Review one task for spec compliance.

Task brief: ## Task 5: Add the CHANGELOG bullet, sync the dev copies and run both whole test files

Depends on: Task 4

In `CHANGELOG.md`, add this entry at the top of the `## [Unreleased]` section (line 5), following the neighbouring entries' form (a `###` heading with bullets) and length:

```markdown
### ccsession: a crashed shim upstream check is no longer reported as a refusal (#879)

- `ccsession --shim` now stops with exit 1 and a "shim upstream check failed" message when the upstream check crashes or exits with any code other than 0 or 1, instead of printing an empty-reason refusal or going on to start a shim. A refusal (exit 1 with a reason) and its text are unchanged.
```

No README change is needed (it documents only the refusal, which is unchanged). Then run `make sync-dev` and `make verify-sync` (the edit stays under `src/`; the synced `.claude/` copies are never staged).

Acceptance criteria:
- T5.AC1: The entry is the first item under `## [Unreleased]` in `CHANGELOG.md`, and no other line of `CHANGELOG.md` changed.
- T5.AC2: `make verify-sync` exits 0, and `git status --short` lists no path under `.claude/` as staged.
- T5.AC3: `uv run pytest tests/unit/test_ccsession_tiers.py tests/unit/test_ccsession_tag.py` passes in a clean shell, and passes again with the five tuning variables exported (`CCSESSION_COOLDOWN_SECONDS=60 CCSESSION_FIRST_BYTE_TIMEOUT=30 CCSESSION_FAILS_BEFORE_SWITCH=5 CCSESSION_PARK_SECONDS=7 CCSESSION_PARK_MAX_SECONDS=90`); both outputs are saved to `./artifacts/t5-whole-files.log`. The clean run of the tiers file is compared with the before-change baseline `.dev/issues/879/baseline-before-tiers.txt` (226 passed in 192.11 s, taken before any edit) and must show 227 passed, the 226 plus the new test (M-4).
- T5.AC4: `uv run ruff check` on the two changed test files and `make lint` report no new finding, `uvx ruff@0.15.20 format --check src/ tests/` exits 0 with the ruff version recorded in `./artifacts/t5-whole-files.log` (M-3), and `git diff --stat` lists only `src/superclaude/skills/ccsession-tag/ccsession`, `tests/unit/test_ccsession_tiers.py`, `tests/unit/test_ccsession_tag.py` and `CHANGELOG.md`.

(AC ids: T5.AC1 to T5.AC4)
Global constraints: ## Constraints

- Edit under `src/` only, then `make sync-dev` and `make verify-sync`; never stage anything under `.claude/`.
- Do not edit `src/superclaude/skills/ccsession-tag/models.py` and do not touch the shim port window logic (`_free_port`, `_free_port_clear_of`, `SHIM_PORT_ATTEMPTS`, `SHIM_PORT_STEP`, `ccsession` port loop).
- Do not define a second function named `_launch_env`: one already exists at `tests/unit/test_ccsession_tiers.py` line 391 with five callers. The sibling `os.environ.copy()` uses elsewhere in the test files are out of scope (a follow-up issue is filed by the owner).
- Put every statement of new Python test code on its own line (no `a; b`), because the repo's ruff selects E, F, I, N, W and TID and rejects semicolon-joined statements.
- The allowed list for `_real_launch` starts with PATH only (plus the explicit settings the helper already sets and `CCSESSION_MODELS_REFRESH`); widen it only by a named variable when a named test goes red, citing the test and the variable's reader.
- Keep the refusal text, its two stderr lines and its `exit 1` unchanged; keep the helper's stderr visible (no redirect at the `shim-upstream-check` call). A reason counts as non-empty by the plain `-n` test on the helper's output, so a whitespace-only reason is a reason (M-6); record that decision in the pull request body.
- The 30 repeat runs of the tier test file named in the issue are the owner step at the end of this plan (M-1), run in CI once a pull request is open. It is not a task, because `/sc:implement` cannot finish a task that needs a pull request while none exists; the owner records its result in the issue. If the fix for issue 352 (pull request 908) already explains the earlier failures, the owner says so in the pull request and keeps the run count at one batch.
- The pipeline-hardening closure stays recorded as blocked: the positive witness in Task 2 and an off-path review (`/sc:reflect --mode post`, which must include dirty and staged work) are the proofs still owed.
Start sha: d1057f31148245eadc401ada75740ef5a0aab953
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index 5665aa66e..a36b4d78f 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,10 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### ccsession: a crashed shim upstream check is no longer reported as a refusal (#879)
+
+- `ccsession --shim` now stops with exit 1 and a "shim upstream check failed" message when the upstream check crashes or exits with any code other than 0 or 1, instead of printing an empty-reason refusal or going on to start a shim. A refusal (exit 1 with a reason) and its text are unchanged.
+
 ### Installers: core files, agents and templates are saved before `--force` and `update` overwrite them (issue 676)
 
 - `superclaude install --force` and `superclaude update` now save a core file, agent or template that differs from the shipped one as `<name>.bak.<UTC time>` next to it, as they already did for commands, rules and output styles. A save that fails leaves that file as it was, lists it as failed and makes the command exit 1. `install --list` no longer counts these copies as installed templates. Skill folders and hook scripts are still overwritten with no copy. Releases 6.1.0 and earlier overwrite core files, agents and templates with no copy.

Codegraph context
index_state=fresh checked_at=2026-11-29T00:40:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-879 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-879
call codegraph only when index_state: fresh, never to widen scope
Q2b: the only file this task changes is CHANGELOG.md, which has no symbols. The task also ran make sync-dev, which writes the gitignored .claude/ copies, and its evidence is in ./artifacts/t5-sync.log (sync and verify results, staged .claude paths, git diff --stat) and ./artifacts/t5-whole-files.log (both whole-file runs, ruff version, lint, format check, make lint). Other changes in the working tree (src/, tests/) belong to earlier tasks and are outside this diff.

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
