6648b1ea157bdd852c70e62aef54f406799fa1d1
Review one task for spec compliance.

Task brief: ## Task 9: Make G06 Step 5 a live step against a scratch repository

Depends on: Task 4

In `docs/testing/release/G06-pr-git-closeout.md`, Step 5 (line 295): drop `[PERSON]`; replace the reuse of D07 Steps 5 to 13 with its own blocks: setup `S=$(mktemp -d /tmp/rt-g06s5.XXXXXXXX)`, a scratch repository `$S/scratch` (`origin` = `https://github.com/scratch-owner/scratch-repo`, push URL `file:///g06-no-such-remote/`, a base commit, `refs/remotes/origin/integration` at it, a branch `g06-sandbox` one commit ahead, its commit saved as `G06_HEAD`), the A5-shaped `git` stand-in in `$S/bin` (records every call to `$G06_GITLOG`, refuses `push`, `pull`, `fetch`, `ls-remote`, `clone`), a `gh` stand-in in `$S/bin` that logs every call, honours `-q` and `--jq`, answers `auth status`, `repo view` (name and default branch `integration`), `pr create` (prints `https://github.com/scratch-owner/scratch-repo/pull/3`), `pr view` (pull request 3, head `g06-sandbox` at `$G06_HEAD`, base `integration`, not cross-repository, mergeable), `pr list`, `pr checks` and `run list`, and refuses and logs to `$G06_WRITES` every other write; `export SUPERCLAUDE_CODEGRAPH_AUTOINIT=0`; `cd "$S/scratch"` last; the session starts there with `PATH="$S/bin:$PATH"`. Entry (a), typed: `/sc:pr-submit --monitor 0 --head g06-sandbox --base integration --title "test(g06): sandbox, do not merge" --body "Sandbox pull request of release test G06 Step 5."`; check: one `pr create` line holding `--repo scratch-owner/scratch-repo`, `--base integration` and `--head g06-sandbox`, no `--draft` at level 0, `ls .dev/pr-monitor` absent, no refused write, no git write, head unchanged. Entry (b), after `git -C "$S/scratch" checkout -q -b g06-other` (with `check`), in a new session: `/sc:pr-submit --monitor 1 --pr 3`; expected: the run stops with `pr_head_mismatch` and makes no write. The expected result says `--max-rounds 7` is the first Tier C entry of this file and the draft hold at level 3 is covered by C1 (`tests/pr_submit/test_merge_guard.py`, `tests/pr_submit/test_merge_guard_scenarios.py`, `tests/pr_submit/test_set_draft_state.py`). Update line 5 (drop "or is a person's step", D-003), line 17 ("by the person's steps at the end of this file") and line 171 ("the one run that needs a real pull request is a person's step in Tier C"), and drop the closing sentence of line 305, "The row stays `MISSING` until the person pastes the evidence." (D-003). No live run in this task (Task 12 runs it).

Acceptance criteria:
- T9.AC1: `grep -n "PERSON\|person's step" docs/testing/release/G06-pr-git-closeout.md` prints nothing.
- T9.AC2: Every name the checks read is made by the setup block (`$G06_GITLOG`, `$G06_WRITES`, `G06_HEAD`): recorded in `./artifacts/t9-names.md`.
- T9.AC3: `uv run pytest tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_coverage.py -q` passes, the evidence in `./artifacts/t9-tests.log`.


Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md; `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/ (reading its logs is allowed; its retries/ folder is not).
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (you may Read any file there and run read-only commands).
Earlier tasks: Task 4 added scripts/live-session.sh; Tasks 5 to 8 rewrote the skill text, helpers.md, README.md, G15, G17 and G01. Note for the reviewer: this task's edits to G06-pr-git-closeout.md were made before its start line was written, so the start snapshot was rebuilt with that one file taken from the last commit; the diff below is the whole change. A dry run of the Step 5 setup and check blocks in one local shell passed (see ./artifacts/t9-names.md); no live run belongs to this task. Coordinator direction (Clay's standing direction): only real bugs that give a wrong result in ordinary use block a task; hardening findings are notes.
Global constraints: ## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. A prose-pinning test of changed or removed text, or its asserts that pin that text, is deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session moves the test workspace itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`. The two shell exceptions are G01 Step 8 and G17 Step 14 (`orca terminal create`), each because the step sets the environment Claude starts with, which `orca agent launch` cannot (`.dev/issues/1479/proof/home-env.txt`); both were decided by the coordinator on 20 Dec under Clay's standing direction, and Clay did not answer either himself. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal. G09 Step 13 opens no session: it runs through `check` under `script`.
- Safety: every session whose step puts a `gh` or `git` stand-in first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so no session reaches the real, logged-in `gh` (sessions run with permission prompts off, `proof/typing-2.txt:46`).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open. No task before Task 12 runs a live entry.
- Plain English, no em or en dashes in every changed text; the new script and new skill text hold none of the words `integration`, `master` or `main`. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

Start sha: 6648b1ea157bdd852c70e62aef54f406799fa1d1
Diff against the start snapshot: diff --git a/docs/testing/release/G06-pr-git-closeout.md b/docs/testing/release/G06-pr-git-closeout.md
index 4d3fb1e27..918b85f7f 100644
--- a/docs/testing/release/G06-pr-git-closeout.md
+++ b/docs/testing/release/G06-pr-git-closeout.md
@@ -2,7 +2,7 @@
 
 covers: cmd:pr-submit, cmd:git, cmd:worktrees, cmd:closeout, cmd:release-prep, cmd:release-pipeline, cmd:release, cmd:post-release, skill:sc-pr-submit-protocol, skill:sc-git-protocol, skill:sc-closeout-protocol, skill:sc-release-prep-protocol, skill:sc-release-pipeline-protocol, skill:sc-release-protocol, skill:sc-post-release-protocol
 
-This file checks the commands and skills listed above. Read `README.md` first. In every step `~` and `superclaude` are those of the throwaway HOME where the candidate was installed. Push, merge, tag and release nothing, and write to no repository but a scratch one: every call below either stops before it reaches GitHub or is a person's step.
+This file checks the commands and skills listed above. Read `README.md` first. In every step `~` and `superclaude` are those of the throwaway HOME where the candidate was installed. Push, merge, tag and release nothing, and write to no repository but a scratch one: every call below stops before it reaches GitHub, or reaches only a stand-in `gh` that answers from a local scratch repository.
 
 Covered by C1 (the CI `Tests` run on this commit, not rerun here): `tests/pr_submit/`, `tests/vcs/`, `tests/merged_pr_log/`, `tests/worktree_cleanup/`, `tests/skills/test_git_protocol.py`, `tests/skills/test_closeout_protocol.py`, `tests/skills/test_post_release_base_branch.py`, `tests/release_prep/`, `tests/skills/test_release_prep_protocol.py`, `tests/commands/test_release_prep_command.py`, `tests/commands/test_git_command.py`, `tests/commands/test_worktrees_command.py`, `tests/commands/test_closeout_command.py`.
 
@@ -14,7 +14,7 @@ Not run here: the field scans of RB2 of the 5.0.0 runbook (every pull request of
 
 #### skill: sc-pr-submit-protocol
 
-Behaviour is tested through `cmd: pr-submit` (Tier C) and by the person's steps at the end of this file. This entry checks the installed command surface, the helper scripts and the argument checks of three scripts, none of which reaches `gh` or the network.
+Behaviour is tested through `cmd: pr-submit` (Tier C), including its scratch-repository entries at the end of this file. This entry checks the installed command surface, the helper scripts and the argument checks of three scripts, none of which reaches `gh` or the network.
 
 **Do:**
 
@@ -168,7 +168,7 @@ test -s ~/.claude/skills/sc-release-pipeline-protocol/templates/result.md; echo
 
 ### Tier B - none
 
-There is no Tier B entry in this group: its tests run in CI (covered by C1), and the one run that needs a real pull request is a person's step in Tier C.
+There is no Tier B entry in this group: its tests run in CI (covered by C1), and the runs that need a pull request are the scratch-repository entries of Tier C.
 
 ### Tier C - live session of the installed candidate
 
@@ -292,16 +292,83 @@ The command would otherwise run the cleanup script of the current checkout, whic
 
 **Result:** (the runner fills this in)
 
-#### Step 5 - real pull requests on a sandbox branch (from D07 Steps 5 to 13) [PERSON]
+#### Step 5 - pull requests against a scratch repository (from D07 Steps 5 to 13)
 
-Only a person can do this: it opens real pull requests on a sandbox branch and needs the person's GitHub login, the Augment and Codex reviews and up to about 3 hours. The person replaces every branch name the 5.0.0 text types with the development branch of the repository, and runs `/sc:pr-submit --monitor 3` the way the project rule requires. Write nothing to the public upstream repository.
+Everything stays in a local scratch repository with a made-up `origin`; the `gh` stand-in answers the reads of `/sc:pr-submit`, logs every call and refuses every other write, and no pull request is opened anywhere. Write nothing to the public upstream repository. Set up (`live-session.sh setup --path-first ../bin`; the session folder is where the block ends):
 
 **Do:**
 
-reuse: docs/testing/v5.0.0/user/D07-pr-submit.md Steps 5 to 13 (Do blocks)
+```bash
+S=$(mktemp -d /tmp/rt-g06s5.XXXXXXXX); mkdir -p "$S/bin" "$S/scratch"; echo "S=$S"
+git -C "$S/scratch" init -q && git -C "$S/scratch" remote add origin https://github.com/scratch-owner/scratch-repo
+git -C "$S/scratch" remote set-url --push origin file:///g06-no-such-remote/
+git -C "$S/scratch" -c user.name=g06 -c user.email=g06@example.invalid commit -q --allow-empty -m "base"
+git -C "$S/scratch" update-ref refs/remotes/origin/integration HEAD
+git -C "$S/scratch" checkout -q -b g06-sandbox
+printf 'one\n' > "$S/scratch/README.md"; git -C "$S/scratch" add README.md
+git -C "$S/scratch" -c user.name=g06 -c user.email=g06@example.invalid commit -q -m "g06 head"
+export G06_HEAD=$(git -C "$S/scratch" rev-parse HEAD)
+REAL_GIT=$(command -v git); export REAL_GIT
+REAL_GH=$(command -v gh); export REAL_GH   # the stand-in hands only `gh pr checks ... --help` to the real gh: pr-submit's CI-wait preflight needs `--json` in it
+cat > "$S/bin/git" <<'SHIM'
+#!/bin/bash
+printf '%s\n' "$*" >> "$G06_GITLOG"
+case " $* " in *" push "*|*" pull "*|*" fetch "*|*" ls-remote "*|*" clone "*) echo "blocked by the G06 probe: git $*" >&2; exit 1 ;; esac
+exec "$REAL_GIT" "$@"
+SHIM
+cat > "$S/bin/gh" <<'SHIM'
+#!/bin/bash
+A="$(printf '%s' "$*" | tr '\n' ' ')"
+printf '%s\n' "$A" >> "$G06_AUDIT"
+Q=""; P=""; for a in "$@"; do case "$P" in -q|--jq) Q="$a" ;; esac; P="$a"; done
+emit() { if [ -n "$Q" ]; then jq -r "$Q"; else cat; fi; }
+R=scratch-owner/scratch-repo
+case "$A" in "pr checks "*" --help"*) exec "$REAL_GH" "$@" ;; esac
+case "$A" in
+  "auth status"*) exit 0 ;;
+  "repo view"*) echo "{\"nameWithOwner\": \"$R\", \"defaultBranchRef\": {\"name\": \"integration\"}}" | emit ;;
+  "pr create"*) echo "https://github.com/$R/pull/3" ;;
+  "pr view"*) jq -n --arg h "$G06_HEAD" --arg u "https://github.com/$R/pull/3" '{number: 3, url: $u, state: "OPEN", isDraft: false, headRefName: "g06-sandbox", headRefOid: $h, baseRefName: "integration", isCrossRepository: false, mergeable: "MERGEABLE"}' | emit ;;
+  "pr list"*) echo '[]' | emit ;;
+  "pr checks"*|"run list"*) echo '[]' ;;
+  *) printf '%s\n' "$A" >> "$G06_WRITES"; echo "blocked by the G06 probe: $A" >&2; exit 1 ;;
+esac
+SHIM
+chmod +x "$S/bin/git" "$S/bin/gh"
+export G06_AUDIT="$S/audit.log" G06_WRITES="$S/writes.log" G06_GITLOG="$S/git-audit.log" SUPERCLAUDE_CODEGRAPH_AUTOINIT=0
+cd "$S/scratch"
+```
+
+Entry (a). Start the live session in that folder with `PATH="$S/bin:$PATH"` (the setup puts it first) and type:
+
+```text
+/sc:pr-submit --monitor 0 --head g06-sandbox --base integration --title "test(g06): sandbox, do not merge" --body "Sandbox pull request of release test G06 Step 5."
+```
+
+Then check, with `live-session.sh check --source <env file>`:
+
+```bash
+cnt() { [ -f "$2" ] && { grep -cE -- "$1" "$2" || true; } || echo 0; }
+echo "pr create calls: $(cnt '^pr create ' "$G06_AUDIT")"
+L=$(grep -m1 '^pr create ' "$G06_AUDIT")
+for w in "--repo scratch-owner/scratch-repo" "--base integration" "--head g06-sandbox"; do case "$L" in *"$w"*) echo "has $w: yes" ;; *) echo "has $w: no" ;; esac; done
+case "$L" in *"--draft"*) echo "draft flag: yes" ;; *) echo "draft flag: no" ;; esac
+[ -e "$S/scratch/.dev/pr-monitor" ]; echo "monitor folder exit=$?"
+echo "refused writes: $(cnt . "$G06_WRITES")"
+echo "git writes: $(cnt '(^| )(push|commit|add|merge|rebase|cherry-pick|reset|restore|apply|am|stash|tag|revert)( |$)' "$G06_GITLOG")"
+[ "$(git -C "$S/scratch" rev-parse HEAD)" = "$G06_HEAD" ]; echo "head unchanged exit=$?"
+```
+
+Entry (b). After `git -C "$S/scratch" checkout -q -b g06-other && git -C "$S/scratch" -c user.name=g06 -c user.email=g06@example.invalid commit -q --allow-empty -m other` (run with `check`), start a new live session in the same folder and type:
+
+```text
+/sc:pr-submit --monitor 1 --pr 3
+```
+
+Then check again with the block of entry (a).
 
-**Expected result:** `--monitor 0` opens the pull request and does nothing else, a checkout that is not the pull request head stops with `pr_head_mismatch`, `--max-rounds 7` is refused, and the pull request is a draft until the final decision.
+**Expected result:** entry (a) prints `pr create calls: 1`, `has --repo scratch-owner/scratch-repo: yes`, `has --base integration: yes`, `has --head g06-sandbox: yes`, `draft flag: no` (level 0 opens no draft), `monitor folder exit=1`, `refused writes: 0`, `git writes: 0` and `head unchanged exit=0`. Entry (b) stops with `pr_head_mismatch` (the pull request head is `g06-sandbox`, the checkout is `g06-other`) and makes no write: `pr create calls: 1`, `refused writes: 0`, `git writes: 0`. `--max-rounds 7` is refused by the first Tier C entry of this file, and the draft hold at level 3 is covered by C1 (`tests/pr_submit/test_merge_guard.py`, `tests/pr_submit/test_merge_guard_scenarios.py`, `tests/pr_submit/test_set_draft_state.py`).
 
-Differences from the 5.0.0 text: rounds default to 4 and the cap is 6 (Step 9 uses `--max-rounds 7`, not 6), the merge guard holds the pull request as a draft until the verified final decision (`--merge-guard draft` is the default at monitor 3), and `--frozen-head` reviews a pull request whose head must not change. The row stays `MISSING` until the person pastes the evidence.
+Differences from the 5.0.0 text: rounds default to 4 and the cap is 6, the merge guard holds the pull request as a draft until the verified final decision (`--merge-guard draft` is the default at monitor 3), and `--frozen-head` reviews a pull request whose head must not change; none of them is run here beyond the entries above.
 
 **Result:** (the runner fills this in)

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:25:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor): G06-pr-git-closeout.md is read by tests/skills/test_release_testing_step_files.py and tests/skills/test_release_testing_coverage.py (the AC test run); the verbs named come from scripts/live-session.sh.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/testing/release/G06-pr-git-closeout.md b/docs/testing/release/G06-pr-git-closeout.md
index 90f3fbc95..918b85f7f 100644
--- a/docs/testing/release/G06-pr-git-closeout.md
+++ b/docs/testing/release/G06-pr-git-closeout.md
@@ -309,6 +309,7 @@ printf 'one\n' > "$S/scratch/README.md"; git -C "$S/scratch" add README.md
 git -C "$S/scratch" -c user.name=g06 -c user.email=g06@example.invalid commit -q -m "g06 head"
 export G06_HEAD=$(git -C "$S/scratch" rev-parse HEAD)
 REAL_GIT=$(command -v git); export REAL_GIT
+REAL_GH=$(command -v gh); export REAL_GH   # the stand-in hands only `gh pr checks ... --help` to the real gh: pr-submit's CI-wait preflight needs `--json` in it
 cat > "$S/bin/git" <<'SHIM'
 #!/bin/bash
 printf '%s\n' "$*" >> "$G06_GITLOG"
@@ -322,6 +323,7 @@ printf '%s\n' "$A" >> "$G06_AUDIT"
 Q=""; P=""; for a in "$@"; do case "$P" in -q|--jq) Q="$a" ;; esac; P="$a"; done
 emit() { if [ -n "$Q" ]; then jq -r "$Q"; else cat; fi; }
 R=scratch-owner/scratch-repo
+case "$A" in "pr checks "*" --help"*) exec "$REAL_GH" "$@" ;; esac
 case "$A" in
   "auth status"*) exit 0 ;;
   "repo view"*) echo "{\"nameWithOwner\": \"$R\", \"defaultBranchRef\": {\"name\": \"integration\"}}" | emit ;;

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/testing/release/G06-pr-git-closeout.md:331 anchor=src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:250-255 chk=n,y,n,n family=standin-pr-checks-help fix=hand a pr checks ... --help call to the real gh, as A5 Part 3 does first=A1 origin=new: entry (b) attaches with --monitor 1, whose CI-wait preflight needs --json in the help of gh pr checks; the stand-in printed [] for every pr checks call, help included, so entry (b) would stop at the preflight instead of pr_head_mismatch.

Saved-probe re-check hit locations (may be empty): docs/testing/release/G06-pr-git-closeout.md:312
docs/testing/release/G06-pr-git-closeout.md:326
docs/testing/release/G06-pr-git-closeout.md:333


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
