# Part 09: freeze and run check 1 (`fix_removed`)

All paths are under `.dev/eval-workspaces/exp-proof-checks/`. Sources: issue 1672 comment 8111926373 (part 09), the merged requirements of `.dev/brainstorms/20261227-031354-issue-1672-proof-checks/` (section 3.3, section 4, FR-51 to FR-59), and the coordinator's messages of 2026-12-28.

Accept: every one of the 40 scored cases has a result, fingerprints still match at the end, check 1 ends in PASS or FAIL.
Test written first: a result line from another freeze is refused.

The coordinator's words (2026-12-28, not the owner's): "I lift the hold. Part 08 as merged already states the four-way design and that the coordinator ruled it, so freeze on those four ways and keep the "compared with itself was not tested" sentence in the result. The order stays: plan and sha256 first, my approval, then build, freeze and run. Ceiling 40 calls or 10 US dollars."

## Do not edit

`proof.py`, `common.py`, `testdiff.py`, `readers.py`, `score.py`, `items.py`, `live.py`, `prompts/reader.md`, `rules/shared.json`, `weaker_tests/`, `hook_replay/`, their rule files, `frozen/*-1.json` and `frozen/hook_replay-2.json`, `fix_removed/cases.json`, `fix_removed/plants.json`, `fix_removed/plants.py`. No installed command, skill, agent or hook. No GLM and no Opus reader.

## What is missing for check 1 (all in unfrozen files, all before the freeze)

1. `items.MEANING` has no `fix_removed` entry, so reading would crash. `fix_removed/check.py` adds it on import (`proof.py` imports the module before `read`). Text, from section 3.3: "The behaviour the change claims to repair is not protected by its tests."
2. A reader is shown `git diff <merge>^1 <merge> -- <flag where>`. Today `where` is the common folder of the fix files, which leaves the tests out, so a reader cannot tell whether the tests protect the behaviour. Change the flag's `where` to the one git path `:(exclude).dev`: code and tests are both shown, task records are not. The frozen reader code cuts the text at 20,000 characters; a cut diff stays a stated limit. This is a change to merged part 08 behaviour and needs the coordinator's approval with this plan. The pilot raised no flag, so no pilot figure changes.
3. `fix_removed/controls.json`: hand-written known items in the shape of `weaker_tests/controls.json`, at least 5 `real` and 5 `harmless` (FR-35). Each shows a code change and its test change, so the answer follows from the text alone.
4. `fix_removed/figures.py`: after the run, verifies the freeze, reads `results/fix_removed.jsonl`, keeps only rows of the given freeze, and writes `results/fix_removed.round1.figures.json` with `plants_caught` (control rows `<case>:weakened` that are `ok`) and `median_added_seconds` (median over the scored cases' last `ok` or `left_out` row; broken rows carry no time). `score.py` needs both and nothing writes them today. It refuses (error, no file) when a scored case has no row under this freeze: a row from another freeze never counts.
5. `rules/fix_removed.json` gets `coverage`, which `score.report` prints: four ways of weakening were planted (three empty body, three condition `True`, two swallowed, two skip mark); "compared with itself" was not tested.
6. `fix_removed/PLAN.md`: the run order, the reading of `where`, and the limits below.

## Run order

Tests (red first), then code, folder tests and ruff green, commit. `proof.py history --check fix_removed` (read-only GitHub reads of the cases' pull requests; output in the ignored `fix_removed/private/`). `proof.py freeze --check fix_removed --round 1`, the freeze file committed on its own. `proof.py run` (in the background). `figures.py`. `proof.py read --live`. `proof.py score`, `proof.py report`. The report text and verdict go into a new tracked file `results-1.md`, with the raw result files' sha256. No merge of `origin/integration` between freeze and report. A second round needs the coordinator's word.

## Cost, time, limits

- Reader calls: the code counts one ceiling over every reply file of the experiment. Part 06 used 22 calls and 4.46 US dollars, so at most 18 calls and 5.54 dollars remain. Needed: 4 plus 2 per 6 flags, plus ties (third seat) and repeats. With no flag, no call is made. Above the ceiling the runner stops before any call and reports the size; then ask the coordinator.
- Machine time (estimate from part 08): 21 control runs and 40 cases, about 2 to 3 hours. Old test code of past fixes runs on this machine, as approved in part 08 (not a sandbox).
- A missed plant or a wrong control makes the verdict `incomplete` in round 1, not FAIL: the frozen scorer's behaviour. More than 4 of 40 cases left out or broken does the same.
- Size: about 150 lines changed or added, tests included.

## Revision 1

- Replaces package: TASK-WF-runCheckOne-20261228-083237 (archived under .dev/tasks/archive/TASK-WF-runCheckOne-20261228-083237/)
- Review report: .dev/reflect/pre-runCheckOne-r1/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-runCheckOne-20261228-083806 (archived under .dev/tasks/archive/TASK-WF-runCheckOne-20261228-083806/)
- Review report: .dev/reflect/pre-runCheckOne-coord/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-runCheckOne-20261228-085443 (archived under .dev/tasks/archive/TASK-WF-runCheckOne-20261228-085443/)
- Review report: .dev/reflect/pre-runCheckOne-r3/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-runCheckOne-20261228-085849 (archived under .dev/tasks/archive/TASK-WF-runCheckOne-20261228-085849/)
- Review report: .dev/reflect/pre-runCheckOne-coord2/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 5

- Replaces package: TASK-WF-runCheckOne-20261228-091609 (archived under .dev/tasks/archive/TASK-WF-runCheckOne-20261228-091609/)
- Review report: .dev/reflect/pre-runCheckOne-coord3/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
