Status: complete

# Round 1 debate: Advocate A (opus:architect)

## Advocate: Variant A

### Position Summary

Variant A is the only one of the three whose wave order and file ownership are internally consistent: themes come before cross-issue analysis (X-001), every run-folder file has one writer verb (U-004, X-018), and every "Ends when" cell is a named function (C-050), so the design can be checked as written. It is not the best on every point: the merged design should keep A's skeleton and take B's approval line, template folders, test plan and branch fallback, and C's canonical issue identity, apply journal and exact assignee removals.

Evidence base for this file: all three variants and `diff-analysis.md` read in full; `seed-brief.md` read in full. Facts checked read-only in this worktree: `tests/skills/test_coordinator_protocol.py` lines 25 to 30 (`MAX_REF_LINES = 25`, `MAX_BUILT_REF_LINES = 60`, `MAX_SKILL_LINES = 200`) and lines 183 to 204 (`check_templates_stub_first` globs only `templates/*.md` and has no exemption list); `src/superclaude/cli/issue_pipeline/approval_line.py` and `plan_hash.py` exist, and `approval_line.py` line 24 defines `REFUSED_BARE`; `src/superclaude/cli/issue_watch/defaults.py` lines 128 to 131 return built-in defaults when the file is absent; `.gitignore` lines 239 to 268 hold `.dev/pr-monitor/`, `.dev/sprint-state/`, `.dev/sweeps/`, `.dev/run-contracts/` and no `.dev/iterations` entry; `sc-issue-protocol/refs/claim.md` line 46 stops `E-BLOCKED` on an open blocker; `sc-coordinator-protocol/SKILL.md` line 87 (no block for `E-COORD-NOT-A-PERSON-SESSION`), line 104 (`DECISION NEEDED:` ends the wait message) and `refs/return-contract.md` line 12 (block printed when the workflow ends or stops early); `allowed-tools` of `sc-coordinator-protocol` and `sc-closeout-protocol` is `Read, Write, Edit, Bash`, and `sc-swarm-wizard-protocol` lists `Monitor`; `docs/designs/sc-closeout.md` exists; digest B line 55 (`xlink-pairs.sh`: path 3, identifier 2, title word 1, reference 5, threshold 6) and digest D line 272 (the worker watchdog was "a background Monitor loop, 60 s cycle"). This session's own Bash tool description says foreground `sleep` is blocked.

### Steelman: Variant B

B is the most test-driven of the three, and its tests aim at the record of defects rather than at its own design. Every test file in s12.1 names a paired negative case; s12.2 maps each of the eight defect ranks of PR s7.1 to a check and a failing fixture; `test_replay_fixture.py` runs a small Iteration-4-shaped golden run through waves 0 to 7 (U-009), the closest any variant comes to proving the whole design is checkable end to end. Its check catalogue (s9, P1 to P17 and H1 to H12) gives every check an id and a "From" column naming the run B check it generalizes (S-007), so each check traces back to a recorded failure. Its approval gate (s9 G5) copies IronClaude's own `approval_line.py` pattern (verified present, with a refusal for a bare word), binding approval to a 12-hex plan code and to named write classes (U-007, U-008); a bare "yes" or a paraphrase cannot authorize writes. Its template folders (s8.1 T1) were chosen after reading the existing stub-first test, which globs only `templates/*.md` (verified), so prompts and published files can live in subfolders without fighting the test (U-011). It verified the 60-line ref cap and moved long tables to `data/` to fit it (U-013). It keeps branch names out of skill text but allows a config fallback that is refused the moment an identity file is found (s4), the only variant that matches the seed's own list of config contents ("branch names by role", seed Q4) without creating a second source. It is the most honest about limits: "What the gates do not cover" (s9, U-014) and a closing list of decisions that belong to the person (s13).

### Steelman: Variant C

C is the most careful about outward writes and identity, which is where a planner can do real damage. Its canonical issue identity is the tuple (repository full name, issue number) plus node id for writes, with display keys as aliases and both prefix and offset schemes accepted for migration (s2, s4; U-017), so no code parses a display string to choose an API target. Its apply journal persists `intent` before every network call, treats a third observed value as drift that is never overwritten, refuses a blind retry after a timeout, and resumes by reading intent-only actions (s10; U-016); it is the only design that stays safe across a crash in the middle of a write. A failed or rate-limited pull leaves the last complete snapshot current (s7; U-019), and a stale lock is never deleted for age alone (s7; C-053). It removes only exact, approved assignee entries and never blanket-removes (s6 rule 6; X-009). At the review cap it refuses to let a refresh reset the cap on the same unresolved finding (s9 gate 4; X-004), a loophole A and B both leave open. It adds an opt-in authorized live smoke test beside the offline suite (s12; U-018), the only answer to the risk that hand-made `gh` fakes drift from the real API (A-004). Its dependency record carries evidence on every edge and includes the `completion` kind and a world-state wait with a named resolver (s5), which covers every dependency kind run B used. At 347 lines it is the variant a reviewer can hold in one sitting.

### Key Strengths Claimed

1. **A wave order that can run.** Themes are built in wave 3 and the cross-issue pass runs in wave 4, "because cross-issue slices are whole themes" (V1 s3 "Order change against P"). B and C slice by buckets in the wave before the buckets exist (X-001, C-014, C-015), so their wave tables cannot be executed as written; A's can.
2. **One writer per file, as a rule with a test.** "Every file in the run folder has exactly one writer verb, named in `refs/` and pinned by a test", and the dependency graph is computed in code as a union instead of appended files (V1 s7 "Rules every verb follows" and the `apply links` row; U-004, C-057, C-090). This removes the cause of contradiction 9 instead of fixing one order. B claims the same and breaks it in the same sentence (X-018) and again on `overrides.tsv` (X-019).
3. **"Ends when" is code, not prose.** Each "Ends when" cell is one `ends_<wave>()` function in `lib/state.py`; input and output hashes per wave live in `state.json`, and a changed input marks that wave and every later one stale (V1 s7 "Wave end checks"; s12 protocol test "every row has an `ends_<wave>()` function"; C-050). This makes "no review starts until the last change" (PR 7.1 rank 8) mechanical.
4. **A worker rule the tool list can actually carry out.** A drops both timed nudge ladders because "both ladders ... were built on a Monitor loop and message nudges, and this skill's tool list holds neither" (V1 s7 Workers; s11 row 3). Digest D line 272 confirms the ladder ran as "a background Monitor loop, 60 s cycle". B and C keep a ladder with tool lists that hold no monitor and no message tool (X-015, C-058).
5. **Waits and the result block follow the verified coordinator precedent.** Exactly four named waits (V1 s1 "Waits"); the block is printed last when the run ends or stops and not during a wait; a worker start prints no block (V1 s12 "Result block", s1). This matches `sc-coordinator-protocol/SKILL.md` lines 87 and 104 and `refs/return-contract.md` line 12 (all read in this worktree). B has two "last" lines at a wait (X-020) and prints a block on a worker start (C-006).
6. **Capability is data the filter can match.** A closed `capability_tags` list, `people[].capabilities`, and a card field `needs`; a person is a candidate only when their tags cover the card's `needs` (V1 s4, s5 "What the cards carry", s6 rule 3; U-003, C-028). B has no capability data beyond access and ownership; C requires a "required capability" but never says where a story's requirement comes from.
7. **The fork rule is enforced by one module, not by care.** `lib/gh.py` builds `--repo <owner>/<name>` from the config, refuses an owner outside the allowed list, never uses `{owner}/{repo}`, never prints a token, and a test asserts no `gh` call exists outside it (V1 s7 library table; s12 `test_gh.py` and the protocol test; U-005).
8. **Work already under way stays in the plan with its person.** Picked up by an active configured person: in, kept with that person, with a Scope line naming the claim, pull request or branch; a leaving person's half-done work stays in with a Scope line to continue it (V1 s5 factor table "Claimed or in progress", select rule 7, s6 rule 2). Evidence is read from remote branch names, which any machine can see, instead of one machine's worktrees (V1 s7 `ongoing`; C-055). B takes such work off the plan (X-007).
9. **A read-only status mode.** `--status <run-id>` writes a new `status/<stamp>.md` from live reads on every call, with a "waiting on a person" table and whether the handoff is on the read branch (V1 s1, s8 `status.md`, s10; U-001, C-020). It answers M24 with an invocation and makes contradiction 11 (two byte-identical status files) impossible by construction (C-092). C has a status template that nothing produces.
10. **Run records outside every checkout.** `run_root` defaults to a user state folder because raw snapshots hold issue bodies of repositories with different readers and an installed skill runs in other projects (V1 s10, Q1; U-006, C-004, X-016). IronClaude's `.gitignore` has no `.dev/iterations` entry (verified), and B's fix (s12.5 item 10) adds one only to IronClaude, so in any other project B's and C's in-checkout default leaves raw issue bodies in an unignored folder; `--resume` from a different checkout also fails under B and C.

### Weaknesses in Variant B

1. **The wave table cannot run in its stated order (X-001).** Wave 3 is relations and wave 4 is buckets (V2 s3), yet `iter_prepare.py relations` builds "slices of whole buckets" (V2 s7) and the buckets input `deps.tsv` "is written by `iter_prepare.py buckets` from cards and relations" (V2 s8.2 `buckets.md` row). Each wave needs the other's output first.
2. **Its one-writer rule is broken on the two files where it matters (X-018, X-019).** "In the new design `questions` has one writer and `relations-apply` appends to it" (V2 s7): a second writer on the very file whose double writer caused contradiction 9. `overrides.tsv` is "written only by `iter_select.py override add`" (V2 s6), but `status-note` rows in it are written by `iter_select.py ongoing` (V2 s8.2 `status-note.md` row).
3. **Its selection rules contradict its own rule 15 statement.** V2 s5 says "A question never excludes, delays, stages or orders an issue", yet selection rule 12 puts "Anything else tier 3" out as `needs-decision-big` (V2 s5 table), so an open question with a recommended answer excludes any L or XL issue. Rule 3 puts picked-up work "out as 'not planned again'" while saying "story text continues the claim or pull request" (V2 s5 rule 3): an out issue gets no story file, so the continuation text has nowhere to live (X-007).
4. **An analysis worker's output outranks the owner's areas.** Rule S turns relation workers' `same-owner` adjustments into `person` rows (V2 s6 rule S); `person` rows are rule O, which is applied before owned areas, rule 0 (V2 s6 table order A, O, 0, 1, T, S, W, L). A worker adjustment therefore gets the precedence of an owner ruling, and P16 even admits `by` values of `qa:<report>` (V2 s9 P16). This is the authority leak that M7 exists to stop (C-043, C-044).
5. **A stall ladder its tools cannot run (X-015).** "Nudge at 15 minutes of silence ...; replace the agent 10 minutes after the nudge" (V2 s3 "Worker stall rule") with `allowed-tools: Read, Write, Edit, Bash, Task` (V2 s1), which holds neither a monitor nor a message tool. How "quiet 90 s" is measured is also unstated (A-005).
6. **Leaving people stay candidates (X-008).** Rule A takes "active (or leaving) members" (V2 s6) and P10 accepts "every assignee is `active` or `leaving`" (V2 s9), so a leaving person can receive new stories, against H R63 (reallocate their work "in bundles of similar work").
7. **Its waits and printing rules conflict with themselves and with the precedent.** Waits include "the four gate classes of section 5" (V2 s1), so an owner hold or a permission makes the run wait on the owner, against "nothing waits on the owner" (H R16); "Needs a ruling" sends every hold with no gate row to the person (V2 s9 G2), and run B had 32 gates. Every wait must end with `DECISION NEEDED:` (V2 s1) while the block is "printed last, also after every stop" (V2 s12.4), so at the approval wait two things must be last (X-020). A worker start prints the block (V2 s12.3), unlike the verified coordinator rule (`SKILL.md` line 87; C-006).
8. **The review cap and the run folder both leak.** A refresh restarts the cap ("QA is a new loop (cap of 2 fix cycles restarts", V2 s3 Refresh mode; G5 option b), so the same unresolved finding can be reviewed without limit (X-004). `run_root` defaults to `.dev/iterations/runs` "relative to the repository root of the current checkout" (V2 s1, s4): raw issue bodies land in any project the skill runs in, and the ignore entry is added to IronClaude only (V2 s12.5 item 10); a resume from another checkout cannot find the run (C-004).

### Weaknesses in Variant C

1. **The same impossible order as B (X-001).** Wave 3 runs `pairs`, which yields "whole-bucket slices", and `prepare-map-inputs`, whose input is "Checked cards/buckets" (V3 s7), while "bucket judgment, `check buckets`" is wave 4 (V3 s3).
2. **Too little of it is checkable, which is the seed's first success test.** No fixed tool list ("minimum tools", add Task, Agent or Skill "only when the actual dispatcher needs them", V3 s12; C-009); test groups with no file names (V3 s12; S-010); the producer check is one sentence naming "the 20 work-map check families" with no enumerated catalogue (V3 s9 gate 2; S-007); 12 broad error codes where one code covers config, usage, schema and identity (V3 s12 `E-ITER-INPUT`; C-052). A test author cannot write a failing case against "the 20 families".
3. **Section 13 misses a stated success criterion (S-011).** The seed asks for "each open question as its own item with research, overview and recommendation" (seed Success Criteria). C has 15 one-paragraph items with no Research or Overview parts, splits seed Q1 and Q9, and has no item for seed Q10, the 13 contradictions (V3 s13).
4. **The planner submits the publication pull request itself (X-006).** "The planner may prepare/submit the approved publication through `/sc:pr-submit --monitor 3`" and wave 9 lists "approved PR submission" (V3 s9, s3). That adds an outward write path to a planning skill, needs a tool list C never fixes, and is the one outward action A and B both keep with a person.
5. **A team-agnostic skill with a fixed time zone (X-021).** `timezone` must be "exactly `America/Chicago`" (V3 s4), while the seed's topic is a skill "for whatever team a single config file names" (seed line 2).
6. **Themes and their owners in the config (X-012).** `themes[] {id, description, preferred_owner}` and "Assign a whole theme to its configured owner" (V3 s4, s6 rule 4). Themes were rebuilt each iteration (17 in Iteration 3, 20 in Iteration 4, cited by V1 s4), so the config goes stale every run and must be edited before each one.
7. **A stall ladder and more waits than its tools or Clay allow.** "Observe every 60 seconds, ... nudge once, replace after 10 more minutes" (V3 s9) with no monitor or message tool named (X-015). A carry-over that conflicts with large-change or permission rules waits for "a scoped owner ruling" (V3 s5 item 2), and leaving people's continuing work needs "an explicit retain-or-transfer ruling" (V3 s6 rule 6): both make work wait on the owner, against H R16.
8. **Holes where a step has no input.** Wave 4 runs "bucket judgment" with no bucket template and no bucket prompt kind (V3 s8 table, s13 item 6; X-022). Assignment requires a story's "required capability" (V3 s6 rule 1) but no card field or config rule says where it comes from (C-028). The start command needs `--iteration <board-option-id>` (V3 s1), an id no person reads off the board (C-003).

### Concessions

1. **The review cap is softer than it should be (X-003, X-004, C-064).** A lets the approver allow "one more review" by a `review-extra` ruling (V1 s9 "At the cap"; s7 rulings table, citing run B's fourth review on 27 Nov), and a refresh opens a new loop (V1 s9 "The review loop"), so the same finding can be reviewed again. That rests a rule on the very cap break run B committed. Take B's "there is no fourth review" (V2 s9 G4) and C's "Refresh opens a new scoped loop, not a way to reset the cap on the same unresolved finding" (V3 s9 gate 4).
2. **Approval is weaker than B's (X-005, C-063).** A accepts free words (`ruling approve --words W`) and lets "a coordinator ... relay the approver's words with their source" (V1 s9 G12). A relayed message from another session is exactly what contradiction 12 and the idle-notice failures warn against. B's exact line `approved ap-<run-id>-plan-<12 hex>` with write classes, copied from the verified `approval_line.py` (V2 s9 G5), is more checkable and should replace A's form.
3. **Assignee removal overreaches (X-009, C-046).** "`apply` writes one `assignee-remove` row for every open issue in every configured repository still assigned to that login" (V1 s6), for leaving as well as left people, including issues this plan does not touch. C's "propose exact assignee removals. Do not blanket-remove unrelated assignments" (V3 s6 rule 6) is safer.
4. **The template exemption does not fit the test it relies on (C-059).** A says the four handoff templates "are the only exemption the protocol test allows" (V1 s8 Markers), but the existing stub-first check globs `templates/*.md` with no exemption list (verified, `test_coordinator_protocol.py` lines 183 to 204), and A's prompt, brief and message templates would all carry a `Status: incomplete` line meant for worker-filled records. B's three folders (V2 s8.1 T1) solve this.
5. **"Four waits only" is not true inside A (X-023).** The wave 4 link synthesis review uses "the cap rule of G10" and `prepare qa --target links` can exit 5 with `E-ITER-REVIEW-CAP` (V1 s9 G5, s7), a fifth wait. The fix is B's: turn the synthesis findings into `check links` rules (V2 s9 G2) and drop the separate reviewer (C-016, C-079).
6. **No branch fallback means a wait every run (C-076, X-011).** Until the identity file lands, every role other than `daily` resolves only by an approver `branch-role` ruling at wave 0 (V1 s7 `lib/branches.py`), and A's own example sets `read_role` to `release` (V1 s4 example). The seed lists "branch names by role" among config contents (seed Q4); B's fallback, refused once an identity file exists (V2 s4), meets both.
7. **Dependency grammar and pair rule have gaps (C-040, C-086).** A's own factor table credits run B with a "completion constraint" (V1 s5 Dependencies row) but A's grammar has no `completion` kind; C's has it. A's pair score (title word 1 point, threshold 6, V1 s7 `pairs`) drops a pair with three shared title words and one identifier (score 5), which the three-word rule would nominate.
8. **Identity, hand edits and M26 are better elsewhere (C-012, C-073, C-080).** C's canonical (repository, number) plus node id (V3 s2) is safer than A's display-shaped key as identity. A's hand-edit rule can leave two versions of a decided answer in one story file until a ruling is recorded (V1 s10 step 3); B's hashed fence (V2 s10.3) is deterministic. A marks M26 "designed in" (V1 s11) when it builds nothing for it; B's non-goal is the honest verdict.

### Shared-assumption responses

A-001: REJECT - no variant, A included, proves at wave 0 that the writer's token may write the Project, so a missing scope shows up only after review and approval; intake must check it first (how for fine-grained tokens is UNVERIFIED).
A-002: QUALIFY - reading the organization fields is fine (V1 s7 `intake` reads `orgs/<org>/issue-fields`), but the sort must define a missing value (after the lowest, flagged on the card), keep the key as the last tie-break, and stop at wave 0 if the endpoint is unreadable.
A-003: QUALIFY - the file can be read without a checkout through the repository contents API, and the only ref knowable before roles resolve is the live default branch; the reader must say so and the identity-file work must agree to that bootstrap (UNVERIFIED until its format is fixed).
A-004: REJECT - hand-written fakes prove the logic, not the API shape; fixtures should be scrubbed recordings of real responses for organization fields, Project v2 GraphQL, sub-issues and dependencies, plus C's opt-in authorized live smoke test (U-018).
A-005: QUALIFY - the 90-second rule is measurable without a Monitor tool: a driver verb compares the file's modification time with now and exits 0 only at 90 s or more, rerun through a background Bash wait, never a foreground sleep (blocked in this session's Bash tool); every variant must name that verb or the rule silently becomes "the checker passed".

### Per-point positions

| Point | Winner | Note |
|---|---|---|
| S-001 | A | States the design stance and the coordinator and closeout models, as the seed requires; merge B's founding finding. |
| S-002 | B | Short M and C ids make coverage tables easy to check; C overloads R three ways. |
| S-003 | B | Per-row evidence in about 120 fewer lines than A; C drops per-row sources. |
| S-004 | B | Numbered sub-parts (8.2, 10.3) give precise cross-references; A uses bold run-in labels, C none. |
| S-005 | A | Adds a Name column, a map of where each Iteration 4 step went, and a Dropped table with reason and source. |
| S-006 | A | The per-verb Reads and Writes table is what makes one writer per file checkable. |
| S-007 | B | P1 to P17 and H1 to H12 carry ids and a From column tracing each check to run B. |
| S-008 | A | One gate row per wave with passer and on-failure; merge B's "what the gates do not cover". |
| S-009 | B | Class, Written to and Checker columns plus rules T1 to T8 make the most checkable inventory. |
| S-010 | B | Paired negative per test file, a defect-class matrix and a Wave column on errors. |
| S-011 | B | A and B both meet the seed format; B adds the closing list of person decisions. C fails it. |
| S-012 | B | The lead tally sentence lets a reader check all 34 verdicts at once; otherwise equal to A. |
| C-001 | A | `docs/designs/sc-iteration-plan.md` follows the verified `docs/designs/sc-closeout.md` precedent; C gives no path. |
| C-002 | A | Adds `--status` for M24; a board title beats C's opaque option id; B has no status mode. |
| C-003 | A | A per-run command-line choice keeps the team config stable; next-by-start-date default is covered by approval. |
| C-004 | A | Outside every checkout: other projects have no ignore entry for raw issue bodies, and resume works from any checkout. |
| C-005 | A | A frozen `config.lock.json` with a reported change is deterministic; C's refresh path is unspecified; B is silent. |
| C-006 | A | No block on a worker start matches verified coordinator `SKILL.md` line 87; B prints one. |
| C-007 | A | Exactly four named, testable waits; B makes gate classes waits, against "nothing waits on the owner". A has the X-023 slip. |
| C-008 | A | Matches verified coordinator precedent (return-contract line 12, SKILL.md line 104); C is also consistent; B conflicts. |
| C-009 | NONE | Not a contest between A and B: same list, both pinned by test. C leaves the list open, which is weaker. |
| C-010 | A | Most complete: also bars commit, push, opening a PR, worktrees, Priority, literals, Orca link flags and secrets. |
| C-011 | A | Names umbrella, board item and blocked-by link as objects; C's optional epic-issue reference is unrequested. |
| C-012 | C | Canonical (repository, number) plus node id separates identity from display; A's prefix and B's offset keys are display-shaped. |
| C-013 | B | Adds the pull request form `<repo> PR <n>`, which A's render rule lacks. |
| C-014 | A | The only wave order that can run: B and C need buckets before they are built (X-001). |
| C-015 | A | Themes come before the cross-issue slices made of whole themes; B and C invert it. |
| C-016 | B | B turns the synthesis findings into `check relations` rules (the M14 principle); A's extra review loop creates the X-023 wait. |
| C-017 | B | A logged `no-pairs` skip is explicit and cheap; A spends a worker on an empty slice. |
| C-018 | A | Wave 1 placement feeds cards and themes, rechecked inside `live` before brief and apply; B and C recheck too. |
| C-019 | A | Resumes at the first stale wave by hash and keeps carried-over and owner-added keys, as B does. |
| C-020 | A | The only variant with an invocation that writes a fresh status report from live reads. |
| C-021 | A | Its Dropped table gives a reason and source per item; B's list is close; C keeps waves A and F. |
| C-022 | A | User-level default per the verified issue-watch precedent, but a missing file stops; adopt B's example file. |
| C-023 | C | One organization plus an explicit fork-parent refusal in the field rule; A's owner list is unrequested generality. |
| C-024 | A | One approver who must be active; C's list widens who can authorize writes with no recorded need. |
| C-025 | A | Any IANA zone for display and UTC in logs; C fixes Chicago (X-021). |
| C-026 | B | Every repository listed per member and the stricter of config and live binds; A keeps config when live is unreadable. |
| C-027 | B | A configured `writer` checked against the running account stops the wrong account before work; A only records it. |
| C-028 | A | Closed tags plus card `needs` give the filter something to match; B has no capability data, C no source for it. |
| C-029 | A | Share only breaks ties, so no target invites padding or sum-to-one failures; B and C report balance, also acceptable. |
| C-030 | B | Nine closed exclude tags encode Clay's rulings (security, ruleset, design-shaping) directly; A covers fewer cases. |
| C-031 | A | Card judgment decides the area and title words only cross-check, catching the #926 class; B's selectors miss unlabelled work. |
| C-032 | A | Themes per run, with a stated owner-proposal rule approved at wave 10; B agrees with less detail; C uses config. |
| C-033 | A | Deny list plus structural patterns (non-variable `--repo`, five-digit runs) catch unknown literals; C describes no scan. |
| C-034 | NONE | Not a contest: all three reject weights in favour of rules and sort keys. |
| C-035 | A | Gate kind, area, needs and open-questions each answer a recorded defect; C names no new field. |
| C-036 | A | Gate kind is card data and `check cards` refuses a gate answered in the work; B's per-hold ruling makes gates wait on a person. |
| C-037 | A | In-progress work stays in with its person and a Scope line; B removes it yet promises story text. |
| C-038 | A | Carry-over outranks card rules and a hard dependency becomes an "after" line, not a removal; C's conflict waits on a ruling. |
| C-039 | A | Only no-answer L and XL issues leave (PB 72); B excludes answered large questions against its own "a question never excludes". |
| C-040 | C | Evidence on every edge, plus `completion` and world-state waits with a resolver; A lacks `completion`, which its own table credits to run B. |
| C-041 | A | The only variant that says live blocked-by links count as hard and win over the card. |
| C-042 | B | Adds Clay's R3 kind tie-break (gap, enhancement, bug) with its citation; A omits it; C also has it. |
| C-043 | A | Eligibility as a filter, then ongoing work before areas; B lets worker-made person rows outrank owned areas. |
| C-044 | A | The higher rule decides and a conflict becomes a "between people" line; B turns worker adjustments into owner-rank person rows. |
| C-045 | B | A `no-writer` reason code and a listed row is simpler than A's session ruling plus resume, with the same visibility. |
| C-046 | C | Exact approved removals only; A blanket-removes a leaving person everywhere, and B keeps leaving people as candidates. |
| C-047 | A | Per-kind recorder rules and approver quotes enforced by script; C's before and after fields are worth merging. |
| C-048 | A | One driver whose library modules each carry one defect-driven rule; C is similar but less specified; B has no driver. |
| C-049 | B | Verified 60-line ref cap and long tables moved to `data/`; A's 126-line router estimate leaves almost no margin. |
| C-050 | A | One named `ends_<wave>()` per table row makes the Ends when column executable and testable. |
| C-051 | A | Six shared exit codes, each with the session's next action; C's per-error numbers mix checks and guards. |
| C-052 | B | A Wave column and a two-way check against `data/error-codes.json`; C's 12 broad codes hide causes. |
| C-053 | C | An exclusive lock whose stale recovery must prove no writer remains, never by age; A's pid lock is close, B has none. |
| C-054 | C | The pointer moves only on a complete snapshot, so a failed pull never replaces good data; add A's second count. |
| C-055 | A | Remote branch names work from any machine; B's local worktree read sees one machine only. |
| C-056 | B | `--rebuild` backs up the old output first, a recovery path A lacks. |
| C-057 | A | One writer per file, pinned by a test; B breaks it on `questions.tsv` (X-018). |
| C-058 | A | Drops a ladder that needs a monitor and a message tool the list lacks; B and C keep it anyway. |
| C-059 | B | Three folders fit the verified stub-first glob; the exemption list A relies on does not exist in that test. |
| C-060 | A | General steps stay in the claim skill's existing `next-steps.md`, so nothing new is duplicated; case steps stay in each story. |
| C-061 | B | One `PLAN.md` is the "plan and decisions record" the seed lists; A spreads it over several files. |
| C-062 | B | `data/tsv-schemas.json` with every read and write going through it; A only promises header rows. |
| C-063 | B | Exact approval line from the verified `approval_line.py`, with write classes, and a bare yes refused; A takes free words. |
| C-064 | B | No fourth review, and the person may accept named findings; merge C's rule that a refresh cannot reset the cap. |
| C-065 | A | "Live newer than the last build" is an ordering check a script runs, plus `live` inside apply; B's 30 minutes is invented. |
| C-066 | NONE | Not a contest: all three forbid any exempt change after a PASS. |
| C-067 | A | A person opens the PR with `/sc:pr-submit`, and `publish-prep` binds the tree to the approved hash; C submits it itself. |
| C-068 | A | Answers Clay's 25 Nov blocked-by request for hard edges only, avoiding run B's partial-block defect; B adds unrequested milestone and Priority switches. |
| C-069 | C | Intent persisted before each call, drift never overwritten, no blind retry after a timeout (U-016). |
| C-070 | C | Required capability, observed refusal and proposed owner per row make the most actionable restricted list. |
| C-071 | A | A named handoff repository with separate PR and read roles fits any team; B publishes wherever the session runs. |
| C-072 | B | Publishes only what agents read; A's `map.json` and `RECORD.md` have no named consumer. |
| C-073 | B | A hashed fence with a kept tail is deterministic and tested; A's kept copy can leave two conflicting answers in one file. |
| C-074 | NONE | Not a contest: all three write paste-ready per-owner files and send nothing. |
| C-075 | A | An addendum in the target folder leaves its published files intact; B's rebuild cannot regenerate another run's folder. |
| C-076 | B | A config fallback refused once an identity file exists avoids A's per-run wait; seed Q4 lists branch names by role in config. |
| C-077 | A | Every story based on its repository's daily role matches run B's evidence; B's per-repository `base_role` adds an unneeded field. |
| C-078 | B | Drops the pin openly as a departure needing the person's yes, and notes tier names are literals; A's STOP fallback would need one. |
| C-079 | B | Four worker kinds without a synthesis reviewer, consistent with C-016; A keeps an extra check list. |
| C-080 | B | Non-goal is the honest verdict and points to the verified claim estimator; A marks M26 designed in with nothing built. |
| C-081 | B | Keeps run A's "already answered on GitHub" check that run B lost; A and C omit it. |
| C-082 | B | 31 designed in and 3 non-goals is accurate given C-080; A's 32 overstates M26. |
| C-083 | NONE | Not a contest: all three leave story supervision to the coordinator; keep B's note on the 22 lost hours. |
| C-084 | NONE | Not a contest: all three make ClickUp a non-goal. |
| C-085 | NONE | Not a contest: all three take SA 3.9.8 with a recorded exemption. |
| C-086 | B | Three title words or any other signal keeps recall; A's score of 6 drops a pair with three title words and one identifier. |
| C-087 | NONE | Not a contest: all three leave large changes out unless the owner says so. |
| C-088 | A | Cites the verified claim line 46 behaviour and reads links as hard; C only says verify, and never writes them. |
| C-089 | NONE | Not a contest: all three let holds, permission, spend and removal gate, and nothing else. |
| C-090 | A | One writer per file removes the hazard; B's pinned order still has two writers of `questions.tsv`. |
| C-091 | NONE | Not a contest: all three derive counts from the folder and tests; B's error-table check is a small extra. |
| C-092 | A | Every status call reads live and writes a new file, so a redated copy cannot exist. |
| C-093 | NONE | Not a contest: all three accept only verbatim recorded words as authority. |
| C-094 | NONE | Not a contest: all three publish the feature layer as files. |
| C-095 | B | Paired negatives, the defect matrix, and replay and import tests; merge C's opt-in live smoke test. |
| C-096 | B | Plan code, board counts and published path make the block checkable; A's `writes` field is one string. |
| C-097 | B | Most complete: path scan, make test and lint, developer guide file, PR route; drop its `.gitignore` row if runs leave the checkout. |
| X-001 | A | Only A builds themes before the cross-issue slices that need them. |
| X-002 | B | The owner may knowingly accept named findings with an explicit `accept-findings` token; C allows no outcome but another round. |
| X-003 | B | No fourth review matches the IronClaude review cap; A and C allow one by ruling. |
| X-004 | C | A refresh cannot reset the cap on the same unresolved finding; A and B leave that loophole open. |
| X-005 | B | Approval only in words typed in this session; an agent's relay is never consent, so A's relay rule is unsafe. |
| X-006 | A | The skill opens no PR, stated in Will Not Do and G14; C makes the planner submit it. |
| X-007 | A | In-progress work stays in with its configured person; B removes it from the plan. |
| X-008 | A | Leaving people get no new story and their work moves by theme bundle (H R63) without a per-story ruling. |
| X-009 | C | Exact approved removals only; A blanket-removes, and B blanket-removes left people. |
| X-010 | A | Recommended-answer questions stay in by rule 14 without naming waves A and F; B excludes them against its own rule. |
| X-011 | B | Seed Q4 puts branch names by role in config; B's fallback is refused once an identity file exists. |
| X-012 | A | Themes are rebuilt each run (17, then 20); a config list goes stale every iteration. |
| X-013 | A | Title words cross-check a card's judgment, catching the #926 class without deciding ownership. |
| X-014 | B | Three words as one tunable constant beside other signals; A's score loses title-only pairs; C has no false-positive evidence. |
| X-015 | A | Only A admits its tools cannot nudge; digest D line 272 shows the ladder ran on a Monitor loop. |
| X-016 | A | `~` paths are IronClaude convention (`~/.claude`, `~/.config/superclaude`); the forbidden form is a literal home directory. |
| X-017 | A | A real-name deny list lives in tests, not skill text, and is the only way to catch a real leak; C's scan is undefined. |
| X-018 | A | A pins one writer per file; B names a second writer in the same sentence. |
| X-019 | A | A's `rulings.tsv` has one writer verb; B's `overrides.tsv` also gets rows from `ongoing`. |
| X-020 | A | No block during a wait, matching verified coordinator return-contract line 12 and SKILL.md line 104; B has two last lines. |
| X-021 | A | A configurable IANA zone; C fixes Chicago for a team-agnostic skill (B is also configurable). |
| X-022 | A | A has `buckets.md` and `prompt-merge.md`; C has neither (B also has both). |
| X-023 | B | Inside A, the link synthesis adds a fifth wait; B avoids it with mechanical checks, the fix A should take. |
| A-001 | REJECT | No variant proves Project write scope at wave 0; a missing scope surfaces only after review and approval. |
| A-002 | QUALIFY | Readable fields are fine; the sort must define a missing value and stop on an unreadable endpoint. |
| A-003 | QUALIFY | Read through the contents API from the live default branch; the identity-file work must agree to that bootstrap. |
| A-004 | REJECT | Hand-written fakes prove logic, not shape; use scrubbed recorded responses plus C's opt-in live smoke test. |
| A-005 | QUALIFY | Measurable by a modification-time-versus-now verb rerun in a background Bash wait; every variant must name it. |
