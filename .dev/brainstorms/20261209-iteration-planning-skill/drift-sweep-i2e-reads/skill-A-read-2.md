sha256 of the file the reader was given: 282fbdbc395802d1c82bf7ab4da6ff0d2ff8acd15f888bf58fd228dc89f7a12b (SKILL.md); 26c81b2c38c8350dbcb109024bece7136ce592c548652de2e4120ab40db178f6 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-A-read-2.md

**Result: no wrong statement (A) found in the 19 rows. One omission (O) and four wording points (N).**

I read every named cell of rows 1 to 19 in SKILL.md and the same entries in error-codes.json. Both files carry identical text for the rows I compared by eye. I also grepped for one long clause (the GH-READ "though a failed listing…" part) and one long parenthetical (the OVERWRITE-REFUSED "this last stop marks…" part) in both files, and each matched exactly once per file.

## Disagreements (A and O)

**O: E-ITER-OVERWRITE-REFUSED, the installed-file clause.** The row reads: "…or the hash of an installed file changed (the skill's `scripts/`, `data/` and `templates/` folders, the worker agent copy, the guard script or the team file; …)". Wave is "any". The clause has no qualifier about when the hash is compared. The code compares it in only two places:
- `state.check_install` is called from `workers.py:256`, in `start_wave`. That runs only for the first worker of a wave that has no start record (`workers.py:254-255` returns early otherwise).
- It is called again from `workers.py:500`, in `end_check` (`worker --end-check`).

No other verb compares install hashes. `state.py:687-705` is the definition. A change to an installed file is therefore only noticed at the next worker-wave start or at a wave end-check. The row reads as if any verb at any wave catches it. This is COMPLETE-CLAIMING: the clause stands unqualified inside a "wave any" row. The clause before it does say "during a worker wave", but only for the changed-file and new-file case.

## Wording points (N)

- **E-ITER-RUN-NOT-FOUND, "a run id or a `--run` folder names no run".** No verb takes a run id separately. The only way to name a run is `--run <folder>` (`iterplan.py:248`, `state.open_run` at `state.py:109-116`). A bare id works only if it happens to resolve as a path from the current directory. A run id in an approval line is checked against the run's id and gives `E-ITER-APPROVAL-REFUSED` (`iterplan.py:2268`), not this code.
- **E-ITER-REPO-REFUSED, "a host name".** `gh.py:116` refuses a call whose joined arguments contain `://`, `--hostname` or `GH_HOST`. A bare host name in an argument is not refused by that test.
- **E-ITER-GH-AUTH.** The text says "no token scope is checked", and the code agrees: only the exit code of `gh auth status` is read (`gh.py:353-358`, `intake.py:53-59`). The code's own message at `intake.py:57` says "or lacks a scope this skill needs", which contradicts the text. This is a mismatch in the code's message, not in the text.
- **E-ITER-USAGE.** A verb listed in `ALL_VERBS` but not registered prints `not-built` and exits 2 with no E-ITER code (`iterplan.py:320-338`). Examples are `prs`, `prepare place`, `build handoffs`, `check handoffs` and `publish-prep`. No row in my region mentions this. The row's "unknown verb" does not cover it, and it is not an E-ITER-USAGE case.

## What held

**NOT-A-PERSON-SESSION**
- No driver code raises it. The only reference is `closeout.py:42` (`NO_BLOCK`).

**RUN-NOT-FOUND**
- Raise sites match the row:
  - `open_run` (`state.py:109-116`).
  - `Ctx.config` for a missing or unreadable `config.lock.json` (`iterplan.py:190-204`).
  - `_facts` (`iterplan.py:647-653`).
  - `safe_join` and `_rel` for a path outside the run folder.
  - `_quiet` for a path that is not a file (`iterplan.py:515-522`).
  - Worker arguments (`workers.py:244-249, 317-381`): not a worker wave (2, 3, 4, 9), bad or reused id, no `--stub`, missing stub, stub written after the wave start, first line not exactly `Status: incomplete`, reused prompt name.
- `end_check` makes none of those checks and gives `E-ITER-WORKER-STALLED` for a wave with no start record (`workers.py:479-481`).
- `status` writes its report without `facts.json` or `config.lock.json` (`_status_inputs`, `iterplan.py:2478-2484`).
- `status --stop` prints the block with no `--run` or with an existing run (`iterplan.py:2513-2524`). With a missing run it fails at `open_run`.
- `prints_block` is true for this code, so it is not a no-block code.

**USAGE**
- Covers the no-verb or dash-first case, the unknown verb, `UsageError` and `_Parser.error`, all exit 2.
- `KeysError` and `TablesError` have no `code`, so `_error_result` gives `E-ITER-USAGE` (`iterplan.py:309-317`). Both set `exit_code = 1` (`keys.py:16-22`, `tables.py:20-24`).

**CONFIG-MISSING**
- Raised at `config.py:109` for the first file or the pointer target, exit 2.
- Only `config.load`, which is intake, calls it.

**CONFIG-INVALID**
- Raise sites:
  - `config._bad`.
  - Changed team file without `--amend` (`iterplan.py:576-585`).
  - `config_diff` (`intake.py:654-678`).
  - `branches.py:66` (malformed identity file) and `branches.py:89` (`branches` map beside an identity file).
  - `branches.py:86` (not a role) and `gh.py:108` (empty or non-text call).
- Both identity-file cases apply only to in-scope repositories: `needed_roles` gives `[]` for others, and `read_identity` is called only for in-scope ones.
- A `config.lock.json` that parses but fails the rules raises `ConfigError` through `Ctx.config`. `ConfigError` is not a `ValueError`, so `status` does not swallow it.
- Role arguments come only from vocabulary and validated config, so the "no verb reaches either with user input" claim holds (`resolve` has one caller, `intake.py:486`).

**GH-AUTH**
- `intake.py:53-59`, wave 0, exit 4. Any failed read of `auth status` counts: not signed in, gh missing (rc 127), timeout (rc 124).

**WRITER**
- Wave 0 is `intake.read_writer` (`intake.py:62-77`). Wave 11 has the same verb-level stop at `apply.py:86`, exit 4.
- The approver case exists only in `approved_refusals` (`gh.py:671-672`). It is journaled `failed` by `_approve` (`apply.py:510-513`) and by the `set_approved` catch (`apply.py:519-524`). The verb then exits 1 with `E-ITER-WRITE-FAILED` (`apply.py:1037-1049`).

**REPO-REFUSED**
- Every listed refusal is in `gh.validate`, `_validate_api`, `validate_write`, `_validate_project_write`, `write` or `build_write`.
- Also verified:
  - The owner and fork-parent checks (`intake.py:96-101, 131-138`).
  - The wave 11 Project-id check (`apply.py:948-959`).
  - The in-row journaling as `failed`.
  - Exit 4 on every site.

**REPO-UNREADABLE**
- `intake.py:87-94`. It catches every `GhError` from the repo read, exit 3.

**REPO-RENAMED**
- The owner check comes first (`intake.py:96`). Then the full name is compared case-insensitively. The node id is compared only when the run recorded one. Exit 4.

**PROJECT-FIELD**
- `intake.py:152-154` and `186-193`, exit 2. Wave 11 reaches it through `apply.project_of`.
- A missing Status, Pipeline or Approved name goes to `problems`, which only affects `watcher_ready` for watched repositories (`resolve_release`, `gather`).

**NO-ITERATION**
- Both sites are in `pick_iteration` (`intake.py:215, 221`), exit 2.

**ROLE-UNRESOLVED**
- Needed roles: `daily` for in-scope repositories, plus `pr_role` and `read_role` for the handoff home (`intake.py:355-363`, vocabulary `roles_needed_in_scope`).
- The `branches` map counts only when there is no identity file (`branches.py:92-100`).
- A `branch-role` ruling is the last source.
- The result is a wait, exit 5 (`branches.py:42-43`, `iterplan.py:632-639`).

**NO-REVIEW-ENGINE**
- `intake.py:287-325`, with command, version args, help args and subcommands `merge`, `ledger`, `fixcheck` from vocabulary.
- It runs in `gather`, before any run folder is written. Exit 2.

**RUN-LOCKED**
- `state.py:130, 169, 184, 188, 198`.
- `status` takes no lock (`needs_run=False`, and `_status` never calls `hold`).
- `closeout.check_lock` (`closeout.py:463-475`) matches "only while another session holds it and the run is not stopped".

**GH-READ**
- Raise sites are `gh.py:311`, `gh.py:382` and `snapshot.py:188`.
- Every tolerant catch is in the row's list:
  - People access (`intake.py:437`).
  - Approver list files (`intake.py:395`).
  - Blocked-by list (`snapshot.py:132`).
  - Trigger label time (`live.py:197`).
- The approver-folder listing is not caught (`intake.py:374`), so it stops the run.
- `status` catches `GhError` and `SnapshotError` (`closeout.py:392-401`).
- The Date-header failure occurs only inside `_clock_after`, reached from `_approve` inside `execute`'s catch.
- The board spill at `snapshot.py:185-192` has exit 3. `_pull` and `_live` turn it into exit 1. Outside a row, `apply` stops with exit 3 at `reader.board()`, `count_rule` and `dry_run`.

**RULING-INVALID**
- Code fixed in `RulingError`. Exit 2, except exit 4 for a missing approver quote (`rulings.py:250-259`).

**SNAPSHOT-COUNT**
- Second count and board total after one re-pull (`snapshot.py:229-256`, exit 1).
- `_no_snapshot` is used by exactly four verbs: carryover, ongoing, prepare and live (`iterplan.py:717, 748, 928, 1732`).
- The incomplete-board and row-count cases are at `iterplan.py:718-727` and `758-768`.
- Waves 1, 1, 2 and 10 match the verbs' registered waves.

**OVERWRITE-REFUSED (other clauses)**
- `check_overwrite` (`state.py:650-659`) and the end-check foreign-file case (`workers.py:511-536`).
- The hash set is scripts, data, templates, agent, guard and config (`state.py:663-678`).
- Only `check_install` marks the run stopped (`state.py:696`).
- `hold` and the `--take-over` path call `refuse_if_stopped` (`state.py:716-723`, `iterplan.py:394-396`). `status` does neither.

## Not read or not verified

- **Command file (row 1):** the claim that "the command file stops the session" refers to the `/sc:` command file, which I did not read. I verified only that no driver code raises the code.
- **Runtime output:** I did not confirm that `superclaude review --help` prints `merge`, `ledger` and `fixcheck` at runtime. I confirmed only that `cli/review` defines commands named `merge`, `fixcheck` and `ledger`.
- **Other lib modules:** I did not read these in full. I only grepped them for the error codes and for `read_board`, `board_rows`, `snapshot.pull`, `live.read` and `read_with_date` call sites:
  - `qa`, `review`, `brief`, `cards`, `links`, `selection`, `workmap`, `mapcheck`, `readycheck`, `writeplan`, `render`, `themes`, `assignment`, `journal`, `planrecord`
  - `cli/review/ledger.py`
- **Out of scope:** I did not open `.dev/`, `tests/` or any design document.

Files read:
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- In `scripts/lib/`: `state.py`, `workers.py`, `config.py`, `intake.py`, `gh.py`, `apply.py`, `closeout.py`, `branches.py`, `rulings.py`, `snapshot.py`, `tables.py`, `keys.py`, `live.py`
