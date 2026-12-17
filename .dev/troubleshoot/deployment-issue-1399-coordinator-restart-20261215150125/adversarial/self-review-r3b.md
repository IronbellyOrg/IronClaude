# Self-review of r3, second review (re-review after the repairs), lens self-review (troubleshoot-analyst)

Saved by the orchestrator from the analyst's returned text. The reviewer's own verdict line was **FAIL**, with **no Blocking finding**: one new Medium (N-A) and notes N-B, N-C, N-D, plus two prior items left partly open (N1, N4). Under the grading rule of this session (only blocking findings produce FAIL; Medium findings are repaired but never fail a review), this is a pass with follow-ups; it is recorded as the reviewer wrote it and every item was repaired in r3 in place (see the fix record at the end).

## Prior findings
- M1 resolved (test facts re-read: `tests/skills/test_release_testing_coverage.py:174-197`, `:210-235`; `templates/catalogue.md:15`; `G11-code-quality-audit.md:3,41`; `tests/recommend/test_routing_refresh.py:37`, `:661-662`; `tests/commands/test_routing_plugin_parity.py:41-47`; 41 source commands, 22 mirrored).
- M2 resolved (step 4 defines a live agent; lines `WORKER-CONTRACT.md:447`, `:453`, `:463` match).
- M3 resolved (the proposal's reading, confirmed by the coordinator with the owner).
- M4 resolved (six brief duties of `WORKER-CONTRACT.md:111-120`).
- N1 partly open: the default output path `.dev/handoffs/<log name>.md` and the `--output` flag were not labelled as the proposal's choices.
- N2, N3, N5 resolved.
- N4 partly open: Test plan order still 14, 16, 15; the "L3 open" wording at r3 lines 29 and 37 is r1 history and acceptable.

## New findings
- **N-A (Medium).** A new agent can still end up as a second agent in a worktree after the start: step 4 counts only agents connected at the moment of the start, and Orca restores old saved tabs later (issue-summary.md:31). Agent B is started while old agent A is a saved, unconnected tab; Orca then restores A and the worktree has two agents, which breaks `WORKER-CONTRACT.md:447`. Fix: re-count at each wake after the start as H10 does (`WORKER-CONTRACT.md:459`: "A count of 2 is reported with the terminal handles; nothing is closed automatically"), or run the restart rule only after the restored tabs settle.
- **N-B (Note).** The default handoff output sits under the coordinator's current directory, but the new agent runs in another worktree; the brief must name an absolute path. `.dev/handoffs/` is a location the owner did not name (see N1).
- **N-C (Note).** The catalogue edit is incomplete as described: the G11 row's `paths` cell (`catalogue.md:15`) would need `src/*/commands/handoff.md`; `G11-code-quality-audit.md:5, :13` say "five commands" and become stale. No test forces either.
- **N-D (Note).** Test plan numbering out of order (14, 16, 15).

## Checked / not checked
Checked: r3 in full, the owner's answer, `issue-summary.md`, `self-review-r3.md`, `WORKER-CONTRACT.md:98-123`, `:440-467`, `orca_worktree.py:690-729`, the coverage, routing-refresh and plugin parity tests, the catalogue, the G11 step file, `explain.md:1-12`, command counts. Not checked: no test run; the rest of the G11 step file and `scan_steps` heading rules; Orca's live restore behaviour (when a saved tab reconnects; whether `worker-start` accepts a worktree with saved, unconnected tabs); r2 text left unchanged; every test that globs the commands folder.

## Fix record (orchestrator)
N-A: step 4 and step 6 now require a re-count at each wake after the start (H10 rule, report handles, close nothing), and the Risks bullet "Two agents in one worktree" says what the re-count covers and what it cannot (a tab restored later is reported, not closed). N1 and N-B: the output path and `--output` flag are labelled as choices of the proposal, and step 5 requires an absolute handoff path. N-C: the catalogue bullet names the `paths` cell and the stale "five commands" text. N4 and N-D: Test plan items are in order. A third review was not run: no Blocking finding was open, and the repairs are single-sentence text changes.
