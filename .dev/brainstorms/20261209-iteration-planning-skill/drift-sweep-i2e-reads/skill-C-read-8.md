sha256 of the file the reader was given: 888d781b0cb490627beb0ddb278caf128277c91c491fd59058103f041305e204 (SKILL.md); c06c5ee31690ad9cf7a573e83ae9b1a0080b94adf603840cc61878122e3e82c3 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-C-read-8.md

I found two omissions (O) and three wording notes (N). I found no case where the text states a condition the code does not enforce, or misstates a value, count, order, exit code, wave, error code, file or list. I read `SKILL.md` outside the 38-row error table against the named data files, `iterplan.py` and the `lib/` modules. Every `file:line` below comes from a read in this session.

## Disagreements (A and O)

**O1. The `Approved` guard is described as only two checks (COMPLETE-CLAIMING).**
- Text, Will Not Do: "set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the account and the writer's role, then the approval)".
- Code: `gh.py:661-755` (`approved_refusals`), run again inside `set_approved` at `gh.py:758-767`. The account check (login equals the writer's login) is at 667. The writer's-role check is at 671. The approval and `without approved` check (`E-ITER-NOT-APPROVED` or `E-ITER-KIND-NOT-APPROVED`) is at 673-682. Seven more conditions follow:
  - (a) every other row of the story is verified, already correct, or a left-alone row that does not block (683-694);
  - (b) at least one whole second of GitHub's clock has passed since the trigger label's event, and both times are known (695-708);
  - (c) the issue's Approved value is empty (709-717);
  - (d) the repository's approver rule is `yes`, and the story's owner is not the writer (718-731);
  - (e) the `approved` kind is switched on in the config (732-735);
  - (f) there is no open blocker, no open hard prerequisite, and the blocker read succeeded (736-747);
  - (g) the assignees are exactly the story's owner (748-754).
- What is wrong: the parenthetical reads as the whole guard but names two of about ten checks. A reader would not know that, for example, an extra assignee or a blocker list that could not be read refuses the write.

**O2. The cause of a stale plan is given as only a later live read or ruling.**
- Text, Rule on `ruling approve`: "a plan that a later live read or ruling made stale (`E-ITER-LIVE-STALE`)".
- Code: `iterplan.py:2281-2286` raises it when `live.stale_reason(run) or qa.plan_stale(run)` is set. Other causes:
  - `live.py:416-428`: there is no live read at all (419-420); `plan/map.json` changed after the newest live read (the digest is map plus rulings, 349-355, compared at 422-427).
  - `qa.py:62-81`: there is no ok `plan-writes` receipt or no `apply-plan.tsv`; an input file hash changed; the newest live read is not one `plan-writes` read; `apply-plan.tsv` was edited.
- What is wrong: a rebuilt map, a missing or hand-edited `apply-plan.tsv`, or a missing live read also refuse the approval. Only live read and ruling are named. The cause list is not marked as partial.

## Notes (N)

**N1.** Line 15 lists "the `iterplan-worker` agents ... (a card, a theme grouping, a link report or a review report)" and then "one fresh reviewer on the shared review engine" as a separate fifth actor. In code the reviewer is itself an `iterplan-worker`: `iterplan.py:1966-1975` registers `qa-<target>-r<n>` through `register_worker`. `brief.py:37-39` says reviewers run "on the same model as the workers". The shared engine (`superclaude review merge`, `ledger`) is a separate tool. The count of five is a count of roles.

**N2.** The Rules bullet says the skill "fixes no other skill or command". `brief.py:213` puts `/sc:implement` into the approver-facing watcher paragraph. `config.py:23-24` holds the default skill names. The text's parenthetical covers the second of these but not the first.

**N3.** `iterplan.py:2262` and `apply.py:42` replace every `Z` with `+00:00`, not only a trailing one. This changes nothing a reader would act on.

## What held (compared and equal)

**Files table**
- Both directions against the folder listing:
  - every `refs/`, `data/`, `templates/` and `scripts/lib/` entry is present, with none extra;
  - 16 refs, 29 lib modules, 6 data files, templates and prompts all match.
- 38 codes are in `error-codes.json`.
- `journal.py` is the only writer of `apply-journal.tsv` (`journal.py:1-4`, `24-43`).
- `readycheck.py` reads through `ReadOnly` (`readycheck.py:93-99`).
- The files that carry `Status: incomplete` (`buckets.md`, `card-file.md`, `links-report.md`, `qa-report.md`, `record.md`) are exactly the class A templates. The `templates/build/*` files carry no such line.
- Class B (`fixmap.md`, `result.md` and the others) and class P prompts (`@@NAME@@`, `cards.py:147-153`) are as stated.
- `team.example.json` fails the placeholder rule (`config.py:47-49`, example lines 3-18).
- Wave 11 run files and their writers (`apply.py:36-37`, `915`; `readycheck.py:29`; `iterplan.py:2448-2461`) match.

**Terms**
- `DEFAULT_RUN_ROOT`, `<run dir>`, `dir=` and `run=` behaviour (`iterplan.py:410-415`, `320-338`, `2394-2401`, `config.py:21`).
- The five unregistered verbs and the four not-built forms of built verbs. The not-built forms print `run=` and `dir=` after the message (`iterplan.py:1237-1243`, `674-677`, `1876-1879`, `2013-2016`; `qa.py:55-59`).
- The quoting rule for a path with a space, a quote or an equals sign (`fmt_value`, `iterplan.py:208-212`).
- The `--session` default order and `--root` default (`iterplan.py:240-242`, `816-818`).
- The project-copy rule for the worker agent and the guard always coming from the user's hooks folder (`workers.py:131-213`).
- The `--take-over` order: lock moved first, then `HOME` missing gives `E-ITER-WORKER-STALLED` (`state.py:195-201`, `workers.py:51-57`, `599-616`, `iterplan.py:839-848`).

**Rules**
- Exit codes 0 to 5 and `Result` handling. `ruling list` prints one row per ruling before its line (`iterplan.py:494-503`).
- The two tests for a second worker failure (`workers.py:371-374`, `589-596`; `iterplan.py:2055-2060`) and "neither call marks the run stopped".
- Stub and flip rules (`cards.py:425-447`, `iterplan.py:2073-2081`, `closeout.py:478-490`).
- The `ruling approve` refusals, in code order (`iterplan.py:2242-2318`; `brief.py:448-520`; `review.py:365-386`). The uncaught-error claim for an `--at` with no offset holds: `apply.py:74-79` compares an aware time with a naive one, which is not in `KNOWN_ERRORS` (`iterplan.py:61-71`, `404-407`).
- Written paths and the pointer folder (`state.py:119-151`, `workers.py:60-68`). The `Approved` write is made only from `set_approved` (`gh.py:556-564`). The writer's role and login checks match.
- The resume rule and `status --final` releasing the lock (`state.py:179-192`, `closeout.py:478-490`). A run closed with `--final` fails `hold`.

**Waves table**
- Every Ends-when cell against `ends_0` to `ends_13` (`state.py:775-924`):
  - wave 1's count checks (`snapshot.py:222-256`);
  - wave 3's rule list (`themes.py:205-305`);
  - wave 6's unverified-owner pass (`assignment.py:205-207`, `279-320`);
  - wave 9's loop hash and gate (`qa.py:89-103`, `review.py:294-326`);
  - wave 11's conditions: strictly newer `ready-check.md`, the journal test only when a journal exists, dropped or switched-off kinds taken out, and the newest approved `apply` (`state.py:858-913`).
- The statement that no G4 exists and no code reads a gate label (only docstrings: `iterplan.py:1656`, `brief.py:207`, `review.py:324`).
- The statement that `live` and `plan-writes` come before the plan review (`qa.py:62-81`, `144-155`).
- The unbuilt-wave line, and wave 13 reporting `partial` (`state.py:618-619`; `closeout.py:222-257`, `260-261`).

**Waits and return contract**
- The branch role wait prints one line per role, then one `DECISION NEEDED:` line (`intake.py:586-592`; `branches.py:45-54`).
- The review-cap wait fires at the cap or on ESCALATE and names the open rows or says none (`qa.py:120-140`; `review.py:399-411`).
- The approval wait line (`iterplan.py:2203`).
- The result block: nine keys, the outcome words, and the block-printing rule. Exit-5 codes are exactly `ROLE-UNRESOLVED` and `REVIEW-CAP` (`closeout.py:30-77`, `iterplan.py:2503-2548`; the exit-5 codes in `error-codes.json` lines 92 and 162; the block template `result.md:1-12`).

**Will Do**
- The `apply --approved` refusals listed in Will Do (`apply.py:60-95`, `948-959`).
- `ready-check` judging only stories whose `approved` row this run verified (`readycheck.py:321-363`).

**Write rule**
- The "never overwrites a set value" rule, with the `move` and `assignee-remove` exceptions and `Backlog` as not set (`writeplan.py:7`, `247-272`, `277-299`, `399-410`, `483-522`).
- No `git` or Orca subprocess exists; the only subprocesses are `gh`, `superclaude` and `realpath`. `gh.py:122`, `407` refuse Orca. A search found no `unattended` mode.

## Not verified

- The claim that the worker guard refuses a path starting with `~`: the guard script was not in the list. Only the code comment at `state.py:80` states it.
- That the shared review engine creates the ledger with a cap of 3 under the key `cap_reviews`: `src/superclaude/cli/review/ledger.py` was not opened. I read only how `qa.py:120-125` uses it.
- That a test compares the files table with the folder: I did not open tests. The glob also lists `__pycache__/*.pyc` files in `scripts/` and `scripts/lib/`, which the table does not name. I did not check whether git tracks them.
- I did not open the refs, the worker agent file, the remaining templates, or the full bodies of `links.py`, `cards.py`, `workmap.py`, `mapcheck.py`, `planrecord.py`, `render.py`, `tables.py` and `keys.py`.
- I read `tsv-schemas.json` only for its table names. I confirmed the `thresholds.json` values used by the text.

Files compared (absolute paths):
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py
- /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
