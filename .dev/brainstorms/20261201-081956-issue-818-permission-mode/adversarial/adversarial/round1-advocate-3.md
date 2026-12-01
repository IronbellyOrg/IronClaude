# Round 1 — Variant 3 QA advocate

## Position summary
V3 is strongest where a mistaken conclusion could authorize deployment: it separates observed session mode from launch configuration, ties evidence to a particular session and time, and preserves unknown as a deployment blocker. I support its non-blocking warning provisionally, as an inventory reminder rather than a measure of human trust; the warning's benefit is less certain than its evidence discipline.

Citation keys refer to these complete documents; requirement and section citations below use those keys.
- V1: /home/coder/workspaces/worktrees/IronClaude/issue-818/.dev/brainstorms/20261201-081956-issue-818-permission-mode/adversarial/adversarial/variant-1-opus-architect.md
- V2: /home/coder/workspaces/worktrees/IronClaude/issue-818/.dev/brainstorms/20261201-081956-issue-818-permission-mode/adversarial/adversarial/variant-2-sonnet-refactorer.md
- V3: /home/coder/workspaces/worktrees/IronClaude/issue-818/.dev/brainstorms/20261201-081956-issue-818-permission-mode/adversarial/adversarial/variant-3-haiku-qa.md

## Steelman of each opposing variant
### V1 — architect
The strongest argument is that account count is not the security boundary: one shared account can represent several operators, while several legitimate maintainers may safely need approval rights. V1 correctly retains that risk in R19, repairs both design-document FU-6 rows, updates misleading mitigations, and defines a per-session enablement gate without changing executable behavior (sections 4–5). Its weakness is that R-2 lets configuration-derived bypass evidence determine a verdict without consistently requiring demonstrated runtime observation; the conservative unknown rule also conflicts with its earlier bypass-first wording.

### V2 — refactorer
The strongest argument is that an unenforceable count rule should be removed rather than converted into another routine warning. V2 correctly preserves existing eligibility, launch behavior, and the owner's acceptance record, with no speculative runtime detector (sections 3–6). Its weakness is that process arguments and environment are made primary evidence despite the unverified observation method, and its compact record lacks the session identity and explicit unknown outcome needed to reject stale or wrong-session evidence.

## Strengths claimed
1. **No false default from missing data.** V3 R-1 rejects absent flags, wrapper defaults and missing raw fields as observed mode. Independently verified: /home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/hooks/scripts/freshness-user-prompt.sh:24 substitutes `default` when the field is absent or parsing fails. V1 recognizes envelope omission in I-3, but V3 makes this constraint central to acceptance.
2. **Evidence belongs to the session actually tested.** V3 R-2 and T-12–T-15 require session association, time, evidence reference, acceptance scope and truthful launch method. This prevents a worker screenshot from certifying the claim, or a hand launch from being reported as a poll; the prescribed hand launch is explicit in /home/coder/workspaces/worktrees/IronClaude/issue-818/docs/designs/issue-watcher-setup.md:619.
3. **Acceptance is narrowly and correctly interpreted.** V3 seed correction 2 and R-5 preserve the first-test claim acceptance without extending it to workers or later claims. /home/coder/workspaces/worktrees/IronClaude/issue-818/docs/designs/issue-watcher-setup.md:627 explicitly identifies the first session as the claim and separately excludes presumed worker/guard-loss acceptance.
4. **The warning contract is testable rather than implied enforcement.** V3 R-3/R-4 define distinct listed ids, duplicate handling, exclusions, ordering, zero exit status, invalid-input behavior and no identity disclosure. T-1–T-11 cover collisions with the existing warning while preserving generated eligibility and launch invariants.
5. **Implementation completion cannot masquerade as evidence completion.** V3 R-6 leaves the live observation pending even if tracking moves to #823. V2 RK-2 merely leaving the mode unread is weaker than explicitly withholding deployment go.

## Weaknesses identified in others
1. **V1's verdict algorithm needs a precedence repair.** R-2 starts with bypass when argv or settings says bypass, then ends with unknown for disagreement; E-1 expects unknown when those same sources conflict. A required human observation should resolve neither conflict by guessing. V3 R-1/R-2 explicitly retain unresolved evidence.
2. **V2's record can overstate what launch configuration proves.** Section 3 lists only default prompts or bypass, makes UI evidence secondary, and does not prescribe unobserved/conflicting outcomes. Settings and later mode changes are not ruled out by examining argv/environment; V3 R-1 avoids that inference without inventing an inspection API.
3. **V2 under-scopes acceptance and misstates retry size.** Its D-2 asks whether acceptance extends to the claim despite the runbook's explicit first-test claim identification. Its R-1 says retry has 13 elements; /home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/cli/issue_watch/launch.py:169-182 inserts two arguments into the 12-element base, giving 14.
4. **The claimed mandatory two-site warning cost is not established.** V1 seed correction 4 and V2 section 4 treat a new warning as requiring both outputs. /home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/cli/issue_watch/cli.py:214-224 and /home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/cli/issue_watch/first_run.py:242-245 duplicate the existing overlap warning, but that fact alone does not require every future advisory in both. V3 deliberately limits the new advisory to an explicit configuration check; that asymmetry must be documented.

## Concessions
- Count is not an actor-risk measure. V3's warning also fires when exclusions remove every listed id from effective approval; that is defensible only as a file-inventory reminder, and may become noise. No user evidence yet proves its benefit exceeds that cost.
- V1 offers better cross-document coverage: V3 should adopt its second FU-6 location and R13/R18 clarification. V3's current touched-file list misses that broader consistency work.
- V3's eleven-field record may burden a human test, and its mode display has not been demonstrated. Missing optional identifiers must remain explicit rather than blocking all useful observation; unidentified sessions must still fail acceptance.
- V2 wins on implementation size if DROP is selected. V3 needs real output-test edits and cannot claim the same zero-code footprint.
- The diff analysis overstates V3 as indicator-only: R-1 also permits explicit, session-bound raw hook input to corroborate observation. None of the variants demonstrates a working observation surface.

## Per-point verdict table
| Point | Winner | Confidence | One-line evidence |
|---|---|---:|---|
| S-001 | V3 | 88 | Evidence keys, numbered requirements and T-1–T-15 make failure cases traceable. |
| S-002 | V2 | 91 | Section 4 compares all choices and their concrete maintenance costs in one table. |
| C-001 | V3 | 64 | R-3/R-4 retain visible unresolved status without refusing eligible accounts; noise remains a real tradeoff. |
| C-002 | V2 | 86 | R-3 adds no executable behavior or output-test churn; superior footprint if DROP wins. |
| C-003 | V3 | 95 | R-1 requires demonstrated observation and explicitly permits unobserved instead of inferred default. |
| C-004 | V3 | 90 | R-2 binds mode, acceptance and evidence to a session and timestamp, not just a launcher label. |
| C-005 | V1 | 92 | R-8–R-10 repair residual risks, both FU-6 copies and misleading mitigation references. |
| C-006 | V3 | 92 | R-2/R-6 prohibit overall go with unknown mode or missing acceptance while keeping deployment checks separate. |
| C-007 | V3 | 87 | R-6 allows either tracking route without converting missing observation into completion. |
| C-008 | V3 | 94 | E9 and seed corrections catch synthesized default, retry scope and unsupported admin-enumeration claims. |
| X-001 | V3 | 95 | R-1 distinguishes supporting configuration evidence from actual observed mode. |
| X-002 | V3 | 98 | Runbook acceptance explicitly covers the first test claim, not presumed worker/guard-loss acceptance. |
| X-003 | V3 | 60 | R-3 preserves an advisory at an explicit check only; usefulness is plausible, not demonstrated. |

## Shared-assumption responses
| Assumption | Response | Why |
|---|---|---|
| A-001 | QUALIFY | The live test is still an owner decision; implementation must not assume it occurs or claim evidence completion. |
| A-002 | REJECT | Human access does not prove any named surface exposes actual mode; demonstrate it or record unobserved. |
| A-003 | QUALIFY | Use the supplied issue summaries as debate premises, not independently refreshed issue status or implemented policy. |
| A-004 | QUALIFY | A reported search is not a test run; documentation changes still need consistency checks and the relevant regression suite. |
| A-005 | QUALIFY | Distinct listed ids define the proposed advisory trigger, not the underlying actor risk or proof of multiple humans. |

Verification scope: four proposal inputs and five targeted repository excerpts were read; no tests, live observations, Git/GitHub actions or other sessions were run. The unresolved practical risks are warning fatigue and the still-undemonstrated mode-observation surface.
