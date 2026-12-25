# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2, plus Round 2.5 (invariant probe)
- Convergence achieved: 95% agreement on diff points (20 of 21), but BLOCKED by 7 high-severity probe findings
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3

V1 = variant-1-opus-architect.md, V2 = variant-2-sonnet-refactorer.md, V3 = variant-3-haiku-qa.md. Statements are the advocates' own words, saved as returned.

## Round 1: Advocate Statements

### Variant 1 Advocate (opus:architect)

**Position**: V1 should be the base. It can reach either verdict from 12 distinct cases, names exact models, and assigns snapshot saving to a session allowed to do it. It should take V2's snapshot refs, fault handling and leaner deliverables, and V3's test sourcing.

**Steelman of V2**: V2 is the simplest design that still isolates one change. Existing accepted tests avoid a new source of author bias, and one adviser removes the pick step. Its byte-equality test (FR-8) proves that only the rulings differ. It leaves a twice-broken pair out of both sides' acceptance totals, which is fairer than my rule. Its refs keep exact snapshot ids and survive removal of the worktree.

**Steelman of V3**: V3 best protects against a false PASS. It maps every criterion to a check, keeps today's permitted repair, demonstrates isolation with a failing access attempt, and hashes the whole input list. It also sees that a valid check need not fail on the failed snapshot when the reviewer covers that defect.

**Key strengths claimed**:
1. Smallest paid test: PASS is possible after 12 pairs, about 130 calls with the pilot (V1 section 8). V2 needs all 24 pairs, 210 sessions (V2 section 5). V1 states the chance of a lucky size count: 3.9%, against 3.2% for 17 of 24 (section 6).
2. Leak guards: tests must import the export's own package (NFR-3), and historical advice never reaches a run (FR-4).
3. The reviewer is tried on known answers before it may decide (section 8), and comes from a different model family than the executor and advisers (decision 7).
4. A pair with a rejected A can still count for B (section 6). Otherwise, the more often A fails, the harder it is for B to pass.

**Weaknesses identified in V2 and V3**:
1. V2 has the worker write refs (2.9), which the worker rule forbids.
2. V2 checks that tests fail on the start snapshot (2.4), not the failed one. Such tests may already pass on the failed attempt. V2 also admits they may hit B harder (section 6).
3. V2 and V3 use `opus` as both adviser and reviewer, so a model judges work built on its own advice.
4. V3 scores its pilot cases (decision 5) after the runner was fixed on them.
5. V3 stops with FAIL on an infrastructure interruption (NFR-6), so an outage could decide the result.
6. V3's `haiku` helper risks failing the idea because of a weak model.
7. V3's cap of one case per package is tight: V1's pool spans 14 packages and V2's 15, while V3 needs 12.

**Concessions**:
- Hand-writing 2 to 6 checks for each of 14 cases is costly under the line limit. Start from historical tests, as V3 does, and keep my rule on allowed names.
- Refs are simpler than my archives. The guard script refuses `git archive` but does not flag `update-ref` outside branch refs (`launch-level-guard.sh:848-858`). The worker rule still applies, so the coordinator should write them.
- My rule for void runs is biased against B. V2's is fairer.
- My plan declares only the change in pair count. It must also declare the per-pair token ratio and the rule on a rejected A.
- "Smaller accepted change" can fairly be read as needing both sides accepted. Report that count too.
- My 1,000-line limit removes large changes, where removal may help most.
- Running the counter over all past cases is optional and can go.
- Haiku as second adviser departs from today's step, which intends a model from another family (`retry.md:188`).

**Shared assumptions**:
- A-001: QUALIFY. It holds only for cases whose tests are shown to run in an export before the freeze.
- A-002: QUALIFY. One real probe call must show the served model and all token kinds before the runner is built further.
- A-003: QUALIFY. The script can stand for today's step only with the adviser change, missing repair and missing live session stated in the result.
- A-004: REJECT. The executor affects how well rulings are followed, and today's adviser choice depends on its tier (`retry.md:184-199`).

**Per-point positions**:

| Point | Best approach | One-line reason |
|---|---|---|
| S-001 | V1 | Its tables make the models, pass rule and run plan easy to check. |
| S-002 | Mix: V2's seven pieces, V1's coordinator-run first step | Reusing old tests removes the need for two check-writing pieces. |
| C-001 | V1 and V2 (same) | No repair keeps the trial small; the lost fidelity must be stated. |
| C-002 | Mix: V3's sourcing, V1's names rule | Reuses tests, fills gaps and avoids rewarding a copy of history. |
| C-003 | V1 | It is the only plan that can PASS after 12 pairs. |
| C-004 | V1 | Cap of two leaves reserves; larger cases follow if they run out. |
| C-005 | V1, also reporting the both-accepted count | A's failures should not make it harder for B to pass. |
| C-006 | Mix: V2, plus V3's binary exclusion | Counts `.dev/` files that a case really delivers. |
| C-007 | V1 | Exact ids, one large adviser, and a reviewer from another family. |
| C-008 | Mix: V2's pure function, V3's "unknown" result | Smallest counter that does not guess when evidence is missing. |
| C-009 | Mix: V2's refs, written by V1's coordinator | Exact and cheap, and respects the worker rule. |
| C-010 | V1 | Pairing handles varied case sizes; scoring cost belongs to neither side. |
| C-011 | V1 and V2 (same) | Cases used to fix the runner should not be scored. |
| C-012 | Mix: V2's exclusion, V1's pause | Treats both sides equally without forcing a full rerun. |
| X-001 | V1 | A worker may not write refs, so the coordinator acts. |
| X-002 | V1, declared before the freeze | An accepted, smaller B against a rejected A is a real gain. |
| X-003 | V1 | Both dates fit their own pools; act on the earliest, 2026-12-26. |
| A-001 | V1 (import check and reserves) | Tests the environment and replaces cases that cannot run. |
| A-002 | V2 (early probe call) | Finds a missing record before most of the runner is built. |
| A-003 | Mix: V1's stated limits, V2's byte-equality test | One limits the claim; the other proves the sides match. |
| A-004 | V1 | Exact executor id on both sides, with the unknown history disclosed. |

### Variant 2 Advocate (sonnet:refactorer)

**Position**: V2 should be the base, with V1's safety fixes and V3's sharper stop rule added. A pair (one case run on both sides) costs 7 model sessions in V2 and 9 in V1. V2's first pass is 84 sessions against V1's 108 (V2 L114-121, V1 L171-177).

**Steelman of V1**: A wrong experiment is worse than a long one. Two advisers and the mechanical pick keep side A (today's third attempt) recognisable (L117). Hidden checks must fail on the failed attempt and may not depend on the historical solution's names, so they target the real fault (L42-43). Exact model ids matter because short aliases point to model pools (L23). The import check stops old tests silently running current code (L135). Historical advice is kept out of runs (L113). A clear win can pass after 12 pairs (L150).

**Steelman of V3**: The control should be what runs today, with nothing flattering the new idea. It alone keeps the local repair after attempt 3 (L14), which `retry.md:163` confirms today allows. It stops once 17 wins is impossible (L52). Unaccepted pairs score zero improvement (L31). It hashes the whole input list, has a person confirm goals and blocks network for old code (L45, L25, L38).

**Key strengths claimed**:
1. One change between sides: removing the rulings block leaves adviser prompt and brief template byte-equal, as a requirement (L83).
2. No hand-written hidden tests. It uses the accepted version's own tests (L32), avoiding V1's two writing deliverables.
3. The blind reviewer is checked on all 14 cases (L33, L119), stronger than V1's two-case trial (V1 L180).
4. It keeps the issue's 24 pairs and three pass lines, and stops early only to fail (L43, L134).
5. It checks tests with no model calls, and requires one real call to prove model id and token counts can be recorded (L118, L170).
6. It has the fewest model seats that obey the panel rule (L51).

**Weaknesses identified in V1 and V3**:
1. V1 changes the pass rule. It fails at 7 of 12 although 17 of 24 is still reachable (L150-157).
2. V1 counts a size win even when A was rejected (L142), comparing against a change nobody accepted.
3. V1 has nine deliverables and agent-written checks under a 1,300-line cap: more work and a new bias source (L133, L217).
4. V3 scores the pilot cases after the runner may have been repaired against them (L16, L50).
5. V3 turns any interruption into a study FAIL (L42). A service fault says nothing about the idea.
6. V3 chooses the large `fable` model as executor without giving a reason (L18).
7. V3 does not address the command refusal V1 met when saving snapshots (V1 L24).

**Concessions**:
1. V2 has the worker write git refs (L62-63). That is wrong: workers may not, and refs change something outside the allowed folders. Withdrawn. The coordinator saves archives, as in V1.
2. V2 lacks the import check. Its "tests must fail at the start" rule catches only part of that risk.
3. The criteria sit in a brief that also holds the historical steps. V2 never says to cut at `Steps:`. Adopt V1 L113.
4. V2 names aliases. Adopt V1's exact ids.
5. Accepted tests can reject a good smaller change (L141). Drop name-dependent tests before the freeze, using V1's name rule.
6. V1 and V3 are closer to today's step. I keep one adviser and no repair for simplicity, but the result must say "simplified third attempt".
7. V3's continuous stop is better than V2's single checkpoint.
8. The counter needs no case data, so it should not wait for the case script (L166).

Not checked: whether any snapshot still restores, or how often past third attempts used a repair.

**Shared assumptions**:
- A-001 QUALIFY: Old test environments are unproven, so run the free test and import checks before any paid call.
- A-002 QUALIFY: One real call must show the served model and token counts before the runner is built around them.
- A-003 QUALIFY: A script with one adviser and no repair is only a simplified stand-in for today's step.
- A-004 QUALIFY: One executor on both sides keeps the comparison fair, but may change acceptance levels and the size of the effect.

**Per-point positions**:

| Point | Best approach | One-line reason |
|---|---|---|
| S-001 | V2 | Short decisions with rejected options are easiest to check. |
| S-002 | V2, with V1's independent counter | Seven pieces without a general framework or extra dependency on cases. |
| C-001 | V2 (same as V1) | Simpler and equal on both sides; V3 is more faithful, so state the limit. |
| C-002 | V2 plus V1's name rule | Reuses real tests and removes ones tied to the old solution. |
| C-003 | V2 with V3's continuous stop | Keeps the pass rule and saves runs once PASS is impossible. |
| C-004 | V2 plus V1's 1,000-line limit | Larger pool with bounded run size; recount after combining. |
| C-005 | V2 (same as V3 on wins) | Size is compared only between two accepted changes. |
| C-006 | V2 | Still counts real task files that live under `.dev/`. |
| C-007 | V2 seats with V1's exact-id discipline | Fewest seats, with no doubt about which model answered. |
| C-008 | V2 plus V3's "unknown, not due" | A small function that does not guess when evidence is missing. |
| C-009 | V1 | Coordinator-made archives in an allowed folder, proven by restoring. |
| C-010 | V2 | Matches the issue's wording and leaves scoring cost out of both sides. |
| C-011 | V2 (same as V1) | Pilot cases are never scored. |
| C-012 | V2 | One rerun and even treatment of A and B, without failing the study on one fault. |
| X-001 | V1 | The coordinator does what the worker may not. |
| X-002 | V2 and V3 | A rejected change is not a valid size baseline. |
| X-003 | V1's urgency | V2's date is right for its pool, but saving today costs no model calls. |
| A-001 | V2's free check plus V1's import check | Proves tests run, and run the old code. |
| A-002 | V2 | It names the real probe call and stops if recording fails. |
| A-003 | V2's stated limit, with V3's repair noted as omitted | Honest scope without building the repair subsystem. |
| A-004 | V2 (V1 also uses Sonnet), with a stated limit | Same mid-size executor on both sides; past executor is mostly unknown. |

### Variant 3 Advocate (haiku:qa)

**Position**: Keep the quality-engineer draft's safeguards (V3), but simplify its execution. A smaller change is a win only when required behavior survives. Prefer six independently tested pieces, a two-case pilot, and 24 planned pairs with failure-only early stopping.

**Steelman of V1**: V1 makes the experiment concrete and auditable. Its checks against importing today's installed package catch a convincing false success, and its coordinator-owned snapshot preservation respects worker restrictions (section 3 decision 9; section 5 NFR-3). Its staged comparison also takes efficiency seriously.

**Steelman of V2**: V2 correctly treats this as one small experiment, not a reusable platform. Reusing historical tests, proving that the shared prompt templates match, and stopping when 17 wins become impossible save work without inventing results (sections 2.4, 3.2 FR-8, 5).

**Key strengths claimed**:
1. V3 maps every original requirement to a behavior check or cited review check. It supplements historical tests only where coverage is missing, rather than treating history as a complete specification (decision 4; deliverable 3).
2. V3 explicitly tests zero additions, missing usage, moved files, failed outputs, and the exact 17-win, 20%, and token boundaries. These are concrete protections against false PASS results (FR-8; deliverable 3).
3. V3 verifies the complete input inventory and tests forbidden access before execution. A new unlisted input or hidden-check leak cannot quietly change the experiment (Freeze section; deliverable 4).
4. V3 preserves unsuccessful outcomes and requires both outputs accepted before awarding a size win. Deleting necessary behavior cannot earn credit (FR-8 to FR-10).

**Weaknesses identified in V1 and V2**:
1. V1 awards size wins against rejected control outputs, and can PASS after 12 pairs. Those choices weaken the direct "smaller accepted changes in 17 of 24" claim (section 6).
2. V1 drops the reviewer if its pilot calibration fails. Removing a check does not resolve requirements that only review can assess (section 8).
3. V2's worker-written snapshot refs violate the stated worker restriction, regardless of whether files appear in the diff (section 2.9; FR-2).
4. V2 removes the second adviser and selection step, changing more than the necessary model substitution (section 2.7).
5. V2 requires historical tests to fail the start, even where the missing requirement is review-only, and excludes repeatedly invalid pairs from acceptance totals (section 2.4; FR-15).

**Concessions**: V3 is too dense. V2's organization and separate pilot cases are better. V3's one-case-per-package requirement could unnecessarily block the trial. Its claimed preservation of third-attempt repair is not established by the supplied context, which documents repair after attempt 2. Its hidden-review tokens belong in separate evaluation overhead, not the main workflow-token comparison.

**Shared assumptions**:
- A-001 QUALIFY: Old test environments must work in isolated exports before a case becomes eligible.
- A-002 QUALIFY: The smallest pilot must prove served identities and complete usage reporting before scoring.
- A-003 QUALIFY: The result describes the verified scripted procedure, not automatically the live command.
- A-004 REJECT: Historical executor choice can affect results, so an unknown executor limits transfer beyond the frozen configuration.

**Per-point positions**:

| Point | Best approach | One-line reason |
|---|---|---|
| S-001 | V2 | Short decision sections make requirements easier to review. |
| S-002 | V3 | Six testable pieces avoid unnecessary delivery overhead. |
| C-001 | V1/V2 | One rebuild without repair is smaller and clearly bounded; call it a simplified replay. |
| C-002 | V3 | Reuse historical checks, filling only demonstrated requirement gaps. |
| C-003 | V2/V3 | Plan 24 pairs; stop early only when success becomes impossible. |
| C-004 | V2 with V3 reporting | Permit two cases per package and disclose shared-history dependence. |
| C-005 | V3 | Require both accepted; unsuccessful pairs contribute zero improvement. |
| C-006 | V3 | Count all delivered files so moving work cannot manufacture savings. |
| C-007 | V3 with verified identities | Retain two advisers and selection, with one large adviser and one small adviser. |
| C-008 | V3 | Count distinct fix events within a task and uninterrupted tree history. |
| C-009 | V1/V3 | Coordinator-prepared exports preserve evidence without shared refs or worker writes. |
| C-010 | V2 with V3 completeness | Compare workflow-token medians; report hidden scoring and all failed-work usage separately. |
| C-011 | V1/V2 | Keep pilot cases separate from scored cases to reduce preparation bias. |
| C-012 | V3 | Stop on compromised evidence rather than selectively replacing inconvenient results. |
| X-001 | V1/V3 | The coordinator performs any required version-control actions; workers do not. |
| X-002 | V2/V3 | A rejected control is not an accepted-size benchmark. |
| X-003 | V3 with V1 urgency | Preserve snapshots promptly; folder dates do not establish object cleanup dates. |
| A-001 | V3 | Establish old-environment viability through preparation tests, not assumption. |
| A-002 | V2/V3 | Probe actual identity and usage reporting before the scored study. |
| A-003 | V1/V3 | Verify preserved retry behavior and state every deliberate substitution. |
| A-004 | V3 with explicit limitation | Fix the executor across sides without claiming independence from historical model choice. |

## Round 2: Rebuttals

### Variant 1 Rebuttal (opus:architect)

**Response to criticisms**
- **It changes the pass rule and fails at 7 of 12 (V2).** Changing it is allowed: the issue calls its numbers proposals the plan may change before the freeze (`.dev/issues/1670/issue-body.md:47`). Failing at 7 is wrong, because 17 of 24 is still reachable. I now continue while 17 is reachable.
- **PASS after 12 pairs weakens the claim (V3).** Slightly. With coin-toss pairs, 17 of 24 is reached by luck 3.2% of the time. Adding an early PASS at 10 of 12 makes it 4.3%. Round 2 only repeats the same 12 cases. The plan must declare the change.
- **Size wins against a rejected A (V2, V3).** They are right that a rejected change is no size baseline, so the 20% median and the token line exclude such pairs. I keep them in the win count (see new evidence). If A produced no final files, B gets no win.
- **It drops a failed reviewer (V3).** Conceded. Fix the reviewer before the freeze and test again, or stop.
- **A two-case reviewer trial is weak (V2).** Conceded. Check all 14 cases (28 calls).
- **Nine deliverables and hand-written checks (V2).** Conceded. Use seven pieces and historical tests, and write checks only for gaps.
- **More calls per pair (V2).** True: 9 against 7. With both rounds, my draft costs 238 calls against V2's 210. It is cheaper only when it stops early.

**Updated assessment**
- **V2** is stronger than I first said. Withdrawing its refs and adopting exact ids, the import check and the cut at `Steps:` removes its main faults. Dropping one adviser and the pick step still moves side A further from today's step.
- **V3** has the best test sourcing, boundary tests and reachability stop. Three rules remain wrong: scoring pilot cases (its advocate conceded this), FAIL on an outage, and zero improvement for pairs not jointly accepted, which mixes acceptance into the size median.
- V3's advocate doubted that today allows a repair after attempt 3. It does (`retry.md:163`). Leaving it out is a real simplification and must be stated.

**New evidence**
- **Requiring both sides accepted may make PASS nearly unreachable.** In history, 34 of 42 usable cases (81%) ended at attempt 3. If each side were accepted at that rate independently, only about 15.7 of 24 pairs would be jointly accepted. Even if B were smaller every time, 17 wins would come up only about 38% of the time. Under my rule it is about 93%. This is a rough guide: results within a case are probably linked, which raises the first figure, and history included repairs.
- **Safeguard:** print both counts, and say so plainly if the verdict depends on wins against a rejected A.
- **My revised stop rule** reaches the size count 78% of the time if B wins 75% of pairs. My draft gives 73%, and plain 17 of 24 gives 77%.

**Final per-point positions**

| Point | Best approach | Changed? | Reason |
|---|---|---|---|
| S-001 | V1 | no | Tables make the rules easy to check. |
| S-002 | V2's seven, coordinator saves first, counter independent | no | Less work, and snapshots are safe first. |
| C-001 | V1/V2 | no | Smaller trial; state the missing repair. |
| C-002 | V3 sourcing + V1 names rule | no | Reuses tests without rewarding copies. |
| C-003 | V1's PASS at 10 of 12 + V3's reachability stop | yes | Short when clear; keeps every path to 17. |
| C-004 | V1 | no | Cap of two; larger cases stay in reserve. |
| C-005 | V1, both counts reported | no | A's failures should not block B. |
| C-006 | V2 + V3's binary exclusion | no | Counts delivered `.dev/` files. |
| C-007 | V1 | no | Exact ids, keeps the pick step, independent reviewer. |
| C-008 | V2's function + V3's "unknown" | no | Small, and does not guess. |
| C-009 | V1 archives, made by the coordinator | yes | Stays in the allowed folder; proven by restoring. |
| C-010 | V2 | yes | Side-by-side medians match the issue; report my ratio too. |
| C-011 | V1/V2 | no | Cases used to fix the runner are not scored. |
| C-012 | V2's exclusion + V1's pause | no | Treats both sides alike; an outage is not a FAIL. |
| X-001 | V1 | no | Workers may not do this. |
| X-002 | V1 for the win count only; medians need both accepted | no | See new evidence. |
| X-003 | V1's urgency | no | Folder dates are not object dates, so save now. |
| A-001 | V2's free test check + V1's import check | yes | Proves tests run, and run old code. |
| A-002 | V2 | no | Probe before building the runner. |
| A-003 | V1's stated limits + V2's byte-equality test | no | Limits the claim and proves the sides match. |
| A-004 | V1, limit stated | no | Same exact executor on both sides; do not generalise. |

Not checked by this advocate: whether any snapshot restores, or whether the exact model ids can be started. The percentages treat pairs as independent and cover only the size count.

### Variant 2 Rebuttal (sonnet:refactorer)

**Response to criticisms**

| Criticism of V2 | Answer |
|---|---|
| A worker writes saved references | Concede. The coordinator saves archives. |
| Tests need only fail on the start snapshot, not the failed one | Partly answered. My section 2.4 also requires the reviewer to reject the failed snapshot. The test check alone is weak. |
| Old tests may hit the remove-first side harder | Concede. Drop tests that depend on names from the old solution. |
| Opus both advises and judges | Concede. Use a judge that gives no advice. |
| One adviser and no pick step move side A from today | Concede. |
| A pass needs all 24 pairs | Concede. Allow an early pass. |
| Review-only requirements may not fail at the start | Concede. Tests plus reviewer together must reject the failed work. |
| Twice-broken pairs leave the acceptance totals | I keep this. It treats both sides alike. |

**Updated assessment**

V1 is now the stronger base for safety and stopping. V3 was right to keep the repair (the in-place fix after a failed review). I was wrong to drop it.

I accept V1's warning that requiring both sides accepted makes 17 of 24 nearly unreachable. It is worse than V1 said. Of 34 past third attempts that finished, 7 needed the repair after attempt 3. Without repair the historical rate is 27 of 42 (64%), not 81%. V1's own rule then passes only 33% of the time even if the remove-first side is always smaller.

Rule I now back:
- Both sides get one repair, under today's limit on how widespread the faults may be.
- Compare size only where both sides are accepted.
- The remove-first side must be smaller in at least 17/24 (71%) of those pairs, with the 20% median cut.
- Fewer than 10 such pairs means FAIL.
- Stop with FAIL at the 8th such pair that is not smaller, or when 10 is out of reach.
- Pass early if 10 of the first 12 pairs are both accepted and smaller, and the other lines hold.

If it is truly smaller in 75% of pairs, this passes the size test about 65% of the time at 81% acceptance, and 36% at 64%. Luck alone passes about 5%, against 3.2% for the issue's rule. This changes the issue's numbers, so declare it before the freeze and show the owner.

**New evidence**
- Today's main model ladder pairs a Claude adviser with a GPT adviser (`src/superclaude/skills/sc-implement-protocol/refs/retry.md`, "Model ladder"). Opus plus GPT 6.1 Sol repeats no model, so it obeys the owner's rule.
- The repair needs an ordinary review before hidden scoring. A pair rises to about 11 model sessions, plus 2 for each repair.

**Final per-point positions**

| Point | Best approach | Changed? | Reason |
|---|---|---|---|
| S-001 | V2 | no | Short decisions are easy to check. |
| S-002 | V2's seven pieces, independent counter, snapshots first | no | Least structure; the runner piece may need splitting. |
| C-001 | V3, simplified | yes | 7 of 34 successes needed it. |
| C-002 | V3 sourcing + V1 names rule | yes | Fill only real gaps. |
| C-003 | V1 early pass + V3 reachability stop | yes | Smaller paid test. |
| C-004 | V2, no size limit | yes | Large changes may benefit most. |
| C-005 | Share rule above | yes | Fair size comparison that can still pass. |
| C-006 | V2 + V3 binary exclusion | yes | Binary files have no line count. |
| C-007 | Opus and GPT Sol advisers, Sonnet executor, Opus helper, GPT Terra judge, exact ids | yes | Closer to today; independent judge. |
| C-008 | V2 function + V3 "unknown" | no | Does not guess. |
| C-009 | V1 | no | Coordinator archives, proven by restoring. |
| C-010 | V2, also report all-run totals | no | Matches the issue and shows failed work. |
| C-011 | V1 and V2 | no | Pilot cases are never scored. |
| C-012 | V2 exclusion + V1 pause | yes | An outage need not force a full rerun. |
| X-001 | V1 | no | Workers may not write references. |
| X-002 | V2 and V3 | no | Rejected work is no size baseline. |
| X-003 | V1 urgency | no | Saving now costs no model calls. |
| A-001 | V2 free test check + V1 import check | no | Proves old code is what runs. |
| A-002 | V2 | no | Probe every model id first. |
| A-003 | V2 identical-prompt test + V3 repair + stated limits | yes | Closer stand-in for today. |
| A-004 | V2, limit stated | no | Same executor on both sides. |

Not checked by this advocate: the pass chances are its own rough calculation (pairs treated as independent, early pass left out, history with two Opus advisers); whether GPT Sol or Terra can be started by the runner; whether any snapshot restores.

### Variant 3 Rebuttal (haiku:qa)

**Response to criticisms**
- **Pilot cases were scored after preparation fixes.** Conceded. Fresh sessions do not remove that bias. Pilot cases must stay outside the scored set.
- **An outage becomes a study failure.** Conceded. A service interruption is not evidence against removal-first. Allow one recorded infrastructure retry on either side. Pause if it fails again. Preserve partial results and report an incomplete comparison.
- **The adviser also judges its own advice.** Conceded. Use a judge that supplied no advice. Keep two advisers, with distinct large models or one large and one small model.
- **The small removal helper could sink the idea.** Fair criticism. Small does not establish adequate performance. Check its rulings during the pilot. Freeze a justified helper choice, not an unexplained cheap choice.
- **The executor choice is unexplained.** Conceded. Use one justified, verified executor on both sides. Do not claim that the result transfers to other executors.
- **One case per package could exhaust the pool.** Conceded. Allow two. Report shared history and repeated cases as limits.
- **Snapshot preservation ignores worker restrictions.** Conceded. "No shared references" is insufficient. The coordinator must perform preservation actions that workers cannot perform, then prove restoration.
- **Zero improvement for unsuccessful pairs distorts the median.** Conceded. Acceptance already has its own gate. Measure size reductions only between accepted outputs.
- **The draft is dense and overbuilt.** Conceded. Use short decisions and seven bounded pieces. Keep boundary tests and input checks, not extra process.

**Size dispute:** I now back Variant 2's revised rule. Compare only pairs where both outputs are accepted. Require removal-first to be smaller in at least 71% of those pairs, with at least 10 such pairs. Keep the 20% median reduction and acceptance gate. This changes the issue's pass rule and needs approval before freezing. Report accepted removal-first outputs against rejected controls separately, not as size wins.

**Repair dispute:** Both sides should receive today's eligible repair after attempt 3, with the inherited limits and remaining budget. My Round 1 concession was wrong. Omitting repair changes the control unnecessarily.

**Updated assessment**

Variant 1 supplies the strongest preservation and model-separation safeguards. Its rejected-control win count still compares against work that failed acceptance. Its rough probability estimates do not resolve that measurement problem.

Variant 2 is now the strongest base. It has adopted repair, independent judging and gap-based checks. Its revised size rule is clearer. Its stopping rules still need correction: under a percentage rule, an eighth non-win does not always make success impossible. Freeze and test the arithmetic before scoring.

Keep the two-case pilot and extrapolate from it. Plan up to 24 scored pairs. Stop when success is mathematically impossible. Do not quietly combine the revised denominator with an early-pass rule designed for another threshold.

**Final per-point positions**

| Point | Best approach | Changed? | Reason |
|---|---|---|---|
| S-001 | V2 | no | Short decisions are easier to check. |
| S-002 | V2, seven pieces | yes | Less density and clearer boundaries. |
| C-001 | V3 repair | yes | Both sides retain today's eligible repair. |
| C-002 | V3 plus V1 naming limits | no | Fill real gaps without copying historical design. |
| C-003 | Sized pilot, corrected stopping | yes | Extrapolate first; test the revised arithmetic. |
| C-004 | V2 package cap | no | Two cases per package leaves reserves. |
| C-005 | V2 revised share | yes | Compare accepted work without mixing acceptance into size. |
| C-006 | Delivered files, no binaries | no | Moving work must not manufacture savings. |
| C-007 | Independent roles | yes | Justify models and separate advice from judgment. |
| C-008 | V2 function, V3 history rules | no | Keep the counter small and missing evidence unknown. |
| C-009 | Coordinator-preserved exports | no | Respect restrictions and prove restoration. |
| C-010 | V2, complete accounting | no | Separate evaluation overhead; expose failed-work totals. |
| C-011 | V1/V2 | no | Pilot cases remain unscored. |
| C-012 | Retry once, then pause | yes | Infrastructure trouble is not hypothesis failure. |
| X-001 | Coordinator only | no | Workers cannot perform prohibited preservation actions. |
| X-002 | V2 revised share | yes | Rejected controls are no accepted-size baseline. |
| X-003 | Preserve promptly | no | Folder dates do not prove cleanup dates. |
| A-001 | Free tests plus import check | no | Prove the historical code actually runs. |
| A-002 | Early identity and usage probe | no | Missing measurements block scoring. |
| A-003 | Matching prompts plus repair | yes | Preserve behavior and disclose remaining substitutions. |
| A-004 | Fixed executor, limited claim | no | Equal settings do not prove broad transfer. |

Not checked by this advocate: snapshot restoration, model availability, the advocates' probability calculations.

### Orchestrator fact check during Round 2

The V2 rebuttal said 7 of 34 past third attempts needed the repair after attempt 3. That exact figure is not confirmed. A file search over `.dev/tasks/**/retries/` found a `repair-3-1.md` for 19 of the 87 past tasks that reached a third attempt (and `repair-4-1.md` or `repair-5-1.md` for 6), so repair after attempt 3 is a real and common part of today's step (`retry.md:163`). The share among the usable code cases must be counted when the cases are built.

## Scoring Matrix

Winner = the approach at least two of three advocates backed after Round 2. Level: L1 surface, L2 structure, L3 state, guards and boundaries.

| Point | Level | Winner (consensus approach) | Agreement | Confidence | Evidence summary |
|---|---|---|---|---|---|
| S-001 | L1 | V2 layout: short numbered decisions with rejected options | 2 of 3 (V1 dissents) | 70% | V2 and V3 advocates; V1 keeps its tables |
| S-002 | L2 | V2's seven pieces; coordinator saves snapshots first; counter independent of cases | 3 of 3 | 90% | All Round 2 tables |
| C-001 | L3 | Both sides get today's eligible in-place repair after attempt 3 | 2 of 3 (V1 dissents) | 75% | `retry.md:163`; 19 of 87 past tasks have `repair-3-1.md` |
| C-002 | L2 | Historical accepted tests as the source, V1's names rule, written checks only for gaps | 3 of 3 | 90% | All three |
| C-003 | L3 | Plan 24 pairs; stop with FAIL only when PASS is unreachable; early PASS allowed after 12 if declared and its arithmetic tested | 3 of 3 with V3's caveat | 70% | V1 and V2 Round 2; V3 asks for tested arithmetic |
| C-004 | L2 | V2 selection, cap of two per package, no line limit | 2 of 3 (V1 keeps limit) | 70% | V2, V3 |
| C-005 | L3 | Size compared only over pairs where both sides are accepted; share rule; rejected-A wins reported separately | 2 of 3 (V1 dissents) | 70% | V2 and V3 Round 2 |
| C-006 | L2 | V2 counted files plus V3's binary exclusion | 3 of 3 | 90% | All three |
| C-007 | L2 | Exact model ids, two advisers with the pick step, one fixed executor, a judge that gave no advice | Principles 3 of 3; second adviser seat and helper seat NOT agreed | 50% | V1: Opus + Haiku; V2: Opus + GPT Sol; V3: either |
| C-008 | L3 | V2's pure function, V3's "unknown" when evidence is missing | 3 of 3 | 90% | All three |
| C-009 | L2 | Coordinator-made archives in the ignored folder, proven by restoring | 3 of 3 | 90% | V2 withdrew refs |
| C-010 | L2 | V2: side-by-side medians as the issue words it; scoring cost outside both sides; all-run totals also reported | 3 of 3 | 85% | All three |
| C-011 | L2 | Pilot cases are never scored | 3 of 3 | 95% | V3 conceded |
| C-012 | L3 | One recorded rerun on either side, then the pair is left out of both sides and the run pauses; an outage is never a FAIL | 3 of 3 | 85% | All three |
| X-001 | L2 | The coordinator protects the snapshots | 3 of 3 | 95% | Worker rule |
| X-002 | L3 | A rejected A is no size baseline | 2 of 3 (V1 dissents for the win count) | 70% | V2, V3 |
| X-003 | L1 | Save now; folder dates are not object dates | 3 of 3 | 90% | All three |
| A-001 | L3 | Free test run plus import check before any paid call; reserves replace cases that cannot run | 3 of 3 | 90% | All three |
| A-002 | L3 | One real probe call per model id before the runner is built further | 3 of 3 | 90% | All three |
| A-003 | L2 | Byte-equal prompts apart from the rulings block, repair kept, every remaining substitution stated in the result | 2 of 3 (V1 without repair) | 75% | V2, V3 |
| A-004 | L2 | Same exact executor on both sides; the claim is limited to that configuration | 3 of 3 | 90% | All three |

Taxonomy coverage: L1 2 points, L2 11 points, L3 8 points. All three levels are covered, so no forced round.

## Convergence Assessment

- Points resolved: 20 of 21 (15 unanimous, 5 by two of three advocates)
- Points unresolved: 1 (C-007: which models hold the second adviser seat and the helper seat)
- Agreement score: 20 / 21 = 95%, above the 75% threshold
- Taxonomy gate: passed (L1 2, L2 11, L3 8)
- Invariant gate: BLOCKED. Round 2.5 found 7 HIGH-severity UNADDRESSED items (INV-001 to INV-007 in `invariant-probe.md`)
- Final status: BLOCKED_BY_INVARIANTS
- Round 3: skipped, depth=standard
- Handling: every probe item is carried into `refactor-plan.md` as a required change to the merged specification. Two things need the owner and stay open after the merge: the pass rule change (INV-001, INV-002) and the model seats (C-007, INV-007)
