## Carried over from #470 (closed as superseded, 2026-11-24)

#470 was about the old research workflow. The workflow and its test were removed on purpose (PRs #650, #656, release #658), so #470 is closed as superseded, not as fixed. These real defects survive in the retained agents and belong to this agent evaluation:

1. `src/superclaude/agents/rf-task-builder.md:61-84` still mandates the old complex task template. The standalone task builder agent remains after the task builder skill was removed.
2. `src/superclaude/agents/rf-qa.md:307-316`: its task-integrity trigger still names the removed tech-research stage, and its header check contradicts itself. The schema line still conflicts after PR #582.
3. All eight `rf-*` agent files remain; PRs #656 and #658 kept them and deferred their future to this issue. `rf-qa` is still referenced by reflect and spec-panel, so it is not unused.

Not verified: how often these agents are called today, and the production impact of the conflict. Evidence and file lines are from a read-only review on 2026-11-24 at commit `a7ae3dd30`.
