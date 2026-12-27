review: final, outside the 4-review cap

## In plain words

Background: This is the final review of the plan for issue 1779, part 06 (the crash recovery scan and its git helper must not let a scanned project make git start a program), after its one round of Medium repairs. One independent reviewer (observed model claude-sonnet-5-6) compared the plan with the version before that round. This section was added by the coordinator of the review; everything below it is the reviewer's text, unchanged.
What each answer does: No answer needed inside this report. The verdict is FAIL on one point (H1): the planned guard reads two repository settings itself (the format version and the per-worktree settings switch) but has no rule for a value git rejects, so it would answer for such a repository where today's code gets no answer. The rules allow no further automatic repair round, so the open point goes to the person who approves the plan.
Risks: The reviewer ran nothing. The coordinator of the review then tried H1 with git 2.47.3 in a scratch folder with a scratch home folder (`artifacts/probe6.sh`, output `artifacts/probe6-output.txt` in this review's folder): plain git stops on `core.repositoryformatversion = abc`, on `= 1k` (read as 1024) and on `extensions.worktreeConfig = maybe`, while a read of the same file as data prints the raw text with status 0. So H1 holds as described. No program of the scanned project is started in this case. Six Medium findings (H2 to H7) are recorded and not repaired.

## Evidence block
Line numbers are the candidate's. Long lines are shortened with "...".

BEFORE (baseline)
- 40: "...a count can differ from what git prints in that repository; a setting of the repository with an unusable value is never loaded, so it cannot stop the call either. ..."
- 68: "...(it holds a `HEAD` file, an `objects` folder and a `refs` folder)... every other question ends with status 3 and no output. Otherwise the search goes one folder up... at a file system boundary and at `/`..."
- 69: "...as not checked in the bullet above (M7, M8), ends with status 4..."
- 71: "...(mode 700, under `TMPDIR` or `/tmp`)..."
- 73: "...`core.bare` true in `config.worktree`, is not checked with the same two reasons."
- 81, 83, 85, 86, 118: the test texts without the cases listed for these lines under AFTER
- 136, 137, 139: no status-3 or git-failure prompt sentences, and no project-copy rule

AFTER (candidate)
- 40: "...and the same holds for what the user includes under a condition on the repository's folder (M15); a setting of the repository with an unusable value is never loaded, so it cannot stop the call either (a `core.bare` value git rejects does, because the call reads it, M11). ..."
- 68: "...a `HEAD` file that passes the `HEAD` test ... (F5) ... This answer is given only after the owner check on that folder and its shared folder and one read of the shared folder's `config` ... have passed ... (M12) ... (each resolved to its real path..., M17) ... another device number ... (M16)..."
- 69: "...(M7, M8, M12)..."
- 71: "...under `TMPDIR` when that is an absolute path whose real path is not inside the project's, else under `/tmp`, M19 ... `the private git folder cannot be built` (M14)..."
- 73: "...Each `core.bare` above is read with `git config --file <file> --type=bool --get core.bare` ... a value that command rejects ... is not checked ... (M11)."
- 81, 83, 85, 86, 118: new cases (F5, M16, M17, M19, M11, M12, M14, F3, M18, F4)
- 136: two new prompt sentences (M13)
- 137: wording for conditionally included settings (M15) and the project-copy rule (F2)
- 139: the test requires the M13 sentences

## Findings

| Id | Grade | origin | Finding (with the correction) | Citations |
|---|---|---|---|---|
| H1 | Blocking (Decision) | changed | **The new guard answers where today's code gives no answer.** It reads the settings `core.repositoryformatversion` and `extensions.worktreeConfig` itself, but has no rule for a value git rejects. The only version rule is "above 1", and the changed cost sentence names only `core.bare` as a value that stops the call. An implementer who follows the stated text as written builds a call that answers for `core.repositoryformatversion = abc` (or `1k`) and for `worktreeConfig = maybe`, and this is wrong because git stops on these values (it reads `1k` as 1024, an unsupported version), so today's scan gets no count and no commit. The git behaviour comes from my knowledge of git's source; I did not run it. The rule on line 72 is unchanged from the baseline. I tag this `changed` because the changed sentence on line 40 states the incomplete rule. **Correction:** read the version with `--type=int` and `worktreeConfig` with `--type=bool`. A rejected value is not checked, with `the repository's settings cannot be read`. Compare only the number git prints, because bash `[[ x -gt 1 ]]` on raw repository text can run a command. Add the cases `abc`, `1k` and `maybe`, and reword the bracket to cover every setting the call reads. | candidate:40 "a `core.bare` value git rejects does, because the call reads it"; candidate:72 "`core.repositoryformatversion` above 1"; candidate:19 "giving no answer where today's code gives none"; candidate:91 "an unknown repository format"; bootstrap_scan.sh:221-239 (a failed settings read skips `status` and `diff`; `ls-files` and `log` then fail too) |
| H2 | Medium | changed | Before answering `false` for a bare repository, the text asks only for one read of its `config` to have "passed". It does not say whether the format and include rules apply. Read narrowly, a bare repository with format version 2 gets a silent "not a repository", where today's scan prints "could not fully check". The acceptance line at 91 points to the strict reading. **Correction:** say all the settings rules apply, and add a version-2 bare case. | candidate:68 "one read of the shared folder's `config`"; candidate:85 "a bare repository whose `config` is not valid"; bootstrap_scan.sh:197-206 |
| H3 | Medium | changed | The new owner check before the `false` answer has no test. The other-owner case does not say it runs on a bare repository or a git-folder path, and the only new case for this rule is a broken `config`. **Correction:** add an other-owner case on a bare repository. | candidate:68 "only after the owner check on that folder and its shared folder"; candidate:85 |
| H4 | Medium | changed | The project-copy rule tests "inside a scanned project". Suppose the installed script is missing, the session runs at a repository's top folder and the path given is a subfolder. The top folder's `.claude` copy is outside the scanned folder, so it runs, although it belongs to the same untrusted repository. I do not grade this Safety: it needs a broken install, the session already runs inside that repository with its `.claude` settings, and today's text runs the copy in every case. **Correction:** "inside a scanned project or the repository that holds it". | candidate:137 "but only when it does not lie inside a scanned project" |
| H5 | Medium | changed | The new `HEAD` content test applies only to a `.git` folder. The "folder is itself a git folder" test still asks only that `HEAD` exists. A subfolder of a work tree holding a junk `HEAD`, `objects` and `refs` is treated as a git folder, while plain git goes on upward. This is stricter than today, not looser. **Correction:** use the same `HEAD` test in both places. | candidate:68 "it holds `HEAD`, `objects` and `refs`" |

## Unresolved
| Id | Grade | origin | Finding | Citations |
|---|---|---|---|---|
| H6 | Medium | unchanged | The new skill text names only the installed `guarded_git.sh`, against the plan's own rule "installed copy first, project copy second". It is also untrue when the scan ran from the project copy. The sentences after it pass the real folder, so behaviour is not affected. | candidate:137 "ask git only through"; candidate:24 |
| H7 | Medium | unchanged | The session-log helper still falls back to the project copy of `parse_session_log.py`, the same shape the new rule closes for the scan script. With no scan there are no session files to parse, so I found no clear path that runs it in the new "run no scan" branch. It is neither the scan nor a git command, so it is outside this part. | src/superclaude/skills/sc-crash-recovery/refs/investigators.md:64 "run the project copy" |

## Follow-up candidates
H2, H3, H4, H5, H6 and H7.

## Coverage
- **Read:** the diff, the candidate, `source.md`, `revision-log.md`, `bootstrap_scan.sh`, `SKILL.md`, `investigators.md` from line 80, `test_crash_recovery_bootstrap.py`, and the matching lines of `test_worker_contract.py` and of the whole skill folder.
- **Not read or done:** the baseline file (the supplied diff stood in) and the probe record `codegraph-grounding.md`. I ran no commands, no checksum check and no git probes.
- **Delivery:** my attempt to send this to `team-lead` was blocked by the launch-level guard hook, which forbids this session from messaging another agent. I did not try another route, so this reply is the only copy.
- **Agreement between sentences (question a):** the project-copy rule agrees with the script-folder wording and with the files Task 4 says it changes. The new `HEAD` test agrees with the Task 2 cases. The `core.bare` reading agrees with the cost sentence, apart from H1.
- **Can the new tests pass (question b):** from reading only, each can as written. None needs root, a real other user or the real home folder. The `~nobody` case needs only the standard account, and the unreadable-file case skips as root. The planted-script test needs a copy of the scripts in a temporary folder, which the text allows.
- **Tests and counts (question c):** only H3 lacks a test. The counts hold: seven tests in Task 2, four failing tests in Task 3 and four in Task 4. The project-copy sentence falls under "the new `SKILL.md` sentences".
- **Refusing less (question d):** no changed text refuses less than the baseline or today's code. The H1 gap was already in the baseline.

verdict: FAIL

## Findings block
```findings-v1
{"id": "H1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "so it cannot stop the call either (a `core.bare` value git rejects does, because the call reads it, M11)", "refs": [], "claim": "A repository with a rejected core.repositoryformatversion or extensions.worktreeConfig value is answered by the guarded call although today's code gets no answer for it."}
{"id": "H2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "one read of the shared folder's `config`, made from inside the private folder as the settings bullet says", "refs": [], "claim": "A bare repository with an unsupported format can get a silent not-a-repository answer where today's scan says it could not check."}
{"id": "H3", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "This answer is given only after the owner check on that folder and its shared folder", "refs": [], "claim": "An implementation that skips the owner check before answering false passes every named test."}
{"id": "H4", "severity": "MAJOR", "blocking": false, "category": "safety", "anchor": "but only when it does not lie inside a scanned project", "refs": [], "claim": "With a subfolder as the scanned path and a broken install, the repository top folder's own copy of the scan script is run."}
{"id": "H5", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "The folder is itself a git folder (it holds `HEAD`, `objects` and `refs`", "refs": [], "claim": "A work tree subfolder that only looks like a git folder is reported as not a work tree while plain git answers it."}
{"id": "H6", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "The scan and the git-state investigator ask git only through `~/.claude/skills/sc-crash-recovery/scripts/guarded_git.sh`", "refs": [], "claim": "The new skill text names only the installed script, against the plan's own rule to name the project copy second."}
{"id": "H7", "severity": "MAJOR", "blocking": false, "category": "safety", "anchor": "run no scan, start no git-state investigator, and list the scan and the git state as not checked", "refs": [], "claim": "The session-log parser's project-copy fallback is left without the rule the scan script now has."}
```
