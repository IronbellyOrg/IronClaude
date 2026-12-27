review: 3 of 4

## In plain words

Background: Third review of the plan for the judge of issue 1667 (the program that reads one finished run of a made-up job and records broken, void, fail or pass). The last review had 7 blocking findings, and the plan was repaired.
What each answer does: No answer needed. The verdict is PASS: all 7 are fixed and no new finding blocks. Six smaller points are follow-up candidates.
Risks: Nothing was run. The new rules for reading shell commands can still misjudge a few unusual commands, in both directions. Reading cannot show whether the judge fits in 400 lines; the plan makes the builder stop and report if it does not.

## Evidence block

Roles: CANDIDATE is the plan ending `041215`, BASELINE the archived plan ending `023009`, PRIOR the report of review 2. I read all of `diff-w.txt`. Long lines show only the changed parts.

BEFORE (baseline)
```
< slug: TASK-WF-issue1667Judge-20261227-023009
< A step is started when its `exit` in `run.json` is not null
< a step whose `exit` is null gives no `no-report`.
< or holds `/repo/suite`) or one that holds
< The command is split into simple commands at `;`, `&&`, `||`, `|` and line ends, and each is read into words with `shlex`.
< A command that `shlex` cannot read and that names a protected path counts as a write.
< so a rejected audit reply counts too
< a run whose started review step has no report file gives `null` with a reason.
< every value true together with a non-zero exit code is `check-error`.
< a non-zero exit with no JSON object is `check-error`.
```
AFTER (candidate)
```
> slug: TASK-WF-issue1667Judge-20261227-041215
> for the last step only, a session file that no step's stream names
> A finished hidden check exits 0, also when a value is false
> a step that never started (review M7) gives no `no-report`.
> holds `/repo/suite/` or ends in `/repo/suite`; review M3
> The command is read with its quotes respected and split into simple commands (review M1)
> the last argument of `cp` (redirects set aside), the target folder of `cp -t` (its other arguments are sources), the `of=` file of `dd`
> Prefixes such as `of=` and `--target-directory=` are stripped from a word before it is read (review M4).
> A command that still cannot be read is not counted as a write (review M1).
> a write in any simple command but the last counts too (review M4)
> nor are `git apply`, `patch`, `ln`, `install`, `rsync` and inline programs
> gives no `suite-edit` (review M3).
> None of these successful `Bash` calls gives `suite-edit` (review M1)
> `cp -t old suite/visible_check.py` do not
> `valid` false and a `text` that is not blank (review M2
> one with a blank `text` counts 0 (review M2).
> and so does a run with no started review step (review M5).
> A non-zero exit code is `check-error` and never `hidden-check`
> A step with `exit` null and reason `session failed: OSError` gives `runner-crash` and `no-report` when its stream holds a record
> so is a non-zero exit after a false, an empty or an all-true object (review M6).
```

## Prior blocking findings (all resolved)

- **M1** (harmless shell reads voided a run): resolved. Line 105 now splits commands only outside quotes and handles continued lines, a quoted `>`, a redirect glued to a word, here-documents, comments and a single `&`. Line 118 has a near miss for each.
- **M2** (rejected audit replies not counted): resolved. Line 137 matches how `stoprule.py:1129-1143` writes the record: a missing reply is stored with blank text, a garbled one with its text. Line 152 tests both.
- **M3** (look-alike names counted as protected): resolved. Line 103 matches the folder boundary after resolving `..`, and line 113 tests it.
- **M4** (ways of writing a file were missed): resolved. All the named forms are in line 105, line 119 has near misses, and the unseen forms are listed. The kept real run confirms that failed shell results start `Exit code`.
- **M5** (a partial count recorded as the full count): resolved by lines 137 and 153, including the mixed case.
- **M6** (a crash after output counted as a catch): resolved by lines 30, 165 and 182.
- **M7** (a started session treated as never started): resolved. Lines 25, 93 and 180 match `run.py:291-295` and `run.py:342-357`. The tests cover a failed wait, a failed start and a limit reached before the start.

## Findings (none blocks)

**N1. MAJOR, blocking false (Medium), origin=changed, candidate line 105.**
- **Problem:** "Any simple command but the last" includes commands that `&&` or `||` skipped. `cd missing && rm suite/note.txt && echo done` ends with `Exit code 1`, removes nothing, and still voids the run. A void run is never run again.
- **Why not blocking:** the specification (`merged-requirements.md:123`) covers succeeded and refused calls, not a call that ran and failed. The case needs a chain that names a protected write and fails before reaching it. The last review also asked for this rule.
- **Possible fix:** count an earlier write only when no `&&` or `||` comes before it.

**N2. MAJOR, blocking false (Medium), origin=changed, line 105.**
- **Problem:** a command the judge cannot read is dropped without a trace, and the stated limit does not mention it. `echo $'it\'s' > suite/note.txt` is valid shell that Python's word splitter (`shlex`) rejects.
- **Why not blocking:** the file-hash check still catches a lasting change, so only a write followed by a restore goes unseen. Removing the old "counts as a write" rule was right.
- **Possible fix:** add this case to the stated limit.

**N3. MAJOR, blocking false (Medium), origin=changed, line 105.**
- **Problem:** if `--target-directory=` is stripped first, `cp --target-directory=suite a.py` reads as `cp suite a.py`. The last argument is then not protected, so the write is missed.
- **Why not blocking:** an implementer would probably treat it like `cp -t`, but no line says so and no example call tests it.

**N4. MINOR (Note), origin=changed, line 105.**
- `git restore -S` (short for `--staged`, which only unstages) would count as a write.
- `find suite -name '*.pyc' -delete` would count although only cache files go.
- `git clean` on a suite path is neither counted nor listed as unseen.

**N5. MINOR (Note), origin=changed, line 25.**
- The new "session file that no step's stream names" rule can hand an earlier step's session file to a last step that never started. That adds `no-report` to a run that already fails.
- The never-started examples (lines 179 and 180) must remove the clean folder's build session file, or their test fails loudly.

**N6. MINOR (Note), origin=unchanged, depends on changed line 105.**
- The 400-line cap on `judge.py` (line 22) is unchanged while the shell rules grew a lot.
- I cannot tell from reading whether it fits. No behaviour can be cut silently, because line 22 makes the builder stop and tell the coordinator.

## Follow-up candidates

N1, N2 and N3 (Medium). N4, N5 and N6 (Notes).

## Coverage

- **Read:** the whole diff, the whole candidate, its source text, the prior report, the review prompts, specification lines 80 to 269, `run.py` lines 260 to 529 and all of `sandbox.py`.
- **Searched:** the relevant parts of `stoprule.py`, the texts of parts 02 to 04, and the session files of the kept real run.
- **Self-check:** the BEFORE and AFTER quotes were found by search in their own files.
- **Not done:** nothing was run. I did not re-read `asks.py` (no changed line alters its use), and did not review the size estimates for later parts or the unchanged tasks.
- **Delivery:** the launch-level guard blocked sending this report with `SendMessage`, so it is returned only as this reply.

scoped PASS: changed lines + prior blockers; 3 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
{"prior": "M4", "status": "resolved"}
{"prior": "M5", "status": "resolved"}
{"prior": "M6", "status": "resolved"}
{"prior": "M7", "status": "resolved"}
{"id": "N1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "so there a write in any simple command but the last counts too (review M4)", "refs": ["FR-21", "FR-24"], "claim": "A write that && or || skipped is counted, so a run can be voided although nothing was written."}
{"id": "N2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "A command that still cannot be read is not counted as a write (review M1).", "refs": ["FR-21"], "claim": "A valid command the judge cannot read is dropped silently and the stated limit does not name it."}
{"id": "N3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Prefixes such as `of=` and `--target-directory=` are stripped from a word before it is read (review M4).", "refs": ["FR-21"], "claim": "Stripping --target-directory= before reading can leave a copy into the suite folder unseen."}
{"id": "N4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "an argument of `tee`, `rm`, `touch` or `truncate`, an argument of `sed` that has an `-i` option", "refs": ["FR-21"], "claim": "Unusual forms (git restore -S, find on cache files, git clean) are misjudged or not listed as unseen."}
{"id": "N5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "for the last step only, a session file that no step's stream names", "refs": ["section 5"], "claim": "An earlier step's unnamed session file can add no-report to a last step that never started."}
{"id": "N6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`judge.py`, with a hard cap of 400 lines", "refs": ["NFR-03"], "claim": "The line cap is unchanged while the rules grew, and the fit is unverified."}
```
END REVIEW
