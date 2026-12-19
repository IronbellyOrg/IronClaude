# Lens 02: Design and brainstorm (issue 1263 process RCA)

Abbreviations used below:

- B980 = `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/`
- D755 = `.dev/archive/worktree-leftovers-20261201/issue-755/.dev/issues/755/run-policy-debate/`
- ADV = `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`
- BRN = `src/superclaude/skills/sc-brainstorm-protocol/`

## 1. Stage and scope

This stage turns an issue into a chosen design before any tasklist exists.

- `/sc:brainstorm`: BRN`SKILL.md`, with Wave 1 dialogue at `:119-135` and the question banks in BRN`refs/socratic-templates.md`.
- `/sc:adversarial`: ADV, with the relevant parts at these lines:
  - shared-assumption extraction `:828-875`;
  - the ACCEPT, REJECT and QUALIFY answers `:985-998`;
  - the invariant probe `:1255-1300`;
  - convergence `:1384-1418`;
  - return-contract fields `:446`, `:464`, which carry HIGH open invariants only.
- `/sc:design` (`src/superclaude/commands/design.md`). None of the three issues used it: MISSING design files (`ls .dev/designs docs/designs`). Its Validate step checks only names, signatures and consumers (`:33`, `:65`). VERIFIED.

## 2. Evidence reviewed

Every item below was opened in this run (VERIFIED) unless it is tagged otherwise.

- 980 brainstorm 1: `.dev/brainstorms/20261201-terminal-asks-without-dispatch/brainstorm.md`.
- 980 brainstorm 2 (Task 1 of the plan): B980 `seed-brief.md`, `return-contract.yaml`, `merged-requirements.md` and the `adversarial/` files, plus `../brainstorm-decision.md`.
- 755 debate: D755 `analyze-report.md`, the `adversarial/` files (including the four advocate rounds), `merged-recommendation.md` and `../run-policy-open-items.md`.
- 1094: `scope-decision.md` (three options compared, not a brainstorm) and `coder-launch-prompt-requirements.md:30`, under `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-184542/artifacts/`.
- Shipped text: `src/superclaude/core/WORKER-CONTRACT.md:101-108` and `docs/developer-guide/orca-run-use-test-result.md:16,28`.

## 3. What this stage should have caught

It should have caught which Run a session with no binding uses. That is fair because:

- AD-2 promises to fix the "'agreement = no scrutiny' blind spot" by asking "What must be true for this agreement to be valid?" (ADV`:830,849`), and the probe has `collection_boundaries` and `guard_conditions` categories (ADV`:1266`). VERIFIED.
- The 980 inputs named the path `orca automations create ... --fresh-session` (B980`seed-brief.md:22`), and the 755 inputs gave the count, "59 earlier Runs" (D755`analyze-report.md:14`). VERIFIED. No new facts were needed. INFERRED.

## 4. What it actually checked

**Question banks.**

- The banks contain 0 hits for `restart|fresh|session|automation|lifecycle|cold start` (`grep -c`). VERIFIED.
- The nearest are deep-only Probe questions (BRN`SKILL.md:134`): code Q18 "partial rollout" (`:63`), architecture Q15 "failure-mode taxonomy" (`:118`), incident Q19 "simplest test that could have caught this in CI" (`:93`). Rollout otherwise appears only as "migration tolerance" and "rollback story" (`:104`, `:110`). Nothing asks how many of a resource exist on the host. VERIFIED.

**980.**

- Brainstorm 2 ran as `domain: architecture, depth: standard` (B980`seed-brief.md:3-5`), so the Probe questions were never asked. VERIFIED.
- Without `--interactive`, the agent answers the questions itself ("auto-proceed using best-available context", BRN`SKILL.md:135`). VERIFIED (rule).
- None of the Open Questions (`seed-brief.md:42-46`) is about Run discovery. VERIFIED.
- Brainstorm 1 skipped the debate (`brainstorm.md:3`). Its test harness began from "a throwaway Orca Run" (`:63`). VERIFIED.
- The debate examined the unbound sender only as a question of permission:
  - A-003, "may send" (`diff-analysis.md:77`), finished "UNRESOLVED 0%" (`debate-transcript.md:148`). VERIFIED.
  - INV-002 settled the verb `send --to run:<id>` "verified against `send --help`" and stayed open only on permission (`invariant-probe.md:38`). VERIFIED.
  - `merged-requirements.md:248` writes `run:<validated run id>` and gives no source for the id. VERIFIED.
  - A-008, "One coordinator owns the Run" (`diff-analysis.md:82`), became "QUALIFY: lock, not trust", 100% agreed (`debate-transcript.md:153`): an overlap question, not a lookup. VERIFIED.

**755.**

- The debate did answer the several-Runs case. Rule #11 says "Null `run-current` with one Run listed: bind it. Several: stop and report" (D755`merged-recommendation.md:29`), and that shipped as `WORKER-CONTRACT.md:102`. VERIFIED.
- The restart line shipped as "rebinds to the project's existing Run" (`:103`), with no lookup. VERIFIED.

**1094.**

- "is [a bound Run] guaranteed at launch?" was recorded as an open question and never answered (`coder-launch-prompt-requirements.md:30`). VERIFIED.

## 5. Why it missed

**755 chain.**

1. Both advocates ACCEPTed A-002, "The unit of the policy is the project", in both rounds (`round-1-advocate-1.md:48`, `round-1-advocate-2.md:48`, `round-2-advocate-1.md:83`, `round-2-advocate-2.md:100`). They cited AR:14, and AR:14 itself reports 59 earlier Runs. VERIFIED.
2. The assumption that carries the weight was never extracted: "`run-list` lists only this project's Runs, normally one". INFERRED. Only A-001 to A-006 exist (`diff-analysis.md:50-56`). VERIFIED.
3. The probe raised it twice, both times at MEDIUM. VERIFIED.
   - INV-024: "Orca Runs may be global to the Orca instance ... accepted by both without a file citation".
   - INV-011: "names no branch for ... 'several' (which to bind)".
4. Only HIGH items block or reach the contract (ADV`:464`, `:1418`). VERIFIED.
5. The merge answered INV-011 with "stop and report" and left INV-024 as a bare UNVERIFIED line (`merged-recommendation.md:29,71`). VERIFIED. When every Run is kept, "several" is the usual case, so a restart has no working path. INFERRED. The figure of 92 Runs is UNVERIFIED (see section 8).
6. Why INV-003 was deferred instead of resolved:
   - It was framed as obedience: "whether the coordinator obeys 'run `run-current` first' is untested". Its fix was "the phrase-pinned test plus a disposable restart test", and neither has a starting state (`merged-recommendation.md:45`). VERIFIED.
   - The protocol lets a HIGH item exit as `BLOCKED_BY_INVARIANTS` and "carried into the refactoring plan" (`debate-transcript.md:41`; ADV`:446,464` only list such items). VERIFIED.
   - The test that inherited it rebinds with a known `--id <A>` and plain shells (`orca-run-use-test-result.md:16,28`), so it never had to find a Run. VERIFIED.
   - Together: there is no rule for closing a deferred item, the framing hid the lookup question, and the test started from a known id. INFERRED.

**980 chain.**

1. The standard depth and unattended answering removed the only probing questions, and no bank has a lifecycle question. VERIFIED.
2. Checking `send` against `--help` settled the form of the command, not where its argument comes from. INFERRED.
3. The open item was worded "Whether the unbound automation agent may send the relay" (`merged-requirements.md:355`). VERIFIED. So pilot C0 had no reason to run without `--run`. INFERRED.

**Can convergence reward agreement on an unexamined assumption? Yes.**

- The score is `agreed/total` with A-NNN points included (ADV`:1389-1392`). VERIFIED.
- ACCEPT means "valid and should remain implicit" and needs no evidence, while REJECT needs counter-evidence (ADV`:991-992`). VERIFIED.
- In 755 all six A-points counted as "Agreed" (`debate-transcript.md:37`), giving 15/18 = 83% against a threshold of 80% (`:9`). VERIFIED.
- Without the A-002 ACCEPT the score is 14/18 = 77.8%, below the threshold. INFERRED (arithmetic).
- In 980, the A-008 QUALIFY counted as 100% toward a total of 94.3% (B980`return-contract.yaml:5`). VERIFIED.

## 6. Deficient characteristics

**Never asked.**

- D1. No question covers the lifecycle or the environment (restart, fresh or scheduled session, an installed copy that lags the source, how many resources exist on the host). VERIFIED.
- D2. No step asks where each placeholder id comes from for each launch path. VERIFIED.
- D3. The assumption categories (domain, scale, dependency, business, technical; ADV`:850-855`) include no "what does this external list contain on a real host". VERIFIED (list). That this caused the miss is INFERRED.

**Asked and got wrong.**

- D4. ACCEPT counts as agreement with no evidence. VERIFIED.
- D5. The severity triage left the deciding items (INV-011, INV-024) at MEDIUM, where they neither block nor reach the return contract. VERIFIED.
- D6. Open HIGH items are handed to "a test" with no starting state, and are framed as obedience or permission rather than as an id lookup. VERIFIED.
- D7. In unattended mode the agent answers its own Socratic questions, so it cannot bring up a fact it does not know it needs. INFERRED.

## 7. Refactor proposals

**P1. A table of id sources by launch path in the merged output (fixes D2 and D6).**

- Change: the merge step in ADV and `refs/artifact-templates.md` require one row per external id the design reads or sends to. The columns are:
  - launch path (bound worker, restarted coordinator, fresh automation session, person's terminal);
  - lookup command;
  - result at 0, 1 and many matches on a real host;
  - action.

  A blank or "TBD" cell becomes a HIGH invariant.
- Cost: one table per merge.
- Replay test: `grep -n '<validated run id>' B980merged-requirements.md` finds line 248, with no row for the fresh automation session: FAIL. `D755merged-recommendation.md:30` "Rebind with `run-use`" has no row for a restarted coordinator with many Runs: FAIL.
- Risk: guessed cells; pair with P3.

**P2. A HIGH item needs a closure, and branches on a count become HIGH (fixes D5 and D6).**

- Change: ADV`:446,464` and the Round 2.5 rules. Every UNADDRESSED HIGH item leaves the stage either resolved with evidence or as an acceptance case. That case names its starting state (binding, number of Runs, what launched the session) and the expected result. Any `guard_conditions` or `collection_boundaries` item that branches on how many entries an external list has is raised to HIGH.
- Cost: more partial runs, and more owner time.
- Replay test: in `run-policy-open-items.md` §3, the "What resolves it" entry for INV-003 has no starting state: FAIL. INV-011 and INV-024 are missing from the HIGH list: FAIL.
- Risk: severities inflate.

**P3. An ACCEPT on an UNSTATED assumption needs a citation that supports it (fixes D4).**

- Change: ADV`:991`, `:1389`. The existing `evidence-validator` agent re-reads each ACCEPT citation. An ACCEPT whose citation does not support it counts as unresolved.
- Cost: one validator pass per debate.
- Replay test: AR:14 (59 Runs) does not support "per project", so 755 scores 14/18 = 77.8% < 80%: NOT CONVERGED. This is the expected failure.
- Risk: lower scores, and more Round 3 runs.

**P4. A lifecycle batch in the question banks for code, architecture and incident topics, at standard depth and above (fixes D1 and D7).**

- Change: add these questions to BRN`refs/socratic-templates.md`:
  - "What state does each entry point start in after a restart, in a fresh or scheduled session, and when a person starts it?"
  - "How many of each external resource exist on the host today?"
  - "Which installed copy runs?"

  BRN`SKILL.md:135` then requires an unattended answer to cite a command result or say UNKNOWN. An UNKNOWN answer becomes an Open Question.
- Cost: low.
- Replay test: `sed -n '/## Open Questions/,/## Enrichment/p' B980seed-brief.md | grep -c -i -E 'restart|fresh|how many|which run|run id'` printed 0 in this run: FAIL. 755 has no seed brief at all: FAIL.
- Risk: the answers become rote.

## 8. Open questions and what could not be verified

- MISSING: a log of the Wave 1 dialogue for either 980 brainstorm (I listed both directories). That the agent answered its own questions is INFERRED from BRN`SKILL.md:135` and the "unattended" label.
- MISSING: a seed brief for 755 (none in the D755 listing). Which entry command was used is UNVERIFIED.
- UNVERIFIED: that `run-list` covers the whole host and held 92 Runs. This comes from the seed brief and issue 1263; I ran no Orca command.
- UNVERIFIED: whether the 755 merge ever connected INV-024 to rule #11. The record never links them.
- Not opened: the adversarial skill's scoring and debate refs.
- Open: the 755 debate was `BLOCKED_BY_INVARIANTS` and its rule still shipped; that handoff is outside this lens.
