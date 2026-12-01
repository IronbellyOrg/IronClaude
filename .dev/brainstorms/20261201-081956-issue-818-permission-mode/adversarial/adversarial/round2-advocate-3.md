# Round 2 — Variant 3 QA advocate

## Response to criticisms

1. **Normal-state warning, no exit:** V1/V2's strongest argument is not merely that another warning costs code: listed-account count does not distinguish a human from an agent, even with one account. I concede C-001. An inventory reminder with no demonstrated decision value does not justify persistent warning noise while #722 holds. Multi-id output is normal, not universal; launch-account removal can leave one id.
2. **Missing first-run twin and golden test:** My Round 1 distinction between an explicit check and a first-run report was technically possible but operationally weak. The automatic path enables and reports independently, so my warning would miss that path. I concede the coverage defect and the exact-output test cost. DROP removes both changes; do not introduce a shared-warning abstraction merely to rescue this proposal.
3. **Dead deadline:** I concede `multiple_approvers_before_fu6` preserves the very deadline the documentation should retire. Renaming cannot fix the wrong trigger. Withdraw the warning, not just its name.
4. **Indicator-only observation:** Steelman: an unavailable or silent display would make honest `default` evidence scarce. I concede my method was unnecessarily narrow. Explicit, raw, session-bound hook input may establish a point-in-time mode without a UI; a demonstrated positive live-process bypass argument may establish bypass-at-launch evidence. Silence still never proves default. `unobserved` remains necessary, not a failed observation to conceal.

## Updated assessment

- **V1:** Its strongest contribution remains complete documentation repair: both FU-6 copies, misleading R13/R18 mitigations, and the shared-login residual risk. I accept its Round 2 withdrawal of environment reads and claimed automatic enforcement. I do not accept its remaining assertion that a bypass value in any settings file proves effective bypass: conflicting sources and precedence are exactly what have not been demonstrated.
- **V2:** Its smallest-complete-change position wins C-001/C-002, and its Round 2 adoption of session metadata, unknown outcomes and complete documentation coverage remedies the original omissions. I accept “no new enforcement,” not “no evidence condition.” A pointer to a verdict rule is still a condition on a manual go; removing code enforcement does not turn unknown evidence into a pass.
- **Both Round 2 merge positions:** Agree on no environment capture, no new warning, unchanged launch behavior, truthful hand-versus-poll labels and first-test-claim-only acceptance. Disagree with treating settings-only bypass as proved, or with describing the automatic enable gap as accepted before the owner answers. A proposed residual-risk row records an unresolved decision, not consent.
- V2's split delivery could leave the obsolete prohibition alive after the honesty correction. Prefer one coherent docs-only correction under #818, if authorized; tracking the live observation under #823 must not imply it happened. Delivery remains an owner decision.

## New evidence

Read-only verification on 2026-12-01; source keys below are absolute paths.
- **E1:** /home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/cli/issue_watch/first_run.py
- **E2:** /home/coder/workspaces/worktrees/IronClaude/issue-818/docs/designs/issue-watcher-setup.md
- **E3:** /home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/hooks/scripts/freshness-user-prompt.sh
- **E4:** /home/coder/workspaces/worktrees/IronClaude/issue-818/src/superclaude/skills/ccsession-tag/ccsession
- **E5:** /home/coder/workspaces/worktrees/IronClaude/issue-818/tests/issue_watch/test_cli.py

1. E1:157–169 writes `enabled: true`; E1:204–227 enables after successful steps and builds its own report. E1:242–245 adds the existing overlap warning there. This confirms advocates 1/2's automatic-path objection and defeats my check-config-only visibility defense.
2. E2:619 says enablement occurs only through the manual procedure; E2:707 separately says a passing automatic check enables. These statements cannot support a claim of universal manual evidence enforcement. Correct the documentation's coverage claim; do not quietly expand #818 into an implementation change.
3. E3:24 synthesizes `default` when the raw field is missing or parsing fails. E4:159–165 permits flag replacement. Neither synthesized default nor wrapper configuration proves observed mode. No observation surface was demonstrated by these reads.
4. E5:360–376 pins two-id output without the proposed warning and asserts no writes. Changing that expected output would test a new feature, not demonstrate security benefit. I withdraw the feature rather than weaken the test.

## Merge position

- **C-001/C-002 — DROP:** Delete the second-approver prohibition; re-key both FU-6 copies to the identity prerequisite (#722), without claiming that resolving #722 alone implements actor checks. Preserve eligibility, exclusions, file security and existing warnings. Add no production or test change for account count. Retain the shared-login risk explicitly; one id is not certified safe.
- **C-003 — Observation versus configuration:** Record separate session-bound, time-stamped facts and evidence references for claim and worker, including launch method and acceptance scope. Raw hook input must actually contain an explicit mode and belong to that session; the processed envelope fallback is not raw evidence.
- **What may prove bypass:** A demonstrated live-session indicator or explicit raw hook value can prove point-in-time bypass. A positively identified live Claude process carrying `--dangerously-skip-permissions` or `--permission-mode bypassPermissions` is sufficient conservative bypass-at-launch evidence; it does not certify current or lifetime mode. A settings entry, environment value or wrapper default alone is supporting configuration evidence, not proof of effective bypass.
- **What may prove default:** Only a demonstrated explicit in-session default observation or explicit raw session-bound `permission_mode: "default"`, at the recorded time. Never infer it from absent flags, absent `mode=`, missing payload fields, hook fallback, wrapper source, environment, settings-only intent, a receipt, no prompts, or model self-report.
- **Conflicts and time:** Record conflicting evidence without inventing precedence; use `conflict` until explained. A documented later mode change is not necessarily a contradiction with launch evidence: keep both timestamps. Use `unobserved` when no valid observation exists; retain other explicit modes rather than relabeling them default.
- **C-006 — Manual evidence condition, not invented enforcement:** Retain the existing manual live-test/acceptance condition and explicitly apply it per session kind: observed default clears only the mode check; bypass needs owner acceptance covering that kind and use. Conflict/unobserved does not yield a mode pass or an agent-issued overall go. Other rollout checks remain required.
- **Automatic-path gap:** Document that code does not enforce this evidence condition. Present acceptance of that gap or separately scoped enforcement as an unresolved owner decision; do not enable, file an issue, mark risk accepted or claim deployment blocked by code on this debate's authority. An explicit owner exception would be an exception, never proof of mode or a passed live test.
- Preserve V1's documentation coverage and V3's manual T-12–T-15 checks; remove warning-only tests. No tests, live launch, permission changes, Git/GitHub actions or other sessions were run. Effective runtime mode and the usable observation surface remain unverified.
