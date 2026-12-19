# Description given to /sc:issue --create

Command given by the owner: `/sc:issue --create "Read workers show as Could not Determine" --mode bug` ("Provide full context and attach/copy contents from logs or reports to further illustrate the issue"). Quick depth (default). `--type` not given.

## Full context (written by the session that found it; every figure was measured on 2026-11-24 and is in `evidence.md` in this folder)

**What is wrong.** `superclaude sweep run` and `/sc:sweep` classify almost every worker of the coordinator's Run as "could not determine", although Orca and the worker's own contract file both say the worker finished. In the Run `run_3c5063203944` (101 workers, 100 Orca rows read) the sweep gave: 99 rows "could not determine", 1 row "finished", 0 rows in any other class. 61 of those 99 rows had already matched the `finished` rule (Orca outcome succeeded, a parsed contract with `worker_status succeeded`) and were then forced to "could not determine" afterwards. The published report (`.dev/sweeps/20261124-131217-sweep.md`, taken by the coordinator at 13:12:17Z) lists 273 lines of "could not determine" and states "Distinct affected sessions: 267".

**Where it was found.** While measuring risks for issue #757 (a scheduled task that wakes the coordinator only when the sweep result changes). A watcher built on the sweep's classes could never see a class change for these workers. The possible relation to #706 ("observer follow-ups: sweep source and scale tests") is UNVERIFIED.

**Reproduction.**
1. In `/home/coder/workspaces/worktrees/IronClaude/Coordinator` (a checkout of IronbellyOrg/IronClaude at 0dd726d18), with Orca 1.4.245 running and a Run that has about 100 workers, of which most are finished or released: run `superclaude sweep run --run run_3c5063203944` (or `/sc:sweep`).
2. Read the "Could not determine" table of the published report, or the JSON `rows[].class`.

**Measured result for 100 Orca rows (one full read, all workers shown, 2026-11-24T14:54Z):**

| Group of rows | Rows | Why the class ended as "could not determine" |
|---|---|---|
| Finished rule matched (parsed contract, `worker_status succeeded`), then forced | 61 | The row is joined to a Claude transcript of which only the last 256 KiB was read, so `classify.py` forces the class to "could not determine" and keeps the evidence of the rule that matched (note `session start not observable: transcript tail only`) |
| Contract not readable AND transcript tail only | 28 | Both causes |
| Contract not readable only | 7 | The contract path was cut wrongly (see cause 1) |
| Transcript tail only, no finished evidence | 1 | Cause 2 |
| Other fallback (two live workers; no rule matched) | 2 | Rule `working` evidence present, still unknown |
| `finished` | 1 | The only row that was not forced |

**Cause 1: a relative path is read as an absolute one (35 of 100 rows).** The brief of a worker says, for example, `Write .dev/issuecleanup/g5/717-revise2/return-contract.yaml with ...` (a relative path). `_CONTRACT_PATH_RE` in `src/superclaude/cli/sweep/probes.py:1087` (`(/[^\s'"`<>()]*/return-contract.yaml)`) has no boundary before the first `/`, so it matches the tail `/issuecleanup/g5/717-revise2/return-contract.yaml` after `.dev`. That path is outside every worktree, so `_read_contracts` (`probes.py:1399-1427`) records the source `contract <dispatch>` as `unscanned: outside root`. In `classify.py` that source becomes the note `unscanned: contract not readable` (`_source_flags`, `classify.py:817-836`), which forces the row to "could not determine" (`classify.py:908-913, 960-961`), and rule 6 (`_rule_finished`, `classify.py:272-292`) cannot match without a parsed contract. In the first run: 35 contract sources, all `outside root`, all with `exists: false`. The text the paths were cut from is in `evidence.md`.

**Cause 2: a large transcript forces every row that shares its pane (about 90 of 100 rows).** `_join_path_b` (`classify.py:609-628`): when the transcript was read only from its tail (`not tail.tail_complete`), every Orca row of that pane session gets the note `NOTE_TAIL_ONLY` in `forced`, and `classify_all` applies `_force_unknown` (`classify.py:358-366`) after the rules ran. The transcript tail is capped at 256 KiB (`TRANSCRIPT_TAIL`, `probes.py:88`); the transcripts of the issue-cleanup coordinator project are 4.1 to 6.2 MB. Because the same pane runs many dispatches, one big transcript forces dozens of rows. The stronger evidence (a parsed contract with `succeeded`) is discarded.

**Cause 3: the 50 show limit and the 100 worker page (explains the rest at the default settings).** `Budget(shows=50)` (`probes.py:129`) reads at most 50 `worker-show` calls; with 98 to 101 workers about 48 to 50 rows had no Orca detail (`liveness None, outcome None, status None`). `worker-list` returns one page of 100 (`WORKER_LIST_PAGE`, `probes.py:89`) and the sweep does not follow the cursor (`probes.py:1157-1161`); the Run has 101 workers. With `shows=100` or `200`, all workers were read in 26 to 29 s (3 runs each) and the class counts did not change: still 99 "could not determine" and 1 "finished". So the show limit is a separate problem and not the main cause.

**What was tried.** `--root` set to the Coordinator checkout and to `/home/coder/workspaces/IronClaude`: same result (the folder `/home/coder/workspaces/worktrees/IronClaude` is refused as a root). Show caps 50, 100 and 200, three runs each: same classes.

**Why it matters.**
- WC-16 (`src/superclaude/core/WORKER-CONTRACT.md:290`) makes the coordinator read the `/sc:sweep` report before it acts. With 99 of 100 workers "could not determine", the report cannot show who waits on a person, who is stalled or who finished.
- The report says "This is not an all-clear", so the coordinator has to ignore the classes, and the sweep adds noise instead of information.
- Any change detector that compares classes between two sweeps (issue #757) sees almost no classes to compare.

**Expected behaviour.**
1. A relative `.dev/.../return-contract.yaml` in a brief resolves against the worker's worktree, or is skipped; it is never read as `/issuecleanup/...`.
2. A row whose rules matched with a parsed contract and a settled Orca outcome stays "finished". A transcript that was read only from its tail is a note on the row, not a reason to discard the evidence (this is a proposal; whether the forcing is intended is UNVERIFIED).
3. The sweep follows the `worker-list` pages and sizes the show limit from the number of workers (see the evaluation in the issue #757 work folder, `sweep-limit-evaluation.md`: one sweep, shows sized by the count, 5 threads read the shows 4.6 times faster with identical answers).

**Scope notes.** The sweep's read model and probes are the subject of this bug, so a fix must stay inside `src/superclaude/cli/sweep/` and `tests/sweep/`. This issue does not ask for new probes.
