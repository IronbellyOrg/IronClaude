# Round 1 statement: Variant 2

## Position summary (1-3 sentences)

Variant 2 is the only proposal that is both measured and inside the owner's limit: its exact edits were run against today's scripts over 350 rows with 0 rows going from refused to allowed (probe3.out:93). It closes the `orca-ide` gap in both guards with four line edits in the launch guard and one clause in the worktree guard. Variant 1 breaks the limit by its own admission; Variant 3 refuses a message that is allowed today and was never run.

## Steelman of Variant 1

Variant 1 is the most natural reading of the bug: treat `orca-ide` exactly like `orca` everywhere. In the worktree guard that symmetry catches one form Variants 2 and 3 leave open: a pending harmless `orca` collection followed, after an empty `()`, by `orca-ide worktree create` (its reset would restart the collection). Its launch guard logic gives the same results as Variant 2, and it is honest about its own flaws (variant-1 Risks, lines 31-32).

Critique: the same reset turns `orca worktree create() orca-ide status` from refused to allowed. Run 2 rows 1 and 3 show it refused today (tier1-observation.md:44, 46), and Variant 1 says "That breaks the owner's limit." (variant-1:31). That is disqualifying. It also reuses `LL_SI`, which the script already uses as a word index (launch-level-guard.sh:329, 814, 830, 844, 849), and it edits the condition at line 643 where Variant 2 does not.

## Steelman of Variant 3

Variant 3 has the simplest safety argument for the launch guard: today's block at 643-678 stays byte for byte, so nobody has to reason about a variable inside the pattern. It also treats the two names the same way for quoted messages, which is a defensible rule and errs toward refusing.

Critique: it turns `orca orchestration send ... --body "use orca-ide orchestration send"` from allowed (tier1-observation.md:17) to refused, and its own Risks call that "no gain in safety" (variant-3:33). The reason holds in the script: when the `orca` pattern at line 645 matches, the whole raw command is one send made of plain words and quoted strings with no expansion, so the `orca-ide` text cannot run. "This variant was not run" (variant-3:29), it copies or re-indents about 35 lines of a security script, the check may run twice, and its new flag has no name.

## Strengths claimed (numbered, with evidence)

1. Measured. Run 3 applied exactly Variant 2's edits (tier1-observation.md:59-60): 350 compared, 92 changed, all from allowed to refused (probe3.out:93).
2. The launch guard argument checks out against the script. `LL_SA` and the new `LL_PN` are set on one line per command (584). The check at 643 still runs only when a send or ask word was seen. If any such word was `orca`, `LL_PN` is `orca` and the pattern at 645 is today's text, so the quoted-message rows stay refused (unchanged in Run 3, tier1-observation.md:87). If only `orca-ide` words were seen, today's script adds nothing, so the new check can only add a refusal. The hyphen in `orca-ide` sits outside any bracket, so the pattern needs no escaping, and the group read at 650 keeps its number.
3. The worktree guard clause checks out. Line 145 is reached only for a command word. With a collection pending, `!isorca[o]` is false and the line does what it does today, so Run 2 rows 1 and 3 stay refused. With nothing pending, `fin` returns at line 100 today, so no refusal can be lost.
4. Smallest launch guard change: lines 584, 600, 628, 645; line 643 untouched; `LL_PN` is unused today (a search of the script finds no match).
5. Fullest test plan: fail-first rows, both stay-refused families, stay-allowed rows with lookalikes (`orca-idex`), a name-swapped re-run, the version pins and a stale-6 case.

## Weaknesses identified in other variants (numbered, with evidence)

1. Variant 1 breaks the owner's limit in the worktree guard (variant-1:31; tier1-observation.md:44, 46, 52).
2. Variant 1 reuses `LL_SI`. I could not show a wrong result from it, because line 814 assigns it again before lines 844 and 849 read it, but one name with two meanings in a guard is a trap for the next edit.
3. Variant 1's test plan has no named rows for the `()` reset cases, so its own stated break would not be caught by its tests.
4. Variant 3 adds a refusal with no safety gain and no measurement (variant-3:29, 33).
5. Variant 3's diff is about nine times larger and needs a new timing run under the rule at launch-level-guard.sh:648.

## Concessions

1. Variant 2 leaves one form open that Variant 1 would catch: a harmless pending `orca` collection, an empty `()`, then `orca-ide worktree create` without `--agent`. By my reading of lines 117 and 145 the new clause is false there, so nothing is refused. It is allowed today too, so the owner's limit holds, but the gap is not closed. I did not run this row and did not confirm it is valid shell. The merged plan should add it as a test row and decide.
2. Run 3 covered two of the four session levels and a finite list (tier1-observation.md:89).
3. `orca-ide` stays stricter than `orca` in two corner cases (variant-2:39). That is uneven, kept only because of the owner's limit.
4. Variant 2 line 16 says `LL_PN` is unused; true, but the script does use the similar names `LL_SN` and `LL_SI`, so a clearer name would cost nothing.
5. Variant 3's "today's block untouched" is easier to review than a variable in the pattern. Variant 2 answers with a measurement, not with a simpler proof.

## Per-point positions (one line per point id: `C-001: Variant N - reason`)

S-001: Variant 2 - the only one that argues the owner's limit for both guards.
S-002: Variant 2 - the only one whose exact edits were run (Run 3).
C-001: Variant 2 - same results as Variant 1 with line 643 untouched and a free name; Variant 3 is larger and unrun.
C-002: tie 2 and 3 - the "nothing pending" clause keeps Run 2 rows 1 and 3 refused; Variant 1 flips them.
C-003: Variant 2 - `LL_PN` is free; `LL_SI` is taken; Variant 3 names nothing.
C-004: tie 1 and 2 - keeps a provably harmless message allowed, as today.
C-005: Variant 2 - four line edits, no new bracket, 643 untouched.
C-006: Variant 2 - named rows, version pins, stale-6 case; needs the row from concession 1 added.
C-007: tie 1 and 2 - the raw check runs once.
X-001: tie 2 and 3 - Variant 1 contradicts the owner's limit in its own Risks.
X-002: tie 1 and 2 - Variant 3's refusal has "no gain in safety" by its own words.

## Shared assumption responses (`A-001: ACCEPT|REJECT|QUALIFY - reason`)

A-001: QUALIFY - one extra name is the right scope for this issue, but the plan must say so in writing and list the spellings still unseen (other case, a renamed copy, a name built from a variable) as follow-up.
A-002: ACCEPT - the refusals change, and the variants cite a claim-time version check (orca_worktree.py:1022, which I did not open); staying at 6 would leave old guards in place unnoticed. The reinstall cost is real and stated.
A-003: QUALIFY - line 592 (`b=${w##*/}`) and line 141 (`base(w)`) reduce any word the same way, and Run 3 shows path, `sudo`, `env`, `command`, heredoc and subshell forms refused (probe3.out:1, 59-65, 92); forms outside that list, such as a version suffix after `@` (stripped only for `claude` at line 596), are unmeasured.
