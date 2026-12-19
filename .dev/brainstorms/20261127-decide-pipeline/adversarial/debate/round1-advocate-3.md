# Round 1, Advocate 3 (variant 3, sonnet, architect lens)

Variant file: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/adversarial/variant-3-sonnet-architect.md

## Position summary

Variant 3 is the best skeleton to build on because it is the only one that names every file, puts one script gate between every stage, and keeps extension in data files (stage table, legend map per record, card template) instead of code branches. It should be merged with variant 4's tool-free reader, test suite and recording safety, variant 2's authority advocate and propagation rule, and variant 1's scripted quote re-fetch, and it must give up its own agent-written `pack.md`.

## Steelman of each opposing variant

**Variant 1 (scribe).** Strongest version: the shape of a pack cannot drift if cards are JSON and a script renders the Markdown, so the lint, the renderer and the blind reader all work from one source (V1 design paragraph, section 2). It also has the best evidence control: a script re-fetches every quote and a coverage rule fails the run when a caller-named source has neither quotes nor a "searched, nothing relevant" line (section 4, section 12). It has the only per-stage cost table, and the only explicit owner-identity input (`--owner-login`). What it gets right: it puts the control for its own main weakness at zero agent cost.

**Variant 2 (analyzer).** Strongest version: the real failure was an authority error that spread to every later stage, so the design spends its effort on evidence and on a verifier that checks meaning, not just that a quote exists ("A merged pull request proves merging, not successful runtime behavior", V2 section 7). Its three role-differentiated advocates, especially the Authority Advocate who challenges assumed grants, attack the exact failure of the old process. Its propagation rule (a corrected label forces re-checking every dependent conclusion) is the only one of its kind. It is also honest that structural checks cannot prove comprehension and that costs are estimates.

**Variant 4 (QA).** Strongest version: a gate is only as good as its tests, so every control gets a failing fixture. Its reader has no tools and is fed the bytes directly ("isolation by input restriction, not an instruction to ignore accessible context", V4 section 1), which is the only honest way to be blind. Its recording stage is the only one that handles concurrent edits, duplicate answers, stale approvals and a conditional write (V4 section 9), and its test list has per-field deletion, a forged-owner-label test and a hidden-context-behind-a-link fixture (section 11). It also treats evidence text as data, not instructions.

## Strengths claimed

1. **One gate script between stages.** V3 section 1 and the design paragraph: `decide_check.py` has subcommands `intake`, `legend`, `evidence`, `classify`, `debate`, `claims`, `pack`, `blind-score`, and a failing gate blocks the next stage. V1 has a runner that sequences stages plus a separate lint, V2 and V4 leave sequencing to the skill. Only V3 makes "stage N+1 cannot start" a mechanical fact (S-007).
2. **Extension by data.** V3 section 11: the stage table lives in `refs/stages.md`, legends in `legends/<record>.yaml`, the card in `templates/card.md`; "adding a stage means a table row plus an agent file". This answers the seed brief's open question about reading legends across different records (U-018).
3. **Legend containment.** V3 section 3 and section 14 cache the legend map by git blob id and show it to the owner as the first message for a new record. It is the only variant that names the legend misread as its main weakness and gives it a cost-bounded control (X-009, U-019).
4. **Installed layout that obeys the repo rule.** V3 section 11 lists only `~/.claude/...` paths and says no installed file names `src/superclaude/`. V2 and V4 name no files, so the CLAUDE.md "never hardcode src paths" rule cannot even be checked against them.
5. **Straw-man control.** V3 section 6 fails a debate when any option has fewer than 3 evidence-cited claims, so "nobody defended C" cannot pass silently (U-020).
6. **Chat equals file.** V3 section 2 requires the chat card to be byte-identical to the file card, so the Coordinator's short-reply output style cannot compress it (U-021). This hits counterexample root cause 2 directly.
7. **Intake purity check.** V3 section 4: `decide_check.py intake` fails on "recommend", "decided", "settled", "should", so the orchestrator cannot leak its own view into the brief (U-022).
8. **One job per agent, pinned model.** V3 section 11: ten agent files, "pinned model, no model parameter at spawn". This keeps blame and tests per role and is the pattern `issue-worker-t1` already uses (R-011, unverified here).
9. **Concrete tests.** V3 section 12 has fixtures, a replay of 409, mutations and unit tests for `blind-score` on canned reader output, which run without any model call (U-023).

## Weaknesses identified in other variants

1. **V1 has two sequencers and no tool-free reader.** `decide_run.py` controls order and file visibility while the skill also "sets stage order" (V1 section 11). Two owners of the same fact will drift. The reader is given a file path with the Read tool, so it is not isolated (X-002).
2. **V1 reuses `decide-judge` for classifier, enumerator and sensitivity** (section 11). That breaks one job per agent and removes the judge's independence from the stages it later judges. Its own text is also inconsistent: the rewrite cap is "one" then "two", the call split is 55/31 but its table sums to 65/26, and the legend reader is not in the agent list (diff-analysis internal inconsistencies).
3. **V2 and V4 name nothing.** V2 has "one proposed Python checker" that owns ten duties (schema, identifiers, disposition, authority, advocate separation, option coverage, claim coverage, blind quotes, rendering, token registry; section 11). V4 says "New scripts". A single unnamed monolith cannot be tested or extended by a maintainer, and no installed-path rule can be checked.
4. **V2 hard-codes dashboard scenarios into the spec** (section 8: "mandatory scenarios are..."). That overfits the pipeline to issue 409 and will rot on the next record (U-017).
5. **V4's pass/fail is decided by an agent.** "The release gate requires both script success and verifier PASS" (V4 section 1). The agent half is non-deterministic and cannot be unit tested; V3's `blind-score` has a deterministic half that runs in CI on canned output.
6. **V4 gives only two advocates per batch** (section 6), so the option space the judge varies over is thin, and seven contexts for forty claims means one verifier carries all checks.
7. **V1 and V3 trust a quote match to prove attribution** (A-009). I name this as a weakness of my own variant too (see concessions).

## Concessions

1. **X-002.** V4 is right: a Read tool on a path is not blindness. The reader should get the pack bytes in its prompt and no tools. I also note the session's subagent start hook injects policy text into every subagent, so "no context" must be stated as "no task context".
2. **X-007 and S-005.** V3 is wrong to have `decide-author` write `pack.md` prose and then script-check it. V1, V2 and V4 all agree: structured source, script render. A format change then touches one renderer.
3. **X-008.** V4 is right that sensitivity must precede the last verification, because sensitivity creates new claims. V3's own order (verify stage 4, sensitivity stage 5) leaves scenario premises unverified.
4. **X-011.** V4 is right that the exemplar is a quality reference, not a schema fixture. V3 runs `decide_check.py pack` on it directly, which assumes the exemplar is already in schema shape.
5. **Recording.** V3 calls a script `plan-check` that also writes (diff-analysis internal inconsistencies). V4's separately authorised recording operation with a three-way merge, conditional write and duplicate-answer idempotence is stronger, and V4 owns the concurrency tests.
6. **Internal inconsistencies of V3.** Options "2 to 7 rows" in section 2 versus "minimum 4 advocates" in section 6; confidence "a number plus basis" versus "N of M verified claims, never a bare percentage"; "4 to 6 times the old process" while 57 calls against 5 is about 11 times; the reader's empty `unexplained_terms` is a weak proxy for human comprehension (A-004).
7. **V1 on the optional dependency.** V3 uses `review_ledger.py` "if present, else a built-in fallback" (section 11). That creates two code paths. V1's own small ledger in the run folder is simpler to test.

## Shared-assumption responses

| ID | Response | One line |
|---|---|---|
| A-001 | QUALIFY | Holds only if a record-reader adapter (a data file) names how rows are addressed, and a record with no legend yields all-UNVERIFIED plus an owner question, never a guess. |
| A-002 | QUALIFY | Needed, but as an `owners` list in the intake file (V1's single `--owner-login` is too narrow), and the speaker must come from the API author field. |
| A-003 | REJECT | Counter-evidence: V1 and V3 give the reader a Read tool, and this session's subagent start hook injects text into every subagent, so "blind" is only "no task context"; give the reader the bytes inline and no tools. |
| A-004 | QUALIFY | A weak model's empty unknown-terms list is one signal only; also require a script check that every code token is in the card's glossary registry, and a human spot check at release. |
| A-005 | QUALIFY | Needs authenticated `gh` and a read-only wrapper that allows only named `gh` subcommands, because an agent tool list cannot restrict a Bash command. |
| A-006 | QUALIFY | Treat all cost and minutes as estimates, and record actual agent counts and elapsed time per run; do not present totals as fact. |
| A-007 | QUALIFY | Holds only if a build-time check proves `superclaude install` ships the new agents and scripts and nothing relies on the project `.claude/` copy existing. |
| A-008 | QUALIFY | Holds only if each agent file's model field is set and a script lists the model used per call; the orchestrating session's own model must also be non-default and stated. |
| A-009 | REJECT | A verbatim quote proves the words exist, not who said them; haiku writes the speaker field in V1 to V3, so the script must take the speaker from the API comment author by comment id. |
| A-010 | ACCEPT | No atomic write exists for an issue body; disclose the race and use readback verification, as V4 does. |
| A-011 | QUALIFY | Needed; the recording plan must carry the exact answer text, the message reference and the card revision, since the chat transcript is the only source. |
| A-012 | REJECT | V3 and V4 disagree on whether the exemplar fits the schema; check R-001 and R-007 first and treat the exemplar as a quality reference with a hand conversion. |
| A-013 | QUALIFY | Accept the seven as the known set, but add a rule that any newly found failure needs a control row and a test before it is closed. |
| A-014 | QUALIFY | Discovery of unlinked related sources is unsolved; keep V1's coverage rule for named sources, record the search terms used, and show the searched-sources list on each card. |
| A-015 | REJECT | LLM gates vary run to run; keep the deterministic parts (`blind-score`, lint) in CI, run live gates on release, and record the result of three runs, not one. |
| A-016 | QUALIFY | Holds only if enforced: a script compares the chat text with the file card byte for byte, since the output style cannot be switched off from inside the pipeline. |
| A-017 | REJECT | LOCKED-BY makes cards dependent; after each owner answer, re-run classification for dependents and rerun sensitivity alone (V1 U-009). |
| A-018 | REJECT | Issue comments on a public repo are untrusted input to haiku collectors; adopt V4's rule that snapshot text is data and cannot change the pipeline. |

## Votes

| ID | Winner | Reason | Conf % |
|---|---|---|---|
| X-001 | 3 | Reader on a weaker tier than the authors keeps shared habits down; sonnet reading sonnet (V4) is less independent. | 60 |
| X-002 | 4 | No tools, bytes in the prompt; conceded above. | 85 |
| X-003 | 3 | The script should check the reader restates the card's own pick; that tests comprehension, not agreement. | 65 |
| X-004 | synthesis | Script owns mechanical checks and is sole writer of results; a separate verifier agent decides semantic support; both must pass. | 80 |
| X-005 | synthesis | Ten single-job agent files (V3) for maintainability, with fewer calls by batching advocates as in V4; file count is cheap, calls cost. | 55 |
| X-006 | 2 | Three role-differentiated advocates cover change, minimal and authority at lower cost than one sonnet per option; the judge assigns uncovered options. | 55 |
| X-007 | synthesis | Structured source plus script render (V1, V2, V4); agents fill fields, never a second prose copy. | 85 |
| X-008 | 4 | Sensitivity creates claims, so verification must close after it. | 70 |
| X-009 | 3 | Only V3 bounds a legend misread with owner confirmation and a blob-id cache. | 85 |
| X-010 | 4 | A separately authorised recording operation, not a script called `plan-check` that writes. | 70 |
| X-011 | 4 | Exemplar is a quality reference with a hand conversion. | 80 |
| X-012 | 4 | Reuse the pattern only after an adapter proves isolation and a separate judge. | 60 |
| X-013 | 1 | Ship one small built-in ledger; an optional installed dependency makes two code paths. | 65 |
| X-014 | 3 | Haiku collects under script quote re-fetch and API-sourced speaker; sonnet on every source is cost without a matching control. | 55 |
| X-015 | synthesis | Script extracts the claim list; the verifier also inventories uncited assertions (V2); 100% disposition required. | 75 |
| X-016 | 4 | Two repair cycles, then a blocked result with named gaps. | 55 |
| X-017 | synthesis | Basis line required, naming two rivals and margin plus N of M verified claims, never called a probability. | 70 |
| X-018 | 1 | Minimum 4 options for OPEN cards (the two mandatory plus two substantive); V3's 2 to 7 conflicts with its own advocate minimum. | 55 |
| X-019 | 3 | Rebuttal reads all round-1 cases is the simplest rule to implement and test. | 50 |
| X-020 | 2 | Label every cost figure an estimate. | 90 |
| X-021 | 3 | One legend confirmation per new record is not a decision answer and bounds the main weakness. | 70 |
| X-022 | 2 | Honest about project copies missing and installed copies readable. | 75 |
| X-023 | 4 | Interacting conditions must be tested together. | 70 |
| X-024 | 3 | Plain "ask the owner" row; the wording is low impact. | 50 |
| X-025 | synthesis | Build the state-word map per record, hard-code none. | 80 |
| C-001 | synthesis | Script exit 0 plus `blind-score` plus verifier PASS. | 75 |
| C-002 | synthesis | Haiku tier (V3) with no tools and inline bytes (V4). | 65 |
| C-003 | synthesis | V3's seven fields plus V4's "what each answer authorizes". | 60 |
| C-004 | 4 | Two repair cycles, matching the repo's review cap. | 55 |
| C-005 | 4 | Adds reversibility, default if unanswered and authorization boundary. | 65 |
| C-006 | synthesis | Same as X-017. | 70 |
| C-007 | 3 | No maximum, chat byte-identical to file; V4's word target is advisory only. | 60 |
| C-008 | 3 | Script rejects "all", "both", "accept all"; add V4's default-if-unanswered. | 70 |
| C-009 | 3 | Stable caps identifiers that scripts can match. | 70 |
| C-010 | 3 | Verbatim grep of the legend line, blob-id cache, owner confirmation. | 80 |
| C-011 | synthesis | Owner list in intake, speaker from API field, verifier confirms. | 75 |
| C-012 | 1 | Quotes only, script re-fetch, coverage rule. | 60 |
| C-013 | 3 | Intake file check fails on leaning words. | 60 |
| C-014 | synthesis | V1 script downgrade, V2 inference label, V4 cycle rule. | 65 |
| C-015 | 2 | Role-differentiated advocates; per-option sonnet is too costly. | 55 |
| C-016 | 4 | One rebuttal through the judge keeps isolation and cuts calls. | 50 |
| C-017 | 3 | Mandatory positions plus the 3-claim floor per option. | 75 |
| C-018 | synthesis | Script extraction plus verifier inventory of uncited claims. | 75 |
| C-019 | 4 | Essential unsupported claims block release; the rest stay visibly unverified. | 65 |
| C-020 | synthesis | V3 legend comparison for label pairs, V4 semantic check for forged labels. | 75 |
| C-021 | 4 | Interacting-conditions sensitivity. | 65 |
| C-022 | 4 | Revision-bound approval, three-way merge, idempotence. | 80 |
| C-023 | 3 | Enforcer column names the exact script subcommand. | 70 |
| C-024 | 3 | Concrete split with stage table as data. | 70 |
| C-025 | 4 | Prove isolation before depending on the old pattern. | 60 |
| C-026 | synthesis | V4's breadth of mutation and concurrency tests plus V3's `blind-score` unit tests and frozen fixtures. | 80 |
| C-027 | synthesis | Estimates, with V1's per-stage table and actuals recorded per run. | 70 |
| C-028 | 3 | Most specific weakness with a bounded cost control; list V1's evidence risk as a second. | 55 |
| C-029 | 4 | Input restriction and a run audit, not an instruction. | 75 |
| C-030 | 4 | Only V4 treats evidence as data; adopt it. | 90 |

