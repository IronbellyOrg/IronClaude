```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.73
citations_total: 26
citations_revalidated: 26
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this reviews the three-task plan for recording the Sweep Engine's cron cutover (the move to a timed run on the host) and correcting the text it left stale.
What each answer does: No answer needed. The plan has to be repaired before anyone approves it.
Risks: run as written, installed rule text would still say nothing starts the timed run, although the host runs it.

## Verdict

**FAIL (refactor the plan).** One blocking finding, two medium, one note. Two warnings, both overridden by the requested `--depth quick`: confidence 0.73 is below the 0.85 floor, and the source has no labelled requirement ids (`coverage_degraded: parsed-sparse`), either of which would otherwise send this to a deeper review.

## Findings

### F1: Blocking (Missing). Two instruction files still say the timed run is not scheduled, and no task changes them

- `src/superclaude/core/HOW-WE-WORK.md:429`: "the declared cadence of an engine tick that is not yet scheduled" and "nothing starts that tick yet, so WC-16 stays the live rule".
- `src/superclaude/commands/sweep.md:22`: "the cadence of an engine tick that is not yet scheduled".
- `docs/developer-guide/sweep-engine.md:154` says those two sentences describe the tick that the host cron line, installed on 2026-12-14, starts every minute.
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:429` is the copy of the first file.
- Why it blocks: the source sets out to correct text the cutover left stale (`source.md:1`, `source.md:5`). Its list of required edits (`source.md:38` to `source.md:41`) does not name these two files, so the gap is in the source too.
- Fix: add a task. Reword both sentences so they are true on any install: a tick runs only where a host cron line was installed, no `superclaude` command installs one, and the coordinator's rule stays as WC-16 writes it. Copy `HOW-WE-WORK.md` byte for byte to the plugins copy. Add a test in `tests/skills/test_worker_contract.py` that fails on "not yet scheduled" and "nothing starts that tick" in all three files. Run `make sync-dev` and `make verify-sync`.

### F2: Medium: The planned inbox row does not say what else stops working

- `src/superclaude/core/WORKER-CONTRACT.md:148`: the refused-report notice arrives as an inbox row through the change watcher.
- `source.md:34`: the inbox source read `unscanned` on this host.
- Fix: Task 1's `Inbox source` row also says that the refused-report notice does not arrive through the watcher on this host. Its test asserts the words "refused-report notice".

### F3: Medium: Task 1 states a fact that no step tells the executor to read

- The `LC4` bullet of Task 1 says the event `873423d889fd6e6d` was accepted because `watch.json` held no pending event and no refusal. For that file and the `events/` folder, the reading step of Task 1 lists only the `seeded`, `run` and `sources` keys and whether the folder exists, and `source.md:33` says there was no `events/` folder.
- Fix: add to the reading step the `pending` and `send_refusals` keys of `watch.json` and the names of the files in `events/`, so the saved readings file backs the statement.

### F4: Note: acceptance does not check the receipt rule

Task 1 says to write that the coordinator received the wake "only if the notes file or the coordinator says so". Neither acceptance list checks this. Fix: add it to the second acceptance bullet of Task 1.

## Coverage

The source has no labelled requirement ids, so 16 requirements were inferred and matched to tasks by reading (the word-match script was not run). 15 are covered; the one partly covered is "correct the text the cutover left stale" (F1). Union coverage 0.9375.

| Source line | Requirement | Task |
|---|---|---|
| `source.md:18` | engine cron line runs since 2026-12-21 | 1 |
| `source.md:19` | in-chat prompt deleted | 1 |
| `source.md:20` | X-006 met | already recorded |
| `source.md:21` | real wakes handled | 1 |
| `source.md:23-26` | the two limits written as they are | 1 |
| `source.md:38` | record the watcher seeded and running | 1 |
| `source.md:38` | record the inbox source unscanned | 1 |
| `source.md:38` | replace the line-form row's text | 1 |
| `source.md:38` | keep the older dated rows | plan constraints and 1 |
| `source.md:39` | guide keeps the dated record and adds the later fact | 2 |
| `source.md:40` | contract sentence | 3 |
| `source.md:41` | tests | 1, 2, 3 |
| `source.md:46` | no host step | plan constraints |
| `source.md:50` | tests pass, new assertions fail first | 1, 2, 3 |
| `source.md:51` | sync and lint checks | 3 |
| `source.md:5` | stale or wrong text | partly (F1) |

## Checked and sound

- The plan's replacement clause for `src/superclaude/core/WORKER-CONTRACT.md:175` (the sentence there today is the wrong one) against `src/superclaude/cli/coord_watch/changes.py:421` and `:434`.
- Task 1's new rows against the row tests from `tests/engine/test_runbook.py:250`.
- Task 2's five guide lines against a search for "not seeded".

## Changes made by the citation check

One citation was wrong (`source.md:25` for both limits; now `source.md:23-26`). One draft note, that no test reads the runbook's intro paragraph, was false and is removed: tests at `tests/engine/test_runbook.py:240` search the whole file.

## Grounding gaps

The host readings and the coordinator's notes are outside the repository; this review checked the plan's text against them only as `source.md` reports them.
