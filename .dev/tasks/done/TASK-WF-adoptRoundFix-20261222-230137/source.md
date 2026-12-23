# Remediation: Troubleshoot Report for issue 1626 (adoption row has no round, so a second round of the same stage cannot start)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/troubleshoot/bug-issue1626-adopt-create-round-20261222193242/REPORT.md. The full design (C1 to C9, risks, test plan, acceptance table, owner questions) is in /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/troubleshoot/bug-issue1626-adopt-create-round-20261222193242/adversarial/merged-output.md; the plan must read it and carry every C item into tasks.

## Summary

- The adoption row of the issue pipeline is keyed by issue and stage only (`adoption-<issue>-<stage>.json`). `adopt_create` in `src/superclaude/cli/issue_pipeline/approval_record.py` refuses any existing row (`already-started` for state `started`, `uncertain-launch` for `reserved` and `uncertain`), and `ADOPTION_STATES` has no terminal state. A second round of the same stage after a settled first round (issues 821 and 1420) therefore has no supported start. The refusal is also the documented behaviour (step H6 of the coordinator contract), so the code and the contract text change together.
- The design (variant 3 of an adversarial merge, four independent hypothesis cards agree on the shape): round 1 keeps today's file name and 7-key row (a row with no `round` key reads as round 1). Round N at 2 or more is the file `adoption-<issue>-<stage>.r<N>.json` with a `round` key equal to N. A new state `settled` marks a round finished and needs a Dispatch id like `started`. The validity predicate in `_row_is_valid` becomes `(state in ("started", "settled")) == (dispatch is not None) or state == "uncertain"`.
- The troubleshoot status is partial (nothing was run against a fix; the diagnosis rests on code reading, the passing pinned test and the coordinator's report). The plan is built on the coordinator's explicit instruction to continue the chain.
- The pull request must name issue 1626 with `Refs`, never with a closing word, because acceptance criterion 3 is met in two steps (the claim writes a new handoff or new claim files, the coordinator's `adopt-create` writes the round).

## Files

- `src/superclaude/cli/issue_pipeline/approval_record.py`: round files, `settled` state, new private helper `_rounds(directory, issue, stage)`, `adopt_create(directory, issue, stage, now=None, *, round=None)`, `adopt_mark(directory, issue, stage, state, dispatch_id=None, now=None, *, round=None)`, `adopt_show(directory, issue, stage)` keeping its three positional parameters and returning the latest row.
- `src/superclaude/cli/issue_pipeline/cli.py`: `--round` (`click.IntRange(min=1)`, optional) on `adopt-create` and `adopt-mark`; `settled` added to the `--state` choice of `adopt-mark`; results carry a top-level `round`.
- `src/superclaude/cli/issue_pipeline/discover.py`: rule D1 in `_classify` (a private helper that takes the working folder, the issue and the settled row's `created_at`).
- `src/superclaude/core/WORKER-CONTRACT.md`: H4, H6, H9, H10, Completion, Reserve before starting, Closeout, Terminal settlement (see Contract rewrite list).
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md` and `src/superclaude/commands/issue.md`: one pointer sentence, identical in all three copies of the coordinator-handoff paragraph (claim.md line 150, SKILL.md line 161, issue.md line 100).
- Tests: `tests/issue_pipeline/test_approval_record.py`, `test_approval_concurrency.py`, `test_approval_crash.py`, `test_start_fault.py`, `test_discover.py`, `test_pending_list_cli.py`, `test_stage_status.py`; `tests/skills/test_worker_contract.py`, `test_issue_handoff_agreement.py`, `test_issue_protocol.py`.
- Not touched: `handoff.py` (no ERROR_CODES edit), `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `record.py`, `record_create`.

## Design requirements (flattened from merged-output.md C1 to C9)

- C1 round lookup: under the existing `_Guard` lock, one `os.scandir`; match `re.fullmatch(rf"adoption-{issue}-{re.escape(stage)}\.r(?:[2-9]|[1-9][0-9]+)\.json")`; no cap on N. The matched set must be exactly 2 to max, checked by count and minimum (requirement m5). A gap, an orphan, a `.rN` file without the round-1 file, a symlink, a directory, a dangling symlink, a malformed file or any `OSError` from the scan or an `lstat` is `row-invalid`. Names ending `.tmp`, `.r1`, `.r02`, `.bak` are ignored. No row means no round-1 file and no `.rN` file.
- C2 scope cuts: no revoke-on-settle, no `round` field on the `adopted` row of discover, no `record_create` guard, no `handoff.py` edit, no round cap. Residual: round 2 with an identical plan hash reuses round 1's approval row.
- C3 signatures and defaults: default `adopt_create` with no row creates round 1; a latest row not `settled` refuses with today's words; a `settled` latest row creates latest+1. Explicit `round=N`: `type(round) is int` else `bad-round`; if row N exists refuse by its state; N below 1 or above latest+1 gives `bad-round` (with no row anything but 1 gives `bad-round`); a latest row not `settled` gives `round-unsettled`; otherwise create round N. `bad-round` and `round-unsettled` are refusal words of `approval_record` only. Results of `adopt_create` and `adopt_mark` carry a top-level `round`. `adopt_mark` targets the latest round unless `round` is given. The word for an explicit round beyond the latest, and `row-invalid` for a file that vanished, must be pinned by tests (m7).
- C4 row shape: round-1 file has no `round` key (a `round` key there, including 1, is `row-invalid`); a round N file carries `round == N` with `type(row["round"]) is int`. The exact-key check accepts `_ADOPTION_KEYS` for round 1 and `_ADOPTION_KEYS | {"round"}` for a `.rN` file, so `_read_row` and `_row_is_valid` take the file's round. Settle transition: `adopt_mark(..., state="settled", dispatch_id=<id>)` moves `started` with the same id to `settled` (result `marked`); `settled` with the same id returns `{"result": "already"}` and writes nothing; a different id gives `bad-dispatch-id`; `reserved` and `uncertain` give `bad-move`; no row gives `no-row`. The legal-move table gains `("started", "settled")`, and the `already` branch runs first.
- C5 settle order: H10 runs `adopt-mark --state settled` before `handoff-mark --to settled`.
- C6 discover rule D1: in `_classify`, when the row state is `settled` and both claim files (`issue-summary.md`, `next-steps.md`, through `claim_file`) have `os.lstat(path).st_mtime_ns` strictly greater than `(calendar.timegm(time.strptime(row["created_at"], "%Y-%m-%dT%H:%M:%SZ")) + 1) * 10**9`, return `unadopted` with `ready: true` and the existing field set; otherwise return the existing `adopted` row. An `OSError` on the lstat leaves it `adopted`. Do not use `claimed_at`. Do not use `datetime.replace` (forbidden name in the AST test at `tests/issue_pipeline/test_discover.py` lines 622 to 641). `_classify` stays read-only with no lock and no write; document `lstat` mtimes in the module docstring. A bad date in a row and the one-clock assumption must be handled and tested (m6).
- C7 closed words: add `settled` to `VOCAB` in `tests/issue_pipeline/test_stage_status.py`; `_row_facts` is unchanged; no other output change.
- C8 contract rewrite list (edit under `src/superclaude/` after re-reading the real lines; installed paths only, never a `src/superclaude/...` path inside the contract text): H4 counts only a not-yet-`settled` adoption row (no `adopt-create` text in H4); H6 replaces "keyed by issue and stage only and nothing retires it ... (this feature does not change that key)" with the round rule, reports `round-unsettled` and `bad-round` to a person, and adds the retry-once after a settle when `adopt-create` returns `already-started` for a new handoff whose earlier handoff is `settled` and whose Dispatch `worker-list` shows finished (also handle the stall when H4 diverts the retry, m4); H9 gets "or `settled`" beside `started` (m3); H10 settles the adoption row first and the handoff second after a `worker-list` read, `marked` or `already` is done, `bad-move` or `bad-dispatch-id` goes to a person; Reserve names the round and a new round at level `none` needs no live agent; the one-line Completion bullet gains the level-`none` settle step for every outcome, with no grant row, after the completion read and a `worker-list` read, and the next bullet stays `- **Post-merge finish.**`; Closeout and Terminal settlement use the run-note Dispatch id for an earlier round and keep the pinned phrase "The Dispatch ids are those of the adoption row and its `by-dispatch` pointer, never the wake loop over open handoffs" (m2); a precondition sentence says `adopt-create` runs only for a claim `pending-list` lists as `unadopted` with `ready` true in this wake, or for a handoff that is not `settled`; also state where the coordinator reads the Dispatch id after a restart and the `no-row` result (m8), the "worktree gone" settle trigger (m9), and use plain words in the owner questions and the Completion bullet (m10).
- C9 pointer sentences: the same one sentence at the end of the coordinator-handoff paragraph in `refs/claim.md` (line 150, after the pinned sentence), `SKILL.md` (line 161) and `commands/issue.md` (line 100); the test that requires the three copies to match must stay green (m1). Sentence content: a later claim of the same issue and stage, after the earlier round is settled, writes new claim files (level `none`) or a new handoff record, and the coordinator's `adopt-create` opens the next round; the claim itself runs no `adopt-create`.

## Acceptance

- `uv run pytest tests/issue_pipeline tests/skills -q` passes after the change, with the new tests written first and shown failing before the change and passing after it (these runs are the witnesses for the hardening closure rows below).
- The pinned test `tests/issue_pipeline/test_approval_record.py` (the `already-started` assertion near line 164) stays green: a second start of the same round is still refused `already-started`.
- New tests cover: round 2 after `started` then `settled` (file `adoption-5-plan.r2.json`, `row["round"] == 2`); the same round twice; an explicit round while the earlier one is unsettled is refused; `bad-round` for 0, -1, True, "2", a gap, and 2 with no row; a legacy row reads as round 1 and a `round` key in a round-1 file is `row-invalid`; gaps, orphans, directories, dangling symlinks and damaged round files are `row-invalid` and write no r3; settle needs the matching id, a repeat returns `already` and writes nothing, reserved and uncertain give `bad-move`, no row gives `no-row`; six forked default creators after r1 is `settled` give exactly one `created`; two concurrent round-2 creators give one `created` and one `lock-held`; a crash after the round-2 reserve gives `uncertain-launch` and never a round 3; exact file counts (the two tests that count `adoption-*.json` files stay at 1 for round 1 and count 2 for round 2); rule D1 cases with `os.utime` (both files newer gives `unadopted` with `ready: true`; one new and one old stays `adopted`; both older stays `adopted`; exactly `created_at + 1s` stays `adopted`; a second lstat `OSError` stays `adopted`); the pinned `adopted` row and key set are unchanged; the AST test stays green; the criterion-3 path through the CLI runner; `record_create` still works against a `settled` latest row; a repeated default `adopt-create` on a `settled` pair opens the next round (documented behaviour); contract-text pins for H4, H6, H9, H10, Completion, Reserve, Closeout and Terminal settlement.
- `make sync-dev` then `make verify-sync` pass; no `.claude/` file is staged.
- `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` shows no new hit inside installed primitives.
- The change is limited to the files listed under Files.
- No new lint or type errors are introduced (`make lint`).
- Plan requirements carried from the last review (self-review-4.md, all minor): m1 third claim-paragraph copy, m2 Terminal settlement phrase pin, m3 H9, m4 stall when H4 diverts the H6 retry, m5 round check by count and minimum, m6 bad date and one-clock assumption of D1, m7 explicit round beyond the latest and a vanished file, m8 Dispatch id after a restart and the `no-row` result, m9 "worktree gone" settle trigger, m10 plain words in the owner questions.

## Closure tasks (pipeline hardening rows HC1 and HC5)

- HC1 runtime-entrypoint: replay the real command group over real files in a temporary approvals folder (never the live records under `~/.local/state/superclaude/issue-pipeline`): run `adopt-create` for round 1, `adopt-mark` to `started` and to `settled`, then `adopt-create` for round 2 through the CLI runner in the tests; save the failing-before and passing-after pytest outputs under `.dev/issues/1626/`.
- HC5 off-path review: after the change is built, run an independent review of the built diff (a fresh `/sc:reflect --mode post` or equivalent reviewer that did not write the change) and record its verdict; record any waiver explicitly rather than silently.

## Review Feedback

None on this pass.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/troubleshoot/bug-issue1626-adopt-create-round-20261222193242/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/troubleshoot/bug-issue1626-adopt-create-round-20261222193242/audit.log
- Merged design: /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/troubleshoot/bug-issue1626-adopt-create-round-20261222193242/adversarial/merged-output.md
- Last review (minor findings m1 to m11): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/troubleshoot/bug-issue1626-adopt-create-round-20261222193242/self-review-4.md
- Impact warning: /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/troubleshoot/bug-issue1626-adopt-create-round-20261222193242/impact/impact.md
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/troubleshoot/bug-issue1626-adopt-create-round-20261222193242/tier2-quality-engineer-hypothesis.md
- Issue text and summary: /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/issues/1626/issue-summary.md

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked or advisory closure.)


## Revision 1: findings of the review of the first plan that the new plan must fix

The first plan for this source (package TASK-WF-remediationSourc-20261222-212359) was reviewed by `/sc:reflect --mode pre` at Tier 2 (report `.dev/reflect/pre-remediationsourc-20261222212724/REPORT.md`, verdict FAIL, 2 blocking, 13 medium, 11 note findings). The route is regenerate (13 medium findings). The new plan keeps every requirement above and must not repeat the defects below. Each bullet names the finding id and the plan edit it asks for.

### Blocking findings to fix

- M-1: the last acceptance sequence of the task that adds the second-round and criterion-3 tests must not expect `already-started` for a second `adopt-create` of a freshly created round 2. A new round is `reserved`, so an immediate repeat is refused `uncertain-launch`; only after `adopt-mark --state started` with a Dispatch id is a further `adopt-create` refused `already-started` (the code gives `already-started` only for a `started` row, `approval_record.py:249-253`; the existing pin does the same, `tests/issue_pipeline/test_start_fault.py:139,168-170`). State both expectations.
- R1-1: the task that adds the settle transition and the round argument to `adopt_mark` must state the refusal for an explicit `round` that is not an int, is below 1, or is above the latest: `bad-round`, with no row at all `no-row` as today, and state the check order (round type, then no-row, then beyond the latest). The task that adds `--round` to the CLI verbs must pin `adopt-mark --round 3` with only round 1 present exiting `refused:bad-round`, and `--round 0` as a usage error.

### Medium findings to fix

- M-2 and R1-8: do not ask for a red log where none can exist. Make the second-round and criterion-3 tests task green-only. State once, in the constraints, the list of green-only guard tasks (the concurrency, crash, stage-status vocabulary, second-round and pending-list test tasks) with the reason that the code they exercise exists when they run and that a base-tree run fails at setup, not at the behaviour. Name the red and green logs of the CLI task as the runtime-entrypoint witness (before it, `--state settled` is not a legal choice, `cli.py:130`, and `adopt-create` takes no `--round`, `cli.py:117-123`). Give every green-only task the exemption sentence.
- R1-2: the runtime-entrypoint closure row asks for the failing-before and passing-after outputs under `.dev/issues/1626/`. The CLI task copies its red and green logs there and an acceptance bullet checks both files exist. Only the CLI task is called the runtime-entrypoint replay.
- M-3: the repeat-settle check must call `adopt_mark` again with a later `now` and assert that inode, `st_mtime_ns` and bytes are unchanged (`_now()` is second-resolution, `approval_record.py:57-58`, and writes go through temp file plus `os.replace`, `src/superclaude/cli/swarm/atomic.py:22-32`). Every damaged-history case asserts that the folder listing (`sorted(os.listdir(d))`) is unchanged: no next-round file and no stray file.
- R1-3: the contract task that rewrites H4 also rewrites the H4 sentence that restates the settlement ("that is `handoff-mark --to settled` when `complete` ran or the worktree is gone") to "`adopt-mark --state settled`, then `handoff-mark --to settled`", or drops the restatement and keeps only the pointer to H10, and adds a pin. H4 must still hold no `adopt-create` text (`tests/skills/test_issue_handoff_agreement.py:105-108`).
- R1-4: the two-creator test must either hold the `FileStore` lock in the test process while one creator runs (`lock-held` is then certain) or accept `lock-held` or `uncertain-launch` for the loser; the six-creator case asserts "any closed refusal" for the five losers.
- R1-5 and M-14: tasks that test `.rN` files must say which entry point they call (the private helpers `_read_row` with a round argument and `_rounds` directly, or `adopt_show` once `_rounds` is wired in). The `plan.r2` bad-stage case already passes today (`_STAGE`, `approval_record.py:39`) and is not a red case. The vanished-file pin (a round file that disappears between the scan and the read gives `row-invalid`, `_read_row` returns `None` for a missing file, `approval_record.py:211-213`) is an acceptance bullet of the task that builds `_rounds`.
- R1-6: the precondition sentence (`adopt-create` runs only for a claim `pending-list` lists as `unadopted` with `ready` true in this wake, or for a handoff that is not `settled`) goes into H6 and also into the level-`none` adopt duty (line 451) or the Reserve edit, with a pin.
- R1-7: the discover task adds an acceptance bullet with `os.utime` (both claim files newer than `created_at + 1s` read `unadopted`) and the discover module docstring states the one-clock limit and its failure direction: a coordinator clock behind the filesystem clock makes original claim files read as a later claim.
- M-4: order the tasks so each test can build what it needs through public helpers. Put the settle transition of `adopt_mark` before the task that opens a second round, so tests settle round 1 through `adopt_mark`; tests that need a `settled` row earlier use a hand-written row written with `_write_row` (`approval_record.py:225`) and the task that introduces the helper names it. The discover task depends on every task whose helper its tests use.
- M-5: the `adopt_mark` task names both guards that must change: the early state check that rejects any state outside `started` and `uncertain` with `bad-move` (`approval_record.py:279-280`) and the Dispatch id shape check that runs only for `started` (`:281-282`), besides the legal-move table; it states the precedence of `bad-dispatch-id` and `bad-move` for a settle on a `reserved` row.
- M-6: building the second handoff record in the second-round test needs a different `claim.started_at` (the handoff id hashes it, `handoff.py:113-118,208`) and the first record must walk the whole chain to `settled` (`start-reserved`, `coordinator-agent-started`, `cleaned-up`, `settled`, `handoff.py:449-454,487-488`); a second `create` with the same fields returns `already` (`:432-433`) and is refused `handoff-open` while an older record is open (`:434-435`). The existing helper `_reach_lost_reply` stops at `start-reserved` (`test_start_fault.py:66-90`). The task says so.
- M-7: the contract task for H10 and Completion names where the coordinator reads the row's exact Dispatch id after a restart at level `none`: the run note, else the `worker-list` rows of the issue's worktree with "exactly one row, or a person decides" (no verb prints the id, the `adopted` row has no id field, and the `by-dispatch` pointer is under the handoff folder, which level `none` does not write).
- M-8: the H6 task states what the coordinator does when H4 diverts the retry (an old worker terminal still open in the worktree is a foreign agent, `WORKER-CONTRACT.md:460`) and adds an acceptance pin for that sentence.

### Note findings to fold in

- Docstrings: the module and `adopt_create` docstrings that say the row is keyed (issue, stage) mention the round (R1-10); "settle an uncertain row" at `WORKER-CONTRACT.md:453` and `approval_record.py:9-10` is reworded to "resolve", keeping the pinned phrase at `tests/skills/test_issue_protocol.py:1478` (M-11).
- The new round parameter on `_read_row` and `_row_is_valid` is keyword-only with a default, and approval callers are unchanged (M-9); a missing approvals folder still gives `no-row` although `FileNotFoundError` is an `OSError` (M-10).
- The `pending-list` test uses `--all` to see adopted rows (R1-11); the stale `--dispatch-id` help text and command docstring (`cli.py:131,135`) are updated with the CLI task (M-15).
- Contract pins to keep: `tests/skills/test_worker_contract.py:791-792` and `:6625-6650`, `tests/skills/test_issue_handoff_agreement.py:44-56` and `:106-108` (M-12); run the full `tests/skills` folder at the last contract task (M-13). Optionally add the `--round` guard sentence to H9 (R1-9).
- No check that every earlier round is settled is added (M-16): that state is unreachable without a hand edit.

### Constraints that stay

- Run pytest on whole folders with `-k` filters only: a launch guard refuses any command line that names the approval-record module file.
- Every test uses a temporary folder; never touch the live records under `~/.local/state/superclaude/issue-pipeline`.
- The pull request names issue 1626 with `Refs` only.

## Revision 2

- Replaces package: TASK-WF-adoptRoundFix-20261222-220946 (archived under .dev/tasks/archive/TASK-WF-adoptRoundFix-20261222-220946/)
- Review report: .dev/reflect/pre-adoptroundfix-20261222221155/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-adoptRoundFix-20261222-225708 (archived under .dev/tasks/archive/TASK-WF-adoptRoundFix-20261222-225708/)
- Review report: .dev/reflect/re-adoptroundfix-20261222230100/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
