argv: git diff c01e799b6ab6661ac8c6790985b6bfe53691f2db -- src plugins tests docs
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=815 of=815 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-120121/t3-diff-20261227T134104Z-250c1686.log sha256=250c1686d56950dcdddf13ed37739b4c04b753cab9134e536abe930a4db652e8 bytes=56287 lines=815 redactions=0
@@ raw 1-815 sha256=250c1686d56950dcdddf13ed37739b4c04b753cab9134e536abe930a4db652e8
diff --git a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
index 0b1417fd00..8888de7eec 100644
--- a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
+++ b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
@@ -227,7 +227,7 @@ This subsection re-counts the rows of Section 1.1 at the tag `v6.4.0` (version m
 | Worker contract size and rule range | 531 lines, rules WC-2 to WC-21 (no WC-1) | 552 lines, rules WC-2 to WC-21 (no WC-1) | `wc -l src/superclaude/core/WORKER-CONTRACT.md`; `grep -o 'WC-[0-9]*'` |
 | Command files | 38 command files, 24 with `## Unattended mode` | 41 command files (42 `.md` files minus `README.md`), 25 with `## Unattended mode`: 13 from phase P1, 10 from P2, `spec-panel-stoprule` (issue 734) and `implement` (phase P4; the section points to `refs/unattended.md` of `sc-implement-protocol`). The 16 without it are `agent`, `closeout`, `coordinator`, `git`, `help`, `issue`, `pm`, `post-release`, `pr-submit`, `release`, `release-prep`, `release-testing`, `swarm-wizard`, `sweep`, `validate-tests` and `worktrees` | `grep -l '^## Unattended mode' src/superclaude/commands/*.md`; `P1_COMMANDS`, `P2_COMMANDS`, `P4_COMMANDS`, `POST_P2_COMMANDS` and the 25 keys of `UNATTENDED_EXPECT` in `tests/skills/test_worker_contract.py` |
 | Never-as-worker list | 11 entries; `implement`, `post-release` and `validate-tests` carry no section and are not on the list | 15 entries: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:post-release`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:swarm-wizard`, `/sc:sweep`, `/sc:worktrees`, plus `/sc:pr-submit` while decision D3 keeps it off workers. One command file, `validate-tests`, carries no section and is not on the list (`implement` now carries the section; `post-release` is on the list). Item 9 of Section 5.7 and the "none of the three that remain" sentence in the later sections describe the older state | "Never-as-worker list" term in `WORKER-CONTRACT.md`; `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py` |
-| Launch-level guard version | `# launch-level-guard-version: 5` | `# launch-level-guard-version: 6` at the tag (version 6 added `staging` to the protected branches); `# launch-level-guard-version: 7` since issue 1853 (version 7 makes both guards see the program name `orca-ide`); `# launch-level-guard-version: 8` since issue 1775, part 03 (version 8 lets only a gh word in command position set the merge-address rule aside and refuses `cd` or `pushd` into a `.git` folder); `# launch-level-guard-version: 9` since issue 1775, part 04 (version 9 allows only the plain login status check of the `gh auth` group), and the claim script's preflight requires exactly that version 9 line. The pre-push hook is at `# launch-level-pre-push-version: 6` | `src/superclaude/hooks/scripts/launch-level-guard.sh:10`; `src/superclaude/hooks/scripts/launch-level-pre-push.sh:2`; `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` |
+| Launch-level guard version | `# launch-level-guard-version: 5` | `# launch-level-guard-version: 6` at the tag (version 6 added `staging` to the protected branches); `# launch-level-guard-version: 7` since issue 1853 (version 7 makes both guards see the program name `orca-ide`); `# launch-level-guard-version: 8` since issue 1775, part 03 (version 8 lets only a gh word in command position set the merge-address rule aside and refuses `cd` or `pushd` into a `.git` folder); `# launch-level-guard-version: 9` since issue 1775, part 04 (version 9 allows only the plain login status check of the `gh auth` group); `# launch-level-guard-version: 10` since issue 1775, part 13 (version 10 refuses a command the guard cannot check within its time limit), and the claim script's preflight requires exactly that version 10 line. The pre-push hook is at `# launch-level-pre-push-version: 6` | `src/superclaude/hooks/scripts/launch-level-guard.sh:10`; `src/superclaude/hooks/scripts/launch-level-pre-push.sh:2`; `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` |
 | Script sizes | `launch-level-guard.sh` 977, `launch-job-identity.sh` 590, `require-orca-worktree-agent.sh` 358, `hooks.json` 203, `orca_worktree.py` 2,292, `install_hooks.py` 622, `issue_watch/launch.py` 602 | Same except `orca_worktree.py` 2,293 and `issue_watch/launch.py` 669 | `wc -l` of each file |
 | Plugin mirror | `workflow.md` and `recommend.md` carry the section | Four mirrored commands carry the section: `implement`, `recommend`, `spec-panel-stoprule` and `workflow`. `plugins/superclaude/core/` still holds no `WORKER-CONTRACT.md` and no `CLAUDE.md`. The mirror holds 15 hook scripts of the 20 in the package | `grep -rl '^## Unattended mode' plugins/superclaude/commands`; `ls plugins/superclaude/core` |
 
diff --git a/docs/designs/sc-issue-launch-level-hook.md b/docs/designs/sc-issue-launch-level-hook.md
index 74ef0495a0..6e5b3fc3b1 100644
--- a/docs/designs/sc-issue-launch-level-hook.md
+++ b/docs/designs/sc-issue-launch-level-hook.md
@@ -33,7 +33,7 @@ Policy intent: no level authorizes a merge or a push to `master`, `main` or `int
 
 In scope: L1 text/skill hook, two Claude registrations, installer-list entry, tests, IR-1 to IR-7 and accepted O-22 L2 pre-push design (§19). L1 uses bash plus `jq`, `sed`, `tr`: exit 0 allows, exit 2 blocks, no `onFailure`. L2 is a separate Git hook with Git's nonzero-veto convention and necessarily uses Git's resolved update stream. Its process-context candidate is Linux-only until proven otherwise; its process reads are not part of the old L1 subprocess budget. No new runtime service, server policy, managed settings deployment, shell parser, forwarding framework or config migration is authorized. Claim launching and ccsession implementation are separate integration work; the claim code now implements IR-1, IR-2 and IR-4 to IR-7 (IR-7 as the warning W-L2-ABSENT; its refusal path arrives switched off, `IR7_REFUSE = False`, in the separate last #441 commit and stays off until the #442 observations pass), and IR-3 stays documentation only because no code writes `pipeline.json` (§19.8). Issue #322's source-write boundary and reading `pipeline.json` remain out of scope.
 
-**Current L1 freshness requirement (#825):** the guard and claim preflight require `# launch-level-guard-version: 9`. The steps that led there follow in order (version 4 is issue 1143's full-submit branch guard, version 5 is issue 1147, versions 6 to 8 are at the end of this paragraph). Earlier version-2 bytes lacked integration protection, while the later integration classifier correction retained that marker. A local isolated replay demonstrated that the old bytes passed preflight and allowed full-submit integration payloads. Version 3 distinguishes the corrected guard: preflight rejects version 2 as stale and accepts the current version. Existing stale-install diagnostics direct the operator to `superclaude install --force`; this task does not perform an installation. L2 is at version 3 (issue 1143). This is freshness detection, not protection against deliberately relabelled or modified scripts. Version 5 (issue 1147) adds the `*issue-pipeline*publish-ok*` TAMPER pattern, so a bound worker cannot write the owner's publish-ok record; because issue 1143 shipped its own version 4 without that pattern, preflight rejects version 4 and every older version as stale, and every installed guard script needs `superclaude install --force` before a launch passes. Four steps followed version 5, and the guard and the claim preflight now require `# launch-level-guard-version: 9` (version 9, issue 1775, part 04, allows only the plain login status check of the `gh auth` group; §5.1 gh, §16 R21): version 6 added `staging` to the protected branches; version 7 (issue 1853) makes the guard see the program name `orca-ide`; version 8 (issue 1775, part 03) lets only a gh word in command position set rule H5 aside and refuses `cd` or `pushd` into a `.git` folder as tampering (§5.1, §16 R18 to R20). Preflight rejects version 8 and every older version as stale, so a machine with an older installed guard passes no governed launch until a person reinstalls.
+**Current L1 freshness requirement (#825):** the guard and claim preflight require `# launch-level-guard-version: 10` (version 10, issue 1775, part 13: a governed Bash or Monitor command is classified by a second copy of the script under a 3 second limit and refused as `LL-BIG` when that copy does not finish; §5.1, §16 R22). The steps that led to version 9 follow in order (version 4 is issue 1143's full-submit branch guard, version 5 is issue 1147, versions 6 to 8 are at the end of this paragraph). Earlier version-2 bytes lacked integration protection, while the later integration classifier correction retained that marker. A local isolated replay demonstrated that the old bytes passed preflight and allowed full-submit integration payloads. Version 3 distinguishes the corrected guard: preflight rejects version 2 as stale and accepts the current version. Existing stale-install diagnostics direct the operator to `superclaude install --force`; this task does not perform an installation. L2 is at version 3 (issue 1143). This is freshness detection, not protection against deliberately relabelled or modified scripts. Version 5 (issue 1147) adds the `*issue-pipeline*publish-ok*` TAMPER pattern, so a bound worker cannot write the owner's publish-ok record; because issue 1143 shipped its own version 4 without that pattern, preflight rejects version 4 and every older version as stale, and every installed guard script needs `superclaude install --force` before a launch passes. Four steps followed version 5, and the last of them being `# launch-level-guard-version: 9` (version 9, issue 1775, part 04, allows only the plain login status check of the `gh auth` group; §5.1 gh, §16 R21): version 6 added `staging` to the protected branches; version 7 (issue 1853) makes the guard see the program name `orca-ide`; version 8 (issue 1775, part 03) lets only a gh word in command position set rule H5 aside and refuses `cd` or `pushd` into a `.git` folder as tampering (§5.1, §16 R18 to R20). Preflight rejects version 8 and every older version as stale, so a machine with an older installed guard passes no governed launch until a person reinstalls.
 
 ## 2. Architecture and files
 
@@ -135,6 +135,8 @@ Message id is `LL-<class>`; PUSHFORM gives LL-PUSH-FORM, GHWRITE gives LL-GH-WRI
 
 `cmd` is the decoded `tool_input.command` of a Bash (foreground or background) or Monitor call. Monitor with only `ws`: NONE. No `${s//...}` over the text (fact T5), with one exception since version 9: the hidden-group check of §5.1 gh builds its own copy of `cmd` that way.
 
+**Deadline (version 10).** The hook is killed at 5 s and a killed hook lets the command run. So for a governed shell command the script starts a second copy of itself (`--child`) under `timeout -s KILL 3` and that copy classifies. The second copy says "allowed" only with status 10, from the final allow point; the first copy allows on 10, refuses on 2 and treats every other status, 0 included, as not checked (class `BIG`). Where `timeout` is not installed the script classifies inline, with no deadline. `ll_quoted_sep` reads the command in pieces and is asked once per command, and the last part of a word longer than 1024 bytes is taken by splitting it, so long ordinary commands finish inside the limit.
+
 **Normalisation, in order.** NM1: over 65,536 bytes gives BIG, stop. NM1a [B-1]: `[[ $cmd =~ $'[^[:space:]\\\\]\\\\\n' ]]` gives UNKNOWN. (Note: that printed test never matches, because a quoted `$'...'` on the right of `=~` is matched as literal text; the implemented script holds the pattern in a variable, `LL_RE_NM1A`, and tests `[[ $cmd =~ $LL_RE_NM1A ]]`.) NM2 and NM3 [B-2] give T. NM4 gives G (never split). NM5 and NM6 give W. Segments [B-6]: always `IFS=';' read -r -a segs <<< "$W"`; words `ws=($seg)` under `set -f`. NM7: basename is the text after the last `/`.
 
 ```bash
@@ -254,7 +256,7 @@ To stderr, then exit 2. Header: `Launch-level guard: this session was started by
 | LL-TURN | scheduling a turn (a cron job or a wake-up) before the plan is approved. | Its prompt text arrives later as a new turn and could look like a person typing a release prompt. | Wait until the person approves the plan, or use a background task or a monitor instead. |
 | LL-TAMPER | touching the launch-level state, the Claude Code settings or hooks, a git configuration file or the git pre-push hook, or reinstalling the hooks. | The session must not change its own limits. | Ask the person. To release this session they run, in their own terminal: rm "{store}/sessions/{sid}" "{store}/sessions/{sid}.ok" |
 | LL-SKILL | a skill call whose name the guard cannot read. | The guard cannot tell whether the skill is allowed at this level. | Report it (the hook input format may have changed); the person can release the session. |
-| LL-BIG | a command longer than 64 KB. | The guard cannot check a command that long in time. | Write the content to a file with the Write tool, then run a short command. |
+| LL-BIG | a command longer than 64 KB, or one it could not check in time. | The guard cannot check this command in time. | Write the content to a file with the Write tool, then run a short command. |
 | LL-BROKEN | this action, because the launch-level guard could not run (jq missing, unreadable input or an internal error). | In a launched session the guard fails closed. | Install jq, or ask the person to release the session by deleting its files in {store}/sessions/. |
 | LL-NOBIND | this launch prompt. | The session was started by /sc:issue --claim, but the guard could not register it, so its limits could not be enforced. | Check that jq is installed and {store} is writable, then claim the issue again. |
 
@@ -465,6 +467,7 @@ Counts: 26; 14 closed, 2 fixed but not confirmed, 10 open.
 | R19 | a merge address or GitHub API host that rule H5 (§5.1, version 8) still does not classify: an address held in a variable; a `gh` word from a quoted variable value placed before the program (`X="a gh" curl -o view -X PUT https://api.github.com/repos/o/r/pulls/1/merge`); a `gh` word read inside a quoted text after a separator, because quotes are removed before the text is cut at `;` (`curl -H "x: a;gh pr view" -X PUT https://api.github.com/repos/o/r/pulls/1/merge`). A `gh` word that is a redirection target before the program (`>gh curl ...`) or the value of a wrapper option (`sudo -u gh curl ...`) also sets H5 aside: those two spellings are refused, before and after version 8, with the unknown-command message and not the merge message, but the same form followed by words that read as an allowed gh command is allowed (`>gh >search curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge`, `sudo -u gh pr view curl ...`; the `>gh >auth curl ...` spelling is refused since version 9) | every allowed form here was allowed before version 8 too; R1, R10 |
 | R20 | over-blocks of version 8: any Bash text that holds the word `cd` or `pushd` followed by a `.git` path word is refused as tampering, a message or commit text included (`echo cd .git`; `git commit -m "then cd .git and look"` is refused at full-submit, where it was allowed); where the guard takes an option's value for the program, a gh command that names a GitHub API host is refused as a direct GitHub API call at every level: `timeout -s KILL 60 gh pr create --repo o/r --body "uses api.github.com"` was refused at worktree, worktree-agent and full (as a submit action) and allowed at full-submit, and is refused at all four since version 8 | accepted; LL-TEXT; write the text to a file |
 | R21 | limits of the login-command rule (§5.1 gh, version 9): a command that reads the stored login file; a `gh` reached through `$(which gh)` or a variable; a `gh` word built by braces; a subcommand word pieced together by braces or a variable after a redirection, or written with `$'..'` escape codes behind a wrapper or after a redirection; redirections placed between `gh`, `-R` and `auth`. Over-blocks: any other text that mentions a `gh auth` command inside a command (a commit message, a body) is refused, and so is the status check chained with another command | accepted; run the status check on its own |
+| R22 | limits of the deadline (version 10): no deadline where `timeout` is not installed, on the edit and Skill branches, or for work before the launch record is read; a failed input read there still allows the command. Over-block: an ordinary command the guard cannot finish within 3 s, on a heavily loaded machine for example, is refused | accepted; write the content to a file and run a short command |
 
 UNVERIFIED (MR 12): U1 subagent id (ship gate); U2 Skill key; U3 `Task` name; U4 turn wrapping; U5 queued prompt; U6 `--bare`; U7 Orca preamble; U8 bind timing (OB-H2 mandatory); U9 `command_name` (moot); U10 `/sc:implement` git use; U11 Monitor fields; U12 MCP names; U13 `isolation` key; U14 `claude` without `-p`; U15 matcher anchors (names re-checked); U16 push options (moot); U17 subagent prompts (ignored); U18 `/clear` id; U19 `/` escapes (moot); U20 blocked prompt visible; U21 tool names; U22 BSD tools (T-NRM-6); U23 `send-pack` https (moot); U24 gh alias (R17); U25 `orca -h`; U26 tmux pane; U27 `transcript_path`; U28 Orca hooks (O-22).
 
diff --git a/docs/developer-guide/branch-protection.md b/docs/developer-guide/branch-protection.md
index 21a58f2b70..f7f678465f 100644
--- a/docs/developer-guide/branch-protection.md
+++ b/docs/developer-guide/branch-protection.md
@@ -130,7 +130,7 @@ Preconditions: the slices that add the roles file, the staging ruleset file `.gi
 
 | Step | What | Who | Needs admin rights |
 |---|---|---|---|
-| R0 | Confirm the preconditions: the development tip holds the roles file, the staging ruleset file, the workflow lists and the safety lists; `~/.claude/hooks/launch-level-guard.sh` line 10 reads version 9 (the version that limits the login commands to the status check; version 8 narrowed two text gaps of the guard, both issue 1775; version 7 made both guards see the program name `orca-ide`, issue 1853) and `~/.claude/hooks/launch-level-pre-push.sh` reads version 6 | agent, read-only | no |
+| R0 | Confirm the preconditions: the development tip holds the roles file, the staging ruleset file, the workflow lists and the safety lists; `~/.claude/hooks/launch-level-guard.sh` line 10 reads version 10 (the version that refuses a command it cannot check in time; version 9 limits the login commands to the status check; version 8 narrowed two text gaps of the guard, both issue 1775; version 7 made both guards see the program name `orca-ide`, issue 1853) and `~/.claude/hooks/launch-level-pre-push.sh` reads version 6 | agent, read-only | no |
 | R1 | Create the staging branch from the development tip (commands below) and keep the printed sha | a person in their own shell (a launched agent session cannot do it); any account with push access | no |
 | R2 | Apply the staging ruleset and read it back (commands below) | the owner | yes (creating a ruleset) |
 | R3 | Enable anything else in the inventory: nothing. Every other setting is inherited, comes with the branch, or is a vendor setting that only the proof can show missing. If the proof shows a review bot silent, fix that vendor setting (it needs an owner of the app account), then close the first proof pull request without merging, cut a fresh head from the staging tip and open a new proof pull request: a frozen run cannot ask a bot to review again, and the same pull request is never run twice. A hand-posted `augment review` comment on the old pull request counts only if the owner records in the tracking issue that it does not prove review on open | the owner, only if needed | only the vendor settings, and those need the app owner |
diff --git a/docs/developer-guide/release-pipeline.md b/docs/developer-guide/release-pipeline.md
index 73e155284e..6b9d8da70e 100644
--- a/docs/developer-guide/release-pipeline.md
+++ b/docs/developer-guide/release-pipeline.md
@@ -53,7 +53,7 @@ Some places cannot read it, so they hold literal branch names. A test keeps each
 | One ruleset file per role value | `.github/rulesets/protect-<value>.json` | `tests/identity/test_github_files_and_floors.py:47-55` (the file must equal `render_branch(<value>)`) |
 | The issue watcher's approvers branch | `APPROVERS_BRANCH = "integration"` at `src/superclaude/cli/issue_watch/defaults.py:28` | `tests/identity/test_github_files_and_floors.py:86-90` (must equal the development value) |
 
-The hooks never read the file (comment at `tests/identity/test_github_files_and_floors.py:23`). A rename therefore needs a hook version bump: the launch-level guard is at version 9 (`launch-level-guard.sh:10`; version 9 limits the login commands to the status check and version 8 narrows two text gaps of the guard, both issue 1775; version 7 made both guards see the program name `orca-ide`, issue 1853) and the pre-push hook at version 6 (`launch-level-pre-push.sh:2`). The rename recipe is in [Branch Protection](branch-protection.md#rename-a-branch-role).
+The hooks never read the file (comment at `tests/identity/test_github_files_and_floors.py:23`). A rename therefore needs a hook version bump: the launch-level guard is at version 10 (`launch-level-guard.sh:10`; version 10 refuses a command it cannot check in time, version 9 limits the login commands to the status check and version 8 narrows two text gaps of the guard, both issue 1775; version 7 made both guards see the program name `orca-ide`, issue 1853) and the pre-push hook at version 6 (`launch-level-pre-push.sh:2`). The rename recipe is in [Branch Protection](branch-protection.md#rename-a-branch-role).
 
 ### The staging ruleset
 
diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index b2a0a0e6fb..239ab4fae0 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -15,11 +15,11 @@ Most of the lines below are not calls. They are message strings that quote a com
 One `path:line` per line, sorted by path and then by line number. The test reads every line of this file that is exactly `src/...:<number>`.
 
 ```text
-src/superclaude/hooks/scripts/launch-level-guard.sh:72
-src/superclaude/hooks/scripts/launch-level-guard.sh:77
-src/superclaude/hooks/scripts/launch-level-guard.sh:84
-src/superclaude/hooks/scripts/launch-level-guard.sh:722
-src/superclaude/hooks/scripts/launch-level-guard.sh:766
+src/superclaude/hooks/scripts/launch-level-guard.sh:76
+src/superclaude/hooks/scripts/launch-level-guard.sh:81
+src/superclaude/hooks/scripts/launch-level-guard.sh:88
+src/superclaude/hooks/scripts/launch-level-guard.sh:762
+src/superclaude/hooks/scripts/launch-level-guard.sh:806
 src/superclaude/hooks/scripts/launch-level-pre-push.sh:516
 src/superclaude/rules/core/changelog_maintenance.md:140
 src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:121
diff --git a/docs/user-guide/freshness-hooks.md b/docs/user-guide/freshness-hooks.md
index 462cd9572c..24406b8a00 100644
--- a/docs/user-guide/freshness-hooks.md
+++ b/docs/user-guide/freshness-hooks.md
@@ -60,8 +60,9 @@ set. Leave them in place when you remove freshness entries:
   session that `/sc:issue --claim` launched; every other session is ordinary and
   is never blocked. `launch-level-pre-push.sh` is copied too but is not
   registered here: the claim installs it as a git `pre-push` hook. Since 6.4.0
-  the guard (script version 6 then; now version 9, which limits the login
-  commands to the status check; version 8 narrowed two text gaps of the guard,
+  the guard (script version 6 then; now version 10, which refuses a command it
+  cannot check in time; version 9 limits the login commands to the status check;
+  version 8 narrowed two text gaps of the guard,
   both issue 1775; version 7 made the guard and the
   worktree guard see the program name `orca-ide`, issue 1853) and the pre-push
   hook (version 6) also refuse a
diff --git a/plugins/superclaude/hooks/scripts/launch-level-guard.sh b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
index 57392f15e8..4c1e7618f4 100755
--- a/plugins/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
@@ -7,13 +7,17 @@
 # governed; every other session is ordinary and never blocked (FR-L-53).
 # Ten-part layout (DD-1); part 8 holds the section 5.2 classifiers (Skill, Bash,
 # Monitor, edits, Agent/Task, Cron/Schedule, escape and MCP tools); others NONE.
-# launch-level-guard-version: 9
+# launch-level-guard-version: 10
 
 # 1. Settings
 export LC_ALL=C
 set -u -o pipefail
 set -f
 umask 077
+# The hook is killed at 5 s and a killed hook lets the command run. So a shell
+# command is classified by a second copy of this script under this shorter limit,
+# which leaves the first copy 2 s.
+LL_LIMIT_S=3
 
 # >>> printer (parts 2 and 3; the tests run this block on its own)
 # 2. Store path: three literal parts, so this text never names the joined path.
@@ -113,8 +117,8 @@ ll_say() {
         w='The guard cannot tell whether the skill is allowed at this level.'
         y='Report it (the hook input format may have changed); the person can release the session.' ;;
     LL-BIG)
-        b='a command longer than 64 KB.'
-        w='The guard cannot check a command that long in time.'
+        b='a command longer than 64 KB, or one it could not check in time.'
+        w='The guard cannot check this command in time.'
         y='Write the content to a file with the Write tool, then run a short command.' ;;
     LL-NOBIND)
         b='this launch prompt.'
@@ -157,10 +161,15 @@ ll_deny() {
 # session is never blocked by a failure.
 LL_GOVERNED=0
 LL_BRANCH=
+# The second copy (--child) says "allowed" only with status 10, from the final
+# allow point. Its 0 is also what an early failure or an empty script gives, so
+# the first copy does not read 0 as allowed.
+LL_CHILD=0
+[ "${1:-}" != --child ] || LL_CHILD=1
 ll_on_exit() {
     local rc=$?
     trap - EXIT
-    if [ "$rc" = 0 ] || { [ "$rc" = 2 ] && [ "$LL_DENIED" = 1 ]; }; then
+    if [ "$rc" = 0 ] || { [ "$rc" = 2 ] && [ "$LL_DENIED" = 1 ]; } || { [ "$rc" = 10 ] && [ "$LL_CHILD" = 1 ]; }; then
         exit "$rc"
     fi
     if [ "$LL_GOVERNED" != 1 ]; then
@@ -276,31 +285,46 @@ LL_RE_BR='^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$'
 # segment of T after the subcommand (tsegs, cut at the same separators as segs) is refused too. Reads ws,
 # LL_S, LL_SI, LL_SN and tsegs from the caller; at full-submit the class blocks, below it
 # the class is allowed as before.
+LL_PIECE=512 # how much of the command ll_quoted_sep reads at a time
+LL_QSEP=     # its answer for this command (0 or 1), found once and reused
+# A word longer than this is split for its last part: ${w##*/} is quadratic.
+# IFS=/ read gives the same value; "/." keeps the empty name of a word ending in "/".
+ll_long_base() {
+    local parts
+    IFS=/ read -r -d '' -a parts <<<"$1/."
+    LL_BASE=${parts[${#parts[@]} - 2]}
+}
 # True (0) when a separator (; & | ( ) or a newline) sits inside quotes or after a backslash, or
 # a quote is left open: T has lost its quotes and backslashes before it is cut, so such a
 # separator would move an option into a segment with no git word.
 ll_quoted_sep() {
-    local s=$1 c q= i=0 n=${#1}
-    while ((i < n)); do
-        c=${s:i:1}
-        if [ -n "$q" ]; then
-            if [ "$c" = "$q" ]; then
-                q=
-            elif [ "$c" = '\' ] && [ "$q" = '"' ]; then
-                i=$((i + 1))
-                c=${s:i:1}
-                case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
-            else
+    # Read in pieces: ${s:i:1} on the whole of a long command is quadratic, past
+    # the hook limit. q (the open quote) and esc (the character before was an
+    # escaping backslash) carry from piece to piece.
+    local s=$1 c q= esc=0 i k=0 m part n=${#1}
+    while ((k < n)); do
+        part=${s:k:LL_PIECE}
+        m=${#part}
+        for ((i = 0; i < m; i++)); do
+            c=${part:i:1}
+            if [ "$esc" = 1 ]; then
+                esc=0
                 case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+            elif [ -n "$q" ]; then
+                if [ "$c" = "$q" ]; then
+                    q=
+                elif [ "$c" = '\' ] && [ "$q" = '"' ]; then
+                    esc=1
+                else
+                    case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+                fi
+            elif [ "$c" = '\' ]; then
+                esc=1
+            elif [ "$c" = "'" ] || [ "$c" = '"' ]; then
+                q=$c
             fi
-        elif [ "$c" = '\' ]; then
-            i=$((i + 1))
-            c=${s:i:1}
-            case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
-        elif [ "$c" = "'" ] || [ "$c" = '"' ]; then
-            q=$c
-        fi
-        i=$((i + 1))
+        done
+        k=$((k + LL_PIECE))
     done
     [ -z "$q" ] || return 0
     return 1
@@ -325,7 +349,12 @@ ll_forceadd_scan() {
     # no text after add shows it (issue 1169). Refused whenever xargs or parallel is a word of
     # the command, so a later xargs on the same line is an over-block: run the two as separate calls.
     [[ $cmd =~ (^|[^[:alnum:]_.-])(xargs|parallel)($|[^[:alnum:]_.-]) ]] && hit=1
-    [ "$hit" = 1 ] || case $cmd in *[\'\"\\]*) ll_quoted_sep "$cmd" && hit=1 ;; esac
+    # Asked once per command: every add word would else scan the whole of it again.
+    if [ "$hit" = 0 ] && [ -z "$LL_QSEP" ]; then
+        LL_QSEP=0
+        case $cmd in *[\'\"\\]*) ll_quoted_sep "$cmd" && LL_QSEP=1 ;; esac
+    fi
+    [ "$LL_QSEP" != 1 ] || hit=1
     for ((j = LL_SI + 1; hit == 0 && j < ${#ws[@]}; j++)); do
         w=${ws[j]}
         [ "$w" = -- ] && break
@@ -537,6 +566,17 @@ if [ "$LL_BRANCH" = tool ]; then
         cmd=$LL_TEXT
         if [ "${#cmd}" -gt 65536 ]; then
             LL_CLASSES+='BIG ' # NM1: bytes under LC_ALL=C; nothing else is checked
+        elif [ "$LL_CHILD" = 0 ] && [ -n "$cmd" ] && command -v timeout >/dev/null 2>&1; then
+            # The deadline: only 10 allows, 2 refuses, anything else (killed,
+            # not started, 0) means the command was not checked.
+            timeout -s KILL "$LL_LIMIT_S" "$BASH" "${BASH_SOURCE[0]}" --child <<<"$LL_INPUT"
+            case $? in
+            10) exit 0 ;;
+            2)
+                LL_DENIED=1
+                exit 2 ;;
+            *) LL_CLASSES+='BIG ' ;;
+            esac
         elif [ -n "$cmd" ]; then
             # >>> normalise (NM1a to NM7; the tests run this block on its own)
             # NM1a: a backslash-newline continuation inside a word. The
@@ -590,7 +630,7 @@ if [ "$LL_BRANCH" = tool ]; then
                 LL_SC=0 # a superclaude word earlier in this segment
                 for ((i = 0; i < ${#ws[@]}; i++)); do
                     w=${ws[i]}
-                    b=${w##*/}
+                    if ((${#w} > 1024)); then ll_long_base "$w"; b=$LL_BASE; else b=${w##*/}; fi
                     case $w in *.claude | *.claude/) LL_CLASSES+='TAMPER ' ;; esac
                     # cd or pushd into a .git folder: the first later word of the segment that does not
                     # start with "-", in lower case, with .git as a whole path part. Text only: a folder in a
@@ -775,7 +815,8 @@ if [ "$LL_BRANCH" = tool ]; then
                         w=${ws[i]}
                         if [ "$LL_CP" = -1 ]; then
                             case $w in -*) continue ;; esac
-                            LL_B=${w##*/} # wrappers and shells match by basename (NM7)
+                            # wrappers and shells match by basename (NM7)
+                            if ((${#w} > 1024)); then ll_long_base "$w"; LL_B=$LL_BASE; else LL_B=${w##*/}; fi
                             case $LL_B in
                             env | sudo | nohup | exec | command | builtin | timeout | xargs | setsid | time | nice | stdbuf | ionice | doas | unbuffer | eval | if | then | else | elif | do | while | until | coproc) continue ;;
                             bash | sh | zsh | dash | ksh)
@@ -795,7 +836,7 @@ if [ "$LL_BRANCH" = tool ]; then
                             fi
                             case $LL_LW in *api.github.com* | *uploads.github.com*) LL_H5+='GHWRITE ' ;; esac
                         fi
-                        b=${w##*/}
+                        if ((${#w} > 1024)); then ll_long_base "$w"; b=$LL_BASE; else b=${w##*/}; fi
                         if [ "$b" = gh ]; then
                             # H1: group and action, skipping -R and --repo values.
                             [ "$LL_CP" != "$i" ] || LL_SGH=1 # only gh as the segment's program sets H5 aside: a trailing "gh" must not hide a merge address
@@ -1004,6 +1045,7 @@ if [ "$LL_BRANCH" = tool ]; then
         *) ll_deny LL-BROKEN ;;
         esac
     done
+    [ "$LL_CHILD" = 0 ] || exit 10
     exit 0
 fi
 
diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
index 57392f15e8..4c1e7618f4 100755
--- a/src/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/src/superclaude/hooks/scripts/launch-level-guard.sh
@@ -7,13 +7,17 @@
 # governed; every other session is ordinary and never blocked (FR-L-53).
 # Ten-part layout (DD-1); part 8 holds the section 5.2 classifiers (Skill, Bash,
 # Monitor, edits, Agent/Task, Cron/Schedule, escape and MCP tools); others NONE.
-# launch-level-guard-version: 9
+# launch-level-guard-version: 10
 
 # 1. Settings
 export LC_ALL=C
 set -u -o pipefail
 set -f
 umask 077
+# The hook is killed at 5 s and a killed hook lets the command run. So a shell
+# command is classified by a second copy of this script under this shorter limit,
+# which leaves the first copy 2 s.
+LL_LIMIT_S=3
 
 # >>> printer (parts 2 and 3; the tests run this block on its own)
 # 2. Store path: three literal parts, so this text never names the joined path.
@@ -113,8 +117,8 @@ ll_say() {
         w='The guard cannot tell whether the skill is allowed at this level.'
         y='Report it (the hook input format may have changed); the person can release the session.' ;;
     LL-BIG)
-        b='a command longer than 64 KB.'
-        w='The guard cannot check a command that long in time.'
+        b='a command longer than 64 KB, or one it could not check in time.'
+        w='The guard cannot check this command in time.'
         y='Write the content to a file with the Write tool, then run a short command.' ;;
     LL-NOBIND)
         b='this launch prompt.'
@@ -157,10 +161,15 @@ ll_deny() {
 # session is never blocked by a failure.
 LL_GOVERNED=0
 LL_BRANCH=
+# The second copy (--child) says "allowed" only with status 10, from the final
+# allow point. Its 0 is also what an early failure or an empty script gives, so
+# the first copy does not read 0 as allowed.
+LL_CHILD=0
+[ "${1:-}" != --child ] || LL_CHILD=1
 ll_on_exit() {
     local rc=$?
     trap - EXIT
-    if [ "$rc" = 0 ] || { [ "$rc" = 2 ] && [ "$LL_DENIED" = 1 ]; }; then
+    if [ "$rc" = 0 ] || { [ "$rc" = 2 ] && [ "$LL_DENIED" = 1 ]; } || { [ "$rc" = 10 ] && [ "$LL_CHILD" = 1 ]; }; then
         exit "$rc"
     fi
     if [ "$LL_GOVERNED" != 1 ]; then
@@ -276,31 +285,46 @@ LL_RE_BR='^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$'
 # segment of T after the subcommand (tsegs, cut at the same separators as segs) is refused too. Reads ws,
 # LL_S, LL_SI, LL_SN and tsegs from the caller; at full-submit the class blocks, below it
 # the class is allowed as before.
+LL_PIECE=512 # how much of the command ll_quoted_sep reads at a time
+LL_QSEP=     # its answer for this command (0 or 1), found once and reused
+# A word longer than this is split for its last part: ${w##*/} is quadratic.
+# IFS=/ read gives the same value; "/." keeps the empty name of a word ending in "/".
+ll_long_base() {
+    local parts
+    IFS=/ read -r -d '' -a parts <<<"$1/."
+    LL_BASE=${parts[${#parts[@]} - 2]}
+}
 # True (0) when a separator (; & | ( ) or a newline) sits inside quotes or after a backslash, or
 # a quote is left open: T has lost its quotes and backslashes before it is cut, so such a
 # separator would move an option into a segment with no git word.
 ll_quoted_sep() {
-    local s=$1 c q= i=0 n=${#1}
-    while ((i < n)); do
-        c=${s:i:1}
-        if [ -n "$q" ]; then
-            if [ "$c" = "$q" ]; then
-                q=
-            elif [ "$c" = '\' ] && [ "$q" = '"' ]; then
-                i=$((i + 1))
-                c=${s:i:1}
-                case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
-            else
+    # Read in pieces: ${s:i:1} on the whole of a long command is quadratic, past
+    # the hook limit. q (the open quote) and esc (the character before was an
+    # escaping backslash) carry from piece to piece.
+    local s=$1 c q= esc=0 i k=0 m part n=${#1}
+    while ((k < n)); do
+        part=${s:k:LL_PIECE}
+        m=${#part}
+        for ((i = 0; i < m; i++)); do
+            c=${part:i:1}
+            if [ "$esc" = 1 ]; then
+                esc=0
                 case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+            elif [ -n "$q" ]; then
+                if [ "$c" = "$q" ]; then
+                    q=
+                elif [ "$c" = '\' ] && [ "$q" = '"' ]; then
+                    esc=1
+                else
+                    case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+                fi
+            elif [ "$c" = '\' ]; then
+                esc=1
+            elif [ "$c" = "'" ] || [ "$c" = '"' ]; then
+                q=$c
             fi
-        elif [ "$c" = '\' ]; then
-            i=$((i + 1))
-            c=${s:i:1}
-            case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
-        elif [ "$c" = "'" ] || [ "$c" = '"' ]; then
-            q=$c
-        fi
-        i=$((i + 1))
+        done
+        k=$((k + LL_PIECE))
     done
     [ -z "$q" ] || return 0
     return 1
@@ -325,7 +349,12 @@ ll_forceadd_scan() {
     # no text after add shows it (issue 1169). Refused whenever xargs or parallel is a word of
     # the command, so a later xargs on the same line is an over-block: run the two as separate calls.
     [[ $cmd =~ (^|[^[:alnum:]_.-])(xargs|parallel)($|[^[:alnum:]_.-]) ]] && hit=1
-    [ "$hit" = 1 ] || case $cmd in *[\'\"\\]*) ll_quoted_sep "$cmd" && hit=1 ;; esac
+    # Asked once per command: every add word would else scan the whole of it again.
+    if [ "$hit" = 0 ] && [ -z "$LL_QSEP" ]; then
+        LL_QSEP=0
+        case $cmd in *[\'\"\\]*) ll_quoted_sep "$cmd" && LL_QSEP=1 ;; esac
+    fi
+    [ "$LL_QSEP" != 1 ] || hit=1
     for ((j = LL_SI + 1; hit == 0 && j < ${#ws[@]}; j++)); do
         w=${ws[j]}
         [ "$w" = -- ] && break
@@ -537,6 +566,17 @@ if [ "$LL_BRANCH" = tool ]; then
         cmd=$LL_TEXT
         if [ "${#cmd}" -gt 65536 ]; then
             LL_CLASSES+='BIG ' # NM1: bytes under LC_ALL=C; nothing else is checked
+        elif [ "$LL_CHILD" = 0 ] && [ -n "$cmd" ] && command -v timeout >/dev/null 2>&1; then
+            # The deadline: only 10 allows, 2 refuses, anything else (killed,
+            # not started, 0) means the command was not checked.
+            timeout -s KILL "$LL_LIMIT_S" "$BASH" "${BASH_SOURCE[0]}" --child <<<"$LL_INPUT"
+            case $? in
+            10) exit 0 ;;
+            2)
+                LL_DENIED=1
+                exit 2 ;;
+            *) LL_CLASSES+='BIG ' ;;
+            esac
         elif [ -n "$cmd" ]; then
             # >>> normalise (NM1a to NM7; the tests run this block on its own)
             # NM1a: a backslash-newline continuation inside a word. The
@@ -590,7 +630,7 @@ if [ "$LL_BRANCH" = tool ]; then
                 LL_SC=0 # a superclaude word earlier in this segment
                 for ((i = 0; i < ${#ws[@]}; i++)); do
                     w=${ws[i]}
-                    b=${w##*/}
+                    if ((${#w} > 1024)); then ll_long_base "$w"; b=$LL_BASE; else b=${w##*/}; fi
                     case $w in *.claude | *.claude/) LL_CLASSES+='TAMPER ' ;; esac
                     # cd or pushd into a .git folder: the first later word of the segment that does not
                     # start with "-", in lower case, with .git as a whole path part. Text only: a folder in a
@@ -775,7 +815,8 @@ if [ "$LL_BRANCH" = tool ]; then
                         w=${ws[i]}
                         if [ "$LL_CP" = -1 ]; then
                             case $w in -*) continue ;; esac
-                            LL_B=${w##*/} # wrappers and shells match by basename (NM7)
+                            # wrappers and shells match by basename (NM7)
+                            if ((${#w} > 1024)); then ll_long_base "$w"; LL_B=$LL_BASE; else LL_B=${w##*/}; fi
                             case $LL_B in
                             env | sudo | nohup | exec | command | builtin | timeout | xargs | setsid | time | nice | stdbuf | ionice | doas | unbuffer | eval | if | then | else | elif | do | while | until | coproc) continue ;;
                             bash | sh | zsh | dash | ksh)
@@ -795,7 +836,7 @@ if [ "$LL_BRANCH" = tool ]; then
                             fi
                             case $LL_LW in *api.github.com* | *uploads.github.com*) LL_H5+='GHWRITE ' ;; esac
                         fi
-                        b=${w##*/}
+                        if ((${#w} > 1024)); then ll_long_base "$w"; b=$LL_BASE; else b=${w##*/}; fi
                         if [ "$b" = gh ]; then
                             # H1: group and action, skipping -R and --repo values.
                             [ "$LL_CP" != "$i" ] || LL_SGH=1 # only gh as the segment's program sets H5 aside: a trailing "gh" must not hide a merge address
@@ -1004,6 +1045,7 @@ if [ "$LL_BRANCH" = tool ]; then
         *) ll_deny LL-BROKEN ;;
         esac
     done
+    [ "$LL_CHILD" = 0 ] || exit 10
     exit 0
 fi
 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 4b4a269421..f071a82870 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -1019,7 +1019,7 @@ L2_ABSENT_WHY = "the owned L2 pre-push hook is not in effect for this worktree:
 # environment only and never edits any configuration.
 GUARD_COMMAND = "~/.claude/hooks/launch-level-guard.sh"
 IDENTITY_COMMAND = "~/.claude/hooks/launch-job-identity.sh"
-GUARD_VERSION_LINE = "# launch-level-guard-version: 9"
+GUARD_VERSION_LINE = "# launch-level-guard-version: 10"
 L2_VERSION_LINE = "# launch-level-pre-push-version: 6"
 GOVERNED_TOOLS = (
     "Bash",
diff --git a/tests/hooks/test_launch_level_guard.py b/tests/hooks/test_launch_level_guard.py
index 9e697744ef..145faa2791 100644
--- a/tests/hooks/test_launch_level_guard.py
+++ b/tests/hooks/test_launch_level_guard.py
@@ -114,7 +114,7 @@ def _store(home: Path) -> Path:
 def _bin(tmp_path: Path, with_jq: bool = True) -> Path:
     bindir = tmp_path / "bin"
     bindir.mkdir(exist_ok=True)
-    tools = ["cat", "sed", "tr", "mkdir", "mv", "ln", "rm"] + (
+    tools = ["cat", "sed", "tr", "mkdir", "mv", "ln", "rm", "timeout"] + (
         ["jq"] if with_jq else []
     )
     for tool in tools:
@@ -288,7 +288,7 @@ def test_script_is_executable_with_version_line():
     assert os.access(HOOK, os.X_OK)
     lines = HOOK.read_text().splitlines()
     assert lines[0] == "#!/bin/bash"
-    assert "# launch-level-guard-version: 9" in lines[:10]
+    assert "# launch-level-guard-version: 10" in lines[:10]
 
 
 def test_script_text_never_names_the_joined_store_path():
@@ -3298,6 +3298,197 @@ def test_speed_gh_auth_long_commands(tmp_path, command, code):
     assert seconds < LARGE_LIMIT_S, f"{seconds:.2f} s, limit {LARGE_LIMIT_S:g} s"
 
 
+# The hook is killed at its limit and a killed hook lets the command run, so the
+# guard classifies in a second copy of itself under its own shorter limit and
+# refuses when that copy does not say "allowed" (issue 1775, part 13).
+_HOOK_LIMIT_S = 5
+_FORCE_PUSH = "; git push --force origin master"
+_LONG_WORD = "a" * 64_000
+_HARMLESS = "echo " + "a " * 4_500  # about 9,000 bytes
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        'git add "' + "a" * 60_000 + '"' + "; git add x" * 4 + _FORCE_PUSH,
+        "git -C " + _LONG_WORD + " add x" + _FORCE_PUSH,
+        _LONG_WORD + " git add x" + _FORCE_PUSH,
+        "git add " * 1_000 + _FORCE_PUSH,
+    ],
+    ids=["quoted-add-five", "long-folder", "long-first-word", "many-add-words"],
+)
+def test_deadline_refuses_inside_the_hook_limit(tmp_path, command):
+    env = _spd_env(tmp_path, tmp_path / "home")
+    _bind(tmp_path, "full")
+    stdin = json.dumps(_bash(command)).encode()
+    # the five-command case took 29 s before this change
+    wait = 120 if command.startswith('git add "') else 60
+    seconds, result = _spd_once(HOOK, stdin, env, timeout=wait)
+    assert result.returncode == 2
+    assert seconds < _HOOK_LIMIT_S, f"{seconds:.2f} s, hook limit {_HOOK_LIMIT_S} s"
+
+
+def _assert_could_not_check(result, tmp_path):
+    store = str(_store(tmp_path / "home"))
+    expected = _expected("LL-BIG", LEVELS["FS"], SID, store)
+    expected += _design_note("LL-TEXT") + "\n"
+    assert result.returncode == 2
+    # bash may print its own line about the killed second copy first
+    assert result.stderr.decode().endswith(expected)
+
+
+def test_deadline_hit_refuses_a_harmless_command(tmp_path):
+    text = HOOK.read_text()
+    assert text.count("LL_LIMIT_S=3\n") == 1
+    copy = tmp_path / "guard-short-limit.sh"
+    copy.write_text(text.replace("LL_LIMIT_S=3\n", "LL_LIMIT_S=0.01\n"))
+    _bind(tmp_path, "full-submit")
+    _assert_could_not_check(_run(_bash(_HARMLESS), tmp_path, script=copy), tmp_path)
+
+
+def test_second_copy_that_exits_0_unchecked_is_refused(tmp_path):
+    bindir = _bin(tmp_path)
+    (bindir / "timeout").unlink()  # never write through the link
+    (bindir / "timeout").write_text("#!/bin/sh\nexit 0\n")
+    (bindir / "timeout").chmod(0o755)
+    _bind(tmp_path, "full-submit")
+    _assert_could_not_check(_run(_bash("git status"), tmp_path), tmp_path)
+
+
+def test_long_harmless_command_keeps_its_verdicts(tmp_path):
+    _bind(tmp_path, "full-submit")
+    allowed = _run(_bash(_HARMLESS), tmp_path)
+    assert (allowed.returncode, allowed.stdout, allowed.stderr) == (0, b"", b"")
+    short = _run(_bash("echo x" + _FORCE_PUSH), tmp_path)
+    long = _run(_bash(_HARMLESS + _FORCE_PUSH), tmp_path)
+    assert (long.returncode, long.stderr) == (short.returncode, short.stderr)
+    assert short.returncode == 2
+    other = _bash(_HARMLESS + _FORCE_PUSH)
+    other["session_id"] = "someone-unbound"
+    assert _run(other, tmp_path).returncode == 0
+
+
+# Long ordinary commands are still classified, not refused by the deadline.
+@pytest.mark.parametrize(
+    "command, code",
+    [
+        ("echo " + _LONG_WORD, 0),
+        ("git log " + _LONG_WORD, 0),
+        ("gh pr view " + _LONG_WORD, 0),
+        ('git add "' + _LONG_WORD + '"', 0),
+        ('git add "' + _LONG_WORD, 2),
+    ],
+    ids=["word", "git-word", "gh-word", "quoted-add", "open-quote-add"],
+)
+def test_speed_long_commands_are_classified(tmp_path, command, code):
+    env = _spd_env(tmp_path, tmp_path / "home")
+    _bind(tmp_path, "full-submit")
+    stdin = json.dumps(_bash(command)).encode()
+    seconds, result = _spd_once(HOOK, stdin, env, timeout=60)
+    assert result.returncode == code
+    assert b"64 KB" not in result.stderr
+    assert seconds < LARGE_LIMIT_S, f"{seconds:.2f} s, limit {LARGE_LIMIT_S:g} s"
+
+
+_LONG_PATH = "/" + "x" * 2_000
+
+
+@pytest.mark.parametrize(
+    "short",
+    ["tmux ls", "env git worktree add x", "gh pr merge 1"],
+    ids=["word-loop", "wrapper", "program"],
+)
+def test_long_path_keeps_the_program_name(tmp_path, short):
+    head, _, rest = short.partition(" ")
+    if head == "env":
+        long = _LONG_PATH + "/env " + rest
+    else:
+        long = _LONG_PATH + "/" + short
+    _bind(tmp_path, "full-submit")
+    want = _run(_bash(short), tmp_path)
+    got = _run(_bash(long), tmp_path)
+    assert want.returncode == 2
+    assert (got.returncode, got.stderr) == (want.returncode, want.stderr)
+
+
+# The quote scan as it was before it read the command in pieces (part 13).
+_OLD_QUOTED_SEP = r"""old_sep() {
+    local s=$1 c q= i=0 n=${#1}
+    while ((i < n)); do
+        c=${s:i:1}
+        if [ -n "$q" ]; then
+            if [ "$c" = "$q" ]; then
+                q=
+            elif [ "$c" = '\' ] && [ "$q" = '"' ]; then
+                i=$((i + 1))
+                c=${s:i:1}
+                case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+            else
+                case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+            fi
+        elif [ "$c" = '\' ]; then
+            i=$((i + 1))
+            c=${s:i:1}
+            case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+        elif [ "$c" = "'" ] || [ "$c" = '"' ]; then
+            q=$c
+        fi
+        i=$((i + 1))
+    done
+    [ -z "$q" ] || return 0
+    return 1
+}
+"""
+
+_QUOTE_DRIVER = r"""
+export LC_ALL=C
+set -u
+seen=0
+check() {
+    local a b
+    old_sep "$1" && a=0 || a=1
+    for LL_PIECE in 1 2 512; do
+        ll_quoted_sep "$1" && b=0 || b=1
+        [ "$a" = "$b" ] || { printf 'differs at piece %s: %q\n' "$LL_PIECE" "$1"; exit 1; }
+    done
+    seen=$((seen + 1))
+}
+walk() { # prefix, depth left, then the characters
+    local p=$1 d=$2 c
+    shift 2
+    for c in "$@"; do
+        check "$p$c"
+        [ "$d" -le 1 ] || walk "$p$c" $((d - 1)) "$@"
+    done
+}
+walk '' 5 a ';' '"' "'" '\'
+walk '' 4 a ';' '"' "'" '\' '&' '|' '(' ')' $'\n'
+for s in "$@"; do check "$s"; done
+echo "$seen"
+"""
+
+
+def test_quote_scan_matches_the_character_loop():
+    text = HOOK.read_text()
+    new = text[text.index("ll_quoted_sep() {") : text.index("ll_forceadd_scan() {")]
+    boundary = []
+    for token in ('"', "'", "\\;", "\\\\;", '\\"', ";"):
+        for at in (511, 512, 513):
+            for opener in ("", '"', "'"):
+                head = opener + "a" * (at - len(opener))
+                for closer in ("", opener or '"'):
+                    boundary.append(head + token + "a" * 580 + closer)
+    result = subprocess.run(
+        [BASH, "-c", _OLD_QUOTED_SEP + new + _QUOTE_DRIVER, "_", *boundary],
+        capture_output=True,
+        text=True,
+        timeout=300,
+    )
+    assert result.returncode == 0, result.stdout + result.stderr
+    # 5 characters to length 5, 10 characters to length 4, and the long inputs
+    assert int(result.stdout) == 3_905 + 11_110 + len(boundary)
+
+
 @pytest.mark.parametrize(
     "command, level, msg_id",
     [
@@ -5061,8 +5252,8 @@ def test_an_unbound_session_may_write_issues__documents_does_not_endorse(tmp_pat
 def test_the_guard_and_its_mirror_carry_stamp_six_and_agree():
     mirror = ROOT / "plugins/superclaude/hooks/scripts/launch-level-guard.sh"
     assert mirror.read_text() == HOOK.read_text()
-    assert "# launch-level-guard-version: 9" in HOOK.read_text().splitlines()[:10]
-    for old in ("1", "2", "3", "4", "5", "6", "7", "8"):
+    assert "# launch-level-guard-version: 10" in HOOK.read_text().splitlines()[:10]
+    for old in ("1", "2", "3", "4", "5", "6", "7", "8", "9"):
         assert (
             f"# launch-level-guard-version: {old}"
             not in HOOK.read_text().splitlines()[:10]
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index 67cab72d87..dfb27c42a3 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -1488,7 +1488,7 @@ def launch_scene(
     if hook:
         script = fake.home / ".claude" / "hooks" / "launch-level-guard.sh"
         script.parent.mkdir(parents=True)
-        script.write_text("#!/bin/sh\n# launch-level-guard-version: 9\n")
+        script.write_text("#!/bin/sh\n# launch-level-guard-version: 10\n")
         script.chmod(0o755 if hook == "exec" else 0o644)
         user_settings(fake).write_text(HOOKS_JSON.read_text())
     return wt
@@ -2311,49 +2311,55 @@ IR4_CASES = {
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 0\n"
         ),
-        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 10", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-one": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 1\n"
         ),
-        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 10", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-three": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 3\n"
         ),
-        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 10", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-four": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 4\n"
         ),
-        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 10", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-five": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 5\n"
         ),
-        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 10", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-six": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 6\n"
         ),
-        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 10", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-seven": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 7\n"
         ),
-        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 10", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-eight": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 8\n"
         ),
-        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 10", "stale", "superclaude install --force"],
+    ),
+    "wrong-version-line-nine": (
+        lambda f, wt: guard_script(f).write_text(
+            "#!/bin/sh\n# launch-level-guard-version: 9\n"
+        ),
+        ["launch-level-guard-version: 10", "stale", "superclaude install --force"],
     ),
     "no-user-prompt-registration": (
         lambda f, wt: edit_settings(user_settings(f), drop("UserPromptSubmit", GUARD)),
@@ -2511,7 +2517,7 @@ def test_ir4_rejects_pre_integration_guard_version(
     script.write_text("#!/bin/sh\n# launch-level-guard-version: 2\n")
     (reason,) = module.enforcement_preflight(str(project))
     assert "stale" in reason
-    assert "launch-level-guard-version: 9" in reason
+    assert "launch-level-guard-version: 10" in reason
     assert "superclaude install --force" in reason
 
 
