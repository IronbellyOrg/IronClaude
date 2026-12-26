# Round 1 statement: Variant 1 advocate

## Position summary (1-3 sentences)

Variant 1's launch guard edit is sound and, by reading, behaves the same as Variant 2's. Its worktree guard edit breaks the owner's limit and must be replaced by the "nothing pending" clause of Variants 2 and 3. Variant 1 should not be adopted as written.

## Steelman of Variant 2

Variant 2 changes the fewest things that can go wrong: line 643 stays as it is, one unused variable (`LL_PN`) carries the name, and the pattern gains no bracket, so the group read at `launch-level-guard.sh:650` is unchanged. It is the only variant that was run: probe3.out ends `TOTAL compared=350 changed=92 refused-today-now-allowed=0`. It also gives a written reason why each guard can only add refusals. All of that is right.

Critique: its proof is a finite list at two of four session levels (its own Risks). Its Risks miss one row that stays allowed: `orca-ide worktree create() orca status` is allowed today (tier1-observation.md Run 2 row 4) and is absent from the changed rows in probe3.out, because the later word `orca` still resets the collection at `require-orca-worktree-agent.sh:145`. That is today's hole for `orca` too, so it is no regression, but the fix does not close it and the variant does not say so.

## Steelman of Variant 3

Variant 3 has the simplest safety argument for the launch guard: today's check for `orca` is not edited, so it adds `ESCAPE` exactly as today, and a second check can only add more. Nobody has to reason about how one variable flips between two names. It treats both names alike, and it takes Variant 2's correct worktree clause.

Critique: it "was not run" (its own Evidence). It turns `orca orchestration send --body "use orca-ide orchestration send"` from allowed (Run 1, row 9 of the launch list) to refused, and its own Risks call that "no gain in safety". "Stays byte for byte" does not fit "a loop", since a loop re-indents lines 643-678. It leaves the new flag unnamed and the timing unmeasured against the limit noted at `launch-level-guard.sh:648`.

## Strengths claimed (numbered, with evidence)

1. Launch guard behaviour matches Variant 2. Variant 1 runs the raw check when either flag is set and uses `orca` when `LL_SA=1`. Variant 2 sets `LL_SA=1` for both names and sets `LL_PN=orca` when an `orca` send is seen. Both pick `orca` exactly when a word `orca` with send or ask reached line 628, else `orca-ide`. So the quoted-message rows stay refused and the cross-name body stays allowed (C-004). This is by reading only; Variant 1 was not run.
2. The raw check runs once (C-007) and the launch diff is four line edits with no new bracket (C-005).
3. It is honest about its own faults: its Risks state the worktree regression and the name clash before anyone else did (U-005).

## Weaknesses identified in other variants (numbered, with evidence)

1. Variants 2 and 3: `orca-ide worktree create() orca status` stays allowed after the fix (Run 2 row 4; not in probe3.out's changed rows). Neither variant lists it as a risk or a test row.
2. Variant 2: Run 3 covers two of four session levels and a hand-built list, so "0 newly allowed" is measured, not proven, for the other two levels.
3. Variant 3: one new refusal of a command allowed today, with no safety gain by its own words (X-002).
4. Variant 3: about 35 lines copied or looped in a security script, an unnamed flag, no run, and a possible double pass of the raw check (C-005, C-007).

## Concessions

1. Worktree guard (C-002, X-001): Variant 1 is wrong. `|| b == "orca-ide"` runs the reset at line 145 on a pending collection. Run 2 shows `orca worktree create() orca-ide status` and `orca worktree create --name x() orca-ide status` refused today; Variant 1 would allow both. That breaks the owner's limit. Variant 1's own Risks say so.
2. Flag name (C-003): `LL_SI` is already a word index, set at `launch-level-guard.sh:814` and `:830` and read at `:329`, `:844`, `:849`. Line 814 assigns it again before those reads, so I expect no wrong result, but I did not run it, and two meanings for one name in a security script is a defect. `LL_PN` is unused (grep finds no hit).
3. Line 643: Variant 1 edits the condition; Variant 2 gets the same result without touching it. Variant 2 is the cleaner form.
4. Evidence and tests (S-001, S-002, C-006): Variant 1 has no argument for the owner's limit, no run of its own edits, and four unnamed test bullets. Its "old against new: no row from refused to allowed" test would fail on its own worktree edit.

## Per-point positions (one line per point id: `C-001: Variant N - reason`)

S-001: Variant 2 - the only one that argues the owner's limit for both guards.
S-002: Variant 2 - the only one whose edits were run (probe3.out, 0 newly allowed).
C-001: Variant 2 - same behaviour as Variant 1 by reading, with line 643 untouched and an unused name.
C-002: tie 2 and 3 - `!isorca[o]` keeps a pending collection; Variant 1's form resets it.
C-003: Variant 2 - `LL_PN` is free; `LL_SI` is taken; Variant 3 names nothing.
C-004: tie 1 and 2 - both keep the cross-name body allowed, as today.
C-005: Variant 2 - four edits, 643 unchanged; Variant 1 is close; Variant 3 is about 35 lines.
C-006: Variant 2 - named rows, version pins, lookalikes, timing row.
C-007: tie 1 and 2 - one pass of the raw check.
X-001: tie 2 and 3 - Variant 1 contradicts the owner's limit by its own admission.
X-002: tie 1 and 2 - allowed today, no safety reason to refuse.

## Shared assumption responses (`A-001: ACCEPT|REJECT|QUALIFY - reason`)

A-001: QUALIFY - `orca-ide` is the name the report is about, so one name is the right scope. The merged fix should state in its Risks that other spellings stay unseen, in the way the script already notes misses at `launch-level-guard.sh:582`.
A-002: ACCEPT - the guard refuses new commands, and the version stamp at line 10 is what the claim-time check compares, so staying at 6 would leave old guards in place unnoticed. I did not open the claim-time check file; I rely on the pins the variants cite.
A-003: ACCEPT - the launch guard takes the base word at line 592 (`b=${w##*/}`) before the label, and the worktree guard calls `base(w)` and handles wrappers at lines 141-143 before line 145, with no test of the name. probe3.out confirms it for the `/usr/local/bin/`, `sudo`, `command` and `env` forms.
