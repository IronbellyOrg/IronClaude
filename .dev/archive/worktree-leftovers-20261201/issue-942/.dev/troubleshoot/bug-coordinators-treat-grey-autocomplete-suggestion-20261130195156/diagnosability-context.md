# Diagnosability Context Card (run 2)

**Issue**: Coordinators treat the grey autocomplete suggestion in a worker input box as unsent user text and do not prompt the worker
**failing_component**: src/superclaude/core/WORKER-CONTRACT.md
**Verdict**: partial (run 1: insufficient; recomputed after the captures)
**Complexity**: trivial (unchanged: one file in scope, no intermittent or performance keywords, no multi-module trace)
**Hard-stop fired**: false
**Round**: 2 of 3 (authoritative store: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/diagnosability-rounds.json)
**Captured bytes (failing run)**: n/a for the incident (never captured); 7 raw screen reads from a different session pair are the observation corpus (tier1-observation.md)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | no | Still no required record of a held-back message (wave1_6-branch-A.md: WORKER-CONTRACT.md:165 logs sends; :107 one run-note line per message ID, no hold reason). |
| Where | partial | Six written gates can produce "send nothing" (producers.md P1-P6). The captures show all six read the same input: a screen `tail` whose prompt row is `❯ <text>` for a suggestion and for a draft alike. Which gate fired in the incident is still unknown. |
| Why   | partial (was no) | Observed: on Claude Code 2.1.332 and Orca 1.4.245 the read carries no `draft` field and no style field, so the box text cannot be classified from the read (D2real-766, D2real-891, D4). The incident session's version pair is unknown. |

## Branch A / Branch B

Reused from run 1 (wave1_6-branch-A.md, wave1_6-branch-B.md; `degraded: true`): no logger or error reporter governs this decision, and no log configuration exists for it. The source files are unchanged (HEAD aa48fb18e).

## Sufficiency rubric application

Run 1 fired S10 (no instrumentation near the symptom site) → insufficient. Recomputed this run: S14 considered first. The style of the box text exists in Claude Code's own render, and the Orca screen read drops it (no style field in `tailRows`), which is the S14 pattern; but its site is outside this repository (no `file:line` known), so S14 is recorded as the observed mechanism of the diagnosis, not applied as an instrumentation verdict. S10 still describes the coordinator's own decision (nothing records what it read or why it held back), but the datum the diagnosis needs, what the read returns for each input-box state, is now captured with provenance. Net verdict: partial.

## Implication for diagnosis confidence

Existing instrumentation: none for the decision itself; the captures supply what the read returns for five states (placeholder, empty, two worker-session suggestions, typed draft, busy, question dialog).
Gap that remains: the incident's screen text and versions; a suggestion captured in the disposable session itself; a suggestion and typed text together (D6); a real permission dialog (the capture session is in bypass mode).
Consequence: the mechanism "the read cannot tell a suggestion from a draft" is observed for one version pair; a claim that it holds for the incident is an inference.

## Tasklist reference

/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/diagnosability-tasklist.md
