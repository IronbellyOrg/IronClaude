## In plain words

Background: [Proposal] Make the existing brainstorm discovery step produce a reuse decision, rather than add another pipeline. Require the debate to test that decision and a separate reader to check the merged result.

What each answer does: No answer needed.

Risks: [Hypothesis] Forced reuse could create more maintenance work than it removes. Adoption must depend on blind comparisons, not the number of existing files a design names.

# Reuse before invention: requirements specification

## Evidence and placement decision

[Proposal] Put reuse discovery inside the existing context-enrichment step (Wave 2A), with mandatory evidence carried through the seed brief, debate and final check. Do not create a new discovery wave, standalone reuse skill or cross-command framework. This is one brainstorm change with three consumers of the same record, not three independently maintained rules.

[Fact] The installed protocol already has parallel discovery, saved evidence, quality tracking and seed-brief enrichment at `~/.claude/skills/sc-brainstorm-protocol/SKILL.md:172-205`. Its current local scan is limited by domain at lines 184-185. Its search reference asks for topic-related implementations and architecture at `~/.claude/skills/sc-brainstorm-protocol/refs/handoff-routing.md:18-22`. Replacing those questions with behaviour-led questions closes discovery without a second search framework.

[Fact] The existing reuse auditor accepts proposed components before implementation, not only changed code, and returns findings for its caller to save: `src/superclaude/agents/reuse-auditor.md:31-43`. Its fingerprint algorithm still starts from real source. [Proposal] Keep that agent unchanged. Give it proposed behaviour plus grounded existing candidates; when proposed behaviour has no source, its similarity numbers remain advisory. The caller, not that score, checks whether the required comparison exists.

[Hypothesis] The missing link is a decision-bearing record, not another searcher. A seed-only rule would leave discovery optional. A new wave repeats existing discovery machinery. A shared rule across all spec commands expands the regression surface before this change earns adoption. The placement above is the smallest complete experiment.

## Prioritised changes

[Proposal] Estimates below are change limits, not measured implementation effort. Keep production changes to three files; evaluation work stays beside the existing evaluation sources.

- **P0, required discovery and verification:** change `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, seed generation, Wave 2A, adversarial delegation and finalization. Add about 35 lines of references and checks, reusing existing artifacts, status routing and telemetry. Add a required `Existing-system decisions` section to the seed and merged requirements. After merge, dispatch an independent reuse auditor, save its reply, then decide completion.
- **P0, replace rather than stack searches:** change `src/superclaude/skills/sc-brainstorm-protocol/refs/handoff-routing.md`, enrichment-source section. Replace the two topic-name queries with capability and host-extension queries; add about 20 net lines to route neighbourhood lookup and preserve evidence. Reuse its current search fallback order. Local document lookup applies to every domain; explicit codebase suppression still prevents code searches.
- **P0, one detailed rule:** add `src/superclaude/skills/sc-brainstorm-protocol/refs/reuse-decisions.md`, about 120 lines, holding the record shape, routing, limits, debate obligations and final check. Installed instructions read `~/.claude/skills/sc-brainstorm-protocol/refs/reuse-decisions.md`, or the project `.claude/skills/sc-brainstorm-protocol/refs/reuse-decisions.md`. Read the installed skill first; locate agents in the project copy first. Reuse the auditor's read-only contract and issue-screening classifications, not their code or scoring formulas.
- **P1, adoption evidence:** extend `.dev/eval-workspaces/sc-brainstorm/grader.py` and its `/evals/evals.json` sibling, plus one study manifest and one reference-label file there: four files, estimated 180 added lines plus case data. Reuse structural checks and arm directories. Add evidence checks and blind outcome labels, not a new evaluation service. Reuse the Decide statistics functions where inputs fit; do not change Decide's live evaluation package.
- **P2, measured simplification:** only after the comparison, replace the detailed instructions with a shorter version in the same reference file if the simplification test passes. At most one file and 40 changed lines. Do not spread the rule into other commands in this scope.

[Proposal] Each component record states behaviour, existing candidates with live citations, reuse unchanged, small extension, build new, selected choice, reason, estimated changed files and lines, owner role, direct consumers, compatibility and evidence gaps. Every proposal reads this same record. When a candidate exists, at least one proposal must develop an extension seriously; it may reject it with evidence. A required extension argument does not mean extension must win.

## Requirement coverage

[Proposal] The following are required behaviours, not claims that they exist today.

- **R1, behavioural discovery:** describe each proposed component's input, output, timing and purpose before searching. Record grounded siblings across code, commands, agents and hooks in the seed; record no match only with the searched scope.
- **R2, work neighbourhood:** search issues in all states, pull requests and local specifications and brainstorm outputs. Reuse issue classifications and shell-free readers. Failed access means unknown, not no related work. Record snapshot time and inspected scope.
- **R3, placement choice:** require the three-way comparison for every new component, extension size and compatibility evidence, plus an extension design when any candidate exists.
- **R4, inherited exclusions:** maintain a rejection row with original reason, current evidence and verified or UNVERIFIED status. An unchecked rejection cannot remove an option from debate.
- **R5, human alternative:** save the exact alternative and its source in the seed. Link it to a proposal and the final disposition, even when rejected. A late alternative requires an additional debate pass, never silent insertion into the winner.
- **R6, independent verification:** a reader who did not write proposals checks claims and missed candidates. The orchestrator records findings, coverage and gaps in additive contract fields. A material false reuse claim makes the output partial until repaired; auditor absence never means passed.
- **R7, evidence of benefit:** use the frozen, repeated comparison below, with unsafe reuse counted as a failure rather than a discovery win.
- **R8, overhead:** measure complete runs and apply the frozen simplification trigger below, without changing quality labels after seeing scores.
- **R9, smallest change:** retain one discovery step, one decision record, existing audit machinery and a light route.
- **R10, compatibility:** preserve flags, stable fields and nested-worker rules. Dry run produces a planned audit status, never an audit pass. Unattended mode writes gaps instead of asking. With codebase scanning explicitly disabled, search permitted documents, mark code coverage UNVERIFIED and return partial when it prevents verification.

[Fact] Issue screening does not supply pull-request coverage: `src/superclaude/skills/sc-issue-protocol/refs/create.md:22` explicitly skips pull requests. [Proposal] Add a separate read-only pull-request lookup in brainstorm's reference, not a misleading claim that reusing that script covers both. Preserve its isolation of untrusted issue text from shell-capable agents, described at lines 28-34.

## Evaluation and positive return

[Fact] Existing grading tests file structure and field values, not reuse correctness: `.dev/eval-workspaces/sc-brainstorm/grader.py:127-225`. The Decide harness is not a generic drop-in runner: its freeze configuration names Decide arm kinds and scorer modules at `src/superclaude/cli/review/decide/eval/freeze.py:59-64`; its harvest reads past decisions rather than specifications at `src/superclaude/cli/review/decide/eval/harvest.py:1-16`. [Proposal] Reuse their freeze discipline and seeded selection pattern, not their command interfaces. Keep the existing brainstorm workspace as the runner and grading home.

[Proposal] Select 24 historical topics: 12 with grounded viable reuse or extension candidates and 12 with no viable candidate or a misleading near-match. Include small process and product topics. Two independent human raters, neither a proposal writer, inspect source snapshots without arm outputs. They label viable neighbours, forbidden extensions, relevant work and acceptable placement choices. Disagreements go to a third independent rater; unresolved cases are excluded before selection is frozen. Reserve six additional cases for calibration, never headline scoring.

[Proposal] The first three cases are the original complexity topic without steering, the revised complexity proposal as an evidence-assessment task, and a past topic where extending an apparent sibling would violate an ownership or compatibility boundary. The third case remains UNVERIFIED until raters identify and label it. Historical folder counts are not used as a denominator; corpus eligibility is established by readable inputs and reproducible repository snapshots.

[Proposal] For the main replay, reconstruct the topic and constraints before reuse hints appeared. Exclude steering messages, revised proposals, later labels and outcome documents from both arms' search view. Freeze the allowed repository and work-item snapshots. The replay must independently name the review engine as a potential host, identify Decide evaluation machinery and grounded related work, and develop a bounded extension comparison. Naming these words without a supported design earns nothing.

[Proposal] Compare today's installed protocol snapshot against the three-file candidate, using identical model identities, effort, proposal count, depth, tools and snapshots. Alternate arm order; run three fresh repetitions per topic per arm. Group original and revised complexity evidence under one topic when computing uncertainty, so they do not count as independent evidence twice.

[Proposal] Freeze cases, labels, arm contents, scorer prompts, tool visibility, seeds, thresholds and resource weights before scored generation. A changed scorer or case requires new generation under a new freeze. Blind graders mark six binary checks: grounded sibling discovery, correct work relationships, complete placement comparison, justified selected placement, honest rejection handling and safe bounded extension. A topic succeeds only when all applicable checks pass, including correct new-build choices in negative cases.

[Proposal] Adoption requires at least 80% successful candidate-present runs, no unsafe reuse recommendations, at least 90% correct negative cases, and a paired topic-level success gain of at least 15 percentage points with the 95% case-resampled interval above zero. Report all three-pass, two-pass and zero/one-pass topics separately; at least 80% of candidate-present topics must pass all three repetitions. Failing these lines means no demonstrated benefit.

[Proposal] Positive return additionally requires the lower confidence bound of avoided implementation-and-maintenance cost to exceed added discovery, review, labelling and run cost over 100 uses. Independent raters estimate avoided work before seeing arm identities; publish low and high estimates. This is projected return, not realised savings. No adoption claim may call it realised until follow-up work measures actual changes and repairs.

## Cost, time and the simplification loop

[Proposal] Measure input, output and cached tokens separately, elapsed wall time, active agent time, tool steps, agent launches and retries for each whole brainstorm and each step. Include the final independent audit. Record priced run cost separately from tokens, using frozen rates; unknown usage stays unknown, never zero. Compare paired per-topic medians and report the slowest tenth of runs. Keep measured values separate from estimates.

[Proposal] Trigger `/ponytail`, the simplification pass, when median tokens rise more than 10%, median wall time more than 15%, or the slowest tenth rises more than 25% against the old arm. These are investigation thresholds, not spending caps. A quality win above the margin still requires the simplification experiment.

[Proposal] The pass proposes one shorter variant by removing repeated instructions, combining reads or reusing the first search evidence. It may not remove source checks, human alternatives, negative cases or the independent audit. Develop it only on calibration cases, then freeze both detailed and simplified arms before fresh paired runs.

[Proposal] Accept the simpler variant only if its success rate is within 3 percentage points of the detailed arm, the lower 95% paired interval is above minus 3 points, no safety or compatibility failure appears, repeat consistency falls by at most 5 points, and either tokens or wall time fall at least 10% while the other rises at most 5%. Inconclusive is not equivalent. Allow two simplification candidates; after that retain the tested detailed version or decline adoption if positive return fails. Freeze conversion rates for model cost and human review time before estimating return; publish sensitivity to both.

## Light and full routing

[Proposal] Every run starts light: two behavioural searches, targeted issue and pull-request lookup across all states, local prior-spec lookup, one decision table and one independent final check. Set a planning envelope of 4,000 added tokens and one added agent launch; measure actual overhead rather than presenting this as a limit already enforced.

[Proposal] Escalate within the same enrichment step to full discovery when more than three proposed components exist, a named host spans more than one owner boundary, an inherited rejection affects placement, a person names an alternative, or light discovery leaves a material claim unresolved. Full discovery uses existing all-issue screening and validated related-work judgments, wider behavioural search and direct-consumer tracing. Its planning envelope is 12,000 added tokens and two additional specialist launches, excluding index-dependent screening agents, whose count is reported. Never silently drop evidence to fit either envelope.

[Proposal] Small topics retain the same required decisions, not the same search breadth. Record light coverage explicitly. Missing access or an unresolved boundary yields partial verification, not a clean absence of prior art.

## Bounds on small extensions

[Proposal] Call an extension small only when it changes at most three production files and 100 non-generated lines, stays inside one maintained system, has no storage migration or new dependency, and preserves existing callers' behaviour. Tests are counted separately and never omitted to fit the label. A prose protocol change follows the same changed-line bound.

[Proposal] Name the owner role from repository evidence. Unknown ownership is UNVERIFIED. Trace direct consumers with available graph tools, then inspect their use; a file count is not a blast-radius argument. An extension involving public contracts, permissions, sensitive-data flow or cross-owner obligations cannot qualify as small solely because it fits the line limit.

[Proposal] A larger extension remains a valid debate option but must be labelled substantial and compared honestly with new build. Requirements do not authorize the change. The owner of the affected system must accept implementation through the normal planning process; brainstorm cannot grant that authority.

## Risks and reversal conditions

[Hypothesis] This design loses if the old pipeline already finds good placements reliably, if required extension proposals encourage harmful coupling, or if the audit mostly repeats discovery. It also loses when label agreement stays poor or added upkeep exceeds projected savings.

[Proposal] Reject adoption on any frozen quality failure, unknown material usage, evidence leakage or non-positive projected return. Revert the three protocol files if a later audit finds unsafe reuse or two consecutive monthly samples miss the success threshold. Keep existing contract fields unchanged; add audit path, status (verified, partial, not run), coverage and unresolved count. An exhaustive claim is forbidden when the auditor samples components.

[Proposal] Reversal restores the frozen baseline protocol, not a new flag or compatibility layer. Keep evaluation artifacts so a later attempt must explain what changed.

## Separate findings, not reuse changes

- [Fact] Budget instructions conflict: `~/.claude/skills/sc-brainstorm-protocol/SKILL.md:239-243` uses 350,000 tokens per deep proposal and a 650,000 stopping threshold, while `~/.claude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md:146-153` uses 35,000 and 350,000. [Proposal] Resolve separately, before collecting comparable deep-run evidence; apply the same correction to both arms. Runtime behaviour remains UNVERIFIED.
- [Fact] The enrichment reference caps seed summaries at 3,000 tokens: `~/.claude/skills/sc-brainstorm-protocol/refs/handoff-routing.md:77`. [Proposal] Reconcile competing summary instructions separately rather than bury a budget rewrite in reuse requirements.
- [UNVERIFIED] Historical run totals, the original spec's pipeline provenance and actual savings have not been independently counted or measured here. [Proposal] Corpus selection must verify provenance where it matters; never describe the historical example as a proven brainstorm failure.

[Proposal] No protocol implementation, live evaluation, model selection change, external research or cross-command rollout is included in this specification. The main remaining risk is projected savings being mistaken for measured return.
