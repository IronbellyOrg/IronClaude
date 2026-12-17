# Hypothesis: the publication gate has to sit where the pull request is opened (a script run by `/sc:pr-submit` Wave 0), with the same script in the launch prompt and the grant text before the commit. The two hook layers cannot host it in the first release.

**Agent**: system-architect (Tier 2, multi-component placement)
**Tier**: 2
**Timestamp**: 2026-12-03T15:05:26Z
**Cause class**: Other (missing gate; the hooks and prompts ran as documented)
**Claim class**: `mixed` (what each layer can see is static; whether workers obey a text gate is runtime)
**Evidence class**: `source_static` (source and design text read; transcript facts came from the parent's brief and `tier1-observation.md`, not re-read)
**Verdict direction**: `AFFIRM` (Tier 1's missing-gate claim stands; this card changes where the gate goes)
**Consistency with docs**: conflicts (a documentation gap, as in Tier 1: `WORKER-CONTRACT.md:301` grants the push without conditioning it on the review verdict)
runs-in=the two worker Claude Code sessions (issue-881 and issue-706), the RUN-SITE in `execution-locus.md`; SAME-ENV is unknown

## Claim

Every publication path ends at one of two places: the worker's own `git push`, or `/sc:pr-submit` opening the PR. Of the two, only the PR step can host a check that reads plan files without rewriting a hook invariant. Both hook layers are built to avoid exactly that. L1 is text-only and L2 never calls git. The damage in the incidents was the PR (1129 was merged with 10 blockers), not the bare branch push. So the gate is one shared read-only `remediate.py gate`, enforced by `/sc:pr-submit` Wave 0. The launch-prompt step and the grant text carry the same check before the commit. The analyst recommends that the pre-push hook stay out of the first release.

## Evidence

| # | Kind | Source | Content |
|---|---|---|---|
| E1 | source_citation | `launch-level-guard.sh:811-816` | At level `FS` the classes `SUBMIT`, `COMMIT` and `PUSH` are allowed. The guard denies none of them. Its only push shape check is the canonical `git push origin <branch>` regex (line 739). |
| E2 | source_citation | `launch-level-guard.sh:186-209, 422-434` | L1 parses only the tool name, the Skill name (not its args), the path and the command text. Its own comments call its checks "text only" (lines 797-798). Reading a plan contract would need new work: a cwd field, a file read and a Python call inside a 5-second hook. |
| E3 | source_citation | `launch-level-pre-push.sh:9-11, 17, 188-199` | L2 runs `bash -p` with a cleared environment and "git is never called". It reads only the pushed refs and the actor. It refuses only the three protected refs. An `ordinary` actor exits 0 before stdin is read. |
| E4 | source_citation | `docs/designs/sc-issue-launch-level-hook.md` (section 19.3, LIM-1, LIM-2, LIM-17) | A Monitor command or a `setsid` child reads `ordinary` (observed live, open). Any byte change to the hook template makes every claimed repository's hook read `conflict` and raises `W-L2-ABSENT`, until a person runs `rm` and re-claims. |
| E5 | source_citation | `WORKER-CONTRACT.md:23, 42, 301` and `launch-prompt.md:46-53` | Grants of commit, push and PR are conditioned on no review result. The submit block pushes at step 5 and calls `/sc:pr-submit` at step 6. |
| E6 | source_citation | `sc-pr-submit-protocol/SKILL.md:282` | Wave 0 is "Open PR + verify target". It checks the repository target and the PR head, not the plan. |
| E7 | log_evidence (parent brief, `tier1-observation.md`) | 706 stopped on "if the re-review fails, stop and report". Orders with no stop condition produced 1132 and 1137. | |

## Proposed Fix

One layer set, rolled out in this order:

1. **R1a, the gate.** Add `remediate.py gate`, the read-only script of the draft proposal's C3. It reads `review_verdict` and `open_blockers` only, and checks only packages the branch touches. It is the single parser every layer calls. It accepts one thing besides a clean package: an owner approval record bound to the head commit and the package ids (see the exception below).
2. **R1b, `/sc:pr-submit` Wave 0.** It runs the gate before `gh pr create` and halts with the blocker ids. This is the only layer that sees all three pushes' common endpoint, whether the order came from the submit block or from a coordinator-relayed order. It is where the merged damage came from. The halt text says "branch already pushed, no PR opened, the coordinator decides".
3. **R1c, text layers.** Add a gate step before the commit in the submit block (draft C6). On refusal the worker writes outcome `blocked` and does not commit or push, which avoids even a bare push. Add a condition to the Full Submit grant at `WORKER-CONTRACT.md:301` and line 23: the go does not cover a plan whose gate refuses. Make the coordinator's order template append "if the plan review fails, stop and report" (E7). The analyst did not read the coordinator duties, so the template wording is untested.
4. **R2, later and only if needed.** Give L2 a narrow check: a governed push refused when the working-tree contract of a touched live package says `review_verdict: FAIL`, using bash file reads and no git. Do not build it first.

### What each layer sees and can refuse

| Layer | Sees | Cannot see or refuse | Bypass | Cost |
|---|---|---|---|---|
| Launch-prompt step | The worker's own flow | Relayed orders that do not run the submit block | Skip the step (prompt text) | Low |
| Script called by the submit block | Plan files, via the shared parser | Not a layer by itself; whoever calls it can skip it | Same as above | One script, shared |
| `/sc:pr-submit` Wave 0 | The branch, the plan files and the PR step; the one place every path converges | The earlier `git push`; a direct `gh pr create` (L1 allows it at FS) | `gh pr create` by hand, which the grant text forbids | Low; a `plan_gate_ok` helper in `fsm.py` makes it testable |
| L2 pre-push | The push itself, the refs and the actor | Plan content (no git, no object reads); coordinator pushes; Monitor and `setsid` pushes read `ordinary` (LIM-1, LIM-2) | A Monitor or `setsid` push; editing the working-tree contract | High: template byte change forces a re-claim in every repo (LIM-17), and a bug blocks all governed pushes |
| Coordinator order template | The order text | A worker acting on a forged or older order | Not followed by the coordinator | Low; E7 shows it works |
| WORKER-CONTRACT grant | Authority wording | Nothing mechanical | Not read | Low; text only |

No layer can verify that the contract file is true, because the worker writes it (`mark --review-fail`). This gate stops inadvertent publication, not a determined agent. The design docs claim no more for L1 or L2.

### Pre-push hook: not in the first release

1. It cannot read plan state under its own invariants (E3). Reading the pushed commit needs `git`, and reading the working tree can disagree with what is pushed.
2. The bare branch push does little harm without a PR. The merged 1129 shows the PR is the harmful step.
3. Its actor selection misses Monitor and `setsid` pushes (E4).
4. It carries a re-claim cost in every claimed repository (LIM-17), and a bug there blocks all governed pushes. Ship it separately, with the version line bumped, after R1 shows that bare pushes of FAIL branches still happen.

### The owner's exception without an agent-typable flag

The gate has no `--allow` flag. After the owner says in chat that the failed plan is to be published, the coordinator runs a new coordinator-only verb, `issue-pipeline publish-ok <issue>`. It writes an approval record under the launch-level store, bound to the current head commit and the package ids, and the coordinator records the Ruling line as the memory rules require. The gate honours a record only while the head and package ids match, so the approval ends when the branch head moves. This follows the line-301 rule that the go ends when the head moves.

The coordinator then pushes and runs `/sc:pr-submit` in its own ordinary top-level session, as `WORKER-CONTRACT.md:300` allows. Workers are kept out of the verb by the same text guards as the other coordinator-only verbs. Add `*issue-pipeline*publish-ok*` to the TAMPER case at `launch-level-guard.sh:462` and bump the guard version. The store path `.claude/state` is already a tamper token (line 784). This is the same strength as the existing `release-worker` and approval-row protection, with no new trust model. A worker relayed the order by the coordinator cannot self-approve, because the record is written by the coordinator's command, not by a prompt.

### Draft critique (`remediation-proposal.md`)

- C3, C6 and C7 stand. The analyst checked by reading that the `~/.claude/skills/...remediate.py gate` command does not match the guard's tamper tokens (only `.claude/settings`, `.claude/hooks` and `.claude/state` do); it did not run it.
- The "owner pushes in their own terminal" exception (line 10 of the draft) is incomplete. `/sc:pr-submit` Wave 0 would refuse the coordinator or the person too. The exception needs the head-bound approval record above, or the person falls back to a plain `gh pr create` with no review monitor.
- C8 should be R2, as the draft already says. The reasons above go further: it is not just risky but cannot read the plan.

### Files and tests

- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`: the `gate` subcommand and the approval-record check.
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` and `src/superclaude/pr_submit/fsm.py`: the Wave 0 step and `plan_gate_ok`.
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: the submit block step.
- `src/superclaude/core/WORKER-CONTRACT.md`: lines 23, 42 and 301.
- `src/superclaude/hooks/scripts/launch-level-guard.sh`: the `publish-ok` tamper pattern.
- New tests: the gate refuses FAIL and passes a clean package; an approval record for another head or other package ids is refused; `plan_gate_ok` fails closed; the rendered full `--submit` prompt has the gate step before `git commit`; a guard test that a bound worker's `issue-pipeline publish-ok` is denied.

## Confidence

Self-reported confidence: 0.6
- Evidence grounding: 0.5. The hooks and grant text were read; the transcripts are second-hand.
- Runtime check: 0.5. There is no executed reproducer, and obedience to a text gate is a runtime fact only the transcripts show.
- Symptom coverage: 1.0 for the PR path (all three PRs); 0.5 for the bare branch push, which only the text layers cover.
- Reproducibility fit: 0.5.
- Fix directness: 0.5. It touches six files.
- Domain coherence: 1.0.

## Risks

The gate trusts a contract the worker writes. Text-layer coverage of the pre-PR push depends on workers following the prompt. The approval record adds one coordinator verb and one guard pattern, and a guard version bump. Whether `fsm.py` is called by code or only described in `SKILL.md` prose is not read; if prose, Wave 0 is agent-executed and so skippable.

## If I'm wrong, it's probably because...

The pushed branch, not the PR, is the harm that matters to the owner, in which case only the L2 hook closes it and the deferral is wrong.

## Falsification standard

If the raw transcripts show the worker running `gh pr create` directly or a push by a path that `/sc:pr-submit` does not cover, the Wave 0 placement is weaker than claimed. Reading `fsm.py` and the skill to show Wave 0 has no code-run call site would weaken the "deterministic" claim and push the gate toward a script the worker must call.

## Evidence classification

- **Claim class**: `mixed`. Layer visibility is static; worker compliance is runtime.
- **Evidence class**: `source_static`.
- **Runtime check performed?**: no. The analyst runs no commands, and the guard and hook behaviours are from reading source.
- **If REFUTE verdict, coverage statement**: not a refutation. Not inspected: `fsm.py`, the coordinator duties, the rest of the pr-submit skill and the raw transcripts. Any of them could change where Wave 0 enforcement runs.

## Alternatives considered

- **L2 hook first**: rejected, for the four reasons above.
- **L1 guard classifies the push by plan state**: rejected; text-only by design and it cannot read the Skill args.
- **Launch prompt and order wording alone**: rejected as the sole layer. The order text is the coordinator's, and a wording fix leaves the next order unprotected.

## Grounding gaps

- Not read: `fsm.py`, the coordinator duties section, the rest of `sc-pr-submit-protocol/SKILL.md` beyond the Wave 0 lines, and the raw transcripts.
- Codegraph rows were not used.
- The `.claude` tamper-token check on the gate command is by reading the guard, not by running it.
