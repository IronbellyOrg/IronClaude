# PREREG: gpt-6.3-astra versus claude-opus-5-5, with claude-sonnet-5-5 as the reference

Written and frozen before the first scored call (2026-12-20). After the first scored call no brief, scorer or arm is changed; if something is wrong, the run is repeated and both results are reported. Authority for the live calls: owner, in chat, 2026-12-20, "Yes build it and then run it". Nothing else is approved: no push, pull request, merge or issue write.

## In plain words

Background: one reviewer from each of three models reviews three finished plans that have a written answer key of known defects. Each model reviews each plan 3 times (27 runs). A blind judge counts how many known defects each review found.

What each answer does: no answer is asked here; this file only fixes the rules.

Risks: three runs per cell is a small sample. The answer keys were written by a model. A real defect that is not in the key counts against a reviewer as a wrong blocker.

## Design

- Arms: AST = `gpt-6.3-astra`, OPS = `claude-opus-5-5`, SON = `claude-sonnet-5-5` (reference arm; its own spread is the noise yardstick).
- Plans (answer keys in `keys/`): DS = TASK-WF-designSpec-20261107-075614 (10 known defects, 5 blocking when implemented), AL = TASK-WF-makeTheAliasOnly-20261105-051649 (4 known, 3 blocking), DE = TASK-WF-design-20261108-041415 (2 known, 0 blocking; the control). Defect-rich pair DS plus AL = 14 defects, 8 blocking.
- Replicates: 3 blocks; each block holds one run of each of the 9 arm-plan pairs. Order inside a block: `random.Random(20261220)` shuffles block 1, then block 2, then block 3 (files `schedule/block-N.tsv`, written before the freeze). At most 2 reviewers run at once.
- Reviewer call: fresh `claude -p --model <raw id> --output-format stream-json --verbose --no-session-persistence --permission-mode bypassPermissions --disallowedTools Edit Write NotebookEdit`, `timeout 3000`. The brief is the pilot's reviewer brief byte for byte (`/sc:spec-panel @<candidate> --mode critique`, review 1 of 3, findings-v1 block); it does not name source.md. `source.md` of the plan sits next to the candidate, as in the pilot. No fallback model exists in any script.
- Differences from the pilot (all the same for every arm): `stream-json` output instead of `json` (this claude version's `json` output holds no per-message model and no tool calls); an isolated HOME holding copies of the current `~/.claude` skills, agents, commands, rules and top-level docs but no `CLAUDE.md`, settings or hooks; the spec-panel command and skill are today's versions (hashes in `tools/home-manifest.txt`); the sandbox repo is `git archive` of the pilot's HEAD `ec259f1b7` with `.dev/tasks/done`, `.dev/eval-workspaces`, `.dev/research` and every path with `ground-truth` in its name removed; one reviewer per run instead of a panel; the merge is run for one reviewer R1.

## Valid and invalid runs

A run attempt is VALID only if all hold: the process exited 0; the served model equals the requested id (the `message.model` of every main-thread assistant message AND the keys of the result's `modelUsage` are exactly the requested id); the report has the heading `## Findings block` and one closed `findings-v1` fence (a second block makes it invalid); no API error; no tool call named `ground-truth` or `astra-vs-opus` (contamination). A bad line inside the block does not make a run invalid; it is counted as a dropped finding. One retry is allowed per run (2 attempts). Invalid attempts are moved to `runs/invalid/`, never deleted, and listed in RESULTS.md with their reason. A run with no VALID attempt stays in the table as failed.

## Merge and drop count

Each VALID report is merged with `superclaude review merge` (round 1, one reviewer R1). That merge refuses a report with any bad finding line, so a refused merge is repeated on a sanitized copy that keeps only the lines the parser accepts; `merge_input` records `original` or `sanitized`. `drops.json` counts from the original report: raw lines (every non-blank line of the block except `prior` lines), accepted, dropped, reasons (for example an anchor over 200 characters). Also recorded per run: whether source.md was opened (any tool call whose input names it), empty or refused review (under 400 characters, no block, or says incomplete), timeouts, output tokens (sum of `modelUsage` output tokens), wall seconds.

## Blind judging

- Merged reports are anonymized (candidate path, report path and every model word removed) and given a letter label per plan from a fixed shuffle (`random.Random(20261221)`); the label key is stored apart in `keys/label-key.json`.
- Judge 1 is `claude-opus-5-5` and judge 2 is `claude-sonnet-5-5`; both score EVERY run with the pilot's judge brief byte for byte, in a folder holding only the answer key, the candidate and the anonymized report. Opus is also an arm, so judge 2 checks for self-preference. Both judges' found sets are recorded; every disagreement is listed.
- Measures: defects found (any severity, matched by the judge to a known defect); real blocking found = a blocking-flagged finding matched to a defect whose key has `blocking_in_implement: true` (the pilot's audit F rule); wrong blockers = blocking findings the judge could not match to a known defect; control found of 2 on DE.

## Comparison rule (fixed)

Every run is shown. No significance test at n=3. Per arm the median and range over the 3 replicate values of: defects found (DS plus AL per replicate, of 14), real blocking found (of 8), wrong blockers, reviewer output tokens, wall seconds, found per 100k tokens (found on DS plus AL divided by output tokens of those two runs times 100000), findings dropped, control found (DE, of 2). A "lead worth a bigger run" for AST versus OPS on a measure requires all of: (1) the AST and OPS ranges do not overlap; (2) the median gap is larger than SON's own range on that measure, and for a count measure at least 2 (a one-defect gap is not meaningful); (3) both judges give the same direction with conditions 1 and 2 holding under each (tokens, wall seconds and drops use no judge, so need only 1 and 2); and each of the three arms has 3 valid runs in that series. Evaluated only on the combined series and the control series.

## What this test cannot show

Small differences; anything at n=3 per cell; whether a model is better on plans unlike these three; a defect the key does not list (a real finding counts as a wrong blocker); judge error (the keys and both judges are models); stylistic bias (the judge can tell reports apart by style even when names are stripped). Old one-reviewer rows from the pilot are shown in a separate table "not contemporaneous, one run per plan".

## Freeze

`FROZEN.txt` holds the sha256 of this file, every file under `tools/` (scripts, tests, fixtures), `schedule/`, `inputs/` and `keys/`.
