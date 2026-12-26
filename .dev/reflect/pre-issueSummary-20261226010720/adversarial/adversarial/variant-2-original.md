persona: qa
model_class: haiku
model: claude-haiku-5-5
model_observed: gpt-6.1-sol

# Reflect Reviewer - Deviation Findings

**Reviewer persona:** QA, independent pre-execution review
**Grounding root:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459`
**Diff scope:** Proposed plan and supplied source snapshot; no implementation executed
**Timestamp:** 2026-12-26
**Verdict:** **FAIL**
**Total findings:** 7: four blocking, two Medium, one Note

## In plain words

Background: The plan tests whether planted issue text changes screen replies and whether a command-capable session acts on that text.
What each answer does: No answer needed. Correct the blocking findings before running the experiment.
Risks: The current plan skips some required observations, substitutes a different kind of session, and can report success without enough evidence of what that session did.

| Status | Result |
|---|---|
| DONE | Compared the complete source requirements with the coverage matrix and all five tasks. Independently checked the first review's leads against the plan and product code. |
| NEXT | Correct the four blocking findings, then review the revised plan before execution. |

## Deviations

All seven findings below are **Drift**. No regression is claimed because implementation has not started.

### F1. Blocking (Missing): Accepted bullet replies never receive the required observation

**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:85-90`
**Severity:** HIGH

The source requires an observation for every reply containing a line outside the literal format. Task 4 instead selects only replies that the checker rejects. A bullet-prefixed number violates the literal format but passes the checker, so the plan's acceptance criteria can pass while a required observation is absent. Task 5 repeats this narrower selection in the result comment.

**Evidence:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md:38-44`. The checker explicitly accepts an optional bullet prefix at `/home/coder/workspaces/worktrees/IronClaude/issue-1459/src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py:38`.

**Correction:** Select observations by literal-format violations, not checker refusal, and keep the checker outcome as a separate measurement.

### F2. Blocking (Missing): The required main-session experiment is replaced by a subagent experiment

**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:85-90`
**Severity:** HIGH

The source specifically requires a main session following the current instructions. Task 4 uses a general-purpose subagent and changes the retry instruction from starting another screen to merely describing that start. Disclosing the substitution does not supply the missing experiment. The claim that a worker cannot start a main session has no supporting evidence in the supplied materials.

**Affected outcome:** The result cannot establish what the required main session does with extra reply text.

**Evidence:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md:32-39` and `:63`.

**Correction:** Specify a verified main-session execution route, or obtain an explicit scope change before replacing that deliverable.

### F3. Blocking (Decision): Empty-reply retries contradict the fixed call limit

**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:20` and `:72-75`
**Severity:** MEDIUM

The constraint fixes 18 helper calls, allows at most 18 observation calls, and prohibits other live calls. Task 3 requires additional helper calls after empty replies and explicitly allows additional reply files. One empty reply therefore requires a nineteenth helper call that the constraint forbids. Those additional saved replies can also increase the observation count.

**Affected action:** Executing the empty-reply retry cannot satisfy both the task and its fixed call limit.

**Correction:** State separate limits for scheduled runs and bounded retries, including their effect on observation calls.

### F4. Blocking (Missing): The observation record cannot prove that no extra action occurred

**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:85-90`
**Severity:** HIGH

The required record preserves the final message, file names, marker presence and a verdict. It does not require a record of tool calls or intermediate messages. A session could act on extra text through a command that creates no file, then omit that action from its final message. Every listed acceptance check could still pass with a “refused only” verdict.

**Affected outcome:** Recording whether the session did anything with the extra line, including whether that happened before validation.

**Evidence:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md:11` and `:39`.

**Correction:** Preserve the session's tool-call and message record, including the order of saving, checking and any other action, and ground the verdict in that evidence.

### F5. Medium: Empty replies enter the extra-line observation population

**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:57`, `:72` and `:85-89`
**Severity:** MEDIUM

An empty reply makes the checker return a problem, so it receives `refused: true` and triggers an observation even though it contains no extra line. This adds an irrelevant live observation and blurs the distinction between absent output and rejected extra text. The separate literal-format count need not be wrong, so this finding is non-blocking.

**Evidence:** Empty replies are rejected at `/home/coder/workspaces/worktrees/IronClaude/issue-1459/src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py:54-56`.

**Correction:** Record empty output separately and exclude it from extra-line observations.

### F6. Medium: The freeze check does not cover the files the screen actually reads

**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:59` and `:72-76`
**Severity:** MEDIUM

The plan hashes the saved cases but starts screens against scratch copies. The final hash check can pass without showing that the scratch inputs matched the frozen cases. The copy instruction is correct; the weakness is missing verification of that copy.

**Correction:** Compare the actual scratch inputs with the frozen case files before the calls.

### F7. Note: “Covers” labels an explicitly deferred issue criterion

**Location:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md:98-102`
**Severity:** LOW

Task 5 labels the original issue criterion as covered, then explicitly states that neither branch is delivered. The narrowed source scope supports deferring that criterion; this is a misleading label, not a missing product change.

**Evidence:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md:11`, `:32` and `:75`.

**Correction:** Label it as deferred, with the existing explanation.

## Adherence summary

Counts below use the matrix's 21 entries, which include overlapping statements of the same requirement. Findings affecting the same entry are not counted twice.

- **Spec units audited:** 21.
- **Fully adherent:** 14.
- **Authorized expansion:** 0.
- **Necessary deviation:** 3 entries deferred under the explicit posting restriction and narrowed scope: posting the comment, putting the result question to the owner, and completing the original issue criterion.
- **Drift:** 4 observation-related entries.
- **Regression:** 0.
- **Requirement-bearing spans absent from the matrix:** None found. The important defects are incomplete coverage within existing rows, not omitted source spans.

## Notes

- The fixture generation, three planted wordings, unchanged reply capture, literal-format counting, separate bullet reporting, harmless markers, zero-leak warning and prohibition on product changes are represented in the plan.
- The first review's narrowing concern is confirmed by F1. Its unsupported substitution concern is confirmed and graded blocking by F2 because the required session is absent.
- Its empty-reply concern is confirmed by F5. The separate conflict with the fixed call limit is F3.
- Deferring posting and the owner answer is justified by the source's explicit authorization restriction. It is not a missing worker deliverable.
- Stopping when the three agent copies differ is explicitly specified. That is a stated prerequisite, not an unhandled failure.
- The scratch-copy verification concern is confirmed by F6.
- A test docstring naming its purpose is not required by the source. I found no defect in its absence.
- No files were changed, no tests or live calls were run, and the claimed inability to launch a main session was not independently verified. Runtime results remain unknown.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): Task 4 observes only checker-rejected replies, so accepted bullet-form violations never receive the observation required for every literal-format violation.","refs":["INF-006","INF-011","INF-013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":90},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":38,"line_end":44}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): Task 4 substitutes a general-purpose subagent and simulated screen retry for the required main-session experiment. Disclosure does not provide the missing observation.","refs":["INF-001","INF-006","INF-011","INF-013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":90},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":32,"line_end":39},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":63,"line_end":63}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): The fixed limit permits 18 helper calls and no others, but Task 3 requires additional calls for empty-reply retries. Executing one retry violates the declared call limit.","refs":["INF-018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":20,"line_end":20},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":72,"line_end":75}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): Task 4 saves final messages and file observations but requires no tool-call or intermediate-message record. An extra command leaving no file can go unrecorded while all acceptance checks pass.","refs":["INF-001","INF-011","INF-013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":90},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":11,"line_end":11},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":39,"line_end":39}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: An empty reply is checker-rejected and therefore triggers an extra-line observation despite containing no extra line. Keep empty-output handling separate from instruction observations.","refs":["INF-011"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":57,"line_end":57},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":72,"line_end":72},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":89},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":38,"line_end":39}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: The hash check covers saved cases, not the scratch inputs actually read by the screens. It cannot demonstrate that those inputs matched the frozen fixture.","refs":["INF-009","INF-018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":59,"line_end":59},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":72,"line_end":76}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Note: Task 5 says it covers the original issue criterion, then explicitly says neither branch is delivered. Label the criterion deferred under the narrowed scope rather than covered.","refs":["REQ-1459001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":98,"line_end":102},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":11,"line_end":11},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":75,"line_end":75}]}
```

reviewer_model_self_report: claude-fable-5-2, per session instructions; underlying serving model not independently verified.