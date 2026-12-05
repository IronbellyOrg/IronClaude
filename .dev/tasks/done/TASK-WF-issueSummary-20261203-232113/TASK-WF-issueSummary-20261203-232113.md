---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issueSummary-20261203-232113
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Issue watcher: read each project's approvers list from a protected repo file (issue 900)

Source: ./source.md
Goal: The issue watcher reads each project's static approvers list from a file on a named protected branch of the IronClaude repo (config key `approvers_source`), once per cycle, records the branch commit SHA in the audit log, and accepts no approval when the list cannot be read or is bad; the generator stops writing a local approvers file; CODEOWNERS and a ruleset change protect the list path; both projects have a written migration.

## Constraints

- Open owner decisions (not answered on issue 900 as of this plan). The plan uses the recommendation as its default and names the tasks that read the answer: trusted branch is `integration` (recommended; read by Task 9); the limit for using a last-known-good copy is 3600 seconds (recommended; read by Task 6); the ruleset form is the code-owner-review form unless the Task 1 evidence says otherwise (read by Task 11). The plan is not implemented before the owner answers these three.
- Build on issue 753 (PR 1167, merged 2026-12-03): maintainers and admins already approve through the role read each cycle (`approver_roles` set to "on"), and an empty approvers list is already valid when roles are on. That behaviour stays. The "holds no id" refusal of this issue therefore applies only when `approver_roles` is off.
- Fail closed means: when the fresh list is unusable (fetch failed, text invalid, no id with roles off) the watcher uses a cached last-known-good copy only if it is not older than the stale limit, writes an `approvers_stale` audit line, and otherwise accepts no approval by stopping the cycle with a closed reason.
- The config file that names the source stays a local file, and the cached copy is a local file the same user can edit. The stale limit only bounds how old an untampered cached copy may be; it does not stop a same-user edit of the cache, because the fetch time is stored in that file. Hardening this is not part of this plan.
- Out of scope: the shared owner GitHub login (issues 722 and 928) and the Free-plan limit for private repositories (issue 839).
- Exactly one added GitHub read per cycle, counted as a shared call (`CallBudget.spend_shared`), so the budget work of issues 817 and 815 can account for it.
- Python work uses UV only: `uv run pytest tests/issue_watch -v`, `uv run pytest tests/issue_pipeline tests/org_rulesets -v`, and `make lint`. Code stays inside the import rules pinned by `tests/issue_watch/test_module_boundaries.py`.
- Live GitHub writes and host changes (creating a scratch repository, running the ruleset PUT or POST commands (N1), editing the host config files, filing the Coder issue) are not done by the implementing session without the owner's explicit go; the tasks produce the commands and drafts. Nothing in this plan pushes to, or talks to, the upstream SuperClaude repository.

## Phase 1: Prove the protection form on evidence

## Task 1: Test both ruleset forms on a scratch repository and record the result

In a scratch repository the owner names (ask for it before any GitHub write; it must be public and on the same plan as IronbellyOrg/IronClaude, and must not be an IronClaude or Coder repository), test two ways to make review by the code owner mandatory for `.github/issue-watch-approvers/` only: form A, a branch ruleset whose `pull_request` rule sets `require_code_owner_review` to true (with `required_approving_review_count` 0, then 1 if 0 does not enforce it) plus a CODEOWNERS line for that directory; form B, a separate ruleset with the `file_path_restriction` rule on that directory. Source requirements: the protection step and the three open decisions in `./source.md`. Existing files for context: `.github/rulesets/protect-master.json` and `.github/rulesets/protect-integration.json` (0 required reviews, no code-owner review, bypass actor RepositoryRole 5 in mode `pull_request`).

Under each form also test a pull request that edits only `.github/CODEOWNERS` (form A: the file carries the line `/.github/CODEOWNERS @ironbelly`; form B: the restricted paths include `.github/CODEOWNERS`) (MF-2). Write the result to `./artifacts/t1-ruleset-test.md`.

Acceptance criteria:
- `./artifacts/t1-ruleset-test.md` exists and states, for each form, whether GitHub accepted the ruleset on this plan, quoting the API reply when it refused.
- For each accepted form it states whether a pull request that changes only the list directory was blocked without the code owner's review, and whether a pull request that changes another path still merged with 0 reviews.
- It states, for each accepted form, whether a pull request that edits only `.github/CODEOWNERS` was blocked without the code owner's review (MF-2).
- It states whether a repository admin (the bypass actor) could merge the list change without the code owner's review, for each form.
- It ends with one recommended form and the exact `required_approving_review_count` it needs, which Task 11 and the owner's decision read.

## Phase 2: Separate the list parser from the file checks

## Task 2: Split `validate_approvers` into a text parser and a checked file reader

In `src/superclaude/cli/issue_watch/cycle.py`, split `validate_approvers` (cycle.py:338) into two functions and make it call them. Add `parse_approvers(data: bytes, *, allow_empty: bool = False) -> frozenset[int]` that applies the size cap `_APPROVERS_MAX_BYTES`, the UTF-8 decode, the line rules (blank and `#` lines ignored, every other line must match `_APPROVER_LINE`) and the empty-list rule, raising `ConfigError("approvers_invalid")` with the same fixed detail texts as today. Add `_read_checked_file(path) -> bytes` that holds the lstat, regular-file, `O_NOFOLLOW`, same-inode, owner and group/other-writable checks and returns the bytes read. `validate_approvers` becomes `parse_approvers(_read_checked_file(path), allow_empty=allow_empty)` with identical behaviour. This is the one seam the later tasks reuse (Task 6 for the cache file, Task 9 and Task 10 for the fetched text).

Acceptance criteria:
- The existing tests of `validate_approvers`, `approvers_summary` and `validate_setup` in `tests/issue_watch/test_cycle.py` pass unchanged, so the callers keep working: `validate_setup` (cycle.py:422), `approvers_summary` (cycle.py:411), `generate.ensure_config` (generate.py:250), `_load_stage_inputs` and `_load_claim_inputs` in `src/superclaude/cli/issue_pipeline/cli.py` (583 and 836).
- New tests in `tests/issue_watch/test_cycle.py` call `parse_approvers` directly and show: valid ids; blank and comment lines skipped; a line that is not an account id raises `approvers_invalid`; zero ids raises with `allow_empty` false and returns an empty set with it true; more than 1 MiB raises; invalid UTF-8 raises; no detail text contains a value taken from the input.
- `uv run pytest tests/issue_watch/test_cycle.py tests/issue_watch/test_module_boundaries.py -v` passes.

## Phase 3: Read the list from the trusted branch

## Task 3: Add the one-call approvers read to `github.py`

Depends on: Task 2

In `src/superclaude/cli/issue_watch/github.py`, add `argv_approvers_source(repo, branch, path) -> list[str]` and `read_approvers_source(runner, timeout_for, *, repo, branch, path) -> Read` next to `repo_role_holders` (github.py:883), reusing `_call`, `classify` and `_failed` (github.py:749, 772) with `budget` None (a shared call the caller counts). One `gh api graphql` query reads, from the named repository, the blob at the expression `refs/heads/<branch>:<path>` (fields `text`, `oid`, `byteSize`, `isBinary`, `isTruncated`) and the branch tip commit `ref(qualifiedName: "refs/heads/<branch>") { target { oid } }`, so the text and the commit SHA come from one request. Branch, path, owner and name are passed as GraphQL variables with `-f`, never joined into the query text, and the expression always starts with `refs/heads/` so a tag of the same name cannot stand in. The value of a good read is a small frozen dataclass with the text as bytes, the 40-hex commit SHA and the blob oid. A missing branch or file, a truncated or binary blob, a commit id that is not 40 lowercase hex, a GraphQL `errors` key and a non-JSON reply are each a failed `Read` with a closed kind; timeouts, rate limits and auth failures map as the role read maps them. The module must still import only `runner` and `predicates` (test_module_boundaries).

Acceptance criteria:
- `tests/issue_watch/test_github.py` gains tests with `FakeRunner` (tests/issue_watch/conftest.py) showing: a good reply returns the exact bytes and the commit SHA; a null object gives a failed read with kind `not_found`; `isTruncated` or `isBinary` true gives `malformed`; a commit id that is not 40 lowercase hex gives `malformed`; a reply with `errors` fails; timeout, rate limit and auth failure give the same kinds as the role read.
- A test of the argv shows the branch and path appear only as variables, never inside the query text, and the expression begins with `refs/heads/`.
- The function makes exactly one runner call per read and never spends the per-issue budget (`CallBudget.calls` unchanged).
- `uv run pytest tests/issue_watch/test_github.py tests/issue_watch/test_module_boundaries.py -v` passes.

## Phase 4: Config key and audit vocabulary

## Task 4: Add the `approvers_source` config key to `load_config`

Depends on: Task 2

In `src/superclaude/cli/issue_watch/cycle.py`, add `approvers_source` to `_TOP_KEYS` (cycle.py:59) and to `load_config` (cycle.py:208). The value is an object with exactly the keys `repo`, `branch` and `path`, parsed into a new frozen dataclass `ApproversSource`. `repo` must pass `github.valid_repo`; `branch` must be a plain branch name (non-empty, no `*`, `~`, `..`, whitespace or control character, not starting with `refs/` or a dash); `path` must be relative, contain no `..` and no leading `/`, start with `.github/issue-watch-approvers/` and end with `.txt`. Exactly one of `approvers_file` and `approvers_source` must be present, so the check at cycle.py:293 changes: `Config.approvers_file` (cycle.py:111) becomes `Path | None` and a new `Config.approvers_source: ApproversSource | None` is added. Until Tasks 6 to 8 land, a source-mode config only loads; file-mode behaviour is unchanged. Uses of `config.approvers_file` that must handle None are fixed in Task 6 (`validate_setup`, cycle.py:422), Task 8 (`check_config_command` cli.py:245-252, `_load_stage_inputs` issue_pipeline/cli.py:583-584, `_load_claim_inputs` issue_pipeline/cli.py:836-837) and Task 9 (generate.py:230).

Acceptance criteria:
- Tests in `tests/issue_watch/test_cycle.py` show: a config with only `approvers_file` loads as today; a config with only a valid `approvers_source` loads with the parsed fields; both keys, or neither key, give `config_invalid`; a bad repo, a branch such as `refs/heads/x`, `a..b` or `-x`, a path outside `.github/issue-watch-approvers/`, a path with `..`, a path not ending in `.txt`, a missing subkey and an unknown subkey each give `config_invalid`.
- `make_config` in `tests/issue_watch/conftest.py` still builds file-mode configs without change, and the existing config tests pass unchanged.

## Task 5: Add the approvers audit reasons and fields to `audit.py`

In `src/superclaude/cli/issue_watch/audit.py`, add two reasons to `REASON_TABLE` (audit.py:28): `approvers_stale` as `("warning", 0)` and `approvers_unreadable` as `("cycle", 3)` (the same exit as the other GitHub read failures; `approvers_invalid` stays exit 2 for bad text). Add the optional key `approvers_commit` (40 lowercase hex) to the `cycle` line and the `warning` line in `_KEYS`, `_TYPES` and `_RULES` (audit.py:332-457), and the optional key `approvers_age_s` (integer, 0 or more) to the `warning` line. Extend `cycle_line` (audit.py:506) with `approvers_commit` and `warning_line` (audit.py:577) with `approvers_commit` and `approvers_age_s`. The audit log format stays closed: no free text is added.

Acceptance criteria:
- `tests/issue_watch/test_audit.py` is updated where it pins the table (`len(REASON_TABLE)`, `EXPECTED_NAMES`, `EXPECTED_TABLE`, currently 77 entries and lines 258-293) to include both new reasons, and new tests show the two builders accept the new keys, reject a commit that is not 40 lowercase hex, and reject a negative age.
- A line carrying the new keys is written by `AuditLog.append` and comes back unchanged from `AuditLog.read_tail`, so the readers used by `cycle.status_report` keep working.
- `exit_for` and `resolve_exit` in cycle.py return 3 for `approvers_unreadable` and 2 for `approvers_invalid`, shown by a test in `tests/issue_watch/test_cycle.py`.

## Phase 5: Resolve the list safely in the cycle and in the read-only verbs

## Task 6: Add `load_approvers` with the cache, the stale limit and the fail-closed rules

Depends on: Task 2, Task 3, Task 4, Task 5

In `src/superclaude/cli/issue_watch/cycle.py`, add `load_approvers(config, runner, timeout_for, now, *, write_cache) -> ApproversResult` (a frozen dataclass: the id set, the commit SHA or None, the origin `file`, `fresh` or `stale`, and the age in seconds) and the module constant `APPROVERS_STALE_S` (3600 unless the owner answers otherwise). File mode calls `validate_approvers(config.approvers_file, allow_empty=config.approver_roles)` and returns origin `file`; this is also what `validate_setup` (cycle.py:416) does for a file-mode config, and for a source-mode config `validate_setup` checks only the worktree. Source mode calls `github.read_approvers_source`, then `parse_approvers(data, allow_empty=config.approver_roles)`. On a good result and `write_cache` true it writes the cache `approvers-cache.json` in `config.state_dir` (mode 600, atomic, one JSON object with schema 1, the commit SHA, the fetch time in UTC and the text); a failed cache write is ignored and only means no stale fallback. When the fresh list is unusable it reads the cache through `_read_checked_file` (owner, mode and no-symlink checks), re-parses the cached text with `parse_approvers` (cached ids are never trusted unparsed), and uses it only when 0 <= age <= `APPROVERS_STALE_S`, taken from the stored fetch time and never from the file mtime. Otherwise it raises `ConfigError("approvers_unreadable")` for a failed fetch or `ConfigError("approvers_invalid")` for bad text. Keep the code inside the import rules of `tests/issue_watch/test_module_boundaries.py` (`cycle` may import `github`, `record` and `audit`).

Acceptance criteria:
- Tests in `tests/issue_watch/test_cycle.py` with `FakeRunner` and `FakeClock` show each of: a fresh read returns origin `fresh` with the SHA and writes the cache; a fetch error with no cache raises `approvers_unreadable`; an empty list with roles off raises `approvers_invalid`; an empty list with roles on is accepted with zero static ids; a malformed line and a line that is an account name rather than an id each raise `approvers_invalid`.
- Further tests show: a failed fetch with a cache inside the window returns origin `stale` with the cached ids and the cached SHA; a cache older than the window raises; a cache whose stored time is in the future raises; a cache that is a symlink or group-writable is ignored and raises; invalid fresh text with a good cache inside the window returns origin `stale`.
- With `write_cache` false no file is created or changed in the state directory (the test compares the directory listing before and after).
- File-mode results equal the pre-change behaviour: the existing `validate_setup` tests still pass.

## Task 7: Use `load_approvers` in the cycle and record the commit SHA

Depends on: Task 6

In `src/superclaude/cli/issue_watch/cycle.py`, change `_Cycle.run` (cycle.py:904-927) so that in file mode it still calls `validate_setup` and builds the static snapshot as now (cycle.py:910-913), and in source mode it checks only the worktree there. In `_Cycle._steps`, immediately before the role read (cycle.py:948-963), call `load_approvers` for source mode with `self._tf_shared` so the fetch is counted once in `budget.shared_calls`, with `write_cache` set to false in a dry-run (a dry-run writes no state), store the ids in `self.approvers`, and on a refusal raise `_Stop(reason)` with the closed reason (`approvers_unreadable` or `approvers_invalid`). `self.approvers` is read only at cycle.py:954, after this point, and the other `self.snapshot` uses come after the role read. When the origin is `stale`, call `self._warn("approvers_stale", approvers_commit=..., approvers_age_s=...)`. In `_conclude` (cycle.py:1890) pass the commit SHA to `audit.cycle_line` as `approvers_commit` whenever a SHA is known.

Acceptance criteria:
- Tests in `tests/issue_watch/test_cycle.py` run a source-mode cycle and show: a listed account's approval is accepted and an unlisted account's approval is refused; the `cycle` audit line carries `approvers_commit`; `gh_calls` rises by exactly one compared with a file-mode cycle; a failed fetch with no cache stops the cycle with `approvers_unreadable` and exit 3 and launches nothing; an unusable list inside the stale window writes one `approvers_stale` warning and the cycle continues; a dry-run writes no cache file.
- A file-mode cycle's audit lines are unchanged (no `approvers_commit` key), so the existing cycle tests pass unchanged.
- `uv run pytest tests/issue_watch -v` passes.

## Task 8: Use `load_approvers` in `check-config`, first run, `stage-status` and `claim-status`

Depends on: Task 6

Update the read-only callers to the same resolver with `write_cache` false. In `src/superclaude/cli/issue_watch/cli.py` `check_config_command` (cli.py:229-260), replace the `validate_setup` and `approvers_summary` pair (cli.py:244-247): file mode prints `approvers_file mtime` as today; source mode prints `approvers_source: <repo>@<branch>:<path>`, `approvers_commit: <sha>` and `approvers_origin: fresh` or `stale (<age>s)`, and its docstring says a source-mode run always reads GitHub once. In `cycle.roster_report` (cycle.py:442-478) the first line becomes `approvers_source static_ids: <n>` in source mode and stays `approvers_file static_ids: <n>` in file mode. In `src/superclaude/cli/issue_watch/first_run.py` step 1 (first_run.py:230-251) use the same resolver and runner. In `src/superclaude/cli/issue_pipeline/cli.py`, `_load_stage_inputs` (570-595) and `_load_claim_inputs` (830-857) take the verb's existing runner and use the resolver instead of `validate_approvers`; both stay read-only.

Acceptance criteria:
- `tests/issue_watch/test_cli.py` shows `check-config` output for a source-mode config (the three new lines and the `approvers_source static_ids` line, only ids and closed words) and for a file-mode config (output identical to today); a refusal exits with the same codes as today (`approvers_invalid` exit 2).
- `tests/issue_watch/test_first_run.py` shows a source-mode first run passes step 1 with a good list and fails it with the closed reason on a bad one.
- `tests/issue_pipeline/test_stage_status.py` and `tests/issue_pipeline/test_claim_status.py` show both verbs accept an approval from a listed account and refuse an unlisted one in source mode, and leave the state directory untouched.
- `uv run pytest tests/issue_watch tests/issue_pipeline -v` passes.

## Phase 6: The generator writes the source, not a file

## Task 9: Stop `ensure_config` writing a local approvers file

Depends on: Task 2, Task 3, Task 4

In `src/superclaude/cli/issue_watch/defaults.py` add the module constants for the trusted branch (`integration` unless the owner answers otherwise) and the list directory `.github/issue-watch-approvers`; the repository is `github.REPO`. In `src/superclaude/cli/issue_watch/generate.py` `ensure_config` (generate.py:174-266): remove the local approvers path and file (generate.py:188, 191-192, 211-219, 239-257 and the `approvers_file` key at 230), write `approvers_source` (repo, branch, path `.github/issue-watch-approvers/<name>.txt`) instead, keep `"approver_roles": "on"`, and read the list once with `github.read_approvers_source` before writing anything. A missing list file skips the project with the closed reason `no_approvers_in_repo`; any other failed read or a text that `cycle.parse_approvers(..., allow_empty=True)` refuses skips it with `approvers_read_failed`. Remove `Outcome.approvers_path` (generate.py:85, 264) and update the module docstring (generate.py:1-23). In `src/superclaude/cli/issue_watch/dispatch.py` replace the `approvers_file_exists` entry of the skip-reason table (dispatch.py:88) with entries for the two new reasons, and drop `approver_read_failed` (dispatch.py:90) because the generator no longer resolves fixed logins. The `approver_logins` key stays accepted by `defaults.py` (existing defaults files and `tests/issue_watch/test_defaults.py` rely on it) with a one-line comment that generation no longer uses it.

Acceptance criteria:
- `tests/issue_watch/test_generate.py` shows: a generated config holds `approvers_source` and no `approvers_file`; no file is created beside the config in the config directory; a project whose list is absent on the trusted branch is skipped with `no_approvers_in_repo`; a failed read and an invalid list are skipped with `approvers_read_failed`; a leftover local `<name>-approvers.txt` no longer blocks generation; the generated config passes `cycle.load_config`.
- `tests/issue_watch/test_dispatch.py` and `tests/issue_watch/test_defaults.py` pass with the updated reason table and the unchanged `approver_logins` key.
- `uv run pytest tests/issue_watch -v` passes.

## Phase 7: Put the lists and the protection in the repo

## Task 10: Add CODEOWNERS and the two seeded list files

Depends on: Task 2

Create `.github/CODEOWNERS` with a comment line and two lines: `/.github/issue-watch-approvers/ @ironbelly` and `/.github/CODEOWNERS @ironbelly` (MF-2). Create `.github/issue-watch-approvers/IronClaude.txt` holding the ids 193966884, 254764696 and 7361222, and `.github/issue-watch-approvers/Coder.txt` holding 193966884 and 7361222, one id per line after one `#` header line each (the owner's account 7361222 is in both lists on purpose, as in the current local files). The file names equal the Orca repo names the generator uses (`<name>` in `ensure_config`). Add `tests/issue_watch/test_approvers_repo_files.py` that parses each file with `cycle.parse_approvers` and checks the expected id sets and that CODEOWNERS holds both lines, the list directory and itself (MF-2).

Acceptance criteria:
- `.github/CODEOWNERS`, `.github/issue-watch-approvers/IronClaude.txt` and `.github/issue-watch-approvers/Coder.txt` exist with the content above.
- The new test passes and fails when a list file gets a line that is not an account id or when either CODEOWNERS line is removed (MF-2).
- No other file is added under `.github/issue-watch-approvers/`.

## Task 11: Change the rulesets for the list path and keep the apply script and its tests consistent

Depends on: Task 1

Apply the form the owner chooses, using `./artifacts/t1-ruleset-test.md` as evidence. Form A (code-owner review): set `require_code_owner_review` to true in `.github/rulesets/protect-master.json` and in `.github/rulesets/protect-integration.json`, with `required_approving_review_count` set as Task 1 found necessary; the two files must stay equal apart from name and ref, because `scripts/apply_org_rulesets.py` `render_branch` (line 69) renders every branch ruleset from `protect-master.json` and `tests/org_rulesets/test_render.py` (lines 18-20) pins both files to that rendering. Under Form A, `.github/rulesets/other-repos/protect-main.json` (and any other full-role file in that folder that `tests/docs/test_branch_protection_rulesets.py` derives from protect-master, such as `protect-aidev02.json` if it exists) gets the same `require_code_owner_review` and review count as protect-master, and that test (its pins at lines 98 and 140-152, including the review count of 0) is updated in the same change, because `docs/developer-guide/branch-protection.md:204` says a ruleset, its guide and that test change together. The other-repos files are templates in this repo: this plan never applies them to another owner's repository, and `./artifacts/t11-owner-commands.md` tells the owner which other-repos templates changed (MF-3). Form B (path restriction): add `.github/rulesets/protect-approvers-path.json` (restricted paths: the list directory and `.github/CODEOWNERS`, MF-2), add its constant and its place in `plan_bodies` (apply script line 96), and update the ruleset-name expectations in `tests/org_rulesets/test_render.py` (the plan-order test) and `tests/org_rulesets/test_apply.py` (lines 49, 176-188, 357 and 384). Either way, update `docs/developer-guide/branch-protection.md` and `docs/developer-guide/branch-protection-multi-repo.md` to say what the ruleset now requires for the list path and who the code owner is. The apply script is not used for this change: it refuses a repository that lists the protected IronClaude ruleset ids (`scripts/apply_org_rulesets.py` lines 640-642 and 682-683), refuses a differing ruleset of the same name (699-701) and stops on any problem (859-860), so it cannot update an existing ruleset. Instead write `./artifacts/t11-owner-commands.md` with, for each changed live IronClaude ruleset file (`protect-master.json` and `protect-integration.json` under Form A, or the new Form B file; not the other-repos templates, which are only named per MF-3): the owner-run command `gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> --input ./artifacts/<file>.json` (the route of `docs/developer-guide/branch-protection.md:204`; the ids come from `gh api repos/IronbellyOrg/IronClaude/rulesets`) for a ruleset file that already exists on GitHub (Form A's `protect-master.json` and `protect-integration.json`), and for a file Form B adds, which has no id yet, `gh api --method POST repos/IronbellyOrg/IronClaude/rulesets --input ./artifacts/protect-approvers-path.json` (the create route of `docs/developer-guide/branch-protection.md:36-38`; N1); the ruleset JSON as changed, copied under `./artifacts/` as that body file; the read-back check `gh api repos/IronbellyOrg/IronClaude/rulesets/<id>` (for the POST, the id the POST prints; N1), whose `rules` and `enforcement` must match the body file (a `pull_request` rule may carry the extra default parameters listed in `GITHUB_RULE_DEFAULTS`, `scripts/apply_org_rulesets.py` lines 123-130, with their default values; those are not a mismatch); and a line saying the script is not used for the change and why (the line numbers above). The session runs none of these commands (MF-1).

Acceptance criteria:
- `uv run pytest tests/org_rulesets tests/docs/test_branch_protection_rulesets.py -v` passes (MF-3).
- Under Form A, `./artifacts/t11-owner-commands.md` names the other-repos template files that changed (MF-3).
- `./artifacts/t11-owner-commands.md` holds, for each changed live IronClaude ruleset file (not the other-repos templates), the owner-run `gh api --method PUT` command (existing ruleset) or POST command (new ruleset; N1), the body file copied under `./artifacts/`, the read-back check, and the line saying the apply script is not used (with its line numbers) (MF-1).
- The two branch ruleset files still render equal to `render_branch("integration")` and `render_branch("master")` (Form A), or the new ruleset appears in the planned bodies in the expected order (Form B).
- Both developer-guide files describe the new requirement and name the PUT or POST commands in `./artifacts/t11-owner-commands.md` as owner-run (MF-1, N1).

## Phase 8: Document, write the migration, draft the Coder rollout

## Task 12: Update the watcher docs and write the migration runbook

Depends on: Task 7, Task 8, Task 9, Task 10, Task 11

In `docs/designs/issue-watcher-setup.md`: add the `approvers_source` row to the config key table (next to the `approvers_file` row, line 97) and state that exactly one of the two is given; rewrite section 3 (the approvers file, from line 110) to describe source mode, the stale limit and the cached copy; update section 3.3 (the `check-config` lines, line 163) with the three new lines; add rows for `approvers_unreadable` and the `approvers_stale` warning to the reason tables (the `approvers_invalid` row is at line 514) and note the `approvers_commit` audit field; update the generator text (section 17, lines 900-924) for `approvers_source` and the two new skip reasons. Update the sentences that the new source makes false in `docs/designs/issue-watcher.md` (17 lines name the approvers file), `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (2 lines), `docs/user-guide/cli-groups.md` (1 line), and review `docs/designs/issue-pipeline-fu1.md` (7 lines) and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (2 lines), editing only a sentence the change makes false. Add a section "Move a project to approvers_source" to `docs/designs/issue-watcher-setup.md` as the migration runbook with exact commands, in this order: the list files and CODEOWNERS are merged on the trusted branch; the owner runs the PUT or POST commands in `./artifacts/t11-owner-commands.md` (MF-1, N1); each project's config swaps `approvers_file` for `approvers_source`; `superclaude issue-watch check-config --config <file>` is run; one live cycle shows an approval from a listed account accepted and one from an unlisted account refused; a test pull request that changes a list file is shown to be refused without the code owner's review; the old `~/.config/superclaude/issue-watch.d/<Project>-approvers.txt` files are renamed with a dated `.retired` suffix, backups kept, never deleted; the rollback (put `approvers_file` back) is written out.

Acceptance criteria:
- Every edit above is present, and the runbook section names the live checks of issue 900's "Done when" with the exact command for each.
- `grep -n "approvers_source" docs/designs/issue-watcher-setup.md` shows the config row, section 3, section 3.3, the reason tables, the generator text and the runbook.
- No doc still says the generator writes `<name>-approvers.txt` or skips with `approvers_file_exists`.

## Task 13: Draft the Coder rollout issue

Depends on: Task 12

Copy `~/.claude/ISSUE-HANDOFF.md` to `./artifacts/coder-rollout-issue.md` and fill every section of the copy (never edit the installed template). The issue asks the Coder repository to roll the new IronClaude version out through a template release so that workspaces get the `approvers_source` watcher, names the migration runbook from Task 12 as the steps to run after the roll-out, and states that both projects' configs switch only after the list files and CODEOWNERS are on the trusted branch. Do not file the issue: only the coordinator writes to GitHub.

Acceptance criteria:
- `./artifacts/coder-rollout-issue.md` exists, has every section of the handoff template filled, and links the migration runbook section by its heading.
- The file says in its first lines that it is a draft not yet filed.
