# Round 1 debate: Advocate B (sonnet:analyzer)

Status: complete

## Advocate: Variant B

### Position Summary

Variant B is the most checkable of the three: every gate, check, template and error code in it has a named failing fixture (B s9 P1 to P17 and H1 to H12, s12.1, s12.2), and its test and template mechanics were checked against IronClaude's own test file. It has real defects that I concede below (an impossible wave order X-001, two one-writer breaks X-018 and X-019, a nudge ladder its tools cannot run X-015, a picked-up-work contradiction C-037), and where A or C has the better design I say so in the table.

### Steelman: Variant A

A is the most mechanically enforced design. One driver (`iterplan.py`) holds one `ends_<wave>()` function per wave row, so "Ends when" is code, and a recorded input hash that no longer matches marks that wave and every later wave stale (A s7 "Wave end checks"). Every run-folder file has exactly one writer verb, pinned by a test, and the dependency graph is computed as a union in code; that removes the cause of contradiction 9 instead of fixing one order (A s7, U-004). Waves put themes before cross-issue analysis, so its order is sound where B and C are not (X-001). All GitHub calls go through one `lib/gh.py` that builds `--repo`, refuses an owner outside `allowed_owners` and has a fake transport (U-005), which meets the fork rule by construction. A is also the only one with a read-only `--status` (U-001), a frozen `config.lock.json` with stated behaviour on a changed config (C-005), a closed list of exactly four waits that a test can pin (C-007), and shared exit codes 0 to 5 (C-051). Its blocked-by claim cites `refs/claim.md` line 46, which I read in this worktree and which does stop with `E-BLOCKED` on an open blocker (C-088, A-007). Its run folder outside every checkout is a serious answer to raw issue bodies of repositories with different readers (U-006).

### Steelman: Variant C

C is the smallest complete proposal and, on outward writes, the most careful. It limits GitHub writes to four mutations (project add, Iteration, assignee add, assignee remove), each with an input contract and a read-back contract (C s10, C-068). It persists an `intent` record before every network call, resumes by re-reading intent-only actions, treats a third observed value as drift and never retries blindly after a timeout (U-016, C-069). Identity is `(repository full name, issue number)` plus node id, with display keys as aliases and collision checks (U-017, C-012). A failed pull leaves the prior complete snapshot current (U-019). Its dependency record `{from, to, kind, scope, condition, evidence}` has the `completion` kind and a world-state wait with a resolver, which A and B lack (C-040). Its review-cap rule is the strictest: no approval-ready claim at the cap, and a refresh cannot reset the cap on the same unresolved finding (X-004). It also adds an opt-in live smoke test (U-018) and is honest about what it did not verify (the identity-file shape is marked UNVERIFIED and no second schema is invented, C s4).

### Key Strengths Claimed

1. Every check has a failing fixture. B s9 lists `check plan` P1 to P17 and `check handoff` H1 to H12, each with a "From" column naming the run B check it generalises; s12.1 gives every test a "Paired negative" column; s12.2 maps all eight defect ranks of the procedure review to a check and a fixture. A has a numbered `check map` list (A s7) but no per-rank matrix; C has no catalogue at all ("the 20 work-map check families", C s9 gate 2). Diff rows S-007, S-010, U-010.
2. The only end-to-end offline witness. `test_replay_fixture.py` runs a small golden run shaped like Iteration 4 through waves 0 to 7 with stored agent outputs and asserts reasons, rule letters, both checkers and byte-equal rebuilds (B s12.1). `test_shared_code_import.py` proves a sibling import with the real `uv run --no-project python` command. Diff rows U-009, C-095.
3. Template and test mechanics checked against IronClaude, not assumed. I read `tests/skills/test_coordinator_protocol.py`: `check_templates_stub_first` (lines 183 to 204) globs every `templates/*.md` and demands `Status: incomplete`, three headers each followed by `<!-- fill -->`, and no dash or absolute path. B's three folders (B s8.1 T1) keep prompts and published files out of that glob; `MAX_BUILT_REF_LINES = 60` and `MAX_SKILL_LINES = 200` (lines 29 and 30) are exactly what B s12 quotes. Diff rows C-059, U-011, U-013.
4. Approval is bound to an exact, typed line. `approved ap-<run-id>-plan-<12 hex>` with per-class `with` or `without`, `no-publish` and `accept-findings`, a bare "yes" refused (B s9 G5). The pattern comes from `cli/issue_pipeline/approval_line.py` and `plan_hash.py`, which both exist in this worktree. B also defines "Ends when" once for every wave and gate (record on disk, input hash equal, verdict or approval recorded; B s9). Diff rows C-063, C-050, U-007.
5. Hand edits are handled deterministically and locally. Built text sits between `BUILT-START` and `BUILT-END sha256:<hex>`, the human tail is kept, an edit inside the fence stops with `E-ITER-HAND-EDIT`, and `--accept-overwrite` and `--prune` leave a log (B s10.3). It needs no network read of the published copy (A does) and no extra manifest step (C does). Diff rows C-073, U-012.
6. It answers the open questions with checked facts. Q3: B found that `/sc:issue --claim` already has an hours estimator, and I confirmed `refs/estimate.md` line 21 ("set on 3 Dec 2026") and line 5 (spawn rule); so story files say "the claim produces the estimate" instead of a planner projection (B s13 item 3, C-080). Q4: it keeps the one check run A's decisions step did that run B lost, "has the owner already answered this on GitHub" (B s13 item 4, C-081). Diff rows C-080, C-081.
7. The configured writer is checked. `writer` must be a member and the running `gh` account must equal it, else `E-ITER-WRITER` (B s4, s12.3); A only records whichever account is logged in. Diff row C-027.
8. A repeatable, quiet rebuild. No timestamp in a generated body except README, log and brief (T8); every TSV has a header row and a schema in `data/tsv-schemas.json` read and written only through `iter_lib` (s8.4); a prepare verb never overwrites a worker file unless `--rebuild`, which first copies it to `snapshots/before-<verb>-<n>/` (s7). Diff rows C-056, C-062, S-009.
9. It states what its gates do not cover (B s9 last paragraph): a consistent but wrong card judgment, who typed the approval words, running story agents. Marking the limit is part of a checkable design. Diff row U-014.
10. It delivers the human artefacts the seed lists as outputs. One `PLAN.md` of 12 sections is the plan and decisions record (B s8.2, s10); a tally "31 of 34 designed in, 3 non-goals" opens s11; s13 follows the seed's 12 questions with Research, Overview and Recommendation and ends with the decisions that belong to the person. Diff rows C-061, S-011, S-012.

### Weaknesses in Variant A

1. The review cap has two exits that break the cap. A s9 "At the cap" lets the approver record a `review-extra` ruling for one more review (a fourth), and G12 lets "a coordinator relay the approver's words". The session's review-loop rule is at most 2 fix cycles and three reviews, then escalate; and A's own s9 opening says "another agent's message passes nothing". Diff rows X-003, X-005, C-064.
2. The template test is described wrongly. A s8 says the four handoff templates "are the only exemption the test allows" from stub-first. In the coordinator test I read (`tests/skills/test_coordinator_protocol.py:183-204`) the check globs every `templates/*.md` with no exemption list, so A's 23-template folder fails it unless that test is changed, and A does not say so. B's three folders avoid the problem. Diff rows C-059, S-009. (I read only the coordinator's test; whether A means a different "protocol test" for this skill is UNVERIFIED.)
3. The default run folder is not known to survive. A s4 and s13 Q1 default `run_root` to `~/.local/state/superclaude/iteration-plan/runs` and then say whether that survives a workspace rebuild is UNVERIFIED. Resume depends on that folder (A s1 "Resume"). Diff rows C-004, X-016.
4. The router budget has no slack. A s13 Q12 estimates `SKILL.md` at "about 126 lines; this is an estimate, not a count" against a 127 ceiling, with 14 waves plus R, 22 codes, usage stops and Will Do and Will Not Do. The fallback (move scenarios to `refs/errors.md`) is a plan, not a measurement. Diff row C-049, assumption A-008.
5. The leaving-person write is the widest write in any variant. A s6 plans one `assignee-remove` row "for every open issue in every configured repository still assigned to that login", including issues outside the approved story set. C s10 limits each remove to an exact issue and login with a whole-set read-back. Diff rows C-046, X-009.
6. No plan-and-decisions record. A s3 drops `RECOMMENDATION.md` and `DECISIONS.md` and s8 offers `record.md` (run facts), the approval brief, overviews and `map.md`; the seed lists a "plan and decisions record" as the first output both runs produced (seed Q5). Diff row C-061.
7. The hand-edit rule is not mechanically checkable. A s10 compares the published copy on the `pr_role` branch (a network read) with `handoff.prev/`, keeps differences in a notes section, and has the session decide whether an edit "changes an answer, route or gate". That classification is judgment, so no test can pin it as B's hash fence can. Diff row C-073.
8. Two internal inconsistencies. A s1 says "four waits only" but G5 (wave 4) and `prepare qa --target links` exit 5 with `E-ITER-REVIEW-CAP` (X-023). The dependency grammar has no `completion` kind although A's own s5 factor row says run B added a "completion constraint" (C-040).

### Weaknesses in Variant C

1. It misses the seed's success criterion for open questions. C s13 has 15 items that do not follow the seed's 12; seed Q1 is split over items 1 and 10, Q9 over items 10 and 11, the contradictions question has no item, and there are no Research or Overview parts (diff S-011, High). The seed requires "each open question as its own item with research, overview and recommendation".
2. It hard-codes one team's time zone. C s4 requires `timezone` to be "exactly `America/Chicago`", against a seed topic of a skill "for whatever team a single config file names" (diff X-021, C-025).
3. It is not checkable where it matters. C s9 gate 2 names "the 20 work-map check families" without listing them; C s12 has nine test groups with no file names and no paired negatives; its error codes are 12 broad ones (`E-ITER-CHECK` covers every checker failure) (diff S-007, S-010, C-052).
4. It has the same impossible wave order as B. Wave 3 `pairs` makes "whole-bucket slices" and `prepare-map-inputs` reads "checked cards/buckets" while "bucket judgment, check buckets" is wave 4 (C s3, s7; X-001). Its bucket step also has no template or prompt in the template table (X-022).
5. Its tool list cannot be checked. C s12 says allowed tools "add Task/Agent and Skill only when the actual dispatcher needs them", so no test can pin it (C-009); and it has the skill submit the publication pull request through `/sc:pr-submit` (C s9, s3 wave 9), a second outward operation that A and B keep with the person (X-006).
6. It keeps config themes and expansion waves the evidence retires. `themes[] {id, description, preferred_owner}` is in config although themes are rebuilt from cards every iteration (17 in Iteration 3, 20 in Iteration 4; A s4, B s4), and it keeps expansion waves A and F while it says "no separate decisions-agent wave" (X-010, X-012).
7. It prescribes a timed nudge ladder it has no tool to run (observe every 60 seconds, nudge at 15 minutes; C s9) and a two-shared-word pair threshold justified only by "recall matters more than threshold precision" with no false-positive evidence (X-014, X-015).
8. It leaves the model pin and the identity file open. C s4 and s13 Q8 add an optional model policy string that does nothing defined and defer the decision to "before implementation acceptance"; branch-sensitive generation stops until the identity schema is verified, so the skill cannot build a handoff today (C s4; the identity file is not on `origin/integration`, seed Enrichment). Diff rows C-078, C-076.

### Concessions

1. X-001, impossible order (High). B wave 3 builds relation "slices of whole buckets" (B s7 `iter_prepare.py`) and wave 4 builds buckets, whose `deps.tsv` "is written by `iter_prepare.py buckets` from cards and relations" (B s8.2). Each wave needs the other's output. A's themes-first order (A s3 "Order change against P") is correct.
2. X-018 and X-019, broken one-writer claims. B s7 says "`questions` has one writer and `relations-apply` appends to it", a second writer on the file whose double writer caused contradiction 9. B s6 says `overrides.tsv` is written only by `override add`, but s8.2 has `iter_select.py ongoing` write `status-note` rows into it and P16 requires every `by` to be a member. A's one-writer rule pinned by test is better.
3. X-015 and C-058, a ladder with no clock. B s3 keeps nudge at 15 minutes and replace 10 minutes later, but B s1 `allowed-tools` is `Read, Write, Edit, Bash, Task`, with no monitor or message tool, and the session's own Bash tool blocks foreground `sleep` (the diff's A-005 evidence). A's "checker passes and quiet 90 s, one replacement, no timed nudge" is the consistent answer.
4. C-037 and X-007, picked-up work. B s5 rule 3 puts claimed or in-progress issues out as `picked-up`, yet wave 5 "flags PICKED-UP" stories and writes them a status note, and check P15 requires a status note for "every picked-up story". An out issue has no story. A and C keep the work in with its current owner.
5. X-004 and C-064, refresh resets the cap. B s3 and s9 G5 say a refresh "starts a new loop" with the cap restarted. C's "a refresh is not a way to reset the cap on the same unresolved finding" is stricter and right. B's "no fourth review" (G4) is right; its refresh path undoes it.
6. X-020, the result block against `DECISION NEEDED:`. B s1 ends every wait with that line while s12.4 prints the block last "also after every stop". A and the coordinator (`sc-coordinator-protocol/SKILL.md` lines 87 and 104) keep waits and the block apart.
7. C-065 and U-022, an invented number. `live_max_age_minutes` default 30 is, in B's own words, "a design choice, UNVERIFIED". A (a `live` read newer than the last build, and again inside `apply`) and C (re-read immediately before presentation and apply, no age rule) avoid it.
8. C-068, too many write classes. Seven classes (B s10.1), three switched off, each needing read, write and read-back code and tests. run B wrote only four. C's four mutations are the smaller, proven set. Also C-028: B has no way to say "needs organization owner" or "needs host investigation" for a person (A's `needs` tags do), and C-049 and A-008: B has 12 waves and 25 codes in a 127-line router with no estimate.

### Shared-assumption responses

A-001: REJECT - A passing `gh auth status` plus repository permissions does not show Project v2 write rights; B s9 G1 has the same gap. Add a wave 0 write-capability probe (the exact API field is UNVERIFIED) so a missing scope fails before review, not after approval.
A-002: QUALIFY - The organization issue-field read works only where the feature exists and the account can read it; define the sort position of an issue with no Priority or Complexity (for example last, recorded as `unset`) and let B's `priority.source` fall back to the Project field.
A-003: QUALIFY - Reading the identity file without a checkout needs a stated bootstrap: fetch it with `gh api` from the live default branch, record the ref, and stop only the role-dependent output if it is absent. The file's name and format stay UNVERIFIED.
A-004: QUALIFY - Hand-written fakes can pass while the live API differs. Capture fixtures from recorded live responses once, mark each as recorded, and keep C's opt-in live smoke test (U-018); B's fake `gh` fixtures (B s12.1) are hand-written today.
A-005: QUALIFY - "Quiet for 90 seconds" is measurable with one `stat` of the file's modification time against the current time, so no monitor tool is needed. A timed nudge ladder is not measurable with that tool list, which is why X-015 and C-058 favour A's no-ladder rule.

### Per-point positions

| Point | Winner | Note |
|---|---|---|
| S-001 | A | A's design-stance paragraph states where scaffolding is allowed; B's founding finding is good but narrower; C has no front matter. |
| S-002 | B | B's distinct prefixes and an Answers cell per row keep citations checkable; C overloads the letter R three ways; A close. |
| S-003 | B | B keeps a traceable Answers cell on every row at 559 lines; C is too thin to check, A longer for similar content. |
| S-004 | B | B's numbered sub-parts (8.1, 10.3, 12.4) can be cited exactly; A uses bold labels, C is flat. |
| S-005 | A | A adds where the Iteration 4 steps went, an order-change note and a sourced dropped table; B's table has equal columns. |
| S-006 | A | A's per-verb table (reads, writes, checks) plus shared exit codes is more checkable than B's script table; C thinner. |
| S-007 | B | B's tables P1 to P17 and H1 to H12 carry a From column and per-ID fixtures; A lists 22 checks as prose; C none. |
| S-008 | B | B's gate table has Ends when and Answers columns plus a gates-do-not-cover paragraph; A has more gates but less candour. |
| S-009 | B | B's rules T1 to T8 plus a 22-row inventory with class and checker; A's table lacks template rules; C has no checker column. |
| S-010 | B | B pairs every test with a negative and adds a defect-class matrix and 15-row registration; C names no test files. |
| S-011 | B | A and B both follow the seed's 12 items with Research, Overview, Recommendation; B adds the person's-decisions list; C fails the seed criterion. |
| S-012 | B | B opens with a tally and Status plus evidence columns; A's verdict table is equal; C has no tally. Tally accuracy is C-082. |
| C-001 | A | A's `docs/designs/sc-iteration-plan.md` follows the `sc-closeout.md` precedent; B's follows `issue-watcher.md`; C names no path. |
| C-002 | A | A's `--iteration` flag, `--status` and a usage stop for `--resume` with `--config` are most complete; C's option id is opaque. |
| C-003 | A | A takes the target on the command line, default next by start date and covered by approval; B puts a per-run value in team config. |
| C-004 | NONE | A is safer for raw issue bodies; B matches the gitignored `.dev/` precedent and A's own survival worry; both UNVERIFIED. Keep `run_root` configurable. |
| C-005 | A | A freezes `config.lock.json`, reports a changed file and keeps the locked copy; B states nothing; C refuses until a refresh. |
| C-006 | A | A prints no block on a worker refusal, as the coordinator does for `E-COORD-NOT-A-PERSON-SESSION` (SKILL.md line 87). |
| C-007 | A | A's closed list of four waits is testable; B's list is open ('gate classes'); C names no closed set. |
| C-008 | A | A prints no block during a wait, as the coordinator does; B conflicts with itself (X-020); C appends the marker to the block. |
| C-009 | B | A and B both pin `Read, Write, Edit, Bash, Task` by test; C's 'minimum tools' cannot be pinned. A and B tie. |
| C-010 | A | A's Will Not list is the most complete (no commit, push, worktree, Orca link flag, secret); C lets the skill submit a PR. |
| C-011 | A | A lists umbrella, board item and blocked-by link as objects; all three create no issue for an epic or feature. |
| C-012 | A | A's prefix keys fix the 20013 misread that B's offset scheme keeps; C's canonical id plus node id is sound but carries two schemes. |
| C-013 | A | A renders every issue through one helper `lib/render.py`; B's `{{ISSUE_REF}}` plus checks is equivalent; C is unspecific. |
| C-014 | A | A's 14 waves plus R each end on one checkable condition and order themes before cross-issue; B and C have the X-001 order defect. |
| C-015 | A | A orders themes before cross-issue slices; B and C need buckets before they exist (X-001). |
| C-016 | A | A keeps an independent `rf-qa` synthesis review (run B's found 8 blocking contradictions); B's mechanical check is more checkable but cannot judge. |
| C-017 | B | B's skip rule ends the wave with a logged `no-pairs`, a checkable state; all three keep the pass mandatory. |
| C-018 | A | A reads carry-over and ongoing work in wave 1 as board facts and re-reads them at approval and apply. |
| C-019 | A | A's wave R row has drift report, re-check and PR reads with templates; B's five sub-steps are equal; low stakes. |
| C-020 | A | A's `--status <run-id>` is a real invocation for a status report; B builds it only in wave 9; C names none. |
| C-021 | A | A's dropped table gives reason and source per step; B's list is close; C keeps expansion waves A and F while dropping the decisions agent. |
| C-022 | A | A copies the issue-watch precedent and stops on a missing file; C's required `--config` is also sound; B's example file refused as shipped is good. |
| C-023 | C | C names the fork-parent exclusion in config validation; B has it only in the error table; A's several owners widen the surface. |
| C-024 | A | A's single `approver` role is clearer than B's `owner` (overloaded with issue owner) and C's list. |
| C-025 | B | B requires a zone with no default; A is equal (any IANA zone); C hard-codes America/Chicago (X-021). |
| C-026 | A | A names the live reads (`.permissions.push`, collaborator permission endpoint) and records `push source`; B's explicit access map is a better shape. |
| C-027 | B | B's `writer` field is checked against the running gh account (`E-ITER-WRITER`); A only records it; C has no field. |
| C-028 | A | A's closed capability tags and card `needs` turn 'needs host investigation' into data; B has none; C never says where a need comes from. |
| C-029 | A | A's integer share is used only for tie-breaks with no sum rule; B's sum-to-1 check adds a failure mode for no use. |
| C-030 | B | B's nine closed exclude tags match the Iteration 4 light-load rulings; A and C use size and flag fields. |
| C-031 | A | A lets the card's `area` judgment decide, title words only cross-check; B's `theme` key in `owns` contradicts its own 'themes not in config'. |
| C-032 | A | A and B keep themes per run (17 and 20 themes in Iterations 3 and 4); A also closes P's open item on theme owners. |
| C-033 | A | A's scan adds structural patterns (non-variable `--repo`, five-digit run) to the name deny-list; C's scan is unspecified. |
| C-034 | B | All three drop weights; B ties the choice to the finding that no defect was a mis-ranking (PR s7.1) and leaves a `schema: 2` path. |
| C-035 | A | A's three new card fields each answer a recorded defect; B's `hold-or-blocker` is UNVERIFIED against Iteration 4; C adds none. |
| C-036 | A | A puts `gate` on the card and takes `hold` out of selection; B's 'Needs a ruling' creates a wait outside the closed set. |
| C-037 | A | A keeps picked-up work in with its person and a Scope line; B contradicts itself (out, yet a status note). |
| C-038 | A | A orders carry-over after exclude and move rulings and turns a dependency on an out issue into an 'after' line; B and C are simpler. |
| C-039 | B | B states the Q wave rule (XS, S, M, no architecture change) and drops waves A and F consistently; C keeps A and F. |
| C-040 | C | C's record has `evidence`, a `completion` kind and a world-state wait with a resolver; A and B have no `completion` kind. |
| C-041 | A | A counts live blocked-by links as `hard` and lets them win over the card; B and C leave the selection effect unstated. |
| C-042 | B | B adds 'in this iteration before later' and the card `kind` tie-break from Clay's gap, enhancement, bug ranking (dH R3). |
| C-043 | A | A filters candidates first, then applies seven ordered rules with run B forms; B's S rule writes `person` rows after T, out of order. |
| C-044 | A | A's higher-rule-wins pair rule leaves 'between people' lines; B's `person` rows would override area and access rules. |
| C-045 | A | A raises `E-ITER-NO-OWNER` and records a session exclude; B's `no-writer` is not in B's own closed reason list. |
| C-046 | A | A matches run B (a leaving person is never a candidate, assignment ignored); B admits leaving members; C's exact removals are safer. |
| C-047 | A | A's append-only `rulings.tsv` has supersede and approver quotes; C's `overrides.json` is as good; B lacks supersede and has two writers. |
| C-048 | A | A's one driver enforces wave order and staleness in code; B's seven scripts leave order to the session; C's driver is close. |
| C-049 | A | A estimates the router (about 126 lines) and has a fallback; B verified the ref cap (60) but never estimates its 25-code router. |
| C-050 | B | B defines 'Ends when' once (record, input hash, verdict) for waves and gates and tests resume; A and C are code-level equals. |
| C-051 | A | A's six shared exit codes let the session act on the exit; B has no numeric scheme; C's per-code numbers are heavier. |
| C-052 | B | B's 25 codes each give wave and next action and mirror `data/error-codes.json`; A's 22 are close; C's 12 are too broad. |
| C-053 | A | A's `run.lock` with pid and start time and `E-ITER-RUN-LOCKED`; C's stale-lock proof is careful; B has no lock. |
| C-054 | A | A's second live count catches truncated pulls (42 issues appeared in an hour); C's immutable current pointer is a good addition. |
| C-055 | A | A reads remote `issue-<n>` branches and records that unpushed work is not seen; B's local worktree read is machine-bound. |
| C-056 | B | B's `--rebuild` first copies the output to `snapshots/before-<verb>-<n>/`; A only refuses; C keeps revisions. |
| C-057 | A | A's one writer per file is pinned by test; B breaks it on `questions.tsv` (X-018); C replaces derived data. |
| C-058 | A | A uses checker plus 90 s quiet and one replacement, since its tools have no monitor; B and C prescribe a ladder they cannot run. |
| C-059 | B | B's three folders keep the existing stub-first glob reading only class A (test lines 183 to 204); A's 'only exemption' claim is unverified. |
| C-060 | A | A reuses the claim skill's own next-steps and `chains.md`, authored once; B's `epic.md` and C's `workflow.md` add a new copy. |
| C-061 | B | B's single 12-section `PLAN.md` is the plan and decisions record the seed lists; A has none; C splits into two files. |
| C-062 | B | B's `data/tsv-schemas.json`, read and written only through the schema, is the strongest header-row design. |
| C-063 | B | B's exact `approved ap-<run>-plan-<hex>` line copies the real `approval_line.py` pattern and refuses a bare yes; A's free words are paraphrase-prone. |
| C-064 | NONE | B has no fourth review but a refresh resets the cap (X-004); C blocks the reset but allows an extra round; A allows both. Combine. |
| C-065 | A | A refuses a brief unless a `live` read is newer than the last build and reruns it inside apply; B's 30-minute rule is arbitrary. |
| C-066 | NONE | All three agree: no change is exempt after a PASS. Not a contest. |
| C-067 | A | A and B keep PR opening with the person through /sc:pr-submit; A's Will Not is explicit; C adds a second outward operation. |
| C-068 | C | C's four mutations are what run B wrote and avoid blocked-by writes that can stop `/sc:issue --claim` (claim.md line 46); B's seven classes add surface. |
| C-069 | C | C persists intent before each call and never retries blindly after a timeout; A and B retry once after a failed write. |
| C-070 | C | C's restricted report names refusal, capability, proposed owner and next action with no bypass; B's 'first member in config order' is arbitrary. |
| C-071 | A | A validates exactly one `handoff_home` repository and a `pr_role`, so the target is configured, not 'the current checkout'; C is close. |
| C-072 | B | B publishes only what story agents read and drops `map.json` (risk marked UNVERIFIED); A adds `map.json` and `RECORD.md`; C adds a manifest. |
| C-073 | B | B's hashed fence with a kept tail and `--accept-overwrite` is local and testable; A needs a remote read and judgment; C stops for an import. |
| C-074 | A | A drafts messages in wave 8 and finalizes them with apply results; all three have a person paste them. |
| C-075 | A | A's `move` ruling writes the target iteration row and an addendum in that iteration's folder; B's 'rebuild regenerates' cannot reach another iteration's folder. |
| C-076 | B | B's config branch map is refused once an identity file exists, so the skill works today; A forces a wave-0 wait; C stops generation. |
| C-077 | B | B's per-repository `base_role` fits repositories whose work lands on another role; A fixes `daily`; C is unspecific. |
| C-078 | B | B drops the pin, records models and flags the departure from Clay's R13 as needing the person's yes; A is close; C leaves it open. |
| C-079 | A | A keeps four analyst kinds plus one `rf-qa` prompt with four check lists; B is equal but drops synthesis review; C omits a bucket prompt. |
| C-080 | B | B found the claim's existing estimator (`refs/estimate.md` line 21 checked) and records M26 as a non-goal; A calls M26 designed in without a figure. |
| C-081 | B | B restores the lost 'already answered on GitHub' check into `check cards`; A and C drop it or keep a record without it. |
| C-082 | B | B and C count 31 designed in plus three non-goals, which matches their designs (no time projection built); A's 'M26 designed in' overstates. |
| C-083 | B | All agree M23 is a non-goal; B names what stays unaddressed (22 hours lost over a weekend). |
| C-084 | NONE | All three agree ClickUp is a non-goal; the later route differs but none builds it. Not a contest. |
| C-085 | NONE | All three take SA 3.9.8 (never selected unless exempt). Not a contest. |
| C-086 | B | B picks three words as one constant in `data/thresholds.json` from the script that ran; A's five tuned scores and C's two words lack evidence. |
| C-087 | NONE | All three leave large changes out and allow only an owner-evidenced override. Not a contest. |
| C-088 | A | A cites `refs/claim.md` line 46, which I read: it stops with `E-BLOCKED` on an open blocker; B and C are right but less exact. |
| C-089 | NONE | All three treat holds as gates and ordinary questions as non-gating. Not a contest. |
| C-090 | A | A removes the order problem with one writer per file; B pins a list but keeps two writers; C's driver enforces the order. |
| C-091 | NONE | All three avoid typed counts; B's two-way error-code check is a small extra. Not a contest. |
| C-092 | B | B takes 'Checked at' from the `live` log entry and `check approval` compares it; A names files by read time; C uses generation ids. |
| C-093 | B | B binds authority to an exact line with plan code and refuses a paraphrase; C's 'resume is not mutation authority' is a good rule. |
| C-094 | NONE | All three publish the feature layer as files. Not a contest. |
| C-095 | B | B's 14 test files each have a paired negative, plus a replay fixture and defect-class matrix; A's 18 files are strong but no end-to-end run. |
| C-096 | B | B's eight keys are structured (`board {written, skipped, mismatches}`, wave, plan code) with consistent complete, partial and stopped rules; A's `writes` is a free string. |
| C-097 | B | B's 15-row table adds the `.gitignore` entry (I found none covering `.dev/iterations`), a path scan and `make test`; all mark the plugin mirror UNVERIFIED. |
| X-001 | A | A orders themes before cross-issue slices; B and C each need the other's output first. |
| X-002 | B | B's `accept-findings` is a separate typed class that 'does not pass G4', refused unless blocking findings are open; A is equal; C blocks any approval. |
| X-003 | B | B has no fourth review, matching the review-loop rule (two fix cycles, then escalate); A and C allow a fourth. |
| X-004 | C | C refuses a cap reset on the same unresolved finding; A and B let a refresh open a new loop (B concedes). |
| X-005 | B | B and C require the person's typed words; A lets a coordinator relay them, against A's own 'another agent's message passes nothing'. |
| X-006 | A | A and B keep PR opening with the person through /sc:pr-submit; C lets the skill submit it. |
| X-007 | A | A keeps picked-up work in with its current person and a Scope line, as C does; B puts it out and contradicts itself. |
| X-008 | A | A and C give a leaving person no new work (run B ignored the leaving assignee); B admits leaving members as candidates. |
| X-009 | C | C removes exact issue and login pairs with a whole-set read-back; A's every-open-issue sweep widens the write; B limits it to `left`. |
| X-010 | B | B drops waves A and F with the decisions step; A implies it in rules 13 and 14; C keeps them. |
| X-011 | B | B's map is a fallback refused once an identity file exists, so the skill works now with one source; A forces a wave-0 wait. |
| X-012 | A | A and B keep themes per run (rebuilt from cards each iteration); C's config themes go stale. |
| X-013 | A | A uses title words only as a cross-check against the card's area; B refuses them outright; both avoid the #926 miss. |
| X-014 | B | B picks three words as one tunable constant, marked UNVERIFIED on false positives; C's two words have no evidence. |
| X-015 | A | A drops the ladder because its tool list has no monitor or message tool; B and C prescribe it anyway. |
| X-016 | A | A may default to a home path: issue-watch config already lives under `~/.config/superclaude`; the seed bans only `/home/coder` and `src/superclaude` paths. |
| X-017 | A | A has invented example values plus a deny-list scan with structural patterns; C's synthetic-only fixtures leave the scan unspecified. A false conflict. |
| X-018 | A | A's one writer per file avoids it; C replaces derived data on replay; B appends to `questions.tsv` (conceded). |
| X-019 | A | A writes `rulings.tsv` only through `ruling`; C validates `overrides.json` by script; B has a second writer for `status-note` rows. |
| X-020 | A | A prints no block during a wait, as the coordinator does; C ends the block with the marker; B prints both last. |
| X-021 | B | B requires a zone with no default (A is equal); C's `America/Chicago` fixes one team in a team-agnostic skill. |
| X-022 | A | A has `buckets.md` and `prompt-merge.md`; B has `buckets.md` and `bucket-prompt.md`; C names no bucket template. |
| X-023 | B | B and C have no second cap wait; A's wave 4 review cap contradicts its four waits. B's own wait list is looser (C-007). |
| A-001 | REJECT | Auth status plus repository permissions does not prove Project write rights; add a wave 0 probe (API field UNVERIFIED). |
| A-002 | QUALIFY | Readable only where the feature exists; define the sort position of an issue with no value. |
| A-003 | QUALIFY | Needs a bootstrap read of the identity file from the live default branch with the ref recorded; format UNVERIFIED. |
| A-004 | QUALIFY | Capture fixtures from recorded live responses and keep C's opt-in live smoke test; B's fakes are hand-written. |
| A-005 | QUALIFY | A `stat` of the modification time measures 90 s quiet; a timed nudge ladder cannot run with this tool list. |
