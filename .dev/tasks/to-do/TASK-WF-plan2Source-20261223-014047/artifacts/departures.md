# Departures from the plan authorized by the coordinator

## Task 9: tools of a `decide` arm session

The task allows `Agent`, `Read`, `Grep`, `Glob` and Bash limited to `superclaude review decide`.
The session also gets `Skill`, `Write` limited to its own out folder, and `Bash(test *)`.

Authorized by the coordinator, chat, 2026-12-23, on question q-e7cdb9, verbatim:

> Coordinator decision on q-e7cdb9 (mine: the skill cannot run without them and the limits stay):
> 'Accept'. Skill, Write limited to the session's own out folder, and Bash(test *) stay; the
> answer-key deny rules and the deny on 'superclaude review decide eval' stay above them. Record it
> as a departure from the plan authorized by the coordinator, and make the free tests prove three
> things with the real settings file: a Write outside the out folder is refused, a Read of an
> answer-key path is refused, and a compound command that starts with test (for example
> 'test -f x; cat <key path>') is refused. If the last one is not refused, narrow the rule before
> you go on. All of this is fixed before the freeze. Continue.

### What the proof found, and the change it forced

- A Read of an answer-key path and `test -f x; cat <key path>` were refused. No rule was narrowed.
- A Write outside the out folder was refused only until the skill loaded. The skill's frontmatter
  line `allowed-tools: Read, Write, Agent, ...` grants `Write` anywhere on top of the settings file.
- The arm now removes the `allowed-tools` line from its private copy of the skill and the command
  (`decide_arm.build_profile`). The shipped files and the frozen hashes are unchanged, and the line
  only grants permission, so the model sees the same instructions and tools.

- A permission rule does not bind a file that an allowed program opens itself: the ledger command
  `superclaude review decide models-ledger finish --output <key>` would copy an answer key into the
  run folder. The arm now puts its own `superclaude` launcher first on the session's `PATH`, which
  refuses such a file inside the program (`decide_arm.guarded_cli`), and allows only the `decide`
  subcommands the arm's depth needs. The launcher's refusals are checked without the `claude`
  command in `tests/review/decide/test_decide_arm.py`, so CI runs them.

Proof: `tests/review/decide/test_decide_permissions.py`, run with and without the skill loaded. It
runs the installed `claude` command against a local stub (no model call) and is skipped in CI,
where no `claude` command is installed.

## Order of tasks: 15 to 28 before Task 11 finishes

Authorized by the coordinator, chat, 2026-12-23, answer to q-471a2c, verbatim:

> Start is approved in principle, but it cannot run yet: resolve_upstream refuses our gateway
> address with E-UPSTREAM-CLEARTEXT (it is http on the internal network). Do not work around that
> check, and do not point the run at the local shim. The owner has the question whether our evals
> may use that connection. Meanwhile take 'Build ahead': build the 12 later tasks that need no live
> run (15 to 20, 22, 23, 25 to 28); that change of order is authorized by me, record it.

Task 11 stays started and unfinished: its script is `artifacts/lr6_probe.py`; no live call was made.

The branch was moved to `origin/integration` 2c5b87743 by the coordinator (tier file with the 5.6
models, pull request 1654). Followed by: the Sonnet seat file renamed to
`decide-seat-claude-sonnet-5-6`, `golden-resolution.json` regenerated, and the tests take the Opus
model from the tier file.

## Task 16: second acceptance criterion changed by the coordinator (2026-12-23)

The fifth attempt failed and the ladder halted (`T16: halt review=5 reason=ladder-end`). The
coordinator then changed the approach. Authorized by the coordinator, 2026-12-23, quoted:

> Coordinator answer to q-ee8d16: neither accept-with-gaps nor stop. This is a change of approach, not an acceptance, and it is mine to make because I approved this plan: drop the word check, as your own 'No' option suggests. A list of words cannot decide whether a sentence counts votes, and refusing the owner's own question is the worse error. T16.AC2 is met by structure instead: (1) the judge's recorded reason can only name the four fixed criteria (it already does); (2) the text the module itself writes into a brief never holds a number of advocates, a tally or who picked what, tested on the generated briefs for 2, 3 and all-agree cases with neutral input; (3) the judge brief says, before any output is attached, that how many advocates agree is not evidence and must not be a reason; (4) a question or an advocate's text is passed on unchanged and is never refused for its wording. Rewrite the named test for (1) to (3), delete the word list and its tests, and record the changed criterion with this text as authorized by the coordinator, 2026-12-23. Residual risk for the final report: an advocate may still mention agreement in prose; measure it in the later study by counting such sentences in the saved outputs. Reopen Task 16 with this brief as a new round, review it once against the changed criterion, then go on with Task 17. If the retry protocol itself refuses a new round after its last step, say exactly which rule and stop.

The changed T16.AC2 is points (1) to (4) above, plus the unchanged second half of the old
criterion: a combined option is accepted only as a new option with its own id. The plan file keeps
the old wording, because a change to it after the first start line stops the run (`E-PLAN-CHANGED`).
This is not a Ruling: no gap is accepted, and Task 16 is reviewed against the changed criterion.

How it was run: the ladder allows no sixth attempt (`refs/retry.md`, attempt ladder), and after a
halt a task gets only Ruling lines and operator-review records (`refs/ledger.md`, "Retry and halt
records"). The review of the changed tree is therefore the one operator review of resume row H.

For the final report: an advocate may still mention agreement in prose. The later study counts such
sentences in the saved outputs.

## Task 16: which advocate's notes the judge sees (coordinator, 2026-12-23)

Authorized by the coordinator, 2026-12-23, quoted:

> Coordinator decision on q-829ada: 'One advocate's notes', with one addition so nothing of substance is lost: the evidence references of all advocates of that option are merged into one list without duplicates, in a fixed order, and shown with the chosen notes. Which advocate's notes are shown follows from the text alone, never from the seat, so the same input always gives the same brief. Keep the notes that are not shown in the saved run files, with a line in the run record that says so. Test: the brief for an option proposed by one, two and three advocates with the same notes is identical. Then the one review, and Task 17 if it passes.

Then, the same day, quoted:

> Coordinator, three small additions for Task 16: (a) correction to my test: give each advocate of the same option different cost wording and check that the brief for one, two or three supporters has the same shape (one cost line, one set of notes); identical input text hides the leak. (b) F6.2: a malformed judge reply must give the named error, not a raw Python error; fix it here. (c) F6.3, the 'do nothing' and 'ask the owner' options on every open card, belongs to Task 18: carry it there.

New file names, to be reused by the later run assembly: `debate-unshown-notes.json` holds the
notes the judge was not shown, and `run-record.jsonl` (one JSON object per line) is the run record
that says so. Both sit in the run's output folder. No run record existed before this task, so
Task 19 keeps this one or moves the line into its own.

## Carried to Task 18 (from the Task 16 review, finding F6.3)

The design asks for "do nothing" and "ask the owner" on every open card, each with its best
benefit and why it loses; the judge brief does not ask for this. The same finding notes that the
design wants at least one tested change per card (`decide-spec.md:318`), while a card with nothing
to vary now passes with none.

## Leave to repeat a review over untrue wording (coordinator, 2026-12-23)

Authorized by the coordinator, 2026-12-23, quoted:

> Coordinator decision on q-81723f: 'Fix and review, with leave to repeat': correct both sentences, one review; up to two more rounds without asking while a review finds only untrue wording and nothing wrong in behaviour. The same leave holds for the later tasks of this plan. Then Task 17.

## Open coverage gap from the Task 16 review (finding F8.3), no task owns it

The design (`decide-spec.md:273`) says every workable option needs a named defender, and the judge
gives an undefended one to an advocate before comparing. Neither the judge brief nor the debate
module does this, Task 16's text does not list it, and no later task of the plan names it. The
coordinator decides which task takes it.

## Fix rounds after a stop, and the wider leave (coordinator, 2026-12-23)

Authorized by the coordinator, 2026-12-23, quoted:

> Coordinator decision on q-25fd24: 'Fix both', one review, then Task 17. Wider leave for the rest of this plan, so you need not stop for each: when a review after a stop finds a defect whose fix is small (about 20 lines, no new behaviour beyond the task's criteria, no weaker test), fix it and review again, up to three such rounds per task, and list them in the ledger. Stop and ask when the same defect comes back, when a fix would change a criterion, a permission or a frozen eval file, or after the third round.

The rounds are listed here and not as lines of `progress.md`: the archive helper refuses a ledger
line it does not know (`E-ARCHIVE-LEDGER`). The ledger itself shows each round as a `blocked` and
`halt` pair, or a `complete` line.

### Rounds

- Task 16, ordered fix (not counted against the leave): F8.1 (the judge was not told that
  `premises` names dependency ids and is never empty) and F8.2 (the judge brief showed other
  questions' options). Same defect form, fixed with it: the `reason` wording, the meaning of
  `alternate_winner`, `trigger` and `resolver`, and that advocate lists hold plain text.

## Carried to Task 19 (from Task 17)

The claim check refuses a verifier unless `run-record.jsonl` in the run folder names the context of
every earlier stage, one `{"stage", "context"}` line each (any stage name but `verify`). Nothing writes those lines yet. The run assembly of Task 19 must write them.

## Task 17: one claim per sentence (coordinator, 2026-12-23)

Authorized by the coordinator, 2026-12-23, quoted:

> Coordinator, answer to q-7e2399 (issue 917, Task 17): one claim per sentence. Four conditions, so that complete checking (REQ-917004 and spec section 7, Coverage) stays true: (1) Nothing is lost: a test shows that for every card text field the claim texts joined together give back the whole field, whatever the sentence splitter does with '3.5', 'e.g.' or a file path; a field that is not prose (a list item, a label, a quotation) is one claim per value. (2) A sentence with several facts is not passed on one of them: the verifier's result row lists each item it checked in that sentence, and the row is 'supported' only when every one is supported; one contradicted item makes the row contradicted, one unchecked item makes it unverified. Put this in verifier.md and test the script side: a row without its list of checked items is refused. (3) Label claims carry the premise they belong to (id and words), and each saved source copy carries the id of its evidence entry, as finding F5.1 asks. (4) Change spec section 7, item 1 of the full claim inventory, and any count sentence that depends on it, with the mark [rev 2026-12-23] and one line of reason; the card's counts of extracted and added claims stay. Then one full review. If it passes, start Task 18; the wider leave for small faults applies. If it finds another fault that blocks and comes from the extraction itself, stop and ask me.

This replaces the item-by-item extraction the plan text of Task 17 names. The three acceptance
criteria are unchanged. The review runs as an operator review after the halt, with no new retry line.

## Carried to Task 18 (from Task 17): how a card pairs labels with premises

`authority_labels[i]` labels `premise_ids[i]`. The premise's words are in the card's `premises`
(`{"id", "text"}`) or in the evidence entry with that id. The claim check refuses a card whose label
has no premise with words, so the card template and gate of Task 18 must give one.

Addition by the coordinator, the same day, quoted:

> Coordinator, addition to my answer on q-7e2399 (Task 17): (5) a quotation that runs over two or more sentences stays one claim; (6) very short pieces, and sentences in titles and questions that state a fact or a reference, get a row too, and a split after 'no.', 'vs.' or 'e.g.' must not leave a piece without a row (the joined-text test of condition 1 should cover these cases).

## Task 17: quoted fields stay whole (coordinator, 2026-12-23)

Authorized by the coordinator, 2026-12-23, quoted:

> Coordinator, answer to q-774a03 (Task 17): yes, keep any card field that holds a double quote mark (straight or curly) as one whole claim, with no quote matching at all. Fix the other two as the review says: (a) no 'UNVERIFIED:' prefix on a field with fixed words (class, confidence_level); keep the value and record the claim in the unverified list of checks.json, and a premise label becomes 'Unverified'; test that the card still passes the shared format rules after the rewrite. (b) verifier.md: a claim that states no fact gets one item that says 'states no fact' with status supported, so the reason stays readable; it may be used only for a question, a title or a fragment without any number, name, reference or statement. Add the two quote cases of finding F5.5 as tests. Accept that an unverified item in a quoted field marks the whole field unverified: that is the safe side. Then one review; if it passes, start Task 18. Fallback, already approved so you need not ask: if that review again finds a blocking fault in how text is split, drop sentence splitting completely (one claim per card field, same list of checked items), update the section 7 sentence, and run one more review.

Addition by the coordinator, the same day, quoted:

> Coordinator, two small additions to q-774a03: spec section 7 names the quoted-field exception to one claim per sentence, and checks.json lists which items of an unverified claim were not settled, so a reader sees which part failed.

## Task 17: patch and guard, the list turned around (coordinator, 2026-12-23)

Authorized by the coordinator, 2026-12-23, quoted:

> Coordinator, answer to q-088494 (Task 17): patch and guard, with the list turned around. The marking fails again and again because it names the fields it must NOT touch. Name the fields it MAY touch instead: one constant with the prose fields of the card (from the card table in spec section 2 and what debate.py and sensitivity.py write); only those get the 'UNVERIFIED:' text, a label becomes 'Unverified', and every other field keeps its value, with its claim listed in checks.json as unverified. So a forgotten field can never break a card. Extraction stays wide, but flips[].alternate_winner and flips[].premises give no claim (F5.8), and the card's own premises text still does; flips[].reason stays a claim that is never rewritten (F5.7). Tests: a flips row with all three values, and a made-up unknown field that is listed but not rewritten. The specification sentence stays, with a [rev 2026-12-23] note that fields with fixed words or ids are listed in checks.json and not rewritten, and the card shows the downgrade through its unknowns. Then one review. Task 18 gets two tests, written in its notes now: every prose field of the card template is in that constant, and a card with every claim marked unverified still passes the card format check. This is still inside my leave: for a further blocking fault in the marking, fix it and review once more without asking; stop only if that also fails.

## Carried to Task 18 (from Task 17): two tests and the unknowns

- Test: every prose field of the card template is in `claims.PROSE_FIELDS`.
- Test: a card with every claim marked unverified still passes the card format check.
- Nothing in Task 17 writes into the card's `unknowns`. The card stage of Task 18 must show each
  claim that `checks.json` lists as unverified and the script did not rewrite there.

Addition by the coordinator, the same day, quoted:

> Coordinator, addition to q-088494: write into the Task 18 notes that its two tests walk the real card template (no hand-made field list), and that the card gate refuses a card with a fixed-word value outside the allowed words or an option or premise id that does not exist.

So for Task 18:

- Both tests above walk the real card template (`templates/card.json`), with no hand-made field
  list.
- The card gate refuses a card with a fixed-word value outside the allowed words, or an option id
  or premise id that does not exist.

## Carried to Task 18 (from the last Task 17 review)

- The answer-line check accepts a leading `UNVERIFIED: ` mark.
- Sub-fields of `effects`, `glossary` and `dependencies` that hold prose go into `claims.PROSE_FIELDS`.
- If the card keeps `comparison[].option`, `options[].combines` or `reason[].over`, those ids give no claim.
- Spec proposed-layout row for `refs/rubric.md`: drop "and the verifier brief".

## Task 18: what the card holds beyond the spec's field table

- `premises` (`id`, `text`, `label`): Task 17 requires the words of each labelled premise.
- `options[].kind`: the gate has to find "do nothing" and "ask the owner" without reading names.
- `length_reason` (optional) and the `none: <reason>` form. Spec sections 2 and 11 carry the mark.
- `claims.py` changed with the card: the two new prose fields, no claim from `beats_each_rival[].over`
  or `options[].kind`, one shared `send_back` for the three checks that use a repair, and
  `checks.json` lists the unverified values it did not rewrite (`unmarked`), which the rendered
  unknowns show.
- The script catches joined answer lines by their joining words only (`;`, "and also", "as well as",
  "and then", two "Answer" parts). The blind read judges the meaning.
- A failed script gate and a failed blind read use the same two repairs as a contradicted claim.

## Carried to Task 19 (from Task 18)

- Order per card: `claims`, `pack` (script gate), `render`, blind read, `blind-score`, `pack`.
- `refs/stages.md` has no rows for `pack`, `render` and the blind read yet.
- `render` writes two files per card: `reader/<id>.md` (the card alone, the blind reader's input) and
  `views/<id>.md` (what a person sees, with a "not passed" banner). Task 19 gives the reader the
  first and shows the second.
- Owner wording (third attempt, chosen advice `retries/T18/advice-3-b.md`): authored text never
  speaks for the owner. Any mention of the owner or of an assent is refused outside a few fixed
  forms, premise rows included, and the view prints the evidence quotation beside an owner-labelled
  premise. Some harmless sentences about the owner are refused and use a repair.
- Fourth attempt (chosen advice `retries/T18/advice-4-a.md`), replacing the allowed phrases of the
  third: card text never names the owner and never uses a word of assent, with no exempt sentence;
  only complete values pass (`Ask the owner`, `The owner`). The strict list also refuses harmless
  sentences ("This must be decided by Monday.") and an original question that uses a listed word
  has to be reworded. A paraphrase with none of the words passes the script; the grader rule in
  `rubric.md` is the check.

## Task 18: a wording fix under the coordinator's leave, instead of a fifth attempt

The re-review of the fourth attempt's repair found one blocking fault, in one sentence of the
specification, and nothing wrong in behaviour (`retries/T18/review-4.md`, F4.4). The ladder's own
next step would undo everything and build a fifth time. Used instead, the coordinator's words of
q-81723f (2026-12-23): "up to two more rounds without asking while a review finds only untrue
wording and nothing wrong in behaviour. The same leave holds for the later tasks of this plan."
Round 1: the sentence is corrected and reviewed once.

Confirmed the same day in the session's question box, by the coordinator, not by the owner. Question: "Task 18's last review found one
untrue sentence in the specification and nothing wrong in behaviour. I applied your 'fix and
review' wording leave instead of the retry rules' fifth rebuild. Is that right?" Answer: "Yes, keep
it (Recommended)".

The coordinator, the same day, quoted:

> Coordinator, issue 917: the choice 1 in your menu (keep the corrected sentence, one review) came from me, the coordinator, not from the owner; record it that way. The unbuilt rule you found in the specification (a confidence number must be labelled uncalibrated, and a bare percentage as confidence fails) is a stated rule, so it is not a follow-up: build it in the card check right after Task 18 passes, as a small addition to Task 18 with its own test and one short review. It covers only a percentage used as confidence, not a percentage in an ordinary fact.

## Task 18 addition: the confidence percentage rule (spec section 2)

Built in `cards.py` with its own tests, as the coordinator directed. First short review: FAIL, two
blocking faults (a figure such as "Moderate, 70%." passed; "likely" anywhere in a sentence refused a
price rise). Both fixed; a second short review follows. A percentage is confidence when "sure",
"confident", "certain" or "confidence" sits next to it, in the recommendation's fields also "likely",
"chance" or "probability" next to it, or when a confidence or doubt sentence is only the figure and
filler words. Known gaps: "This is 80% likely to be right." outside the recommendation passes.

Carried to Task 19: the card writer's brief states this rule, so a writer does not learn it from a
refusal.

Second short review of the addition: FAIL. The price-rise fault is resolved; the first fault is still
open: "Confidence: about 70%.", "My confidence is moderate (70%)." and "Moderate, 70%; the
strongest rival is leaving it bare." pass. The same fault came back, so the session stopped and
asked, per the coordinator's words of q-25fd24: "Stop and ask when the same defect comes back".

Coordinator's answer to q-23336f, the same day, quoted:

> Coordinator, answer to q-23336f (issue 917, Task 18 addition): every figure there. In the two fields that hold the confidence and the doubt, every percentage must be called uncalibrated, with no word matching. My earlier words about ordinary facts were mine, and I change them for these two fields only: an ordinary fact with a percentage belongs in another field of the card, and the refusal message says exactly that ('call it uncalibrated, or move the fact to the evidence field'). In every other field the script checks nothing about confidence figures, and the grader gets the one instruction to fail an unlabelled confidence figure there. Remove the word patterns this makes unnecessary, state the rule in the spec with [rev 2026-12-23], one review, then Task 19.

This replaces the description of the rule above. "Called uncalibrated" is read as: the sentence that
holds the percentage says the word. The card has no field named "evidence"; the message uses the
coordinator's words as given.

Correction by the coordinator, the same day, quoted:

> Coordinator, correction to q-23336f (Task 18): the grader's instruction covers every field, the two confidence fields too, and every figure given as confidence, not only a percentage ('nine in ten', '0.9 sure'), because the script sees only '%', 'percent' and 'per cent'. State the rule also in the instructions of the agent that writes the card, so a card does not lose a repair on it, and say there that a checked fact moves to the evidence field and is never called uncalibrated just to pass.

The agent that writes the card is the judge (spec section 6: it "writes draft cards"), so the rule is
in the shared part of `refs/roles/judge.md`. The card has no field named "evidence": the judge is
told it is the text of a premise that has an evidence entry. The coordinator may name another.

The review of this addition: PASS, three notes. The first was taken after the review and was not
reviewed again: the judge's instruction now says the fact moves from the two confidence fields
only, and never into a premise labelled as the owner's. The second stays open: the sentence splitter
cuts "Uncalibrated, approx. 70%." after "approx.", so a labelled figure is refused, and it does not
cut after "uncalibrated.)", so the next sentence passes the script.

Carried to Task 19: the card-writing step holds the shared part of `refs/roles/judge.md` (above
"## Comparison"), or the writer never sees the confidence rule.

Answer by the coordinator, the same day, quoted:

> Coordinator, issue 917: your reading is right: the wording of an assumption that cites a saved source. My words named a field that does not exist, so change the refusal message to say that too, in the same words as the card writer's instructions. Your last reply stopped on an API error: read the result of the running review from disk, start it again if it is missing, and go on to Task 19 if it passes.

The review had finished before the error: PASS. Both now say: "move the fact to the text of a premise that cites a saved source and does not carry one of the first three labels". "Not the
owner's" is written as "the first three labels", because a message that says "owner" is removed from
the pages by the card check itself; the judge's instructions name the three labels after it. Made
after Task 19's start snapshot, so Task 19's diff carries it.

## Task 19: choices the plan and spec did not settle

- An option the pipeline added is reported by its own id on an `ok` row (corrected after review
  F2.8); a card that is not OPEN has a null pick.
- `AWAITING_OWNER`: the request's reply route is `dispatch-reply` or `person-only` and an OPEN card
  has no recorded answer.
- Default call cap: 9 calls a decision, at least 45 (spec section 13 calls its figures a judgement).
- `answer` re-enters the answered cards and every card that depends on one through `edges.json`.
- Shared models are written as an `overlap` field on the call rows of `models.jsonl`: extra rows
  would break the eval, which reads every line as a call.
- New result field `independence`; `contract.py` takes rows built from cards (`graded`) and the
  awaiting-owner state.
- Task 19 fix pass: six of the review's seven findings fixed (`retries/T19/review-1.md`). F1.3 took a
  dated line in the spec folder's `contract.md` (a null pick on a card that is not OPEN). F1.2 (the
  plan reserves `contract.py` for Tasks 1 and 2) waits for the coordinator.

Coordinator's answer to q-d25386, 2026-12-23, quoted:

> Coordinator, answer to q-d25386 (issue 917, Task 19): keep the change in contract.py; one shared result writer is better than two. The approval covers Task 19 only. Conditions: (1) the writer applies its checks to rows of the full pipeline too: an 'ok' row without a pick is allowed only when its class is not OPEN or the request gave no options, and an unknown option is refused unless the pipeline added that option itself; check this against faults F1.3 and F1.4 of the same review. (2) The existing tests of v0 and the quick routes pass without being edited. (3) All other blocking faults of review 1 are fixed before the second review. (4) contract.py is final before the lock of study 2, because the eval's case reading imports it.

Departure authorized: Task 19 edits `contract.py`. Condition 4 stands for later tasks: no edit of
`contract.py` after the lock of study 2.

Coordinator's answer to q-c72c25, 2026-12-23, quoted:

> Coordinator, answer to q-c72c25 (issue 917, Task 19): fix it, with leave for later tasks. The fix: after the check that all cards are finished, finish moves an older result aside when a newer owner answer exists, for a waiting, partial and blocked result alike; the older file is kept under a dated name and never deleted; tests for each of the three, and for no new answer (still refused). One review. The leave: when a later task stops only because the attempt limit is used up, go on under the same conditions: about 20 lines, no behaviour beyond the task's requirements, no weaker test, at most three rounds per task. Ask me when the same fault comes back, when a fix touches a permission, a secret, an owner-approval rule or a file locked for the eval, or after the third round. Record each use in departures.md.

- Task 19: review finding F2.1 fixed after the budget halt, one operator review. Any older result is
  moved aside (a finished one too) as `result.<time>-<n>.json`; this also cures minor F2.2.
- Uses of the leave for later tasks are listed below this line.

Coordinator's answer to q-5df07b, 2026-12-23, quoted:

> Coordinator, answer to q-5df07b (issue 917, Task 19): fix, with the same leave for Task 19, and that leave holds for every later task too. One point on the second fault: a card for an open question keeps every option the caller gave under the caller's id; when the pipeline finds an option impossible, the card says so on that option and never drops it. In future asks please write 'Recommend: <option label> (Agent triage): <reason>', because without the authority word our Decide command cannot read the question.

- Use 1 of the leave (Task 19, round 1 of 3): findings F2.6 to F2.8. `pack` and `finish` refuse an
  open card that lacks an option the request gave; the judge brief and stage notes say so; the stage
  notes now run preflight before the first model call.
- Use 2 of the leave (Task 19, round 2 of 3): findings F2.9 and F2.10. The stage notes now close
  every reserved call (`models-ledger finish`) and give the card writer the request, the classes, the
  dependencies and the evidence.

## Task 20

- Spec section 12 item 10 also names a concurrent edit that survives and an overlapping edit that
  stops. Both belong to the separately authorized writer, which this plan does not build (`record-plan`
  writes a plan file only), so no test covers them.
- The exit-code test checks the result codes 0, 20, 21 and 22. Decide's step code 3 ("a card was
  sent back", plan Task 7) is also used by another tool; the test says so and does not fail on it.
- Review finding F2.11 (a dependent card gets an extra repair too) is open: the suite asserts only
  that a card with no link to the answer gets none.

Coordinator, 2026-12-23, after the Task 19 review, quoted:

> Coordinator, issue 917: fix the two gaps you recorded from the Task 19 review, after Task 20's review and under the same leave; they are small but not optional. (1) A replaced answer must not count: the recording plan accepts an edit only when it cites the owner's newest answer for that card, and refuses an older one by name. This is an owner-approval rule. (2) Only the card the answer names gets the extra repair, as the specification says; cards that depend on it are regenerated within their normal count. A test for each, one review for both. The two points about overlapping edits while recording are fine as recorded for the later GitHub-writing tool.

- Task 19 reopened with a new start line for these two fixes (findings F2.11 and F2.12, the latter an
  owner-approval rule, changed on the coordinator's order). This closes the Task 20 note about F2.11.

Coordinator's answer to q-52408a, 2026-12-23, quoted:

> Coordinator, answer to q-52408a (issue 917, Task 20): list, and stop on a set limit. Timeout: (1) the stop sits where every model call is reserved, next to the call cap, so it cannot be skipped. (2) The 120 seconds stay only the mark for moving to the background; with no limit in the request the run state and the result say 'stage limit: none set', never 120. (3) Cards not passed when the limit is reached become BLOCKED with the reason 'stage timed out' and the result is PARTIAL; calls already running are not killed, and the text says so. (4) Marking a stage as running again, or resuming, does not restart its clock. (5) Write down as open: the default limit comes from the 40-card trial run (owner, chat, 2026-11-27, question 13: 'yes'). Exit codes: each of the 19 entries has its meaning and is found by file and use, not by line number; an entry whose use is gone fails the test too. You may edit the finished tasks' files for this stop only, and run those tasks' tests again. One review, same leave for small faults.

- Open: the default stage limit. It comes from the 40-card trial run (owner, chat, 2026-11-27,
  question 13: "yes"). Until then a run has no limit unless its request sets `stage_timeout_s`.
- The stop edits files of finished tasks (`models.py`, `run.py`, `contract.py`, stage notes, both
  spec files), for this stop only.
- The clock adds up the time a stage is marked running, so waiting for the owner between two
  markings does not count. With a limit set, a call for a stage that is not marked running is
  refused; preflight test calls are not a stage and are exempt from that.
- The list holds 20 entries, not 19: the final scan also reads `exit()` calls and found one more
  (`10**20` in `cli/issue_watch/cycle.py`). A number returned by a file that never exits itself and
  used as an exit code by another file is still not seen.
- Use of the leave (Task 20, round 1 of 3), findings F3.1 to F3.3, new defects in the same exit-code
  check for the third time: the shell scan now reads `$#` and `:-21`, but still treats a `#` or `//`
  after a space as a comment even inside quotes (corrected after finding F4.2); scripts
  with no extension and `.js`/`.ts` files are scanned (one more list entry, 21 in all); the stage
  limit is documented as applying to the full pipeline only (quick and direct results carry no
  `stage_limit`).

Coordinator's answer to q-23f1ea, 2026-12-23, quoted:

> Coordinator, answer to q-23f1ea (issue 917, Task 20): accept with the gaps, not the full list. Reason: a list of every plain 20 would make unrelated changes in this repository fail a Decide test for a row limit or a size, for everyone and for good, while a count outside Decide found only such harmless numbers and no exit code. The check already catches the usual forms. To close it: (1) keep the check as it is now, with its list of known places. (2) Say in the test's own text, in spec section 12 item 12 with [rev 2026-12-23], and in the exit-code sentence of Task 20's third requirement what it catches and what it misses (a quoted text that hides the rest of the line, a value read as ${x-21}, process.exitCode, a calculated number), as a coordinator-approved change. (3) Correct the wrong sentence in departures.md (F4.2) and the stage-limit sentence in contract.md (F3.3), if that is still open. (4) No further review of the exit-code check; one short review of the text changes only. Then mark Task 20 complete, do the two Task 19 gaps, and go on to Task 22.

- Changed requirement, approved by the coordinator. The plan file is locked after the first task, so
  the new sentence is recorded here. T20.AC3 now reads: "The exit-code collision test lists the codes
  it checks and fails when a new tool uses 20, 21 or 22 for a different meaning in one of the usual
  forms, for example `sys.exit(21)`, `raise SystemExit(20)`, `exit_busy = 22`, `exit 21`,
  `exit "${1:-21}"` and `process.exit(21)`. It is not complete: other forms can pass, for example an
  exit after a quoted `#` on its line, `exit "${x-21}"`, `process.exitCode = 21;` and a calculated
  number."
- Findings F3.1, F4.1 and F4.3 are accepted as known gaps under this change. F3.3 was already
  resolved. The two Task 19 gaps the answer names were fixed and reviewed before it arrived.

Coordinator's answer to q-44d313, 2026-12-23, quoted:

> Coordinator, answer to q-44d313 (issue 917, Task 20): give examples only, no further review, mark Task 20 complete, then the two Task 19 gaps and Task 22. Standing leave from now on: when the only thing left is how a sentence describes something, and the behaviour is right, write the narrower sentence that claims only what you tested, record it, and go on without asking.

- Task 20: the three texts now give tested examples and say the check is not complete (finding F7.1).
  On the coordinator's order this last text change has no independent review; the examples were run
  against the check by the implementer. The task is recorded compliant on the last review, which
  found the three requirements met and F7.1 as its only blocking finding.
- The two Task 19 gaps the answer names were fixed, reviewed and recorded before it.

## Task 22: choices the plan did not settle

- `pick_option_id` and `state` are written as keys the ledger does not check: it already accepts an
  unknown key, and a test of an earlier issue pins the list of checked keys.
- `--timed-out` changes nothing when the folder holds a `result.json`; the result wins.
- A configuration name that starts with `quick` or `deep` gives that pipeline; any other, `standard`.
- An ask of category `owner-only` still defaults to `standard` in `build`; Task 23 tells the
  coordinator not to run Decide on it.
- Use of the leave (Task 22, round 1 of 3; stopped on the attempt limit), finding F2.1: `route` on a
  folder that already has a line writes nothing once the ask is closed.
- Task 22, finding F3.1, under the coordinator's standing leave on descriptions: the ledger document
  now says only that the drafted run folder is refused (`event_conflict`) and that a run at another
  depth can be answered with `--live`; a test shows both. The behaviour is as Task 22 requires
  (`build` refuses per depth). No further review of this sentence and its test.
- `refs/watch.md` still says `build` refuses a second run once a result is recorded; Task 23 changes it.

## Task 23

- The task words the single `deep` rerun inside the class H row. An H ask already runs at `deep`, so
  read literally it never fires. The text follows its origin (Track C merged requirements, class H:
  a low-confidence standard result makes an ask class H): a P or D ask whose READY `standard` result
  had low confidence gets one `deep` rerun.
- `refs/watch.md` puts the class rule before the `build` step, so class F and N never reach `build`.

## Task 25: choices the plan did not settle

- `shadow-record` also takes `--out-root`, because `build` does: without it a pair built elsewhere
  would read as never built.
- Refusal names the plan does not give: `bad_option`, `bad_login`, `unknown_worktree`, `symlink`.
- An ask with no run takes as `reason` the `build` refusal that stops it (`fewer_than_two_options`
  for a one-option fact), `owner_only` for class N, else `answered_before_build`.
- A run's `state` is the `state` of its `decided` line when it has one, so an EMPTY run with no model
  call stays EMPTY; a run with no result has no such key and reads `failed`.
- `complexity` of class N is `owner-only`; the plan names none.
- Findings F1.1 and F1.2 are wording only, fixed under the coordinator's standing leave with no
  further review: the state rule now says what an older line reads, and the two texts say the
  coordinator runs five subcommands. Task 28 adds the shadow step to `refs/watch.md`; it then
  updates both sentences.

## Task 26: choices the plan did not settle

- "Days the records span" counts calendar days from the first ask's date to the last, both counted.
- A run with no pick is written `failed` in its answer column; its token and time cells keep what was
  recorded, and it is left out of the medians.
- Without `--out` the CSV is printed before the summary.

## Task 20: the exit-code check decision was changed (coordinator message, 2026-12-23 about 15:23Z), to be built after Tasks 27 and 28

The coordinator's words: "I change my answer to q-23f1ea. A blind debate on the exit-code check, ordered by the owner, found the full list the better answer (about 70 percent sure): today's rules miss forms this repository really uses, such as a table, a named argument, a named constant and a dictionary entry. You may now read that folder. Please build the version in /home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/debates/exit-code-check/result/merged-output.md: report every plain 20, 21 and 22 in Python files and scripts, skip only whole comment lines, scan src/superclaude and scripts, no guessing which number is an exit code, and fix the self-test of the list. The failure message shows the file, the line and the exact entry to add, because most people who meet it work on something else. Change the texts in the test, in spec section 12 item 12 and in the Task 20 record: the test catches every number written plainly in a scanned file, and still misses a calculated or oddly written one. Do it when Task 27 and 28 are done, before the final review, with one review. If a review finds another exotic form, write it down as a known limit and go on."

State: not started. It replaces the "accept with gaps, examples only" answers to q-23f1ea and q-44d313 for this check.

## Task 27: choices made while building

- The closeout path's steps are a script, `scripts/shadow-results.sh` (the plan names only Markdown files), so that "only results files are committed, nothing is pushed" can be tested against a real repository. It is copied into the plugin tree with the reference.
- `--no-pr --issue <N>` is described in the `<PR>` row of the command's option table; the table keeps its four rows and the command keeps 100 lines.
- The skill's `allowed-tools` line is unchanged: handing over to `/sc:pr-submit` uses the Skill tool, which is not pre-approved.
- Existing test pins edited to the amended text: the argument hint, the skill's file count (13 to 15) and the amended "Will Not" bullet.
- Red lint not from this work, left as it is: import order in `tests/asks/test_decision_decide_record.py` (commit 587e698a4, already on integration).
- `make verify-sync` failed on a leftover local copy of a retired template under `.claude/templates/` (retired in 5e4912bb1); the copy was identical to the retired file and was removed.

## Task 27: review 1 and its one open point (2026-12-23)

- Review 1 found five blocking points (`retries/T27/review-1.md`). F1.2 to F1.5 are fixed; the fix for F1.3 moves the results read after the fetch, and its new test fails without the move.
- F1.1 is open and asked of the coordinator: the plan has the closeout path commit and leave the push to `/sc:pr-submit`, but `/sc:pr-submit` expects a branch that is already published. A push touches a permission, so it is not decided under the standing leave.

## Task 28 started while Task 27 is open (coordinator, 2026-12-23 about 15:48Z)

The coordinator's words: "your question q-18fc0a (who publishes the branch) is being settled by a separate check; I send you the answer within about an hour. Do not look for it in .dev/debates. Until then fix nothing on that fifth finding; if Task 28 does not depend on it, go on with Task 28, or with the full-list exit-code check."

Task 28 names Task 27 as a dependency. It needs the part that is built (results carried by the worker's own commit and pull request, the cleanup rule), not the open point (who publishes the branch on the no-pull-request closeout path). Task 27's state at this pause is kept under `refs/superclaude/implement/TASK-WF-plan2Source-20261223-014047/retry/T27/paused-1`, so its later review reads only its own changes.

## Task 28: choices made while building

- The coordinator skill's wave 5 row also names the four `shadow-` commands (the plan names only `refs/watch.md`), so the table of commands stays complete.
- The sentences in `decide_commands.py` and `docs/reference/decision-ledger.md` that said `refs/watch.md` does not run the `shadow-` commands were updated, and the pinned subcommand list grew from eight to nine.
- Combined run of the seven test folders: 18639 passed, 23 skipped, 3 expected failures, none of them added by this work.

## Task 27: the coordinator's answer to q-18fc0a, built (2026-12-23 about 16:10Z)

The coordinator's words: "closeout does that one push. A blind debate settled it (four of four judges); you may read /home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/debates/publish-branch/result/merged-output.md and build that version. What must hold: (1) after the script's own commit it repeats the only-results check, then pushes exactly that checked commit by its id to the branch of the same name, never forced; today the check comes before the commit (shadow-results.sh lines 53 to 67). (2) It checks every push address of origin, not only the fetch address. (3) It refuses to run in a session that the launch guard restricts, because the guard reads only typed commands and would not see a push inside a script; and closeout stays a command for a person or the coordinator, never a worker. (4) staging joins master, main and integration as protected names. (5) The project's secret scan runs over the results files before the push, because the repository is public; a hit stops it. (6) A remote branch with commits the local one lacks, or a refused push, stops with a named reason and is never worked around; the same commit already there counts as done. (7) The pull request command is told the base branch integration, and when it refuses, the script's line names the branch that stays on GitHub. (8) Every text that says closeout never pushes names this one exception. Tests for each. One review, same leave for small faults. Then tell me and I bring integration in."

- This changes Task 27's requirement "closeout hands the push to pr-submit" and its fifth criterion "still forbids push": the one push of the `--no-pr` path is now the exception, by the coordinator's ruling above.
- Point (5): the project's scan is detect-secrets 1.4.0 (`.pre-commit-config.yaml`). It reports the three 16-character hashes of every results line as secrets, so the script blanks exactly those three values before the scan.
- Point (3): the script asks the launch job identity check for the session's own home and for the account's home; anything but `ordinary` refuses; a home with no launch guard passes.

## Task 20: the exit-code check rebuilt as the full list (built 2026-12-23)

- The exit-code collision test now catches every number written plainly in a scanned file, and still misses a calculated or oddly written one. It scans Python files and scripts under `src/superclaude` (outside Decide) and `scripts`, skips only whole comment lines and does not guess which number is an exit code. Its list holds 47 entries, one for each number found.
- This adds "for a number written plainly in a scanned file" to Task 20's exit-code requirement, by the coordinator's change of answer to q-23f1ea. The earlier sentence here and in the test ("the usual forms ... It is not complete") no longer applies.
- Known limits kept: calculated numbers, numbers built from text, base 16 or 8 in scripts, a command inside a Python string, data files, code after a comment's closing mark on a line that starts with `/*`, and a new use hiding behind a list entry whose old line was replaced.

## Task 27: review 2 (2026-12-23)

- F2.1 (no test for the second only-results check): a test with a commit hook was added; it fails when the check is removed.
- F2.2 (the history scan skips a commit a merge discards) did not reproduce: `git log -p -m` lists that commit. A test was added that passes now and fails when `-m` is removed.
- While checking F2.2 the session found a related real gap: with git's colour set to `always`, the added lines carry colour codes, the scan sees none of them, and a key committed and later removed is pushed. The one-flag fix (`--no-color`) changes the secret scan, so it is asked of the coordinator under the standing leave and not yet applied.

## Contract and drafts (coordinator, 2026-12-23 about 16:32Z), a change to Task 28

The coordinator's words: "(1) Make the worker contract and the trial step agree now, before the final review: while the side-by-side trial is switched on, the coordinator shows the person that a Decide draft exists and is held back, and shows the draft itself right after the person's answer; with the trial off, the contract's present rule stays (the draft is shown with the question). Reason: a draft seen first would influence the answer the trial compares it with. Put the exception in the contract next to the rule, with its tests. (2) The draft comments for issues 989, 1298 and 531 are not posted; correct them so they name only commands that exist, or mark them 'not to be posted'. Leave the scanner's settings as they are and list the blocked ordinary commit of a results file as a known limit in the pull request."

- (1) built in `WORKER-CONTRACT.md` and `refs/watch.md`, with tests. It replaces Task 28's "held ... never shown to the person" only in this: the draft is shown after the answer.
- (2) the drafts are marked not to be posted.

**Known limit for the pull request body:** the project's secret scan (detect-secrets) reports the short hashes of a results line as secrets, so where the project's commit checks are installed, an ordinary commit of a results file is blocked. The scanner's settings are unchanged, as ruled.

## Task 20: the one review of the rebuilt exit-code check (2026-12-23)

- F1.1 (a shell file whose first line holds "node" was read as JavaScript, so a `*) exit 21 ;;` line was skipped, and an empty shell file crashed the scan): fixed in one line, with two test cases. Not reviewed a second time: the coordinator ordered one review.
- F1.2 (two sentences did not match how Python files are read): narrowed. The check skips only whole comment lines in scripts; in a Python file it reads only numbers written in the code, so not a comment or text in quotes.
- F1.3, added to the known limits: `exit ${@-21}` in a shell script is not caught, and scripts with other endings (`.zsh`, `.cjs`, `.ps1`) are not read; none exist in the two scanned folders today.

## CLAUDE.md edit made smaller while the owner decides (coordinator q-76681e, 2026-12-23 about 16:42Z)

The coordinator's words: "make the CLAUDE.md edit smaller while the owner decides. Keep the heading as it was and add only a short sentence after the first one, for example 'So is .dev/decide/shadow/.' with the path in code marks (about 29 bytes). The file has 10 bytes free, so shorten about 20 bytes in a part of the file that no test locks, without changing its meaning; then the size limit stays at 18846. What is left for the owner is only the locked section's text."

Done: 18844 bytes, under the limit of 18846. One test stays red until the owner answers: the locked section's text. The rule no longer names `git add .dev/decide/shadow` in this file (the core rules file still carries the same rule).

## Task 27: the secret scan's colour gap closed (coordinator q-5f95c7, 2026-12-23 about 16:49Z)

The coordinator's words: "Add the option. Put --no-color on the one git log command that collects the added lines (I read the script: the other git calls list names or blobs, so they need no change). Keep --text, --no-textconv and --no-ext-diff on it. Conditions: (1) the test reuses the case where a later commit removes the secret, with git colour set to always; show it fails without --no-color and passes with it; (2) only that line and its test change, then the review you planned; (3) nobody runs --no-pr before this is merged and installed. Note as a follow-up in your package, do not build it: the scan reads the result files but not the messages of earlier commits, which a push also publishes."

- Done: the case runs with colour `auto` and `always`; `always` fails without the option and passes with it.
- For the pull request body: nobody runs `/sc:closeout --no-pr` before this change is merged and installed.
- Follow-up, not built: the scan reads the result files, not the messages of earlier commits, which a push also publishes.

## Task 27: review 3 (2026-12-23), second use of the leave on this task

F3.1: the stop rule of `/sc:closeout` refused `--no-pr` as a flag with no value. One sentence fixed and pinned by the intake test, which fails without it. No permission, secret or owner-approval rule touched.

## Task 27: a typed branch name (found by tests/identity, 2026-12-23)

The closeout skill and its script typed `integration`; the repository's rule (issue 1392) is that installed text names branch roles. The script now reads `roles.development` from `.github/branch-roles.conf` (refusing `no_role` without it) and the texts say `<development-branch>`. The coordinator's point (7) still holds: the pull request command is told `--base integration`, taken from that file.

## Other test folders that read changed files (2026-12-23)

26707 passed, 58 skipped, 7 expected failures, 3 failed: the locked CLAUDE.md section (waits for the owner), the typed branch name above (fixed), and a leftover `relative-home/` folder from a past test run, which was removed (it held only a package cache); its test then passed. `make lint` and `make verify-sync` pass.

## Task 27: merge and root-commit gaps closed (coordinator q-bb02c6, 2026-12-23 about 17:22Z)

The coordinator's words: "Add the option (--diff-merges=c on the command that lists each commit's files). Also close a third gap of the same kind in the same change: with git's log.showRoot turned off, a commit without a parent does not list its files, so a merged unrelated history can hide one. Put -c log.showRoot=true on both git log commands (the file list and the secret scan). Tests: one for each gap, each failing without its option and ending in other_commits with it, and one showing that a branch which only merged integration is still accepted. I also tested in a throwaway repository whether the path limit on the scan makes git skip a hand-edited merge that added and later lost a line in a results file: it does not, so nothing is needed there. One review for the whole change. This is the last patch of this kind: if that review finds another way past the check, do not patch again; change the publish step to make one fresh commit from integration that holds only the result files, so there is no old history to hide anything in, and tell me first."

Done: three tests failed without the options and pass with them (the unrelated-history case has one for the file list, ending in other_commits, and one for the scan, ending in secret_found); a branch that only merged integration is accepted.

## Task 27: the publish step rebuilt as one fresh commit (coordinator q-9027a7, 2026-12-23 about 17:37Z)

The coordinator's words: "Open without watching, and yes, go ahead with the rebuild to one fresh commit. Rules: (1) the script fetches integration and builds the commit on that fetched commit, with exactly one parent, touching only the result files; check both on the finished commit, scan exactly the file contents that commit holds, and push that commit id. Build it so that git replace refs and the user's git settings cannot change what is read (GIT_NO_REPLACE_OBJECTS=1, plumbing commands such as cat-file, diff-tree and commit-tree). (2) Open with /sc:pr-submit --monitor 0 --frozen-head and an explicit --head and --base integration. Level 0 rebases a branch that is behind, so closeout tells the session never to rebase: if integration has moved, delete nothing, stop and run the script again. (3) CLAUDE.md makes --monitor 3 the normal way and allows a fallback only when it cannot run. State that reason in the closeout text in one sentence: level 3 needs a folder on the published commit, and this commit has none. Limit the exception to this data-only pull request. (4) Closeout ends by printing the pull request address and the words 'checks not watched'; the caller confirms green checks before any merge. (5) A second run reports an open results pull request of the same issue instead of only refusing. (6) The issue's branch and folder are left as they are, and the cleanup rule keeps the folder until the files are on integration. Remove the checks and tests that only the old history push needed. One fresh review of the rebuilt step. Still no --no-pr run by anyone before this is merged and installed."

Choices made while building:
- The new branch is `<issue branch>-results-<first 7 of the commit id>`: nothing on GitHub is ever overwritten, so a run after `integration` moved gets its own branch. The same files on the same base give the same commit id, so a second run finds its own push.
- For point (6) the cleanup rule changed: a results file must be on the development branch on GitHub (the role in `.github/branch-roles.conf`), no longer on any remote-tracking branch; a repository that names no such role keeps the old test. This replaces the second half of Task 27's second criterion.
- Added refusals: a results file that is not plain ASCII (the scanner skips a file it cannot read as text) and a results file behind a symbolic link.
- The old history checks and their tests are removed; this also ends the follow-up about unscanned earlier commit messages, since no earlier commit is published.

## GLM 5.4 out of Decide's testing (coordinator, 2026-12-23 about 18:02Z)

The coordinator's words: "The owner said in chat on 2026-12-23: \"remove glm 5.4 from all testing.\" If any eval panel or eval run of Decide seats glm-5.4 (decide-quick-duo, decide-quick-trio, or any arm that takes the first model of a tier), take it out there and use the next model of the same tier list by the existing rule. Unit tests that only use the name as sample data and make no model call may stay. Do not touch the normal seat file decide-seat-glm-5-4.md or the shared tier lists yet: I am asking the owner whether the order covers normal work too. Tell me which panels change."

Found (offline resolve, no model call): Tier 3 holds only GLM 5.4 and Qwen 4 Max. Without GLM, `quick-t3` seats Qwen; `quick-duo` keeps one seat, `quick-trio` two, `standard` loses its `verify` seat, and preflight refuses a panel with a missing seat. `quick-t4`, `deep`, `deep-opus` are unchanged. `direct-t3` and `quick-worker-tier2` also use GLM. The finished, frozen studies `owner30-s1` to `s4` hold GLM in three arms and are not edited. No code changed yet: the seat question is with the coordinator. No eval run may start with GLM meanwhile.

## The owner's answer on CLAUDE.md (q-76681e, relayed 2026-12-23 about 18:03Z)

The owner, in chat on 2026-12-23, verbatim as the coordinator relayed it: "regarding the question about adding one extra sentence to the project rules file. no the sentence stays out of this file and exists only in the general rules file we install on every machine".

- The project `CLAUDE.md` is back to exactly the text on `origin/integration` (both changed lines). The `.dev/decide/shadow/` sentence stays only in `src/superclaude/core/CLAUDE.md`. The locked-section test is untouched.
- This replaces Task 27's first criterion where it says "both rule texts name `.dev/decide/shadow/`": only the installed rules file does. Task 27's own test was changed to match.

## Task 27: the four faults of the fresh review, fixed (coordinator q-f8a205, 2026-12-23 about 18:04Z)

The coordinator's words: "Apply all four, each with its failing test first, then one review that reads only those changes and the owner's CLAUDE.md change. That is a granted extra round. For fault 1 do not only refuse zero bytes: accept a file only when every line is a valid results line (UTF-8 JSON object with exactly the known keys and value types of the results format) and refuse everything else before the secret scan runs; that closes the whole class of odd encodings. For fault 2 check the push address with the same folder and the same command settings that do the push. If that review still finds a blocking fault in the publish step, stop: take --no-pr out of this pull request, keep the rest, and put the publish step in its own follow-up issue. Nothing depends on it before the trial ends on 2027-01-06."

Done, each test failing first: the file must be the writer's own lines, byte for byte (refusal `not_a_results_line`, before the scan); push and fetch addresses are read in the issue folder that pushes; the rebase rule covers the caller's checkout; the cleanup rule reads a quoted branch name as git does and keeps a folder whose results folder is a link.

Two notes of the coordinator to hold with q-3bd9b2 for the later panel eval (2026-12-23 about 18:12Z): "results of a test copy count for that copy only, they cannot approve the shipped setup that still seats GLM 5.4; and direct-t3 and the plan's stand-in for a Tier 2 worker also use GLM 5.4, so they need their own replacement before any eval run."

## GLM 5.4: the coordinator's answer to q-3bd9b2 (2026-12-23 about 18:11Z)

The coordinator's words: "Fill from Tier 4, but do not build it in this pull request. No Decide panel eval is scheduled now (the trial uses the single-model version), and the owner has not yet said whether GLM 5.4 also leaves normal work. If they say yes, the real panels change and test-only copies are not needed; if no, the copies are made before the first panel eval. For now only make sure an eval run refuses a panel that seats glm-5.4, if a few lines and one test do it; otherwise write it as a rule in the eval's runbook. Put the open point in the pull request body."

- Built: `eval run` refuses, before any call, an arm that seats glm-5.4 (a resolved panel or the direct seat), with `E-ARMS`.
- Open point for the pull request body: GLM 5.4 is out of testing by the owner's order; where Tier 3 has no second model, the decided fill is Tier 4, not built here; it is built before the first panel eval unless the owner takes GLM 5.4 out of normal work too.

## Task 27: the `--no-pr` publish step taken out of this pull request (2026-12-23)

The last review of the fixes (`retries/T27/review-7.md`) found one blocking fault in the publish step (the line check refused a file with a repeated run). The coordinator's standing order for that case, q-f8a205, verbatim: "If that review still finds a blocking fault in the publish step, stop: take --no-pr out of this pull request, keep the rest, and put the publish step in its own follow-up issue. Nothing depends on it before the trial ends on 2027-01-06."

- Removed: every change for `/sc:closeout --no-pr` (command, skill, script, reference, their plugin copies and tests); those files are as they were before Task 27. The removed work is kept as `artifacts/follow-up-no-pr-publish-step.patch` (sha256 ca2209ea5e564c47c1e3d18c55ffd374589b5973435c72974c97f8dd9346fdda, 1495 lines).
- Kept: the ninth cleanup rule (a folder is kept until its results are on the development branch), the worktrees command text, the installed rules sentence, and their tests.
- Task 27's third, fourth and fifth criteria (the closeout path) are not met by this pull request and move to the follow-up issue. Its first and second criteria are met.

## GLM 5.4 in normal work: the owner's answer (relayed 2026-12-23 about 18:27Z)

The owner, in chat on 2026-12-23, verbatim as the coordinator relayed it: "Glm doesn't need to leave normal work it's just should be avoided unless you manually called." The coordinator: GLM 5.4 stays callable by name but no panel or tier may pick it automatically; a separate issue covers the shared tier lists; no test-only panel copies; nothing more changes here.

**Open point for the pull request body (replaces the earlier GLM open point):** the shipped panels `decide-quick-duo`, `decide-quick-trio` and `decide-standard` (and `decide-quick-t3`) still pick GLM 5.4 automatically; they change in the coordinator's separate issue about the shared tier lists. `eval run` already refuses a setup that seats it. This replaces the Tier 4 fill of q-3bd9b2 and its two notes.

## Task 27: rule counts in two documents (review 8, fixed under the wording leave)

The user guide and the installed git skill reference said eight cleanup rules; both now say nine. The shadow notes now say the follow-up issue is drafted and not filed. Not reviewed again.

## Follow-up issue for the `--no-pr` publish step

Filed by the coordinator as issue 1718 (2026-12-23). The pull request body names it.

## Switch-off after the final review (q-095bec, coordinator, 2026-12-23)

Coordinator's answer as received: "Switch off for now. Conditions: (1) every way in is covered, not only the two names: a request that names no depth, asks decide build (it picks a depth from the category), deep-opus and the coordinator's watch instructions all end at the single-model v0; standard, deep and deep-opus refuse before any model call, with a test that nothing is called and that the normal step still runs v0; (2) quick stays out of normal use too until F-D (a seat that reads a file is recorded as unknown) is fixed; (3) the side-by-side trial ships switched off, because one of its two runs would always be empty; I tell the owner, whose choice it was; (4) write the follow-up issue text with all six faults F-A to F-F and the notes, say it blocks the trial, and put the options_hash fault and the 'nobody tells the worker to commit the results file' fault first, because they spoil the trial's data; also GLM 5.4 out of the panels (issue 1717); (5) lr6_probe.py may not run as it is: make it refuse GLM 5.4 or remove it; (6) one fresh review of the switch-off, then tell me when integration can come in. Send me the path of the issue text, I file it."

What changes against the plan and its source:

- Amendment A1, rule "with neither, `standard`": a request with neither `config` nor `depth` now runs `v0` while the switch is off.
- Every named configuration but `v0` is refused by `intake` (`contract.NOT_READY`); `asks decide build` writes `v0` and refuses `--depth` with `depth_not_ready` (`decision_decide.DEPTHS_READY`). This sets aside the built criteria that pick a depth by category; their tests run with the switches turned on.
- The eval's launcher turns the quick runs back on inside an arm (an arm is a measurement, not normal use). `standard`, `deep` and `deep-opus` stay refused there too; the eval does not refuse such an arm beforehand.
- The trial ships off (`SHADOW_ENABLED_DEFAULT = False`). No switch turns it on without a code change.
- `artifacts/lr6_probe.py` refuses to run.
- Follow-up issue text: `artifacts/follow-up-decide-deeper-runs-issue.md` (the coordinator files it).

## Coordinator on the switch-off (2026-12-23, about 19:20Z)

As received: "your Decide follow-up is filed as issue 1720 (Bug, High). Name it with 1717 and 1718 in the pull request body. The exception you named (the eval harness can still run the short panel runs) is fine as long as it refuses GLM 5.4." Checked: an arm that seats GLM 5.4 was already refused before any call; a judge of a study that names it was not, and is refused now (`eval/runner.py` `_judges`, test first).

## The review of the switch-off (2026-12-23, about 19:40Z) and its fixes

Verdict FAIL, two blocking: the decide skill file had reached its 60-line limit (one test red), and the new test file failed the CI lint step. Both fixed. Mediums fixed with a failing test first where code changed: `preflight` and `quick-run` now refuse a switched-off run too (`contract.switched_off`); a sentence of `refs/watch.md` pointed at a removed rule; the follow-up text now holds the GLM 5.4 order (issue 1717 first, `direct-t3`), the never-run probe, the result files to read and the two watch rules to restore. Issue 1720 was filed from the older text: the coordinator replaces its body. Not changed: `intake` still accepts a misspelled configuration name; the skill's table stops it, as before the switch-off.

## Second review of the switch-off (2026-12-23, about 20:00Z)

Verdict PASS, one Medium and one Note, both fixed: the eval now also refuses GLM 5.4 given through `launch_models` (arm) or `launch_model` (judge), test first; step 5 of the follow-up text now says the switches must be turned on locally before the real runs. Not reviewed again.

## The evidence guard and the patch file (2026-12-23, about 22:00Z)

The pull request's `Evidence guard` check refused `follow-up-no-pr-publish-step.patch` (1495 lines). Keeping it in git as code was my mistake: the guard counts a diff as a generated record. It is moved out of git and listed in `raw-records.md`. The guard reads every commit of a pull request, so removing it in a later commit does not turn the check green.
