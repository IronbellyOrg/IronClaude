review: 3 of 4

## Step 1: Evidence block

Files compared:
- BASELINE (the plan before the revision): .dev/tasks/archive/TASK-WF-remediationSourc-20261222-203531/TASK-WF-remediationSourc-20261222-203531.md
- CANDIDATE (the revised plan under review): .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-214024/TASK-WF-remediationSourc-20261222-214024.md

Changed hunks (`diff -w`): 6c6 (slug), 63c63 (Task 3 body, "Replay harness (F1)" passage appended), 72c72 (Task 3 replay acceptance bullet rewritten), 106c106 (Task 6 body, the "(F3)" passage inserted), 109c109,110 (Task 6 first acceptance bullet extended, line-damage test bullet added), 111c112 (Task 6 `git diff -U0` bullet, allowed hunks widened). The reviewer copied the BEFORE and AFTER lines verbatim; they are the lines of the two files at those numbers.

Self-check: every AFTER quote was copied from a Read of the candidate and every BEFORE quote from a Read of the baseline; the roles are not swapped.

## Prior blocking findings

F1 (the replay on copies could not pass its own checks): resolved. The copy keeps the file name so `session == shown.stem` holds (decision_commands.py:475); only the `"cwd"` value is replaced so `Path(cwd).resolve() == checkout.resolve()` can hold (decision_commands.py:474) and relay question text stays byte-identical; the plan asserts `checkout.source_path` is under the temporary folder (decision_commands.py:611); the reverted-gate pass runs on a second fresh copy (retry skip at decision_commands.py:635-640); the whole-file hash is replaced by a byte-prefix hash.

F3 (documentation hunks): resolved for the defect as stated. Requirements lines 204, 455, 503, 672 and docs/reference/decision-ledger.md:122 and :129 are listed for rewrite (candidate:106) and allowed (candidate:112); the two-path damage wording matches the specification (SPEC:53) and the code (decision_commands.py:623-624 and 684-685). The same kind of defect exists at lines the prior review did not name (finding L1).

## Findings

L1. Blocking (Decision). Origin: changed (candidate:106 and :112); the defect is older, both earlier reviews missed it. The requirements file states the old whole-fold rule at three more places that the revision neither lists nor allows: merged-requirements.md:674 (FR-007: "a chat record naming no bound code while more than one entry is open closes zero asks and exits 2 `ambiguous`"), :832 (acceptance check L: "a chat record naming no code while two entries are open exits 2 `ambiguous`") and :200 (the D4 "Falsified by" line). Under the new rule (merged-output.md:103, case 2) a no-code reply with several open entries closes the named ask when the relay evidence names it. None of them contains "only open entry", so the grep of candidate:109 does not find them; the first clause of candidate:109 and the Goal (candidate:15) require them fixed in substance while candidate:112 forbids a hunk there, so the two acceptance checks still conflict. Fix: add lines 674, 832 and 200 to the rewrite list in candidate:106 and to the allowed hunks in candidate:112.

L2. Blocking (Decision). Origin: changed (the stop condition at candidate:63 and the per-exchange requirement at candidate:72 are new; the "at least 2" number is inherited from baseline:72). The run goes ahead when "at least 2 entries are outstanding", and both owner records are replayed one after the other on the same first copy. If exactly 2 are outstanding, closing q-8f5f00 leaves q-be8830 as the only open entry; the second exchange then takes rule R1 (merged-output.md:45; decision_commands.py:681-682) and `_relays_before` is never called, so the stated reason for the number ("so the sole-open rule cannot decide the result") is false for the second exchange and the required per-exchange line "the window reader ... passed" cannot be produced. The threshold that makes the purpose true is 3. The live ledger holds about 256 open entries (REPORT.md:125), so the live run would pass today; the pre-run check exists to catch drift. Fix: require at least 3 outstanding entries.

## Follow-up candidates (Medium and minor; these do not fail the review)

- M1 (Medium by the reviewer's text, MINOR in the block). Origin: changed (candidate:72). A byte-prefix hash of an append-only file cannot detect an accidental append to the live ledger, the one live write the harness could make; the only real guard is the pre-run `source_path` assertion. Suggest a log line showing no live ledger line after the recorded size carries `evidence.record_uuid` c95bbd15-... or 1058960e-....
- M2 (Note). Origin: changed (candidate:63). The second fresh copy sits in a different folder and needs its own `cwd` rewrite and `source_path` assertion; the plan's singular wording does not say so. A failure would be visible because the plan requires the pass to show it passed the owner check.
- M3 (Medium by the reviewer's text, MINOR in the block). Origin: changed (candidate:106 and :112). If Task 3 pins an existing token, "add an exit-2 row" falls on docs:105, which is not an allowed hunk; if the token is new, the token list at merged-requirements.md:522 is not allowed either; the exit-3 "open set" clause on the same line needs the two-path wording. This is a consequence of the known F9 (token not named).

## Coverage and verdict

coverage: changed lines + prior blockers; 2 blocking finding(s) open (L1, L2); 0 critical or major finding(s) deferred, demoted or withdrawn

verdict: FAIL

## Findings block

```findings-v1
{"id": "L1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "shows only hunks inside the 7.5 rule, requirements lines 204, 455, 503 and 672", "refs": ["F3"], "claim": "Requirements lines 674 (FR-007), 832 (check L) and 200 (D4 falsifier) still state the old whole-fold rule but are neither listed for rewrite nor allowed hunks, so the Goal and the first Task 6 bullet conflict with the git diff -U0 bullet."}
{"id": "L2", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "check in the copy that both asks are open and at least 2 entries are outstanding, else stop and report without editing the copy", "refs": ["F1"], "claim": "With exactly 2 outstanding entries the second sequential exchange on the first copy takes the sole-open rule R1, so the required per-exchange window-reader evidence cannot be produced and the stated purpose of the threshold is false; the threshold must be 3."}
{"id": "M1", "severity": "MINOR", "blocking": false, "category": "safety", "anchor": "shows the same sha256 of each live file's byte prefix (the size recorded at copy time) before and after (F1)", "refs": ["F1"], "claim": "A byte-prefix hash of an append-only file cannot detect an accidental append of closing lines to the live ledger, so the log's live-unchanged evidence does not cover the one write the harness could make."}
{"id": "M2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "make a second fresh copy before the forward pass and run the reverted-gate pass on it with the base code", "refs": ["F1"], "claim": "The second copy needs its own cwd rewrite and source_path assertion for its own folder, which the singular wording does not state."}
{"id": "M3", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "add an exit-2 row for the owner-record refusal token pinned in Task 3", "refs": ["F3"], "claim": "If Task 3 pins an existing token the docs edit falls on row 105, and if it pins a new token the requirements token list at line 522 needs an edit, and neither is an allowed hunk."}
{"prior": "F1", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
```
