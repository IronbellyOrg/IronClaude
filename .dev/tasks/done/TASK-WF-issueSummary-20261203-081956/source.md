# Summary: #785 [FEATURE] Coordinator C4: Load Orca's own orchestration skill at run time

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/785
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 8 hours
- spec-route: design — Medium issue with explicit acceptance criteria for load order, no copied guide, and fail-closed startup.
- Plan sources: none: the issue body holds requirements only. `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` section 8.2, especially S14, is historical architecture context, not a C4 implementation plan suitable for `/sc:reflect --mode pre`. Its section 7 C4 concerns exclusive-create state, not issue #785. The exact C4-specific review is `.dev/issuecleanup/b/2/785/findings.md`; use it as design input, not an approved execution plan. A new scoped plan is needed before pre-implementation reflection.

## What the issue asks for

At startup, the coordinator must load the running Orca version's orchestration guide using `orca skills get orchestration`, before the first worker starts, and follow its supervised loop, task instructions and completion accounting without storing a copy of the guide in IronClaude. If the command fails or returns no usable text, startup must stop and escalate rather than dispatch work; the current worker contract and approved plan must override any broader permissions in the guide. Tests must demonstrate startup ordering, refusal on missing guide text, and absence of a vendored guide. The later issue comment also requires changing Coder's coordinator launch prompt to reach this startup path, or filing a linked follow-up for that change.

The loader, its tests and the proposed coordinator skill are still absent on `origin/integration` at `806810a3a91b02f13f5289da0cb729291c49a641`. The issue is out of date about its source documents being unpushed, not about the missing loader. Coordinate the startup filename with #782, the escalation row with #783, Run startup with #786 and permission boundaries with #787; do not revive superseded historical stage prerequisites. The 8-hour estimate assumes one coordinator startup change with focused tests and a filed Coder follow-up, rather than implementation in a second repository; direct Coder implementation would need a separate estimate and scope check.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-coordinator-protocol/` | Proposed skill home, currently absent; #782 owns its layout and wave-0 filename. Add the runtime read and precedence rule here, not Orca's guide text. |
| `src/superclaude/commands/` | Coordinator entry point must reach the startup skill; no implemented coordinator command was found on the checked branch. |
| `src/superclaude/core/WORKER-CONTRACT.md` | Current authority: Run reuse, restricted worker actions and no worker fan-out must survive a guide update. |
| `tests/skills/` | Existing primitive-test area; add startup-order, failed/empty/whitespace-guide, precedence and no-copy checks. Exact new test filename is not known yet. |
| Orca runtime orchestration guide | Load from the installed Orca at run time; prior analysis observed a successful nonempty read, not a complete coordinator startup. |
| `.dev/issuecleanup/b/2/785/findings.md` | Exact C4 review, neighboring-issue interfaces and R38 corrections to old stage dependencies. |
| `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` | Historical requirements and stages; not a ready C4 execution plan. |
| `.dev/brainstorms/20261120-pr686-unify/debates/D08/VERDICT.md` | Naming evidence: the role remains coordinator, while orchestration names Orca's layer. |
| `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` | R38 supersedes adopted architecture rows of the old spec. |
| `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` | Gap 4 / S4 records the startup-prompt gap and the later scope addition. |
| Coder: `templates/VSCode-AIDev02/image/bin/coordinator-ensure` | Launch-prompt location attributed by the later issue comment; current external code was not independently verified. Change it or file the permitted follow-up. |

## Analysis

- [Coordinator startup analysis](.dev/issues/785/analysis/analyze-coordinator.md): missing loader, contract precedence, launch-prompt coverage and proposed checks.
- [Accuracy check](.dev/issues/785/accuracy-check.md): changed publication claims and merged-PR relevance.

Analysis used the read/search fallback because graph lookup tools and Augment/auggie were not exposed. No automated tests or real worker dispatch were run. Repository-relative links open on GitHub only after the files have been committed and pushed.

## Revision 1: blocking review findings the new plan must fix

A pre-execution review of the first plan found four blocking defects. The replacement plan fixes them and does not repeat the wording that caused them.

- B1: the Wave 0 reference file was named with the word orchestration while the no-vendored-guide test banned that word in file names; the required file made the required test fail. Name the reference `refs/wave-0-load-guide.md`.
- B2: an acceptance criterion said the refusal code exists in the worker contract; it does not and the contract is not edited. Only the contract labels `Run rule`, `WC-8` and `WC-13` are checked there.
- B3: the reference had to name the worker contract by its `src/` path while a test forbids `src/` paths in skill files. The reference names only the installed path `~/.claude/WORKER-CONTRACT.md`; the test locates the contract in the checkout itself.
- B4: the startup-ordering check was not mechanical (a sentence that forbids a verb) and its mutation check had no meaning. Define it by section position, and mutate by swapping Wave 0 and Wave 1 in a copy.

Medium findings the replacement also absorbs: tests are helper functions that take a skill directory so a temporary copy can be changed; the loader's timeout override is mandatory and the missing-command case runs with a restricted search path; "guide-like" is replaced by file length and two heading needles. Notes: drafting the Coder follow-up instead of filing it is necessary because a worker never writes to GitHub, so filing stays an open coordinator step.
