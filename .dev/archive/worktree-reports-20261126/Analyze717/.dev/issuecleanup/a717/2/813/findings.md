# Findings for issue 813: Issue watcher W5, live firing tests before enabling (two-process lock test and restart test)

Read on 2026-11-24 against master at f2894fc44 (worktree `Analyze717`). Read-only: no GitHub write, no code change. Sources: issues 813, 717 (body, review, "Backlog review, 2026-11-24" comment), 450 (closing comment), 822 (W14), 774, 777; `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md`; the plan files under `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`; this host's watcher state under `~/.local/state/superclaude/issue-watch/` (read-only); the `/sc:analyze` report `/home/coder/workspaces/worktrees/IronClaude/Analyze717/.dev/issuecleanup/a717/2/analyze/analyze-report.md`.

## Relevancy

The precondition "before the poll is enabled" can no longer be met, and most of the intent is already built and observed. A small gap remains.

Already on master:
- The lock test is automatic. `src/superclaude/cli/issue_watch/first_run.py:282-290` (step `lock`): it holds the store lock, runs a second dry-run cycle and requires exit 75 (`LOCK_HELD_EXIT`, `first_run.py:45`). The cycle reports `lock_held` (`cycle.py:728-729`), which `audit.py:54` maps to exit 75, and `_conclude` writes its `cycle` audit line (`cycle.py:1271-1297`). Tests: `tests/issue_watch/test_first_run.py:213`, `:220`.
- The restart test is automatic in simulated form. `first_run.py:292-309` (step `restart`): reload the store, run a second dry run, and require `dispatch.json` to be byte for byte unchanged. Tests: `test_first_run.py:239`, `:256`, `:274`. It does not restart anything, so it cannot show that `state_dir` survives a real restart.
- The owner's own rows replaced the manual tests: `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:44` (R18, "Owner 2026-11-18", status built: the shadow run, lock test and restart test "become one automatic first-run check per repo") and `:54` (R28, built: the check includes "the lock test (a second run while the lock is held exits 75) and the restart test").
- The manual runbook steps still exist as text: `docs/designs/issue-watcher-setup.md:235-246` (8.2 two-process lock test with `flock`) and `:248-257` (8.3 state directory survives a restart). Section 14.1 (`:579-619`) still says no cron entry until they pass, and section 17 (`:701`) says the automatic path replaces them. That contradiction is already filed (#450 closing comment item 2, #774 part A item 6).
- The watcher is live. `crontab -l` on this host shows `* * * * * /usr/bin/flock -n ... superclaude issue-watch run-all ...`; #450 was closed 2026-11-24T13:00Z saying so and saying the manual tests "were replaced by the automatic first-run check".

Live observations on this host (read-only counts from `~/.local/state/superclaude/issue-watch/*/audit.jsonl` and the per-repo `first-run.txt`; UNVERIFIED beyond this host):
- `lock_held`, exit 75, appears once each in the audit logs of Coder, IronOrca and orchestrator-sandbox, so the exit and the audit line have occurred for real.
- Restart: `IronClaude/audit.jsonl` has host `509de1b51957` from 2026-11-23T21:56:04Z to 2026-11-24T19:05:14Z and host `083afe8c7a89` from 2026-11-24T19:07:07Z onward, with `dispatch.json` `created_at` still `2026-11-23T21:57:22Z`. A different hostname means a new container, so the state directory outlived what looks like a workspace restart (inferred from the hostname change; no restart was recorded as a test).
- Caveat on the first-run claim: `IronClaude/first-run.txt` reads `first-run: failed config: worktree_invalid` (written 2026-11-23 21:26), so for the main repo the `lock` and `restart` steps of `first_run` never ran; Coder and IronOrca passed. How the IronClaude config became enabled is UNVERIFIED (#450's closing comment lists the same open question).

What is not built: a real two-process test run on the live host with a recorded result, a real restart test with a recorded result, and the "S17 go/no-go record". SPEC.md:501 names S17 as "live tests, then enable one throwaway repo", with a pass list that is "a proposal, UNVERIFIED"; no such record exists.

## Value

Gives: protects the at-most-once guarantee. If `state_dir` is lost, the watcher forgets earlier launches and could launch the same issue again (runbook `docs/designs/issue-watcher-setup.md:250`, design risk R5). The lock test protects against two overlapping cycles. Both protections exist in code today.

Depends on it: nothing. The #717 review (point 5) calls W5 and W6 "gates before the first live enable"; that gate is passed by events, since the watcher has run for about 23 hours.

Without it: the guarantees rest on `first_run` plus the live observations above. What stays worse is only the real-restart proof on hosts that are not this one. That check is cheaper as W14 (#822: `check-config` flags a `state_dir` on a non-persistent mount) than as a manual test per host.

## Contradictions

- `requirements.md:44` (R18) and `:54` (R28), both built owner decisions: the manual lock and restart tests are replaced by the automatic check. W5 asks for the manual before-enable form. Direct contradiction with an owner decision, unless the owner re-adds the manual test.
- `requirements.md:106-107`: "Switching the watcher on is no longer a manual gate" and "Only the live-test record ... stays an owner check". W5's "result is in the S17 go/no-go record" ties it to a stage that was never run as written.
- `SPEC.md:45` ("The watcher is not switched on before S17") and `:213` (FR-23: `auto_enable` ships false). The watcher is already on, and `auto_enable` has 0 matches in `src/`; `first_run` enables a repo on a pass (`first_run.py:157-175`, `:195-209`). So the SPEC's S17 gate is not how master behaves. PR #729 (merged 2026-11-23) records that the merged watcher (PR #707) is the design; how much of SPEC.md still stands is UNVERIFIED (the #717 review comment says the same).
- `DECISIONS.md:1111-1123` (OA-28a) puts the "switch-on" behind the S17 flip; same divergence.
- `WORKER-CONTRACT.md` has no rule on watcher lock or restart tests. None found there.

## Conflicts with other open issues

- #822 (W14, local-disk check for `state_dir`): related; W14 should land first and covers the persistence facet. The #717 review (point 5) says so.
- #814 (W6, shadow-run acceptance): overlap in intent (both are pre-enable gates that R18 replaced); they should get the same decision.
- #823 (W15, runbook rewrite) and #774 (docs refresh): the runbook sections 8.2, 8.3 and 14.1 are what a W5 decision changes or removes.
- #777 (map the manual pieces and decide what to automate): the manual tests are one of the pieces it would map; W5 pulls the other way (adds a manual step).
- #717: umbrella; its 2026-11-24 comment says W5/W6's "stronger manual gates" should be retained, amended or dropped, and that unchecked boxes "are not a fresh implementation go".
- #442 (live guard observations): no conflict; it concerns governed launches, not this.

## Recommended priority

P3 (Low): the watcher is live, the lock and restart checks exist and were observed, and the remaining value is covered more cheaply by W14.

## Recommended complexity and size

Simple, XS. The procedure is in `docs/designs/issue-watcher-setup.md:235-257`; running it once on the live host and writing the result down is a person's hour, no code. If kept as code (a check that a restart keeps `created_at`), it would be medium, S to M, and is better done as W14.

## Suggested action

Close as no longer relevant: the owner's R18 and R28 replaced the manual lock and restart tests with the automatic first-run check, the "before enabling" condition has passed (watcher live since 2026-11-23), and the persistence need is carried by W14 (#822). Say so on the issue when closing, and note that `IronClaude`'s own first run failed at `config`, so the owner may want to record the live observations above instead (a three-line note in #450 or the runbook). If the owner wants the manual proof anyway, make it a one-time runbook check recorded in W15 (#823), not a new gate.
