sha256 of the file the reader was given: 2af400f4e235a15c190ea539f21b1145367919e0731a4942d5fe560d8049f6e3 (SKILL.md); c06c5ee31690ad9cf7a573e83ae9b1a0080b94adf603840cc61878122e3e82c3 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-C-read-9.md

I found two disagreements, both omissions in one sentence of the text, and no statement the code contradicts. Everything else I checked held. The 38 error-table rows are outside the region and I did not read them.

## Disagreements (A and O)

**1. Will Not Do bullet on `Approved`: the list of story conditions leaves out a refusal case (O, COMPLETE-CLAIMING)**

- **Text** (SKILL.md line 184): "...and then the conditions of the story (its other rows are settled, a whole second has passed since the trigger label, the issue is not already approved, the repository's approver rule is `yes` and the owner is not the writer, the `approved` kind is on, no blocker is open and the blocker read worked, and the owner is the only assignee)". It reads as the whole set of conditions.
- **Code:** `approved_refusals` in `lib/gh.py:661-755` holds the conditions (a) to (g). The text names (b), (c), (d), (e), (f) in part, and (g).
- **Omitted refusal in (f):** `gh.py:736-745` refuses when a hard prerequisite of the story is still open (`hard_prereqs` entries ending `:open`). That is a separate refusal from "the issue has an open blocker" at `gh.py:737-738`. The text names only the open blocker and the blocker read.
- **Source of the data:** `apply.py:597-603` builds `hard_prereqs` from the story's hard dependency edges, so it is a real input and not dead code.

**2. Same sentence: "its other rows are settled" is looser than condition (a) (A, or O if you read it as an omission)**

- **Text:** "its other rows are settled".
- **Code:** `gh.py:683-694` refuses unless each other row of the story is `verified` or `already-correct`, or is `left-alone` with `blocks approved` = `no`. Any other state refuses: `restricted`, `drift`, `failed`, `skipped-closed`, `intent`, or no state ("not run").
- **Why the wording misleads:** the code's own word "settled" covers every state except `intent`. `journal.py:3-4` and `journal.py:76-79` list `verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed` and `left-alone` as settled states. `apply.py:352` uses "settled" the same way. A reader would take "settled" to mean any journaled end state, which is wider than what the guard accepts.

**3. Same sentence: "a whole second has passed since the trigger label" (O, minor)**

- `gh.py:695-701` also refuses when the trigger label's event time or GitHub's clock is not known (`label_time` or `clock` is None). With no label event found, the text's condition reads as met, and the code refuses.

## Notes (N)

- **N1, "Five actors"** (line 15): the fresh reviewer is not a separate kind of agent. `prepare qa` (`iterplan.py:1942-1975`) starts it as an `iterplan-worker` through `workers.register_worker`, as wave 4 or wave 9 worker `qa-<target>-r<n>`. The list counts it beside "the iterplan-worker agents", whose description already includes "a review report". Nothing a reader acts on changes.
- **N2, `<run dir>` term**: "a path with a space, a quote or an equals sign is printed in double quotes". `fmt_value` (`iterplan.py:208-212`) quotes any whitespace character and also an empty value. Paths are never empty, so this only narrows the wording.
- **N3, `<checkout>` term**: it says `--root` finds the project copy of the agent. The `brief` verb also takes `--root`, and it reads the worker agent's `model:` line with it (`iterplan.py:2101-2106`, `brief.py:108-125`).

## What held (compared and equal)

**Opening, frontmatter and Inputs**
- Frontmatter and the opening paragraph: waves 0 to 7, the live check, plan review, brief, board write, `ready-check` and close all exist. The exceptions to "never writes over a value already set" match `writeplan.py:4`, `249`, `279-300`, `409`: Iteration by `move` ruling, a login by `assignee-remove` ruling, and Status `Backlog` counting as not set.
- Inputs table: `intake`, `status --run` (its line carries `wave=` and `next=`, and the report is `status/<stamp>.md`) and `worker --take-over` all match the code. For take-over, the lock moves first and the HOME failure comes after (`state.take_over`, then `workers.abandon_started`). Stubs are restored only when the wave backup holds them. `--amend` is `intake --run ... --amend`. `pull --refresh` and `pairs --new` are not built.

**Terms**
- `<run dir>`: `~` is expanded in `state.Run.__init__`. `DEFAULT_RUN_ROOT` is `config.py:21`. The five unregistered verbs are exactly `prepare place`, `build handoffs`, `check handoffs`, `publish-prep` and `prs`, and they print only `message=`. The not-built forms of built verbs print `run=` and `dir=` after it.
- `<run-id>`: the `apply --approved` line uses `run=` as a row count after the rows are reached (`iterplan.py:2394-2401`), and carries the run name on a refusal. Dry-run counts have no `run` key.
- `--session`: the order is value, then `ITERPLAN_SESSION`, then "session".
- `<checkout>`: `workers.preflight` (`workers.py:131-213`) accepts a project agent copy only if it is byte-identical to the user copy or to the shipped `src/superclaude/agents` copy, and otherwise raises `E-ITER-WORKER-STALLED`. The guard is always `~/.claude/hooks`. `--root` defaults to ".".

**Rules**
- Exit codes and the output line: the line form, `ruling list` printing its rows before the line, the `DECISION NEEDED:` line for a wait, and the status block all match. Exits 0 to 5 match `_main` and the error conversions.
- Workers: the prompt path is `prompts/<worker id>.md`. The two stall tests match: `failed_jobs_stall` and `register_worker` use the `replaced` row, and `check qa` uses two or more worker ids on the stub (`iterplan.py:2055-2060`). `worker --end-check` takes any wave number and gives STALLED when it has no start record. Neither stall marks the run stopped.
- Stub files: the five stub-first templates start with `Status: incomplete`, and the build-whole templates have no status line. `cards.flip_when_quiet`, `check qa` and `closeout.close` are the only flippers.
- `ruling approve` (`iterplan.py:2233-2352`): the four required arguments, `--relayed-by` handling, the `--at` check (a trailing Z becomes +00:00), the refusal codes, and the failure of `apply --approved` on a naive `--at`. That failure is `_time(row["time"])` against the aware `read_at` at `apply.py:74-79`. It raises TypeError, which is not in `KNOWN_ERRORS`, so no ITERPLAN line is printed.
- Writes: the closed writes of `data/release-pieces.json` and `Gh.write` match the text. `set_approved` is the only `Approved` writer and needs the writer account with the approver role (`gh.py:559`, `667-672`).
- Config defaults: `publish_skill` and `clickup_skill` have loader defaults (`config.py:23-24`, `534-547`).
- Resume: waves 0 to 7, 10 and 11 are the verbs that carry a wave in receipts. Waves 8 and 12 end by the record line, wave 9 by `ledger_gate`, and wave 13 by `record.md` plus `result.md`. `hold` needs the lock, and `status` takes none.

**Files table**
- All 29 `scripts/lib` files, 16 refs, 6 data files and every template, prompt and qa-check file match the folder in both directions. The pycache files are not counted.
- `journal.py` is the only writer of `apply-journal.tsv`. `@@NAME@@` is the prompt marker (`cards.py:147-152`). `team.example.json` is refused because of its `<...>` placeholders (`config.py:47-49`, `227-229`). The 38 codes in `error-codes.json` count correctly.
- Wave 11 run files: `apply-dry.md` is the dry run. `apply-log.md`, `restricted-writes.md` and the journal come from `apply --approved`. `ready-check.md` is `ready-check`.

**Waves**
- The Ends-when cells of waves 0 to 13 match `state.ends_0` to `ends_13`, `ledger_gate` and `review.loop_state`.
  - Wave 3's rule list matches `themes.check_text` (`themes.py:205-305`).
  - Wave 9's loop hash is the config slice at wave 10 plus `live/plan-facts.tsv` and `keys.tsv` (`qa.py:89-99`).
  - Wave 11's newest-`apply` rule and its newer-than-journal rule match `state.py:858-913`.
- The Gate paragraph: no code defines G4. G5, G8, G10 and G12 appear only in docstrings (`review.py:324`, `iterplan.py:1656`, `brief.py:207`).
- `live` and `plan-writes` run before the wave 9 review, because the candidate holds `apply-plan.tsv` (`qa.candidate_parts`).
- The unbuilt-wave line reads `wave <n> not built in this version`, and the outcome is then partial (`closeout.escalations`).

**Waits and return contract**
- The branch role wait prints one explanation line per role and then one `DECISION NEEDED:` line naming `repo:role` (`intake.wait_text`).
- `prepare qa` raises the cap at the cap or on ESCALATE (`qa.check_cap`), and the line names the open rows or says "nothing blocking open".
- `brief`, `ruling approve` and `apply --approved` call `refuse_while_blocking`. A strict row is never acceptable.
- The approval wait line is at `iterplan.py:2203`.
- The block has nine keys under `iteration_plan_return`, and the outcomes are complete, partial and stopped. `NO_BLOCK` plus the exit-5 codes are exactly the four codes the text names.

**Will Do and Will Not Do**
- Will Do: every refusal listed for `apply --approved` is in `check_approved` (`apply.py:60-95`) or `project_of` (`apply.py:948-959`). `ready-check` reads only and judges per the watcher's rules; the watcher's own settings are not read (`readycheck.py:8-10`).
- Will Not Do: no Orca, git or pull-request call exists. `Gh.validate` refuses any argument containing "orca". The `Approved` guard's account-and-writer-role check, then the approval check, is as stated.
- There is no unattended mode in the code. No driver code raises `E-ITER-NOT-A-PERSON-SESSION`.

## Not verified or not read

- **Test claims:** the files-table test and the error-codes comparison test (the SKILL.md claims at lines 56 and 125). I was told not to open `tests/`.
- **The worker guard script:** the `~`-path refusal, which the text states at line 36. Only the comment at `state.py:80` supports it. `hooks/iterplan-worker-guard.sh` was not in my list.
- **Pull-request command claim:** "Run ... a pull request command". `Gh.validate` allows `gh pr list` and `gh pr view` reads, and I found no use of them (no match for `"pr"` in the scripts). I could not prove the claim from the code either way.
- **Waves 5 and 6:** I did not read `selection.py`, `assignment.py`, `workmap.py`, `mapcheck.py` or `planrecord.py` beyond the driver verbs. The cells for waves 5 to 7 rest on `iterplan.py` and the `ends_` functions only. I did not confirm the "accounting held" and "owner whose access cannot be verified still passes" details inside those modules.
- **Other unread code:** the bodies of `cards.py`, `links.py`, `render.py`, `tables.py` and `keys.py`, most of `live.py`, `tsv-schemas.json`, every `refs/*.md`, and the rest of `snapshot.py` beyond the pull and board reads.
- **Other items in my list not opened:** I did not open `lib/__init__.py` or `lib/themes.py` past line 340. I did not read `src/superclaude/cli/review/ledger.py`.

Main files used: `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`, `.../scripts/lib/gh.py`, `.../scripts/lib/apply.py`, `.../scripts/lib/journal.py`, `.../scripts/iterplan.py`.
