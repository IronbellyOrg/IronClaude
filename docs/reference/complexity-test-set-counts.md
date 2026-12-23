# Complexity test set: method and counts

## In plain words

Background: the [protocol](./complexity-test-set-design.md) says how past issues are rated as Simple, Medium or Complex. This page gives the method used and the counts so far (23 December 2026).

What each answer does: No answer needed.

Risks: these levels are agreement between AI judges, not the truth. They rest on one model family, and the isolation used was weaker than the protocol asks.

## Method

Version 2 of the protocol: two AI judges on different models each give one level from a cleaned evidence packet, with deciding facts and word-for-word quotes. A separate AI reader checks every fact against the packet. A judgment with no confirmed fact counts as "cannot tell". When the two levels differ, a third judge is asked; two equal levels of three settle the case. If no level is then given twice but two different levels stand, a person may rule, marked as assisted. No case has needed that.

The project's rollout manager adopted version 2 under the owner's delegation. The owner has not separately approved the text.

| Role | Served model, read from the transcript |
|---|---|
| Judge 1 | claude-sonnet-5-6 |
| Judge 2 and third judge | claude-opus-5-6 |
| Citation checker | claude-sonnet-5-6 |

## Why version 1 was replaced

In its trial on 16 development cases, the two four-question readers agreed on 9 of 13, under the 80% floor. A direct judge of the same cases matched their level on 5 of 12 and was lower on every miss.

## Adoption comparison

The bar was fixed before any judgment: the two judges give the same level on at least 80% of the rateable practice units outside the 12 used to choose the method, and at most 2% are Simple against Complex. Earlier practice cases also informed the judge instructions, so these units were not all unseen.

| Set | Same level | Needed | Simple against Complex |
|---|---|---|---|
| 94 units outside the 12, before citation checks | 86 | 76 | 0 |
| The same 94, after citation checks | 85 | 76 | 0 (at most 1 allowed) |
| The 12 used to choose the method | 8 | not part of the bar | 0 |

Among the 94, the second judge was higher than the first in 4 splits and lower in 4.

## Practice ratings

A unit is one issue, or one merged change shared by several issues, which gets one rating and no issue-level rating.

| Count | Value |
|---|---|
| Practice issues | 118 |
| Not rated: no clean delivered change | 4 |
| Units rated | 106 (covering 114 issues; 4 units are shared changes covering 12) |
| Simple | 16 |
| Medium | 64 |
| Complex | 26 |
| Settled by the first two judges | 93 |
| Settled by the third judge | 13 (7 Medium, 3 Simple, 3 Complex) |

On the 11 units where both first judgments stood and differed, the third judge sided with the Opus judge 7 times and the Sonnet judge 4 times. The third judge is the same model as judge 2, so splits can lean that way. The other 2 third judgments were called because a citation check failed, not a judge: both first judges had given a level.

| Citation checks | Judge 1 | Judge 2 | Third judge |
|---|---|---|---|
| Deciding facts put to the check | 317 | 315 | 39 |
| Confirmed | 288 | 285 | 28 |

Of 225 checks, 2 were invalid because the checker did not read its whole file. They were kept on record and not run again.

Where the earlier four-question readers had agreed on a level in an uncontaminated reading and citation check, the judges gave the same level on 39 of 59 units. On the other 20 the judges were lower. They were never higher.

## Final set

The final set is sealed: no case in it has been rated.

| Count | Now | By 31 December |
|---|---|---|
| Cases held out before December issues were added, after one was retired | 36 | 36 |
| December issues that are eligible | 34 | 80 |
| December issues that can join the final set | 14 | 43 |
| Final set | 50 | 79 |

- The rollout manager decided, under the owner's delegation, that the eligible December issues join the final set all together. The protocol makes this the owner's decision in its confirmations record, which holds no entry yet.
- The set is to be frozen at 31 December, when it is expected to hold about 79 cases. A total of 50 would not pass the protocol's size check.
- Of the 79, 4 share a merged change, so they get no issue-level rating. That leaves 75 with one.
- The December counts come from scripts only. Packets for cases whose 14-day window is still open must be rebuilt, and the scope check has not been run on any December case, so some may drop.
- Nobody reads or rates a final case before the scoring candidate is locked.
- The rollout manager decided that a case whose title or commit subject stands in an evidence packet a development judge read is retired, and that a bare issue number is not enough. 1 of the 37 earlier held-out cases is retired. The same rule already excluded 3 December issues.

## Limits

- Agreement between AI judges is not the truth. An error that all of them share cannot be seen.
- The pilot of the protocol has not been run, so no level here is a "verified reference" in the protocol's sense. These are development results.
- The second and third judges ran as a search-type helper that had a shell. Their transcripts show they did not use it, but this is weaker isolation than the protocol asks.
- The isolation probes of the protocol have not all passed. Readers in these runs started with a git status snapshot of the repository. A single test reader started in a plain folder outside any repository received none; that is one probe, not a qualification of the route. Readers of December issues must be started that way.
- 2 cases that stay in the final set are named by number, with nothing else about them, inside packets that development judges read.
- The judge instructions do not forbid weighing amounts or counts, such as the number of review findings. Hours are removed from the packets.
- The practice issues are the ones used while designing the method, not a random sample.
- A filing-point and claim-point split, the other figures of the protocol and any scorer comparison have not been produced.

## Fingerprints and checks

| Item | SHA-256 |
|---|---|
| Judge instructions | `4ce9b214d93513053e08b3b13ae061cb1069845f33c3d2d114cff6591d153f28` |
| Eligibility rule, version 1 | `c5853f6cf49c33f5a3d8b3873dbc88032d711f721ca4233aa2f2df70ab3886b8` |
| Eligibility rule, version 2 additions | `a5b2d5329788dcc2c198594b52f838e4db8a063095195803a05fc9b36f8b1473` |
| Manifest of the version 2 run | `76121130719faa11d225d6767b5c725abee40e5cfd092f88d270a6bf4d425287` |
| Held-out side before December | `7fda2189b9ee019309891744e5652e180dc0faa8a279b778eb2de51bfbdfba53` |
| Release manifest of 23 December | `02c98a8d1cc1795c41b426142ba70723129237158612be2ace4c2dca913d4bb1` |

Packets, replies, case lists and levels per issue are private. `scripts/complexity_manifest_check.py` checks the private release manifest and fails on a missing or changed input, a work group on both sides of the split, or a sealed case that is marked exposed or already answered. It checks the marks the manifest builder set; it does not find exposure by itself. On 23 December it passed for 299 files, 248 development cases and 79 sealed cases. The release manifest is rebuilt and checked again at the 31 December freeze.
