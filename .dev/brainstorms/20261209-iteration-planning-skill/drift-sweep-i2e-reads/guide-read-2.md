sha256 of the file the reader was given: 1ae2373ff03022ce15babc97d05145e2aa251f4a930fffd7af73c21773377a5b
reader prompt: ./artifacts/reader-prompts/guide-read-2.md

| Status | Result |
|---|---|
| DONE | Read the iteration-plan section (lines 463 to 509) of `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/docs/user-guide/commands.md` against the skill code. Sent the full report to team-lead. |
| NEXT | None. |

I found no place where the text states something the code contradicts. I found two omissions and six wording notes. Paths below are under `src/superclaude/skills/sc-iteration-plan-protocol/`.

**Omissions**
- **No link pairs (O1).** The text describes link reports and a link review as always happening. When the driver finds no candidate pairs, it records `no-pairs`, starts no link workers, and wave 4 ends with no link review (`scripts/iterplan.py:1265-1274`, `scripts/lib/state.py:809-816`).
- **Plan review at its cap with no open Decision row (O2).** The text says the line "must name every open Decision row". With zero open Decision rows at the cap, no approval line is accepted. `brief` refuses first, and `ruling approve` gives E-ITER-REVIEW-STALE (`scripts/iterplan.py:2148-2164`, `2300-2308`).

**Wording only (N1 to N6)**
- Only waves 8 and 12 get the "not built" record line. The refresh has none.
- Tasks can be merged on a `task-merge` ruling.
- A row can end without a write: left alone, drift, restricted, closed or failed.
- `--take-over` also marks started jobs abandoned and removes their pointers.
- The permission tightening covers every file under the run folder and happens in every verb that opens a run, not only `--status`.
- "Up to three rounds" is the default; the ledger's `cap_reviews` sets the cap.

**What held.** I checked these against the code and found no disagreement:
- the approval-line grammar and order, and the `accept-findings` rules;
- every `apply --approved` refusal listed in the text;
- `ready-check`;
- the iteration pick;
- the run folder name and `E-ITER-RUN-LOCKED`;
- `--resume`, `--take-over` and `--amend-config` in full;
- `--status`;
- the result block, and the partial outcome from unbuilt waves 8 and 12.

I did not read the worker agent file, the guard script, `refs/review.md` (so I could not check whether the skill ever sets a cap other than 3), the `Approved` guard in `gh.py`, or anything under `.dev/` or `tests/`.
