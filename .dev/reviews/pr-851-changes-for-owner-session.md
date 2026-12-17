Two changes to PR 851 from the independent review (full report: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/pr-851-review-20261126.md). Owner approved both on 2026-11-26.

B1, fix (a): add `integration` to the first guard layer's protected branches. In src/superclaude/hooks/launch-level-guard.sh, the PROTECTED case near line 736 reads `master | main` only; add `integration`, and add it to the refusal text near line 59. Add a unit test that a push to `integration` is refused by the first layer. This makes issue 825 safe before the gate opens. Do not turn on IR7_REFUSE. Run the hook tests and make lint.

B2, wording only, no code change: the design banner, refs/claim.md and SKILL.md must not say a person approves. They should say: a prompt whose first line is /sc:implement or /task approves the Skill call, whoever sends it (the guard never reads who sent the turn). A commit or a push is never unlocked, so the risk is bounded. Also add both findings (B1 fixed, B2 reworded) to the PR text.

Rules: commit locally and push only to your own branch ironbelly/launch-gate-flip; keep the PR a draft; do not mark it ready; do not merge; Sonnet or Haiku only, never Opus.
