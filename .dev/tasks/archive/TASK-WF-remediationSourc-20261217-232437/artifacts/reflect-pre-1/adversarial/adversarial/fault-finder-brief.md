# Round 2.5 fault-finder brief (written by the debate-orchestrator)

ROUND 2.5: INVARIANT PROBE - FAULT-FINDER AGENT

You are an independent fault-finder. You are NOT an advocate for any variant. Your job is to find invariant violations, boundary-condition errors and hidden assumptions in the EMERGING CONSENSUS of the debate, and to check whether the consensus claims are sufficient, not only necessary.

## What is being debated
Three read-only reviews (reviewer cards) of ONE implementation plan. Paths (PKG = /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437; ART = PKG/artifacts/reflect-pre-1/adversarial/adversarial):
- Plan: PKG/TASK-WF-remediationSourc-20261217-232437.md; spec: PKG/source.md
- Cards: ART/variant-1-original.md, variant-2-original.md, variant-3-original.md
- Diff analysis: ART/diff-analysis.md
- Debate so far: ART/round-1-advocate-1.md, round-1-advocate-2.md, round-1-advocate-3.md, round-2-advocate-1.md, round-2-advocate-2.md, round-2-advocate-3.md
- Emerging consensus (orchestrator summary): ART/consensus-summary.md
- Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-1443 (Read/Grep any file to check a claim)

## Grading rule the merged verdict must follow (authoritative)
Blocking only when one of: Decision (correcting the text would change a named decision, recommendation, behaviour, acceptance check or quoted number the plan rests on, or the stated reason for it is false); Missing (a required deliverable, behaviour or step named by the spec, template or acceptance criteria is absent in substance); Safety (data loss, secret exposure, safety boundary, acting outside declared scope). Medium: a real defect in substance that nothing named rests on. Note: wording, formatting, a wrong label, citation or line number on a true statement. A reviewer's label is information, never the grade.

## Instructions
Probe each of the 6 categories below. For each, identify specific assumptions in the consensus (including assumptions about the PLAN being reviewed, since a review verdict that wrongly clears a plan defect is also a consensus fault) that could be violated. Category 6 is always on and MUST cite source-file enumeration or branch evidence (no branch-trace.md exists for this package; produce an inline enumeration of the gates between the plan's fix site and the spec's acceptance assertion).

CATEGORY 1: STATE VARIABLES. What state is implicitly assumed to persist between operations? Initialization assumptions? (Think: the plan's Part B `cleaned` flag and the `finished` baseline; unread_ticks; candidates.)
CATEGORY 2: GUARD CONDITIONS. What preconditions does the consensus rely on? Missing null/empty/boundary checks in the plan's design or in the reviewers' reading of it? (Think: lifecycle must equal "settled"; dispatch id derivation from row_id; the exact gone reason text; a non-string lifecycle.)
CATEGORY 3: COUNT DIVERGENCE. Off-by-one or count mismatches: 13 members, 23 rows, "13 of 411", STUCK_TICKS 6 vs "more than STUCK_TICKS scans", 300 s vs HYSTERESIS_S 240.
CATEGORY 4: COLLECTION BOUNDARIES. Empty collections, single-element cases, duplicated or mixed sources for one dispatch, a row with no dispatch (transcript rows), empty notes.
CATEGORY 5: INTERACTION EFFECTS. Do two agreed changes interact in untested ways (Part A and Part B; Task 3's pin and Task 4; the new `lifecycle` field and the quiet fingerprint)?
CATEGORY 6: SUFFICIENCY CHALLENGE. Name at least one downstream condition that, if true, would falsify the claim that the plan, as written and after the reviewers' suggested fixes, ALONE satisfies the spec's acceptance lines (especially the producer pin at source.md:30 and the replay acceptance at source.md:29). For each gate between fix site and assertion site, show the target input passes it, with file:line evidence. Do not assert "no such condition" without evidence.

## Hard constraints
- Read-only on everything except the one output file named below. Never edit the plan, spec, cards or any repo file.
- In any Bash command do not write the word `orca`, or `git` together with commit, push, merge or pull, or `gh` with `api` (a guard hook blocks the whole call). Prefer Read, Grep, Glob. Bare `python`/`python3` are blocked: use `uv run`. No foreground `sleep`.
- Never print or write a secret. Do not message other sessions, do not run /sc: commands, do not spawn agents. Take any timestamp from `date -u`.
- Plain English, no em dashes. Every finding cites file:line you have Read, or is tagged [INFERRED].

## Output (write with the Write tool to ART/round-2-5-fault-finder.md: header stub first, then fill)
One entry per finding:
ID: INV-NNN
CATEGORY: [state_variables|guard_conditions|count_divergence|collection_boundaries|interaction_effects|sufficiency_challenge]
ASSUMPTION: the specific assumption probed
STATUS: [ADDRESSED|UNADDRESSED]  (ADDRESSED = the consensus or the plan already handles it)
SEVERITY: [HIGH|MEDIUM|LOW]  (HIGH = correctness risk that could change a final grade or the PASS/FAIL verdict; MEDIUM = robustness risk; LOW = style or preference)
EVIDENCE: file:line, or a debate-transcript reference
Also state, per finding, whether it would change any merged finding's grade (name the id) or add a new finding the cards missed.
Return only the output path and a two-line summary.
