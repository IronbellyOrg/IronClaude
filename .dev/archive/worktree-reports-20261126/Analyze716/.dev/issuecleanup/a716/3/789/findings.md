# #789 (C8): Record the issue body hash at handoff and re-read the issue on every status pass

Checked against master f2894fc44 (2026-11-24). Plan files read read-only from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`. Static analysis: `.dev/issuecleanup/a716/3/analyze/analyze-report.md`.

## Relevancy

The need is real but small, and one third of it is on hold by the owner.

On master:
- Start-time body check exists in the watcher: `unchanged_since` (`src/superclaude/cli/issue_watch/predicates.py:275-297`) returns `edited_after_approval` when the body, a non-watcher comment or a rename is at or after the approval time; used by the poll at `src/superclaude/cli/issue_watch/cycle.py:1014`. It runs before the claim only.
- Plan stage: `stage_predicates.py:7-25` binds the approval to the plan reply, its marker and the plan files' hash (`plan_hash.py:83`, sha256), not to the issue body.
- Coordinator re-read at a gate: `WORKER-CONTRACT.md:296` ("never trusts a Status it remembers: it rereads the Project item itself ... at each gate") and the 5-minute sweep (`:111`, `:290`) read Orca state, not the issue body, assignee or open/closed state.

Not on master: no `body_sha` anywhere in `src/superclaude` (grep returned nothing); no per-issue file `issues/<repo-key>__<N>.json` (see #788); no post-handoff re-read of the issue for closed, reassigned or edited; no work-report line (the report skill was removed by PR #700 and is parked, issues #720 and #719).

Stale or unclear in the item: "the exact issue body given to the worker". At level none the worker is never given the body. The brief carries only the issue number (`brief.py:19-80`, `worker-brief.txt:8-17`), and the worker reads `.dev/issues/<N>/issue-summary.md`, which the claim wrote. So the hash would be of the GitHub body at handoff, not of anything the worker saw. UNVERIFIED which text the owner wants fixed (body at claim time versus `issue-summary.md`).

## Value

Gives one cheap detection: a worker running on a plan whose issue was later changed, reassigned or closed gets noticed instead of finishing silently. Who depends on it: C10 (#791) status pass, C14 (#795) report entry content, C19 (#800) settling. Without it, the start-time gate still protects the start; an edit after handoff goes unseen until the person reads the PR. The risk is low: in a public repo only the author or someone with write access can edit a body (GitHub behaviour, UNVERIFIED here), and comments by others are already caught at start. The closed or reassigned check (S08-F8) is the more useful half, because a person who closes or reassigns the issue means "stop".

## Contradictions

1. "Record a stop" (S08-F8) versus WC-10 (`WORKER-CONTRACT.md:46`: the coordinator "never stops, retries or releases a worker because a heartbeat is late, and it stops ... only on Orca's stall proofs or the person's recorded stop under WC-6") and SPEC FR-40 (`SPEC.md:242`, "never interrupt a worker"). A closed or reassigned issue is not an Orca stall proof. The item must say "record an escalation entry and ask the person", not "stop". The item's own third check ("takes the escalation path instead of continuing") fits that reading.
2. Second competing "unchanged" test (the item's own watch-out): `unchanged_since` (`predicates.py:275`) and `stage_predicates.py:7-9` ("The watcher's `approval_of` and `unchanged_since` are not reused" for the plan stage, with the reason given) already show two tests exist on purpose. A `body_sha` comparison would be a third. It is allowed only if it compares against its own stored hash and never claims approval.
3. No-GitHub-text rule: `reads.py:7-9` (the body "never leaves jq") and `approval_record.py:20-22` docstring ("Nothing here keeps or prints GitHub text: every stored value matches a fixed pattern"). A 64-hex hash fits that pattern; a stored body or "edited by" free text does not. Any hash must be computed by a script, never by the model reading the body. jq has no sha256 (UNVERIFIED for the installed jq), so the hash step needs a small script.
4. S05-F18 (a report line) depends on the removed report skill: SPEC Appendix B (`SPEC.md` rows "FR-45, FR-46, FR-48 ... blocked until the skill is restored"), PR #700 (471f10511), and the owner's 2026-11-22 note on #716 which puts "C8 (the report-entry line)" on hold until #720's trigger. Not a design contradiction; a recorded hold.
5. SPEC NG-2 / FR-82 (`SPEC.md:218`, the poll writes nothing to GitHub): S08-F8 is a read, so it complies; S05-F18 writes only to a local entry file. No conflict.

## Conflicts with other open issues

- #791 (C10, status pass): duplicate in part. C10's S02-F32 already says each status check reads "Orca state, optional check-in, issue re-read"; C8's S08-F8 is that issue re-read. Build once, in C10.
- #795 (C14, report entry): overlap; S05-F18 writes into the same entry. Both are held by #720 (parked) and #719.
- #788 (C7): blocked by, in the sense that `body_sha` lives in C7's per-issue record; the record choice (adoption row or `issues/...json`) must be made first.
- #775 (a comment on an approved issue silently cancels the approval): related. Same body/comment edit predicate, start side; any change there changes what C8 compares. No hard block.
- #757 (run the coordinator sweep outside the session): overlap with the status-pass cadence of S08-F8.
- #717 W8 (alert after bad cycles) does not cover this; no conflict.
- #720 and #719: block S05-F18 only.
- #789 and #716: umbrella; owner hold of 2026-11-22 applies to S05-F18.

## Recommended priority

P3: nothing fails without it, the start gate already protects the approval, and one of its three parts is on hold.

## Recommended complexity and size

medium, S: a hash step, one field in an existing record and a fake-`gh` test; the status-pass part rides on C10, and the report line is excluded.

## Suggested action

keep open with changes: (1) move S08-F8 into #791 (C10) so the issue re-read is built once; (2) park S05-F18 with #720 and #795, as the owner already did; (3) reword "record a stop" to "write an escalation and ask the person" (WC-10, FR-40); (4) state which text is hashed (the body at claim time, since the worker never receives the body) and that a script computes it.
