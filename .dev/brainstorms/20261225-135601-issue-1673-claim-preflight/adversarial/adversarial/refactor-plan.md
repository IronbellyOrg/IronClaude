# Refactoring Plan

## Metadata
- Base: variant-2-sonnet-refactorer.md (V2, sonnet:refactorer). Other variants: V1 = variant-1-opus-architect.md, V3 = variant-3-haiku-qa.md.
- Evidence: point-tally.md (each advocate's final pick per point), debate-transcript.md, base-selection.md, invariant-probe.md (findings INV-001 to INV-027).
- Review: auto-approved (the run is not interactive), 2026-12-25T14:30:00Z.
- Words: "T" is the claim moment. "Side A" is today's four claim stops. "Side B" is the new script. A "hold" is the answer "needs a look".

Section numbers below are those of the base (V2). Every change keeps V2's shape: a decision, its reason, the rejected option.

## Changes to make

### From the debate (the base lost or shared the point)

| # | Change | Source | Target in base | Approach | Evidence | Risk |
|---|---|---|---|---|---|---|
| R1 | T is the claimer's last assignment event in the two hours before the first claim comment was created; if there is none, T is that comment's creation time. A fact dated exactly at T counts as known at T. | V1 section 2.5 | 1 (Claim moment), 2.5 | replace | C-006 unanimous; INV-001 | Medium |
| R2 | A pull request merged before T gives "close as fixed" only with all of: a dated cross-reference before T, a closing word directly before `#<N>` in text not edited after T, and no reopening of the issue after the merge. A merged pull request known only by its branch name gives "needs a look". If the date of the last text edit cannot be read, closing words count only as a mention. | V1 section 2.4 | 2.4 (last sentence of the rule, and the answer order) | replace | C-004 unanimous; INV-008, INV-009 | Medium |
| R3 | Keep the open-pull-request branch rule as it is (branch name with `issue-<N>` followed by the end of the name or a hyphen gives "skip"; open means created at or before T and not merged or closed by T, drafts included). Add: the pull request must be in `IronbellyOrg/IronClaude`; the result lists every good start refused on a branch name alone. | V1, V2 | 2.4, 6 | append | X-002 majority (V3 dissents) | Low |
| R4 | A case leaves the set only when its issue or timeline could not be read. An issue whose text was edited after T stays in: today's text is used, marked "may be later", and can only produce "needs a look", never "unknown" and never a stop. A pull request's file list is lost only when no commit dated at or before T remains; that gives "needs a look". Any other lost fact gives "unknown" unless another check already gave a stop. No case is swapped for another. | V2 round 2, V1 | 2.2 (second bullet), 2.5 | replace | C-005 majority; INV-010 | Medium |
| R5 | Label questions, first yes wins: (1) did this claim's own work deliver, meaning a merged pull request from the claim did at least part of the issue (good); (2) was the change already on `integration` at T (wasted, already fixed); (3) did another pull request open at T deliver it (wasted, covered); (4) did the work stop or get redone because of other work already open at T, with a written record (wasted, stopped by other work); (5) is the claim's own work still in progress with a sign of work (good); (6) otherwise neither, with one line saying why. A claim with no sign of work (branch, commit, pull request or progress comment) is "neither: no worker start seen" only after questions 2 to 4 were answered no. "Lost later" and "cannot tell" stay as reasons under "neither". Every wasted label quotes dated evidence. | V1 section 3, with V2's unscored labels | 3 | replace | C-009 majority; A-002 unanimous; INV-007 | Medium |
| R6 | New pass line 5: of the good starts side A let through, side B holds at most one quarter, rounded down. A hold is exempt only when the answer would be "claim" without the lost fact; a hold with any other cause counts. Exempt holds are counted and shown beside the verdict, and if they exceed one quarter of those good starts, the line is "not met". The number one quarter is a judgement that the owner must approve before the first hash. | V1 section 5 line 4 | 6 | insert | C-010 majority (V3 dissents); INV-015, INV-025 | Medium |
| R7 | Time per case is the sum of the recorded times of the GitHub reads a live check would need (issue, timeline, blockers, list of open pull requests, each pull request open at T) plus the decision. The collector records the time of every read. The slowest case must be under 60 seconds. The result calls this a high estimate and reports the offline replay time separately. | V1 section 5, V3 | 6 (third clarification), D2 | replace | C-011 majority (V2 dissents); INV-003 | Low |
| R8 | Two collection rounds. Round 1, for every claim: the issue, its timeline, and for every pull request that refers to the issue or carries its number in the branch name: times, state changes, branch, cross-references, text and last edit time. Round 2, only for the 60 drawn cases and only after the early stop is passed: the per-commit file lists of each pull request open at T. "Run once" means once per round. | V1 deliverables 2 and 6 | 2.7, 4, D3, new deliverable | restructure | C-013 majority (V2 keeps one round); INV-024 | Medium |
| R9 | Early stop as V1 words it: hash the plan, the labels and the claim list; the result gives the counts, says "too rare" or "not measurable", states that the replay never ran, marks each unrun pass line "not measured: stopped early", ends in FAIL, and all later deliverables are closed. Before an early FAIL, the presumed-good filter is dropped and every remaining claim is read, so "too rare" rests on all claims. | V1 section 6 | D4, 6 line 1 | replace | C-017 unanimous; INV-016 | Medium |
| R10 | The draw happens at the end of the labelling deliverable. Candidates are sorted by T and then issue number; with the saved seed, at most 30 wasted cases are drawn and good starts are drawn from all claims (presumed good or not) to reach 60. Both readers read every drawn case. If a drawn presumed-good claim is labelled wasted, the filter is dropped, every claim is read and the draw starts again from the same seed. With fewer than 60 labelled cases all are scored and the shortfall is reported; with fewer than 6 wasted cases in the scored set the verdict is FAIL. The wasted count is reported as a confirmed minimum unless every claim was read. | V1 section 2.6, V3 | 2.6, 4, D4 | replace | C-008 unanimous; INV-002, INV-020, INV-026 | Medium |
| R11 | Each case is scored once. A test shows that reordering case rows and pull request records changes no answer, and a second test shows that shuffling the candidate list gives the same 60 cases. Time spread is reported across the cases. | V3 | 6, D5, D6 | append | C-015 unanimous; INV-002 | Low |
| R12 | Scorer tests on every exact limit: 2 against 3 catches of 6; 3 against 4 of 7; 1 against 2 refusals; 59.999 against 60 seconds; zero missed wasted starts cannot pass; the quarter line at its limit. For each pass line the plan holds one made-up case set that passes it and one that fails it. | V3 (U-007) | D6, D1 | append | C-016 unanimous; INV-014, INV-027 | Low |
| R13 | Files of a pull request come from its commits on GitHub whose author date is at or before T; commits with more than one parent are skipped (made-up test). Before round 2 the collector is tried on at least 3 pull requests closed without a merge. Every list is read to its last page; a list that cannot be read, or cannot be shown complete, counts as unreadable and gives "needs a look", never an empty list. The result states that a commit uploaded late can only add a hold. | V1, V2 round 2, V3 | 2.5, D2, D3, 8 | replace | X-006 majority (V3 dissents); A-001 unanimous; INV-011, INV-018 | Medium |
| R14 | Pull requests that were closed and reopened are treated as open only in the intervals when they were open. Paths: strip a trailing line number; ignore absolute paths, `..`, wildcards and web addresses. | V3 (U-008) | 2.2, 2.4, D2 tests | append | C-002 unanimous | Low |
| R15 | Side A does not report the `out_of_date` number. Side A keeps the live behaviour of warning and going on when a blocker read fails. The result says it does not compare with the coordinator's manual gate. | V2, V3 | 2.1 | append | C-001 majority | Low |

### From the fault-finding round (not covered by a debate point)

| # | Change | Target in base | Finding |
|---|---|---|---|
| R16 | A plan change before the first scored run is a new commit with a dated reason and a new plan hash in `progress.md`; the result lists every such change. The full manifest lists every test file and made-up example, and the manifest and its own hash are committed before the scored run. The collector's hash is written into `raw.sha256` at each round and must equal the one in the manifest. | 5 | INV-004, INV-005 |
| R17 | Neither side runs on a real case before the full freeze. The decision function is written from the plan and made-up examples by a session that has not opened the labels, `raw/` or real case lines. (V2 already says the second; state the first.) | 5, D5 | INV-005 |
| R18 | The person who settles splits and checks every "wasted" label is named in the plan and is not one of the readers. A reader that differs from the person on 2 or more of the 5 trial cases is replaced by another small model of a different family (allowed: a small Flash model, Muse Ember, Claude Haiku, GPT 6 Luna; never GLM 5.4, never two large models), and the trial is repeated. An unsettled case is "neither: undecided". This changes the debated rule "replace the reader with the person", because the person would then check their own labels. | 2.6 | INV-012 |
| R19 | The result reports "files not compared" with its reason (no path named, all named paths under `.dev/`, file list unreadable) apart from "no overlap". When the issue names no path there is nothing to compare, so an unreadable pull request file list adds no hold. | 2.2, 6 | INV-019 |
| R20 | Catches and misses are reported per kind of wasted start. Side B has no stop for "stopped by other work" (a shared file only holds), so the result marks that kind "not testable by a stop" and gives its count. Pass lines count stops only; no reason matching is required. | 6 | INV-022, INV-027 |
| R21 | A good start whose claim finished a pull request already open at T is answered "skip" by the branch rule. It counts as a refused good start and is also listed as its own kind. Whether it should count is an open decision for the owner before the first hash. | 6, 9 | INV-023 |

### Repairs of the base's own unmet rubric rows

| # | Issue | Fix |
|---|---|---|
| R22 | Hours do not add up (stated 22, listed 24) and the deliverable order has the 60 cases before the labels they depend on. | Recompute hours from the new deliverable list; the draw moves to the labelling deliverable (R10). |
| R23 | Four deliverables say "Tests first: none". | Each deliverable without new code names the check that must be seen failing first (for example the manifest check on a changed file, the count check on a wrong total). |
| R24 | Risks are not ranked. | The risk table gains likelihood and impact columns and is sorted by them. |

### New deliverable cut (each 8 hours or less)

D1 plan and first hash. D2 collector. D3 round 1 collection and the trial on 3 unmerged pull requests. D4 labels, draw and early stop. D5 decision function. D6 scorer and freeze code (starts only after D4 passes the early stop; may run beside D5 and D7). D7 round 2 collection for the 60 cases. D8 full freeze, scored run and result. Each keeps V2's fields: delivers, accept, tests first, needs, parallel.

### Open decisions for the owner (new section 9 in the merged text)

1. The one-quarter hold limit (R6).
2. Narrowing "stopped by other work" to work that existed at T (base section 3).
3. Accepting "not measured: stopped early" for REQ-1673004 on the early-stop path (R9).
4. Who the named person is (R18).
5. Who runs the two collection rounds: the coordinator session or the owner (base 2.7).
6. Whether a claim that finishes an already open pull request counts as a refused good start (R21).

## Changes NOT being made

| Diff point | Proposed by | Why the base or the majority stays |
|---|---|---|
| S-001, S-002 | V1: numbered sections with tables, its own cut | Majority for V2's short decision bullets; the cut is rebuilt above for two rounds. |
| S-003, C-016 | V1: `pass_rule.json` | Unanimous for constants in `score.py` and numbers in `plan.md`. |
| C-003 | V1: also ignore `.claude/`; V3: ignore only two `.dev/` folders | Majority for all of `.dev/` and nothing else. |
| C-007 | V3: one case per claim comment | Unanimous for one case per issue at its first claim, claims under 7 days old left out. |
| C-015 | V1: every case run three times | Unanimous for one run plus the reordering test. |
| X-001, C-010 | V3: "needs a look" on a good start is a refusal | Majority: only "skip", "close as fixed" and "unknown" refuse; holds have their own line (R6). |
| X-002 | V3: a branch name needs a dated link | Majority for the branch rule; refusals on a branch name alone are listed. |
| X-003 | V3: a matching hold is a catch | Unanimous after V3 conceded: only stops are catches. |
| X-004 | V3: two human readers | Unanimous after V3 conceded: two small models with no tools, a person checks. |
| X-006 | V3: proof of the past branch head | Majority: author dates from GitHub; the limit is stated in the result. |
| U-001 | V1: versioned state record and ordered check list | Not accepted by a second advocate; a fixed input and answer format in the plan is enough. |
| U-003 | V1: say whether one changed label flips the verdict | Not taken up by a second advocate; left out to keep the scorer small. |
| U-008 (part) | V3: events with the same timestamp give "unknown" | Stated only by V3; R1 says a fact dated exactly at T counts as known. |
