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
2. One helper in `detection.py` decides this (name it `untracked_by_git(path) -> bool`). git is only ever run
   from a repository root, never from a folder whose contents a branch can choose:
   - The candidates are the path as written (made absolute, links kept), the fully resolved path, and each of its
     parent and grandparent folders that is a symbolic link (`.dev/pr-monitor`, `.dev`).
   - For each candidate, the roots are every folder among the candidate itself and its parents that holds a `.git`
     entry. A branch cannot create a `.git` entry. A candidate with no root gives false.
   - For each root it runs `git -C <root> ls-files -z -- ":(literal,icase)<candidate relative to the root>"`
     (`.` when the candidate is the root) and accepts only exit 0 with empty output. The whole path under the root
     is matched without regard to letter case, so a differently cased folder name is found. Every root is asked,
     so a `.dev` kept as its own repository does not hide what the outer repository tracks, and the reverse.
     A folder path lists its tracked contents.
   - It removes `GIT_*` variables from the child environment and sets a 10 second timeout. Any `OSError` or
     `subprocess.SubprocessError` gives false. It needs no git option newer than the ones the project already uses.
   - Observed with git 2.47.3 in throwaway repositories: a tracked file under another folder or file letter case
     is listed by its tracked name; a file tracked by an outer repository is listed there while a nested `.dev`
     repository answers empty; a tracked link is listed by its name; a path beyond an untracked link gives exit 0
     and empty output; `.` lists the tracked files of the root.
3. When an existing override is ignored for this reason, log one warning with the path (standard `logging`).
4. `load(path=...)` with an explicit path is unchanged: the caller chose that file.
5. `diagnose()` (`src/superclaude/pr_submit/contract_setup/diagnosis.py:63-207`) applies the same rule, so
   `superclaude reflect contract-status` never reports a tracked file as ready:
   - an existing override that fails the check gives state `MISSING`, `override_present` true, and a blocker that
     says git tracks it or could not say;
   - a probe folder that fails the check gives state `EVIDENCE_MISSING` with `evidence_path` None and a blocker
     that says git tracks it or could not say, so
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
- Each gives the shipped contract, in its own test: a tracked folder link; a link to a tracked file; another
  letter case of the file name in the index; another letter case of a folder name in the index; a file tracked by
  the outer repository while `.dev` is its own repository; a file tracked by a `.dev` repository; `.dev` as a real
  submodule that tracks it; files laid out like a bare repository at `.dev/pr-monitor` and tracked; no
  repository; git not runnable; a git call that times out; a `.git` entry git cannot read (non-zero exit).
- The warning is logged when an override is ignored, and not when none exists.
- A person's own untracked folder link to an untracked file in a repository is still used.
- `diagnose()`: tracked override, tracked probe folder, tracked `validation-report.yaml` alone, each with the
  new blocker message.
- Existing tests that expect the override to be honoured build it in a folder with no repository
  (`tests/pr_submit/test_detection_contract.py`, `test_contract_setup_pr_submit_integration.py`,
  `test_contract_setup_diagnosis.py`, `test_gate_helper_differentials.py` near lines 439-447 and 549-570,
  `tests/cli/reflect/test_contract_status_cli.py`): run `git init` in their temporary folder. Change no
  assertion.

## Other readers of the same folder (checked, no change)

- `--resume <run-log>` reads a path the person types; nothing searches for run logs.
- `contract_setup/writer.py` writes the lock and does not read it; it keeps its confirmation step. If the lock
  path is tracked, the written file is ignored by `load()` and `contract-status` says why.
- `scripts/promote.sh` and `run_log.default_output_dir` only build output paths.

## Out of scope and known notes for the pull request text

- A repository that commits its own lock (for example a `.dev` kept as its own repository that tracks it) no
  longer has it honoured. This is what the brief asks.
- File systems that treat other characters than letter case as equal (old macOS HFS+) are not covered.
- A person's own link that leads outside every repository is refused, because git cannot answer for the
  target.
- The file is checked and then read; a change between the two by the local user is not guarded.
- No new option, no setting to turn the check off.

## Revision 1

- Replaces package: TASK-WF-part8Source-20261228-194053 (archived under .dev/tasks/archive/TASK-WF-part8Source-20261228-194053/)
- Review report: .dev/reflect/pre-part8Source-20261228-194500/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part8Source-20261228-194508 (archived under .dev/tasks/archive/TASK-WF-part8Source-20261228-194508/)
- Review report: .dev/reflect/pre-part8Source-20261228-200900/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
