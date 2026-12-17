sha256 of the file the reader was given: 64cb9fb82822ecb73ac462ae4aedddd997a9372aeb4fdafad61ec40c8b30d071
reader prompt: ./artifacts/reader-prompts/final-apply-read-1.md

Reader report (disagreements, notes and not-verified kept verbatim; the long "what held" lists shortened to their headings).

## Disagreements (A and O)

None found.

## Notes (N, wording only)

1. Constraints, last bullet: "each run of whitespace folded to one space". `snapshot.cell` (snapshot.py:57) also trims leading and trailing whitespace. `apply.py:_v` (line 318) calls it.
2. Constraints, repeat-run bullet: the quoted detail "an earlier run settled this row and the value has changed since" is the start of the code's detail. The code string (apply.py:447) continues "; it is not written again".
3. Constraints, approved-guard bullet: "a few short tries". The code is 6 tries of 0.5 seconds (apply.py:312-315). The count is not stated.
4. Not built: "wave 12 (publication and messages)" is a wave description. The code only ties `publish-prep` to wave 12 (`iterplan.py:112`).

## What held (shortened)

Constraints (eight kinds, refusals, no `live`, re-read before write, plan-time values, conditions for writing, repeat runs, the `approved` guard, text from GitHub); Order steps 1 to 6 (stale causes, order of refusals before the plan check, config read, missing-plan stop, check order of step 3, review refusal, Project codes, required rows, step 5 reasons, wave 11 end); Journal states (definitions, timeout list, assignee rules, four failed-before-call cases, gh wrapper refusal, after-call outcomes, resume of `intent`); Counts and exit codes (count rule, exit codes, `ready-check` exit 1, `restricted-writes.md`, the two whole-board reads); Not built (verbs, `pull --refresh`, `pairs --new`, `prepare qa` and `check qa` targets, blocked-by kinds).

## Not read or not verified

- The `when` and `effect` prose of `data/error-codes.json` entries: some lines were truncated in the reader's search output; it used the code as the authority.
- `tables.py`, `keys.py`, `rulings.py` (beyond `latest` and `read_effective`), `planrecord.py` and `config.py` (beyond `ConfigError` and `validate`'s error codes): the text names no rule that depends on them.
- `cli/review/ledger.py`: only its status set was read (`open`, `resolved_check`, `resolved`, `regressed`, `deferred`); it agrees with "not `resolved`, a `deferred` row included".
- The inputs `_plan_writes` records in its receipt: only the `plan_stale` comparison logic was verified.
- A bare `ValueError` raised inside `config.validate` would be reported as `E-ITER-RUN-NOT-FOUND`; not checked whether any such path exists.
