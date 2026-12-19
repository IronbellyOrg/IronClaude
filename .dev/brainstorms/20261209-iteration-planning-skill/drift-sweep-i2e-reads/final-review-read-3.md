sha256 of the file the reader was given: 6137ab3fc58d378000c41c680bf56eacc2e3288b80b0ca320589d8b84bbaf695
reader prompt: ./artifacts/reader-prompts/final-review-read-3.md

Read finished. I found no A-level disagreements and one O-level omission, which is minor. Everything the text names agrees with the code except what is listed below. Nothing was edited or run.

## Disagreements (A and O)

**O-1 (low weight, not COMPLETE-CLAIMING): the baseline compare at the wave start is conditional.**
- Text: "When it records the wave's start … it compares the installed skill's scripts, data and templates, the agent copy, the guard script and the config file with the run's recorded baseline; a difference stops the whole run…"
- Code: `state.check_install` returns without comparing when `state.json` holds no `install` baseline (`lib/state.py:689-691`). `workers.start_wave` also skips the compare when the wave already has a start record (`lib/workers.py:253-255`).
- On the normal path a baseline already exists, because waves 2, 3 and 4 start workers first. The compare is therefore skipped only for the first-ever worker wave start of a run.
- I did not verify whether a run can reach wave 4 or 9 without an earlier worker start. The text's phrase "the run's recorded baseline" presupposes one.

## Notes (N)

**N-1: "started" means a row state, not that an agent has begun work.**
- Text: "A round stub a worker started is refused with `E-ITER-OVERWRITE-REFUSED` unless `--rebuild` is given", and "(`--rebuild` is needed when a worker started the stub)".
- Code: `state.worker_started` tests for a `workers.tsv` row in state `started` or `filled` (`lib/state.py:640-647`). `register_worker` writes that `started` row at registration, before any agent runs (`lib/workers.py:419-429`).
- So a second `prepare qa` of the same round needs `--rebuild` as soon as the first one has registered its reviewer, unless that row was abandoned or replaced. A reader who takes "started" to mean "the agent ran" could be surprised.

**N-2: `check_finding` returns after its first id problem.**
- Text: the list of refusals in item 4.
- Code: a bad or duplicate id returns at once (`lib/review.py:107-113`), so that finding's other checks do not run. This is fine for a refusal list, but the text reads as if every problem is reported.

**N-3: whitespace-only claims.**
- Text: "a claim that is empty or longer than the claim length".
- Code: a non-string or whitespace-only claim is also refused (`lib/review.py:126-131`). The error message says "one line", but no newline test exists. The text matches the code here.

## What held (compared and found equal)

**Opening, plan staleness and `prepare qa` (lines 3-7)**
- Wave numbers 4 for `links` and 9 for `plan` (`lib/qa.py:26`).
- The plan staleness test (`lib/qa.py:62-81`):
  - no ok `plan-writes` receipt;
  - `apply-plan.tsv` missing or hand-edited;
  - a changed input;
  - no live read, or the newest read is not the one `plan-writes` read.
- `plan-writes` inputs are exactly `plan/map.json`, `rulings.tsv` and the newest `live/*.json` (`iterplan.py:1836-1840`).
- Order inside `prepare qa` (`iterplan.py:1896-1966`): cap check, then plan stale, then candidate parts, then preflight, then overwrite check, then live reads, candidate, fixmap, stub, prompt, reset, start wave, register.
- `links` candidate refusals: no reports, a report not `Status: complete`, or `plan/link-dependencies.tsv` missing. All are exit 1 (`lib/qa.py:156-180`). A plan with `PLAN.md` missing is exit 1 (`lib/qa.py:146-155`).
- The preflight failure is `E-ITER-WORKER-STALLED`, exit 4.
- The hash set compared against the baseline: scripts, data, templates, agent, guard, config (`lib/state.py:663-678`). A difference writes `stopped`, and every later verb refuses through `hold` and `refuse_if_stopped` (`lib/state.py:179-192`).
- The fixmap is written from round 2 only. It has one `applied` line per open or regressed row whose `<target>:L<n>` appears in the source of an effective ruling (`lib/qa.py:191-210`, `lib/rulings.py:82-101`).
- The result line holds `ledger` and `round`.
- The cap check uses the ledger's `cap_reviews` (default 3) and the `ESCALATE` decision, and exits 5.

**Replacement and stall rules (line 9)**
- The `prepare qa` reset rule: any wave row triggers `reset_wave`, which abandons started and filled rows and drops the start record (`lib/workers.py:619-633`).
- The stall at registration when a `replaced` row exists (`lib/workers.py:371-374`), after the files are rewritten.
- The `--end-check` stall only when a `replaced` row exists (`lib/workers.py:589-596`), otherwise exit 1.
- The whole-wave exit 4 causes: no start record, install difference, foreign or new files.
- `check qa` stalls when two or more worker ids have ever held the stub, in any state (`iterplan.py:2055-2060`).
- Link slice workers are wave 4 rows (`iterplan.py:1283`, `1353-1357`).
- Take-over gives `abandoned` rows, not `replaced`, so it does not use up the one replacement on the cards path. `failed_jobs_stall` is the only `replaced` test.

**`check qa` and `review.py` (line 10)**
- Exit 1 for no round, a missing stub or candidate, or a changed loop hash.
- Every refusal reason in the list matches `lib/review.py:38-222`:
  - fill marker;
  - heading at levels 1-6, case-insensitive;
  - findings block missing or not closed;
  - JSON line problems;
  - id regex, at most 16 characters;
  - duplicate id;
  - severity, `blocking` type, category;
  - non-blocking strict category;
  - claim at most 300;
  - anchor and `anchor2` of 12-200 characters, one line, found in the candidate;
  - `prior` rules, including the span-overlap rule;
  - candidate hash, and plan hash for `plan` only;
  - first-line status.
- Only a passing report is flipped (`iterplan.py:2073-2081`).

**Merge, verdict and review rules (lines 11-15)**
- The `merge` and `ledger revise`, `defer` and `verdict` options match `cli/review/merge_cmd.py` and `cli/review/ledger_cmd.py`. The exit mapping 0, 10 and 11 is by decision.
- The strictest-category rules match `lib/review.py:233-264`:
  - the `unreadable` cases;
  - a row with no members;
  - the ledger keeping the first member's category (`cli/review/ledger.py:221`).
- `loop_state` matches the PASS rules: blocked, stale, deferred rows, and `accepted-at-cap` never shown as PASS (`lib/review.py:294-335`).
- The `loop_hash` inputs match the text (`lib/qa.py:89-99`, `lib/state.py:296-317`). Rulings are not in the hash.

**Cap wait (line 19)**
- The `DECISION NEEDED` line, and open meaning `open`, `regressed` or `resolved_check` (`lib/qa.py:111-139`, `cli/review/ledger.py:369`).
- The order of checks in `brief` (`iterplan.py:2123-2164`) and in `_approve` (`iterplan.py:2242-2308`).
- `refuse_while_blocking` names rows as `<target>:<lid> (<category>, <status>)`, covers both targets, and counts `deferred` as unresolved.
- `acceptance_problems` refusal conditions, and that they come before `refuse_while_blocking` (`lib/review.py:365-386`).
- `brief` lists only `plan:` rows (`lib/brief.py:272-281`).
- The `escalate` branch needs all open Decision rows named and at least one to exist. The `pass` and `accepted-at-cap` states need no token.
- The stale test applies only to a PASS review.
- The plan-code checks are in `ruling approve` only.
- `ledger defer` has no category check (`cli/review/ledger.py:385-395`).
- `refuse_while_blocking` is called in `brief`, `ruling approve` and `apply --approved` (`lib/apply.py:85`).

**Ends when (line 23)**
- Wave 4 follows `ends_4` and wave 9 follows `ends_9` through `ledger_gate`, as stated (`lib/state.py:809-847`). `ledger_gate` does not read approvals.

## Not verified

- Cross-references to `refs/cards.md`, `refs/approve.md` and `refs/links.md`. I did not read them, per the brief.
- `panel.py` and `panel_cmd.py`: read as part of the listing, but no sentence of the text depends on them.
- `findings.py`: only the first 200 lines. The engine's block parser is not what `check qa` uses, so no sentence depends on it.
- `tables.py` and `keys.py`: not opened. No sentence names behaviour in them.
- The "G5 and G10" gate names: confirmed only in the `ledger_gate` docstring (`lib/review.py:324`).
- The `emit` line format: only `iterplan.py:221-227` read. I did not check that `ledger=<path>` is the exact printed form.
- `cards.fill_prompt`, the `qa-report.md` template and the `data/qa-reads.json` contents, which the text does not describe.

Files are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/`. The text is `skills/sc-iteration-plan-protocol/refs/review.md`.