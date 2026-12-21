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
