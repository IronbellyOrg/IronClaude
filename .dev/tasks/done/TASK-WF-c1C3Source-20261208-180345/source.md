# Source: the two paid-rerun findings C1 and C3 (issue 1142, second follow-up)

Branch: `ironbelly/issue-1142-c1c3`, from `origin/integration` (which holds PR 1245). Issue 1142 stays open; no new issue. The coordinator (COORD-IronClaude) asked for a plan with the question first for each finding: is it a harness bug, a product bug in the relay, or a wrong expectation?

## 1. The question first, with the evidence

The paid rerun of 2026-12-08 (PR 1245; report `.dev/tasks/done/TASK-WF-briefFixSource-20261208-155926/artifacts/rerun-report.md`) gave C0 PASS, C1 FAIL, C2 PASS, C3 FAIL, C4 to C6 skipped. The coordinator never opened a question menu and the relay message reached it (155 s in C1, 112 s in C2).

**C3** (`tests/paid/test_terminal_asks_real.py`, `c3_pass_clean`): the relay pass summary said `scan: coverage-unknown`; the check requires `complete`.

**C1** (same file, the C1 case): after the real answer "Use format A." and one relay pass 60 s later, the ledger row read `pending`, not `reply_observed`.

**Verdict, one cause for both.** C1 is not a separate defect. `store.observe` closes a pending row only when the scan is complete: `src/superclaude/cli/asks/store.py:135-145` (`if coverage_complete:` then `row["resolution"] = "reply_observed"`), and `_scan` passes `complete = not coverage_unknown(payload)` (`src/superclaude/cli/asks/relay.py`, function `_scan`). The summary of `send` says `coverage-unknown` when that flag is false (`relay.py:232`). So both findings are the same fact: in the paid environment the sweep's `ask_coverage.complete` is not `True`. UNVERIFIED for C1 itself: the harness did not save C1's pass summary, so that C1's pass was `coverage-unknown` is inferred from this mechanism, from C3's summary and from C0's sender summary (`scan: coverage-unknown`, `.dev/tasks/done/TASK-WF-briefFixSource-20261208-155926/artifacts/evidence/C0.json`).

**Why the coverage is unknown (measured).**

- The sweep marks a transcript row `ask_coverage_unknown` when its tail is cut and holds no human reply: `src/superclaude/cli/sweep/probes.py`, `_tail_from_bytes` (`ask_coverage_unknown=readable and not complete and not saw_reply`). The tail is the last `TRANSCRIPT_TAIL = 256 * 1024` bytes (`probes.py:114`, read in `_transcript`, `probes.py:972-980`); a larger file is cut and `tail_complete` is False.
- Every session transcript of the paid run is 1.28 to 1.44 MB with 41 lines or fewer (`.dev/tasks/done/TASK-WF-briefFixSource-20261208-155926/artifacts/evidence/transcripts/*.jsonl`). In the coordinator transcript `635d1a94-daa2-4147-ba50-c1790dacc5ee.jsonl`, one `attachment` record of type `instructions` is 685,827 bytes, one `api-request-blob` record is 345,265 bytes and a `prompt_snapshot` attachment is 143,769 bytes; the whole conversation is a few KB. The last 256 KiB hold no human record (`tail -c 262144 ... | grep -c '"type":"user"'` gives 0), so every such session is "cut, no human reply seen" and its row is unknown. Only a session whose human reply sits in the tail (the C1 worker, 2 user records in its tail) escapes. One unknown row makes the whole scan `complete: false`.
- The same shape shows on this host: one read-only `superclaude sweep run` (86 s, near its 90 s budget) gave `ask_coverage.complete: false`, 73 of 151 transcript rows unknown, `unscanned_sources: []` (probe output kept at `.dev/sweeps/probe-1142-c1c3/`, ignored by git). That probe is host-wide, not the paid environment; it shows the mechanism, not the paid numbers.

**Classification.**

- Not a coordinator or brief problem (fixed by PR 1245).
- Not a wrong expectation: C3's demand for `complete` is the product's own contract (an ask is closed only after a complete scan, `store.py:94-98`), so accepting `coverage-unknown` in C3 would hide exactly the miss the check exists to catch.
- Not a harness bug in how the suite drives the relay (the suite cannot shrink the transcripts: the 686 KB `instructions` record is written by Claude Code from the project's instruction files).
- It is a **product bug** in the sweep's cut-tail rule: the 256 KiB window is a value "proposed (DESIGN 17 open item 19)" (`probes.py:114`; `docs/designs/orchestrator-mode.md:1016`, `docs/user-guide/commands.md:634` calls it a proposed value), never validated against current Claude Code transcripts, where fixed non-conversation records exceed it. A short session therefore can never be certified.
- The harness has a smaller, real gap: it keeps no relay pass summary and no reason, so the cause above had to be rebuilt by hand from a sweep probe and the transcripts.

## 2. Requirements

R1. **Prove the cause with a free test (no model call).** A fixture transcript shaped like the evidence (first an `attachment` record of type `instructions` larger than the current window, then a few small conversation records with one human record before the cut and no later human record) must read as `ask_coverage_unknown` today, and `tail_complete is False`. This fixture is the regression test of R2 (it fails before the fix, passes after).

R2. **Product fix, the smallest that makes the fixture known and bounds the cost.** Raise the window so a transcript of up to 4 MiB is read whole and reads as `tail_complete True` (so nothing is hidden and `ask_coverage_unknown` is False, as for a file under the old window); a file over the window is cut exactly as before (same rule, same first-partial-line drop). Change `TRANSCRIPT_TAIL` in `src/superclaude/cli/sweep/probes.py` and update every place that states or pins the 256 KiB value: the tests found by re-grep (`tests/sweep/test_probes_allowlist.py` where `TRANSCRIPT_TAIL == 256 * KIB` is pinned and the `over_256k` test, `tests/sweep/test_asks.py` around the cut-tail tests), the comment in `src/superclaude/cli/sweep/models.py` (about "256 KiB"), and `docs/user-guide/commands.md` (the size-limits line). No other sweep rule changes.

R3. **Cost and side effects are bounded (measured, not assumed).** Record the wall time of one read-only `superclaude sweep run` on this host before the change (86 s was measured with the old window; its summary counts were 1 waiting on a person, 1 finished, 674 could not determine, total 676) and after it, and the count of `unknown_rows`; the run must stay inside the sweep's own 90 s budget (`probes.py` `Budget`). A bigger window has a second effect that R3 also reports: a transcript between 256 KiB and the new window now has `tail_complete` True, so the dispatch-to-transcript join of `src/superclaude/cli/sweep/classify.py` (`_join_path_b`, the `if not tail.tail_complete or first is None` test) sees its true first record time instead of "tail only". That is the join working as designed on more rows; the summary counts after the change are reported next to the counts before, and any change in classification is described, not hidden. UNVERIFIED: whether a 4 MiB window keeps it inside; if it does not, the task reports the numbers and picks the largest window that does (not above 4 MiB) rather than leaving the budget exceeded.

R4. **The next failure explains itself.** (a) `superclaude asks relay --send` summary (`src/superclaude/cli/asks/relay.py`, `send`): when the scan is `coverage-unknown` and the payload carries `ask_coverage.unknown_rows`, add the key `unknown_rows` (the count). The keys `scan`, `relayed`, `failed`, `skipped` and their values are unchanged, and `parse_relay_summary` in `tests/paid/harness.py` still accepts the summary. (b) In the paid suite (`tests/paid/`), every relay pass summary the harness reads (`Suite.relay_pass_summary`, the C0 sender summary, the C1 and C3 passes) is saved in the case notes, and the C1 and C3 assertion messages name the scan value and the unknown-row count.

R5. **One gated paid run (needs the coordinator's go).** After R1 to R4 pass their free gates, run `tests/paid/test_terminal_asks_real.py` once (C0 to C6, repo default caps of `tests/paid/budget.py`: 25 USD, 600 calls; expected about 10 to 20 USD), report the cost and each case honestly, including failures; do not repeat it to chase a green. Expected after the fix: the scan is `complete` and C1 reaches `reply_observed`; this is UNVERIFIED until the run.

R6. **Pull request.** Branch `ironbelly/issue-1142-c1c3`, opened with `/sc:pr-submit --monitor 3` into `integration` on IronbellyOrg/IronClaude after the run; the commit also holds the untracked evidence folders `.dev/issues/1142/` and `.dev/reflect/pre-briefFixSource-20261208152948/` (plus this plan's own review output); `.dev/tasks` is staged; nothing under `.claude/`; no merge, no issue close, no tag.

## 3. Constraints and open points

- Scope: `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/models.py` (comment), `src/superclaude/cli/asks/relay.py` (one additive key), `tests/sweep/`, `tests/paid/`, tests of the relay summary, `docs/user-guide/commands.md`, and this package. Not `.claude/`; not `src/superclaude/core/WORKER-CONTRACT.md` (its S14 rule, "a cut tail is known only when a person's reply is in it", is unchanged).
- This changes a documented product limit (the "proposed" 256 KiB window), so the owner may prefer another design; the plan is reviewed first and implemented only on the coordinator's go.
- Found, not fixed here, recorded for the owner: coverage is wider than the asks the relay keeps (the relay keeps asks of its own project only, `own_project_asks`, but `ask_coverage.complete` counts every transcript row the sweep read: its scope listed 20 worktrees and 151 transcript rows in the probe), so on a busy host any other session over the window without a recent human reply can still make a scan `coverage-unknown`. UNVERIFIED whether that also hits a real coordinator; the paid suite is not affected by it because its isolated HOME holds only the suite's own sessions. A narrower coverage rule is a separate decision.
- A 4 MiB window raises the bytes read per sweep; R3 measures it.
- Free gates before any spend: `uv run pytest tests/sweep tests/paid -q`, the relay tests under `tests/`, `make lint`, `uv run ruff format --check src/ tests/`, `make test` (a stale gitignored `.claude/` copy can fail `tests/cli/test_verify_sync_hooks.py`; `make sync-dev` repairs that and stages nothing).
- Tests to change are named, never given by line number, because earlier tasks move the lines; re-grep before editing.

## Revision 1

- Replaces package: TASK-WF-c1C3Source-20261208-174549 (archived under .dev/tasks/archive/TASK-WF-c1C3Source-20261208-174549/)
- Review report: .dev/reflect/pre-c1C3Source-20261208175001/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
