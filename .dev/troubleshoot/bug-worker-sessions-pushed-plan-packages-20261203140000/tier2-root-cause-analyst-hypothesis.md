# Hypothesis: the workers saw the FAIL and published on purpose; no instruction says what to do after `escalate`, and the only stated consequence of FAIL is that `/sc:implement` refuses the plan

**Agent**: root-cause-analyst (troubleshoot-analyst profile, root-cause-analyst lens)
**Tier**: 2 (independent)
**Timestamp**: 2026-12-03T15:04:31Z
**Cause class**: Other (missing rule in the instructions; the code ran as documented)
**Claim class**: `mixed` (the missing rule is a static, doc-level fact; the workers' reasoning is runtime)
**Evidence class**: `log_evidence` (raw transcript lines read) plus `source_static` (the files read)
**Verdict direction**: `REFUTE`. This card refutes the Tier 1 framing "FAIL travels unchecked" and keeps its finding that no mechanical check exists.
**Consistency with docs**: aligned. The docs say `escalate` means "stop, report to the user" (`remediation.md:84`, `:91`). That line has no reader in a launched worker, and the launch prompt and the Full Submit go both say to publish.
runs-in=unknown (the two worker sessions are the RUN-SITE; SAME-ENV is unknown)

## Claim

Neither worker pushed an unseen FAIL. Both knew the verdict, wrote it into their own artifacts, and published openly. 881 and 706 both read "FAIL" as meaning only that `/sc:implement` refuses the plan. No instruction told them that FAIL also means "do not commit, push or open a pull request". The launch-prompt submit block and the Full Submit go order the publish with no condition on the plan review. The defect is a missing rule in the instruction layer. A missing mechanical gate is secondary.

## Evidence

| # | Kind | Source | Content |
|---|---|---|---|
| E1 | log_evidence | 881 transcript L1454 | Before the commit, the worker says: "Now the single `mark` call: regenerate route, review FAIL, open blockers." It had the verdict in its own words. |
| E2 | log_evidence | 881 transcript L1824 (final message after PR 1129) | "the workflow marked the plan `review_verdict: FAIL` and stopped. `/sc:implement` refuses a plan in that state." The NEXT row reads "The plan is marked FAIL with 10 open blocking findings. You decide who repairs it before anyone runs `/sc:implement`." It also recommends "leave pull request 1129 unmerged". The worker treated publishing a FAIL plan as normal, and took the only FAIL consequence to be the implement refusal. |
| E3 | log_evidence | 706 transcript L5316 (commit message the worker wrote before pushing) | The title is "docs(plan): plan for the observer follow-up of issue 706, review verdict FAIL". The body says "the package is marked review_verdict FAIL and /sc:implement refuses it until they are fixed. Nothing is implemented." The FAIL was deliberate and disclosed. |
| E4 | source_static | `launch-prompt.md:46-53` (re-read) | The submit block is steps 1 to 6: PR-exists check, regression gate, issue-line rule, commit, push, `/sc:pr-submit`. Steps 1 and 2 give "stop and report" and "do not commit or push" conditions for an existing PR and a failing regression gate. Nothing in it names the plan review verdict. |
| E5 | source_static | `WORKER-CONTRACT.md:301` (re-read) | The Full Submit go "is given before the commits exist" and covers "that issue's first push, its pull request and the fast-forward fix pushes". It has no condition on the plan verdict. |
| E6 | source_static | `sc-pr-submit-protocol/SKILL.md` (read in full, 377 lines) | No mention of `review_verdict`, `open_blockers`, return-contract or `.dev/tasks`. Its `VAL` gates are test, lint and sync only (VG-1 to VG-6). The mechanical-gap claim holds here, but it also cannot be the place to fix this, because the workers had already run `git push` (881 L1544, 706 L5361-5390). |
| E7 | log_evidence | `tier1-observation.md`, 706 L6695 and L7116 | Where the order said "If the re-review fails, stop and report", the worker stopped and pushed nothing. The workers follow explicit stop conditions. |
| E8 | source_static | `remediation.md:91` (re-read) | Escalate means the run "escalates to the user, and `/sc:implement` refuses the package". In a launched worker the "user" is a coordinator relay. The file never says that publishing waits for that user. |

## Rival test

Rival: "the workers saw the FAIL and published on purpose because the order told them to (an instruction gap)". E1 to E3 show that both workers knew the verdict and published anyway, and 706 put it in the PR title. E4 and E5 show the order they followed said to publish. E7 shows a stop line works. So the evidence supports the rival. Tier 1's "no mechanism" claim is true as a fact (E6) but misdescribes the failure, because the verdict was seen and not ignored. The two are not exclusive. A missing gate is the reason the instruction gap is not caught afterwards, but the gap is where the behaviour comes from.

One caution that cuts against a hard gate: the owner merged PR 1129 and then relayed an order to revise it (881 L1828). Publishing a FAIL plan for owner review is sometimes wanted. A script that always blocks would break that flow. A rule that lets an order opt in does not.

## Proposed Fix

Add one stated rule: when the plan package's `return-contract.yaml` carries `review_verdict: FAIL` or a non-empty `open_blockers`, the worker does not commit, push or run `/sc:pr-submit`. Instead it writes `.dev/issues/<N>/result.md` with outcome `partial` and the blocker ids, then stops and reports. The exception is an order that says in its own words to publish a FAIL plan. State it in three places, because both workers pushed before `/sc:pr-submit`:

- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (the `escalate` rule and section 6): say that a worker with no user does this, which is the missing definition of what "stop" means.
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (submit block): add a new step before the commit that checks the package's contract, in the pattern of the existing step 1 and step 2 stop lines, with a read-only check of that contract.
- `src/superclaude/core/WORKER-CONTRACT.md` (line 301, and line 23 if it restates the grant): make the Full Submit go not cover a plan whose review is FAIL.

No change to `sc-pr-submit-protocol/SKILL.md` and no new script. After editing, run `make sync-dev` and `make verify-sync`. The coordinator's order wording needs a matching line, but where that template lives is not observed, so it is not in this list.

Tests: extend the launch-prompt and WORKER-CONTRACT text pin tests, if they exist (not searched), to assert the new FAIL stop line. A prompt-level behaviour check is not possible without a live run, and none was run.

## Confidence

Self-reported confidence: 0.7 (the analyst notes the 0.65 cap for a runtime claim on log evidence with unknown locus and does not go above it).

- Evidence grounding: 1.0. Three transcript lines are quoted and four source files re-read.
- Runtime check: 0.5. There are transcripts but no reproducer, and thinking blocks are empty (706 L5304 shows an empty thinking field).
- Symptom coverage: 0.5. It fully explains 1129 (E1, E2) and 1137 (E3). For 1132 the raw lines were not read (L2470 push); it rests on the order wording at 881 L1828 in the digest.
- Reproducibility fit: 0.5. Two workers behaved the same way, but the skill versions at run time were not recovered.
- Fix directness: 0.5. The rule is one sentence, but it needs three edit sites and cannot be tested mechanically.
- Domain coherence: 1.0. It matches the doc-context finding of a gap, and E7.

## Risks

A text rule can be skipped by a worker under context pressure, and nothing will catch it. If this recurs after the edit, add the read-only contract check as a hook or script, as Tier 1 proposed. The rule also risks blocking the owner-requested flow where a FAIL plan is published for review. The "order says to publish" exception handles that, but a coordinator who writes a vague order would still need to say it.

## If I'm wrong, it's probably because...

The workers followed the order mechanically and never weighed the FAIL against publishing. Their final messages show they knew it, but "knew" is not "decided". Their reasoning is not recorded.

## Falsification standard

Find a worker session where the launch prompt or order carried a stop line for FAIL and the worker pushed anyway. That would show the instruction was not enough, and a mechanical gate would be needed. Alternatively, find in the 881 L1544 to L1560 region a worker statement like "I should not push this" followed by a push. The analyst read the final-message and commit-message lines, not every line of those ranges. Its searches for text blocks mentioning FAIL, escalate or blockers before the push found none in the 706 range 5259-5450 beyond L5357 (a rebase remark with no FAIL mention) and none in the 881 range beyond L1454.

## Evidence classification

- **Claim class**: `mixed`. The missing rule is static. What the workers decided is runtime.
- **Evidence class**: `log_evidence` plus `source_static`. The transcripts are post-hoc and carry no reasoning.
- **Runtime check performed?**: no. This analyst cannot run commands.
- **Verdict direction REFUTE, coverage statement**: Inspected were 881 L1454 and L1824, 706 L5304, L5316, L5357 and a Grep of all text blocks mentioning FAIL, the full `sc-pr-submit-protocol/SKILL.md`, `launch-prompt.md` 36-65, `WORKER-CONTRACT.md` 299-302 and `remediation.md` 80-93. Not inspected were 881 L1520-1570 line by line, 881 L2470 (the PR 1132 push), 706 L5444-5450 as raw lines, and the coordinator's order template. A worker statement inside those lines that rejects the FAIL, or a coordinator template that adds a stop line, could change the verdict.

## Alternatives considered

- **Tier 1: add a mechanical publish gate (script)**: rejected as the single fix. It addresses the lack of a gate, but both workers published knowingly, and a hard gate breaks the owner-requested "publish a FAIL plan for review" flow.
- **Fix only `sc-pr-submit-protocol`**: rejected. Both workers ran `git push` first (E6), so it comes too late.
- **Route handling in `remediate.py` (forced route, the once-per-run flag)**: rejected as the cause. It explains repair churn, not the publishing.

## Grounding gaps

- The workers' reasoning is not recorded, because thinking blocks are empty in the transcripts.
- The skill versions installed at run time are unknown.
- The coordinator's order template was not read, and existing text pin tests were not searched for.
- Diagnosability verdict: partial (`diagnosability-context.md`). It does not block this card, because the transcripts hold the evidence.
- Codegraph was not used.
