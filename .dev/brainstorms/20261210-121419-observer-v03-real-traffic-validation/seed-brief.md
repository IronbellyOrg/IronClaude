---
topic: "Observer v0.3 real-traffic validation @.dev/issues/1172/issue-summary.md"
domain: code
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-10T12:15:00Z
---

# Seed Brief: observer-v03-real-traffic-validation

Dialogue run without `--interactive`: the questions of the `code` bank (Clarify and Validate batches) were answered from `.dev/issues/1172/issue-summary.md`, its "Decided for this work (iteration 4)" block, and `.dev/issues/1172/analysis/analyze-observe.md`.

## Problem Statement

The observer dashboard (`superclaude observe`, v0.1 plus the merged v0.2 sweep join) has only been checked on synthetic fixtures and one old read of 41 questions. Nobody has shown, on real Orca traffic, how many coordinator questions are sent, read and lost, that a fresh unanswered question survives a read, or that the two #409 criteria hold (tokens, elapsed time, cost and subtotals are not shown as progress; the integration uses confirmed source contracts and marks unsupported coverage). A sweep run once classed all 201 sessions "could not determine", which is unexplained. Issue #1171 cannot tick its carried-over acceptance list until this evidence exists.

## Known Context

- Entry points: `src/superclaude/cli/observe/` (adapter, parse, questions, collector, sweepfile, view, render, commands) and `src/superclaude/cli/sweep/classify.py:593-613` (the "could not determine" source).
- The question read is `orchestration check --all --types question --run <id> --json` (`adapter.py:32`); one read returns at most 100 rows (`questions.py:22`), the store keeps 1,000; no read marker exists (`questions.py:1-12`). The guide discloses burst loss (`docs/user-guide/observer.md:77`).
- PR #586 synthetic burst: 30 of about 415 lost in a 130-message burst; steady 0 of 181. Real rate 2026-11-17: 41 questions over about 66 hours, at most 6 per hour (`.dev/issues/409/bmad/spec-orca-observer/release-gates.md:66`).
- Criterion (a): cost, settled and frozen show as unavailable (`view.py:127-128`, `:1421-1423`; guide line 157, not 138). No token, subtotal or total-spend figure exists under `observe/`.
- Criterion (b): Orca reads are fixed templates (`adapter.py:29-36`); unconfirmed contracts are in `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md`; the dispatch-id join was confirmed 36 of 36 (`.dev/issues/706/v8-runtime-check.md`).
- Decided (iteration 4): the story owner runs the V-8 check and one real sweep in the same session, records both on #706, links #954 for "could not determine"; for burst loss, record "file a fix issue" if bursts lose messages again, with the rule that the fix stores no question text, and tell the owner of #726 and #727.
- Orca is reachable on this host (checked 2026-12-10); the host had an unexplained Orca outage on 2026-12-09, so a live session may be interrupted.
- Analysis: `.dev/issues/1172/analysis/analyze-observe.md`.

## Constraints

- Read-only validation: no write path of the observer is used; no source change is required by the issue (a gap found is fixed or filed).
- No question text is stored by any fix or record (#781 rule: question text stays on screen only); counts and ids only in the record.
- Every GitHub write goes to `IronbellyOrg/IronClaude` only; each high or medium bug becomes its own issue.
- Evidence must be dated and reproducible (commands and counts), and verdicts must name the files checked.
- The #727 gate ("do not build anything from this issue before the owner says go") is not crossed: nothing from #727 is built here; its 1.105 tests are a follow-up or left to #727, said in the done record.
- Sending a fresh question into a Run is an Orca write; it must use a Run created for the test, never a production coordinator's Run.

## Success Criteria

- REQ-1172001: a dated record of the real-traffic run, with counts of questions sent, read and lost, and one fresh question shown before and after a read, linked on #1172.
- REQ-1172002: the burst-loss owner decision recorded (by the iteration-4 rule: "file a fix issue" if bursts lose messages again), with #726 and #727 told.
- REQ-1172003: a written verdict for each of the two criteria naming the files checked; any gap fixed or filed.
- REQ-1172004: each high or medium bug filed and linked; the V-8 check and one real sweep recorded on #706, with #954 linked for "could not determine".

## Open Questions

- Where does the dated record live: an issue comment only, a committed `.dev/issues/1172/` evidence file, or both (the pull request needs something to carry)?
- How is a burst produced on real traffic without writing to a production Run, and is one burst enough to say "bursts lose messages again"?
- Can the agent itself act as "the person" for the live session, or does the fresh-question step need the owner at the screen?
- Is the sweep cron job installed on the owner host (the guide says nothing installs it), and does "one real sweep" mean a scheduled run or a manual `superclaude sweep run`?
- Should the 1.105 follow-up (tests that remove the need for human validation) be filed now or left to #727?
- Does the verdict for the token and subtotal sub-claims read "not applicable" or "met by absence", and is that a gap to file?

## Enrichment Context

Codebase (primary, Augment search; full text `enrichment/codebase-context.md`). Research: skipped (no external framework in the topic).

- `superclaude observe` has `--once`, `--snapshot`, `--questions --run <id>`, `--sweep-dir` (`commands.py:505-561`); live polling is every 15 s; the interactive loop needs a terminal, so an agent without a TTY uses `--once --snapshot` or a PTY.
- The snapshot and exported record never hold question text (`commands.py:509-514`), so evidence built from them meets the #781 rule.
- The only in-product loss signal is `window_full` (a read that returned exactly 100 rows, `questions.py:22,50`); a burst test can count reads that hit it.
- The documented workflow answers questions through the coordinator, never the observer (`docs/user-guide/orchestrator-mode.md:103-108`).
