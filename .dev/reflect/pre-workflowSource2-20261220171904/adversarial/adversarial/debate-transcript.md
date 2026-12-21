# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe; Round 3 is deep only)
- Convergence achieved: 100% (13 of 13 points), CONVERGED
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (Variant 1 advocate, opus, analyzer persona; Variant 2 advocate, opus, qa persona)
- Omissions: none (both advocates answered A-001, A-002 and A-003 in Round 1)

## Round 1: Advocate Statements

### Variant 1 Advocate (opus, analyzer) — Round 1

#### Position summary

Variant 1 is the stronger card on correctness. Its four Blocking rows are acceptance checks in the plan that fail mechanically against today's files; I re-read each one below. Variant 2 found none of them, and it marked D-003 and D-017 (two of the first review's corrections) as fixed when they are not. Variant 2 did find three real defects Variant 1 missed (the shared flag reader, the G01 fixtures, and the idle versus exited conflict), so the merged result needs rows from both cards, and Variant 1's "18 of 19 fixed" sentence has to go.

#### Steelman of Variant 2

Variant 2's strongest argument is that two of its Blocking rows hit the plan's core mechanism, not its wording.

- Row 1 (the shared helpers cannot serve the new script). Task 4 tells `live-session.sh` to load `common.sh` "for `usage_error`, `parse_flags` and `refuse` the way `run-test.sh` does" (plan:64). `parse_flags` accepts only a fixed list of flag names (`common.sh:92-93`), and none of `--workspace`, `--environment`, `--version`, `--terminal`, `--line`, `--out`, `--folder`, `--source`, `--path-first` or `--shell` is on it. `refuse` always prints `REFUSE <token>: ...` (`common.sh:77-80`), while the design requires `LIVE refuse <token>` (`design.md:48`, `:51`) and Task 4's acceptance requires every verb to end with one `LIVE` line (plan:75). Followed literally, the reuse instruction yields a script that fails its own tests.
- Row 2 (nothing makes the G01 fixtures). Task 12 says the clone block "runs G01's scripted tiers on the workspace (they make `/tmp/d05`)" (plan:182). But G01 Step 5, the step that makes `/tmp/d05`, holds only a `reuse:` line and no fenced block (`G01-routing-help.md:99-107`), and `run-test.sh` reports such an entry as `NOBLOCK`, "the session runs it" (`run-test.sh:51`, `:143`, `:228`). After `ready` restarts the workspace and empties `/tmp` (plan:23), no step of the plan creates `/tmp/d05` for Step 8 and Steps 9 to 11 (`G01-routing-help.md:156`, `:166`). The design did say "their reuse entries too" (`design.md:103`); the plan's helper method (plan:101) dropped that.

What else Variant 2 gets right: its per-correction coverage section is the better structure for a regenerated plan; its verdict that D-004, D-007 and D-008 are incomplete is correct; its row 4 holds (D05 Step 8 types `/exit` at `D05-routing-core-files-issue-templates.md:175`, the shell line ends `; exit` per plan:105, `design.md:56` names exactly this as the `exited` case, yet plan:190 demands `LIVE idle` after each `send`). All five of its rows held under calibration, and it out-scored my card on citation grounding (0.90 against 0.88) and coverage (0.85 against 0.80).

#### Strengths claimed

1. Four Blocking rows that are certain, not judgement calls. Each is an acceptance check of the plan that cannot pass as written.
   - Row 1: plan:72 puts `live-session.sh` "after `scripts/build-template.sh`" in the G01 presence loop (`G01-routing-help.md:68`). `tests/skills/test_release_testing_build_template.py:1770` asserts `files[-2:] == ["scripts/record.sh", "scripts/build-template.sh"]`, and Task 4's acceptance runs that file (plan:75). The error is inherited from `design.md:79`, and `design.md:88` cites only lines 1772-1777 of the test. That matters for the debate: a reviewer that checks the plan against the design, instead of against the test file, marks D-003 fixed, which is what Variant 2 did.
   - Row 2: plan:137 requires `grep -n 'PERSON\|sandbox repository on the person' G01-routing-help.md` to print nothing. `G01-routing-help.md:28` holds `~/.claude/PERSONAS.md` in a Tier A command Task 8 does not touch; grep is case sensitive and `PERSONAS` contains `PERSON`, so the check always matches.
   - Row 3: plan:148 requires `grep -n "PERSON\|person's step"` on G06 to print nothing. Task 9 edits only line 17, line 171 and the Step 5 heading at line 295 (plan:145). `G06-pr-git-closeout.md:5` ends "or is a person's step", so the check fails. (Line 305 is stale wording but does not match the grep; the card lists it only as stale.)
   - Row 4: plan:87 rewrites `refs/run.md` line 12 so that "only its Tier C waits for `LIVE ready`" and limits the pin deletions to lines 1320-1321, 1032-1035 and 1086, "and only those". `tests/skills/test_release_testing_protocol.py:1048-1051` pins the line-12 sentence "A `live` row waits for the ending line of the build of the head it runs on" (`refs/run.md:12`). `design.md:90` has the same incomplete list, so this one is also inherited.
2. Variant 1 is the only card that shows D-017 is still broken. Row 6: plan:87 adds `ready` "before the first live part (keep the sentence "Before the first `live` row, read the line that ends the build script")". That sentence is at `SKILL.md:82` and pinned at `test_release_testing_protocol.py:1344-1347`. Once every group row with Tier C entries is `Runner: live` (plan:31), `SKILL.md` still makes the whole row, Tier A and B included, wait for the build, which `source.md:27` (D-017) forbids. Unlike rows 1 and 4, this defect is the plan's own: `design.md:68` says only "before the first live part", and the "keep the sentence" clause appears first in the plan. Variant 2 marks D-017 covered.
3. Every row names a concrete fix (actionability 0.78 against 0.55): put the new entry before `scripts/record.sh`; anchor the grep as `\[PERSON\]`; add G06 line 5 to Task 9; add test lines 1048-1051 to the delete list or keep the pinned words; reword `SKILL.md:82` and move its pin; add G17's login SKIP rule to G01 Step 8.
4. Row 7's core holds and is sharper than its calibration credited. Version names have the form `stg-<12 hex>-<run id>-<n>` (`design.md:24`), so one commit can have several versions, and the design proved that even an update on the same version rebuilds (`design.md:27`). But `ready` runs the update only when the installed commit differs from `--head` (`design.md:47`; plan:65). plan:181 asks for "the newest ... name ... and the version before it" so that "the update path and the forward restart run live". If "the version before it" is an older build of the same commit, the first `ready` may read an equal commit and skip the update, depending on what the workspace already runs; if it is a version of an older commit, the plan never says where that commit's 40-hex `--head` comes from, yet plan:190 requires `head=` to equal the version's commit. Under either reading Task 12 is under-specified.
5. A wider risk surface (0.85 against 0.80). Row 5 names the most likely real-world way Task 12's "Routing guide not found" check (plan:189) fails: D05 Step 8 starts Claude with a fresh `HOME`, and the guide says it may ask for a login, marked UNVERIFIED (`D05-routing-core-files-issue-templates.md:168`, `:171`); plan:105 only answers "first-run screens", and no session can complete a login. The repository already has the answer for the same situation in `G17-session-ccsession.md:207` ("SKIP with the reason when ... Claude Code asks for a login"). Variant 2 does not mention this.

#### Weaknesses identified in Variant 2

1. Its coverage section is wrong on D-003. It lists D-003 as covered (variant-2 card line 33), but Task 4's own pytest acceptance fails on `test_release_testing_build_template.py:1770` (strength 1, row 1).
2. It is wrong on D-017. It lists D-017 as covered (card line 33), but `SKILL.md:82` keeps the "Before the first `live` row" sentence by the plan's own instruction (plan:87), and `refs/run.md:12` cannot be rewritten without breaking the pin at `test_release_testing_protocol.py:1048-1051` (strength 2; rows 4 and 6).
3. It missed every self-failing acceptance check. Its "acceptance-table audit" covered "the design's 6 acceptance rows" (card line 28), not the plan's own grep and pytest checks run against today's files, and that is where rows 1 to 4 of my card live. A plan whose Task 4, Task 5, Task 8 and Task 9 cannot pass their own acceptance stops the executor at four gates; Variant 2 reports none of them.
4. Its grades contradict its labels. Rows 3 and 4 say "Blocking (Decision)" in the text and MEDIUM in the severity column (card lines 22-23). On the focus area of deviation classification this is the worst kind of error: the merge cannot tell from the card whether the finding blocks the plan.
5. Row 3 is over-graded. `source.md:22` files D-008 under "Findings the new plan must not repeat (HIGH-labelled or Medium)", not under the blocking list of `source.md:7`, so a partial repeat of it carries at most that grade. The real release path still passes the live staging head (plan:87 `--head <40-hex>`; `design.md:102`), so the design's criterion at `design.md:121` holds for release runs; only Task 12's proof of the script uses the fallback. Row 3's substance is right (see X-001); its Blocking grade is not.
6. It names no fix (actionability 0.55). Row 1, for example, does not say whether to extend the fixed flag list in `common.sh:92` (the existing pattern: `--coder-repo`, `--coder-workflow` and `--coder-ref` were added there) or to give the new script its own reader and its own `LIVE refuse` printer; row 4 does not say which of the two conflicting conditions to change.
7. Row 1 is incomplete. It names three rejected flags and misses that a flag with no value, `--shell`, cannot pass `parse_flags` at all (`common.sh:106`); its calibrator flagged this, and the diff analysis promoted it to A-003.
8. Row 5 audits a reviewer brief (`reviewer-briefs/reviewer-2.md:83-122`), not the plan, and the card itself says it is "not evidence that the plan follows a forbidden model". It is not a plan deviation.

#### Concessions

1. The sentence "Eighteen of the 19 listed are fixed" (variant-1 card lines 13 and 32) is wrong, and my own rows contradict it: rows 4 and 6 show D-017 still broken, and row 7 shows D-008 incomplete. I withdraw it.
2. My card missed Variant 2's rows 1, 2 and 4. All three hold, and rows 1 and 2 are Blocking. I counted D-004 and D-007 as fixed; they are not.
3. Row 7 only partly holds as written. plan:181 does tie the newest version to a staging commit, which gives its 40-hex head; the real gaps are the older version and the clone block's missing pass condition. Variant 2's framing adds a part my row did not state: plan:181 departs from `source.md:25` ("the template version of the staging head"), and plan:190 checks `head=` against "the version's commit" instead of the staging head of `design.md:121`. The merged row should carry both.
4. Row 5's location is Task 8 (plan:134, the G01 Step 8 edit), not Task 5.
5. Rows 8, 9 and 10 are labelled Drift but are risks, not deviations. Row 8's run file, local to one host, is exactly what the design specifies (`design.md:50`, `:54`), so it is a gap in the design, not drift in the plan. They should be relabelled as risk notes outside the four categories.
6. Rows 1 and 4 are inherited from the design (`design.md:79`, `:88`, `:90`), so "Drift" (the plan departs from its source) is imprecise: the plan copied a design defect. They still block, and the fix must reach the design as well as the plan.
7. Row 4 is the weakest of my four Blocking rows. The plan's constraint at plan:19 says a prose pin of changed text is deleted, so an executor could delete `test_release_testing_protocol.py:1048-1051` under it. The failure happens only if Task 5's narrower "and only those" (plan:87) wins, which as the more specific instruction it normally does. It is a contradiction inside the plan and still needs fixing, but it is less certain than rows 1 to 3.

#### Shared assumptions

- **A-001 (the clone block can clone `https://github.com/<R>` with no credentials): QUALIFY.** True today: `gh repo view IronbellyOrg/IronClaude --json visibility -q .visibility` printed `PUBLIC` when I ran it on 2026-12-20, so a plain `git clone` needs no login. But the project's own instructions call the fork "the user's private fork" (`CLAUDE.md`, the PR-target rule), so the plan rests on a fact the owner does not treat as fixed. Task 6 should state the assumption, or clone with the workspace's logged-in `gh` (`design.md:32` shows `gh auth status` exit 0 there). Low impact.
- **A-002 (deleting `G[0-9][0-9]C` from the refusal case at `run-test.sh:101` breaks no test): ACCEPT.** A grep of `tests/` for `not_a_runner_row` finds one assert, `test_release_testing_run_test.py:205`, and it is for `A5`. After the deletion a `G01C` id still passes the `--row` check (`common.sh:118`) and then fails the catalogue lookup with `no_row` (`run-test.sh:110-111`), as `design.md:64` says.
- **A-003 (a value-less `--shell` can be parsed the way the other flags are): REJECT.** `--shell` is not in the fixed list, so `parse_flags` stops with "unknown argument" (`common.sh:92-93`). If it were added, line 106 requires a value after it, and a following flag would be taken as that value (line 107), since no name-specific check exists for `shell` (lines 109-148). Both cards missed this. It extends Variant 2's row 1 and is one more reason Task 4 must say whether the script gets its own flag reader or `common.sh` changes.

#### Contradictions

- **X-001 (grade of the Task 12 version finding): Medium is the right grade; Variant 2 is right on the substance.**
  - For Medium: `source.md:22` files D-008 under the non-blocking "must not repeat (HIGH-labelled or Medium)" list; Variant 2's own severity column says MEDIUM; the release path passes the live staging head (plan:87, `design.md:102`), so the design's criterion at `design.md:121` holds for real runs; Task 12 is a proof of the script, and the fallback at plan:181 still exercises every verb.
  - For Variant 2's substance: `source.md:25` asks how "the template version of the staging head" is found ("the newest `stg-<first 12 hex of the head>-` name"); plan:181 widens this to "the newest staging commit that has one", and plan:190 checks `head=` only against "the version's commit". That is an undeclared deviation, so Drift; had the plan stated its reason (the head's build may have failed or not finished), it would be a Necessary deviation.
  - Merged finding: one Medium row joining Variant 2's row 3 and my row 7. Task 12 uses the staging head's version when one exists and says so in the proof when it falls back; it names how the older version's 40-hex commit is found; and it picks an older version whose commit differs from the newest, so `ready` really runs the update; plus a pass condition for the G01 clone block.
- **X-002 (how many of the first review's corrections are fixed): Variant 2 is closer, but neither card is right.** At least five of the 19 are incomplete:
  - D-003: my row 1 (`test_release_testing_build_template.py:1770`); Variant 2 wrongly marks it covered.
  - D-004: Variant 2's row 2 (`G01-routing-help.md:99-107`, `run-test.sh:51`, `:143`).
  - D-007: Variant 2's row 4 (plan:182 against plan:190).
  - D-008: Variant 2's row 3 and my row 7 (plan:181, plan:190 against `source.md:25`).
  - D-017: my rows 4 and 6 (`refs/run.md:12` pinned at `test_release_testing_protocol.py:1048-1051`; `SKILL.md:82` kept by plan:87); Variant 2 wrongly marks it covered.

  So at most 14 of 19 are fixed. D-020 reads as covered: `source.md:29` asks for tests of both refusal kinds, and plan:72 has one for `not_opened` (`send`) and one for `sessions_open` (`ready`), though no `close` refusal test is named. My "18 of 19" is withdrawn (concession 1).

### Variant 2 Advocate (opus, qa) — Round 1

#### Position summary

Variant 2 (the qa reviewer card) holds the two findings with the widest reach in this review: the new script cannot use the shared flag reader and refusal printer the plan tells it to reuse, and nothing on the test workspace makes the `/tmp/d05` fixtures that three of Task 12's G01 parts need. Both were re-checked against the files and both hold. Variant 1 (the analyzer card) is better on fixes and found four acceptance checks my card missed, so the right merged card keeps all of Variant 1's Blocking rows and adds my rows 1, 2 and 4, with my row 3 merged into Variant 1's row 7.

#### Steelman of Variant 1

Variant 1's strongest argument is that four of the plan's own acceptance checks cannot pass when the plan is followed word for word, and each one is pinned to a real line:

- Task 4 puts `live-session.sh` after `build-template.sh` in G01's presence loop (plan:72), but `tests/skills/test_release_testing_build_template.py:1770` asserts the last two entries are exactly `scripts/record.sh`, `scripts/build-template.sh`. Task 4's own pytest acceptance (plan:75) runs that file. This disproves my card's "D-003 covered".
- Task 8's check `grep -n 'PERSON...'` (plan:137) always matches `~/.claude/PERSONAS.md` at `docs/testing/release/G01-routing-help.md:28`.
- Task 9's check (plan:148) always matches "or is a person's step" at `docs/testing/release/G06-pr-git-closeout.md:5`, which is not in Task 9's edit list.
- Task 5's rewrite of `refs/run.md` line 12 (plan:87) breaks the pin at `tests/skills/test_release_testing_protocol.py:1048-1051`, which is not on the plan's "and only those" delete list.

It also caught that `SKILL.md:82` keeps "Before the first `live` row, read the line that ends the build script" (pinned at `tests/skills/test_release_testing_protocol.py:1344-1347`), so once group rows are `Runner: live` the skill still tells the session to hold Tier A and B for the build. That is the half of D-017 (Tier A and B do not wait for the build) that my card wrongly marked covered. Every row names a concrete fix (actionability 0.78 against my 0.55), and its row 5 (a fresh `HOME` may show a login screen, `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md:171`) is a real failure scenario no one else raised. I re-read every one of these lines and they hold.

#### Strengths claimed

1. **Row 1 is the widest-reaching defect in either card, and only my card has it.** Task 4 says the new script loads `common.sh` "for `usage_error`, `parse_flags` and `refuse` the way `run-test.sh` does" (plan:64). `parse_flags` rejects any flag outside its fixed list before it looks at the caller's allowed names (`src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:92-93`), and that list has no `--workspace`, `--environment`, `--version`, `--source`, `--path-first`, `--folder`, `--line`, `--out`, `--terminal` or `--shell`. `refuse` always prints `REFUSE <token>: ...` (`common.sh:77-80`), while the design requires `LIVE refuse <token>: ...` (`.dev/issues/1479/design.md:48`, `:51`) and says every verb's last line starts `LIVE` (design:43). The header of `common.sh` says the flag list is "the union of the flags of the scripts" (`common.sh:9`), so the designed route is an edit to `common.sh` that no task lists. Followed as written, every one of the six verbs fails its first call, and Task 4's own acceptance "every verb ends with one `LIVE` line" (plan:75) cannot pass. `common.sh` is shared by six other scripts (`parse_flags` is called from `record.sh`, `promote.sh`, `file-tests.sh`, `run-test.sh`, `preflight.sh` and `build-template.sh`), so the missing edit is not a local detail. The calibrator graded it "holds".

2. **Row 2 shows D-004 (the scripted tiers on the workspace) is not fixed, which Variant 1 counted as fixed.** The design says that after `LIVE ready` the scripted tiers of G01, G02, G04 and G17 run on the workspace, "their reuse entries too" (design:103). Task 5 repeats that in `refs/run.md` prose ("the scripted tiers and reuse entries ... run on the test workspace with the clone block", plan:87), but the clone block itself only runs `run-test.sh run` (plan:101). `run-test.sh` does not run a `reuse:` entry: an entry with no fenced block is `NOBLOCK` (`scripts/run-test.sh:51`, the `reuse:` line is noted at `:75`) and is reported as "not run: ... the session runs it" (`run-test.sh:143`, `:228`). G01 Step 5, the step that makes `/tmp/d05`, is exactly such an entry: its Do holds only a `reuse:` line pointing at D05 Step 5 (`docs/testing/release/G01-routing-help.md:99-107`). G01 Step 8 and the Steps 9 to 11 entry both say "needs Step 5" (`G01-routing-help.md:156`, `:166`), and D05's Step 8 starts in `/tmp/d05/plain` with `HOME=/tmp/d05/home` (`D05-routing-core-files-issue-templates.md:168`). Task 12 states the false premise outright: "the clone block runs G01's scripted tiers on the workspace (they make `/tmp/d05`)" (plan:182). Since `ready` restarts the workspace and empties `/tmp` (plan:23), no earlier run can leave the fixtures behind. Three of the five G01 parts of Task 12 fail on a missing folder.

3. **Row 4 is an acceptance contradiction that the design's own state model proves.** Task 12 requires "`LIVE exited` for G01 Step 8" and "`LIVE idle` after each `send`" (plan:190). Step 8 is driven by `open --shell` with the start line ending `; exit` and the first-run screens answered with `send` (plan:105, :182), and D05's Step 8 types `/sc:help` then `/exit` (`D05-routing-core-files-issue-templates.md:173-176`). The design defines `exited` as exactly this case: "the shell of G17 Step 14 after `/exit` when its line ends with `; exit`" (design:56). With `--shell` there is no `--prompt`, so `/exit` can only arrive by `send`, and that `send` must report `LIVE exited`. A correct run cannot satisfy both clauses. This is the same kind of defect as Variant 1's rows 2 and 3 (a check the plan's own text makes impossible), and it leaves D-007 (prove `send`, `--shell` and `exited`) incomplete.

4. **Row 3 catches a false-pass path, not just a missing detail.** The source asks the proof to say "how the template version of the staging head is found" (`.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/source.md:25`), and the design passes `--head <live staging head>` (design:102) and requires "the installed commit on the test workspace equals the staging head before any live entry" (design:121). The plan instead takes the version "for the newest staging commit that has one" (plan:181) and checks `head=` against "the version's commit" (plan:190). When the build lags the staging head, the proof runs every live part on an older commit and its acceptance still passes. From a QA view a check that can pass while the requirement fails is as serious as one that can never pass.

5. **The per-correction coverage section makes the plan auditable.** My card marks each of D-001 to D-021 covered or incomplete with the finding that makes it incomplete (variant-2-original.md:31-35). Variant 1 gives one sentence ("Eighteen of the 19 listed are fixed"), which its own rows contradict (see weakness 1). The section is what lets X-002 below be settled item by item.

#### Weaknesses identified in Variant 1

1. **Its coverage count is wrong by its own rows.** It says "Eighteen of the 19 listed are fixed ... D-003 is only half fixed" (variant-1-original.md:13, repeated at :32). Its rows 4 and 6 show D-017 is not fixed (`refs/run.md:12` and `SKILL.md:82`), and its row 7 touches D-004 and D-008. The calibrator flagged the same contradiction. It also counts D-004 fixed although the plan's own Task 12 premise ("they make `/tmp/d05`", plan:182) is false (my strength 2).

2. **It missed that the reuse instruction for `common.sh` cannot work.** No row of Variant 1 mentions `parse_flags` or `refuse`, though both are named in the plan line it audits for Task 4 (plan:64) and both contradict the design's interface (`common.sh:77-80`, `:92-93`, `:106-108`; design:48, :51). Its row 9 audits Task 4's header comment and test `HOME` while the script as specified cannot parse a single one of its own flags.

3. **It missed the `LIVE idle` against `LIVE exited` contradiction** (plan:190, design:56), so it counts D-007 fixed.

4. **Row 7 aims at the weaker half of the version problem.** Its first point, that a 12-hex version name does not give the 40-hex `--head`, is a small gap: the session already holds the staging head in full (`refs/run.md:3`: "`<sha>` is the live head of the staging branch, in full (`<40-hex>`)"; `SKILL.md:82` says the same). The substance is that the plan picks a commit other than the staging head and checks against that commit (plan:181, :190), which Variant 1 does not say. The calibrator graded it "partly".

5. **Classification errors.** Rows 8, 9 and 10 are risk notes, not drift from the source, yet are labelled Drift (calibrator). Row 8 is the clearest case: the `sessions_open` guard that reads one host's run file is exactly what the design specifies (design:54, plan:65), so the plan follows its source and any fault is in the design. Row 5's location says Task 5 but the Step 8 text is Task 8 (plan:134).

#### Concessions

1. **My card gives no fixes.** That is a real gap (actionability 0.55). The fixes it should have carried:
   - Row 1: Task 4 adds the new flag names to the fixed list at `common.sh:92` (and their variables), handles `--shell` as a flag with no value, has the script print its own `LIVE refuse <token>: ...` line instead of calling `refuse`, and adds the test files of the scripts that share `common.sh` to Task 4's pytest acceptance.
   - Row 2: Task 6's method adds one `check` that runs the Do block of each reused fixture step a live part needs (for G01, D05 Step 5) on the workspace after the clone block; Task 12 names it and checks `/tmp/d05/real.cksum` has 5 lines before Step 8.
   - Row 3: Task 12 uses the version of the live staging head; when the build has not made one, it waits or stops; the older version is used only to drive the update path, with its own commit as `--head`, said in the plan.
   - Row 4: Task 12 says "`LIVE idle` after each `send`, except the `/exit` `send` of G01 Step 8, which ends `LIVE exited`".
2. **Rows 3 and 4 are graded Blocking but labelled MEDIUM.** That is inconsistent. Row 4 should be HIGH by the same standard Variant 1 uses for its impossible grep checks. Row 3 stays Blocking (Decision), but it is the weakest of my four Blocking rows: its reach is Task 12 only, because the skill's Wave 2 text already passes the 40-hex staging head (plan:87).
3. **Row 5 audits the reviewer brief's coverage table, not the plan.** It is out of scope for a plan review. Variant 1's row 10 makes the right version of the point (the plan never mentions the source's "never follow the iteration skills", `source.md:1`). I withdraw row 5 in favour of Variant 1's row 10.
4. **I missed the value-less `--shell`.** Even with `--shell` added to the fixed list, `parse_flags` stops with "needs a value" when a flag is last (`common.sh:106`), and when it is not last it would swallow the next flag (for example `--out`) as its value. Row 1 should have said so.
5. **My coverage section is wrong on two items.** It marks D-003 covered, but Variant 1's row 1 shows the presence-loop order breaks `test_release_testing_build_template.py:1770`. It marks D-017 covered, but Variant 1's rows 4 and 6 show `refs/run.md:12` and `SKILL.md:82` still make live rows wait for the build. I also missed Variant 1's rows 2, 3 and 5 entirely.

#### Shared assumptions (A-001 to A-003)

- **A-001 (the clone block can clone `https://github.com/<R>` with no credentials): ACCEPT.** I re-ran `gh repo view IronbellyOrg/IronClaude --json visibility -q .visibility` today and it printed `PUBLIC`, so an anonymous HTTPS clone works. Remaining risk, not a finding: if the repository is made private the clone needs credentials, and whether `git` on the workspace uses the logged-in `gh` (design:32) for that is not verified.
- **A-002 (deleting `G[0-9][0-9]C` from the refusal case at `run-test.sh:101` breaks no test): ACCEPT.** A search of `tests/` for that pattern, for `G..C` row ids near `run-test.sh` and for `not_a_runner_row` finds only `tests/skills/test_release_testing_run_test.py:205`, which asserts the A5 refusal. After the deletion a `G01C` argument reaches the catalogue lookup and is refused `no_row` (`run-test.sh:110-111`), and Task 1's acceptance runs that test file (plan:35).
- **A-003 (a value-less `--shell` can be parsed like the other flags): REJECT.** It is false twice over. `--shell` is not in the fixed list, so `parse_flags` stops with "unknown argument" (`common.sh:92-93`); and if it were added, every flag must carry a value (`common.sh:106-108`) and the loop always shifts two words (`common.sh:167`). The plan and design define `--shell` with no value (plan:68, design:50). This belongs in my row 1 as a sub-point and shares its Blocking grade; it is the part of row 1 my card missed.

#### Contradictions (X-001, X-002)

- **X-001 (grade of the Task 12 version finding): Blocking (Decision) is right, as one merged finding.** The source ties the proof's version to the staging head (`source.md:25`), and the design requires the installed commit to equal the staging head before any live entry (design:102, :121). The plan takes the version "for the newest staging commit that has one" (plan:181) and checks `head=` only against "the version's commit" (plan:190), so on a lagging build the proof runs on an older commit and its own acceptance cannot see it. A Medium grade fits a gap an implementer would notice; this one passes silently. Variant 1's row 7 adds a genuine part my row 3 lacks: the plan never says which `--head` goes with the older version. The merged row should carry both points and both fixes. I concede its reach is Task 12 only (plan:87 keeps the skill's own Wave 2 on the 40-hex staging head).
- **X-002 (how many first-review corrections are fixed): neither card is right; 14 of 19 are fixed.** Incomplete, each with its evidence:
  - D-003: the presence-loop order breaks `test_release_testing_build_template.py:1770` (Variant 1 row 1; my card was wrong to mark it covered).
  - D-004: no step makes the reused G01 Step 5 fixtures on the workspace (`G01-routing-help.md:99-107`, `run-test.sh:51`, plan:182; my row 2).
  - D-007: `LIVE idle` after each `send` cannot hold for G01 Step 8's `/exit` (plan:190, design:56; my row 4).
  - D-008: the version is not the staging head's (plan:181 against `source.md:25`; my row 3 and Variant 1 row 7).
  - D-017: `refs/run.md:12` (pinned at `test_release_testing_protocol.py:1048-1051`) and `SKILL.md:82` (pinned at `:1344-1347`) still make live rows wait for the build (Variant 1 rows 4 and 6; my card was wrong to mark it covered).

  D-015 is covered (plan:104-106); its acceptance conflict is counted under D-007. D-020 is covered: the source asks for "tests for both" refusals (`source.md:29`) and plan:72 names a `send` `not_opened` test and a `ready` `sessions_open` test; the missing `close` refusal test is a Note at most.

## Round 2: Rebuttals

### Variant 1 Advocate — Round 2 rebuttal

#### 1. Response to criticisms

Paths as in Round 1: plan = `.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md`; source = its `source.md`; design = `.dev/issues/1479/design.md`; skill = `src/superclaude/skills/sc-release-testing-protocol/`. I re-read every line cited below on 2026-12-20.

**Criticism 1 (the coverage count is wrong): conceded.** I withdrew "Eighteen of the 19 listed are fixed" (variant-1-original.md:13, :32) in Round 1 (round1-v1.md:41), and I keep that. My own rows 4, 6 and 7 already contradicted the sentence; the sentence was the error, not the rows. Both advocates now reach the same count by the same items: 14 of 19 fixed, with D-003, D-004, D-007, D-008 and D-017 incomplete (round1-v1.md:61-68, round1-v2.md:63-70).

**Criticism 2 (missed the `common.sh` reuse defect): conceded.** Re-read today:
- plan:64 tells the new script to load `common.sh` "for `usage_error`, `parse_flags` and `refuse` the way `run-test.sh` does".
- `parse_flags` stops on any flag outside its fixed list (`scripts/common.sh:92-93`), and that list holds none of the script's flags (`--workspace`, `--environment`, `--terminal` and the rest).
- `refuse` prints `REFUSE %s: %s` (`common.sh:78-80`), never the `LIVE refuse` line the design requires (design.md:48, :51).
- A flag with no value, `--shell`, fails the "needs a value" check at `common.sh:106` and would break the two-word shift at `common.sh:167`.
- Six scripts call `parse_flags` (`build-template.sh`, `file-tests.sh`, `preflight.sh`, `promote.sh`, `record.sh`, `run-test.sh`), so the missing work is in shared code.

My row 9 audited the header comment of a script that, as specified, cannot read one of its own flags. This is Blocking (Missing) and belongs in the merged card. My only addition is on the fix (section 2).

**Criticism 3 (missed the idle versus exited conflict): conceded.** plan:190 requires both "`LIVE exited` for G01 Step 8" and "`LIVE idle` after each `send`". plan:182 drives Step 8 with `open --shell` and answers the first-run screens with `send`. D05 Step 8 types `/sc:help` then `/exit` (`docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md:174-175`). With the start line ending `; exit` (plan:105), that `/exit` `send` ends the shell, which design.md:56 defines as `exited`. The two clauses cannot both hold. It is the same kind of defect as my rows 2 and 3 (a check the plan's own text makes impossible), so I grade it Blocking (Decision), HIGH, as the Variant 2 advocate now does (round1-v2.md:49). It also exposes a further risk (section 3, item 4).

**Criticism 4 (row 7 aims at the weaker half of the version problem): half conceded, half rejected.**
- Conceded: the 40-hex point is small for the newest version. The release session already holds the staging head in full (`refs/run.md:3`; `SKILL.md:82`), and in Task 12 the full hash of any staging commit is one `git rev-parse` of its 12 hex digits away. My card should not have led with it.
- Conceded: my row did not say that plan:181 takes "the newest staging commit that has one" instead of the staging head, and checks `head=` against "the version's commit" (plan:190) instead of the staging head of source.md:25 and design.md:121. That is the substance of the Variant 2 row 3, and the merged row needs it.
- Rejected: "the version before it" is not the weaker half. It is a second false-pass path, of exactly the kind the Variant 2 advocate calls Blocking, and the design's own version list shows it can happen. `.dev/issues/1479/proof/before.txt:5-6` lists two builds of one commit (`stg-35c13f457b94-49965437255-1`, `stg-35c13f457b94-49969847578-1`), and line 4 lists a version with no `stg-` name (`precious_willis62`). If "the version before it" is an older build of the newest commit, both `ready` calls target one commit. When the workspace already runs it, `ready` skips `coder update` both times ("only when it differs", design.md:47, plan:65); with no rebuild the forward never breaks (design.md:28), so the forward restart does not run either; and plan:190 still passes, because it checks only "`head=` equal to the version's commit". The plan's stated aim, "so the update path and the forward restart run live" (plan:181), then fails with every acceptance check green. The update path is the behaviour the issue exists for (design.md:124: "W2b moves the test workspace with no person step").
- Row 7's third point (the G01 clone block has no pass condition; plan:189 lists none) was the symptom of the Variant 2 row 2 defect. A pass condition such as G01 Step 5's own "`/tmp/d05/real.cksum` has 5 lines" (`docs/testing/release/G01-routing-help.md:105`) would have exposed the missing fixtures. Variant 2 found the cause; my row only pointed at where it hides.

**Criticism 5 (classification errors): conceded on every point, with one qualification.**
- Rows 8, 9 and 10 are risk notes, not Drift. The merged card should list them as risk notes outside the four categories.
- Row 8 is what the design specifies (design.md:50, :54; plan:65, :68), so it is a design gap. Qualification: a plan review is still the right place to raise it, because source.md:1 binds the plan to "Build exactly the design", which turns a design gap into a plan gap; the fix goes into design.md first. The same holds for my rows 1 and 4, which the plan copied from design.md:79, :88 and :90 and which stay Blocking.
- Row 5's location is Task 8 (plan:134, the G01 Step 8 edit), with its effect in Task 12 (plan:182, :189), not Task 5.
- Row 10's first half (the plan never says "never follow sc-iteration-plan or sc-iteration-clickup", source.md:1) is a coverage Note only: nothing in the plan follows those skills. The Variant 2 advocate withdrew its row 5 in favour of this one (round1-v2.md:50), so the merged card carries the point once.

**X-001 (grade of the merged Task 12 version finding): I hold Medium.**
- Consequence for a release. In a real run `ready` prints `LIVE ready` only when the installed commit equals `--head` (design.md:47), and Wave 2 passes the live staging head (plan:87; design.md:102). A lagging build there yields `LIVE not_ready why=commit_differs`; A5 stays `MISSING`, live rows post SKIP and Wave 4 stops for the owner (plan:87). No release verdict can pass on a wrong commit. What can pass unchecked is which commit one proof run used.
- The design does not hang the criterion on Task 12. design.md:121 says "The installed commit on the test workspace equals the staging head before any live entry" is met by "`ready` (test) and Wave 2's order".
- The proof's subject is the script, which runs on this machine and reaches the workspace through `coder ssh` (plan:65-67, :180). The installed commit decides which installed skills the live entries exercise, not which script is proven. Task 12 runs before merge (plan:24 forbids pushing to `staging`), so no template version holds the new script either way.
- The source and the first review grade it non-blocking: source.md:22 files D-008 under "must not repeat (HIGH-labelled or Medium)", and the first review's heading is "Deviation D-008: Medium" (`.dev/reflect/pre-issue1479Release-20261220160450/REPORT.md:119`).
- Not hidden, only unchecked: the proof keeps every command and output, including the version list and each `ready` line (plan:180-181), so a reader of the proof sees the commit used.
- What I concede: the Variant 2 advocate is right that the check can pass while D-008's wording ("the template version of the staging head", source.md:25) is not met, and my "version before it" half is a false-pass path of the same kind. If the merge adopts "a check that can pass while its purpose fails is Blocking" as its rule, the rule must cover both halves alike; judged by consequence, both are Medium. The fix is cheap and both advocates agree on it: one merged Medium row with both halves and both sets of fixes (section 2).

#### 2. Updated assessment of Variant 2

- Its rows 1, 2 and 4 hold and are Blocking. Its Round 1 made them stronger: the advocate added the value-less `--shell` to row 1 (A-003) and corrected the MEDIUM label on row 4 (round1-v2.md:49, :51).
- Row 2 reaches further than Variant 2 claimed: every release run of four groups, not only Task 12's G01 proof (section 3, item 1).
- Row 3: the substance is right and the merged row must carry it; the grade is Medium (X-001 above).
- Withdrawal of row 5: correct. It audited a reviewer brief (`reviewer-briefs/reviewer-2.md`), not the plan; my row 10 carries the real point as a Note.
- Coverage: its corrected count, 14 of 19, matches mine item by item. Its per-correction section, with those corrections, is the better structure for the merged card.
- Its proposed fixes (round1-v2.md:45-48), one by one:
  - Row 1 (add the names to the fixed list at `common.sh:92`, handle `--shell` with no value, print its own `LIVE refuse`, add the shared scripts' test files to Task 4's acceptance): workable, but it changes the flag loop of six scripts, because `--shell` needs a branch before `common.sh:106` and a one-word shift beside the `shift 2` at `common.sh:167`. The smaller choice under the issue's "Build small" rule: the new script takes only `usage_error` from `common.sh`, reads its own flags in a short loop and prints its own `LIVE refuse` line, so no shared script changes. Either fixes the defect; Task 4 must name which.
  - Row 2 (a `check` that runs the Do block of each reused fixture step after the clone block, written in Task 6, checked in Task 12 by `/tmp/d05/real.cksum` having 5 lines): right, and it must name G02 Step 3, G04 Step 3 and G17 Step 4 as well as G01 Step 5 (section 3, item 1).
  - Row 3 (use the staging head's version; wait or stop when the build has not made one; use the older version only to drive the update path, with its own commit as `--head`): right. Add three things: the older version is a `stg-` version of a different commit than the newest (before.txt:4-6 shows why); its full hash comes from `git rev-parse` of its 12 hex digits; and the proof records the installed commit before each `ready`, so a skipped update is visible instead of silent.
  - Row 4 ("`LIVE idle` after each `send`, except the `/exit` `send` of G01 Step 8, which ends `LIVE exited`"): right. Add what `close` does with a handle whose terminal already exited (section 3, item 4).
- Remaining disagreements: X-001 (grade only, not substance) and A-001 (only whether Task 6 states the assumption in one line).

#### 3. New evidence not presented in Round 1

1. **The Variant 2 row 2 defect hits four groups in every release run, not only Task 12.** The fixture step of each group the design moves to the workspace is a `reuse:` line with no fenced block:
   - G01 Step 5, `/tmp/d05` (`docs/testing/release/G01-routing-help.md:99-103`);
   - G02 Step 3, `/tmp/d06` (`docs/testing/release/G02-plan-implement.md:83-87`);
   - G04 Step 3, `/tmp/d06` (`docs/testing/release/G04-troubleshoot-analyze.md:51-55`);
   - G17 Step 4, run "in `/tmp/d08`" (`docs/testing/release/G17-session-ccsession.md:133-137`, :147).

   `run-test.sh` reports each as `NOBLOCK` and does not run it (`scripts/run-test.sh:51`, `:143`, `:228`). plan:87 says "the scripted tiers and reuse entries ... run on the test workspace with the clone block", but the clone block of plan:101 runs only `run-test.sh run`. So the Task 6 method leaves the live parts of G01, G02, G04 and G17 without their fixtures in every release run. This strengthens a Variant 2 finding; it stays Blocking (Missing), with a wider reach.
2. **"The version before it" can name a build of the same commit, or a version with no staging name.** `.dev/issues/1479/proof/before.txt:4-8` (criticism 4 above).
3. **The design hangs the staging-head criterion on the unit test and Wave 2, not on Task 12, and the first review graded D-008 Medium.** design.md:121; `.dev/reflect/pre-issue1479Release-20261220160450/REPORT.md:119`. Both bear on X-001 (above).
4. **Risk note, UNVERIFIED: closing a handle whose terminal already exited.** plan:190 requires `LIVE exited` for G01 Step 8 and also "`LIVE closed` for every handle opened, an empty run file at the end". plan:70 removes the handle from the run file after `orca terminal close`. `orca terminal close --help` (run today) does not say what happens when the terminal has already exited, and design.md:128 marks the exited field UNVERIFIED. If `close` fails on an exited terminal and the script stops before it removes the handle, the run file stays non-empty, plan:190 fails, and the next `ready` refuses `sessions_open` (plan:65). Task 4 should say that `close` removes the handle when the terminal is already gone. This joins the Variant 2 row 4 and my row 10 (a handle left in the run file blocks `ready`).

#### 4. Final positions on each diff point

| Point | Your position (which variant's approach is superior, or the merged position) | Agree with the Variant 2 advocate? yes/no |
|---|---|---|
| S-001 | Variant 2's per-correction coverage section is the better structure, with its content corrected to 14 of 19 fixed (D-003, D-004, D-007, D-008, D-017 incomplete). | yes |
| S-002 | Variant 1's mapping (Blocking = HIGH, Medium = MEDIUM, Note = LOW) is superior; the Variant 2 row 4 becomes Blocking, HIGH. The grade of the Variant 2 row 3 is settled under X-001. | yes |
| C-001 | Merged: one row joining the Variant 2 substance (plan:181 picks a commit other than the staging head; plan:190 checks against it) with the Variant 1 points ("the version before it" can skip the update path silently; the G01 clone block has no pass condition). The 40-hex point shrinks to a one-line fix (`git rev-parse`). | yes |
| C-002 | Variant 2 superior: D-004 is incomplete, Blocking (Missing). Widened to G02 Step 3, G04 Step 3 and G17 Step 4 and to every release run (section 3, item 1). | yes |
| C-003 | Variant 2 superior: D-007 is incomplete, Blocking (Decision), HIGH. Add the close-after-exit risk note (section 3, item 4). | yes |
| C-004 | Variant 1 superior: D-017 is incomplete at `SKILL.md:82` (pinned at `tests/skills/test_release_testing_protocol.py:1344-1347`) and at `refs/run.md:12` (pinned at `:1048-1051`). | yes |
| C-005 | Variant 1 superior: every merged row carries a fix. The Variant 2 Round 1 fixes join its rows, with the additions in section 2. | yes |
| C-006 | Variant 1's rows 8 to 10 stay as risk notes outside the four categories, not Drift; row 8 is tagged as a design gap whose fix goes into design.md first. | yes |
| X-001 | Merged row, graded Medium: the release path fails closed through `ready`'s own commit check (design.md:47, :102), design.md:121 hangs the criterion on the unit test and Wave 2, and source.md:22 with REPORT.md:119 grade D-008 Medium. | no |
| X-002 | 14 of 19 corrections fixed; D-003, D-004, D-007, D-008 and D-017 incomplete. | yes |
| A-001 | Qualify: true today (the repository is public), so no finding; Task 6 should state the assumption in one line or clone with the workspace's logged-in `gh` (design.md:32). | no (only on whether the plan states it) |
| A-002 | Accept: the only refusal test, `tests/skills/test_release_testing_run_test.py:205`, is for `A5`. | yes |
| A-003 | Reject: a sub-point of the Variant 2 row 1, Blocking (`common.sh:92-93`, `:106`, `:167`). | yes |

### Variant 2 Advocate — Round 2 rebuttal

#### 1. Response to criticisms

Paths as in Round 1: plan = `.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md`; source = its `source.md`; design = `.dev/issues/1479/design.md`; skill = `src/superclaude/skills/sc-release-testing-protocol/`. I re-read every line cited below on 2026-12-20.

**Criticism 1 (wrong on D-003, "add the new script to the two script lists"): conceded.** plan:72 puts `live-session.sh` in G01's presence loop "after `scripts/build-template.sh`"; `tests/skills/test_release_testing_build_template.py:1770` asserts the loop's last two entries are exactly `scripts/record.sh`, `scripts/build-template.sh`; Task 4's acceptance runs that file (plan:75). How I missed it: I checked the plan against the design, which carries the same order (design.md:79) and cites only test lines 1772-1777 (design.md:88). That explains the miss, it does not excuse it. D-003 moves to incomplete in the merged coverage section.

**Criticism 2 (wrong on D-017, "Tier A and B do not wait for the build"): conceded.** `SKILL.md:82` keeps "Before the first `live` row, read the line that ends the build script", plan:87 says to keep it, and `tests/skills/test_release_testing_protocol.py:1344-1346` pins it. Once a group row with Tier C entries is `Runner: live` (plan:31), that sentence holds the row's Tier A and B for the build too. The second half: Task 5 rewrites `refs/run.md:12`, whose sentence "A `live` row waits for the ending line of the build of the head it runs on" is pinned at `test_release_testing_protocol.py:1048-1051`, a pin not on the plan's "and only those" delete list (plan:87), so Task 5's pytest acceptance (plan:93) fails. One qualification for grading: D-017 sits on the source's non-blocking list (source.md:27), so the `SKILL.md:82` half is Medium (Variant 1 row 6 already says Medium); the `refs/run.md:12` half is Blocking only because it breaks Task 5's own acceptance.

**Criticism 3 (missed every self-failing acceptance check): conceded in substance, with one correction of fact.** "Every" overstates it. Two of my rows are acceptance checks of the plan that cannot pass as written:
- Row 1: Task 4's acceptance says "every verb ends with one `LIVE` line" (plan:75). Through `parse_flags` the first flag of any verb stops in `usage_error`, which prints to stderr and exits 2 with no `LIVE` line (`scripts/common.sh:71-74`, `:92-93`), and every refusal through `refuse` prints `REFUSE <token>: ...` (`common.sh:77-80`), not `LIVE refuse`.
- Row 4: plan:190 asks for both "`LIVE exited` for G01 Step 8" and "`LIVE idle` after each `send`".

What I did miss are the four checks that fail against today's repository files: the presence-loop test, the two `grep` checks of Tasks 8 and 9, and the `refs/run.md:12` pin (Variant 1 rows 1 to 4). My card compared the plan with the design and the scripts; Variant 1 compared the plan's checks with the files they run on. The merged card needs both kinds.

**Criticism 4 (grades contradict labels): conceded.** Row 4 becomes Blocking (Decision), HIGH. Row 3 becomes Medium, MEDIUM (criticism 5 and X-001 below), so its label and grade then agree.

**Criticism 5 (row 3 over-graded because D-008 is on the source's non-blocking list): the grade conceded, that reason rejected.**
- Rejected reason: the list is not the grading rule in this debate. D-007 ("prove `send`, `--shell` and `exited`", source.md:24) and D-017 (source.md:27) sit on the same "must not repeat (HIGH-labelled or Medium)" list (source.md:22), yet both advocates grade the D-007 repeat (my row 4) Blocking, HIGH (round2-v1.md:18), and Variant 1's row 4, the D-017 pin, stays Blocking. Grades follow consequence.
- Accepted on consequence: `ready` prints `LIVE ready` only when the installed commit equals `--head` (design.md:47), and a real release passes the live staging head (design.md:102; plan:87). A lagging build in a release run therefore ends `LIVE not_ready why=commit_differs`: live rows post SKIP, A5 stays `MISSING` and Wave 4 stops for the owner (plan:87). No release verdict can pass on the wrong commit. What can pass unchecked is which commit one proof run used. The only text in the repository that defines these grade names, `refs/run.md:18`, puts "a rare path" under Medium (it is the release-test rubric, not a plan-review rubric, but the words are the same), and a lagging build at proof time is a rare path. The first review also graded D-008 Medium (`.dev/reflect/pre-issue1479Release-20261220160450/REPORT.md:119`). The "unknown is not no" rule (`refs/run.md:19`) does not apply, because the consequence is known.

**Criticism 6 (no fixes): conceded in Round 1** (round1-v2.md:45-48). I accept the Variant 1 advocate's additions (round2-v1.md:48-51):
- Row 1: I take the smaller choice, a short flag reader and a `LIVE refuse` printer inside the new script. New support for it: the design never asks the new script to use `parse_flags` or `refuse`. design.md:36 lists only `step_entries`, `criteria_text`, `append_row` and `catalogue_rows` as the parts of `common.sh` that are reused, and section 4.1 (design.md:41-58) names no `common.sh` helper. The instruction at plan:64 is the plan's own addition, so row 1 is real Drift (unlike Variant 1 rows 1 and 4, which the plan copied from the design), and the smaller fix is also the one that matches the design. If the script keeps `usage_error`, Task 4 must say that a usage error (exit 2, no `LIVE` line) is not a verb result under plan:75.
- Row 2: the widening to G02, G04 and G17 is right; section 3, item 2 adds one constraint the fix must meet.
- Row 3: all three additions are right. The one that records the installed commit before each `ready` is required, not optional: `LIVE ready` carries only `workspace=`, `head=` and `version=` (design.md:47), and plan:181 records the template version list, not the installed commit, so a skipped update shows nowhere in plan:190's checks.
- Row 4: the `close`-after-exit addition is right (section 3, item 1).

**Criticism 7 (row 1 misses the value-less `--shell`): conceded in Round 1.** Re-read: `--shell` is not in the fixed list (`common.sh:92-93`); if it were added, `common.sh:106` requires a value and `common.sh:167` always shifts two words. It is a sub-point of row 1 (A-003). With the script's own reader (criticism 6) it disappears.

**Criticism 8 (row 5 audits a reviewer brief, not the plan): conceded in Round 1.** Withdrawn in favour of the first half of Variant 1 row 10 (the plan never repeats source.md:1's "never follow sc-iteration-plan or sc-iteration-clickup"), carried once as a coverage Note.

**X-001 (grade of the merged Task 12 version finding): I move to Medium.** The reasons are those under criticism 5. Both halves of the merged row are silent in the proof as written: a proof on an older commit when the build lags (my row 3), and "the version before it" naming a second build of the newest commit so that neither `ready` runs the update (Variant 1, round2-v1.md:23). Medium does not make the fix optional: the merged row carries every part of both fixes, including the installed-commit record before each `ready`.

**A-001 (should Task 6 state that the repository is public): I agree to one line, graded Note.** I re-ran `gh repo view IronbellyOrg/IronClaude --json visibility -q .visibility` today and it printed `PUBLIC`. The project's `CLAUDE.md` calls the fork "the user's private fork", so the fact is not one the owner treats as fixed. If the repository goes private, the clone fails inside `check`, whose last line `LIVE check exit=<n>` (plan:67) shows it: the failure is visible, not silent, which is why this is a Note and not a finding above it. Stating the assumption is the smaller of the two options the Variant 1 advocate offers; either is acceptable.

#### 2. Updated assessment of Variant 1 after its Round 2

- Its four Blocking rows stand; I re-read the lines they rest on. Rows 1 and 4 are copied from the design (design.md:79, :88, :90), so their fix must reach the design as well as the plan, as the Variant 1 advocate already says (round2-v1.md:28). Row 4 remains the least certain of the four, for the reason its advocate gave (plan:19 could be read as allowing the pin's deletion).
- Its concessions are correct and complete: "18 of 19 fixed" withdrawn; rows 8 to 10 become risk notes outside the four deviation categories; row 5's location is Task 8 (plan:134).
- Its Round 2 corrected the weakest part of its card. Row 7 now leads with the real gap ("the version before it" can skip the update path, round2-v1.md:23) instead of the 40-hex point, which shrinks to a one-line `git rev-parse` fix. Its third point (the clone block has no pass condition, plan:189) was, as it says, the symptom of my row 2.
- Its argument on X-001 persuades me on consequence (section 1, criticism 5), not on the source's list placement.
- Its new evidence holds as far as I could check it (section 3, item 1), with one qualification on how often the same-commit case happens.
- After both Round 2s no disagreement of substance is left on any diff point. Variant 1's card is the stronger base for the merge on correctness of acceptance checks and on fixes; Variant 2 contributes rows 1, 2 and 4, the per-correction coverage section, and the substance of the version row.

#### 3. New evidence

1. **My check of the Variant 1 advocate's new evidence (round2-v1.md:56-65).**
   - Fixture steps that hold only a `reuse:` line: confirmed for all four. G01 Step 5 (`docs/testing/release/G01-routing-help.md:99-107`, `/tmp/d05`); G02 Step 3 (`docs/testing/release/G02-plan-implement.md:83-91`, "the Tier C steps below use `/tmp/d06/proj`"); G04 Step 3 (`docs/testing/release/G04-troubleshoot-analyze.md:51-59`, which reuses G02's `/tmp/d06` when it is still there); G17 Step 4 (`docs/testing/release/G17-session-ccsession.md:133-137`, run "in `/tmp/d08`" at :147). `run-test.sh` turns an entry with no fenced block into `NOBLOCK` (`scripts/run-test.sh:51`) and writes "not run: ... the session runs it" (`run-test.sh:228`); `refs/helpers.md` has no text about reuse entries today (a search for `reuse`, `NOBLOCK` and "the session runs it" finds nothing). So the method of plan:101 leaves the live parts of all four groups without fixtures in every release run, and Task 12 states the false premise at plan:182. Row 2 stays Blocking (Missing), with the wider reach.
   - "The version before it": confirmed, with a qualification. `.dev/issues/1479/proof/before.txt:5-6` lists two builds of commit `35c13f457b94`, and line 4 lists `precious_willis62`, a version with no `stg-` name. On that day's list, though, the newest commit (`85cb8f4683c3`, line 8) had one build, and the version before it (`stg-5afaa2037c38-...`, line 7) is a different commit, so both updates would have run. The silent skip needs two builds of the newest commit at proof time: a real but conditional path, which fits the Medium grade.
   - Where the design hangs the staging-head criterion: confirmed. design.md:121 names "`ready` (test) and Wave 2's order"; REPORT.md:119 heads D-008 "Medium".
   - `close` on a terminal that already exited: confirmed as UNVERIFIED. `orca terminal close --help`, run today, says nothing about a terminal that has already exited; design.md:128 marks the exited field UNVERIFIED; plan:70 removes the handle only after `orca terminal close`. If `close` fails there, plan:190's "an empty run file at the end" fails and the next `ready` refuses `sessions_open` (plan:65). A risk note, as proposed.

2. **The fix for row 2 must run the reused fixture block through `check`, with the workspace's real HOME, never inside `run-test.sh`.** D05 Step 5's block copies `~/.claude/commands/sc/help.md` into `/tmp/d05/home` and writes the checksums of five `~/.claude` files, with their expanded paths, to `/tmp/d05/real.cksum` (`docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md:107-108`). G01 Step 16, a Tier C entry, reuses D05 Step 16 (`G01-routing-help.md:218-224`), whose block takes the same checksums again and compares them with that file, expecting `real-unchanged` (`D05-...:300`). Live sessions use the workspace's real home (design.md:80). `run-test.sh` runs a group's tiers with `HOME` set to the throwaway install (`run-test.sh:193-194`) and deletes that install when it exits (`run-test.sh:150-157`). So a fix that teaches `run-test.sh` to run reuse entries, or that follows G01 Step 5's own "Run it in the shell of this tier" (`G01-routing-help.md:107`), records the files of a home that is deleted before the sessions start, and Step 16 cannot print `real-unchanged`. The fix: after `LIVE ready`, one `check` block runs D05 Step 5's Do block on the workspace, and G01 Step 5's "Run it in the shell of this tier" line is changed to say so. I did not check whether the reused blocks of G02, G04 and G17 depend on `HOME` the same way.

3. **Note: the plan's `orca terminal` command lines omit `--environment`, and no unit test would catch it.** plan:69-71 (and design.md:51-52, :56) write `orca terminal send`, `orca terminal close`, `orca terminal wait` and `orca terminal read` with no `--environment <name>`, while every recorded proof call passes `--environment rt-staging-1478` (`.dev/issues/1479/proof/typing-3.txt:1`, `:40`, `:58`, `:90`; `proof/home-env.txt:8`, `:10`, `:51`), and `orca terminal close --help` says "terminal handles belong to the server that issued them". The fake `orca` of plan:72 answers from canned JSON, so a call without the flag passes every unit test and fails only in Task 12. Each verb already takes `--environment`, so an implementer will probably pass it; one line in Task 4 ("every `orca` call passes `--environment <name>`") and an assert in the `send` test close the gap. Note grade: Task 12 would catch it, and plan:186 has the fix loop.

#### 4. Final positions on each diff point

| Point | Your position (which variant's approach is superior, or the merged position) | Agree with the Variant 1 advocate's Round 2 position? yes/no |
|---|---|---|
| S-001 | Variant 2's per-correction coverage section is the better structure, with its content corrected: 14 of 19 fixed, and D-003, D-004, D-007, D-008 and D-017 incomplete. | yes |
| S-002 | Variant 1's mapping (Blocking = HIGH, Medium = MEDIUM, Note = LOW) is superior. Variant 2 row 4 becomes Blocking (Decision), HIGH; Variant 2 row 3 becomes Medium, MEDIUM, merged under C-001. | yes |
| C-001 | Merged: one Medium row. Variant 2's substance (plan:181 picks a commit other than the staging head and plan:190 checks against it) plus Variant 1's ("the version before it" can name a second build of the same commit, so the update path silently does not run; the G01 clone block has no pass condition). Fixes: use the staging head's version, and say so in the proof when it falls back; the older version is a `stg-` version of a different commit; its 40-hex head comes from `git rev-parse`; record the installed commit before each `ready`, because `LIVE ready` does not say whether an update ran (design.md:47). | yes |
| C-002 | Variant 2 superior: D-004 incomplete, Blocking (Missing), widened to G02 Step 3, G04 Step 3 and G17 Step 4 and to every release run. The fix runs each reused fixture block through `check` with the workspace's real HOME, never inside `run-test.sh` (section 3, item 2). | yes |
| C-003 | Variant 2 superior: D-007 incomplete, Blocking (Decision), HIGH. Fix: "`LIVE idle` after each `send`, except the `/exit` `send` of G01 Step 8, which ends `LIVE exited`", plus the risk note on `close` for a terminal that already exited. | yes |
| C-004 | Variant 1 superior: D-017 incomplete, at `SKILL.md:82` (pinned at `tests/skills/test_release_testing_protocol.py:1344-1346`, Medium) and at `refs/run.md:12` (pinned at `:1048-1051`, Blocking because it breaks Task 5's acceptance). | yes |
| C-005 | Variant 1 superior: every merged row names a fix. Variant 2's Round 1 fixes join its rows with the Variant 1 advocate's additions; for row 1 the new script gets its own short flag reader and its own `LIVE refuse` line, which is also what the design asks (design.md:36, :41-58). | yes |
| C-006 | Variant 1's rows 8 to 10 stay as risk notes outside the four categories, row 8 tagged as a design gap whose fix goes into design.md first. Add two risk notes: `close` on a terminal that already exited, and the `orca terminal` lines without `--environment` (section 3, items 1 and 3). | yes |
| X-001 | Merged row graded Medium, a change from my Round 1. The release path fails closed through `ready`'s own commit check (design.md:47, :102); the trigger is a rare path (`refs/run.md:18`); the first review graded D-008 Medium (REPORT.md:119). The grade rests on consequence, not on the source's list placement. | yes |
| X-002 | 14 of 19 corrections fixed; D-003, D-004, D-007, D-008 and D-017 incomplete. | yes |
| A-001 | Qualify: true today (`PUBLIC`), so no finding above Note; Task 6 states the assumption in one line, because `CLAUDE.md` calls the fork private. A private repository makes the clone fail visibly in `LIVE check exit=<n>`. | yes |
| A-002 | Accept: the only refusal test, `tests/skills/test_release_testing_run_test.py:205`, is for `A5`. | yes |
| A-003 | Reject: a sub-point of Variant 2 row 1, Blocking (`common.sh:92-93`, `:106`, `:167`); it goes away with the script's own flag reader. | yes |

## Round 2.5: Invariant Probe

Full table: `invariant-probe.md`. 12 findings: 8 ADDRESSED, 4 UNADDRESSED (0 HIGH; MEDIUM INV-003, INV-004, INV-008; LOW INV-006). The invariant gate does not block convergence. WARNING: 3 MEDIUM-severity UNADDRESSED invariant(s): INV-003, INV-004, INV-008.

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|-----------------|
| S-001 | L2 | Variant 2 | 90% | Both advocates prefer the per-correction coverage section, with its content corrected to 14 of 19 fixed (round2-v1.md:71, round2-v2.md:62). |
| S-002 | L1 | Variant 1 | 90% | Blocking = HIGH, Medium = MEDIUM, Note = LOW; the Variant 2 advocate conceded its row 4 label (round2-v2.md:17). |
| C-001 | L3 | Merged | 85% | One Medium row: plan:181 picks a commit other than the staging head (Variant 2) and "the version before it" can skip the update silently (Variant 1); both fixes kept. |
| C-002 | L3 | Variant 2 | 95% | The reused fixture steps of G01, G02, G04 and G17 are `NOBLOCK` (`run-test.sh:51`, `:228`); conceded by the Variant 1 advocate and widened to four groups. |
| C-003 | L3 | Variant 2 | 95% | plan:190 asks `LIVE idle` after every `send` and `LIVE exited` for G01 Step 8 (design.md:56); Blocking (Decision), HIGH, conceded. |
| C-004 | L3 | Variant 1 | 95% | `SKILL.md:82` kept by plan:87 and pinned; `refs/run.md:12` pinned at `test_release_testing_protocol.py:1048-1051`; conceded by the Variant 2 advocate. |
| C-005 | L2 | Variant 1 | 90% | Every Variant 1 row names a fix; the Variant 2 advocate supplied its fixes in Round 1 and accepted the Variant 1 additions. |
| C-006 | L2 | Variant 1 | 85% | Rows 8 to 10 kept as risk notes outside the four categories, row 8 a design gap; two risk notes added (close after exit, `--environment`). |
| X-001 | L2 | Variant 1 | 85% | Medium: the release path fails closed through `ready`'s commit check (design.md:47, :102); the Variant 2 advocate moved to Medium (round2-v2.md:33). |
| X-002 | L2 | Merged | 95% | 14 of 19 fixed; D-003, D-004, D-007, D-008, D-017 incomplete (both advocates, item by item). |
| A-001 | L2 | Variant 1 | 80% | QUALIFY: public today (`gh repo view` prints `PUBLIC`), so a one-line Note in Task 6. |
| A-002 | L2 | Both | 95% | ACCEPT: the only refusal test, `test_release_testing_run_test.py:205`, is for A5. |
| A-003 | L3 | Both | 95% | REJECT: `common.sh:92-93`, `:106`, `:167`; a sub-point of Variant 2 row 1, gone with the script's own flag reader. |

Points won: Variant 1 six (S-002, C-004, C-005, C-006, X-001, A-001); Variant 2 three (S-001, C-002, C-003); merged or shared four (C-001, X-002, A-002, A-003).

## Convergence Assessment

- Points resolved: 13 of 13
- Alignment: 100% (both advocates agree on every point after Round 2: round2-v1.md:69-83 disagreed only on X-001 and A-001, and round2-v2.md:62-74 moved to the same positions)
- Threshold: 80%
- Taxonomy coverage: L1 1 point (S-002), L2 7 points, L3 5 points; all levels covered
- Invariant gate: 0 HIGH UNADDRESSED (3 MEDIUM warnings: INV-003, INV-004, INV-008)
- Status: CONVERGED
- Unresolved points: none
