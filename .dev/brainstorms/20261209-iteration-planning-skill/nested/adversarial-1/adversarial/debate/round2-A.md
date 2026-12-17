Status: complete

# Round 2 debate: Advocate A (opus:architect)

### Response to criticisms

Sources of the criticisms: B's "Weaknesses in Variant A" (`debate/round1-B.md` lines 34 to 41) and per-point notes; C's "Weaknesses in Variant A" (`debate/round1-C.md` lines 21 to 27) and per-point notes. V1 line numbers are of `variant-1-opus-architect.md`, re-read this round.

1. **B1: the review cap has two exits (a fourth review, a relayed approval). CONCEDE.** A's rulings table has `review-extra` "allows one review beyond the cap" (V1 line 355) and the cap paragraph offers it (V1 line 421); G12 lets "a coordinator ... relay the approver's words" (V1 line 413), while A's own gate rule says "another agent's message passes nothing" (V1 line 398). IronClaude's routing guide sets the precedent the other way: "stop after 2 fix cycles (3 reviews) and decide with the open blocking findings" (`src/superclaude/core/HOW-WE-WORK.md` line 60). Fix: drop `review-extra` and the relay; take B's "no fourth review" and B's typed approval line (X-003, X-005, C-063).
2. **B2: the template test is described wrongly. PARTLY REBUT, PARTLY CONCEDE.** Rebut: the existing stub-first check never reads A's folder. `check_templates_stub_first(skill_dir)` (`tests/skills/test_coordinator_protocol.py` line 183) is called only with `SKILL_DIR`, which is `sc-coordinator-protocol` (lines 17 and 386), and with a copy of it (line 473); no other test imports it (grep of `tests/`). A's sentence refers to A's own `test_iteration_plan_protocol.py`, which pins "stub-first templates with only the four handoff exemptions" (V1 line 531). So B's claim (and my own Round 1 concession 4) that A "fails" the coordinator test is wrong. Concede the real defect: A's rule says Status lines belong to files "a worker or the session fills" (V1 line 362), but its prompt templates are filled by scripts (`@@NAME@@`, same line) and its brief and message templates by verbs, so the test's "only four exemptions" contradicts A's own rule. B's three folders (C-059) remain the cleaner design.
3. **B3: the default run folder is not known to survive a rebuild. PARTLY CONCEDE.** A marks it UNVERIFIED itself and makes `run_root` a config field for that reason (V1 line 614). Rebut the comparison: B's in-checkout default survives only if the checkout does (equally UNVERIFIED), and in any project other than IronClaude it puts raw issue bodies of repositories with different readers in a folder with no ignore entry (IronClaude's `.gitignore` has no `.dev/iterations` line, `diff-analysis.md` line 11; B adds one to IronClaude only, B s12.5 item 10). C conceded this point (`round1-C.md` line 44). C-004 and X-016 stay A, with survival still UNVERIFIED.
4. **B4: the router budget has no slack. CONCEDE the margin, REBUT the comparison.** A's estimate is "about 126 lines; this is an estimate, not a count" (V1 line 679) with a stated fallback (V1 line 680). B carries 12 waves and 25 codes with no estimate at all (`diff-analysis.md` line 207, A-008). C-049 stays B because B verified the 60-line ref cap and moved tables to `data/`, not because A's budget is worse than B's.
5. **B5: the leaving-person removal is the widest write. CONCEDE.** "One `assignee-remove` row for every open issue in every configured repository still assigned to that login" (V1 line 261) reaches issues no plan row touches. C's exact removals win (C-046, X-009).
6. **B6: no plan-and-decisions record. CONCEDE.** The seed lists "plan and decisions record" first among the outputs both runs produced (`seed-brief.md` line 25). A spreads it over `record.md`, `approval-brief.md` and `rulings.tsv`; B's one `PLAN.md` meets the seed (C-061).
7. **B7: the hand-edit rule is not mechanically checkable. CONCEDE.** "When a kept edit changes a decided answer, a route or a gate, the session records the matching ... ruling" (V1 line 455) is a judgment, and step 2 needs a network read of the `pr_role` branch (V1 line 454). B's hashed fence is local and testable (C-073).
8. **B8a and C6: "four waits only" against a wave 4 review cap (X-023). CONCEDE.** V1 line 24 lists the review cap at wave 9 only, yet G5 at wave 4 uses "the cap rule of G10" (V1 line 406) and `prepare qa --target links` can exit 5 (V1 line 311). Fix, taken from C's X-023 note: the closed list names four wait kinds, and the review-cap kind applies to every review target. A's protocol test, which pins `DECISION NEEDED:` "only for the four waits" (V1 line 531), then pins kinds, not wave numbers. This fix keeps A's independent link synthesis review, so I withdraw Round 1 concession 5 (see C-016, C-079).
9. **B8b: no `completion` kind in A's dependency grammar. CONCEDE.** A's factor row credits run B with a "completion constraint" (V1 line 194) and its grammar has `hard`, `partial`, `conditional`, `after-state`, `planned-order` only (same line). C's record has it (C-040).
10. **B, C-080 and C-082: M26 marked "designed in" with nothing built. CONCEDE.** B's non-goal with the claim's existing estimator is the honest verdict.
11. **B, C-063, C-093 and X-005: free approval words, relay allowed. CONCEDE.** See item 1. Because A allows a relay (V1 line 413), A's Round 1 claim that "all three accept only verbatim recorded words" (my C-093 note) was too generous to A; C-093 moves to B.
12. **B, C-092: "A names files by read time". REBUT.** Contradiction 11 was two byte-identical status files under two dates (`diff-analysis.md` line 130). In A a status file can only come from the `status` verb, which reads live and writes "a new file per call, named by its read time" (V1 lines 329 and 387), and the verb can run at any time through `--status`. B's "Checked at" check (V2 line 223) covers its one wave 9 report, and B has no status invocation (C-020). A stays.
13. **B, C-077: "A fixes `daily`". REBUT.** In run B "each story keeps its own base branch (`integration` for 85, `main` for 44)" (`procedure-review.md` line 246), and M1 is a "per-repository default branch read live" (same file line 265): every observed base was its repository's default, which is A's `daily` role. B's per-repository `base_role` adds a field whose only observed value is the one A already uses. A stays.
14. **B, C-086: A's pair score lacks evidence. PARTLY REBUT, CONCEDE the outcome.** A's numbers are run B's own `xlink-pairs.sh` (digest B line 55, read in Round 1), so they have provenance. But three shared title words plus one identifier score 5, under A's threshold of 6 (V1 line 314), so A loses a pair the three-word rule keeps. C-086 stays B.
15. **B, C-056, C-062, C-072, C-081, C-095, C-096: B's better backup, schema file, published set, lost check, replay test and result keys. CONCEDE**, as in my Round 1 table; nothing in Round 1 changed these.
16. **C1: `apply` lacks a persisted intent and third-value handling (C-069). PARTLY REBUT, CONCEDE the decision.** Rebut: A reads the current value before every write and "writes only when it differs" (V1 line 338), so a rerun after a timeout that in fact succeeded finds the value set and writes nothing; for these set-type writes the ambiguity resolves on rerun. Concede: A writes whenever the current value differs from the approved target, so a third value set by another person is overwritten, and with no intent record A cannot tell its own half-finished write from someone else's change. C's journal wins.
17. **C2: the path from a failed review to approval is underspecified (X-002). CONCEDE.** At the cap A offers "approval that names the open findings" (V1 line 421), but `ruling approve` refuses while "wave 9 has not ended" (V1 line 324) and `brief` refuses "unless wave 9 ended" (V1 line 326), so A's own verbs cannot record the answer A offers. B's `accept-findings`, which records the acceptance and "does not pass G4", is the consistent form.
18. **C3: moving a hand edit into notes can leave the old answer in force (C-073). CONCEDE.** Until the session records the ruling, the generated section holds the old answer and the notes section the new one, two answers in one file. Same outcome as item 7.
19. **C4: blanket removal of a departing person's assignments (X-009). CONCEDE.** Same as item 5.
20. **C5: A's prefix display keys act as primary keys (C-012). CONCEDE.** C's canonical `(repository full name, issue number)` plus node id separates identity from display; A's prefix scheme is still the better display alias.
21. **C7: the 90 second quiet rule has no stated mechanism (A-005). PARTLY CONCEDE.** A defines "quiet" (V1 line 50) but names no verb that measures it. Rebut that the rule needs a Monitor tool: this session's Bash tool description says foreground `sleep` is blocked and that `run_in_background` re-invokes the session when the command exits, so a background until-loop over the file's modification time measures it with Bash alone. Fix: one verb, `iterplan quiet <file>`, exits 0 once the file is 90 s old. Whether a skill whose `allowed-tools` says `Bash` may use the background option is UNVERIFIED.
22. **C, C-003: a board title is ambiguous; use the option id. REBUT.** A resolves the title live at intake and stops with `E-ITER-NO-ITERATION` when it is not on the board (V1 line 305); people read titles, not option ids. Recording the resolved option id in `facts.json` answers C's rename concern without making the person type an id. A stays.
23. **C, C-006, C-008, X-020: print the block on every refusal and put the marker inside it. REBUT.** The coordinator prints no block for a worker refusal (`sc-coordinator-protocol/SKILL.md` line 87), ends a wait message with `DECISION NEEDED:` (line 104) and prints the block "when the workflow ends and also when the session stops early" (`refs/return-contract.md` line 12); all re-read this round. A matches it.
24. **B and C, C-068: writing blocked-by links adds surface and can stop `/sc:issue --claim`. REBUT.** Clay asked on 25 Nov for "GitHub blocked-by links, and the claim changed to read them (PR 850)" (`procedure-review.md` line 220, section 7.3 "Rework driven by the owner"). The claim stops only on blockers whose `state` is `open` (`sc-issue-protocol/refs/claim.md` line 46), so a link between two approved stories blocks the dependent claim only until its hard prerequisite closes, which is what a hard dependency means. A writes only `hard` edges between two approved stories (V1 line 650), which avoids run B's partial-block reason (V1 line 648). I take B's idea of making it a named approval class as a merge refinement.
25. **C, C-050: per-verb receipts are more explicit. PARTLY CONCEDE.** C's receipt (verb, generation, input and output hashes, status, errors) is a finer record and should be the storage format. A stays the winner because its "Ends when" cells are functions pinned by its protocol test ("every row has an `ends_<wave>()` function", V1 line 531), which is the seed's checkability test ("wave table with 'Ends when'", `seed-brief.md` line 44).
26. **C, C-074: answers belong in the message. REBUT.** A's message template already carries "what needs you along the way (gates that name you, between-people pairs, restricted writes you must make)" (V1 line 383), every owner-facing question says "what, why, the recommendation and one line per answer", enforced by `check map` and `check handoffs` (V1 line 394), and the message is finalized with the apply results (V1 line 459). C's rule (V3 line 183) has no checker or finalization step. I merge C's clause "not buried in a linked file".

### Updated assessment of B and C

**B, steelman.** B's Round 1 file is the most candid of the three: it conceded eight defects of its own (`round1-B.md` lines 56 to 63: the impossible relations-before-buckets order, two one-writer breaks, a ladder its tools cannot run, the picked-up contradiction, the refresh cap reset, the double "last" line, an invented 30-minute window, seven write classes) and still showed that its test, approval and template mechanics are the most checkable. Its Round 1 points that hold up under re-reading: the approval line copied from IronClaude's own `approval_line.py` pattern (C-063), the paired-negative test table and the full-run replay (C-095, U-009), the three template classes (C-059, now for a better reason than the one B gave), the `PLAN.md` record the seed asks for (C-061), and the branch fallback that the seed's own config list supports ("branch names by role", `seed-brief.md` line 24; X-011). B also framed the weights decision better than A: four kinds of action (filter, tier, sort key, gate) and the finding that no defect was a mis-ranking (V2 line 112), which is why I move C-034 to B.

**What B's defence changed.** (a) C-034 from NONE to B (V2 line 112). (b) C-093 from NONE to B, because A's relay (V1 line 413) means A does not in fact bind authority to the person's own typed words. (c) C-064 from B to NONE: B itself says its refresh path reopens the cap (`round1-B.md` line 60), and C-064's own row includes that path (`diff-analysis.md` line 102), so no single variant is right on the cap; the merge is B's "no fourth review" with `accept-findings` plus C's "refresh cannot reset the cap on the same finding". What B's defence did not change: B's evidence for C-059 was misread (the coordinator test reads only the coordinator folder, item 2 above), and B's rule 12 still excludes every large question-carrying issue (V2 line 129) against its own "A question never excludes" (V2 line 132), so C-039 stays A.

**C, steelman.** C wrote the most careful outward-write contract and was right about the places where A is loose: the cap-to-approval path that A's own verbs cannot record (X-002), the 90 s rule that needs a named mechanism (A-005), the wave 4 review cap that breaks A's wait list (X-023), and the hand edit that can leave two answers in a story (C-073). C's Round 1 also argued, against my own Round 1 concession, that A's independent synthesis review should stay because mechanical checks cannot judge (`round1-C.md` line 33), with run B's synthesis reviewer finding 8 blocking contradictions (V1 line 406). C conceded twelve points of its own (`round1-C.md` lines 38 to 49), including the impossible bucket order, the open-question format, the fixed time zone and the missing bucket template.

**What C's defence changed.** (a) C-016 and C-079 from B to A: C's X-023 framing (wait kinds by target, `round1-C.md` line 190) removes the only reason I gave for dropping A's synthesis review, and both other advocates rate the independent review as the better design. (b) C-074 from NONE to A after checking that A already enforces C's answer-line rule (V1 line 394) and adds a checker and a finalization step C lacks. (c) A-004 from REJECT to QUALIFY: C and B describe the same remedy I do (recorded fixtures plus an opt-in live smoke test), which is a condition on the assumption, not a rejection of it. What C's defence did not change: C-068 (owner evidence for hard blocked-by links, item 24), C-003 (titles resolved live), C-006 and C-008 (coordinator precedent), C-077 (run B's bases were the repository defaults).

**Where the three of us now converge.** On the eight unresolved points my final tokens are: C-013 B, C-034 B, C-050 A, C-064 NONE, C-074 A, C-077 A, C-092 A, C-093 B. Four of those (C-034, C-064, C-074, C-093) now match another advocate's Round 1 token. On the points where I stood alone against the other two in Round 1, I moved on C-016, C-079, X-021 and A-004, and I hold C-025 and C-068 with the evidence given in the table.

### New evidence

All paths are under `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/`, read-only, this round.

1. **The existing stub-first check reads only the coordinator's own folder.** `tests/skills/test_coordinator_protocol.py` line 17 sets `SKILL_DIR` to `src/superclaude/skills/sc-coordinator-protocol`; `check_templates_stub_first(skill_dir)` (line 183) is called at line 386 with `SKILL_DIR` and at line 473 with a copy; a grep of `tests/` finds no other caller or import. Its body also requires `<!-- fill -->` two lines after every `## ` header and a completion comment on the last line (lines 187 to 196), a shape no prompt or handoff template has. Effect: C-059 is decided by each new skill's own test, not by this one; B's three folders still win because A's own test text (V1 line 531) and A's own Status-line rule (V1 line 362) disagree.
2. **Clay asked for blocked-by links.** `.dev/brainstorms/20261209-iteration-planning-skill/procedure-review.md` line 220, section 7.3 "Rework driven by the owner", item 4: "25 Nov: ... GitHub blocked-by links, and the claim changed to read them (PR 850) before the iteration was pushed." Line 129 of the same file: 16 links were written on 25 Nov by an unrecorded command. Effect: C-068.
3. **The claim blocks only while a blocker is open.** `src/superclaude/skills/sc-issue-protocol/refs/claim.md` line 46 runs the `dependencies/blocked_by` query with `select(.state == "open")` and stops `E-BLOCKED` only on such a line; an unreadable query continues with a "could not run" line. Effect: C-068, C-088.
4. **Run B's story bases were the repository defaults.** `procedure-review.md` line 246: "each story keeps its own base branch (`integration` for 85, `main` for 44)"; line 265 (M1): "per-repository default branch read live". Effect: C-077.
5. **The seed lists themes and branch names among config contents.** `.dev/brainstorms/20261209-iteration-planning-skill/seed-brief.md` line 24 (Known Context Q4): "one config file (members, GitHub logins, roles, capacity and split, repository list with access, branch names by role, iteration and milestone naming, owned areas, themes)". This supports B on X-011 (my token already B). It is a counterweight to A on C-032 and X-012; I keep A there because the line is an inventory of inputs the brief names, while themes were rebuilt each iteration (17, then 20, V1 s4), and the stable part (owned areas) is in A's config.
6. **Central time is a ruling of this team, not of the skill.** `seed-brief.md` line 28 (Q8, "what Clay fixed") includes "Central time", and line 2 makes the skill "for whatever team a single config file names". Effect: C-025 and X-021 favour a required configurable zone (A and B), with this team's config holding `America/Chicago` (A's own example does, V1 line 148).
7. **The review-cap precedent in IronClaude.** `src/superclaude/core/HOW-WE-WORK.md` line 60: "stop after 2 fix cycles (3 reviews) and decide with the open blocking findings". A person decides with the findings open; no fourth review is run. Effect: X-002 and X-003 (B), C-064 (NONE, merge).
8. **A's own verbs cannot record A's cap answer.** V1 line 421 offers "approval that names the open findings"; V1 line 324 (`ruling approve` refuses when "wave 9 has not ended") and V1 line 326 (`brief` exit 4 unless wave 9 ended). Effect: X-002.
9. **Reference forms.** V1 line 297: `lib/render.py` renders an issue only, `<repository> #<number> (<one-line title>)`. V2 line 38: "A pull request is written `<repo> PR <number>`." V3 line 38: "Every human reference includes repository, number, short title and link." Effect: C-013 (B covers the pull request form that story Scope lines need; A's check 17, V1 line 334, already requires links in stories).
10. **B's rule 12 against its own question rule.** V2 line 129: rule 12 "Anything else tier 3: out, `needs-decision-big`"; V2 line 132: "A question never excludes, delays, stages or orders an issue". Effect: C-039 stays A; B's decision paragraph on weights (V2 line 112) is still the best-argued, so C-034 goes to B.
11. **A already has C's answer-line rule.** V1 line 394 ("every question says what, why, the recommendation and one line per answer (H R15)", enforced by `check map` checks 18 to 20 and `check handoffs`), V1 line 383 (`message.md` content and its two checkers). V3 line 183 states the rule with no checker. Effect: C-074.
12. **Coordinator precedent, re-read.** `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` line 87 (no block for `E-COORD-NOT-A-PERSON-SESSION`), line 104 (`DECISION NEEDED:` ends the wait message); `refs/return-contract.md` line 12 (block printed when the workflow ends or the session stops early). `allowed-tools` of the coordinator is `Read, Write, Edit, Bash` (SKILL.md line 4); `sc-issue-protocol` lists `Task` and `Skill` (its SKILL.md line 4); only `sc-swarm-wizard-protocol` lists `Monitor` (its SKILL.md line 7). Effect: C-006, C-008, X-020, X-015.
13. **A Bash-only way to measure "quiet".** This session's Bash tool description says "Foreground `sleep` is blocked" and that `run_in_background` "re-invokes you when it exits". A background until-loop that exits when the file's modification time is 90 s old therefore needs no Monitor tool. This is a fact about this session's tool, not a repository file; whether an installed skill's `allowed-tools: Bash` entry permits the background option is UNVERIFIED. Effect: A-005, C-058.

### Shared-assumption responses

A-001: REJECT - all three advocates agree that auth status plus repository push does not prove Project write rights; intake must probe the writer's Project write capability at wave 0 and show an unknown or restricted result in the brief before approval (the exact API field for fine-grained tokens is UNVERIFIED).
A-002: QUALIFY - reading `orgs/<org>/issue-fields` is fine where the feature exists; the sort must tell an unset value (sorted after the lowest, flagged on the card) from an unreadable endpoint (stop at wave 0), with the key as the last tie-break, as C's response also asks.
A-003: QUALIFY - the identity file can be fetched without a checkout through the repository contents API from the live default branch, the only ref knowable before roles resolve; the reader records that ref, and the identity-file work must agree to this bootstrap (format still UNVERIFIED).
A-004: QUALIFY - CHANGED from REJECT: the assumption holds only on a condition the variants do not state, namely fixtures scrubbed from recorded live responses (organization fields, Project v2 GraphQL, sub-issues, dependencies) plus C's opt-in authorized live smoke test; B and C state the same remedy, so this is a qualification, not a rejection.
A-005: QUALIFY - "quiet for 90 s" is measurable with Bash alone by a verb that compares the file's modification time with now, run in a background until-loop (this session's Bash tool blocks only foreground `sleep`); every variant must name that verb, or the rule silently becomes "the checker passed"; whether an installed skill's `Bash` entry permits the background option is UNVERIFIED.

### Per-point positions

| Point | Winner | Note |
|---|---|---|
| S-001 | A | Design stance names where scaffolding is allowed and the coordinator and closeout models, as the seed requires; merge B's founding finding. |
| S-002 | B | Distinct short prefixes make citations checkable; C overloads R three ways. |
| S-003 | B | Per-row Answers cells at 559 lines; A carries similar sources in more lines; C drops per-row sources. |
| S-004 | B | Numbered sub-parts (8.1, 10.3, 12.4) allow exact cross-references; A uses bold labels, C none. |
| S-005 | A | Name column, where each Iteration 4 step went, order-change note and a sourced Dropped table. |
| S-006 | A | Per-verb Reads and Writes table is what makes one writer per file checkable. |
| S-007 | B | P1 to P17 and H1 to H12 with ids and a From column; A's 22 checks are a numbered paragraph; C has no catalogue. |
| S-008 | A | One gate row per wave with passer and on-failure; merge B's "what the gates do not cover". |
| S-009 | B | Class, Written to and Checker columns plus T1 to T8; see C-059 for the template classes. |
| S-010 | B | Paired negative per test file, the defect-class matrix and a Wave column on errors. |
| S-011 | B | A and B meet the seed format (seed line 42); B adds the person's-decisions list; C fails it (C concedes). |
| S-012 | B | The lead tally lets a reader check all 34 verdicts at once, and B's tally is accurate (C-082). |
| C-001 | A | `docs/designs/sc-iteration-plan.md` follows the `docs/designs/sc-closeout.md` precedent; C gives no path. |
| C-002 | A | Adds `--status` for M24 and a usage stop for `--resume` with `--config`; B has no status mode. |
| C-003 | A | Title resolved live and refused if absent (V1 line 305); people read titles, not option ids; record the resolved id. |
| C-004 | A | Outside every checkout: other projects have no ignore entry for raw bodies (diff line 11); survival UNVERIFIED either way; C concedes. |
| C-005 | A | Frozen `config.lock.json` with a reported change is deterministic; B is silent, C's refresh path is unspecified. |
| C-006 | A | No block on a worker refusal matches coordinator `SKILL.md` line 87, re-read this round. |
| C-007 | A | A closed list of wait kinds is testable; fix the X-023 slip by applying the review-cap kind to every target. |
| C-008 | A | Matches `refs/return-contract.md` line 12 and coordinator `SKILL.md` line 104; B conflicts with itself (X-020). |
| C-009 | NONE | A and B have the same list, both pinned by test; C's open list is weaker; not a contest between A and B. |
| C-010 | A | Most complete Will Not: no commit, push, PR, worktree, Priority, literal, Orca link flag or secret. |
| C-011 | A | Names umbrella, board item and blocked-by link as objects; all three create no epic or feature issue. |
| C-012 | C | Canonical (repository, number) plus node id separates identity from display; keep A's prefix as the display alias. |
| C-013 | B | Only B renders a pull request as `<repo> PR <number>` (V2 line 38), which Scope lines need; A's render rule covers issues only (V1 line 297). |
| C-014 | A | The only wave order that can run; B and C need buckets before they are built (X-001; both concede). |
| C-015 | A | Themes come before the cross-issue slices made of whole themes; B and C invert it. |
| C-016 | A | CHANGED: keep A's independent synthesis review; run B's reviewer found 8 blocking contradictions (V1 line 406), and the X-023 wait is fixed by wait kinds per target, not by dropping the review. |
| C-017 | B | A logged `no-pairs` skip is explicit and cheap; A spends a worker on an empty slice. |
| C-018 | A | Wave 1 placement feeds cards and themes and is rechecked inside `live` before brief and apply. |
| C-019 | A | Resumes at the first stale wave by hash, reads every named pull request, keeps carried and owner-added keys. |
| C-020 | A | The only variant with an invocation that writes a fresh status report from live reads. |
| C-021 | A | Dropped table gives reason and source per item; C keeps waves A and F. |
| C-022 | A | User-level default per the issue-watch precedent, and a missing file stops; adopt B's example file. |
| C-023 | C | One organization plus an explicit fork-parent refusal; A's owner list is unrequested generality. |
| C-024 | A | One active approver; C's list widens who can authorize writes with no recorded need. |
| C-025 | A | Required IANA zone, and logs keep UTC (V1 line 110), one thing B lacks; this team's config holds Central (seed line 28). |
| C-026 | B | Every repository per member and the stricter of config and live binds; A keeps config when live is unreadable. |
| C-027 | B | A configured `writer` checked against the running account stops the wrong account before work. |
| C-028 | A | Closed tags plus a card `needs` field give the filter something to match; B has no capability data, C no source. |
| C-029 | A | Share only breaks ties, so no target invites padding or sum-to-one failures. |
| C-030 | B | Nine closed exclude tags encode the light-load rulings directly. |
| C-031 | A | Card judgment decides the area and title words only cross-check, catching the #926 class. |
| C-032 | A | Themes per run (17, then 20); seed line 24 lists themes among config inputs, but owned areas carry the stable part. |
| C-033 | A | Deny list plus structural patterns (non-variable `--repo`, five-digit runs) catch unknown literals. |
| C-034 | B | CHANGED: "not a contest" was too quick; B's four-action framing and its "no defect was a mis-ranking" evidence (V2 line 112) is the best-argued no-weights decision; its rule 12 slip is scored in C-039. |
| C-035 | A | Gate kind, area, needs and open-questions each answer a recorded defect; C names no new field. |
| C-036 | A | Gate kind is card data and `check cards` refuses a gate answered in the work; B's per-hold ruling adds waits. |
| C-037 | A | In-progress work stays in with its person and a Scope line; B removes it yet promises story text (B concedes). |
| C-038 | A | Carry-over outranks card rules and a hard dependency on an out issue becomes an "after" line; C's conflict waits on a ruling. |
| C-039 | A | Only no-answer L and XL issues leave; B's rule 12 (V2 line 129) excludes answered large questions against its own line 132. |
| C-040 | C | Evidence on every edge plus `completion` and world-state waits; A lacks `completion` although its own row credits run B with it (V1 line 194). |
| C-041 | A | The only variant that says live blocked-by links count as `hard` and win over the card. |
| C-042 | B | Adds Clay's R3 kind tie-break (gap, enhancement, bug) with its citation; A omits it. |
| C-043 | A | Eligibility as a filter, then ongoing work before areas; B lets worker-made person rows outrank owned areas. |
| C-044 | A | The higher rule decides and a conflict becomes a "between people" line; B turns worker adjustments into owner-rank rows. |
| C-045 | B | A `no-writer` reason and a listed row is simpler than A's session ruling plus resume, with the same visibility. |
| C-046 | C | Exact approved removals only; A blanket-removes everywhere (V1 line 261), B keeps leaving people as candidates. |
| C-047 | A | Per-kind recorder rules and approver quotes enforced by script; merge C's before and after fields. |
| C-048 | A | One driver whose modules each carry one defect-driven rule; C's driver is close but less specified; B has none. |
| C-049 | B | Verified 60-line ref cap and long tables in `data/`; A's 126-line estimate leaves one line (V1 line 679). |
| C-050 | A | One `ends_<wave>()` per row, pinned by A's protocol test (V1 line 531), makes the seed's "Ends when" executable; store results in C's per-verb receipt. |
| C-051 | A | Six shared exit codes, each with the session's next action; C's per-error numbers mix checks and guards. |
| C-052 | B | A Wave column and a two-way check against `data/error-codes.json`; C's 12 codes hide causes. |
| C-053 | C | An exclusive lock whose stale recovery must prove no writer remains, never by age; A's pid lock is close. |
| C-054 | C | The current pointer moves only on a complete snapshot; add A's second live count. |
| C-055 | A | Remote branch names work from any machine; B's local worktree read sees one machine. |
| C-056 | B | `--rebuild` backs up the old output first, a recovery path A lacks. |
| C-057 | A | One writer per file, pinned by a test; B breaks it on `questions.tsv` (X-018, B concedes). |
| C-058 | A | Drops a ladder that needs a monitor and a message tool the list lacks; name a background mtime verb for quiet (A-005). |
| C-059 | B | Three folders keep prompts and published files out of the stub-first class; the coordinator test reads only its own folder (test lines 17, 386), so A's real defect is its own test against its own rule (V1 lines 362, 531). |
| C-060 | A | General steps stay once in the claim skill's `next-steps.md`; case steps stay in each story; nothing new is duplicated. |
| C-061 | B | One `PLAN.md` is the "plan and decisions record" the seed lists (seed line 25); A spreads it over several files. |
| C-062 | B | `data/tsv-schemas.json` with every read and write going through it; A only promises header rows. |
| C-063 | B | Exact approval line on the `approval_line.py` pattern, with write classes, and a bare yes refused; A takes free words. |
| C-064 | NONE | CHANGED: the row spans the refresh path too (diff line 102); B allows a refresh to reopen the cap (B concedes), C allows a fourth review; merge B's no fourth review and `accept-findings` with C's no-reset rule (HOW-WE-WORK line 60). |
| C-065 | A | "Live newer than the last build" is an ordering check a script runs, plus `live` inside apply; B's 30 minutes is invented (B concedes). |
| C-066 | NONE | Not a contest: all three forbid any exempt change after a PASS. |
| C-067 | A | A person opens the PR with `/sc:pr-submit`, and `publish-prep` binds the tree to the approved hash; C submits it itself. |
| C-068 | A | Clay asked for blocked-by links on 25 Nov (procedure-review line 220); the claim blocks only while the blocker is open (claim.md line 46); A writes only `hard` edges between approved stories; add B's approval class. |
| C-069 | C | Intent persisted before each call and a third observed value never overwritten; A's read-first rerun settles timeouts but overwrites a third value. |
| C-070 | C | Required capability, observed refusal and proposed owner per row make the most actionable restricted list. |
| C-071 | A | A named handoff repository with separate PR and read roles fits any team; B publishes wherever the session runs. |
| C-072 | B | Publishes only what story agents read; A's `map.json` and `RECORD.md` have no named consumer. |
| C-073 | B | A hashed fence with a kept tail is deterministic and tested; A's kept copy can leave two answers in one file. |
| C-074 | A | CHANGED: A already enforces C's answer-line rule (V1 line 394), adds a checker and finalizes messages with apply results (V1 lines 383, 459); merge C's "not buried in a linked file" (V3 line 183). |
| C-075 | A | An addendum in the target folder leaves its published files intact; B's rebuild cannot regenerate another run's folder. |
| C-076 | B | A config fallback refused once an identity file exists avoids A's per-run wait; seed line 24 lists branch names by role in config. |
| C-077 | A | Run B's bases were each repository's default (`integration` 85, `main` 44; procedure-review lines 246, 265), which is A's `daily` role; B's `base_role` adds a field with no other observed value. |
| C-078 | B | Drops the pin openly as a departure needing the person's yes; A's later STOP fallback would need one too. |
| C-079 | A | CHANGED: follows C-016; four `rf-analyst` kinds plus one `rf-qa` prompt with four check lists keeps the synthesis review run B needed. |
| C-080 | B | Non-goal is the honest verdict and points to the claim's existing estimator; A marks M26 designed in with nothing built. |
| C-081 | B | Keeps run A's "already answered on GitHub" check that run B lost; A and C omit it. |
| C-082 | B | 31 designed in and 3 non-goals is accurate given C-080; A's 32 overstates M26. |
| C-083 | NONE | Not a contest: all three leave story supervision to the coordinator; keep B's note on the lost hours. |
| C-084 | NONE | Not a contest: all three make ClickUp a non-goal. |
| C-085 | NONE | Not a contest: all three take SA 3.9.8 with a recorded exemption. |
| C-086 | B | Three title words or any other signal keeps recall; A's score of 6 drops three title words plus one identifier (5). |
| C-087 | NONE | Not a contest: all three leave large changes out unless the owner says so. |
| C-088 | A | Cites claim.md line 46 (re-read: stops `E-BLOCKED` on an open blocker) and reads live links as hard. |
| C-089 | NONE | Not a contest: all three let holds, permission, spend and removal gate, and nothing else. |
| C-090 | A | One writer per file removes the hazard; B's pinned order still has two writers of `questions.tsv`. |
| C-091 | NONE | Not a contest: all three derive counts from the folder and tests; B's error-table check is a small extra. |
| C-092 | A | Only the `status` verb writes a status file, from live reads, one new file per call (V1 lines 329, 387), at any time; B's "Checked at" check covers one wave 9 report and B has no status mode. |
| C-093 | B | CHANGED: A allows a coordinator relay (V1 line 413), so it does not bind authority to the person's typed words; B's exact typed line refuses paraphrase and relay. |
| C-094 | NONE | Not a contest: all three publish the feature layer as files. |
| C-095 | B | Paired negatives, the defect matrix, and replay and import tests; merge C's opt-in live smoke test. |
| C-096 | B | Plan code, board counts and published path make the block checkable; A's `writes` is one string. |
| C-097 | B | Most complete: path scan, make test and lint, developer guide file, PR route; drop its `.gitignore` row if runs leave the checkout. |
| X-001 | A | Only A builds themes before the cross-issue slices that need them; B and C concede. |
| X-002 | B | `accept-findings` records acceptance without passing the gate, which HOW-WE-WORK line 60 supports; A's own verbs cannot record its cap answer (V1 lines 324, 326, 421). |
| X-003 | B | No fourth review matches the IronClaude cap (HOW-WE-WORK line 60); A and C allow one. |
| X-004 | C | A refresh cannot reset the cap on the same unresolved finding; A and B leave that loophole (B concedes). |
| X-005 | B | Approval only in words typed in this session; an agent's relay is never consent, and A's own G-rule says so (V1 line 398). |
| X-006 | A | The skill opens no PR (Will Not Do and G14); C makes the planner submit it (C concedes). |
| X-007 | A | In-progress work stays in with its configured person; B removes it from the plan (B concedes). |
| X-008 | A | Leaving people get no new story and their work moves by theme bundle without a per-story ruling. |
| X-009 | C | Exact approved removals only; A blanket-removes (conceded), and B blanket-removes left people. |
| X-010 | A | Recommended-answer questions stay in by rule 14 without naming waves A and F; B excludes them against its own rule. |
| X-011 | B | Seed line 24 puts branch names by role in config; B's fallback is refused once an identity file exists. |
| X-012 | A | Themes are rebuilt each run (17, then 20); seed line 24 lists themes, but a config list goes stale every iteration. |
| X-013 | A | Title words cross-check a card's judgment, catching the #926 class without deciding ownership. |
| X-014 | B | Three words as one tunable constant beside other signals; A's score loses title-only pairs; C has no false-positive evidence. |
| X-015 | A | Only A admits its tools cannot nudge; only `sc-swarm-wizard-protocol` lists `Monitor` (its SKILL.md line 7). |
| X-016 | A | `~` paths are IronClaude convention (`~/.claude`, `~/.config/superclaude`); the banned form is a literal home directory. |
| X-017 | A | A real-name deny list lives in tests, not skill text, and is the only way to catch a real leak; C's scan is undefined. |
| X-018 | A | A pins one writer per file; B names a second writer in the same sentence (B concedes). |
| X-019 | A | A's `rulings.tsv` has one writer verb; B's `overrides.tsv` also gets rows from `ongoing` (B concedes). |
| X-020 | A | No block during a wait, matching return-contract line 12 and coordinator SKILL.md line 104; B has two last lines (B concedes). |
| X-021 | B | CHANGED: A and B avoid this conflict equally with a required configurable zone; A's one extra (UTC logs) is scored in C-025, so I join the majority. |
| X-022 | A | A has `buckets.md` and `prompt-merge.md`; C has neither (C concedes); B also has both. |
| X-023 | B | Inside A the wave 4 review adds a cap wait outside the list (conceded); fix A by wait kinds per target, but B has no such conflict. |
| A-001 | REJECT | No variant proves Project write scope at wave 0; a missing scope surfaces only after review and approval. |
| A-002 | QUALIFY | Readable fields are fine; tell unset from unreadable, sort unset last, stop on an unreadable endpoint. |
| A-003 | QUALIFY | Read through the contents API from the live default branch with the ref recorded; the identity-file work must agree. |
| A-004 | QUALIFY | CHANGED: the remedy (recorded, scrubbed fixtures plus C's opt-in live smoke test) is a condition on the assumption, as B and C say, not a rejection. |
| A-005 | QUALIFY | Measurable with Bash alone by a background mtime check; every variant must name the verb; background use under `allowed-tools: Bash` is UNVERIFIED. |
