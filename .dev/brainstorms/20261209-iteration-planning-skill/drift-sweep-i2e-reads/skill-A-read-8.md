sha256 of the file the reader was given: 888d781b0cb490627beb0ddb278caf128277c91c491fd59058103f041305e204 (SKILL.md); c06c5ee31690ad9cf7a573e83ae9b1a0080b94adf603840cc61878122e3e82c3 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-A-read-8.md

I found no disagreement of type A or O in rows 1 to 19 or in their JSON entries. The few small differences I did find are wording only (type N).

## Disagreements (A and O)

None. I traced every raise site for the 19 codes in `scripts/`. Each one falls under a condition the text states. Rows 1 to 19 of `SKILL.md` (lines 129 to 147) and the JSON entries read word for word the same in every cell. They differ only in the exit cell, where the SKILL has `none` and the JSON has `null`. The JSON holds 38 entries, so "38 rows" is right.

## Notes (N)

1. **N, `E-ITER-REPO-REFUSED`, "any argument that holds `orca`".**
   - The code (`gh.py:122`, `gh.py:407`) matches `"orca"` case-insensitively in the space-joined arguments.
   - The text does not say it is case-insensitive.

2. **N, `E-ITER-NO-REVIEW-ENGINE`, "`superclaude review merge, ledger or fixcheck is not available`".**
   - `intake.py:314-321` also raises it when `superclaude review --help` exits nonzero, even if all three names appear.
   - The names are tested as substrings of the help output.
   - Only the wording of the second clause is looser than the code.

3. **N, `E-ITER-RUN-LOCKED`.**
   - `state.py:169` ("the run already has a lock") is a fourth raise site that the row does not list.
   - It is only reachable inside `create_run`, right after the folder was just created, so it can't happen in practice.

4. **N, `E-ITER-NOT-A-PERSON-SESSION`, exit "none".**
   - `iterplan.py:2507-2512` returns `status` result `stopped` with exit 2 for `status --stop E-ITER-NOT-A-PERSON-SESSION`. That is the code a stop call echoes, not one the driver raises.
   - The "no driver code raises it" claim holds. The only mentions are `NO_BLOCK` and a docstring in `closeout.py`.
   - The same applies to `E-ITER-USAGE` under `status --stop`.

5. **N, `E-ITER-CONFIG-INVALID`, "an identity file is malformed (both only for a repository that is in scope)".**
   - The identity file is read only when the repository is in scope and its live `default_branch` is non-empty (`intake.py:476-482`).
   - If the default branch is empty, neither the "branches beside an identity file" refusal nor the malformed-file refusal can fire. This is an edge case and does not change what a reader would do.

## What held

**Table against JSON**
- All 19 rows match the JSON in code, wave, when, effect and exit.

**`E-ITER-RUN-NOT-FOUND`**
- No folder or no `state.json` at `state.py:112`.
- No `facts.json` at `iterplan.py:651`.
- No or unreadable `config.lock.json` at `iterplan.py:195` and `iterplan.py:203`.
- `status` swallows the missing-file errors for those two files at `iterplan.py:2483`.
- `status --stop` without `--run`, or with an existing run, prints the block (`iterplan.py:2518`).
- A worker start is refused for:
  - a non-worker wave (`workers.py:244`);
  - a bad or reused id (`workers.py:317`, `workers.py:365`);
  - no `--stub` (`workers.py:323`);
  - a missing stub (`workers.py:336`);
  - a stub written after the wave started (`workers.py:341`);
  - a stub whose first line is not `Status: incomplete` (`workers.py:44`, `workers.py:348`);
  - a reused prompt name (`workers.py:375`);
  - a path outside the run folder (`workers.py:287`, `state.py:55`).
- `quiet` is refused for a path that is not an existing file (`iterplan.py:518`).
- `worker --end-check` has no wave-number check, and a missing start record gives `E-ITER-WORKER-STALLED` (`workers.py:478-481`).

**`E-ITER-USAGE`**
- No verb or a leading dash (`iterplan.py:233`, `iterplan.py:365`).
- An unknown verb (`iterplan.py:375`).
- Flag errors go through `_Parser.error` to `UsageError` (`iterplan.py:176`, `iterplan.py:404`).
- `KeysError` and `TablesError` have no `code` and set exit 1, so they print `E-ITER-USAGE` with exit 1 (`iterplan.py:310`, `keys.py:21`, `tables.py:23`).

**`E-ITER-CONFIG-MISSING` and `E-ITER-CONFIG-INVALID`**
- `E-ITER-CONFIG-MISSING` fires when the file or a pointer target does not exist (`config.py:108-109`).
- The changed team file without `--amend` is refused at `iterplan.py:576-585`.
- A refused amend key or repository change is at `intake.py:654-678`.
- `branches` beside an identity file is at `branches.py:87-91`.
- A malformed identity file is at `branches.py:57-68`.
- A lock copy that no longer passes the rules is refused through `Ctx.config` (`iterplan.py:200`). `ConfigError` is not a `ValueError`, so it reaches the driver as `E-ITER-CONFIG-INVALID`.
- The two internal guards are at `gh.py:107-108` and `branches.py:85-86`. No other site raises this code.

**`E-ITER-GH-AUTH`**
- It is any failure of `gh auth status`, with no scope check, and covers a missing or timed-out `gh` (`gh.py:66-82`, `gh.py:353-358`, `intake.py:53-59`).

**`E-ITER-WRITER`**
- The login comparison is at `intake.py:62-70`.
- The login check at the start of `apply --approved` is a verb stop (`apply.py:86`).
- Inside a row, both the login case and the approver case come from `approved_refusals` (`gh.py:667-672`) and are journaled `failed` (`apply.py:510-513`).
- The WRITE-FAILED exit of 1 comes from `apply.py:1042-1049`.
- Config validation forces the writer to be the approver (`config.py:371`).

**`E-ITER-REPO-REFUSED`**
- All the listed refusals are in `gh.py` (`gh.py:105-285`, `gh.py:392-611`):
  - an API method or `--input`;
  - field flags outside GraphQL;
  - a GraphQL mutation;
  - an item edit for another Project;
  - a label body that is not the configured one;
  - an `Approved` body that is not the configured one;
  - a repository the config does not name;
  - a missing or doubled `--repo`;
  - a Project call without the configured organization and number;
  - a placeholder;
  - a `://` URL in a read;
  - `--hostname` or `GH_HOST`;
  - `orca`;
  - a write file not directly in `tmp/`;
  - an `Approved` write not made by `set_approved`.
- The foreign-owner and fork-parent refusals are at `intake.py:96-100` and `intake.py:131-138`.
- The wave 11 Project-id check is at `apply.py:948-957`.
- A GhError inside a row is journaled `failed` (`apply.py:395-402`).

**`E-ITER-REPO-UNREADABLE` and `E-ITER-REPO-RENAMED`**
- Unreadable: `intake.py:87-94`.
- Renamed: the owner check comes first (`intake.py:96`), then the full name (`intake.py:103`, case-insensitive), then the node id (`intake.py:109-115`).

**`E-ITER-PROJECT-FIELD` and `E-ITER-NO-ITERATION`**
- Project-field: Project not resolved (`intake.py:152-155`), and a missing or non-iteration field (`intake.py:186-193`).
- Missing Status, Pipeline or Approved names only add `problems`, which make a repository not watcher-ready (`intake.py:239-283`, `intake.py:517`). The wave 11 raise comes through `apply.project_of` (`apply.py:950`).
- No-iteration: `intake.py:216` and `intake.py:222`.

**`E-ITER-ROLE-UNRESOLVED` and `E-ITER-NO-REVIEW-ENGINE`**
- `roles_needed_in_scope` is `["daily"]` (`vocabulary.json:450`).
- Handoff roles are added for the handoff-home repository (`intake.py:355-363`).
- A branch map counts only when there is no identity file (`branches.py:99`).
- A `branch-role` ruling with a non-empty value counts (`branches.py:103-111`).
- The wait exits 5 (`iterplan.py:632-639`).
- Review engine: the command is `superclaude`, args `--version`, then `review --help` with `merge`, `ledger` and `fixcheck` required (`vocabulary.json:458-471`, `intake.py:287-325`). Exit is 2.

**`E-ITER-RUN-LOCKED`**
- Another session's lock or no lock: `state.py:179-192`.
- An existing run folder name: `state.py:130`.
- No lock to take over: `state.py:197`.
- `status` takes no lock because it has `needs_run=False` (`iterplan.py:2551`).
- `status --final` is refused only when another session holds the lock and the run is not stopped (`closeout.py:463-475`).

**`E-ITER-GH-READ`**
- Three tries: `gh.py:24`, `gh.py:288-315`.
- A missing Date header: `gh.py:382`. It is reached only from `apply._clock_after` inside a row (`apply.py:572`, `apply.py:580`).
- The board second-page spill: `snapshot.py:185-192`.
- Reads recorded as `unknown`:
  - people access (`intake.py:437-438`);
  - approver list files, though a failed folder listing is not caught (`intake.py:374`, `intake.py:392-396`);
  - the blocked-by list (`snapshot.py:125-134`);
  - trigger-label time (`live.py:188-197`).
- Uncaught reads that stop the verb: people access in `prepare qa` (`qa.py:488`) and the label events read in `ready-check` (`readycheck.py:227`).
- `status` writes read failures into its report and exits 0 (`closeout.py:378-401`, `iterplan.py:2548`).
- `pull` exits 1 with the code (`iterplan.py:685-694`). `live` does too, since it runs `snapshot.pull` (`live.py:238`, `iterplan.py:1750-1756`).
- `apply` journals the spill `failed` inside a row and exits 3 outside a row (`apply.py:395-402`, `apply.py:1079`, `apply.py:998`).
- `apply` skips a failing read while it settles interrupted actions (`apply.py:662-663`).

**`E-ITER-RULING-INVALID`**
- The code is fixed and the exit is 2 by default. A missing approver quote exits 4 for both the approver-only and the approver-or-cited kinds (`rulings.py:53-58`, `rulings.py:253-259`).

**`E-ITER-SNAPSHOT-COUNT`**
- Second live count and board total after one re-pull: `snapshot.py:230-256`.
- No snapshot: `_no_snapshot`, used only by `carryover`, `ongoing`, `prepare` and `live` (`iterplan.py:717`, `iterplan.py:748`, `iterplan.py:928`, `iterplan.py:1732`).
- `carryover` finds the board read incomplete (`iterplan.py:718-727`).
- `ongoing` row count differs from open in-scope issues (`iterplan.py:758-768`).
- All exit 1.

**`E-ITER-OVERWRITE-REFUSED`**
- A stub a worker started, without `--rebuild`: `state.py:650-659`.
- A changed or new file outside the stubs at `end_check`: `workers.py:510-536`.
- An installed-file hash change covers `scripts`, `data`, `templates`, `agent`, `guard` and `config` (`state.py:663-678`).
- The hash check runs when a wave records its start, once per wave (`workers.py:254-263`), and the start record is dropped by `reset_wave` (`workers.py:632`).
- It also runs at `end_check` (`workers.py:497-509`).
- That stop marks the run stopped (`state.py:696-705`).
- A later verb that holds the lock gets the stored code (`state.py:192`, `state.py:716-723`).
- `worker --take-over` is refused whoever holds the lock (`iterplan.py:394-397`). `status` has no refusal.
- The amend moves the team-file hash (`intake.py:704`, `state.py:708-713`).

## Not read, not verified

- I did not open the command file, so I did not check the claim for `E-ITER-NOT-A-PERSON-SESSION` that the command file stops the session. The code side (no driver code raises it) is verified.
- I did not check that the plan-target reads list includes `access-of-each-planned-owner` (`READS` data). The reader function `_access` is verified.
- I did not read the `SKILL.md` text outside the table region, such as the statement that a test compares the two files in both directions.
- I did not read these listed files in full. I grepped the whole `scripts/` tree for the 19 codes, and none of these files raises any of them:
  - `assignment.py`, `cards.py`, `links.py`, `selection.py`, `workmap.py`, `mapcheck.py`
  - `writeplan.py`, `brief.py`, `render.py`, `themes.py`, `journal.py`, `planrecord.py`, `review.py`
  - `keys.py` and `tables.py` (read only through `grep`)
  - `cli/review/ledger.py` (no `E-ITER-` string at all)
- I did not run the code. A few edge cases in this read, such as the empty default-branch case in note 5, come from reading the code only.
