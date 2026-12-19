# Hypothesis: "empty prompt" is used by six gates but defined nowhere, and one definition added once to the WORKER-CONTRACT.md source, leaving all six gate sentences untouched, closes the gap

**Agent**: system-architect (run as troubleshoot-analyst, analytical lens only)
**Tier**: 2
**Timestamp**: 2026-11-30T20:01:14Z
**Cause class**: Other (specification gap in a shared contract; the screen read is a Substituted primitive that drops the style Claude Code draws)
**Claim class**: `doc_contract`
**Evidence class**: `source_static` (placement and test facts) plus `log_evidence` (Tier 1's captures, consumed as data, not re-run)
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned. No document defines "empty prompt", and the fix keeps :132, :141, :173 and :200.
runs-in=coordinator-claude-session reading orca terminal output (capture venue: capture-942, Claude Code 2.1.332, Orca 1.4.245)

## Claim

The six producers P1 (:124), P2 (:132), P3 (:139), P4 (:141), P5 (:174) and P6 (:323, with :321 and :324) depend on "an empty prompt" or "an idle, empty prompt". The term has no definition. The coordinator's only input shows a suggestion and a typed draft as the same text after `❯` (Tier 1 captures D2real-891 and D4). The right home is one definition in `/home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/core/WORKER-CONTRACT.md`, which is the only live copy. The six gate sentences stay as written, so no gate is edited. The hold-back becomes a stated rule with a stated limit, not an accident of an undefined word.

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `source_citation` | P1 `WORKER-CONTRACT.md:124`, P2 `:132`, P3 `:139`, P4 `:141`, P5 `:174`, P6 `:323` | I re-read all of these. Each gate needs an "empty prompt", or is a veto that applies when idle is not positively identified. :141 says "Without a positive idle identification, skip to A4." :173 says "Empty input ... alone is never permission to type." :200 says "screen text alone" never authorizes the listed actions. |
| E2 | `source_citation` | Glob of `**/WORKER-CONTRACT.md` | The live copies are `src/superclaude/core/WORKER-CONTRACT.md` and three frozen experiment snapshots under `.dev/experiments/346-validation/phase2/S3/inputs/installed-core/`, `.dev/experiments/346-validation/phase2/S5/inputs/evidence/repo-snapshot-8db29f11/src/superclaude/core/` and `.dev/research/346-review-loop-experiments/p13/ab1/runs/b1-r3/r2-t1b-1/ctl/src/superclaude/core/`. There is no `plugins/superclaude` copy and no `.claude/` copy. |
| E3 | `source_citation` | `src/superclaude/cli/install_core.py:28` and `:59` | The installer lists `WORKER-CONTRACT.md` in `KNOWN_CORE_FILES`. It copies `core_source.glob("*.md")` to `~/.claude/`. Delivery is `superclaude install`. `make sync-dev` is not involved, because the core files are not among the sync-dev trees. |
| E4 | `source_citation` | `tests/skills/test_worker_contract.py:19`, `:3916`, `:4007`, `:241` | `CONTRACT_PATH` points at the src file. :4007 requires the literal `idle-prompt probe shows an idle, empty prompt`. :3916 requires `wake.index(_WO_STEP2_NO_SEND) < wake.index("the idle-prompt probe")`. :241 requires the literal `an empty prompt` inside the S12 sentence. Editing :321, :323, :324 or :174 would put these pins at risk. |
| E5 | `source_citation` | `plugins/superclaude/**` (Grep) | Only path references to `~/.claude/WORKER-CONTRACT.md`, in `commands/recommend.md:116`, `commands/workflow.md:87,94`, `skills/sc-workflow-protocol/SKILL.md:55,93` and `skills/sc-recommend/refs/HOW-WE-WORK.md:361-375`. None of them restates the probe. |
| E6 | `source_citation` | `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842`, `:864`; `docs/designs/issue-watcher-status-pipelines.md:178`, `:193` | Restatements. :842 is a table row reading "empty prompt, no pending ask". I confirmed only that the tokens occur on :864, :178 and :193. Those lines are long and I did not read them in full. Both documents are Draft and marked `unknown` in doc-context.md. |
| E7 | `log_artifact` | Tier 1 captures D2real-891 and D4 (tier1-observation.md) | The suggestion row `❯ Close issue 891` and the draft row `❯ MARKER-942-DRAFT` are indistinguishable text, and `draft` is absent in all 7 reads. |
| E8 | behaviour | behaviour-definition: row 1 | Claude Code documents the suggestion, how typing dismisses it, and `promptSuggestionEnabled: false` or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false` as the off switch. It is documented for the interactive, desktop and VS Code UIs. It is not established for this version pair. |
| E9 | `source_citation` | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1826-1829` | The launch argv is `orca agent launch --agent claude --worktree path:<wt> --surface terminal --prompt <text> --json`. It carries no settings or environment argument. |

## Proposed Fix

One new paragraph in `/home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/core/WORKER-CONTRACT.md`, placed directly under the S-state table and before the "Answers and acks" paragraph (:135). That is the point after the S3 and S12 rows and before the A3 and S12 uses. It is also the earliest shared point both blocks can reference.

The paragraph defines an empty prompt as follows, drawn only from fields the captures prove:
- It is a fresh `--screen` read.
- The box row (the `❯` row between the two rule lines above the footer) has nothing after `❯`.
- There is no busy marker and no dialog text.
- Any text after `❯` counts as not empty, including a placeholder or a suggestion.
- An absent `draft` field is not evidence either way.

It then states the limit: the read cannot tell a suggestion from a draft, so the coordinator sends nothing and reports through L5, and it never types, clears or accepts anything to find out.

Files that change:
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/core/WORKER-CONTRACT.md` (one paragraph; no change to :124, :132, :139, :141, :174, :321, :323, :324)
- `/home/coder/workspaces/worktrees/IronClaude/issue-942/tests/skills/test_worker_contract.py` (new pins)

Files that need no change, and why:
- No `plugins/superclaude` mirror, `.claude/` copy or sync-dev step exists for this file (E2, E3, E5).
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:842` and `docs/designs/issue-watcher-status-pipelines.md:178,193` restate the gate with the same words. They stay accurate if the contract defines the term.
- An optional follow-up is a one-line pointer in the two docs, which is outside this scope.

Tests:
- Existing and must still pass: :241, :3916 and :4007. They stay untouched because no gate sentence is edited.
- New: one test for the definition sentence and one for the limit sentence. One test also asserts that the :132, :141, :173 and :200 phrases are unchanged.

## Confidence

Self-reported: 0.6. The card is capped at 0.65 because the incident screen was never captured, and I ran nothing.
- Evidence grounding: 0.5. The placement and test facts are read directly. The behaviour facts come from captures of a different session pair.
- Runtime check: 0.5. This is `doc_contract`, so it rests on read facts. Nothing was executed, and the pre-edit test state is unobserved.
- Symptom coverage: 0.5. The fix explains the hold-back but does not show which gate fired in the incident.
- Reproducibility fit: 0.5. The incident is not reproduced.
- Fix directness: 0.5. One paragraph is a direct fix for the gap. It does not make coordinators prompt a worker whose box shows a suggestion.
- Domain coherence: 1.0. The paragraph fits the S-table, ack timeline, S12 block and wake order without changing any approval gate or send limit.

## Risks

- The :321-324 gates (P6), the D1 placeholder and an S0 fresh worker would be treated as not empty. This is a change only if some coordinator now treats a placeholder as empty, which is UNVERIFIED.
- No gate is silently loosened. S3, A3, S12 and P6 all end up as strict or stricter than today. The gate most exposed to a silent change is S12 (:174). It uses "an empty prompt" inside a conjunction, so a stricter definition shrinks eligibility, and it must stay consistent with :241.
- If a later Orca or Claude Code version fills `draft` or adds style data, the limit sentence becomes stale.
- The "two rule lines above the footer" layout assumption is not shown for D8 or a true permission dialog.
- Ordering across the six gates: the definition must come before the first use at :124, so it goes right after the table. P2 and P4 are vetoes and are unaffected. P6 depends on the contract-wide pin at :3916, so :321 stays untouched.

## If I'm wrong, it's probably because...

The incident session's read carried a field that separates a suggestion from a draft, so the real defect is a coordinator misjudgement and not a missing definition. The other candidate is a different gate, for example a stale-evidence S11 hold.

## Falsification standard

No discriminating falsifier established. I have no grounded same-session prediction pair beyond Tier 1's. The suggestion-versus-draft question in Tier 1's discriminator is the one that could refute the "cannot tell" sentence. For this placement claim the checks are the existing pins at :241, :3916 and :4007, which must still pass after the edit.

## Evidence classification

- **Claim class**: `doc_contract`, because it concerns a documented contract and where its definition belongs.
- **Evidence class**: `source_static`, plus consumed captures. Placement, installer and test facts come from Read and Grep.
- **Runtime check performed?**: no. I have no shell, and I consumed the captures as data.
- **If REFUTE verdict, coverage statement**: not applicable (AFFIRM). Not inspected, and capable of changing the verdict: the full text of the three long restatement lines, whether `~/.claude/` copies are updated by a test, and the incident screen.

## Alternatives considered

- Turn suggestions off for worker sessions (`promptSuggestionEnabled: false` or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false`, behaviour-definition: row 1). No such site exists in this repo. Grep over `src`, `plugins`, `scripts`, `docs` and `tests` found no `promptSuggestion` or `PROMPT_SUGGESTION`. The only launch code I located, `orca_worktree.py:1826-1829`, sets neither a setting nor an environment variable. Orca's `worker-start` and the ccsession-orca wrapper are outside what I read, so a site there is UNVERIFIED. I do not recommend editing any of this. It does not fit the issue's stated scope ("tell a suggestion from a draft only when reliable evidence permits; otherwise send nothing"). It would not cover person-started or already-running sessions, and it changes session behaviour, not the coordinator's rule.
- Edit each of the six gate sentences. Rejected: it multiplies the edit surface and risks the pins at :241, :3916 and :4007.
- Put the definition in the technical reference or the design doc. Rejected: both are Draft and unknown in currency, and neither is installed to `~/.claude/` where coordinators read the contract.

## Grounding gaps

- I did not read the full text of the long matching lines at `SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:864` and `issue-watcher-status-pipelines.md:178,193`. Only the tokens are confirmed.
- I did not verify that the three experiment snapshots are inert. I assumed they are frozen inputs, from their paths.
- I did not look for a test that compares the installed copy to the src copy. The 12 hits for `WORKER-CONTRACT.md` in `tests/skills/test_worker_contract.py` all concern the src path or brief text.
- The incident's screen text and versions were never captured. Diagnosability is partial, per Tier 1.
- Codegraph and Augment were not used, as instructed.
