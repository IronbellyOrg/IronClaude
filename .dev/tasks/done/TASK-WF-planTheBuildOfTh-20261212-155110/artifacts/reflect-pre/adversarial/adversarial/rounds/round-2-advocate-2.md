# Round 2: Advocate 2 (Variant 2), rebuttal

## Answers to advocate 1

**C-002.** Strongest version of advocate 1: both cards miss one dependency (V1 misses Task 9, V2 misses Task 12 for Task 13), and the executor ignores the lines anyway. I agree, and I checked `~/.claude/skills/sc-implement-protocol/SKILL.md:89` and `:97` earlier for the ordering. Equal.

**C-007.** Strongest version: the plan forbids push and PR work (plan line 24), Task 18 never fetches, and both refs are 5d639ea68 now, so V1's "runnable now" is correct and V2's fragility is only about later. Counter: `origin/integration` is a remote-tracking ref shared by every worktree of this clone, and other sessions are active here, so a fetch elsewhere can move it during this run without Task 18 doing anything. The failure would be a spurious fail of a criterion, which is recoverable. I keep a small edge for V2 and concede it is a robustness point, not a defect today.

**C-009.** Strongest version: V2's F12 overstates, because Task 12 line 182 already gives a working method ("reverting one string temporarily"), while V1's F6 shows Task 13's check exercises one pattern of about 15. I concede. Variant 1.

**C-013.** I agree with advocate 1's concession and its caveat. V2's "missing-requirement" label is too strong, since section 9 is "Cut or deferred" (design line 301) and carries no edit. The valid part is only that the plan cites none of sections 6, 9 and 12 while INF-001 reads "covered".

**A-002.** Strongest version: V1 tested after-text against real tests (checks 4, 5 and 8: pinned lines, the write-verb regex, the S13 phrases), while V2 only listed the regex shape. I concede V1 a small edge. Neither ran the replacement text through pytest.

**A-003.** I correct my Round 1 row. I wrote that V1's "command checks" were better evidence, but the reflect-reviewer agent has Read, Grep and Glob only, and V2's footer says the same. Neither card ran commands, so there is no difference on this point. Both advocates reject the assumption. Equal.

## What changed in my view

Three things. I withdraw my A-003 reasoning (V1 had no Bash either). I concede C-009 fully and A-002 slightly. I also now describe S-002 as a difference in how many line-cited checks V1 listed, not in tools used. My S-002 row (Variant 1) still stands on that basis.

## Final positions on the 6 split points

| point | superior approach | confidence | one-line evidence |
|---|---|---|---|
| C-002 | Equal | 55 | V1 adds Task 12, V2 covers Task 9; executor orders by document position |
| C-007 | Variant 2 | 55 | The ref is shared across worktrees and can move; merge-base is safer; today V1 is right |
| C-009 | Variant 1 | 58 | Task 13's check exercises one pattern of about 15; plan line 182 already gives the working method V2 wanted |
| C-013 | Variant 2 | 55 | Plan cites none of sections 6, 9, 12; the label is too strong, so it is a Note-level coverage gap |
| A-002 | Variant 1 | 52 | V1 tested after-text against the verb regex, pinned lines and S13 phrases; neither ran pytest |
| A-003 | Equal | 70 | Same model class and same read-only toolset for both cards |

The other 12 points: I still hold my Round 1 positions, except the A-003 row, which is replaced by the table above.
