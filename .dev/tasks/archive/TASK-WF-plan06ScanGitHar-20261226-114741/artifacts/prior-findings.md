review: 3 of 4

## In plain words

Background: This is the re-review of the repaired plan for issue 1779, part 06 (the crash recovery scan and its git helper must not let a scanned project make git start a program). One independent reviewer (observed model claude-sonnet-5-6) compared the repaired plan with the plan before the repair and with the ten blocking findings of the review before. This section was added by the coordinator of the review; everything below it is the reviewer's text, unchanged.
What each answer does: No answer needed. All ten earlier blocking findings are closed. One new blocking finding (F1) came with the repair: the helper's commands, as now written, are no longer covered by the skill's pre-approved tool entry, while the plan says they are. It is repaired on a copy and reviewed once more (review 4 of 4, the last one allowed).
Risks: Nothing was run. How Claude Code matches a pre-approved tool entry against a quoted absolute path was not tried; if it expands `~` and ignores quotes, F1 falls away. Four Medium findings and one Note are recorded and not repaired in this round.

## Step 1: evidence block

Source: the supplied `diff -w`. Line numbers are from the baseline (BEFORE) and the candidate (AFTER). The changed wording was checked with Grep in its own file. "..." shortens text.

### BEFORE (baseline)

```
6:   slug: TASK-WF-plan06ScanGitHar-20261226-102112
24:  - Installed files never tell an agent to read a `src/superclaude/...` path. ... and the project copy `.claude/skills/sc-crash-recovery/scripts/<name>` second.
46:  ... With Proof `planted`: ... `diff.external`; `diff.<name>.command`; `diff.<name>.textconv`; `gpg.program` together with `log.showSignature` ...; `format.pretty` holding a signature placeholder on a signed commit; ...
68:  ... a `.git` folder that is not a git folder does not stop it. The search ends without a repository, as git's own does, ...
69:  - Not checked. Each case named in the next four bullets ends with status 4 ...
70:  ... the folder it names is not a git folder (it holds no `HEAD`), or a `commondir` file cannot be read ...
72:  ... Each is read with `git config --file <file> --list`, started from inside the private folder. ...
74:  ... (`git config --list --show-origin`, which follows includes that have no condition); ... each file is read once with `git config --file <file> --list`; a file that exists and cannot be read, ... counts as a failed read. ...
81:  ... and a path inside a bare repository nested in a work tree (B5): `is-repo` prints `false` ...
85:  ... and one that names a folder that is not a git folder (M12); another owner (...). Each: ...
86:  ... an included file that exists and cannot be read (mode 000; skipped when the test runs as root). Each: ...
101: ... found beside the scan script (the folder of `BASH_SOURCE`). Write the new tests ...
134: - The prompt's command list becomes six lines, each starting with `~/.claude/skills/sc-crash-recovery/scripts/guarded_git.sh '<PROJECT_PATH>'` ... when that file does not exist, run the project copy `.claude/skills/sc-crash-recovery/scripts/guarded_git.sh` the same way.
136: ... in a project that sets line-ending or file-mode rules they can differ from what git prints there."
138: ... starts with `- ~/.claude/skills/sc-crash-recovery/scripts/guarded_git.sh '<PROJECT_PATH>' `; ... the project copy is named; no line of the prompt holds `git -C` or `git -c`. ...
155: ... A control step runs the plain git command that the entry affects and asserts that the marker appears. ...
161: ... `test_repository_settings_are_not_visible_to_guarded_git` fails and at least one named case of `test_no_entry_of_the_guard_list_starts_a_program` fails. ...
```

### AFTER (candidate)

```
6:   slug: TASK-WF-plan06ScanGitHar-20261226-113408
24:  ... The helper prompt is the one exception: the skill gives it the script folder, and it names neither copy (M2).
46:  ... With Proof `not visible`: `diff.external`, `diff.<name>.command`, `diff.<name>.textconv` and `format.pretty`, and any other entry that none of the ten command lines can start (M4); ...
68:  ... A folder whose `.git` folder holds a `commondir` file is not checked, with the reason `the .git folder names another git folder`, whatever else it holds (M8). ... when it holds a `commondir` file, `objects` and `refs` are looked for in the folder that file names, M8 ... A `.git` folder that cannot be read does not stop it either; but when the search passed one of these two and finds no repository, the case is not checked, with the reason `the .git entry names no git folder`, instead of the answer of the next sentence (M7). ...
69:  - Not checked. Each case named in the next four bullets, or as not checked in the bullet above (M7, M8), ends with status 4 ...
70:  ... the folder it names is not a git folder (its `HEAD` holds no `ref: refs/` line and no object id, or the shared folder, the one its `commondir` file names and else the folder itself, lacks `objects` or `refs`; M6), ...
72:  ... Each is read with `git config --file <file> --list -z`, ... Every settings listing of this script uses `-z`: each record ends with a NUL character, and a setting's name ends at the first line end, never at an equals sign (M10). ...
74:  ... (`git config --list -z --show-origin` (M10), ...); ... `git config --file <file> --list -z` (M10); a named path that starts with `%(`, or with `~` but not `~/`, none of which is taken as relative (M9), a file that exists and cannot be read, ... counts as a failed read. ...
81:  ... and a path inside the git folder of a linked worktree, which holds a `commondir` file (M8): `is-repo` prints `false` ...
85:  ... with a case each for a folder without `objects` and `refs`, an empty `HEAD` and a `HEAD` of garbage (M6); ... a damaged `.git` folder and one that cannot be read (...), each with no repository above it (M7); a `.git` folder with a `commondir` file, with and without its own `objects` and `refs` (M8). ...
86:  ... an include path of the form `~name/` and one of the form `%(prefix)/` (M9). ... Two more cases (M10): a filter whose name holds an equals sign ... a repository setting whose value holds a line end followed by `core.worktree=/elsewhere` answers all four.
101: ... (the folder of `BASH_SOURCE`, made absolute before the scan changes into the project; no other folder is used) (M1). ...
118: - `test_scan_runs_only_its_own_guarded_call` (M1): the scan, started by a relative path from a folder outside the scanned project, scans a project that holds a planted `guarded_git.sh` at the same relative path; the plant does not run.
135: ... each starting with `'<SCRIPTS_DIR>/guarded_git.sh' '<PROJECT_PATH>'` ... when that file does not exist, run no command and return only "git state not checked: guarded_git.sh is not installed" (M2). `<SCRIPTS_DIR>` is the folder the skill started the scan from, given to the helper as an absolute path (M2).
137: ... Give the git-state investigator, as `<SCRIPTS_DIR>`, the absolute path of the folder you started the scan from." (M2)
139: ... starts with `- '<SCRIPTS_DIR>/guarded_git.sh' '<PROJECT_PATH>' `; ... no line of the prompt holds `git -C`, `git -c` or `.claude/skills/`; the not-installed sentence above is present (M2). ...
156: ... A control step runs, with plain git on the same repository, the one of the ten command lines through which the entry can start its program, and asserts that the marker appears (M5). ... `<SCRIPTS_DIR>` by the folder of the script under test (M2). ...
162: ... `test_repository_settings_are_not_visible_to_guarded_git` fails. The edit is reverted before the task ends, ...
```

## Prior blocking findings

| Id (what it was) | Status | Reason |
|---|---|---|
| M1 (scan could run a guarded script shipped by the project) | resolved | "made absolute before the scan changes into the project; no other folder is used", with a relative-path test at line 118. |
| M2 (helper fell back to the project copy) | resolved | "when that file does not exist, run no command", and the folder is "given to the helper as an absolute path". The repair brings a new problem (F1). |
| M3 (control run could not pass) | resolved | Only "`test_repository_settings_are_not_visible_to_guarded_git` fails" is now required; the planted-case clause is gone. |
| M4 (four planted entries could never fail) | resolved | All four are now under "Proof `not visible`", with "any other entry that none of the ten command lines can start". |
| M5 (control step could use another git command) | resolved | The control is now "the one of the ten command lines through which the entry can start its program". |
| M6 (a half-built folder behind a `.git` file passed) | resolved | It is refused when "its `HEAD` holds no `ref: refs/` line and no object id, or the shared folder ... lacks `objects` or `refs`", with cases at line 85. A linked worktree still passes. |
| M7 (damaged `.git` folder answered silently) | resolved | "when the search passed one of these two and finds no repository, the case is not checked". |
| M8 (`commondir` inside a `.git` folder) | resolved | "A folder whose `.git` folder holds a `commondir` file is not checked", with tests for both forms and for a path inside a linked worktree's git folder. |
| M9 (other include path forms skipped) | resolved | A path that "starts with `%(`, or with `~` but not `~/`" now "counts as a failed read". |
| M10 (settings read as plain lines) | resolved | "Every settings listing of this script uses `-z`" and a name ends "never at an equals sign". |

## Findings

| Id | Grade | origin | Finding and correction | Citations |
|---|---|---|---|---|
| F1 | Blocking (Decision): | changed | The repair of M2 leaves the plan's reason for the permission change false. The helper's commands now start with a quote and an absolute folder (`'/home/.../scripts/guarded_git.sh'`). The only pre-approval left for them is written `Bash(~/.claude/skills/sc-crash-recovery/scripts/*)`, and that text does not begin such a command. **An implementer who follows the stated text as written builds a skill that drops the two git entries, adds none, and has a helper whose six commands are not pre-approved, and this is wrong because the plan says the remaining entry "already covers the guarded call".** The helper would then stop at a permission question, or be refused where nobody can answer, and report no git state. Correction, one of two. (a) When the scan was started from the installed copy, give the helper `~/.claude/skills/sc-crash-recovery/scripts` and write the script path without quotes so `~` expands (a `~` path is in the home folder, not the project, so M2 stays closed). Keep the absolute path for the project copy and say that it asks. (b) Keep the command form, delete the "already covers" claim and record that the six commands ask for permission. Either way the test texts at lines 139 and 156 follow. Limit: how Claude Code matches such a rule was not run. If it expands `~` and ignores the quotes, this finding falls away, but the plan shows no check of that. | Candidate 137: "already covers the guarded call". Candidate 135: "each starting with `'<SCRIPTS_DIR>/guarded_git.sh' '<PROJECT_PATH>'`" and "given to the helper as an absolute path". `src/superclaude/skills/sc-crash-recovery/SKILL.md:4`: "Bash(~/.claude/skills/sc-crash-recovery/scripts/*)" |
| F2 | Medium: | unchanged (exists today) | The skill still runs the project copy of the scan script, by a relative path, when the installed one is missing. The current folder is by default the scanned project, so a project that ships that file has it run. `<SCRIPTS_DIR>` then points into the project and the helper runs its `guarded_git.sh` too. I did not grade this as a safety blocker, although a project script would be started. The project's scan script has already run by then, so the plan adds no real exposure. This is a judgment call that you can overrule. If the skill text itself is loaded from the scanned project, nothing in this plan can help. Correction: do not run a project copy that lies inside the scanned project (except where the skill itself is developed), or record it as a known limit. | `SKILL.md:62`: "When that file does not exist, run the project copy". Candidate 135: "the folder the skill started the scan from" |
| F3 | Medium: | changed | Two refusal cases must be built so that git itself can still read its settings, or "`log` ... and `ls-files` ... still answer" fails. With a made-up user in `~name/`, git stops on every command; the previous review's probe script now uses such a made-up name. With a real user, git looks in that person's real home, against the temporary-HOME rule. An account with no real home (for example `nobody`) avoids both. The unreadable included file must likewise sit behind a condition that does not match. Correction: say both in line 86. Not run; this rests on how git behaves. | Candidate 86: "an include path of the form `~name/`". Candidate 23: "a temporary HOME". Prior review `artifacts/probe4.sh:36` |
| F4 | Medium: | changed | The new test for M1 cannot fail before the change, and nothing else shows it can fail at all. A script planted in the wrong place would pass forever. Correction: the test first runs the planted script by the same relative path from inside the project, asserts the marker appears, then removes it. | Candidate 118: "the plant does not run". Candidate 101: "record the ones that can fail before the change as failing" |
| F5 | Medium: | unchanged | The content test for `HEAD` was added only for the folder behind a `.git` file. A `.git` folder with an empty or garbage `HEAD` (a likely crash result) still counts as a repository, although git searches above it. With a repository above, the call fails where git answers. With none, `is-repo` answers true and git then errors, with no `not checked:` line. It refuses more, never less. Correction: apply the same `HEAD` test to a `.git` folder, so it is passed over and the M7 rule names it. | Candidate 68: "it holds a `HEAD` file, an `objects` folder and a `refs` folder". `source.md:60`: "git searches on above it" |
| F6 | Note: | changed | The new skill sentence names only the installed script, against the two-copies rule of line 24, and is untrue when the project copy was used. Correction: name the project copy second. | Candidate 24 and 137 |

## Follow-up candidates

- F2 (Medium): the scan's project-copy fallback can reach into the scanned project.
- F3 (Medium): the include cases at line 86 need an account without a real home, and a condition that does not match.
- F4 (Medium): the relative-path test needs a step proving the planted script would run.
- F5 (Medium): a `.git` folder with an unusable `HEAD`.
- F6 (Note): the skill sentence names one copy only.

## Coverage

**Read:**
- The candidate, the supplied diff, the prior report, `source.md` and the revision log.
- `bootstrap_scan.sh`, `SKILL.md`, and `investigators.md` lines 1 to 160.
- `tests/unit/test_crash_recovery_bootstrap.py`.
- The word pattern at `tests/skills/test_worker_contract.py:3298-3301`.
- The allow-list entry for this skill in `tests/skills/test_issue_worker_agents.py`, which is tied to a line the plan does not change.
- The prior review's `probe4.sh` and its output.

**Not done:**
- The baseline was not read in full. Its changed lines come from the diff and were checked with Grep.
- Nothing was run, the file hashes were not computed, and the earlier Medium and Note findings (M11 to M22) were not rechecked.
- Sending this report to `team-lead` with SendMessage was blocked by the launch-level guard hook, which stops messages to other agents in this session. I did not work around it, so this reply is the only copy.

**Your four questions:**
- **(a) Contradictions:** one real one (F1) and one of wording (F6).
  - The test texts of Tasks 4 and 5 agree with the new `<SCRIPTS_DIR>` form.
  - Line 138 still writes the new stash line in a short form, but its claim holds: the word pattern does not match `guarded_git.sh ... stash`.
  - Task 2's "seven" matches its seven tests. Task 3 now has six, and the new one is rightly left out of the fail-before list.
- **(b) `commondir` rule:** no ordinary repository or linked worktree is refused. Git puts `commondir` in a linked worktree's own git folder, which is reached through a `.git` file. A path inside that folder answers false, as intended.
- **(c) Named test cases:** the `-z` cases can pass as stated. The include cases can pass only if built as F3 says.
- **(d) Running a project script:** only through the scan's project-copy fallback, which exists today (F2). The new helper text has no fallback of its own.

verdict: FAIL

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "already covers the guarded call", "refs": [], "claim": "The helper's commands now start with a quoted absolute folder that the remaining pre-approval entry does not match, so the two git entries are removed on a false reason and the helper's commands are not pre-approved."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "safety", "anchor": "`<SCRIPTS_DIR>` is the folder the skill started the scan from, given to the helper as an absolute path (M2).", "refs": [], "claim": "Through the existing project-copy fallback of the scan, the script folder can lie inside the scanned project, whose scripts then run."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "an include path of the form `~name/` and one of the form `%(prefix)/` (M9)", "refs": [], "claim": "A made-up user name or an unconditional unreadable include stops git itself, so the expected log and ls-files answers fail."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "scans a project that holds a planted `guarded_git.sh` at the same relative path; the plant does not run.", "refs": [], "claim": "Nothing shows the new relative-path test can fail, so a misplaced plant would pass unnoticed."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "It holds a `.git` folder that is a git folder (it holds a `HEAD` file, an `objects` folder and a `refs` folder)", "refs": [], "claim": "A .git folder with an unusable HEAD counts as a repository although git searches above it."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "ask git only through `~/.claude/skills/sc-crash-recovery/scripts/guarded_git.sh`", "refs": [], "claim": "The new skill sentence names only the installed copy, which is untrue when the project copy was used."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
{"prior": "M4", "status": "resolved"}
{"prior": "M5", "status": "resolved"}
{"prior": "M6", "status": "resolved"}
{"prior": "M7", "status": "resolved"}
{"prior": "M8", "status": "resolved"}
{"prior": "M9", "status": "resolved"}
{"prior": "M10", "status": "resolved"}
```
