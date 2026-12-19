sha256 of the file the reader was given: 1e29d77f3e0ae72515d2a0d24b53737dd8e057a303cc178988d98f45b8721a4f
reader prompt: ./artifacts/reader-prompts/intake-read-3.md

**Disagreements (A and O)**

None. I found no sentence that states a condition the code does not enforce, and I found no value, exit code, error code, order within a numbered rule, or list that is wrong. I found no complete-claiming omission that would change what a reader does.

**Notes (N, wording only)**

1. Line 5, item 4: "an Iteration field that is not an iteration field". `read_project` (`intake.py:186-193`) raises `E-ITER-PROJECT-FIELD` (exit 2) for two cases. One is a field of the configured name with another type. The other is no field of that name on the Project, because `fields.get()` then returns `{}` and its type is `None`. The text names only the first case in words. The code and exit code are the same, so no action changes.

2. Numbered order versus code order. Item 5 (review engine) comes before item 7, which holds the organization issue-fields read. In `gather` (`intake.py:471-473`), `read_org_fields` and `resolve_release` run before `check_review_engine`. If both fail, the code stops with `E-ITER-GH-READ` (a non-404 failure of the org-fields read) before `E-ITER-NO-REVIEW-ENGINE`. The text states an order only inside items 3 and 7, and both of those match the code. The list as a whole does not claim an execution order.

3. "marks stale the first wave that reads each changed key and every later wave". `amend` (`intake.py:681-705`) marks nothing. It rewrites `config.lock.json`, and `stale_waves` (`state.py:578-593`) derives staleness later by comparing hashes. The effect matches the text. Only the mechanism is described loosely.

**What held**

Line 3 and the verb form:
- `--session-model` falls back to `ANTHROPIC_MODEL`, then `not reported`. It goes into the `record.md` of a new run and is ignored by `intake --run` (`iterplan.py:598-603`, `intake.py:602-616`).
- The default team file is `DEFAULT_CONFIG_PATH`. With `--run` and no `--config`, the file used is the recorded pointer, else the recorded path. An explicit `--config` wins (`iterplan.py:567-575`).
- The run folder goes under `run_root` (`intake.py:633`).
- A role that no source gives is returned as a wait, and the run folder is still made (`iterplan.py:593-609,631-639`).

Item 1 (config):
- The size limit is 64 KiB, and a token-shaped value is refused.
- A pointer is followed one level. A pointer with extra keys, a bad `config_path`, or a pointer to a pointer is refused.
- A missing file is `E-ITER-CONFIG-MISSING`. Everything else is `E-ITER-CONFIG-INVALID`.
- The printed message omits the key path (`config.py:90-98`, `iterplan.py:309-317`).
- Every refusal listed in the first list exists in `validate`. I checked each one: placeholder, unknown or missing key, schema, IANA zone, uniqueness of repo key, person id, login, capability tag and feature id, repo owner, handoff-home count and scope, approver count, approver active, writer is approver, access map complete, `light_profile` required, `release` required when watched, `{iteration}`, `{number}`, and link writes off.
- Every refusal in the "not complete" list also exists. That covers regular file, valid JSON, writer is a person id, tag held by an active person, area owner active, reserved `other`, theme in two features, task-id collision, handoff role, and number ranges.
- The shipped example `templates/team.example.json` contains 8 placeholder-shaped strings. I did not run the validator on it.

Item 2 (auth and writer):
- `E-ITER-GH-AUTH` is exit 4. It also covers a missing `gh` (rc 127) and a timeout (rc 124), because `auth_status` returns False on any `GhError`.
- No scope is checked.
- The writer comparison is case-insensitive, `E-ITER-WRITER`, exit 4.

Item 3 (repositories):
- The repository fields read are full name, node id and default branch.
- The per-repository order is unreadable, owner, rename, node id (`intake.py:88-115`).
- The fork-parent check runs after the loop. Owner and fork-parent are `E-ITER-REPO-REFUSED`, exit 4. Unreadable is exit 3. Rename is also raised for a node id differing from the recorded one.

Item 4 (Project and iteration):
- A Project that does not resolve gives `E-ITER-PROJECT-FIELD`.
- The target is the exact `--iteration` title, else the earliest start after today in the team time zone. A missing title, or no later iteration, gives `E-ITER-NO-ITERATION`.
- The ending iteration is the one where `start <= today < end`. Both are recorded in `facts.json`.
- `intake --run` reuses the recorded title when `--iteration` is absent (`iterplan.py:591`).

Item 5 (review engine):
- `superclaude --version` must run, and `review --help` must list `merge`, `ledger` and `fixcheck`. Otherwise `E-ITER-NO-REVIEW-ENGINE` is raised with no fallback.

Item 6 (branch roles):
- The `daily` role is needed for every in-scope repository. The handoff home adds `pr_role` and `read_role` (`needed_roles`).
- The identity file path is `.github/iteration-plan-identity.json`, read on the live default branch, and the commit is recorded.
- A missing `branch_roles` object gives `E-ITER-CONFIG-INVALID`, exit 2.
- Only `daily`, `staging` and `release` with a non-empty string name count.
- The team file `branches` map is used only when there is no identity file. An identity file plus a non-empty `branches` map is `E-ITER-CONFIG-INVALID`.
- A role neither source gives falls to the last `branch-role` row for `<repo>:<role>`. It never comes from the default branch.

Item 7 (watchers and access):
- Watcher-ready means the trigger label exists and every release name resolves.
- The Status option comes from the planned word, the Pipeline field must have all three levels, and the Approved field must have the configured option.
- An unresolved name only makes the repository not ready.
- The approver rule runs in this order: not a User gives `no`, then no daily branch gives `unknown`, then the list files are read. The folder and suffix come from `release-pieces.json`.
- `yes` is returned on the first list containing the id. `no` needs every list read. Otherwise the result is `unknown`.
- A list file read that fails is skipped (`except GhError: continue`).
- Blank lines and lines starting with `#` are skipped. The writer id is matched as a string.
- The unwrapped 404-accepting reads are the org issue-fields, the identity file plus its branch read, the approvers listing and the trigger label. Any other failure of those raises `E-ITER-GH-READ`, exit 3.
- Access uses the repository `push` flag for the writer. Other people come from the collaborator permission endpoint, a `GhError` gives `unknown`, and `unknown` is not counted as a mismatch.
- Open milestones are read for in-scope repositories.

Item 8 and the result line:
- The files made are `config.lock.json` (a byte copy of the resolved file), `facts.json`, `record.md` with unbuilt-wave lines for 8 and 12, `state.json`, and the lock.
- The folder name is `<slug>-<UTC yyyymmdd-hhmm>`. An existing name gives `E-ITER-RUN-LOCKED`, exit 4.
- `open_run` calls `tighten` on the run folder.
- The result line keys are iteration, repositories, `watcher_ready`, `approver_rule` (watched repositories only), `project_write` (always `"unknown"`), `review_engine`, then `config_changes` after `--amend` and `unresolved_roles` on a wait, with `run` and `dir` appended.
- "Ends when" matches `ends_0`: four files plus an `ok` intake receipt at wave 0.

Waits and changes:
- The wait exits 5 with an `ITERPLAN` line, then one explanatory line per role (the first line of `Unresolved.wait_text`), then one `DECISION NEEDED:` line naming all `repo:role` pairs.
- The `ruling add` form matches `_ruling_add_args`. `branch-role` is approver-only. `--by` must be the approver. The source needs a double-quoted span of at least 3 characters (exit 4 if missing). The key and value are validated.
- `--amend` without `--run` raises `UsageError`, which becomes `E-ITER-USAGE`.
- Plain `intake --run` on a changed file raises `E-ITER-CONFIG-INVALID` (`iterplan.py:576-585`).
- `amend` records one `config-change` ruling per changed top-level key, backs up the old lock, and writes the new lock. A no-diff edit does none of that, shows `config_changes=none`, and a later plain `intake --run` still stops.
- The refused keys are `schema`, `organization`, `project_number`, `iteration_field` and `run_root`. For repositories, only `watched` may change, so adding, removing or reordering an entry is refused.
- `intake --run` rereads everything, rewrites `facts.json`, and checks node ids against the recorded ones.
- `run_root` defaults to `~/.local/state/superclaude/iteration-plan/runs`, and a relative `run_root` resolves from the current directory.
- `dir=` is the absolute run path, and a not-built verb prints only `message=`.
- `worker --take-over` exists and skips the lock check.

Stops:
- Every `IntakeError`, `StateError` and config code the intake path can raise is in the list.
- The `RUN-LOCKED` parenthetical matches `hold()` (no lock, or another session).
- `OVERWRITE-REFUSED` comes from `refuse_if_stopped`.
- A `TablesError` has no `code` and has `exit_code` 1. `_error_result` therefore gives `E-ITER-USAGE` with exit 1.
- `E-ITER-USAGE` is in `NO_BLOCK`, so `status --stop` returns no block.
- `E-ITER-ROLE-UNRESOLVED` has exit 5 in `error-codes.json`, so it is in `WAIT_CODES`. `status --stop` gives it a `DECISION NEEDED` line and no block.
- An intake stop prints only `code=` and `message=`.

**Not verified**

- `--resume <run-id>`, its refusal of `--config`, and the lookup of `<run root>/<run-id>`. No `--resume` flag exists in the driver or library code, so this sits in the command file, which was outside my list.
- The content of the block in `refs/return-contract.md`. I confirmed that `status --stop` prints a block through `closeout.render_block`, but I did not compare it with that file.
- The "gate G1" label. It appears only in `SKILL.md`, which is not code.
- That the shipped example is actually refused. I only confirmed it contains placeholder-shaped strings that `RE_PLACEHOLDER` would match.
- That every `rulings.tsv` shape the table reader rejects gives the exit 1 stop. I read the reader's logic, not `tsv-schemas.json` in full.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `refs/intake.md`
- `scripts/iterplan.py`
- `scripts/lib/intake.py`
- `scripts/lib/config.py`
- `scripts/lib/state.py`
- `scripts/lib/gh.py`
- `scripts/lib/rulings.py`
- `scripts/lib/tables.py`
- `scripts/lib/keys.py` (first 60 lines)
- `scripts/lib/branches.py`
- `scripts/lib/closeout.py` (only `NO_BLOCK`, `CODES`, `WAIT_CODES`, `prints_block`, `wait_line` and the start of `values_for`)
- `data/vocabulary.json`
- `data/thresholds.json`
- `data/release-pieces.json`
- `data/error-codes.json` (one grep)
- `data/tsv-schemas.json` (one grep)
- `templates/team.example.json` (a count of placeholder-shaped matches)
