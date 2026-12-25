```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.87
citations_total: 79
citations_revalidated: 79
citations_dropped: 2
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of a work plan before it is carried out. The plan makes the hand-run installer of the session launcher skill write the Claude Code settings file through the skill's safe writer (one-step replace, a dated backup that is never overwritten) and stop with a plain message when it cannot. The review checks that the plan covers everything its source text asks for.
What each answer does: No answer needed. The plan has no blocking fault.
Risks: three checks in the plan are weaker than they read (the cache-folder check, the second-run check, and a missing test for a writer that cannot be loaded). If they are left as they are, a wrong implementation of those three points could pass the plan's tests.

Review depth: quick (one reviewer). All 72 citations of the first draft were re-read by an independent checker: 70 held and 2 did not. The two were corrected, which is why the status is partial: a quote in finding F4 was on line 35 and is replaced by the text of line 37, and a line number the draft said it had checked (test file line 351) is wrong in the plan and is now finding F6. The checker also showed that the example cited in finding F1 covers the copying step only, and named a test in another file that bears on finding F2; both findings were reworded. Seven citations added after that check (in F2, F4, F5 and F6) were re-read by the reviewer, not by the independent checker. WARN: the source has no labelled requirement ids, which normally sends a review to the larger second tier (`coverage_degraded: parsed-sparse`); the caller's `--depth quick` overrides that rule. The blind re-grade of the first draft gave 0.87.

## Coverage

- Plan: `.dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-162108/TASK-WF-plan03InstallerS-20261225-162108.md` (3 tasks).
- Source: `.dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-162108/source.md`.
- Labelled requirement ids found: 0. Inferred requirement rows: 24. Matched to a task by the matcher: 15. Union coverage 0.625. Parsed-only coverage: undefined (null).
- Matcher: `artifacts/containment.py` (word overlap, threshold 0.6); full numbers in `artifacts/coverage-matrix.json`.
- The 9 rows the matcher left unmapped were read against the plan by hand; each is in the plan in other words (see the list under the table). No requirement of the source is missing from the plan.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "passes the installed skill folder to its Python step, loads `write_settings` from the installed `retention.py`, and uses it in place of the fixed `.bak` copy and the in-place write." | source.md:13 | Task 3 (0.88) |
| INF-002 | "Writing of Python cache files is turned off first, so no cache folder appears in the skill." | source.md:13 | none by the matcher (0.40); in the plan at lines 80 and 88 (Task 3) |
| INF-003 | "`write_settings` is called only when a hook was really added." | source.md:14 | Task 3 (0.71) |
| INF-004 | "If the writer cannot be loaded or the write fails, the hook step prints one plain message that the settings are untouched, and the run stops with a non-zero exit and no "Install complete"." | source.md:14 | Task 3 (0.84) |
| INF-005 | "Nothing falls back to writing in place." | source.md:14 | none by the matcher (0.40); in the plan at lines 24 (Constraints) and 81 (Task 3) |
| INF-006 | "The later retention step keeps its documented rule: warn and continue." | source.md:14 | none by the matcher (0.38); in the plan at lines 25 (Constraints) and 84 (Task 3) |
| INF-007 | "A settings file that is not valid JSON is left untouched, as today." | source.md:14 | Task 3 (0.71) |
| INF-008 | "pick a backup name that is free: `settings.json.bak.<time>`, then `settings.json.bak.<time>-2`, `-3`, and so on." | source.md:15 | none by the matcher (0.57); in the plan at line 64 (Task 2) |
| INF-009 | "The few lines are copied from `src/superclaude/cli/install_keep.py` lines 32-39, not imported, because the skill is installed without the package." | source.md:15 | Task 2 (0.80) |
| INF-010 | "The time format stays, and the printed line names the new form." | source.md:15 | none by the matcher (0.38); in the plan at lines 64 (Task 2) and 80 (Task 3) |
| INF-011 | "After an install over an existing settings file, one `settings.json.bak.<time>` is byte for byte the original." | source.md:19 | Task 1 (0.71) |
| INF-012 | "An older `settings.json.bak` is unchanged." | source.md:20 | Task 1 (1.00) |
| INF-013 | "If the final replace fails, the original file is intact and no temporary file remains." | source.md:21 | none by the matcher (0.33); in the plan at line 47 (Task 1) |
| INF-014 | "At every moment the settings path holds a complete old file or a complete new one." | source.md:22 | Task 1 (0.67) |
| INF-015 | "The new tests were seen failing on the unfixed code for the finding's own reason." | source.md:23 | none by the matcher (0.56); in the plan at lines 53-54 (Task 1) |
| INF-016 | "`tests/unit/test_ccsession_tag.py` passes, then `make lint`, then `make sync-dev && make verify-sync`." | source.md:23 | Task 3 (0.86) |
| INF-017 | "All in `tests/unit/test_ccsession_tag.py`, beside the retention tests, with a temporary home folder." | source.md:27 | Task 1 (0.88) |
| INF-018 | "With settings that make both writes happen in one run: one stamped backup equals the original bytes, and an existing `settings.json.bak` is unchanged" | source.md:31 | Task 1 (0.79) |
| INF-019 | "A second hard link to the original file still holds the original bytes afterwards, so the file was replaced, not rewritten in place" | source.md:32 | Task 1 (0.75) |
| INF-020 | "`write_settings` twice with a fixed clock: two backups, and the first equals the original" | source.md:33 | Task 1 (0.89) |
| INF-021 | "The settings path is a link to a file with a name of about 250 characters, so the backup name is too long: unchanged bytes, non-zero exit, one plain message, no "Install complete"" | source.md:34 | Task 1 (0.84) |
| INF-022 | "A linked settings file stays a link and its target is updated; file mode 0640 is kept; a failing replace leaves the original bytes and no temporary file; a second install run changes nothing" | source.md:35 | Task 1 (0.62); its last part ("a second install run changes nothing") is finding F2 |
| INF-023 | "`tests/unit/test_install_ccsession.py` is not touched, because issue 1766 is changing it." | source.md:43 | none by the matcher (0.17); in the plan at line 19 (Constraints) |
| INF-024 | "The packaged installer under `src/superclaude/cli/`. A lock against another program that writes the settings file between the read and the replace" | source.md:51 | none by the matcher (0.31); in the plan at lines 19-20 (Constraints) |

Plan citations for the nine rows the matcher left unmapped (plan = the plan file named under Coverage):

- plan line 80 (INF-002, INF-010): "set `sys.dont_write_bytecode = True` first, load `retention.py` from the installed skill folder with `importlib.util.spec_from_file_location`, and call its `write_settings(Path(settings_path), data)`. Print the backup's file name when one was written (in place of the fixed text of line 162)"
- plan line 24 (INF-005): "The hook step never falls back to writing the settings file in place."
- plan line 25 (INF-006): "The retention step of `install.sh` (lines 176-180) keeps its rule: warn and continue."
- plan line 64 (INF-008, INF-010): "Start with `<name>.bak.<stamp>`; while that path exists use `<name>.bak.<stamp>-2`, then `-3`, and so on." and "Keep the stamp format `%Y%m%dT%H%M%SZ`"
- plan line 47 (INF-013): "`test_write_settings_leaves_the_original_when_the_replace_fails`: with `os.replace` of the loaded module made to raise `OSError`, the call raises, the settings file has its original bytes and no file starting with `.settings-` is left in the folder."
- plan line 53 (INF-015): "These three are the failing-first proof."
- plan line 19 (INF-023, INF-024): "`tests/unit/test_install_ccsession.py` is not touched (issue 1766 is changing it). The packaged installer under `src/superclaude/cli/` is not changed"
- plan line 20 (INF-024): "Out of scope: a lock against another program that writes the settings file between the read and the replace."

## Findings

| Id | Label | Grade | Finding | Evidence |
|---|---|---|---|---|
| F1 | MAJOR | Medium: | The check "no `__pycache__` folder in the installed skill folder" cannot be asserted the plain way. The installer copies the whole source skill folder, and that folder already holds a `__pycache__` folder on this machine (seen with `ls`; it is not tracked). The plan's own new tests add to it: they load `retention.py` from the source folder with `importlib.util.spec_from_file_location`, which writes a cache file beside the source unless that is turned off. A test that simply asserts "no `__pycache__` in the installed folder" would fail for a reason that has nothing to do with the hook step, and a test that skips the assertion proves nothing. The plan does not say how the test tells the two apart. The test file already has an example of the copying step (line 7347 copies the skill without `__pycache__`, for another command); running the installer from such a copy would be new. No requirement of the source fails if this is left as written, so it does not block. | plan line 88: "holds no `__pycache__` folder made by the hook step (asserted in one of the install tests)"; plan line 34: "Tests that call `write_settings` directly load `retention.py` from `RETENTION` with `importlib.util.spec_from_file_location`."; `src/superclaude/skills/ccsession-tag/install.sh:41`: "cp -R "$SKILL_DIR"/. "$TARGET_SKILL_DIR"/"; `tests/unit/test_ccsession_tag.py:7347`: "shutil.copytree(SKILL_DIR, copy, ignore=shutil.ignore_patterns("__pycache__"))" |
| F2 | MAJOR | Medium: | The plan says a second run of the installer "changes nothing and prints "Already registered"" and names an existing test as the proof. That test runs the installer twice but checks only the final values and that the words "Session retention" were printed. It does not check the words "Already registered", that the settings bytes stay the same on the second run, or that the second run writes no further backup. After the change every write leaves a stamped backup, so an installer that wrongly wrote on every run would pass this test. The source lists "a second install run changes nothing" as a guard that passes before and after; the plan has no test that asserts it. A test in another file, which this plan may not touch, runs the installer twice over hooks that are already registered and checks that the bytes stay the same and that no fixed `settings.json.bak` appears; it does not cover a second run after a first run that wrote, and it does not look at stamped backups. It does not block: the named behaviour is the unchanged early exit at `install.sh` lines 155-157. | `tests/unit/test_install_ccsession.py:294`: "assert settings.read_bytes() == original"; plan line 89: "A second run of `install.sh` over the result changes nothing and prints "Already registered": the existing test `test_install_sh_sets_retention_only_when_absent_or_lower` still passes"; `tests/unit/test_ccsession_tag.py:5523`: "for _ in range(2):  # a second run changes nothing more"; `tests/unit/test_ccsession_tag.py:5534`: "assert "Session retention" in run.stdout"; source.md:35: "a second install run changes nothing" |
| F3 | MINOR | Note: | On a home folder with no settings file, the hook step creates the file. Today it does so with a plain `open`, so the file gets the default mode. Through `write_settings` a new file gets mode 0600. The plan does not mention this side effect. It is not a fault (the file is more private and Claude Code reads its own file), so nothing in the plan needs to change; it is worth one line in the pull request text. | `src/superclaude/skills/ccsession-tag/install.sh:165`: "with open(settings_path, "w") as f:"; `src/superclaude/skills/ccsession-tag/retention.py:173`: "os.chmod(staged, 0o600 if mode is None else mode)" |
| F4 | MINOR | Note: | The module text of `retention.py` says a problem there never stops an install. After Task 3 a failing `write_settings` stops the install from the hook step. The sentence is about the `ensure` and `check` commands and stays true for them, so this is wording only; Task 2 updates only the sentence at line 28. | `src/superclaude/skills/ccsession-tag/retention.py:37`: "a caller reports it. Neither ever raises, and install.sh ignores the status, so a"; `src/superclaude/skills/ccsession-tag/retention.py:38`: "problem here never stops an install or a listing."; plan line 64: "Update the docstring sentence at line 28 to name both forms" |
| F5 | MAJOR | Medium: | The source asks for the same stop in two cases: the writer cannot be loaded, and the write fails. The plan builds both in Task 3 but tests only the second (the backup that cannot be written). No test shows that a missing or broken `retention.py` in the installed skill stops the installer with the plain message and leaves the settings file as it was. The source's own test list does not ask for that test, so it does not block. | source.md:14: "If the writer cannot be loaded or the write fails, the hook step prints one plain message that the settings are untouched"; plan line 81: "If the writer cannot be loaded (file missing, import error, no `write_settings`) or the call raises"; plan line 41: "`test_install_sh_stops_when_the_backup_cannot_be_written`" |
| F6 | MINOR | Note: | The plan lists test file line 351 among the tests that run `install.sh`. The test there only reads the installer's text. The other three places (1270, 1295, 5552) do run it. A wrong pointer on a true statement; nothing rests on it. | plan line 89: "(near lines 351, 1270, 1295 and 5552)"; `tests/unit/test_ccsession_tag.py:354`: "text = installer.read_text()" |

Blocking findings: none. What was checked: every line number the plan cites in `install.sh` (12-14, 24, 96, 122-136, 155-157, 159-168, 162, 176-180, 181), in `retention.py` (28, 160-177, 164-166, 233, 241), in `install_keep.py` (32-39) and in the test file (1270, 1295, 5552, 5561; line 351 is finding F6) against the files; that the two existing tests Task 2 names exist (test file lines 5381 and 5410); each new test's expected result on the code as it is today and after the planned change (the fixed `.bak` copy at `install.sh` line 161 overwrites an older backup; the in-place write at line 165 changes a second hard link; two `write_settings` calls with one stamp leave one backup; a name of about 250 characters plus `.bak.` and a 16-character stamp is longer than the 255 characters a file name may have, so the copy fails before anything is written, and on the unchanged code the hook step uses the short link path and does not stop); that a failure of the Python step stops the installer because of `set -e` while the retention step is piped and cannot; and every place in the skill, the tests and the documents that names the fixed `settings.json.bak` file (search over `src/`, `tests/`, `docs/`, `plugins/` and `scripts/`: only `install.sh` lines 161-162 and one assertion in `tests/unit/test_install_ccsession.py`, which this plan does not touch and which stays true).

Follow-up candidates: F1, F2, F5.

## Recommendations

### Recommendation R-001: Say how the cache-folder check is asserted

- **File:** `.dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-162108/TASK-WF-plan03InstallerS-20261225-162108.md` (Task 1 and the second acceptance line of Task 3)
- **Change:** In Task 1, say that the tests which load `retention.py` directly turn off the writing of cache files for the load (monkeypatch `sys.dont_write_bytecode` to true). In Task 3, say that the cache-folder check runs the installer from a copy of the skill made without `__pycache__` (the copy as at line 7347; running the installer from the copy is new) and then asserts that the installed skill folder holds no `__pycache__` folder.
- **Verifier:** the install test that carries the assertion passes whether or not the source skill folder holds a `__pycache__` folder, and fails when `sys.dont_write_bytecode = True` is removed from the hook step.
- **Linked deviation(s):** F1
- **Priority:** P2

### Recommendation R-002: Add a guard test for the second run

- **File:** the same plan file (Task 1 guard tests and the third acceptance line of Task 3)
- **Change:** Add a guard test, for example `test_install_sh_second_run_changes_nothing`: after one run, a second run leaves the settings bytes the same, adds no file matching `settings.json.bak.*`, and prints "Already registered". Name it in Task 3 as the proof of the second-run line.
- **Verifier:** the test passes on the unchanged code and after Task 3.
- **Linked deviation(s):** F2
- **Priority:** P2

### Recommendation R-003: Add a test for the writer that cannot be loaded

- **File:** the same plan file (Task 1 tests and the first acceptance line of Task 3)
- **Change:** Add a test, for example `test_install_sh_stops_when_the_writer_cannot_be_loaded`: the installer runs from a copy of the skill that has no `retention.py`, over a settings file without hooks. It exits non-zero, the settings bytes are unchanged, the output holds the one plain line and does not hold "Install complete". Name it in Task 3 with the other stop test.
- **Verifier:** the test fails on the unchanged code (the unchanged hook step writes in place and the run ends with "Install complete") and passes after Task 3.
- **Linked deviation(s):** F5
- **Priority:** P2

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 79` = 0.00

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","anchor":"holds no `__pycache__` folder made by the hook step (asserted in one of the install tests)","claim":"The cache-folder check cannot be asserted the plain way because the installer copies a source folder that already holds a cache folder.","refs":["INF-002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-162108/TASK-WF-plan03InstallerS-20261225-162108.md","line_start":88,"line_end":88,"quote":"holds no `__pycache__` folder made by the hook step (asserted in one of the install tests)"},{"role":"spec","path":"src/superclaude/skills/ccsession-tag/install.sh","line_start":41,"line_end":41}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","anchor":"A second run of `install.sh` over the result changes nothing and prints \"Already registered\"","claim":"The existing test named as proof of the second-run line does not assert it.","refs":["INF-022"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-162108/TASK-WF-plan03InstallerS-20261225-162108.md","line_start":89,"line_end":89,"quote":"A second run of `install.sh` over the result changes nothing and prints \"Already registered\""},{"role":"spec","path":"tests/unit/test_ccsession_tag.py","line_start":5523,"line_end":5534}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","anchor":"call its `write_settings(Path(settings_path), data)`","claim":"A settings file the hook step creates gets mode 0600 through the writer; the plan does not mention it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-162108/TASK-WF-plan03InstallerS-20261225-162108.md","line_start":80,"line_end":80},{"role":"spec","path":"src/superclaude/skills/ccsession-tag/retention.py","line_start":173,"line_end":173}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","anchor":"Update the docstring sentence at line 28 to name both forms","claim":"One sentence of the module text about never stopping an install becomes too broad; wording only.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-162108/TASK-WF-plan03InstallerS-20261225-162108.md","line_start":64,"line_end":64},{"role":"spec","path":"src/superclaude/skills/ccsession-tag/retention.py","line_start":37,"line_end":38}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","anchor":"If the writer cannot be loaded (file missing, import error, no `write_settings`) or the call raises","claim":"No test covers the stop when the writer cannot be loaded.","refs":["INF-004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-162108/TASK-WF-plan03InstallerS-20261225-162108.md","line_start":81,"line_end":81,"quote":"If the writer cannot be loaded (file missing, import error, no `write_settings`) or the call raises"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-162108/source.md","line_start":14,"line_end":14}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","anchor":"(near lines 351, 1270, 1295 and 5552)","claim":"Test file line 351 does not run the installer; it reads its text.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03InstallerS-20261225-162108/TASK-WF-plan03InstallerS-20261225-162108.md","line_start":89,"line_end":89},{"role":"spec","path":"tests/unit/test_ccsession_tag.py","line_start":354,"line_end":354}]}
```
