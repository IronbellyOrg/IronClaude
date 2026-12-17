# Findings: issue #795 (C14) Report entry: content, milestones-only updates, removal at close

Checked 2026-11-24 against master ancestor f2894fc44. Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/` (read-only). Analyze run: `.dev/issuecleanup/a716/5/analyze/analyze-report.md`.

## Relevancy
The need depends on a report tool the owner has parked.
- Not on master: no `report-entry` command and no `superclaude orchestrator` package (`src/superclaude/cli/` has no orchestrator folder; 0 hits for `report-entry` under `src/` except the caller below). The `agent-work-report` skill was removed by PR 700 (merged 2026-11-20T15:07:32Z); the code is kept at tag `archive/pr-684-agent-work-report` (commit d7d645ddd, from #720).
- Only consumer today: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1037-1042` calls `superclaude orchestrator report-entry --key <key> --closed` and, when absent, prints `ENTRY escalated ... why=surface_absent`. `refs/settle.md:99` (U1) and `docs/designs/sc-closeout.md:361-374` say the first-word contract (`moved`, `already_closed`, `no_entry`) is not written anywhere.
- Owner status note on #716 (2026-11-22): the work-report tool is parked; C8's report-entry line and C14 are on hold until the owner asks for a daily report page or the report-entry writer stage (S15c) starts; restoration notes in #720, page-server fix first in #719. The 2026-11-24 backlog review on #716 repeats: "Keep C14 ... parked".
- Not dropped: SPEC.md:778 keeps FR-45, FR-46, FR-48 as requirements "blocked until the skill is restored"; SPEC.md:786 asks the owner whether to restore the skill.

## Value
- Gives: one living entry per issue (assignee, links or "no live session", last update) for the dashboard and for `/sc:closeout`'s entry step.
- Depends on it: D1 and D2 of #718 (dashboard), C8's entry line (#789), closeout's entry item (#771 wiring).
- Without it: closeout reports the entry item as escalated (a safe, visible result, not a failure); there is no living report. Nothing in the watcher, approval or merge path needs it.

## Contradictions
- R38 (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64`, owner 2026-11-21): "living work report ... not adopted", and "no element of Clay's orchestrator design ... is adopted". C14 builds the entry writer of that report. Later the owner parked, not dropped, it (#716 status note 2026-11-22; #720 "restore later"), so the two statements differ in strength; the owner should say which stands.
- DECISIONS.md:24 (D11) and :33 (D15 rows E1 to E5): adoption of the report skill and living report "SUPERSEDED BY PR 700". C14's plan base (SPEC S15c, Appendix B) is therefore not the current direction.
- Schema rule inside the item: FR-46 (as quoted in the item) stores only `session_id`, so the "worker links" asked for must be built at read time; the item's own watch-out says so. Not a conflict if implemented that way. FR-80 (SPEC.md:263): never show `recommend` or `suggested`; the template must not carry them. Which "five fields" S04-F33 means is UNVERIFIED (not listed in the issue text).
- D11 VERDICT.md:89 (read): "their format needs one owner and a fixed schema", and entry creation depends on D01 to D08; no schema exists on master.

## Conflicts with other open issues
- #720 (restore the report skill, parked): blocked by. Direct dependency.
- #719 (report page server serves the whole state folder): blocked by (gates the restoration, per #716 backlog review).
- #718 (TUI dashboard and report views): D2 duplicates part of C14 (#716 review point 3: build content once in C14); D1 blocked by C14.
- #789 (C8, record issue body hash; its S05-F18 line writes to the work-report entry): overlap; both write the same entry and need the same restore decision.
- #771 (wire closeout and worktrees into the coordinator's finish): overlap; closeout's entry item calls `report-entry --closed` (U1 contract).
- #791 (C10 check-in template and hourly status pass; title): possible overlap on "milestones only" updates, UNVERIFIED (body not read for this).
- #808 (C27 capped notice after an escalation entry): none found beyond both writing per-issue files (one writer per file, SPEC.md:215 NFR-02).

## Recommended priority
P3: parked by the owner with a recorded trigger; nothing else on the merge or approval path needs it.

## Recommended complexity and size
medium; M. A new entry writer with a fixed template, three states (create, milestone update, remove) and the fixture tests; the restore of the report skill (#720) and the server fix (#719) are separate and not counted.

## Suggested action
keep open with changes: mark it parked and blocked by #720 and #719 in the issue text; remove it from the "phase 2 cluster" in the #716 build order so the coordinator skeleton is not held up; add the answer to "which five fields" and the entry file schema; re-confirm with the owner that R38's "living work report not adopted" and the parked status agree before it is ever scheduled.
