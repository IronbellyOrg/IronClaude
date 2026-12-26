```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.79
citations_total: 46
citations_revalidated: 46
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 46`: the re-read set is the whole set (46 of 46: 21 table rows and 25 other citations), so nothing was left unread.
> - `citations_dropped: 0`: drops observed.
> - `citations_dropped_extrapolated: 0`: population estimate.
>
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

# Review of the plan for issue 1228 before any work starts

## In plain words

Background: This is a review of the plan to add one sentence to the "Dual surface" paragraph of the repository's CLAUDE.md, saying that core documents (files such as HOW-WE-WORK.md that are installed straight into the home folder) have no copy in a project's `.claude/` folder. Two independent reviewers read the plan against the issue summary, and their two reports were then argued against each other and merged.
What each answer does: One point is for the coordinator. The issue's narrowed text says a primitive "names only" the home path. Installed commands already name a second, labelled path under `src/superclaude/core/`, which the same rule section allows. Answer "keep the word only": the new sentence would contradict those commands and the "Allowed" bullet. Answer "drop the word only": the sentence says to name the home path and that no `.claude/` copy exists, and nothing else has to change.
Risks: The plan as written would pass its own checks while leaving out half of what the issue summary asks for. The repaired sentence leaves 2 or 3 spare bytes under the file's size limit, so any other change to CLAUDE.md on the development branch could push the file over the limit.

## Verdict

FAIL: one blocking finding, one Medium finding, one Note. The review is marked partial because the debate's fault check raised one high-severity point (the word "only") that the two advocates did not debate; it is carried into finding 1 as a constraint on the repair.

Confidence 0.79 is the mean of the two blind re-grades of the reviewer cards (0.81 and 0.76). The single first-pass card was re-graded at 0.74.

Coverage: all 3 quoted requirement lines of the summary are matched by the plan's one task (1.0). Counting the 21 requirement sentences found by the second reading pass as well, 12 of 24 are matched by word overlap (0.5). Word overlap is a rough measure: reviewer 2 read the plan against all 21 rows and found one real gap among the unmatched ones (finding 2), and reviewer 1 found one gap in a row the overlap counted as matched (finding 1).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | It asks for one sentence in the project's rule explaining that core documents stay in the home folder only. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:11 | matched (Task 1, 0.6667) |
| INF-002 | A separate permission gap remains: today's tests protect the exact rule text, and changing their saved reference requires the owner's approval under those tests. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:12 | unmatched (0.3529) |
| INF-003 | Do not silently change that test or raise its limit. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:13 | unmatched (0.4) |
| INF-004 | Assuming the latest comment's narrower home-only scope is used, add the core-document exception to the dual-surface paragraph and check for tracked copies; do not change primitive references or sync-dev. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:18 | matched (Task 1, 0.6087) |
| INF-005 | Run verify-sync and the existing primitive lookup test, and check that the diff contains only the intended rule clarification; assume no unrelated baseline failures require repair. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:19 | unmatched (0.3158) |
| INF-006 | Answer and resolve the Codex review thread on pull request 1227 using the clarified rule; assume repository permissions permit resolution. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:20 | unmatched (0.1875) |
| INF-007 | Add one sentence to the "Dual surface" paragraph explaining that core documents have no project `.claude/` copy and are named only by their home path. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:28 | matched (Task 1, 0.8667) |
| INF-008 | Do not add fallback paths, change installed source or plugin references, or change the sync-dev recipe. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:28 | matched (Task 1, 0.6364) |
| INF-009 | The dual-surface paragraph of `CLAUDE.md` states in one sentence that core documents are home-only: they have no project `.claude/` copy, and a primitive names only `~/.claude/<FILE>.md` for them. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:32 | matched (Task 1, 0.9375) |
| INF-010 | Any other tracked copy of that paragraph says the same. Check: `git grep -n "Dual surface"`. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:33 | matched (Task 1, 0.75) |
| INF-011 | No reference in `src/superclaude/` or `plugins/superclaude/` is changed, and `make sync-dev` is unchanged. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:34 | matched (Task 1, 0.7778) |
| INF-012 | `make verify-sync` and `uv run pytest tests/skills/test_primitive_dual_surface_lookup.py -q` pass. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:35 | matched (Task 1, 0.9167) |
| INF-013 | The Codex thread on pull request #1227 is answered with the new sentence as the reason and resolved. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:36 | unmatched (0.3) |
| INF-014 | This is a one-sentence rule edit. Do not add a fallback path to any primitive, and do not make `make sync-dev` copy core documents. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:38 | matched (Task 1, 0.9286) |
| INF-015 | If the owner comments that he wants the fallback after all, stop and restore the original wider issue text. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:38 | unmatched (0.4) |
| INF-016 | Implementation is blocked on settling the protected-rule test: `tests/core/test_project_claude_md_absolute_rules.py:20,28-42,70-74` compares this whole section against an exact fingerprint and explicitly requires approval before refreshing it. Its lines 90-105 also enforce an 18,846-byte ceiling. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:40 | unmatched (0.3333) |
| INF-017 | This finding does not authorize changing the test or broadening the one-sentence scope. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:40 | unmatched (0.375) |
| INF-018 | This recipe stays unchanged; verify-sync is the requested consistency check. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:47 | unmatched (0.375) |
| INF-019 | Lines 20-105 protect the rule's exact text and the whole file's byte size. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:49 | unmatched (0.5) |
| INF-020 | This is the review location, not a file to edit. All primitive and plugin references stay unchanged. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:50 | unmatched (0.3333) |
| INF-021 | The Codex finding to answer and resolve after the rule edit. | .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:51 | unmatched (0.3333) |

All citations in this table are to `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md`. In the findings below, "source.md" is that file and "the plan" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/TASK-WF-issueSummary-20261226-033745.md`.

## Findings

### Finding 1 (Blocking, Missing): the planned sentence states one of the two facts the summary asks for

- **Location:** .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/TASK-WF-issueSummary-20261226-033745.md:34
- **Spec lines:** .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:28 and .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:32
- **Evidence:** The summary asks for a sentence "explaining that core documents have no project `.claude/` copy and are named only by their home path" (source.md:28), and its Done-when item repeats both facts (source.md:32). The plan's sentence is "Core docs are home-only: no project copy." (plan line 34), and the acceptance check pins that exact string (.dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/TASK-WF-issueSummary-20261226-033745.md:46), so the check passes with the second fact missing.
- **Why blocking:** a required statement named by the summary is absent in substance, and correcting it changes an acceptance check (plan line 46) and the expected quote of the after-merge step (.dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/TASK-WF-issueSummary-20261226-033745.md:57). Reviewer 1 raised it; reviewer 2's advocate conceded it in both debate rounds.
- **Constraints on the repair (from the debate's fault check):**
  - The repaired sentence must not use "only" in a way that outlaws the labelled fallback that installed commands already name: src/superclaude/commands/graph.md:16, src/superclaude/commands/impact.md:15 and src/superclaude/commands/explain.md:55 each say "the labelled fallback is `src/superclaude/core/CODEGRAPH.md`", and the "Allowed" bullet of the same rule section (CLAUDE.md:97) permits a labelled in-checkout fallback after the global path. The summary forbids changing those files (.dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:34).
  - The repair also reaches the plan's Goal (.dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/TASK-WF-issueSummary-20261226-033745.md:15) and the test-comment instruction (.dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/TASK-WF-issueSummary-20261226-033745.md:39).
  - Measure the file size again after the branch is up to date with the development branch: the limit is set at tests/core/test_project_claude_md_absolute_rules.py:93.

### Finding 2 (Medium): the stop rule of the summary has no line in the plan

- **Location:** .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/TASK-WF-issueSummary-20261226-033745.md:17
- **Spec line:** .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:38
- **Evidence:** The summary says that if the owner comments that he wants the fallback after all, the work stops and the wider issue text is restored (source.md:38). The plan's Constraints (lines 17 to 24) hold no such line.
- **Why not blocking:** the summary records that no such comment had appeared, so no current decision or check changes. Reviewer 2 graded it blocking and reviewer 1 minor; both advocates settled on Medium.
- **Repair:** add a constraint: before the first edit, check the issue for such a comment; if there is one, stop and tell the coordinator, who restores the issue text (the worker may not write on the issue).

### Finding 3 (Note): one blocked check of the summary has no row in the coverage table

- **Location:** .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/TASK-WF-issueSummary-20261226-033745.md:57
- **Spec lines:** .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:51 and .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/source.md:57
- **Evidence:** The summary says the live state of the review thread could not be verified (source.md:51, source.md:57). The plan's after-merge step (line 57) already checks the thread's reply and resolved state, so nothing in the plan changes.

## Checked and found sound

- The owner's quoted permission in the plan's Constraints matches .dev/issues/1228/next-steps.md:13 word for word; the chat itself was not readable.
- The planned line, the stored fingerprint entry, the older comment and the size limit are where the plan says they are.
- CLAUDE.md is 18,785 bytes by a byte count made during this review, so 61 bytes are free under the limit of 18,846.
- CLAUDE.md:96 is the only maintained copy of the paragraph.

## Review method and limits

- Two reviewers on different model classes (sonnet, haiku) were given the same plan and summary. One reviewer pinned to the haiku class described itself as a GPT model, so the identity of that reviewer is uncertain. The class of the model that wrote the plan is unknown, so this review does not claim the reviewers differ from it.
- The two reports were merged by a structured debate (two advocates, two rounds, one fault check, scored base selection). All five debated points were agreed. Files: `.dev/reflect/pre-issue-1228-20261226034005/adversarial/`.
- The code index was not fresh, so file search and reading were used.
- No test, lint or sync command was run by this review.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 46` = 0.00

## Recommendations

### Recommendation R-001: State both facts in the planned sentence, without the word "only"

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/TASK-WF-issueSummary-20261226-033745.md
- **Change:** Replace the sentence at lines 34, 46 and 57 (and the wording of lines 15 and 39) with one that names the home path and says no `.claude/` copy exists, for example ``Core docs: name `~/.claude/<FILE>.md`, no `.claude/` copy.`` (59 bytes with its leading space, measured; new size 18,844).
- **Verifier:** `wc -c CLAUDE.md` prints at most 18846 after the edit on an up-to-date branch; the plan's acceptance check quotes the new sentence.
- **Linked deviation(s):** Finding 1
- **Priority:** P0

### Recommendation R-002: Add the stop rule as a constraint

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261226-033745/TASK-WF-issueSummary-20261226-033745.md
- **Change:** Add to Constraints: before the first edit, check the issue for an owner comment asking for the fallback; if present, stop and tell the coordinator.
- **Verifier:** Re-read of the Constraints section shows the line.
- **Linked deviation(s):** Finding 2
- **Priority:** P1
