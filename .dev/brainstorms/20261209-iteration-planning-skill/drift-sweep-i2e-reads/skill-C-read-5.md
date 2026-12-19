sha256 of the file the reader was given: 37af83200a67c8246a69aea0ebfbd4a0ca041773a944ce09dbff8f8be1697c32 (SKILL.md); 863613fb1feab8ebd99d457e4e18c3fbb6a9db5f750fb1956f0b862d046f455e (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-C-read-5.md

I found no A or O disagreements. Every sentence of the region I could check against the code held, apart from the wording notes (N) below and the items listed under "not verified". All paths below are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`.

## Disagreements (A and O)

None.

## Notes (N, wording only)

1. N: "Run every step as `uv run ... <verb> --run <run dir> --session <id>`" (Rules, line 44). Two driver forms take no `--run`. A new `intake` makes the run (`scripts/iterplan.py:643`, `needs_run=False`), and `status --stop <code>` may leave `--run` out (`iterplan.py:2513-2523`). `--session` is optional (`iterplan.py:240-242`). The Inputs table already shows the `intake` form, so no condition a reader would act on changes.
2. N: "a path with a space, a quote or an equals sign is printed in double quotes" (term table). `fmt_value` (`iterplan.py:208-212`) quotes any value that is empty or holds any whitespace, `"` or `=`, not only paths. The stated cases are covered.
3. N: "a count of rows" for the `run=` value of `apply --approved`. It is `len(keep)`, the rows that ran after `without` and config-off kinds are removed (`scripts/lib/apply.py:1096-1098`, `iterplan.py:2394-2399`). `rows=` is the total and `not_run=` the dropped ones. The sentence's point (a count, not the run name) is right.
4. N: "Run ... a pull request command" (Will Not Do). The driver never runs `gh pr ...`. `Gh.validate` would allow `gh pr list` and `gh pr view` as reads (`scripts/lib/gh.py:137-144`), but no code path uses them. It does read pull request data through `gh api repos/.../pulls/N` (`scripts/lib/qa.py:516`). Read as "create or merge", the sentence is true.

## What held

**Opening paragraph, description and the Return contract section**
- The five actors and what workers fill: prompt kinds in `data/vocabulary.json` (`worker_prompt_kinds`); one stub per worker in practice.
- "Never writes to GitHub outside wave 11": reads go through `Gh.read`, which refuses writes (`gh.py:105-164`). The only writes are the closed set via `Gh.write` (`gh.py:542`), called from the apply code in `apply.py`.
- Never overwriting a set value, with the stated exceptions:
  - `piece()` writes only over `""`, with `Backlog` also allowed for Status only (`writeplan.py:200-217`, `409`).
  - A `move` ruling's own row is the one Iteration exception (`writeplan.py:249`, `483`).
  - An `assignee-remove` ruling's row is the one login exception (`writeplan.py:277-300`).
- No ClickUp write: `CLICKUP_LINE` only (`closeout.py:59`).
- The result block has nine keys in the stated order (`closeout.py:30-40`), root key `iteration_plan_return` (`templates/build/result.md:2`), and `outcome` is complete, partial or stopped (`closeout.py:41`, `260-261`).
- The no-block set is `E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION` and the exit-5 codes (`closeout.py:42`, `65-72`). The only exit-5 codes in `data/error-codes.json` are `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP`.
- `status` prints the block for `--final`, `--stop <code>` and a plain `--run` (`iterplan.py:2499-2548`).

**Inputs table**
- First driver calls and `intake --run ... --amend`.
- `status` result line carries `wave=` and `next=` (`iterplan.py:2538-2547`), and writes `status/<stamp>.md` (`closeout.py:450-459`).
- `worker --take-over`:
  - It moves the lock (`state.py:195-201`).
  - It restores stubs of `started` workers from the wave backup when the backup holds them (`workers.py:599-616`).
  - With no `HOME` it stops with `E-ITER-WORKER-STALLED` after the lock move, because `pointer_dir` calls `home_dir` (`workers.py:51-57`, `60`, `604`).
- `--refresh` is not built (`iterplan.py:672-676`).
- `--config` refused with `--resume`: this is stated in the command file (`iteration-plan.md:34`, `92`).

**Term table**
- Default run root `~/.local/state/superclaude/iteration-plan/runs` is `DEFAULT_RUN_ROOT` (`config.py:21`). It is used when the team file names none (`config.py:528`, `intake.py:633`).
- `dir=` and `run=` are set for every verb with a run (`iterplan.py:411-415`).
- The five verbs with no handler are exactly `ALL_VERBS` minus the registered verbs, and they print only `message=` (`iterplan.py:320-338`).
- `pull --refresh`, `pairs --new`, and `--target handoffs` or `refresh` of `prepare qa` and `check qa` return exit 2 with a message, and the driver adds `run=` and `dir=` after it (`iterplan.py:673-676`, `1237-1244`, `1876-1879`, `2013-2016`; `qa.py:55-59`).
- The `apply --approved` line's `run=` keeps the count, and a refused call carries the run name (`iterplan.py:2394-2399`, `413`, `2109-2120`).
- `--session` falls back to `ITERPLAN_SESSION`, then the word `session` (`iterplan.py:240-242`), and names the lock holder (`state.py:179-192`).
- `<checkout>` / `--root`:
  - It defaults to `.`.
  - A project copy of the agent is used only if byte-identical to the user-level copy or the shipped copy (`workers.py:182-192`).
  - Any other project copy stops with `E-ITER-WORKER-STALLED`.
  - The guard is always the one in the user's hooks folder (`workers.py:147`).

**Rules**
- Exit codes 0 to 5 and the line format. `ruling list` prints its rows before the line (`iterplan.py:494-503`).
- Replacement and stall tests:
  - `worker --end-check` stalls on a failed stub that already has a `replaced` row (`workers.py:589-596`).
  - Starting a worker on a stub with a `replaced` row stalls (`workers.py:371-374`).
  - `check qa` stalls when two or more worker ids have held the stub, in any state (`iterplan.py:2055-2060`, `workers.py:636-642`).
  - Neither marks the run stopped; only `check_install` does (`state.py:696-705`).
- The one-line worker prompt matches the `prompts/<id>.md` naming (`iterplan.py:999-1000`).
- Stub rules: five class A templates start `Status: incomplete`; the class B build templates have no Status line. `check cards`, `check buckets`, `check links` and `check qa` flip a stub, and `status --final` flips `record.md` (`closeout.py:478-490`).
- `ruling approve`:
  - It has four required flags (`iterplan.py:2211-2230`).
  - Error codes and order match: `E-ITER-NOT-APPROVER`, relay name, `--relayed-by` on chat, `--at` via `fromisoformat` with `Z` replaced (`iterplan.py:2243-2266`), then the `E-ITER-APPROVAL-REFUSED` line checks (`brief.py:454-520`).
  - After those: `E-ITER-APPROVAL-STALE` for plan code and brief, `E-ITER-LIVE-STALE`, `E-ITER-REVIEW-CAP` via `refuse_while_blocking`, and `E-ITER-REVIEW-STALE`, including the accept-at-cap condition (`iterplan.py:2267-2319`, `review.py:399-411`).
- A naive `--at` passes the approval check, then `apply.py:74-79` compares an aware datetime with a naive one. `TypeError` is not in `KNOWN_ERRORS` (`iterplan.py:61-71`), so it ends uncaught with no `ITERPLAN` line.
- Pointer files go under `~/.local/state/superclaude/iteration-plan/pointers` (`workers.py:60-68`). The run root folder is created when missing (`state.py:119-124`).
- `Approved` is written only by `set_approved`. `Gh.write` checks the calling frame (`gh.py:556-564`), and the guard checks login, then the writer's role, then the approval (`gh.py:661-682`).
- `publish_skill` and `clickup_skill` have loader defaults (`config.py:23-24`, `536-537`).
- Resume:
  - Wave-tagged receipts exist for waves 0 to 7, 10 and 11, and waves 8 and 12 end by their record line (`state.py:766-856`, `842-843`, `916-917`).
  - Wave 9 ends by the ledger gate and wave 13 by `record.md` and `result.md` (`state.py:846-847`, `920-924`).
  - `status --final` releases the lock (`closeout.py:490`).
  - Plan verbs need the lock and `status` does not (`state.py:179-192`).

**Files table**
- A listing comparison in both directions: 16 refs, 29 `scripts/lib` modules including `__init__`, 6 data files, 18 template files, plus `SKILL.md` and `iterplan.py`. Nothing unnamed on disk and nothing named but missing (ignoring `__pycache__`).
- 38 error codes in `data/error-codes.json`, matching "the 38 error codes".
- `journal.py` says it is the only writer of `apply-journal.tsv`, and no other module writes it.
- `ready-check` goes through a `ReadOnly` wrapper (`readycheck.py:93-99`).
- `@@NAME@@` markers (`cards.py:149-152`), `ready-check.md` (`readycheck.py:29`), and the qa-checks `<target>.txt` files (`qa.py:231-242`).
- Writer verbs of the wave 11 files (`iterplan.py:2450-2461`, `apply.py:36-37`, `915`).
- `templates/team.example.json` contains placeholders that `config.validate` refuses (`config.py:47-49`, `227-229`).

**Waves table**
- `ends_0` to `ends_13` (`state.py:775-924`) equal the Ends when cells for waves 0 to 8, 10, 12 and 13.
- Wave 3 rule list:
  - `check_text` covers each stated rule (`themes.py:205-305`).
  - The theme limit is `link_slice_size` (`themes.py:26`) and equals 24 in `data/thresholds.json`.
  - The cycle check is separate (`themes.py:300-304`).
- Wave 4: the no-pairs line with no `slices.tsv`, or `check links` plus `apply links` ok, the repeat-safe dry run, and the ledger gate (`state.py:809-827`).
- Wave 9: the ledger is named by a hash of the config slice, `live/plan-facts.tsv` and `keys.tsv` (`qa.py:89-99`).
  - `loop_state` gives `none` for a missing ledger.
  - `blocking` counts strict rows not `resolved`, deferred ones included.
  - `accepted-at-cap` is a pass with deferred rows.
  - `subject_current` checks the candidate hash and plan hash (`review.py:276-326`).
- Wave 11: the newest `apply` receipt with `extra.approval` must be ok, so a refused attempt does not count. Also required: the approval's plan hash current, a journal state for every kept row, none in `intent`, `failed` or `drift`, and `ready-check` ok. Its file must be strictly newer than the journal when one exists, and the write plan not stale (`state.py:858-913`).
- The Gate note: `G4` appears nowhere in the scripts; `G8`, `G12` and `G5 and G10` appear only in docstrings (`iterplan.py:1656`, `brief.py:207`, `review.py:324`).
- The `live` / `plan-writes` before wave 9 ordering matches `qa.candidate_parts` and `plan_stale` (`qa.py:62-81`, `146-155`).
- The unbuilt line `wave {n} not built in this version` for waves 8 and 12 (`vocabulary.json`: `unbuilt_waves`, `unbuilt_wave_line`). Wave 13 reports `partial` through the unbuilt escalations (`closeout.py:250-256`, `260-261`).

**The four waits and Will Do / Will Not Do**
- The branch role wait prints one line per role, then one `DECISION NEEDED:` line naming `repo:role` (`intake.py:586-592`).
- The review cap wait: `check_cap` uses `cap_reviews` (default 3) or last decision `ESCALATE`, and names open blocking rows or "nothing blocking open" (`qa.py:120-140`). `brief`, `ruling approve` and `apply --approved` raise it through `refuse_while_blocking`.
- The approval wait line gives the exact line (`iterplan.py:2203`).
- Will Do's `apply --approved` refusals: no approval row (`apply.py:45-57`), stale plan hash, live read newer than approval (`apply.py:60-84`), blocking rows, writer account (`intake.py:62-77`), blocked-by kinds (`apply.py:88-94`), and the Project must match intake's record (`apply.py:948-959`).

## Not verified

- "The worker guard refuses any path that starts with `~`": the guard script and agent file are not in the file list. Only the driver comment at `state.py:80` says so.
- "no `model` parameter" and the `Task`-only agent rule: these are session instructions, not driver code. `GUARD_KEYS` allows a `model` key (`workers.py:28`) but the agent file was not read.
- "A test compares this table with the folder" and "a test compares the two" (`data/error-codes.json`): tests were out of bounds.
- "`refs/cards.md` lists every cause of that stop" and every `refs/*` pointer: ref files were not read.
- The "Gate" labels as "the design's labels": the design was out of bounds; only the code side (no code reads a label) was checked.
- The `superclaude review` ledger internals (`cap_reviews`, round `decision`): read only as consumed in `qa.py` and `review.py`; the engine in `cli/review/ledger.py` was not opened.
- The `vocabulary.json` list `ruling_kinds_by_wave` and `config_first_wave`: nothing in the region cites them, so I did not compare them.
