# Repo claims verification (R-001 to R-025)

Provenance: the verifier agent (haiku, read-only, independent of every variant) could not write files and returned the table inline in three messages. The orchestrator saved it here. R-001 to R-008 are condensed from its first message (all VERIFIED); R-009 to R-025 are verbatim. Result: 18 VERIFIED, 6 FALSE, 1 UNVERIFIABLE. "FALSE" for a proposed path means it does not exist today, not that proposing it is a defect.

## R-001 to R-008 (all VERIFIED, condensed)
- R-001 The exemplar exists with five decision headings (lines 7, 36, 50, 64, 78 of `.../handoff/03-EXEMPLAR-decision-pack.md`). Qualification: line 3 says Decision 1 appears twice (first written and re-evaluated), so it is not five uniform independent cards.
- R-002 The counterexample has unexplained labels (75%, Q17, Q9, "Item 9"), five bundled recommendations, no option tables, no flip conditions (`.../handoff/04-COUNTEREXAMPLE-original-summary.md` lines 8 to 14).
- R-003 Process evaluation section 6 lists seven root causes (`.../handoff/02-PROCESS-EVALUATION.md` lines 66 to 74).
- R-004 Q9, Q11, Q17, Q18 are ACCEPTED defaults; the legend is at `origin/integration:.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md:79`; ACCEPTED rows at lines 91, 93, 99, 100; Q19 ANSWERED at line 101; BRIEF.md:12 says "Q17 (owner, accepted)" (the mislabel). Numbering note: the ORIGINAL issue list's item 3 (summaries, links, named steps) matches Q19; this is not exemplar Decision 3 (two numbering systems).
- R-005 Old process figures (five agents, about two minutes each, about 4 of 40 claims checked, 407 of 407 identical) are documented historical figures, not reproduced.
- R-006 The what-if changed E at 75% to staged D at about 70% (exemplar lines 19, 21, 32).
- R-007 The exemplar repeats Decision 1 with a revised recommendation (line 3; lines 19 to 34).
- R-008 The dashboard example includes the no-sweep-facts default, shared-store evaluation and an undefended report-parsing option ("Nobody defended C").

## R-009 to R-025 (verbatim)
R-015 | FALSE | Project copy always second in dual-surface lookup | /home/coder/workspaces/worktrees/IronClaude/Coordinator/CLAUDE.md:96. True instead: project agents first; installed skills first.
R-017 | FALSE | Existing owner-login flag establishes ironbelly as sole owner | git grep --owner-login across origin/integration source/tests/plugins: no matches. True instead: proposed flag; existing approver list proves no sole owner.
R-019 | FALSE | Existing Decide test directory | ls /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/decide: missing. True instead: proposed path; targeted origin/integration tree also empty.
R-020 | FALSE | Existing Decide fixtures and protocol test | ls /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_decide_protocol.py: missing. True instead: both paths proposed; uv run pytest is established.
R-021 | FALSE | Existing implemented Decide default run directory | ls /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/decide: missing. True instead: proposed default; no Decide implementation found.
R-024 | FALSE | Output style literally forbids compressing decision deliverables | /home/coder/.claude/output-styles/pragmatic.md:33. True instead: disk deliverables exempt from chat limits; quoted rule absent.
R-022 | UNVERIFIABLE | GitHub supports conditional revision writes for issue bodies | git grep origin/integration for If-Match/expectedRevision: no matches. True instead: no local implementation; GitHub capability not tested, gh prohibited.
R-009 | VERIFIED | Finding grader prohibits file reading despite Read tool | /home/coder/.claude/agents/finding-grader.md:12; line 4 grants Read, line 26 requires JSON lines. Instruction boundary, not tool removal.
R-010 | VERIFIED | Evidence validator passes command citations through unchecked | /home/coder/.claude/agents/evidence-validator.md:71. Default unverified-by-policy pass-through does not degrade status; reexecution unreachable with current toolset.
R-011 | VERIFIED | Issue worker pins model without spawn override | /home/coder/.claude/agents/issue-worker-t1.md:11. Pin claude-gw-tier1b at line 6; spawn must omit model.
R-012 | VERIFIED | Review ledger skill and script are installed | /home/coder/.claude/skills/sc-review-ledger/SKILL.md:9. Glob independently found its scripts/review_ledger.py.
R-013 | VERIFIED | Adversarial protocol has distinct merge execution step | /home/coder/.claude/skills/sc-adversarial-protocol/SKILL.md:310. Separate Step 5, not necessarily separately callable public command.
R-014 | VERIFIED | Project primitives missing while installed copies readable | ls project adversarial skill and evidence-validator paths: missing. Both installed copies Read successfully. Current condition verified, historical attempts not reconstructed.
R-016 | VERIFIED | Proposed installation roots follow existing layout conventions | /home/coder/workspaces/worktrees/IronClaude/Coordinator/CLAUDE.md:86. Decide files absent; legends subtree proposed, not universally required.
R-018 | VERIFIED | Git and gh binaries installed; fork convention established | ls -l /usr/bin/git /usr/bin/gh: executable. git show succeeded; gh not run, authentication untested.
R-023 | VERIFIED | Proposed Decide primitives and scripts not already present | Glob repository/installed primitives plus targeted git ls-tree and exact git grep origin/integration: no named Decide files.
R-025 | VERIFIED | Launch brief lists eleven required questions | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/00-LAUNCH-BRIEF.md:22. Eleven numbered entries through line 32.

## What the result means for the spec
- Project-copy lookup is not "always second": agents read project first, skills read installed first (CLAUDE.md:96).
- The installed evidence-validator passes command citations through without degrading status (R-010), so it cannot be the claim-check agent as is.
- The finding-grader is blind by instruction, not by tool removal (R-009): "tool-free" needs a spawn with no Read tool or a prompt-only batch.
- No owner-login flag exists (R-017); owner identity must be an explicit input.
- Conditional (compare-and-swap) issue-body writes are unverified (R-022): the recording stage needs an honest race disclosure.
- No Decide file, test or default run directory exists today (R-019, R-020, R-021, R-023): all are proposals.
- Output style does not contain a rule forbidding compression of decision deliverables (R-024); it exempts disk deliverables from chat limits.
