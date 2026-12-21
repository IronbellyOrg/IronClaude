e10c1393c129e8e23c80fdd99c0092e46e97f996
Review one task for spec compliance.

Task brief: ## Task 6: Rewrite the live-session method in `refs/helpers.md`

Depends on: Task 5

In `src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md`: the helper brief may run a whole group row, its Tier C part with `scripts/live-session.sh` (`setup`, `check`, `open`, `send`, `close`; never `ready`), still posting nothing; the shared-folder section keeps G02 then G04 (one row each now; delete "The same holds for their Tier C rows"); the section "Driving a live Tier C session" becomes the method of design section 4.3, written once:
- On the test workspace, after `LIVE ready`.
- The scripted tiers of G01, G02, G04 and G17: one `check` block that clones `https://github.com/<R>` into a new `/tmp` folder, checks out the head and runs `scripts/run-test.sh run --row <Gnn> --commit <head> --staging <staging> --file <evidence file>` there (its own throwaway install), then a second `check` that prints the evidence file and its outputs folder, which go into this session's evidence.
- The reuse entries of those tiers (G01 Step 5, G02 Step 3, G04 Step 3, G17 Step 4 hold only a `reuse:` line, which `run-test.sh` reports `NOBLOCK` and leaves to the session; D-006): after `LIVE ready` and again after every later `ready` (each one empties `/tmp`), one `check` per reused block, with the workspace's real HOME and never inside `run-test.sh` (G01 Step 16 compares `/tmp/d05/real.cksum` with the real `~/.claude`), so the folders the live parts use exist; G04 Step 3 is skipped when G02 Step 3 ran in the same pass, because both make `/tmp/d06` and the D06 block refuses an existing folder (R1:F1).
- Per Tier C part, `setup` with the step's setup lines; the session folder is where the block ends; when the step names its working folder by a variable (G07, G10) the block file ends with `cd` to it; a one-line start (G14) is that line without its final `claude`; the step's `export` lines reach the session through the settings file.
- A step that puts its own `bin` folder first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so the session never reaches the real, logged-in `gh`.
- One fresh session per entry with `open`; a later line of the same entry with `send`, only into a session this run opened for that entry, never into a worker, coordinator or person's terminal (the script refuses a handle it did not open); two `claude` starts in one entry (G15 Step 23, then Step 24) are two `open` calls, each after its own `setup`.
- The two shell exceptions, G01 Step 8 and G17 Step 14, use `open --shell` with the step's own start line ending `; exit`, answer Claude's first-run screens with `send`, and the reason is stated once: the step sets the environment Claude starts with, which `orca agent launch` cannot.
- G09 Step 13 needs a real terminal but no Claude session: `check` runs its line under `script -qec '<line>' /dev/null`.
- The step's checks and any line between sessions with `check --source <env file>`; `close` when the entry is done.
- A5 Part 2 then Part 3 (Part 3 with `--source` Part 2's env file).
- The evidence file holds the typed lines, the screen text and the checks with exit codes; the transcript on the workspace (`~/.claude/projects/<folder with / and . turned into ->/`) holds what scrolled off the screen; the evidence line names the workspace and the template version.
Delete "Who starts it: a person, or an agent ... the design plans on the owner's waiver for it", the stand-in text (line 37), the `git rev-parse HEAD` and `SOURCE:` installed-commit bullet (the `ready` line replaces it), and "When nobody can drive a session, the `GnnC` rows stay `MISSING`, and only the owner's waiver (`refs/run.md`) covers them". Keep "Row A5 needs an interactive session for parts 2 and 3: without one it stays `MISSING`, and a safety row is never waived" and "A live session is never started with `claude -p` or `claude --print`". In `tests/skills/test_release_testing_protocol.py` delete the prose pins of the removed text: `test_helpers_md_names_template_equals_only_with_a_template_build_full_form` (line 1104) and `test_helpers_names_a5_as_needing_an_interactive_session_and_missing_without_one` (line 1503).

Acceptance criteria:
- T6.AC1: `grep -n "GnnC\|stand-in\|owner.s waiver\|a person, or an agent" src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md` prints nothing.
- T6.AC2: `refs/helpers.md` names every verb it tells the session to run exactly as the script spells it, the typing rule appears once, and the two shell exceptions are named once with their reason.
- T6.AC3: `a5_problems` in `tests/skills/test_release_testing_step_files.py` still finds no problem in the helpers text: `uv run pytest tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_promote.py -q` passes after `make sync-dev`, the evidence in `./artifacts/t6-tests.log`.


Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md; `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/ (reading its logs is allowed; its retries/ folder is not).
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (you may Read any file there and run read-only commands).
Earlier tasks: Task 4 added scripts/live-session.sh (verbs ready, setup, check, open, send, close; open --shell; setup --path-first; check --source; LIVE lines; a refused call prints LIVE refuse). Task 5 rewrote SKILL.md, refs/run.md, refs/result.md and refs/promote.md. Tasks 7 to 10 later change README.md and the step files, so step-file text that still says otherwise is not this task's. Coordinator direction (Clay's standing direction): only real bugs that give a wrong result in ordinary use block a task; hardening findings are notes.
Global constraints: ## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. A prose-pinning test of changed or removed text, or its asserts that pin that text, is deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session moves the test workspace itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`. The two shell exceptions are G01 Step 8 and G17 Step 14 (`orca terminal create`), each because the step sets the environment Claude starts with, which `orca agent launch` cannot (`.dev/issues/1479/proof/home-env.txt`); both were decided by the coordinator on 20 Dec under Clay's standing direction, and Clay did not answer either himself. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal. G09 Step 13 opens no session: it runs through `check` under `script`.
- Safety: every session whose step puts a `gh` or `git` stand-in first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so no session reaches the real, logged-in `gh` (sessions run with permission prompts off, `proof/typing-2.txt:46`).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open. No task before Task 12 runs a live entry.
- Plain English, no em or en dashes in every changed text; the new script and new skill text hold none of the words `integration`, `master` or `main`. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

Start sha: e10c1393c129e8e23c80fdd99c0092e46e97f996
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md b/src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md
index ead0c9007..16f543818 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md
@@ -1,4 +1,4 @@
-# Wave 2: briefing a helper agent and driving a live Tier C session
+# Wave 2: briefing a helper agent and driving live sessions
 
 Loaded in wave 2 of `SKILL.md` together with `refs/run.md`; `ROLES` and `<skill base>` are defined there. A helper is optional: this session may run every Tier A and Tier B step itself, and then the first section does not apply. Only this session posts.
 
@@ -6,11 +6,11 @@ Loaded in wave 2 of `SKILL.md` together with `refs/run.md`; `ROLES` and `<skill
 
 - One helper runs one row and nothing else. It posts nothing, files no issue and runs no script of this skill; it hands back one result file and stops.
 - The brief carries: the row id, the path of the step file at the candidate commit, the one result file path the helper saves to (a new file in a private folder made with `mktemp -d`, never inside the checkout), the live staging head in full for the first line of that file, and the trust rule of `refs/run.md` word for word. It carries no token and no command to run beyond the step file.
-- A helper runs Tier A and Tier B only. A Tier C step needs a live session (below), so a helper never starts one.
+- A helper may run a whole group row: its Tier A and B, and its Tier C part with `scripts/live-session.sh` (`setup`, `check`, `open`, `send`, `close`; never `ready`, which only this session runs), as "Driving a live Tier C session" below says. It still posts nothing.
 - Copy this brief and fill the values in angle brackets:
 
 ```text
-You run one row of a release test: row <id>. Your step file is <step file path>, as it is at the candidate commit. Run its Tier A and Tier B steps in order, one shell per tier, in a throwaway HOME and never the real one.
+You run one row of a release test: row <id>. Your step file is <step file path>, as it is at the candidate commit. Run its Tier A and Tier B steps in order, one shell per tier, in a throwaway HOME and never the real one. Run its Tier C steps only when the session that sent you says so, as it tells you.
 Read each command before you run it; do not run one that pushes, posts, deletes outside the test folder or sends a real token, and tell the owner which step it is.
 You cannot reach the owner: name that step in your result file instead, and the session that sent you tells the owner.
 Post nothing anywhere and file no issue: only the session that sent you posts. Run this one row and no other.
@@ -27,14 +27,19 @@ The step files of `G02` and `G04` share one fixed scratch folder by design:
 /tmp/d06
 ```
 
-Run `G02` and `G04` one after the other, in that order, by the same helper (or by this session). The step file of `G04` uses the folder `G02` left in place and builds it only when it is gone. So these two rows are never run at the same time: not by two helpers, and not by a helper and this session. The same holds for their Tier C rows.
+Run `G02` and `G04` one after the other, in that order, by the same helper (or by this session). The step file of `G04` uses the folder `G02` left in place and builds it only when it is gone. So these two rows are never run at the same time: not by two helpers, and not by a helper and this session.
 
 ## Driving a live Tier C session
 
-This applies to every `GnnC` row and to every other row whose step file says it needs an interactive session: parts 2 and 3 of safety row A5. A live session is never started with `claude -p` or `claude --print`.
-
-- Who starts it: a person, or an agent that can drive an interactive session (for example through an Orca terminal). It starts `claude` in the folder the step file names, with the candidate installed in a throwaway HOME, never the real one. Whether an agent can drive such a session is UNVERIFIED: the design plans on the owner's waiver for it, and a first-run screen of a fresh HOME may block an agent.
-- The installed commit: read it with `git rev-parse HEAD` in a clone of the candidate, when there is one; an install made from a git URL or from a `git archive` has no clone (the `SOURCE:` line of `docs/testing/release/e2e-install.sh` says which: `SOURCE: git-url` or `SOURCE: local-archive`), so there use the commit id that was given to that script. Compare it with the live staging head; read the version with `superclaude --version`. Both go into the evidence file. When the session is a stand-in with the candidate installed, because the Coder test template does not exist yet, the evidence line says `where=stand-in` and says the pin check was skipped. When a `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed` line exists for the head under test, the evidence line may add `template=<version>`, while whether the live session runs it stays with the driver's statement (`where=stand-in` or where it ran).
-- The steps: type each prompt exactly as the step file gives it, wait for the screen, then run the shell check the step names. Paste each typed prompt and its screen result into the evidence file, then the check and its exit code.
-- The evidence comes back as that file, from the person or the agent that drove the session, into this session. This session puts it in the form of `refs/run.md`, grades the findings, and posts it as `refs/run.md` says; the driver posts nothing.
-- When nobody can drive a session, the `GnnC` rows stay `MISSING`, and only the owner's waiver (`refs/run.md`) covers them. Row A5 needs an interactive session for parts 2 and 3: without one it stays `MISSING`, and a safety row is never waived.
+This applies to the Tier C part of every group row and to parts 2 and 3 of safety row A5. A live session is never started with `claude -p` or `claude --print`. Everything runs through `scripts/live-session.sh` on the Coder test workspace (`TEST_WORKSPACE`, `TEST_ENVIRONMENT`), after `LIVE ready` (Wave 2 of `SKILL.md`); the script prints one `LIVE` line last for each call.
+
+- The scripted tiers of `G01`, `G02`, `G04` and `G17`: one `check` block clones `https://github.com/<R>` into a new `/tmp` folder, checks out the head and runs `scripts/run-test.sh run --row <Gnn> --commit <head> --staging <staging> --file <evidence file>` there (it makes its own throwaway install); a second `check` prints the evidence file and its outputs folder, which go into this session's evidence.
+- The reuse entries of those tiers (`G01` Step 5, `G02` Step 3, `G04` Step 3 and `G17` Step 4 hold only a `reuse:` line, which `run-test.sh` leaves to the session): after `LIVE ready`, and again after every later `ready` (each one empties `/tmp`), run one `check` per reused block with the workspace's real HOME, never inside `run-test.sh` (`G01` Step 16 compares `/tmp/d05/real.cksum` with the real `~/.claude`), so the folders the live parts use exist. `G04` Step 3 is skipped when `G02` Step 3 ran since the last `ready`, because both make `/tmp/d06` and the `G04` block refuses an existing folder.
+- Per Tier C part, `setup` with the step's setup lines. The session folder is the folder the block ends in (its last `cd`). When the step names its working folder by a variable instead (`G07`, `G10`: "Start the live session with `$S` as its working folder"), the block file ends with `cd` to it. A one-line start (`G14`) is that line without its final `claude`. The step's `export` lines reach the session through the settings file `setup` writes.
+- A step that puts its own `bin` folder first (`G01` Step 13, `G06` Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so the session never reaches the real, logged-in `gh`.
+- One fresh session per entry, with `open`. A later line of the same entry goes in with `send`, only into a session this run opened for that entry, never into a worker, coordinator or person's terminal (the script refuses a handle it did not open). Two `claude` starts in one entry (`G15` Step 23, then Step 24) are two `open` calls, each after its own `setup`. `close` the session when the entry is done.
+- Two steps open a shell instead, with `open --shell`: `G01` Step 8 and `G17` Step 14. The step sets the environment Claude starts with, which `orca agent launch` cannot (a settings file cannot set `HOME`: `.dev/issues/1479/proof/home-env.txt`). Their start line ends with `; exit`, and the first-run screens of Claude are answered with `send`.
+- `G09` Step 13 needs a real terminal but no Claude session: `check` runs its line under `script -qec '<line>' /dev/null`.
+- The step's checks, and any line between sessions, run with `check --source <env file>`.
+- Row A5 needs an interactive session for parts 2 and 3: without one it stays `MISSING`, and a safety row is never waived. Run Part 2, then Part 3 with `--source` the env file of Part 2.
+- The evidence file holds each typed line, the screen text of its `--out` file, and the checks with their exit codes; the transcript on the workspace (`~/.claude/projects/<folder with / and . turned into ->/`) holds what scrolled off the screen. The evidence line names the workspace and the template version. It comes back to this session, which puts it in the form of `refs/run.md`, grades the findings and posts it; the driver posts nothing.
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index 5e5385f8a..5845dfc41 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -1082,20 +1082,6 @@ def test_the_promote_md_build_section_states_no_number_or_bound_and_names_the_st
     assert not re.search(r"`(?:not_started|uncertain|resumed|timeout)`", text)
 
 
-def test_helpers_md_names_template_equals_only_with_a_template_build_full_form() -> (
-    None
-):
-    text = read(HELPERS_MD)
-    bullets = [ln for ln in text.splitlines() if "template=" in ln]
-    assert len(bullets) == 1, bullets
-    bullet = flat(bullets[0])
-    assert "`TEMPLATE_BUILD done`" in bullet and "`TEMPLATE_BUILD resumed`" in bullet
-    assert "`template=<version>`" in bullet
-    assert (
-        "stays with the driver's statement (`where=stand-in` or where it ran)" in bullet
-    )
-
-
 def test_the_drop_commands_list_only_open_sub_issues() -> None:
     text = read(PROMOTE_MD)
     assert 'select(.state == "open")' in text
@@ -1489,38 +1475,6 @@ def test_the_session_checks_the_first_line_of_the_result_file_before_it_posts()
     assert "`RESULT <id> <40-hex> PASS|FAIL|SKIP`" in read(RUN_MD)
 
 
-def test_helpers_names_a5_as_needing_an_interactive_session_and_missing_without_one() -> (
-    None
-):
-    live = flat(section(read(HELPERS_MD), "Driving a live Tier C session"))
-    sentence = next(s for s in re.split(r"(?<=\.) ", live) if "Row A5" in s)
-    assert "interactive session" in sentence and "stays `MISSING`" in sentence
-    assert "a safety row is never waived" in sentence
-    # Parts 2 and 3 of A5 and every Tier C row share the one procedure.
-    assert "parts 2 and 3 of safety row A5" in live and "`GnnC`" in live
-    # Who starts it, how the commit is read, how the evidence comes back, and what is UNVERIFIED.
-    assert "a person, or an agent that can drive an interactive session" in live
-    assert "throwaway HOME" in live and "`git rev-parse HEAD`" in live
-    # An install from a git archive has no clone: the ref says what to use there, and the script says so.
-    assert (
-        "`SOURCE: local-archive`" in live
-        and "commit id that was given to that script" in live
-    )
-    assert "SOURCE: local-archive" in read(
-        REPO_ROOT / "docs/testing/release/e2e-install.sh"
-    )
-    assert (
-        "paste each typed prompt" in live.lower() or "Paste each typed prompt" in live
-    )
-    assert "UNVERIFIED" in live
-    assert "never started with `claude -p` or `claude --print`" in live
-    assert "`where=stand-in`" in live
-    # The commit command is the one the step files use.
-    assert "git rev-parse HEAD" in read(
-        REPO_ROOT / "docs/testing/release/XC-cross-cutting.md"
-    )
-
-
 def test_helpers_names_the_shared_d06_folder_of_g02_and_g04_and_never_runs_them_together() -> (
     None
 ):

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:25:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor): refs/helpers.md is named by SKILL.md (Wave 2, files table) and refs/run.md and read by tests/skills/test_release_testing_protocol.py and tests/skills/test_release_testing_step_files.py (a5_problems), all in the AC test run; the verbs it names are those of scripts/live-session.sh.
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
