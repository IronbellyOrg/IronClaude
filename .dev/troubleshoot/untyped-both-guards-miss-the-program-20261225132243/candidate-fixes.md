# Candidate fixes (Wave 3 step 4)

All four cards share one diagnosis: three literal name tests know only `orca` (producers P1 `launch-level-guard.sh:600`, P2 `launch-level-guard.sh:645`, P3 `require-orca-worktree-agent.sh:145`). The converged variable was observed in this run (tier1-observation.md Runs 1, 2 and 3), so no cluster is `split-pending`. No two cards assert different mechanisms for the same line.

| # | Fix proposal | Supporting cards (calibrated score) | Verdict |
|---|---|---|---|
| 1 | Tier 1 as written: second flag in the launch guard (named `LL_SI`), and a plain `\|\| b == "orca-ide"` at awk line 145 | tier1-hypothesis.md (0.92) | outlier: refuted for the worktree guard by Run 2 (it would allow `orca worktree create() orca-ide status`, refused today), and the flag name is already used at `launch-level-guard.sh:814` |
| 2 | Launch guard: recognise `orca-ide` at the label and choose the pattern's name so that today's `orca` pattern is used whenever a word `orca` reached the send/ask branch (one variable `LL_PN`, or two flags: same behaviour). Worktree guard: recognise `orca-ide` only when no collection is pending: `(b == "orca-ide" && !isorca[o])` | tier2-security-engineer-hypothesis.md (0.80), tier2-root-cause-analyst-hypothesis.md (0.92), tier2-quality-engineer-hypothesis.md (calibration pending at the time of writing; see tier2-quality-engineer-calibration.md) | consensus; run as scratch copies in Run 3: 350 comparisons, 0 rows from refused to allowed |
| 3 | Launch guard variant "check every flagged name": keep today's check unchanged and add a second independent check for `orca-ide`, refusing when any flagged name's pattern fails. Worktree guard as in fix 2 | named as shape (B) in tier2-root-cause-analyst-hypothesis.md (not that card's recommendation) | competing with fix 2 on mechanism only: also keeps every refusal, newly refuses `orca ... --body "use orca-ide orchestration send"` (allowed today), larger diff |

The two-flag spelling (security, quality) and the one-variable spelling (root cause) of fix 2 give the same verdict for every command: the check runs for a send or ask word of either name, and the name in the pattern is `orca` exactly when a word `orca` reached that branch. They are one proposal.

Wave 4 eligibility: `--depth deep` and three distinct proposals, none `split-pending`: the debate runs on fixes 1, 2 and 3.
