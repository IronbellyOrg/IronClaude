sha256 of the file the reader was given: cb8e927120887a308f89784ab5211c13cdb76fc59996ce912ac5dad601c86f83
reader prompt: ./artifacts/reader-prompts/intake-read-1.md

**Disagreements (A and O)**

1. **O, amend with no changed key (reads as the whole rule).**
   - Text (Waits and changes, `--amend` bullet): "It records one `config-change` ruling per changed top-level key, backs up the old `config.lock.json`, and marks stale the first wave that reads each changed key and every later wave."
   - Code: `lib/intake.py:688-689` (`amend`) returns `[]` before it writes anything when `config_diff` finds no changed top-level key. This happens when the edit changes only whitespace, key order, or other bytes that parse to the same JSON.
   - In that case there is no backup, no ruling, and `config.lock.json` is not replaced.
   - The caller `iterplan.py:576-585` compares the `config.lock.json` file hash with the new file's hash. That check is skipped only for `--amend`. So the next plain `intake --run` still stops with `E-ITER-CONFIG-INVALID` ("the team file changed since the run was made"), and the result line says `config_changes=none` (`iterplan.py:629`).
   - A reader following the text would expect the amend to bring the file in. It does not.

No other A or O disagreements found.

**Notes (N)**

1. **Step order between steps 5 and 7.**
   - Text steps 5 and 7 are numbered as if the review-engine check comes before the organization Approved-field read.
   - In `gather`, `read_org_fields` (`intake.py:471`) and `resolve_release` (`intake.py:472`) run before `check_review_engine` (`intake.py:473`).
   - If both fail, the organization-field read stops the run first. A non-404 failure there gives `E-ITER-GH-READ`. The text never states a full order, only the per-repository order in step 3.

2. **`dir=` on an `intake --run` stop.**
   - Text: "Every built verb that has a run prints the absolute run folder as `dir=`".
   - A stopped `intake --run` that fails before `run = existing` (`iterplan.py:556-613`) returns `res.run = None`, so the ITERPLAN line has no `run=` or `dir=`. The Stops paragraph does say only `code=` and `message=` are printed.

3. **Empty `branches` map.**
   - Text: "a repository with both is `E-ITER-CONFIG-INVALID`".
   - `branches.py:87` tests `identity is not None and config_branches`. An empty `branches: {}` beside an identity file is not refused.

4. **Wording of the auth error in the code.**
   - The text says "no token scope is checked here". The code agrees: `check_auth` only runs `gh auth status`.
   - The code's own message at `intake.py:57` says "or lacks a scope this skill needs". That is a code message, not a text defect.

**What held (compared and equal)**

- **Line 3 (verb and defaults):**
  - the `--config`, `--iteration` and `--session-model` flags;
  - the default team file `~/.config/superclaude/iteration-plan.json` (`config.py:20`);
  - with `--run` and no `--config`, the file recorded in the run, and the pointer file when there is one (`iterplan.py:567-574`);
  - `--config` on the command line wins;
  - `--session-model` falls back to `ANTHROPIC_MODEL`, then `not reported`, is written to the `record.md` models line, and is used only for a new run (`iterplan.py:598-603`);
  - the run is made under `run_root`;
  - nothing is written before the reads pass;
  - a wait still makes the run folder.
- **Step 1, config loading and refusals:**
  - a missing file or pointer target gives `E-ITER-CONFIG-MISSING`; everything else gives `E-ITER-CONFIG-INVALID`;
  - the printed message omits the key path (`config.py:96` against `_error_result`, `iterplan.py:311`);
  - every item in the "refusals include" list matches `config.py` (`_read_json`, `load` and `validate`);
  - every item in the "not complete" list is also in the code, including the 64 KiB cap, the token-shaped value check, the pointer rules, and the unique-id checks (repository key, person id, login, capability tag, feature id);
  - a writer that is not the approver is refused;
  - a link write switched on is refused;
  - the two `{iteration}` and `{number}` checks are present.
- **Step 2, account checks:**
  - `gh auth status` failure, including `gh` missing or timing out, gives `E-ITER-GH-AUTH` with exit 4;
  - the writer login is compared without regard to case and gives `E-ITER-WRITER` with exit 4.
- **Step 3, repositories:**
  - the full name, node id and default branch are read;
  - an owner that is not the organization, and a fork parent of another configured repository, both give `E-ITER-REPO-REFUSED` with exit 4;
  - an unreadable repository gives `E-ITER-REPO-UNREADABLE` with exit 3;
  - a rename, or a node id that differs from the recorded one, gives `E-ITER-REPO-RENAMED`;
  - the per-repository order is unreadable, owner, rename, node id;
  - the fork-parent check runs after all repositories are read (`intake.py:80-139`).
- **Step 4, Project and iteration:**
  - the `E-ITER-PROJECT-FIELD` cases;
  - the exact `--iteration` title, else the earliest start strictly after today in the team time zone, else `E-ITER-NO-ITERATION`;
  - the ending iteration is `start <= today < end` and is stored in `facts.json`;
  - the recorded title is reused on `--run` (`iterplan.py:591`).
- **Step 5, review engine:**
  - `superclaude --version` must run;
  - `review --help` must exit 0 and list `merge`, `ledger` and `fixcheck` (`intake.py:287-325`, `vocabulary.json:458-472`).
- **Step 6, branch roles:**
  - the identity file is read from the live default branch, and the commit is recorded;
  - an identity file without a `branch_roles` object gives `E-ITER-CONFIG-INVALID` with exit 2;
  - only `daily`, `staging` and `release` with a non-empty string name count;
  - the team-file `branches` map is used only when there is no identity file;
  - the roles are `daily`, plus the handoff `pr_role` and `read_role` for the handoff home only;
  - an approver `branch-role` ruling is the fallback, and the last row for the key wins;
  - the default branch never resolves a role.
- **Step 7, watched repositories:**
  - watcher-ready means the trigger label exists and every configured name resolves (Status option for the planned word, all three Pipeline levels, the organization Approved field and its option);
  - an unresolved name only affects watched repositories;
  - the approver-rule order is: `no` if the writer is not a User (checked before the daily branch), `unknown` if there is no daily branch, then the list files on the daily branch;
  - the list folder and suffix come from `release-pieces.json`;
  - `yes` when the id is on a list that was read, `no` when every list was read and the id is on none, otherwise `unknown`;
  - a list that cannot be read is skipped;
  - a non-404 failure reading the folder or the label is not wrapped and gives `E-ITER-GH-READ` with exit 3;
  - the writer's own access comes from the repository `push` flag, and an unreadable person is `unknown` and not counted as a mismatch;
  - mismatches are recorded, not refused;
  - open milestones are read for in-scope repositories only.
- **Step 8, the run folder:**
  - the four files plus the run lock;
  - `config.lock.json` is a byte copy of the resolved file;
  - the folder name is the slug plus UTC `yyyymmdd-hhmm`;
  - an existing name gives `E-ITER-RUN-LOCKED` with exit 4;
  - umask 077, a 0700 folder, and `open_run` tightening an older, wider folder (`state.py:91-116`).
- **Result line (line 14):**
  - the keys and `project_write=unknown`;
  - `config_changes` only with `--amend`;
  - `unresolved_roles` on a wait;
  - `run=` and `dir=` are added by the driver.
- **Waits and changes:**
  - a wait exits 5 with one explanatory line per open role, then one `DECISION NEEDED:` line naming each repository and role;
  - the `ruling add` form works as written: `branch-role` is approver-only, the source needs a quoted string, and `--by` defaults to the approver and must be the approver;
  - `--amend` needs `--run`;
  - a plain `intake --run` on a changed team file gives `E-ITER-CONFIG-INVALID`;
  - `schema`, `organization`, `project_number`, `iteration_field` and `run_root` are refused, and so is any repository key other than `watched`, including adding or removing a repository entry;
  - the old `config.lock.json` is backed up and the stale-wave rule is carried by the config slices of `WAVE_INPUTS`;
  - `intake --run` reads everything again and enforces node ids;
  - the default run root `~/.local/state/superclaude/iteration-plan/runs` and the relative-`run_root` behaviour hold for the new-run path.
- **Ends when:** `ends_0` (`state.py:775`) needs the four files and an `ok` intake receipt for wave 0.
- **Stops:**
  - the listed codes and their causes;
  - `E-ITER-RUN-LOCKED` for a missing lock or a lock held by another session (`state.py:179-192`);
  - `E-ITER-OVERWRITE-REFUSED` for a stopped run (`state.py:716`);
  - `E-ITER-GH-READ` after three tries with exit 3;
  - `E-ITER-USAGE` with exit 1 for a table error, because `TablesError` has no code and exit 1 (`tables.py:20-24`, `iterplan.py:310`);
  - `status --stop` prints no block for `E-ITER-USAGE` (`NO_BLOCK`) and prints a single `DECISION NEEDED:` line, with no block, for `E-ITER-ROLE-UNRESOLVED` (`exit` 5 in `error-codes.json`, so it is in `WAIT_CODES`);
  - `status` can be called without `--run` when `--stop` is given (`iterplan.py:2513-2524`).

**Not verified, or not read**

- **`--resume <run-id>`:** `scripts/` has no `--resume` flag. `intake` would reject it as a parser error (`E-ITER-USAGE`).
  - The run-folder lookup, the "`--config` is refused with `--resume`" rule, and the run-root choice for a resume are written only in `SKILL.md:28` and `commands/iteration-plan.md:34,92`. Those are prose, not code.
  - I confirmed only that an unknown folder passed as `--run` gives `E-ITER-RUN-NOT-FOUND` (`state.py:109-112`).
  - I could not check the rest against code.
- **`record.md` template:** I did not read `templates/record.md`, so I did not check that the unbuilt-wave lines actually appear in the stub (only that `record_stub` fills them).
- **"Gate G1":** the label appears nowhere in `scripts/`, so the name is unverified.
- **`keys.py`, `thresholds.json`:** neither is referenced by any sentence of the text, so there was nothing to compare.
- **Files read outside your list:** `branches.py`, `release-pieces.json` and `error-codes.json` in full, and parts of `closeout.py` and `render.py` for `NO_BLOCK`, `WAIT_CODES` and `untrusted_title`. I used them only to check sentences that name them.
- **Not read:** the rest of `iterplan.py` beyond the intake verb, the shared run opening and `status`.

Files compared (all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`):
- `refs/intake.md` (the text)
- `scripts/iterplan.py`
- `scripts/lib/intake.py`
- `scripts/lib/config.py`
- `scripts/lib/state.py`
- `scripts/lib/gh.py`
- `scripts/lib/rulings.py`
- `scripts/lib/tables.py`
- `scripts/lib/branches.py`
- `data/vocabulary.json`
- `data/release-pieces.json`
- `data/error-codes.json`
