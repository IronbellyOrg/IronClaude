sha256 of the file the reader was given: 8fd0527ec11e54db5a6b67b1960c54c2f7d3fee7c5bfbb73f5b59fd56777bca0 (SKILL.md); 2f1630f3c1cd8e5175fcbb1402bc5b47ef118d28dd83118a9eae45a9d013068c (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-C-read-3.md

I found no A-type disagreements, two O-type omissions and four wording notes. I read the whole region of `SKILL.md` against the code. The two O items are low consequence: neither would send a reader to a wrong condition or a wrong error code.

## Disagreements (A and O)

**O1. `ruling approve` flags (low consequence)**
- Text, line 49: "Approval is `ruling approve` with the exact approval line, `--at`, `--by` and `--channel` (and `--relayed-by` for a relay)".
- Code, `scripts/iterplan.py:2211-2231`: the exact approval line is passed as `--message`, and that flag is `required=True` (line 2213).
- The sentence names every other required flag and reads as the full set of inputs, but never says the line goes in `--message`. A call built from this sentence alone fails with an argparse usage error (`E-ITER-USAGE`, exit 2).
- COMPLETE-CLAIMING: yes, it reads as the whole flag set.

**O2. `run=` on an `apply --approved` line (low consequence)**
- Text, line 37: "(the `apply --approved` line uses `run=` for a count of rows; the name is also the last part of `dir=`)".
- Code, `iterplan.py:2394-2401`: `run=` is `got["run"]`, the count of rows run, only on the path that reaches `approved_run`. This is the success path and the exit-1 failure path.
- When `check_approved` or `project_of` refuses the call, the result comes from `_refusal` (`iterplan.py:2392-2393`, `2109-2120`). It carries only `code` and `message`, and `_main` then fills `run=` with the run id via `setdefault` (`iterplan.py:413`).
- So a refused `apply --approved` line has `run=<run id>`. The text gives only the row-count meaning, so a reader taking `run=` as a count on a refused line would be wrong.
- COMPLETE-CLAIMING: partly. It reads as the rule for the `apply --approved` line without saying which path it holds on.

## Notes (N)

- **N1.** Line 36 says a path with "a space, a quote or an equals sign" is printed in double quotes. `fmt_value` (`iterplan.py:208-212`) also quotes an empty value, and `json.dumps` escapes non-ASCII and backslashes inside the quotes. This changes nothing a reader would act on.
- **N2.** Line 15 lists the workers as filling "a review report" and also lists "one fresh reviewer on the shared review engine" as a separate fifth actor. In the code the per-round reviewer is itself an `iterplan-worker`, registered by `_qa_round` (`iterplan.py:1966-1975`). The engine ledger is run by the session. This is a counting and wording issue only.
- **N3.** Line 44 says to run every step with `--run <run dir>`. `intake` takes no `--run` for a new run (`needs_run=False`, `iterplan.py:643`), and `status --stop` may omit it. The Inputs table already states the intake form, so nothing changes for a reader.
- **N4.** The folder holds `scripts/__pycache__/*.pyc` and `scripts/lib/__pycache__/*.pyc` files that the file table does not name. `state.tree_hash` ignores them (`state.py:233`). Whether the table-vs-folder test counts them is not verified, because tests were out of scope.

## What held (compared and equal)

**Header, intro and Inputs**
- Frontmatter and description: waves 0 to 7, the review, live check, brief, board write (`apply --approved` then `ready-check`) and close.
- Line 15: five actors, and the run folder contents. The write limits hold:
  - Writes go only through `Gh.write`, called only from `apply.py`.
  - No set value is overwritten except a `move` Iteration and an `assignee-remove` login.
  - Status `Backlog` counts as not set. Pipeline and Iteration are not written over, and `Approved` is written only when empty (`writeplan.py:200-217`, `apply.py:489-499`).
  - There is no ClickUp call.
- Inputs table, every row:
  - Flags and verbs exist: `intake --run --amend`, `worker --take-over`, `status --run`.
  - `worker --take-over` moves the lock first, then `abandon_started` stops on no `HOME` (`iterplan.py:837-847`, `workers.py:599-616`, `state.py:195-201`).
  - `--refresh` is not built.
  - The `status` line carries `wave=`, `next=` and `report=`.

**Terms**
- `<run dir>`: `DEFAULT_RUN_ROOT` is `~/.local/state/superclaude/iteration-plan/runs` (`config.py:21`).
- `dir=` is printed for every verb that has a run (`iterplan.py:411-415`).
- The five handler-less verbs print only `message=` (`iterplan.py:74-117`, `320-338`).
- The not-built forms of `pull --refresh`, `pairs --new` and `--target handoffs` or `--target refresh` of `prepare qa` and `check qa` also print `run=` and `dir=` (`qa.py:55-59`).
- `--session` falls back to `ITERPLAN_SESSION`, then `session` (`iterplan.py:240-242`).
- `<checkout>`:
  - The project copy is used only if byte-identical to the user or shipped copy; any other stops the wave with `E-ITER-WORKER-STALLED` (`workers.py:182-192`).
  - The guard is the user-level one.
  - `--root` defaults to `.`.

**Rules**
- `E-ITER-NOT-A-PERSON-SESSION` appears only in the command file (`iteration-plan.md:91`) and as a name in `closeout.py`. No driver code raises it, and there is no `--unattended` mode.
- Exit codes 0 to 5 and the `ITERPLAN` line shape. `ruling list` prints its rows before the line and `status` adds the block after it.
- The two stalled tests (`workers.py:589-596`, `iterplan.py:2052-2060`, `workers.py:371-374`):
  - The `replaced` row test, in `worker --end-check` and when starting a worker on that stub.
  - The two-worker-ids test in `check qa`.
  - Neither marks the run stopped, and both exit 4.
  - The worker waves are 2, 3, 4 and 9.
- Stub rule: the class A templates start with `Status: incomplete`; no class B template has a Status line. `status --final` flips `record.md` (`closeout.py:478-490`).
- `ruling approve` refusals and their codes (`iterplan.py:2242-2338`, `brief.py:454-520`):
  - not the approver, `E-ITER-NOT-APPROVER`
  - relay without a name, `--relayed-by` on chat, a non-ISO `--at`, a line that is not the exact line, another run, a bad `accept-findings` token, all `E-ITER-APPROVAL-REFUSED`
  - old plan code or old brief, `E-ITER-APPROVAL-STALE`
  - later live read or ruling, `E-ITER-LIVE-STALE`
  - an unresolved strict row, `E-ITER-REVIEW-CAP`
  - review not passed, `E-ITER-REVIEW-STALE`, with the cap-acceptance condition `open_decisions <= named`
- The naive-time claim holds:
  - The `--at` check uses `fromisoformat` after replacing `Z`, so an offset-less time passes (`iterplan.py:2262`).
  - `apply.check_approved` compares an aware `read_at` with the naive approval time (`apply.py:74-79`).
  - A `TypeError` is not in `KNOWN_ERRORS`, so no `ITERPLAN` line is printed.
- Line 50: pointer folder (`workers.py:60-68`), run root created when missing (`state.py:124`), and the `Approved` guard (`gh.py:556-564`, `661-767`; writer must be the approver, `config.py:371-372`).
- Line 51: publish and ClickUp skill defaults are in the config loader (`config.py:23-24`, `534-547`). `gh.validate` refuses any argument containing `orca`.
- Line 52: receipts for waves 0 to 7, 10 and 11, with wave 9 by ledger, waves 8 and 12 by record line and wave 13 by `record.md` plus `result.md` (`state.py:775-924`). `hold` needs the lock; `status` takes none.

**Files table and wave 11 run files**
- The table matches the folder in both directions, apart from N4:
  - 16 refs
  - 29 `scripts/lib` entries including `__init__.py`
  - 6 data files
  - 5 class A templates, 4 prompts, 2 check lists, 6 class B templates and `team.example.json`
- `data/error-codes.json` holds 38 codes.
- The class A wave labels "(wave 0, 2, 3, 4, 4 and 9)" match their uses.
- `team.example.json` is refused as it stands, because of its placeholder strings (`config.py:47-49`, `227-229`).
- Wave 11 run files and their single writers (`apply.py:36-37`, `915`, `iterplan.py:2448-2461`, `journal.py`, `readycheck.py:29`).

**Waves table**
- `ends_0` to `ends_13` match the Ends when cells (`state.py:775-924`).
- Wave 0: auth, writer, repositories with owner, name and fork-parent checks, Project, Iteration, engine, roles (`intake.py:454-583`).
- Wave 1: `count_agrees` and the board total (`snapshot.py:222-252`).
- Wave 3: the listed `check buckets` rules, `link_slice_size` of 24, and the cycle, size, evidence, scope and condition rules (`themes.py:205-305`).
- Wave 4: `no-pairs`, `check links`, `apply links` and `links.repeat_safe` plus the ledger.
- Wave 9: last verdict PASS, strict rows unresolved, plan unchanged, deferred rows accepted at the cap, and the loop hash is the config slice plus `live/plan-facts.tsv` plus `keys.tsv` (`review.py:294-326`, `qa.py:89-99`).
- Wave 10: an approval row with the current plan hash.
- Wave 11: the apply receipt with an approval id, journal states, `without` and config-off rows, `ready-check` strictly newer than the journal, and `plan_stale` (`state.py:858-913`).
- Wave 13: `record.md` and `result.md`.
- The gate-label note holds: the code mentions only G5, G8, G10 and G12 in docstrings, and defines no G4.
- Wave 10 `live` and `plan-writes` run before the wave 9 review (`qa.py:62-81`, `144-155`).
- Unbuilt waves 8 and 12 come from `vocabulary.json` `unbuilt_waves`, and outcome is partial (`closeout.py:250-255`, `260-261`).

**Waits, return contract and bullets**
- Four waits:
  - The branch-role wait prints one explanation line per role, then one `DECISION NEEDED:` line naming the repository and role (`intake.py:586-592`, `branches.py:45-54`).
  - `check_cap` fires at the cap or on ESCALATE and names open blocking rows or "nothing blocking open" (`qa.py:120-140`).
  - `refuse_while_blocking` is called by `brief`, `ruling approve` and `apply --approved`.
  - The approval wait gives the exact line (`iterplan.py:2203`).
  - Every `DECISION NEEDED` site is in the grep.
- Return contract: nine keys in order under `iteration_plan_return` (`closeout.py:30-40`, `result.md`). The outcomes are complete, partial and stopped. `prints_block` excludes `E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION` and the exit-5 codes `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP` (`closeout.py:42-72`).
- Will Do and Will Not Do:
  - The `apply --approved` refusal list matches `check_approved` and `project_of`.
  - No Orca, git or PR commands exist in the scripts.
  - Guard order is account, role, approval (`gh.py:667-682`).
  - Lock sharing by session id holds.

## Not verified (not read, or not decidable from code)

- Line 36: "the worker guard refuses any path that starts with `~`". Only the code comment at `state.py:80` supports it; the guard hook script was not in scope.
- Lines 56 and 125: the claims that tests compare the table and `error-codes.json` both ways. No tests were read.
- `refs/*.md` claims such as "`refs/cards.md` lists every cause of that stop". Refs are documents, not code.
- Line 3's `allowed-tools: Read, Write, Edit, Bash, Task, Skill` against "Will Not: Edit a worker's stub, a script, a hook or the team file". Tool permissions are not code-checkable here.
- Modules only skimmed or grepped: `cards.py`, `links.py` (only `repeat_safe` and `apply_links` signature), `selection.py`, `assignment.py`, `workmap.py`, `mapcheck.py`, `planrecord.py`, `render.py`, `tables.py`, `keys.py` and `cli/review/ledger.py`. Also only partially read: `snapshot.py` (the `pull` count lines), `themes.py` (check functions), `live.py` (`stale_reason`), `rulings.py` (header) and `config.py` (lines 1 to 300). No sentence in the region depended on the unread parts beyond what is listed above as held. The raise-site grep for each error code was not run, because the error table rows were outside the region.

Files (absolute, under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/`):
- `skills/sc-iteration-plan-protocol/SKILL.md`
- `skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/{state,workers,qa,review,apply,gh,closeout,brief,intake,branches,config,themes,writeplan,journal,readycheck}.py`
- `commands/iteration-plan.md`
