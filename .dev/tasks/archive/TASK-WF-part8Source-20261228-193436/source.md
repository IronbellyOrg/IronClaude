# Issue 1774, part 8: use the local detection contract only when git does not track it

## Problem

`DetectionContract.load(prefer_local_override=True)` (`src/superclaude/pr_submit/detection.py:205-229`) prefers
`.dev/pr-monitor/detection-contract.locked.md` in the current folder over the shipped contract. The file is meant
to be a gitignored file of the person who runs the command, but a branch under review can track a file at that
path, and then the reviewer identities and trigger phrases come from that branch. The repository is public:
describe this in neutral terms and use inert test values only.

## Required behaviour

1. The override is used only when git positively answers that nothing tracks it. In every other case the shipped
   contract is used: git tracks it, git is missing, git fails or times out, or the folder is not in a repository.
2. One helper in `detection.py` decides this (name it `untracked_by_git(path) -> bool`):
   - It asks `git -C <parent> ls-files -z -- ":(literal,icase)<name>"` and accepts only exit 0 with empty output.
     `icase` covers a file system that ignores letter case. A folder name lists its tracked contents.
   - It asks about every one of the last three path parts that is a symbolic link (`.dev`, `.dev/pr-monitor`,
     the file), and about the fully resolved path. So a tracked link is rejected and a link to a tracked file is
     rejected, while a person's own untracked link still works.
   - It passes `-c safe.bareRepository=explicit -c core.fsmonitor=false`, so a tracked folder that looks like a
     bare repository is refused (git exits 128) instead of answering, and no program named in such a folder's
     configuration runs. It removes `GIT_*` variables from the child environment and sets a 10 second timeout.
   - These were observed with git 2.47.3 in throwaway repositories: untracked gives exit 0 and empty output;
     tracked, other letter case, and a folder link to a tracked file give the name; a tracked folder link gives the
     link name; an embedded bare repository and a folder outside any repository give exit 128.
3. When an existing override is ignored for this reason, log one warning with the path (standard `logging`).
4. `load(path=...)` with an explicit path is unchanged: the caller chose that file.
5. `diagnose()` (`src/superclaude/pr_submit/contract_setup/diagnosis.py:63-207`) applies the same rule, so
   `superclaude reflect contract-status` never reports a tracked file as ready:
   - an existing override that fails the check gives state `MISSING`, `override_present` true, and a blocker that
     says git tracks it or could not say;
   - a probe folder that fails the check gives state `EVIDENCE_MISSING` with `evidence_path` None, so
     `--validate` neither reads that evidence nor writes a report there. The one check on the folder covers the
     evidence files and `validation-report.yaml`.
6. Update the sentences that describe the override so they say it is used only when git does not track it:
   `skills/sc-pr-submit-protocol/refs/detection-contract.md` (near lines 8-13 and 178-180),
   `skills/sc-pr-submit-protocol/SKILL.md` (the Wave 1 bullet near line 356), `commands/pr-submit.md` (near line
   108), the `load`, `for_arming` and module docstrings in `detection.py`. Then `make sync-dev`. Change any copy
   under `plugins/superclaude/` that holds the same sentence.

## Tests (write the failing ones first and record that they fail on the unchanged code)

- In a temporary git repository: a tracked override (added with force past `.gitignore`) is ignored by
  `for_arming()`; an untracked, ignored override is still used.
- Tracked folder link, link to a tracked file, different letter case in the index, a bare repository laid out at
  `.dev/pr-monitor`, no repository, and git not runnable: each gives the shipped contract.
- A person's own untracked folder link to an untracked file in a repository is still used.
- `diagnose()`: tracked override, and tracked probe folder.
- Existing tests that expect the override to be honoured build it in a folder with no repository
  (`tests/pr_submit/test_detection_contract.py`, `test_contract_setup_pr_submit_integration.py`,
  `test_contract_setup_diagnosis.py`, `tests/cli/reflect/test_contract_status_cli.py`): run `git init` in their
  temporary folder. Change no assertion.

## Other readers of the same folder (checked, no change)

- `--resume <run-log>` reads a path the person types; nothing searches for run logs.
- `contract_setup/writer.py` writes the lock and does not read it; it keeps its confirmation step. If the lock
  path is tracked, the written file is ignored by `load()` and `contract-status` says why.
- `scripts/promote.sh` and `run_log.default_output_dir` only build output paths.

## Out of scope and known notes for the pull request text

- A repository that commits its own lock (for example a `.dev` kept as its own repository that tracks it) no
  longer has it honoured. This is what the brief asks.
- File systems that treat other characters than letter case as equal (old macOS HFS+) are not covered.
- The file is checked and then read; a change between the two by the local user is not guarded.
- No new option, no setting to turn the check off.
