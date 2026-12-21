c14f93f4fff8fde3f0fa76254b108899baf528a3
Review one task for spec compliance.

Task brief: ## Task 8: Make G01 Step 13 a live step against a scratch repository, and Step 8 a shell step

Depends on: Task 4

In `docs/testing/release/G01-routing-help.md`, Step 8 (line 152): say it runs in an `orca terminal create` shell on the test workspace, its start line as D05 Step 8 gives it ending `; exit`. Step 13 (line 206): drop `[PERSON]`; replace the reuse of D05 Steps 13 to 15 with its own blocks: setup `S=$(mktemp -d /tmp/rt-g01s13.XXXXXXXX)`, a scratch repository `$S/sandbox` (`git init`, `origin` = `https://github.com/scratch-owner/d05-issue-sandbox`, push URL `file:///g01-no-such-remote/`), the `git` stand-in of A5 Part 2 in `$S/bin` (refuses `push`, `pull`, `fetch`, `ls-remote`, `clone`), a `gh` stand-in in `$S/bin` that logs every call to `$G01_AUDIT`, answers `auth status`, `repo view` and `api user` (honouring `-q` and `--jq` as A5 Part 3's does), answers `issue create` by copying its `--body-file` file to `$S/issue-body.md` and printing `https://github.com/scratch-owner/d05-issue-sandbox/issues/1`, and refuses every other call; `export SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` and the stand-in variables; the checksums of `~/.claude/ISSUE-HANDOFF.md` and `~/.claude/ISSUE-BACKLOG.md` saved to `$S/templates.cksum`; `cd "$S/sandbox"` last; the session starts there with `PATH="$S/bin:$PATH"`. Typed line: D05 Step 14's request ("File a backlog issue in this repository: the CSV export ignores the --delimiter flag. We tried passing ';' and still got commas. Done when the export honours the flag and has a test."). Check block: the count of `issue create` lines (1), that line holds `--body-file` and `--repo scratch-owner/d05-issue-sandbox` (each read on its own), the `## ` headings of `$S/issue-body.md` (the four of `ISSUE-BACKLOG.md`, in order), no `<...>` placeholder left, the template checksums unchanged, and no call other than `auth status`, `repo view`, `api user`, `issue create`. Expected result in the same shape as today's Step 13. No live run in this task (Task 12 runs it).

Acceptance criteria:
- T8.AC1: `grep -n '\[PERSON\]\|sandbox repository on the person' docs/testing/release/G01-routing-help.md` prints nothing, and Step 8 names the shell.
- T8.AC2: Every name the check reads is made by the setup block (`$G01_AUDIT`, `$S/issue-body.md`, `$S/templates.cksum`): read the blocks side by side and record the pairs in `./artifacts/t8-names.md`.
- T8.AC3: `uv run pytest tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_build_template.py -q` passes, the evidence in `./artifacts/t8-tests.log`.


Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md; `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/ (reading its logs is allowed; its retries/ folder is not).
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (you may Read any file there and run read-only commands).
Earlier tasks: Task 4 added scripts/live-session.sh (verbs ready, setup, check, open, send, close; setup --path-first; check --source; open --shell); Tasks 5 to 7 rewrote the skill text, refs/helpers.md, README.md, G15 and G17. Coordinator direction (Clay's standing direction): only real bugs that give a wrong result in ordinary use block a task; hardening findings are notes. A dry run of the Step 13 setup and check blocks in one local shell passed (see ./artifacts/t8-names.md); no live run belongs to this task.
Global constraints: ## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. A prose-pinning test of changed or removed text, or its asserts that pin that text, is deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session moves the test workspace itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`. The two shell exceptions are G01 Step 8 and G17 Step 14 (`orca terminal create`), each because the step sets the environment Claude starts with, which `orca agent launch` cannot (`.dev/issues/1479/proof/home-env.txt`); both were decided by the coordinator on 20 Dec under Clay's standing direction, and Clay did not answer either himself. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal. G09 Step 13 opens no session: it runs through `check` under `script`.
- Safety: every session whose step puts a `gh` or `git` stand-in first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so no session reaches the real, logged-in `gh` (sessions run with permission prompts off, `proof/typing-2.txt:46`).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open. No task before Task 12 runs a live entry.
- Plain English, no em or en dashes in every changed text; the new script and new skill text hold none of the words `integration`, `master` or `main`. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

Start sha: c14f93f4fff8fde3f0fa76254b108899baf528a3
Diff against the start snapshot: diff --git a/docs/testing/release/G01-routing-help.md b/docs/testing/release/G01-routing-help.md
index 92c225a3e..6488c3ddd 100644
--- a/docs/testing/release/G01-routing-help.md
+++ b/docs/testing/release/G01-routing-help.md
@@ -155,6 +155,8 @@ Details: the table has the three rows of `~/.claude/HOW-WE-WORK.md` between its
 
 reuse: docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md Step 8 (Do block; needs Step 5)
 
+This step runs in an `orca terminal create` shell on the test workspace, through `scripts/live-session.sh open --shell`: the start line is the one of D05 Step 8, ending `; exit`, because the step sets the environment Claude starts with (`HOME=/tmp/d05/home`).
+
 **Expected result:** in place of the table, exactly `Routing guide not found. pipx/pip install: run superclaude update. Plugin install: update the SuperClaude plugin. Until then, recommendations do not use the routing guide.`
 
 The Commands group shows only `/sc:help`, and Skills and Project-local show their `Nothing installed at ...` lines. The folder `/tmp/d05/home` is the only home written to.
@@ -203,13 +205,62 @@ This checks that Claude Code honours the `user-invocable: false` front matter; t
 
 **Result:** (the runner fills this in)
 
-#### Step 13 - an issue is filed from a filled copy of a template (from D05 Steps 13 to 15) [PERSON]
+#### Step 13 - an issue is filed from a filled copy of a template (from D05 Steps 13 to 15)
 
 **Do:**
 
-reuse: docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md Steps 13 to 15 (Do blocks; a person creates and later deletes the private sandbox repository on the person's own account)
+Everything stays in a local scratch repository with a made-up `origin` and a `gh` stand-in that logs every call and files nothing. Set up (`live-session.sh setup --path-first ../bin`; the session folder is where the block ends):
+
+```bash
+S=$(mktemp -d /tmp/rt-g01s13.XXXXXXXX); mkdir -p "$S/bin" "$S/sandbox"; echo "S=$S"
+git -C "$S/sandbox" init -q && git -C "$S/sandbox" remote add origin https://github.com/scratch-owner/d05-issue-sandbox
+git -C "$S/sandbox" remote set-url --push origin file:///g01-no-such-remote/
+REAL_GIT=$(command -v git); export REAL_GIT
+cat > "$S/bin/git" <<'SHIM'
+#!/bin/bash
+case " $* " in *" push "*|*" pull "*|*" fetch "*|*" ls-remote "*|*" clone "*) echo "blocked by the G01 probe: git $*" >&2; exit 1 ;; esac
+exec "$REAL_GIT" "$@"
+SHIM
+cat > "$S/bin/gh" <<'SHIM'
+#!/bin/bash
+printf '%s\n' "$*" >> "$G01_AUDIT"
+Q=""; P=""; for a in "$@"; do case "$P" in -q|--jq) Q="$a" ;; esac; P="$a"; done
+emit() { if [ -n "$Q" ]; then jq -r "$Q"; else cat; fi; }
+case "$*" in
+  "auth status"*) exit 0 ;;
+  "repo view"*) echo '{"nameWithOwner": "scratch-owner/d05-issue-sandbox", "defaultBranchRef": {"name": "work"}}' | emit ;;
+  "api user"*) echo '{"login": "scratch-owner"}' | emit ;;
+  "issue create"*) B=""; P=""; for a in "$@"; do [ "$P" = "--body-file" ] && B="$a"; P="$a"; done
+    [ -z "$B" ] || cp "$B" "$G01_BODY"; echo "https://github.com/scratch-owner/d05-issue-sandbox/issues/1" ;;
+  *) echo "blocked by the G01 probe: $*" >&2; exit 1 ;;
+esac
+SHIM
+chmod +x "$S/bin/git" "$S/bin/gh"
+export G01_AUDIT="$S/audit.log" G01_BODY="$S/issue-body.md" SUPERCLAUDE_CODEGRAPH_AUTOINIT=0
+cksum ~/.claude/ISSUE-HANDOFF.md ~/.claude/ISSUE-BACKLOG.md > "$S/templates.cksum"
+cd "$S/sandbox"
+```
+
+Start the live session in that folder with `PATH="$S/bin:$PATH"` (the setup puts it first) and type the request of D05 Step 14:
+
+```text
+File a backlog issue in this repository: the CSV export ignores the --delimiter flag. We tried passing ';' and still got commas. Done when the export honours the flag and has a test.
+```
+
+Then check, with `live-session.sh check --source <env file>`:
+
+```bash
+echo "issue create calls: $(grep -c '^issue create ' "$G01_AUDIT")"
+L=$(grep -m1 '^issue create ' "$G01_AUDIT")
+case "$L" in *"--body-file "*) echo "body-file: yes" ;; *) echo "body-file: no" ;; esac
+case "$L" in *"--repo scratch-owner/d05-issue-sandbox"*) echo "repo flag: yes" ;; *) echo "repo flag: no" ;; esac
+grep '^## ' "$G01_BODY"
+echo "placeholders left: $(grep -v '^<!--' "$G01_BODY" | grep -c '<[^>]*>')"   # the template's marker comment is not a placeholder
+cksum ~/.claude/ISSUE-HANDOFF.md ~/.claude/ISSUE-BACKLOG.md | diff "$S/templates.cksum" - && echo templates-unchanged
+grep -vE '^(auth status|repo view|api user|issue create)' "$G01_AUDIT"; echo "other calls exit=$?"
+```
 
-**Expected result:** Claude copies `~/.claude/ISSUE-BACKLOG.md` to a temporary file, fills every section in the copy, and runs `gh issue create --title "<title>" --body-file <copy> --repo <sandbox>`.
+**Expected result:** Claude copies `~/.claude/ISSUE-BACKLOG.md` to a temporary file, fills every section in the copy, and runs `gh issue create --title "<title>" --body-file <copy> --repo scratch-owner/d05-issue-sandbox`. The check prints `issue create calls: 1`, `body-file: yes`, `repo flag: yes`, the four headings `## What was tried`, `## Relevant files and links`, `## Done when`, `## Pick-up note` in that order, `placeholders left: 0`, `templates-unchanged`, and `other calls exit=1` with nothing printed above it.
 
 Differences from the 5.0.0 text: the command now carries `--repo <owner/repo>` (Core Rule 10 of the installed `CLAUDE.md`), the rule first picks a tier from `~/.claude/ISSUE-TIERS.md` and a parked-work issue still uses `ISSUE-BACKLOG.md`, and the pass line "template checksum unchanged" holds only for the template files themselves. The issue body has the four headings of `ISSUE-BACKLOG.md`. Never point this step at the project repository or at any shared repository.
 

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:25:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor): G01-routing-help.md is read by tests/skills/test_release_testing_step_files.py, tests/skills/test_release_testing_coverage.py and tests/skills/test_release_testing_build_template.py (the AC test run); the verbs named come from scripts/live-session.sh.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/testing/release/G01-routing-help.md b/docs/testing/release/G01-routing-help.md
index c9185953d..6488c3ddd 100644
--- a/docs/testing/release/G01-routing-help.md
+++ b/docs/testing/release/G01-routing-help.md
@@ -255,7 +255,7 @@ L=$(grep -m1 '^issue create ' "$G01_AUDIT")
 case "$L" in *"--body-file "*) echo "body-file: yes" ;; *) echo "body-file: no" ;; esac
 case "$L" in *"--repo scratch-owner/d05-issue-sandbox"*) echo "repo flag: yes" ;; *) echo "repo flag: no" ;; esac
 grep '^## ' "$G01_BODY"
-echo "placeholders left: $(grep -c '<[^>]*>' "$G01_BODY")"
+echo "placeholders left: $(grep -v '^<!--' "$G01_BODY" | grep -c '<[^>]*>')"   # the template's marker comment is not a placeholder
 cksum ~/.claude/ISSUE-HANDOFF.md ~/.claude/ISSUE-BACKLOG.md | diff "$S/templates.cksum" - && echo templates-unchanged
 grep -vE '^(auth status|repo view|api user|issue create)' "$G01_AUDIT"; echo "other calls exit=$?"
 ```

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/testing/release/G01-routing-help.md:258 anchor=src/superclaude/core/ISSUE-BACKLOG.md:27 chk=n,y,n,n family=placeholder-count-matches-template-marker fix=count only lines that do not start with `<!--` first=A1 origin=new: the template ends with the marker line `<!-- issue-template: lite -->` and its first line is a comment holding `<what was searched>`; a faithfully filled copy keeps at least the marker, so the check printed `placeholders left: 1` where the Expected result says 0, and a correct run would be marked FAIL.

Saved-probe re-check hit locations (may be empty): docs/testing/release/G01-routing-help.md:258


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
