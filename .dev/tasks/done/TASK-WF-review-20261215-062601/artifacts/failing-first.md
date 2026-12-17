# Failing-first evidence (observed runs, copied from the session)

Each entry: the test run before the fix and its result, then the result after. Append only.

## T1 (finding B1: the worker stance)

Before the contract edit: `uv run pytest tests/skills/test_worker_contract.py -k never_as_worker` gave `1 failed, 17 passed`. The one failure was `test_never_as_worker_list_names_every_listed_command` with `AssertionError: /sc:post-release missing from the never-as-worker list`. The negative-control case `test_never_as_worker_check_fails_when_command_removed[/sc:post-release]` passed both before and after (finding F-05 of the plan review).
After the edit of `src/superclaude/core/WORKER-CONTRACT.md`: `tests/skills/test_worker_contract.py` and `tests/docs`: `1589 passed, 1 skipped`.

## T2 (findings M2, M3, N6: manifest status, lineage, schema version)

Before the template edit: `uv run pytest tests/skills/test_post_release_manifest.py` gave `3 failed, 2 passed` (the schema, comment and report first-line cases).
After: all 5 passed with the base-branch and install tests (`116 passed`).

## T3 (findings M2, M9, N6: the baseline rules of additive-diff.md)

Before the ref edit: `uv run pytest tests/skills/test_post_release_contract.py` gave `6 failed`.
After: `28 passed` with the manifest and base-branch tests.

## T4 (findings M1, M4: exact tag lookup and the tag identity compare)

Before the script existed: the first resolver test failed with `can't open file ... scripts/resolve.py: [Errno 2] No such file or directory`.
After writing the script: `23 passed, 1 failed`; the one failure was the shape test finding the word `main` in the script (a function name); renamed to `entry`; then `135 passed` with the install and base-branch tests, and `1448 passed` for the worker-contract file.

## T5 (findings M1, M8: lineage of the tag against the live default branch)

Before the `lineage` subcommand existed: 12 lineage tests failed.
After the first version: `37 passed, 1 failed`; the reviewer then found a blocker (a new word `TAG_NOT_LOCAL`, outside the closed result set); the fix reports `UNVERIFIED reason=tag-not-local` and the test pins that line; then `38 passed` with the manifest, contract and base-branch tests (`66 passed`) and the install tests (`132 passed`).

## T6 (findings M2, M3, M9: which earlier manifest is the baseline)

Before the `baseline` subcommand existed: `uv run pytest tests/skills/test_post_release_manifest.py` gave `16 failed, 8 passed` (the 5 template cases and 3 usage cases that pass on any exit 2 stayed green; the 3 usage cases were then tightened to require the `baseline <version>` usage text).
After: the manifest, resolver, contract and base-branch tests with the install tests gave `179 passed`. One run found a stray `__pycache__/resolve.cpython-310.pyc` in the skill folder (written by the in-process resolver test) that the text sweep of `test_post_release_base_branch.py` could not decode; the test now sets `sys.dont_write_bytecode`, and the stray folder was moved to a temp directory.

## T7 (findings M2, M3: stub-first output and finish)

Before the `stub` and `finish` subcommands existed: `uv run pytest tests/skills/test_post_release_manifest.py` gave `11 failed, 24 passed` (all 11 new stub, finish and line-shape cases failed; no test passed by accident).
After: `190 passed` with the resolver, contract, base-branch and install tests, and the no-write test of `baseline` added.

## T8 (findings M1, M4, M8, M2, N5: Wave 0 and Wave 1 call the helper, stub-first, abort rule)

Before the SKILL.md edit: the new contract cases in `tests/skills/test_post_release_contract.py` gave `27 failed, 8 passed` (the 6 additive-ref cases of Task 3 plus two guard cases that must stay green: no branch name in Waves 0 and 1, and the `git show` / `git ls-tree` / `git worktree remove` anchor words).
After: the contract, base-branch, manifest, resolver, worker-contract, install and docs tests gave `1801 passed, 1 skipped`. The wording pins of the old one-paragraph lineage check in `test_post_release_base_branch.py` were retired (the git behaviour is tested in `test_post_release_resolve.py`), and the write-verb audit row of the old paragraph was re-keyed to the new step 1 line and classed `never-worker` (finding F-09).

## T9 (findings N1, N4, M5: files table, skill-wide sections, complete error table, PR repository clause)

Before the SKILL.md restructure: the new cases in `tests/skills/test_post_release_contract.py` gave `27 failed, 35 passed` (the files table, the five skill-wide sections, Wave 5 contents, the error table rows and columns, the `mcps_available` definition, the Boundaries sentence, the PR clause and the removed installer sentence all failed; the 35 passes were the earlier cases).
After: the contract, base-branch, manifest, resolver, worker-contract, install, docs and command tests gave `2331 passed, 1 skipped`.

## T10 (findings M7, N3: read-only scanner contract, leftover wording, install-script reuse)

Before the ref edits: the 4 new ref cases in `tests/skills/test_post_release_contract.py` gave `4 failed, 62 passed` (scanner profile, controller saves the inventory, no "test guide" or "sysop" in the golden-rule ref, the host-repo script sentence in the playbook).
After: `2335 passed, 1 skipped` in the contract, base-branch, manifest, resolver, worker-contract, install, docs and command tests. The tier-two sweep no longer skips `golden-rule-evidence.md` or `fan-out-pattern.md` (both pass it); the sweep helper now skips `__pycache__` files.

## T11 (all contract cases against the pre-change skill text)

The old skill folder was read with `git show origin/integration:<path>` into a `mktemp -d` folder (`/tmp/old-skill-1386.NI2wIwBX`) and the contract tests were pointed at it through `POST_RELEASE_SKILL_DIR`: `67 failed, 3 passed`. The three that pass on the old text are guards for behaviour that stays: the `git show` / `git ls-tree` / `git worktree remove` anchor words, no literal branch name in Waves 0 and 1, and the baseline rule (name a `tag`, version numbers, ground-up). (The folder-name case fails there only because the temporary folder has another name.)
Against the new text: `70 passed`. The Task 11 set (contract, base-branch, manifest, resolver, worker-contract, install, docs and command tests) gave `2338 passed, 1 skipped`.

## T12 (finding N2, B1: command STOP rules, Boundaries parity, related /sc:release)

Before the command edit: `uv run pytest tests/commands/test_post_release_command.py` gave `6 failed, 2 passed` (the 2 that pass are guards for the unchanged frontmatter and Activation text). After: `675 passed` with `tests/commands`, `tests/unit/test_cli_install.py` and the contract tests.
The four wiring commands of `src/superclaude/cli/eval/suites/post_release_command_contract.yaml` (PRC1, PRC2, PRC4, PRC5) were run by hand from the suite prompts after the edit and printed `POST_RELEASE_FILES_OK`, `POST_RELEASE_WIRED`, `POST_RELEASE_DISCOVERY_OK` and `POST_RELEASE_NO_STALE_LANG`.

## T13 (finding N3, B1: changelog blank line and entry, user guide section)

The old `CHANGELOG.md` and `docs/user-guide/commands.md` were read with `git show origin/integration:<path>` into a `mktemp -d` folder and `tests/docs/test_post_release_docs.py` was pointed at it through `POST_RELEASE_DOCS_ROOT`: `4 failed`. Against the new files: `229 passed` together with `tests/docs/test_release_procedure.py`, `tests/core/test_how_we_work_routing_table.py`, `tests/commands/test_release_command.py` and `tests/commands/test_release_prep_command.py` (finding M6 left unchanged on purpose).
