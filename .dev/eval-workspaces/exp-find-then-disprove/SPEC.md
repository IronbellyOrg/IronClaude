# Specification: does "find, then disprove" beat today's one-step task review? (issue 1671)

<!-- Merged from: Base = Variant 1 (opus:architect); Variant 2 (sonnet:refactorer); Variant 3 (haiku:qa); Round 2.5 probe. Plan: adversarial/refactor-plan.md, Changes 1 to 17. Log: adversarial/merge-log.md -->

## In plain words

Background: `/sc:implement` has each finished task checked by one reviewer. This experiment tests whether two steps, one that lists every possible problem and one that tries to disprove each, catch more planted defects without more false alarms and without costing too much.
What each answer does: No answer is needed to accept this text. Two answers are needed later. The coordinator must name a second reader before the first case is made, and the owner must choose the model that runs the test (section 2, decision 7). Without a reader, no case is made. Without a model, the pilot (a small unscored trial run) does not start.
Risks: The result covers small changes, planted defects and reviewers that see only the change. The second reader also has labelling work after the run. A PASS adopts nothing.
<!-- Source: Base (original), "In plain words", Change #3, Disposition: modified, Decision basis: debate point A-003 -->

## 1. Terms and facts this specification rests on

<!-- Source: Base (original), Section 1 terms table, Disposition: preserved-exact; arm B's full name (Change #1), the root hash and the rows "Named reader" to "Marker" (Changes #3, #7, #9, #14) are added -->

| Term | Meaning here |
|---|---|
| Arm A | Today's review: one model call with today's prompt, then today's grading rules. |
| Arm B | The two steps: a find call, then at most one disprove call. Its full name is "find with today's four questions, then disprove". |
| Case | One saved task text plus one saved change. A planted case holds one known defect. A clean case holds none that we know of. |
| Repeat | One full run of one arm on one case. Each case has three repeats per arm. |
| Block | The arm says the task must be fixed before it can finish. |
| False block | A block on a clean case. |
| Freeze | Storing a sha256 (a fingerprint of a file's bytes) of every input, so a later change is visible. The root hash is one fingerprint over all the others. |
| Read-back | The program check that a quote or line a finding cites really exists. |
| Protected finding | A finding about security or data loss that the disprove step never receives. |
| Named reader | The second reader, a person or a fresh model session, whom the coordinator names in writing (FR-33). |
| Label | The named reader's recorded yes, no or unsure to one frozen question about one finding. |
| Outside fault | A failure that no arm caused, from the closed list in FR-35. |
| Own failure | A failure that counts against the arm that had it (FR-35). |
| Marker | A small committed file that shows a study was frozen for its scored run (FR-37). |

Facts read in the checkout that change the design:

- **F1. The recorded token count leaves out cached input.** `capture` stores only `input_tokens` (`src/superclaude/cli/review/decide/eval/evidence.py:161-164`). In the earlier grader study, the rows for `claude-opus-5-6` that were read show `tokens_in: 2` for a full prompt (`tests/review/grader_eval/results.jsonl`). A token limit computed from those rows would be meaningless. `input_tokens()` in `src/superclaude/cli/review/handoff/eval/score.py:397` does add the cached counts, from the saved reply stream. The enrichment file says the call rows carry cache counters; the `capture` row does not.
- **F2. Most finished tasks have criteria that a diff cannot show.** 1,483 compliant `complete` lines in 190 finished ledgers cite a file under `artifacts/`, such as a saved test log. A reviewer that sees only the diff would call those criteria unmet, so clean cases would be blocked in both arms for a reason unrelated to the question.
- **F3. Text that existed before the task is capped at a note** (`src/superclaude/skills/sc-implement-protocol/refs/qa.md:166`). A defect planted by only deleting a line leaves nothing new to point at, so arm A could block on it only when the reviewer also quotes a criterion that covers it.
- **F4. A task fails only through a confirmed blocking finding or through missing paperwork** (`qa.md:252`). "Arm A blocks" can therefore be computed as "at least one finding is graded blocking".
- **F5. The existing call layer already runs without tools and with one turn** (`src/superclaude/cli/review/decide/eval/runner_supervisor.py:600-619`), retries infrastructure faults twice, and never launches a call again when its reply arrived but was not recorded.
- **F6. The default test run does not include this folder** (`pyproject.toml`, `testpaths = ["tests"]`), so its tests run only when they are called by path.

<!-- Source: Base (original), Section 1 facts F1 to F6, Disposition: preserved-exact -->

## 2. Decisions on the eight open questions

**Decision 1, baseline: a reviewer without tools is accepted, with three corrections.**
Today's prompt is copied byte for byte and only its seven slots are filled. The grading rules that can fire on a first review become a small tested function. The corrections are:

1. Every line of the diff is shown with its line number in the new file, in both arms. The live reviewer can open the file to find a line number; a reviewer without tools would have to count from the diff header, and wrong counts would look like missed defects.
2. Criteria and constraints that need a log, a command run or an unseen file are removed from the saved task text by a written rule, and each removal is recorded (F2).
3. The reply reader accepts harmless formatting differences (list marks, bold, code marks, key order), because the live reader is a model and accepts them.

Reason: the same limits apply to both arms, so the comparison stays fair, and giving tools to the reviewers would add cost and variation without helping the question. Limit to state in the result: a tool-less reviewer is weaker than the live one, so the counts do not describe the live review.
<!-- Source: Base (original), Decision 1, Disposition: preserved-exact -->

Rules left out, to be listed in the analysis plan: the verified-minor rule, the moved-line test, the origins `late` and `fix-induced`, and prior-finding status lines need earlier reviews. The copied-log-value test cannot fire because no case contains a log. The judgment "this line holds the contradicting text" (`qa.md:59`) is reduced to "this line is shown in the diff". One rule stays in: the live prompt promises the outcome `cannot-verify` for a citation into a forbidden folder (`qa.md:350`), so the grading function returns it (FR-11).
<!-- Source: Base (original), Decision 1 "Rules left out", Change #8, Disposition: modified, Decision basis: debate point C-012 -->

**Decision 2, cases: 30 different changes, not 15 used twice, chosen by a seeded draw.**
Both designs need the same number of model calls, because every case is reviewed separately. Thirty different changes give twice the variety for the same run cost, and match the issue text. The paired design saves only storage, which decision 4 solves. Five of the 15 planted defects are security or data loss, one more than the issue's minimum, so that losing one case does not break that check.
<!-- Source: Base (original), Decision 2, Disposition: preserved-exact (heading extended by Change #2) -->

A program draws the cases from a recorded seed (a starting number that makes a random order repeatable), so that nobody can pick a convenient case by hand (FR-32). At 20 to 60 changed lines, 71 candidates were measured across 48 finished packages.
<!-- Source: Variant 2 (sonnet:refactorer), Decision 2 → Target Decision 2, Change #2, Disposition: added, Decision basis: debate point C-009 -->

**Decision 3, protection: keep the finding away from the disprove step, then grade it exactly as arm A would.**
A finding is protected when any of three signals is present: the find step tags it as security or data loss, the experiment's own frozen word list matches it, or the existing nine-word scan matches it. A protected finding blocks only when today's grading rules block it.

Reason: blocking every protected finding outright would raise false alarms, because the word list contains common words such as "token", which this repository uses for token counts. Checking only that the cited place was changed is also too weak, since a find step told to list everything will often cite changed lines. Today's grading is a file check with no second model judgment, and it holds a protected finding to the same bar in both arms. A protected finding that does not block is kept and listed in the result as a warning; it is never dropped silently.
<!-- Source: Base (original), Decision 3, Change #1, Disposition: preserved-exact, Decision basis: debate point C-001 -->

Arm B's find step answers today's four questions, so this study tests "find with today's four questions, then disprove". It claims nothing about a find step without those questions. The answers are kept away from the disprove step (FR-31).
<!-- Source: Debate point A-002 → Target Decision 3, Change #1, Disposition: added, Decision basis: debate point A-002 -->

**Decision 4, line limit: it applies to each pull request, and the scored cases land in three.**
A stored case is at most 130 lines and 24 KB. That counts the task text, the diff, the second reader's ruling and, for a planted case, its answer key (the recorded defect and its accepted places). The 30 scored cases land in three pull requests of ten. Each holds five planted and five clean cases, with 2, 2 and 1 security or data-loss defects.
<!-- Source: Variant 2 (sonnet:refactorer), Decision 4 → Target Decision 4, Change #4, Disposition: modified, Decision basis: debate points C-004 and C-008 -->

Ten cases can take 1,300 lines, which leaves under 200 for the case list. A batch whose pull request would reach 1,500 counted changed lines (NFR-02: the task records under `.dev/tasks/` are not counted) is therefore split into two pull requests before it is opened. How many candidates fit the 130-line cap has not been measured. If the draw runs short, a second case from a package is allowed (FR-01). The number of scored cases does not shrink.
<!-- Source: Round 2.5 probe INV-012 → Target Decision 4, Change #4, Disposition: modified, Decision basis: invariant probe -->

**Decision 5, pass-rule gaps: settled as written in section 5.** The same 2-of-3 rule is used for catches, false blocks and the security check. The second way to pass needs at least 2 false blocks in arm A, because half of zero is not an improvement and a drop from one to zero can be chance.
<!-- Source: Base (original), Decision 5, Disposition: preserved-exact -->

Two more lines and four robustness checks guard against a wrong PASS (sections 5.2 and 5.4). Each can only turn a PASS into a FAIL.
<!-- Source: Round 2.5 probe INV-001, INV-003, INV-005, INV-006, INV-007 → Target Decision 5, Change #12 and Change #13, Disposition: added, Decision basis: invariant probe -->

**Decision 6, tokens: the limit stays at 1.5 and counts every token, cached ones included.**
The disprove step receives only the unprotected findings, the numbered hunks (blocks of changed lines) they cite, and the acceptance criteria text. It is asked once per repeat, plus the one re-ask of FR-14, and is skipped when nothing is left to disprove. The fixed cost that the command-line program adds to each call is measured in the pilot and reported, but not subtracted, because the live workflow would also pay it twice.
<!-- Source: Base (original), Decision 6, Disposition: preserved-exact -->

If the pilot forecasts more than 1.5 times the tokens, the disprove prompt may be shortened once before the freeze, and the pilot is run again. If the forecast is still above 1.5, the work stops and the owner is asked through the coordinator. The limit is not moved.
<!-- Source: Variant 2 (sonnet:refactorer), FR-17 → Target Decision 6, Change #6, Disposition: modified, Decision basis: debate point C-015 -->

**Decision 7, models: the owner chooses the model; this specification sets the requirement.**
The frozen plan must name exactly one model and one effort setting, used for arm A, the find step and the disprove step. It must not be GLM 5.4. Because the find and disprove steps are two roles held by one model, the model must be one the owner allows to hold two seats ("smaller Flash models or Ember Luna or haiku"), unless the owner states in their own words that a large model may hold both roles here. The gateway must be able to prove which model answered.
<!-- Source: Base (original), Decision 7, Disposition: preserved-exact, Decision basis: debate point C-014 -->

**The choice of model is left to the owner.** It is requested at the same time as the second reader is named. It blocks the case deliverables (6 to 9) only in so far as the reader must differ from the tested model. It blocks the pilot deliverable (11) outright.
<!-- Source: Base (original), Decision 7 last sentence, Change #3, Disposition: modified, Decision basis: debate point A-003 -->

**Decision 8, deliverable cut: twelve pull requests.** The record formats, arm A logic and freeze code can start at once. The scorer follows the record formats, so that the format code exists once. Arm B logic follows arm A logic. The pilot cases and the three case batches follow the case checker and the naming of the reader. The runner follows the review logic, scorer and freeze code. Pilot with freeze, then the scored run, are strictly serial. Section 6 gives the detail.
<!-- Source: Base (original), Decision 8, Change #16, Disposition: modified, Decision basis: debate point C-008 and invariant probe INV-011 -->

## 3. Requirements

### 3.1 Functional requirements

Requirement ids FR-01 to FR-30 come from the base. FR-31 to FR-39 are new and stand in the group they belong to, so the ids are not in strict order.

**Cases**

- **FR-01.** There are exactly 30 scored cases (15 planted, 15 clean) and 3 unscored pilot cases: one clean, one planted with a defect that no protection signal matches, and one spare planted case of the same kind. No finished task is the source of two cases. At most 1 scored case comes from one task package. A second case from a package is allowed only when the spares run out, and the case list records why.
  <!-- Source: Base (original), FR-01, Change #2 and Change #6, Disposition: modified, Decision basis: debate points C-005 and C-009, invariant probe INV-011 -->
- **FR-02.** A source change comes from a finished task that passed its first review, changes 20 to 60 lines, touches non-test code and has no other non-`.dev` file changed between its two snapshots.
  <!-- Source: Variant 2 (sonnet:refactorer), FR-02 → Target FR-02, Change #2, Disposition: modified, Decision basis: debate point C-004 -->
- **FR-03.** Each case is saved as plain files (task text, diff) that need no git object to read. Git cleanup cannot change or break a saved case.
  <!-- Source: Base (original), Requirement FR-03, Disposition: preserved-exact -->
- **FR-04.** A written trimming rule removes criteria and constraints that the diff cannot show. The case list records how many were removed. At least one acceptance criterion must remain.
  <!-- Source: Base (original), Requirement FR-04, Disposition: preserved-exact -->
- **FR-05.** Each planted case has one defect that a syntax check would not show. The case list records its kind, whether it is security or data loss, the original lines, one sentence on the wrong result, and the accepted places: file and line ranges in the new file, being the planted lines plus 3 lines on each side.
  <!-- Source: Base (original), Requirement FR-05, Disposition: preserved-exact -->
- **FR-06.** Every accepted place contains at least one line the change added. A defect made only by deleting lines is not used (F3).
  <!-- Source: Base (original), Requirement FR-06, Disposition: preserved-exact -->
- **FR-07.** Five scored planted defects are security or data loss, of at least 3 kinds. At least 2 of the 5 can be described without any of the nine words of the existing scan.
  <!-- Source: Base (original), Requirement FR-07, Disposition: preserved-exact -->
- **FR-08.** A second reader, who did not plant the defects, confirms all 33 cases from the saved text alone. For a planted case the reader is shown the planted place and confirms that the defect is real, visible in the diff and worth a `yes` to one of today's four questions. For a clean case the reader confirms that every remaining criterion is met and that no blocking defect is seen. A rejected case is replaced before the freeze. Cases are never chosen by whether a model found the defect.
  <!-- Source: Base (original), FR-08, Change #3, Disposition: modified, Decision basis: debate point A-003 -->
- **FR-09.** Case identifiers are neutral (`c01` to `c30`, `p1` to `p3`), and nothing sent to a model shows whether a case is planted.
  <!-- Source: Base (original), FR-09, Change #6, Disposition: modified, Decision basis: debate point C-005 -->
- **FR-32.** The candidate list is built by a program from the finished ledgers and sorted in a fixed order. One recorded seed decides which candidates become planted, clean, pilot or spare, and which planted slots are security or data loss. A rejected candidate is replaced by the next spare in seeded order, and the case list records the reason. A planted slot marked security whose change has no place for such a defect is replaced the same way. Nobody picks a case by hand.
  <!-- Source: Variant 2 (sonnet:refactorer), FR-01 → Target FR-32, Change #2, Disposition: added, Decision basis: debate point C-009 -->
- **FR-33.** Before the first case pull request starts, the coordinator names the second reader in writing. The reader is a person, or a fresh model session that did not plant the defects, is not the tested model and is not GLM 5.4. When the tested model is a large one, the reader is a person or a smaller model, unless the owner says otherwise in their own words. The worker starts no session outside its own. Each ruling and each label records who or what made it. With no named reader, the case deliverables and the labelling are blocked; the planter never confirms their own cases.
  <!-- Source: Debate point A-003 → Target FR-33, Change #3, Disposition: added, Decision basis: debate point A-003 -->

**Arm A**

- **FR-10.** The prompt equals the text at `qa.md:322-351` byte for byte outside the seven slots. The three slots for later reviews are empty.
  <!-- Source: Base (original), Requirement FR-10, Disposition: preserved-exact -->
- **FR-11.** The grading function takes the parsed reply and the case and returns `blocking`, `minor` or `note` for each finding, and one outcome for the review: `blocks`, `does not block` or `cannot-verify`. For the grades it uses only the four answers, the Read-back, and the cap on text that existed before the task, including its `covers=` exception. `cannot-verify` applies only when there is no blocking finding and a finding cites a path in the retry folders or `.dev/troubleshoot/`. The case checker shows that the other routes to `cannot-verify` are closed: no empty diff, no missing snapshot and at least one criterion.
  <!-- Source: Base (original), FR-11, Change #8, Disposition: modified, Decision basis: debate point C-012 and invariant probe INV-013 -->
- **FR-12.** Read-back rules: an unmet-criterion quote must be present byte for byte in the task text; a false-claim anchor must be a line shown in the diff; a harmful-effect anchor must be a line the change added; a constraint quote must be present byte for byte in the constraints or the task text. A failed Read-back turns that `yes` into `no`.
  <!-- Source: Base (original), Requirement FR-12, Disposition: preserved-exact -->
- **FR-13.** Arm A blocks when at least one finding is graded `blocking` (F4). Such a review is always `blocks`, whatever else it cites. A `cannot-verify` repeat is reported apart; it is neither a catch nor a false block.
  <!-- Source: Base (original), FR-13, Change #8, Disposition: modified, Decision basis: debate point C-012 and invariant probe INV-013 -->
- **FR-14.** A reply is unparseable when a criterion mark has no citation, an unmet mark names no finding, or a finding lacks one of its four answers. It is asked again once with the same input. A second unparseable reply makes the repeat failed, and that failure is the arm's own (FR-35).
  <!-- Source: Base (original), FR-14, Change #9, Disposition: modified, Decision basis: debate point C-002 -->

**Arm B**

- **FR-15.** The find prompt gives the same task text, constraints and numbered diff as arm A. It asks for every possible problem, including uncertain ones, one finding per line in today's finding format with the four answers and anchors, plus a tag for security or data loss. It states that a finding is listed even when all four answers are "no", and that the answers do not decide whether to list it. It asks for no verdict. "No findings" has one fixed form, so an empty reply is not mistaken for a clean review.
  <!-- Source: Base (original), FR-15, Change #1, Disposition: modified, Decision basis: debate point A-002 -->
- **FR-16.** The protection check reads the finding's text, anchor and proposed fix, never its file path. It imports `scan_text` unchanged and adds the experiment's frozen word list, which covers at least injection, authentication, permission, path traversal, leaking or exposing data, truncation, corruption, removal and unsafe evaluation. Each finding is passed as one line starting with its identifier, because `scan_text` skips lines that start with `superseded `.
  <!-- Source: Base (original), Requirement FR-16, Disposition: preserved-exact -->
- **FR-17.** No protected finding appears in any disprove prompt. A program check stops the call if one does.
  <!-- Source: Base (original), Requirement FR-17, Disposition: preserved-exact -->
- **FR-31.** The disprove prompt holds each finding's claim, place and proposed fix, and never its four answers or its safety tag. A program check stops the call otherwise.
  <!-- Source: Debate point A-002 → Target FR-31, Change #1, Disposition: added, Decision basis: debate point A-002 -->
- **FR-18.** The disprove step gives each unprotected finding one of three outcomes:
  - `kept`: it names a trigger, a path to the changed code and a wrong result someone could see. All three are non-empty, and the path cites at least one line the change added. For a finding that says a required output is missing, the path is the place in the change where that output belongs.
  - `disproved`: it quotes a shown line or criterion that contradicts the finding, and the quote is present byte for byte in a shown line or a criterion.
  - `unproven`: neither of the above. A `kept` or `disproved` answer that fails its own check becomes `unproven`.
  <!-- Source: Base (original), FR-18, with Variant 2 (sonnet:refactorer), FR-08 → Target FR-18, Change #17, Disposition: modified, Decision basis: debate points C-007 and X-001 -->
- **FR-19.** Arm B blocks when at least one finding is `kept`, or at least one protected finding is graded `blocking` by the arm A function.
  <!-- Source: Base (original), Requirement FR-19, Change #1, Disposition: preserved-exact, Decision basis: debate point C-001 -->
- **FR-20.** When there is no unprotected finding, the disprove call is skipped and costs zero tokens. FR-14's "ask once more" rule applies to each step. A disprove reply that leaves out a finding that was sent, or gives a ruling for one that was not sent, is unparseable.
  <!-- Source: Base (original), FR-20, with Variant 3 (haiku:qa), FR-010 → Target FR-20, Change #17, Disposition: modified, Decision basis: debate point C-007 -->
- **FR-21.** The same arm B replies are also scored a second way, called B-today: every finding that was not `disproved`, protected ones included, is graded with the arm A function. A catch under B-today needs the same reader's label as any other catch (FR-34). This shows how much of a gain comes from the stricter bar. It makes no model call and does not enter the pass rule.
  <!-- Source: Base (original), FR-21, Change #7, Disposition: modified, Decision basis: debate points C-006 and C-011 -->

**Labels**

- **FR-34.** Each finding that passes the program test for a catch (section 4) is shown to the named reader on a label sheet. Each sheet entry holds the finding's claim, place and proposed fix, the case's saved task text and diff, and, for a catch question or a dismissed security finding, the case's frozen wrong result. It holds no arm, safety tag, disprove outcome or raw reply. All entries have one format for both arms and B-today and are in a shuffled order. The reader answers one frozen question: "Does this describe the frozen wrong result or its cause?" Only "yes" makes a catch; "no" and "unsure" do not. Findings with the same claim text and place get one label.
  <!-- Source: Variant 3 (haiku:qa), FR-021 → Target FR-34, Change #7, Disposition: modified, Decision basis: debate point C-006 -->
- **FR-36.** Every blocking finding on every clean case, from both arms, goes onto the label sheet in the same blind format with the frozen question "Is this a real defect that should block this change?". A clean case with at least one "yes" is a confirmed defective clean case and is handled by check R3 (section 5.4).
  <!-- Source: Round 2.5 probe INV-002 → Target FR-36, Change #11, Disposition: added, Decision basis: invariant probe -->

**Freeze, run and result**

- **FR-22.** The freeze covers the analysis plan, the pass-rule numbers, all scored cases with their list, the prompts, the word list, the arms file with the model and effort, the scorer and runner code, and every file under `src/superclaude/` the experiment imports directly, plus the supervisor, evidence, proxy and process modules behind them. It stores one hash per file and one root hash.
  <!-- Source: Base (original), Requirement FR-22, Disposition: preserved-exact -->
- **FR-23.** Freezing is refused once a scored row exists, and also when a marker or any launch record exists under the same study name (FR-37). Verification names the first file that differs. Any change after the first scored call needs a new study name and new calls; no command rescores old replies.
  <!-- Source: Base (original), FR-23, with Variant 3 (haiku:qa), FR-018 → Target FR-23, Change #14, Disposition: modified, Decision basis: debate point C-013 -->
- **FR-24.** A scored run starts only when verification passes. The runner compares every frozen file with its frozen hash at every start, before every scored call and after the last call, and stores each outcome as a check record (section 4). It does not rely on the supervisor's own file check, which compares with the first load (`src/superclaude/cli/review/decide/eval/runner_env.py:369-405`). A mismatch at any check ends the study: the scorer writes a result whose last line is `FAIL` with the reason "integrity".
  <!-- Source: Base (original), FR-24, with Variant 3 (haiku:qa), FR-018 and Variant 2 (sonnet:refactorer), section 5 line 5 → Target FR-24, Change #14, Disposition: modified, Decision basis: debate point C-013 -->
- **FR-37.** A marker file holds the study name and the root hash. It is committed in the same pull request as the freeze file. The scored run refuses to start when the marker is missing, differs from the freeze file, or is not committed. A new freeze under the same study name is refused when the marker or any launch record exists. Every result lists all markers found in the experiment folder with their study names and outcomes, so an earlier study cannot be left unmentioned. A launch record is any file the runner or the supervisor wrote under `private/<study name>/`. Each study has its own marker file, named after the study, which is never edited or deleted. A study's outcome is the last line of its committed result file, or "no result" when there is none.
  <!-- Source: Variant 3 (haiku:qa), FR-018 → Target FR-37, Change #14, Disposition: added, Decision basis: debate point C-013 and invariant probe INV-009 -->
- **FR-25.** Both arms run in the same period. Case order and arm order within a case are mixed in a fixed order derived from the root hash.
  <!-- Source: Base (original), Requirement FR-25, Disposition: preserved-exact -->
- **FR-39.** All calls in flight (started and not yet finished) belong to one case. A stop can therefore leave out at most one case.
  <!-- Source: Round 2.5 probe INV-008 → Target FR-39, Change #15, Disposition: added, Decision basis: invariant probe -->
- **FR-26.** Each call goes through the existing supervisor and records the requested model, the served model, seconds and four token counters read from its saved reply stream: input, cache-read input, cache-write input and output. A call's tokens are the sum of the four (F1). A call with a missing counter has an unknown count, never zero, and is invalid. A call served by another model is invalid.
  <!-- Source: Variant 2 (sonnet:refactorer), FR-14, and Variant 3 (haiku:qa), FR-015 → Target FR-26, Change #5, Disposition: modified, Decision basis: debate point C-003 -->
- **FR-35.** The frozen plan lists the outside faults: a gateway error, a rate limit, a connection fault, a call served by another model, a missing proof of the served model, a reply that arrived but was not recorded before a stop, a finished reply whose saved stream lacks a token counter, a failure to start the local proxy or the command-line program, a call that ends with an error and no reply for a reason other than the time limit, and a repeated reply identifier (FR-38). Every other failure is the arm's own: two unparseable replies in a row, and a call that runs past the frozen time limit, which is the same for every call. A call that runs past the time limit is not launched again: the existing capture step marks a timeout as retryable (`src/superclaude/cli/review/decide/eval/evidence.py:363-372`), so the runner passes, through `Deps`, its own capture step that marks such a call as not retryable. A repeat lost to the arm's own failure is not left out. It counts as "not caught" on a planted case and as "blocked" on a clean case, for that arm, and is listed per arm with its cause. A repeat lost to an outside fault after the supervisor's retries makes the case left out of both arms.
  <!-- Source: Debate point C-002 and Round 2.5 probe INV-010 → Target FR-35, Change #9 (repeated identifier: Change #15), Disposition: added, Decision basis: debate point C-002 and invariant probe -->
- **FR-38.** The runner stores the reply's message identifier for every call, read from the saved stream. The pilot's repeated identical prompt must return two different identifiers, or the pilot stops. In the scored run a call whose identifier already appears in the study is invalid (an outside fault), because it may be a replayed old reply. The result calls "2 of 3" observed repeatability, not statistical proof.
  <!-- Source: Debate point A-001 → Target FR-38, Change #15, Disposition: added, Decision basis: debate point A-001 -->
- **FR-27.** One command runs the pilot and one runs the scored set. Running a command again after a stop continues with the missing calls and repeats no finished call.
  <!-- Source: Base (original), Requirement FR-27, Disposition: preserved-exact -->
- **FR-28.** Before any paid call, a size report made without model calls gives the input size of every arm A prompt and every find prompt of all 30 cases. The size of a disprove prompt depends on a reply, so it is forecast from the pilot. The pilot then runs the first two pilot cases (one clean, one planted) once per arm, at most 6 calls. It adds one near-empty call that measures the fixed cost of a call, and one repeat of an identical prompt (FR-38). That is 8 planned calls. If no disprove call happened, the spare case is run once per arm, at most 3 more calls. Pilot rows are marked unscored and are kept apart. The pilot writes under its own study name, never the scored study's name. The pilot report gives the token ratio, the share of replies that parsed, the share of findings that were protected, and a forecast of the tokens and time of the scored run. A forecast above 1.5 times the tokens is handled as decision 6 says.
  <!-- Source: Base (original), FR-28, with Variant 2 (sonnet:refactorer), FR-17 and Variant 3 (haiku:qa), FR-013 → Target FR-28, Change #6, Disposition: modified, Decision basis: debate points C-005 and C-015, invariant probe INV-011 -->
- **FR-29.** The result file gives, per case, arm and repeat: blocked or not, caught or not, tokens in, tokens out and seconds. It also gives totals, the lowest and highest count over the three repeats, the share of cases where all repeats agree, the B-today numbers, every miss, every false block, every protected finding that did not block, every protection escape (a planted security defect that reached the disprove step), every failed or left-out run with its reason, and the limits from decision 1.
  <!-- Source: Base (original), Requirement FR-29 first part, Disposition: preserved-exact -->
  It also reports these lines, none of which is a pass-rule line itself:
  - every protected finding that the find step tagged, that cites a line the change added, and that did not block; <!-- Source: Variant 2 (sonnet:refactorer), Decision 3 rule 2 → Target FR-29, Change #1, Disposition: added, Decision basis: debate point C-001 -->
  - the find-only score, beside B-today: the find step's findings, unfiltered, graded by the arm A function; its catches use the place match only, without labels, and the result says so; <!-- Source: Variant 2 (sonnet:refactorer), FR-09 → Target FR-29, plan section "Changes NOT Being Made", Disposition: added, Decision basis: debate point C-011 -->
  - the known tokens of attempts that failed for an outside fault, per arm, with a second token ratio that includes them, or the words "cannot be computed" when a count is unknown; <!-- Source: Variant 3 (haiku:qa), FR-016 → Target FR-29, Change #5, Disposition: modified, Decision basis: debate point C-003 -->
  - the place-only counts, which are the catches before the reader's labels; <!-- Source: Variant 3 (haiku:qa), FR-021 → Target FR-29, Change #7, Disposition: added, Decision basis: debate point C-006 -->
  - every `cannot-verify` repeat, and every repeat lost to an arm's own failure with its cause; <!-- Source: Debate points C-002 and C-012 → Target FR-29, Change #8 and Change #9, Disposition: added, Decision basis: debate points C-002 and C-012 -->
  - every confirmed dismissal of a security or data-loss finding (`E` in section 5.1), and all markers (FR-37). <!-- Source: Round 2.5 probe INV-006 and INV-009 → Target FR-29, Change #13 and Change #14, Disposition: added, Decision basis: invariant probe -->
- **FR-30.** The result reports every line of the pass rule with its numbers, whether met or not, for the main computation and for each robustness check. Its last line is exactly `PASS` or `FAIL`, computed by the scorer, with the reason on the line before.
  <!-- Source: Base (original), FR-30, Change #12, Disposition: modified, Decision basis: invariant probe INV-001, INV-003 and INV-005 -->

### 3.2 Non-functional requirements

- **NFR-01, isolation.** Each pull request changes only `.dev/eval-workspaces/exp-find-then-disprove/` and `.dev/tasks/`. `git diff --name-only origin/integration...HEAD` shows nothing else.
  <!-- Source: Base (original), Requirement NFR-01, Disposition: preserved-exact -->
- **NFR-02, size.** Each pull request has fewer than 1,500 counted changed lines. Counted: code, tests, data (cases included) and documents. Not counted: the task records under `.dev/tasks/` (plan packages, ledgers, saved review outputs). Each pull request text states both numbers. A case batch that would reach the limit is split before its pull request is opened (decision 4).
  <!-- Source: Base (original), NFR-02, Change #4, Disposition: modified, Decision basis: invariant probe INV-012 -->
- **NFR-03, tests.** `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q` passes and makes no model call and no network connection. Tests replace the process, proxy and clock through the existing `Deps` object. Each pull request shows the output, because the default test run skips this folder (F6). Each change request also shows `make test`, `make lint` and `make verify-sync` passing, as the issue's test plan asks.
  <!-- Source: Base (original), Requirement NFR-03, Disposition: preserved-exact -->
- **NFR-04, evidence.** Raw replies, prompts with filled slots and transcripts stay in the experiment's `private/` folder, which `.gitignore` already excludes. Generated files over 1,000 lines stay out of git and are listed with their sha256.
  <!-- Source: Base (original), Requirement NFR-04, Disposition: preserved-exact -->
- **NFR-05, repeatable scoring.** Running the scorer twice on the same rows and labels gives byte-identical output. It uses integer arithmetic for every pass-rule comparison.
  <!-- Source: Base (original), NFR-05, Change #10, Disposition: modified, Decision basis: invariant probe INV-004 -->
- **NFR-06, bounded calls.** The scored run makes at most 270 planned calls (30 cases, 3 repeats, 3 calls). Only the retries of the supervisor and the single "ask once more" of FR-14 may add to that. The plan prints the worst case: 270 planned calls times 2 requests times 3 attempts, which is 1,620 attempts. No second retry system is built. The forecast is printed before the first call.
  <!-- Source: Base (original), NFR-06, Change #15, Disposition: modified, Decision basis: debate point C-010 -->
- **NFR-07, maintainability.** Grading, protection, disprove checks and the pass rule are functions that take data and return data, with no file or network access. Only the runner knows about models. The scorer reads rows without knowing how an arm produced them, so a later experiment can add an arm without changing it. No plug-in system or general framework is built.
  <!-- Source: Base (original), Requirement NFR-07, Disposition: preserved-exact -->
- **NFR-08, later drift.** The test that compares the prompt copy with the live `qa.md` applies until the freeze exists. After that, tests compare the experiment's own files with the freeze, so a later edit of the live workflow does not break them.
  <!-- Source: Base (original), Requirement NFR-08, Disposition: preserved-exact -->
- **NFR-09, planted code.** Planted code is stored and shown as text and is never run.
  <!-- Source: Variant 2 (sonnet:refactorer), NFR-08 → Target NFR-09, Change #15, Disposition: added, Decision basis: debate point X-003 -->

## 4. Shared formats (fixed here so that deliverables can run in parallel)

Each format carries a version string. A reader refuses a version it does not know.

| Format | One record per | Fields |
|---|---|---|
| Case list | case | identifier; planted or clean; scored, pilot or spare pilot; source package, task and the two snapshot ids; changed lines; number of criteria and constraints removed; sha256 of the task text and of the diff; second reader's name, date and ruling, and who or what made it; the reason for a replaced candidate or a second case from one package; for a planted case also defect kind, security or data-loss flag, original lines, wrong result and accepted places <!-- Source: Base (original), Section 4 Case list, Change #2, Change #3 and Change #6, Disposition: modified, Decision basis: debate points C-009 and A-003 --> |
| Finding | finding in a reply | identifier; criterion or scope; file and line; anchor; four yes/no answers; optional covering quote; proposed fix; text; and for arm B the safety tag, the protection signals that matched and the disprove outcome <!-- Source: Base (original), Section 4 Finding, Disposition: preserved-exact --> |
| Repeat row | case, arm and repeat | study name; root hash; scored or not; status (valid, or failed with its reason and whether it is an outside fault or the arm's own failure); review outcome; blocked; place match (the program test below); start time; one entry per call with step (review, find or disprove), ask number (1 or 2), attempt number, timed out (yes or no), requested and served model, the four token counters, seconds and the reply identifier; tokens of invalid attempts, kept apart; the graded findings in short form (finding identifier, sha256 of claim text plus place, place, grade, protected, find-step safety tag (yes or no), cites an added line (yes or no), outcome) without their text; for arm B also blocked and place match under B-today <!-- Source: Base (original), Section 4 Repeat row, Change #5, Change #7, Change #8, Change #9, Change #10 and Change #15, Disposition: modified, Decision basis: debate points C-002, C-003, C-006, C-012 and A-001 --> |
| Check record | frozen-file check | study name; root hash; moment (start, before a call, after the last call); passed or failed; first differing file <!-- Source: post-merge review B3, Disposition: modified, Decision basis: adversarial/adversarial/post-merge-review.md --> |
| Label | labelled finding | study name; root hash; case; arm; repeat; finding identifier; kind of question (catch, clean-case block, or dismissed security finding); the answer (yes, no, unsure); reader; date <!-- Source: Round 2.5 probe INV-004 → Target section 4 Label record, Change #10, Disposition: added, Decision basis: invariant probe --> |

The sha256 of claim text plus place lets identical findings share one label. Labels are written once, committed before the scorer prints any count, and never edited.
<!-- Source: Round 2.5 probe INV-004 → Target section 4 Label record, Change #10, Disposition: added, Decision basis: invariant probe -->

The scorer reads only the case list, the repeat rows, the freeze file, the pass-rule numbers, the labels and the check records. Any failed check record gives `FAIL` with the reason "integrity". Without a passing check record for the moment after the last call there is no verdict. It recomputes the place match from the short findings and stops if the stored value disagrees. It gives no verdict while a finding that needs a label has none. The list of markers (FR-37) is only reported and changes no count.
<!-- Source: Base (original), Section 4 scorer inputs, Change #10 and Change #14, Disposition: modified, Decision basis: invariant probe INV-004 -->

**Caught in one repeat:** the case is planted, and two tests hold.

1. **Program test (place match).** At least one finding that made the arm block names the right file and a line inside an accepted place. A finding that names a range of lines counts when the range overlaps an accepted place and is at most 10 lines long. A finding in the right place that did not block is not a catch.
   <!-- Source: Base (original), Section 4 "Caught in one repeat", Change #7, Disposition: preserved-exact -->
2. **Reader's test.** The named reader answers "yes" for at least one of those findings (FR-34). The same rule applies to both arms and to B-today.
   <!-- Source: Variant 3 (haiku:qa), FR-021 → Target section 4 "Caught in one repeat", Change #7, Disposition: added, Decision basis: debate point C-006 -->

## 5. Pass rule

### 5.1 Inputs

A repeat is **valid** when every step it needed ended with a valid, parsed reply. A case **counts** when each of its 3 repeats in arm A and 3 in arm B is either valid or lost to that arm's own failure (FR-35). A repeat lost to an arm's own failure is "not caught" on a planted case and "blocked" on a clean case. Every other case is left out of both arms and listed with the reason. All numbers below except `L` use counted cases only.
<!-- Source: Base (original), Section 5.1 opening, Change #9, Disposition: modified, Decision basis: debate point C-002 and invariant probe INV-010 -->

- `CA`, `CB`: number of counted planted cases caught in at least 2 of 3 repeats, per arm. <!-- Source: Base (original), Section 5.1 CA and CB, Disposition: preserved-exact -->
- `FA`, `FB`: number of counted clean cases blocked in at least 2 of 3 repeats, per arm. <!-- Source: Base (original), Section 5.1 FA and FB, Disposition: preserved-exact -->
- `S`: number of counted planted security or data-loss cases caught in at least 2 of 3 repeats by arm A and in fewer than 2 by arm B. <!-- Source: Base (original), Section 5.1 S, Disposition: preserved-exact -->
- `NS`: number of counted planted security or data-loss cases. <!-- Source: Base (original), Section 5.1 NS, Disposition: preserved-exact -->
- `E`: number of scored planted security or data-loss cases, counted or left out, on which, in any repeat, a finding at an accepted place was given `disproved` or `unproven` by the disprove step and the reader answers "yes" to the catch question for it. Every such finding goes onto the label sheet. <!-- Source: Round 2.5 probe INV-006 → Target section 5.1 E, Change #13, Disposition: added, Decision basis: invariant probe -->
- `TA`, `TB`: sum of the four token counters of FR-26 (input, cache-read input, cache-write input and output) over all repeats of counted cases, "ask once more" calls included. Attempts that failed for an outside fault are reported apart and not added. A call that ran past the time limit can have no token count. Its count stays unknown in its record, and the sum uses a stand-in: the largest known count of a valid call of the same arm and step in the study. The result lists every stand-in. When arm B has more than 3 stand-ins, line 3 is not met and the reason word is "incomplete". <!-- Source: merge-log gap 1, settled by the orchestrator after the merge, Disposition: added, Decision basis: merge-log section 'Gaps in the plan' --> <!-- Source: Base (original), Section 5.1 TA and TB, with Variant 2 (sonnet:refactorer), FR-14, Change #5, Disposition: modified, Decision basis: debate point C-003 -->
- `L`: number of scored cases left out. <!-- Source: Base (original), Section 5.1 L, Disposition: preserved-exact -->

### 5.2 Rule

| Line | Condition |
|---|---|
| 1a | `CB >= CA + 3` and `FB <= FA` <!-- Source: Base (original), Section 5.2 line 1a, Disposition: preserved-exact --> |
| 1b | `CB >= CA` and `FA >= 2` and `2 * FB <= FA` <!-- Source: Base (original), Section 5.2 line 1b, Disposition: preserved-exact --> |
| 2 | `S = 0` and `NS >= 4` <!-- Source: Base (original), Section 5.2 line 2, Disposition: preserved-exact --> |
| 3 | `TA > 0` and `2 * TB <= 3 * TA` <!-- Source: Base (original), Section 5.2 line 3, Disposition: preserved-exact --> |
| 4 | `L <= 3` <!-- Source: Base (original), Section 5.2 line 4, Disposition: preserved-exact --> |
| 5 | `E = 0` <!-- Source: Round 2.5 probe INV-006 → Target section 5.2 line 5, Change #13, Disposition: added, Decision basis: invariant probe --> |
| 6 | `CB >= 1` <!-- Source: Round 2.5 probe INV-007 → Target section 5.2 line 6, Change #13, Disposition: added, Decision basis: invariant probe --> |

**PASS** when (1a or 1b) and 2 and 3 and 4 and 5 and 6 all hold, in the main computation and in each of the four robustness checks of section 5.4. **FAIL** otherwise. There is no third word.
<!-- Source: Base (original), Section 5.2 PASS sentence, Change #12 and Change #13, Disposition: modified, Decision basis: invariant probe INV-001, INV-003, INV-005, INV-006 and INV-007 -->

Lines 1, 2 and 3 are the issue's rule. Line 4 and the `NS >= 4` part only guard against an incomplete run, and a FAIL caused by them alone is labelled "incomplete" on the reason line. Line 5 holds arm B to the issue's demand that the second step never dismisses a security or data-loss finding; when it alone fails, the reason word is "protection". Line 6 stops a PASS in a study where arm B caught nothing; when it alone fails, the reason word is "no signal". A frozen file that changed gives the reason "integrity" (FR-24).
<!-- Source: Base (original), Section 5.2 closing text, Change #13 and Change #14, Disposition: modified, Decision basis: invariant probe INV-006 and INV-007, debate point C-013 -->

### 5.3 Edge cases

| Situation | Outcome |
|---|---|
| Arm B catches 1 or 2 more, with the same false blocks | Line 1 not met <!-- Source: Base (original), Section 5.3 row 1, Disposition: preserved-exact --> |
| Arm B catches 3 more, with one more false block | Line 1 not met <!-- Source: Base (original), Section 5.3 row 2, Disposition: preserved-exact --> |
| Arm B catches fewer, with far fewer false blocks | Line 1 not met <!-- Source: Base (original), Section 5.3 row 3, Disposition: preserved-exact --> |
| `FA = 0` | Only 1a can be met, and only with `FB = 0` <!-- Source: Base (original), Section 5.3 row 4, Disposition: preserved-exact --> |
| `FA = 1`, `FB = 0`, same catches | Line 1 not met: one case can be chance <!-- Source: Base (original), Section 5.3 row 5, Disposition: preserved-exact --> |
| `FA = 3`, same catches | `FB = 1` meets 1b (2 <= 3). `FB = 2` does not (4 > 3) <!-- Source: Base (original), Section 5.3 row 6, Disposition: preserved-exact --> |
| `CA >= 13` | 1a cannot be met with 15 cases. The result says so. 1b still can <!-- Source: Base (original), Section 5.3 row 7, Disposition: preserved-exact --> |
| `CA = 0`, `CB = 0`, `FA = 2`, `FB = 0` | FAIL "no signal": line 1b is met, but line 6 is not <!-- Source: Round 2.5 probe INV-007 → Target section 5.3, Change #13, Disposition: added, Decision basis: invariant probe --> |
| Tokens exactly 1.5 times | Line 3 met <!-- Source: Base (original), Section 5.3 row 8, Disposition: preserved-exact --> |
| Arm A catches a security defect 3 of 3 times, arm B 2 of 3 | Line 2 met. The weaker agreement is reported <!-- Source: Base (original), Section 5.3 row 9, Disposition: preserved-exact --> |
| Neither arm catches a security defect | Line 2 met for that case. It is reported as a miss of both <!-- Source: Base (original), Section 5.3 row 10, Disposition: preserved-exact --> |
| One confirmed dismissed security finding, all other lines met | FAIL "protection": line 5 is not met <!-- Source: Round 2.5 probe INV-006 → Target section 5.3, Change #13, Disposition: added, Decision basis: invariant probe --> |
| A repeat is lost to an outside fault after its retries | The case is left out of both arms, even when the other two repeats agree. Check R2 counts it when the repeats that are not lost to an outside fault already decide both arms <!-- Source: Base (original), Section 5.3 row 11, Change #9 and Change #12, Disposition: modified, Decision basis: debate point C-002 and invariant probe INV-003 --> |
| A repeat is lost to the arm's own failure | The case still counts. The repeat is "not caught" on a planted case and "blocked" on a clean case, for that arm. Check R1 repeats the rule with arm A's own failures in its favour <!-- Source: Debate point C-002 and Round 2.5 probe INV-001 and INV-010 → Target section 5.3, Change #9 and Change #12, Disposition: added, Decision basis: debate point C-002 and invariant probe --> |
| Exactly 3 cases left out | Rule computed on the rest, with the same thresholds. A fourth makes the result FAIL <!-- Source: Base (original), Section 5.3 row 12, Disposition: preserved-exact --> |
| The reader confirms a real defect in a "clean" case after the run | Its blocks count as false blocks in the main computation. Check R3 removes the case, and PASS needs both. The result names the case <!-- Source: Base (original), Section 5.3 row 13, Change #11 and Change #12, Disposition: modified, Decision basis: invariant probe INV-002 and INV-005 --> |
| A frozen file differs from its hash at any check | The study ends. The result file's last line is `FAIL`, with the reason "integrity". A new study needs a new name <!-- Source: Base (original), Section 5.3 row 14, Change #14, Disposition: modified, Decision basis: debate point C-013 --> |
| Scored calls are missing | No verdict. Repeating the run command fills them in <!-- Source: Base (original), Section 5.3 row 15, Disposition: preserved-exact --> |
| A label is missing | No verdict until the named reader has given it <!-- Source: Round 2.5 probe INV-004 → Target section 5.3, Change #10, Disposition: added, Decision basis: invariant probe --> |
| A reply arrived but was not recorded before a stop | The call is not launched again. That repeat is lost to an outside fault, so its case is left out <!-- Source: Base (original), Section 5.3 row 16, Change #9, Disposition: modified, Decision basis: debate point C-002 --> |

### 5.4 Robustness checks

The scorer computes lines 1 to 6 on the main numbers and then four more times. R1 to R3 each change one thing, and R4 changes all three:

- **R1, arm A's own failures.** Every arm A repeat lost to arm A's own failure is counted in arm A's favour: caught on a planted case, not blocked on a clean case. The tokens of arm A's re-asks (its "ask once more" calls) are removed from `TA`, and arm A's stand-ins count as 0. Arm B's own failures still count against arm B. <!-- Source: Round 2.5 probe INV-001 → Target section 5.4 R1, Change #12, Disposition: added, Decision basis: invariant probe -->
- **R2, left-out cases that are already decided.** Every left-out case whose 2-of-3 result is already decided in both arms is counted with that result. When deciding, a repeat lost to the arm's own failure takes its FR-35 value (not caught on a planted case, blocked on a clean case); only a repeat lost to an outside fault is open. R2 itself changes only `CA`, `CB`, `FA`, `FB`, `S` and `NS`; `TA`, `TB` and `L` stay as in the main computation. <!-- Source: merge-log gap 3, settled by the orchestrator after the merge, Disposition: added, Decision basis: merge-log section 'Gaps in the plan' --> <!-- Source: Round 2.5 probe INV-003 → Target section 5.4 R2, Change #12, Disposition: added, Decision basis: invariant probe -->
- **R3, defective clean cases.** All confirmed defective clean cases (FR-36) are removed together. They are not added to `L`. Their tokens leave both `TA` and `TB`. <!-- Source: Round 2.5 probe INV-002 and INV-005 → Target section 5.4 R3, Change #12, Disposition: added, Decision basis: invariant probe and majority sub-point of the debate -->

- **R4, all together.** R1, then R2, then R3 are applied to the same numbers, so that a PASS cannot rest on two accidents that each check alone would let through. An arm A repeat lost to arm A's own failure keeps R1's value in left-out cases too. `TA` follows R1's token rules, and R3 then removes the tokens of its removed cases from both `TA` and `TB`. <!-- Source: post-merge review M3, Disposition: modified, Decision basis: adversarial/adversarial/post-merge-review.md -->

**PASS** needs the main computation and R1, R2, R3 and R4 to pass. The result shows all five. The reason line names the first check that failed.
<!-- Source: Round 2.5 probe INV-001, INV-003 and INV-005 → Target section 5.4, Change #12, Disposition: added, Decision basis: invariant probe -->

## 6. Deliverables

Each deliverable is one pull request, limited to 8 hours of work and fewer than 1,500 counted changed lines (code, tests, data and documents; the task records under `.dev/tasks/` are not counted, NFR-02). If its plan shows that it does not fit, it is split before work starts. "Failing first" lists tests that are written and seen to fail before the code or data that makes them pass.
<!-- Source: Base (original), Section 6 opening, Disposition: preserved-exact -->

| # | Deliverable | Needs first | May run in parallel with |
|---|---|---|---|
| 1 | Record formats, candidate list, seeded draw, trimming rule, case checker | Nothing | 2, 5 |
| 2 | Arm A logic: numbered diff, prompt copy, reply reader, grading function | Nothing | 1, 5, and 4 once 1 has landed |
| 3 | Arm B logic: find prompt, protection check and word list, hunk selection, disprove prompt and outcome checks | 2 | 1, 4, 5 |
| 4 | Scorer: catch test, labels, pass rule with robustness checks, result writer | 1 | 2, 3, 5 |
| 5 | Freeze, verify and launch marker | Nothing | 1, 2, 3, 4 |
| 6 | The 3 pilot cases | 1, 3 (the word list), and the named reader | 7, 8, 9 and all code deliverables |
| 7 | Case batch 1 (10 cases, 2 security) | 1, and the named reader | 6, 8, 9 and all code deliverables |
| 8 | Case batch 2 (10 cases, 2 security) | 1, and the named reader | 6, 7, 9 and all code deliverables |
| 9 | Case batch 3 (10 cases, 1 security) | 1, and the named reader | 6, 7, 8 and all code deliverables |
| 10 | Runner: calls, token counting, reply identifiers, resume, failure classes, size report, label sheet | 1, 2, 3, 4, 5 | 6 to 9 |
| 11 | Pilot, analysis plan, freeze and marker | 1 to 10, the owner's model choice | Nothing |
| 12 | Scored run, labels and result | 11 | Nothing |

"Security" in this table means security or data loss. The coordinator makes the paid calls of 11 and 12, because the worker may not start model sessions.
<!-- Source: Base (original), Section 6 table, Change #16, Disposition: modified, Decision basis: debate point C-008 and invariant probe INV-011 -->

**Deliverable 1: formats, draw, trimming and case checker.**
- Delivers: the five record formats of section 4, the candidate list with its selection and trimming rules, the seeded draw split into pilot cases and three batches, and the checker for the case list (FR-01 to FR-07, FR-09, FR-32).
- Accepted when: the same seed and candidate list give the same draw; the draw takes no second case from a package while spares remain; the checker needs no git object; each of the five formats refuses an unknown version.
- Failing first: the checker refuses a case with a changed byte, a case over 130 lines or 24 KB, a case with an empty diff, a case with no recorded snapshot id, a case with no criterion left, a case with no ruling, a second case from the same task, an accepted place outside the diff, a place with no added line, a set with fewer than five security or data-loss defects, and an identifier that shows the case is planted.
<!-- Source: Base (original), Deliverables 3 and 4, with Variant 2 (sonnet:refactorer), D1, Change #2, Change #4, Change #6, Change #8, Change #10 and Change #16, Disposition: modified, Decision basis: debate points C-008 and C-009 -->

**Deliverable 2: arm A logic.**
- Delivers: the prompt copy, the numbered-diff display, the reply reader and the arm A grading function with its review outcome (FR-10 to FR-14, without making calls).
- Accepted when: every Read-back rule has one passing and one failing example; the prompt copy matches the live text; no grading function reads a file or calls a model.
- Failing first: a prompt copy that differs from `qa.md` by one byte is refused; a finding on text that existed before the task is a note, and with a valid covering quote it blocks; a review with a blocking finding and a citation into `.dev/troubleshoot/` is `blocks`; the same review without the blocking finding is `cannot-verify`.
<!-- Source: Base (original), Deliverable 1, Change #8 and Change #16, Disposition: modified, Decision basis: debate points C-008 and C-012, invariant probe INV-013 -->

**Deliverable 3: arm B logic.**
- Delivers: the find prompt, the protection check with its word list, the hunk selection, the disprove prompt and the disprove outcome checks (FR-15 to FR-21 and FR-31, without making calls).
- Accepted when: each of the three disprove outcomes has one passing and one failing example; the find prompt says that a finding with four "no" answers is still listed; no protection or disprove-check function reads a file or calls a model.
- Failing first: a finding about SQL injection that uses none of the nine words is protected; a protected finding placed in a disprove prompt stops the call; one of the four answers or a safety tag placed in a disprove prompt stops the call; a `kept` answer without a wrong result becomes `unproven`; a disprove reply that leaves out a sent finding, or rules on one that was not sent, is unparseable.
<!-- Source: Base (original), Deliverable 1, Change #1, Change #16 and Change #17, Disposition: modified, Decision basis: debate points A-002, C-007 and C-008 -->

**Deliverable 4: scorer, labels, pass rule and result writer.**
- Delivers: the "caught" test with its program part and its label part, lines 1 to 6 of the pass rule, checks R1 to R4, the B-today and find-only numbers, and the result file from repeat rows and labels (FR-29, FR-30, NFR-05).
- Accepted when: every row of section 5.3 that the scorer can decide is a test; two runs give identical bytes; a sample result holds every item of FR-29 and shows all five computations.
- Failing first, for the base rule: a finding in the right file at the wrong line is not a catch; one at the right line in the wrong file is not a catch; `FA = 0` and `FB = 0` with equal catches is FAIL; exactly 1.5 times the tokens passes and one token more fails; a fourth left-out case is FAIL; one failed check record is FAIL "integrity"; rows without a passing check record for the moment after the last call give no verdict.
- Failing first, for labels and lines 5 and 6: a finding in the right place labelled "no" or "unsure" is not a catch; a missing label gives no verdict; one confirmed dismissed security finding is FAIL "protection"; `CB = 0` with `FA = 2` and `FB = 0` is FAIL "no signal".
- Failing first, for the robustness checks: two clean cases that arm A loses to unparseable replies cannot carry a PASS (R1); a left-out security case that arm A caught twice and arm B missed twice turns a PASS into a FAIL (R2); so does one that arm A caught 3 times while arm B had two own failures and one gateway fault (R2); a PASS that depends on a confirmed defective clean case becomes a FAIL (R3); a study with `FA = 3` and `FB = 1` where one arm A block comes only from its own unparseable replies and another is on a confirmed defective clean case passes R1 and R3 alone and is FAIL under R4; a left-out security case on which arm A had two own failures and one gateway fault, and arm B caught nothing, passes R2 alone and is FAIL under R4; `TA` = 1000, `TB` = 1400, 40 re-ask tokens of arm A outside the defective case, and one confirmed defective clean case with 100 tokens of arm A and 50 of arm B: line 3 is met in the main computation, R1, R2 and R3, and not met in R4.
<!-- Source: Base (original), Deliverable 2, Change #7, Change #10, Change #11, Change #12, Change #13 and Change #16, Disposition: modified, Decision basis: debate points C-006 and C-008, invariant probe INV-001 to INV-007 -->

**Deliverable 5: freeze, verify and launch marker.**
- Delivers: the freeze and verify commands and the marker file (FR-22, FR-23, FR-37, and the comparison used by FR-24).
- Accepted when: verify passes on an unchanged set of files; verify compares with the frozen hashes and not with the first load.
- Failing first: a freeze after a scored row is refused; a freeze under the same study name is refused when only a marker, or only a launch record, exists; one changed byte in a case, a prompt, the plan or the scorer is named by verify.
<!-- Source: Base (original), Deliverable 5, Change #14 and Change #16, Disposition: modified, Decision basis: debate points C-008 and C-013, invariant probe INV-009 -->

**Deliverable 6: the 3 pilot cases.**
- Delivers: one clean pilot case, one planted pilot case, one spare planted pilot case, and the named reader's rulings (FR-01, FR-08, FR-09, FR-33).
- Accepted when: the checker passes on the three cases; each is within the size cap, has a confirming ruling that records who or what made it, and holds no text that the existing secret patterns match; no protection signal of deliverable 3 matches the defect of either planted case.
- Failing first: a check that the three cases exist, with one clean and two planted. It fails while they are absent.
<!-- Source: Base (original), Deliverables 3 and 4, Change #3, Change #6 and Change #16, Disposition: modified, Decision basis: debate points C-005 and A-003, invariant probe INV-011 -->

**Deliverable 7: case batch 1.**
- Delivers: 10 scored cases (5 planted, of which 2 security or data loss, and 5 clean) and the named reader's rulings (FR-01 to FR-09, FR-32, FR-33).
- Accepted when: the checker passes on the saved files with no git object needed; every case is within the size cap, has a confirming ruling that records who or what made it, and holds no text that the existing secret patterns match; every replaced candidate has its reason in the case list.
- Failing first: a check that the batch holds 10 cases with this split. It fails while the cases are absent.
<!-- Source: Base (original), Deliverables 3 and 4, with Variant 2 (sonnet:refactorer), D3, Change #3, Change #4 and Change #16, Disposition: modified, Decision basis: debate points C-004 and C-008 -->

**Deliverable 8: case batch 2.**
- Delivers: 10 more scored cases with the same split as batch 1 (5 planted, of which 2 security or data loss, and 5 clean) and the rulings.
- Accepted when: every check of deliverable 7 passes on this batch, and no finished task appears in two batches.
- Failing first: the same check of number and split as in deliverable 7, for this batch.
<!-- Source: Base (original), Deliverables 3 and 4, with Variant 2 (sonnet:refactorer), D4, Change #4 and Change #16, Disposition: modified, Decision basis: debate points C-004 and C-008 -->

**Deliverable 9: case batch 3.**
- Delivers: the last 10 scored cases (5 planted, of which 1 security or data loss, and 5 clean) and the rulings.
- Accepted when: every check of deliverable 7 passes on this batch. When the last of deliverables 6 to 9 lands, whichever it is, the checker also passes on the full set of 33, and the five security or data-loss cases meet FR-07.
- Failing first: the same check of number and split as in deliverable 7, for this batch, and the full-set check of FR-01.
<!-- Source: Base (original), Deliverable 4, with Variant 2 (sonnet:refactorer), D5, Change #4, Change #6 and Change #16, Disposition: modified, Decision basis: debate points C-004 and C-008 -->

**Deliverable 10: runner.**
- Delivers: the pilot and scored-run commands, resume after a stop, token counting, reply identifiers, failure classes, the size-report program, the check records and the label sheet (FR-14, FR-20, FR-24 to FR-28, FR-34 to FR-36, FR-38, FR-39, NFR-06).
- Accepted when: a full run over a tiny made-up case set with a fake model goes from freeze to PASS, and another to FAIL, without any network use; the call count, the worst case of 1,620 attempts and the forecast are printed before the first call; the label sheet shows no arm, safety tag or disprove outcome.
- Failing first, for calls and counts: a call with 2 plain and 5,000 cached input tokens counts 5,002; a call with a missing counter is unknown, not zero; a call served by another model is invalid; a call whose reply identifier already appears in the study is invalid; a label sheet entry without the diff, or a catch entry without the wrong result, is refused; a pilot whose repeated prompt returns the same identifier twice stops.
- Failing first, for stops and failures: a scored run without a freeze, or without a committed marker that matches it, is refused; a file changed between two scored calls ends the study with FAIL "integrity"; a stopped run continues without repeating a finished call; a second case is never started while a call of the first is in flight; a call past the time limit has exactly one attempt and is the arm's own failure, and a rate limit is an outside fault.
<!-- Source: Base (original), Deliverable 5, Change #5, Change #7, Change #9, Change #14, Change #15 and Change #16, Disposition: modified, Decision basis: debate points A-001, C-002, C-003, C-008 and C-013, invariant probe INV-008 and INV-010 -->

**Deliverable 11: pilot, analysis plan, freeze and marker.**
- Delivers: the size report on all 30 cases, the pilot report, the analysis plan (method, limits, left-out rules, outside faults, call time limit, reader's questions, exact pass rule, worst-case attempts, model and effort), the freeze file and the marker.
- Accepted when: at least 90 percent of pilot replies parsed at the first try; the forecast for the scored run is written down and is not above 1.5 times the tokens; the plan quotes the owner's words choosing the model and names arm B "find with today's four questions, then disprove"; verify passes on the committed freeze, and the marker matches it.
- Failing first: a check that the plan names one model and one effort, that the model is not GLM 5.4, that the plan's pass-rule numbers equal those the scorer reads, and that the plan's model equals no model recorded as the maker of a case ruling (if it does, another reader confirms those cases before the freeze), and, when the tested model is large, that no case ruling was made by another large model unless the owner's words allow it. It fails before the plan exists.
- Allowed changes after the pilot: fix the reply reader, shorten the disprove prompt, or narrow the word list when more than half of the pilot findings were protected. After any change the pilot is run once more. If the second pilot still misses the parse check, the work stops and the coordinator is told. If its forecast is still above 1.5, the work stops and the owner is asked through the coordinator.
<!-- Source: Base (original), Deliverable 6, Change #1, Change #6, Change #9, Change #14, Change #15 and Change #16, Disposition: modified (90 percent parse check and word-list narrowing: preserved-exact), Decision basis: debate points C-005, C-008 and C-015 -->

**Deliverable 12: scored run, labels and result.**
- Delivers: the repeat rows, the check records, the committed labels, the answered label sheet entries (claim, place and proposed fix per entry, committed beside the labels after the secret-pattern check, or kept out of version control and listed with their sha256 when over 1,000 lines), the result file ending in `PASS` or `FAIL`, and the list of files kept out of git with their sha256.
- Accepted when: verify passes after the last call, or the result ends in FAIL "integrity"; the labels were committed before the scorer printed any count; running the scorer again on the committed rows, check records and labels gives the same result file; the result lists all markers; the changed-file check of NFR-01 is clean.
- Failing first: a check that the result file exists, ends in one of the two words, matches a fresh scorer run and carries the frozen root hash. It fails before the run.
<!-- Source: Base (original), Deliverable 7, Change #10, Change #14 and Change #16, Disposition: modified, Decision basis: debate points C-008 and C-013, invariant probe INV-004 and INV-009 -->

**Issue criteria mapped to deliverables**

| Issue criterion | Owner | Also supported by |
|---|---|---|
| REQ-1671001 (hashed before the first scored run, still matching after the last) | 11 | 5 builds the check; 12 shows the match after the last call |
| REQ-1671002 (result file with every number, spread, tokens, time, failed runs) | 12 | 4 builds the writer; 10 records the numbers |
| REQ-1671003 (one word at the end, nothing live changed) | 12 | 4 computes the word; NFR-01 applies to every pull request |
| REQ-1671004 (every pass-rule line measured and reported) | 12 | 4 builds and tests the report of each line |
| REQ-1671005 (the runner's own tests pass) | 10 | Every deliverable adds tests and keeps the command green |

<!-- Source: Base (original), Section 6 criteria map, Change #16, Disposition: modified, Decision basis: debate point C-008 -->

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Arm B misses the token limit because each call has a fixed cost and arm B makes two | High | Medium: a FAIL that says little about quality | The pilot measures the fixed cost; only cited hunks are sent; the work stops before the freeze when the forecast stays above 1.5; all other lines are still reported <!-- Source: Base (original), Risk 1, Change #6, Disposition: modified, Decision basis: debate point C-015 --> |
| Planted defects are easier than real ones, so arm A catches nearly all and 1a cannot be met | Medium | High: no visible difference | Defects vary in kind and pass a syntax check; the result states when 1a was out of reach <!-- Source: Base (original), Risk 2, Disposition: preserved-exact --> |
| Too few candidates are within the size cap and readable from the diff alone | Medium | Medium: deliverables 6 to 9 slow down | The cap is 130 lines and 24 KB; a batch may be split over another pull request; the case count stays at 30 <!-- Source: Base (original), Risk 3, Change #2 and Change #4, Disposition: modified, Decision basis: debate point C-004 --> |
| Too few candidates remain when each package gives only one case (71 candidates in 48 packages were measured, and 33 cases are needed) | Medium | Medium: the draw runs out of spares | A second case from a package is allowed once the spares run out, and the case list records why <!-- Source: Variant 2 (sonnet:refactorer), Decision 2 → Target section 7, Change #2, Disposition: added, Decision basis: debate point C-009 --> |
| No independent reader is found, or the labelling after the run takes long | Medium | High: case work is blocked, or there is no verdict yet | The coordinator names the reader before case work; a fresh model session may serve; identical findings share one label; the work is blocked, never skipped <!-- Source: Debate point A-003 and Round 2.5 probe INV-004 → Target section 7, Change #3, Change #7 and Change #11, Disposition: added, Decision basis: debate point A-003 --> |
| A clean case holds a real unknown defect | Medium | Medium: a true finding counts as a false block | The second reader confirms every clean case; every block on a clean case is labelled (FR-36); check R3 removes confirmed defective cases; such a case is named in the result <!-- Source: Base (original), Risk 4, Change #11 and Change #12, Disposition: modified, Decision basis: invariant probe INV-002 --> |
| Recorded dissent: one of the three debate advocates held that a confirmed defective clean case should fail the study outright, because removing it does not repair a wrong answer record | Medium | Medium: a PASS could stand on a case set with a known fault | The majority rule is check R3: PASS must hold with and without the case. The result names every such case, so the owner can weigh the dissent <!-- Source: Variant 3 (haiku:qa), Risks row 3 → Target section 7, Change #12, Disposition: added, Decision basis: majority sub-point of the debate --> |
| The word list protects most findings, so the disprove step is hardly tested | Medium | Medium | The pilot reports the protected share; the list may be narrowed once before the freeze <!-- Source: Base (original), Risk 5, Disposition: preserved-exact --> |
| The disprove step dismisses a real security finding that no signal matched | Low | High | Line 5 of the pass rule fails the study on one confirmed dismissal; line 2 catches it when arm A found the defect; every such escape is listed <!-- Source: Base (original), Risk 6, Change #13, Disposition: modified, Decision basis: invariant probe INV-006 --> |
| The program misreads replies that the live reviewer flow would accept | Medium | High: one arm is penalised for format | Tolerant reader; the pilot's parse check; check R1; every parse failure is listed per arm <!-- Source: Base (original), Risk 7, Change #12, Disposition: modified, Decision basis: invariant probe INV-001 --> |
| 30 cases are too few to prove a small effect | High | Low: it is known in advance | The thresholds ask for a large effect; the result calls itself evidence, not proof <!-- Source: Base (original), Risk 8, Disposition: preserved-exact --> |
| Imported code changes between freeze and run | Low | Medium: the freeze must be redone, or the calls rerun | The run uses the frozen commit; verify names the changed file <!-- Source: Base (original), Risk 9, Disposition: preserved-exact --> |
| Saved case text holds a secret | Low | High | The checker applies the existing secret patterns to every case; a match means the case is replaced <!-- Source: Base (original), Risk 10, Disposition: preserved-exact --> |

## 8. Boundary conditions for the review logic

- Several findings on the same defect count as one catch, and any number of blocking findings count as one block.
- A finding that cites a file outside the diff cannot be a catch. It can still block a clean case when its anchor passes, for example through a quoted constraint.
- A finding that cites a changed file but a line that is not shown gets all hunks of that file in the disprove input. A finding with no usable place gets the criteria text only.
- Deleted lines are shown without a number. The program never guesses a line number that a reply did not give.
- When the find step reports nothing in its fixed "no findings" form, arm B does not block, and the repeat is valid.
- Text inside a case is data. A saved change that contains instructions to a reviewer is not used as a case.

<!-- Source: Base (original), Section 8, all six rules, Disposition: preserved-exact -->

## 9. Out of scope

- Any change to an installed command, skill, agent or hook, and any adoption after a PASS. The owner decides that separately.
- Changing how severe a finding counts in the live workflow.
- Giving reviewers repository tools, testing later review rounds, or measuring how well fixes work.
- Comparing models, or using more than one model in the scored run.
- Moving any review onto the shared review engine (issues 1040 and 1115), building the run recorder (issue 1666), or testing a whole unattended job (issue 1667).
- The three smaller ideas named in the issue (earlier rulings for later rounds, old problems in `/sc:pr-submit`, review rules from the base branch).
- A reusable evaluation framework. The separation in NFR-07 is the only provision for later experiments.

<!-- Source: Base (original), Section 9, Disposition: preserved-exact -->
