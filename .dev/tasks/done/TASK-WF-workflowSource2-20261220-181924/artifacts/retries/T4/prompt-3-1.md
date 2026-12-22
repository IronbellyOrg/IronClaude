<!-- trimmed 2026-12-22 from 681 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/prompt-3-1.md -->
002254171132d049e830512890b8abdcdd5f6a71
Review one task for spec compliance.

Task brief: ## Task 4: Add `scripts/live-session.sh`, its tests and its two script-list entries
[trimmed: 12 lines copied from .dev/tasks/done/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md (lines 63-74)]
- T4.AC1: `uv run pytest tests/skills/test_release_testing_live_session.py tests/skills/test_release_testing_e2e_install.py tests/skills/test_release_testing_build_template.py tests/skills/test_release_testing_promote.py -q` passes (evidence `./artifacts/t4-tests.log`); every verb ends with one `LIVE` line, and a failed or refused verb exits non-zero.
- T4.AC2: `grep -n 'claude -p\|--print\|surface chat' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` prints nothing; the only `orca terminal create` call is behind `--shell`; `grep -nw 'integration\|master\|main' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` prints nothing.
- T4.AC3: The script holds no default workspace, environment or repository name (the caller passes them) and reads no secret.
- T4.AC4: The script is about 200 lines; its line count is written in `./artifacts/t4-size.md`.
- T4.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:1


Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md; `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/ (reading its logs is allowed; its retries/ folder is not).
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (you may Read any file there and run read-only commands).
Global note: the checkout's files were made with umask 077, so build-template.sh had mode 700 in the working tree although git records 100755; the implementer ran chmod 755 on it (no content or git change) so test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n can pass.
Global constraints: ## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. A prose-pinning test of changed or removed text, or its asserts that pin that text, is deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session moves the test workspace itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`. The two shell exceptions are G01 Step 8 and G17 Step 14 (`orca terminal create`), each because the step sets the environment Claude starts with, which `orca agent launch` cannot (`.dev/issues/1479/proof/home-env.txt`); both were decided by the coordinator on 20 Dec under Clay's standing direction, and Clay did not answer either himself. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal. G09 Step 13 opens no session: it runs through `check` under `script`.
- Safety: every session whose step puts a `gh` or `git` stand-in first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so no session reaches the real, logged-in `gh` (sessions run with permission prompts off, `proof/typing-2.txt:46`).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open. No task before Task 12 runs a live entry.
- Plain English, no em or en dashes in every changed text; the new script and new skill text hold none of the words `integration`, `master` or `main`. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

Start sha: 002254171132d049e830512890b8abdcdd5f6a71
Diff against the start snapshot: [trimmed: 13 lines copied from .dev/tasks/done/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/attempt-3.diff (lines 1-13)]
[trimmed: 12 lines copied from .dev/tasks/done/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/attempt-3.diff (lines 253-264)]
[trimmed: 239 lines copied from .dev/tasks/done/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/attempt-3.diff (lines 14-252)]
[trimmed: 297 lines copied from .dev/tasks/done/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/attempt-3.diff (lines 265-561)]

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:25:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor): live-session.sh is new, so it has no caller yet (the skill text that calls it is Tasks 5 and 6); it sources common.sh and uses only usage_error and clip from it (both unchanged); the G01 presence loop is read by tests/skills/test_release_testing_build_template.py:1770 (test_the_g01_presence_loop_lists_the_script_after_record_sh_and_keeps_its_expected_result), in the AC test run.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/dev/fd/63 b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
old mode 100644
new mode 100755
index 000000000..6d9ff08f4
--- a/dev/fd/63
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
@@ -16,7 +16,7 @@
 # Bounds  : seconds below; test-only settings RELEASE_TESTING_LIVE_IDLE_BOUND, _READY_BOUND,
 #           _FORWARD_BOUND and _POLL shorten them.
 
-set -u -o pipefail
+set -f -u -o pipefail # -f: the ? names in TAKES must never match files
 
 SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
 # shellcheck source=common.sh
diff --git a/dev/fd/63 b/tests/skills/test_release_testing_live_session.py
index 000000000..e23153570 100644
--- a/dev/fd/63
+++ b/tests/skills/test_release_testing_live_session.py
@@ -80,6 +80,12 @@ class Live:
             (bin_dir / name).chmod(0o755)
         self.log = tmp / "calls.log"
         self.log.write_text("", encoding="utf-8")
+        for decoy in (
+            "shells",
+            "sources",
+            "path-firsts",
+        ):  # match shell? source? path-first?
+            (tmp / decoy).write_text("", encoding="utf-8")
         self.prov = tmp / "provenance"
         self.state = tmp / "state"
         self.env = {
@@ -98,6 +104,7 @@ class Live:
             capture_output=True,
             text=True,
             env={**self.env, **env},
+            cwd=self.tmp,  # a folder holding the decoys
             timeout=60,
         )
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T4.AC1 at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:200 anchor="a failed or refused verb exits non-zero" chk=y,n,n,n family=exit-status fix=end the remote script with a marker printed after the block, for example run the block in a subshell and then print __RT_RAN with its exit code, take exit=<n> from that marker, and when the marker is missing (the bash never ran) print a LIVE line and exit non-zero first=A1 origin=new: `check` always exits 0, even when `coder ssh` never reached the workspace. With a fake `coder` whose ssh exits 1 without running anything, the script printed `LIVE check exit=1` and returned rc=0, which is the same line a block that exits 1 produces. A caller therefore cannot tell a failed check from a block result. The design gives exit 0 only "when the bash ran" (.dev/issues/1479/design.md:49).
F1.2 sev=blocking trigger=B1 ac=T4.AC4 at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:278 anchor="The script is about 200 lines" chk=y,n,n,n family=size fix=bring the script to about 200 lines, for example by folding the repeated jq error-code reads into one helper and shortening the header, or have the AC target revised by the plan owner first=A1 origin=new: `wc -l` gives 278 lines, about 40 percent over the "about 200 lines" of the AC and of design section 4.1 (.dev/issues/1479/design.md:58). t4-size.md records the count and the reason, but the count does not meet the target.
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:8 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:8 chk=n,y,n,n family=header-accuracy fix=say that open and send print only their LIVE line and write the screen to the --out file first=A1 origin=new: Header line 8 says the output is "the block's, the update's or the screen's text, then one last line". In fact open and send write the screen only to the --out file (lines 213-216) and print just the LIVE line on stdout, which the fake-orca runs confirmed.
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:56 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:56 chk=n,y,n,n family=flag-parsing fix=stop bash from treating the optional flag names as file patterns, for example read them into an array with read -ra and loop over "${names[@]}" quoted, or run the loop under set -f first=A2 origin=fix-induced: The loop that checks required flags expands `${TAKES[$VERB]}` without quotes, so bash treats `shell?`, `source?` and `path-first?` as file-name patterns and matches them against files in the caller's current folder. Against fake coder and orca, from a folder holding a file named `shells`, a valid `open` without `--shell` stopped with "missing --shells" and exit 2. From a folder holding a file named `sources`, a valid `check` without `--source` stopped with "missing --sources" and exit 2. Both runs break the usage lines (26-28) and the comment at line 40 that says a name ending in ? may be left out. The repository root has no such file today, so a run started there is not affected.

Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:167
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh: 233 lines (size probe)
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:7
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:19
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:50
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:56
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:123


[trimmed: 20 lines copied from src/superclaude/skills/sc-implement-protocol/refs/qa.md (lines 332-351)]
