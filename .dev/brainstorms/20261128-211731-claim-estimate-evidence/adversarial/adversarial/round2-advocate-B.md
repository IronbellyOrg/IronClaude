# Round 2 rebuttal: Variant B advocate

Re-checked read-only on 2026-11-28 at commit 44e877319: `refs/claim.md:27,56,58,60,82`; `SKILL.md:22`; `cli/install_skill.py:52`; `cli/install_skills.py:102`; #721 body line 27; story `721.md:12`. Also re-checked with `gh --repo IronbellyOrg/IronClaude`: 191 closed issues (109 completed, 81 not planned), 567 merged pull requests, the repository's label list, and GraphQL edit history on #721.

## 0. Data claims re-checked

| Claim | Holds? | Recount |
|---|---|---|
| Scout and summary agree in 23 of 24 claims | Holds, but weaker than stated | Only #512 differs. But 14 of the 24 are throwaway live checks (#452 and the 13 issues that each create one `ob-442/T*.txt` file), which any method calls simple. On the 10 real claims it is 9 of 10. |
| 28 of 51 estimates exceed the time from claim to close | Holds (complex 14 of 24, medium 10 of 18, simple 4 of 9) | Parallel agents break the bound only for summed agent-hours, never for the union of active time. Of the 46 issues with a linked merged pull request, only #517 merged before its claim, and #517 is not among the 28. One claim comment in 51 was edited; using the first claim's `createdAt` makes the window longer, so the bias runs the safe way. With the last linked merge as the end: 28 of 46. Two of the 28 are scratch probes (#452, #365), so 26 of 49 without them. 15 of 51 exceed twice the window. What remains assumed: no unrecorded work before the claim, and the hours meant elapsed agent time, not human-equivalent time (A-006). |
| 47 of 567 merged pull requests link an issue | The count holds; the denominator is wrong | Of the 51 claimed, completed issues: 25 have a closing reference, 40 a branch named `issue-<N>`, and 24 a closing keyword in the body. 46 have at least one of the three. Only #452 and #407 have no linked pull request at all. |
| Medium estimates are only 6, 8 or 12 (ten at 8); no simple or medium estimate is above 12; 5 complex estimates are 16 hours or less | Hold | #390, #512, #571, #638, #826 |

Edit history: on #721's edited comment, each `userContentEdits.diff` holds that version's full text (193 and 192 characters), and the oldest version's `editedAt` equals the comment's `createdAt`. This was checked on one comment only.

## 1. Criticisms of B

| # | From | Criticism | Response |
|---|---|---|---|
| 1 | A | The replay checkout breaks the worktree rule | Conceded in Round 1. Use `git show <commit>:<path>`. |
| 2 | A | B has no part boundaries | **Concede.** Adopt A's P1-P5. B's FR-12 belongs to P2, and FR-13 and FR-14 to P3. |
| 3 | A | The pieces sit inside the header | **Concede.** Give them their own section, keeping B's subsystem id and kind for each piece (D2). |
| 4 | A | The floor of 10 is hard-coded | **Concede.** One named constant in `refs/estimate.md`, set by Clay. |
| 5 | A (Round 2) | The probability form | **Concede.** It is a reported back-test arm only, never a launch input. |
| 6 | C | E-A lets unmeasured piece hours decide the route | **Partly concede:** under E-A the route still rests on a guess until an arm passes. **Counter:** today's route already uses one unmeasured number (`claim.md:82`). E-A uses the same quantity, itemised and kept from the scout's guess, so no route changes. C's `unavailable` sends every bug without data to `worktree` (D3). |
| 7 | C | The wall-clock check is conditional | **Counter with data.** The recount in §0 tested the parallel-agent, pre-claim and re-claim assumptions, and none of them explains the 28. The time-basis assumption remains, which is why FR-11 names the basis. |
| 8 | C | "One folder always maps to one entry" can undercount | **Concede.** Longest-prefix entries can split a folder, and each entry names its capability and boundary (D5). |
| 9 | C | A shipped table needs population control | **Concede.** The table header lists `repositories_covered`, and the lookup refuses any other origin. |
| 10 | B (self) | D8 left masking the body hours optional | **Withdrawn.** The body hours are always masked (D7). |

## 2. Updated assessment

**A.** A's Round 2 now agrees with B on the headline (E-A in the meantime) and adds what B lacked: parts, a separate estimate job at one fixed tier, and rolling origin. A's installer facts are correct (`install_skill.py:52` copies the whole folder). We still differ on three points. (a) The arm adopted must be the full rule that ships: p50, then coarser keys, then the breakdown total. Arm C, "class p50 alone", has no fallback and cannot ship. (b) Each piece needs a subsystem id, so that the back-test can score predicted against actual subsystems (A-002). (c) `install_skills.py:102` skips a skill that is already installed unless `--force` is given, so an out-of-date table goes unnoticed unless the basis line shows its date.

**C.** C's strengths stand: the record schema, null in place of zero, immutable rebuilds, and the rule that a re-claim never escalates an agent. I changed my mind on giving each registry entry a capability and on population control. C is still wrong on four points:

- `unavailable` changes routing (D3).
- `not separately measured` pieces fail #721's acceptance criterion ("requires a per-piece hours breakdown", body line 27).
- The table lives at a project-relative path.
- The pointer is unnecessary.

C called the issue counts "not a refreshed inventory"; they are now refreshed, and 191, 109 and 81 all hold.

## 3. Final positions (paste-ready)

**D1 Headline.** `Effort estimate` is always a number. Until a class-based arm passes the pre-registered acceptance rule, it is the breakdown `Total:` (E-A). After an arm passes, it is the p50 at the primary T of the most specific class key with n at or above the floor (type plus complexity, then complexity alone). When no key reaches the floor, it is the breakdown total, with basis `no adopted reference class: worker breakdown total`. The back-test adopts exactly this whole rule as one arm, for all classes or none.
*Versus A:* the same rule. A's "after p50 passes" must mean this whole rule, not arm C.

**D2 Breakdown.** Every piece carries a number: the worker's own estimate. The estimate job writes it before the orchestrator runs the lookup, and the job's input list contains no table path. Each line has the form `- <subsystem id> | <kind> | <h> hours | <text>`, under `## Effort breakdown (worker estimate, not measured)`. `Total:` is the sum of the pieces and is never scaled. A total outside the class range adds `Estimate check:`. Test: changing only the table leaves every piece unchanged.
*Versus A:* B adds the subsystem id and kind on each piece.

**D3 Non-numeric value.** Not allowed. `claim.md:82` checks readability first, "so a bug whose hours cannot be read also gets `worktree`". `unavailable` would also take simple and medium features of 16 hours or less off `full`. The breakdown total always exists, so no claim ever needs an unreadable value. A conservative route for claims without data needs its own Launch level rule clause, approved by Clay. *Agree with A.*

**D4 Thin class.** No median. After the coarser keys are tried, a thin class prints `thin evidence (class <key>, n=<n>, observed <min>-<max> h)`, and a thin class is never the headline. *Agree with A.*

**D5 Subsystem.** Take A's Round 2 D5 as written, and add one rule. Past records are counted from their merged pull request paths, and a new claim from its predicted paths, with the same lookup. The back-test reports the unmapped share and compares predicted with actual counts. *Agree.*

**D6 Table.** Take A's D6 as written:

- The table lives at `<skill base>/data/`; `SKILL.md:22` resolves that for both the installed copy and the dev copy.
- Git is the publish step, and the header carries a manifest.
- The table holds class totals only.
- The per-record dataset lives under `.dev/estimation/` and is never read at claim time.

Add: `Estimate basis:` always prints the snapshot date and the source commit, because `install_skills.py:102` keeps an old copy unless `--force` is given. No pointer file.

**D7 Anchoring channels.** Take A's closed input list and channel table, and add these rules:

- **Iteration story files.** `stories/721.md:12` reads `complexity: Complex; size: L`. A story file is never on the input list, and any excerpt from one passes through the filter.
- **Analysis depth.** `claim.md:60` runs `--depth deep` "when complex", so a report's depth can reveal the route. The filter masks depth markers, or the accuracy job always uses one fixed depth (Clay decides which).
- **Body hours.** The `Effort Estimate (hours)` line in the issue body is always masked.
- **Labels.** The repository has no size labels today, so labels need no rule.

**D8 Back-test.** Rolling origin is the primary split (A), and leave-one-out is a sensitivity row. Add a guard: the pre-registration names a minimum number of tested issues whose class reaches the floor. Below that number the class arm is `not evaluable` and the launch rule stays (B FR-21). The reason: active time here starts on 2026-11-16, and only 29 of the 51 claims came after that date. The other inputs to the replay:

- The claim-time issue text comes from GraphQL edit history plus each comment's `createdAt`.
- Code is read with `git show` at the last `origin/integration` commit before the claim; `integration` is the default branch.
- Scout facts keep only pull requests merged before the claim.
- The clock end comes from a closing reference, an `issue-<N>` branch or a closing keyword, and the record flags which one.

*Versus A:* B adds the guard.

## 4. Changed verdicts

| Point | Old | New | Reason |
|---|---|---|---|
| A-004 | REJECT | QUALIFY | 46 of 51 link a merged pull request through three channels; the 5 others fall back to `closedAt`, flagged |
| C-005 | MERGE: B reports both ends, C keeps separate populations (links sparse) | MERGE: merge end primary through three channels, `closedAt` beside it, close-only issues as their own population | recount in §0 |
| C-001 | MERGE: A's p50 default, B's arms decide | E-A in the meantime; the whole class rule only through the acceptance rule | D1 |
| C-008 | MERGE: includes C's `unavailable` | drops `unavailable`; subsystem id and kind in A's section | `claim.md:82` |
| C-003 | MERGE: B's mirrors, A's unmapped listing | adds C's capability and boundary for each entry, matched by longest prefix | C weakness 3 |
| C-009 | MERGE: A's grep, B's fallback note, C's prior-hours exclusion | adds the fixed-tier estimate job, the story-file and depth channels, and body hours always masked | D7 |
| C-011, X-002 | B (plus A) | rolling origin primary, leave-one-out as sensitivity, plus the guard | A-001 |
| C-012, X-004 | A | A plus observed min-max | A Round 2 |
| C-013 | B (90) | B (80) | 14 of the 24 agreeing claims are trivial |
| C-007 | MERGE: A/B installed path, C's manifest | adds the date and commit to the basis line | `install_skills.py:102` |
