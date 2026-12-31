# Changelog

All notable changes to IronClaude are documented in this file.

## [Unreleased]

### Changed: the review panel asks the gateway by default and records which model answered (issue 1086)

- Without `--env` and without `SUPERCLAUDE_REVIEW_ENV`, `superclaude review panel resolve` now picks `gateway`; `T3Model01` no longer picks the environment. Claude only is an explicit choice: `--env anthropic-only` or `SUPERCLAUDE_REVIEW_ENV=anthropic-only`.
- Reflect's pre-work check and the document review loop start each gateway reviewer from its own read-only agent file and record which model answered it.
- A reviewer is not started when a project agent file takes its name, or when any project agent file's frontmatter is not in a strict shape: `---` lines around it; each unindented line `key:` or `key: value`; exactly one `name:` with letters, digits, `-` or `_`, unquoted; quoted values closed on their line; no `---`, anchors, tags, repeated keys or odd line-break characters between. An empty line is allowed only in indented text and in `|` or `>` blocks, never under `name`; an unindented comment or list is refused. A copy of the shipped or your own file of the same name is exempt, and the launch route names the refused file. In a git worktree the main folder's agent files are checked too.
- Reflect starts no reviewer by name before that check has passed, also with `--t2-engine legacy` and when it reviews finished work (new command `superclaude review check-launch`). A check that fails, crashes, times out or prints nothing readable gives the single-reviewer result, never the older reviewer list.
- Not checked: agent files in folders added with `--add-dir`, and in a session started in a subfolder.
- After updating, run `superclaude update`, stop the running proxy with `pkill -f local-gateway-alias-proxy.py` (this affects every session using it) and start a new session. Without the new proxy every served model reads `unknown`. The check and the open limit are in [After updating](docs/reference/review-panel-callers.md#after-updating-to-the-gateway-default-issue-1086).
- More runs now end `partial`, so a tool that expects `success` must allow it.
- An older usage-log loader skips the new rows. Rolling back is a revert of the one pull request.

### Breaking: `superclaude sweep run` prints a short object by default (issue 939)

- Standard output is now a compact JSON object with `schema_version` (2), `report_path` and `summary`. The new option `--json-version 1` prints the full object. A script that reads any other key from standard output must pass it. Saved files, `latest.json` included, keep the full version 1 object.
- `superclaude asks relay` asks for version 1 itself and treats any other version as a failed scan.
- The next release's test guide must pass `--json-version 1` where it reads the full object.

### Changed: the template for new QA review agents lets an agent write its own report file and say when it cannot (issue 465)

- An agent built from the template writes the report file its prompt names. With fixes off it still changes nothing else.
- An agent that cannot deliver that report starts its reply with `[REPORT-NOT-DELIVERED]`. No caller checks or retries a delivery.
- The two shipped review agents, `rf-qa` and `rf-qa-qualitative`, are **not** changed and still say "do not modify any files".
- To get the new template, run `superclaude update`: a plain `superclaude install` keeps existing template files.

### Removed: the reflection and self-correction modules (issue 1776)

- This removes public code and belongs in version 7.0.0.
- `superclaude.execution` no longer has the `reflection` and `self_correction` modules, their exports, or the three helpers `intelligent_execute`, `quick_execute` and `safe_execute`.
- The task runner stays: `ExecutionPlan`, `ParallelExecutor`, `Task`, `TaskStatus` and `should_parallelize`.

### Changed: `superclaude reflect run` says which flags have no effect (issue 1764)

- `--depth`, `--promote` / `--no-promote`, `--reachability` / `--no-reachability` and `--max-fix-iterations` change nothing on the current review route, and it never promotes the task. A run now prints a note when you type one. The same holds for `--tmux` when no window can open and for `--tier2-fallback` with the stub transport. Behaviour and exit codes are unchanged.

### Changed: `superclaude reflect run --fix` says that it does nothing (issue 1764)

- The flag never fixed anything on the current review route, because no remediation plan is written there. It now prints a warning that nothing will be fixed, and the review runs as before. The exit code and the files written are unchanged.

### Changed: the guides say which codebase-memory-mcp entry the install step removes (issue 1766, part 09)

- The install step removes a user-scope `codebase-memory-mcp` entry by its shape, also one you added by hand. The guides and the install help text said it removes only what it can prove IronClaude wrote; they now state the rule. What the step does is unchanged.

### Changed: the AIRIS gateway setup is off until rebuilt against a reviewed version (issue 1766, part 04)

- Choosing the gateway in `superclaude mcp` now says the setup is off and downloads, writes and starts nothing. The command reports it as failed; other servers you chose are still installed. It asks for neither Docker nor curl.
- The menu no longer defaults to the gateway or calls it recommended.
- An install made earlier is left as it is. To stop it, run `docker compose down` in `~/.superclaude/airis-mcp-gateway/`.

### Changed: the installer says when it switches off the permission prompt (issue 1766, part 08)

- The default `skipDangerousModePermissionPrompt: true` is unchanged. A run that adds it now says that this switches off the safety question Claude Code asks before the mode that skips permission prompts, and how to get the question back: set it to `false` in your settings file, unless another settings file sets it to `true`. Deleting the key does not work, because the next run adds it again.

### Removed: the old top-level `agents/`, `commands/` and `skills/` folders (issue 1787)

- The repository root no longer holds its old copies of agents, commands and skills, or the root `.claude-plugin/plugin.json`. Loading the repository root itself as a Claude Code plugin no longer works; the maintained files are under `src/superclaude/`.
- `superclaude install-skill` no longer looks in a source checkout's root `skills/` folder.

### Changed: the installers share one copy step (issue 1766, part 11)

- The step that keeps your file, or saves a copy of it and replaces it, is now written once instead of five times in the installers. Nothing you can see changes.

### Added: offline secret scan in `/sc:auggie-review` (issue 1854)

- With the optional extra `secret-scan` installed (`kingfisher-secret-scanner` 1.7.5), the review scans the reviewed files offline, reports hits as security findings, and saves only masked copies of its inputs. A new command group `superclaude secret-scan` does the work.
- Without the extra the review works as before and its report says the scan was not run.
- The commit hook is unchanged. Results and limits: `docs/developer-guide/auggie-review-secret-scan.md`.

### Changed: Understand-Anything is no longer installed by default (issue 1766, part 13)

- The settings defaults no longer switch the Understand-Anything plugin on, so a fresh install neither writes its `enabledPlugins` entry nor installs it.
- Its pinned entry `understand-anything@ironclaude` (v2.10.6 at a fixed commit) stays in IronClaude's catalog. You can switch it on by hand: set `"understand-anything@ironclaude": true` under `enabledPlugins` in `~/.claude/settings.json` and run `superclaude install`; it is then installed at the pinned commit. For this the installer now also installs a catalog plugin that is not a default once you have switched it on; the default plugins behave as before.
- An entry already in your settings, `true` or `false`, is left as it is. A switched-on `understand-anything@ironclaude` is still moved to its pinned commit; an unpinned `understand-anything@understand-anything` is left as it is.
- The installer no longer adds the pinned copy beside an unpinned `understand-anything@understand-anything`. It never removes or switches off a copy you have.
- The guide `docs/getting-started/installation.md` names the commands that remove a copy.
- No separate issue asked for this plugin to be a default, so none is closed. The fresh-install check of part 03 for this plugin lapses.

### Removed: unused installer code (issue 1766, part 10)

- The unused session id check `validate_session_id` was removed from the hook installer. Nothing called it except its own test, and the hook scripts that put the session id into a file name check it themselves.
- The unused module `src/superclaude/cli/prompt_policy.py` was removed; its test now reads the policy file `src/superclaude/core/BASH_INSPECTION_POLICY.md` directly.
- The comment above the hook script list `_FRESHNESS_SCRIPTS` now says that the list holds every shipped hook script and that the name is historical.
- Nothing a user can see changes.

### Changed: the MCP installer reports the gateway and installed servers honestly, starts programs without a shell, and registers a server's key by reference (issue 1766, part 05)

- The gateway step of `superclaude mcp` now fails, with exit code 1, when the AIRIS gateway is not healthy or is not registered in the user's settings with the gateway's address and transport, and it says what is missing.
- A server shows as installed only when a server of exactly that name is registered; a server whose name merely contains it no longer counts.
- On macOS and Linux the installer starts outside programs directly, without a shell, so a search path or an alias that only the shell's start-up files add is no longer seen. On Windows commands still go through `cmd /c`.
- A server that needs a key (`tavily`, `morphllm-fast-apply`) is registered with a reference to its environment variable, for example `${TAVILY_API_KEY}`, and never with the key itself. The installer no longer asks for a key.
- When the variable is not set, a server that is not already registered and up to date is not registered, an older registration of it is kept, and the command ends with exit code 1; a dry run only reports this. So "Install all" without the keys ends with exit code 1 when a server that needs a key is not already registered and up to date; the other servers are still installed.
- Keep the variable exported wherever Claude Code starts: Claude Code reads it when it starts the server.
- An up-to-date registration that still holds a typed key is left alone until you export the variable, run `claude mcp remove <name>` and install the server again.
- On Windows the hint for a variable that is not set names the `cmd.exe` form (`set NAME=...`) and the PowerShell form (`$env:NAME = "..."`), not `export`.
- A server name with any character outside letters, digits, `_`, `.` and `-`, or one that does not start with a letter or digit, is never put into a command and counts as not registered.
- A dry run with the variable not set reports only what a real run would do; it no longer also says that it would re-register or run anything.
- (part 12) When an older registration is replaced, the line that names it ("Re-registering ...", and "Would re-register ..." in a dry run) now shows only the parts of that registration that the installer recognises. Anything the installer does not recognise in the older registration is shown as three stars (`***`). What stays readable: the program, when it is the installer's own or a short plain name (at most 20 characters, only letters, digits, `_`, `.` and `-`); a word that the installer's own registration also holds; the installer's own package (the part before the version of a word of its registration; the program and words that start with `-` are not packages), alone, with `latest`, or with a short plain version (at most 20 characters, starting with a digit, only letters, digits, `.`, `+` and `-`); a `${NAME}` reference (NAME made only of letters, digits and `_`), alone or after `name=` (name made only of letters, digits, `_` and `-`); and, for an http server, the address when it is the installer's own (otherwise only its scheme, host and port, and only for `http` or `https` with a host that is a plain name of at most 64 characters, only letters, digits, `.` and `-`, or an IPv6 address; the rest of that address is left out), a header name that is the installer's own or a short plain name (at most 20 characters, only letters, digits and `-`), and a header value that is the installer's own or such a `${NAME}` reference, alone or after the word `Bearer`. A package under another name is therefore shown as `***`. Known limit: the place and the form of a part decide, not its meaning. So a typed key that stands in one of these places and has the form described there is still shown, for example in place of the program name, of the version of the installer's own package, of the host of another address or of a header name.
- (part 12) A program name with any character outside letters, digits, `_`, `.` and `-`, or one that does not start with a letter or digit, is not run and counts as not available.

### Changed: `init-lite --scaffold` refuses links into `.claude/`, the codegraph step reuses its own download, and kept agents and templates that differ are named (issue 1766, part 07)

- `superclaude init-lite --scaffold` now refuses, with exit code 1 and before it writes anything, when the way to a scaffold file's folder passes through the project's `.claude/` folder (or the folder it links to) by a link, or the file finally points at `CLAUDE.md`, `.mcp.json` or a file under `.claude/`. It also refuses, with `--force` too, when a scaffold file resolves to, or inside, the place a link found under `.claude/` points at, and when a step of the way, `.claude/` or a folder under it cannot be read, or the links form a loop. A link's own target is not searched for further links. On a disk that ignores letter case, a link that spells `.claude` in other letter case was not tried and may not be refused.
- The codegraph step of the installer reuses the version folder it installed earlier when the program in it prints the pinned version, instead of downloading it again; a copy that prints another version is still downloaded again.
- A plain `superclaude install` now names the kept agents and templates that differ from the shipped files, as it already did for core files and commands.

### Fixed: `update`, `install --list` and `doctor` no longer crash or read the wrong folder (issue 1766, part 06)

- A step of `superclaude update` that fails on a file-system error (for example a read-only folder) is now reported as failed; the other steps still run and the command ends with exit code 1 instead of a traceback. `superclaude install-skill` reports such a failure the same way.
- `superclaude install --list --target <folder>` now counts the commands in that folder; a folder that does not exist shows none installed.
- `superclaude doctor` no longer crashes on a command file it cannot read (no permission, not UTF-8, broken link): the skills check fails and names the file. A `~/.claude/CLAUDE.md` that is not UTF-8 no longer crashes the codegraph check.
- Loading the command line no longer adds a folder to Python's import path.

### Changed: the browser download is pinned, and odd Orca output is no longer a crash (issue 1766, part 03)

- The browser download runs `playwright@1.66.1` instead of whatever version the registry serves that day.
- A program named `orca` or `orca-ide` whose answer to the installer's check has an odd `topics` value (not a list, or a list with entries that are not objects) or is nested too deeply to read no longer ends the Orca step in a traceback. Unless that list also holds an `orca-cli` entry, the program is treated as not being Orca. The issue watcher's own copy of this check now follows the same rule: an entry that is not an object is skipped instead of making it reject the whole list.

### Changed: `settings.json` is rewritten and backed up safely, and a linked hook script is saved first (sub-issue 1800 of issue 1766)

- A rewritten `~/.claude/settings.json` keeps its permission bits, whatever the system's default is; a `settings.json` the installer creates is private (mode 600).
- A `settings.json` that is a symbolic link stays a link and the file it points to is rewritten. A link that points to a read-only place now makes the step fail with a message instead of being replaced by a plain file.
- Settings backups (`settings.json.bak.<time>`) are private while they are written. A second backup in the same second gets `-2`, `-3` added to its name instead of replacing the first. A backup that cannot be made stops the write and is reported.
- A `settings.json` that is not valid UTF-8 is reported (`refusing to write`, `left untouched`) instead of ending in a traceback.
- The rules step prints the path of the settings backup it made.
- A hook script in `~/.claude/hooks/` that is a symbolic link has its differing file saved next to the link before `superclaude update` or `superclaude install --force` updates it. A dangling link is reported as failed and nothing is written through it.
- A copy saved before an overwrite (`<name>.bak.<time>`, for a command, rule, output-style, core, agent or template file and for a linked hook script) is created only when its name is free. When another installer run took the name in the same instant, the file is left as it is and reported as failed (for a linked hook script, with the file name and the error) instead of that run's copy being replaced. A saved copy is created private (mode 600) and ends with the mode of the file it was copied from.
- Earlier installs may have left `settings.json` and its backups readable by other users of the machine. The installer does not repair this; `chmod 600 ~/.claude/settings.json ~/.claude/settings.json.bak.*` does.
- Running the installer with `sudo` in the user's home is unsupported.
- The same backup change in the retention script of the ccsession skill reaches an existing installation with `superclaude update` or `superclaude install --force`, not with a plain `superclaude install`.
- Accepted limits: settings backups are never deleted, and two installers started in the same instant can pick the same backup name, in which case the second fails and can be run again.

### Changed: reinstalling a skill no longer deletes first (sub-issue 1799 of issue 1766)

- `superclaude install-skill` accepts only the name of a skill the package ships. A name such as `..`, `.`, an empty name, a name with a slash or a full path is answered with `Skill '<name>' not found` and nothing is changed.
- An installed skill that is a link or a plain file is refused with a message when `--force` is given, and a dangling link is always refused. The link, the file and the folder a link points to are left as they are; remove the entry yourself to install the shipped copy.
- A reinstall with `--force` copies the shipped skill next to the installed one and then swaps the two by rename, so a reinstall that fails leaves the old skill in place. If the old skill cannot be put back, the message names the folder that holds it.
- An older installed copy of a skill whose job a `/sc:` command has taken over is no longer deleted. The run names the copy and prints the command that removes it (`rm -r <path>`).
- A run in which every skill failed to install, or in which the package holds no skills, now ends as a failure instead of reporting success.
- Accepted limit: a process that is killed between the two renames leaves the old copy in a folder named `.install-*` inside the skills folder.

### Anthropic's skill-creator plugin installed by default (issue 1739)

- `skill-creator@claude-plugins-official` is now on in the settings defaults, so the next `superclaude install` or `superclaude update` installs it. Set `"skill-creator@claude-plugins-official": false` under `enabledPlugins` in `~/.claude/settings.json` to keep it off; a `false` you already set is kept.

### Fixed: both guards also see the program name `orca-ide` (issue 1853)

- The launch-level guard (`launch-level-guard.sh`) is bumped from version 6 to version 7. It and the worktree gate (`require-orca-worktree-agent.sh`) now treat the command word `orca-ide`, bare or at the end of a path, like `orca`: a command either script refuses under `orca` is refused under `orca-ide` too.
- Still not seen by either script: `orca-dev`, `orca.cmd` and a differently named link.
- Rollout step: a host whose guard still carries version 6 fails the claim's install preflight. **Hosts run `superclaude install --force` before the next claim.**

### Changed: the launch-level pre-push hook, changes for six open review findings of PR 1610 (issue 1622, refs only)

- The pre-push hook (`launch-level-pre-push.sh`) is bumped from version 5 to version 6. This change refs issue 1622 and does not claim to fix it as a whole; the stated residuals below stay open.
- Five changes in the hook and its claim script (`orca_worktree.py`): a symlinked excludes file is followed and hashed by its content, as git reads it; a backslash in an exclude path no longer makes the hook word unreadable (the file is read from standard input) so a clean push is no longer refused; an excludes path that ends in a newline is refused instead of being hashed from a stripped decoy path; a `shallow` file in the common git directory is refused; and the identity (inode, size, change time) of `.git/info/exclude`, of the global excludes file (for a link, of the link itself as well as the file it points to) and of the folder that holds each rule file is checked again after the ignore decision, so a file, link or folder swapped and restored while git decides is refused.
- New-branch change: a governed push of a new branch now reads the push remote's refs with `git ls-remote` (the hook's second argument is the push URL) and judges the branch against the commits that the remote itself reports, so a forged remote-tracking ref no longer hides a leak commit. The lookup runs once per push, the lookup address is checked against git's address rewriting (`url.<base>.insteadOf`), and a failing lookup refuses the push with its status. On github.com the lookup call alone carries the GitHub login helper, so git may run `/usr/bin/gh` for the login on that one call. The header promise "never over the network" no longer holds for a new-branch push, and arguments are no longer ignored for one.
- Stated residuals: a marker that exists only inside one git call (a `shallow` file toggled inside the history walk) is seen by no recheck point; a `shallow` file seen from a linked worktree is untested; ancestor folders above the folder of a rule file, and any folder above or link behind an exclude file's own link, are not rechecked; a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push; the remote's ref count may exceed the argument or record caps. A rule file at the top of the worktree also reacts to any entry added to or removed from the worktree root while the hook runs.
- Rollout step: no existing install is covered until a person claims again. A worktree that still has the version 5 hook reports it as stale at its next claim, with the exact command `rm <git-common-dir>/hooks/pre-push <git-common-dir>/hooks/pre-push.launch-level`; a person runs it and claims again, because the claim never deletes the files itself.

### Changed: the launch-level pre-push hook refuses a committed ignored file (issue 1169)

- The pre-push hook (`launch-level-pre-push.sh`) is bumped from version 4 to version 5. For a governed push it runs one new read-only check on the paths the push carries, with a cleared git environment, never over the network and writing no file. An ordinary actor, an unknown actor and a delete-only push still run no git.
- The check looks at the paths themselves against the ignore rules instead of parsing the shape of a `git add` command. A file staged by quoted separators, ANSI-C quoting, process substitution, intent-to-add, standard input feeding or plumbing commands is therefore refused as `L2-IGNORED`.
- There are three new refusal codes. `L2-IGNORED`: a pushed commit adds a path the ignore rules match. `L2-IGNORE-RULES`: the ignore rules cannot be proved equal to the pushed tips, or the push weakens them, so the rule files are checked too. `L2-PATHS-UNKNOWN`: the hook could not list or judge the pushed paths, so a push it cannot judge is refused.
- Rollout step: a worktree that still has the version 4 hook reports the hook as stale at its next claim, with the exact command `rm <git-common-dir>/hooks/pre-push <git-common-dir>/hooks/pre-push.launch-level`. A person runs that command and claims again; the claim never deletes the files itself.
- The claim also records, per worktree, the exclude files git reads besides the `.gitignore` files (`.git/info/exclude` and the global excludes file) in `<git-common-dir>/hooks/pre-push.launch-level.exclude-<key>`, and the hook refuses a push after they differ from that record or when no record exists (`L2-IGNORE-RULES`). A person who edits them re-claims, which records the new state. The hook also refuses a rule file that is in the index but missing from a pushed tip, checks again after the ignore decision that no rule file changed meanwhile, and switches off `info/grafts` for every git call.
- Version 5 protects a push only where the claim reports the hook as owned. A version 4 hook, a foreign hook, a missing hook, an ordinary or unknown actor and a push that skips hooks stay outside this protection.

### Changed: release testing runs the live-session tests itself (issue 1479)

- The Coder test workspace moves to the candidate's template version with no person step: `scripts/live-session.sh ready` reads the installed commit, runs `coder update --template-version` only when it differs from the staging head, and restarts the port forward when the paired Orca server stops answering. The template's active version is never changed.
- Live entries run in Orca terminal sessions through the same script (`setup`, `check`, `open`, `send`, `close`). A second line of an entry is typed with `send` only into a session release testing opened for that entry. `G01` Step 8 and `G17` Step 14 run in a shell, because they set the environment Claude starts with.
- One test issue per group now holds all its tiers (31 for the current catalogue), and the Tier C part runs on the test workspace after `LIVE ready`. A `[PERSON]` step is reported as not run, listed in `human_open`, and never holds the verdict.
- `G01` Step 13 and `G06` Step 5 run against local scratch repositories with a stand-in `gh`, so they need no person and no real repository. Row A5 Parts 2 and 3 switch the codegraph start hook off and save the tree hash right before the Part 3 session.

### Removed: the separate live test issues and the owner waiver route for live tests (issue 1479)

- The `GnnC` test issues (one per group with a Tier C step), the stand-in install for live parts, and the owner waiver that let a candidate pass without its live tests are gone. A candidate with no test workspace on the staging head leaves its live rows without a result.

### New: a fast release testing path that runs only the safety tests (issue 1550)

- `/sc:release-testing --fast` files, runs and counts only the catalogue rows whose safety column is yes.
- The mode is a hidden line on the candidate parent issue. A resumed run, `file-tests.sh rows` and `record.sh build` read it from there, so the same rows are filed, run and counted; a parent with no mode line is full. A mode that differs from the one asked for, or a fast parent that holds a non-safety row, stops with `REFUSE mode_conflict` before anything is written.
- `/sc:release-pipeline [--tests fast|full]` runs fast for a patch release and full for a minor or major release unless `--tests` says otherwise, stops when an open parent has the other mode, and its result block says which mode ran and why.

### Changed: `/sc:release` asks nothing and waits instead of stopping (issue 1469)

- There is no typed go. The commit it merges, tags and checks is the record commit that `record.sh check` prints; `release.sh merge` and `tag` no longer take `--go`, and `tag` reads its title from the release notes of that commit.
- Where it used to stop at a review hand-off, it waits in the background (`release.sh wait`, which reads the pull request with `branch-landed.sh`) for an approval or the release owner's merge, then carries on from `release.sh state`. It does so for the release pull request and for the merge-back.
- The typed publish, merge-back merge and issue-closing lines of the skill are now the `release.sh` subcommands `publish`, `back` and `close`. Each is safe to rerun. `close` fills `templates/result.md`, posts it once with its marker, reads it back, closes the open row issues as "not planned" and then the parent.

### Removed: the typed go and the review hand-offs of `/sc:release` (issue 1469)

- The go prompt, the declined or unanswered go, the separate `go merge-back` line, the go asked again before closing issues, `--go` with its `go_mismatch` stop, the `partial` result of a declined tag, and the review hand-off text that told a person to merge and run the command again.
- The tests that only pinned that wording, and the two tests of the closed review ledger of issue 1385 (they named tests that no longer exist).

### Changed: release testing runs without stops (issue 1471)

- A new script, `scripts/preflight.sh`, makes every check of the start in one call (origin and the public upstream, the three branch roles, `gh`, `jq`, the version, the merged prep pull request) and prints one line. It runs `release_prep.py` as the merged commit holds it, in a private checkout, and never the working tree's copy; `promote.sh` and the preflight share that one helper (`prep_at` in `common.sh`).
- Every issue, the parent included, is filed unassigned, and nothing is asked before filing.
- The session waits for a pull request in the background (`branch-landed.sh` of the closeout skill, plus the review decision) instead of asking a person to run it again, for the promotion and for each fix. `promote.sh` now refuses `checks_pending` when the checks had not finished, and keeps `checks_not_green` for a red check. A fix agent that ends with no pull request counts as a failed fix round.
- Each Medium finding is filed as its own issue without asking, and `record.sh post --follow-up` takes a comma-separated list of those issues. A PASS verdict posts GO with no question. The one stop for the owner left is the escalation after two failed fix rounds. The `next` of the result says in words that the release stage is next.

### Removed: the assignee question, `--team` and `file-tests.sh propose` of release testing (issue 1471)

- The assignee question and its table, the `--team` and `--assignees` options, the team file proposal, `file-tests.sh propose`, `templates/assignees.md`, the follow-up question of `record.sh build` and the go or no-go question are gone, with the tests that pinned them.

### Fixed: /sc:pr-submit no longer leaves a pull request as a draft forever (issue 1549)

- A run that ends at the round cap, or after a reviewer never answered, now marks the pull request ready once CI is clean and every thread is answered. The report and one pull request comment name the review that is missing, and, when it is the security review, the last commit Codex did review.
- A security review that has not answered yet is waited for with a fresh `--timeout` at the existing `--poll-interval`; when it still has not answered, the pull request is marked ready and the missing review is named, instead of holding it.
- A verified finding about lines the pull request did not change gets a reply and an issue that tracks it, and no longer holds the release. A finding on the pull request's own lines still holds, also at the cap.

### Changed: release prep picks the version by rule and every changelog heading carries a label (issue 1470)

- `scripts/release_prep.py propose` with no version now picks one version and prints the part it raised and why, in place of three candidates. X is given when something users type or set up stops working (a removed command, a removed skill users type, a removed or renamed flag, a removed MCP server, or a `Breaking:` heading) or when 20 or more headings under `[Unreleased]` are not `Fixed`; Y for anything added or any other heading that is not `Fixed`; Z for `Fixed:` headings only. The script reads only command, skill and agent names, so a removed flag or MCP server reaches X through its `Breaking:` heading and not through a `Removed:` heading. Numbers do not roll over, so 6.9.0 is followed by 6.10.0. A version typed after `/sc:release-prep` still works.
- Every `###` heading under `[Unreleased]` starts with one of five labels: `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`. `propose` names a heading that has none and picks no version while one exists, and `check` fails its `entries_kept` leg on it the same way.
- The rule file `changelog_maintenance.md` and the release page (Step 1) give the same rule and the same labels. The skill and the command now say the script picks the version, and three tests that pinned the old wording are removed.

### Changed: the iteration planning skill was stripped and finished

- `/sc:iteration-plan` keeps its flow and every script that replaces model work, and loses the machinery around them: the run lock and take-over, install fingerprints, receipts, per-wave hashes, quiet times, the worker guard hook, the review ledger rounds and fix maps, the seven-state apply journal, the watcher-readiness check and the publish wave. A run is now a plain log (`record.md`) and a small `state.json`; the one review has one re-check; `apply` keeps a plain `apply-log.tsv`.
- It gains card reuse (an issue that did not change keeps its card, so only new and changed issues get workers), the owner, feature and story handoff files (wave 8), `--refresh`, and the close call: after the board write the session runs `/sc:iteration-clickup` on the run folder and relays its result. The flags are `--config`, `--iteration`, `--resume`, `--refresh` and `--status`. The design page `docs/designs/sc-iteration-plan.md` is now a short page and the old design folder is deleted.

### New: a test runner script for `/sc:release-testing` (issue 1475)

- `scripts/run-test.sh` of the skill prints (`plan`) and runs (`run`) the scripted steps of one test row from the step file, captures each command's output and exit code, and writes the evidence file for `record.sh result` with the verdict left for the session. A group row runs in a throwaway HOME with the candidate installed; `docs/testing/release/e2e-install.sh` has a new `INSTALL` scenario for that install.

### Changed: /sc:release-prep makes its fixed edits and commits with a script (issue 1474)

- The new `scripts/release_prep_write.py` sets the version in the two version files, cuts the changelog, regenerates the retire data, and makes the prep commit and the docs commit. The prep skill now calls it, so the session writes only the release notes.

### Changed: release prep checks live in one copy, `scripts/release_prep.py` (issue 1473)

- `scripts/release_prep.py` has a new mode, `check [X.Y.Z] --at <commit> [--skip-tag]`. It reads the files of one commit with `git show` and runs the seven checks that need no base commit (the version files, `[Unreleased]`, the release section, the tag, the retire data and the notes page). With no version typed it reads the version from `pyproject.toml` at the commit. `--skip-tag` leaves out the tag check.
- `promote.sh` and `release.sh` call that mode and act on its last line, instead of keeping their own copies of those checks; the copies and the tests that only pinned them are removed. Promotion still refuses with `version_not_ready`, and release still stops with `PREP`; the `why` of that stop is now the name of the failing check (for example `notes`).
- The release gate now also runs the retire-data generator with `--check` (it writes nothing), and `promote.sh check` fetches the release tags through `release_prep.py`, so they land in the local `refs/tags`. Both scripts now need `uv`.
- The checker that runs is the candidate commit's own `scripts/release_prep.py`, run from a private detached checkout that is removed afterwards, so a later change in the working tree cannot run in its place. `GH_TOKEN` and `GITHUB_TOKEN` are withheld from it (its checks use git only). A candidate commit older than this mode has no `check --at`, so promoting or releasing it ends in `version_not_ready` or `PREP`.

### Changed: `/sc:iteration-clickup` is rebuilt small and now creates the items (issue 1360)

- `/sc:iteration-clickup` turns one approved iteration plan (made by `/sc:iteration-plan`) into ClickUp items. It reads the plan, the ClickUp list and the GitHub issues, writes a plain-English preview and waits. On the approver's exact line it creates one feature item per feature and one task item per person and feature (one assignee, the iteration's due date, the feature as parent), reads each one back and reports anything that did not read back as planned. It also settles the previous iteration's items only as approved: a comment, a comment then a close, or leave. Hand-made tasks are listed and changed only when their action id is in the line. It never deletes anything and never touches logged time. It is for a person or a coordinator on the person's recorded authorization, never a worker, and has no `--unattended` mode.
- The skill was rebuilt small. One driver script (`iterclick.py`) with the verbs `intake`, `read`, `derive`, `texts`, `preview`, `apply` and `resume`, and seven small library modules; the session writes the item text from a template. A plain record file is written before and after each create, so a rerun makes no duplicate and an uncertain create is never sent again silently (`--resend` names it). `apply --dry-run` lists every write it would make and sends none. The start forms are `--plan-run <dir> --iteration <id> [--previous <dir>|none]` and `--resume <run id>`; the planning skill's close calls the first one.
- Removed with the rebuild: the write journal, receipts and receipt import, the iteration key and shared index folder, the run lock and take-over, the API facts file and probe command, the text request to the planning skill's worker, the return contract file in the planning run, and the contract checks on the planning run's files. The first design document and its brainstorm folder are deleted, and `docs/designs/sc-iteration-clickup.md` is a short page. Script code went from 10,614 lines to about 2,900 and tests from about 29,000 lines to about 3,100 (fixtures included): one test per script behaviour, the Iteration 4 preview replay, and an end-to-end flow on a fake ClickUp.
- The command stays on the never-as-worker list of the worker contract and in the "Other commands" table of the routing guide.

### Changed: post-release starts its helper agents everywhere and leaves `.dev/` out of its change lists (issue 1477)

- The rule that stopped the reading helpers when any `.claude/agents` folder held a file is removed, so a post-release run in IronClaude starts its helpers when a workstream needs them.
- The additive diff command and `scripts/resolve.py drift` skip every path under `.dev/`, so working records no longer fill the change list or its counts.

## [6.5.0] - 2026-12-18

Minor release. Read the [6.5.0 release notes](docs/releases/v6.5.0.md).

### Removed: the `issue-judge-t1` and `issue-judge-t3` agents (issue 963)

- The two agents are deleted. The `/sc:issue --create` related-issue check now screens and judges at every depth with the one remaining Bash-free agent, `issue-judge-t2`. `superclaude install --force` removes an installed copy of either deleted agent only when it is byte-identical to the copy shipped in `v6.4.1`, and keeps and explains a copy you changed. The project's changelog rule counts a removed agent as a breaking change, which normally means a major version; the owner chose 6.5.0 for this release.

### Changed: `/sc:issue --create` reads, screens and judges every issue before it posts (issues 963 and 1050)

- The related-issue check no longer searches with 3, 5 or 8 keywords, reads the bodies of only the first 15, 30 or 45 hits, shortlists by shared words, or judges only 5, 10 or 15 candidates. `fetch_candidates.py` now reads every issue of the repo, open and closed (pull requests skipped), with one paginated read-only call and writes an index of one-line summaries. One Bash-free screen per index part names every issue that could be a Duplicate, Overlap, Related, Blocked by or Blocks (numbers only, so no issue text reaches the orchestrator from a screen). One judge per group of at most six flagged issues reads every body and rules on it, and `merge_related_issues.py` refuses unless every flagged issue has exactly one ruling. Every screen and judge is `issue-judge-t2` at quick, standard and deep.
- A Related ruling stays in the local `related-issues.md`; the posted issue body, the related comment and the printed output carry only Duplicate (stop), Overlap (asked), Blocked by and Blocks (a GitHub dependency). `scripts/candidate_overlap.py` and its test are removed, along with the search counts, the body-fetch caps and the judging budgets. The `## Unjudged` section and the `unjudged: #<M>` output line are gone because nothing is left unjudged. Three doc pages that still described the removed judges are corrected (issue 1050).

### Added: the outstanding-decision ledger and its commands on `superclaude asks` (issue 989)

- Every question an agent asks the owner is recorded in one append-only file per worktree (`<worktree>/.dev/decisions/<name>.jsonl`), mirrored byte for byte into a Coordinator folder, and shown to the coordinator only when the list changes or the person asks. Only the owner's own answer closes an entry. The format, the exit tokens and examples are in `docs/reference/decision-ledger.md`.
- New commands: `superclaude asks outstanding [--if-changed]` (the decisions not made yet), `answer` (the owner's chat words, accepted only from the coordinator's own transcript), `decided` (a Decide recommendation as an annotation), `repair` (an explicit repair of a damaged source file) and `retire-copy` (copy a worktree's sources to their mirrors and say whether they are equal). A damaged `asks.json` is renamed to `asks.json.invalid-<time>` and never overwritten.
- `scripts/worktree_cleanup.py` (`retire --apply` and `prune --apply`) copies the ledger and refuses to remove a worktree while a source and its mirror differ. The change watcher no longer emits decision kinds, so `outstanding --if-changed` is the only change-only decision display. The Pragmatic output style gains the decision-view exception.
- Not done in this release: the worker contract edits wait for the owner's go, and the dashboard answer path stays refused until the owner releases the flag.

### Added: a plain-language ask block, a checker, sweep fields and a warn-mode hook (issue 1298)

- A question for a person is now written as one ask block: a first line `DECISION NEEDED:` plus `Category`, `Context`, `Options`, `Recommend` and `Evidence` lines. `src/superclaude/cli/sweep/ask_format.py` defines and checks the block, and `superclaude asks check --stdin --source <source>` runs the check from the shell. A document a person decides on starts with an `## In plain words` section (`Background:`, `What each answer does:`, `Risks:`); the Pragmatic output style, six templates, the worker contract and the launch prompt carry the rule.
- The new hook `ask-format-check.sh` runs before `Bash`, `AskUserQuestion`, `Write` and `Edit` calls and at `Stop` and `SubagentStop`. It ships in `warn` mode, blocks nothing unless the owner switches `enforce` on, and fails open when `jq`, `superclaude` or the check is unavailable.
- The sweep now reads a whole `--question` (the old reader cut it at an inner quote), finds asks in `Write` and `Edit` records of files that start with `ask_format: 1`, and reports `source_path`, `quality`, `repairs` and `fields` for each ask. One-time effect: a pending dispatch row whose stored question the old reader had cut gets a different payload hash when the sweep first reads it again and is held once as a `conflict`.

### Fixed and changed: release, coordinator and workflow commands

- `/sc:release-prep` says a held draft in words and never repeats a command that pr-submit printed (issue 1448).
- `/sc:release` removes a finished release's merge-back checkout and asks the go again in its DONE step (issues 1431 and 1433).
- `/sc:release-testing` passes large values to `jq` through files and fixes gaps in its rehearsal runbook (issue 1423).
- The coordinator change watcher is seeded when settled workers or removed worktrees leave rows unread (pull request 1445), and the issue pipeline's worker brief documents one `worker_done` call that the launch guard accepts (pull request 1447).
- `remediate.py route` of `/sc:workflow` stops on a repeated blocker (issue 1414).
- The release install test `docs/testing/release/e2e-install.sh` sorts the shipped command names again after removing `.md`, so row A1 no longer prints `comm: file 2 is not in sorted order` and mistakes a shipped command such as `cleanup` for a retired one (issue 1536).
- The `gpt-6-astra` model is replaced by `gpt-6.3-astra`, which is first in Tier 0 of the ccsession model tiers (issue 1444).
- The `issue-watch` approvers list for the GFxAI repository is added under `.github/issue-watch-approvers/` (pull request 1441).
- `superclaude install --force` no longer copies Python bytecode caches (`__pycache__`, `.pyc`) into `~/.claude/skills`, so a second `update.sh` leaves the installed files unchanged apart from the `settings.json` backup (issue 1535).
- Internal only: old `.dev` folders archived (pull request 1440), reviewer-first pull request template research (issue 961), tests that close the release ledger gaps (issue 1416), and the 6.4.1 post-release docs (pull request 1422).

### Changed: release testing starts the Coder test template build

- `/sc:release-testing` now starts the Coder test template build for the promoted commit itself, once the commit is on the staging branch. The new `scripts/build-template.sh run` dispatches the staging template workflow of the Coder repository for that commit from your own session (no token is stored in this repository), reads that one run back and reports the new template version (`stg-<short sha>-...`). A build that already ran for the commit is reused and not started again. It never prints a command for you to run. (This answers GitHub issue 1432 of the fork, "Release-testing should start the Coder staging template build itself after it promotes a commit to staging".)
- The Coder repository, the workflow file and the branch it runs from are skill settings with defaults: `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF`. The command takes two new options, `--coder-repo <owner/repo>` and `--coder-workflow <file>`, to override the first two for one run; the public upstream project is refused as a Coder repository.
- A failed, timed out or unreadable build is reported and the release tests go on; the build never stops a run. The schedule of the Coder workflow stays as a backstop.
- The skill still never writes to the Coder repo except through that one dispatch. Tests use a fake `gh` and never dispatch a live build.

### Changed: release prep runs the docs update before the merge, with no tag needed

- `/sc:release-prep` (with the version typed) now makes the docs update itself, so the release docs and install scripts are current before the merge and no tag is needed. After the prep commit it runs `/sc:post-release` through its `DOCS_SYNC` setting, checks that the five prep files are byte for byte unchanged, and makes a second commit `docs(release): sync the docs of X.Y.Z`; the prep pull request carries both commits. It never prints a command for you to run for the docs. (This answers GitHub issue 1374 of the fork, "Release-prep should nest post-release so the release docs are updated before the merge, with no tag needed".)
- `/sc:post-release` gains a before-tag run: `--anchor <commit>` anchors the scan on a commit instead of a tag (it runs no install and commits nothing), `--since <commit>` sets where the delta starts, and `--protect <paths>` makes the listed files and folders read-only for the run. A new read-only `drift` route, `/sc:post-release drift --manifest <path> --head <ref>`, lists the files changed since the docs update. The plain run after a tag stays as the repair and keeps the anchor an earlier run stored.
- `/sc:release-testing` shows that drift list when it asks for go or no-go (a prompt, not a gate), and a fix pull request edits the doc it affects. A finished `/sc:release` run now ends with `next: none` and no longer names the post-release command.
- `scripts/release_prep.py` gains `check --docs`, the state `synced` and the `protect:` line, and the release-prep skill and command gain the stop codes `E-SYNC`, `E-PROTECT` and `E-DOCS-COMMIT`.
- `/sc:release-prep` now ends when its one pull request is open, green and clean, and prints no command for you to run; it is not run again after the merge, and its old after-the-merge step is removed. The check of the merged prep pull request (only the allowed release and docs files, and its merge commit is the commit to test) is now the first step of `/sc:release-testing`, which accepts any doc file that a commit of the pull request changed, outside the protected folders.

### `/sc:iteration-plan` increment I-2: the board write with read-back (wave 11)

- New verbs `apply` and `ready-check`. `apply` with no flag is a dry run (`apply-dry.md`); `apply --approved <id>` writes the approved rows of the write plan in the order of the design (board row, Iteration, ruled assignee removals, the owner, the trigger label, Pipeline, Status, and `approved` last for each story the watcher may start), journals every action in `apply-journal.tsv` (an intent row before each real call, and a result row that ends every action, so a row settled without a call has only its result row), reads each value back, applies the count rule and ends with exit 0, or exit 1 with `E-ITER-WRITE-FAILED` or `E-ITER-WRITE-DRIFT`. `ready-check` only reads: it lists each approved story the watcher would skip (`E-ITER-WATCH-NOT-READY`) and the stories left to a person.
- A value that is already set is never written over (the Iteration a `move` ruling names and a login an `assignee-remove` ruling names are the two exceptions). A closed issue is skipped, a repository the writer cannot write to is `restricted` and listed in `restricted-writes.md`, an interrupted write is settled by reading the value, never written twice. `approved` is written only by a guarded function (account, approval for the current plan hash, kind not dropped, conditions a to g), from the writer's account.
- The approval brief now says what a yes does: it lets `apply --approved` write the rows listed in the brief.
- Follow-ups of I-1 fixed: the selection rebuild reads `live/plan-facts.tsv`, `ruling approve` refuses a stale write plan, the map iteration check honours an explicit `include` ruling, the blocker check resolves a blocker by its repository URL, the apply wave checks that the plan is unchanged since the last live read, `status --final` takes the lock before it writes `result.md`, the board counts reach the escalations, and a later round no longer deletes the earlier round's live files.
- Tests: `test_apply.py`, `test_approved_guard.py`, `test_ready_check.py`, `test_wave_11_end.py`, the write cases of `test_release_order.py` and `test_never_overwrite.py`, the replay through waves 10 and 11 with its five negative cases, and the write path in `test_untrusted_sites.py`. The live write smoke test is opt-in and skipped by default; it needs the owner's yes and a throwaway item.

### New command: `/sc:iteration-plan` and the `sc-iteration-plan-protocol` skill (increment I-1, plan to the approval brief)

- `/sc:iteration-plan` plans the next iteration of a team from its GitHub issues. A driver script (`iterplan.py`) does every mechanical step, fixed-prompt workers (the new `iterplan-worker` agent) write one judgment card per issue and group the issues into themes, and a fresh reviewer checks the links and the plan against live GitHub on the shared review engine (`superclaude review`). The run ends with an approval brief for the team's approver. It is for a person or a coordinator, never a worker, and has no `--unattended` mode.
- This first increment builds waves 0 to 7 (intake, snapshot, cards, themes and dependencies, cross-issue analysis, selection, assignment, work map), the plan review, the live check, the write plan, the approval brief, `ruling approve` and the close with the `status` report and the nine-key result block. It writes nothing to GitHub: an approval records the go and changes no board. Waves 8 (handoff files), 11 (board write), 12 (publication) and the refresh are declared and report "wave <n> not built in this version", so a run ends `partial`.
- The worker agent can only `Read`, `Grep`, `Glob` and `Edit`, and a new `PreToolUse` guard (`iterplan-worker-guard.sh`) confines its `Edit` to the one stub file the driver wrote for it. The driver refuses to start a wave when the guard cannot run.
- The command is added to the never-as-worker list of the worker contract and to the "Other commands" table of the routing guide. Tests: `tests/commands/test_iteration_plan_command.py`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/iteration_plan/` (including an offline replay of an Iteration-4-shaped run and an opt-in live smoke test) and the guard tests in `tests/hooks/`.

### New command: `/sc:iteration-clickup` and the `sc-iteration-clickup-protocol` skill (increment C-1 with the C-0 read half, read only)

- `/sc:iteration-clickup` turns one approved iteration plan (made by `/sc:iteration-plan`) into a plain-English preview of the ClickUp items to create and the old items to settle. A driver script (`iterclick.py`) reads the team file, the planning run, the previous iteration's records, live ClickUp and live GitHub, works out the wanted items, the rollover review of the previous iteration and the hand-made tasks, has one guarded worker write two short text fields per item, checks that text, and ends with the preview, a return contract file for the planning run and a ten-key result block. It is for a person or a coordinator on the person's recorded authorization, never a worker, and has no `--unattended` mode.
- This release is read only. It is increment C-1 together with the C-0 read half (the read side of the ClickUp client, the API facts file and the recorded fixtures). The verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status` and `finish`, and the three start forms are `--plan-run <dir> --iteration <id>`, `--resume <run id>` and `--status <run id>`. Nothing is written to ClickUp: the tests record every request the fake ClickUp makes and fail on any `POST`, `PUT` or `DELETE`. An approval line, or any ruling but the iteration key, is answered with "not built in this version" and nothing is recorded. The write halves and the pushes are later increments: the C-0 write half (the one scratch task and its delete), C-2 (the push), C-3 (the rollover and hand-made writes) and C-4 (the nested call from the planning skill).
- Two things are stated, not proven. The live read probe of C-0 was never run, so the `get_list` and `get_task` rows of the API facts file stay unverified and the preview lists the five pending read pairs as findings. The planning skill's `worker` verb does not yet take the arguments that this skill asks of it (a step name, a caller run folder and an end mode), so the text step is tested only against a stand-in driver and a real run can stop there with `E-CLK-WORKER-STALLED`; the planning side has to add them.
- The command is added to the never-as-worker list of the worker contract and to the "Other commands" table of the routing guide. The design is `docs/designs/sc-iteration-clickup.md` (with the personal names and the real ids left out). Tests: `tests/commands/test_iteration_clickup_command.py`, `tests/skills/test_iteration_clickup_protocol.py`, `tests/skills/test_iteration_clickup_return_contract.py` and `tests/skills/iteration_clickup/` (including the offline replays of Iteration 3 and 4, the no-write guard and the token guard). The two skills' test folders now run together in one pytest call, because the test loader keeps the two `lib` packages (both are called `lib`) apart.

### Changed: Ponytail is off by default (issue 1252)

- The shipped user settings now set `PONYTAIL_DEFAULT_MODE` to `off` instead of `lite`. `ponytail@ironclaude` stays enabled at its pin (v5.4.0), so its `/ponytail` command and `ponytail-*` skills stay installed. With the default `off`, a startup, resume or clear session start sends no Ponytail rules, and a subagent start sends none until you turn Ponytail on with `/ponytail <level>` in that project directory; after that, a compact sends the rules again.
- To use Ponytail, type `/ponytail lite` (or `/ponytail full` or `/ponytail ultra`) in a session. Setting `"ponytail@ironclaude": false` still turns off the whole plugin; the default only sets the level a new session starts in.
- Existing workspaces keep the value they have, `lite` included: the installer adds `PONYTAIL_DEFAULT_MODE` only when it is missing. To move to `off`, back up `~/.claude/settings.json` and set the value yourself; the steps are in the "Existing workspaces" paragraph of the Ponytail section in [docs/getting-started/installation.md](docs/getting-started/installation.md).

### Fixed: `superclaude install` no longer prints a traceback when `~/.claude` is read-only (issue 1534)

- A step that cannot create or write its folder (commands, agents, skills, the ccsession wiring, hooks, templates, user setup) is now reported as a failed step with the operating-system message, for example `❌ install_commands failed: [Errno 13] Permission denied: ...`, and the later steps still run. The command exits 1 and prints no traceback. Other errors still surface as before. `superclaude update` is not changed.

## [6.4.1] - 2026-12-16

Patch release. Read the [6.4.1 release notes](docs/releases/v6.4.1.md).

### Fixed: /sc:release-prep conformance repairs (issue 1387)

- `/sc:release-prep` now fails closed when a git read fails, checks nine legs (the new scope leg reads the index) and gives every stop a code; with no version typed after the merge it prints the version and pull request number to check and stops.

## [6.4.0] - 2026-12-15

Seven new slash commands for running a release and the work around it (`/sc:release-prep`, `/sc:release-testing`, `/sc:release`, `/sc:coordinator`, `/sc:closeout`, `/sc:worktrees`, `/sc:spec-panel-stoprule`), four `superclaude` command groups (`asks`, `contract`, `estimate`, `engine`) and six new agents. Nine agents are removed, and `/sc:post-release` stops writing hand-test guides and now answers its git questions from a script. Read the [6.4.0 release notes](docs/releases/v6.4.0.md) for the full list and the upgrade steps. No 6.2.0 or 6.3.0 was tagged: this release carries the 6.3.0 work and follows 6.1.0. The project's changelog rule counts a removed agent as a breaking change, which normally means a major version; the owner chose 6.4.0 for this release.

### Changed: /sc:post-release reads its git answers from a script, leaves an honest run status and is never a worker (issue 1386)

- A new helper, `scripts/resolve.py` in the skill folder, answers the git questions the skill text used to describe by hand: `tag` (is the local tag the published tag), `lineage` (is the tag on the default branch, read live from origin), `baseline` (which earlier manifest this run builds on), and `stub` and `finish` (the two output files). Each call prints one `RESOLVE <subcommand> <WORD> key=value ...` line, and the run acts on that word and never re-derives it by hand.
- A local tag that points at a different commit than origin's now stops the run before any scan or write, with both commits named. The run never moves, retargets or deletes the tag.
- The report and the manifest are created as `incomplete` stubs right after Wave 2 and are marked `complete` only by `finish`, the last write of the run. A run that stops half way leaves a stub that is never taken as a baseline. A rerun of a finished version writes a `.new` pair beside the finished pair and swaps it in only at `finish`.
- The manifest is now `schema_version` 2 and has `status` (`incomplete` or `complete`) and `lineage` (`passed`, `failed` or `unverified`). A schema 1 manifest with no status still counts as complete. A complete manifest that records a red install or open gaps is still a valid baseline.
- Baselines are ordered by version number, with a prerelease such as `v6.2.0-rc.1` below its release. Two manifests with one tag are resolved by the later `generated_at`, then by path. The run says how many commits its checkout is behind the default branch, because newer manifests may be missing.
- `/sc:post-release` joins the never-as-worker list: it is a person-run command that writes docs and may open a pull request, and it has no `--unattended` mode. The command file now has STOP rules (no version, an unknown flag, a repeated flag, a flag with no value) and Boundaries that match the skill.
- The skill gains a files table, skill-wide sections after the waves, a complete error table, a pull request guardrail that names the target repository on every command, and a read-only scanner profile (`Read, Grep, Glob`) with the main run saving each returned inventory.

### New command: `/sc:release-testing` and the `sc-release-testing-protocol` skill (issue 1267)

- `/sc:release-testing [--commit <sha>] [--team <path>]` is the owner's "promote now" for a release candidate. On the repository that `origin` points at it puts one development commit on the staging branch through a pull request pinned to that commit, opens one candidate parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts each result as evidence on its issue, turns each Blocking failure into a bug issue and a fix pull request into staging (at most 2 fix cycles, 3 passes), then builds the Release Candidate Record and its verdict, asks the owner for go or no-go in chat, posts the record and runs the one check that `/sc:release` runs. `--commit` is 7 to 40 hex digits and defaults to the tip of the development branch; `--team` names the team file (or its pointer file) that proposes who each issue is assigned to. The open candidate parent issue is the only lock and the only state, so running the command again resumes an interrupted run. The one question asked before anything is filed is who each issue is assigned to. The command is for a person or the orchestrator and is never run as a worker.
- Three scripts do the writes, each reading GitHub before it writes and taking the three role values as arguments (they type no branch name and never read the identity file): `scripts/promote.sh` (`check`, `run`, `merge`), `scripts/file-tests.sh` (`propose`, `open`, `rows`) and `scripts/record.sh` (`result`, `build`, `post`, `check`). The skill reads the identity file only in its Wave 0. The test catalogue, the issue bodies and the record are templates in the skill folder.
- It does not merge by hand, approve a pull request, run a `human` row, waive a `safety` row, write to the Coder repo or type a verdict, and it does not build the identity file, the staging branch or the Coder test template: those are separate items.
- Carried change to `/sc:issue --prepare` (shipped in the separate pull request 1328): `issue_prepare.py` gains `--assignee`, `--no-assign`, `--no-label`, `--complexity`, `--priority` and `--iteration current`, and its call cap goes from 20 to 30.
- The design is `docs/designs/sc-release-testing.md`. The command is on the never-as-worker list.

### Breaking: /sc:post-release no longer writes hand-test guides

- Workstreams D and E (the human-run test guides for users and for system operators) are no longer written, and the two guide templates are removed. Release-testing owns the pre-tag test set now. Guide folders written by earlier runs stay where they are as history. `/sc:post-release` now has three workstreams: user docs, technical docs, and install and deploy scripts.
- A tag is matched by its exact name, and a missing tag stops the run. The route that let a person confirm a run before the tag existed is removed.
- The additive baseline is the last post-released tag, which is the tag recorded in the previous manifest.

### New command: /sc:release-prep and the sc-release-prep-protocol skill (issue 1321)

- `/sc:release-prep [X.Y.Z] [--pr <n>]` runs the prep phase of a release in a fixed order (version, changelog, release notes, retire data), runs an early check before it commits, opens the prep pull request through `/sc:pr-submit --monitor 3` and stops at the owner's hand merge. With no version it only proposes one and writes nothing; run it again after the merge to get the commit to test.
- The read-only script `scripts/release_prep.py` has the subcommands `propose` and `check`, and ends every call with one `RELEASE_PREP <WORD> ... next: <text>` line.
- The command is for a person and is never a worker: it joins the never-as-worker list in the worker contract, and the routing guide, the user guide and the developer guide name it.

### New command: /sc:release and the sc-release-protocol skill (issue 1269)

- `/sc:release <X.Y.Z> [--check]` takes a tested staging commit to a published release: it reads where the last run stopped, checks the record, the ancestry, the prep data and the CI checks, opens the release pull request through `/sc:pr-submit --monitor 3 --frozen-head`, stops at the owner's hand merge, asks for one go (`go release X.Y.Z at <sha8>`), then tags the merge commit, publishes the GitHub release and settles the merge-back. `--check` only reads.
- The script `scripts/release.sh` has the subcommands `state`, `open`, `before`, `merge` and `tag` and eight stop codes. The merge is one pinned merge-commit command, the tag is created, compared, pushed and proved in that order, and a merge that is not a two-parent merge of the tested head is never tagged.
- The command is for a person and is never a worker: it joins the never-as-worker list in the worker contract, and the routing guide and the user guide name it.

### ccsession: Muse Ember 1.1 joins Tier 4 (issue 523)

- The ccsession model data (`ccsession-models.json`) is now version `2026-12-10.1`. Tier 4 resolves as GPT-6 Luna, Muse Ember 1.1, Claude Haiku 5.5, Grok 4.7, in that order, and `muse-ember-1.1` is added to the picker list (after `glm-5.4`), the 1M context list and the display names ("Muse Ember 1.1"). The review tier data (`review-tiers.default.json`) is version 1.4.0 with the same Tier 4 list and a name and class for the new id. Its `review-seat-5c` seat, the default review panel's third reviewer, still names `muse-ember-1.0` and is not changed. The tests, the packaged golden fixture and the docs that name Tier 4 follow.
- Ember is slot `T4Model04` and sits second in the Tier 4 slot list, so the slot numbers read out of order. ccsession orders a tier by the slot names in the list, not by slot number.
- Coder dependency: `T4Model04` and `T4Model04_WINDOW=1000000` must exist in the workspace env file before this reaches master, because ccsession downloads the model data from master at launch and a workspace without `T4Model04` stops tier-mode launches with a message naming the missing slot. The slot is live in the central defaults, but on 2026-12-10 it still names `muse-ember-1.0`, not `muse-ember-1.1`. The model id comes from the slot, so a workspace still on 1.0 keeps working and starts Ember 1.0 in Tier 4 (the picker still shows it as "Muse Ember 1.0"), while `ccsession --model muse-ember-1.1` already launches 1.1 by name with the 1M window, until a Coder release sets `T4Model04=muse-ember-1.1` and adds `muse-ember-1.1` to `CCSESSION_MODEL_ORDER`. That change is in the Coder repository and is not part of this pull request. Tier 2 and Tier 4 windows stay 500000.
- Known limit: a tier request that cannot use Luna falls back to Ember first, but a request that names `claude-gw-muse-ember-1.1` has no backup, because Ember's own 1,000,000 window is above every other Tier 4 slot.

### MODEL-TIERS.md moves to Artificial Analysis Intelligence Index v5.0.2

- Scores and prices in `MODEL-TIERS.md` were re-read from the Artificial Analysis pages on 2026-12-09 (Muse Ember 1.1: 2026-12-10): Intelligence, HLE-Diamond, Terminal-Bench 4.0, the three token prices and the dollars-per-task figure.
- Rows were added for Muse Ember 1.1 (Tier 4, 41 on v5.0.2, $0.07 / $0.002 / $0.35), Muse Ember 1.0 (Candidate, not placed), GPT-6.2 Sol and GPT-6.2 Astra. The two GPT-6.2 models are listed as Candidate (not placed) and no tier uses them. Muse Ember 1.1's Terminal-Bench 4.0 cell is n/a because its Artificial Analysis page shows no such line; Meta's 4.1-AA figure (54.0) is in the footnote.
- 5 models were not found on v5.0.2 and stay in a separate table with their v4.3.2 numbers: GPT-5.6 Sol, Claude Opus 4.8, Claude Opus 4.7, Claude Haiku 4.5 (reasoning) and DeepSeek V4.1 Flash.
- v4.3.2 and v5.0.2 numbers are not comparable: Artificial Analysis publishes no conversion between the two versions, so none was applied.
- This edit changes no tier. Sentences of the owner's rationale that the new scores make false were left as written and are listed in the pull request description.

### New command-line group: `superclaude asks` relays open asks from worker terminals (issue 980, pull request #1111)

- `superclaude asks` finds the questions a worker session has left open and relays them so that each reaches the coordinator or the owner. An ask has one of three shapes: a line that starts exactly `DECISION NEEDED:` in the worker's last reply, an `AskUserQuestion` call with no answer, or an `orca orchestration ask` call with no answer. `asks relay --check` is the precheck and `asks relay --send` relays each unrelayed ask once (`--ledger` names the ask ledger file and `--run` the Orca Run to scan).
- `asks install-net --workspace <selector>` creates the recurring Orca automation that runs the relay when it is absent (it needs the owner's go in chat first, and `--dry-run` prints the Orca command and creates nothing). `asks net-status` says whether the automation exists and when the last complete scan was, and exits 1 on a lapse.

### New command-line group: `superclaude contract` keeps each worker's return contract (issue 954)

- `superclaude contract keep --dispatch <id> --run <id> --from <path>` copies a worker's `return-contract.yaml` and a receipt into `.dev/run-contracts/<dispatch id>/` of the coordinator checkout (`--root` names that checkout; always pass it), so the sweep can still read the contract after the worker's worktree is removed. `--task` records the Orca task id in the receipt.
- `contract keep --check` is a read-only gate for the coordinator: it exits 0 only when the kept copy and its receipt are sound, and the coordinator runs it before removing the worktree. A pass is necessary and not sufficient for the sweep to accept the copy.

### New command-line group: `superclaude estimate` builds the evidence behind the claim estimate (issue 721, pull request #1181)

- `superclaude estimate` builds and reads the evidence behind the claim estimate. Its seven subcommands are `survey`, `acquire`, `build-dataset`, `rebuild`, `table`, `build-table` and `collect`.
- The claim (`/sc:issue --claim`, step 4b) now takes its `Effort estimate:` from a reference table built with these tools. At phase 3, set on 3 December 2026, the figure is the class median (p50) when the class has at least 3 records (the floor); when it has fewer, the lookup tries the coarser key first, and only then uses the worker's breakdown total. The `issue-estimator` agent writes the breakdown.

### New command-line group: `superclaude engine` runs the sweep engine's periodic modules (issues 1210, 1324 and 1347)

- `superclaude engine tick --root <checkout> [--module <name>]` runs every module that is due once, under a lock it does not wait for, in a worker process that starts in `/` and gets the checkout only through `--root`. It prints one JSON object whose `status` is `skipped_overlap` (another tick holds the lock), `nothing_due` or `ran`. It exits 0 also when a module's own attempt failed, 2 for a usage error (a `--module` name that is not a tick module, such as `asks`) and 1 only when the controller itself fails. `--module` also runs the modules the named one needs.
- `superclaude engine status [--root <checkout>] [--json]` writes nothing and takes no lock: for each module it shows the trigger, the cadence, the last record and, for tick modules, the health (unhealthy when the last complete scan is missing or older than 600 s).
- The modules are `sweep` (due every 300 s), `coord_watch` (the change watcher; it needs `sweep`, so it runs in each tick where the sweep ran, and sends at most one `[SWEEP-CHANGE]` wake, with the fixed sender name `coord-watch`, to the Orca Run whose objective starts with `COORD-<RepoName>`) and `asks` (declared, started by its own Orca automation and never by the tick). Nothing in the package starts the tick: you or your admin must install a cron line that runs `superclaude engine tick --root <checkout>` (the line is not installed by `superclaude install`). The developer guide `docs/developer-guide/sweep-engine.md` and the runbook `docs/developer-guide/sweep-engine-runbook.md` describe the module contract, the state files and the cron line.

### Changed: `superclaude sweep`, `asks` and `issue-watch` (issues 1142, 1263, 1285, 1347, 1062, 1105 and 753)

- `sweep`: with no Run bound and no `--run`, the sweep takes its Run ids from the Run ledger and now leaves out a Run idle for more than 7 days (a Run kept because of a live worktree or added by a hook stays; the report header counts the ones left out). A transcript up to 4 MiB is read whole (it was 256 KiB) and a larger one is read backward in 1 MiB steps until a step holds a person's reply, up to 32 MiB, so a short session is no longer reported as "ask coverage unknown".
- `sweep`: a transcript with a cut tail and no person's reply that is idle past the sweep window and is not matched to an Orca worker is left out of ask coverage. The JSON report lists those row ids in `ask_coverage.excluded_rows`, and they never make `ask_coverage.complete` false. When a scan gives the same fingerprint as the last published report pair, that pair is under 30 minutes old and its report is still on disk, the engine tick writes no new pair and rewrites `latest.json` in place.
- `asks`: with no `--run`, the relay scans and sends to the Run bound to the terminal, else to the one Run whose objective starts with `COORD-<repo>`; with none or several, nothing is sent. A new ask resolution, `coverage_excluded`, records a session that was left out of ask coverage by that rule.
- `issue-watch`: the watcher makes its own Orca operation id before its first launch call and records it. The launch account now approves through its maintain or admin role when `approver_roles` is on, unless `approval_launch_account_allowed` is set to `false` (it defaults to `true`; both keys are new since 6.1.0). `issue-watch status` shows the latest discovery count and the skip counts by reason, with one evidence word.

### New command: `/sc:coordinator` and the `sc-coordinator-protocol` skill (issue 782)

- `/sc:coordinator` opens the long-running session of one project: it is meant to plan the work, create one Orca Task per unit of work, start one worker per Task and read each worker's report. It takes no flags and is for a person, or for a coordinator session that a script started on the person's recorded authorization. It is on the never-as-worker list.
- Only the first of its ten waves is built. Wave 0 reads the orchestration guide of the Orca version that is running and stops without starting any worker when it cannot be read. The other wave bodies arrive with later items.

### New command: `/sc:spec-panel-stoprule` and the `sc-spec-panel-stoprule-protocol` skill (issue 877)

- `/sc:spec-panel-stoprule` is an experimental variant of `/sc:spec-panel` whose review loop ends on a computed verdict. It takes `--mode`, `--experts`, `--focus`, `--iterations`, `--format` and `--re-review <prior-findings-file> --baseline <saved-copy>`, and `--unattended` with `--report-dir <dir>`. It stops with `E-SKILL-MISSING` when its skill is missing and never runs the plain `/sc:spec-panel` loop under this name. The `finding-grader` agent grades each review claim blind.

### `/sc:git` is a short command over a skill, and `/sc:implement` gets `--commit-tasks` (issue 326, pull request #912)

- `/sc:git` now runs `status`, `add`, `commit`, `branch` and `submodule` through the new `sc-git-protocol` skill. A write runs only on a line the person types; `/sc:git` never pushes, pulls, merges or opens a pull request. `merge` and `--interactive` are removed, branch cleanup points to `/sc:worktrees`, and pull requests stay with `/sc:pr-submit`. The submodule operations are `status`, `update` (the one step that uses the network) and `commit-pointer`.
- `/sc:implement --commit-tasks` is opt-in: it commits each finished task or batch on the current branch, one commit per boundary, and only when the person types the flag in the option prefix of the `/sc:implement` message.

### `/sc:implement --unattended`: a worker mode with a plan-review gate (issue 733)

- `/sc:implement --unattended --report-dir <dir> --plan-review <report> <plan>` runs with no person present and ends by writing one worker contract, `<report-dir>/return-contract.yaml`, whose `worker_status` is computed from the ledger. It refuses to start without the final report of the review panel on that plan with verdict PASS and no blocking finding, bound to the plan's current text (`E-PLAN-NOT-REVIEWED`); `--plan-only` runs every start check and builds nothing, and `--waive-plan-review` is for the coordinator after the owner approved a waiver for that issue. `--report-dir`, `--plan-review`, `--plan-only` and `--waive-plan-review` are refused without `--unattended`.
- It takes one existing file as its source (an inline prompt is refused with `E-NO-SOURCE`) and does no outward action: no commit, push, merge, pull request, GitHub write or staging. The new helper `scripts/unattended_report.py` (`parse`, `check-dir`, `gate`, `write`) and the on-demand `refs/unattended.md` are in the `sc-implement-protocol` skill folder.

### `/sc:issue`: `--prepare`, a claim stops while a blocker is open, and a feature claim must brainstorm and design (issues 773 and 1083; pull requests #850 for the blocker stop, #1203 and #1236 for `--prepare`, #1107 for the route floor)

- `--prepare`, with `--prepare-status` and `--prepare-level`, makes the four setup writes for an issue: assign it, apply the watcher's trigger label, set the Project Status and set the Project Pipeline. It never sets `Approved` and records no grant row. A claim with `--prepare` and no `--pipeline` runs at level `none`.
- `--claim` reads the issue's GitHub "blocked by" links first and stops with `E-BLOCKED`, naming each open blocker, before anything is assigned or posted. A list it cannot read lets the claim go on, and the final output says the check could not run.
- A feature claim whose next steps skip brainstorm and design is refused (`superclaude issue-pipeline route-floor check`; nothing is written). A claim made with `--stage` is unchanged.

### `/sc:pr-submit`: four repair rounds by default, at most six (issue 1102, pull request #1202)

- `--max-rounds` now defaults to 4 and accepts up to 6; 7 is rejected with "--max-rounds hard cap is 6". The monitor levels (0 to 3, default 3), the halt gate, zero-budget mode and the one-round limit for an oversized pull request are unchanged.

### `/sc:pr-submit`: the draft merge guard holds to one final decision, `--frozen-head` and `--worktree` (issues 1047, 1366 and 1276)

- The merge guard (`--merge-guard draft`, the default, at `--monitor 3`) now holds a pull request as a draft from create or attach until one final decision, where it used to release it after each fix push. A pull request the run creates is opened as a draft and one it attaches to with `--pr <N>` is made a draft first, before the plan gate. No fix cycle, push, reply or re-trigger makes it ready. The pull request is marked ready once, at the final decision, after every review and check on the final head is answered and no review thread is left unanswered; a bot review thread opened after the code review holds the release. After that call the run keeps watching: a new finding, a moved head or an armed auto-merge puts the pull request back to a draft. A pull request that was already a draft is treated as human-owned and never made ready by the run, and every other exit leaves it a draft and prints `merge_guard: held` with the `gh pr ready` command.
- `--frozen-head` is for a pull request whose head must not change (a promotion or release pull request). It caps the effective `--monitor` at 1, forces `--conflict-max-tier` to 0 and skips the plan gate; the run still polls both reviewers and verifies findings, but never edits, commits, pushes, replies, resolves, re-triggers a reviewer or toggles the draft state.
- `--worktree <path>` lets a coordinator run the command for a branch that is checked out in another worktree of the same repository: every git step, validation command, the plan gate and the script starts act on that folder, and the head check still halts with `pr_head_mismatch`. A path that is not a worktree of the same repository halts with `worktree_invalid` and nothing is touched. Type `--frozen-head` and `--worktree` again with `--resume`.

### Review loops: the cap is 3 fix cycles (4 reviews) (issues 733 and 1350)

- The rule every review loop follows (review, fix, re-review) now runs at most 3 fix cycles (4 reviews) and then goes to the user with the open blocking findings; it was 2 fix cycles (3 reviews). The rule sits in `output-styles/pragmatic.md` and in `rf-qa` and `rf-qa-qualitative`, and the `/sc:spec-panel-stoprule` script (`--cap` defaults to 4), the `/sc:implement` plan-review check in unattended mode and the coordinator's automatic fix cycle follow it.
- `superclaude review merge --cap` now defaults to 4 (it was 3), `--round` is documented as 1 to 4, and merging a round past the cap is refused. Loops that enforce their own cap in code keep it: `/sc:workflow` remediation (2 fix cycles) and `/sc:release-testing` (2 fix cycles, 3 passes).
- `/sc:workflow` Wave 4R regenerates a plan only after its first review (issue 1319). Every later review with blocking findings is repaired surgically, whatever the counts, for at most 2 fix cycles, a regeneration counting as one. Once no blocking finding is open, a plan with Medium findings gets one Medium-only pass and one final review, both outside that cap; Note findings are never repaired.

### `/sc:reflect`: the panel is the default Tier 2 engine (issue 1007, pull request #1110)

- `--t2-engine` takes `legacy`, `shadow` or `panel` and now defaults to `panel`. `--t2-engine legacy` is the opt-out and never calls the panel code. The flag is read only when the final tier is 2.

### Six agents added; every agent file states its model (issues 721, 877, 624, 963 and 916)

- New agents: `finding-grader` (blind grader of the `/sc:spec-panel-stoprule` review loop), `issue-estimator` (the estimate agent of `/sc:issue` claim; read-only on code), `issue-judge-t1`, `issue-judge-t2` and `issue-judge-t3` (rule on the related issues that `/sc:issue --create` shortlists, at deep, standard and quick depth; they have no shell and no Write tool; pull request #967) and `workflow-reviser` (the restricted reviser of `/sc:workflow` Wave 4R; Read, Edit, Grep and Glob only; pull request #705). With the nine removals below, the install holds 45 agents.
- Every agent file now says which model it uses. The 32 agents that had no `model:` line say `model: inherit` (pull request #979), and the 12 agents that said `model: sonnet` say `model: claude-gw-tier1b` (pull request #1020).

### Installer settings: two startup-size keys, and the Playwright plugin is off by default (issues 769 and 764, pull requests #1160 and #778)

- `superclaude install` adds `skillListingBudgetFraction` (`0.006`) and `enableArtifact` (`false`) to `~/.claude/settings.json` when the key is absent, and never changes a value you set.
- The `playwright@claude-plugins-official` plugin is off by default. On a machine where earlier defaults had turned it on, the installer turns it off once and records that in `~/.claude/.superclaude-playwright-off`; if you turn it on again it stays on.

### TypeSafe plugin installed by default, pinned at v0.6.2 (issue 553, pull request #882)

- `typesafe@ironclaude` (the TypeSafe skill from `typesafe-ai/skills`, tag `v0.6.2`, pinned to commit `302eea662c54bca6730873fe245bec1d69ebc23d`) is installed with the other default plugins through the `ironclaude` marketplace. Set `"typesafe@ironclaude": false` under `enabledPlugins` to opt out.

### Worker Stop guard: a hook that logs each worker stop and can block it in enforce mode (issues 950 and 1305)

- `worker-stop-guard.sh` (version 3) is registered on the `Stop` event in `hooks.json`; releases up to 6.1.0 do not ship it. It acts only in a session with an Orca terminal handle whose newest `orca orchestration worker-list` row shows an open dispatch; any other outcome (no row, an Orca error, a timeout) is treated as unknown and the stop is allowed. It reads no transcript and sends no Orca message, and every exit status is 0.
- It has three modes: `off`, `log` (the default) and `enforce`. A mode file `~/.claude/state/worker-stop/mode` holding `off` wins, then the variable `SUPERCLAUDE_WORKER_STOP_GUARD`, then the file with `log` or `enforce`, else `log`; an invalid value is `log`, never `off` or `enforce`. Each stop in such a session appends one decision row to `decisions.jsonl` in that folder (a numbered series, the newest three files kept), and in `log` mode the row says whether `enforce` would have blocked (`would_block`).
- Only `enforce` blocks, with one fixed text that tells the worker to carry on for two low-risk steps (writing its own report, notes or result files inside its worktree, and read-only checks) and to use `ask` for anything else. It blocks at most twice per dispatch, and a stop whose decision row cannot be written is allowed. The guard ships in `log` mode; switching to `enforce` is the owner's step.

### Pragmatic output style: helpers get a helper-sized copy (issue 1273)

- The SubagentStart hook now sends helpers `output-styles/pragmatic-helper.md` (9,486 characters, limit 9,600) instead of the whole `pragmatic.md`: the whole style (36,122 characters at this tag) is over the 10,000 characters Claude Code allows in one hook string, so helpers never saw the work rules and some refused to save required Markdown files. `pragmatic-helper.md` is generated from the `helper:begin` and `helper:end` sections of `pragmatic.md` by `src/superclaude/cli/pragmatic_helper.py`, and `make sync-dev` and `make verify-sync` check it. `pragmatic.md` gains the paragraph saying that files you are told to save are tool inputs.

### Breaking: six more agents removed (IronClaude issue 1188)

- `business-panel-experts` is removed: it was a persona agent that no command or skill named. Its plugin copy under `plugins/superclaude/agents/` is removed too. The installer removes an unchanged installed copy through the retire step. The retire step removes only copies whose bytes match a released tag (v5.0.0, v6.0.0 or v6.1.0), so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
- `frontend-architect` is removed: it was a persona agent that no command or skill named. Its plugin copy is removed too, and the agents guide (`docs/user-guide/agents.md`) no longer documents it or lists it in its "Works Best With" lines, trigger table and combinations. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
- `learning-guide` is removed: it was a persona agent that no command or skill named. Its plugin copy is removed too, and the agents guide no longer documents it or lists it in its "Works Best With" lines, trigger table and combinations; `/sc:explain` now lists `socratic-mentor` as its primary agent. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
- `rf-analyst` is removed: it was an rf agent that no command or skill named. The Fix Cycles rule line pinned by a sha256 in `tests/audit/test_dnsp_all_agents_fail_bypass.py` now sits in `rf-qa` and `rf-qa-qualitative`, and the pin tests check those two files. The `rf-qa` text no longer names it, and where a quality gate in the workflow templates counted an analyst, its slot goes to `rf-qa` or `rf-qa-qualitative` and the agent counts still add up. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
- `rf-assembler` is removed: it was an rf agent that no command or skill named. The agent, skill and report templates no longer name it. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand.
- `rf-task-researcher` is removed: it was an rf agent that no command or skill named, and it was the last agent with `memory: project`, so no agent carries it now. The templates no longer name it. The retire step handles it the same way as `business-panel-experts`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand. The dispositions page (`docs/developer-guide/agent-dispositions.md`) now marks all nine removed agents as removed.

### Breaking: three rf-* agents removed (IronClaude issue 572)

- `rf-task-executor` is removed: no command or skill used it. The installer removes an unchanged installed copy through the retire step. The retire step removes only copies whose bytes match a released tag (v5.0.0, v6.0.0 or v6.1.0), so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand. The teammate lists of `rf-assembler` and `rf-task-researcher` and the worker agent template no longer name it.
- `rf-task-builder` is removed: no command or skill named it. Its routing to the complex task template 02 (`02_mdtm_template_complex_task.md`) goes away with it. The retire step handles it the same way as `rf-task-executor`, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand. The teammate lists of `rf-task-researcher`, the worker and analysis agent templates, the skill template and the IronFlow naming example no longer name it, and `rf-task-researcher` is now the only agent with `memory: project`.
- `rf-team-lead` is removed: no command or skill spawned it. Its Fix Cycles rule line (pinned by a sha256 in `tests/audit/test_dnsp_all_agents_fail_bypass.py`) now sits verbatim in `rf-analyst`, `rf-qa` and `rf-qa-qualitative`, and the pin tests check those three files. The retire step handles it the same way as the other two, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand. The teammate lists of `rf-assembler` and `rf-task-researcher`, the worker and analysis agent templates and the report templates no longer name it as a coordinator.

### Issue templates: three tiers by complexity, rule 10 picks the tier, and four rewritten `/sc:issue` templates (issue 921)

- Rule 10 of the distributed `CLAUDE.md` now picks the issue template by tier, not by a count of decisions. The new core file `ISSUE-TIERS.md` carries the seven factors and the tier table from `docs/reference/complexity-framework.md` (None needs no template). Lite is `ISSUE-HANDOFF.md` or `ISSUE-BACKLOG.md` (both now hold the same Lite body with a Priority line, and keep their four headings); Standard is the new `ISSUE-STANDARD.md`; Full is the new `ISSUE-FULL.md` (an issue body plus the decision-cards comment, with a fill guide that keeps "Done when" inside the first 20,000 characters). Each ends with a neutral marker line (`issue-template: lite`, `standard`, `full`, `decision-cards`) and names no repository.
- The four `/sc:issue --create` templates are rewritten (tagged facts, a Re-check line for bugs, allowed files with a diff estimate, a stop-and-ask sentence, drawback and rollback, and a test plan whose first item fails without the change), and `refs/create.md` carries the matching Priority, Fix approach and Test plan wording. Both bug templates now start their commands with `/sc:troubleshoot`, ask for a failing test first, share a `Root Cause (from /sc:analyze)` section, add `Acceptance Criteria`, and no longer assume the repository in the Version line; the complex bug template lost its separate root-cause heading.
- `SKILL.md`, `commands/issue.md` and the pinned sentence in `tests/commands/test_issue_command.py` now say the same new thing about rule 10. New tests pin the markers, the repository-name and watcher-marker bans, the plan block and the tier text. Nothing reads the complexity score yet (issue 923 and its consumers), and the two unknown-value phrases (`Not known yet` and `N/A: <reason>`) stay as they were.
- Follow-up fixes after review of that change: `ISSUE-TIERS.md` now says what an area is for the Breadth factor; the `gh issue create` and `gh issue comment` commands in `ISSUE-TIERS.md` and in rule 10 now end with `--repo <owner/repo>`; the L2 sync and L4 lint gates and the guardrails clause of `ISSUE-FULL.md` are placeholders with a `N/A` option instead of this repository's `make` targets; and both bug templates now run `/sc:troubleshoot ... --fix` and pass the printed plan path to `/sc:implement`. The default simple-bug chain row now plans the same way. Refs #921

### ccsession: agent requests are served outside the role tier limit (#932)

- The shim now serves a request made for an agent (Claude Code marks every agent request with the header `x-claude-code-agent-id`) from any defined tier or named model, whatever the person's Coder role, so an agent file may name a tier such as `claude-gw-tier1b` that a Member cannot pick. The person's own requests, the `/model` picker and the start tier keep the role limit and still get HTTP 400 `... is not available to ...`. The header is not authentication: a person can also send it, which adds no exposure beyond an agent file naming the tier. The tier lists in `MODEL-TIERS.md` now give the Member tiers as 2, 2b, 3 and 4. The shim writes one log line when it serves an agent request outside the role. An agent that names a model one of the person's own tiers lists keeps that tier's failover list; tiers outside the role are used only for a model none of the person's tiers lists.

### /sc:issue: a claim carries the issue's acceptance criteria into the plan (issue 899)

- `/sc:issue --claim` now writes the issue's acceptance criteria into `issue-summary.md` as one `sc:issue:criteria` block of `REQ-<issue><ddd>` bullets, through the new script `skills/sc-issue-protocol/scripts/issue_criteria.py` (installed as `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py`; `extract`, `append`, `verify`). A failure is one warning line, never a stop.
- Plans made from an issue cite those IDs on `Covers:` lines (plan template rule) and the workflow schema-min gate checks it. The `/sc:design` steps of the claim chains now write a file (`--output`) and receive the block through `append`, whichever chain `/sc:recommend` picks. Only the feature chains carry the block: bug plans built through `/sc:troubleshoot` do not yet (follow-up #973).
- `/sc:reflect` is unchanged (contract stays 1.9.0): its existing `ID_REGEX` already reads the new IDs; a doc note and a pin test were added, plus six eval cases.
- Issue 898 (the depth word on workflow's reflect call) and the follow-up issues #973, #974 and #975 are separate.

### ccsession: a failed profile lookup is no longer reported as an unknown profile (#879)

- `ccsession --profile` now stops with exit 1 and a "profile lookup failed" message when the lookup helper fails with any exit code other than 0 or 3, instead of printing an unknown-profile error and a profile list. An unknown profile, its text and its exit 2 are unchanged.

### ccsession: a crashed shim upstream check is no longer reported as a refusal (#879)

- `ccsession --shim` now stops with exit 1 and a "shim upstream check failed" message when the upstream check crashes or exits with any code other than 0 or 1, instead of printing an empty-reason refusal or going on to start a shim. A refusal (exit 1 with a reason) and its text are unchanged.

### Installers: core files, agents and templates are saved before `--force` and `update` overwrite them (issue 676)

- `superclaude install --force` and `superclaude update` now save a core file, agent or template that differs from the shipped one as `<name>.bak.<UTC time>` next to it, as they already did for commands, rules and output styles. A save that fails leaves that file as it was, lists it as failed and makes the command exit 1. `install --list` no longer counts these copies as installed templates. Skill folders and hook scripts are still overwritten with no copy. Releases 6.1.0 and earlier overwrite core files, agents and templates with no copy.

### New command: /sc:worktrees and scripts/worktree_cleanup.py (issue 687)

- `/sc:worktrees <list|archive|retire|prune>` removes git worktrees of our repos once their work is finished. A worktree goes only when its own pull request is merged, nothing was added after it, its issues are closed, nothing unsaved is in it, nothing but its own Orca terminals is using it, it has been idle for 7 days and it is not pinned. `list`, `retire` and `prune` are dry runs unless `--apply` is typed; `archive` is the one verb that writes without it (to the evidence repo only, and it removes nothing). Before a removal, the untracked and ignored `.dev/` files are saved to the evidence repo `IronbellyOrg/run-evidence` and checked against GitHub; if anything cannot be read or saved, the worktree is kept and the reason is shown. The script is `scripts/worktree_cleanup.py` (Python standard library only), and the command is on the never-as-worker list. The removal rules are adapted from files of Jay Wedgeworth's AI-Fleet-Coordinator under Apache-2.0; see `scripts/worktree_cleanup_PROVENANCE.md` and `NOTICE`. A definition for a daily Orca automation is in `scripts/worktree_cleanup_orca_automation.md`; it is written and not switched on.

### worker contract: two gaps left after #700 (follows #697)

- The worker-session duties again say that `ask` and `send` carry no `--to`. WC-17 step 4 now passes `--issue <N>` to `check-approval`, so an approval for another issue with the same plan hash is refused. The "Worktree, then worker" duty now says the worker started right after the claim script is that worktree's agent.

### ccsession: `--prune --apply` asks for a typed confirmation (follows #638)

- `ccsession --prune --apply` now prints what it will delete (names, ages, sizes and the total) and asks you to type the number of things it names. Any other answer, an empty one or end of input deletes nothing. With no terminal on standard input it refuses (exit 2) unless the new `--yes` flag is given, which deletes without asking. No environment variable or setting does that. This is the guard for a session a person named with an automatic-looking name that `ccsession --classify --apply` marked `agent`. A dry run, and a run with nothing to delete, ask nothing.

### ccsession: Orca tab files of conversations that no longer exist are forgotten

- When an Orca tab records its session (`ccsession --orca-tab-session`, run by the hooks at each session start and prompt), ccsession now also deletes the tab files under `${XDG_STATE_HOME:-~/.local/state}/ccsession/orca-tabs` whose conversation no longer exists in the Claude projects folder. The pass runs at most once in 10 minutes, never judges a tab file younger than 10 minutes or the tab's own file, and does nothing when the projects folder cannot be read. The tab's own record is now written first so the hook finishes inside its 5-second limit.

### New command: `/sc:closeout` and the `sc-closeout-protocol` skill (issue 668)

- `/sc:closeout <PR>` settles a merged pull request: a script checks that it really merged, the skill decides whether the issue is done and closes it (or leaves it open with one note of what remains and hands that back to the orchestrator), and the worker's Orca task is settled or escalated with a reason. It adopts two files of Jay Wedgeworth (`skills/closeout/SKILL.md` and `scripts/branch-landed.sh`) under Apache-2.0; see `PROVENANCE.md` in the skill folder.
- After a done closeout of a merged pull request it also releases the finished worker's terminal, through the skill script `settle.sh terminal`, and reports the outcome in the `terminal` field of the result. It releases only the one Dispatch passed as `--dispatch`, with Orca's release operation, and never ends a terminal with the terminal close command. The new flag `--handback-clear` attests that the coordinator's run note shows no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no order to keep the terminal or issue and no open terminal ask; without it closeout keeps the terminal and says why.

### Launch-level guard (version 2): issue, label and project writes are refused at every level

- A session launched by `/sc:issue --claim` can no longer run `gh issue create|edit|comment|close`, `gh label ...` or `gh project item-edit` at any level, Full Submit included (new class `ISSUE`, message `LL-ISSUE`). Only the coordinator writes to an issue, a label or a Project; a launched session reports through `.dev/issues/<N>/result.md`. The reads `gh issue view|list|status`, `gh project item-list` and `gh project field-list` stay allowed, and `gh pr comment` still passes at Full Submit.
- A governed session also cannot run `issue-pipeline complete` (the verb, the module or `complete.py` by name; best effort, the grant row is the control) or touch `~/.config/superclaude` (any command whose text names that path is refused, reads included).
- This change raised the version stamp on line 10 of the guard to 2. Later fixes raised it again (3 for issue 825, then 4 and 5 for issue 1143, then 6 for issue 1268, which added `staging` to the protected branches, then 7 for issue 1853, which made both guards see the program name `orca-ide`). It reads 6 at tag `v6.4.0` and 7 since issue 1853. A host whose guard carries an older stamp fails the claim's install preflight. **Hosts run `superclaude install --force` before the next claim.**
- Issue 1268 also protects the `staging` branch in the two launch-level hooks. The guard (stamp 6) classes `staging` as a protected branch next to `master`, `main` and `integration`, and the pre-push hook (`launch-level-pre-push-version: 4`, up from 3) refuses a push to `refs/heads/staging` from a governed session. `/sc:git` lists `staging` among its protected branches (`vcs preflight` refuses it as `protected-branch`). The branch roles are named once in `.github/branch-roles.conf` (development `integration`, staging `staging`, release `master`), the CI workflows `test.yml`, `boundary-guard.yml` and `contract3-generator-constraint-lint.yml` list `staging` beside `master` and `integration`, and `.github/rulesets/protect-staging.json` is the ruleset an admin applies when the `staging` branch is created.

## [6.1.0] - 2026-11-18

The task and documentation bundle is removed: nine skills (`prd`, `tdd`, `tech-research`, `tech-reference`, `operational-guide`, `readme`, `task`, `task-builder`, `roadmap`), the `/sc:tdd` command, one eval suite and levels 4, 5 and 6 of the routing guide. Every route that offered the task-file (MDTM) route now has one route: `/sc:workflow` writes the plan and `/sc:implement` runs it. Read the [6.1.0 release notes](docs/releases/v6.1.0.md) for the full list, the replacements and the upgrade steps. The project's changelog rule counts a removed skill as a breaking change, which normally means a major version; the owner chose 6.1.0 for this release.

### Breaking: the task and documentation bundle is removed (IronClaude issue 571, tracking issue 647)

#### Removed (6.1.0 cleanup)

- **Skills (9):** `prd`, `tdd`, `tech-research`, `tech-reference`, `operational-guide`, `readme` (the document skills; each built a task file with `task-builder` and ran `/task`), and `task`, `task-builder` and `roadmap` (the task-file route itself). Typing `/task`, `/task-builder` or `/roadmap` no longer does anything; use `/sc:workflow` then `/sc:implement`.
- **Slash command (1):** `/sc:tdd`.
- **Eval suite (1):** `workflow_vs_task_builder`, with `scripts/eval_workflow_vs_task_builder.py` and its test. `uv run superclaude eval list` now shows 15 suites and 59 evals.
- **Routing guide:** level 4 (explicit or exceptional task-file work) and the old levels 5 and 6 (research first, full specification) are gone, with the `task-file`, `research-first`, `full-spec` and technical-design-document routes. The scale is now three levels: ask, small direct change, checked plan. `/sc:recommend`, `core/CLAUDE.md` and the onboarding deck follow.
- **Flag values and routes:** `/sc:brainstorm --handoff task` (it ran `task-builder`) is now a STOP that names the replacement; `--handoff` takes `none` or `design`, and `handoff_action` is `none | design`. The MDTM route of `/sc:reflect --remediate --depth deep` and of `/sc:troubleshoot --fix --depth deep` is removed: both take the plan route at every depth, and `--depth deep` only sets the review depth. `/sc:reflect` no longer writes `reflect/handoff-*.md` files.
- **Command-line wrapper:** `superclaude reflect run --fix` always applies a corrective plan with `/sc:implement <remediation_plan_path>`. It no longer runs `/task` and ignores `remediation_task_path`; an old report that carries only that pointer ends as a terminal HALT.
- **Reference and guides:** `docs/reference/nfr-conv-2-prose-determinism.md`, `docs/guides/prd-skill-release-guide.md` and `docs/guides/tdd-skill-release-guide.md`.
- The pull requests: #650 (document skills and `/sc:tdd`), #653 (routes), #656 (`task`, `task-builder`, `roadmap`, level 4) and #657 (release). An earlier pull request that removed `/sc:task` was closed unmerged.

Kept on purpose: `/sc:task` and `sc-task-protocol`, `/sc:validate-tests` and `sc-validate-tests-protocol`, the eval suite `task_classification_contract`, all eight `rf-*` agents (`rf-analyst`, `rf-assembler`, `rf-qa`, `rf-qa-qualitative`, `rf-task-builder`, `rf-task-executor`, `rf-task-researcher`, `rf-team-lead`; their future is Part C, issue 572, and is undecided), the launch-level guard and issue prohibition lists (they still deny `/task`), and the installed document templates.

Known leftover for issue 572: `rules/contextual/context_embedding.md` and `rules/prompts/agent_library.md` still name the old `/rf:taskbuilder` command, and some installed templates still describe the task-file flow.

#### Changed

- **Contract fields:** `remediation_task_path`, `handoff_memory_key`, `handoff_memory_written`, `handoff_payload_size_bytes`, `handoff_persist_failed` and troubleshoot's `task_file_path` stay in the schemas so older reports load, and are always null, false or 0.
- **`sc-crash-recovery`:** it still detects roadmap and task files from earlier releases but no longer prints `/task` or `/roadmap` resume commands; it says to copy the open items of an old file into a new list and run `/sc:implement <list>`.
- **Brainstorm deep research** calls `/sc:research --depth deep`.

### Installer: the retire step also removes the nine skills and `/sc:tdd`

#### Changed (retire data)

- `src/superclaude/cli/install_retired_data.py` is regenerated from the `v5.0.0` and `v6.0.0` tags. `superclaude install` and `superclaude update` now also remove the nine skills and `tdd.md` from an upgraded workspace, but only when every file is byte-identical to the shipped one; an edited copy is kept with the reason and the exact `rm` command. No agent is removed.

### ccsession: tell human-saved sessions from agent-saved ones, and keep them for different times (#638)

- ccsession now records, when a name is saved, who chose it: a marker file `<list>/.origin/<session id>` holding `human` or `agent`. A name typed at the new-tab question, `ccsession <name>` on a terminal, or `/rename` is `human`; an automatic name, `CCSESSION_NAME`, Claude's `--name` and a launch from inside Claude Code or with no terminal are `agent`. Only a new session is ever marked `agent`; a resume writes no marker, and every session saved before this change is unmarked, which counts as human (shown, never pruned).
- `ccsession --list`, `--here` and the new-tab question hide agent sessions and end with `N agent sessions hidden: <command>`. `--agents` shows them (`+` at the question). New `ccsession --mark <name> agent|human` sets one marker, and `ccsession --classify [--apply]` marks the older sessions whose every name is an exact automatic name as `agent` (a dry run without `--apply`).
- New `ccsession --prune [--apply] [--days N]` (new file `session_keep.py`) deletes sessions an agent saved that have not changed in more than N days (30 by default, never fewer than 30; `CCSESSION_AGENT_KEEP_DAYS` sets it), with their transcript, session folder, file history, names, marker and Orca tab record, and names whose conversation is gone. It is a dry run unless `--apply` is given, never touches an unmarked or human session or the running one, and prints a `LOWERS THE LIMIT:` line when it would delete sessions Claude Code keeps longer. `--list` and `--here` add one line when agent sessions are past the days.
- **Lowers a limit:** the installer's Claude Code retention target (`retention.py` `MIN_DAYS`) goes from 365 to 90 days. It never lowers a value already set (a 365 stays 365) and never writes where managed settings decide; a machine with no value goes from Claude Code's 30 to 90. `ccsession --list` and `--here` now warn only below 90.

### Fixed: the installer's file comparison no longer returns a stale "identical" answer (#646)

#### Fixed

- `same_content` in `src/superclaude/cli/install_keep.py` now clears `filecmp`'s cache before it compares two files. `filecmp` remembers each answer by the two paths and their size and modification time, so a file rewritten with the same size inside one timestamp tick was reported as identical to its old self when the same process compared the pair again. `src/superclaude/cli/install_core.py` had its own copy of that cached comparison and now uses the shared `same_content`. A one-shot `superclaude install` or `update` behaves as before; the change matters when one process compares, edits or copies, and compares the same pair again.

## [6.0.0] - 2026-11-18

Major release: the command-line pipelines for roadmaps, tasklists, sprints, PRDs, cleanup audits and cli-portify, twelve slash commands and five skills are removed, and the installer now removes them from an upgraded workspace. Read the [6.0.0 release notes](docs/releases/v6.0.0.md) for the full list, the replacements and the upgrade steps. It also fixes eight reported help-text, doctor and `ic` launcher problems and carries every change merged to `master` since 5.0.0 (the entries below the breaking-changes entry).

### Breaking: command-line groups, slash commands and skills removed (IronClaude issue 571)

#### Removed (6.0.0 cleanup)

- **Command-line groups** (every subcommand and flag of each): `superclaude prd` (`run`, `resume`), `superclaude cleanup-audit` (`run`), `superclaude cli-portify` (`run`), `superclaude roadmap` (`run`, `validate`, `accept-spec-change`), `superclaude tasklist` (`validate`) and `superclaude sprint` (`run`, `status`, `attach`, `logs`, `kill`, `rerun-tasks`, `verify-checkpoints`). The roadmap, tasklist and sprint runners were one family and went in one pull request (#632), with `superclaude.compression` and `scripts/compress.py`, which only the roadmap runner used.
- **Slash commands (12):** `/sc:build`, `/sc:cli-portify`, `/sc:improve`, `/sc:index`, `/sc:index-repo`, `/sc:load`, `/sc:review-translation`, `/sc:roadmap`, `/sc:save`, `/sc:spawn`, `/sc:tasklist` and `/sc:validate-roadmap`. `/sc:review-translation` and its skill moved to the snapshot fork `ironbelly/IronClaudeV5`.
- **Skills (5):** `sc-cli-portify-protocol`, `sc-review-translation-protocol`, `sc-roadmap-protocol`, `sc-tasklist-protocol` and `sc-validate-roadmap-protocol`. The plain `roadmap` skill and the document skills (`task`, `task-builder`, `tdd`, `prd`, `readme`, `tech-reference`, `tech-research`, `operational-guide`) stay.
- **`--handoff tasklist`** is no longer an option of `/sc:workflow` and `/sc:brainstorm` (their choices are now `none|design|implement` and `none|design|task`). `sc-crash-recovery` no longer lists roadmap and sprint resume commands.
- The pull requests: #615 (cleanup-audit runner), #616 (`prd` pipeline), #617 (`/sc:spawn`), #620 (`/sc:save`, `/sc:load`), #621 (`/sc:review-translation`), #622 (`/sc:build`), #627 (`/sc:improve`), #629 (cli-portify), #631 (`/sc:index`, `/sc:index-repo`) and #632 (roadmap, tasklist, sprint).

Kept on purpose: swarm and its skills, the interactive `prd` skill, `/sc:cleanup-audit` with its skill and agents, `/sc:workflow`, `/sc:implement`, `/sc:task`, `/sc:graph`, the `repo-index` agent, the eval harness and the shared runner `cli/pipeline`.

### Installer: `install` and `update` remove what a release stops shipping (#633)

#### Added (retire step for commands, skills and agents)

- `superclaude install` and `superclaude update` (and `./update.sh`) now end with a retire step that removes, from `~/.claude/commands/sc/`, `~/.claude/skills/` and `~/.claude/agents/`, the commands, skills and agents a release no longer ships, but only files whose content is byte-identical to what an earlier release shipped (the sha256 of each file at the `v5.0.0` tag). A skill folder is removed only when every file in it matches and nothing else is in it.
- An edited file, a skill folder with an extra file, a link or an unreadable item is kept, and the installer prints one line with the reason and the exact `rm` command. Nothing else is touched, a second run changes nothing, and the install exit code never changes. While a kept, customized copy of a removed command exists, `superclaude doctor` reports the command as missing its skill; remove the copy with the printed command.
- The names and hashes are generated by `scripts/gen_retired_install_data.py --tag <previous tag>` into `src/superclaude/cli/install_retired_data.py`; the release procedure says to regenerate them for each release.

### Installer: name kept files that differ and save them before a forced overwrite (#480, issue #346)

#### Added (kept-file notes and backups for commands, rules and output styles)

- `superclaude install` still keeps an existing command, rule or output-style file, but a kept file that differs from this version's copy is now named in the output (`N kept command(s) differ from this version and were NOT updated`), so a stale or edited file no longer stays in place unnoticed. Core files already did this (#419).
- `superclaude install --force` and `superclaude update` save a differing command, rule or output-style file next to itself as `<name>.bak.<UTC time>` (for example `analyze.md.bak.20261118T170000Z`; a `-2`, `-3` suffix is added when that name is taken within the same second) before they overwrite it, and list the saved copies (`Saved N changed command(s) before overwriting`). The time-stamp suffix keeps the copy out of Claude Code's `.md` loaders. A file identical to the shipped one is never saved. When the copy cannot be made, that file is left untouched and reported as a failure, so the run is not ok.
- A file from an older release and a file you edited look the same to the installer, so both are saved: every forced upgrade leaves backups for the files that changed upstream. Nothing deletes old backups; remove them by hand when you do not need them.
- Not covered: core files, agents, skills, hooks and templates are overwritten without a backup, as before.
- New `src/superclaude/cli/install_keep.py` (`same_content`, `backup_if_differs`) and `tests/cli/test_install_keep.py`.

### Fixed: help text, doctor, PM wording and the `ic` launcher (#505, #506, #510, #536, #542, #543, #544, #545)

#### Fixed (eight reported problems)

- **#505:** `/sc:business-panel` has a `description:` header, so `/sc:help` shows a description for it.
- **#506 (cleanup half):** the `/sc:cleanup` usage line lists `--preview`, which shows what would change and edits nothing. The `/sc:improve` half of the issue went away with the command.
- **#510:** `superclaude doctor` prints the missing-codegraph-registration line without `--verbose`. The check still passes in that case, as before.
- **#536:** the PM command, agent and protocol skill no longer say PM runs automatically at every session start or restores memory by itself; they say it runs when `/sc:pm` is invoked. No startup hook was added.
- **#545:** `superclaude recommend --help` shows `uv run superclaude recommend ...`, not the `python -m` form that cannot run.
- **#544:** `ic --help` works when the `AIENV` file contains a failing command (help is handled before the file is run; normal launches stay strict).
- **#543:** `ic -p` (and `-H`, `-S`, `-O` and their long forms) with no value prints `ic: option <option> requires a value` and exits 2, not Bash's `$2: unbound variable`.
- **#542:** `ic` no longer expands unrelated environment variables as model aliases (`ic -H HOME` used to put the home path in the model setting). Only a name that starts with a lowercase letter resolves through `~/.aienv`; anything else passes through as typed. **Behavior change:** an alias whose name starts with an uppercase letter (for example `GLM`) no longer resolves.

### ccsession: lists are headed by the repo name; named sessions are kept for a year

- `ccsession --list` heads each list with its repo's name (the last part of the `origin` path, without `.git`) instead of the folder in `.cwd`, which only names the worktree that wrote the list last. `ccsession --here` shows `<repo>  (worktree: <folder>)`. A list with no network origin, or an old per-folder list, keeps its old heading. The name comes from the folder's own `origin`, else a new `.repo` file beside `.cwd` (written whenever a name is saved or a named session starts), else the checkout in `.cwd`. Listing writes nothing, and no name file is rewritten.
- Claude Code deletes a conversation whose file was last changed more than `cleanupPeriodDays` days ago (default 30) and exempts no named session. `superclaude install` and `install.sh` now set `cleanupPeriodDays` to 365 in `~/.claude/settings.json` when it is absent or lower (never lowering a larger value, never touching a file that is not valid JSON, with a `.bak.<time>` copy first), through the new `retention.py`. A managed value (for example the Coder image's `/etc/claude-code/managed-settings.d/10-retention.json`) wins over the user file, so the installer then writes nothing and never edits `/etc`. `ccsession --list` and `--here` print one warning line on stderr when the value in force is below 365, naming its source. The image's own value is a separate decision for the owner.

### /sc:issue: `issue-worker-t3` carries `effort: low`

- Every `issue-worker-t3` spawn failed with `API Error: 400 This model always engages in thinking and cannot be disabled; please use low, high, or max`: a subagent without `effort` sends `medium`, which the first model of tier 3 rejects, and the ccsession proxy treats the 400 as a bad request instead of falling through to the second model. The agent now sets `effort: low` on line 7 (the `model` pin stays on line 6), and a test pins it. The t1 and t2 agents are unchanged.

### /sc:issue: T1 workers move to tier1b, with a tier-2 fallback for users who cannot see tier 1

- `issue-worker-t1` now pins `claude-gw-tier1b` instead of `claude-gw-tier1a`. The skill's tier map, claim and tier refs, the four medium and complex chain rows, the `next-steps.md` template, the pin tests and the `sc-issue-command` design doc follow. The `opus` alias mapping and every ccsession file are unchanged.
- Users in the Coder role Member see only tiers 2 to 4, so the proxy refuses `claude-gw-tier1b` with an HTTP 400. A failed `issue-worker-t1` spawn is now retried once with `issue-worker-t2` (same job, inputs and output paths, no `model` parameter) instead of stopping with `E-TIER-UNAVAILABLE` after the issue was already assigned. The T2 file, the accuracy-check comment and `issue-summary.md` (claim), or `flags.md` or `draft-notes.md` (create), carry `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.` `E-TIER-UNAVAILABLE` still stops a T3 or T2 spawn that is not served and a T2 fallback that is not served; there is still no alias fallback. The `next-steps.md` `/model` line tells such users to use `claude-gw-tier2`.

### ccsession tiers: Tier 2b, a two-model Tier 3 and a three-model Tier 4 (IronClaude issue 488)

- `ccsession-models.json` (2026-11-11.1) adds `tier2b` (`T2bModel01`-`T2bModel04`: GPT-6.1 Terra, GLM-5.3, Qwen3.8 Max, Muse Wonder 1.0), cuts `tier3` to `T3Model01`-`T3Model02` (GLM-5.3, Qwen3.8 Max) and grows `tier4` to `T4Model01`-`T4Model03` (GPT-6 Luna, Claude Haiku 5.5, Grok 4.7), and adds the display name "Claude Haiku 5.5". The models and windows come from the Coder env file; this is the data that names them.
- **Merge order, do not skip:** this change must reach `master` only after Coder central defaults release `20261110-1` (Coder PR 495) is installed in every workspace, running and stopped. Every launch fetches this file from `master`, and a launch in tier mode stops when a slot the file names is unset ("T2bModel01 is not set (needed by tier2b)"). The Coder member rule gains `tier2b` only after this file is live (Coder release B); until then members' Tier 3 is GLM and Qwen only and Terra is in no member tier.
- Owner decisions of 2026-11-12 (issue 488, "accept all"): `issue-worker-t3` is pinned to `claude-gw-tier2b` (GPT-6.1 Terra first, as before the layout change; `effort: low` stays), in its agent file, the `sc-issue-protocol` skill and refs, and the pin tests.
- Retry-ladder rung 0 in `sc-implement-protocol` `refs/retry.md` (and the `plugins/` copy) now reads `T2bModel01` (GPT-6.1 Terra) instead of `T3Model01`, which now holds glm-5.3, so rung 0 keeps its GPT-family behavior. The primary ladder is active only when all four rung variables are set, so in a workspace without `T2bModel01` the alias fallback ladder applies.
- The README tier section now says in plain words what a 429 does: apart from the three 429 replies on the immediate-switch list (which move to the next model at once), the first two go back to Claude Code to retry, the third parks the model and the request moves to the next eligible model in the tier; it is not an immediate retry, and Tier 2b has no Terra-specific rule. `MODEL-TIERS.md` repeats this and records Claude Haiku 5.5 as an owner exception to the placement rules, with status "unscored" (no score invented).
- Unchanged on purpose: the `haiku` alias (still Tier 2), `ccsession-models.json` (so no version bump), the review-panel `tier2b` list (already filled by the 346 merge and tested), and the historical docs `docs/designs/sc-issue-command.md` and `docs/testing/v5.0.0/sysop/*`, which still describe the old Tier 3.

### ccsession: retry temporary failures, then switch; named-model fallback (#392)

#### Fixed (ccsession failover)

- Tier requests now count consecutive 408, 429, 500, 502, 503 and 504 errors outside the existing immediate-switch list, plus cut-off error replies. The first two go back unchanged for Claude Code to retry; the third parks the model and resends the same request to the next eligible model. Counts are shared by model across requests and sessions on that shim. Malformed requests and main-model context errors do not count or switch; unreachable gateways still do not switch.
- Temporary parks start at 5 minutes and double to 10, 20, 40 and at most 60 minutes. Success resets the count and duration. A streamed request that never starts answering still switches immediately at the existing first-byte timeout, now using the growing temporary park. Existing out-of-usage rules remain immediate, with `Retry-After` or the 1-hour cooldown.
- In tier mode a model requested by name (including a gateway alias or `[1m]` suffix) uses the allowed tier where it holds the best list position, ties going to the higher tier. The requested model comes first, then that tier's other models; smaller-window backups and parked models are skipped. Models outside the allowed tiers and non-tier requests keep plain forwarding.
- Successful HTTP replies still stream immediately, including pings and error events, with no look-ahead or new body timeout. Errors inside an already-started stream are not intercepted or retried by the shim.

#### Added (ccsession failure settings and log)

- `CCSESSION_FAILS_BEFORE_SWITCH=3`, `CCSESSION_PARK_SECONDS=300` and `CCSESSION_PARK_MAX_SECONDS=3600`; launches with different values get separate shims.
- A default routing log at `${XDG_CACHE_HOME:-$HOME/.cache}/ccsession/proxy.log`, overridden by `GW_PROXY_LOGFILE`, capped at 5 MB with one older copy. Failure kinds, counts, parks, switches and answering models are recorded without credentials or request/reply bodies other than redacted gateway error messages. Multiple local shims serialize rotation; an unwritable cache does not stop routing.

### sweep: read-only supervision snapshot (Phase 1, 2026-11-12)

#### Added (sweep)

- `superclaude sweep run`: a read-only sweep of an Orca Run, the worktrees of the checkout and the Claude Code sessions in an activity window. It writes one dated report under `.dev/sweeps/` and prints a JSON summary; it changes nothing in Orca, in git or in any worktree.
- The `/sc:sweep` command and the `sc-sweep-protocol` skill behind it: the skill runs `superclaude sweep run` once, reads the report and prints the session counts and the report path. It recommends nothing.
- WC-16, the coordinator-loop rule in `WORKER-CONTRACT.md`: the coordinator keeps watching its Run and runs `/sc:sweep` beside the existing liveness sweep, at most once every 5 minutes. `/sc:sweep` is on the never-as-worker list, so a dispatched worker never runs it.
- `.dev/sweeps/` is ignored in `.gitignore`.
- Tests: `tests/sweep/` for the sweep package and `tests/commands/test_sweep_command.py` for the command and the skill, plus the contract pins in `tests/skills/test_worker_contract.py`.
- Routing: `HOW-WE-WORK.md` (and its plugin copy) name `/sc:sweep` in the command table and in the coordinator routing, and the routing tests cover the new rows. The user guide and the developer guide document the command.

#### Changed (sweep)

- The `pragmatic` output style (`src/superclaude/output-styles/pragmatic.md`) gets one narrow exception: after a successful `/sc:sweep` run, a session with an explicit coordinator assignment prints the session counts and the report path without the DONE / NEXT table. Every other reply, every failure and every worker keeps the table. The installed copy under `~/.claude/output-styles/` is refreshed by a new install, not by `make sync-dev`.

#### Known limits (sweep, Phase 1)

- The classes `stalled (proved)` and `fenced` are never observed, and `working` is never produced, because the live `agentWait` names were never captured (design open item 6). Healthy workers read `could not determine`.
- `Safe to close` and `Removable` never say `yes`; remote hosts are never scanned; totals are a lower bound.
- During an Orca outage on an exit 0 run the report states it, but the coordinator's exempt chat reply (counts and report path alone) does not.
- Command output is held in memory until the command exits (8 MiB limit checked after the exit; a 10 second per-call timeout stops a runaway).
- The open items and the minor findings of the Phase 1 quality gates are in IronbellyOrg/IronClaude#534.

### ccsession: a shim never forwards to another shim

#### Fixed (ccsession shim upstream)

- Every ccsession launch in a Coder workspace failed with `API Error: 502 ccsession: gateway unreachable: [Errno 111] Connection refused` while the gateway was up. The 4013 shim's upstream was `http://127.0.0.1:4114`, the address of a shim that had stopped. The installer's `seed-env.py` copied the shell's `ANTHROPIC_BASE_URL` into `~/.claude/ccsession.env`; run inside a ccsession session, that value is the session's shim. ccsession sources that file after the inherited environment, so the saved address overrode the right one on every launch, and the health check kept reusing the broken shim because its upstream matched.
- The installer no longer saves the gateway address. Orca terminals, the Coder terminal and `coder ssh` all receive it from the workspace (Coder `llm-env.tf`), so the reason for saving it (Orca terminals started from a cleared environment) no longer holds. `seed-env.py` is replaced by `unseed-env.py`: `superclaude install` and `install.sh` put a file that is exactly the example plus the installer's marker and one address line back to the example. A file you edited is never touched.
- A shim session exports `CCSESSION_GATEWAY_URL` (the gateway) beside `CCSESSION_SHIM_URL` (its own address). A `ccsession` started inside it forwards to the gateway, not to the parent shim.
- ccsession refuses to start or reuse a shim whose upstream is a loopback address on a port a ccsession shim can take (the base port, base + 1 to 97, and the same 101 apart, six times; `models.py shim-upstream-check`). The check needs no network, so it also catches a shim that has stopped. A local gateway such as `http://127.0.0.1:4000/cli` is still allowed. The shim itself refuses its own address as upstream.
- The shim's 502 names its upstream (`ccsession: gateway unreachable at <upstream>: ...`). Claude Code shows only the shim's address, which hid the cause.
- A Ctrl+C at the session-name question (`ccsession --ask`, which `ccsession-orca` asks) that arrived just after the question appeared could wait out the whole time limit (30 s by default) before taking effect: bash had not started reading yet, so the INT trap only ran when the one long `read -t` returned. The question now reads in one-second slices, so a Ctrl+C takes effect within a second; the time limit and typed lines are unchanged. This was the intermittent `test_ask_prints_only_the_name_on_stdout` timeout in the parallel Python 3.10 CI job (1 in 12 runs under load before, 0 in 24 after).
- A workspace already affected needs the address in `~/.claude/ccsession.env` fixed (or `superclaude install` run again with this version, for a file the installer owns) and the broken shim stopped.

#### Added (ccsession shim upstream)

- Tests: `test_unseed_resets_an_installer_owned_file_to_the_example`, `test_unseed_leaves_edited_files_alone`, `test_installers_no_longer_save_the_gateway_address`, `test_shim_upstream_check_flags_only_shim_addresses` (a local gateway on 4000 allowed), `test_launch_refuses_a_shim_address_as_upstream` (inherited and env-file cases, nothing listening on the shim address), `test_nested_launch_forwards_to_the_gateway_not_the_parent_shim`, `test_shim_refuses_its_own_address_as_upstream`, and the upstream named in `test_unreachable_gateway_is_not_a_switch`.

### ccsession: status lines go to standard error (#389)

#### Fixed (ccsession output streams)

- Every informational `[ccsession]` line (shim, profile and tier, session start and resume, the model cache and model list notes, and the Orca reopen notices) now goes to standard error. A scripted `claude --version`, `claude mcp list` or `claude -p ... --output-format stream-json` that runs through `ccsession-orca` gets only Claude's own output on standard output. This unblocks IronbellyOrg/Coder PR 458.
- `superclaude eval` therefore reads the real Claude version. Before, the launcher's lines came first and the version check took `127.0.0` from the shim address `127.0.0.1:<port>`, because its probe reads standard output first.
- The lines still show in a terminal. Redirecting `ccsession` standard output to a file no longer collects them.
- The values printed by `--ask`, `--auto-name`, `--list`, `--rm`, `--refresh-models` and `--models-status`, and the `models.py` output the launcher captures, stay on standard output.
- The fix reaches a workspace only after `superclaude install` is run again.

#### Added (ccsession output streams)

- Tests that pin the streams: a replay of `ccsession-orca --version` with a stand-in Claude (`test_version_through_orca_keeps_stdout_clean`), `test_launch_status_lines_are_on_stderr_only` (six launch variants), `test_model_list_update_note_goes_to_stderr_at_launch`, `test_refresh_models_report_stays_on_stdout`, a source guard for the lines a launch test cannot reach (`test_status_lines_in_launcher_scripts_go_to_stderr`), and three version-parsing tests in `tests/cli/eval/test_doctor_version.py`.

### ccsession: start Claude without the permission bypass (#390)

#### Added (ccsession permissions)

- `CCSESSION_PERMISSIONS=default`: `ccsession` starts Claude without `--dangerously-skip-permissions`. Only `--allowedTools=Grep` is added, so Grep and Glob stay available. The shim and tier-model routing are unchanged, and unset or empty behaves as before. Set it in the shell environment that starts `ccsession`: it is read before `~/.claude/ccsession.env` is sourced, so it cannot be set from that file (a value exported there is undone, so Claude and a nested `ccsession` see what the shell set), and it stays exported to nested launches. Any other non-empty value (for example `Default` or `bypass`) exits with status 2 on every `ccsession` call, `--help` included, so a typo never falls back to the bypass. A non-empty `CC_CLAUDE_FLAGS` (from the shell or the env file) still replaces the default flags, an empty one still takes the default, and flags the caller passes to Claude (such as Orca's default `--dangerously-skip-permissions` option) still apply. Callers such as the Coder `claude` wrapper opt in themselves; `superclaude reflect` is not changed. It is documented in `ccsession --help`, the skill README and `ccsession.env.example`, and two v5.0.0 testing guides mention it.

### onboarding deck: a 15-slide page for new team members, built from the routing guide

#### Added (onboarding deck)

- `docs/onboarding/ironclaude-onboarding.html`: a single-page onboarding deck (15 slides, 6 inline diagrams, light and dark themes, prints one slide per page) that explains why IronClaude exists, how a command and its skill are built, how to pick a process level, the two planners, the path from idea to pull request, review and shipping with the four `--monitor` ceilings, where work is saved, how to resume, and the common traps. It follows `src/superclaude/core/HOW-WE-WORK.md` at commit adaa28d9 and links to it for every command; stories from the onboarding meeting are marked as such. A comment at the top of the file says to update the deck in the same PR when the guide changes in a way a slide depends on.
- `tests/docs/test_onboarding_deck.py`: checks that every command and flag the deck shows (in code and inside its diagrams) appears in the guide, with `--plugin` checked against `src/superclaude/commands/recommend.md`, and that the deck keeps its "Built from HOW-WE-WORK.md at commit" footer.
### ccsession: agents no longer get stuck at the session name question (#315)

#### Fixed (ccsession name question)

- An agent or worker started through `ccsession-orca` with a task could stop at `Session name (...)` and wait for a person. The question is now asked only when Claude starts with no task, no name and no resume. A prompt, `--prefill`, `--session-id`, `-p`, `CCSESSION_NAME`, Claude's own `--name`/`-n`, and `--resume`/`--continue`/`--fork-session`/`--from-pr` all skip it.
- `--fork-session` and `--from-pr` now skip the question like `--resume`. The README said `--fork-session` did; the code still asked.
- `ccsession --ask` waited for ever unless its caller set `CCSESSION_ASK_TIMEOUT`, and only `ccsession-orca` did (30 seconds). The default now lives in the question itself for every caller: `CCSESSION_ASK_TIMEOUT` seconds, default 30. `0`, or a value that is not a whole number of seconds (such as `1.5` or `30s`), waits for ever. While a limit is set, the default question and a hint containing `@LIMIT@` show it; a caller's own hint without `@LIMIT@` does not, but the limit applies. A caller that relied on the old no-limit default, such as a terminal-start hook that calls `ccsession --ask`, now gives up after 30 seconds unless it sets `CCSESSION_ASK_TIMEOUT=0`.
- Ctrl+C at the question now ends `ccsession-orca` with status 130 and starts no Claude (it used to start an untagged session). `ccsession --ask` also restores the terminal when Ctrl+C arrives while it collects pasted text.
- The tab-reopen path of `ccsession-orca` no longer passes `CCSESSION_NAME` or `CCSESSION_ASK_TIMEOUT` on to Claude Code.

#### Added (ccsession automatic names)

- A `ccsession-orca` launch that starts a new session without a name (not a resume, not print mode, not `CCSESSION_AUTOSTART=0`, not `--version` or a subcommand) gets a valid automatic one: Enter at the question, no answer within the limit, keys typed ahead, no terminal, and every launch that carries a task. The label is `<folder>-<up to four words of the task>-<MMDD-HHMMSS>-<4 hex>`, only letters, digits and hyphens, checked against the saved names, and it appears in `ccsession --here` once the session starts. If the name list cannot be written, Claude starts untagged instead of stopping.
- `ccsession --auto-name [<task text>]` prints such a label; `ccsession --check-name <name>` exits 0 for a valid name.
- `CCSESSION_NAME=<name>` in the environment names a session without a prompt (for orchestrators). An invalid value is dropped with a warning and Claude still starts; a value equal to a saved label resumes that session (while its conversation is still saved), loudly. A valid value is passed as `--name` even with `-p`, `--version`, a subcommand or `CCSESSION_AUTOSTART=0`, so set it only on a launch that starts a new session; with `--resume <id>` and a name that is also a saved label, Claude would get two `--resume` arguments.
- `ccsession --ask` exits 3 and prints the text as typed when the line cannot be a name (a control character among other text, too long to save, or several lines pasted after a first line that is not blank; a pasted block that starts with a blank line is read as an empty answer); `ccsession-orca` passes that text to Claude as its first message and auto-names the launch. A normal line, spaces included, stays a name. A hint may contain `@LIMIT@`, replaced by the time limit in seconds; with no limit, the hint is cut at the first `; ` that has `@LIMIT@` after it, and a hint without such a `; ` keeps `@LIMIT@` as written.

#### Changed (ccsession name question)

- The question in `ccsession-orca` reads `Session name (Enter = auto-named, Ctrl+C = cancel; auto-named after 30s):`. Enter and the time limit start an automatically named session; they no longer start an untagged one. Print mode (`-p`), `--version`, `--help` and Claude subcommands (`mcp`, `doctor`...) start untagged and ask nothing; on a terminal they used to ask first. `CCSESSION_AUTOSTART=0` still starts untagged and asks nothing. A valid `CCSESSION_NAME` names any of these launches.
- The README describes the one question rule, the launch paths and the one documented exception: Claude Agent Teams starts its teammates itself, without `ccsession-orca`, so those sessions are not named (follow-up). Orchestrators should always pass the task or a name. `docs/testing/v5.0.0/user/D08-ccsession.md` tests the question, the automatic names and the launch paths by hand and notes the exception.

### Models: primitives use the plain aliases `opus`, `sonnet` and `haiku`, with a documented ccsession tier mapping (#384)

#### Added (model aliases)

- New reference page `docs/reference/model-aliases.md`: what `tests/skills/test_model_alias_policy.py` checks and its allow-list (the three issue-worker agents pin picker ids on purpose), the owner decision of 2026-11-05 for a ccsession tier workspace (`opus` to `claude-gw-tier1a`, `sonnet` to `claude-gw-tier1b`, `haiku` to `claude-gw-tier2`, through `ANTHROPIC_DEFAULT_*_MODEL`), why aliases and not picker ids, and the known consequences. The launcher sets these variables in tier mode through the follow-up change in the next entry (specified in `.dev/issues/384/launcher-followup.md` with its failing-first test). The workspace defaults file exports real model ids for the same three variables, and the launcher export replaces the ones for tiers the owner may use inside a tier workspace.
- New test file `tests/skills/test_model_alias_policy.py` (frontmatter `model:` values, `claude-gw-tier` text, full model ids in Python constants and in `--model` flags, and the fixes below) and four tests that record how the sprint alternate-model suggestion and the reflect alias count behave while the variables hold tier ids.

#### Changed (model aliases)

- `superclaude reflect run` now falls back to the alias `opus` when `ANTHROPIC_MODEL` is not set, instead of the dated id `claude-opus-4-8`. The D12 manual test expects `--model opus`.
- The `/sc:issue` next-step chains no longer pass `--models opus,sonnet` to `/sc:brainstorm`; the brainstorm defaults (`opus,sonnet,haiku`) apply. `refs/tiers.md` no longer states that `haiku` is `glm-5.3`.
- The cleanup-audit skill, command and report template say that the Pass 1 scanner runs on Sonnet, as `audit-scanner` already did, and drop the 50-70% cost claim that was specific to Haiku.
- The implement retry ladder (`refs/retry.md`, `refs/ledger.md`) names the slot variables the workspace exports (`T3Model01`, `T2Model01`, `T2Model02`, `T1Model01`, `T1Model02`) instead of spellings with an underscore that no workspace exports. In a workspace that sets the four rung variables the primary ladder now replaces the alias fallback ladder, which changes which models the retry advisers use.

### ccsession: tier mode sets the model aliases (#384 launcher follow-up)

#### Changed (ccsession tier mode)

- In a ccsession tier workspace the launcher now exports `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a`, `ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b` and `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-gw-tier2` (`src/superclaude/skills/ccsession-tag/ccsession`), each one only when the workspace owner may use its tier, so the plain aliases `opus`, `sonnet` and `haiku` in agent frontmatter and `--model` resolve to the tiers (the probes did not exercise the Agent-call `model` parameter). "May use" is read with the `tiers` command of `models.py`, the rule the shim applies, without running the shim. A variable whose tier the owner may not use, or every variable when the list cannot be read, keeps its inherited value: an owner limited to tier2 and tier3 gets only the haiku variable and keeps the inherited opus and sonnet values. Outside tier mode the launcher sets none of them. Inside a tier workspace the exported values replace the real model ids that the workspace defaults file exports for the same variables.
- The pages that said the launcher would set the variables later now say that it does: `docs/reference/model-aliases.md`, `docs/user-guide/brainstorm.md`, `docs/user-guide/commands.md`, `refs/tiers.md` and `refs/chains.md` of the `/sc:issue` protocol, a comment in `src/superclaude/cli/reflect/commands.py` and the docstring of `tests/skills/test_model_alias_policy.py`.

#### Added (tier alias tests and probe)

- Five tests in `tests/unit/test_ccsession_tiers.py`: `test_tier_launch_exports_the_alias_variables` (an unrestricted owner gets all three; it failed before the launcher edit), `test_non_tier_launch_leaves_the_alias_variables_unset`, `test_limited_owner_gets_only_the_haiku_alias_variable`, `test_limited_owner_keeps_inherited_alias_values` and `test_workspace_without_tier1a_and_tier1b_exports_only_its_tiers`, with three keys added to the fake Claude of `_launch_env`.
- Probe record `.dev/issues/384/analysis/probe-sonnet-alias.md`: `ANTHROPIC_DEFAULT_SONNET_MODEL=claude-gw-tier1b` makes `--model sonnet` and `model: sonnet` run on that tier. In that probe a subagent whose alias is in the main session's own model family stayed on the main session's model.

### Install: harden the pinned-plugin install (#360 follow-ups)

#### Fixed (plugin install)

- A registered `ironclaude` marketplace whose path cannot be resolved (a symlink loop, which raises on Python 3.10 to 3.12, or a path holding a NUL byte) no longer aborts `superclaude install`. The registration is refused like one from another source, and the other plugins still install.
- The pinned-commit check now looks only at the user-scope copy of a plugin, the copy `superclaude install` installs and updates. A project-scope copy at the pin no longer hides a user-scope copy on another commit, and a plugin installed only at project scope, or listed with no user-scope record, is now installed at user scope.
- Every `claude plugin` command the installer runs now acts on `$HOME/.claude`, the profile whose plugin records it checks and where it writes its own files (rules, settings, commands, skills, agents, hooks). Before, the commands inherited `CLAUDE_CONFIG_DIR`, so the marketplace check and the commands could use different profiles and a foreign `ironclaude` marketplace in the `CLAUDE_CONFIG_DIR` profile could be used. If you run Claude Code with `CLAUDE_CONFIG_DIR`, the default plugins are now installed into `$HOME/.claude`, not into that profile. The codegraph MCP registration is unchanged: it still follows `CLAUDE_CONFIG_DIR`.

### Hooks: block bare python, python3, pip and pip3 in Bash calls (#357)

#### Added (UV-only Bash hook)

- New PreToolUse `Bash` hook `block-bare-python.sh`. A Bash tool call whose command runs bare `python`, `python3`, `pip` or `pip3` as a command word is blocked (exit 2), and the message tells the agent to use `uv run python` (or `uv pip`, `uvx`) instead, or `jq` to parse JSON. It also fires for subagent Bash calls. The "use UV for all Python" rule was text-only until now, and agents and helper subagents kept breaking it.
- Allowed: `uv run python`, `uv pip`, `uvx`, and commands that only mention python in arguments, paths, patterns, quoted text, comments or heredoc text, such as `grep -rn python3 src/`, `echo "python3 -c 1"`, `command -v python3` or a multi-line `git commit -m "$(cat <<'EOF' ...)"` message. Commands chained with `&&`, `||`, `;`, `|` or `&`, wrapped in `sudo`, `env`, `timeout`, `nice`, `nohup`, `time`, `exec` or `command`, or nested in `$(...)`, backticks (also inside double quotes or `$(( ))` arithmetic), subshells or process substitution (also as a redirect target, `< <(...) python3`) are checked word by word. Wrapper options that take a value are skipped with their value, in short (`-u U`, `-Eu U`), long (`--user U`, `--signal TERM`) and abbreviated (`--sig TERM`) form. Quoted command words (`"python3" x.py`), `$'...'` escapes (`$'\160ython3'`) and paths (`.venv/bin/python`) count as bare. Words inside `[[ ... ]]` tests, such as `=~ ^(python|pip)$` patterns, are not commands; as in bash, a quoted or escaped `[[` (or other keyword) is an ordinary command word. A function definition named `python3` or `pip` (`python3() { uv run python "$@"; }`) is not a call, though its body is checked, and redirections with a named descriptor (`{fd}>/dev/null python3`) are skipped like `2>`.
- It fails open (allows the command) when it cannot judge it: `jq` or `awk` missing, input that is not valid JSON, a tool other than Bash, or an empty command. The hook needs `jq`; on a host without `jq` it allows every command.
- Known limits, commands it does not catch: string arguments to another interpreter (`bash -c "python3 x"`, `eval`, `env -S`), commands started by another program (`xargs python3`, `find -exec python3`), a heredoc piped into a shell (`cat <<'EOF' | bash`), `${...}` parameter expansions, nested backticks written with `\``, versioned names such as `python3.12`, wrapper options that take a value but are not in the hook's option tables, shell commands run by tools other than Bash, and `claude --bare` sessions, which skip settings hooks.
- `superclaude install` copies the hook to `~/.claude/hooks/` and registers it in `~/.claude/settings.json`; the plugin mirror registers it too.
- `sc:troubleshoot`'s read/parse probe pack (`refs/probe-packs/read-parse.md`) now runs its seek probe with `uv run --no-project python` instead of bare `python3`.

### Ponytail plugin installed by default (#330)

#### Added (default plugins)

- `superclaude install`, `superclaude update` and `update.sh` now install the Ponytail plugin (`ponytail@ironclaude`: upstream `DietrichGebert/ponytail` v5.3.3, pinned to commit `7801d061243d7b753bad0e0b3c057cd250b11755`) and set `PONYTAIL_DEFAULT_MODE` to `lite` under `env` in `~/.claude/settings.json` when you have not set it. In `lite`, every session start injects Ponytail's rules at the lite level ("Build what was asked. Name the smaller option in one line and let the user pick.") plus a short codebase map, and every subagent gets the same rules. On a workspace whose user settings have no `statusLine`, the first session gets a one-time note asking Claude to offer to set up Ponytail's statusline badge; that session can be an unattended Orca worker, which then sees the note and may mention the offer. Ponytail's band module runs in every mode (a band above the prompt, a `git grep` at session start, a watch on every Edit and Write, and a local per-turn ledger row under `$XDG_CONFIG_HOME/ponytail/band/` or `~/.config/ponytail/band/`). The ledger is on; set Ponytail's `ledger` option to `false` to stop it. Change the mode for the rest of the session with `/ponytail off|lite|full|ultra` (the next session start in that project directory resets it to the default), or set `PONYTAIL_DEFAULT_MODE` to `off`, `lite`, `full` or `ultra` to change the default. To opt out, set `"ponytail@ironclaude": false` in `enabledPlugins` in your user settings; do not delete the key, because the next install adds it back. An earlier opt-out with `"ponytail@ponytail": false` carries over: the installer adds `"ponytail@ironclaude": false` when that key is missing. Existing workspaces get Ponytail after you upgrade the IronClaude package, then run `superclaude update` or `superclaude install`. Needs `node` on the PATH. See [the installation guide](docs/getting-started/installation.md).
- If you already use Ponytail with a `defaultMode` in `$XDG_CONFIG_HOME/ponytail/config.json` (or `~/.config/ponytail/config.json`), the new `PONYTAIL_DEFAULT_MODE=lite` wins over it, and `/ponytail default <mode>` has no effect while that variable is set. Set `PONYTAIL_DEFAULT_MODE` under `env` to your preferred mode instead.
- Ponytail is fetched only at the pinned commit, through IronClaude's own marketplace `ironclaude`: every install writes the catalog `~/.claude/ironclaude-marketplace/.claude-plugin/marketplace.json` from the package defaults and adds it with `claude plugin marketplace add`. A marketplace already registered as `ironclaude` from any other source is never used (the warning says how to point the name at IronClaude's catalog), and a failed marketplace add or update skips that marketplace's plugins for the run. Ponytail's hooks run with your permissions, so an upstream change reaches you only when an IronClaude release moves the pin; the next `superclaude install` or `superclaude update` then updates the installed plugin to the new commit. Maintainers bump the pin by changing `ref` and `sha` under `ironclaudeMarketplace` in `src/superclaude/cli/user_settings_defaults.json` and `PONYTAIL_SHA` in `tests/cli/test_install_user_setup.py`. To run a newer Ponytail, set `"ponytail@ironclaude": false` and install upstream yourself with `claude plugin marketplace add DietrichGebert/ponytail` and `claude plugin install ponytail@ponytail --scope user` (unpinned; it follows upstream).
- Master from #358 (commit `9b9497e6`) until this fix shipped Ponytail unpinned as `ponytail@ponytail` from the `DietrichGebert/ponytail` marketplace. On a workspace installed from it, or where you installed `ponytail@ponytail` yourself, the next install adds the pinned `ponytail@ironclaude` beside it, so both are enabled (an old `false` carries over instead); the installer leaves `ponytail@ponytail` alone because its entries look exactly like ones you add yourself. To keep only the pinned copy, run `claude plugin marketplace remove ponytail` (it uninstalls `ponytail@ponytail`, removes its `enabledPlugins` entry and deletes its saved options; later installs do not add it back). To keep upstream Ponytail instead, set `"ponytail@ironclaude": false`.

#### Fixed (plugin install report)

- A plugin that fails to install is now listed by its name in the `Plugins: not installed` warning (it printed `--scope`).

### sc:pr-submit: merge-conflict detection and resolution (#305)

#### Added (pr-submit conflicts)

- At `--monitor 1` and above, the end of Wave 0 checks for a git operation in progress (halts `foreign_op_in_progress`), reads GitHub's `mergeable`, and only on a conflict runs a read-only local probe (`git merge-tree --write-tree`) that classifies every conflicted path into a tier and prints the plan before any edit.
- Tier 1 (opt-in with `--conflict-max-tier 1`, because `uv lock` can run the PR's build code): a conflicted root `uv.lock` is regenerated with `uv lock` at Wave 8 entry and published as one merge commit of the recorded base tip, pushed fast-forward (never forced). It spends no review round, re-triggers no reviewer, is counted in the new `sync_push_count`, and the CI wait then expects checks on the new head (`expect_checks`), so an empty check list right after the push is no longer read as clean.
- Tier 2 (off by default): text and tree conflicts resolved by stated intent before the first review, with a per-file resolution record, an `evidence-validator` grounding check, full tests, a reviewer re-trigger and one round. Enable with `--conflict-max-tier 2`.
- Tier 3 (submodule, symlink, mode change, protected or migration path, binary, lock or generated file without a rule, more than 8 text files, anything unclassifiable) halts at the end of Wave 0 at L3 with nothing touched, and is reported at L1 and L2.
- New flag `--conflict-max-tier {0,1,2}` (default 0); 0 detects and reports only, so no conflict is resolved unless you pass 1 or 2.
- New core module `superclaude.pr_submit.conflicts`, refs `conflict-mechanical.md` and `conflict-intent.md`, scripts `probe-merge.sh`, `finish-merge.sh` and `collect-conflict-evidence.sh`, and `poll-ci-checks.sh --evidence-sha`.
- pr-submit late conflict re-sync (P3, #361): the CI poll line now carries a `merge_state` object, and when it reads conflicting the SKILL runs the Wave 8a conflict step once more during the CI wait. The one-cycle cap still holds: the late pass runs only when no conflict cycle started earlier in the run, needs `--conflict-max-tier` of at least 1 at every monitor level (with the default cap of 0 it ends with `tier_above_cap`), monitor 1 only proposes, monitor 2 only leaves a validated uncommitted merge, and only monitor 3 pushes. A late Tier 2 (text) conflict halts as `late_conflict` with a cap of 2 and ends as `tier_above_cap` below it. The go/no-go gate of the issue (one real run where the base moved during the CI wait, or a maintainer waiver) is still open; nothing was run against a real PR.

#### Changed (pr-submit conflicts)

- At `--monitor 1` and above the create path no longer rebases or halts when the branch is behind its base; it reports how many commits behind. `--monitor 0` is unchanged.
- Every push record carries a `kind` (`fix`, `merge`, `sync`, `ci`); `--resume` uses it, so a crashed CI or sync push resumes into the CI wait instead of the review re-trigger path. Old run-logs read as `fix`.
- `push_count` counts fix, CI and Tier 2 merge pushes; Tier 1 sync pushes are in `sync_push_count`. The documented bound is `push_count <= max_rounds + 1`.
- The run-log event enum has 43 members (`sync_started`, `sync_concluded`).
- A PR that is still conflicting at Wave 8 with nothing pushed skips the CI wait (`pr_conflicting`) and ends `terminal_halted` instead of waiting for checks that GitHub will not run; a run that saw a conflict re-reads `mergeable` before claiming clean. A conflict that first appears during the CI wait now gets one late re-sync pass (see the P3 entry above).

## [5.0.0] - 2026-11-02

Major release: codegraph replaces codebase-memory-mcp and Serena, and several commands, flags and core files are removed. Read the [5.0.0 release notes](docs/releases/v5.0.0.md) for the breaking changes and upgrade steps. This is the first versioned section of this changelog; it covers every change since the package version was set to 4.3.5 (2026-06-04), which was never tagged.

### ccsession: the session list follows the worktree (#347)

#### Changed (ccsession list per worktree)

- `ccsession --here` and the session-name question (`ccsession --ask`, used by `ccsession-orca`) list the sessions started in this worktree, then, in a section of their own, the sessions whose worktree was removed (with the folder they were started in), and only count the sessions of the repo's other worktrees or copies that still exist. `ccsession --here --all`, or `*` at the question, lists every worktree's sessions. Claude Code continues a resumed conversation in the folder it is started in, so picking another worktree's session put its edits and commits in this worktree. A session's folder is the one Claude Code named its transcript folder after (the folder it was started in), as Claude Code's own `/resume` picker groups sessions; the `cwd` a transcript records follows the shell's `cd`, so it is used only to recover the real path.
- Resuming a session by name that was started in another worktree that still exists works as before, with a warning naming that worktree.

### ccsession: shim survives its launching terminal (#341)

#### Fixed (ccsession shim survives its terminal)

- The shared gateway shim was started inside the terminal that first launched it, so closing that terminal (Orca kills its descendants) cut every other session's reply and refused new ones until a later launch started a new shim. ccsession now starts it from a subshell and the shim starts its own session, so it keeps running until stopped (`pkill -f local-gateway-alias-proxy.py`). A shim already running keeps the old behaviour until it is stopped and a launch starts a new one.
### Reviews: minor findings never fail a review; review loops capped at 2 fix cycles

User decision (release blocker for 5.0.0; evidence: the QA-loop investigation `FINDINGS.md`, bundle A).

#### Changed (review severity)

- The Pragmatic output style (`output-styles/pragmatic.md`) replaces "any issue of ANY severity fails" with five rules: grade every finding blocking or minor; only blocking findings fail a review, and minor findings are recorded as notes, are not rechecked and never trigger a fix pass; a review loop runs at most 2 fix cycles (3 reviews), then escalates to the user with the open blocking findings; a protocol with its own severity model, such as `/sc:implement`, keeps it; findings are graded by definition, and on a CRITICAL / IMPORTANT / MINOR scale CRITICAL and IMPORTANT are blocking and MINOR is minor.
- The rf-qa, rf-qa-qualitative, rf-analyst and rf-team-lead agents, the QA agent and skill templates, both MDTM task templates, the prd, tdd, tech-reference, tech-research, readme, operational-guide, task and task-builder skills, the prd CLI prompts and the legacy QA rule prompts follow the same rule: PASS allows minor findings as notes, FAIL needs a CRITICAL or IMPORTANT finding, and fix agents receive, apply and recheck blocking findings only.
- At the cap, every loop now HALTs and escalates the open blocking findings to the user instead of turning them into Open Questions and proceeding. This covers task-builder's post-execution reflect gate (open Regression or Drift deviations) and sc:tasklist's patch loop, which no longer patches Low findings or ships open blocking findings "logged for human review".
- Every review-loop cap above 2 is lowered to 2 fix cycles. The prd CLI's research fix cycles default to 2; cli-portify's convergence engine and its `--max-convergence` flag default to 1 iteration (2 review passes per iteration).
- `/sc:implement` drops its second A2 in-place repair (one repair per attempt; attempts A3-A5, the halt contract and FINAL are unchanged).

#### Added (review severity)

- `tests/skills/test_review_severity_rule.py` fails CI if any wording of the old rule, a fix-cycle cap above 2, an Open Questions at-cap rule, or a fix loop that sends minor findings to a fix pass comes back, and checks the S1-S5 rules against `pragmatic.md`.

### GitHub issue body files and a CLAUDE.md rule line

#### Added (issue body files)

- `superclaude install` now also copies `ISSUE-HANDOFF.md` and `ISSUE-BACKLOG.md` to `~/.claude/` (core files, so a plain install skips them if they already exist, as for every core file). Each holds four `##` sections to fill: Handoff has What was tried, Relevant files and links, Done when, Who it is for; Backlog has the same first three, then Pick-up note.
- The distributed `CLAUDE.md` gains Core Rules item 10: before filing a GitHub issue, copy the matching template to a temporary file, fill every section in the copy, then run `gh issue create --title "<title>" --body-file <the copy>`. It never edits the installed template. As for every core file, a plain `superclaude install` leaves an existing `~/.claude/CLAUDE.md` alone; `--force` or `superclaude update` replaces it.
- No `sc:issue` skill or command is added, and the repository's own `.github/ISSUE_TEMPLATE` forms are unchanged.

### /sc:pr-submit: Codex reviews

- Codex support: review threads from the Codex connector (`chatgpt-codex-connector[bot]`) go through the same path as Augment's (re-grade, verify, troubleshoot, then fix, push, reply and resolve within the `--monitor` ceiling).
- Fail-open reviewer detection: a reviewer with no activity on the PR is recorded `reviewer_absent` and ignored. Augment-only PRs behave as before apart from that event, and Codex-only PRs now work. A present reviewer that does not complete by `--timeout` is recorded `reviewer_incomplete` when the other reviewer completed, and the other reviewer's result is used. If no reviewer completes and at least one showed activity, the run ends `terminal_timeout`; if no configured reviewer shows activity, it ends `terminal_augment_no_response`.
- P0-P3 mapping: a Codex finding's priority badge becomes its severity hint (P0 Critical, P1 High, P2 Medium, P3 Low), which the existing re-grade and routing then use; a missing or malformed badge falls back to Medium.
- Dedup: findings on the same path and line are routed at the group's highest tier and fixed once, and every verified member's thread is replied to and resolved.
- Per-reviewer re-trigger: after a push that fixes review findings (when the cycle applied edits), one re-trigger comment per present reviewer (`auggie review`, `@codex review`), each with its own watermark; a CI-fix push posts no re-trigger, and the decline fallback posts no second one.
- UNVERIFIED: whether Codex updates its summary marker after `@codex review` has not been observed. If it does not, the Codex re-review ends incomplete at `--timeout`; the other reviewer's result is used when it completed, otherwise the run ends `terminal_timeout`.

### ccsession: one session name for ccsession, Claude Code and Orca (#325)

#### Added (ccsession one name)

- `ccsession <name>` also gives Claude Code that name (`--name`), so the prompt box, the `/resume` picker, ccsession's list and the Orca tab show the same name.
- Claude Code's built-in `/rename <name>` names or renames a session for ccsession too, at no token cost. A new `hooks/session-name.sh` (UserPromptSubmit and SessionEnd; `session-start.sh` hands it SessionStart) copies the name into the repo's list: the session is then listed once, under its new name, and `ccsession <name>` reopens it. Claude Code runs no hook at a rename itself, so the list picks it up at the next message, or when the session ends. Only names someone gave are listed, never Claude Code's automatic ones.
- In an Orca tab whose title ccsession owns, a `/rename` sets the tab to `<name> · Claude Code` (`orca terminal rename`) at the next message. Leaving Claude Code (or, after a crash, the next ccsession launch in that tab) takes that title off again, only while the tab still shows it, so a title a person typed since stays.
- `ccsession --name <name>` takes any name, one starting with `-` too; `ccsession-orca` passes the answer to its question that way, so the question now accepts such a name.
- `superclaude install` (`ccsession --migrate-names`) adds, once per machine, the names given with `/rename` before ccsession kept them.
- `superclaude doctor` reports a missing UserPromptSubmit or SessionEnd ccsession hook; `install.sh` registers both.

#### Changed (ccsession one name)

- Session names may contain spaces and any other character except control characters (`ccsession "my work"`), up to 245 bytes of name file. In the name file, `%`, `/` and a leading `.` are written `%25`, `%2F` and `%2E` (so each counts as 3 bytes); a label an older version saved with a leading `.` is moved to that name at install, before the per-folder lists are copied, and copied to its repo's list when its old list was copied already. A name another saved session already has gets `-2`, `-3`... in the list; a lock on each list keeps two sessions renamed at the same moment from overwriting each other's entry.
- The `/ccsession-tag` command is retired: use `/rename`. Its `SKILL.md` stays, with `user-invocable: false` and `disable-model-invocation: true`, because `superclaude install` installs a skill folder only when it has one.

#### Fixed (ccsession one name)

- A `claude` started inside a ccsession session (for example a pipeline's `claude -p`) no longer takes over its name, even in the same folder, and never changes its Orca tab. ccsession replaces itself with Claude Code, so the launched Claude Code has the process id that starts `CCSESSION_LAUNCH_ID`; the hooks act for the launch only when that process runs them, `/clear` and resume included. A `ccsession` run from inside Claude Code leaves the Orca tab alone, and an untagged one no longer inherits the session's label.
- `superclaude install` over an older ccsession skill folder adds the new hook script, so the registered UserPromptSubmit and SessionEnd hooks never point at a missing file; `superclaude doctor` checks for it. The hook installer treats the standalone `install.sh` form of either ccsession hook as the same hook, so neither is registered twice.
- Renaming a session no longer leaves the old name behind in the list.

### MCP installer: LiteLLM gateway entry

- `superclaude mcp --servers litellm` registers the LiteLLM MCP gateway (`http://ibcore:4000/mcp/`) as an HTTP server with an `x-litellm-api-key: Bearer ${LITELLM_API_KEY}` header. The key stays a literal placeholder that Claude Code reads from the environment, so no key is stored. The entry is opt-in: the "all servers" choice skips it. The installer now supports HTTP entries, and compares URL and headers (not a command) to decide whether a registration is already up to date.

### Added: codegraph in commands, skills and agents; `/sc:impact` and `/sc:graph` (#323)

- New `/sc:impact <symbol>...` (or `--diff <base>`) lists what depends on the named symbols or on a diff: production and test dependents with shown/total counts, call sites checked by reading the code, and, with `--tests`, an advisory test list. It writes `impact.md` and `return-contract.yaml` and never stops its caller. `/sc:implement`, `/sc:pr-submit`, `/sc:troubleshoot --fix`, `/sc:auggie-review`, `/sc:task` (STRICT) and `/sc:reflect` call it for warnings and context only; no gate, severity or verdict changes.
- New `/sc:graph` reports whether this worktree's code-graph index is ready (version, pin, index state, worktree relation, counts). `/sc:graph init` is the manual indexing path for a worktree the session-start hook did not index; no skill or agent runs it.
- New shared guide `~/.claude/CODEGRAPH.md` (installed with the core files) holds the readiness check, the closed `graph:*` token list and the rules every primitive follows: codegraph answers are leads that are Read before they are cited, and the Grep/Read fallback always stays. Troubleshoot, reflect, validate-roadmap, brainstorm, cleanup-audit, auggie-review, task, tasklist and four agents now use codegraph above that fallback; `/sc:explain` gains a one-hop callers/callees view and `/sc:load` points to `/sc:graph status`.
- `SUPERCLAUDE_CODEGRAPH_PRIMITIVES=off` switches off codegraph use in commands, skills and agents only (they fall back to Grep/Read); `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` still switches off only the session-start index hook.

### Added: codegraph installed by default (#323)

- `superclaude install` (and so `./update.sh`) now has a required codegraph phase. It reuses a codegraph `1.6.2` already on `PATH` or in `~/.local/bin`; otherwise it downloads the pinned `v1.6.2` release for Linux or macOS (x64 or arm64), checks its SHA-256 against the value pinned in the source, and installs it under `~/.codegraph/versions/v1.6.2/`. It never runs upstream's installer. A failure keeps the rest of the install and exits 1, naming the failed stage.
- It registers codegraph at user scope with telemetry and update checks off and `CODEGRAPH_MCP_TOOLS=node,search,callers,callees,impact,files,status`, which lists seven narrow tools and hides `codegraph_explore` (about 1,861 extra tokens per session in four headless runs; the 2,000-token limit is still a proposal). An entry IronClaude wrote is repaired; one you changed is kept.
- A `SessionStart` (startup) hook starts one background `codegraph init --yes` in a git checkout that has no `.codegraph/codegraph.db`, so each clone and worktree is indexed on its first session. Costs: about 70 KB per indexed file and up to about 1 GB of memory during the first init. `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` turns off this hook only (recommended for CI and headless pipelines).
- `superclaude install --list` prints a codegraph block (executable, owner, registration, `Ready for Serena retirement`), and `superclaude doctor` gains a "codegraph MCP registration" check that fails only when the registered command no longer exists. Remove codegraph with `claude mcp remove codegraph --scope user` and delete the paths `install --list` prints as owned. `.codegraph/` is now git-ignored in this repository.
- Once codegraph is registered and usable, the same `superclaude install` run also removes the Serena launcher registrations (`serena` and any renamed launcher except `serena-local`, with `env` and `headers` absent or empty) and the `~/.local/bin/codebase-memory-mcp` registration; the binary and its client companions stay. Register Serena as `serena-local` to keep it.
- Guidance for agents is in the core `CLAUDE.md` (a `codegraph` row and a block between `SUPERCLAUDE_CODEGRAPH_BEGIN` and `SUPERCLAUDE_CODEGRAPH_END`). See the [MCP installation guide](docs/user-guide/mcp-installation.md#default-setup-codegraph).

### Breaking: codebase-memory-mcp and Serena removed; session memory moves to `.superclaude/memory/` files (#323)

#### Removed (codebase-memory-mcp and Serena)

- `superclaude install` no longer installs codebase-memory-mcp (no download, no native setup, no required phase, no exit 1 for it). The installer module is deleted.
- `superclaude mcp` loses `--uninstall` and `--yes`. Its menu is now "1. Install MCP servers (default)" and "2. Cancel". `codebase-memory-mcp` and `serena` are no longer registry servers: `superclaude mcp --servers serena` now says "Unknown MCP server selection: serena".
- Serena is gone from the MCP registry, the package assets, the freshness hook matcher and the primitives' tool steps. Every command, skill and agent that used Serena symbol, reference, diagnostics or memory tools now uses a native Grep/Read floor.
- Serena session memory is replaced by plain markdown files under `<project>/.superclaude/memory/` (one store per worktree). `/sc:save`, `/sc:load`, `/sc:pm` and the PM agent read and write those files. For one release `/sc:load` still reads an existing project `.serena/memories/<key>.md` when the matching `.superclaude/memory/` file is absent; it never writes there and tells you that folder is read-only history.
- `/sc:reflect` loses `--onboard` and `--with-hierarchy`.

#### Added (retire step)

- At its end, `superclaude install` runs a bounded, non-fatal retire step (10 seconds per `claude` call, 15 seconds for the whole step; no outcome changes the install exit code). It removes only **user-scope** registrations of `codebase-memory-mcp` and `serena` that IronClaude can prove it wrote, plus IronClaude's own receipt and marker files (`~/.local/bin/.superclaude-codebase-memory.json` and `.pending`) once their binary is gone.
- It keeps every shape it cannot prove (for example a registration Coder's bundle also writes) and prints the reason it was kept; for the legacy Serena launcher registration it also prints the exact `claude mcp remove serena --scope user` command. Local-scope and project `.mcp.json` entries are never touched.
- It never touches binaries, uv tools, indexes, caches or memories.
- The current-pin Serena registration (`uvx --from serena-agent==1.7.0 ...`) is not kept for good: it is kept, with the removal command printed on each install, only until the first `superclaude install` run in which the codegraph tools are installed and ready; that run removes it.
- `superclaude install --list` shows one line per retired name (absent, will be removed, or kept with the reason). `superclaude doctor` warns, never fails, when something removable is left. `superclaude update` only prints "legacy registration present: run `superclaude install`".
- After a removal, restart running Claude sessions: a running session can write the entry back. Check with `superclaude install --list`.

#### Manual cleanup (IronClaude does not do these)

To keep using Serena yourself, register it under the name `serena-local`, which the installer never removes:

```bash
claude mcp add --scope user serena-local -- uvx --from serena-agent==1.7.0 serena start-mcp-server --context claude-code --project-from-cwd --enable-web-dashboard false --enable-gui-log-window false
```

For a codebase-memory you or IronClaude installed under `~/.local/bin` (this removes its own client companions and keeps its indexes; use the absolute path, because a bare command could resolve to Coder's copy):

```bash
"$HOME/.local/bin/codebase-memory-mcp" uninstall -y --dir="$HOME/.local/bin"
```

If you installed Serena as a uv tool yourself (Coder workspaces reinstall it at start):

```bash
uv tool uninstall serena-agent
```

To remove a registration the retire step kept:

```bash
claude mcp remove codebase-memory-mcp --scope user
claude mcp remove serena --scope user
```

Delete the data only if you no longer need it; IronClaude never deletes it:

```bash
rm -rf ~/.cache/codebase-memory-mcp   # codebase-memory indexes
rm -rf ~/.serena                      # Serena's user data; project .serena/ folders are yours to delete
```

### ccsession: tiers by Coder role, letter tier names, and the new tier layout

#### Added (ccsession tier rules)

- `CCSESSION_TIER_RULES` in the workspace env file: space-separated `<who>=<start tier>[:<tier>,...][+models]` entries, where `<who>` is a Coder username, `role:<coder role>` (for example `role:auditor`) or `*` for everyone else, including a terminal that does not know its owner. A username entry wins, then the first matching role entry, then `*`. Roles come from `CODER_WORKSPACE_OWNER_ROLES` (comma-separated, set by the Coder template). `+models` also lists each model of the owner's tiers in `/model`, ordered by the new `CCSESSION_MODEL_ORDER` setting. The line follows the same one-line rule as `CCSESSION_ACCESS`; a broken entry that applies to the owner stops the launch rather than opening every tier.
- Tier names may end in a letter: `tier1a`, `tier1b` (env names `T1a_WINDOW`, `T1aModel01`, picker id `claude-gw-tier1a`). `--tier 1A` works.

#### Changed (ccsession tier rules)

- `ccsession-models.json` (2026-10-28.1) defines the owner's layout: Tier 0, Tier 1a (Opus 5.5, Sonnet 5.5), Tier 1b (Sonnet 5.5, GPT-6.1 Sol, Muse Wonder Full), Tier 2 (GPT-6.1 Sol, GLM-5.3, Grok 4.7, Qwen3.8 Max, Muse Wonder, Muse Spark), Tier 3 (GPT-6.1 Terra, then Tier 2's other five) and Tier 4 (GPT-6 Luna). The models and windows themselves stay in the workspace env file. Older ccsession rejects this data (it cannot read letter tier names) and keeps its own copy, so it keeps working with an env file that still has the old `T1Model0N` slots.
- `CCSESSION_ACCESS` is now the older form, read only when the env file has no `CCSESSION_TIER_RULES` line. Older ccsession reads only `CCSESSION_ACCESS` and ignores the new settings.
- The workspace owner's roles are part of the shim settings, so owners with different roles never share a shim.
- The ccsession tests clear the workspace owner and access settings, so they also pass inside a Coder workspace.

#### Fixed (ccsession tier rules)

- A model launched by name (`--model`) takes its window from the first tier slot that names it, in tier order, the same window `/model` uses. Before, it took the first matching slot in name order, so the old `T1Model0N` slots kept in the env file for older ccsession could give `--model claude-opus-5-5` a different window from `/model`.
- The docs say a plain member's Coder roles are `member` (not none), and that older ccsession understands only username entries in `CCSESSION_ACCESS`, so `role:` and `*` entries belong in `CCSESSION_TIER_RULES`.

### ccsession: session names belong to the repo, not the folder

#### Changed (ccsession names per repo)

- Session names are shared by every worktree, branch and copy of a repo. A name started in one worktree is listed and resumed from any other, and a fresh copy of the repo (for example Orca adding the project again as a new folder) still sees its names. Names stay where they always were (`~/.claude/projects/<key>/topics/<name>.txt`) and the key is made by the same function (`/` becomes `-`); only its input changed: the repo's network `origin` as host and path (credentials, port, query, host case and a trailing `.git` ignored, for example `github.com-IronbellyOrg-IronClaude`), else the main worktree's folder for a repo without a network origin (none, or a local-path or relative origin; for a separate or bare git folder, that folder), else the current folder outside git (unchanged). `ccsession`, `--here`, `--rm`, the session-name question, the SessionStart hook and `/ccsession-tag` all use it, and listings find each conversation under whichever folder it ran in. Claude Code already resumes a session from any folder.
- The SessionStart hook saves a name only for the Claude that ccsession started in its own folder, so a Claude started elsewhere that inherits the label (for example a pipeline in another worktree of the same repo) no longer takes the name over.

#### Added (ccsession names per repo)

- `ccsession --key` prints the name-list key for the current folder; the SessionStart hook and `/ccsession-tag` use it so all three agree.
- `ccsession --migrate-names` copies names that older versions saved per folder into their repo's list, once per old list (each copied list is marked, so a name removed with `--rm` stays removed). It runs by itself on first use; `superclaude install` and the skill's `install.sh` run it too, which retries only lists that failed. Copies only: the old files stay but drop out of `--list`, nothing is overwritten, the most recently used folder keeps a shared name, another session with that name is copied as `<name>-<folder>` (then `-2`, `-3`), and lists whose folder no longer exists are skipped. A repo's own list is never treated as an old one.

### ccsession — per-user start tier and tier list (`CCSESSION_ACCESS`)

#### Added (ccsession)

- In Coder workspaces, `CCSESSION_ACCESS` in the workspace env file (`defaults.sh`) sets, per Coder username, the tier ccsession starts on and the tiers it offers: space-separated `<username>=<start tier>[:<tier>,<tier>,...]` entries, no tier list meaning every tier. The owner is read from `CODER_WORKSPACE_OWNER_NAME` (set by the Coder agent). A user who is not listed starts on `CCSESSION_DEFAULT_TIER` with every tier, as before. For a limited user, `--help`, the shim's `/model` list and the shim's tier routing cover only their tiers, and `--tier` / `--model` refuse anything outside them. A broken or repeated entry for the current user stops the launch with the reason; a piece of the value that is not a `name=...` entry, a `${...}` value, or the name on any line other than that one export (comments included) stops every launch that has an owner name. `ccsession --models-status` shows the owner's access, and a launch notes when `CCSESSION_ACCESS` is set but the owner is unknown. Each owner name gets its own shim. The env file reader now also drops a trailing ` # comment` after a value, splits lines at newlines only, and no longer discards the whole file for a byte that is not UTF-8, as bash does. The limit is advisory: the owner can undo it from their own environment or call a model with their gateway key; only a gateway key limited to those models enforces it.

### ccsession: sessions stay listed in Orca Web and on phones

#### Fixed (ccsession Orca title)

- In an Orca terminal (`ORCA_PANE_KEY` set), ccsession now sets the tab title to `<label> · Claude Code`, or `Claude Code` for an untagged session, and starts Claude Code with `CLAUDE_CODE_DISABLE_TERMINAL_TITLE=1` so Claude Code keeps that title. Orca's web and mobile server decides that a pane still runs Claude by reading the word "claude" in its title. Claude Code's own title is its AI conversation name, without a ✳ in Orca, so a resumed session that already had a name dropped out of the Orca Web sidebar and the phone at once (or showed an unclickable row), and a new one dropped after any answer that used no tool. The Orca desktop app reads Claude's status directly and was never affected. Other terminals keep Claude Code's own titles. A `claude --resume` started without ccsession is not covered.

### ccsession: Orca's Claude launches go through ccsession and ask for a session name

#### Added (ccsession Orca launch)

- `ccsession-orca`, installed and linked into `~/.local/bin/ccsession-orca` next to `ccsession` (by `superclaude install` and by the skill's `install.sh`). Set it as Orca's **Settings > Agents > Claude > Command** so picking Claude directly in Orca starts through ccsession (shim, tier model settings, one credential) instead of bare `claude`. It lists this folder's saved sessions and asks `Session name (Enter or Ctrl+C = untagged; untagged after 30s):`; a name runs `ccsession <name> --shim`, Enter, Ctrl+C or no answer within `CCSESSION_ASK_TIMEOUT` seconds (default 30, `0` for no limit) runs `ccsession --shim`. The limit keeps Orca's supervised workers starting: Orca launches them with the same command and fails one whose Claude is not ready within 60 seconds. It does not ask when Orca resumes or continues a session (`--resume`, `--fork-session`, `--continue`), without a terminal, when keys were already typed into the tab, or with `CCSESSION_AUTOSTART=0`. Orca's prompt, `--prefill <text>` and resume flags reach Claude Code unchanged. If an older ccsession skill is still installed, `superclaude install` wires `ccsession` as before and warns that `superclaude update` adds `ccsession-orca`; `superclaude doctor` checks the new link.
- `ccsession --ask [<hint>]`: the session-name question as one command, for `ccsession-orca` and the Coder New Terminal hook. It prints the saved-session list and the question on the terminal and only the chosen name on standard output (empty for untagged), asks again after an invalid name, and exits 1 when it did not ask, got no answer within `CCSESSION_ASK_TIMEOUT` seconds (unset or `0`: no limit) or input ended, 130 on Ctrl+C.
- `ccsession ... --claude-args <claude args>`: everything after `--claude-args` goes to Claude Code exactly as given, after any label, and is never read as a label or a ccsession option. A plain `--` is still passed on to Claude Code as before.

#### Changed (ccsession Orca launch)

- `/ccsession-tag` and the session-name question no longer accept a name that starts with `-`. `ccsession -name` always read such a name as an option, so it could never be resumed. `ccsession --rm` still removes an existing one.

### pr-submit — origin-first target, `--pr`, dead hook references and `--yes` removed

#### Fixed (pr-submit cleanup)

- `/sc:pr-submit` now takes the target repo from the `origin` remote before anything is created, uses `gh repo view` only when origin has no URL, and reads the base branch with `gh repo view "$REPO"`. Before, it asked `gh repo view` first, which prefers an `upstream` remote, so a PR could be opened on the public parent before the post-create check caught it. The four helper scripts (`poll-augment-review.sh`, `poll-ci-checks.sh`, `reply-resolve-thread.sh`, `retrigger-review.sh`) resolve the repo in the same order when called without `--repo`.
- `/sc:pr-submit` accepts `--pr <N>` to attach to an existing PR. `superclaude reflect contract-status` already printed `/sc:pr-submit --monitor 3 --pr <N>`, which the parser used to reject.
- At `--monitor 1` and above, `/sc:pr-submit` now checks that your checkout is the PR's head before it monitors, edits or pushes, on both the `--head` create path and the `--pr` attach path. It reads `headRefName`/`headRefOid` from the PR and halts on a mismatch, with steps to fix it. Both pushes (review fixes and CI fixes) go to that PR branch. A guard halts before each push, including a push re-driven after a crash, if the PR head moved during the run, or if the commit to push is not exactly one commit on top of the PR head, so a push never publishes unreviewed local commits along with the fix. Before, the push branch was never taken from the PR. `--pr` never rebases the already-published PR head, at any level, and force-pushing is explicitly forbidden. New pure checks: `pr_head_ok`, `pr_branch_ok` and `push_parent_ok` in `superclaude.pr_submit.fsm`. `--monitor 0` is unchanged.

#### Removed (pr-submit cleanup)

- References to the `offer-pr-review.sh` PR-creation hook, which no longer exists: the activation paths in `/sc:pr-submit` and `/sc:auggie-review`, the auggie-review hook example, a comment in `install_hooks.py`, and the leftover `tests/pr_submit/test_hook_update.py` helper.
- The `--yes` flag of `/sc:pr-submit`. It was accepted but never read.

### pr-submit — default monitor level 3; every PR instruction uses `--monitor 3`

#### Changed (pr-submit)

- `/sc:pr-submit` with no `--monitor` now runs level 3 (`DEFAULT_MONITOR = 3` in `superclaude.pr_submit.fsm`). A bare `/sc:pr-submit` now fixes the confirmed review findings of Medium severity or higher (lower ones are only reported) and failing CI checks, pushes the fixes to your branch without asking, and replies to and resolves the review comments it fixed. Use `--monitor 2` to make the fixes locally and stop before pushing, or `--monitor 0` to only open the PR. The command file had already said "default 3" since `2165ae25`; the code, the skill and the options table now agree.
- The repository `CLAUDE.md`, the routing guide (`HOW-WE-WORK.md`, review-pr row and section 3.11), the PRD and TDD release guides, and `docs/developer-guide/contributing-code.md` now say to open PRs with `/sc:pr-submit --monitor 3` (the guides previously said `--monitor 1`). `gh pr create --repo IronbellyOrg/IronClaude ...` remains as the fallback when `/sc:pr-submit` cannot run. `docs/user-guide/commands.md` now states the level-3 default.
- `CLAUDE.md` adds a pre-PR check that `gh repo view` reports `IronbellyOrg/IronClaude`, because gh prefers an `upstream` remote over `origin`.
- The routing guide's "Never push without approval" rule now names the one exception: after the approved push, `/sc:pr-submit --monitor 3` pushes its review and CI fixes without asking again (`--monitor 2` stops before pushing).
- `refs/state-machine.md` §5.3 no longer describes a one-time confirmation before the first push: no wave ever performed it.
- The pull request template now asks for `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude` and a rebase onto `origin/master`, instead of an upstream PR and `upstream/main`.
- The routing guide's mandated per-step flags are called "required flags" instead of "safe flags" (`CLAUDE.md`, `/sc:help`, `docs/user-guide/how-we-work.md`, and the routing-table test), since `--monitor 3` is not a propose-only setting.
- `superclaude reflect contract-status` now suggests `/sc:pr-submit --monitor 3` as the next command once the detection contract is ready.

### routing — one "how we work" guide for which tool to use when; retired unused core files

#### Added (routing)

- `HOW-WE-WORK.md`, the single guide for which command or skill to use for each kind of work, in what order, and with which safe flags. `superclaude install` and `superclaude update` copy it to `~/.claude/HOW-WE-WORK.md`. The plugin source tree `plugins/superclaude/` now also carries it inside the `sc-recommend` skill (`skills/sc-recommend/refs/HOW-WE-WORK.md`) for the next plugin build; the plugin that can be installed today (the repository-root `.claude-plugin/`) does not include it, and `make build-plugin` also needs `plugins/superclaude/manifest/metadata.json`, which is missing. Until a plugin build ships it, get the guide with `pipx install git+https://github.com/IronbellyOrg/IronClaude && superclaude install`. It ends with a machine-readable routing table that `/sc:recommend` reads; `/sc:help` prints its six-level table. It is never `@`-imported, so it costs no context until something reads it.
- `docs/user-guide/how-we-work.md`, a short page pointing to the guide.
- The `sc-recommend` skill and up-to-date `help` and `recommend` commands in the Claude Code plugin source tree (`plugins/superclaude/`), for the next plugin build.

#### Changed (routing)

- `~/.claude/CLAUDE.md` gains a short routing block: the six levels, the hard limit on unplanned changes, and the rule that a `/sc:<name>` message whose command file names a skill must load that skill first (commands whose file names no skill run from their own file). It no longer contains the persona table, the "Skills & Commands" section with its wave-strategies claim, the Key Docs pointers to `PLANNING.md`, `TASK.md` and `KNOWLEDGE.md`, or the IronClaude-contributor sections (Project Structure, Dev Commands, Component Sync, and the "Component edits" core rule); the repository's own `CLAUDE.md` covers the contributor material. A plain `superclaude install` never overwrites a file that already exists in `~/.claude/`: it adds `HOW-WE-WORK.md` the first time, but it does not replace an existing `CLAUDE.md`, and it does not refresh `HOW-WE-WORK.md` in later releases. Run `superclaude update` (or `superclaude install --force`) to get the new `CLAUDE.md` and the latest guide. Warning: both overwrite every file they ship, including an edited `~/.claude/CLAUDE.md` and `~/.claude/RULES.md`, keep no backup, and delete and re-copy each shipped skill folder in `~/.claude/skills/`, so files you added inside one are lost. Back up any file you changed or added first (for example `cp ~/.claude/CLAUDE.md ~/.claude/CLAUDE.md.mine`), then re-apply your changes.
- `/sc:help` lists the commands and skills that are actually installed, read live, prints the guide's level table, and points to the guide and `/sc:recommend`. Its flag reference moved to `docs/user-guide/flags.md`.
- `/sc:recommend` reads the guide first. When the goal matches a row of the routing table it returns that row's steps in order, with every flag the guide makes mandatory. It also searches `~/.claude/` and the project's `.claude/` folder, not only an IronClaude checkout's `src/`, and it skips its cache step outside an IronClaude checkout: the `superclaude recommend` CLI is installed everywhere, but the cache fingerprint is computed over a checkout's `src/superclaude/` (plus the installed and project command, skill and agent folders, so installing a command invalidates old answers) and the cache lives in that project's `.claude/cache/`.
- `RULES.md` no longer claims the PM agent activates on its own; it runs only when you invoke `/sc:pm` or delegate to it.
- The `/sc:recommend` classifier key `tasklist-generation` is renamed `task-file-generation`; old cache rows for it are discarded once.
- `docs/user-guide/commands.md` is now a per-command reference only, with a "Changes files?" column; `docs/getting-started/quick-start.md` now points to the guide.
- `commands/README.md` is no longer installed, so new installs no longer show a `/sc:README` command. An existing `~/.claude/commands/sc/README.md` is left in place; delete it yourself if you like.

#### Removed (routing)

- Core files no longer shipped: `ORCHESTRATOR.md`, `COMMANDS.md`, `PERSONAS.md`, `MODES.md`, `FLAGS.md`, `MCP.md`, and the plugin copy of `FLAGS.md`. The shipped `CLAUDE.md` has not imported any of them since 2026-03-16; their routing content now lives in the guide. `BUSINESS_SYMBOLS.md` is unchanged (decision 5). Copies of the retired files already in your `~/.claude/` are left in place; nothing loads them, so you can delete them yourself.
- Docs superseded by the guide: `docs/reference/examples-cookbook.md`, `basic-examples.md`, `advanced-workflows.md`, `advanced-patterns.md`, `integration-patterns.md`, `commands-list.md`, `suggested-commands.md`, `comprehensive-features.md`; `docs/guides/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (a duplicate of the copy kept in `docs/developer-guide/`); `docs/generated/contributor-knowledge-base/commands-skills-cross-reference.md`.

### remediation routing — sc:workflow/sc:implement by default; task-builder//task only with `--depth deep`

#### Changed

- `sc:troubleshoot --fix`, `sc:reflect --remediate`, and the `sc:auggie-review` remediation offer now build a phased tasklist through `sc:workflow` (`--handoff none`), which writes it as a managed `.dev/tasks/to-do/<id>/<id>.md` package and reuses its own built-in advisory `/sc:reflect --mode pre` review (no separate reflect call on the plan), and surface a user-run `/sc:implement <id>.md`. The `task-builder` → `/task` chain is used only with `--depth deep` (`--fix --depth deep` / `--remediate --depth deep` / review `--depth deep`). Nothing auto-executes.
- `sc:troubleshoot --diagnosability-handoff` packages the diagnosability tasklist via `sc:workflow` instead of `task-builder`.
- reflect return contract bumped **`1.7.0 → 1.8.0`** (additive): new `remediation_plan_path` (plan-route sibling of `remediation_task_path`).
- `superclaude reflect run --fix`: the auto-fix loop applies `/sc:implement <remediation_plan_path>` on the plan route and `/task <remediation_task_path>` on the MDTM route (`--depth deep`); the MDTM pointer wins if both are set.
- `sc:workflow` source files built by remediation handoffs flatten numbered/checkbox lines (the workflow gate rejects them).

### reflect — D13 coverage hardening: inference-assisted extraction + parse-density guard (contract 1.5.0)

#### Added (reflect skill)

- Two-pass requirement extraction (`sc-reflect-protocol` SKILL.md Step 1B.0): Pass 1 stays deterministic/LLM-free (regex ID extraction + range-notation expansion, e.g. `SPEC-001..021` → 21 IDs); Pass 2 reads the full spec body and enumerates requirement-shaped content Pass 1 missed, emitting synthetic `INF-NNN` rows that each MUST carry a verbatim quote + `file:line` citation (an inferred row missing either is dropped at emission and never enters the matrix).
- Parse-density guard (Step 1B.2b): when `inferred_count > parsed_count` (sparse labeling relative to requirement content), emits `coverage_degraded: parsed-sparse` and forbids the Tier-1 stop — a table-wide §5.3 pre-filter routing to Tier 2 (explicit `--tier 1` / `--depth quick` pins still override, with a loud WARN).
- Wave-5 evidence-validator now polices inferred rows identically: an `INF-NNN` row whose quote does not match its cited spec lines is dropped, counted in `citations_dropped`, and `coverage_pct_union` / `unmapped_requirements_union` / `S_dev_density` are recomputed over the surviving union before the report finalizes.

#### Changed (reflect skill)

- Return contract bumped **`1.4.0 → 1.5.0`** (§9.4 additive-only): NEW fields `coverage_pct_union`, `unmapped_requirements_union`, `coverage_degraded`. `coverage_pct` and `unmapped_requirements` KEEP pre-D13 parsed-only semantics, so existing consumers need no change (major-only CLI validator tolerates the minor bump).

### reflect — audit-only wrapper → bounded auto-fix engine (contract 1.4.0)

#### Added (reflect CLI)

- `--fix/--no-fix` flag on `superclaude reflect run` (Click default **`--no-fix`**, i.e. audit-only; the O1/O2 gate callers pass `--fix` explicitly — "gate default --fix" refers to the gate-invocation convention, not the bare-CLI default). When `--fix`, the audit runs with `--remediate` so reflect *authors* (never runs) a Tier-3 corrective MDTM file; on an AUTO-FIXABLE verdict with a present `remediation_task_path`, the wrapper auto-executes `/task <path>` as its own top-level `claude --print` subprocess, then re-runs the audit to verify. Reflect stays read-only; the wrapper is the sole mutator-orchestrator.
- `--max-fix-iterations N` flag (default **2**): bounds the audit→apply→re-verify loop. After N apply→verify cycles without convergence to PASS, terminal HALT (exit 10), no promote; the sidecar records `fix_iterations` and `fix_converged: bool`.
- `--base <ref>` flag (highest precedence). Resolution chain in `config.py`: **explicit `--base` > frontmatter `start_commit` > `git merge-base HEAD master`**. A phase-N gate passes `--base <phase-N-start-sha>` to audit only phase-N work. The F3 de-range is preserved: `--diff <BASE>` is a SINGLE ref vs the working tree, never a `<BASE>..HEAD` commit range.
- `SUPERCLAUDE_REFLECT_WRAPPER_ACTIVE` recursion breaker: the wrapper exports `=1` into every child it spawns inside the fix subtree (the reflect audit subprocess AND every auto-run `/task`). The primary breaker lives in the `reflect` **group callback**, which runs during Click parsing — so a nested `superclaude reflect run` immediately **exits 0** ("nested gate suppressed") BEFORE the `run` subcommand's `exists=True` tasklist-arg validation, even when the file has since moved. Truthiness is exactly the string `"1"`.
- Pure `classify_fix` carve-out (`contract.py`) off existing contract fields only: **AUTO-FIXABLE** ⇔ HALTED caused solely by `drift>0` and/or `necessary`-class items with no `regression_present`, `needs_human_decision`, `user_decision_required`, or grounding-gaps; **HUMAN-REQUIRED** ⇔ any of those triggers (or a `degraded`/`blocked` verdict). Auto-fix applies to the AUTO-FIXABLE path only.
- `remediation_task_path` contract field — reflect's Wave 6 emits the absolute path of the MDTM file `rf-task-builder` wrote (null when none authored) into `return-contract.yaml`; the wrapper reads it to auto-execute rather than guessing the newest `TASK-RF-*` dir. Skill `sc-reflect-protocol` contract bumped **`1.3.0 → 1.4.0`**.
- Headless `--remediate` auto-authoring: under `--print` (wrapper) mode there is no human to "accept" a Tier-3 offer, so `--remediate` authors the corrective file non-interactively and sets `remediation_task_path`. A HUMAN-REQUIRED deviation set still authors nothing auto-runnable (BUILD_REQUEST with `needs_human_decision: true`) and the wrapper HALTs.

#### Changed (reflect CLI)

- `--promote/--no-promote` default flipped **`False → True`** (FR-5): promote-by-default. The wrapper never force-sets `--no-promote` — it has no O2-detection surface, so the **generator** passes `--no-promote` explicitly on its O2 per-phase gate calls; a defaulted O2 promote is a harmless no-op (reflect's Wave-7 finds no per-phase adapter and safely skips `adapter-unresolved`), never a mis-promote.
- `_build_inner_command` now forwards `--promote/--no-promote` **and** `--base` explicitly under `--tmux`, so a `--tmux + --no-promote` (or `--tmux + --base`) outer call does not silently default to promote-on or lose the base ref in the inner foreground reinvocation.

#### Guarantees (reflect CLI)

- Fail-closed: DEGRADED and BLOCKED verdicts are never auto-fixed; a failed `/task` apply HALTs (never silently passes); thinness holds (no `cli.sprint`/`cli.roadmap` import, no `async`, `ClaudeProcess`-only launch). Test suite: **75 passed / 1 justified xfail**.

### Sprint CLI — wire the per-task execution path + runner-owned typed handoff (Stages 0-3, TASK-RF-SPRINTCLI-WIRE-DEAD-20260603-024610)

#### Added (sprint CLI)

- `--handoff/--no-handoff` flag on `superclaude sprint run` (default: **enabled**). When enabled, the per-task execution path writes one typed `HandoffRecord` JSON per task and a `task_complete` ledger event; `--no-handoff` reproduces legacy behavior exactly (no handoff records, no `task_complete` events). Threaded through all three layers (`commands.py` click option → `load_sprint_config` → `SprintConfig.handoff_enabled`).
- `--resume <task_id>` flag on `superclaude sprint run`: resumes a per-task sprint by skipping *validated-successful* tasks (handoff record with `status == "pass"` AND a successful gate outcome). The argument is a `T<PP>.<TT>` task id; it composes with the phase-granular `--start/--end` (those bound the phase range, the validated-success skip suppresses already-done tasks within it). Resuming against a pre-Stage-1 `release_dir` (no `handoff/` directory) degrades gracefully to phase-granular behavior. Non-success tasks (`FAIL_*`/`INCOMPLETE`/`SKIPPED`, PASS-with-gate-fail) are never skipped.
- `handoff/` results subdirectory: per-task handoff records are persisted to `<results_dir>/handoff/phase-{N}-task-{task_id}.json` (phase-qualified key, since the bare `T<PP>.<TT>` id is not sprint-unique). Written via an atomic temp+replace `FileHandoffStore` (`src/superclaude/cli/sprint/handoff.py`).
- `task_complete` execution-log JSONL event — the first-run sibling of `task_rerun_complete`, with the identical field set `{event, phase, task_id, status, turns, duration_sec, timestamp}` (discriminator: `task_complete` = first run, `task_rerun_complete` = rerun).
- Typed, schema-versioned `HandoffRecord` dataclass (`models.py`) constructed by the runner from each finalized `TaskResult` plus `produced_artifacts[]`/`consumed_upstreams[]`; forward-compatible (`from_dict` tolerates unknown keys).
- `--task-parallelism K` flag on `superclaude sprint run` (default: **1 = sequential**). `K > 1` executes up to `K` tasks concurrently per dependency wave (topological order built on the existing `rerun_tasks` dependency-edge shape; cycles surfaced, not dropped). Concurrency is made safe by a lock-guarded `SprintLogger._jsonl`, a lock-guarded `TurnLedger` with an atomic `try_launch` (prevents budget over-commit), and per-task atomic handoff-file writes. `K = 1` preserves byte-identical legacy behavior.

#### Changed (sprint CLI)

- Per-task subprocesses now receive full per-task isolation env (own `CLAUDE_SETTINGS_DIR`/`CLAUDE_PLUGIN_DIR` under `<results_dir>/.isolation`), and the per-phase fallback path additionally seeds the two settings/plugin keys while keeping its phase-scoped `CLAUDE_WORK_DIR`.
- Per-task `turns_consumed` is now parsed from the stream-json terminal `result` event's `num_turns` (previously hard-coded `0`).
- Prior-task context (`build_task_context`) is now injected into each per-task prompt.
- The per-task heading router emits a warn-only near-miss diagnostic when a phase file has headings that look like `### T<PP>.<TT>` but miss the strict format (it never reclassifies the phase).

### sprint — auto-resume as the default for `run` / `rerun-tasks` (v4.3.5, TASK-RF-20260602-sprint-auto-resume)

#### Behavior change (READ THIS if you script `superclaude sprint`)

- **`superclaude sprint run <index>` with no `--start/--end` now AUTO-RESUMES.** An interrupted sprint is detected from on-disk state (the atomic `phase-N-result.json` is the truth anchor) and resumes at the boundary phase, re-running only the unfinished task on the task-level path. Before proceeding it prints the resume plan + drift + integrity report and (interactively) asks for confirmation.
- **`superclaude sprint rerun-tasks <index>` with no `--phase/--tasks/--from-reflect-report` now AUTO-DETECTS** the boundary phase and its recoverable failed-task set, then runs exactly as if those flags had been supplied (identical result to the explicit invocation).
- **Opt-out / explicit control is unchanged.** An explicit `--start`/`--end` (run) or `--phase`/`--tasks` (rerun-tasks) — *including `--start 1`* — disables auto-detection and preserves today's exact behavior (detected via Click parameter source, not value comparison). `--fresh` (alias `--restart`) ignores prior on-disk state and runs clean from phase 1.
- **CI / non-interactive:** pass `--yes` (or set `SUPERCLAUDE_SPRINT_ASSUME_YES=1` / `CI=1`) to skip the confirmation prompt. A non-interactive session without assent stops with guidance rather than hanging.

#### Added (sprint auto-resume)

- New read-first package `src/superclaude/cli/sprint/resume/`:
  - `planner.py` (`ResumePlanner`) — pure-read reconstruction of the resume plan from `execution-log.jsonl` + `phase-N-result.json` + transcripts. `result.json` presence with a PASS-family status is the authoritative phase-completion signal (a torn/dropped ledger line cannot demote it). Flags ambiguous state (multiple plausible release dirs / interleaved ledger / unreadable core files) and refuses to auto-pick.
  - `drift.py` (`DriftAssessor`) — tiered safety-of-resume scoring. Tier 0 exact normalized-content hash match; Tier 1 whitespace-insensitive cosmetic + structural task-ID diff (only the 0.8 confidence boundary gates resume); Tier 2 additive `git diff` annotation behind a capability check.
  - `integrity.py` (`BoundaryIntegrityGate`) — the resume-seam safety gate. Doubly-validates the last-completed task (persisted status ∧ transcript re-derivation ∧ artifact existence), surfaces next-unfinished partial work, and offers opt-in reversible copy-to-quarantine. The gate verdict is a pure function of deterministic signals; an advisory coherence read can annotate but never change it.
  - `models.py` — `ResumePlan`, `BoundaryReport`, `DriftAssessment`, `BoundaryTask`, `Granularity`, `ResumeDecision`.
- `--fresh` / `--restart`, `--yes` / `-y` flags on both `sprint run` and `sprint rerun-tasks`.
- `phase-N-result.json` now records `tasklist_sha256` (normalized-content hash of the per-phase tasklist) so a later resume can detect drift. Backward-compatible: result files written before v4.3.5 simply lack the key and resume falls back to structural drift scoring.

#### Safety properties

- **Non-destructive by default (NFR-1):** the integrity gate performs zero `results/` mutation unless cleanup is opted into; quarantine is a `shutil.copy2` (originals untouched), lock-guarded, audit-logged, and reversible by the existing `rerun-tasks --restore` (`restore_from_bundle`).
- **LLM is advisory-only (NFR-3):** the coherence read is CI-safe (empty verdict when `claude` is absent/times out) and can never flip the gate verdict.

#### Validated (sprint auto-resume)

- 17 deterministic unit/integration tests (`tests/sprint/test_resume.py`) mapping 1:1 to AC-1..AC-9 + the validator-corrected invariants (INV-001 same-fn hash, FR-2.5 non-destructive/reversible quarantine, DD-2 advisory-only coherence) + a mutation-proved hard-STOP guard.
- 3 real-`claude`-subprocess e2e tests (`tests/sprint/e2e_real/test_e2e_resume.py`) proving bare `rerun-tasks` auto-detect, bare `sprint run` task-level auto-resume, and hard-crash phase-level re-run end-to-end.
- Five in-band phase-gate `rf-qa` reviews (adversarial, fix-authorized) + Phase-4 caught a runtime-only dispatch defect (missing `run_rerun_tasks` kwargs) that mocked tests had hidden.

### sc:cleanup-audit — bake hidden + BMAD scope exclusions into defaults (TASK-RF-20260529-162751)

#### Added (sc:cleanup-audit)

- `DEFAULT_EXCLUDES` regex floor in `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh`: hidden paths (any leading-`.` or `/.` segment), BMAD directories (`_bmad/`, `_bmad-output/`, `_planning-input/`), and audit output (`.claude-audit/`). Applied to BOTH the `git ls-files` branch and the `find` fallback branch via a shared `apply_scope()` filter — every downstream artifact (type distribution, domain classification, batch assignments, summary) inherits the filter automatically.
- Per-project override mechanism: `.claude-audit/SCOPE.md` lines of the form `EXCLUDE: <regex>` are added to the exclusion set. Default exclusions cannot be removed — they are a floor, not a ceiling. Override file path is configurable via `SCOPE_FILE` env var.
- `=== ACTIVE SCOPE RULES ===` diagnostic block emitted at the top of `repo-inventory.sh` output so operators can see what was excluded without re-deriving the regex.
- "Default scope exclusions" paragraph under the Discover step + "Scope Floor" Key Patterns bullet in `src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md` documenting the new floor + per-project override semantics.
- "Scope rule (inherited from `repo-inventory.sh`)" defense-in-depth section in `rules/pass{1,2,3}-*.md` so audit-scanner / audit-analyzer / audit-comparator subagents don't classify out-of-scope paths even if a leaked path appears in a grep result.
- `In-scope after default excludes:` line in the `## Repository Context` block of `src/superclaude/commands/cleanup-audit.md` (alongside the renamed `Total tracked files:`) using the same regex byte-for-byte. **Three-site lockstep** between `scripts/repo-inventory.sh:20`, `commands/cleanup-audit.md:16`, and `SKILL.md:38` — any future regex change must update all three.

#### Changed (sc:cleanup-audit)

- `commands/cleanup-audit.md` Repository Context: `Total files:` relabeled to `Total tracked files:` (clearer, since `git ls-files` only lists tracked files).
- `templates/pass-summary.md` Coverage Metrics "Exclusions applied" item now enumerates the three exclusion layers (Default / Find-fallback / Project) separately so generated reports are accurate post-default-excludes.
- `templates/final-report.md` Exclusions block updated analogously.

#### Validated

- TUIBBS smoke (post-edit): `Total files: 389` matches `progress.json:current_scope.in_scope_paths` from the 2026-05-29 TUIBBS audit (the manually-derived in-scope count) — defaults reproduce the prior hand-authored scope with zero per-project setup.
- 0 hidden/BMAD paths leak into any batch assignment.
- Per-project override fixture (`EXCLUDE: ^vendor/`) tightens scope correctly (3 files → 2 files).
- `sh -n` clean on `repo-inventory.sh`; POSIX-sh compatibility preserved.
- 7 in-band QA reports (5 phase-gate `rf-qa` + post-completion `rf-qa` structural + `rf-qa-qualitative` operational, all PASS-after-fixes) + post-execution `/sc:reflect --mode post` (T1, calibrated 0.88, 0 regressions, 5 deviations classified under §10 taxonomy).

### cliEval — Phase 5+6 remediation (TASK-RF-20260522-153212)

#### Added (cliEval)

- `src/superclaude/cli/eval/exit_codes.py` with exactly 4 canonical exit codes (`SUCCESS=0`, `FAILURES=1`, `USAGE_ERROR=2`, `INTERRUPTED=3`). All 11 `*_EXIT_CODE` constants in the eval module re-export from here via top-of-file `from . import exit_codes as _exit_codes` + local `NAME: int = _exit_codes.VALUE` assignments (CC2 / OQ-2).
- `orchestrator.allocate_session_id(*, run_id, eval_id)` helper — the canonical session-id allocator; `commands.py::_run_one_spec` now threads `run_id` through and calls the helper instead of constructing `f"sess-{spec.id}"` ad-hoc (M5).
- `eval doctor --output-dir` Click option now carries `file_okay=False`, symmetric with `eval run --output-dir` (M6).
- Stderr WARNING emitted at the `_NullLifecycleExecutor` call site on every `eval run` until the production executor lands (M2 / CC3): `eval run: WARNING: _NullLifecycleExecutor active — non-production executor selected; run results MUST NOT be treated as authoritative.`
- User-facing operator guide at `docs/user-guide/eval-pipeline.md` covering all four subcommands, exit codes, output layout, and the AC12 scratch-root policy.

#### Changed (cliEval)

- `eval run --output-dir <X>` is now the OUTPUT ROOT: artifacts land at `<X>/.dev/eval-runs/<YYYY-MM-DD>/<run-id>/` (anchored via `compose_run_dir`) instead of a flat layout under `<X>` (H1 / FR-G4).
- `_format_run_summary_line` renders the full DM-012 taxonomy `P/F/S/E/I/T` (passed/failed/skipped/errored/interrupted/timeout) instead of eliding `ERRORED`/`INTERRUPTED`/`TIMEOUT` (H3).
- FR-G5 coverage gate now fails closed (`CoverageResult(passed=False, parse_error=...)`) on corrupt `~/.claude/settings.json` instead of silently passing (H2).
- `resolve_scratch_root("/tmp/eval-runs")` (bare allowlist prefix with no sub-path) now raises `ScratchRootViolation`; only strict sub-paths are accepted (H4 / AC12). Closes the AC12 tautology where the check would silently accept the prefix as a "match" of itself.
- Runtime allowlist extension now happens **before** any `mkdir(parents=True)` at both `commands.py::eval_run` and `isolation.py::HomeIsolation.setup` call sites (H5a, H5b / OPS-002 / NFR-SEC2). No filesystem write before allowlist validation.
- `EVAL_ID_PATTERN` (the FR-SCH2 schema regex) is now the single source of truth in `artifact_layout.py`; `loader.EVAL_ID_REGEX` is preserved as an import alias for backward-compat. The previously-private `_EVAL_ID_RE` (the path-safety regex) was renamed to `_EVAL_ID_PATH_SAFETY_PATTERN` to disambiguate the defense-in-depth layers (CC1 / OQ-1).
- Both `Reporter.write` and `write_aggregated_report` now emit `summary.yaml` alongside `summary.md` / `summary.json` via the shared `_write_artifact_set` helper (M4 — closes the previous +1 yaml divergence between the two writers).
- `RunTotals` keys derived from `EVAL_STATUSES` partitions in `models.py` (no hardcoded literals). New module-level constants: `PASSED_STATUSES`, `FAILED_STATUSES`, `SKIPPED_STATUSES` (M3).

#### Fixed (cliEval)

- The previously-blocking `NameError: '_new_run_id' is not defined` from `eval run` was already closed at PR #66 (`dce3c3cb`); the Phase 5+6 remediation confirmed the helpers (`_new_run_id` at `commands.py:1326`, `_default_output_dir` at `:1339`) are present and layered the canonical exit-code module, `orchestrator.allocate_session_id`, and the FR-G4 `compose_run_dir` anchoring on top. **B1 follow-up resolved.**
- Documentation drift across `docs/eval/{validation-commands,release-checklist,retention,runtime,retry,scratch-roots}.md` corrected per `.dev/audit-reports/docs-audit-2026-05-22.md`.

#### Notes (cliEval)

- `INTERRUPTED` canonical exit code is **`3`** (matches `signal_handler.EXIT_INTERRUPTED` + `tests/cli/eval/test_exit_codes.py` design-spec §4 docstring), not the POSIX `signal+128 = 130` convention. CI scripts keying off the SIGINT exit code should match `3` exactly. Rationale documented inline in `exit_codes.py`.
- AC matrix at `.dev/tasks/to-do/TASK-RF-20260522-153212/phase-outputs/reports/06-ac-matrix.md` maps every H/M/CC finding ID to its remediation step, test, and verification evidence. PG-FINAL composite task-integrity gate verdict: PASS at cycle 1 (22/22 spec rows + 6/6 auxiliary VALIDATION_REQUIREMENTS checks).

---

### Added

- **Context Freshness System** (`src/superclaude/hooks/scripts/freshness-*.sh`) — seven active shell hooks plus `install_hooks.py` that:
  - Inject a `<session-context>` envelope on every user prompt (turn counter, Δ-since-last-prompt, dirty-git probe, background-agent count).
  - Block `Edit` / `Write` / `mcp__serena__replace_*` / `mcp__serena__insert_*_symbol` against files that have not been Read in the last 30 minutes.
  - Track every Read into `~/.claude/state/reads.jsonl`.
  - Emit telemetry to `~/.claude/logs/freshness-hook.jsonl` for week-1 tuning.
- New `superclaude install` step (`install_hooks`) — atomically copies hook scripts to `~/.claude/hooks/` and additively merges hook registrations into `~/.claude/settings.json` (existing user hooks preserved; backup at `~/.claude/settings.json.bak.<ISO-8601>` before any write).
- `make sync-dev` now also syncs `src/superclaude/hooks/scripts/*.sh` and `src/superclaude/scripts/session-init.sh` into `.claude/hooks/` for local development.
- Context freshness discipline section appended to `src/superclaude/core/CLAUDE.md` — codifies the five content-signal triggers (S1–S5) for citations that hooks cannot catch.

### Fixed

- `src/superclaude/hooks/hooks.json` `session-init.sh` command path changed from the fragile relative `./scripts/session-init.sh` to `~/.claude/hooks/session-init.sh` (Option B from `docs/analysis/hooks-json-relative-path-issue.md`).
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh` now allows `Write` to nonexistent paths via a new `create_allowed` decision (Proposal A from `freshness-hook-fix-debate.md`). Resolves the catch-22 where the gate blocked new-file creation because there was no prior `Read`, and the `Read` itself failed because the file did not exist. `Edit` and `Write` against existing-but-unread files continue to block (`no_prior_read`). New telemetry reason `create_allowed` appears in `~/.claude/logs/freshness-hook.jsonl`. Defense-in-depth regression guard added: `tests/cli/test_install_hooks.py::test_real_hooks_json_gates_write_in_pre_tool_use` pins the matcher.

### Known v1 limitation

- **External-modification detection is not active in v1.** The design called for a `FileChanged` hook to populate `~/.claude/state/changes.jsonl` and feed the `external_change` block reason in the freshness gate. Live probing in T05.01 revealed that Claude Code's `FileChanged` matcher only accepts pipe-separated literal filenames (not regex, not "watch all"), so the design's `matcher: ".*"` registration silently watched nothing. The FileChanged registration has been removed from v1; the `freshness-file-changed.sh` script remains in `src/` for v1.5 re-implementation. The `freshness-pre-edit.sh` gate still blocks on `no_prior_read` and `read_too_old`, which cover the two highest-impact stale-fact scenarios.
- **`Write` to nonexistent files is blocked.** The freshness gate fires on any `Write` target with no prior Read tracker, which is correct per the design (the gate doesn't check file existence). For fresh-session new-file creation, use Bash heredocs (`cat > new_file <<'EOF'…EOF`). v1.5 may add a "Write to nonexistent path → allow" branch.

### v1.5 work items (freshness-system)

- **FileChanged redesign.** Two viable approaches: (a) static per-project watch list via `|`-separated literal filenames in `matcher`; (b) dynamic via `hookSpecificOutput.watchPaths` returned from `PostToolUse(Read)` — needs a fresh probe to confirm Claude Code accepts watchPaths from non-FileChanged events. After redesign, re-run Test 1 to verify `external_change` block reason fires correctly.
- **`Write`-to-new-file refinement.** Add a "if target path does not exist on disk, allow" branch to `freshness-pre-edit.sh`. Verify the change doesn't introduce a false-allow path (e.g., for race conditions where file was deleted between Read and Write).
- **`install_hooks --no-orphans` flag.** Exclude scripts from the copy list that aren't currently registered in `src/superclaude/hooks/hooks.json`. Cleaner for strict-only deployments; preserves current v1 behavior by default. Today the package copies `freshness-file-changed.sh` even though it's unregistered.
- **`reads.jsonl` rotation.** File grows unbounded; PreToolUse gate scans it on every Edit. Design §2.1 calls for keeping the oldest 3 sessions; implement before users accumulate >10K rows.
- **`session_id` sanitization.** Hook scripts interpolate `session_id` into filenames without a regex check. `validate_session_id()` helper exists in `install_hooks.py` but isn't called by the hook scripts themselves. Defense-in-depth hardening; low priority since Claude Code session_ids are platform-generated UUIDs.

### Notes

- Hooks are user-scope only (`~/.claude/settings.json`). Repo-local hooks are silently bypassed when `--add-dir` is used. To opt out, remove the relevant entries from `~/.claude/settings.json` and delete the corresponding scripts from `~/.claude/hooks/`. See [docs/user-guide/freshness-hooks.md](docs/user-guide/freshness-hooks.md).
