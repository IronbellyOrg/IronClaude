18b0163fac3f2c79ee86afb385fe7e24effa2cb5
Review one task for spec compliance.

Task brief: ## Task 7: Add the CHANGELOG entry, sync the dev copies and run both whole test files

Depends on: Task 6

In `CHANGELOG.md`, add this entry at the top of the `## [Unreleased]` section (before the existing first `###` entry), in the form of its neighbours:

```markdown
### ccsession: a failed profile lookup is no longer reported as an unknown profile (#879)

- `ccsession --profile` now stops with exit 1 and a "profile lookup failed" message when the lookup helper fails with any exit code other than 0 or 3, instead of printing an unknown-profile error and a profile list. An unknown profile, its text and its exit 2 are unchanged.
```

No README change is needed (it documents only the unknown-profile text). Then run `make sync-dev` and `make verify-sync` (the edit stays under `src/`; the synced `.claude/` copies are never staged).

Acceptance criteria (ids):
T7.AC1: The entry is the first item under `## [Unreleased]` in `CHANGELOG.md` and no other line of `CHANGELOG.md` changed; `make verify-sync` exits 0 and `git status --short` lists no path under `.claude/` as staged.
T7.AC2: `uv run pytest tests/unit/test_ccsession_tiers.py tests/unit/test_ccsession_tag.py -q --tb=line -p no:cacheprovider` passes in a clean shell and passes again with the five tuning variables exported (`CCSESSION_COOLDOWN_SECONDS=60 CCSESSION_FIRST_BYTE_TIMEOUT=30 CCSESSION_FAILS_BEFORE_SWITCH=5 CCSESSION_PARK_SECONDS=7 CCSESSION_PARK_MAX_SECONDS=90`); the one-line summaries are saved to `./artifacts/t7-whole-files.log`. Compared with the before-change baseline `.dev/issues/879/followups-baseline.txt`, the tier file shows the same number of passed tests (no test was added there) and the tag file shows the baseline plus exactly 6 more (the guard test, four failure rows and one control row); the credential count of `./artifacts/t7-whole-files.log` is 0.
T7.AC3: `grep -cE 'os\.environ\.copy\(\)|\*\*os\.environ|os\.environ\.items\(\)'` prints 0 for both test files, `make lint` reports no new finding, `uvx --offline ruff@0.15.20 format --check src/ tests/` exits 0 with the ruff version recorded in `./artifacts/t7-whole-files.log`, and `git diff --stat` lists only `src/superclaude/skills/ccsession-tag/ccsession`, `tests/unit/test_ccsession_tag.py`, `tests/unit/test_ccsession_tiers.py` and `CHANGELOG.md` outside `.dev/`.
Global constraints: - Edit under `src/` only, then `make sync-dev` and `make verify-sync`; never stage anything under the `.claude/` folder.
- Do not edit `src/superclaude/skills/ccsession-tag/models.py`, the shim port window logic (`_free_port`, `_free_port_clear_of`, `SHIM_PORT_ATTEMPTS`, `SHIM_PORT_STEP`, the `ccsession` port loop), `tests/unit/test_install_ccsession.py` or any other test file. Do not change `_real_launch` in `tests/unit/test_ccsession_tiers.py` (already fixed by pull request 934). Do not define a second function named `_launch_env` (one exists at `tests/unit/test_ccsession_tiers.py` line 398). Do not touch the other `|| exit 2` calls in `apply_tier_selection` of `ccsession`. The `user:password` echo of a crashed `urlsplit` in `models.py` and the sibling copies in `tests/unit/test_install_ccsession.py` are separate follow-ups that the owner decides on: not in this plan.
- Put every statement of new Python test code on its own line (no `a; b`): the repo's ruff selects E, F, I, N, W and TID. After editing a test file run `uvx --offline ruff@0.15.20 format <that file by name>` (ruff 0.15.20 is the version CI pins; `uv run ruff` resolves to 0.17.3 here; never `format src/ tests/`). Use `uv run` for all Python; never `python -m`, `pip install` or a bare `python` or `python3` command.
- Credential safety (a lesson of pull request 934): the environment of the person or runner holds real tokens. A saved log or any output must never contain an environment value. Run pytest with `-q --tb=line -p no:cacheprovider`, never save the full output of a failing run, and before saving or staging any log count (never print) its lines that contain a value of an environment variable whose name contains TOKEN, KEY, SECRET or PASSWORD (values of 12 characters or more) and require 0. The counting command is the block below. Every new test asserts on names or `file:line` pairs only.
- The widening rule: the new helper `_allowed_env` carries only PATH and the names the file's autouse fixture sets (K1). If a site's test goes red because it needs one more inherited variable, add only that variable, at that site, by name, and record the test name and the file and line of the code that reads the variable in `./artifacts/t-widening.md`. Never add `LANG`, `LC_*`, `TMPDIR`, `TERM`, `USER` or similar speculatively.
- The file `.dev/tasks/done/TASK-WF-remediationSourc-20261129-003342/artifacts/t6-repeat-ci-runs.md` is the 30-run record of the first pull request, left staged after that pull request merged. Leave it staged; it goes into this work's commit and the pull request body says so. The folders under `.dev/issues/`, `.dev/reflect/` and `.dev/troubleshoot/` stay unstaged. The 30 repeat CI runs of pull request 934 are not repeated here.

```bash
T=$(mktemp -d)
env | grep -E '^[A-Za-z0-9_]*(TOKEN|KEY|SECRET|PASSWORD)[A-Za-z0-9_]*=' | grep -vE '^(GIT_CONFIG_KEY_|STARSHIP_SESSION_KEY)' | sed -E 's/^[^=]*=//' | awk 'length >= 12' > "$T/values"
grep -cF -f "$T/values" <the log file>
```
Start sha: 18b0163fac3f2c79ee86afb385fe7e24effa2cb5
Diff against the start snapshot: --- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,10 @@
 
 ## [Unreleased]
 
+### ccsession: a failed profile lookup is no longer reported as an unknown profile (#879)
+
+- `ccsession --profile` now stops with exit 1 and a "profile lookup failed" message when the lookup helper fails with any exit code other than 0 or 3, instead of printing an unknown-profile error and a profile list. An unknown profile, its text and its exit 2 are unchanged.
+
 ### ccsession: a crashed shim upstream check is no longer reported as a refusal (#879)
 
 - `ccsession --shim` now stops with exit 1 and a "shim upstream check failed" message when the upstream check crashes or exits with any code other than 0 or 1, instead of printing an empty-reason refusal or going on to start a shim. A refusal (exit 1 with a reason) and its text are unchanged.

--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupsSource-20261129-034427/artifacts/t7-whole-files.log
(new file, full contents)
Whole-file runs (Task 7), per file, pytest -q --tb=line -p no:cacheprovider. Baseline before any edit (.dev/issues/879/followups-baseline.txt, both files in one run): 722 passed; per file 227 (tiers) and 495 (tag) by the dots in that file.
clean shell, tiers: ======================= 227 passed in 192.89s (0:03:12) ========================
clean shell, tag:   ======================= 501 passed in 203.94s (0:03:23) ========================
tuning variables exported (CCSESSION_COOLDOWN_SECONDS=60 CCSESSION_FIRST_BYTE_TIMEOUT=30 CCSESSION_FAILS_BEFORE_SWITCH=5 CCSESSION_PARK_SECONDS=7 CCSESSION_PARK_MAX_SECONDS=90), tiers: ======================= 227 passed in 191.55s (0:03:11) ========================
tuning variables exported, tag: ======================= 501 passed in 201.62s (0:03:21) ========================
Comparison: tiers 227 = baseline 227 (no test added there); tag 501 = baseline 495 + 6 (guard test, four failure rows, one control row).
ruff version used for the format check: ruff 0.15.20
uvx --offline ruff@0.15.20 format --check src/ tests/: 1084 files already formatted
make lint: All checks passed!
make verify-sync: ✅ All components in sync.
git diff --stat outside .dev:
 CHANGELOG.md                                   |   4 +
 src/superclaude/skills/ccsession-tag/ccsession |   8 +-
 tests/unit/test_ccsession_tag.py               | 205 ++++++++++++++++---------
 tests/unit/test_ccsession_tiers.py             |  70 +++++----
 4 files changed, 182 insertions(+), 105 deletions(-)


Codegraph context
index_state: fresh
checked_at: 2026-11-29T03:51:56Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-879
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-879
call codegraph only when index_state: fresh, never to widen scope
Q2b: no symbol whose definition, signature or behaviour changed has a dependent outside the touched set.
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
