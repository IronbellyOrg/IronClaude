persona: qa
model_class: opus

# Reflect Reviewer 2 (qa): plan review card

**Verdict: FAIL** (2 Blocking, 7 Medium, 0 Note)

I read the plan, `source.md`, the live source and the existing tests in the issue-1700 worktree. I also checked record shapes in local transcripts with read-only searches. I ran no tests.

Short names used below:
- **plan**: `/home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-193623/TASK-WF-issueSummary-20261224-193623.md`
- **source**: `source.md` in the same folder
- **asks.py**: `/home/coder/workspaces/worktrees/IronClaude/issue-1700/src/superclaude/cli/sweep/asks.py`
- **decision_ingest.py**: `/home/coder/workspaces/worktrees/IronClaude/issue-1700/src/superclaude/cli/asks/decision_ingest.py`

## Findings

| id | Severity | Grade | Claim | Evidence | Fix |
|---|---|---|---|---|---|
| R2-1 | HIGH | Blocking (Decision): affects Task 4's rule for accepting a late result | Task 4 requires the text's last line to be `[exited with code 0]` after line numbers are removed. Real whole-file Reads end with one more numbered but empty line, so the last line is empty. Built as written, the rule ignores every real Read, and the background-output case stays broken. The tests can still pass, because the recorded shape they must use never mentions that extra line. | Plan, Task 4 rule paragraph and first criterion. `artifacts/codegraph-grounding.md:29` says only that the Read holds the trailer. All 15 numbered Read results I sampled end this way. Example: `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/18463093-73b4-43af-8e19-1244bc3ea652.jsonl:2204` holds `1\tACTIVITY n=1\n2\t\n3\t[exited with code 0]\n4\t`. | Say "its last non-blank line". Add the trailing empty numbered line to the recorded shape, and require the Read test to use it. |
| R2-2 | HIGH | Blocking (Decision): affects Task 3's "empty never answers" rule, reused by Tasks 4 and 5 | When a command prints nothing, Claude Code can record `(Bash completed with no output)`, not empty text. Under Task 3 that is "every other text", and it matches neither `_PENDING_RESULT` nor `_SENT`, so it answers the question. An ask or `ask --resume` whose output is redirected to a file would close with no answer seen. The planned test uses only empty text, so it passes while this fault remains. | Plan, Task 3 bullets 1 and 3. The Constraints say empty text answers nothing. Patterns: asks.py:272-275 and 358-362. Recorded text: `/home/coder/.claude/projects/-home-coder-workspaces-Coder/7c1fa634-2b82-4c8d-8478-db376a53a5af.jsonl:3257`. This is the earlier blocker at source:67. | Treat that exact text as empty in the Task 3 function. Test it for an ask's own result and for a resume. |
| R2-3 | MEDIUM | Medium: | Task 4's rejection tests omit two shapes its text names: a job still running (no trailer at all) and the empty-file placeholder. The only trailer rejection tested is exit code 1. Code that rejects only non-zero trailers would pass and could accept partial output. The rule itself is clear, so this is a test gap. | Plan, Task 4 second criterion; source:65. | Add a whole Read with no trailer, and a Read returning the empty-file reminder. Both must leave the ask open. |
| R2-4 | MEDIUM | Medium: | With a notice, a late reply may answer any ask waiting when the notice was read. Suppose question 1 is out and a background check is running. Its reply arrives, question 2 is sent, and only then is the notice recorded. The reply closes question 2, because the code picks the latest waiting ask. The tests cover only an ask sent after the notice. | Plan, Task 4 "A reply first seen in a late result". Latest-ask choice: asks.py:463-468. Risk named at source:13. | Use the asks waiting when the job's own start result arrived, with or without a notice. Otherwise name this as a limit. Test an ask sent between job start and notice. |
| R2-5 | MEDIUM | Medium: | Task 5 treats any later check reply with the same words as a resumed answer as the same reply. Short answers repeat often. If question 1 is resumed with `A` and question 2 is really answered `A` through a check, question 2 stays open, although today it closes. The guard also covers only resumes. An answer read from a background ask's output (Task 4) could reappear in a check and close a second question. | Plan, Task 5 second paragraph; today's behaviour at asks.py:461-468; source:76. | Let each returned answer suppress at most one reply id, and apply this to late ask results too. State the remaining limit. |
| R2-6 | MEDIUM | Medium: | Task 1's third criterion says both asks stay listed with a person's reply "between the two records". That holds only when the ask comes first. When the Write comes first, the reply settles the file question, so only the Bash ask is listed. The preceding criterion introduces exactly that order. | Plan, Task 1 criteria 2 and 3. The later-reply drop is at asks.py:609-613. | Limit the sentence to the ask-first order. Expect one ask, the Bash one, for the Write-first order. |
| R2-7 | MEDIUM | Medium: | Task 1 stops a notice from settling a file question, but `has_human_reply` still counts a notice as a person's reply. In a transcript over 4 MiB, backward reading can stop at a notice and report coverage as known, while an open file question sits before the cut. The plan says `probes.py` needs no change and does not name this limit. | asks.py:830-836; `/home/coder/workspaces/worktrees/IronClaude/issue-1700/src/superclaude/cli/sweep/probes.py:1111-1125` and `:1174`. | Use `_ends_exchange` in `has_human_reply` with one test, or name the limit. |
| R2-8 | MEDIUM | Medium: | Task 2 fixes two-pass duplicates only when the shell ask is read first. If the printed copy is read first and the shell ask second, two events are still recorded, because `_repeats_pending` returns early for anything but a marker. The source names only the first order, so this is an unstated limit. | decision_ingest.py:907-908; existing shortcut note at 816-817; source:66. | Name the reverse order as a limit, and narrow the shortcut note instead of leaving it stale. |
| R2-9 | MEDIUM | Medium: | The combined check with issue 1685 (the work letting Decide answer workers) can be met by a note alone. It also requires wording in a pull request that does not exist when Task 5 finishes. A local `ironbelly/issue-1685` branch exists, so a trial combination may be possible now. | Plan, Task 5 fourth criterion; source:46; `/home/coder/workspaces/IronClaude/.git/refs/heads/ironbelly/issue-1685`. | Fetch first. If 1685 is unmerged, run both test folders on a throwaway merge with its branch, or record why not. Move the post-merge run to `## After merge`. |

## Earlier blocking findings

| # | Earlier finding | Resolved? |
|---|---|---|
| 1 | Late read counted too widely | Yes in the rule: only a whole Read or plain `cat` of a finished, successful job counts. As worded it now also rejects real Reads (R2-1), and two rejection tests are missing (R2-3). |
| 2 | Question read in two passes recorded twice | Yes for the reported order. The reverse order remains (R2-8). |
| 3 | Empty output settled a question | **No.** Literal empty text is handled, but the recorded no-output text still settles it (R2-2). |
| 4 | Notice dropped a question file written before it | Yes for transcripts read whole. A long-transcript gap remains (R2-7). |
| 5 | Plain answer `1` rejected | Yes. Only a JSON object holding a `result` object gets the JSON rule, and `1` is tested. |
| 6 | No combined check with issue 1685 | Partly. A check is named, but a note can satisfy it (R2-9). |

## Coverage audit

- **Missing requirements:** I found no requirement in `source.md` that is absent from the matrix.
- **Rows marked "none":** all have a home in the plan. INF-002 is Task 1. INF-003 is Tasks 3 to 5. INF-004, INF-005 and INF-015 are in the Constraints. INF-013 is in Task 4.
- **Tests that must fail first:** by reading the code, the Task 1 and Task 2 tests would fail today, as would Task 3's answered-JSON test. The Task 4 and Task 5 positive cases would too.
- **Existing tests:** the Task 1 reference-loop scenes contain no background notices, so that change should not break them.

**Confidence (self-reported): 0.90**

Not checked: whether the existing test suites pass today, what Orca itself prints, and what issue 1685's branch changes. The main risk is R2-1: the new tests could pass while real background output is still ignored.
