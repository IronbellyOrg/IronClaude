# Merge Log

## Metadata

- Base: Variant 3 (root-cause-analyst fix proposal), `/home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/adversarial/adversarial/variant-3-original.md` (not edited).
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/adversarial/adversarial/refactor-plan.md` (CH-01 to CH-10, NM-01 to NM-07).
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/adversarial/merged-output.md`
- Executor: merge-executor.
- Changes applied: 10 of 10 (CH-01 to CH-10). Failed: 0. Skipped: 0. Changes not made per plan: NM-01 to NM-07 (none of them applied).
- Status: complete, post-merge validation passed with 3 residual notes (see Post-Merge Validation).
- Timestamp: 2026-12-15T15:41:35Z.

## Changes Applied

Order followed: CH-01 to CH-10 as in the plan. Because the changes touch one answer list, they were applied together in "Proposed change" and the other sections in plan order of text, then checked one by one.

### CH-01 Durable block on `create`
- Status: applied.
- Before: `create`: no record, no coordinator tab, no launch marker.
- After: `create` also requires no saved conversation in the Coordinator folder's project entry and no ccsession tab record for the Coordinator worktree folder; these are used only to BLOCK `create` (answer `wait` or `ambiguous`), never to identify the standing session. The advocate-reported counts (301 saved session files, 206 tab records) are marked as advocate-reported and not re-read by the parent.
- Provenance tag: `<!-- Source: Variant 1, Change #CH-01 -->`.
- Validation: base rule "record not derived from tab records" kept in the same section; the `wait` answer got a clause that no-record blocking cases answer `wait` or `ambiguous`.

### CH-02 `unknown` verdict, fail closed, absolute path
- Status: applied.
- Before: no `unknown` answer; the Coder script change was only "calls the verb instead of `:117-157`".
- After: answer `unknown` (any unreadable Orca answer or file); paired Coder change by absolute path (cron has no login PATH), launches nothing when the verb is missing or exits non-zero, logs it. The Coder script path `templates/VSCode-AIDev02/image/bin/coordinator-ensure` comes from variant 1.
- Provenance tag: `<!-- Source: Variant 1 and Variant 2, Change #CH-02 -->` and a "Base (original, modified)" tag on the paired-change paragraph.
- Validation: the base risk "verb must keep exit 1 for `orchestrator-sandbox` meaningful" is kept; a new risk lists the no-verb host.

### CH-03 Completion criterion
- Status: applied.
- Before: no statement of what counts as done.
- After: "Owner check (done when): restart this workspace and see session 2471fb62 recorded as the standing session and resumed (reconnected) with exactly one coordinator terminal."
- Provenance tag: `<!-- Source: Variant 1 Test plan, Change #CH-03 -->`.
- Validation: 2471fb62 matches the base text (first record).

### CH-04 Test location and contract test
- Status: applied.
- Before: tests "new tests" with no folder; list of two test types.
- After: tests in `tests/cli/` (`uv run pytest tests/cli/ -v`); added the contract test "an unparseable Orca answer yields no launch" and the sequence "create once, then `wait`"; the base 2026-12-13 test with 30 old tab records is kept unchanged. The Files line also names `tests/cli/`.
- Provenance tag: `<!-- Source: Variant 1 Test plan and Variant 2 Test plan, Change #CH-04 -->`.
- Validation: the test folder is the same in "Proposed change" (Files) and "Test plan".

### CH-05 Keep reporting extras
- Status: applied.
- Before: `keep`: standing session connected, or exactly one coordinator connected and no record.
- After: `keep` for the standing session also carries `extras:[handles]` when more than one Claude terminal is connected in the Coordinator worktree (the script's WARN at `coordinator-ensure:125`); nothing is closed.
- Provenance tag: `<!-- Source: Base (original, modified): extras report added (Change #CH-05) -->`.
- Validation: consistent with the constraint at `coordinator-ensure:125` ("close the extras by hand", no automatic close), kept verbatim.

### CH-06 Bounded wait, alert and clear-record
- Status: applied.
- Before: `wait`: never launch, log each run, ask a person after a bound (no value, no alert, no clear command in the answer list).
- After: after a bound (default 24 hours, a configured value, to be confirmed by the owner) one rate-limited alert, still no launch; alert off until the owner sets the bound; a person-run clear subcommand for the record.
- Provenance tag: `<!-- Source: Variant 2 (A-001 bound and alert) and Base risks (stale record), Change #CH-06 -->`.
- Validation: the base risk "a person needs a clear-record command and a bound for asking" is now answered; the open item for the bound is listed in "Out of scope and open decisions". Small addition by the executor: the clear command is said to clear a spent marker too (see CH-07), so that the CH-07 wording "a person clears it with the CH-06 command" has a referent.

### CH-07 Identity guard and marker order
- Status: applied.
- Before: `keep` recorded any lone connected coordinator; "the script writes the marker then".
- After: (a) identity check before recording a first-seen terminal (session name `COORD-<Repo>` or the launch prompt, not an automation, claim or sweep session), otherwise `ambiguous`; (b) the marker is written BEFORE the launch under the lock shared by cron and the boot run (`/usr/local/bin/aidev-startup:188-198`); a failed launch keeps the marker spent, the script logs loudly and never retries, a person clears it. Lock lines 188, 191, 198 are from the debate transcript parent verification.
- Provenance tag: `<!-- Source: Shared assumption A-002, Change #CH-07 (a) -->` and `<!-- Source: Variant 1 and shared assumption A-003, Change #CH-07 (b) -->`.
- Validation: owner decision on the failed-launch rule listed under open decisions. See note N-2 below on who writes the marker.

### CH-08 Ownership as a separate card
- Status: applied.
- Before: base scope statement "Run ownership are separate cards"; no section.
- After: new section "Ownership of ALL worktrees (separate card)" with the reason (no Orca verb attaches a worktree or its agent to a Run; one agent per worktree, `WORKER-CONTRACT.md:447, :453`), levels L0 to L3 (L3 is an owner decision), Run discovery (`run-current`, fallback `discover_project_run`, the "Standing Ironbrain/Ironeye" naming gap), and the `owned` report as a separate subcommand that never gates the session answer. REQ-1399002 is named as in the plan. The base scope statement now points to the section.
- Provenance tag: `<!-- Source: Variant 2 "Problem statement" and "Proposed change" ..., Change #CH-08; kept out of the session verb per NM-03 -->`.
- Validation: the section is not referenced by any verb answer; the `owned` report is outside the answer list.

### CH-09 Ask-net (P3) plan
- Status: applied.
- Before: "the `net.py:44` flag ... separate cards".
- After: `net.py:44` stays out; plan recorded: finish Sweep Engine cutover step 2 (FU-7, `docs/developer-guide/sweep-engine.md:125,149`); if re-enabled earlier, recreate with `--reuse-session`; P3 not claimed as a cause (no `session-created` at an automation time, job `enabled: false`).
- Provenance tag: `<!-- Source: Base (original, modified): scope statement extended with the ask-net plan ... (Changes #CH-08, #CH-09) -->`.
- Validation: no sentence presents P3 as a cause; NM-04 respected.

### CH-10 Correct the wording that scored down, and the headline
- Status: applied.
- Before: "a read-only `superclaude` verb"; mixed use of "launch marker", "marker" and "tab records".
- After: "read-mostly" with the sentence "The verb's only writes are the record, the marker and, when a person runs it, the clear command"; a one-line term list (record, marker, tab records) at the top of "Proposed change" and consistent use afterwards. The document title was changed to name it a merged proposal (executor addition, so the file is self-contained; the base title text and "calibrated 0.50" are kept in it).
- Provenance tag: `<!-- Source: Base (original, modified): "read-only" replaced by "read-mostly" ... (Change #CH-10) -->`.
- Validation: `grep -i 'read-only'` finds only the provenance comment and "L0: a read-only consolidation report" (a true read-only report in the ownership levels, from variant 2).

## Post-Merge Validation

### Structural integrity
- Result: PASS.
- Headings of `merged-output.md`: one H1 (title), then eight H2 in this order: Problem statement, Proposed change, Evidence, Risks, Test plan, Ownership of ALL worktrees (separate card), Out of scope and open decisions, Documented constraints to honor. No level gaps, no H3 or deeper, so no orphaned subsections. The six base sections keep the base order; the two new sections sit between "Test plan" and the closing "Documented constraints to honor".
- Placeholders left: 0 (`grep -c PLACEHOLDER` = 0).
- "Documented constraints to honor": diff against the base lines 36-46 is identical (the only diff line was a leading blank line, an artifact of the extraction).
- Provenance: one header comment plus a `Source` tag on every section and on each modified block; tag counts per change: CH-01 7, CH-02 6, CH-03 1, CH-04 1, CH-05 2, CH-06 6, CH-07 7, CH-08 5, CH-09 2, CH-10 2 (mentions, including those in the answer list).

### Internal references
- Total: 6. Resolved: 6. Broken: 0.
- The six: "see `wait`" (clear command, resolves to the `wait` answer); "identity check under `ambiguous`" (resolves); "see `create`" in `wait` (resolves); "see `create`" for the spent marker (resolves); "the base rule above" in `create` (resolves to "The record is not derived from ... tab records"); the pointer to the section "Ownership of ALL worktrees (separate card)" (resolves, heading exists with that exact text).
- File and line references (`coordinator-ensure:155`, `aidev-startup:188-198`, `WORKER-CONTRACT.md:447, :453, :463`, and so on) were copied from the base, variant 1, variant 2, the plan or the debate transcript; none was re-read from the Coder script, which is outside this repo. Advocate-reported figures (301 session files, 206 tab records) are marked as such in "Proposed change", "Evidence" and "Out of scope and open decisions".

### Contradiction re-scan
New contradictions introduced: none that change a decision. Three residual notes, each recorded in "Out of scope and open decisions" or left as written by the plan:
- N-1 (`create` rule versus `ambiguous` and `wait` rules): CH-01 says a `create` blocked by saved evidence answers `wait` or `ambiguous`. The `wait` answer is defined by "a record exists", and `ambiguous` by "no record and more than one connected" (or a failed identity check). The block-by-saved-evidence case (no record, nothing connected) fits neither definition exactly. The merge added a clause to `wait` that names this case and lists it under the plan's open items; the plan does not say which of the two answers it is.
- N-2 (marker order and writer): CH-07 puts the marker write before the launch; the base had the script write it, and CH-10's wording lists the marker among the verb's writes. The merge states the order and does not name the writer; listed as open.
- N-3 (non-zero exit): CH-02 makes any non-zero verb exit mean "launch nothing"; the base risk says the verb must keep the script's exit 1 for `orchestrator-sandbox` meaningful. Both are kept as written; how the exit codes are separated is an implementation detail not covered by the plan.
- Checked and clean: "read-only" (only the provenance comment and the L0 report remain, the report being truly read-only); the `create` rule (no record, no coordinator tab, no marker, no saved conversation, no tab record) versus the base rule that tab records never identify the standing session (they only block); `keep` with `extras` versus "no automatic close" (nothing is closed); marker order versus "limit is 1" (consistent); `owned` never gates the session answer versus the verb answer list (the answers do not mention ownership); P3 is not presented as a cause.

## Summary

| Measure | Count |
|---|---|
| Planned changes | 10 (CH-01 to CH-10) |
| Applied | 10 |
| Failed | 0 |
| Skipped | 0 |
| Not-made items respected (NM-01 to NM-07) | 7 of 7 (NM-01 tab records only block; NM-02 base marker kept; NM-03 `owned` outside the verb; NM-04 no P3-as-cause; NM-05 no WORKER-CONTRACT.md edit in this fix; NM-06 `ambiguous` keeps time and label; NM-07 names provisional) |
| Post-merge validation failures | 0 (3 residual notes N-1 to N-3, no decision changed) |

Executor additions beyond the plan text, kept minimal: the merged title line; a sentence in `wait` naming the no-record blocked case (N-1); and a half sentence saying the clear command also clears a spent marker (needed for CH-07). Open owner decisions (CH-06 bound, CH-07 failed-launch marker rule, L3) and the unverified inputs are carried in the "Out of scope and open decisions" section of the merged file.
