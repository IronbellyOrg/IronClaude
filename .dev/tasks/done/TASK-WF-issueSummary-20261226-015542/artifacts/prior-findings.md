review: 3 of 4

<!-- Saved by the coordinator from the re-reviewer's answer (agent type reflect-reviewer, read-only). CANDIDATE .dev/tasks/to-do/TASK-WF-issueSummary-20261226-014623/TASK-WF-issueSummary-20261226-014623.md (sha256 0a86dc696f5ac2d07fa6067231824dc17b5f16c24fa1b372631cbd90c3c7daea); BASELINE .dev/tasks/archive/TASK-WF-issueSummary-20261226-011224/TASK-WF-issueSummary-20261226-011224.md; PRIOR .dev/reflect/pre-TASK-WF-issueSummary-20261226-011224-20261226011700/REPORT.md; diff in ./diff-w.txt. -->

## Evidence block

The changed lines are copied from `diff -w BASELINE CANDIDATE` (the saved `diff-w.txt`). "..." marks text the reviewer cut.

### BEFORE (baseline)

```
< slug: TASK-WF-issueSummary-20261226-011224
< - A prompt inside a script counts. ... is an asking place of that skill, and its entry says it is a script prompt.
< - Method, in this order. First the text searches of Task 1. Then every Markdown file in scope is read in full by a helper agent on a small model ...
< - Every candidate place gets a row in the ledger ... for every hit of the four core search terms of Task 1 and for every hit of the script search of Task 1. ...
< - A coverage row may say "never asks the user anything" only when ... every line of each of its Markdown files was read.
< Then write `## How this list was made`, ... that every Markdown file in scope was then read in full by a helper on a small model and that scripts were covered by the script search; ...
< Run three searches over `src/superclaude/commands` and `src/superclaude/skills`, case-insensitive, ...
< Create the ledger ... one row, without a disposition yet, for every hit of the core search and of the script search.
< - The three hit files exist ... one row for every line of the core and script hit files.
< Then add `## Asking places in command files`: one entry, with the fields listed in Constraints, for every ledger row of these files that was not ruled out.
< - ... The ledger holds rows for `src/superclaude/commands/cleanup.md` lines 142 to 144 and `src/superclaude/commands/task.md` line 95.
< For these 19 folders ... over every Markdown file of each folder ... a file of more than 1,500 lines is given to a helper alone. ... Files that are not Markdown are covered by the script search of Task 1, whose hits already have ledger rows.
< In `docs/designs/decide-call-sites.md` add `## Coverage: skill folders`, ... the place in the same file that shows the outstanding decisions (near line 38) is judged like any other ledger row.
< Then add `## Asking places in skills` with one entry, ... for every ledger row of these 19 folders that was not ruled out. ...
< - `./artifacts/t3-read-*.md` name every Markdown file of the 19 folders once (compare with `find src/superclaude/skills/<folder> -name '*.md'`), ...
< - ... The ledger holds rows for `src/superclaude/skills/ccsession-tag/session_keep.py` (the `input(` prompt) and `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` line 38.
< Do for these 19 folders ... helpers over every Markdown file of each folder ... and the 1,500-line rule of Task 3; ... one entry per ledger row not ruled out ...
< - `./artifacts/t4-read-*.md` name every Markdown file of the 19 folders once ...
< - ... `src/superclaude/skills/sc-task-protocol/SKILL.md` lines 235 to 236.
< - Ledger: ... every line of `./artifacts/t1-hits-core.txt` and `./artifacts/t1-hits-scripts.txt`, has a ledger row.
< - Read record: every Markdown file found by `find src/superclaude/commands src/superclaude/skills -name '*.md'`, ...
< - `./artifacts/t6-checks.log` shows ... zero listed places or core and script hits without a ledger row, zero Markdown files without a complete read record, ...
```

### AFTER (candidate)

```
> slug: TASK-WF-issueSummary-20261226-014623
> - A prompt inside a script counts. ... So is a printed message that puts a question or a decision to a person (... `iterplan.py` line 1707); a notice that only reports waiting is not.
> - Method, in this order. ... Then every command file and every tracked file of the 38 skill folders (`git ls-files`, so also scripts, JSON, YAML, text and extensionless files) is read in full by a helper agent on a small model ...
> - Every candidate place gets a row in the ledger ... A row is required for every place a helper listed and for every hit line of the three searches of Task 1. ...
> - A coverage row may say "never asks the user anything" only when ... every line of each of its tracked files was read.
> Then write `## How this list was made`, ... that every command file and every tracked file of the 38 skill folders was then read in full by a helper on a small model; ... It also says that a place that no search term matches and no helper lists still passes the checks. ...
> Run three searches with `git grep`, which reads every tracked file, over `src/superclaude/commands` and `src/superclaude/skills`, ...
> Create the ledger ... one row, without a disposition yet, for every line of the three hit files.
> - The three hit files exist ... one row for every line of the three hit files.
> Then add `## Asking places in command files`: one entry per stop, ... rows of one stop share its id.
> - ... The ledger holds rows for `src/superclaude/commands/cleanup.md` lines 142 to 144 and `src/superclaude/commands/task.md` line 95, each with an entry id.
> For these 19 folders ... over every tracked file of each folder (`git ls-files src/superclaude/skills/<folder>`) ... given to a helper alone, even when it is longer than the batch limit. A file with a line too long to be read whole (...) is also given to a helper alone, which reads it in consecutive byte ranges (`cut -b`) that reach its size (`wc -c`) and returns them. ...
> In `docs/designs/decide-call-sites.md` add `## Coverage: skill folders`, ... the showing of the outstanding decisions in the same file (near line 38) is an asking place with an entry.
> Then add `## Asking places in skills` with one entry per stop, ... rows of one stop share its id. ...
> - `./artifacts/t3-read-*.md` name every tracked file of the 19 folders once (compare with `git ls-files src/superclaude/skills/<folder>`), ... (byte ranges reach `wc -c`).
> - ... The ledger holds rows, each with an entry id, for `.../session_keep.py` (the `input(` prompt), the session-name prompt of `src/superclaude/skills/ccsession-tag/ccsession` (near line 2299) and `.../watch.md` line 38.
> Do for these 19 folders ... helpers over every tracked file of each folder ... the 1,500-line and long-line rules of Task 3; ... one entry per stop not ruled out (rows of one stop share its id) ...
> - `./artifacts/t4-read-*.md` name every tracked file of the 19 folders once ... (byte ranges reach `wc -c`).
> - ... `src/superclaude/skills/sc-task-protocol/SKILL.md` lines 235 to 236, each with an entry id.
> - Ledger: ... every line of `./artifacts/t1-hits-core.txt`, `./artifacts/t1-hits-wide.txt` and `./artifacts/t1-hits-scripts.txt`, has a ledger row, compared by file and line; a missing row or a `ruled out:` without a reason fails the check.
> - Read record: every command file and every tracked file inside the 38 skill folders (`git ls-files src/superclaude/skills`, without the files directly in that folder) is named in a read file with ranges that reach its line count (byte ranges reach `wc -c`).
> - `./artifacts/t6-checks.log` shows ... zero listed places or search hits without a ledger row, zero files in scope without a complete read record, ...
```

## Prior blocking findings

**F1 (the helper read left out every file that is not Markdown): resolved.**

- The read now covers "every command file and every tracked file of the 38 skill folders (`git ls-files`, so also scripts, JSON, YAML, text and extensionless files)" (line 25).
- The same wording runs through lines 27, 39, 80, 89, 100, 103 and 136.
- Long files and the one-line JSON file have a rule (line 80).
- Printed script messages have a rule (line 24). The example at `iterplan.py` line 1707 is a real `DECISION NEEDED:` message.
- The only "Markdown" left in the plan is the script search on line 41, which limits a search and not the read.

**F2 (hits of the wide search terms were compared with nothing): resolved.**

- "A row is required for every place a helper listed and for every hit line of the three searches" (line 26).
- Lines 43 and 49 create the rows.
- Line 135 names all three hit files, compares by file and line, and fails a missing row or a reasonless `ruled out:`.
- Line 39 states the limit that remains.

**F4 (known asking places passed the checks even when ruled out): resolved.**

- Lines 68, 90 and 104 require an entry id for each known place, including the session-name prompt near line 2299 of the `ccsession` script.
- Line 84 drops "judged like any other ledger row".
- Lines 64, 86 and 100 give one entry per stop.
- The reviewer read the places at `cleanup.md` 142 to 144, `task.md` 95, `watch.md` 38, `ccsession` 2299, pr-submit `SKILL.md` 359, sc-task `SKILL.md` 235 to 236, release-split `SKILL.md` 177, 228 and 374, and `interview.md` 77 to 78. Each one asks or shows something to a person, so requiring an entry does not contradict the definition. `session_keep.py` 1111 is an `input(` prompt.

## Findings

No blocking finding and no Medium finding.

**N1. Note, origin=changed, lines 43 and 41.**

- Quoted: "one row, without a disposition yet, for every line of the three hit files".
- A term with no match is written into a hit file as "no match". Such a line has no file and line number, yet the text asks for a ledger row for every line, and line 135 compares by file and line.
- Outcome: the executor can add one row marked `ruled out: no match` and the check passes. The list itself is not affected. "Every matched line" would be clearer.

**N2. Note, origin=changed, line 80.**

- Quoted: "which reads it in consecutive byte ranges (`cut -b`) that reach its size (`wc -c`) and returns them".
- `cut -b` cuts each line separately, not the file as a whole. This is exactly right for the named example, which is a single line.
- The helper also needs a shell tool to run it. A "read-only" helper with only a file reader could not, and the executor would see that at once and pick another helper type.

## Follow-up candidates

- N1: say "every matched line" for the ledger rows.
- N2: say that the byte-range rule is for one-line files and that the helper needs a shell to run `cut`.

## Covered

- **Read:** the candidate in full, `source.md`, the prior report, the saved diff and the review prompt file.
- **Consistency:** the changed lines were checked against each other across Constraints and Tasks 1 to 4 and 6.
- **Task 6 checks:** the file sets from `git ls-files`, byte-range reads, known places and one entry per stop can all be carried out as written.
- **Disk:** the skill tree lists 38 folders. `commands/README.md` has no hit for the core or wide terms. `estimate-table.json` is one line.
- **Self-check:** a fragment of every changed line was searched in the baseline and found. In the candidate most were searched and lines 26, 39, 49 and 141 were confirmed by the full read. No roles were swapped.
- **Not checked:** no commands were run, so line counts and file sizes are unmeasured. Binary content was not checked beyond file names. The command and skill files were not read through.

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "one row, without a disposition yet, for every line of the three hit files", "refs": ["Task 1", "Task 6"], "claim": "A 'no match' line in a hit file has no file and line, so the rule of one ledger row per hit file line is loosely worded for it."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "which reads it in consecutive byte ranges (`cut -b`) that reach its size (`wc -c`) and returns them", "refs": ["Task 3", "Task 4"], "claim": "The byte-range rule cuts per line and needs a helper with a shell, which the text does not say, although it works for the one-line example."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F4", "status": "resolved"}
```
