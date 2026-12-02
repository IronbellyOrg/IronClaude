# Reflect report (UC-1, pre-execution): plan TASK-WF-revisionRequest2-20261130-212206

- Mode: pre. Tier reached: 2 (forced: `coverage_degraded: parsed-sparse`, parsed requirements 0, inferred 17; Tier 1 calibrated confidence 0.63).
- Plan: `.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-212206/TASK-WF-revisionRequest2-20261130-212206.md` (19 tasks, 5 phases). Spec: `.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-212206/source.md`.
- Verdict: **FAIL**. Three Blocking findings stand (MC-01, MC-02, MC-03), four Medium, four Note.
- Status: `partial` (the evidence validator dropped two unfounded sub-claims, so `citations_dropped` is 2).

## Before the review (Tier 1 card, `artifacts/tier1-card.md`)

The Tier 1 pass found two defects in the plan, and the plan was corrected in place before any reviewer saw it: the draft has 26 section markers, not 27 (Task 1, Task 19 and the Task 1 acceptance check said 27 and "other 26"), and the K-row index sits at the top of the `conflicts` section, not in `summary` (Tasks 16 and 18). It also found that the `simplification` section had no owner among the tasks; Tasks 7, 10 and 13 now list it in `Writes`. These three fixes are not findings of the ensemble; the input snapshot was recomputed after them (no drift since).

## Ensemble

- Reviewers (the executor class, the sonnet slot, was excluded from the pool): reviewer 1 opus (analyzer), reviewer 2 haiku (qa). `t2_model_class_diversity: degraded`. Vendor: single (Anthropic aliases).
- Calibrator: sonnet, disjoint from the reviewer classes but equal to the executor class (`calibrator_diversity: degraded`). Calibrated confidence: Tier 1 card 0.63, reviewer 1 0.83, reviewer 2 0.80.
- Adversarial merge (Mode A, depth standard, convergence 0.95, 20 of 21 diff points, base reviewer 1 with 0.897 against 0.737): `adversarial/`, merged card `merged-card.md`, `adversarial/merged-verdict.yaml` (`merge_method: adversarial`).
- Evidence validator: 79 citations re-read, 0 whole citations dropped, 2 sub-claims dropped (MC-05: "Task 16 omits U-10"; MC-08: "'it' in plan:280 is ambiguous"), 5 corrections (below). No line moved.

## Blocking findings (the repair brief; corrections of the validator applied)

MC-01 (Decision). Task 17 writes the change log before Tasks 18 and 19 change the draft. Task 18 records recount corrections in the feed (plan:289); Task 19 may correct "any draft section a final check corrects" (plan:303, 305) but its `Writes` does not name `./artifacts/change-feed.md`, and nothing makes it rewrite the Task 17 block. The acceptance check at plan:278 ("in one-to-one correspondence with the change records") stops being true after Task 17, the read window of the log ("the earliest and latest read times in the feed", plan:275) ends before Task 19's reads, and the feed holds several kinds of record (change, `no change`, queue records of Tasks 3 to 6, the Task 15 record), so "one-to-one" has no defined count. Validator corrections: the quoted words are "one-to-one correspondence with the change records" (plan:278), and Task 19's `Writes` (plan:303) already covers `end` through "any draft section a final check corrects", so the missing item is `change-feed.md` and the rule to rewrite the Task 17 block. Fix: either move the change-log task after the recount (Task 17 and Task 18 swap, with Task 19's corrections also written to the feed), or keep the order and let Task 19 add `./artifacts/change-feed.md` to its `Writes`, append its feed records, rewrite the Task 17 block (replace it, never append a second copy, plan:24) and re-run the one-to-one check before the final hash. Give feed records a type tag (`change`, `no change`, `queue`, `fast-forward`) and define the one-to-one count over `change` records. Add a check that every section whose hash differs between the `T16` line and the last line of `./artifacts/draft-hashes.txt` is named by a feed record.

MC-02 (Decision). Task 19 may repair any draft section after Tasks 16 and 18 and then "take the final hash" (plan:305); its acceptance criteria (plan:308 to 311) do not re-run the entry-to-summary check (plan:292) or the entry-to-conflict-row check (plan:264); Task 18's `Writes` (plan:287) has no `conflicts` section. A repair to a state word, a `simplification` field or an unsupported `built` can leave its summary row or K row stale while the snapshot receives a valid new hash and is printed for approval. Fix: after any Task 19 correction, re-run Task 18's row-by-row summary agreement, totals and slot check and Task 16's K-row agreement, then the MC-01 log check, then take the final hash; make these Task 19 acceptance criteria.

MC-03 (Decision). The Constraints (plan:23) list the allowed read-only commands as a closed set and say every `gh` call names its repository (`--repo IronbellyOrg/<repo>`, a `repos/IronbellyOrg/<repo>/...` path, or `--owner IronbellyOrg`). Task 2 must re-run S-197 (`gh api 'repos/IronbellyGroup/<repo>/issues...'`, draft:223) from the 18 repositories of S-196 (`gh repo list IronbellyGroup --limit 1000`, draft:222) and Task 13 must re-run `gh repo list` (plan:216, 220). The plan also uses `awk`, `head -c -1`, `grep -o`, `grep -c`, `diff`, `git rev-parse` and `git merge-base` (plan:24, 36, 247, 294, 305), none of them listed. Task 2's first acceptance check (plan:53) cannot pass for S-197 as written. The first plan's design (first `source.md`:179, M-12) said these commands are "allowed by name". Fix: reword the line to "read-only commands such as", name the two IronbellyGroup reads (`gh repo list IronbellyGroup --limit 1000`, and GET `repos/IronbellyGroup/<repo>/issues`) as the only IronbellyGroup reads allowed beside the IronbellyOrg rule, and list the other commands the tasks use; have Task 2 re-run S-196 before S-197. The `git rev-parse` and `git merge-base` part alone is a Note.

## Medium findings (follow-up candidates; not repaired in this run, per the protocol)

- MC-04 (R1-02): the spec sentence "if the rebase changes a path the draft cites, say so in the change log" is only partly met; Task 15's feed record content is unspecified and Task 17 names no fast-forward line (the 32 changed cited files of `codegraph-grounding.md:30` are not fed to the log). Fix: Task 15 writes a feed record listing the cited paths the fast-forward changed; Task 17 logs it as one line. The probe item INV-006 wanted Blocking; the judge held Medium (accepted risk).
- MC-05 (R1-04): Task 5 names gaps 2, 9, 10 and 17 for #698, but gap 10 has no #698 line while gap 1 (draft:365 to 422), gap 7 (932, 968), gap 8 (1008 to 1063; S8 at 1059 waits on "the approver rule (#698, #753)"), gap 12 (1362) and U-34 (draft:2323) cite it; Tasks 11 to 13 do not depend on Task 5 or read `evidence-698.md`; Task 10 places #891 lines 365 to 397 in "the summary and gap 2" but they are in gap 1. Fix: give Task 5 the full #698 line list, add Task 5 and `evidence-698.md` to Tasks 11 to 13, name U-34 in Task 16, correct Task 10. The probe item INV-002 wanted Blocking; the judge held Medium (accepted risk). The U-10 half of the original finding was dropped by the validator.
- MC-06 (R1-05): `changed-cited-files.tsv` is built by the full repo-relative path, but the draft cites mostly by register ID or bare file name (`cycle.py`: 46 lines and 73 occurrences bare, 4 lines and 5 occurrences by full path); Task 12 is not given the map rows for gaps 12, 13 and 16; Task 4's diff list omits `launch-level-guard.sh` and the technical reference.
- MC-07 (R1-06, probe INV-008): Task 6 says to add a row for PR #933 but S-174 (draft:200) already holds it; Tasks 3 and 4 both add a #943 row; Task 19 counts row IDs, not unique sources.

## Notes

- MC-08: Task 17 says to keep the first plan's lines unchanged and to update the "Not fully re-read" list that sits inside one of them (draft:2371); write the updated list in the new block.
- MC-09: Task 16 names `761.md:33` and `:51` for the `story-lines` section, whose rows are `761.md:55` to `:57`. Those two lines are cited in gap 3 (draft:550, 574, 585), gap 9 (1106, 1124), gap 10 (1179, 1217), the K-3 row (2080, 2082), gap 17 (1812, 1856) and the summary (318, 324, 331), so the notes belong to Tasks 7, 8, 9, 10, 16 and 18, not only 7, 9 and 18.
- MC-10: the "112 issue rows" in Task 17 is the spec's own figure; take the count from `register-recompare.tsv`.
- MC-11: Task 19's "no remaining sentence calls #891 or #698 open" check should exempt dated read records (draft:2023).

## Grounding gaps and what was not verified

- The pin SHA, "40 commits", the 32 changed cited files and every fact at the pin were not re-read by the reviewers (no git access for them); the orchestrator read them (`artifacts/codegraph-grounding.md`).
- The counts in MC-10 were not reproduced by the advocates (111, 113, 114 and 116 were counted depending on what is counted).
- The executor, the calibrator and the sonnet-slot model are one class, so the three-way partition is degraded. The Tier 2 pool had two reviewer classes only.
- `citations_inferred`: 3 (R1-02's inference about PR #952, the Task 15 fast-forward note of reviewer 1, MC-10's counts).

## Recommendation

Repair MC-01, MC-02 and MC-03 on a copy of the plan (Wave 4R, surgical route), then re-review the changed lines. Carry MC-04 to MC-07 as follow-up candidates; MC-05 is the one most likely to cause a stale slot (S8) or search-scope row (U-34) if it is left, and the plan's feed checks (plan:99) are its only guard.
