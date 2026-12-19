# Review 1

Reviewer: independent, did not write the design. Base checked: worktree HEAD b675d633f (equals `origin/integration`). Nothing was dispatched, rerun, cancelled or written on GitHub; only `gh api ... contents`, `gh run view`, `gh issue view`, `gh pr view` and `--help` reads.

## Verdict

FAIL (one blocking finding, B1).

## Blocking findings

### B1. The default `main` cannot live in `SKILL.md` or anywhere in the skill folder: an existing pinned test forbids it (Decision)

- Design section: 2 (D3, D4), 4.1 (Shared skill parameters row `CODER_REF`), 4.5 (last bullet), 7 test 3 and the list of changed tests.
- Evidence:
  - `tests/skills/test_release_testing_protocol.py:623-627` (`test_no_file_of_the_skill_types_a_branch_name`): for every file returned by `skill_files()` (`:127-132`, which is every file under the skill folder, so `SKILL.md`, all refs, templates and all scripts) it asserts `re.findall(r"\b(?:integration|master|main)\b", text) == []`.
  - `SKILL.md:168` and `release-testing.md:69` (the equal Will Not bullet): "Type a branch name, or use the identity file anywhere but Wave 0."
  - The design writes (D4, last sentence) "The command file names no branch, so `main` is only in `SKILL.md`", and 4.5 names only the command test `tests/commands/test_release_testing_command.py:165`. The skill test at `:623` is never named. The list of changed tests in section 7 does not contain it.
- Consequence: the stated reason of D3/D4 is false. Writing `main` into the parameter table (or into the script header, or into any ref sentence) fails this existing test. Test 3 of the design ("read `CODER_REF` default `main` from the table of `SKILL.md`") cannot pass as written. The design also puts the skill in breach of its own Will Not Do bullet. Correcting this changes where the default of `CODER_REF` lives, which is a named decision and the brief's "defaults in one place".
- Exact correction: pick one and state it in section 2 and section 7.
  - (a) Keep `CODER_REF` = `main` in the parameter table, change `test_no_file_of_the_skill_types_a_branch_name` to exempt exactly that one table row (and say that the script header, refs and command carry no branch word), and reword the Will Not Do bullet in `SKILL.md` and in the command in the same words (for example "Type a branch name of the origin repository, ..."), so the parity test at `tests/commands/test_release_testing_command.py:173` still holds; or
  - (b) drop `CODER_REF` and the `--ref` argument and let the dispatch run on the default branch of the Coder repository (the workflow itself refuses any other ref, F2/D-01). The issue and the brief name `--ref main`, so (b) needs the owner's yes.
  - In either case add the `:623` test to the list of changed tests, and make test 3 read the value in the way (a) or (b) allows.

## Medium findings

### M1. Fallback run identification can report `run_ambiguous` every time (section 3.5 steps 2 and 4)

- Evidence: step 2 takes the baseline from `gh run list --workflow <file> --limit 20` with no event filter (all events, newest 20). Step 4 (no printed URL) lists `--event workflow_dispatch --limit 20` and requires "exactly one id outside the baseline". The two lists have different filters and windows. The workflow also runs on a 15 minute schedule (workflow lines 8 to 10), so older dispatch runs (for example run 49969847578, a dispatch of 17 Dec) fall outside the unfiltered 20-run window but inside the filtered one.
- Consequence: every old dispatch run beyond the baseline window counts as "new", so the fallback gives `uncertain run_ambiguous` and no version. It fails safe, but the no-URL path (the only path if gh prints no run URL; `gh workflow run --help` says the URL is returned only "if available") never works in a repository that has any older dispatch run. Test 5 would not catch it unless the fixture has more than 20 runs.
- Correction: take the baseline with the same query as the later poll (`--event workflow_dispatch --limit 20`, same JSON fields) in step 2, or compare `createdAt` with the time of the dispatch; add a fixture of 25 runs with an old dispatch run outside the unfiltered window.

### M2. The in-flight guard blocks the build of the final head when several fix pull requests merge in one cycle (sections 3.5 step 2, 4.1 Wave 3 step)

- Evidence: step 2 returns `uncertain dispatch_in_flight` for any run with event `workflow_dispatch` and status not `completed`, whatever its commit (F7: a run carries no IronClaude commit and an unfinished run has no readable log). The Wave 3 text starts a build after every `promote.sh merge`, in the background, without waiting. `refs/run.md:41` says "Several fix pull requests merged before one rerun are one cycle".
- Consequence: merge 1 starts a build for M2a; merge 2 happens while it still runs (up to 30 minutes plus queue); the second call prints `uncertain dispatch_in_flight` and starts nothing. The rows rerun on M2b with no build for the head they run on, contrary to the text in 4.2 that a live row waits for "the build line of the head it runs on". Section 6 does not list this case.
- Correction: in Wave 3 start the build once per cycle, for the `commit=` of the last merge before the rerun, and have the session wait for an earlier build it started itself (it holds that run's `dispatched run=<id>` line) before it starts the next; add a test of two `merge` lines in a row with the first run still `in_progress`. Alternatively state in section 6 that the build of an intermediate head is skipped and say which head the live rows then name.

### M3. The design says the generic tests "cover the new script", but several existing tests would fail and are not listed (section 7, changes to existing tests)

Each needs a stated change. Lines are in `tests/skills/test_release_testing_protocol.py` unless noted.
- `:106-118` `PLACEHOLDERS` does not contain `<M>`, `<CODER_REPO>`, `<CODER_WORKFLOW>`, `<CODER_REF>` (the placeholders of the step (e) command in 4.1); `:832` and `:843` assert every placeholder is in this set.
- `:805-820` `placeholder_values` and `:823-835` `concrete` have no value for those placeholders; the run at `:866` would exit 2 and count as a failure at `:868`.
- `:797` `command_forms` and `:248` `commands_of_text` match only `promote|file-tests|record`; `:119` `COMMAND` (named by the design) is not enough.
- `:848` asserts `"ROLES" in minimal` for every command line except `record.sh check`. The step (e) line takes no roles (3.1 usage), so this assertion fails; either the script takes roles or the test excepts it.
- `:899` `assert len(arms) == 10` becomes 11.
- `:917-920` (`test_every_refusal_token_the_text_names_is_one_the_scripts_refuse_with`): every backticked snake_case span of the text must be a refusal token, a result key, a pr-submit status or `not_run`. The new reaction and error-table rows backtick `not_started` (section 4.1), which is none of these.
- `:1012-1019`, `:1298-1302`: the script must print each line as a quoted literal that starts `TEMPLATE_BUILD done`, `TEMPLATE_BUILD failed` and so on (not one `printf 'TEMPLATE_BUILD %s'`), or the "line word" and "key word" tests fail. The design should say so.
- `tests/commands/test_release_testing_command.py:91`: `"`--commit <sha>` and `--team <path>`" in skill` pins the opening sentence of `SKILL.md:15`, which says the command validated only those two arguments. The design leaves that sentence untouched, so the skill never names the two new options in its intake paragraph; if it is reworded the pin must be kept.
- Correction: add each of these lines to the changed-test list of section 7 with its new expectation.

### M4. A hung `gh` call hangs the build helper and, through the Wave 2 wait, the live rows (sections 3.5, 4.1)

- Evidence: the only time bounds are the poll loop bounds (3.5, "Bounds"). Step 2 reads up to 20 logs in a row, step 6 reads one log, and every `gh` call is unbounded. `promote.sh` has the same pattern, but it does not make the later waves wait for it. The Wave 2 text says "wait for it if it is not printed yet" with no limit.
- Consequence: one stalled `gh run view --log` can hold the session before the first live row indefinitely, which contradicts "a failed Coder build must not stop release testing".
- Correction: wrap each `gh` call in `timeout <seconds>` (a script constant, read by the test like the other bounds), treat a timeout as `run_unreadable`, and put an overall bound on the step 2 scan.

### M5. One unreadable log of an old successful run blocks every dispatch (section 3.5 step 2)

- Evidence: step 2 walks the newest 20 successful runs and, when a log cannot be read, ends with `uncertain run_unreadable` and no dispatch. Logs of old runs expire (retention is a repository setting), and runs in the window can be days old (scheduled runs "every 7 to 15 hours", the issue's evidence).
- Consequence: while such a run stays in the 20-run window, release testing can never start a build, and a rerun cannot fix it.
- Correction: say how an unreadable log of a run older than the newest dispatch is treated (for example skip it and note it, since the worst result of dispatching is one more inactive version), or bound the scan to runs created after the commit date, and add a test.

### M6. The upstream project is refused only after the promotion, against the overview's "refused before anything is started" (sections 4.5, 3.2, 6; overview "Settings")

- Evidence: the command STOP rule (4.5) refuses a `--coder-repo` "that is not `owner/repo`". The upstream refusal sits in `parse_flags` (3.2) and so fires at step (e), after `PROMOTED`. Section 6 says "Bad parameter: stops this call only; nothing started".
- Consequence: an owner who types the upstream project as `--coder-repo` gets the whole promotion first and the refusal last; the overview promises the opposite. No dispatch happens, so nothing unsafe is done, but the promised order is wrong.
- Correction: add "a `--coder-repo` equal to the upstream project in any letter case" to the command STOP rules and to the Wave 0 checks, or change the overview sentence to say the script refuses it at step (e).

### M7. The "run it again later" sentence is false for a failed or cancelled earlier build (section 4.1 reactions row; section 6 last rows)

- Evidence: the reaction row says "run the same script command once more: it finds a finished build or reports again". Step 2 finds no proof when the earlier run ended `failure` or `cancelled` and no run is in flight, so step 3 dispatches a new build. Section 6 lists only `resumed` and `dispatch_in_flight` for "Same promotion entered again". Separately, F3 means a scheduled tick that queues while the dispatch is pending cancels the dispatch (conclusion `cancelled`), and the tick may itself build the same commit; the design reports `failed` and never looks again.
- Consequence: a person who reruns after a red build starts another red build each time (for example the D-04 tree-proof refusal), and a cancelled dispatch is reported as a failure even when a proven build for the commit exists a minute later.
- Correction: say in the reaction row and in section 6 that a rerun after a failed run dispatches a new build; after a `cancelled` conclusion, repeat the step 2 scan once (read only) before reporting `failed`; add both cases to test 8.

## Notes

- N1. Overview line 11 says "`stg-<first 12 characters of the commit>-<run number>-<attempt>`". The workflow uses the run id (`GITHUB_RUN_ID`, workflow D-06), which is not GitHub's "run number". Say "run id".
- N2. Section 7 gives `READ_ONLY` as `:~80`; it is `tests/skills/test_release_testing_protocol.py:72`. The other cited test lines I checked are right (`:56`, `:119`, `:623` is the one missing, `:1189` for the limits test, `:1225` for the workflow-run exemption, command test `:15`, `:68`, `:95`, `:104-109`, `:165`, `:173`, e2e `:817-848`).
- N3. The script flags are `--workflow` and `--coder-ref`, while the command options are `--coder-workflow` and none for the ref (D4). Different names for the same value invite a mapping mistake in step (e); use `--coder-workflow` in the script too.
- N4. Step 5 requires the run `url` to equal `https://github.com/<coder>/actions/runs/<id>` without saying "any letter case" (step 4 says it for the printed URL). A repo typed in lower case would give `run_unreadable` on every run.
- N5. `not_started` says "nothing was dispatched" when `gh workflow run` fails. A failure after GitHub accepted the request (a timeout) would make that false. Say "not confirmed" and keep the in-flight guard as the repeat protection.
- N6. Wave 1 "Ends when ... the Coder build of step (e) is started" is read literally by `SKILL.md:59` ("a wave is over only when its Ends when cell is true"). Say "launched in the background" so a `not_started` line cannot keep Wave 1 open.
- N7. The `jq` check in 3.3 prints `REFUSE gh_failed`, which the generic row `SKILL.md:93` ("REFUSE <token>": stop) would turn into a stop of release testing. Wave 0 already stops without `jq` (E-NO-JQ), so the check is unreachable; drop it or print a `TEMPLATE_BUILD uncertain` line.
- N8. The A6 scan (`tests/skills/test_release_testing_baselines.py:187`, `tests/pr_submit/test_static_grep.py:31`) reads every `gh run|workflow ...` string in a `.sh` file, including words inside `printf` and `refuse` messages, as it did for `common.sh:239`. Section 5's "no new line is added" holds only if the script's messages never write `gh run ...` or `gh workflow ...` without `--repo`.
- N9. `docs/user-guide/commands.md:827-835` (usage and options table of the command) is not in the allowed set and will go stale; the `HOW-WE-WORK.md` rows (`:239`, `:308`) name only the two old options.
- N10. Test 2 runs the helper with `--commit m` but never feeds it a real `PROMOTED` line from `promote.sh run`; the link "commit= not source=" is a text test only. The issue's test plan asks to "feed promotion success into the helper". A scratch run of `promote.sh run` (existing promote fixtures) that is parsed and passed on would close it.
- N11. `Wave 2` wording "read the last `TEMPLATE_BUILD` line (wait for it if it is not printed yet)": the first line printed is the progress line `dispatched`. Say "the line that ends the script (`done`, `resumed`, `failed`, `timeout`, `not_started`, `uncertain`)".

## What I checked

1. File and line claims of section 1 and section 4 against the files:
   - `SKILL.md` lines 21-40 (files table), 44, 48, 51-55, 64, 78-81, 91-107, 100 (`PROMOTED`), 117-154, 156-175 (173 is the Coder bullet): all correct. `release-testing.md:74` correct.
   - `promote.sh:52-75`, `:586-600`, `:43-45`, `:411` (`MERGED`), `:422` (`already_final merge`), `:533-561`: correct. `refs/run.md:31` text and key lines: correct. `refs/helpers.md:37`: exists. `common.sh` `parse_flags` 84-153, known-flag list `:89`, branch rule `:102`, `need_set` `:156` (it returns an empty value for any name it does not know, so the design is right that it must learn the three names), `clip` `:189`, `UPSTREAM` `:52`: correct. `docs/testing/release/a6-baseline.md:27-29` hold `common.sh:239/243/249`: correct.
   - PR 1439 merged at 2026-12-18T02:47:02Z (17 Dec 8:47 PM Central) and issue 1374 is closed: correct.
2. Coder workflow facts F1 to F7: read `coder-staging-template.yml` on main and `gh run view 49969847578 --log`. F1 (cron `7,22,37,52`, `sha` and `allow_unreleased_tree` inputs, D-00 40 lowercase hex), F2 (`if: github.ref == 'refs/heads/main'`, D-01), F3 (concurrency group, `cancel-in-progress: false`, `timeout-minutes: 30`), F4 (D-02 compare, D-04), F5 (D-06 version name, D-07 `STAGING_VERSION=`; log lines 608, 609 are the echoed script text with ANSI escapes and `$VERSION_NAME`, line 653 is `stage<TAB>D-07 Check the result<TAB>2026-12-17T03:43:00.4587416Z STAGING_VERSION=stg-35c13f457b94-49969847578-1`, no escape bytes on that line), F6 (`gh` 2.103.0 help for `workflow run` and `run list`), F7 (run JSON carries `headSha` of the Coder commit only): all true. A dispatch always sets GO=yes in D-00, so a successful dispatch run always reaches D-07.
3. Trace of the script (3.5) against those facts: the version proof (3.6) matches the real log shape; a decoy line cannot match; the proof ties the version to the commit's 12 hex prefix plus the run's own id and attempt, so a wrong run can only give `version_mismatch`, never a false version. I found no path that prints `version=` without proof. Twice-dispatch paths: a rerun finds a proven success (`resumed`) or an in-flight dispatch (`dispatch_in_flight`) and does not dispatch; I found no double dispatch, but M7 (re-dispatch after a red build) and M2 (no dispatch at all for the second merge) are the gaps. Run selection: M1. Hang: M4. Stop of release testing: only N7 and N6, both wording or unreachable.
4. Existing pinned tests against the text design: read `tests/skills/test_release_testing_protocol.py` (structure, helpers, the generic tests listed in B1 and M3), `tests/commands/test_release_testing_command.py` (whole file), `tests/skills/test_release_testing_e2e_install.py:811-848`, `tests/skills/release_testing_fakes.py` (`FakeGh.on`, `on_seq`, `after`, `fail`, `fail_all`, `calls`; `ScratchRepo.env` sets `GH_TOKEN` to a canary), `tests/skills/test_release_testing_baselines.py` (A6 scan). Found B1 and M3. The command tests hold under the design: `--coder-repo` does not contain the substring `--repo` (`:84`), the Will/Will Not parity (`:173`), and the exact bullet "Run a docs update, or print a command for a person to run one." (`:222`) are kept.
5. Brief: wave order unchanged; step (e) is in Wave 1 after (d); no printed command for a person in any new text (the reaction row and the example lines say the person acts and this session prints nothing); failure never stops release testing in the text (N6, N7 aside); no token read or stored; parameters with defaults in one table (B1 for `main`); `promote.sh` untouched.
6. Issue acceptance criteria: each has a test or text in the design (dispatch with full `commit=`, defaults and override, correlation with older runs, no success claim on any failure, resume, token safety, install and doc agreement). Gaps: N10 (no real `PROMOTED` fed to the helper) and the user guide (N9). The AC "defaults are maintained in one place" depends on B1.
