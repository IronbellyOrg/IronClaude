7fd822e7e1730503c2a23f358b579025510cde49
Review one task for spec compliance.

Task brief: ## Task 9: Edit the three refs and replace the workflow-run exemption with the ban test

Depends on: Task 8

Edit `src/superclaude/skills/sc-release-testing-protocol/refs/run.md`, `refs/promote.md` and `refs/helpers.md` (sections 4.2 to 4.4), tests first, in `tests/skills/test_release_testing_protocol.py`. In `refs/run.md` replace the row at line 31 (the `gh workflow run ... -f sha=<M2>` and `coder update <workspace>` handoff): on `MERGED pr=<n> commit=<M2> head=<sha>` and `already_final merge pr=<n> commit=<M2>` printed by `promote.sh merge`, note `<M2>` and start the build once, for the last `commit=` of the fix cycle, as Wave 3 of `SKILL.md` says; the same lines printed by `promote.sh run` start nothing because its `PROMOTED` line does; no path of the skill changes the Coder repo except that one dispatch; making the version active and updating the workspace is a person's step, said in words only. Add one sentence to the "Who runs a row" section: a `live` row waits for the ending line of the build of the head it runs on. In `refs/promote.md` add a short section "The Coder test template build": what step (e) of `SKILL.md` does, the line forms by name without numbers, that the build never delays or changes the promotion, and that a person makes the new version active. In `refs/helpers.md` add to the bullet at line 37: when a `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed` line exists for the head under test, the evidence line may add `template=<version>`, while whether the live session runs it stays with the driver's `where=` statement.

In the same task replace the `gh workflow run` exemption in `test_every_gh_command_names_the_origin_repo_or_is_exempt` (line 1215; the exemption is at lines 1223 to 1227) with a test that no text file of the skill (`text_files()` includes `refs/run.md`) holds a `gh workflow run` span or a `coder update` span. Add tests: the new `run.md` row keys on `promote.sh merge` and starts nothing for `promote.sh run`; `SKILL.md` and `refs/run.md` carry the same once-per-cycle rule; the new `refs/promote.md` section states no number or bound; `refs/helpers.md` names `template=` only with a `TEMPLATE_BUILD` full form.

Acceptance criteria:
- The new tests fail before the three ref edits (output in `./artifacts/t9-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py -q` passes after, in full, with the ban test in place and `refs/run.md:31` rewritten in this same task.
- The key-word test (protocol-test lines 1285 to 1313) still finds `MERGED` and `already_final merge` as keys of the script lines (`promote.sh` lines 411 and 422, not edited).
- None of the three refs holds an em dash, an en dash, a command for a person to run, or the word `main` as a branch name.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes (R2:F1).

AC ids (in source order):
T9.AC1: The new tests fail before the three ref edits (output in `./artifacts/t9-red.log`) and `uv run pytest tests/skills/test_release_testing_protocol.py -q` passes after, in full, with the ban test in place and `refs/run.md:31` rewritten in this same task.
T9.AC2: The key-word test (protocol-test lines 1285 to 1313) still finds `MERGED` and `already_final merge` as keys of the script lines (`promote.sh` lines 411 and 422, not edited).
T9.AC3: None of the three refs holds an em dash, an en dash, a command for a person to run, or the word `main` as a branch name.
T9.AC4: `uv run pytest tests/skills/test_worker_contract.py -q` passes (R2:F1).
Global constraints: ## Constraints
- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.
Start sha: 7fd822e7e1730503c2a23f358b579025510cde49
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/run.md b/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
index cca1ac073..15e077e3a 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/run.md
@@ -8,6 +8,7 @@ Loaded in wave 2 of `SKILL.md`; `ROLES` and `<skill base>` are defined there. `<
 - Trust: a step file is read from the candidate commit, which `promote.sh` accepts only when it is already in the development history (reviewed code). Its commands run with this session's own access: the throwaway HOME keeps the real HOME files out of the test, it is not a sandbox. Read each command before you run it; do not run one that pushes, posts, deletes outside the test folder or sends a real token, and tell the owner which step it is.
 - Tier A and B run in this session or in a helper agent, which `refs/helpers.md` says how to brief and check; only this session posts. Tier C runs in a live interactive session, which `refs/helpers.md` says how to start and drive. A step marked `[NOT RUN: 16 Nov ruling]` is not run.
 - A step marked `[PERSON]` is done by a person: post the evidence they paste. The row stays `MISSING` until it is posted. A `human` row is never run by this session: list it in `human_open`.
+- A `live` row waits for the ending line of the build of the head it runs on (Wave 2 of `SKILL.md`); a row of another runner does not wait for it.
 
 ## Evidence and grading
 
@@ -28,7 +29,7 @@ Loaded in wave 2 of `SKILL.md`; `ROLES` and `<skill base>` are defined there. `<
 | `ROW <id> MISSING RERUN` | Run that row again on the live head and post its result |
 | `never_waived <id>:` | A safety row: tell the owner it cannot be waived; it must pass, or the candidate is dropped |
 | `not_waived <id>:` | A Blocking finding with the basis Safety is never waived, on any row: tell the owner as above |
-| `MERGED pr=<n> commit=<M2> head=<sha>` and `already_final merge pr=<n> commit=<M2>` | Show the owner `gh workflow run <workflow> --repo <coder-repo> -f sha=<M2>` and `coder update <workspace>`, and run neither: a person runs the first, merges the pin pull request it opens, then runs the second. No path of this skill changes the Coder repo |
+| `MERGED pr=<n> commit=<M2> head=<sha>` and `already_final merge pr=<n> commit=<M2>` | Printed by `promote.sh merge` for a fix pull request: note `<M2>` and start the build once per fix cycle, for the last `commit=` of the cycle, as Wave 3 of `SKILL.md` says, after an earlier session-started build has ended. The same lines printed by `promote.sh run` start nothing: its `PROMOTED` line does. No path of this skill changes the Coder repo except that one dispatch; making the version active and updating the test workspace is a person's step and is said in words only |
 
 ## The rerun rule
 
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
index 463bddca3..5af65c1f5 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
@@ -42,3 +42,7 @@ The next `check` decides what can run. After `tree_differs` the promotion pull r
 
 - Go: `release` merges staging into the release branch and its merge-back brings every staging fix into development.
 - No-go with merged fixes: `check` refuses `staging_differs` until a person has merged a pull request from staging into development. Development's rules need an approving review the skill's login cannot give, so the owner's bypass by hand is the working path.
+
+## The Coder test template build
+
+Step (e) of Wave 1 in `SKILL.md` starts the Coder test template build for the promoted commit, only on the `PROMOTED` line and from its `commit=` value. The build never delays or changes the promotion: it starts after the promotion is done, runs in the background, and nothing it prints can undo or hold the promotion. The progress line `TEMPLATE_BUILD dispatched` is printed only once the script has identified the run that its own dispatch started; it is not an ending line. Apart from a usage error, which prints nothing but its usage text to the error stream, a call ends with one ending line: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain`. An ending line can come with or without the progress line before it: `TEMPLATE_BUILD uncertain` in particular can come before the run is identified or after the progress line. The reactions table of `SKILL.md` says what to tell the owner for each; only `TEMPLATE_BUILD done` and `TEMPLATE_BUILD resumed` carry a version. A new version is inactive: a person with template admin rights makes it the active version and updates the test workspace, and this session prints no command for either.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md b/src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md
index 137840e6c..ead0c9007 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md
@@ -34,7 +34,7 @@ Run `G02` and `G04` one after the other, in that order, by the same helper (or b
 This applies to every `GnnC` row and to every other row whose step file says it needs an interactive session: parts 2 and 3 of safety row A5. A live session is never started with `claude -p` or `claude --print`.
 
 - Who starts it: a person, or an agent that can drive an interactive session (for example through an Orca terminal). It starts `claude` in the folder the step file names, with the candidate installed in a throwaway HOME, never the real one. Whether an agent can drive such a session is UNVERIFIED: the design plans on the owner's waiver for it, and a first-run screen of a fresh HOME may block an agent.
-- The installed commit: read it with `git rev-parse HEAD` in a clone of the candidate, when there is one; an install made from a git URL or from a `git archive` has no clone (the `SOURCE:` line of `docs/testing/release/e2e-install.sh` says which: `SOURCE: git-url` or `SOURCE: local-archive`), so there use the commit id that was given to that script. Compare it with the live staging head; read the version with `superclaude --version`. Both go into the evidence file. When the session is a stand-in with the candidate installed, because the Coder test template does not exist yet, the evidence line says `where=stand-in` and says the pin check was skipped.
+- The installed commit: read it with `git rev-parse HEAD` in a clone of the candidate, when there is one; an install made from a git URL or from a `git archive` has no clone (the `SOURCE:` line of `docs/testing/release/e2e-install.sh` says which: `SOURCE: git-url` or `SOURCE: local-archive`), so there use the commit id that was given to that script. Compare it with the live staging head; read the version with `superclaude --version`. Both go into the evidence file. When the session is a stand-in with the candidate installed, because the Coder test template does not exist yet, the evidence line says `where=stand-in` and says the pin check was skipped. When a `TEMPLATE_BUILD done` or `TEMPLATE_BUILD resumed` line exists for the head under test, the evidence line may add `template=<version>`, while whether the live session runs it stays with the driver's statement (`where=stand-in` or where it ran).
 - The steps: type each prompt exactly as the step file gives it, wait for the screen, then run the shell check the step names. Paste each typed prompt and its screen result into the evidence file, then the check and its exit code.
 - The evidence comes back as that file, from the person or the agent that drove the session, into this session. This session puts it in the form of `refs/run.md`, grades the findings, and posts it as `refs/run.md` says; the driver posts nothing.
 - When nobody can drive a session, the `GnnC` rows stay `MISSING`, and only the owner's waiver (`refs/run.md`) covers them. Row A5 needs an interactive session for parts 2 and 3: without one it stays `MISSING`, and a safety row is never waived.
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index 95829ed8c..a7b990f79 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -1288,16 +1288,84 @@ def test_every_gh_command_names_the_origin_repo_or_is_exempt() -> None:
             # "gh api" alone names the tool in a sentence about the form of its path.
             if cmd == "gh api" or cmd.startswith(("gh auth status", "gh repo set-")):
                 continue
-            # The Coder pin line is shown to the owner and never run: it names the Coder
-            # repository, which is not `origin`.
-            if cmd.startswith("gh workflow run "):
-                assert "--repo <coder-repo>" in cmd, (rel(path), cmd)
-                continue
+            # a gh workflow run span is not exempt any more: no text file holds one (the test below)
+            assert not cmd.startswith("gh workflow run"), (rel(path), cmd)
             ok = "--repo <R>" in cmd or re.match(r"gh api (user|repos/<R>/)", cmd)
             assert ok, (rel(path), cmd)
     assert seen >= 4
 
 
+def test_no_text_file_holds_a_gh_workflow_run_or_a_coder_update_span() -> None:
+    """The skill never shows a person a command for the Coder repo: the one dispatch is made by
+    scripts/build-template.sh, and making a version active is said in words only."""
+    for path in text_files():
+        text = read(path)
+        for span in spans(text):
+            assert not span.startswith(("gh workflow run", "coder update")), (rel(path), span)
+        assert not re.search(r"\bgh workflow run\b|\bcoder update\b", without_fences(text)), rel(path)
+
+
+def run_md_merge_row() -> list[str]:
+    rows = table_rows(read(RUN_MD), "Reactions of waves 2 to 4")
+    (row,) = [r for r in rows if r[0].startswith("`MERGED pr=<n> commit=<M2> head=<sha>`")]
+    return row
+
+
+def test_the_run_md_merged_row_starts_one_build_per_cycle_for_merge_and_nothing_for_run() -> None:
+    row = run_md_merge_row()
+    assert "`already_final merge pr=<n> commit=<M2>`" in row[0]
+    text = flat(row[1])
+    assert text.startswith("Printed by `promote.sh merge` for a fix pull request:")
+    assert "start the build once per fix cycle, for the last `commit=` of the cycle, as Wave 3 of `SKILL.md` says" in text
+    assert "after an earlier session-started build has ended" in text
+    assert "The same lines printed by `promote.sh run` start nothing: its `PROMOTED` line does." in text
+    assert "except that one dispatch" in text and "is a person's step and is said in words only" in text
+    # the key words of the row are still lines that promote.sh prints
+    assert printed_in_code("MERGED") and printed_in_code("already_final", "merge")
+
+
+def test_skill_md_and_run_md_carry_the_same_once_per_cycle_rule() -> None:
+    skill = flat(read(SKILL_MD))
+    run = flat(read(RUN_MD))
+    for phrase in ("once per fix cycle", "after an earlier session-started build has ended"):
+        assert phrase in skill and phrase in run, phrase
+    assert "A `live` row waits for the ending line of the build of the head it runs on" in run
+
+
+def test_the_promote_md_build_section_states_no_number_or_bound_and_names_the_states() -> None:
+    text = read(PROMOTE_MD)
+    body = flat(section(text, "The Coder test template build"))
+    for state in ("done", "resumed", "failed", "timeout", "not_started", "uncertain", "dispatched"):
+        assert f"`TEMPLATE_BUILD {state}`" in body, state
+    assert "never delays or changes the promotion" in body
+    # the progress line is named only by what triggers it in the script (the run that the call started
+    # has been identified): an ending line comes with or without it, and the text lists no call that
+    # prints it or not, because uncertain can come before the run is identified and after the line
+    assert "is printed only once the script has identified the run that its own dispatch started" in body
+    assert "can come with or without the progress line before it" in body
+    assert "Apart from a usage error" in body
+    for old in (
+        "When the script starts a build",
+        "prints no progress line",
+        "Every call ends with",
+        "prints the progress line `TEMPLATE_BUILD dispatched` and then one ending line",
+    ):
+        assert old not in body, old
+    assert "a person with template admin rights makes it the active version" in body
+    assert not re.search(r"\b(?:30|3600|120|600|20)\b|\b(?:second|seconds|minute|minutes|hour|hours)\b", body)
+    assert not re.search(r"`(?:not_started|uncertain|resumed|timeout)`", text)
+
+
+def test_helpers_md_names_template_equals_only_with_a_template_build_full_form() -> None:
+    text = read(HELPERS_MD)
+    bullets = [ln for ln in text.splitlines() if "template=" in ln]
+    assert len(bullets) == 1, bullets
+    bullet = flat(bullets[0])
+    assert "`TEMPLATE_BUILD done`" in bullet and "`TEMPLATE_BUILD resumed`" in bullet
+    assert "`template=<version>`" in bullet
+    assert "stays with the driver's statement (`where=stand-in` or where it ran)" in bullet
+
+
 def test_the_drop_commands_list_only_open_sub_issues() -> None:
     text = read(PROMOTE_MD)
     assert 'select(.state == "open")' in text


Codegraph context
index_state: fresh
checked_at: 2026-12-18T14:07:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
call codegraph only when index_state: fresh, never to widen scope
Dependents (Q2b, Grep on the floor: markdown and test code; context only, not in the touched set):
- tests/skills/test_release_testing_protocol.py reads every ref (text_files(): SKILL.md, refs/promote.md, run.md, fix.md, result.md, helpers.md, record.md): the key-word test (MERGED and already_final merge are keys of lines promote.sh prints at lines 411 and 422, promote.sh not edited), the line-word tests, the bare key-word test (a span like where= alone is refused, so the helpers sentence uses where=stand-in), the dash and branch-word tests.
- tests/skills/test_worker_contract.py audits write-verb lines of these refs (none added); it passes (t9-green.log).
- SKILL.md Wave 3 carries the once-per-cycle rule that run.md now repeats; the text test compares both.
- docs/developer-guide/release-pipeline.md:107 and the user docs are outside this task.

Delta diff from the previous reviewed tree (empty on the first review): --- a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
@@ -45,4 +45,4 @@
 
 ## The Coder test template build
 
-Step (e) of Wave 1 in `SKILL.md` starts the Coder test template build for the promoted commit, only on the `PROMOTED` line and from its `commit=` value. The build never delays or changes the promotion: it starts after the promotion is done, runs in the background, and nothing it prints can undo or hold the promotion. When the script starts a build it first prints the progress line `TEMPLATE_BUILD dispatched`. Every call ends with one ending line: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain`. A call that finds a finished build (`TEMPLATE_BUILD resumed`), whose dispatch is refused (`TEMPLATE_BUILD not_started`) or that cannot read the runs (`TEMPLATE_BUILD uncertain`) prints no progress line. The reactions table of `SKILL.md` says what to tell the owner for each; only `TEMPLATE_BUILD done` and `TEMPLATE_BUILD resumed` carry a version. A new version is inactive: a person with template admin rights makes it the active version and updates the test workspace, and this session prints no command for either.
+Step (e) of Wave 1 in `SKILL.md` starts the Coder test template build for the promoted commit, only on the `PROMOTED` line and from its `commit=` value. The build never delays or changes the promotion: it starts after the promotion is done, runs in the background, and nothing it prints can undo or hold the promotion. The progress line `TEMPLATE_BUILD dispatched` is printed only once the script has identified the run that its own dispatch started; it is not an ending line. Apart from a usage error, which prints nothing but its usage text to the error stream, a call ends with one ending line: `TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, `TEMPLATE_BUILD failed`, `TEMPLATE_BUILD timeout`, `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain`. An ending line can come with or without the progress line before it: `TEMPLATE_BUILD uncertain` in particular can come before the run is identified or after the progress line. The reactions table of `SKILL.md` says what to tell the owner for each; only `TEMPLATE_BUILD done` and `TEMPLATE_BUILD resumed` carry a version. A new version is inactive: a person with template admin rights makes it the active version and updates the test workspace, and this session prints no command for either.
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -1338,11 +1338,19 @@
     for state in ("done", "resumed", "failed", "timeout", "not_started", "uncertain", "dispatched"):
         assert f"`TEMPLATE_BUILD {state}`" in body, state
     assert "never delays or changes the promotion" in body
-    # the progress line comes only when a build is started; a finished build that is found, a refused
-    # dispatch and an early uncertain call print no progress line, so the text must not say it always does
-    assert "When the script starts a build it first prints the progress line `TEMPLATE_BUILD dispatched`" in body
-    assert "prints no progress line" in body
-    assert "prints the progress line `TEMPLATE_BUILD dispatched` and then one ending line" not in body
+    # the progress line is named only by what triggers it in the script (the run that the call started
+    # has been identified): an ending line comes with or without it, and the text lists no call that
+    # prints it or not, because uncertain can come before the run is identified and after the line
+    assert "is printed only once the script has identified the run that its own dispatch started" in body
+    assert "can come with or without the progress line before it" in body
+    assert "Apart from a usage error" in body
+    for old in (
+        "When the script starts a build",
+        "prints no progress line",
+        "Every call ends with",
+        "prints the progress line `TEMPLATE_BUILD dispatched` and then one ending line",
+    ):
+        assert old not in body, old
     assert "a person with template admin rights makes it the active version" in body
     assert not re.search(r"\b(?:30|3600|120|600|20)\b|\b(?:second|seconds|minute|minutes|hour|hours)\b", body)
     assert not re.search(r"`(?:not_started|uncertain|resumed|timeout)`", text)

Earlier blocking findings of this start (empty on the first review): F2.1 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/refs/promote.md:48 anchor=build-template.sh:238 and :247 (`uncertain run_ambiguous` and `uncertain run_not_found` end the call after a dispatch was accepted, before the `dispatched` line at :320); build-template.sh:259, :261, :266, :290, :293 and :295 (`uncertain` printed after `dispatched`, at :320, was already printed) chk=amiss:n,false:y,harm:n,constraint:n family=promote-md-build-line-order fix=Do not tie the progress line to "starts a build" or to the `uncertain` form. Say it is printed once the run that was started is identified, and that an ending line can come with or without it. covers="the line forms by name without numbers": Two sentences in `promote.md:48` still overstate the script. "When the script starts a build it first prints the progress line `TEMPLATE_BUILD dispatched`" is false when a dispatch is accepted but the run is not identified. "A call that ... cannot read the runs (`TEMPLATE_BUILD uncertain`) prints no progress line" is false when the read of the started run fails, or its log is unreadable or has no matching version line. Test `:1343-1345` pins the first sentence, so the test needs the same change.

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
