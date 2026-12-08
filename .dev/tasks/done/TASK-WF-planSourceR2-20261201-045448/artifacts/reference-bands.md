# Reference bands (Task 4)

Fixed before any factor score is written. The bands come from outcome evidence only: the `pr` block of `facts.json`, comment and review counts, the referenced issues and what the closing text says. The text of the issue body was not used for done items; for the answered-no items the headings and numbered lists of the body were used only to count options and decisions.

## Rule for the reference band

The band is the highest one any listed criterion reaches. Counted areas, lines and the file list are the facts from `facts.json` (areas by the rule of Task 1; `tests` and `meta` never count).

- Complex: 4 or more counted areas; or 300 or more counted lines changed (additions plus deletions in counted areas); or 2 or more pull requests (in this repository or another) named by the issue or its closing text; or 10 or more comments; or a pull request whose file list was cut at 100 files with 100 or more changed files and 5 or more commits.
- Medium: 2 or 3 counted areas; or 100 to 299 counted lines; or 6 to 9 comments; or a closing note or result comment (not a backlog review, status review or claim summary, which only plan) that records 3 or more distinct steps done; or a cut file list with 100 or more changed files.
- Simple: none of the above.
- answered-no items (no work was done, the closure is the answer): count = options + decisions the body asks for + owner comments. An owner comment is a comment by the owner (clayphi, or the ironbelly account on the owner's instruction) that records a decision, an instruction or the closure; agent-written accuracy checks, claim summaries, backlog reviews and status reviews, and notes of third parties, are not owner comments. 3 or fewer Simple, 4 to 8 Medium, 9 or more Complex. The counts were read from headings and numbered lists, so they are approximate.

## Limits and disclosures

- Labels were written by one agent (the main agent of this run). Nobody else has checked them.
- 9 of 36 items are Simple, 15 are Medium, 12 are Complex. Simple items 324 and 239 rest on no evidence beyond the closure, and 545, 387 and 523 have no work PR and only a plan in their last comment, so they are Simple on thin evidence.
- A cut file list (305, 375) hides the size over counted areas; those two rest on the file count and commits.
- Breadth-heavy mechanical sweeps (60, 926) reach Complex by the area criterion although the work per file was small. This is a known limit of outcome evidence.
- Items marked weak have a last comment that is a backlog review, status review or claim summary, not a closing note (545, 387, 523, and the claim summaries 926, 438, 375, 922); the plan steps in such a comment are not counted for any item. The backlog reviews of 387, 523 and 723 and the claim summaries of 438, 375 and 922 contain a Complexity or size word of an earlier agent; it was seen and not used.
- 723: its closing text says closed as a duplicate of #702 (GitHub records NOT_PLANNED, so Task 3 kept it). It is kept as answered-no and flagged weak; Task 6 reports it with the answered-no group.
- The split is by position in the Task 3 order: every third item (positions 3, 6, ..., 36) is `holdout` (12 items), the other 24 are `fit`.

## Bands

| pos | item | kind | band | outcome | split | criterion reached | evidence |
|---|---|---|---|---|---|---|---|
| 1 | 545 | bug | Simple | done | fit | none reached | no work PR (closing PR 640 is a release PR, skipped); 2 comments; last comment is a status review with 3 planned steps about one docstring in one file, which is a plan and not a closing note, so the steps are not counted (weak) |
| 2 | 404 | bug | Simple | done | fit | none reached | PR 410: 1 file, no counted area, 1 commit, 1 review; 0 comments; no closing text |
| 3 | 387 | bug | Simple | done | holdout | none reached | no linked PR; 3 comments; last comment is a backlog review with 4 planned steps over the hook, its plugin copy, tests and docs, which is a plan and not a closing note, so the steps are not counted (weak); refs 357, 359 |
| 4 | 517 | bug | Complex | done | fit | 10+ comments | no linked PR; 11 comments; closing text: fix shipped in PR 865, checked live on 2026-11-26, gateway-side option 3 not planned (owner decision) |
| 5 | 780 | bug | Medium | done | fit | 6-9 comments | PR 914: 2 files, no counted area, 2 commits, 3 reviews; 6 comments; closing text: cause found in Orca's stored project id, nothing changed in this repository |
| 6 | 607 | bug | Medium | done | holdout | 100-299 counted lines | PR 630: 6 files, area skills/ccsession-tag, +223/-12, 3 commits, 1 review; 1 comment |
| 7 | 566 | bug | Complex | done | fit | 2+ pull requests | no linked PR; closing text names PR 739 and PR 756; 9 comments; criteria on resume context, request settings, output discovery and regression tests |
| 8 | 456 | bug | Medium | done | fit | 2-3 counted areas | PR 499: 57 files, areas pr_submit and skills/sc-pr-submit-protocol, +180/-11, 2 commits, 6 reviews; 0 comments |
| 9 | 926 | feature | Complex | done | holdout | 4+ counted areas | PR 947: 99 files, 4 areas (cli/review, docs, skills/ccsession-tag, skills/sc-implement-protocol), +109/-47, 1 commit, 1 review; 2 comments |
| 10 | 523 | feature | Simple | done | fit | none reached | no linked PR here (the dependency is a Coder PR); 2 comments; last comment is a backlog review with 4 planned steps over ccsession JSON, review data, tests and docs, which is a plan and not a closing note, so the steps are not counted (weak) |
| 11 | 330 | feature | Medium | done | fit | 2-3 counted areas | PR 358: 99 files, areas cli and docs, +92/-7, 1 commit, 4 reviews; 0 comments |
| 12 | 438 | feature | Complex | done | holdout | 4+ counted areas | PR 486: 102 files, 5 areas (agents, commands, core, docs, skills/sc-issue-protocol), +159/-91, 3 commits, 3 reviews; 2 comments |
| 13 | 305 | feature | Complex | done | fit | file list cut, 100+ files, 5+ commits | PR 378: 308 changed files, list cut at 100 with none in a counted area, 6 commits, 13 reviews; 0 comments; size over counted areas unknown |
| 14 | 323 | feature | Complex | done | fit | 10+ comments | no linked PR here; closing text lists 5 pull requests in IronbellyOrg/Coder; 36 comments |
| 15 | 375 | feature | Medium | done | holdout | file list cut, 100+ files | PR 428: 166 changed files, list cut at 100 with none in a counted area, 4 commits, 10 reviews; 2 comments; size over counted areas unknown |
| 16 | 891 | feature | Complex | done | fit | 2+ pull requests | no linked PR; closing text names PR 944 and PR 946 and four Medium follow-ups; 4 comments; 10 referenced issues |
| 17 | 922 | task | Medium | done | fit | 2-3 counted areas | PR 941: 74 files, 3 areas (cli/review, docs, skills/ccsession-tag), +78/-45, 1 commit, 2 reviews; 2 comments |
| 18 | 610 | task | Medium | done | holdout | 2-3 counted areas | PR 871: 69 files, areas docs and skills/sc-troubleshoot-protocol, +6/-2, 1 commit, 1 review; 5 comments; closing text: 3 cues added and checked by hand |
| 19 | 703 | task | Medium | done | fit | 6-9 comments | no linked PR; closing text names PR 903, 6 new tests, 4 plugin copies, 5 steps; 6 comments |
| 20 | 60 | task | Complex | done | fit | 4+ counted areas | PR 83: 97 files, 8 areas (cli, cli/audit, cli/cleanup_audit, cli/cli_portify, cli/roadmap, cli/sprint, cli/tasklist, scripts), +91/-81, 6 commits, 1 review; 0 comments; a mechanical lint sweep that is wide but shallow |
| 21 | 324 | task | Simple | done | holdout | none reached | no PR, 0 comments, no closing text, no referenced issue: no outcome evidence beyond the closure (weak) |
| 22 | 239 | task | Simple | done | fit | none reached | no PR, 0 comments, no closing text, no referenced issue: no outcome evidence beyond the closure (weak) |
| 23 | 357 | feature | Complex | done | fit | 300+ counted lines | PR 359: 76 files, 3 areas (cli, hooks, skills/sc-troubleshoot-protocol), +359/-1, 6 commits, 16 reviews; 0 comments |
| 24 | 290 | decision | Medium | done | holdout | 6-9 comments | no linked PR; closing text names PR 874 (routing guide, its twin, contribution docs, forms, template, deck card); 9 comments |
| 25 | 289 | decision | Medium | done | fit | 2-3 counted areas | PR 896: 54 files, areas core and docs, +7/-7, 2 commits, 6 reviews; 9 comments; the owner decided six open questions |
| 26 | 580 | decision | Medium | answered-no | fit | answered-no count 4-8 | closed by the owner without building; options 2 (build a rule-based pruner or drop it), done-when items 3, owner comments 1 (the closing evidence summary): count 6; closing text: the free rule baseline beat live Jev on retention |
| 27 | 551 | decision | Complex | answered-no | holdout | answered-no count 9+ | closed as not planned, dropped for now on the owner's instruction; 11 restrictions to decide, owner comments 1 (the closing note; the status review is an agent's): count 12; body of 8468 characters |
| 28 | 723 | decision | Medium | answered-no | fit | answered-no count 4-8 | closing text says closed as a duplicate of #702 with the plan copied there, so it is not a clean answer of no (weak); proposal parts 4, decision 1, owner comments 1 (the closing note; the backlog review is an agent's): count 6 |
| 29 | 826 | decision | Complex | done | fit | 2+ pull requests | no linked PR; closing text names PR 866, PR 831 and PR 897, rehearsal passed, rulesets live; 7 comments |
| 30 | 571 | decision | Complex | done | holdout | 10+ comments | no linked PR; 37 comments; 19 referenced issues; umbrella closed with three leftovers split into issues 867, 868 and 869 |
| 31 | 444 | question | Simple | answered-no | fit | answered-no count 3 or fewer | closed as not planned after a status review, the evaluation was not done; proposal 1, decision 1, owner comments 0 (all 3 comments are an agent's accuracy check, claim summary and status review): count 2 |
| 32 | 463 | question | Simple | answered-no | fit | answered-no count 3 or fewer | closed by the owner as not needed now, no research completed; proposal 1, decision 1, owner comments 1 (the closing note; the other 2 are an agent's): count 3 |
| 33 | 320 | question | Medium | answered-no | holdout | answered-no count 4-8 | closed as no longer wanted on the owner's instruction; 6 comparison asks, owner comments 1 (the closing note; the status review is an agent's): count 7 |
| 34 | 574 | question | Medium | done | fit | closing text of 3+ steps | no linked PR; 1 comment: verdict REJECT with measured results on development and held-out fixtures and two baselines (4 distinct steps) |
| 35 | 575 | question | Medium | done | fit | closing text of 3+ steps | no linked PR; 1 comment: verdict REJECT with measured results on model-visible text and two baselines (3+ distinct steps) |
| 36 | 573 | question | Simple | answered-no | holdout | answered-no count 3 or fewer | closed by Clay's decision, optional input to #571 and #572; options 1, decision 1, owner comments 1 (Clay's closing note; IB-Lea's note is a third party's and the status review an agent's): count 3 |
