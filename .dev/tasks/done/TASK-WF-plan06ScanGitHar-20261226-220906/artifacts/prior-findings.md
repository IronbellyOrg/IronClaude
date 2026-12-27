review: 2 of 4

## In plain words (added by the coordinator of the review)

Background: This is the review of the plan for issue 1779, part 06 (the crash recovery scan and its git helper must not let a scanned project make git start a program) after the one extra repair round the coordinator allowed. One independent reviewer (observed model claude-sonnet-5-6) compared the repaired plan with the version before it. This section was added by the coordinator of the review; everything below it is the reviewer's text, unchanged (the reviewer's own plain-words section follows).
What each answer does: No answer needed inside this report. The earlier open point (H1: a format version or per-worktree switch value that git rejects) is repaired. The verdict is still FAIL: the reviewer found four more cases (H8, H9, H2, H10) in which the planned guard would answer for a repository where plain git stops. By the coordinator's order nothing more is changed; the findings go to the coordinator, who takes them to the owner.
Risks: The reviewer ran nothing. The coordinator of the review then tried the new cases with git 2.47.3 in a scratch folder with a scratch home folder (`artifacts/probe7.sh`, output `artifacts/probe7-output.txt` in this review's folder). Plain `git status` stops (status 128) on: format version 0 together with `extensions.objectFormat = sha1` or `extensions.refStorage = files`; `extensions.partialClone` or `extensions.objectFormat` with no value; `core.worktree` with no value; and the format version `-3g` (the typed read prints -3221225472 with status 0). So H8, H9 and H10 hold as described. The version `-1` is accepted by plain git, so the reviewer's correction for H10 ("refuse any version below 0") would refuse more than git, which is allowed. H2 was not tried: it is about how the plan's sentence can be read. None of these cases starts a program of the scanned project. The cases belong to one family: a setting that the guard reads as data, or never reads, holds a value that makes plain git stop. The plan's design never loads the scanned repository's settings, so for a setting the guard does not read itself this family cannot be closed by one more rule; the plan names that as a cost on its line 40. A second trial (`artifacts/probe8.sh`, output `artifacts/probe8-output.txt`) shows the size of that cost: with `core.compression = abc`, `core.filemode = maybe` or `core.abbrev = x` in the repository's settings, plain git called as today's scan calls it stops on `status`, `ls-files` and `log` (status 128), while the planned guard, which never loads these settings, would answer. The sentence that accepts this cost was written by the plan's author when the plan was rebuilt (section "Findings of the first plan review" of the plan's `source.md`); the text of part 06 itself says only that every check must refuse at least everything the code refuses today. Nobody with authority has accepted that cost yet.


## In plain words

Background: this re-reviews the plan for part 06 of issue 1779 (the crash recovery scan must not let a scanned project make git start a program) after one repair. The repair was for one blocker: the planned guard script answered for a project whose settings hold a value that plain git refuses.
What each answer does: the verdict is FAIL. A further repair round would tighten the guard's refusal rules in four places; accepting the plan as it stands would leave those four gaps.
Risks: in the four gaps the guard answers where git, run as today's scan runs it, stops. None starts a program. The git behaviour behind the new findings is from my knowledge of git's source; I ran nothing.

| Status | Result |
|---|---|
| DONE | Old blocker is fixed; four refusal gaps found. |
| NEXT | The coordinator decides on a further repair; a short git 2.47.3 trial in a scratch folder would confirm the gaps first. |

## Evidence block

BEFORE (baseline)
```text
< slug: TASK-WF-plan06ScanGitHar-20261226-115247
< - `## Decision`: the two designs of source item 3, the one chosen (the repository's settings are never loaded; the one-by-one flags stay as a second layer), the reason (a list of settings can never be shown complete; a call that loads none of them does not depend on the list), and the cost, each point in one sentence: the guarded call answers only a fixed set of questions; a repository whose format the private folder cannot mirror, whose settings include another file, name another work tree or say it has no work tree, or that belongs to another user, is reported as not checked; an exception the user made with git's `safe.directory` setting no longer applies, which is stricter than today; settings of the repository that change how files compare (line-ending and file-mode rules) or what counts as untracked are not applied, so a count can differ from what git prints in that repository, and the same holds for what the user includes under a condition on the repository's folder (M15); a setting of the repository with an unusable value is never loaded, so it cannot stop the call either (a `core.bare` value git rejects does, because the call reads it, M11). The cost of the other design is named by its facts (the four fields and the helper would be dropped), not by a path under `.dev/`.
< - The repository's settings, read as data. The files are `config` of the shared git folder and, when it exists, `config.worktree` of the worktree's own git folder. Each is read with `git config --file <file> --list -z`, started from inside the private folder. Every settings listing of this script uses `-z`: each record ends with a NUL character, and a setting's name ends at the first line end, never at an equals sign (M10). Not checked: a file that this read cannot read to its end (git's message, for example `bad config line`, stays on stderr; reason `the repository's settings cannot be read`); an `include.path` or `includeIf.<condition>.path` line in either file (reason `the repository's settings include another file`); `core.repositoryformatversion` above 1, an object format other than sha1, a reference storage other than files, or an `extensions.<name>` other than `worktreeConfig`, `partialClone`, `objectFormat` and `refStorage` (reason `the repository uses a format this check does not read`).
< - `test_guarded_call_names_what_it_does_not_check`: parametrized, each case asked from the top folder and from a subfolder. A settings file with a line that is not valid (git's `bad config line` message and the `not checked:` line); `core.repositoryformatversion = 2`; `extensions.objectFormat = sha256`; an unknown `extensions.<name>`; an `include.path` line in the repository's settings; `core.worktree` naming another folder (B6); `core.bare = true` in an ordinary repository (B2), also written `bare = yes`, as `bare` with no value, and as the rejected `bare = maybe` (M11); a `.git` file that names a missing folder and one that names a folder that is not a git folder (M12), with a case each for a folder without `objects` and `refs`, an empty `HEAD` and a `HEAD` of garbage (M6); another owner (a stand-in `id` first on `PATH` prints another number for `-u`, M14); a damaged `.git` folder and one that cannot be read (mode 000; skipped when the test runs as root), each with no repository above it (M7); a `.git` folder with a `commondir` file, with and without its own `objects` and `refs` (M8); a bare repository whose `config` is not valid (M12); a `TMPDIR` that names a regular file outside the project (M14). Each: `status` ends with status 4 and exactly one `not checked:` line with its reason, `is-repo` prints `false`, and the text `safe.directory` is not printed.
```

AFTER (candidate)
```text
> slug: TASK-WF-plan06ScanGitHar-20261226-121059
> - `## Decision`: the two designs of source item 3, the one chosen (the repository's settings are never loaded; the one-by-one flags stay as a second layer), the reason (a list of settings can never be shown complete; a call that loads none of them does not depend on the list), and the cost, each point in one sentence: the guarded call answers only a fixed set of questions; a repository whose format the private folder cannot mirror, whose settings include another file, name another work tree or say it has no work tree, or that belongs to another user, is reported as not checked; an exception the user made with git's `safe.directory` setting no longer applies, which is stricter than today; settings of the repository that change how files compare (line-ending and file-mode rules) or what counts as untracked are not applied, so a count can differ from what git prints in that repository, and the same holds for what the user includes under a condition on the repository's folder (M15); a setting of the repository with an unusable value is never loaded, so it cannot stop the call either (a value git rejects for a setting the call reads itself does stop it, M11, H1). The cost of the other design is named by its facts (the four fields and the helper would be dropped), not by a path under `.dev/`.
> - The repository's settings, read as data. The files are `config` of the shared git folder and, when it exists, `config.worktree` of the worktree's own git folder. Each is read with `git config --file <file> --list -z`, started from inside the private folder. Every settings listing of this script uses `-z`: each record ends with a NUL character, and a setting's name ends at the first line end, never at an equals sign (M10). Not checked: a file that this read cannot read to its end (git's message, for example `bad config line`, stays on stderr; reason `the repository's settings cannot be read`); an `include.path` or `includeIf.<condition>.path` line in either file (reason `the repository's settings include another file`); `core.repositoryformatversion` above 1, an object format other than sha1, a reference storage other than files, or an `extensions.<name>` other than `worktreeConfig`, `partialClone`, `objectFormat` and `refStorage` (reason `the repository uses a format this check does not read`). The version is read with `git config --file <file> --type=int --get core.repositoryformatversion` and `extensions.worktreeConfig` with `--type=bool`, from each of the two files that exists; only the number git prints is compared; a value either read rejects is not checked, with the reason `the repository's settings cannot be read` (H1).
> - `test_guarded_call_names_what_it_does_not_check`: parametrized, each case asked from the top folder and from a subfolder. A settings file with a line that is not valid (git's `bad config line` message and the `not checked:` line); `core.repositoryformatversion = 2`; that setting as `abc` and as `1k`, and `extensions.worktreeConfig = maybe` (H1); `extensions.objectFormat = sha256`; an unknown `extensions.<name>`; an `include.path` line in the repository's settings; `core.worktree` naming another folder (B6); `core.bare = true` in an ordinary repository (B2), also written `bare = yes`, as `bare` with no value, and as the rejected `bare = maybe` (M11); a `.git` file that names a missing folder and one that names a folder that is not a git folder (M12), with a case each for a folder without `objects` and `refs`, an empty `HEAD` and a `HEAD` of garbage (M6); another owner (a stand-in `id` first on `PATH` prints another number for `-u`, M14); a damaged `.git` folder and one that cannot be read (mode 000; skipped when the test runs as root), each with no repository above it (M7); a `.git` folder with a `commondir` file, with and without its own `objects` and `refs` (M8); a bare repository whose `config` is not valid (M12); a `TMPDIR` that names a regular file outside the project (M14). Each: `status` ends with status 4 and exactly one `not checked:` line with its reason, `is-repo` prints `false`, and the text `safe.directory` is not printed.
```

## Prior blocker

**H1 (the guard answered for a version or per-worktree switch value that git rejects): resolved**, origin=changed.
- Line 72 now reads both settings by type and refuses a rejected value.
- `abc` and `maybe` are rejected. `1k` reads as 1024, which is above 1.
- Line 85 adds all three test cases.

## Findings

| Id | Grade | origin | Finding and correction |
|---|---|---|---|
| H8 | Blocking (Decision): affects which repositories the guard answers | unchanged rule on changed line 72; breaks changed line 40 | **The format rule accepts settings that git refuses.** (1) Format version 0 with `extensions.objectFormat = sha1` or `extensions.refStorage = files`: git stops with "repo version is 0, but v1-only extension found". The guard sees an allowed name, an allowed value and a version not above 1, so it answers. (2) `extensions.partialClone` with no value: git stops; the guard allows the name. (3) `objectFormat` or `refStorage` with no value: git stops; "other than sha1" does not say whether no value counts. The private folder writes its own version-0 settings (line 71), so git never sees the bad ones. **Correction:** refuse `objectFormat` and `refStorage` unless the version is 1, refuse any listed extension with no value, and add test cases. |
| H9 | Blocking (Decision): affects the work tree rule | unchanged line 73; breaks changed line 40 | **A `core.worktree` key with no value is not refused in an ordinary repository.** Git stops with a missing-value error. The rule refuses "a `core.worktree` value that" names another folder, and this key has no value. Linked worktrees are covered by "any `core.worktree`". Line 40 says a rejected value of a setting the call reads stops it, which is untrue here. **Correction:** refuse a `core.worktree` record with no value and add the case. |
| H2 | Blocking (Decision), under the brief's rule for this question: affects bare repositories and paths inside a git folder | unchanged line 68; depends on changed line 72 | **The repaired reads may never run for a bare repository.** Line 68 asks for "one read" of its settings before answering "not a repository". Line 72 now needs a listing plus typed reads. An implementer who does the one listing answers silently for version `2` or `abc`, where today's scan prints "could not fully check" (`bootstrap_scan.sh:197-206`). No test catches it: the only bare case is a broken file. Line 91 argues for the strict reading for an unknown format, so under the general two-readings test this would be Medium. **Correction:** say every settings rule, typed reads included, applies on this path, and add version `2` and `abc` bare cases. |
| H10 | Blocking (Decision), under the brief's rule; very contrived | changed line 72 | **A hugely negative version is accepted.** For `core.repositoryformatversion = -3g`, I believe `--type=int` reads a 64-bit number and prints it, while git's startup reads a 32-bit number and stops as out of range. The printed number is not above 1, so the guard answers. **Correction:** refuse any printed version below 0 or above 1. |
| N1 | Note | changed line 72 | A missing key makes `--get` exit 1. The text speaks only of a rejected value. Reading exit 1 as rejection would refuse every ordinary repository, and `test_guarded_call_answers_like_plain_git` would fail loudly. |

**How to confirm H8, H9 and H10:** in a scratch folder with a scratch HOME, write each setting and run `git status`. The earlier trial (`probe6.sh`) did not cover these, and it did not run the typed reads.

## The four questions

**(a) Do lines 40, 72 and 85 agree with each other and the plan?**
- For the three H1 values, yes. `abc` and `maybe` give "settings cannot be read", and `1k` gives the unsupported-format reason.
- Status 4, one `not checked:` line and `is-repo` printing `false` match line 69.
- Task 2's parametrized test covers the new cases. Task 3 passes any refusal through, and Task 5 is unaffected.
- The acceptance lines of Tasks 1 to 3 still fit.
- The disagreements are line 40's claim against H8, H9 and H10, and line 68's "one read" against line 72 (H2).

**(b) Is the new rule buildable?** Yes, apart from the gaps above. I ran nothing.

| Input | `--type=int` (version) | `--type=bool` (switch) | How sure |
|---|---|---|---|
| Missing key | exit 1, no output | same | documented |
| Key present twice | last value | last value | documented. I believe an earlier bad value also aborts the read, from source. |
| `abc`, `maybe` | rejected | rejected | fairly sure |
| `1k` | 1024 | true | documented suffix; the bool result is less certain |
| Empty value | rejected | false | bool is documented; int is from memory |
| Key with no value | rejected | true | bool is documented; int is unsure |
| Negative number | printed as is | true | fairly sure; the out-of-range case (H10) is the least certain |

**(c) Can the guard still answer where git would stop?** Yes, in the cases H8, H9, H2 and H10. Of the old Medium findings:
- **H2** (bare repository rules) is such a case.
- **H3** (owner check has no test) is not: the text requires the check.
- **H4** (project copy of the scan script) is not about settings the guard reads.
- **H5** (two different `HEAD` tests) errs on the strict side.
- **H6** and **H7** (script paths in the skill text) are not about these settings.

Bad values in settings the guard never reads are outside this question. Line 40 and `source.md` already name that as an accepted cost.

**(d) Are earlier closed points reopened?** No.
- **M10 (settings read record by record):** the new reads print one converted number or true/false, and the listings are unchanged.
- **M11 (reading `core.bare`):** line 73 is unchanged.
- **M12 (answer "not a repository" only after the owner check and settings read):** both are still required. H2 is about how complete that read is.

## Follow-up candidates
No new Medium findings. The earlier report's H3 to H7 stay open as recorded and were not rechecked beyond question (c).

## Coverage
- **Read:** the review prompts, the whole candidate, baseline lines 38 to 87 and its slug line, the diff, the prior report, `source.md`, the revision log, `bootstrap_scan.sh`, `investigators.md`, and the earlier trial script and its output.
- **Self-check:** done with Read and Grep instead of `grep -nF`.
- **Not done:** no commands, no checksum checks, no codegraph, no git trials. `SKILL.md` and the test files were not read, since no changed line touches them.

verdict: FAIL

## Findings block
```findings-v1
{"id": "H8", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "or an `extensions.<name>` other than `worktreeConfig`, `partialClone`, `objectFormat` and `refStorage`", "anchor2": "a value git rejects for a setting the call reads itself does stop it", "refs": [], "claim": "The guard answers for a version-0 repository with objectFormat or refStorage, and for a listed extension with no value, although plain git stops."}
{"id": "H9", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "a `core.worktree` value that, resolved from the git folder, is not the folder that holds `.git` is not checked", "anchor2": "a value git rejects for a setting the call reads itself does stop it", "refs": [], "claim": "An ordinary repository whose core.worktree key has no value is answered although plain git stops."}
{"id": "H2", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "one read of the shared folder's `config`, made from inside the private folder as the settings bullet says", "refs": [], "claim": "A bare repository with an unsupported or rejected format version can get a silent not-a-repository answer where today's scan says it could not check."}
{"id": "H10", "severity": "MINOR", "blocking": true, "category": "other", "anchor": "only the number git prints is compared", "refs": [], "claim": "A negative format version beyond the 32-bit range would be accepted by the typed read and answered, although plain git stops."}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a value either read rejects is not checked", "refs": [], "claim": "The text does not say that a missing key, which makes the read exit 1, is not a rejected value."}
{"prior": "H1", "status": "resolved"}
```
