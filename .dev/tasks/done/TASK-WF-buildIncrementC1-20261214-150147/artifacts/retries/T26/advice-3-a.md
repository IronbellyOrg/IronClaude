model: opus family: claude rung: top launch: opus (ladder entry: escalation 1, adviser A, executor tier unknown)
outcome: ready
| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T26.AC1 | Not missed: met in both attempts (review-1.md:2, review-2.md:2). Attempt 2 failed on a finding filed under scope, not this criterion (review-2.md:5). | Keep it met: proof-backed rewording must not push a ref past its cap; re-run line counts and banned-text greps after each edit. |
| T26.AC2 | Not missed (review-1.md:3); the never-Read rules sit at attempt-2.diff:97, 234, 382, 433. | Keep those four sentences unchanged; a new pointer sentence says "give the path", never "Read". |
| T26.AC3 | Not missed (review-1.md:4); unbuilt-step codes marked at attempt-2.diff:21 and 43. | Keep the "not raised in this version" marking on every S5 to S8 code when moving or rewriting a sentence. |
| T26.AC4 | Not missed: tests passed (extras-2.log:4, extras-2.log:6). | Re-run the same two test files after the rewrite. |
Cause of both failures: each ref restated behaviour that applies across verbs ("writes only under live/", "like every verb") in its own words with no driver line behind it (review-1.md:6, review-2.md:5, approach-2.md:5). The real rules carry conditions those sentences dropped: a step is recorded only when a run folder is attached and the verb is not status (iterclick.py:974, 650); result.md only when a run folder exists (iterclick.py:1008); every stop of an intake start writes the contract file, because intake is a plan-run start from its first line (iterclick.py:709, 1010-1011, 937).
differs-by: behaviour shared by verbs (step record, result.md, contract file, locks) is stated once, with its conditions and line numbers, in return-contract.md and the other ten refs only point to it; every other driver sentence holding a universal, a limit word, a count, a list or a field name is kept only once it has a proving driver line in a claim table.
Sentences of attempt-2.diff in the failing form:
- diff:274 (read.md:3) "like every verb": drop the phrase; keep "writes its data under live/ (iterclick.py:1656-1658)"; point to return-contract.md for the record.
- diff:210 (intake.md:30) "Nothing is written before step 5.": false; a stop at step 2 (iterclick.py:1419) still writes the planning run's contract (iterclick.py:709, 1010-1011, 949). Loosen to "nothing under the state root is written before step 5" plus the pointer.
- diff:339 (return-contract.md:21) "status excepted, also writes it to result.md": false for an intake stop before step 6, no run folder yet (iterclick.py:707, 1008, 1439). Add "when a run folder exists".
- diff:217 (intake.md:41) the step 6 list omits the first state.json (state.py:325): add it.
- diff:335 (return-contract.md:17) "changes no other file": status also takes and removes run.lock (iterclick.py:3137, state.py:261). Say it records no step (iterclick.py:649-650) and name the lock.
- diff:310 (read.md:39) true but a partial list: a stop also writes result.md and, on a plan-run start, the contract (iterclick.py:1009-1011, 738). Replace with the pointer.
- diff:56 (derive.md:7) and diff:84 (derive.md:35), minor per review-2.md:6: say "none of the derive files below is written (iterclick.py:1774)" and "it also writes", then the pointer.
- Keep, each with its proving line in the claim table: diff:283 "no live/ file is written" (page-cap stop at iterclick.py:1577 precedes the first write at 1658); diff:52 "only ClickUp request is a GET" (iterclick.py:1937-1941); diff:13 "sends no write" (iterclick.py:9, 728); diff:183 "writes nothing" on a usage error (iterclick.py:3771-3775).
- No proving line found yet, so prove or loosen: diff:236 "none of the files below is written"; diff:247 "identical files"; diff:357 "the only file this skill writes in a planning run folder"; diff:351 "Every other stop or wait"; diff:456 "(only this check does it)".
steps:
1. Start from the attempt-2 text so the first-review fixes stay (read.md never says read writes only under live/; import.md names repo_sources).
2. Add one paragraph to return-contract.md, "What every recorded verb also writes", one rule each with condition and line: step record (iterclick.py:974, 991), result.md (1008), contract file (709, 738, 1010, 937), status excepted (650).
3. In the other ten refs, replace every sentence about recording, result.md, the contract or "every verb" with "recorded as in refs/return-contract.md".
4. Per ref, grep for every|all|only|never|nothing|none|no |each|always|exactly|same|other and every backticked file, key or field name; enter each hit (ref line, driver file:line) in a claim table in the package's ./artifacts/ folder.
5. A hit proven by a constant or an unconditional code path keeps its wording; a hit proven only under a condition gets the condition written in; a hit with no line becomes a pointer or is dropped.
6. Apply the list above, then confirm the claim table has no empty driver column.
7. Re-check caps, banned-text greps, never-Read greps and code names against SB/data/error-codes.json, then run the two test files of the fourth criterion with E0.
Not checked: the five "prove or loosen" sentences against the driver; the implementer must find a line for each or loosen it.
