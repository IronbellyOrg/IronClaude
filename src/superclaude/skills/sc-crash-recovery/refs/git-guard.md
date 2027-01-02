# Git guard of the crash recovery scan

## In plain words

The crash recovery scan looks at a project that may have been left in any state, by anyone. Git can be told, by settings stored inside a repository, to start a program or to reach the network while it answers an ordinary question such as "what changed". This file records how the scan and its git-state investigator ask git so that nothing stored in the scanned project can start a program, which ways of doing so are known, and which test proves each one is closed. The scan and the investigator ask git only through `~/.claude/skills/sc-crash-recovery/scripts/guarded_git.sh` (project copy: `.claude/skills/sc-crash-recovery/scripts/guarded_git.sh`), called "the guarded call" below.

## Decision

Two designs were weighed.

- Design one: keep asking git inside the scanned repository and switch off, one by one, every setting that can start a program.
- Design two: never load the repository's own settings at all.

Design two is chosen. The guarded call builds a private git folder that holds its own settings file and only links to the repository's stored data, so no setting of the repository is ever loaded. The one-by-one flags that the scan used before stay in place as a second layer.

The reason: a list of settings can never be shown complete, and a call that loads none of them does not depend on the list.

The cost, point by point:

- The guarded call answers only a fixed set of questions.
- A repository whose format the private folder cannot mirror, whose settings include another file, name another work tree or say it has no work tree, or that belongs to another user, is reported as not checked.
- An exception the user made with git's `safe.directory` setting no longer applies, which is stricter than before.
- Settings of the repository that change how files compare (line-ending and file-mode rules) or what counts as untracked are not applied, so a count can differ from what git prints in that repository, and the same holds for what the user includes under a condition on the repository's folder.
- A setting of the repository with an unusable value is never loaded, so it cannot stop the call either; a value git rejects for a setting the call reads itself does stop it.
- So where a setting the call does not read holds a value that makes plain git stop, the guarded call still answers with a count or a commit. The owner accepted this cost on 2026-12-26 in the words "A3 - accept costs", the answer to a question that offered "Accept the cost", "Refuse first" and "Stop". No program of the scanned project can start in that case.

The cost of design one would have been larger: to stay safe without a complete list, the four git fields of the scan (`dirty_files`, `unstaged`, `untracked`, `last_commit`) and the git-state investigator would have been dropped.

## What is still read from the repository

These files are read as data. Reading them starts nothing.

| What is read | Why reading it starts nothing |
|---|---|
| The `.git` entry (a folder, or a file with one `gitdir:` line) | The guarded call reads it itself, without git, only to find the git folder. |
| `HEAD` | A copy is placed in the private folder; it names a branch or a commit. |
| `commondir` | One line naming the shared git folder of a linked worktree; read without git. |
| The settings files `config` and `config.worktree` | Read with `git config --file` while `GIT_DIR` is the private folder. That command prints names and values; it applies none of them. |
| The index, with its extensions | File monitor data is not used because the file monitor is off; the untracked cache and a split index are data. |
| The stored objects and references | Data. |
| The alternates file (`objects/info/alternates`) | It names more stored objects, which are data. |
| Replace references | Data, and switched off as well (`GIT_NO_REPLACE_OBJECTS=1`). |
| `info/exclude` and `.gitignore` | Lists of name patterns. |
| `.gitattributes` | An attribute can name a filter or a diff driver, but the program behind the name is a setting, and no setting of the repository is loaded. |

## Trusted, not closed

The user's own environment variables and the user's own user-level and system-level git settings are trusted. The guarded call does not close them: a program the user configured for their own git is the user's choice.

One rule is kept from before. When a filter program (`filter.<name>.clean` or `filter.<name>.process`) is named in the user's or the system's settings, also in a file those settings include under a condition, the guarded call skips the `status` and `diff` questions and says "a git filter program may be set", because those two questions would start that program on the project's files.

## The list

Every entry is a way in which a setting or a file of the scanned repository could start a program, reach the network, or send git into another repository or file. Proof is one of two words:

- `planted`: a program is planted through the entry; a control step shows plain git starts it; the scan and the investigator's commands do not.
- `not visible`: the setting is written into the repository; a control step shows plain git reads it; the git that the guarded call starts does not see it.

The Test column names a test of `tests/unit/test_crash_recovery_bootstrap.py` in the IronClaude repository, with its case in square brackets. Sources are manual pages of git 2.47.3.

| Entry | What it could start | Source | How it is closed | Proof | Test |
|---|---|---|---|---|---|
| `core.fsmonitor` | A file monitor program, on every `status` and `diff` | git-config(1), core.fsmonitor | No repository setting is loaded; second layer `-c core.fsmonitor=false` | planted | test_no_entry_of_the_guard_list_starts_a_program[fsmonitor] |
| The hooks folder of the git folder (hook `post-index-change`) | A hook program when the index is written | githooks(5), post-index-change | The private folder has no hooks folder; `GIT_OPTIONAL_LOCKS=0` writes no index; second layer `-c core.hooksPath=/dev/null` | planted | test_no_entry_of_the_guard_list_starts_a_program[hooks-folder] |
| `core.hooksPath` (hook `post-index-change`) | A hook program in a folder the repository names | git-config(1), core.hooksPath | No repository setting is loaded; second layer `-c core.hooksPath=/dev/null` | planted | test_no_entry_of_the_guard_list_starts_a_program[hooks-path] |
| `filter.<name>.clean`, with an attribute file that names the filter | A filter program on changed files, during `status` and `diff` | gitattributes(5), filter | No repository setting is loaded; when the name is found in the settings read as data, `status` and `diff` are not asked | planted | test_no_entry_of_the_guard_list_starts_a_program[filter-clean] |
| `filter.<name>.process`, with an attribute file that names the filter | A long-running filter program, during `status` and `diff` | gitattributes(5), filter.<driver>.process | As the row above | planted | test_no_entry_of_the_guard_list_starts_a_program[filter-process] |
| `gpg.program` together with `log.showSignature`, on a signed commit | A signature checker, during `log` | git-config(1), gpg.program and log.showSignature | No repository setting is loaded; `--no-show-signature`; the one accepted format asks for no signature; second layer `-c log.showSignature=false` | planted | test_no_entry_of_the_guard_list_starts_a_program[gpg-program] |
| A partial copy that fetches a missing object: `extensions.partialClone`, `remote.<name>.promisor`, `remote.<name>.url`, `protocol.<name>.allow` | A transport program or a network connection, when a stored object is missing | gitrepository-layout(5), partialClone; git-config(1), remote.<name>.promisor | No repository setting is loaded, so no remote is known; `GIT_NO_LAZY_FETCH=1` | planted | test_no_entry_of_the_guard_list_starts_a_program[partial-clone] |
| A nested repository whose own settings plant a program: `submodule.recurse`, `status.submoduleSummary`, `diff.submodule` | Git entering the nested repository and loading its settings | git-config(1), submodule.recurse; gitsubmodules(7) | `--ignore-submodules=all` on `status` and `diff`; no repository setting is loaded; second layer `-c submodule.recurse=false` | planted | test_no_entry_of_the_guard_list_starts_a_program[nested-repository] |
| `include.path` in the repository's settings | Loading another settings file, which can hold any entry of this list | git-config(1), Includes | A repository whose settings include another file is not checked | planted | test_no_entry_of_the_guard_list_starts_a_program[include-path] |
| `includeIf.<condition>.path` in the repository's settings | As the row above, under a condition | git-config(1), Conditional includes | As the row above | planted | test_no_entry_of_the_guard_list_starts_a_program[include-if] |
| The per-worktree settings file (`extensions.worktreeConfig`, `config.worktree`) | Loading a second settings file of the repository | git-worktree(1), CONFIGURATION FILE; git-config(1), extensions.worktreeConfig | The file is read as data only; no repository setting is loaded | planted | test_no_entry_of_the_guard_list_starts_a_program[worktree-config] |
| A `.git` file whose `gitdir:` line points at another git folder | Loading the settings of that other git folder | gitrepository-layout(5), gitdir | The line is read without git; the settings of the folder it names are read as data only | planted | test_no_entry_of_the_guard_list_starts_a_program[gitdir-file] |
| `diff.external` | An external diff program, during `diff` | git-config(1), diff.external | No repository setting is loaded; `--no-ext-diff` | not visible | test_repository_settings_are_not_visible_to_guarded_git[diff.external] |
| `diff.<name>.command` | An external diff program for files with that attribute | git-config(1), diff.<driver>.command | No repository setting is loaded; `--no-ext-diff` | not visible | test_repository_settings_are_not_visible_to_guarded_git[diff.probe.command] |
| `diff.<name>.textconv` | A conversion program for files with that attribute | git-config(1), diff.<driver>.textconv | No repository setting is loaded; `--no-textconv` | not visible | test_repository_settings_are_not_visible_to_guarded_git[diff.probe.textconv] |
| `format.pretty` | A signature checker, through a format that asks for a signature | git-config(1), format.pretty | No repository setting is loaded; the guarded call accepts one format only | not visible | test_repository_settings_are_not_visible_to_guarded_git[format.pretty] |
| `pretty.<name>` | As the row above, through a named format | git-config(1), pretty.<name> | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[pretty.probe] |
| `filter.<name>.smudge` | A filter program when files are written to the work tree | gitattributes(5), filter | No repository setting is loaded; no question writes a file | not visible | test_repository_settings_are_not_visible_to_guarded_git[filter.probe.smudge] |
| `core.pager` | A pager program | git-config(1), core.pager | No repository setting is loaded; `--no-pager` | not visible | test_repository_settings_are_not_visible_to_guarded_git[core.pager] |
| `pager.<cmd>` | A pager program for one command | git-config(1), pager.<cmd> | No repository setting is loaded; `--no-pager` | not visible | test_repository_settings_are_not_visible_to_guarded_git[pager.log] |
| `gpg.<format>.program` | A signature checker for one signature format | git-config(1), gpg.<format>.program | No repository setting is loaded; no signature is asked for | not visible | test_repository_settings_are_not_visible_to_guarded_git[gpg.x509.program] |
| `core.sshCommand` | A program in place of ssh, on a network connection | git-config(1), core.sshCommand | No repository setting is loaded; no question reaches the network | not visible | test_repository_settings_are_not_visible_to_guarded_git[core.sshCommand] |
| `alias.<name>` | Any program, when the alias is used as a command | git-config(1), alias.* | No repository setting is loaded; only fixed questions are accepted | not visible | test_repository_settings_are_not_visible_to_guarded_git[alias.probe] |
| `core.gitProxy` | A proxy program, on a network connection | git-config(1), core.gitProxy | No repository setting is loaded; no question reaches the network | not visible | test_repository_settings_are_not_visible_to_guarded_git[core.gitProxy] |
| `credential.helper` (also in its per-address form) | A credential program, on a network connection | git-config(1), credential.helper | As the row above; `GIT_TERMINAL_PROMPT=0` | not visible | test_repository_settings_are_not_visible_to_guarded_git[credential.helper] |
| `core.askPass` | A password prompt program | git-config(1), core.askPass | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[core.askPass] |
| `http.proxy` (and the other `http.*` settings) | A network connection through an address the repository names | git-config(1), http.proxy | No repository setting is loaded; no question reaches the network | not visible | test_repository_settings_are_not_visible_to_guarded_git[http.proxy] |
| `url.<base>.insteadOf` | A network connection to a rewritten address | git-config(1), url.<base>.insteadOf | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[url.probe.insteadOf] |
| `core.editor` | An editor program, for commands that open one | git-config(1), core.editor | No repository setting is loaded; no such command is run | not visible | test_repository_settings_are_not_visible_to_guarded_git[core.editor] |
| `sequence.editor` | An editor program for a rebase list | git-config(1), sequence.editor | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[sequence.editor] |
| `core.alternateRefsCommand` | A program that lists references of an alternate | git-config(1), core.alternateRefsCommand | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[core.alternateRefsCommand] |
| `merge.<name>.driver` | A program that joins two versions of a file | git-config(1), merge.<driver>.driver | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[merge.probe.driver] |
| `difftool.<tool>.cmd` | A diff viewer program | git-config(1), difftool.<tool>.cmd | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[difftool.probe.cmd] |
| `difftool.<tool>.path` | A diff viewer program, by its path | git-config(1), difftool.<tool>.path | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[difftool.probe.path] |
| `diff.tool` | A diff viewer program, by its name | git-config(1), diff.tool | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[diff.tool] |
| `diff.guitool` | A diff viewer program, by its name | git-config(1), diff.guitool | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[diff.guitool] |
| `mergetool.<tool>.cmd` | A program that resolves conflicts | git-config(1), mergetool.<tool>.cmd | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[mergetool.probe.cmd] |
| `mergetool.<tool>.path` | A program that resolves conflicts, by its path | git-config(1), mergetool.<tool>.path | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[mergetool.probe.path] |
| `merge.tool` | A program that resolves conflicts, by its name | git-config(1), merge.tool | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[merge.tool] |
| `merge.guitool` | A program that resolves conflicts, by its name | git-config(1), merge.guitool | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[merge.guitool] |
| `browser.<tool>.cmd` | A web browser program | git-config(1), browser.<tool>.cmd | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[browser.probe.cmd] |
| `browser.<tool>.path` | A web browser program, by its path | git-config(1), browser.<tool>.path | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[browser.probe.path] |
| `web.browser` | A web browser program, by its name | git-config(1), web.browser | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[web.browser] |
| `help.browser` | A web browser program for help pages | git-config(1), help.browser | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[help.browser] |
| `man.<tool>.cmd` | A manual viewer program | git-config(1), man.<tool>.cmd | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[man.probe.cmd] |
| `man.<tool>.path` | A manual viewer program, by its path | git-config(1), man.<tool>.path | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[man.probe.path] |
| `man.viewer` | A manual viewer program, by its name | git-config(1), man.viewer | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[man.viewer] |
| `gc.recentObjectsHook` | A program run while old objects are removed | git-config(1), gc.recentObjectsHook | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[gc.recentObjectsHook] |
| `uploadpack.packObjectsHook` | A program run while the repository is served | git-config(1), uploadpack.packObjectsHook | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[uploadpack.packObjectsHook] |
| `gpg.ssh.defaultKeyCommand` | A program that prints a signing key | git-config(1), gpg.ssh.defaultKeyCommand | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[gpg.ssh.defaultKeyCommand] |
| `guitool.<name>.cmd` | A program started from the graphical tool | git-config(1), guitool.<name>.cmd | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[guitool.probe.cmd] |
| `interactive.diffFilter` | A program that colours a diff in interactive commands | git-config(1), interactive.diffFilter | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[interactive.diffFilter] |
| `sendemail.smtpServer` | A mail program, when the value is a path | git-config(1), sendemail.smtpServer | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[sendemail.smtpServer] |
| `sendemail.toCmd` | A program that prints mail addresses | git-config(1), sendemail.toCmd | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[sendemail.toCmd] |
| `sendemail.ccCmd` | A program that prints mail addresses | git-config(1), sendemail.ccCmd | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[sendemail.ccCmd] |
| `sendemail.headerCmd` | A program that prints mail headers | git-config(1), sendemail.headerCmd | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[sendemail.headerCmd] |
| `imap.tunnel` | A program used as a tunnel to a mail server | git-config(1), imap.tunnel | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[imap.tunnel] |
| `instaweb.httpd` | A web server program | git-config(1), instaweb.httpd | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[instaweb.httpd] |
| `instaweb.browser` | A web browser program | git-config(1), instaweb.browser | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[instaweb.browser] |
| `tar.<format>.command` | A program that packs an archive | git-archive(1), tar.<format>.command | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[tar.probe.command] |
| `remote.<name>.uploadpack` | A program on the other side of a fetch | git-config(1), remote.<name>.uploadpack | No repository setting is loaded; no question reaches the network | not visible | test_repository_settings_are_not_visible_to_guarded_git[remote.probe.uploadpack] |
| `remote.<name>.receivepack` | A program on the other side of a send | git-config(1), remote.<name>.receivepack | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[remote.probe.receivepack] |
| `remote.<name>.vcs` | A transport helper program | git-config(1), remote.<name>.vcs | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[remote.probe.vcs] |
| `remote.<name>.proxy` | A network connection through an address the repository names | git-config(1), remote.<name>.proxy | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[remote.probe.proxy] |
| `remote.<name>.pushurl` | A network connection to an address the repository names | git-config(1), remote.<name>.pushurl | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[remote.probe.pushurl] |
| `fetch.bundleURI` (and `transfer.bundleURI`) | A download from an address the repository names | git-config(1), fetch.bundleURI | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[fetch.bundleURI] |
| `bundle.<id>.uri` | A download from an address the repository names | git-config(1), bundle.<id>.uri | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[bundle.probe.uri] |
| `submodule.<name>.update` | A program, when the value starts with an exclamation mark | git-config(1), submodule.<name>.update | No repository setting is loaded; no nested repository is updated | not visible | test_repository_settings_are_not_visible_to_guarded_git[submodule.probe.update] |
| `submodule.<name>.url` | A connection to another repository | git-config(1), submodule.<name>.url | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[submodule.probe.url] |
| `core.attributesFile` | Git reading an attribute file outside the repository | git-config(1), core.attributesFile | No repository setting is loaded | not visible | test_repository_settings_are_not_visible_to_guarded_git[core.attributesFile] |
| `core.excludesFile` | Git reading a pattern file outside the repository | git-config(1), core.excludesFile | No repository setting is loaded | not visible | test_repository_settings_are_not_visible_to_guarded_git[core.excludesFile] |
| `diff.orderFile` | Git reading a file outside the repository, during `diff` | git-config(1), diff.orderFile | No repository setting is loaded | not visible | test_repository_settings_are_not_visible_to_guarded_git[diff.orderFile] |
| `mailmap.file` | Git reading a file outside the repository, during `log` | git-config(1), mailmap.file | No repository setting is loaded | not visible | test_repository_settings_are_not_visible_to_guarded_git[mailmap.file] |
| `blame.ignoreRevsFile` | Git reading a file outside the repository | git-config(1), blame.ignoreRevsFile | No repository setting is loaded; no such command is run | not visible | test_repository_settings_are_not_visible_to_guarded_git[blame.ignoreRevsFile] |
| `commit.template` | Git reading a file outside the repository | git-config(1), commit.template | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[commit.template] |
| `fsck.skipList` | Git reading a file outside the repository | git-config(1), fsck.skipList | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[fsck.skipList] |
| `receive.fsck.skipList` | Git reading a file outside the repository | git-config(1), receive.fsck.skipList | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[receive.fsck.skipList] |
| `gitcvs.logFile` | Git writing a log file at a path the repository names | git-config(1), gitcvs.logFile | As the row above | not visible | test_repository_settings_are_not_visible_to_guarded_git[gitcvs.logFile] |

## Limits

The list is complete against the manual of git 2.47.3: every setting name that `git help --config` of that version prints was classed, and every class that can start a program, reach the network or send git into another repository or file has a row. It is not proven against git's source code. What a newer git adds is not covered until the list is redone. Because the guarded call loads no setting of the repository, a setting missing from the list is still not loaded; the list is the record of what was checked, not the protection itself.
