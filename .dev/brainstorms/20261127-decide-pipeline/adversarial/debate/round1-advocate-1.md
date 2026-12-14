# Round 1, Advocate 1 (variant 1, sonnet, scribe lens)

Lens: documentation clarity, decision rationale, audit trail. Only sonnet and haiku are named as models.

## Position summary
Variant 1 gives the best audit trail: one structured source with a script-rendered pack, every quote re-fetched by script, every premise tied to a source quote id, every downgrade logged, and a per-stage cost table. It is not the best base alone. The strongest merge takes V3's gate layout and legend control, V4's tests and recording safety, V2's debate roles and propagation rule, and keeps V1's single-source rendering and quote re-fetch. I vote for another variant wherever it is better, and I concede V1's own errors below.

Checked source note: I read the first 80 lines of the exemplar (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md`). It shows Decision 1 twice (first written at line 19, re-evaluated at line 21), uses bare numbers with a short basis ("E, 75%", "staged D ... about 70%"), and every card shown has 5 options. I did not open any other repo file, so the other repo claims (R-001 to R-025) stay unchecked.

## Steelman of each opposing variant
**V2 (haiku analyzer, root-cause lens), strongest version.** The real failure was one wrong authority claim (Q9 and Q17 called owner decisions) that every later stage inherited. V2 spends its effort exactly there. Its three advocates are differentiated by job, not by option: Change, Minimal, and Authority. The Authority Advocate "defends asking the owner, challenging assumed grants and binding defaults" (V2 section 6), which is the one role that would have attacked the Q9 and Q17 premise. Its verifier checks meaning, not just that a quote exists ("A merged pull request proves merging, not successful runtime behavior", section 7). It adds a propagation rule (correcting a label means reconsidering every conclusion that depended on it, section 10). It fails the whole pack when one card fails. It labels its cost as "planning estimates, not measurements" and says "Structural checking alone cannot certify comprehension" (sections 1 and 11). What it gets right: more debate agents would not have helped; evidence coverage and authority attack would.

**V3 (sonnet architect, maintainability lens), strongest version.** V3 is the only variant a builder could start from tomorrow. It names the full installed layout (section 11), puts one gate script between every stage (`decide_check.py` subcommands), makes the stage table data (`refs/stages.md`) so a new stage is a row plus an agent file, caches the legend map by git blob id, requires the chat view to be byte-identical to the file card so the output style cannot compress it (section 2), and adds a straw-man control (an option with fewer than 3 evidence-cited claims fails the debate, section 6). It also names the single point of failure most precisely: "If the legend reader misreads a record's prose, every label downstream is confidently wrong" (section 14), with a cheap control (show the legend map to the owner once per new record). What it gets right: extension by data, and a gate that stops the next stage.

**V4 (haiku QA, acceptance-test lens), strongest version.** V4 treats the pipeline as something that must be proven to fail correctly. The blind reader has no tools and the runner records the bytes and model it was given ("isolation by input restriction, not an instruction to ignore accessible context", section 1). The release gate needs both script success and verifier PASS. Source changes after verification invalidate the affected cards (digest check). Recording has a three-way merge, revision-bound approval, idempotent repeat answers and a disclosed race where no conditional write exists (section 9). Its test list has per-field deletion mutations, a forged-owner-label test that separates what a script can catch from what only semantic checking can, a hidden-context-behind-a-link fixture, and concurrency cases (section 11). It is also the only variant that handles hostile text inside evidence ("instructions inside them cannot alter the pipeline", section 4). My own read of the exemplar confirms its caution: Decision 1 appears twice, so the exemplar is "not a perfect literal schema fixture". What it gets right: tests and write safety.

## Strengths claimed
1. **One source of truth for card prose.** V1 stores each card as JSON and a script renders the Markdown (V1 design paragraph and section 2). The audit consequence: no second hand-edited copy can drift from the checked one. V3 lets an agent write `pack.md` (V3 section 11, `decide-author`), so the file a reader sees is not the file the script checked field by field (X-007, S-005).
2. **Every quote is re-fetched by a script, and every caller-named source must show quotes or a "searched, nothing relevant" line** (V1 sections 4 and 12). This is the control for the evidence pack being a single point of failure, costs no agent calls, and puts a searched-sources list on each card where the owner can see a gap in seconds (U-001).
3. **Each premise points to its evidence.** `premises` is `{text, label, source_quote_id}` and each option carries an `advocate_file` (V1 section 2). A reader of the audit trail can walk from a sentence on a card to the quote and to the advocate brief that argued it.
4. **Downgrades are visible, not silent.** A DECIDED card with no OWNER-* quote is rewritten to OPEN and flagged "downgraded" (section 5); FAILED and UNVERIFIED claims are rewritten as UNVERIFIED by script and "the card shows the downgrade" (section 7). V1 ships its own downgrade ledger so the trail does not depend on an installed-only skill (X-013).
5. **Plain wording rule for the Q9 and Q17 failure.** "blocked by Q17" is allowed only when Q17 is OWNER-*; otherwise the script requires "blocked by an agent default" (section 7, check 3, U-007). This attacks the exact sentence that misled the owner, at the text level, without an extra agent.
6. **A speaker rule that a script can check.** OWNER-* needs the owner's login as speaker (`--owner-login`) or a row whose state word maps to OWNER-* (section 3, C-011, A-002). V2, V3 and V4 say "owner evidence" without saying how the pipeline knows who the owner is.
7. **Readable on its own.** The plain-terms paragraph defines card, authority label, legend, Q-codes, exemplar and counterexample before they are used, and every card has a `glossary` field (top of V1 and section 2). The exemplar does the same for Q9 and Q17 inline.
8. **A per-stage cost table with an old-process comparison** (section 11, U-008). It makes the cost claim auditable line by line, which is why I could find the sum error (conceded below). V2 and V4 give only prose totals.
9. **Advocate incentive line and a "what I could not support" field** (section 6, U-002): "you win only if the judge finds your case true, so do not inflate". This is cheap honesty pressure that none of the other three has.

## Weaknesses identified in other variants
1. **V2 cannot be built from its own text.** Components are unnamed: "One proposed Python checker" and 8 roles with no file names (S-003, S-004 partly). A spec an implementer must reinterpret loses the audit trail from requirement to file. Its cost is prose only.
2. **V2 orders verification before sensitivity yet says the verifier checks premises inside each scenario** (X-008, V2 sections 7 and 8). Scenarios are made after the claims are checked, so new factual premises go unchecked. V2 also hard-codes three dashboard scenarios into the spec (U-017), which overfits the pipeline to issue 409.
3. **V2 gives confidence as high, moderate or low** (X-017, C-006). The exemplar uses numbers with a basis (lines 19 and 21: "E, 75%", "about 70%"), so a three-word scale cannot show the movement from 75 to 70 that the exemplar's reader relied on.
4. **V3 lets an agent write the pack** (X-007), and `decide_record.py plan-check` is named as a check but the text says it writes bodies ("save the old body... write only OWNER-* premises", V3 section 9, X-010). A checker that writes breaks the "scripts check, agents write" split that V3 itself states.
5. **V3 contradicts itself on option count** (2 to 7 rows in section 2, minimum 4 advocates in section 6, X-018) and on cost ("4 to 6 times" the old process while 57 calls against 5 is about 11 times, X-020). Both are audit-trail errors a reader would catch.
6. **V3 gives the blind reader a Read tool on `pack.md`** (X-002, A-003). A reader that can open a path can follow a link to a file the pack does not contain, so a pass does not prove the pack is self-sufficient. V4's no-tool reader is stricter.
7. **V4 names no components or files** (S-003, S-004): "New scripts", "7 agent contexts", no file names. An acceptance spec with no names cannot be turned into tasks without redoing the design. Its pack and run layout cannot be tested against until named.
8. **V4's blind reader is sonnet, the same tier as its authors and judge** (X-001). The test loses the weaker-model proxy. Also nine questions per card is heavy for 5 open cards, and its two sonnet advocates cannot each defend every option, so it relies on a coverage script to catch the "nobody defended C" case that per-option advocates prevent by construction (X-006).
9. **No other variant has a per-stage cost table, a searched-sources list, a scripted re-fetch of evidence quotes, or a speaker rule with an owner login** (U-001, U-008, A-002). Where they rely on a verifier agent to catch these, a script does it for free.

## Concessions
1. **V1's cost totals do not match its own table.** Haiku rows: 1+10, 25+25 and 1+3, so 65. Sonnet rows: 1, 5, 5, 10 and 5, so 26. The total is 91, not "roughly 55 haiku, 31 sonnet" (X-020). V2 and V4 were right to say "planning estimates, not measurements". V1 also states its figures as plain totals.
2. **V1's rewrite cap contradicts itself** ("one rewrite" and "Cap: two rewrites per card", X-016). Two correction cycles (V2, V4) is the consistent rule.
3. **V1's agent list omits the legend reader and the enumerator.** Section 11 lists 5 files but sections 3 and 6 use a "legend reader" and an "option enumerator" that are only reused or unnamed.
4. **V1's closing claim is wrong.** It says a misread legend "surfaces as UNVERIFIED rather than as a wrong 'decided'" (section 12). That holds only for an unknown word. If the reader maps a known word to the wrong label, nothing flags it. V3's section 14 states this correctly and its owner-sees-the-map control is better (X-009).
5. **V1 overclaims on the blind reader.** "If a weaker model can restate the card, a person can" (section 1) is not shown (A-004). Both V2 and V4 state the limit honestly.
6. **V1 omits several controls others have**: handling of hostile text in evidence (C-030), digest invalidation (U-027), concurrency and stale-approval tests (U-025), revision-bound approval (U-026), and interrupted-run resume (S-009).
7. **V1's "at least 4 options" floor can force padded options** (X-018). The exemplar happens to show 5 options on every card I read, but that is a habit, not a rule; a floor invites straw men unless V3's three-claims rule backs it.
8. **V1's rebuttal step is circular.** The rebuttal sees a rival brief "chosen by a script from the judge's pre-score" while the judge is later said to see the rebuttals (X-019). V3's "reads all round-1 cases" has no such loop.
9. **V1 puts a Read tool on its reader**, same flaw as V3 (X-002).

## Shared-assumption responses
| ID | Response | One line |
|---|---|---|
| A-001 | QUALIFY | Holds only when the record has a prose legend and addressable rows; for a record with neither, the map is empty, every state word becomes UNVERIFIED, and the card says so. |
| A-002 | QUALIFY | The pipeline cannot know the owner unless the caller supplies a login list (V1 `--owner-login`, extended to more than one); with no list, no premise may carry an OWNER-* label. |
| A-003 | REJECT | No agent starts context-free (the start hook injects policy text, per the diff analysis), and a reader with a Read tool can follow links; blindness needs the runner to supply the pack bytes inline with no tools and to record them (V4 section 1), and the policy text should be disclosed as the residual context. |
| A-004 | QUALIFY | An empty "terms I could not understand" list is only a proxy for comprehension; keep it only with V4's exact-passage quote per answer and a verifier check, and do not claim a person will understand. |
| A-005 | QUALIFY | Holds if `gh` is reached through a fixed read-only command list (a wrapper or an audit of commands run); agent tool lists cannot restrict a Bash command, so "read-only" is otherwise only an instruction. |
| A-006 | QUALIFY | Holds if every figure is labelled an estimate and each run records actual agents and minutes (V4 section 11); parallel fan-out of 25 or more advocates may be throttled and is unmeasured. |
| A-007 | QUALIFY | Holds only after a build-time check that `superclaude install` ships the new agents and scripts, and that each primitive is found at the installed path first and the project `.claude/` copy second; neither presence is assumed. |
| A-008 | QUALIFY | Holds if every agent file pins its model, no spawn overrides it, the orchestrating session's own model is on the sonnet-or-haiku list, and the run log records each call's model so a call outside that list fails the run audit. |
| A-009 | REJECT | A quote existing in a source proves the words, not who said them; the speaker needs the owner-login rule (V1) and a verifier check of the cited row (V1 section 7, check 2), because a haiku collector writes the speaker field. |
| A-010 | ACCEPT | V4 is right: a GitHub body edit has a read-then-write window, so record the race, use a conditional write where one exists, and read the body back after writing. |
| A-011 | QUALIFY | Holds if the recording stage stores the exact chat answer, its message reference and the card revision (V4 section 9); V1's "tagged with the owner answer" does not capture that. |
| A-012 | QUALIFY | The exemplar is good ground truth for quality but not a literal schema fixture (Decision 1 appears twice, lines 7 and 21 of the file); fixtures must pick the revised card and keep the first as revision history. |
| A-013 | QUALIFY | The seven causes are the evaluated set, not proof of completeness; add a run-audit field where a replay can record any new failure so the list can grow. |
| A-014 | QUALIFY | Caller-named sources are covered by V1's coverage rule; unlinked related sources are not, so add V2's follow-citations step with a recorded "searched terms and surface" line (U-016) on every card. |
| A-015 | QUALIFY | LLM gates are not repeatable by default; run the blind reader twice on release, treat any disagreement as a fail, record model and bytes, and keep live replays out of CI. |
| A-016 | QUALIFY | Holds only if a script compares the chat card to the file card (V3 byte-identical rule); whether the Coordinator's own reply-length style yields is UNVERIFIED and needs a live test. |
| A-017 | REJECT | Cards are not independent (LOCKED-BY links one to another); an owner answer to card N must trigger a rerun of dependent cards (V2 propagation rule, U-012) and may invalidate stale approvals (V4, U-026). |
| A-018 | REJECT | Collectors read untrusted issue comments; V1 and V3 are silent, and V4's rule that instructions in snapshots cannot alter the pipeline must be adopted (C-030). |

## Votes
Winner is a variant number 1 to 4 or "synthesis" (a stated mix). Confidence is my confidence that the vote is right.

### Contradictions (X-NNN)

| ID | Winner | One-line reason | Confidence |
|---|---|---|---|
| X-001 | 1 | Reader should be haiku (V1, V2, V3 agree), a weaker tier than the sonnet authors; pair with V4's no-tool rule. Risk: a haiku false fail wastes a rewrite. | 60% |
| X-002 | 4 | No tools, bytes supplied inline and recorded; a Read tool lets the reader follow links, so a pass proves less. | 80% |
| X-003 | 1 | Reader reports the pick the card names and a script compares it; this tests clarity, not agreement. V4's rule is fine if it means the reader's own preference. | 65% |
| X-004 | 4 | Script gates structure, verifier gates meaning; both must pass. A script alone cannot judge "does this support the claim". | 75% |
| X-005 | synthesis | Count follows from the roles; use one-job agent files (V3) and state the per-run count as an estimate recorded after the run. | 55% |
| X-006 | synthesis | One advocate per option (V1, an auditable file each, every option defended by construction) plus V2's Authority role that attacks assumed grants; haiku by default to keep cost small. | 55% |
| X-007 | 1 | Structured source plus script render (V1, V2, V4 agree 3 to 1); no second prose copy. | 85% |
| X-008 | 4 | Sensitivity makes new premises, so it must finish before verification closes; V1 and V3 verify too early. | 70% |
| X-009 | 3 | Only V3 states that a misread known word is silent and gives a control (show the map to the owner, cache by blob id). V1's claim is wrong. | 80% |
| X-010 | 4 | Plan by default; a separately authorized writer with three-way merge and read-back; V3's `plan-check` that also writes is muddled. | 70% |
| X-011 | 4 | I read the exemplar: Decision 1 appears twice (lines 7 and 21), so it is a quality reference, not a literal schema fixture. | 80% |
| X-012 | 4 | All reuse the pattern only; V4 adds that an adapter must prove isolation before depending on it. | 60% |
| X-013 | 1 | Ship a declared fallback ledger so the audit trail never depends on an installed-only skill; V4's "no silent substitute" is compatible if the fallback is disclosed. | 65% |
| X-014 | synthesis | Haiku per source for quotes (V3) with scripted re-fetch, then a sonnet verifier rechecks every speaker label; neither model alone covers wrong attribution (A-009). | 55% |
| X-015 | synthesis | Script extracts the structured claims (V1, V3); the verifier adds uncited assertions (V2); script demands 100% disposition. | 75% |
| X-016 | 2 | Two correction cycles, then a failed pack with named gaps; matches V4 and the review rule, and V1 and V3 are inconsistent or shorter. | 65% |
| X-017 | synthesis | Number with a defined meaning and a basis (V1, and the exemplar uses numbers), labelled "judge's estimate, not a measured probability" (V4). | 60% |
| X-018 | synthesis | No numeric floor; require do-nothing, ask-owner and every feasible option, backed by V3's three-evidence-claims straw-man check. The exemplar's 5 options per card is practice, not a rule. | 60% |
| X-019 | 3 | Rebuttal reads all round-1 cases; no circular dependency on a pre-score (V1's flaw). | 60% |
| X-020 | 2 | Label figures as estimates (V2, V4) and fix the sum; V1's own table sums to 91 and V3's "4 to 6 times" is about 11 times by call count. | 85% |
| X-021 | 3 | Show the legend map once per new record; it is the control for X-009. Qualify: an unattended run shows it with the first card. | 55% |
| X-022 | 4 | Treat installed availability as a build-time check with no assumption; V3's dual-surface wording also fits. | 55% |
| X-023 | 4 | Vary every premise that could change feasibility, cost, authority or timing, and interacting conditions together; owner premises need not be varied unless the owner asks. | 65% |
| X-024 | 1 | "Ask the owner to restate the question" is more exact than "ask the owner", which can mean many things. Low impact. | 55% |
| X-025 | 4 | V4 lists ANSWERED; but the map is per record data and must not be hard-coded in the spec. | 55% |

### Content differences (C-NNN)

| ID | Winner | One-line reason | Confidence |
|---|---|---|---|
| C-001 | synthesis | V3's deterministic `blind-score` for mechanics plus V4's verifier PASS for meaning; both required. | 65% |
| C-002 | 4 | No tools, supplied bytes recorded, model recorded; model tier is decided in X-001. | 75% |
| C-003 | synthesis | V3's form with `unexplained_terms`, plus V4's "what each answer authorizes" and "consequences elsewhere"; V1's six answers are too few. | 65% |
| C-004 | 4 | Two repair cycles then a blocked result with unresolved claims, never a partial pass. | 65% |
| C-005 | synthesis | V1's per-premise quote id and `advocate_file`, V3's mandatory do-nothing and ask-owner rows, V4's reversibility, default if unanswered and authorization boundary. | 70% |
| C-006 | synthesis | Same as X-017. | 60% |
| C-007 | 3 | Chat card equals file card byte for byte, plus V4's 350 to 700 word target with a recorded reason if longer. | 70% |
| C-008 | 4 | One action line per answer plus a default if unanswered; V3's ban on the word "all" is too blunt and should be a bundled-ask check. | 60% |
| C-009 | 1 | Capitalized labels are greppable by a script; the label set is the same in all four. | 60% |
| C-010 | 3 | Verbatim quote grep of the legend line, cache by blob id, show the map to the owner on a new record. | 75% |
| C-011 | 1 | A caller-supplied owner list gives a script-checkable speaker rule; V4's verifier check sits on top, not instead. | 65% |
| C-012 | synthesis | V3's fixed evidence-line shape, V1's scripted quote re-fetch, V4's snapshots with digests and retained failed reads. | 65% |
| C-013 | 1 | Ban "recommend", "should" and similar words outside a quote only; V3's blanket ban on the intake file would reject decision text that legitimately says "should". | 55% |
| C-014 | synthesis | V1's downgrade of an unsupported DECIDED to OPEN with a logged flag, V4's rule that a disputed locked-in item returns to open and cycles are reported. | 65% |
| C-015 | synthesis | Same as X-006. | 55% |
| C-016 | 3 | Same as X-019. | 60% |
| C-017 | 3 | V3's rule that an option with fewer than 3 evidence-cited claims fails the debate, plus mandatory do-nothing and ask-owner. | 60% |
| C-018 | synthesis | Same as X-015. | 75% |
| C-019 | synthesis | V1's visible downgrade to UNVERIFIED on the card, plus V2 and V4's rule that a load-bearing unknown blocks an unconditional pick. | 70% |
| C-020 | 4 | V4 says a script catches illegal state-label pairs and only semantic verification catches a forged owner label; that honest split is the right design. | 65% |
| C-021 | 4 | Vary every premise that matters and test interacting conditions together; V2's hard-coded scenarios overfit. | 65% |
| C-022 | 4 | Revision-bound approval, three-way merge, conditional write where supported, idempotent repeats. | 75% |
| C-023 | synthesis | Enforcer column (V1, V3) plus V4's failure assertion per row, so each root cause maps to a test. | 60% |
| C-024 | 3 | Stage table as data and one-job agents (V3), with V2's rule that scripts never infer owner intent. | 60% |
| C-025 | 4 | Reuse the pattern; an adapter must prove isolation and a separate judge before depending on `sc:adversarial`. | 55% |
| C-026 | 4 | Seven groups of assertions including per-field deletion, forged label, stale approval, interrupted debate; add V3's frozen 409 fixtures and `blind-score` unit tests. | 70% |
| C-027 | synthesis | V1's per-stage cost table with corrected sums, labelled as planning estimates (V2, V4), with actual figures recorded per run. | 75% |
| C-028 | 1 | The evidence pack is the base everything leans on, and V1's control costs no agent calls and shows the owner what was searched; V3's legend control is adopted as well (X-009). | 55% |
| C-029 | 4 | Isolation by input restriction plus a run audit that fails a run when a shared recommendation reaches an advocate; V1's runner file visibility is the means. | 65% |
| C-030 | 4 | Only V4 handles hostile text in evidence; none of the others do. | 90% |
