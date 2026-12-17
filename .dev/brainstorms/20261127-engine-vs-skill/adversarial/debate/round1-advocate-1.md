# Round 1, advocate for V1 (Decide inside the engine)

Inputs read: V2 paper, diff analysis, dependency assessment (all absolute paths in the request). Terms: V1 is my paper (Option I, inside the engine); V2 is the opposing paper (Option S, a skill that calls the engine); "assessment" is `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/dependency-assessment-520-549.md`; 520 is the issue "Centralized Review Panel" and 549 is the issue "Review-Panel Merged Efforts", both open with 0 boxes ticked.

## 1. Position summary
I move from "Option I" to "Option I as the end state, reached by a Decide-led first slice filed under 549". Confidence 58 percent (was 62). The assessment (section E) calls the dependence soft, and it recommends exactly that route: Decide builds its engine edits additively and files them under 549. The first slice I now defend is nearly the slice V2 defends (`decide_check`-style deterministic checks, card schema, agents, fixtures, `models.jsonl`, no engine edit). What still separates us is where that code lives (package folder `review/decide/` against a skill folder) and what callers key on (a CLI plus schema files against a skill plus request and result files). I keep Option I because one package and one test suite remove the skew and the copy register, and because the end state is not disputed (V2 section 10 and U-018). I lose the argument that Option I needs only three edits and has no owner problem.



## 2. Steelman of V2
V2's best case: Decide's value is that its checks can be trusted, so they should rest only on interfaces that are tested today. The deterministic stages (`pack`, `claims`, `evidence`, `deps`, `blind-score`) need no model call and no engine change, and the assessment (section E, "Earliest Decide work") agrees that most of the build lives outside the engine's pinned tests. V2 puts a single adapter between Decide and the engine and makes it fail closed on a wrong output schema string (`E-ENGINE-CONTRACT`), so an engine change shows as a named error and not a wrong model pick. It adds write discipline that I left out: temp-then-rename writes, an exclusive `run.lock`, digest and revision per card, resume from stage files (S-004, U-011). It offers a file contract (`request.json` in, `result.json` out, states READY, PARTIAL, EMPTY, FAILED) that survives either location of the code, which makes its own migration claim credible. It controls the one real cost of copying with a register (`refs/engine-copies.md`) and a contract test. It concedes the end state, so it argues order and risk, not principle. And its facts on the engine's moving parts (no `deps.prev` check, no telemetry writer, D12) are right.



## 3. Strengths claimed
1. **The wait is soft, so Option I does not block.** Assessment section E: add `"decide"` to the tuple at `findings_v2.py:36` now; lift `verify_cmd._check` (line 42) as a shared function with a hard-fail parameter; the repair cap is Decide-only. Registration is one name in the list at `review/__init__.py` lines 19 to 38 (I read it this session).
2. **One package, one suite, no skew.** The engine's pinned tests (`test_review_manifest.py` pins `STATES`) run against Decide's use in the same suite. Under V2, the installed skill and the installed CLI update by different actions (V2 itself needs the schema check for this; X-010, A-009).
3. **A session-less caller works.** A pre-commit hook or CI job can run `superclaude review decide pack`. V2 lists this as its own flip condition 4 (section 10), so it accepts that Option S cannot serve it.
4. **The hybrid first slice.** Section 4 of my paper (U-003): the first Decide pull request touches only the module list and keeps its own stage list and quote check inside `review/decide/`. The assessment's recommendation (section E, last paragraph) is the same shape.
5. **Fewer copies to reconcile when unification lands.** The assessment's risk 1 (two lines of work editing `manifest.py`, `findings_v2.py`, `verify_cmd.py`) bites copies harder: a copy built beside a reshaped engine must be reconciled by hand.
6. **Eval evidence is concrete.** 13 models, 61 runs and 1,830 calls per repeat, a 39-run judge pilot, INVALID when served differs from requested (U-004, U-005). V2 gives no arithmetic.

Weakest of these is 4 on dispatch (see concessions): the assessment says dispatch is owner-gated (O-2) and not a Decide-in-engine fix.



## 4. Weaknesses in V2
1. **"Option I makes Decide's first release wait on five engine changes" (V2 sections 1 and 5) is overstated.** Assessment section E rates change 2 (lens) as "soft, nearly none", 3 (citation check) soft, 4 (repair cap) "none, but Decide-only", 5 (dispatch) owner-gated for every option. Only change 1 (stage list) is partial. "Bounded below by engine work that has no owner" (V2 section 5) does not follow.
2. **"Replace `roles.json` by `panel resolve` later" has no destination.** The assessment (table row 5) says the gateway `launch` map stays empty on purpose (owner item O-2, open) and `panel.py:72` knows only sonnet, opus and haiku. V2's later swap is therefore not planned anywhere. Likewise `models.jsonl` is built in the skill because telemetry has no writer, so the one thing the engine lacks is built where the engine cannot use it.
3. **The adapter shield covers one command.** It checks `panel resolve`'s schema string (V2 section 3). The other four mirrored pieces (manifest hash chain, quote check, claim schema, identity record) are copies, not calls, so the shield does not apply to them. The contract test runs in this repository's CI; it cannot catch skew between an installed skill and a different installed CLI in another project.
4. **The skill's script entry needs installed state too.** `uv run python ~/.claude/skills/sc-decide-protocol/scripts/decide_check.py` (V2 section 3) depends on `uv` and a prior `superclaude install`. V2 attacks the CLI on install grounds (section 2) and does not apply the same test to its own script entry. Whether that path exists in other projects is UNVERIFIED by both (R-30).
5. **"S to I is cheap by design" is not shown to be cheaper than I to S.** V2's own steps (section 9) include deleting each copy and re-pointing to imports after the engine may have been reshaped. The assessment's collision risk (risk 1) says unification could land first. Then the copies meet a changed engine, which is the expensive case.
6. **V2 did not read the assessment** (its header says so). Its progress statements are marked UNVERIFIED, which is honest, but its section 5 conclusion contradicts the assessment's "soft".
7. **Unchecked by me:** V2's `main.py` line 592 and its count of 23 test files (R-12, R-19). I did not verify them either.



## 5. Concessions
1. **Three versus five changes (X-003).** The assessment and the source list five. I folded the repair cap into the quote check and left dispatch out of section 4. I accept five, with 2 and 4 near zero and 5 owner-gated.
2. **Ownership (X-004).** "The Decide build owns them, no other owner exists" was wrong on governance. 549 is the owner's tracker with an approved shape; a Decide slice outside it bypasses it, and no Decide issue exists (assessment risk 4). The edits must be filed under 549.
3. **"Zero engine edits except one word" (X-014).** Adding `decide` to the tuple edits `findings_v2.py`, and a stage-list edit meets a test that pins `STATES` and an exit script that reads 13 recorded manifests (assessment, change 1). Not zero.
4. **I used the owner's direction as evidence (C-022, R-35)** in my migration section, which the source said not to do. I withdraw that sentence.
5. **I used the failed reflect shadow gate to doubt the engine seams (A-008).** The assessment says it measures reflect panel quality (13 of 20 runs), not manifest or lens code. I withdraw it as an argument against the seams.
6. **Write discipline (S-004, U-011).** My paper is silent on atomic writes, a lock and resume, and leaned on the manifest. V2's list is better; the `decide` module should adopt it, in package code.
7. **Dispatch (X-007).** My claim that filling the `launch` map "fixes the gap for every consumer" has no plan step; the research leaves it undefined on purpose. Decide must own a dispatch choice first and upstream it later.
8. **The audit count.** The correct split is 2 import, 4 mirror or extract, 1 reuse-agent, 7 new (14). My "5" double counted the identity record.



## 6. Shared-assumption responses
| A-NNN | Response | One line |
|---|---|---|
| A-001 | QUALIFY | Only `panel resolve` and the manifest are stable enough; add V2's schema-string check at the start of every run |
| A-002 | ACCEPT | Agents without a shell get the result from the parent under both options |
| A-003 | QUALIFY | Assumes engine reviewers exist; the control is the interim own stage list and quote check inside `review/decide/` |
| A-004 | ACCEPT | Both version by schema string; callers must honor it |
| A-005 | QUALIFY | False in time: M1-04 moves lenses to data and M1-12 changes the stage list (assessment); edits must be additive and filed under 549 |
| A-006 | ACCEPT | With the correction that the buckets are 2, 4, 1, 7 which add to 14 |
| A-007 | QUALIFY | Share `_check` by adding a hard-fail parameter; the plan's version only flags (assessment row 3) |
| A-008 | REJECT | The shadow gate measures reflect panel quality, not manifest, lens or citation code (assessment) |
| A-009 | QUALIFY | Not guaranteed; both options need a version and schema check before a run |
| A-010 | ACCEPT | A CLI cannot launch agents, so "module" means the deterministic checks only |
| A-011 | QUALIFY | True only if callers key on the schema files; make files, not script paths, the contract |
| A-012 | ACCEPT | Alias-only agents work; the named-id eval route is UNVERIFIED for both |
| A-013 | QUALIFY | Only with additive edits, small pull requests, pinned tests unchanged, and branch layout agreed in 549 |
| A-014 | REJECT | Decide edits to shared engine files must be filed under 549 (assessment risk 4, recommendation) |
| A-015 | ACCEPT | Whether a sub-agent can call the Skill tool or start agents is UNVERIFIED for both |
| A-016 | QUALIFY | The end state is the owner's direction and V2 accepts it; evidence supports it only weakly, via fewer copies |



## 7. Votes
"syn" is a synthesis of both papers.

| id | winner | reason (8 words) | conf % |
|---|---|---|---|
| X-001 | syn | Dependence is soft; neither paper is right | 85 |
| X-002 | syn | Closure wait open-ended; Decide need not wait | 80 |
| X-003 | V2 | Five changes, as assessment and source list | 85 |
| X-004 | syn | Nobody assigned; file edits under issue 549 | 75 |
| X-005 | syn | Depends on caller contract; schema files make both cheap | 65 |
| X-006 | syn | Same fact; one release helps and couples | 60 |
| X-007 | syn | Dispatch owner-gated; Decide owns data, upstream later | 70 |
| X-008 | syn | Gate irrelevant to seams; resolver defects shared | 70 |
| X-009 | V2 | Shell-capable agent runs checks without loading skill | 75 |
| X-010 | syn | Both reach callers only through installed state | 80 |
| X-011 | V2 | Copies small; register and contract test control drift | 55 |
| X-012 | syn | Real regression risk; byte-identical guard is the control | 70 |
| X-013 | V2 | Test reads src only; both can use data | 85 |
| X-014 | syn | Tuple edit now; registry later; neither zero edits | 70 |
| C-001 | syn | CLI call plus request and result files | 60 |
| C-002 | V2 | Runner needs Agent tool; hand-off by files | 70 |
| C-003 | V1 | CLI serves callers with no Claude session | 60 |
| C-004 | syn | One package; schema refusal; check at run start | 55 |
| C-005 | syn | Soft dependence; first slice needs none | 85 |
| C-006 | syn | No day count exists; structure only | 80 |
| C-007 | syn | Same first slice, different folder | 75 |
| C-008 | V2 | Five changes, matches assessment | 85 |
| C-009 | syn | Seams moving and pinned; adapter and tests both help | 60 |
| C-010 | V2 | Register plus contract test beats my silence | 65 |
| C-011 | syn | Byte-identical guard plus the 23 files named | 70 |
| C-012 | V2 | Alias test unaffected under either option | 80 |
| C-013 | syn | Merge both mutation lists; replay in CI | 70 |
| C-014 | syn | Decide-owned role data first, engine later | 70 |
| C-015 | V1 | Concrete arithmetic and INVALID served-model rule | 65 |
| C-016 | syn | Cheap both ways if callers key on files | 60 |
| C-017 | syn | One folder boundary inside one package | 55 |
| C-018 | syn | Union of both lists, incl. lock and skew | 70 |
| C-019 | syn | Both flip on 549 progress and a second module | 55 |
| C-020 | syn | Corrected split 2, 4, 1, 7; same cost either way | 75 |
| C-021 | V2 | Concedes end state; argues order honestly | 55 |
| C-022 | V2 | Owner direction is not evidence; I withdraw | 80 |

