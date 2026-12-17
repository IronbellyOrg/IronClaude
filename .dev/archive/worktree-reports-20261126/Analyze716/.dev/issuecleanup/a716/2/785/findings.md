# Findings: issue #785 (C4) Load Orca's own orchestration skill at run time

Checked against master `f2894fc44` (worktree HEAD, 2026-11-24). Read-only. Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`.

## Relevancy

The need is real but not urgent, and nothing it needs exists yet.

- No coordinator skill, command or `superclaude coordinator` verb exists on master. `ls src/superclaude/skills` shows only `sc-closeout-protocol`, `sc-issue-protocol`, `sc-sweep-protocol` among the coordinator-adjacent ones, and `src/superclaude/commands` has no `coordinator.md`. A search of the checkout for `sc-coordinator-protocol` and `sc:coordinator` finds nothing outside `.dev/`. The plan says the same: SPEC.md:62 ("NOT BUILT anywhere | Coordinator command and skill ...") and SPEC.md:178 (row 8, skill `sc-coordinator-protocol`, NOT BUILT).
- So today a coordinator runs only on the rules in `src/superclaude/core/WORKER-CONTRACT.md` (section 4, WC-16 at line 288) plus the launch prompt in the Coder image. Nothing tells it to run `orca skills get orchestration`. The 2026-11-24 comment on #716 says the same ("nothing tells it to load Orca's orchestration guide"). I could not read the Coder launch prompt (another repository): UNVERIFIED.
- `orca skills get orchestration` works today: it printed a 215-line guide on 2026-11-24, with the "Canonical supervised loop" at lines 103-131 (checked in this run). `~/.claude/skills/orchestration/SKILL.md` is a 68-line discovery stub that says the full guide is served by the `orca` binary, so a coordinator can already load the guide by its own choice. What is missing is a rule that makes it do so and fail closed.
- WORKER-CONTRACT.md:7 already says the contract never copies Orca verb syntax because the preamble comes from the running Orca version. That is the same principle C4 states ("no copy of Orca's skill text in IronClaude"), so the premise still holds.
- No PR delivers it: the umbrella's backlog review (2026-11-24) found no dedicated implementation PR, and a `gh pr list` search for coordinator titles shows only docs and the older Plan B (#591) and observer (#514) PRs.

## Value

- Gives: the coordinator reads the version-matched supervised loop and task-spec rules at start, so it follows the Orca version that is actually installed instead of rules remembered from an earlier version. The fail-closed escalation stops a coordinator that has no guide from running blind.
- Depends on it: nothing hard. C5 (#786) reads better with it, and the umbrella review (#716) puts it in Phase 1 (C1, C2, C4, C6). The 2026-11-24 maintainer comment also asks for C1 and C4 first.
- Without it: the coordinator keeps working from WORKER-CONTRACT.md and Orca's stub, which is what it does now. The damage is a rule gap, not a crash: for example #755 shows a coordinator that created extra Runs because the only guidance it saw was Orca's "bind one Run" line.
- Risk to weigh: a run-time load adds a second source of rules (the item itself says so). The value holds only if the precedence rule (WORKER-CONTRACT and the plan win) is written into the step and tested.

## Contradictions

- Plan stage order: SPEC.md:498 puts the `/sc:coordinator` command and skill in stage S14, which needs S13 (the `refuse(argv)` substrate, SPEC.md:497) merged first. The umbrella's review point 6 says "No item starts before its stage has landed". So C4 cannot start before S13 and C1 land, even though the umbrella lists it in "Phase 1". This is an ordering conflict, not a design conflict.
- Wording: the item says "wave 0". The plan has stages S0-S17, not waves (the same wording flaw is flagged in C6's own watch-out text, #787). The step must be named against the stage that holds it.
- Precedence: the item's own watch-out says that if Orca's text and WORKER-CONTRACT disagree, the contract and the plan win (FR-40, SPEC.md:242; FR-26, SPEC.md:228). WORKER-CONTRACT.md:7 and `.dev/.../DECISIONS.md` D08 (name `coordinator`, FR-62 at SPEC.md:319) are consistent with that. No contradiction as long as the step states the precedence.
- Launch guard (UNVERIFIED): `src/superclaude/hooks/scripts/launch-level-guard.sh:495-506` lets a level-limited launched session run only a short list of `orca` words; `orca skills get` is not in it and would hit the `*)` branch (line 502, class ESCAPE). If the standing coordinator ever runs under that guard, its start step would be refused. I did not establish that the coordinator runs under the guard (the guard is for launched claim sessions), so this is open.
- Source of "R38" quoted in the 2026-11-24 comment ("R38 keeps the name /sc:coordinator and drops only the rows adopted from 655"): I could not find `R38` anywhere in the plan folder (SPEC.md, DECISIONS.md, debates). UNVERIFIED. The name decision itself is in D08 (DECISIONS.md "Winner: HYBRID ... command `/sc:coordinator`").
- Otherwise none found after reading SPEC.md lines 62, 178, 228, 242, 319, 497-499, DECISIONS.md D08 and the D08 VERDICT.md:33.

## Conflicts with other open issues

Checked with `gh issue list --state open`.

- #782 (C1, skill layout): blocked by. The step lives in a skill that C1 creates.
- #786 (C5, Run lifecycle): overlap. Both are start-of-run duties; C4's guide load must precede C5's `run-current` / `run-use` / first `worker-start`.
- #787 (C6, verb list): overlap. The loaded guide can widen the verbs; C6's list is the check on that.
- #783 (C2, STOP codes): blocks the fail-closed part. The "returns nothing" escalation needs a named STOP code.
- #755 (Orca Runs created by default): related. It asks WORKER-CONTRACT.md to state Run rules; a loaded guide that says "bind one Run" is part of the cause. No duplicate.
- #761 and #770 (watcher/coordinator gap check, claim handoff): #761 point 4 raises the same fact ("nothing tells it to load Orca's orchestration guide"); #770 lists C1 and C4 as out of scope. No duplicate; #761 is a discussion issue.
- #716: parent.

## Recommended priority

P2. The coordinator works without it today and the step cannot start before the skill (C1) and the S13/S14 stages exist; it is a Phase 1 item once they do.

## Recommended complexity and size

simple, S. One start step in a skill ref, a test that no copy of Orca's text exists under `src/superclaude/skills/sc-coordinator-protocol/`, and a fail-closed escalation that reuses a STOP code from C2.

## Suggested action

keep open with changes: (1) say "stage S14 / the coordinator skill's start step" instead of "wave 0"; (2) list C1 (#782) and C2 (#783) as blockers; (3) state in the item that WORKER-CONTRACT.md and the plan win over the loaded guide (already in its watch-out, move it to "Done when" as a test); (4) record the open check on whether `orca skills get` is allowed under the launch guard for a coordinator.
