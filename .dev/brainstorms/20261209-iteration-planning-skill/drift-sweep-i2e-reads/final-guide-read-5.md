sha256 of the file the reader was given: dabcf08e07793bf32a11053db388cd6b35fed244b6ad5d505c1877c48939c225
reader prompt: ./artifacts/reader-prompts/final-guide-read-5.md

**Read of `/sc:iteration-plan` in `docs/user-guide/commands.md` (lines 463-509) against the code: no A or O disagreements found.**

I read every sentence against the code it names, whole functions and not only the cited lines. Only the N items below are not exact.

## Disagreements (A and O)

None.

## Notes (N, wording only)

1. **`--status` row: "takes the group and other permission bits off the folder".**
   - `state.tighten` (`state.py:91-106`) takes those bits off every folder and file under the run folder, not only the folder.
   - It runs from `state.open_run` (`state.py:109-116`), so every verb that opens a run does it, not just `status`.
   - No condition a reader would act on changes.

2. **"with none open, `brief` and `ruling approve` stop with `E-ITER-REVIEW-STALE`".**
   - `ruling approve` checks `accept-findings` tokens first (`iterplan.py:2287-2293`, `review.py:365-386`).
   - A line that names a token anyway gets `E-ITER-APPROVAL-REFUSED`, not `E-ITER-REVIEW-STALE`.
   - A line with no token does get `E-ITER-REVIEW-STALE` (`iterplan.py:2300-2308`).
   - The text reads as the plain no-token case, so this is edge wording.

3. **The "rows that end without a write" list.**
   - The text says outright that it is "not the full list".
   - A direct write failure (journal state `failed`, for example `apply.py:881-885`, `apply.py:763`) is not named.
   - Only the dependent case ("a row it needs did not end well") is named. Not complete-claiming, so wording only.

4. **`--status` and `--final`.**
   - On a run whose `config.lock.json` fails validation, `status --final` has already closed the run before the error. The lock is released, `result.md` and the record's first line are written (`iterplan.py:2527-2537`, then `_write_status` at 2537).
   - The text on `E-ITER-CONFIG-INVALID` says "stops the call", which is true. It never mentions `--final` as a flag.

## What held (compared and equal)

- **Default team file and example:** the default path is `~/.config/superclaude/iteration-plan.json` (`config.py:20`). `templates/team.example.json` holds placeholders, which `config.validate` refuses (`config.py:47-49`, `227-229`).
- **Cards:** one per open issue of an in-scope repository (`iterplan.py:929-935`).
- **No pairs:** `no-pairs` is written to the record, no link workers start (`iterplan.py:1265-1274`), and `qa.candidate_parts` refuses a links review ("a run with no pairs has no review").
- **Review rounds:** three by default (`qa.CAP`, `qa.check_cap`; the ledger engine's `cap_reviews`).
- **Reads of the links review:** `data/qa-reads.json` shows it reads live GitHub.
- **Order of the plan steps:** `live`, `plan-writes`, plan review, `brief`.
- **Task merge:** one task per (person, feature) that holds a story (`workmap.py:301-324`). Proposals need `tasks.min_stories` above 0, and a task is proposed only if it holds fewer stories than that. The host is the person's task with the most stories, a tie goes to the earlier feature in the `features` list, and `other` is last (`workmap.py:325-336`, `278-279`).
- **Approval line** (`brief.py:448-520`):
  - The form is `approved ap-<run>-plan-<12 hex>`.
  - The optional parts are `without <kinds>`, `no-publish` and `accept-findings`, in that order.
  - Anything else is refused.
  - A relay needs a name, and `--relayed-by` on chat is refused.
  - Tokens must look like `links:L<n>` or `plan:L<n>`.
- **Accepting findings:**
  - A token is accepted only for an open, blocking row that counts as `other`, in a loop whose state is `escalate` (`review.py:365-386`).
  - `escalate` means a non-PASS verdict at the cap (`ledger.py:119-122`).
  - A plan at its cap needs every open Decision row named (`iterplan.py:2296-2308`).
  - For links, only the named rows are checked.
- **Waits first:** `refuse_while_blocking` runs before the `E-ITER-REVIEW-STALE` check in both `brief` (`iterplan.py:2144`) and `ruling approve` (`iterplan.py:2294`). Missing, Safety, Data-loss and unreadable rows count as blocking (`review.py:19-30`, `390-411`).
- **`apply --approved` refusals** (`apply.py:60-95`, `iterplan.py:2390-2391`, `apply.py:948-959`):
  - An approval id with no row gives `E-ITER-NOT-APPROVED`.
  - A changed plan gives `E-ITER-APPROVAL-STALE`.
  - A missing live read or write plan, or a live read not later than the approval, gives `E-ITER-LIVE-STALE`.
  - Blocking rows make it wait.
  - A gh account that is not the configured writer is refused.
  - A blocked-by kind gives `E-ITER-KIND-NOT-APPROVED`.
  - A Project other than the one intake recorded gives `E-ITER-REPO-REFUSED`.
- **Rows not run:** rows of a kind dropped by `without`, or switched off in `writes`, are not run (`apply.py:103-114`).
- **Row end states:** `skipped-closed`, `drift`, `left-alone`, `already-correct`, `restricted`, and inheritance from a required row (`apply.py:384-393`, `404-467`).
- **Approved row on repeat:** a first repeat gives `already-correct`, and a later repeat on a still-approved issue gives `drift` (`apply.py:473-498`).
- **`ready-check`:** judges only `verified` approved rows, and leaves every other state to a person (`readycheck.py:342-365`). It covers the open-blocker or unreadable-blocker check (`judge`, step 9), and its docstring says the watcher's own settings on each owner's machine are not read.
- **Unbuilt waves:** 8 and 12 are unbuilt (`vocabulary.json`). The record line is `wave {n} not built in this version`. Escalations give `partial` (`closeout.py:222-261`). The ClickUp line is exactly `ClickUp: not called (not built in this version)` (`closeout.py:59`, `478-490`). `pull --refresh` and `prepare qa` with a refresh target are not built (`iterplan.py:672-676`, `qa.py:55-59`).
- **Iteration choice:**
  - The default is the earliest iteration that starts strictly after today, with today taken in the team file's `time_zone` (`intake.py:204-224`, `469`).
  - `--iteration` is an exact, case-sensitive title match among active and completed iterations (`intake.py:168-185`, `213`).
  - Both failures give `E-ITER-NO-ITERATION`.
- **`--take-over`:**
  - It moves the lock first (`iterplan.py:837-848`).
  - Without `HOME`, `pointer_dir` raises `E-ITER-WORKER-STALLED` before any stub is restored (`workers.py:51-57`, `599-616`).
  - It abandons started jobs and removes their pointers.
  - A stopped run is refused (`state.refuse_if_stopped`).
  - A closed run has no lock, so it is refused.
  - The session id order is `--session`, then `ITERPLAN_SESSION`, then `session` (`iterplan.py:240-242`).
- **Installed-file stop:**
  - Six hashes are checked: scripts, data, templates, agent, guard and team file (`state.py:663-678`).
  - They are checked at the start of each new wave (compared with the baseline the previous wave start recorded) and at `worker --end-check` (`workers.py:235-275`, `465-509`).
- **`--amend-config`:**
  - The refused keys are `schema`, `organization`, `project_number`, `iteration_field` and `run_root`, plus any repository change other than `watched` (`vocabulary.json:439-448`, `intake.py:654-678`).
  - The pointer file is followed to its current target (`iterplan.py:567-575`, `config.py:123-153`).
  - Wave 0 checks run before the file is taken in, and a branch-role wait comes after it (`iterplan.py:593-640`).
  - Each changed top-level key becomes a `config-change` ruling, and the baseline moves only if a worker wave has recorded one (`intake.py:681-705`, `state.py:708-713`).
  - An edit that changes no value returns early, but the file's bytes still differ from the recorded baseline (`intake.py:688-689`, `state.py:663-678`).
  - Without the flag, an edited file gives `E-ITER-CONFIG-INVALID` (`iterplan.py:576-585`).
- **`--status` and run folders:**
  - Reads GitHub only when `keys.tsv` and the four plan files exist and the config and facts load (`closeout.py:378-381`, `live.py:149-158`).
  - Read failures go into the report (`closeout.py:392-401`).
  - `ConfigError` is not a `ValueError`, so it escapes `Ctx.config` and `_status_inputs` and reaches `_main` as `E-ITER-CONFIG-INVALID` (`config.py:90`, `iterplan.py:199-204`, `2478-2484`, `406-407`).
  - It writes `status/<stamp>.md` and takes no run lock (`iterplan.py:2487-2496`, `2551`).
  - An unknown run id gives `E-ITER-RUN-NOT-FOUND` (`state.py:109-112`).
  - The run folder is `<run_root>/<slug>-<yyyymmdd-hhmm>` in UTC, and an existing name gives `E-ITER-RUN-LOCKED` (`state.py:119-135`).
  - A relative `run_root` resolves from the current directory (`intake.py:633`).
- **Where `dir=` is and isn't printed:**
  - `_main` adds `dir` whenever a run was opened (`iterplan.py:411-415`).
  - `intake` sets `res.run` only after the run exists, so a stop before its live reads end has no `dir` (`iterplan.py:610-613`).
  - `status` adds `dir` only on its ok path.
  - `status` has no `dir` on a refused `--final`, on a config error, on `--stop` with a wait code (`iterplan.py:2504-2506`), or on a `--stop` code that prints no block (`iterplan.py:2507-2512`).
- **Result block and waits:** the block has nine keys (`closeout.BLOCK_KEYS`). A usage stop, `E-ITER-NOT-A-PERSON-SESSION` and exit-5 waits print no block (`closeout.py:42`, `65-72`). `emit` prints the block last and one `DECISION NEEDED:` line for a wait (`iterplan.py:221-227`). The intake branch-role wait gives one such line (`intake.py:586-592`).

## Not checkable (no driver code)

- **Command-level behaviour:**
  - the usage block and "Any other flag" rules
  - `--config` refused with `--resume`
  - `--iteration` and `--config` being "start form only"
  - `--refresh` handling at the command
  - how a run id alone is mapped to a folder
- **Claims about the people:**
  - "never a worker", "no `--unattended`", "on master after the v6.1.0 tag"
  - "second increment" counted as a release step
  - the "coordinator session on recorded authorization" rule
  - the E-ITER-NOT-A-PERSON-SESSION trigger

## Not verified

- **Worker guard behaviour:** I did not read the guard script, so I did not check "can only read and fill one stub". The code gives every job one stub, and the agent's tool list is Read, Grep, Glob, Edit (`workers.py:26`, `declares_guard`).
- **Possible unrelated defect:** the live read inside `status` can raise `workmap.MapError` from `live.hard_edges`. `MapError` is not caught by `live_text` or `KNOWN_ERRORS` (`workmap.py:36`, `closeout.py:392-400`, `iterplan.py:61-71`). The text does not claim anything about this.
- **Files read only in part:** I did not open `assignment.py`, `cards.py`, `links.py`, `selection.py`, `themes.py`, `mapcheck.py`, `planrecord.py`, `render.py`, `rulings.py`, `snapshot.py`, `writeplan.py`, `gh.py`, `tables.py`, `keys.py` or `journal.py` beyond a few targeted greps and the code they feed. Nothing in the 463-509 text cites their detail beyond what is listed above.
