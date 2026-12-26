review: 2 of 4

## Step 1: evidence block

Source: `/tmp/diff-1796-c1.txt`, the coordinator's `diff -w` of the original plan (baseline) against the revised plan (candidate).

Candidate: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-140429/TASK-WF-issueSummary-20261225-140429.md`
Baseline: `.dev/tasks/archive/TASK-WF-issueSummary-20261225-133455/TASK-WF-issueSummary-20261225-133455.md`
Prior report: `.dev/reflect/pre-issueSummary-20261225133729/REPORT.md`

BEFORE (baseline)

```text
< slug: TASK-WF-issueSummary-20261225-133455
< ## Phase 3: The estimator is told to write once
< ## Task 3: Tell the estimator to write `output.md` once, complete, and that it may read it back
<
< Covers: REQ-1796001
<
< In `src/superclaude/agents/issue-estimator.md`, change the read rule in step 2 of the Job section (line 28, "Apart from the two input files, never read anything under `.dev/` or `.claude/`") so that it also excepts the agent's own `output.md`, and change the write instruction of step 4 (line 30) or the rule "Write your file" (line 51) to say: write `output.md` one time with the complete pieces; never write a placeholder, a stub or a skeleton first, even when another instruction in the session says to create a stub before filling a file; if the file already exists and must be replaced, read it with the Read tool first, then write the complete content. Keep the wording that `tests/skills/test_issue_estimate_agent.py` pins (lines 157-176): the only file names in the body are `input.md` and `output.md`, the phrase "two input files" stays, `<D>/estimate/<run-id>/output.md` appears exactly once, no `.json`, no word "table", and no tool name `Edit`.
<
< Acceptance criteria:
< - The agent file states that the estimator should normally write the completed output once and may read its own output file, and still forbids every other read under `.dev/` and `.claude/` apart from the two input files.
< - `uv run pytest tests/skills/test_issue_estimate_agent.py tests/agents/test_agent_frontmatter_policy.py -q` passes.
< - The frontmatter of the agent file (lines 1-13) is unchanged.
< - Start state: none, launch path unchanged: src/superclaude/agents/issue-estimator.md:12
<
< ## Phase 4: The placeholder-first sequence ends with a finished file
<
< ## Task 4: Add a test of the placeholder-first sequence across the guard and the read-before-overwrite check
< - The real claim run on a machine is not run in this task; `./artifacts/t4-note.md` states that it needs a reinstall of the installed guard by the coordinator and has not been observed.
```

AFTER (candidate)

```text
> slug: TASK-WF-issueSummary-20261225-140429
> ## Phase 3: The placeholder-first sequence ends with a finished file
> ## Task 3: Add a test of the placeholder-first sequence across the guard and the read-before-overwrite check
> - The real claim run on a machine is not run in this task; `./artifacts/t3-note.md` states that it needs a reinstall of the installed guard by the coordinator and has not been observed.
>
> ## Phase 4: The estimator is told to write once
>
> ## Task 4: Tell the estimator to write `output.md` once, complete, and that it may read it back (waits for the owner's yes)
>
> Depends on: Task 3
>
> Covers: REQ-1796001
>
> (M1) Waits for the owner's yes: `tests/agents/test_agent_frontmatter_policy.py` pins a sha256 of the agent file's text below the frontmatter (the estimator's row, line 303), and changing the pin needs the issue 769 owner's yes. That test file is outside the issue's allowed files, so the question covers it too. If there is no yes when this task is reached, stop and report. With the yes, change the agent file and that one row.
>
> In `src/superclaude/agents/issue-estimator.md`, change the read rule in step 2 of the Job section (line 28, "Apart from the two input files, never read anything under `.dev/` or `.claude/`") so that it also excepts the agent's own `output.md`, and change the write instruction of step 4 (line 30) or the rule "Write your file" (line 51) to say: write `output.md` one time with the complete pieces; never write a placeholder, a stub or a skeleton first, even when another instruction in the session says to create a stub before filling a file; if the file already exists and must be replaced, read it with the Read tool first, then write the complete content. Keep the wording that `tests/skills/test_issue_estimate_agent.py` pins (lines 157-176): the only file names in the body are `input.md` and `output.md`, the phrase "two input files" stays, `<D>/estimate/<run-id>/output.md` appears exactly once, no `.json`, no word "table", and no tool name `Edit`.
>
> Acceptance criteria:
> - The agent file states that the estimator should normally write the completed output once and may read its own output file, and still forbids every other read under `.dev/` and `.claude/` apart from the two input files.
> - (M1) In `tests/agents/test_agent_frontmatter_policy.py`, only the `issue-estimator` row changes, to the sha256 of the new text.
> - `uv run pytest tests/skills/test_issue_estimate_agent.py tests/agents/test_agent_frontmatter_policy.py -q` passes.
> - (M1) `make sync-dev` followed by `make verify-sync` reports no drift after this edit, and nothing under `.claude/` is staged.
> - The frontmatter of the agent file (lines 1-13) is unchanged.
> - Start state: none, launch path unchanged: src/superclaude/agents/issue-estimator.md:12
```

## Prior blocking finding

**M1** (editing the estimator's instruction text breaks a test that stores a fingerprint of that text): **resolved**.

The candidate now does each thing M1 said was missing:

- **Names the stored fingerprint.** It is the estimator's row at `tests/agents/test_agent_frontmatter_policy.py:303`. I read the file and the row is on that line.
- **Names the approval.** The issue 769 (start-up token trim) owner must say yes, which matches lines 3-5 of the test file. The candidate says to stop and report without it.
- **Names the extra file.** The test file is outside the issue's three allowed files (`.dev/issues/1796/issue-body.md:78`), and the candidate says the owner's question covers it.
- **Makes the check passable.** One criterion updates that row to the new fingerprint, so the pytest command that includes this test can pass.
- **Orders the work safely.** The agent text change is now the last task, so the guard fix and its tests need no approval.

## What the change touches

- **Task order.** The new Task 3 (the placeholder-first test) does not depend on the agent text, so running it before the text change works. Its references to Tasks 1 and 2 are still correct.
- **Note file name.** The rename from `t4-note.md` to `t3-note.md` matches the new task number, and the candidate has no other use of the old name.
- **Other locks on the agent file.** I searched outside `.dev`, `.claude` and `docs` and found no second stored fingerprint.
  - The claim's pre-run check compares the project copy of the agent byte for byte with the installed or source file (`src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1863-1875`). It holds no fixed fingerprint.
  - I found no plugin copy of this agent that would also need the edit.

## Findings

No blocking findings.

**F1** (note, origin=changed). The new criterion says "only the `issue-estimator` row changes". Other refreshed rows in that test file carry a comment quoting the owner's yes (for example lines 254-256 and 311-314). Someone following the criterion literally would leave that record out. No test or acceptance check depends on it.

## Follow-up candidates

- F1 (note): let the row change include a comment quoting the owner's yes.

The prior report's five Medium findings (M2 to M6) and its one note (M7) are left for the separate Medium pass, as instructed. I did not re-check or mark them.

## What I covered

- **Read in full:** the candidate, the baseline, the prior report, the coordinator's diff, the candidate's `source.md`, the fingerprint test, the estimator agent file and the issue body.
- **Read in part or searched:** the pre-run check, its tests, the agent wording test and the Makefile's sync steps.
- **Self-check:** I searched both plan files for the quoted changed lines. All quoted AFTER lines are in the candidate and all quoted BEFORE lines are in the baseline. The long instruction paragraph was matched by search, which did not print it, and I compared its text by reading both files.
- **Not done:** I ran no commands, so no tests ran and no file fingerprints were computed. That includes the sha256 of the three input files and whether the current stored row matches the current agent text.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "only the `issue-estimator` row changes, to the sha256 of the new text.", "refs": ["REQ-1796001"], "claim": "Following the criterion literally leaves out the comment recording the owner's yes that other refreshed rows in the test file carry."}
{"prior": "M1", "status": "resolved"}
```
