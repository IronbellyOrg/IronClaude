```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.63
citations_total: 79
citations_revalidated: 79
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
verdict: FAIL
finding_counts: {blocking: 3, label_high: 0, medium: 3, note: 2}
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 79`: every one of the 79 citations was re-read, although the count is above 20.
> - `citations_dropped: 0`
> - `citations_dropped_extrapolated: 0`
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

# Second review of the plan for issue 919 (the ranked list of places where Decide could be called)

## In plain words

Background: this is the review of the replacement plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/TASK-WF-issueSummary-20261226-011224.md` before any work starts. The plan is for one new file, `docs/designs/decide-call-sites.md`: a ranked list of the places where a command or skill stops to ask the user something, so the owner can pick where Decide (`/sc:decide`, the tool that recommends an answer to an open decision) should be called. The first plan failed its review and was rebuilt; this plan fixes those four faults. Two reviewers on different models read it against its source text, a debate merged their findings, and every citation was read again. The verdict is FAIL with three blocking findings, three Medium findings (real weaknesses that do not block) and two notes.
What each answer does: No answer needed. The workflow that ordered this review repairs the plan itself, on a copy, and reviews the repaired plan again.
Risks: the reviewers did not read the command and skill files through, so the review rests on the plan's own wording and on a sample of files. The repair makes the small-model helpers read about two and a half times as much (138 more files with 61,106 lines); a helper can still overlook a place that no search term matches, and no check catches that.

## Inferred requirements (Pass 2)

The source has no numbered requirement ids, so 16 requirements were taken from its text. All 16 quotes match their cited lines. "Source" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md`.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "The list covers every command file and every skill, and says so for the ones that never ask the user anything." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:17` | Task 1 (0.67); at risk, see F1 and F2 |
| INF-002 | "Every entry names its file and step, so a reader can open it." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:18` | matched (0.71) |
| INF-003 | "The places are ranked, with a short reason for the top five." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:19` | Task 5 (1.0) |
| INF-004 | "No command, skill or agent file is changed by this issue." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:20` | Task 6 (1.0) |
| INF-005 | "The list ends with the one question for the owner: which of these places get a Decide call, and is the call automatic." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:21` | Task 1 (0.89); one option is incomplete, see F6 |
| INF-006 | "Review every command file under `src/superclaude/commands` and every skill under `src/superclaude/skills`, and write one list of the places where one of them stops to ask the user a question or puts a set of decisions to them." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:37` | Task 1 (0.84); not met in substance, see F1 and F4 |
| INF-007 | "For each place record the file and step; what is asked, and whether it is a matter of fact, a choice between stated options, or something only the owner may settle; what a Decide call would gain and cost; and whether today's basic Decide setting is enough, or the place needs the deeper runs (issue 1720) or the planned quick mode (issue 1140)." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:37` | no mechanical match; covered by the plan's Constraints (plan line 31) |
| INF-008 | "Rank the places by value and name the three to five to do first." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:37` | Task 5 (0.86) |
| INF-009 | "Wiring Decide in, calling it automatically and changing Decide itself are out of scope." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:37` | no mechanical match; covered by the plan's Constraints (plan line 20) |
| INF-010 | "The fix keeps the searches first (the coordinator's direction for this issue: find the asking places with searches first; helpers that read files run on a small model; never two large models on the same job), widens the search terms, and adds a read of every command file and of every file of every skill folder by a helper on a small model that lists the asking places." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:65` | Task 1 (0.71); not met for files that are not Markdown, see F1 |
| INF-011 | "The search-only wording must go from every part of the plan, including what the delivered file says about how it was made." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:65` | no mechanical match; met for Markdown, not for other files (plan lines 39 and 80), see F1 |
| INF-012 | "The plan must define the check for missed places: what is saved, what is compared, and what fails." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:65` | no mechanical match; the check exists (plan lines 26 and 135) but leaves out the wide hits, see F2 |
| INF-013 | "It must say whether a prompt inside a script counts, for example `src/superclaude/skills/ccsession-tag/session_keep.py` line 1111." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:65` | Task 3 (0.69); plan line 24 |
| INF-014 | "The new plan must write those lines itself, one line per option of the closing question." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:66` | Task 1 (0.70) |
| INF-015 | "The new plan must compare only this branch's own changes (three dots: `origin/integration...HEAD`) and keep the status listing for unsaved and new files." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:67` | Task 6 (0.72) |
| INF-016 | "The new plan must use the full wording in its goal, entry rules and entry checks, and say what counts as putting a set of decisions to the user." | `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md:68` | no mechanical match; met by plan lines 16 and 23; its example place can still be ruled out, see F4 |

Mechanical coverage over the 16 rows is 0.6875 (eleven matched). Rows dropped by the evidence validator: none.

## Findings

"Plan" below is `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/TASK-WF-issueSummary-20261226-011224.md` (143 lines); "source" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/source.md`. The INV numbers are rows of `adversarial/adversarial/invariant-probe.md`, the record of the debate's fault-finder.

### Finding F1: The helper read leaves out every file that is not Markdown

- **Grade:** Blocking (Missing): a read the source requires is narrowed, and a folder can be recorded as never asking without its scripts being read. Reviewer labels: CRITICAL (reviewer 1) and MAJOR (reviewer 2); the debate settled on MAJOR. Raised by both reviewers.
- **Location:** plan lines 25, 27, 80, 100, 136 and 141
- **Spec section:** source line 65 (INF-010, INF-011); source line 37 (INF-006)
- **Evidence:** the source asks for "a read of every command file and of every file of every skill folder by a helper on a small model" (source line 65). The plan says "every Markdown file in scope is read in full by a helper agent on a small model" (plan line 25) and "Files that are not Markdown are covered by the script search of Task 1" (plan line 80). A coverage row may say "never asks" when "every line of each of its Markdown files was read" (plan line 27), and the final read-record check tests "every Markdown file" (plan line 136). The tracked files of `src/superclaude/skills` are 259 Markdown files and 138 others.
- **Default remediation:** every tracked file of the 38 skill folders, including scripts, JSON, YAML, text and extensionless files, is read in full by a small-model helper under the same batch, range and re-read rules; searches stay first and stay leads only; no large-model reader is added. The repair also has to (a) build the file set from the tracked files and run the searches with a tool that reads every tracked file (INV-001); (b) say how a file is handled that line ranges cannot describe or that is longer than a batch: `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` is one very long line and `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` has 3,116 lines (INV-003); (c) say what counts in a script: a printed question or decision for a person counts (`src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1707`), a notice that only reports waiting does not (INV-007); (d) change plan lines 24, 25, 27, 39, 80, 89, 100, 103, 136 and 141 together (INV-005).
- **[INFERRED] notes:** [INFERRED] The count of 61,106 lines in the 138 files that are not Markdown is the orchestrator's count from one command and was not re-read line by line. Reviewer 1's example of a missed asking place (a release script's waiting notice) was withdrawn in the debate: the script reports that it waits and asks nothing. The finding rests on the source's wording, not on a proven miss.

### Finding F2: Hits of the wide search terms are compared with nothing

- **Grade:** Blocking (Decision): correcting it changes what the plan's check for missed places compares, a check the source names, and the "never asks" rows rest on it. Reviewer label MAJOR. Raised by reviewer 1 (calibrated at 0.82); the advocates split, and the fault-finder graded it blocking, narrowly.
- **Location:** plan lines 26, 43, 49, 135 and 141
- **Spec section:** source line 65 (INF-012); source line 17 (INF-001)
- **Evidence:** the plan requires a ledger row "for every place a helper listed, for every hit of the four core search terms of Task 1 and for every hit of the script search of Task 1" (plan line 26). The 17 wide terms, such as `prompt user` and `y/n`, are saved (plan line 41) and given to the helpers as leads (plan line 58), but the final check compares only helper-listed places and "every line of `./artifacts/t1-hits-core.txt` and `./artifacts/t1-hits-scripts.txt`" with the ledger (plan line 135). A wide hit that a helper overlooks leaves no row, and the file can be recorded as never asking while the saved evidence shows the hit.
- **Default remediation:** give every line of all three hit files a ledger row; compare the three hit files and every helper-listed place with the ledger by file and line; fail on a missing row, a missing disposition, or `ruled out:` without a reason. Change plan lines 26, 39, 43, 49, 135 and 141 together. State the limit that remains: a place that no term matches and no helper lists still passes.

### Finding F3: The "named once" criterion fails after one file is read again

- **Grade:** Medium. Reviewer label MAJOR, raised as blocking by reviewer 1 (calibrated at 0.50). Its own advocate conceded that "cannot pass" was too strong, and the fault-finder graded it Medium: a passing path exists, and the content of the delivered list does not change.
- **Location:** plan lines 58, 67, 89 and 103
- **Spec section:** source line 65 (INF-012)
- **Evidence:** "A file whose answer does not show ranges that reach its last line (`wc -l`) is read again" and each answer is saved "unchanged" (plan line 58). The criteria require that the read files "name each of the 46 files once" (plan line 67; the same for the skill folders at plan lines 89 and 103). A re-read of one file saved to a second read file names that file twice.
- **Default remediation:** require that each file is named at least once and that its latest answer is complete; say how a re-read is named and which answer is the latest (INV-006).

### Finding F4: The known asking places pass the checks even when they are ruled out

- **Grade:** Blocking (Decision): the acceptance checks pass while places the source names as real asking places are absent from the list. Reviewer label MAJOR. Raised by reviewer 1 (calibrated at 0.83); both advocates graded it blocking.
- **Location:** plan lines 68, 84, 90 and 104
- **Spec section:** source lines 65 and 68 (INF-006, INF-016)
- **Evidence:** the criteria say "The ledger holds rows for" the known places (plan lines 68, 90 and 104), and a row's disposition may be "`ruled out:` with a reason" (plan line 26). The place the source gives as its example, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:38` ("Whenever you show the outstanding decisions", source line 68), "is judged like any other ledger row" (plan line 84). Nothing requires that a helper found these places, so a row proves nothing about what a helper found.
- **Default remediation:** require an entry id on the row of each known place: `src/superclaude/skills/sc-release-split-protocol/SKILL.md:177`, `:228` and `:374`; `src/superclaude/commands/cleanup.md:142` to `:144`; `src/superclaude/commands/task.md:95`; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:359`; `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md:77`; `src/superclaude/skills/sc-task-protocol/SKILL.md:235` to `:236` (line 243 of that file calls it "the review question"); the `input(` prompt of `src/superclaude/skills/ccsession-tag/session_keep.py` near line 1111; and `watch.md:38`, whose entry is the showing of the outstanding decisions. Drop "judged like any other ledger row". Write one entry per stop, with the rows of one stop sharing its id, because plan lines 64 and 86 now ask for one entry per row (INV-004). Add the session-name prompt of the extensionless script in `src/superclaude/skills/ccsession-tag/` (near line 2299) as a known place; no script search term matches it (INV-002). Change plan lines 64, 68, 84, 86, 90, 100 and 104 together.
- **[INFERRED] notes:** none; the report re-read each known place.

### Finding F5: Read ranges with gaps pass

- **Grade:** Medium (both advocates). Reviewer label MAJOR, not blocking.
- **Location:** plan lines 27, 67, 89, 103 and 136
- **Evidence:** the checks ask only that "the ranges read reach the line count that `wc -l` prints" (plan line 67) and "ranges that reach its line count" (plan line 136), while plan line 27 relies on "every line" having been read. A helper's reported ranges are also a claim and not proof.
- **Default remediation:** require ranges with no gap from line 1 to the last line, and say in the delivered file that the read record is the helpers' own report.

### Finding F6: The option "Other places" leaves half of the closing question open

- **Grade:** Medium (both advocates). Reviewer label MAJOR, not blocking.
- **Location:** plan lines 37 and 128
- **Spec section:** source line 21 (INF-005)
- **Evidence:** the closing question asks "which of these places get a Decide call, and is the call automatic" (source line 21). The option `Other places` is "the owner names the places, and each becomes its own issue" (plan line 37) and says nothing about automatic or on request.
- **Default remediation:** have the option say that the owner names the places and, for them, whether the call is automatic or on request.

### Notes

- F7 (note, wording): "The list recommends and decides nothing for the owner" (plan line 28) and "The block recommends and decides nothing" (plan line 128) can be read as forbidding the `Recommend` line that plan line 128 itself requires. Clearer: the list recommends, and decides nothing.
- F8 (note): the review's own coverage table has no row for "remove duplicate decision stops" (source line 29, part of the worker effort estimate). The plan already merges stops already entered for another file (plan lines 86 and 100). Nothing in the plan changes.
- Notes from the fault-finder, none blocking: pinned line numbers of the known places can move if the branch takes in newer commits (INV-009); a `__pycache__` folder under `src/superclaude/skills` would add a 39th folder name to the disk check of plan line 133 (INV-010); a trivial `ruled out:` reason still passes (INV-008).

## How the review ran

- Tier 2 (two reviewers plus debate), forced because the source has no numbered requirements (0 parsed, 16 inferred); the first calibration was 0.66.
- Reviewer 1: analyzer persona, pinned to `claude-sonnet-5-6`; the harness reported `claude-gw-tier1b[1m]`. Reviewer 2: qa persona, pinned to `claude-haiku-5-5`; the harness reported `claude-gw-tier2[1m]` and its self-report names another vendor. Identity is therefore unverified and no claim of verified independence is made.
- Blind calibration of the cards: 0.65 and 0.60 (mean 0.63). The calibrator runs on the same model class as reviewer 1, so calibrator diversity is degraded.
- Reviewer 1 cited many plan lines 25 too high, because it counted the lines of its brief file. The citation pre-check flagged 7 of 30 citations (`panel/precheck.json`). The debate corrected the numbers; this report cites the corrected lines, and reviewer 1's script example was dropped.
- Debate (`adversarial/adversarial/debate-transcript.md`): 9 of 10 difference points agreed. The advocates split on whether F2 and F3 block; the orchestrator settled it on the fault-finder's verdicts (F2 blocking, F3 Medium). The fault-finder found no serious unaddressed point and seven medium ones (INV-001 to INV-007), which are carried into the remediation of F1 to F4.
- A panel step ran out of order (the reviewer panel was resolved before the first-pass calibration finished); Tier 2 was already forced, so nothing changed.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 79` = 0.01

## Recommendations

### Recommendation R-001: Extend the helper read and its check to every tracked file of the skill folders

- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-011224/TASK-WF-issueSummary-20261226-011224.md` (repaired on a copy)
- **Change:** as in the remediation of F1, items (a) to (d).
- **Verifier:** the re-review finds no sentence that limits the helper read or the read-record check to Markdown, and finds the rules for long and single-line files and for script messages.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Give every wide hit a ledger row and compare all three hit files

- **File:** the same plan
- **Change:** as in the remediation of F2.
- **Verifier:** the Ledger check of Task 6 names all three hit files, and Task 1 creates rows for all three.
- **Linked deviation(s):** F2
- **Priority:** P0

### Recommendation R-003: Require an entry id for each known asking place, one entry per stop

- **File:** the same plan
- **Change:** as in the remediation of F4.
- **Verifier:** the criteria of Tasks 2 to 4 say "carry an entry id" for the known places, and the entry rule says one entry per stop.
- **Linked deviation(s):** F4
- **Priority:** P0

### Recommendation R-004: Repair the three Medium findings in the Medium pass

- **File:** the same plan
- **Change:** "at least once, latest answer complete" with a naming rule for re-reads (F3); gap-free ranges from line 1 (F5); the `Other places` option says whether the call is automatic (F6).
- **Verifier:** the final review finds each of the three changes.
- **Linked deviation(s):** F3, F5, F6
- **Priority:** P1
