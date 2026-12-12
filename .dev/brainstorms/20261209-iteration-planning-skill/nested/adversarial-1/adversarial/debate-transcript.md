Status: complete

# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe); Round 3 skipped (depth standard)
- Convergence achieved: 100.0% (round 1: 94.2%)
- Convergence threshold: 75% (--convergence 0.75)
- Focus areas: All
- Advocate count: 3 (A opus:architect = variant-1, B sonnet:analyzer = variant-2, C haiku:backend = variant-3)
- Diff points: 137 (S 12, C 97, X 23, A 5 promoted shared assumptions); unanimous in round 2: 135; positions changed in round 2: 87
- Invariant probe (Round 2.5): 38 findings; UNADDRESSED HIGH 9, UNADDRESSED MEDIUM 18 (file invariant-probe.md)
- Full advocate statements (the body of this transcript, kept on disk unedited): debate/round1-A.md, round1-B.md, round1-C.md, round2-A.md, round2-B.md, round2-C.md; tallies: debate/tally-round1.md and tally-round2.md (script debate/tally.py)
- Omission check: no advocate omitted an A-NNN response in either round (tally Shared-assumption omissions: none)

## Round 1: Advocate Statements

Parallel, three advocates. Result: 94.2% agreed, 8 points unresolved (C-013, C-034, C-050, C-064, C-074, C-077, C-092, C-093). Statements: debate/round1-A.md, round1-B.md, round1-C.md. Each has Position Summary, Steelman of both opposing variants, Strengths, Weaknesses, Concessions, Shared-assumption responses and a per-point table of all 137 points.

## Round 2: Rebuttals

Sequential (A, then B, then C; each saw all earlier statements). Result: 100.0% agreed, 135 unanimous. 87 per-point positions were marked CHANGED with a reason. Statements: debate/round2-A.md, round2-B.md, round2-C.md.

## Round 2.5: Invariant Probe

See invariant-probe.md (38 findings; gate result in the Convergence Assessment below).

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|
| S-001 | L3 | Variant A (V1 opus:architect) | 90% | Design stance names where scaffolding is allowed and the coordinator and closeout models, as the seed requires; merge B's founding finding. |
| S-002 | L2 | Variant B (V2 sonnet:analyzer) | 90% | Distinct short prefixes make citations checkable; C overloads R three ways. |
| S-003 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Per-row Answers cells at 559 lines; A carries similar sources in more lines; C drops per-row sources. |
| S-004 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Numbered sub-parts (8.1, 10.3, 12.4) allow exact cross-references; A uses bold labels, C none. |
| S-005 | L2 | Variant A (V1 opus:architect) | 90% | Name column, where each Iteration 4 step went, order-change note and a sourced Dropped table. |
| S-006 | L2 | Variant A (V1 opus:architect) | 90% | Per-verb Reads and Writes table is what makes one writer per file checkable. |
| S-007 | L2 | Variant B (V2 sonnet:analyzer) | 90% | P1 to P17 and H1 to H12 with ids and a From column; A's 22 checks are a numbered paragraph; C has no catalogue. |
| S-008 | L3 | Variant A (V1 opus:architect) | 95% | One gate row per wave with passer and on-failure; merge B's "what the gates do not cover". |
| S-009 | L2 | Variant B (V2 sonnet:analyzer) | 90% | Class, Written to and Checker columns plus T1 to T8; see C-059 for the template classes. |
| S-010 | L2 | Variant B (V2 sonnet:analyzer) | 90% | Paired negative per test file, the defect-class matrix and a Wave column on errors. |
| S-011 | L2 | Variant B (V2 sonnet:analyzer) | 95% | A and B meet the seed format (seed line 42); B adds the person's-decisions list; C fails it (C concedes). |
| S-012 | L2 | Variant B (V2 sonnet:analyzer) | 95% | The lead tally lets a reader check all 34 verdicts at once, and B's tally is accurate (C-082). |
| C-001 | L1 | Variant A (V1 opus:architect) | 95% | `docs/designs/sc-iteration-plan.md` follows the `docs/designs/sc-closeout.md` precedent; C gives no path. |
| C-002 | L2 | Variant A (V1 opus:architect) | 90% | Adds `--status` for M24 and a usage stop for `--resume` with `--config`; B has no status mode. |
| C-003 | L3 | Variant A (V1 opus:architect) | 95% | Title resolved live and refused if absent (V1 line 305); people read titles, not option ids; record the resolved id. |
| C-004 | L3 | Variant A (V1 opus:architect) | 95% | Outside every checkout: other projects have no ignore entry for raw bodies (diff line 11); survival UNVERIFIED either way; C concedes. |
| C-005 | L3 | Variant A (V1 opus:architect) | 90% | Frozen `config.lock.json` with a reported change is deterministic; B is silent, C's refresh path is unspecified. |
| C-006 | L2 | Variant A (V1 opus:architect) | 95% | No block on a worker refusal matches coordinator `SKILL.md` line 87, re-read this round. |
| C-007 | L3 | Variant A (V1 opus:architect) | 90% | A closed list of wait kinds is testable; fix the X-023 slip by applying the review-cap kind to every target. |
| C-008 | L3 | Variant A (V1 opus:architect) | 95% | Matches `refs/return-contract.md` line 12 and coordinator `SKILL.md` line 104; B conflicts with itself (X-020). |
| C-009 | L2 | no variant (not a contest, or a new idea) | 95% | A and B have the same list, both pinned by test; C's open list is weaker; not a contest between A and B. |
| C-010 | L3 | Variant A (V1 opus:architect) | 90% | Most complete Will Not: no commit, push, PR, worktree, Priority, literal, Orca link flag or secret. |
| C-011 | L2 | Variant A (V1 opus:architect) | 95% | Names umbrella, board item and blocked-by link as objects; all three create no epic or feature issue. |
| C-012 | L2 | Variant C (V3 haiku:backend) | 95% | Canonical (repository, number) plus node id separates identity from display; keep A's prefix as the display alias. |
| C-013 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Only B renders a pull request as `<repo> PR <number>` (V2 line 38), which Scope lines need; A's render rule covers issues only (V1 line 297). |
| C-014 | L3 | Variant A (V1 opus:architect) | 90% | The only wave order that can run; B and C need buckets before they are built (X-001; both concede). |
| C-015 | L2 | Variant A (V1 opus:architect) | 90% | Themes come before the cross-issue slices made of whole themes; B and C invert it. |
| C-016 | L2 | Variant A (V1 opus:architect) | 95% | CHANGED: keep A's independent synthesis review; run B's reviewer found 8 blocking contradictions (V1 line 406), and the X-023 wait is fixed by wait kinds per target, not by dropping the review. |
| C-017 | L2 | Variant B (V2 sonnet:analyzer) | 95% | A logged `no-pairs` skip is explicit and cheap; A spends a worker on an empty slice. |
| C-018 | L2 | Variant A (V1 opus:architect) | 90% | Wave 1 placement feeds cards and themes and is rechecked inside `live` before brief and apply. |
| C-019 | L3 | Variant A (V1 opus:architect) | 90% | Resumes at the first stale wave by hash, reads every named pull request, keeps carried and owner-added keys. |
| C-020 | L2 | Variant A (V1 opus:architect) | 90% | The only variant with an invocation that writes a fresh status report from live reads. |
| C-021 | L3 | Variant A (V1 opus:architect) | 95% | Dropped table gives reason and source per item; C keeps waves A and F. |
| C-022 | L2 | Variant A (V1 opus:architect) | 95% | User-level default per the issue-watch precedent, and a missing file stops; adopt B's example file. |
| C-023 | L2 | Variant C (V3 haiku:backend) | 90% | One organization plus an explicit fork-parent refusal; A's owner list is unrequested generality. |
| C-024 | L2 | Variant A (V1 opus:architect) | 90% | One active approver; C's list widens who can authorize writes with no recorded need. |
| C-025 | L1 | Variant A (V1 opus:architect) | 95% | Required IANA zone, and logs keep UTC (V1 line 110), one thing B lacks; this team's config holds Central (seed line 28). |
| C-026 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Every repository per member and the stricter of config and live binds; A keeps config when live is unreadable. |
| C-027 | L2 | Variant B (V2 sonnet:analyzer) | 90% | A configured `writer` checked against the running account stops the wrong account before work. |
| C-028 | L3 | Variant A (V1 opus:architect) | 90% | Closed tags plus a card `needs` field give the filter something to match; B has no capability data, C no source. |
| C-029 | L2 | Variant A (V1 opus:architect) | 90% | Share only breaks ties, so no target invites padding or sum-to-one failures. |
| C-030 | L2 | Variant B (V2 sonnet:analyzer) | 90% | Nine closed exclude tags encode the light-load rulings directly. |
| C-031 | L2 | Variant A (V1 opus:architect) | 90% | Card judgment decides the area and title words only cross-check, catching the #926 class. |
| C-032 | L2 | Variant A (V1 opus:architect) | 90% | Themes per run (17, then 20); seed line 24 lists themes among config inputs, but owned areas carry the stable part. |
| C-033 | L2 | Variant A (V1 opus:architect) | 95% | Deny list plus structural patterns (non-variable `--repo`, five-digit runs) catch unknown literals. |
| C-034 | L2 | Variant B (V2 sonnet:analyzer) | 95% | CHANGED: "not a contest" was too quick; B's four-action framing and its "no defect was a mis-ranking" evidence (V2 line 112) is the best-argued no-weights decision; its rule 12 slip is scored in C-039. |
| C-035 | L2 | Variant A (V1 opus:architect) | 90% | Gate kind, area, needs and open-questions each answer a recorded defect; C names no new field. |
| C-036 | L2 | Variant A (V1 opus:architect) | 90% | Gate kind is card data and `check cards` refuses a gate answered in the work; B's per-hold ruling adds waits. |
| C-037 | L2 | Variant A (V1 opus:architect) | 95% | In-progress work stays in with its person and a Scope line; B removes it yet promises story text (B concedes). |
| C-038 | L2 | Variant A (V1 opus:architect) | 95% | Carry-over outranks card rules and a hard dependency on an out issue becomes an "after" line; C's conflict waits on a ruling. |
| C-039 | L2 | Variant A (V1 opus:architect) | 95% | Only no-answer L and XL issues leave; B's rule 12 (V2 line 129) excludes answered large questions against its own line 132. |
| C-040 | L3 | Variant C (V3 haiku:backend) | 90% | Evidence on every edge plus `completion` and world-state waits; A lacks `completion` although its own row credits run B with it (V1 line 194). |
| C-041 | L3 | Variant A (V1 opus:architect) | 90% | The only variant that says live blocked-by links count as `hard` and win over the card. |
| C-042 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Adds Clay's R3 kind tie-break (gap, enhancement, bug) with its citation; A omits it. |
| C-043 | L2 | Variant A (V1 opus:architect) | 95% | Eligibility as a filter, then ongoing work before areas; B lets worker-made person rows outrank owned areas. |
| C-044 | L1 | Variant A (V1 opus:architect) | 90% | The higher rule decides and a conflict becomes a "between people" line; B turns worker adjustments into owner-rank rows. |
| C-045 | L3 | Variant B (V2 sonnet:analyzer) | 95% | A `no-writer` reason and a listed row is simpler than A's session ruling plus resume, with the same visibility. |
| C-046 | L3 | Variant C (V3 haiku:backend) | 95% | Exact approved removals only; A blanket-removes everywhere (V1 line 261), B keeps leaving people as candidates. |
| C-047 | L3 | Variant A (V1 opus:architect) | 90% | Per-kind recorder rules and approver quotes enforced by script; merge C's before and after fields. |
| C-048 | L3 | Variant A (V1 opus:architect) | 95% | One driver whose modules each carry one defect-driven rule; C's driver is close but less specified; B has none. |
| C-049 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Verified 60-line ref cap and long tables in `data/`; A's 126-line estimate leaves one line (V1 line 679). |
| C-050 | L3 | Variant A (V1 opus:architect) | 95% | One `ends_<wave>()` per row, pinned by A's protocol test (V1 line 531), makes the seed's "Ends when" executable; store results in C's per-verb receipt. |
| C-051 | L3 | Variant A (V1 opus:architect) | 90% | Six shared exit codes, each with the session's next action; C's per-error numbers mix checks and guards. |
| C-052 | L3 | Variant B (V2 sonnet:analyzer) | 95% | A Wave column and a two-way check against `data/error-codes.json`; C's 12 codes hide causes. |
| C-053 | L3 | Variant C (V3 haiku:backend) | 95% | An exclusive lock whose stale recovery must prove no writer remains, never by age; A's pid lock is close. |
| C-054 | L2 | Variant C (V3 haiku:backend) | 95% | The current pointer moves only on a complete snapshot; add A's second live count. |
| C-055 | L2 | Variant A (V1 opus:architect) | 90% | Remote branch names work from any machine; B's local worktree read sees one machine. |
| C-056 | L2 | Variant B (V2 sonnet:analyzer) | 95% | `--rebuild` backs up the old output first, a recovery path A lacks. |
| C-057 | L2 | Variant A (V1 opus:architect) | 90% | One writer per file, pinned by a test; B breaks it on `questions.tsv` (X-018, B concedes). |
| C-058 | L2 | Variant A (V1 opus:architect) | 95% | Drops a ladder that needs a monitor and a message tool the list lacks; name a background mtime verb for quiet (A-005). |
| C-059 | L2 | Variant B (V2 sonnet:analyzer) | 90% | Three folders keep prompts and published files out of the stub-first class; the coordinator test reads only its own folder (test lines 17, 386), so A's real defect is its own test against its own rule (V1 lines 362, 531). |
| C-060 | L2 | Variant A (V1 opus:architect) | 95% | General steps stay once in the claim skill's `next-steps.md`; case steps stay in each story; nothing new is duplicated. |
| C-061 | L3 | Variant B (V2 sonnet:analyzer) | 90% | One `PLAN.md` is the "plan and decisions record" the seed lists (seed line 25); A spreads it over several files. |
| C-062 | L3 | Variant B (V2 sonnet:analyzer) | 90% | `data/tsv-schemas.json` with every read and write going through it; A only promises header rows. |
| C-063 | L3 | Variant B (V2 sonnet:analyzer) | 95% | Exact approval line on the `approval_line.py` pattern, with write classes, and a bare yes refused; A takes free words. |
| C-064 | L3 | no variant (not a contest, or a new idea) | 95% | CHANGED: the row spans the refresh path too (diff line 102); B allows a refresh to reopen the cap (B concedes), C allows a fourth review; merge B's no fourth review and `accept-findings` with C's no-reset rule (HOW-WE-WORK line 60). |
| C-065 | L3 | Variant A (V1 opus:architect) | 95% | "Live newer than the last build" is an ordering check a script runs, plus `live` inside apply; B's 30 minutes is invented (B concedes). |
| C-066 | L3 | no variant (not a contest, or a new idea) | 90% | Not a contest: all three forbid any exempt change after a PASS. |
| C-067 | L2 | Variant A (V1 opus:architect) | 90% | A person opens the PR with `/sc:pr-submit`, and `publish-prep` binds the tree to the approved hash; C submits it itself. |
| C-068 | L3 | Variant A (V1 opus:architect) | 95% | Clay asked for blocked-by links on 25 Nov (procedure-review line 220); the claim blocks only while the blocker is open (claim.md line 46); A writes only `hard` edges between approved stories; add B's approval class. |
| C-069 | L3 | Variant C (V3 haiku:backend) | 90% | Intent persisted before each call and a third observed value never overwritten; A's read-first rerun settles timeouts but overwrites a third value. |
| C-070 | L2 | Variant C (V3 haiku:backend) | 90% | Required capability, observed refusal and proposed owner per row make the most actionable restricted list. |
| C-071 | L2 | Variant A (V1 opus:architect) | 90% | A named handoff repository with separate PR and read roles fits any team; B publishes wherever the session runs. |
| C-072 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Publishes only what story agents read; A's `map.json` and `RECORD.md` have no named consumer. |
| C-073 | L3 | Variant B (V2 sonnet:analyzer) | 95% | A hashed fence with a kept tail is deterministic and tested; A's kept copy can leave two answers in one file. |
| C-074 | L2 | Variant A (V1 opus:architect) | 95% | CHANGED: A already enforces C's answer-line rule (V1 line 394), adds a checker and finalizes messages with apply results (V1 lines 383, 459); merge C's "not buried in a linked file" (V3 line 183). |
| C-075 | L3 | Variant A (V1 opus:architect) | 95% | An addendum in the target folder leaves its published files intact; B's rebuild cannot regenerate another run's folder. |
| C-076 | L2 | Variant B (V2 sonnet:analyzer) | 95% | A config fallback refused once an identity file exists avoids A's per-run wait; seed line 24 lists branch names by role in config. |
| C-077 | L2 | Variant A (V1 opus:architect) | 95% | Run B's bases were each repository's default (`integration` 85, `main` 44; procedure-review lines 246, 265), which is A's `daily` role; B's `base_role` adds a field with no other observed value. |
| C-078 | L3 | Variant B (V2 sonnet:analyzer) | 95% | Drops the pin openly as a departure needing the person's yes; A's later STOP fallback would need one too. |
| C-079 | L2 | Variant A (V1 opus:architect) | 95% | CHANGED: follows C-016; four `rf-analyst` kinds plus one `rf-qa` prompt with four check lists keeps the synthesis review run B needed. |
| C-080 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Non-goal is the honest verdict and points to the claim's existing estimator; A marks M26 designed in with nothing built. |
| C-081 | L2 | Variant B (V2 sonnet:analyzer) | 90% | Keeps run A's "already answered on GitHub" check that run B lost; A and C omit it. |
| C-082 | L2 | Variant B (V2 sonnet:analyzer) | 95% | 31 designed in and 3 non-goals is accurate given C-080; A's 32 overstates M26. |
| C-083 | L2 | no variant (not a contest, or a new idea) | 95% | Not a contest: all three leave story supervision to the coordinator; keep B's note on the lost hours. |
| C-084 | L3 | no variant (not a contest, or a new idea) | 95% | Not a contest: all three make ClickUp a non-goal. |
| C-085 | L2 | no variant (not a contest, or a new idea) | 95% | Not a contest: all three take SA 3.9.8 with a recorded exemption. |
| C-086 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Three title words or any other signal keeps recall; A's score of 6 drops three title words plus one identifier (5). |
| C-087 | L2 | no variant (not a contest, or a new idea) | 95% | Not a contest: all three leave large changes out unless the owner says so. |
| C-088 | L2 | Variant A (V1 opus:architect) | 90% | Cites claim.md line 46 (re-read: stops `E-BLOCKED` on an open blocker) and reads live links as hard. |
| C-089 | L2 | no variant (not a contest, or a new idea) | 95% | Not a contest: all three let holds, permission, spend and removal gate, and nothing else. |
| C-090 | L2 | Variant A (V1 opus:architect) | 90% | One writer per file removes the hazard; B's pinned order still has two writers of `questions.tsv`. |
| C-091 | L2 | no variant (not a contest, or a new idea) | 95% | Not a contest: all three derive counts from the folder and tests; B's error-table check is a small extra. |
| C-092 | L3 | Variant A (V1 opus:architect) | 95% | Only the `status` verb writes a status file, from live reads, one new file per call (V1 lines 329, 387), at any time; B's "Checked at" check covers one wave 9 report and B has no status mode. |
| C-093 | L3 | Variant B (V2 sonnet:analyzer) | 95% | CHANGED: A allows a coordinator relay (V1 line 413), so it does not bind authority to the person's typed words; B's exact typed line refuses paraphrase and relay. |
| C-094 | L2 | no variant (not a contest, or a new idea) | 95% | Not a contest: all three publish the feature layer as files. |
| C-095 | L2 | Variant B (V2 sonnet:analyzer) | 90% | Paired negatives, the defect matrix, and replay and import tests; merge C's opt-in live smoke test. |
| C-096 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Plan code, board counts and published path make the block checkable; A's `writes` is one string. |
| C-097 | L2 | Variant B (V2 sonnet:analyzer) | 90% | Most complete: path scan, make test and lint, developer guide file, PR route; drop its `.gitignore` row if runs leave the checkout. |
| X-001 | L2 | Variant A (V1 opus:architect) | 90% | Only A builds themes before the cross-issue slices that need them; B and C concede. |
| X-002 | L3 | Variant B (V2 sonnet:analyzer) | 75% | `accept-findings` records acceptance without passing the gate, which HOW-WE-WORK line 60 supports; A's own verbs cannot record its cap answer (V1 lines 324, 326, 421). |
| X-003 | L2 | Variant B (V2 sonnet:analyzer) | 95% | No fourth review matches the IronClaude cap (HOW-WE-WORK line 60); A and C allow one. |
| X-004 | L3 | Variant C (V3 haiku:backend) | 90% | A refresh cannot reset the cap on the same unresolved finding; A and B leave that loophole (B concedes). |
| X-005 | L3 | Variant B (V2 sonnet:analyzer) | 90% | Approval only in words typed in this session; an agent's relay is never consent, and A's own G-rule says so (V1 line 398). |
| X-006 | L2 | Variant A (V1 opus:architect) | 90% | The skill opens no PR (Will Not Do and G14); C makes the planner submit it (C concedes). |
| X-007 | L2 | Variant A (V1 opus:architect) | 95% | In-progress work stays in with its configured person; B removes it from the plan (B concedes). |
| X-008 | L2 | Variant A (V1 opus:architect) | 95% | Leaving people get no new story and their work moves by theme bundle without a per-story ruling. |
| X-009 | L2 | Variant C (V3 haiku:backend) | 90% | Exact approved removals only; A blanket-removes (conceded), and B blanket-removes left people. |
| X-010 | L2 | Variant A (V1 opus:architect) | 95% | Recommended-answer questions stay in by rule 14 without naming waves A and F; B excludes them against its own rule. |
| X-011 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Seed line 24 puts branch names by role in config; B's fallback is refused once an identity file exists. |
| X-012 | L2 | Variant A (V1 opus:architect) | 90% | Themes are rebuilt each run (17, then 20); seed line 24 lists themes, but a config list goes stale every iteration. |
| X-013 | L2 | Variant A (V1 opus:architect) | 90% | Title words cross-check a card's judgment, catching the #926 class without deciding ownership. |
| X-014 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Three words as one tunable constant beside other signals; A's score loses title-only pairs; C has no false-positive evidence. |
| X-015 | L2 | Variant A (V1 opus:architect) | 90% | Only A admits its tools cannot nudge; only `sc-swarm-wizard-protocol` lists `Monitor` (its SKILL.md line 7). |
| X-016 | L3 | Variant A (V1 opus:architect) | 90% | `~` paths are IronClaude convention (`~/.claude`, `~/.config/superclaude`); the banned form is a literal home directory. |
| X-017 | L1 | Variant A (V1 opus:architect) | 95% | A real-name deny list lives in tests, not skill text, and is the only way to catch a real leak; C's scan is undefined. |
| X-018 | L2 | Variant A (V1 opus:architect) | 90% | A pins one writer per file; B names a second writer in the same sentence (B concedes). |
| X-019 | L2 | Variant A (V1 opus:architect) | 90% | A's `rulings.tsv` has one writer verb; B's `overrides.tsv` also gets rows from `ongoing` (B concedes). |
| X-020 | L3 | Variant A (V1 opus:architect) | 95% | No block during a wait, matching return-contract line 12 and coordinator SKILL.md line 104; B has two last lines (B concedes). |
| X-021 | L2 | Variant A (V1 opus:architect) | 80% | CHANGED: A has no team name in skill text; B requires a zone but writes "Central" into text and tests (New evidence 4); C fixes Chicago. |
| X-022 | L2 | Variant A (V1 opus:architect) | 90% | A has `buckets.md` and `prompt-merge.md`; C has neither (C concedes); B also has both. |
| X-023 | L2 | Variant B (V2 sonnet:analyzer) | 95% | Inside A the wave 4 review adds a cap wait outside the list (conceded); fix A by wait kinds per target, but B has no such conflict. |
| A-001 | L3 | REJECT | 90% | No variant proves Project write scope at wave 0; a missing scope surfaces only after review and approval. |
| A-002 | L3 | QUALIFY | 90% | Readable fields are fine; tell unset from unreadable, sort unset last, stop on an unreadable endpoint. |
| A-003 | L3 | QUALIFY | 90% | Read through the contents API from the live default branch with the ref recorded; the identity-file work must agree. |
| A-004 | L3 | QUALIFY | 95% | CHANGED: the remedy (recorded, scrubbed fixtures plus C's opt-in live smoke test) is a condition on the assumption, as B and C say, not a rejection. |
| A-005 | L3 | QUALIFY | 95% | Measurable with Bash alone by a background mtime check; every variant must name the verb; background use under `allowed-tools: Bash` is UNVERIFIED. |

## Convergence Assessment

- Points resolved: 137 of 137
- Alignment: 100.0%
- Threshold: 75%
- Taxonomy coverage (L1 surface / L2 structural / L3 state mechanics): {'L1': 4, 'L2': 87, 'L3': 46}; every level has points, so the coverage gate holds
- Invariant gate: UNADDRESSED HIGH 9, UNADDRESSED MEDIUM 18
- Status: BLOCKED_BY_INVARIANTS (HIGH-severity UNADDRESSED findings; the merge must add the requirements listed in invariant-probe.md)
- Unresolved points: none
- Caution: 135 of 137 points are unanimous after round 2, and round 2 ran in sequence, so later advocates saw earlier answers. The invariant probe and the independent qualitative scoring are the checks against agreement without scrutiny.
