---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-review-20261215-053617
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Fix every finding of the conformance review of /sc:post-release (issue 1386)

Source: ./source.md
Goal: Every finding of the review (1 Blocking, 9 Medium, 7 Note) ends FIXED with a test that failed first, OWNER-GATED with the exact reason, or NO-CHANGE with evidence, and `/sc:post-release` follows the real practice of the top skills (a file table, a complete error table, a helper script with behaviour tests, stub-first outputs, a decided worker stance).

## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The command is not callable from another command or from a governed work agent's brief; the list cannot guard those routes, and the skill says so.
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.

## Phase 1: Decide the worker stance (finding B1)

## Task 1: Put /sc:post-release on the never-as-worker list

Edit `src/superclaude/core/WORKER-CONTRACT.md` (the `**Never-as-worker list**` line, line 24) to add `/sc:post-release` between `/sc:pm` and `/sc:release`. Make the matching edits in the same change: the `RULE_PHRASES["never-as-worker"]` sentence and the `NEVER_AS_WORKER` tuple in `tests/skills/test_worker_contract.py`; the mirror list in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (the never-as-worker bullet near line 991); the list in `docs/user-guide/orchestrator-mode.md` (line 29); and any other file the Grep for the list of `/sc:release-testing` names finds (for example `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`). Do not add an `## Unattended mode` section to the command and do not change `P4_COMMANDS`.

Order the work test first: add the tuple entry and the phrase, run `uv run pytest tests/skills/test_worker_contract.py -k "never_as_worker"` and see the new parametrized case fail, then edit the contract and the docs.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -k never_as_worker` fails before the contract edit (the new `test_never_as_worker_check_fails_when_command_removed[/sc:post-release]` case and the list check) and passes after it.
- `WORKER-CONTRACT.md`, the developer guide bullet and `orchestrator-mode.md` each name `/sc:post-release` in the never-as-worker list, in the same order as the contract line.
- The contract still says the list does not guard a governed work agent's brief (it has no `Command:` lines) or a command called by another command; Task 9 repeats this in the skill's Boundaries.

## Phase 2: Give the manifest a meaning (findings M2, M3, N6)

## Task 2: Add run status, lineage and schema version 2 to the templates

Edit `src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json`: set `schema_version` to 2 and add top-level `status` (default `incomplete`; the allowed values are `incomplete` and `complete`) and `lineage` (default `unverified`; allowed `passed`, `failed`, `unverified`), both described in `_comment`. Edit `src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md`: add a first line `Status: incomplete` above the existing content, with one sentence in the template's own comment saying that Wave 5 replaces it with `Status: complete` and that the RESULT header stays the first HTML comment block. Keep the report's "never assume an owner/name" line as it is.

Acceptance criteria:
- `json.loads` of the manifest template gives `schema_version == 2`, `status == "incomplete"` and `lineage == "unverified"`, and the workstreams still have only `A_user_docs`, `B_tech_docs` and `C_install_deploy`.
- The report template's first line is `Status: incomplete`.
- A test in `tests/skills/test_post_release_manifest.py` (created in Task 6; add the template case there) fails against the old template and passes against the new one.

## Task 3: Write the baseline and carry-forward rules into additive-diff.md

Depends on: Task 2

Edit `src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md`. State: a manifest is a usable baseline only when its `status` is `complete` (a manifest with no `status` key and `schema_version` 1 was written once at the end of its run and counts as complete); a complete manifest that honestly records a red install, an unverified lineage or open gaps stays usable, and an `incomplete` one is never a baseline; the return contract's `partial` means the run finished and recorded everything it could, so its manifest is `complete`. Step 5 (reconcile) keys the old-guide-key rule off `schema_version` 1, sets `schema_version` 2, `status` and `lineage`, and re-opens the open A and B gaps of the baseline as items of this run's worklist (they are not carried forward silently; an item that is still open stays in `gaps`). Name the tie-break and prerelease rules the script applies (Task 6) so a reader of the ref knows them.

Acceptance criteria:
- The ref names the rule "status `complete`, or no status key with `schema_version` 1" for a baseline, the `partial` definition, the re-opening of A and B gaps, and the `schema_version` 1 handling; the line that names `D_user_e2e_guides` stays (it is the one exception the sweep test allows).
- `tests/skills/test_post_release_contract.py` (Task 11) pins these rules by reading the ref and fails against the old text.

## Phase 3: Move the fixed git logic into one tested script (findings M1, M4, M8, M9, M3)

## Task 4: Create the resolver script with the tag lookup and its behaviour tests

Create `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` (Python standard library only; every git call uses an argument list and never a shell) with the subcommand `tag <version>`, and the fixture module `tests/skills/post_release_fixtures.py` (a local bare `origin`, a clone, annotated and lightweight tags, a way to break the origin URL) copying the approach of `tests/skills/test_release_protocol.py:286-288`. Create `tests/skills/test_post_release_resolve.py`. The subcommand prints exactly one line, `RESOLVE tag <WORD> key=value ...`, and exits 0 for every decided outcome (2 for a usage error). It matches by exact name: `git check-ref-format refs/tags/<version>`, the local lookup `git rev-parse --verify --quiet refs/tags/<version>^{commit}`, and `git ls-remote --tags origin refs/tags/<version> refs/tags/<version>^{}` where only a printed ref equal to `refs/tags/<version>` or `refs/tags/<version>^{}` counts and the peeled line gives the commit. The words are `TAG_OK` (local and origin name the same commit), `TAG_ORIGIN_ONLY`, `TAG_LOCAL_ONLY`, `TAG_DIFFERS` (both exist at different commits; keys `local_commit` and `origin_commit`), `TAG_MISSING` (key `similar` lists up to 10 longer names that start with the version), `TAG_UNREACHABLE` (origin did not answer and the tag is not local), `TAG_LOCAL_UNVERIFIED` (local tag, origin did not answer) and `TAG_BAD_NAME`. The script never writes a ref, a tag or a file.

Acceptance criteria:
- Tests, written first and failing while the script is absent, cover: annotated and lightweight tags with the same name at different commits give `TAG_DIFFERS`; an annotated tag and a lightweight tag at the same commit give `TAG_OK`; only `v1.4.10` existing for `v1.4.1` gives `TAG_MISSING` with `similar` naming it; a name with a glob character gives `TAG_BAD_NAME`; local-only, origin-only, an unreachable origin with and without a local tag.
- A test snapshots `git for-each-ref` and the tag list before and after every subcommand run and asserts they are identical.
- The script source names no branch literal (`main`, `master`, `integration`) and builds no shell string.

## Task 5: Add the lineage subcommand (default branch, fetch, ancestry)

Depends on: Task 4

Add `lineage <version> [--refresh]` to `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` and its cases to `tests/skills/test_post_release_resolve.py`. It resolves the default branch live with `git ls-remote --symref origin HEAD` (the `ref: refs/heads/<name>` line), falling back to `git symbolic-ref refs/remotes/origin/HEAD` only when the remote cannot be reached, and prints the value with `source=live` or `source=fallback`. It fetches only `git fetch origin '+refs/heads/<name>:refs/remotes/origin/<name>'`, adding the single non-forced refspec `refs/tags/<version>:refs/tags/<version>` only when the tag is not local (so a fetch never moves or deletes a tag, and there is no `--tags`). A fetch failure prints `fetch=failed` with the first line of git's error (spaces replaced by `_`) and never becomes a plain "unverified". It then checks the tag is local, and runs `git merge-base --is-ancestor <version>^{commit} refs/remotes/origin/<name>`. The line is `RESOLVE lineage PASSED|FAILED|UNVERIFIED ...` with `default_branch`, `source`, `fetch`, `tag_commit`, `reason` (`fetch-failed`, `fallback-default-branch`, `tag-not-local`, `ancestry-check-failed`). `PASSED` needs a live default branch, a successful fetch and exit 0 from the ancestry check; a fallback value or a failed fetch can only give `UNVERIFIED`. On `FAILED`, or with `--refresh`, it also runs `git fetch origin --prune '+refs/heads/*:refs/remotes/origin/*'` (no `--tags`) and lists `git branch -r --contains <version>` without the `origin/HEAD ->` alias, at most 10 (`contains=a,b`, `truncated=yes|no`, `refresh=ok|failed`).

Acceptance criteria:
- Tests (failing first) cover: the default branch left out of the clone's `remote.origin.fetch` still gives `PASSED`; a broken origin URL after a local tag exists gives `UNVERIFIED` with `fetch=failed`; a tag not on the default branch gives `FAILED` with a `contains` list or "none"; a name-different default branch is read live (fixture default branch `prod`); the fallback path gives `UNVERIFIED`; a local tag that the origin lacks is still present after a `FAILED` run (the prune refresh never deletes local tags); a diverged local tag makes `lineage` stop with the `tag` word, never a silent fetch failure.
- `lineage` on a version whose local and origin tags differ prints the `TAG_DIFFERS` word and does not fetch (so the "would clobber existing tag" failure never appears as a fetch error); Task 8 pins in the skill that `tag` runs first.

## Task 6: Add the baseline subcommand and the manifest tests

Depends on: Task 2, Task 5

Add `baseline <version> [--output <dir>] [--also <dir>]... [--default-branch <name>]` to `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` and create `tests/skills/test_post_release_manifest.py`. It reads `post-release-manifest.json` from `.dev/releases/**`, `docs/testing/**`, each `--also` directory and the `--output` directory (under the repository root of the current directory), and prints `RESOLVE baseline FOUND tag=<t> path=<p> ...` or `RESOLVE baseline NONE reason=...`. Eligibility: valid JSON that names a non-empty `tag` and has `status` `complete`, or no `status` key with `schema_version` 1. Tags are ordered as version numbers: an optional leading `v`, dotted numbers compared numerically with missing parts as zero, and a prerelease suffix such as `-rc.1` sorts below the same release and above the previous one (prerelease identifiers compare as semver does); a tag that does not parse is skipped and counted. Only a tag strictly below the version's is a candidate; the highest wins. Two manifests with the same tag: the later `generated_at` wins, then the path in text order, and the line reports `ties=<n>`. The line also reports `skipped_incomplete`, `skipped_no_tag`, `skipped_bad_json`, `skipped_unordered`, and `behind=<n|unknown>`: with `--default-branch`, the number of commits `refs/remotes/origin/<name>` has that `HEAD` lacks (git `rev-list --count HEAD..refs/remotes/origin/<name>`), so a search run from an old branch says that newer manifests may be missing.

Acceptance criteria:
- Tests (failing first) cover: an `incomplete` manifest is refused as a baseline while a `complete` one that records a red install and open gaps is accepted; a schema 1 manifest with no `status` is accepted; two manifests with one tag pick the later `generated_at`; `v6.2.0-rc.1` is below `v6.2.0` and above `v6.1.9`; a manifest only in a custom `--output` directory is found; a manifest with no `tag` and one with broken JSON are skipped and counted; a version equal to a manifest's tag is not a baseline for itself; `behind` is a positive number when the checkout lacks origin commits.
- The manifest template case of Task 2 lives in this test file and passes.

## Task 7: Add the stub and finish subcommands for stub-first outputs

Depends on: Task 6

Add `stub <version> --dir <output-dir> --templates <skill base>/templates` and `finish <version> --dir <output-dir> --lineage <passed|failed|unverified>` to `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py`, with cases in `tests/skills/test_post_release_manifest.py`. `stub` copies the two templates into the output directory with `status: incomplete` (manifest) and `Status: incomplete` (report) and the version and tag filled in. If a `complete` manifest for this version already exists at the target, `stub` writes `post-release-manifest.json.new` and `post-release-report.md.new` instead and reports `mode=beside`; it never overwrites a finished manifest. `finish` checks that the manifest is valid JSON for this version, sets `status` to `complete` and the given `lineage`, replaces the report's first line with `Status: complete`, and moves any `.new` pair over the final names (`os.replace`, no delete). It refuses (`RESOLVE finish REFUSED reason=...`) when the manifest is missing, is not for this version or is invalid.

Acceptance criteria:
- Tests (failing first) cover: a stub left by an aborted run is not accepted as a baseline by `baseline`; a rerun of a finished version leaves the finished manifest byte-identical until `finish`; `finish` makes the manifest a baseline for the next higher version; `finish` refuses a manifest for another version and a broken file.
- Every output line of the script has the shape `RESOLVE <subcommand> <WORD> key=value ...`, checked by one parametrized test.

## Phase 4: Rewrite the skill text around the script (findings M2, M3, M4, M5, M7, M8, M9, N1, N3, N4, N5, N7)

## Task 8: Replace the Wave 0 and Wave 1 prose with script calls and add stub-first

Depends on: Task 3, Task 7

Edit `src/superclaude/skills/sc-post-release-protocol/SKILL.md`. In Wave 0 replace the tag-lookup bullet (line 69) and the previous-tag bullet (line 74) with calls to `uv run --no-project python "<skill base>/scripts/resolve.py" tag <version>` and `baseline <version> --output <dir>` and the decision each result word causes: `TAG_MISSING` stops with the existing sentence and lists the `similar` names; `TAG_LOCAL_ONLY` stops with "tag exists only locally"; `TAG_UNREACHABLE` stops with "tag not found locally and origin could not be reached"; `TAG_DIFFERS` stops before any scan or write with a named finding that gives both commits and never retargets, moves or deletes the tag; `TAG_BAD_NAME` stops; `TAG_ORIGIN_ONLY`, `TAG_OK` and `TAG_LOCAL_UNVERIFIED` continue (the last records the lineage as unverified). Keep the WARN bullet that says "then continue, anchored to the tag". Split the 2,301-character Wave 1 paragraph into short steps: anchor the scan to the tagged commit (a `git show`, `git ls-tree` or temporary checkout removed with `git worktree remove`); call `lineage`; act on `PASSED`, `FAILED` (release-integrity finding, the `contains` list, the "may not yet have been merged back" sentence) and `UNVERIFIED` (the reason, never reported as passed); and the metadata check. State the helper rule: a script result word is authoritative and the run never re-derives it by hand. Wave 1's mode detection calls `baseline`, states `behind` and the search places, and prefers ground-up when in genuine doubt. Add stub-first: at the end of Wave 2, when the RUN header is written, run `stub`; Wave 5 fills both files in place and runs `finish` last. Add the abort rule of N5: a stop before `audit.log` is open writes nothing to the file and is stated in chat only.

Acceptance criteria:
- SKILL.md names `resolve.py` with each subcommand, every result word above, the helper rule, the `stub` call at the end of Wave 2 and the `finish` call in Wave 5; the old single paragraph is gone and Wave 1 is a list of separate steps, each found by a test through its own words (no test measures a length).
- The pre-existing sentences the sibling tests read survive in substance: "No tag `<version>` found locally or on origin", "tag exists only locally", "origin could not be reached", the WARN line ending "then continue, anchored to the tag", "unverified", `git ls-remote --symref origin HEAD`.
- No branch name literal appears in the Wave 1 text.

## Task 9: Restructure the skill-wide parts, complete the error table and add the PR repository clause

Depends on: Task 8

Edit `src/superclaude/skills/sc-post-release-protocol/SKILL.md`. Add a `## Files of this skill` table after Purpose (every ref, the script and both templates, with when each is loaded; the golden-rule ref loads in Wave 0, the fan-out ref before the first scan, the playbook per workstream, `additive-diff.md` in additive mode only). Move the output rules, the audit.log lifecycle, the machine-readable headers, the return contract and the error table out of Wave 5 into their own skill-wide sections placed after the waves, leaving Wave 5 with validation, the report, the manifest and `finish`. Complete the error table: a partial-name match, tag exists only locally, origin could not be reached, tag differs between local and origin, the tag not local after the fetch, a fetch failure reported as unverified, an unwritable audit.log, an unclear output directory, an interrupted run leaving a stub (the stub is `incomplete` and never a baseline). Define `mcps_available` as the pipe-joined names of the MCP servers whose tools are in the session's tool list (`none` if empty), with no fixed set, and update the RUN header example. Add to Boundaries "Will Not": run as a worker, and say the never-as-worker list guards neither a work agent's brief nor a nested call, so no command or brief may call it. In the PR guardrail (the `**PR target**` bullet) add the clause: "name the target repository explicitly on every pull request command, set from the `origin` remote, because in a fork the default can be the parent; if the host repo names a PR command, use it", and name no specific PR tool. Delete the installer sentence at the end of the guardrails (line 350); its rationale moves to the test in Task 11.

Acceptance criteria:
- The file has a `## Files of this skill` section, skill-wide sections named `Outputs`, `audit.log lifecycle`, `Machine-readable headers`, `Return contract` and `Error handling`, and Wave 5 no longer holds them; the PRC2 grep strings (`Skill sc:post-release-protocol` in the command and both header block openers in the skill) still match.
- The error table has a row for each path listed above, each with a behaviour and a fallback column.
- `tests/skills/test_post_release_contract.py` (Task 11) fails against the old SKILL.md on the table rows, the files table, the `mcps_available` definition, the PR clause and the Boundaries sentence, and passes after this task.

## Task 10: Fix the scanner contract, the leftover wording and the install-script reuse sentence

Depends on: Task 8

Edit `src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md` (lines 11 and 12): scanners stay read-only and return their inventory in their reply; the controller (the main run) saves each returned inventory to the run's scratch directory before any consolidation, so nothing depends on compaction. Bind scanners to a read-only agent profile as troubleshoot does: `subagent_type` of a profile whose tool list is exactly `Read, Grep, Glob` (in this framework `audit-scanner`), resolved project `.claude/agents/<name>.md` first and `~/.claude/agents/<name>.md` second, definition read before use; if none is installed or its roster has extra tools, no unrestricted agent is substituted: the controller scans inline and the report records "scanner profile unavailable, scanned inline". Edit `src/superclaude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md` (lines 7, 17, 25) to remove "test guide" and "sysop surface" in favour of the three workstreams. In `src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md` (Workstream C) add one repo-neutral sentence: when the host repo ships its own install or end-to-end script, run that script first and do not write a second one.

Acceptance criteria:
- `fan-out-pattern.md` no longer tells scanners to write a file; it names the controller saving step, the `Read, Grep, Glob` roster, the lookup order and the inline fallback.
- The sweep test no longer needs `golden-rule-evidence.md` in its tier-two skip list for the words "test guide" and "sysop"; remove that file from `_SWEEP_SKIP_TIER_TWO` only if the file now passes tier two, and keep `fan-out-pattern.md` there only if its plain-word use of "guide" still needs it.
- The playbook names the host repo's own script rule without naming this repository's script path.

## Task 11: Rebuild the skill tests, retire the wording pins and reclassify the audit rows

Depends on: Task 9, Task 10

Rename the subject of the tests. Rewrite `tests/skills/test_post_release_base_branch.py` to keep only the issue 826 base-branch behaviour at the level of the skill's decisions (the skill reads the default branch live from the script, never hard-codes a branch, reports unverified as unverified, and the old bare-local-branch comparison is gone), and retire the pins that only freeze the old paragraph's wording (the `_paragraph()` helper, the `--prune` and `--tags` ordering pin; the behaviour is now tested in `test_post_release_resolve.py`). Create `tests/skills/test_post_release_contract.py` with: the tag-resolution, baseline and no-guides sweep tests moved from the old file; the files table, the error table rows, the `mcps_available` definition, the PR clause, the Boundaries sentence, the scanner contract and the additive-diff rules; the protocol directory name test, whose docstring carries the installer reason (`_has_corresponding_command` in the installer strips only the `sc-` prefix, so a bare `sc-post-release` would be skipped as served by the command). In `tests/skills/test_worker_contract.py` re-key the two `deferred:P4` audit rows of the post-release skill (the former line-89 paragraph row and the `git add` guardrail row) to the new lines and give them the class `never-worker` with reasons in the pattern of `_RELEASE_PREP_REASON`: "/sc:post-release is on the never-as-worker list; ... runs only in a person's own session".

Acceptance criteria:
- `uv run pytest tests/skills/test_post_release_base_branch.py tests/skills/test_post_release_contract.py tests/skills/test_post_release_resolve.py tests/skills/test_post_release_manifest.py tests/skills/test_worker_contract.py tests/unit/test_cli_install.py -q` passes. Evidence of failing first is recorded: each new contract test is run once against the pre-change skill text (a copy of the old file read with `git show origin/integration:<path>` into a `mktemp -d` folder, pointed at through the test's path constants) before the text edits of Tasks 9 and 10 are kept.
- No test asserts a size, a line count or a file count of the command or the skill.
- The write-verb scan test in `tests/skills/test_worker_contract.py` passes with no unclassified hit and no stale row for the new `resolve.py` and the edited SKILL.md.

## Phase 5: The command and the docs (findings N2, N3, B1)

## Task 12: Give the command STOP rules, matching boundaries and a command test

Depends on: Task 9

Edit `src/superclaude/commands/post-release.md` and create `tests/commands/test_post_release_command.py` copying `tests/commands/test_release_command.py:80-91` and `:138-160`. Add `## STOP rules (checked before Activation)` (print the usage block and stop, with no write, for: no version, an unknown flag, a repeated flag, a flag with no value). Make `## Boundaries` match the skill's Will and Will Not (the VM, install, commit and pull request actions need confirmation; no fabricated coverage; no write before the consolidated plan; never a worker, no `--unattended`). Name `/sc:release` (the step before it) in Related Commands. Remove the history and installer-internals bullets (the "standalone post-release-update skill" and the bare-name directory paragraph). Keep the command's frontmatter `allowed-tools` and its Activation text unchanged, and add no flag.

Acceptance criteria:
- The command test checks: the STOP rules section comes before Activation and names the four stop cases; the Boundaries Will Not phrases appear in both the command and the skill (parity, by phrase); "never a worker" is present and there is no `## Unattended mode` and no `--unattended`; `/sc:release` is named; the command has no `src/superclaude/` path; `--base` is still absent.
- `uv run pytest tests/commands/test_post_release_command.py tests/unit/test_cli_install.py -q` fails against the old command and passes against the new one, and the wiring suite strings of PRC1, PRC2, PRC4 and PRC5 in `src/superclaude/cli/eval/suites/post_release_command_contract.yaml` still hold (checked by running the four commands in that suite's prompts by hand).

## Task 13: Update the changelog and the user docs

Depends on: Task 12

Edit `CHANGELOG.md`: add a blank line before the `### New command: /sc:release-prep` heading that follows the post-release entry (the heading currently touches the list above it), and add under the post-release entry the bullets for this change (the resolver script, run status and schema version 2, stub-first outputs, the never-as-worker decision, the command STOP rules). Edit `docs/user-guide/commands.md` where it describes `/sc:post-release`: state that it is run by a person and never as a worker, that it writes the report and the manifest, and that a run can be resumed by running it again. Check `docs/developer-guide/release-procedure.md` Step 6 and `tests/docs/test_release_procedure.py` and leave both unchanged (finding M6 is already repaired).

Acceptance criteria:
- `CHANGELOG.md` has a blank line before that heading and the new bullets in plain English with no em or en dash.
- `docs/user-guide/commands.md` names the never-as-worker stance for `/sc:post-release`.
- `uv run pytest tests/docs/test_release_procedure.py tests/core/test_how_we_work_routing_table.py tests/commands/test_release_command.py tests/commands/test_release_prep_command.py -q` still passes.

## Phase 6: Evidence for the ledger (findings, owner gates and the comparison)

## Task 14: Write the skill comparison and the findings ledger

Depends on: Task 11, Task 13

Create `.dev/issues/1386/skill-comparison.md`: a source-backed comparison of the repaired unit with the real practice of the eight top skills (`sc-issue-protocol`, `sc-brainstorm-protocol`, `sc-workflow-protocol`, `sc-implement-protocol`, `sc-pr-submit-protocol`, `sc-post-release-protocol`, `sc-troubleshoot-protocol`, `sc-reflect-protocol`) and the developer guide checklist: for each part (frontmatter, file table, wave exit criteria, helper scripts and the helper rule, refs loaded per wave, stub files, error table, result contract, worker stance, a `DECISION NEEDED:` line, tests), what the skill does with the file and line, and whether `sc-post-release-protocol` now matches, differs on purpose (with the reason), or does not apply. Create `.dev/issues/1386/findings-ledger.md`: a table with one row for each of B1, M1 to M9 and N1 to N7 (N7 split into N7a, the install-script sentence, FIXED, and N7b, the owner's re-read of the stale design decisions Q4 and Q6, OWNER-GATED because the design file is not in this checkout), each with grade, status (FIXED with the file and the test that fails without the fix, OWNER-GATED, or NO-CHANGE with evidence) and evidence. M6 is NO-CHANGE: the release page Step 6 already says "report and manifest" and points at the WARN bullet of Wave 0 (pull request 1375), and `tests/docs/test_release_procedure.py` pins both. Add a row for the live-only checks that stay owner-gated: a real worker dispatch refused by the brief guard, a real run on a throwaway repository, and a real `/sc:pr-submit` of a docs pull request. Run `make sync-dev`, `make verify-sync`, `make lint` and `uv run pytest -q` and record the results.

Acceptance criteria:
- The ledger has a row for every finding ID of the review table (B1, M1 to M9, N1 to N7) and no row left without a status; every FIXED row names a file and a test that fails without the fix; every OWNER-GATED row names exactly what a person must do and why code cannot.
- The comparison names at least the file and line of one concrete practice per part for each of the eight skills it compared.
- `make verify-sync`, `make lint` and the full test run print no failure that this change introduced.
