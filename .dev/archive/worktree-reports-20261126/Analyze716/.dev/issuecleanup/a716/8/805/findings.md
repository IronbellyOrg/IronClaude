# Findings for #805 (C24): Home of the coordinator spec, the requirement ids the skill cites and the mapping of Clay's open owner questions

Checked against master `f2894fc44f6e68a7dd6a78c75f59683cb0b5acb9` (HEAD of this worktree), 2026-11-24. Evidence run: `/sc:analyze src/superclaude/cli/issue_watch --focus architecture --depth quick` (`.dev/issuecleanup/a716/8/analyze/analyze-report.md`; C24 has no source path, so it was checked by Grep over `src/`, `docs/` and the plan files). Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/` (SPEC = `spec/SPEC.md`, DEC = `DECISIONS.md`, FU = `spec/FOLLOW-UPS.md`). Issue #805, umbrella #716 (body and its 2026-11-24 backlog review), #655 and #718 (comments) were read live. The IronFlow coordinator spec itself was NOT read: it is in another repository, outside this brief's read-only GitHub scope (UNVERIFIED).

## Relevancy

The need is real in part (one named home for a spec that two repos describe), but it is an owner decision plus a documentation task, and it depends on files this repository does not hold.

- The spec is not in this repository: Grep of `src/`, `docs/` and `tests/` finds no `SPEC-AGENT-WORK-COORDINATOR` and no copy of it; `IronFlow` appears only as a repository name (`src/superclaude/skills/ccsession-tag/README.md:170-179`, `docs/releases/v6.1.0.md:189`). Issue #655 line 94 gives its path as `.dev/specs/SPEC-AGENT-WORK-COORDINATOR-20261027.md` in the IronFlow repo, "moving to the orchestrator repo".
- No plan debate read it: D04 VERDICT:87, D05 VERDICT:85, D11 VERDICT:108 and D15 VERDICT:264 each list it as not read (the item's quotes were checked against D04:87 and D05:85). So the diff list the item asks for has no checked source today.
- The design document it would be reconciled with is gone from master: PR #700 (merged 2026-11-20) removed it (SPEC.md:362, "design doc gone from master"; SPEC.md:494 S10 superseded). The unified coordinator spec is `SPEC.md`, which is a recommendation set, "not a plan of record until the owner confirms the owner actions in section 10" (FU last line).
- The skill-refs part (S06-F14: a table of Orca commands with spec requirement ids) needs the coordinator skill, which does not exist: no `sc-coordinator-protocol` under `src/superclaude/skills`, no `/sc:coordinator` command (SPEC.md:62 NOT BUILT; Grep finds none).
- The OD mapping part (S10-F62) is real work but mixes three numberings: Clay's IronFlow spec section 10 OD1 to OD15 (#655 line 158), the design document's OD1, OD3, OD4 (DEC.md:308), and the plan's OD-1 to OD-13 plus OA-13a to OA-28b (SPEC.md:73, :97). A mapping needs the owner to say which OD list is meant.
- Part of the scope is parked: FR-2 and FR-19 describe the daily run (#655 lines 98 and 230); the owner parked the work report on 2026-11-22 (comments on #716 and #718; restore tracked by #720, open) and said #718's D3 and D4, which cover the IronFlow copy of the report skill, "are not being pursued". The item's FR-2/FR-19 diff rows therefore describe something on hold.
- No merged PR delivers any part of it: the #716 backlog review found no dedicated implementation PR; a live search was not exhaustive (UNVERIFIED for unmentioned branches).

## Value

- Gives: one place the owner names as the coordinator spec, so a builder does not follow two specs that disagree (for example the IronFlow spec's FR-13 and interrupt rows against the plan's rules), and a checked id table in the skill.
- Depends on it: only the skill-refs table (it needs C1/C6, #782 and #787) and the "home" note; no code item waits on it. #716 lists "the home of the coordinator spec (C24) needs one owner-named place" as an open owner decision, so it blocks nothing else but is the one decision with a name on it.
- Without it: the plan's `SPEC.md` is used as the working spec and the IronFlow copy goes stale. Risk: a later reader quotes IronFlow spec ids ("FR-8 and FR-9") as the plan's own FR numbers; the item's watch-out names this.

## Contradictions

- The two FR lists inside the item disagree. "Done when" lists FR-1, FR-2, FR-13, FR-19, FR-23 to FR-25; the last "also" lists FR-1, FR-7, FR-9, FR-13, FR-19 to FR-21. In #655 the first group follows line 58 and the second group follows line 94; line 121 adds FR-10, FR-23, FR-24, and line 269 says "FR-10, FR-23 and the proof table carry the interrupt exception". So the item's lists leave out FR-10, the one the plan changes most: the plan rejects the interrupt exception (DEC.md:582, D9 "interrupt exception N7: reject"; SPEC.md:242 FR-40 "never interrupt a worker"). A diff list built from either list would miss it.
- Precondition not met: the item starts "after the plan's names and authority rules are final". The names are settled as recommendations (SPEC.md:84 D08: `/sc:coordinator`, role "coordinator"), but the authority rules and owner actions are not confirmed (FU last line; DEC.md:1348 "Accept or amend each verdict: they are recommendations, not rulings"). Starting before that contradicts the item's own order.
- "Update the copy of the IronFlow spec" is an edit to another repository. The #718 backlog review says such work "touches an external repo; owner go needed" (D4 watch-out) and the project rules forbid any outward action without the owner's go; a worker brief carries "Outward actions: none". The item names no go.
- The item's note "FR-nn is the plan's own numbering" conflicts with its own use of bare FR numbers in "Done when". The watch-out says to write "IronFlow spec FR-8"; the done-when lines do not.
- Nothing found in WORKER-CONTRACT.md about a spec home (grep for `spec` and `IronFlow` finds no rule about it).

## Conflicts with other open issues

- #716 (umbrella): parent; lists the spec home as an owner decision. Not a duplicate.
- #718 (D1 named as a related item; D4): overlap. D4 asks who keeps the IronFlow copy of the report skill in step; the owner's 2026-11-22 comment says D3 and D4 are not being pursued. C24's "keep the IronFlow copy updated" is the same kind of sync work and inherits that hold. D1 (daily run skips issues that have an entry) is parked with the work report (#720, #719).
- #782 (C1), #785 (C4), #787 (C6): block the skill-refs table part; the skill does not exist until they land.
- #774 (docs refresh for the watcher and coordinator) and #761 (18 potential gaps, including that the coordinator has no skill): overlap in the "note in the repo naming the home copy" part; a docs refresh could carry it.
- #777 (map the whole watcher and coordinator chain): overlap in subject; a map would show where the spec lives.
- #725 (coordinators ask the peer project's coordinator first): no overlap; named only to record that it was checked.
- Checked all 140 open issues' text on 2026-11-24 for "coordinator spec", `SPEC-AGENT-WORK-COORDINATOR` and "IronFlow coordinator spec": only #805, #716, #717 and #718 match, and the last three are copies of the #716 list.

## Recommended priority

P3: phase 3, no code item waits on it, and the report parts are parked; the one owner decision (the home) is cheap to give in chat and is the part to ask for first.

## Recommended complexity and size

medium, S: documentation only (a diff list, an id table, an OD mapping, a short note), but it needs a file from another repository, an owner decision and a coordinator skill that does not exist yet.

## Suggested action

keep open with changes: (1) make the first step an owner decision in chat: name the home of the coordinator spec (this repository's `SPEC.md` lineage, the IronFlow file, or the orchestrator repo) and record it; (2) replace the two FR lists by one list taken from the IronFlow file once it is read, and include FR-10 and the interrupt rows; (3) drop FR-2, FR-19 and the daily-run rows while the work report is parked (#720); (4) say which OD list is mapped (IronFlow section 10 OD1 to OD15) and map it to the plan's OD-1 to OD-13 and OA answers; (5) move the skill-refs id table into the skill items #782 and #787 as a test-checked part, so it is built with the skill; (6) state that edits to the IronFlow repository wait for the owner's go. The owner decides.
