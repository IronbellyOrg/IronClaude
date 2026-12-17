sha256 of the file the reader was given: 4d0418b6e8b98e9337e4ea64235376af5a627b78859455427c08a02c8426749e
reader prompt: ./artifacts/reader-prompts/intake-read-2.md

Two disagreements, one on the `--resume` flag and one on the list-file format. I found no other disagreement between the text and the code, and the "held" list at the end is what I checked and found equal.

Code paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`. Text line numbers are in `refs/intake.md`.

## Disagreements (A and O)

**1. (A) `--resume` is not a flag of the driver.**
- Text, line 20: "`--resume <run-id>` finds the run folder `<run root>/<run-id>`: ... and `--config` is refused with `--resume`. An unknown id is `E-ITER-RUN-NOT-FOUND`."
- Code: `scripts/iterplan.py:245-261` builds the parser. `--run` and `--session` are always there, and `_intake_args` (`iterplan.py:533-549`) adds `--config`, `--iteration`, `--amend` and `--session-model`. A search of `scripts/` finds no `--resume` anywhere, and nothing refuses `--config` together with it.
- If someone passes `--resume` to the driver, the parser's `error()` raises `UsageError` (`iterplan.py:176-180`, caught at `404-405`), which is `E-ITER-USAGE` with exit 2.
- What the code does support is `--run <run dir>`, and the `<run root>/<run-id>` lookup is not implemented in the driver. The text does not say the flag belongs to the command layer.
- Outside the named files, `src/superclaude/commands/iteration-plan.md` (lines 9, 26, 34, 92) does define `--resume`, so this may be a command-level flag. I only searched for the string there.
- The run-root rule in that sentence matches the code: `config.DEFAULT_RUN_ROOT` and `intake.write_new_run` (`intake.py:633`), with a relative `run_root` taken from the working directory.

**2. (O) The approver list file format is not stated.**
- Text, line 11: "`yes` when the writer's account id is on a list that was read, `no` when every list was read and the id is on none".
- Code: `scripts/lib/intake.py:400-405`. A list is split on newlines and each line is stripped. Empty lines and lines starting with `#` (checked before stripping) are dropped. The writer's id, as `str(writer["id"])`, must equal a whole line.
- The text reads as the whole rule for "on a list" and omits the one-id-per-line format and the `#` skipping.

**3. (O, low) A failed read of the organization's issue fields stops every run.**
- Text, line 11: "a name that does not resolve only makes a watched repository not watcher-ready". Line 11 also names the two reads that stop on a non-404 failure: the approvers folder and the trigger label.
- Code: `intake.py:471` calls `read_org_fields` for every run, whether or not any repository is watched. It uses `api_json_optional` (`intake.py:228`). A 404 gives an empty field map, so the repository is not watcher-ready. Any other failure raises `E-ITER-GH-READ` (exit 3) through `gh.py:311-315`.
- This stop is not named in the text, which lists the other two non-404 stops explicitly. It is covered only by the generic `E-ITER-GH-READ` line in Stops.

## Notes (N)

- **Line 19, "every later wave".** `state.stale_waves` (`scripts/lib/state.py:578-593`) marks only later waves that have a record in `state.json`.
- **Line 19, "adding or removing a repository entry is refused too".** `config_diff` (`intake.py:667-676`) compares the whole repositories list with `watched` removed. A reorder of entries is therefore refused as well, and a reader would not guess that from the text.
- **Line 28, "prints only its `ITERPLAN` line (`code=` and `message=`)".** `_main` (`iterplan.py:410-415`) adds `run=` and `dir=` whenever the result carries a run. `_intake` sets `res.run = run` on a stop, so a stop raised after `run = existing` (`iterplan.py:605`), such as an amend refusal, would print them. Every stop the text lists comes before that point.
- **Line 14, order of keys.** In the code, `config_changes` and `unresolved_roles` come before `run=` and `dir=` (`iterplan.py:615-640`, `411-415`). The text lists them after.
- **Line 6, scope.** The code message for `E-ITER-GH-AUTH` (`intake.py:57`) says "or lacks a scope this skill needs". The code checks only whether `gh auth status` succeeds, so the text is right and the message is the loose part.

## What held (compared and found equal)

- **Line 3, signature and defaults.**
  - The `intake` flags match `iterplan.py:533-549`.
  - The default team file is `config.DEFAULT_CONFIG_PATH`.
  - The `--run` config choice is `a.config or recorded pointer or recorded path` (`iterplan.py:567-575`).
  - `--session-model` falls back to `ANTHROPIC_MODEL`, then `not reported`, is written only for a new run, and is ignored by `intake --run` (`iterplan.py:597-604`).
  - The run folder is made after every read, and a wait still makes it.
- **Step 1, refusals.** I checked each listed refusal and each item in the "not complete" list against `config.py` (`load`, `_read_json`, `validate`):
  - the 64 KiB cap, token-shaped values, and leftover placeholders;
  - the pointer rules, and the missing-file code;
  - the unique-id checks and the handoff-home and approver rules;
  - the access map, `light_profile`, `release`, `handoff.folder` and `branch_issue_pattern`;
  - the link-write ban, the reserved `other` id, theme clashes and task-id collisions;
  - handoff roles and numeric ranges.

  `team.example.json` contains 8 placeholder-shaped strings, so it is refused as it stands. The printed message carries no key path (`_error_result` uses `.message`).
- **Step 2.** `auth_status` returns false on any `GhError`, which covers `gh` missing or timing out (exit codes 127 and 124 over three tries). The writer comparison is case-insensitive, with exit 4 for both codes.
- **Step 3.**
  - Codes and exit codes match: unreadable 3, owner and fork parent `E-ITER-REPO-REFUSED` 4, rename and node id `E-ITER-REPO-RENAMED` 4.
  - The per-repository order is unreadable, owner, rename, node id (`intake.py:86-115`). The fork-parent check runs after the loop (`131-138`).
- **Step 4.**
  - `E-ITER-PROJECT-FIELD` covers an unresolved Project and a field that is not a `ProjectV2IterationField`.
  - The target is the exact title, else the earliest start strictly after today in the team zone, and `E-ITER-NO-ITERATION` otherwise.
  - The ending iteration is the one with `start <= today < end`.
  - `intake --run` reuses the recorded title.
- **Step 5.** The version must exit 0 and the help text must list `merge`, `ledger` and `fixcheck`. Anything else raises `E-ITER-NO-REVIEW-ENGINE`.
- **Step 6.**
  - Roles needed are `daily`, plus the handoff `pr_role` and `read_role` for the handoff home.
  - The identity file path and the recorded commit match.
  - An identity file with no `branch_roles` object is `E-ITER-CONFIG-INVALID` with exit 2.
  - Only the three role words with non-empty names count.
  - The team `branches` map is used only when there is no identity file, and an identity file plus a non-empty map is refused.
  - The last `branch-role` ruling wins.
  - The default branch never resolves a role (`branches.py:76-112`).
- **Step 7, approver rule and watcher readiness.**
  - The approver rule order is: not a user gives `no`, no daily branch gives `unknown`, then the list files.
  - The folder and suffix come from `release-pieces.json`.
  - Skipping an unreadable list, and a non-404 failure of the approvers folder or trigger label stopping with `E-ITER-GH-READ` (exit 3), both match.
  - Watcher readiness: three pipeline levels (`pipeline_levels_rulable`), the Status word option, the Approved field and option, the trigger label, and a name that fails to resolve only gives not-ready.
  - People access: the writer's own comes from `push`, an unreadable person gives `unknown` and is skipped as a mismatch, and mismatches are recorded, not refused.
  - Open milestones are read for in-scope repositories.
- **Step 8.** The folder name is the slug plus the UTC `yyyymmdd-hhmm`, and an existing name gives `E-ITER-RUN-LOCKED`. The five items listed match `create_run` and `write_new_run`, the record stub lists the unbuilt waves 8 and 12, umask 077 and mode 0700 are set, and `open_run` calls `tighten`.
- **Result line.** `project_write` is always `unknown`. `review_engine` is `ok`. `config_changes` shows `none` or the joined keys. `unresolved_roles` appears on a wait. `run=` and `dir=` are set by the driver, and `dir=` is the absolute path.
- **Waits and changes.**
  - The wait has exit 5, one explanatory line per role first, then one `DECISION NEEDED:` line naming every `KEY:role` (`wait_text`).
  - The `ruling add` flags and the approver-only rule with a quoted source match `rulings.add` and `_check_value`.
  - Amend:
    - A plain `intake --run` on a changed file is `E-ITER-CONFIG-INVALID`, and `--amend` without `--run` is a usage error.
    - Amend writes one `config-change` ruling per changed top-level key, backs up the old `config.lock.json`, and replaces it.
    - With no changed key it records, backs up and changes nothing, and `config_changes=none` is printed.
    - The refused keys are exactly `schema`, `organization`, `project_number`, `iteration_field` and `run_root`, plus every repository key other than `watched`.
  - `intake --run` re-reads all facts and rewrites `facts.json`, and the node-id check uses the recorded value.
  - The dir/not-built behaviour of other verbs matches, and `worker --take-over` exists.
- **Ends when and Stops.**
  - Four files plus an ok `intake` wave-0 receipt match `state.ends_0`.
  - The `E-ITER-RUN-LOCKED`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-NOT-FOUND`, `E-ITER-GH-READ` and `E-ITER-USAGE` parentheticals all match.
  - A `TablesError` has no `.code`, so `_error_result` gives `E-ITER-USAGE` with exit 1.
  - `NO_BLOCK` contains `E-ITER-USAGE`, and `E-ITER-ROLE-UNRESOLVED` has exit 5, so it is in `WAIT_CODES` and prints no block.

## Not verified

- **Gate "G1".** No intake gate with that name appears in `scripts/`, so I could not check the label "gate G1: config, access and branch roles".
- **Milestones.** `intake.py:530` reads `milestones?state=open` without paging. Whether this misses milestones beyond the first page depends on the GitHub default page size, which I did not check.
- **`--resume` in the command file.** I did not read `src/superclaude/commands/iteration-plan.md` beyond the search hits, so I did not check that the command enforces everything line 20 says.
- **`gh` reachability.** I did not exercise `gh` against real hosts, so the "no token scope is checked" claim rests on the code path only.
