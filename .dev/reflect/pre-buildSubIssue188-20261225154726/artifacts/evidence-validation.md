| Status | Result |
|---|---|
| DONE | Re-read every citation in the merged card, both reviewer cards and the 10 inferred requirement rows: 83 checked, 82 verified, 1 wrong lines, 0 unfounded, none dropped. |
| NEXT | Fix the one citation and the sentences named under M2, M3 and M8 in the merged card. |

My attempt to send this with SendMessage (the tool for messaging other agents) was blocked by the session's launch-level guard (`~/.claude/hooks/launch-level-guard.sh`). I did not retry another way, so this reply is the whole result.

Draft checked: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildSubIssue188-20261225154726/adversarial/merged-output.md`. "Plan" below means the build task file `TASK-WF-buildSubIssue188-20261225-153931.md`.

**Merged findings and notes**

| Id (topic) | Citation results | Verdict |
|---|---|---|
| M1 (archive proof misses a lost file) | All VERIFIED: plan 74-82, 131, 25, 76, 79, 130-132; specification 232; grounding file 29; sub-issue 32. Both quotes are word for word (plan line 74, specification line 232). What the git commands do internally: UNVERIFIABLE_BY_READ. | KEEP |
| M2 (extra eligibility conditions) | VERIFIED: specification 175-181; sub-issue 22-24; plan 40, 55, 103; census script 58-62; saved census 3-3016 (26 rows both with and without the extra conditions). **WRONG_LINES: census script 114-115** (details below). | KEEP_WITH_FIX |
| M3 (starting list never compared) | All VERIFIED: sub-issue 22-26; specification 116; plan 38-42, 45, 55-63, 130; `snapshot-list.tsv` 1-43. | KEEP_WITH_FIX (false sentence) |
| M4 (weak census test) | VERIFIED: plan 45-46; specification 175-179. | KEEP |
| M5 (ruling text match too wide) | VERIFIED: plan 38; census script 63; specification 178; line 9 of `TASK-WF-remediationSourc-20261126-143726/progress.md`. | KEEP |
| M6 (hash record rewritten) | VERIFIED: plan 74, 89. That the object-type check runs before the existing file is looked at is read from sentence order in line 74. | KEEP |
| M7 (second copy never compared) | VERIFIED: plan 127, 133; specification 231-233; sub-issue 35. | KEEP |
| M8 (no step adds the specification files) | VERIFIED: `source.md` 1; plan 114-121. | KEEP_WITH_FIX (wording) |
| INV-003 (case list can change) | VERIFIED: plan 38, 55, 61. | KEEP |
| INV-007 (census and input reader read different folders) | VERIFIED: plan 38, 40, 103; grounding file 28. That line covers the 22 capped cases; it also covers all 26, because the cap keeps at least one case of every package. | KEEP |
| INV-008 (cost of checking files out) | VERIFIED: grounding file 29; plan 74. "Up to 42 proofs" comes from plan line 127, which the note does not cite, and leaves out added reserves. | KEEP |
| C-002 (shared archive is not a defect) | VERIFIED: plan 89. | KEEP |

The other citations under "Checked and found sound" are also VERIFIED: `.gitignore` 171, the four reused functions (`runner_env.py` 155, 159, 175, 181), specification 166 and 462, plan 25.

**Line fix for M2**
- Census script lines 114-115 are cited for "the starting list was built with the same conditions". They only define the filter for printed counts.
- The list is built at `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/snapshot-list.py` line 11.
- Change it in the evidence list, in "The dispute" and in the findings block.

**Wording fixes**
1. M3: "The list is also the only record of each case's three ids that does not come from the new census code" is false. The saved census (`enrichment/case-census.json`, for example lines 2960-2965) records all three ids from the old script, and the list is generated from it (`snapshot-list.py` lines 9-17). The finding still stands without that sentence.
2. M8, and reviewer-1 F5: "The plan lists only the files left out" is not exact. Plan line 116 says the folder "is committed with this change". What is true: no step or acceptance check adds the files or confirms they were added.
3. "Words used below": "the 42 cases with their three snapshot ids" is not quite right. Two rows have "none" as the accepted id (`snapshot-list.tsv` lines 21 and 26).

**A problem with M2's recommended change**
- It says later inputs "are checked where the input reader raises (plan line 103)". That reader does not raise for a missing second review: it returns None. As written, nothing would check for the second review.
- The starting list was built requiring a second review (`snapshot-list.py` line 11). A case newly admitted by M2's change has no git pointer protecting its snapshots, so M3's change would leave it out again.

**Source reviewer cards**

| Finding | Citations | Verdict |
|---|---|---|
| reviewer-1 F1 (archive proof) | 3 VERIFIED; git behaviour UNVERIFIABLE_BY_READ | KEEP |
| reviewer-1 F2 (starting list) | 3 VERIFIED | KEEP |
| reviewer-1 F3 (census test) | 2 VERIFIED | KEEP |
| reviewer-1 F4 (ruling match) | 2 VERIFIED | KEEP |
| reviewer-1 F5 (specification files) | 2 VERIFIED | KEEP_WITH_FIX (wording fix 2) |
| reviewer-2 F1 (starting list) | 3 VERIFIED | KEEP |
| reviewer-2 F2 (extra conditions) | 4 VERIFIED | KEEP |

**Inferred requirement rows** (all quotes are at `source.md` line 1)

| Row | Quoted thing | Result |
|---|---|---|
| INF-001 | add `cases.py` (...) | VERIFIED, word for word |
| INF-002 | `run.py` with the two commands | VERIFIED, word for word |
| INF-003 | `frozen/cases.json` | VERIFIED |
| INF-004 | `frozen/snapshots.json` | VERIFIED |
| INF-005 | `tests/test_cases.py` | VERIFIED |
| INF-006 | exactly as the sub-issue says | VERIFIED, word for word |
| INF-007 | follow the specification and design | VERIFIED; "..." stands for the two file paths |
| INF-008 | No model call. | VERIFIED |
| INF-009 | No file under `src/` changes. | VERIFIED |
| INF-010 | add the specification files | VERIFIED; "..." stands for the folder path and the reason for linking |

**Counts**
- Citations: 83. Verified: 82. Wrong lines: 1. Unfounded: 0. Dropped ids: none.
- Split: merged card 54 (31 in the findings block, which the evidence lists repeat, plus 23 only in the prose), reviewer cards 19, requirement rows 10.

I ran no git or other commands, so the archive-proof behaviour behind M1 is still untested.
