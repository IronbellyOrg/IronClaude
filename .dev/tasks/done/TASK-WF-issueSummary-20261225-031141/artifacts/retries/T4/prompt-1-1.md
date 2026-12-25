4790ad21350625813f81a5f97c0de50d6d6ec010
Review one task for spec compliance.

Task brief: 
## Task 4: Align the command file, the state text and the manual test page

Depends on: Task 3

Covers: REQ-1247005

- `src/superclaude/commands/pr-submit.md`: in `## Behavioral Flow` (line 102) add one sentence: validation before a push runs the checks the repository declares in `.github/pr-submit-checks.conf` on the base branch, or the Python gate list when a Python repository declares none; the protocol skill holds the rules.
- `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` line 30: change "runs the §10 validation gates (VG-1..VG-6)" to "runs the §10 validation gates (VG-1..VG-6, or the repository's declared checks)". Add no standalone `gh` or `git` word to this file.
- F5: in `src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md` (line 19 and the fallback summary at line 100), when `no_applicable_command` is true the comment says "No check command applies to the changed paths; no tests ran." instead of listing passing validation. In `refs/state-machine.md`, below the quoted INV-016 block (line 204 defines `validated`; the quote stays), add that "tests + lint + format" describes the Python default; otherwise `validated` means no selected command failed or lacks a result, and can mean that no command ran.
- `docs/testing/v5.0.0/user/D07-pr-submit.md` line 291: replace the stale command list with the current one for this repository (targeted `uv run pytest`, `make lint`, then the format check that follows `.ruff-version`: `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/`), and add one sentence that a repository with a `.github/pr-submit-checks.conf` on its base branch runs its declared commands instead and that a "no check command applies" line is an expected, non-failing record. Line 142: replace the citation `SKILL.md:284-288` with a reference to the section by name ("the VAL section of the protocol skill") so it cannot go stale again; leave the rest of the line.
- In the D07 page, add a short example declaration (four rules: contract tests under `.github/contract-tests/`, shellcheck for shell scripts, markdownlint for Markdown, and the early-exit guard script `test-85`) labelled "reported for the Coder repository, not verified against it".

Acceptance criteria:
- [T4.AC1] The command file names the declaration file and still hands validation to the protocol skill.
- [T4.AC2] A cycle with no applicable command is disclosed as running no tests in the pull request comment, and `refs/state-machine.md` no longer lets `validated` be read as "tests passed" outside the Python default (F5).
- [T4.AC3] The D07 page shows the format command that follows `.ruff-version`, no longer cites `SKILL.md:284-288`, and holds the example of the reported Coder checks with the "not verified" label.
- [T4.AC4] `uv run pytest tests/pr_submit/test_static_grep.py tests/pr_submit/test_skill_parse.py tests/pr_submit/test_worktree_protocol.py -q` passes.
- [T4.AC5] After `make sync-dev`, `make verify-sync` exits 0.
- [T4.AC6] On the finished change (F4), `make test` (the full suite), `make lint`, `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` and `make verify-sync` exit 0, and the `uv run pytest tests/pr_submit/test_validation_gate.py -v` output is read to confirm that the made-up declared cases and the existing Python cases passed.
- [T4.AC7] Start state: none, launch path unchanged: src/superclaude/commands/pr-submit.md:102

Global constraints: 
## Constraints

- OPEN DECISION A (proposed here, sent to the coordinator as a question before any build; the tasks below assume the proposal): the declaration is the file `.github/pr-submit-checks.conf`. Each rule is one line `<path glob> => <command>`. Blank lines and lines starting with `#` are ignored. A glob is matched against each changed repo-relative path with Python `fnmatch.fnmatchcase`, so `*` also crosses `/` and `*.sh` matches at any depth. A repository with no declaration is treated as a Python repository, and keeps today's gate list, when the base branch holds a root `pyproject.toml` or any `.py` file (F2). A repository with no declaration and neither of these has no applicable command; one with only a stray `.py` helper keeps the gate list until it declares checks (F2).
- OPEN DECISION B (proposed here, sent to the coordinator as a question before any build; the tasks below assume the proposal): the declaration and the Python marker (F2) are read from the pull request's base branch (`git show origin/<base>:<path>`, the same way `SKILL.md` already reads `.github/branch-roles.conf`), never from the checkout, after a fetch of that ref in the same cycle; a failed fetch fails validation and nothing is pushed (F1). A pull request therefore cannot change or weaken its own checks; a new or edited declaration takes effect only after it is merged into the base branch. The commands still run against the checkout's files.
- Plan decision (smaller of the two options in the analysis file, finding 4): the outcome "no command applies" (no rule matches and VG-5 does not apply, F3) keeps the status string `validated`, because both push conditions (`src/superclaude/pr_submit/fsm.py:239`, `src/superclaude/pr_submit/conflicts.py:1178`) accept only that string; the `validation_completed` run-log event and the end report carry `no_applicable_command: true` and the fixed sentence "No check command applies to the changed paths; no tests ran." No report text may say tests passed for such a cycle.
- Plan decision (F7): a declaration with no rule counts as no declaration, so the Python marker decides. A declaration with at least one rule replaces the Python gate list (VG-1 to VG-4) for every path, so a path no rule matches gets no command (VG-5 aside), also in a Python repository.
- `src/superclaude/pr_submit/conflicts.py` is not changed: `tests/pr_submit/test_conflicts_core.py:2526` allows it to import only `run_validation_gates` from `fsm`. In declared mode the conflict ref calls the new `fsm` function directly; the Python path keeps `conflict_validation_status`.
- The Python default path stays byte-for-byte in behaviour: `run_validation_gates`, `VALIDATION_GATES`, `MANDATORY_GATES`, `is_cross_cutting` and `conflict_validation_status` are not edited, and every existing test in `tests/pr_submit/` keeps passing unchanged.
- The core stays free of shell execution: new `fsm.py` functions take text, lists and results, and run nothing. No line added to `fsm.py` or to `refs/state-machine.md` may contain the standalone words `gh` or `git` (`tests/pr_submit/test_static_grep.py:136`).
- The PR-target check (VG-6), the Wave 0 plan gate, the Wave 0 evidence range check, the Wave 6 guards and the Wave 8 CI wait are not weakened or made conditional on the validation mode.
- Edit only under `src/superclaude/`, `tests/` and `docs/`; never edit or stage a `.claude/` mirror. Run `make sync-dev` after skill or command edits.
- The facts about IronbellyOrg/Coder are reported and unverified: every example taken from them is labelled "reported, not verified" and is tested only on made-up fixture paths. That repository is not read or changed.
- Not in scope: a cross-cutting escalation rule for declared mode (a repository can declare a `*` rule), per-repository overrides of VG-5 or VG-6, and any change to `--frozen-head` or monitor levels.

Start sha: 4790ad21350625813f81a5f97c0de50d6d6ec010
Diff against the start snapshot: 
diff --git a/docs/testing/v5.0.0/user/D07-pr-submit.md b/docs/testing/v5.0.0/user/D07-pr-submit.md
index d0d615f47..000b9636d 100644
--- a/docs/testing/v5.0.0/user/D07-pr-submit.md
+++ b/docs/testing/v5.0.0/user/D07-pr-submit.md
@@ -139,7 +139,7 @@ git status --porcelain
 
 - `git remote -v` shows only `origin` pointing at `https://github.com/IronbellyOrg/IronClaude.git`, `gh repo view` prints `IronbellyOrg/IronClaude` (a fresh clone has no `upstream` remote, so `gh` cannot pick the parent) and the default branch is `master` (source: repository `CLAUDE.md:64`; base branch read the same way at `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:267`).
 - The two copied hook scripts are the ones the clone's tracked `.claude/settings.json` registers; `.claude/` is ignored by git, so they stay local and keep the Tier C session free of "hook not found" errors.
-- `1 passed`, `All checks passed!`, `2 files already formatted`, one new commit `test(d07): pr-submit sandbox, do not merge`, and an empty `git status`. The seeded `average` divides by `len(values) - 1`, a defect a reviewer can flag; the test passes before and after a fix, so the level-3 validation gates (targeted tests, `make lint`, `ruff format --check`) can pass (source: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:284-288`). Whether a reviewer flags it is UNVERIFIED.
+- `1 passed`, `All checks passed!`, `2 files already formatted`, one new commit `test(d07): pr-submit sandbox, do not merge`, and an empty `git status`. The seeded `average` divides by `len(values) - 1`, a defect a reviewer can flag; the test passes before and after a fix, so the level-3 validation gates (targeted tests, `make lint`, `ruff format --check`) can pass (source: the VAL section of the protocol skill, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`). Whether a reviewer flags it is UNVERIFIED.
 - The clone's `master` may be newer than 5.0.0. The installed 5.0.0 skill drives the run; Python checks that run inside the clone use the clone's code.
 
 **Pass/Fail:** ☐ PASS ☐ FAIL — notes: `______`
@@ -288,7 +288,17 @@ git status --porcelain; git rev-parse HEAD; git diff --stat
 
 **Expected result:**
 
-- For verified Medium-or-higher findings: Claude applies the fixes in the working tree, runs the validation gates in order (targeted `uv run pytest`, `make lint`, `uv run ruff format --check src/ tests/`), then halts with status `halt_before_push`: no commit, no push, no reply (source: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:273,279-291`; `refs/state-machine.md:32,95-104`; `src/superclaude/commands/pr-submit.md:37,58`).
+- For verified Medium-or-higher findings: Claude applies the fixes in the working tree, runs the validation gates in order (targeted `uv run pytest`, `make lint`, then the format check that follows `.ruff-version`: `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/`), then halts with status `halt_before_push`: no commit, no push, no reply (source: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:273,279-291`; `refs/state-machine.md:32,95-104`; `src/superclaude/commands/pr-submit.md:37,58`).
+- A repository whose base branch holds a `.github/pr-submit-checks.conf` with at least one rule runs its declared commands instead of this list, and a report line "No check command applies to the changed paths; no tests ran." is an expected, non-failing record there (the VAL section of the protocol skill). This repository has no such file, so the list above applies. Example check list, reported for the Coder repository, not verified against it:
+
+  ```text
+  .github/contract-tests/* => bash .github/contract-tests/run-all.sh
+  *.sh => shellcheck scripts/*.sh
+  *.md => markdownlint .
+  scripts/guard/* => bash scripts/test-85
+  ```
+
+  The four rules stand for the reported checks: the contract tests under `.github/contract-tests/`, shellcheck for shell scripts, markdownlint for Markdown, and the early-exit guard script `test-85`. Things to know about a check list: it is read from the base branch, so a new or edited list works only after it is merged, and only the choice of commands is protected (a pull request can still change a script that a listed command calls). `*.sh` matches at any depth, while `**/*.sh` misses files in the top folder. A list with rules replaces the Python checks for every path, so a partial list switches off the Python checks it does not name. In a repository that is not a Python project but holds a stray `.py` file, the pull request that adds the list may need its review fixes pushed by hand.
 - `PR unchanged`; `git status` lists the edited files (for the seeded defect, a line `M tests/d07_sandbox/test_d07_average.py` with a leading space); `HEAD` is unchanged; `git diff --stat` shows the fix.
 - If a validation gate fails on a check unrelated to the fix (for example a lint error already on `master`), the run stops without pushing; record the failing gate as a note, not a `/sc:pr-submit` FAIL (`SKILL.md:326`).
 - FAIL if a commit was made, anything was pushed, or a comment was posted.
diff --git a/src/superclaude/commands/pr-submit.md b/src/superclaude/commands/pr-submit.md
index 5ca41694d..db28565d0 100644
--- a/src/superclaude/commands/pr-submit.md
+++ b/src/superclaude/commands/pr-submit.md
@@ -99,7 +99,7 @@ gh pr ready <N> --repo "$REPO"
 
 ## Behavioral Flow
 
-This command does ONLY parse + environment-validate + handoff. It parses the flags, verifies the PR target is the resolved origin repo (origin's `owner/repo`, never an upstream parent the host's CLI might default to), and hands off to the protocol skill via the Activation section below. The full behavioral specification — the FSM, the detection contract, severity routing, verify-before-remediate, troubleshoot dispatch, validation gates, the push triad, reply/resolve, and the loop guard — lives in the skill.
+This command does ONLY parse + environment-validate + handoff. It parses the flags, verifies the PR target is the resolved origin repo (origin's `owner/repo`, never an upstream parent the host's CLI might default to), and hands off to the protocol skill via the Activation section below. The full behavioral specification — the FSM, the detection contract, severity routing, verify-before-remediate, troubleshoot dispatch, validation gates, the push triad, reply/resolve, and the loop guard — lives in the skill. Validation before a push runs the checks the repository declares in `.github/pr-submit-checks.conf` on the base branch, or the Python gate list when a Python repository declares none; the protocol skill holds the rules.
 
 ## Arming
 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
index 68bf1aa51..996406a91 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
@@ -27,11 +27,11 @@ Working states:
 - `S2b_VERIFY` — verify-before-remediate content gate (FR-3.5, C3a); see §5.2.
 - `S3_DIAGNOSE` — diagnosis via `> Skill sc:troubleshoot-protocol` (verified findings only).
 - `S3_FIXING` — the skill applies the diagnosed edits in the working tree (L2+).
-- `S7_VALIDATING` — runs the §10 validation gates (VG-1..VG-6) on the working-tree edits.
+- `S7_VALIDATING` — runs the §10 validation gates (VG-1..VG-6, or the repository's declared checks) on the working-tree edits.
 - `S4_PUSHING` — the authorized push side-effect (L3, gated by the §5.3 conjunction).
 - `S4'_HALT_BEFORE_PUSH` (Python `S4_HALT_BEFORE_PUSH`) — L2 ceiling: validate, then HALT,
   leaving changes in the working tree with no commit / no push / no reply.
-- `S6_REPLYING` — reply on the finding thread citing the fix + SHA + passing validation.
+- `S6_REPLYING` — reply on the finding thread citing the fix + SHA + passing validation (or, when no check command applied, the sentence that no tests ran).
 - `RESOLVING` — resolve the thread (after the reply).
 - `S5_AWAITING_REREVIEW` — waiting for the re-review attributed to our pushed SHA.
 - `S5a_RETRIGGER_REVIEW` (Python `S5A_RETRIGGER_REVIEW`) — V1.1 (FR-8): post one re-trigger comment
@@ -222,6 +222,11 @@ The merge guard's phases (`ENGAGE_PENDING`, `HELD`, `RELEASE_PENDING`, `RELEASED
 > sync push) is not a push decision either: a failure appends `terminal_halted` with reason
 > `pr_not_open` and writes no `push_decision` record.
 
+Reading predicate (2): "targeted tests + lint + format all green" describes the Python default.
+Otherwise `validated` means that no selected command failed or lacks a result, and it can mean that
+no command ran (the VAL section of the SKILL records that case as `no_applicable_command: true`).
+On its own, `validated` never means tests passed.
+
 Predicate (5) closes the "announce-resolved with nothing actually changed" hole. The
 `push_decision` write-ahead record is the real safety layer (verified by **T-ZERO-EDIT-NO-PUSH**:
 `applied_edits == 0` ⇒ `push_count == 0`, `push_decision.authorized == False`,
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md
index d2a74a848..8a4c68e4c 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md
@@ -16,7 +16,9 @@ gh api --method POST repos/<owner/repo>/pulls/<N>/comments/<COMMENT_ID>/replies
   the original Augment or Codex inline finding comment id (the thread root's `databaseId`) captured
   during polling. The wrapper identifies the thread by that root id (and optional `--thread-id`),
   never by author, so a Codex root works exactly like an Augment root.
-- The reply summarizes **fix + commit SHA + passing validation commands**.
+- The reply summarizes **fix + commit SHA + passing validation commands**. When the cycle's
+  `validation_completed` record has `no_applicable_command: true`, the reply says "No check command
+  applies to the changed paths; no tests ran." instead of listing passing validation.
 - **`applied_edits` citation rule (T-603, INV-009):** the reply MUST cite the `applied_edits` status.
   An `applied_edits == 0` / ungroundable cycle MUST say **"no code change applied"** and MUST NEVER
   say "resolved". Only a cycle that actually applied a grounded edit may describe the thread as fixed.
@@ -80,7 +82,8 @@ gh api graphql -f query='
 ## 4. Ordering, idempotency, and the single summary thread
 
 - **Reply FIRST, then resolve** (T-601 → T-602): the reply summarizes the fix + SHA + passing
-  validation, then the thread is resolved.
+  validation (or the no-check sentence of section 1 when no check command applied), then the thread
+  is resolved.
 - **Idempotency:** skip a thread already showing `isResolved: true` (the `resolved_thread_ids` set,
   §11.4) — append an `idempotency_skip` run-log event rather than re-mutating. Reply idempotency is
   the thread-scoped `reply_key` (no duplicate annotations, NFR-1).
@@ -97,7 +100,8 @@ or GraphQL resolution. Instead, it posts **exactly one** PR conversation follow-
 surface summarizing:
 
 - applied edits count and the pushed commit SHA or branch;
-- validation gates run and their pass/fail state;
+- validation gates run and their pass/fail state, or, when `no_applicable_command` is true, the
+  sentence "No check command applies to the changed paths; no tests ran.";
 - residual findings or terminal state;
 - the posted fallback `/sc:auggie-review` output URL/comment id when available.
 

Q2b dependents. Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-25T03:27:04Z. The diff changes no code symbol: it edits one command file, two skill reference files and one manual test page. No dependents outside the touched set.

Context for the last-but-one acceptance criterion (the full run on the finished change). The run's output is saved at /home/coder/workspaces/worktrees/IronClaude/issue-1247/.dev/issues/1247/regression-gate.log (lines: rc_test, rc_lint, rc_format, rc_verify, rc_vg and the pytest summary lines). In that run `make test` ended with 9 failed, 52394 passed; all 9 failures are in tests/unit/test_ccsession_tag.py and tests/unit/test_ccsession_tiers.py. The coordinator's standing direction for this machine, quoted: "Rerun only the failed ones with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset before you count them as failures." That rerun is saved at /home/coder/workspaces/worktrees/IronClaude/issue-1247/.dev/issues/1247/regression-gate-rerun.log. Read both files yourself and judge the criterion from them; do not rerun the full suite (it takes over an hour on this machine).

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
