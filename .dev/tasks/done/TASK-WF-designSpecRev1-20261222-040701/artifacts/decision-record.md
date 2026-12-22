# Decision record: one ruff version source for IronClaude (issue 618)

## In plain words

Background: IronClaude used to name its ruff version (the Python and Markdown code formatter) in three places, all at 0.15.20, while the Coder workspace has 0.17.7. The two disagree on how Markdown files are formatted, so the same file passed in one place and failed in another. This change makes one tracked file, `.ruff-version`, the only place that names a version, and one small script, `scripts/ruff.sh`, the only way this repository runs ruff.
What each answer does: No answer is needed to merge. One thing wants the owner's confirmation before merge: the direction of the version flow (see "Open items", item 1). Yes: nothing changes. No: only the release order flips (Coder writes `.ruff-version` and IronClaude follows).
Risks: the first use of a version downloads ruff once (network needed); one installed template placeholder gains a space (`{{SC_PLACEHOLDER:data_model_code}}` becomes `{{SC_PLACEHOLDER: data_model_code}}`); the matching Coder change is described here and made elsewhere.

Evidence for every statement below is in this package's `artifacts/` folder (`t2-checks.log` to `t11-make-test.log`) and in `progress.md`.

## Chosen option and reason

One tracked file, `.ruff-version`, holding `0.17.7`, read through one launcher, `scripts/ruff.sh`, which runs `uvx ruff@<that version>` and passes every argument through. CI, `make lint`, `make format`, the pre-commit hook, the two ruff tests and the `/sc:pr-submit` format gate all end up on that version.

Rejected:
- "ruff on PATH with no pin": CI has no Coder image, so CI would need its own ruff and the two could drift again.
- A `ruff==` pin in `pyproject.toml`: pre-commit and the Coder image build cannot read an optional-dependency list, so a third place would still name a version.

Markdown stays in the formatter's scope (owner, 2026-12-22: "618 - reformat the six markdown files then and proceed without excluding markdown files"). No `exclude` for Markdown was added to `[tool.ruff.format]`; that table is byte-identical to before (`t7-checks.log`).

## Pin sites

| Site | What happened |
|---|---|
| `pyproject.toml` dev extra, `ruff==0.15.20` and its four comment lines | removed, nothing added in its place (an unpinned `ruff` entry would put a floating ruff in `.venv/bin`) |
| `.pre-commit-config.yaml`, `astral-sh/ruff-pre-commit` at `v0.15.20` | replaced by a local hook that runs `scripts/ruff.sh format --force-exclude`; the "rev must equal the pyproject pin" comment is deleted |
| `uv.lock` | not tracked (`.gitignore` lists it; `git ls-files uv.lock` prints nothing), so it has no edit. A local copy exists on disk and stays untracked |
| `.github/workflows/test.yml` `lint` job | both ruff steps call `scripts/ruff.sh`; step names unchanged |
| `Makefile` `lint` and `format` | call `$(RUFF)` = `scripts/ruff.sh` |
| the two ruff tests | call the launcher instead of `uv run ruff` and `python -m ruff` |
| `/sc:pr-submit` VG-4 text and the `run_validation_gates` docstring | name both forms: `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has `.ruff-version`, else `uv run ruff format --check src/ tests/`; the skill text names no repository script |

Dated records that quote 0.15.20 (`docs/designs/issue-watcher.md`, `docs/testing/v6.0.0/post-release-report.md`) and `scripts/dependency_baseline.txt` are unchanged by design.

## CI and outside-Coder contributor

CI learns the version from the checked-out `.ruff-version`, through `scripts/ruff.sh`. It needs no credential for the private Coder repository. `astral-sh/setup-uv` already provides `uvx` in the `lint` job.

A contributor outside Coder needs only `uv` and `bash` and gets the same ruff version as CI. The first run downloads that version once into the uv cache; later runs use the cache. `CONTRIBUTING.md` and `.github/workflows/README.md` say so.

## Flagged Markdown files

The issue names twelve files. Six exist and were flagged at ruff 0.17.7; they were reformatted together with one Python file, `repro/boundary_fork_repro.py` (layout only, its syntax tree equals the one at `HEAD`):

- `src/superclaude/examples/release-spec-template.md`
- `src/superclaude/templates/documents/release-spec-template.md`
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`
- `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`
- `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`
- `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`

Six named files no longer exist: `src/superclaude/skills/sc-cli-portify-protocol/refs/code-templates.md`, `src/superclaude/skills/sc-cli-portify-protocol/refs/pipeline-spec.md`, `src/superclaude/skills/sc-roadmap-protocol/refs/adversarial-integration.md`, `src/superclaude/skills/sc-roadmap-protocol/refs/extraction-pipeline.md`, `tests/roadmap/fixtures/recurrence/dispatch_reachability/skipped_verification_step_case.md` and `tests/roadmap/fixtures/recurrence/retry_contract/retry_loop_no_terminal_case.md`. They needed no edit.

Result: `scripts/ruff.sh format --check src/ tests/` flagged 6 files before and exits 0 now; `scripts/ruff.sh format --check .` flagged 7 and exits 0 now (`t11-format.log`, `t11-checks.log`). Ruff 0.17.7 changed only the Python code blocks inside the Markdown files plus one text change: the placeholder above, at `examples/release-spec-template.md:142` and `templates/documents/release-spec-template.md:140`. Nothing else in the repository names `SC_PLACEHOLDER` (searched outside `.dev`, `.claude` and `.git`), and each template still has 57 matching lines.

Test evidence: the full suite (`make test`, run alone, in the background) ran twice on this tree. The first run ended 3 failed, 44594 passed; all three failures were file-mode tests: two tracked scripts (`src/superclaude/hooks/scripts/ask-format-check.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh`) were mode 700 on disk while git records 100755. They were restored with `chmod 755` (an environment fix; no git diff). The second run passed: 44597 passed, 91 skipped, 8 xfailed, exit 0. Because the second run passed, no failure remained to compare with a clean copy of `origin/integration`.

## Release order

When the Coder ruff version is bumped, IronClaude changes first and Coder follows:
1. One IronClaude pull request changes `.ruff-version` and reformats the repository with that version. It merges to `integration` and reaches `master`.
2. Then Coder's image build installs the version that IronClaude's `.ruff-version` names.

So CI (which reads `.ruff-version`) and the workspaces never disagree on a gate. There are three windows of disagreement, none of which touches a gate:
- Gates: none. CI, `make lint`, pre-commit and VG-4 all read the same file.
- A bare `ruff` on a workspace PATH disagrees until the Coder image is rebuilt. It is not a supported gate (`CONTRIBUTING.md` says so).
- A feature branch cut before a bump is aligned by the mandatory pre-PR rebase onto `origin/integration`.

## Matching Coder change

Described only. The private Coder repository (IronbellyOrg/Coder) was not edited by this change.

The matching change there: its image build installs the version named in IronClaude's `.ruff-version` as the `ruff` on PATH, and fails the build if `ruff --version` prints a different version; its Renovate configuration stops bumping ruff, because the version now comes from IronClaude. Open for Coder to decide: how Coder fetches the file (and whether a read token is needed), and whether the image pre-warms the uv cache with that version.

## Open items

1. Direction of the version flow (owner confirmation). This change makes IronClaude's `.ruff-version` the source and Coder the follower. If "Coder-derived" in the issue means Coder writes the version into IronClaude, only the release order flips; the launcher, the file and the checks stay.
2. First use of a version needs the network: `uvx` downloads ruff from PyPI once into the uv cache.
3. The two ruff tests (`tests/cli/eval/test_ban_import_rule.py`, `tests/cli/eval/test_claude_process_adapter.py`) now need `uvx` on PATH and a cached or downloadable ruff 0.17.7. The venv no longer holds ruff.
4. CRLF known limit: the launcher accepts a CRLF `.ruff-version`, but the skill text `$(cat .ruff-version)` does not. The file is written with LF, and Windows hosts are unsupported.
5. The issue's criterion text names the literal command `uv run ruff format --check src/ tests/`. That command equals the gate only while the ruff on PATH equals `.ruff-version`; the criterion text needs amending on the issue (the coordinator posts it).
6. Re-run both format checks after the mandatory rebase onto `origin/integration`: a Markdown file merged there since the branch was cut can be flagged.
7. Expected observation on the pull request: the `lint` job log shows `scripts/ruff.sh` for both ruff steps, at ruff 0.17.7.
8. Task 2's second shellcheck form in the plan (`uvx shellcheck-py --severity=warning`) names no executable; the primary form `uvx pre-commit run shellcheck --files scripts/ruff.sh` passed and was used. Minor plan wording only.
9. One Medium follow-up recorded by the plan's final review and not repaired: the plan did not name the byproducts that Task 11 removes after `make test`; none were found (`git status` showed only the task's own changes).
