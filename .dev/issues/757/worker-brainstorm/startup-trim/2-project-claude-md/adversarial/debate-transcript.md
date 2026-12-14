# Debate transcript (inline, one agent, separate written steps)

## Steelman before critique
- P1 at its best: it is the only one that removes rule-adjacent bulk without touching rule text, and nested CLAUDE.md is the documented on-demand mechanism. Biggest saving.
- P2 at its best: lowest risk. Every cut is content a guard never relies on, and the golden-hash test makes the guard stronger than today.
- P3 at its best: the rules are verbose (PR section 4.5 KB); shorter rules may be followed better (docs: long files reduce adherence).

## Critique
- P1: (a) moving two ABSOLUTE RULES into a nested file replaces an always-loaded rule with a conditional one. The docs say nested files load when Claude reads files in that directory; a Write that creates a new file in src/superclaude without a prior Read may not trigger it (UNVERIFIED). That is a silent weakening, which the owner's rule forbids. (b) Subagents that never read under src/superclaude lose the rule. (c) `.claude/rules` is not available (gitignore). Reject the nested move; keep the docs move.
- P2: leaves 19.9 KB; does not compact Project Structure, Plugin Override or Dev Workflow, which are derivable or hook-enforced. Extend it in a second stage (this becomes option C).
- P3: rewriting rule sentences cannot be proven equivalent by a test; the PR rule exists because a default silently burned the owner (PR 558). Wording drift is the exact failure the hash test would flag, so P3 either fails its own guard or needs a human review per sentence. Reject for now; offer as an owner-gated option.

## Scores (0-5, risk weighted double)
| | Saving | Risk (double) | Provability | Total |
|---|---|---|---|---|
| P1 | 5 | 1x2=2 | 2 | 9 |
| P2 | 3 | 5x2=10 | 5 | 18 |
| P3 | 4 | 2x2=4 | 2 | 10 |
P2 wins; merged result = P2 stage 1, then P2 plus the safe parts of P1 (docs move, Project Structure, Dev Workflow, Plugin Override condensed to two lines because a hook and .gitignore enforce it) as stage 2.

## Merge decisions
1. Rules byte-identical (sections for skill invocation, never stage .claude, .dev/tasks, PR target, no hardcoded paths, and the worktree section). The only edit inside them: drop the "Required Commands" block (duplicate of the user-level UV rule).
2. Removed text is appended verbatim to an archive heading in docs/developer-guide/technical-architecture.md, so nothing is lost.
3. Nested CLAUDE.md and rewrite of rule prose go to the owner as optional later steps.
