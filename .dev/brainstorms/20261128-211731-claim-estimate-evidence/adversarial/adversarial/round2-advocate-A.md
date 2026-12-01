# Round 2 rebuttal: Variant A advocate

Every file:line below was re-read at commit 44e877319. On GitHub (read-only): #721's body and comments, and GraphQL `userContentEdits` on #721 (history is readable: the body has 0 edits, one comment has 2).

## 1. Criticisms of A

| # | From | Criticism | Response |
|---|---|---|---|
| 1 | B | A measured nothing and marked the Complexity field fill UNVERIFIED, although one query answers it | **Concede.** B's counts (73 closed issues carry the field, 46 of them completed) and RC1-RC5 replace A's §1-2 evidence. |
| 2 | B | The clock start, "earliest of, in precedence order", is ambiguous | **Concede.** Fix: the start is the earliest timestamp among the listed events. The order only breaks ties and names `start_kind`. A start before the claim comment is kept and flagged `pre-claim`. |
| 3 | B | A fixes the p50 headline before the back-test and has no branch for failure | **Concede.** Fixed in D1: p50 is one arm, adopted only through B's acceptance rule. When no arm passes, the launch rule stays (B FR-21). |
| 4 | B | Classes keyed on past labels inherit their upward bias | **Concede.** Fix: no class key uses a recorded label. Past records are keyed by the same lookup over their merged-PR paths; a new claim by its predicted paths; the back-test reports predicted against actual subsystem counts (A-002). |
| 5 | C | Falling back to the breakdown total when the class is thin passes a guess off as "thin evidence" | **Partly concede.** The label was wrong; the basis now reads `no adopted reference class: worker breakdown total`. **Counter:** the alternative, C's `unavailable`, is unreadable, and `refs/claim.md:82` sends that to `worktree` "first, so a bug whose hours cannot be read also gets `worktree`" (pinned at test line 907). The breakdown total is today's number, itemised, so no route changes. With coarser keys the fallback fires only when the repository has no table. |
| 6 | C | One registry entry can hide several contracts that share a folder | **Concede** the gap. Fixed in D5: each entry names its capability and boundary, and longer path prefixes split a folder into several entries. |
| 7 | C | Shipping a table does not show that it fits another repository | **Covered, now tightened.** A FR-9 already prints `no reference class for <repo>`. The table header now lists `repositories_covered`, and the lookup refuses any other origin repository. |
| 8 | C (X-001) | Numeric pieces are "invented allocations" | **Counter.** A's pieces are the worker's own estimates, written before any class figure exists (A §3 step 1). They are never shares of the median. D2 makes this structural. |

## 2. Updated view of B and C

**B.** Changed my mind on circular classes (now a rule) and on the undefined headline (D1 now gives an interim one). Unchanged: B has no part boundaries, and its probability form should be a reported arm only, since A and C list a calibrated-probability model as a non-goal.

**C.** Changed my mind on folders with several contracts, the population guard, and descriptive data for thin classes (D4). Unchanged:

- `unavailable` still sends bugs to `worktree`, which C itself calls "a separate launch-policy change".
- `not separately measured` pieces allow a summary with no numeric piece, which fails #721's acceptance criterion ("requires a per-piece hours breakdown", issue body).
- The pointer is not needed (D6).
- A capability judged on each claim cannot be grep-tested; C concedes it "needs executable examples".

## 3. Final positions (paste-ready rules)

**D1 Headline.** `Effort estimate` is always a number. Until the class-p50 arm passes the pre-registered acceptance rule, it is the breakdown `Total:`, and `Estimate basis:` shows the class line for information. After p50 passes, it is the p50 at the primary T of the most specific class key with n at or above the floor (type plus complexity, then complexity alone). When no key reaches the floor or the repository has no table, it is the breakdown total, with basis `no adopted reference class: worker breakdown total`.
*I expect C to disagree* (median always, else `unavailable`). B should accept: this is E-A until E-B passes.

**D2 Breakdown.** Every piece carries a number: the worker's own estimate, written before any class figure exists, because the orchestrator runs the lookup only after the estimate job returns; the class statistic is never divided among pieces. The heading says `worker estimate, not measured`. `Total:` is the sum of the pieces, never scaled to the headline; a total outside the class range adds `Estimate check:`.
*I expect C to disagree* (it allows `not separately measured`).

**D3 Non-numeric value.** Not allowed. `refs/claim.md:82` sends an unreadable value to `worktree` before the bug check, so `unavailable` would take every no-data bug off `full`. A conservative route for no-data claims needs its own explicit clause in the Launch level rule, approved by Clay (A D-6), with its own case for bugs.
*I expect C to disagree.*

**D4 Thin class.** A thin class prints `thin evidence (class <key>, n=<n>, observed <min>-<max> h)`. It shows no median and no quantiles, and it is never the headline. The lookup tries coarser keys before declaring a class thin.
*I expect C to disagree* (it allows a descriptive median).

**D5 Subsystem.** A subsystem is one entry in the repository's subsystem registry. Each entry has a name, a one-line capability, the contract or persistent state it owns, and its path prefixes. A source path, its tests, its sync copy, its plugin mirror and any doc that restates it all map to the source's entry. A change's count is the number of distinct entries matched by longest prefix among its paths. An unmatched path counts as `unmapped:<top folder>` and is listed. The capability is judged once, when the entry is added in a reviewed PR, never per claim. Tests: every entry has a non-empty capability and boundary; one folder counts 1; a source, its test and its mirror count 1; two entries in one folder count 2; an unmatched path is listed.

*I expect mild disagreement from C* (it judges the capability on each claim).

**D6 Table.** The class table is a file in the skill folder, read at `<skill base>/data/`, the same way the skill already runs `<skill base>/scripts/` (`SKILL.md:22`). The installer copies the whole skill folder (`install_skill.py:52`) and replaces an existing copy only with `--force` (`install_skills.py:102`). So the table changes only through a reviewed PR and a reinstall: git is the atomic publish, and the installed version is the pointer. Its header carries C's manifest fields (`schema_version`, source commit, dataset hash, snapshot date, `repositories_covered`, policies). It holds class totals only, with no issue numbers, and is rebuilt byte for byte from committed inputs. The per-record dataset stays in a project path (proposed `.dev/estimation/`) and is never read at claim time.

*I expect C to disagree* (it wants a project-relative snapshot with an atomic `current.json` pointer).

**D7 Anchoring channels.** Wave 4 splits: the accuracy job reads everything, as today; a separate estimate job, at one fixed tier whatever the scout guessed, reads only `estimate-input.md` (written by a deterministic filter) and `refs/estimate.md`. Tests: its input list holds none of the channels below, plus A FR-17's grep test and C's invariance fixture on the lookup.

| Channel | Evidence | Rule |
|---|---|---|
| Scout `First guesses` | `scout-report.md:35-38` | moved to a routing file only the orchestrator reads |
| Worker job titles and t1 description | `t1.md:21`, `t2.md:21`, `t1.md:3` ("complex claims") | routing clause deleted; the estimate job has its own neutral text |
| Wave 4 routing text, reached through the rubric link | `claim.md:56`; `issue-summary.md:8` | definitions move to `refs/estimate.md` |
| T2 fallback note | `claim.md:56`; `issue-summary.md:3` | the orchestrator adds the note after the worker returns; the template comment is deleted |
| Effort and complexity lines in the issue body | `issue-feature-complex.md:64-67` | masked by the filter |
| Complexity issue field | `create.md:36` | never fetched for the estimate job |
| Comments | fetched `claim.md:27`, read `claim.md:58` | comments with the claim marker (they carry `Effort estimate` and `Complexity`, `claim-comment.md:10-11`) or the accuracy-check marker are dropped whole. All others, such as #721's review comment `Complexity / size: Complex / L` (2026-11-24), go through the filter, which masks lines naming complexity, effort, size, hours or a T-shirt size |
| Earlier run files in `<D>` on a re-claim | Wave 0 reuses `<D>` | left off the input list |
| Analysis reports from the accuracy pass | `claim.md:60` | sent through the same filter |
| Spawn prompt | `claim.md:56` | carries the job, repo, number and the two paths only |

*I expect B to disagree in part* (its D8 leaves masking the body hours optional).

**D8 Back-test.** The primary split is rolling origin: each tested issue's table is built only from issues that ended before its claim time, so it sees neither itself nor the future. Leave-one-out is a sensitivity row only. Code is read with `git show <last origin/integration commit before the claim>:<path>`, with no checkout. The body and comments as of claim time come from GraphQL `userContentEdits` and each comment's `createdAt` (whether each edit holds the full text is UNVERIFIED). Scout facts keep only pull requests merged before the claim, then the D7 filter runs. An issue whose text cannot be rebuilt is reported separately and is not replayed.

*I expect B to disagree* (it makes leave-one-out primary, though it conceded era effects).

## 4. Changed verdicts

| Point | Old | New | Reason |
|---|---|---|---|
| C-001 | MERGE: B's E-A or E-B, chosen by the back-test; A's fallback and `Estimate check:` | MERGE: E-A is the interim headline; p50 only after it passes B's rule; the fallback is labelled honestly | B concession 3; C weakness 1 |
| C-003 | MERGE: A's map plus B's mirror rule | adds C's capability and boundary for each entry, matched by longest prefix | C weakness 3 |
| C-004 | MERGE: A's precedence plus B's `updatedAt` | the earliest event wins; the order only breaks ties | B weakness 1 |
| C-009 | MERGE: A's routing file, B's fallback fix, C's fixture | adds a separate fixed-tier estimate job and a comment filter | `claim.md:58`; #721's comment |
| C-011 | MERGE: B's rule, A's `git show` and refusal guard | adds rolling origin as primary, leave-one-out as sensitivity | A-001; B concession 7 |
| C-012, X-004 | A | MERGE: A's no point statistic plus C's n and observed min-max | C's descriptive point |
| C-014 | MERGE: C's publishing rules, B's hash, A's adapters | keeps C's schema, immutability and byte-for-byte rebuild; drops the atomic pointer | the installer makes the package version the pointer |
