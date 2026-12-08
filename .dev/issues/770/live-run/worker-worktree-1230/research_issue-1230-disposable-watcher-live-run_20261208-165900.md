# Research report: issue 1230, disposable full-chain watcher live run

- Date (UTC): 2026-12-08
- Command: `/sc:research "issue 1230 @.dev/issues/1230/issue-summary.md" --unattended --report-dir .dev/issues/1230/worker-research` (strategy: planning)
- Scope: research only. No implementation, no GitHub write, no commit.

## Executive summary

Issue 1230 is a disposable test input for the full-chain live run of issue 770 (cron tick, claim, listing, adoption, Run worker, result, `issue-pipeline complete`). Its body says "No work is needed; do not work on it", so the correct output of research is: there is nothing to build, and the run is the test. The live issue is OPEN, carries the label `issue-watch:trigger`, sits at Project Status `Research`, and has two comments, both written by the claim flow itself (accuracy check and claim summary, 2026-12-08 16:48 to 16:49 UTC). Nothing read shows the owner's Approved mark, the cron tick, the adoption or a completion. The repo's own live-test record still lists all seven chain rows as `Not observed`.

## Findings

1. **The issue body asks for no work.** Verbatim: "Disposable test issue for the full-chain live run of issue 770 (cron tick, claim, listing, adoption, Run worker, result, issue-pipeline complete). No work is needed; do not work on it. The owner gives the Approved mark. It will be closed after the run." (GitHub issue 1230, read live 2026-12-08.)
2. **Live state (read with `gh issue view 1230 --repo IronbellyOrg/IronClaude`).** State OPEN; assignee `ironbelly`; label `issue-watch:trigger`; Project item "Ironclaude - Development" at Status `Research` (option id `5fb21885`).
3. **Comments now present: two.** Both authored by `ironbelly` through the claim flow: an "Accuracy check for #1230" (verdict: current, marker `sc:issue:accuracy-check`, created 2026-12-08T16:48:59Z) and a "Claimed by @ironbelly" summary (marker `sc:issue:claim`, 2026-12-08T16:49:00Z). The issue summary file says the live issue "has no comments"; that was true when the accuracy check read it and is now stale, because these two comments are the claim's own output. Neither is an approval or a scope change.
4. **What issue 770 asks for.** A link so the standing coordinator learns of watcher claims and finished results without a person, plus "one recorded live run of the whole chain: cron tick, claim, coordinator adopts, worker runs, `issue-pipeline complete`", tied to the host's `audit.jsonl` and `dispatch.json` entries (issue 770 body). Issue 1230 is the test subject for that run.
5. **The record that receives the run exists now.** Issue 770's body said `docs/designs/issue-watcher-live-test.md` did not exist on master. It exists in this checkout (179 lines); its section "Full-chain live test (issue 770)" (lines 138 to 163) says **Not run** and lists seven rows (Cron tick, Claim, Listing, Adoption, Run worker, Result, Complete), each `Not observed`, each with the exact evidence to copy in. The file's history includes commit `c3d3638d3` "feat(issue-pipeline): hand each claim to the coordinator through a pending list (issue 770)".
6. **Procedure constraints from that record (lines 147 to 153).** The owner names the test issue in chat and gives the outward-action grants; `issue-pipeline complete` runs only under that issue's grant row; `pending-list` output is data, never approval; with no scheduled wake (issue 757) the wake is started by hand and the cron-tick row is not met; a row with no evidence stays `Not observed`.
7. **Adjacent pull requests do not change scope.** PRs 1231 (watcher setup docs, issue 753), 1232 (observer guide, issue 706) and 1229 (integration to master release) touch no path that issue 1230 requests (per the accuracy-check comment, which lists them; the 1229 file list was truncated at 100 paths).
8. **This research run is itself part of the chain.** It was dispatched by the coordinator as a Run worker for the claimed issue (Status `Research`). That is consistent with the "Run worker" row, but the row's evidence (the `worker-start` receipt with Dispatch id and Run id read from Orca) belongs to the coordinator, not to this report.

## Analysis

- **Scope is unambiguous.** The body, the title ("do not work on it") and the accuracy check all agree: no code, no spec, no plan. Effort 0 hours, as the summary says.
- **Chain position as read today.** Claim: a claim comment exists at 16:49 UTC, which is consistent with the claim row, but the row's required evidence (the `dispatch.json` entry with `approval_event_id` and the audit decision line) was not read by this run, so it is not recorded as met. Run worker: this session exists. Every other row (cron tick, listing, adoption, result, complete) has no evidence in anything read.
- **Status `Research` is a reading, not a proof of approval.** The Project Status moved to Research, which fits a claim at `--stage research`; the issue body reserves the Approved mark to the owner, and no read here shows it. This report does not infer approval.
- **Why this matters for the record.** The live-test record forbids marking a row met without the exact audit or dispatch line. A report like this one, built from GitHub and repo reads, cannot satisfy those rows; only the host files and the Orca Run can.
- **Stale statement to correct.** "The live issue has no comments" in `.dev/issues/1230/issue-summary.md` is out of date (two claim-flow comments now). It does not change the no-work conclusion.

## Recommendations (for human decision)

These are for a person to decide; this command implements nothing.

1. **Do no implementation work on issue 1230.** Move it forward only as the test requires (owner's Approved mark, then the stages the watcher drives), then close it after the run, as its body says.
2. **Record the chain rows from real evidence, not from this report.** For each row of "Full-chain live test (issue 770)" in `docs/designs/issue-watcher-live-test.md`, copy the exact `audit.jsonl`, `dispatch.json`, `pending-list`, `adopt-*`, `worker-start` and `complete` lines with their read times. Leave any row without a line as `Not observed`.
3. **Say plainly that the cron-tick row is not met if the wake was started by hand** (record procedure step 4; issue 757 owns cron timing).
4. **Optional: refresh the stale line** in `.dev/issues/1230/issue-summary.md` ("no comments"), or leave it, since the issue is disposable.

## Confidence and gaps

- **High confidence:** the issue asks for no work; the live state, labels, Status and two comments (read live from GitHub this run); the live-test record's "Not run" state and its seven `Not observed` rows (read from the checkout).
- **Not read, so unknown:** whether the owner gave the Approved mark (the Project `Approved` field was not read; only Status); the host's `audit.jsonl` and `dispatch.json`; the Orca Run and its Dispatch ids; whether a cron tick fired or the wake was by hand; whether `issue-pipeline complete` has run or a grant row exists. None of these is inferred.
- **Not checked:** the full file list of PR 1229 (truncated in the accuracy check), and whether the checkout equals the live default branch beyond the commit `dfe699cfd` shown at session start.
- **Searches done:** GitHub reads of issues 1230 and 770; a docs search for "full-chain"/"full chain" (one hit: the live-test record); a read of lines 138 to 179 of that record. No negative-evidence gaps beyond those listed.

## Sources

- GitHub issue 1230: https://github.com/IronbellyOrg/IronClaude/issues/1230 (body, labels, Project item, comments; read 2026-12-08 ~16:58 UTC)
- GitHub issue 770: https://github.com/IronbellyOrg/IronClaude/issues/770 (body)
- `/home/coder/workspaces/worktrees/IronClaude/issue-1230/docs/designs/issue-watcher-live-test.md` (lines 138 to 179)
- `/home/coder/workspaces/worktrees/IronClaude/issue-1230/.dev/issues/1230/issue-summary.md`
- `/home/coder/.claude/WORKER-CONTRACT.md` and `/home/coder/.claude/commands/sc/research.md` (unattended-mode rules)
