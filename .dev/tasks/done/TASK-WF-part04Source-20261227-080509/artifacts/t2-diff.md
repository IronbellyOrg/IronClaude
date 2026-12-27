argv: git diff 08d760979cd8e07215941a5aa211fa0d3218c3e6 -- src/superclaude/skills plugins docs tests/skills tests/hooks/test_launch_level_guard.py
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=392 of=392 truncated=no
raw: .dev/evidence/TASK-WF-part04Source-20261227-073112/t2-diff-20261227T093111Z-78f052d1.log sha256=78f052d1639f32a575eb92274fefee8f973444f69e3770eed33da42037ee0e8b bytes=42603 lines=392 redactions=0
@@ raw 1-392 sha256=78f052d1639f32a575eb92274fefee8f973444f69e3770eed33da42037ee0e8b
diff --git a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
index 6361b6ab59..0b1417fd00 100644
--- a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
+++ b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
@@ -227,7 +227,7 @@ This subsection re-counts the rows of Section 1.1 at the tag `v6.4.0` (version m
 | Worker contract size and rule range | 531 lines, rules WC-2 to WC-21 (no WC-1) | 552 lines, rules WC-2 to WC-21 (no WC-1) | `wc -l src/superclaude/core/WORKER-CONTRACT.md`; `grep -o 'WC-[0-9]*'` |
 | Command files | 38 command files, 24 with `## Unattended mode` | 41 command files (42 `.md` files minus `README.md`), 25 with `## Unattended mode`: 13 from phase P1, 10 from P2, `spec-panel-stoprule` (issue 734) and `implement` (phase P4; the section points to `refs/unattended.md` of `sc-implement-protocol`). The 16 without it are `agent`, `closeout`, `coordinator`, `git`, `help`, `issue`, `pm`, `post-release`, `pr-submit`, `release`, `release-prep`, `release-testing`, `swarm-wizard`, `sweep`, `validate-tests` and `worktrees` | `grep -l '^## Unattended mode' src/superclaude/commands/*.md`; `P1_COMMANDS`, `P2_COMMANDS`, `P4_COMMANDS`, `POST_P2_COMMANDS` and the 25 keys of `UNATTENDED_EXPECT` in `tests/skills/test_worker_contract.py` |
 | Never-as-worker list | 11 entries; `implement`, `post-release` and `validate-tests` carry no section and are not on the list | 15 entries: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:post-release`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:swarm-wizard`, `/sc:sweep`, `/sc:worktrees`, plus `/sc:pr-submit` while decision D3 keeps it off workers. One command file, `validate-tests`, carries no section and is not on the list (`implement` now carries the section; `post-release` is on the list). Item 9 of Section 5.7 and the "none of the three that remain" sentence in the later sections describe the older state | "Never-as-worker list" term in `WORKER-CONTRACT.md`; `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py` |
-| Launch-level guard version | `# launch-level-guard-version: 5` | `# launch-level-guard-version: 6` at the tag (version 6 added `staging` to the protected branches); `# launch-level-guard-version: 7` since issue 1853 (version 7 makes both guards see the program name `orca-ide`); `# launch-level-guard-version: 8` since issue 1775, part 03 (version 8 lets only a gh word in command position set the merge-address rule aside and refuses `cd` or `pushd` into a `.git` folder), and the claim script's preflight requires exactly that version 8 line. The pre-push hook is at `# launch-level-pre-push-version: 6` | `src/superclaude/hooks/scripts/launch-level-guard.sh:10`; `src/superclaude/hooks/scripts/launch-level-pre-push.sh:2`; `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` |
+| Launch-level guard version | `# launch-level-guard-version: 5` | `# launch-level-guard-version: 6` at the tag (version 6 added `staging` to the protected branches); `# launch-level-guard-version: 7` since issue 1853 (version 7 makes both guards see the program name `orca-ide`); `# launch-level-guard-version: 8` since issue 1775, part 03 (version 8 lets only a gh word in command position set the merge-address rule aside and refuses `cd` or `pushd` into a `.git` folder); `# launch-level-guard-version: 9` since issue 1775, part 04 (version 9 allows only the plain login status check of the `gh auth` group), and the claim script's preflight requires exactly that version 9 line. The pre-push hook is at `# launch-level-pre-push-version: 6` | `src/superclaude/hooks/scripts/launch-level-guard.sh:10`; `src/superclaude/hooks/scripts/launch-level-pre-push.sh:2`; `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` |
 | Script sizes | `launch-level-guard.sh` 977, `launch-job-identity.sh` 590, `require-orca-worktree-agent.sh` 358, `hooks.json` 203, `orca_worktree.py` 2,292, `install_hooks.py` 622, `issue_watch/launch.py` 602 | Same except `orca_worktree.py` 2,293 and `issue_watch/launch.py` 669 | `wc -l` of each file |
 | Plugin mirror | `workflow.md` and `recommend.md` carry the section | Four mirrored commands carry the section: `implement`, `recommend`, `spec-panel-stoprule` and `workflow`. `plugins/superclaude/core/` still holds no `WORKER-CONTRACT.md` and no `CLAUDE.md`. The mirror holds 15 hook scripts of the 20 in the package | `grep -rl '^## Unattended mode' plugins/superclaude/commands`; `ls plugins/superclaude/core` |
 
diff --git a/docs/designs/sc-issue-launch-level-hook.md b/docs/designs/sc-issue-launch-level-hook.md
index b8d8f71a0d..74ef0495a0 100644
--- a/docs/designs/sc-issue-launch-level-hook.md
+++ b/docs/designs/sc-issue-launch-level-hook.md
@@ -33,7 +33,7 @@ Policy intent: no level authorizes a merge or a push to `master`, `main` or `int
 
 In scope: L1 text/skill hook, two Claude registrations, installer-list entry, tests, IR-1 to IR-7 and accepted O-22 L2 pre-push design (§19). L1 uses bash plus `jq`, `sed`, `tr`: exit 0 allows, exit 2 blocks, no `onFailure`. L2 is a separate Git hook with Git's nonzero-veto convention and necessarily uses Git's resolved update stream. Its process-context candidate is Linux-only until proven otherwise; its process reads are not part of the old L1 subprocess budget. No new runtime service, server policy, managed settings deployment, shell parser, forwarding framework or config migration is authorized. Claim launching and ccsession implementation are separate integration work; the claim code now implements IR-1, IR-2 and IR-4 to IR-7 (IR-7 as the warning W-L2-ABSENT; its refusal path arrives switched off, `IR7_REFUSE = False`, in the separate last #441 commit and stays off until the #442 observations pass), and IR-3 stays documentation only because no code writes `pipeline.json` (§19.8). Issue #322's source-write boundary and reading `pipeline.json` remain out of scope.
 
-**Current L1 freshness requirement (#825):** the guard and claim preflight require `# launch-level-guard-version: 8`. The steps that led there follow in order (version 4 is issue 1143's full-submit branch guard, version 5 is issue 1147, versions 6 to 8 are at the end of this paragraph). Earlier version-2 bytes lacked integration protection, while the later integration classifier correction retained that marker. A local isolated replay demonstrated that the old bytes passed preflight and allowed full-submit integration payloads. Version 3 distinguishes the corrected guard: preflight rejects version 2 as stale and accepts the current version. Existing stale-install diagnostics direct the operator to `superclaude install --force`; this task does not perform an installation. L2 is at version 3 (issue 1143). This is freshness detection, not protection against deliberately relabelled or modified scripts. Version 5 (issue 1147) adds the `*issue-pipeline*publish-ok*` TAMPER pattern, so a bound worker cannot write the owner's publish-ok record; because issue 1143 shipped its own version 4 without that pattern, preflight rejects version 4 and every older version as stale, and every installed guard script needs `superclaude install --force` before a launch passes. Three steps followed version 5, and the guard and the claim preflight now require `# launch-level-guard-version: 8`: version 6 added `staging` to the protected branches; version 7 (issue 1853) makes the guard see the program name `orca-ide`; version 8 (issue 1775, part 03) lets only a gh word in command position set rule H5 aside and refuses `cd` or `pushd` into a `.git` folder as tampering (§5.1, §16 R18 to R20). Preflight rejects version 7 and every older version as stale, so a machine with an older installed guard passes no governed launch until a person reinstalls.
+**Current L1 freshness requirement (#825):** the guard and claim preflight require `# launch-level-guard-version: 9`. The steps that led there follow in order (version 4 is issue 1143's full-submit branch guard, version 5 is issue 1147, versions 6 to 8 are at the end of this paragraph). Earlier version-2 bytes lacked integration protection, while the later integration classifier correction retained that marker. A local isolated replay demonstrated that the old bytes passed preflight and allowed full-submit integration payloads. Version 3 distinguishes the corrected guard: preflight rejects version 2 as stale and accepts the current version. Existing stale-install diagnostics direct the operator to `superclaude install --force`; this task does not perform an installation. L2 is at version 3 (issue 1143). This is freshness detection, not protection against deliberately relabelled or modified scripts. Version 5 (issue 1147) adds the `*issue-pipeline*publish-ok*` TAMPER pattern, so a bound worker cannot write the owner's publish-ok record; because issue 1143 shipped its own version 4 without that pattern, preflight rejects version 4 and every older version as stale, and every installed guard script needs `superclaude install --force` before a launch passes. Four steps followed version 5, and the guard and the claim preflight now require `# launch-level-guard-version: 9` (version 9, issue 1775, part 04, allows only the plain login status check of the `gh auth` group; §5.1 gh, §16 R21): version 6 added `staging` to the protected branches; version 7 (issue 1853) makes the guard see the program name `orca-ide`; version 8 (issue 1775, part 03) lets only a gh word in command position set rule H5 aside and refuses `cd` or `pushd` into a `.git` folder as tampering (§5.1, §16 R18 to R20). Preflight rejects version 8 and every older version as stale, so a machine with an older installed guard passes no governed launch until a person reinstalls.
 
 ## 2. Architecture and files
 
@@ -133,7 +133,7 @@ Message id is `LL-<class>`; PUSHFORM gives LL-PUSH-FORM, GHWRITE gives LL-GH-WRI
 
 ### 5.1 Bash and Monitor (FR-L-22 to FR-L-39, FR-L-44, FR-L-47 to FR-L-50)
 
-`cmd` is the decoded `tool_input.command` of a Bash (foreground or background) or Monitor call. Monitor with only `ws`: NONE. No `${s//...}` over the text (fact T5).
+`cmd` is the decoded `tool_input.command` of a Bash (foreground or background) or Monitor call. Monitor with only `ws`: NONE. No `${s//...}` over the text (fact T5), with one exception since version 9: the hidden-group check of §5.1 gh builds its own copy of `cmd` that way.
 
 **Normalisation, in order.** NM1: over 65,536 bytes gives BIG, stop. NM1a [B-1]: `[[ $cmd =~ $'[^[:space:]\\\\]\\\\\n' ]]` gives UNKNOWN. (Note: that printed test never matches, because a quoted `$'...'` on the right of `=~` is matched as literal text; the implemented script holds the pattern in a variable, `LL_RE_NM1A`, and tests `[[ $cmd =~ $LL_RE_NM1A ]]`.) NM2 and NM3 [B-2] give T. NM4 gives G (never split). NM5 and NM6 give W. Segments [B-6]: always `IFS=';' read -r -a segs <<< "$W"`; words `ws=($seg)` under `set -f`. NM7: basename is the text after the last `/`.
 
@@ -171,7 +171,7 @@ A git word outside command position gets no G3 class. **G4:** compute S with the
 
 No match: PUSHFORM. Match: destination is capture 5, else 3, minus one `refs/heads/` or else `heads/`; `master`, `main` or `integration` gives PROTECTED; `HEAD` gives PUSHFORM. Accept: PA1 `git push origin feature`, PA4 `git push origin 3f2a9c1e:feature/x`, PA6 `git push origin feature/main:feature/main`. Reject: PR1 backtick, PR3 `git-push`, PR6 `--force`, PR13 `upstream`, PR15 `cd x && ...`, PR24 `origin --all`; PD1 `git push origin main` (PROTECTED). Full lists in MR.
 
-**gh (FR-L-35 to FR-L-39).** H1: group is the first non-option word after a gh word (skip `-R`, `--repo` values); action the next. H2: G holds a gh word and `api`: GHWRITE unless (1) raw `cmd` matches `^[[:space:]]*gh api( +[A-Za-z0-9._/:=,@%+-]+)+[[:space:]]*$`, (2) no word after `api` matches `^(-[A-Za-z]*[XfF].*|--method.*|--field.*|--raw-field.*|--input.*)$`, (3) the endpoint exists, is not `graphql`, and does not end `/merge` or `/merges`. H3, first match wins: `api` no class; no group with `--version`/`--help` NONE; action `merge`, `update-branch`, `sync` MERGE anywhere [B-3]; group `alias`, `extension` or `$` in group or action UNKNOWN anywhere [B-3]; group `search status auth browse help completion` or action `view list status diff checks watch checkout` NONE; `project item-list` and `project field-list` NONE; group `issue`, `label` or `project` ISSUE anywhere (plan Task 13: only the coordinator writes to an issue, a label or a Project); `pr create|edit|comment|ready` SUBMIT anywhere; else UNKNOWN in command position. H4: for each recognized `pr create` occurrence, require a nonempty operand after `-R`/`--repo`, or nonempty suffix in `--repo=<value>`, in that occurrence's segment; otherwise add REPO. A detached operand must not be another option. This replaces the anywhere-presence test, but normalization still loses quoted argument boundaries: option-looking title/body text can collide. That is a stated lexical limit, not validated repository selection; O-12 still does not compare the value to origin. H5: no gh word in command position of the segment and a word with `repos/` ending `/merge(s)`: MERGE; a word with `api.github.com` or `uploads.github.com`: GHWRITE [B-7]. Since guard version 8 only a gh word that the guard takes for the segment's program sets H5 aside; a gh word anywhere else in the segment (for example a trailing `gh` after a `curl` merge call) does not (limits: §16 R19, R20).
+**gh (FR-L-35 to FR-L-39).** H1: group is the first non-option word after a gh word (skip `-R`, `--repo` values); action the next. H2: G holds a gh word and `api`: GHWRITE unless (1) raw `cmd` matches `^[[:space:]]*gh api( +[A-Za-z0-9._/:=,@%+-]+)+[[:space:]]*$`, (2) no word after `api` matches `^(-[A-Za-z]*[XfF].*|--method.*|--field.*|--raw-field.*|--input.*)$`, (3) the endpoint exists, is not `graphql`, and does not end `/merge` or `/merges`. H3, first match wins: `api` no class; no group with `--version`/`--help` NONE; action `merge`, `update-branch`, `sync` MERGE anywhere [B-3]; group `alias`, `extension` or `$` in group or action UNKNOWN anywhere [B-3]; group `auth` UNKNOWN anywhere unless the whole raw `cmd` is the plain status check (since version 9): `gh auth status`, then any of `-a`, `--active`, `--help`, `-h <host>`, `--hostname <host>` or `--hostname=<host>`, then any of `2>&1`, `>&2`, `2>/dev/null`, `>/dev/null`, then optionally a pipe into `head`; group `search status browse help completion` or action `view list status diff checks watch checkout` NONE; `project item-list` and `project field-list` NONE; group `issue`, `label` or `project` ISSUE anywhere (plan Task 13: only the coordinator writes to an issue, a label or a Project); `pr create|edit|comment|ready` SUBMIT anywhere; else UNKNOWN in command position. Hidden group word (since version 9): a redirection, a brace or a line continuation right after a gh word, followed later by the word `auth`, is UNKNOWN (`gh <<<search auth token` reads as group `search` in H3); it is judged on a copy of `cmd` with continuations marked and quotes, backslashes and dollar signs removed. H4: for each recognized `pr create` occurrence, require a nonempty operand after `-R`/`--repo`, or nonempty suffix in `--repo=<value>`, in that occurrence's segment; otherwise add REPO. A detached operand must not be another option. This replaces the anywhere-presence test, but normalization still loses quoted argument boundaries: option-looking title/body text can collide. That is a stated lexical limit, not validated repository selection; O-12 still does not compare the value to origin. H5: no gh word in command position of the segment and a word with `repos/` ending `/merge(s)`: MERGE; a word with `api.github.com` or `uploads.github.com`: GHWRITE [B-7]. Since guard version 8 only a gh word that the guard takes for the segment's program sets H5 aside; a gh word anywhere else in the segment (for example a trailing `gh` after a `curl` merge call) does not (limits: §16 R19, R20).
 
 **Tamper (FR-L-49 to FR-L-51).** T, or an edit path after the same `/` squeeze, contains `.claude/state`, `.claude/settings`, `.claude/hooks`, `disableAllHooks`, `.gitconfig`, `.git/config`, `.config/git` or `.config/superclaude` [B-4]; the last token (plan Task 13, owner decision of 2026-11-19) protects the watcher config and the approvers file, and any governed command whose text names that path is refused, reads included. Bash only: a word ending `.claude` or `.claude/`; since guard version 8, after a word `cd` or `pushd`, the first later word of the segment that does not start with `-`, compared in lower case, when it has `.git` as a whole path part (`.git`, `.git/...`, `.../.git`, `.../.git/...`; limits: §16 R18, R20); a `superclaude` or `superclaude.*` word followed later in the segment by `install` [B-9]; a word containing `install_hooks`; the coordinator-only `issue-pipeline` verbs `complete`, `release-worker`, `adopt-*` and `record-*` and the `issue_pipeline` modules behind them (best effort: the grant row of `WORKER-CONTRACT.md` is the control, and a governed command that names `issue_pipeline/complete.py` is refused on purpose). Edit tools only: a `/../` segment or trailing `/..`. Contents, prompts and arguments are never checked.
 
@@ -462,8 +462,9 @@ Counts: 26; 14 closed, 2 fixed but not confirmed, 10 open.
 | R16 | bare self-started turn | OB-H1 5; O-17 |
 | R17 | aliases from non-tamper config | needs setup first |
 | R18 | ways into a `.git` folder that the `cd`/`pushd` rule (§5.1 Tamper, version 8) does not see: a folder held in a variable (`cd $D`); wildcards (`cd .gi*`); a quoted folder name with a space (`cd "my repo/.git"`); other ways in (`env -C`, `find -execdir`); `git rev-parse --git-dir`; scripts; a redirection between `cd` or `pushd` and the folder name (`cd 2>/dev/null .git`); a line continuation between them; a path in which a character the guard cuts or blanks stands before `.git` so that `.git` is no longer a whole path part of the word the rule reads (`cd /tmp/a,b/.git`, `cd /home/josé/p/.git`, `cd "$(pwd)/.git"`, `cd ${HOME}/repo/.git`; not every such character hides the folder: `cd ,/.git` is refused) | text rule only; the redirection, line continuation and cut-character forms were allowed before version 8 too; R1 |
-| R19 | a merge address or GitHub API host that rule H5 (§5.1, version 8) still does not classify: an address held in a variable; a `gh` word from a quoted variable value placed before the program (`X="a gh" curl -o view -X PUT https://api.github.com/repos/o/r/pulls/1/merge`); a `gh` word read inside a quoted text after a separator, because quotes are removed before the text is cut at `;` (`curl -H "x: a;gh pr view" -X PUT https://api.github.com/repos/o/r/pulls/1/merge`). A `gh` word that is a redirection target before the program (`>gh curl ...`) or the value of a wrapper option (`sudo -u gh curl ...`) also sets H5 aside: those two spellings are refused, before and after version 8, with the unknown-command message and not the merge message, but the same form followed by words that read as an allowed gh command is allowed (`>gh >auth curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge`, `sudo -u gh pr view curl ...`) | every allowed form here was allowed before version 8 too; R1, R10 |
+| R19 | a merge address or GitHub API host that rule H5 (§5.1, version 8) still does not classify: an address held in a variable; a `gh` word from a quoted variable value placed before the program (`X="a gh" curl -o view -X PUT https://api.github.com/repos/o/r/pulls/1/merge`); a `gh` word read inside a quoted text after a separator, because quotes are removed before the text is cut at `;` (`curl -H "x: a;gh pr view" -X PUT https://api.github.com/repos/o/r/pulls/1/merge`). A `gh` word that is a redirection target before the program (`>gh curl ...`) or the value of a wrapper option (`sudo -u gh curl ...`) also sets H5 aside: those two spellings are refused, before and after version 8, with the unknown-command message and not the merge message, but the same form followed by words that read as an allowed gh command is allowed (`>gh >search curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge`, `sudo -u gh pr view curl ...`; the `>gh >auth curl ...` spelling is refused since version 9) | every allowed form here was allowed before version 8 too; R1, R10 |
 | R20 | over-blocks of version 8: any Bash text that holds the word `cd` or `pushd` followed by a `.git` path word is refused as tampering, a message or commit text included (`echo cd .git`; `git commit -m "then cd .git and look"` is refused at full-submit, where it was allowed); where the guard takes an option's value for the program, a gh command that names a GitHub API host is refused as a direct GitHub API call at every level: `timeout -s KILL 60 gh pr create --repo o/r --body "uses api.github.com"` was refused at worktree, worktree-agent and full (as a submit action) and allowed at full-submit, and is refused at all four since version 8 | accepted; LL-TEXT; write the text to a file |
+| R21 | limits of the login-command rule (§5.1 gh, version 9): a command that reads the stored login file; a `gh` reached through `$(which gh)` or a variable; a `gh` word built by braces; a subcommand word pieced together by braces or a variable after a redirection, or written with `$'..'` escape codes behind a wrapper or after a redirection; redirections placed between `gh`, `-R` and `auth`. Over-blocks: any other text that mentions a `gh auth` command inside a command (a commit message, a body) is refused, and so is the status check chained with another command | accepted; run the status check on its own |
 
 UNVERIFIED (MR 12): U1 subagent id (ship gate); U2 Skill key; U3 `Task` name; U4 turn wrapping; U5 queued prompt; U6 `--bare`; U7 Orca preamble; U8 bind timing (OB-H2 mandatory); U9 `command_name` (moot); U10 `/sc:implement` git use; U11 Monitor fields; U12 MCP names; U13 `isolation` key; U14 `claude` without `-p`; U15 matcher anchors (names re-checked); U16 push options (moot); U17 subagent prompts (ignored); U18 `/clear` id; U19 `/` escapes (moot); U20 blocked prompt visible; U21 tool names; U22 BSD tools (T-NRM-6); U23 `send-pack` https (moot); U24 gh alias (R17); U25 `orca -h`; U26 tmux pane; U27 `transcript_path`; U28 Orca hooks (O-22).
 
diff --git a/docs/developer-guide/branch-protection.md b/docs/developer-guide/branch-protection.md
index ecbf6dfbfe..21a58f2b70 100644
--- a/docs/developer-guide/branch-protection.md
+++ b/docs/developer-guide/branch-protection.md
@@ -130,7 +130,7 @@ Preconditions: the slices that add the roles file, the staging ruleset file `.gi
 
 | Step | What | Who | Needs admin rights |
 |---|---|---|---|
-| R0 | Confirm the preconditions: the development tip holds the roles file, the staging ruleset file, the workflow lists and the safety lists; `~/.claude/hooks/launch-level-guard.sh` line 10 reads version 8 (the version that narrows two text gaps of the guard, issue 1775; version 7 made both guards see the program name `orca-ide`, issue 1853) and `~/.claude/hooks/launch-level-pre-push.sh` reads version 6 | agent, read-only | no |
+| R0 | Confirm the preconditions: the development tip holds the roles file, the staging ruleset file, the workflow lists and the safety lists; `~/.claude/hooks/launch-level-guard.sh` line 10 reads version 9 (the version that limits the login commands to the status check; version 8 narrowed two text gaps of the guard, both issue 1775; version 7 made both guards see the program name `orca-ide`, issue 1853) and `~/.claude/hooks/launch-level-pre-push.sh` reads version 6 | agent, read-only | no |
 | R1 | Create the staging branch from the development tip (commands below) and keep the printed sha | a person in their own shell (a launched agent session cannot do it); any account with push access | no |
 | R2 | Apply the staging ruleset and read it back (commands below) | the owner | yes (creating a ruleset) |
 | R3 | Enable anything else in the inventory: nothing. Every other setting is inherited, comes with the branch, or is a vendor setting that only the proof can show missing. If the proof shows a review bot silent, fix that vendor setting (it needs an owner of the app account), then close the first proof pull request without merging, cut a fresh head from the staging tip and open a new proof pull request: a frozen run cannot ask a bot to review again, and the same pull request is never run twice. A hand-posted `augment review` comment on the old pull request counts only if the owner records in the tracking issue that it does not prove review on open | the owner, only if needed | only the vendor settings, and those need the app owner |
diff --git a/docs/developer-guide/release-pipeline.md b/docs/developer-guide/release-pipeline.md
index 423a73bb5b..73e155284e 100644
--- a/docs/developer-guide/release-pipeline.md
+++ b/docs/developer-guide/release-pipeline.md
@@ -53,7 +53,7 @@ Some places cannot read it, so they hold literal branch names. A test keeps each
 | One ruleset file per role value | `.github/rulesets/protect-<value>.json` | `tests/identity/test_github_files_and_floors.py:47-55` (the file must equal `render_branch(<value>)`) |
 | The issue watcher's approvers branch | `APPROVERS_BRANCH = "integration"` at `src/superclaude/cli/issue_watch/defaults.py:28` | `tests/identity/test_github_files_and_floors.py:86-90` (must equal the development value) |
 
-The hooks never read the file (comment at `tests/identity/test_github_files_and_floors.py:23`). A rename therefore needs a hook version bump: the launch-level guard is at version 8 (`launch-level-guard.sh:10`; version 8 narrows two text gaps of the guard, issue 1775; version 7 made both guards see the program name `orca-ide`, issue 1853) and the pre-push hook at version 6 (`launch-level-pre-push.sh:2`). The rename recipe is in [Branch Protection](branch-protection.md#rename-a-branch-role).
+The hooks never read the file (comment at `tests/identity/test_github_files_and_floors.py:23`). A rename therefore needs a hook version bump: the launch-level guard is at version 9 (`launch-level-guard.sh:10`; version 9 limits the login commands to the status check and version 8 narrows two text gaps of the guard, both issue 1775; version 7 made both guards see the program name `orca-ide`, issue 1853) and the pre-push hook at version 6 (`launch-level-pre-push.sh:2`). The rename recipe is in [Branch Protection](branch-protection.md#rename-a-branch-role).
 
 ### The staging ruleset
 
diff --git a/docs/user-guide/freshness-hooks.md b/docs/user-guide/freshness-hooks.md
index 144d4b5b92..912de5ac7e 100644
--- a/docs/user-guide/freshness-hooks.md
+++ b/docs/user-guide/freshness-hooks.md
@@ -60,8 +60,9 @@ set. Leave them in place when you remove freshness entries:
   session that `/sc:issue --claim` launched; every other session is ordinary and
   is never blocked. `launch-level-pre-push.sh` is copied too but is not
   registered here: the claim installs it as a git `pre-push` hook. Since 6.4.0
-  the guard (script version 6 then; now version 8, which narrows two text gaps
-  of the guard, issue 1775; version 7 made the guard and the
+  the guard (script version 6 then; now version 9, which limits the login
+  commands to the status check; version 8 narrowed two text gaps of the guard,
+  both issue 1775; version 7 made the guard and the
   worktree guard see the program name `orca-ide`, issue 1853) and the pre-push
   hook (version 6) also refuse a
   governed session's push to `staging`, the release-candidate branch named in
diff --git a/plugins/superclaude/hooks/scripts/launch-level-guard.sh b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
index 23bcc1e77e..57392f15e8 100755
--- a/plugins/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
@@ -7,7 +7,7 @@
 # governed; every other session is ordinary and never blocked (FR-L-53).
 # Ten-part layout (DD-1); part 8 holds the section 5.2 classifiers (Skill, Bash,
 # Monitor, edits, Agent/Task, Cron/Schedule, escape and MCP tools); others NONE.
-# launch-level-guard-version: 8
+# launch-level-guard-version: 9
 
 # 1. Settings
 export LC_ALL=C
@@ -532,7 +532,8 @@ if [ "$LL_BRANCH" = tool ]; then
     elif [ "$LL_TOOL" = Bash ] || [ "$LL_TOOL" = Monitor ]; then
         # FR-L-22 to FR-L-27: cmd is the decoded tool_input.command, kept raw; a
         # Monitor call with only ws has no text and stays NONE. No ${s//...}
-        # substitution runs over the text (fact T5); one sed and four tr.
+        # substitution runs over the text (fact T5); one sed and four tr. The one
+        # exception is the login-command check below, which builds its own copy.
         cmd=$LL_TEXT
         if [ "${#cmd}" -gt 65536 ]; then
             LL_CLASSES+='BIG ' # NM1: bytes under LC_ALL=C; nothing else is checked
@@ -699,6 +700,21 @@ if [ "$LL_BRANCH" = tool ]; then
             # H5 can only fire when G (lower case) holds one of these texts.
             LL_URL=0
             case $G in *repos/* | *api.github.com* | *uploads.github.com*) LL_URL=1 ;; esac
+            # A redirection, a brace or a line continuation right after gh hides
+            # the group word from H3 (gh <<<search auth token reads as search).
+            # Judged on a copy of cmd with continuations marked and quotes,
+            # backslashes and dollar signs removed. Two steps, the second on a
+            # captured group: one pattern, or a ${s#...} cut, is too slow on 64 KB.
+            if [ "$LL_GH" = 1 ]; then
+                LL_CC=${cmd//$'\\\n'/ < }
+                LL_CC=${LL_CC//[\"\'\\\$]/}
+                LL_RE='(^|[^[:alnum:]_.-])gh[[:space:]]*([0-9]*[<>]|&>|[{])(.*)'
+                if [[ $LL_CC == *gh* && $LL_CC == *auth* && $LL_CC =~ $LL_RE ]]; then
+                    LL_REST=${BASH_REMATCH[3]}
+                    LL_RE='[[:space:]<>{},]auth($|[^[:alnum:]_-])'
+                    [[ $LL_REST =~ $LL_RE ]] && LL_CLASSES+='UNKNOWN '
+                fi
+            fi
             if [ "$LL_GH" = 1 ] && [[ $G == *' api '* ]]; then
                 # H2: a gh word and the word api anywhere is GHWRITE unless the
                 # raw cmd is one plain GET: the anchored form, no method, field
@@ -743,6 +759,12 @@ if [ "$LL_BRANCH" = tool ]; then
                 LL_RE_NAME='^[A-Za-z_][A-Za-z0-9_]*='
                 LL_RE_NUM='^[0-9]+(\.[0-9]+)?[smhd]?$'
                 LL_RE_DASH='^git-[a-z][a-z-]*$'
+                # Of the login commands only the plain status check is allowed,
+                # judged on the whole raw cmd. Matched once here: a match per gh
+                # word in the loop is too slow on a long command.
+                LL_AUTH_OK=0
+                LL_RE='^[[:space:]]*gh auth status( +(-a|--active|--help|(-h +|--hostname( +|=))[A-Za-z0-9][A-Za-z0-9.-]*))*( +(2>&1|>&2|2>/dev/null|>/dev/null))*( *\| *head( +-n +[0-9]+| +-[0-9]+)?)?[[:space:]]*$'
+                [[ $G == *auth* ]] && [[ $cmd =~ $LL_RE ]] && LL_AUTH_OK=1
                 LL_SN=-1 # index of the segment, the same index in tsegs
                 for seg in "${segs[@]}"; do
                     LL_SN=$((LL_SN + 1))
@@ -800,7 +822,8 @@ if [ "$LL_BRANCH" = tool ]; then
                             ' ') [ "$LL_HV" = 1 ] || [ "$LL_CP" != "$i" ] || LL_CLASSES+='UNKNOWN ' ;;
                             *' merge' | *' update-branch' | *' sync') LL_CLASSES+='MERGE ' ;;
                             'alias '* | 'extension '* | *'$'*) LL_CLASSES+='UNKNOWN ' ;;
-                            'search '* | 'status '* | 'auth '* | 'browse '* | 'help '* | 'completion '*) ;;
+                            'auth '*) [ "$LL_AUTH_OK" = 1 ] || LL_CLASSES+='UNKNOWN ' ;;
+                            'search '* | 'status '* | 'browse '* | 'help '* | 'completion '*) ;;
                             *' view' | *' list' | *' status' | *' diff' | *' checks' | *' watch' | *' checkout') ;;
                             'project item-list' | 'project field-list') ;;
                             'issue '* | 'label '* | 'project '*) LL_CLASSES+='ISSUE ' ;;
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 27785f335d..4b4a269421 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -1019,7 +1019,7 @@ L2_ABSENT_WHY = "the owned L2 pre-push hook is not in effect for this worktree:
 # environment only and never edits any configuration.
 GUARD_COMMAND = "~/.claude/hooks/launch-level-guard.sh"
 IDENTITY_COMMAND = "~/.claude/hooks/launch-job-identity.sh"
-GUARD_VERSION_LINE = "# launch-level-guard-version: 8"
+GUARD_VERSION_LINE = "# launch-level-guard-version: 9"
 L2_VERSION_LINE = "# launch-level-pre-push-version: 6"
 GOVERNED_TOOLS = (
     "Bash",
diff --git a/tests/hooks/test_launch_level_guard.py b/tests/hooks/test_launch_level_guard.py
index 888c8c1058..9e697744ef 100644
--- a/tests/hooks/test_launch_level_guard.py
+++ b/tests/hooks/test_launch_level_guard.py
@@ -288,7 +288,7 @@ def test_script_is_executable_with_version_line():
     assert os.access(HOOK, os.X_OK)
     lines = HOOK.read_text().splitlines()
     assert lines[0] == "#!/bin/bash"
-    assert "# launch-level-guard-version: 8" in lines[:10]
+    assert "# launch-level-guard-version: 9" in lines[:10]
 
 
 def test_script_text_never_names_the_joined_store_path():
@@ -3194,9 +3194,110 @@ GH_NAMED = {
         ("flock /tmp/l gh mm 5", NONE4),
         ("gh pr view 1; echo gh pr merge 5", MERGE),
     ],
+    # Issue 1775, part 04 (finding C-0754): of the login commands only the
+    # plain status check is allowed.
+    "test_gh_auth_status_only": [
+        *[
+            (command, NONE4)
+            for command in (
+                "gh auth status",
+                "gh auth status --hostname github.com",
+                "gh auth status --hostname=github.com",
+                "gh auth status -h github.com",
+                "gh auth status -a",
+                "gh auth status --active",
+                "gh auth status --help",
+                "gh help auth",
+                "gh auth status 2>&1 | head -5",
+                "gh auth status >/dev/null 2>&1",
+            )
+        ],
+        *[
+            (command, UNK)
+            for command in (
+                "gh auth token",
+                "gh auth login",
+                "gh auth logout",
+                "gh auth refresh -s project",
+                "gh auth setup-git",
+                "gh auth",
+                "gh auth --help",
+                "gh -R o/r auth token",
+                "gh -R o/r auth status",
+                "gh auth -t status",
+                "flock /tmp/l gh auth token",
+                "echo gh auth token",
+                "echo run gh auth status first",
+                "echo -t | xargs gh auth status",
+                "echo -t | parallel gh auth status",
+                "gh auth status --show-token",
+                "gh auth status -t",
+                "gh auth status -at",
+                "gh auth status --json hosts",
+                'gh auth status "-t"',
+                "gh auth status {-t,}",
+                "gh auth status $X",
+                "gh auth status *",
+                "gh auth status ?t",
+                "gh auth status -h $X",
+                "gh auth status --hostname=$X",
+                "gh auth status -h -t",
+                "gh auth status $(echo -t)",
+                r"gh auth status $'\x2dt'",
+                "gh auth status 2>&1 -t",
+                "gh auth status >&2 -t",
+                "gh auth status &>/tmp/x -t",
+                "gh auth status >|/tmp/x -t",
+                "gh auth status \\\n-t",
+                "gh auth status; gh auth token",
+                "gh <<<search auth token",
+                "gh <<<help auth token",
+                "gh >status auth login",
+                "flock /tmp/l gh >x auth token",
+                "gh \\\nauth token",
+                'gh <<<search "auth" token',
+                "gh <<<search 'auth' token",
+                r"gh <<<search a\uth token",
+                '"gh" <<<search auth token',
+                "gh'' >status auth login",
+                r"g\h <<<search auth token",
+                "gh {search}>/dev/null auth token",
+                "gh {,}<<<search auth token",
+                "gh <<<search $'auth' token",
+                'flock /tmp/l "gh" \\\nauth token',
+                "gh <<<search {auth,token}",
+                "gh {search}>/dev/null {auth,token}",
+            )
+        ],
+    ],
 }
 
 
+# The second check must stay fast on long text: a hook killed at its time limit
+# lets the command run.
+_AUTH_PUSH = "; git push --force origin master"
+
+
+@pytest.mark.parametrize(
+    "command, code",
+    [
+        ("echo " + "=gh >" * 12_800 + _AUTH_PUSH, 2),
+        ("echo " + "=gh >" * 12_800 + " auth" + _AUTH_PUSH, 2),
+        ("echo " + "aa " * 21_333 + " gh >x auth", 2),
+        ("gh pr view " + "'\"" * 32_000, 0),
+        ("gh auth status;" * 4_000 + _AUTH_PUSH[2:], 2),
+        ("gh auth;" * 8_000 + _AUTH_PUSH[2:], 2),
+    ],
+    ids=["redirects", "redirects-auth", "late-match", "quotes", "status", "bare"],
+)
+def test_speed_gh_auth_long_commands(tmp_path, command, code):
+    env = _spd_env(tmp_path, tmp_path / "home")
+    _bind(tmp_path, "full")
+    seconds, result = _spd_once(HOOK, json.dumps(_bash(command)).encode(), env)
+    assert result.returncode == code
+    assert seconds < LARGE_LIMIT_S, f"{seconds:.2f} s, limit {LARGE_LIMIT_S:g} s"
+
+
 @pytest.mark.parametrize(
     "command, level, msg_id",
     [
@@ -4960,8 +5061,8 @@ def test_an_unbound_session_may_write_issues__documents_does_not_endorse(tmp_pat
 def test_the_guard_and_its_mirror_carry_stamp_six_and_agree():
     mirror = ROOT / "plugins/superclaude/hooks/scripts/launch-level-guard.sh"
     assert mirror.read_text() == HOOK.read_text()
-    assert "# launch-level-guard-version: 8" in HOOK.read_text().splitlines()[:10]
-    for old in ("1", "2", "3", "4", "5", "6", "7"):
+    assert "# launch-level-guard-version: 9" in HOOK.read_text().splitlines()[:10]
+    for old in ("1", "2", "3", "4", "5", "6", "7", "8"):
         assert (
             f"# launch-level-guard-version: {old}"
             not in HOOK.read_text().splitlines()[:10]
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index c7b500d646..67cab72d87 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -1488,7 +1488,7 @@ def launch_scene(
     if hook:
         script = fake.home / ".claude" / "hooks" / "launch-level-guard.sh"
         script.parent.mkdir(parents=True)
-        script.write_text("#!/bin/sh\n# launch-level-guard-version: 8\n")
+        script.write_text("#!/bin/sh\n# launch-level-guard-version: 9\n")
         script.chmod(0o755 if hook == "exec" else 0o644)
         user_settings(fake).write_text(HOOKS_JSON.read_text())
     return wt
@@ -2311,43 +2311,49 @@ IR4_CASES = {
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 0\n"
         ),
-        ["launch-level-guard-version: 8", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-one": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 1\n"
         ),
-        ["launch-level-guard-version: 8", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-three": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 3\n"
         ),
-        ["launch-level-guard-version: 8", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-four": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 4\n"
         ),
-        ["launch-level-guard-version: 8", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-five": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 5\n"
         ),
-        ["launch-level-guard-version: 8", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-six": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 6\n"
         ),
-        ["launch-level-guard-version: 8", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-seven": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 7\n"
         ),
-        ["launch-level-guard-version: 8", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
+    ),
+    "wrong-version-line-eight": (
+        lambda f, wt: guard_script(f).write_text(
+            "#!/bin/sh\n# launch-level-guard-version: 8\n"
+        ),
+        ["launch-level-guard-version: 9", "stale", "superclaude install --force"],
     ),
     "no-user-prompt-registration": (
         lambda f, wt: edit_settings(user_settings(f), drop("UserPromptSubmit", GUARD)),
@@ -2505,7 +2511,7 @@ def test_ir4_rejects_pre_integration_guard_version(
     script.write_text("#!/bin/sh\n# launch-level-guard-version: 2\n")
     (reason,) = module.enforcement_preflight(str(project))
     assert "stale" in reason
-    assert "launch-level-guard-version: 8" in reason
+    assert "launch-level-guard-version: 9" in reason
     assert "superclaude install --force" in reason
 
 
