## Accuracy check for #1374

**Verdict:** current

Checked against `origin/integration` at 7543a9b52 (the worktree HEAD is the same commit), and the pull requests merged since the issue was opened (0, list truncated: no). The issue was filed on 2026-12-14 at about 4:50 PM US Central, so nothing has landed since.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "`src/superclaude/commands/post-release.md` requires an existing tag" | still true | `src/superclaude/commands/post-release.md:15` ("A release `<version>` that has an existing tag") and `:35` (the `<version>` argument is "An existing release tag") |
| 2 | "Its protocol, `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, stops without one and scans the tagged commit" | still true | `SKILL.md:71` (STOP when `<version>` resolves to no tag), `:91` ("The tag must be local after the fetch"), `:328` ("Scan the real code at the release tag") |
| 3 | "Step 6 of `docs/developer-guide/release-procedure.md` tells the maintainer to run it only after the tag exists and a person has merged `master` back into `integration`" | still true | `docs/developer-guide/release-procedure.md:186` (Step 6 heading), `:192` (branch cut from `origin/integration`), `:201` ("It runs only after the tag exists") |
| 4 | "`src/superclaude/skills/sc-release-prep-protocol/SKILL.md` allows exactly five preparation files and forbids running post-release" | still true | `SKILL.md:15` (edit and stage exactly five paths), `:25` (the `git add` line), `:58` (Will Not Do: "any release testing, release or post-release command"), `:61` (no file outside the five paths) |
| 5 | "`scripts/release_prep.py` reads state and runs eight checks" | still true | `scripts/release_prep.py:474-569` defines eight leg functions (version format, version files, unreleased empty, section ok, entries kept, tag absent, source tags, notes); `:586` lists them in `LEGS` |
| 6 | "Its changed-file check accepts the fixed prep paths and a release-notes path, but treats other tracked changes as unrelated" | still true | `scripts/release_prep.py:58-64` (four fixed paths plus the notes pattern) and `:306-318` (`_dirty` returns any other tracked change; only untracked files under `.dev/` are allowed) |
| 7 | "`refs/additive-diff.md` compares tags; `templates/post-release-manifest.json` stores a tag; `templates/post-release-report.md` asks for version and tag" | still true (additive diff and manifest confirmed; the report template was not opened) | Both files exist under `src/superclaude/skills/sc-post-release-protocol/`; `SKILL.md:74` (diff uses `<prev_tag>..<this_tag>`), `:218` (manifest records version, tag, previous tag), `:248` (`previous_tag` field) |
| 8 | "The main file currently exceeds the requested 127-line limit" | still true | `src/superclaude/skills/sc-post-release-protocol/SKILL.md` has 350 lines (`wc -l`). The issue text itself does not give a number; see the line counts below |
| 9 | "`.github/branch-roles.conf` names `integration` for development, `staging` for candidate tests and `master` for releases" | still true | `.github/branch-roles.conf:6-8` (`development = integration`, `staging = staging`, `release = master`) |
| 10 | "`docs/testing/release/e2e-install.sh` already accepts a candidate commit or tag and can use a local archive for an unpublished commit" | still true | `docs/testing/release/e2e-install.sh:6` (candidate and baseline are a commit or a tag), `:8` (a `git archive` of the commit when no origin copy exists), `:15-16` (`--candidate`, `--dry-run`), `:226` (`export_commit` uses `git archive`) |
| 11 | "Tests: `tests/release_prep/test_check.py`, `test_propose.py`, `test_script_rules.py`; `tests/skills/test_release_prep_protocol.py` pins the five-path staging line; `tests/commands/test_release_prep_command.py`; `tests/skills/test_post_release_base_branch.py`; `tests/docs/test_release_procedure.py`; `tests/skills/test_release_testing_e2e_install.py`" | still true | All of these files exist. `tests/skills/test_release_prep_protocol.py:12` (`FIVE_PATHS`) and `:80` (stage line names the five paths); `tests/skills/test_post_release_base_branch.py` has 29 matches for tag, exact and previous-tag wording |
| 12 | "a source command for `/sc:release` was not found" (`src/superclaude/commands/release.md`) | still true | `src/superclaude/commands/release.md` does not exist; `src/superclaude/commands/release-testing.md` does. `src/superclaude/commands/release-prep.md:68` lists `/sc:release` and `/sc:post-release` as later steps |
| 13 | Related issue states: 1321 closed, 1270 closed, 1269 open, 1267 open, 429 open, 571 closed | still true | `gh issue view` for each of the six issues returned exactly those states |

Not checked: the claim that no real candidate install was run during drafting (it is a statement about the filing pass, not about the code), and the release-procedure text of Step 2 beyond its heading and the Step 6 lines above.

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| None | No pull request merged since the issue was created | None | None. The latest commit on the branch is the merge of PR 1370 (release prep 6.3.0), which came before the issue |

<!-- sc:issue:accuracy-check -->
