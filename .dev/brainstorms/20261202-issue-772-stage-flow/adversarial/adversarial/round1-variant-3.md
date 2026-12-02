## Position summary

Variant 3 is the strongest backend starting point because it distinguishes a watcher launch from an existing-agent continuation, protects consumed-launch accounting, and proposes validation for None, kept prompts, and coordinator adoption—not only fresh governed prompts. Its coverage is better than its interface detail: adopt Variant 1's precise failure contract and chain-table discipline without treating Variant 3's proposed checks as enforcement that already exists.

Evidence labels below refer to these complete paths:

- **V1:** /home/coder/workspaces/worktrees/IronClaude/issue-772/.dev/brainstorms/20261202-issue-772-stage-flow/adversarial/adversarial/variant-1-opus-architect.md
- **V2:** /home/coder/workspaces/worktrees/IronClaude/issue-772/.dev/brainstorms/20261202-issue-772-stage-flow/adversarial/adversarial/variant-2-sonnet-analyzer.md
- **V3:** /home/coder/workspaces/worktrees/IronClaude/issue-772/.dev/brainstorms/20261202-issue-772-stage-flow/adversarial/adversarial/variant-3-haiku-backend.md
- **Contract:** /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md
- **Watcher:** /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/cycle.py
- **Handoff CLI:** /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_pipeline/cli.py
- **Prompt script:** /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
- **Claim reference:** /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/refs/claim.md

## Steelman

### Variant 1: architect

V1's strongest argument is that a rule repeated across prose and executable checks needs one maintained definition. R-A2/R-A3 propose a machine-readable `STAGE_CHAINS` table and a coupling test; R-C1/R-C4 give the checker a pure-function interface, closed failure reasons, and a response that does not echo untrusted file content. That is a more implementable API contract than V3's generic “fixed failure reason.” Its exact relaunch and Worktree Plan replacement sentences also reduce the implementer's need to invent policy (V1 §§2, 4, 6–7).

V1 also correctly distinguishes no watcher relaunch from coordinator continuation, and explicitly marks live stage-claim output as unverified (V1 §6 and §9). This is not merely a prose-first proposal: R-C7 requires passing and failing fixtures, including the narrow criteria-append exception (V1 §4).

### Variant 2: analyzer

V2's strongest argument is the placement of validation at a durable API boundary. The handoff CLI already receives stage, level, and the next-steps path; checking there can prevent an invalid governed claim from becoming a ready handoff, including callers that do not use the ordinary prompt renderer (V2 §3(c), C1–C3; Handoff CLI, `handoff_create_command`, parameters and `paths` mapping). Its root-cause analysis also explains why sentence-presence tests did not catch a bad generated file (V2 §2).

V2 is unusually candid about its coverage limit: None creates no handoff and would receive fixtures, not runtime validation (V2 §3(c)). Its separation of a pure checker from orchestration is sound, and its test fixtures are expressly independent of the code under test (V2 §3(c), C4). Those strengths should survive the merge even if its proposed location is not sufficient by itself.

## Strengths claimed

1. **The continuation contract is conditional, not a promise to resurrect workers.** V3's per-Status table says “Remains claimed; no relaunch” and limits continuation to an eligible idle agent after recorded In review; its consequences explicitly say a dead agent is not resurrected (V3 “Watcher store contract” and §(a)). The real watcher skips a claimed entry for every observed Status other than Implement (Watcher, `_examine`, lines 1101–1114). Separately, the Contract's “Continuation of a person's move out of In review” requires a fresh eligibility read and an idle, empty prompt, while “Never” prohibits automatic resurrection of a dead worker. Both paths must be documented; one cannot stand in for the other.

2. **Repeated execution is treated as a data-integrity problem.** V3 describes pending, launched, unknown, abandoned and claimed separately, and distinguishes reset from re-arm; A1 explicitly preserves marker floors, consumed-slot accounting and issue-local rollback (V3 “Watcher store contract,” §(a), A1). Its warning that deleting claimed entries cannot solve identity reuse is supported by the Contract: H6 says adoption is keyed by issue and stage and nothing retires it; “Completion” suppresses a repeated result for the same approval and stage. This is a stronger explanation of why a fresh manual claim is not a universal retry mechanism.

3. **Validation covers more than the happy path.** V3 §(c) requires a standalone check for None, checking before accepting a kept prompt, and reuse at coordinator adoption. These targets are justified by the actual branch structure: Claim reference Wave 5 step 5 excludes None from prompt rendering; Wave 6 ends None before worktree/handoff creation; Prompt script `cmd_prompt` returns `kept` before it renders anything. V3 therefore names real bypass surfaces rather than assuming a fresh-prompt check reaches them all. It correctly labels these as proposed integration points, not existing protections.

4. **Acceptance tests address operational failure, not just wording.** V3 A1 requires repeated cycles, day-cap refusal, coordinator-marker refusal and zero duplicate launches; B1 adds zero/one/multiple tasklist cases. The tasklist cases match the actual contract: Claim reference “Tasklist locator” blocks zero or several eligible packages and excludes failed or completed-only packages. These are useful behavior checks beyond a test that the desired sentence appears (V3 §(a), A1; §(b), B1).

5. **Full is execution authority, not unlimited authority.** V3's canonical sentence explicitly says Full “does not waive command-owned safety stops”; it also explains that Research can finish with a report and Debug with a package (V3 §(d)). Its operations section separates launch caps from spending inside a chain and disclaims atomic protection against a concurrent Status move. These are appropriately narrow guarantees, not claims that a launch-level setting authorizes publication or makes completion transactional (V3 “Operations and acceptance limits”).

## Weaknesses identified in the others

1. **[C-005, X-001] V2 prescribes manual re-claim where an existing-agent path is expressly defined.** V2 §3(a) says a person wanting a second Research/Spec/Plan/Debug run “must start a new claim manually,” and §3(b) repeats “start a new claim by hand.” The Contract's continuation clause instead instructs the coordinator to send the relevant stage instruction when the recorded transition and eligibility/idle gates hold. For a dead or absent agent this continuation cannot be promised, but that does not make manual re-claim mandatory for every live agent. H6 also prevents claiming that a new same-stage handoff necessarily starts a replacement worker.

2. **[C-003, C-012, X-002] V2 knowingly leaves None without a runtime check.** V2 §3(c) says None is covered “by the fixture tests only.” That admission is honest, but tests over fixtures do not validate a particular generated claim. Claim reference Wave 6 and the Contract's “Adopt from sources” establish that None files can still feed coordinator adoption. A handoff check can be an excellent governed-path API guard without being the sole guard for every stage claim.

3. **[C-003, C-012, U-011] V1 deliberately exempts kept prompts.** R-C5 runs only when the prompt is not kept; R-C7 even tests that a kept prompt is not rechecked (V1 §4). The real `cmd_prompt` kept branch returns before rendering. Preserving an already-read prompt is sensible, but preservation does not establish that the current next-steps file remains structurally valid. V3's rejection-without-prompt-replacement requirement separates those concerns (V3 §(c), C2).

4. **[C-005, X-001] V1's replacement text is less careful than its risk section.** R-T1 says the coordinator “continues it in the existing session” at worktree/full; §9 acknowledges uncertainty around None. The Contract requires eligibility, the recorded In review transition, and an idle empty prompt, and forbids resurrecting a dead worker. V1's text should state those conditions rather than sound unconditional; V3's table already does so (V1 §§6, 9; V3 “Watcher store contract,” §(a)).

5. **[C-013, U-004] V2 postpones part of the API contract.** Its C2 leaves the failure code to the implementer, while V1 R-C4 enumerates reasons and a non-echoing failure response. For an operational guard, a predictable refusal is easier to test and handle than “outcome not ready” alone. V3 has the same underspecification in its own “fixed failure reason” and should accept V1's stronger detail, not claim victory here (V2 §3(c); V1 §4; V3 §(c), C2).

## Concessions

- **V1 is superior on exact replacement language and maintained chain data.** V3 D2 names the Worktree Plan contradiction without supplying R-W1's exact replacement sentence, and V3 does not specify a chain-table source comparable to R-A2/R-A3. These are real implementation gaps (V3 §§(c)–(d); V1 §§2, 7; C-009, C-011, U-001, U-002).
- **V3 misses a concrete stale command description.** V1 R-D4 and V2 D2 identify the claim that the watcher always passes None. V3 D1 names manual/watcher differences but does not explicitly require that correction (V1 §5; V2 §3(d); V3 §(d); C-008).
- **V2 has the stronger single API boundary for direct governed-handoff callers.** V3's Wave 5 instruction alone cannot prevent a caller from skipping that instruction; its adoption check needs a specified mandatory invocation and failure response. Reuse of one checker across several paths is not proof that every path invokes it (V2 §3(c); V3 §(c); Handoff CLI `handoff_create_command`; C-003, X-002).
- **V3's broader validation is a coverage proposal, not a live guarantee.** It has fewer exact interface details than V1, and no observed live stage-claim sample. Its own C2 and final acceptance paragraph state that limit. Static command checks cannot prove actual Skill invocation, artifact quality, or approval legitimacy (V3 §(c)).

Required comparative rulings:

- **C-003 — Variant 3 is superior on coverage:** Wave 5 plus None, kept-prompt and adoption checks address branches omitted by V1/V2; V1's closed checker interface and V2's handoff-boundary protection remain valuable implementation details.
- **C-005 — Variant 3 is superior:** “eligible idle agent” preserves the real continuation gates instead of requiring a new claim or implying unconditional continuation (V3 “Watcher store contract”; Contract continuation clause).
- **X-001 — Variant 3 is superior:** the watcher does not relaunch these claimed Statuses, but the coordinator contract provides conditional existing-agent continuation; V2's universal manual-reclaim prescription is too strong (Watcher `_examine`; Contract continuation and Never clauses).
- **X-002 — Variant 3 is superior as the end-to-end approach:** a mandatory shared check must reach None and adoption as well as prompt creation; neither prompt-only nor handoff-only placement covers all those paths (Claim reference Waves 5–6; Prompt script `cmd_prompt`; V3 §(c)).

## Shared assumptions

- **A-001 — QUALIFY:** keeping the existing chains and Implement-only re-arm is a defensible recommendation, not evidence of the owner's desired answer. V3's opening decision boundary and all three recommendation sections reserve questions (a)–(d) to the owner. Existing behavior establishes the baseline, not consent to retain it.
- **A-002 — REJECT:** no single proposed location has demonstrated universal coverage. None skips rendering and handoff creation, and `cmd_prompt` has an early kept return. V3 explicitly proposes multiple calls to one shared checker, but those calls and the adoption refusal still need to be made mandatory and tested. Manual claims without a stage also need an explicit scope distinction, not accidental treatment as stage-table claims (Claim reference Wave 5 steps 1 and 5, Wave 6; Prompt script `cmd_prompt`; V3 §(c)).
- **A-003 — QUALIFY:** the Contract specifies continuation when a recorded move out of In review, current eligibility and an idle empty prompt are present; it does not guarantee a live worker survives every completion. V3's conditional wording is supportable, but neither a level name nor a Status move proves liveness. Dead or absent workers remain a person-decided recovery case (Contract “Continuation of a person's move out of In review” and “Never”; V3 §(a)).

This round used document and source inspection only. No tests, live claims, Git writes, GitHub calls, or worker-liveness checks were performed; the remaining risk is mistaking proposed validation coverage for observed runtime enforcement.
