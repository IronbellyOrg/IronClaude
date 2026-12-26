# Round 1 statement: Variant 3

## Position summary (1-3 sentences)

Variant 3 is safe: it keeps the owner's limit in both guards, and its worktree guard edit is the same correct clause as Variant 2. Its launch guard edit is heavier than Variant 2's, refuses one message that is allowed today with no safety gain, and was never run. I recommend Variant 2 as the base, with Variant 3's "today's check is untouched" reasoning kept as the review argument.

## Steelman of Variant 1

Variant 1 is the smallest idea: one more flag and one more name in each guard, so both names are treated alike everywhere. Its launch guard edit gives the same results as Variant 2 (name is `orca` when `LL_SA=1`, else `orca-ide`). It is also honest: its own Risks section reports that its worktree guard edit breaks the owner's limit, and that its flag name is taken.

Critique: the worktree guard edit is refuted by a captured run. `orca worktree create() orca-ide status` is refused today (tier1-observation.md:44), and Variant 1 applies the line-145 reset to `orca-ide`, which wipes the pending `worktree create`, as a second `orca` does today (tier1-observation.md:45, allowed). That turns a refusal into an allow. The flag name `LL_SI` is already used in launch-level-guard.sh at lines 277, 329, 814, 830, 844 and 849.

## Steelman of Variant 2

Variant 2 changes four lines in the launch guard, leaves line 643 alone, and adds no bracket to the pattern, so the group read at line 650 keeps its number. Its safety argument is sound against the script text: whenever a word `orca` reaches line 628, `LL_PN` is `orca` and the pattern is today's text; in every other case today's script adds nothing, and classes are only appended. It is the only variant that was run: 350 comparisons, 92 changed, 0 from refused to allowed (probe3.out:93).

Critique: I looked for a command where the edit behaves differently from its claim and found none in the script text. I checked: the three quoted-message rows (the `orca` pattern fails on a command starting with `orca-ide`), a `--to` under `orca-ide` (refused at line 666), two `orca-ide` sends joined by `;` (probe3.out:12, refused) and a bare `orca-ide` word as an option value (refused by the `*)` arm at lines 630-632). Remaining limits are the ones it states itself: a finite corpus and two of four session levels.

## Strengths claimed (numbered, with evidence)

1. Owner's limit holds by construction in the launch guard. Today's block at lines 643-678 runs unchanged, so it adds `ESCAPE` in exactly today's cases; the second check and the label can only add classes (`LL_CLASSES+=` at lines 627-632, 678). No reasoning about the order in which words are met is needed.
2. Correct worktree guard clause, shared with Variant 2: `b == "orca-ide" && !isorca[o]`. With a collection pending the clause is false, so Run 2 rows 1 and 3 stay refused (tier1-observation.md:44, 46). Run 3 measured this exact clause: 36 new refusals, 0 new allows.
3. Both names are treated alike for cross-name quoted messages (U-004). This is tidy but has low value.
4. Honest disclosure: the variant states it was not run and that its extra refusal brings "no gain in safety".

## Weaknesses identified in other variants (numbered, with evidence)

1. Variant 1, worktree guard: breaks the owner's limit (see steelman critique; tier1-observation.md:44-46, 52).
2. Variant 1, launch guard: `LL_SI` carries two meanings in one security script. Line 814 sets it again before lines 844 and 849 read it, so I see no wrong result, but the reuse invites a later mistake.
3. Variant 1: no measured run of its own edits, and a four-bullet test plan with no named rows.
4. Variant 2: its proof depends on a variable set as a side effect inside the word loop, which is harder to review than an untouched block. This is a review cost, not a defect.
5. Variant 2: after the fix a body naming a forbidden `orca-ide` call, and `which orca-ide`, are refused (probe3.out:28). All three variants share this.

## Concessions

1. C-004 and X-002: Variant 3 refuses `orca orchestration send ... --body "use orca-ide orchestration send"`, allowed today (tier1-observation.md:17). When the `orca` pattern passes, the whole command is already proven to be one send of plain words and quoted strings. The refusal buys nothing. Variant 3 is wrong here.
2. C-005: "stays byte for byte" and "a loop over the flagged names" cannot both hold; a loop re-indents the block, a copy duplicates about 35 lines.
3. C-007: the check may run twice. Each run is bounded (8192 bytes, 64 arguments, line 648), but the time was not measured.
4. S-002 and C-006: no run, an unnamed flag, and a test plan borrowed from Variant 2.
5. Strength 1 does not beat Variant 2 in results: both keep every refusal, and Variant 2 has the measurement.

## Per-point positions (one line per point id: `C-001: Variant N - reason`)

S-001: Variant 2 - the only one that argues the owner's limit for both guards.
S-002: Variant 2 - the only one whose edits were run (probe3.out:93).
C-001: Variant 2 - same safety as Variant 3 with four line edits; Variant 3 is safe but heavier.
C-002: tie 2 and 3 - the "nothing pending" clause keeps Run 2 rows refused.
C-003: Variant 2 - `LL_PN` has no hit in the script; `LL_SI` is taken; Variant 3 names nothing.
C-004: tie 1 and 2 - the message stays allowed; Variant 3's refusal has no safety gain.
C-005: Variant 2 - smallest diff, line 643 and the pattern groups untouched.
C-006: Variant 2 - named rows, version pins, a stale-6 case, lookalikes.
C-007: tie 1 and 2 - the check runs once.
X-001: tie 2 and 3 - both keep the limit; Variant 1 breaks it by its own admission.
X-002: tie 1 and 2 - allowed is right; nothing is gained by refusing.

## Shared assumption responses (`A-001: ACCEPT|REJECT|QUALIFY - reason`)

A-001: QUALIFY - One name is the right scope for this fix, but other spellings stay unseen and that must be written down as a known gap. The lookalike row `orca-idex` in Variant 2's test plan should be kept to pin the boundary.
A-002: ACCEPT - The version at line 10 is what the claim-time check compares, so a behaviour change without a new number would leave old guards in place silently. The reinstall cost is real and each variant states it.
A-003: QUALIFY - It holds where I could read: line 592 strips the path for any word, `base()` and `iswrap()` (worktree guard lines 86 and 142) are name-neutral, and Run 3 shows path, `sudo`, `env` and `command` forms refused (probe3.out:1, 59, 64, 70, 92). I did not read the launch guard's normalise block before line 580, so quoted forms there rest on the test rows, not on my reading.
