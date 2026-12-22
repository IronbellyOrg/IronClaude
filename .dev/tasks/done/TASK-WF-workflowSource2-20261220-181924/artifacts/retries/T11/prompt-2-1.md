27d119285967c843b38daa6d5cf47d0825a75057
Review one task for spec compliance.

Task brief: ## Task 11: Add the changelog entries and run the full suite

Depends on: Task 7, Task 8, Task 9, Task 10

Under `## [Unreleased]` of `CHANGELOG.md`, in the style of the existing entries: `### Changed: release testing runs the live-session tests itself (issue 1479)` (the test workspace moves to the candidate's template version with no person step and its active version is unchanged; live entries run in Orca terminal sessions through `scripts/live-session.sh`, a second line of an entry typed into the session release testing opened for it; G01 Step 8 and G17 Step 14 run in a shell because they set Claude's starting environment; one test issue per group, 31 for the current catalogue; G01 Step 13 and G06 Step 5 run against local scratch repositories; a `[PERSON]` step is reported and never holds the verdict; A5 Parts 2 and 3 switch the codegraph start hook off and take the tree hash right before the Part 3 session) and `### Removed: the separate live test issues and the owner waiver route for live tests (issue 1479)`. Then run `make sync-dev`, `make verify-sync` and the full suite.

Acceptance criteria:
- T11.AC1: The two headings start with `Changed:` and `Removed:` and sit under `## [Unreleased]`; the text has no em or en dash (`grep -nP '[\x{2013}\x{2014}]'` on the added lines prints nothing).
- T11.AC2: `make verify-sync` passes, and `uv run pytest -q` (the full suite) passes, or its failures are the same as on `origin/integration` before this change (each named in `./artifacts/t11-suite.md` with the base run's output); the evidence in `./artifacts/t11-tests.log`.


Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md; `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/ (reading its logs is allowed; its retries/ folder is not).
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (you may Read any file there and run read-only commands).
Reviewer note: real gh and git writes are forbidden; read-only commands only. The full suite was run by the orchestrator; read ./artifacts/t11-suite.md and ./artifacts/t11-tests.log, do not rerun the suite.
Global constraints: ## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. A prose-pinning test of changed or removed text, or its asserts that pin that text, is deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session moves the test workspace itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`. The two shell exceptions are G01 Step 8 and G17 Step 14 (`orca terminal create`), each because the step sets the environment Claude starts with, which `orca agent launch` cannot (`.dev/issues/1479/proof/home-env.txt`); both were decided by the coordinator on 20 Dec under Clay's standing direction, and Clay did not answer either himself. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal. G09 Step 13 opens no session: it runs through `check` under `script`.
- Safety: every session whose step puts a `gh` or `git` stand-in first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so no session reaches the real, logged-in `gh` (sessions run with permission prompts off, `proof/typing-2.txt:46`).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open. No task before Task 12 runs a live entry.
- Plain English, no em or en dashes in every changed text; the new script and new skill text hold none of the words `integration`, `master` or `main`. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

Start sha: 27d119285967c843b38daa6d5cf47d0825a75057
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index e262e2e15..5129fa769 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,17 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Changed: release testing runs the live-session tests itself (issue 1479)
+
+- The Coder test workspace moves to the candidate's template version with no person step: `scripts/live-session.sh ready` reads the installed commit, runs `coder update --template-version` only when it differs from the staging head, and restarts the port forward when the paired Orca server stops answering. The template's active version is never changed.
+- Live entries run in Orca terminal sessions through the same script (`setup`, `check`, `open`, `send`, `close`). A second line of an entry is typed with `send` only into a session release testing opened for that entry. `G01` Step 8 and `G17` Step 14 run in a shell, because they set the environment Claude starts with.
+- One test issue per group now holds all its tiers (31 for the current catalogue), and the Tier C part runs on the test workspace after `LIVE ready`. A `[PERSON]` step is reported as not run, listed in `human_open`, and never holds the verdict.
+- `G01` Step 13 and `G06` Step 5 run against local scratch repositories with a stand-in `gh`, so they need no person and no real repository. Row A5 Parts 2 and 3 switch the codegraph start hook off and save the tree hash right before the Part 3 session.
+
+### Removed: the separate live test issues and the owner waiver route for live tests (issue 1479)
+
+- The `GnnC` test issues (one per group with a Tier C step), the stand-in install for live parts, and the owner waiver that let a candidate pass without its live tests are gone. A candidate with no test workspace on the staging head leaves its live rows without a result.
+
 ### Changed: `/sc:release` asks nothing and waits instead of stopping (issue 1469)
 
 - There is no typed go. The commit it merges, tags and checks is the record commit that `record.sh check` prints; `release.sh merge` and `tag` no longer take `--go`, and `tag` reads its title from the release notes of that commit.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
index 0bd6bbe24..a6a29c658 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
@@ -192,6 +192,9 @@ wait_and_read() {
 
 cmd_open() {
     local out h=""
+    # a folder a reuse entry made has no setup: register it here (a repeat is harmless)
+    orca repo add --path "${F[folder]}" --kind folder --environment "$E" --json >/dev/null 2>&1 ||
+        refuse_live orca_failed "orca repo add failed for ${F[folder]}"
     if [ "${F[shell]}" = 1 ]; then # G01 Step 8 and G17 Step 14 only
         out=$(orca terminal create --worktree "path:${F[folder]}" --command "${F[line]}" --environment "$E" --json 2>&1) &&
             h=$(field .result.terminal.handle "$out")
diff --git a/tests/skills/test_release_testing_live_session.py b/tests/skills/test_release_testing_live_session.py
index 502497338..611a8afe4 100644
--- a/tests/skills/test_release_testing_live_session.py
+++ b/tests/skills/test_release_testing_live_session.py
@@ -263,7 +263,14 @@ def test_open_launches_a_terminal_session_and_saves_the_screen(live: Live) -> No
     res = live.run("open", *args, "--out", str(out))
     assert res.returncode == 0, res.stdout
     assert last(res) == f"LIVE idle terminal=term_agent1 screen={out}"
-    (launch,) = [c for c in live.calls("orca") if "agent launch" in c]
+    calls = live.calls("orca")
+    (launch,) = [c for c in calls if "agent launch" in c]
+    (register,) = [c for c in calls if "repo add" in c]
+    assert (
+        register
+        == "orca repo add --path /tmp/rt-x --kind folder --environment rt-env --json"
+    )
+    assert calls.index(register) < calls.index(launch)
     assert launch.startswith(
         "orca agent launch --agent claude --worktree path:/tmp/rt-x --surface terminal "
         "--prompt /sc:help --environment rt-env"

index_state: fresh
checked_at: 2026-12-20T18:25:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: CHANGELOG.md has no code dependents. The diff also holds a 3-line change to scripts/live-session.sh (open registers the folder with orca repo add) and its test assert; they were made during the Task 12 proof and are not a Task 11 deliverable.
Delta diff from the previous reviewed tree (empty on the first review): Fix pass notes (orchestrator): ran make sync-dev and make verify-sync after the last source edit; their output is appended at the end of ./artifacts/t11-tests.log and saved as ./artifacts/t11-sync.log. ./artifacts/t11-suite.md now holds the base-run output (mode-700 hook script, tests/observe folder). No product file changed in the fix pass.

Earlier blocking findings of this start (empty on the first review): F1.1 ac=T11.AC2 at=Makefile:176 anchor="`make verify-sync` passes" chk=y,n,n,n family=verify-sync-evidence fix=run `make sync-dev` then `make verify-sync`, append its output to ./artifacts/t11-tests.log: verify-sync reported drift for live-session.sh and t11-tests.log held no verify-sync output.
F1.2 ac=T11.AC2 at=./artifacts/t11-suite.md:14 anchor="the same as on `origin/integration` before this change (each named in `./artifacts/t11-suite.md` with the base run's output)" chk=y,n,n,n family=suite-base-parity fix=record base-run output for the three rows that do not fail on the plain base archive: no base-run output was given for them.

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
