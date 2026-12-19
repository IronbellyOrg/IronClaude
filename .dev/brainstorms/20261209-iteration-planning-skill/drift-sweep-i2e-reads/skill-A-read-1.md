sha256 of the file the reader was given: 0d9064ce97763467c9f12f2664fa8ba5f7d302ec72dc444a7394473714f43e57 (SKILL.md); c323d7d7968c709c96b1fee84ae92bc4babfa69e9af3f3d9e69d0bb117a13e28 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-A-read-1.md

I found 4 disagreements. One is a text statement that is wrong (A), one is an omission that reads as the whole rule (O), and two are smaller omissions. All 19 rows are word-for-word the same as the matching 19 entries in `error-codes.json`.

## Disagreements (A and O)

**1. O, COMPLETE-CLAIMING. `E-ITER-REPO-RENAMED`**
- Text: "a repository's live full name differs from the configured one (compared without regard to letter case), or its node id differs".
- Code: `lib/intake.py:95-101` checks the owner first. If the live owner differs from the configured organization, it raises `E-ITER-REPO-REFUSED`, not `E-ITER-REPO-RENAMED`. The full-name check at `intake.py:102-108` is only reached when the owner already matches, so it catches renames inside the organization only.
- The `REPO-REFUSED` row does list "not owned by the configured organization". But the `REPO-RENAMED` row as written promises this code for any full-name difference, and a transfer to another owner gets the other code.

**2. A. `E-ITER-RUN-NOT-FOUND`, worker-start list**
- Text: "a reused prompt file name".
- Code: `lib/workers.py:375-381` refuses only when the prompt file was already used for one of the same stubs in the same wave. `used` is a per-stub, per-wave map (`snap["prompts"]`). A prompt name reused for a different stub, or in another wave, is accepted.

**3. O. `E-ITER-OVERWRITE-REFUSED`**
- Text: "a later verb that holds the lock of a stopped run gets this code too; `status` does not".
- Code: `worker --take-over` skips the lock. `iterplan.py:394-396` calls `state.refuse_if_stopped` instead (`state.py:716-723`). So a session that does not hold the lock also gets `E-ITER-OVERWRITE-REFUSED` on a stopped run. The text limits it to verbs that hold the lock.
- Every other lock-holding verb goes through `state.hold` (`state.py:179-192`). It checks the lock first, so a stopped run held by another session gives `E-ITER-RUN-LOCKED`, not this code. That part of the text holds.

**4. O. `E-ITER-GH-READ`, board spill**
- Text: "the field values of a board item spill onto a second page".
- Code: `lib/snapshot.py:170-192` skips any item that is not an Issue, or whose repository is not configured, before the second-page check at `snapshot.py:185-192`. Only items for Issues in configured repositories can raise it.

## Notes (N)

- **`E-ITER-RUN-NOT-FOUND`, "a run id".** The code accepts only a `--run` folder path (`state.py:109-112`, `Run.id` is the folder name). No lookup by run id exists, so "a run id ... names no run" is only true in the trivial sense.
- **`E-ITER-CONFIG-INVALID`, "a `branches` map sits beside an identity file".** The code refuses only a non-empty map (`branches.py:87`, `identity is not None and config_branches`). An empty `branches: {}` is not refused.
- **`E-ITER-GH-AUTH`, code message.** The code's own message at `intake.py:57` says "or lacks a scope this skill needs". The text says no scope is checked. The text is right: `Gh.auth_status` (`gh.py:353-358`) checks only that the call succeeds. The mismatch is in the code's message, not in the text.

## What held (compared and equal)

- **`E-ITER-NOT-A-PERSON-SESSION`:** no driver code raises it. It appears only in `closeout.py:42` (`NO_BLOCK`) and a docstring. No exit code and no result block.
- **`E-ITER-RUN-NOT-FOUND`:**
  - Raise sites: `state.py:61`, `66`, `112`; `iterplan.py:195`, `203`, `519`, `651`; `workers.py:246`, `293`, `319`, `325`, `337`, `343`, `350`, `367`, `378`. All exit 2.
  - Worker-start checks match the code: not a worker wave (`WORKER_WAVES = 2, 3, 4, 9`), a bad id, a reused id, no `--stub`, a missing stub, a stub written after the wave started, a first line other than `Status: incomplete`, and a path outside the run folder.
  - `quiet` refuses a path that is not an existing file.
  - `worker --end-check` does none of the argument checks and does not check the wave number. A wave with no start record gives `E-ITER-WORKER-STALLED` (`workers.py:478-481`).
  - `status` swallows a missing `facts.json` and an unreadable `config.lock.json` (`iterplan.py:2478-2484`).
  - `status --stop` without `--run`, or with an existing run, prints the block (`iterplan.py:2513-2524`, `2533-2548`).
  - `Ctx.config` raises this code for a missing file or invalid JSON. A file that parses but breaks a rule raises `ConfigError` (not a `ValueError`) and so becomes `E-ITER-CONFIG-INVALID`.
- **`E-ITER-USAGE`:** an empty argument list or a first word starting with a dash gives exit 2 (`iterplan.py:366-374`). An unknown verb gives exit 2 (`iterplan.py:375-381`). Argparse errors become `UsageError` (`iterplan.py:176-180`, `404-405`). `KeysError` and `TablesError` have no `code` and exit 1, so `_error_result` prints `E-ITER-USAGE` with exit 1 (`iterplan.py:309-317`). Closeout `NO_BLOCK` covers "no result block".
- **`E-ITER-CONFIG-MISSING`:** raised for a missing file or pointer target, wave 0, exit 2 (`config.py:106-109`; `config.load` is called only by `intake`, `iterplan.py:575`).
- **`E-ITER-CONFIG-INVALID`:**
  - Team-file rule breaks: `config.py:101-102`.
  - The changed-file check without `--amend`: `iterplan.py:576-585`.
  - The amend refusals: `intake.py:654-678`, using `config_amend_refused` and the `watched`-only repository rule.
  - Identity file beside `branches`, and a malformed identity file: `branches.py:57-91`. These are in scope only, because `needed_roles` returns nothing and `read_identity` is skipped for repositories not in scope.
  - The empty or non-text `gh` call guard: `gh.py:107-108`. The bad-role guard: `branches.py:85-86`.
  - A saved `config.lock.json` that no longer passes: `Ctx.config`, `iterplan.py:190-204`.
- **`E-ITER-GH-AUTH`:** `Gh.auth_status` is true only when the `gh auth status` read returns 0. A missing gh (127), a timeout (124) and a failed read all give false. Wave 0, exit 4 (`intake.py:53-59`).
- **`E-ITER-WRITER`:**
  - Login compared case-insensitively at wave 0 and at wave 11 (`intake.py:62-77`, `apply.py:86`), exit 4 as a verb stop.
  - The "writer's person is not the approver" case exists only in `approved_refusals` (`gh.py:671-672`). Rows journal `failed` and `E-ITER-WRITE-FAILED` ends the verb with exit 1 (`apply.py:510-513`, `1037-1049`).
- **`E-ITER-REPO-REFUSED`:**
  - Every listed refusal is in the code: method or `--input` (`gh.py:241-247`), field flags off GraphQL (`263-268`), a GraphQL mutation (`254-262`), an item edit for another Project (`471-472`), label and `Approved` body checks (`556-605`), an unconfigured repository (`191-194`, `271-278`, `430-431`), a missing or doubled `--repo` (`185-190`), a Project call without the organization and number (`196-214`), the `{owner}/{repo}` placeholder (`110-115`), a host (`116-121`), "orca" (`122-127`), the write input file rule (`432-437`), and the `Approved` write not made by `set_approved()` (`556-564`).
  - The organization-owner and fork-parent refusals are at `intake.py:95-101` and `131-138`. The wave 11 Project-id check is at `apply.py:948-958`.
  - Inside an apply row, `GhError` is journaled `failed` (`apply.py:395-402`, `519-524`).
- **`E-ITER-REPO-UNREADABLE`:** wave 0, exit 3, from a `GhError` on the repository read (`intake.py:88-94`).
- **`E-ITER-REPO-RENAMED`:** the case-insensitive full-name check and the node-id check against the recorded one, exit 4 (`intake.py:102-115`), apart from the owner gap in finding 1.
- **`E-ITER-PROJECT-FIELD`:**
  - Project not resolving, and the Iteration field missing or not `ProjectV2IterationField`: `intake.py:151-193`, exit 2.
  - A missing Status, Pipeline or Approved name only adds to the not-watcher-ready reasons (`intake.py:239-283`, `498-521`).
  - Wave 11 comes from `apply.py:950`.
- **`E-ITER-NO-ITERATION`:** a title not on the board, or none starting after today (`intake.py:204-224`), exit 2.
- **`E-ITER-ROLE-UNRESOLVED`:**
  - The needed roles are `daily` for each in-scope repository plus the handoff `pr_role` and `read_role` for the handoff-home repository (`intake.py:355-363`, `vocabulary.json` `roles_needed_in_scope`).
  - Resolution order is identity file, then the config `branches` entry (only with no identity file), then the ruling (`branches.py:92-112`). Exit 5 as a wait (`iterplan.py:631-639`).
- **`E-ITER-NO-REVIEW-ENGINE`:** the command is missing, `--version` fails, or the `review --help` output lacks `merge`, `ledger` or `fixcheck`; exit 2 (`intake.py:287-325`, `vocabulary.json`).
- **`E-ITER-RUN-LOCKED`:** no lock, another session's lock (`state.py:179-192`), an existing new run folder name (`127-132`), and a `take-over` with no lock (`195-198`). `status` takes no lock (`iterplan.py:2551`, `needs_run=False`). `status --final` is refused only when another session holds the lock and the run is not stopped (`closeout.py:463-475`).
- **`E-ITER-GH-READ`:**
  - Three tries (`gh.py:24`, `288-315`). The "Date header" case is raised only from `read_with_date`, whose only callers are in `apply.py:572` and `580`, inside rows.
  - Reads caught as unknown: people access (`intake.py:437`), approver list files (`395`), the blocked-by list (`snapshot.py:132`), the trigger label time (`live.py:197`). The folder listing at `intake.py:374` is not caught.
  - Wave 0 repository reads become `E-ITER-REPO-UNREADABLE`.
  - The spill case exits 1 for `pull` (`iterplan.py:685-694`) and for `live` (`1750-1756`), and the report-write path catches it for `status` (`closeout.py:392-401`). In `apply` it is journaled `failed` inside a row and exits 3 outside a row (`apply.py:1079`, `998`, `iterplan.py:2380-2393`).
- **`E-ITER-RULING-INVALID`:** exit 2, and exit 4 when the approver's quote is missing (`rulings.py:250-259`).
- **`E-ITER-SNAPSHOT-COUNT`:**
  - The second count and the board total are checked after one re-pull, exit 1 (`snapshot.py:229-256`).
  - `status` writes a failed live read into its report (`closeout.py:378-401`).
  - The four verbs that need a snapshot are the only ones that call `_no_snapshot`: `carryover`, `ongoing`, `prepare`, `live` (`iterplan.py:717`, `748`, `928`, `1732`). `carryover` also checks the board read is complete (`718-727`), and `ongoing` compares its row count (`758-768`).
  - Waves: `pull`, `carryover` and `ongoing` are wave 1, `prepare` is wave 2, `live` is wave 10.
- **`E-ITER-OVERWRITE-REFUSED`, remaining conditions:**
  - A stub a worker started, without `--rebuild`, is refused (`state.py:650-659`).
  - A run file changed, or a new file appeared, during a worker wave is refused (`workers.py:510-536`).
  - An installed-file hash change covers `scripts/`, `data/`, `templates/`, the agent copy, the guard and the team file (`state.py:663-705`). This one marks the run stopped, which the file-change stop does not.
  - `status` does not call `hold`.

## Not verified

- "The command file stops the session, not the driver" (the `E-ITER-NOT-A-PERSON-SESSION` row). That is in a command file, outside the code I was told to read against.
- "No verb reaches either with user input" for the two internal-argument guards. I saw that the branch role comes from validated vocabulary and config values, but I did not trace every `Gh` call site.
- The claim that a test compares the SKILL table and the JSON in both directions. That sentence is outside the region I was asked to read, and I did not open `tests/`.
- Row 17, `E-ITER-RULING-INVALID`: I did not trace every caller of `rulings.add` (for example the `ruling approve` path in `brief.py`) for exit codes other than 2 and 4.

I read no `.dev/` or design files. Relevant paths are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`: `SKILL.md`, `data/error-codes.json`, `scripts/iterplan.py` and `scripts/lib/{state,workers,intake,config,branches,gh,snapshot,rulings,closeout,apply,live}.py`.
