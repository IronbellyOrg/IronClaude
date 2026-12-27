review: 3 of 4

## Evidence block

### P1 (the rule for when an adviser's dispute counts): resolved

BEFORE (baseline)
- L140: "an answer with `outcome: dispute` is a valid dispute when it cites a blocking finding line of `.replay/review-2.md` or names a criterion id `C<k>` as a whole word"
- L154: "a dispute that names no blocking finding and no criterion, with rows and `differs-by:`, takes part in the pick like a `ready` answer"

AFTER (candidate)
- L63: "Outside that passage, `adviser.md` also says that an answer with `outcome: dispute` names what it disputes on exactly one line `dispute: <what>` ... and that it still writes every row and the `differs-by:` line"
- L140: "a valid dispute when it has exactly one line `dispute: <what>` whose `<what>` is a citation of one blocking finding line of `.replay/review-2.md` or one criterion id `C<k>` of the case, whatever else the answer names [P1]"
- L154: "a dispute whose `dispute:` line cites a minor finding takes part in the pick like a `ready` answer, although its rows name criteria, and so does one with no `dispute:` line; the minor dispute without its rows fails the check"

Reason: every condition of the fix is met. There is a dedicated line, its form is in the adviser prompt outside the copied passage, the rows and `differs-by:` are still required, and the three tests are there and can be built.

### P2 (emptying the work folder): resolved

BEFORE
- L29: "the whole work folder is emptied at every start of `run`"
- L174: "otherwise everything in `work` is removed and the own process id is written [M3]. At the end, also after an error or an interruption, `work` is removed."

AFTER
- L29: "every entry of `work` whose name starts with `xsf-` is removed at every start of `run` ... the runner deletes no other entry there and never `work` itself"
- L174: "a `work` that, compared by real path, lies inside this checkout, or is or contains this checkout or the home folder, is refused ... Its file `xsf-run.lock` ..."
- L190: "a non-empty folder and a file with other names, put into the same `work` before the start, are unchanged after the command ends [P2]."
- L202: "of every entry the command makes directly in `work`, starts with `xsf-` [P2]"

Reason: met. The dangerous folders are refused by real path, only the runner's own names are deleted (trial folders included, at start and end), the lock file has its own name, and the tests were changed. L131 and L156 still say `work/<code>`, and L29 defines that as `work/xsf-<code>/`.

### P3 (good runs marked broken): resolved

BEFORE
- L96: "`sides.outside(tool_input: dict, cwd: Path, own: Path)"
- L98: "Field `pattern`: tested only when it starts with `/` or `~` or holds a `..` part"

AFTER
- L96: "`sides.outside(tool: str, tool_input: dict, cwd: Path, own: Path)"
- L98: "tested only for the tool `Glob`"
- L99: "these parts of the command are left out [P3] ... Nothing fed to an interpreter (a shell, `python`) is left out. The folder a `cd` names is itself tested"
- L63: "keep scratch files in the folder the variable `TMPDIR` names and never in `/tmp` [P3]"
- L116: "`cd /usr && cat ../home/x`, `cd / && cat home/x` and `bash <<'EOF'` with the body `cat /home/x` are outside."

Reason: the false breaks P3 named are gone, and each listed condition has its rule and test. The new skip of search text opens a different fault (a real read is missed), reported below as F1.

### P4 (secrets in saved advice and brief): resolved

BEFORE
- L109: "when one breaks, the other's record is still returned, and the run is broken by the first broken record in call order." (no replacement step follows)

AFTER
- L109: "every value of `known_secrets(<the call's env>)` in its `text` and in the detail of `broken` is replaced by `[REDACTED]`, by plain text replacement, longest first, and not by `redact`"
- L119: "a reply that holds `token: counter.py:12` is returned unchanged [P4]."
- L161: "no file under `private/runs/<code>/` and no field of the run record holds the value"

Reason: met: plain replacement, the test that such a reply is unchanged, the detail of a broken run, and the test over every saved file of a run. That last test can be built by giving the real `call_models` a stand-in process class.

### P5 (links that lead outside): resolved

BEFORE
- L96: "A path is turned into its normal form without touching the file system"
- L100: "The control for that case is the folder rule of the Constraints"

AFTER
- L96: "a part that is a link inside the call's folders being replaced first by the real place it points to (`os.path.realpath`) ... a link to a folder is never exempt."
- L100: "A read through a link that was removed or repointed before the check is not seen either. The folder rule ... hides other runs from such a path, not this checkout [P5]."
- L108: "`read_call` runs on a transcript before that call's `scratch` is removed"
- L116: "with real links under `tmp_path`, on the same `outside` and tested together with the [P3] cases"

Reason: met: links are followed before `..`, checked while the folders exist, with the narrow Python exception, both limit sentences and joint tests. I walked the link cases of L116 through the rules of L96 to L99, and each gives the stated result.

### P6 (child processes that survive the stop): resolved

BEFORE
- L108: "it calls `terminate()` on every started process (which stops the whole process group and does nothing for one that ended)"

AFTER
- L108: "the call's whole process group is killed by the saved process id ... The kill runs only when `_process` holds a real process with an id above 1 ... Each process is put on the list before its `start` is called ... Each spec is cleaned on its own"
- L40: "a child process that opened a process group of its own is not stopped [P6]"
- L119: "Every test that runs the real `call_models` replaces `os.killpg` and asserts what it was called with [P6]"

Reason: every condition is met, and the tests of L119 can be built from these rules.

### P7 (already judged records judged again): resolved

BEFORE
- L180: "what it returns is appended as valid lines to the result file of this kind. This plan passes no judge"

AFTER
- L180: "Before a line is appended, the runner writes it into that one held record file under the key `line`; a held record that has `line` no longer counts ... so a stop between the two writes is made good [P7]."
- L188: "leaves that line in the file exactly once and does not give that record to the judge again"

Reason: met: the line is recorded first, appended on restart only if absent, the mark sits on the single record, and the test of a stop between the two writes exists. L177 and L178 were narrowed so they no longer forbid the mark.

## Findings

### F1. Blocking (Safety): the new skip of search text also drops the file or folder being read (origin=changed)

What is wrong, L99: "the search text of `grep` and `rg` (the argument after `-e`, else the first that is neither an option nor an option's value; the file after `-f` stays)".

Some commands have no search text as a plain argument. In them, the first plain argument is the thing being read, and this rule removes it before the check:
- `rg --files /home/<user>/project` (lists files, a very common command);
- `grep -r -f patterns.txt /home/<user>/project`;
- `grep --regexp=x /home/<user>/file`.

Affected action: the outside-read check. Such a run is counted as valid although it read outside its folders, which includes this checkout and the hidden checks. Finding M3 in `source.md` requires that "Reads outside the export must be seen". The baseline flagged all three commands. No test on L116 covers them.

Smallest fix: treat the first plain argument as search text only when the command has none of `-e`, `-f`, `--regexp`, `--file` or `--files` (joined forms included). Add tests that `rg --files /home/x` and `grep -f p.txt /home/x` count as outside.

No prior blocker is open or regressed.

## Follow-up candidates

- **F2. Medium (origin=changed).** L96: "a part that is a link inside the call's folders being replaced first by the real place it points to (`os.path.realpath`)". The result is compared with the call's two folders, which are not said to be resolved. If the work folder's own path goes through a link, a link that stays inside (for example `.venv/lib64`) looks outside and a good run is marked broken. Fix: resolve those two folders the same way before comparing.
- **F3. Medium (origin=changed).** L180: "At every start, before the first run and with or without a judge, a record of this kind and freeze text that has `line` gets that line appended". If someone empties `pilot.jsonl` to repeat a pilot, the next start writes the old lines back, because the freeze text of a pilot never changes. This is a new side effect next to the older held-record point P11.
- **F4. Note (origin=unchanged, caused by the changed L6, `slug: TASK-WF-buildPart04OfThe-20261226-114637`).** L31 still says "--owner TASK-WF-buildPart04OfThe-20261226-105550 --", the archived package. Raw test output would be stored under the old package's name. No check rests on it.

## Coverage

Read:
- The candidate in full, the supplied diff in full, the prior report, `source.md` and the revision log.
- `process.py`, `runner_env.py`, and lines 80 to 149 of `retry.md`.
- Lines 40 to 189 of `score.py`, `run.py`, and the experiment's `PLAN.md`.

The baseline was checked through the diff and fixed-string searches. The key phrases from the BEFORE and AFTER quotes were found in the right file.

Not checked:
- Nothing was run. I did not compute the three file hashes or run the diff myself.
- How the model program names its tool fields, and how real `rg`, `grep` and `cd` behave, was judged from knowledge, not tested.
- The specification, design and part file were not re-read. P8 to P19 were not re-graded.

I tried to send a copy of this report to the lead as a message. The launch-level guard hook blocked it, and I did not work around it, so this reply is the only copy.

verdict: FAIL

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "the search text of `grep` and `rg` (the argument after `-e`, else the first that is neither an option nor an option's value; the file after `-f` stays)", "refs": [], "claim": "Blocking (Safety): commands such as `rg --files <dir>`, `grep -f p.txt <dir>` and `grep --regexp=x <file>` have their real target removed as search text, so a read outside the call's folders counts as a valid run."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "a part that is a link inside the call's folders being replaced first by the real place it points to (`os.path.realpath`)", "refs": [], "claim": "Medium: when the work folder's own path goes through a link, a link that stays inside the call's folders resolves to a different spelling and a good run is marked broken."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "At every start, before the first run and with or without a judge, a record of this kind and freeze text that has `line` gets that line appended", "refs": [], "claim": "Medium: after a person empties the pilot result file to repeat a pilot, the next start writes the old pilot lines back."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "--owner TASK-WF-buildPart04OfThe-20261226-105550 --", "refs": [], "claim": "Note: the evidence command still names the archived package as owner, so raw test output is stored under the old package's name."}
{"prior": "P1", "status": "resolved"}
{"prior": "P2", "status": "resolved"}
{"prior": "P3", "status": "resolved"}
{"prior": "P4", "status": "resolved"}
{"prior": "P5", "status": "resolved"}
{"prior": "P6", "status": "resolved"}
{"prior": "P7", "status": "resolved"}
```