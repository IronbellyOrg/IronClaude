# Round 2, advocate for V1 (Decide inside the engine): rebuttal and final recommendation

Inputs read: `round1-advocate-1.md`, `round1-advocate-2.md` and `claims-verification.md` in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/adversarial/debate/`. "Row N" means claim N of the verification file. X, C and A codes are rows and assumptions of the diff analysis (X-nnn contradiction, C-nnn content difference, A-nnn shared assumption). 520 and 549 are the open issues Centralized Review Panel and Review-Panel Merged Efforts. No Opus model is used.

## 1. Final votes on the unresolved points
"syn" is a synthesis of both papers. Mine in Round 1, then advocate 2's, then my final vote.

| id | R1 mine | R1 adv 2 | FINAL | What changed it |
|---|---|---|---|---|
| X-002 (cost of waiting) | syn | V1 | **V1** | The assessment calls the dependence soft, so V2's "bounded below by unowned engine work" is false; my "neither wait is needed" holds |
| X-007 (is eval dispatch gated by the engine?) | syn | V2 | **syn** | Row 33: the repo CLI does start `claude -p` elsewhere (`cli/reflect/runner.py:501`), so Decide can own dispatch (generated agent files or one process per role) with no engine step. V2's "pilot cannot start" is wrong; my "fixes it for every consumer" has no plan step |
| X-009 (must an agent load a skill?) | V2 | syn | **syn** | Row 38: skill scripts run as `uv run --no-project python <path>`, no skill load needed. Both options need Bash and a known call line; a no-tools reader can run neither (finding f) |
| X-011 (size of the copies) | V2 | syn | **syn** | Row 14: the manifest has a hash chain, atomic save, resume and `deps.prev` checks (`manifest.py:156-475`). Not "one small function"; not huge either |
| X-012 (regression risk to other consumers) | syn | V1 | **V1** | Row 37: the engine's tests protect reflect (shadow only), safety-scan and fixcheck, not spec review. The risk is smaller than V2 says; the byte-identical guard is enough once widened to old recorded manifests |
| X-013 (does the alias test favor either?) | V2 | syn | **V1** | Row 18 (qualified): full model ids are allowed in data only under `cli/review/data/` (`test_model_alias_policy.py:38-44`), and `.py` files are banned from holding them. A skill-folder `roles.json` must stay alias-only. I have not read the test myself; this rests on the verifier |
| C-003 (a human calls Decide) | V1 | syn | **syn** | Row 38 removes the "skill needs a matching package" objection; a `uv` script is also session-less. The CLI's edge is one command name, not a capability |
| C-007 (what starts now) | syn | V2 | **syn** | The assessment's list is location-neutral: the same slice can sit in `review/decide/` or in a skill folder |
| C-009 (coupling to an unfinished engine) | syn | V2 | **syn** | Row 37 lowers regression risk to others; the assessment's pinned `STATES` and branch collision risk stay |
| C-010 (divergence from copying) | V2 | syn | **syn** | Finding (g): the repo already has an unreconciled twin (skill scripts `review_ledger.py` and `stoprule.py` against `cli/review/ledger.py`), and no register or contract test existed for it. V2's controls are proposals, not precedent |
| C-012 (alias-policy test) | V2 | syn | **syn** | Same as X-013: the test is unchanged either way, but where full ids may live differs |
| C-021 (quality of steelman) | V2 | V1 | **V2** | Unchanged. V2's steelman of Option I is balanced; mine omitted the adapter, lock and file contract until I conceded them in Round 1 |

Assumptions. **A-005: REJECT** (I moved from QUALIFY). The assessment shows M1-04 moves lenses to `data/lenses/` and M1-12 changes the stage list, so "the unification will not reshape the seams" is false as written. **A-013: REJECT as written** (moved from QUALIFY). It is false unconditionally. It is only safe under a condition: small pull requests merged fast while no unification branch exists, which the assessment verifies today (no `feat_review-panel/...` branch on origin, no open review pull request).



## 2. Rebuttal of the strongest criticisms of V1, and what I concede
**Criticism 1: "my interim own stage list is the same copy I charge Option S with" (adv 2, weakness 2).** True, and I concede it. The difference is bounded: the copy sits in the same package and the same test suite as the original, and a recorded deletion trigger (the stage-list edit merges under 549) replaces it with one import change. For the quote check I need no copy: lifting `verify_cmd._check` with a `hard_fail` parameter is one small pull request.

**Criticism 2: "byte-identical guard too narrow" (adv 2, weakness 4).** Accepted. The guard must cover old recorded manifests (13 are read by the exit script) and the pinned `STATES` test, not only default output.

**Criticism 3: "skew is inferred, not observed" (adv 2, weakness 6).** Accepted; row 41 says the same. It is a risk, not a measured fault, and it matters mostly for the `panel resolve` call that any design makes.

**Criticism 4: "a CLI works with no session only for the deterministic subset" (adv 2, weakness 8).** Accepted for the first slice. But row 33 shows my own claim "a CLI cannot launch agents" is false for this repo (`superclaude reflect run` starts `claude -p`). A later `decide run` could launch its own agents the same way. I do not promise it; it is UNVERIFIED for Decide, and it is the sweep pattern (engine does the work, thin skill starts it and relays; `sc-sweep-protocol` lines 4 and 23 to 27).

**Criticism 5 (verification, row 37): the engine tests do not protect spec review.** Conceded in full. I wrote that spec review and reflect run on the same code. Spec review uses skill scripts and calls no `superclaude review` command. My isolation argument against Option S is narrower: the guard protects reflect in shadow mode, safety-scan and fixcheck.

**Criticism 6 (verification, row 10 and the exit-code answer): my exit codes add a third convention.** Conceded. Existing review commands use 0/1/2 and ledger uses 0/10/11, with verify-citations always 0. I adopt V2's verdict-style codes (below), and document them in the engine's reference page, which does not exist yet.

**Where I still hold ground.** (1) The repo's own precedent for the overlap case is a failure of the skill route: spec-review scripts and `cli/review/ledger.py` coexist unreconciled, and ownership of `cli/review/` is undecided (MS-22). A third copy of manifest and quote-check logic repeats that. (2) The one place model ids may live is `cli/review/data/` (row 18). (3) Sweep is the precedent for engine first, thin skill second. (4) The first slice does not need the engine to change, so the soft dependence costs nothing.

**What I give up for good.** Three versus five changes, no owner, zero engine edits, the owner's direction as evidence, the shadow-gate argument, "a CLI cannot launch agents", and "engine tests protect spec review".



## 3. FINAL RECOMMENDATION
1. **End state:** Decide is a `decide` module in `src/superclaude/cli/review/`, with `/sc:decide` and `sc-decide-protocol` as a thin skill that starts it and relays the result (the sweep pattern). Confidence 60 percent.
2. **First slice (no engine behaviour change):** `review/decide/` holds the 7 new components, the card schema, `models.jsonl`, its own stage list and the 5 `decide-*` agent files (alias-only), registered by one name in the list at `review/__init__.py` lines 19 to 38; plus two small pull requests: add `"decide"` to `LENSES` (`findings_v2.py:36`) and lift `verify_cmd._check` with a `hard_fail` parameter.
3. **Command and files:** `superclaude review decide run --request <abs path> --out <abs dir>`, and subcommands `intake`, `evidence`, `claims`, `deps`, `legend`, `pack`, `blind-score`, `render`, `contract`. Files: `request.json` (`decide-request/1`), `cards/<id>.json` (`decide-card/1`), `result.json` (`decide-result/1`, state READY, PARTIAL, EMPTY, FAILED, `blocked_ids[]`, `engine_contracts[]`). `contract` prints the versions read and written.
4. **Exit codes:** 0 READY, 10 PARTIAL, 11 EMPTY, 12 engine schema mismatch (fails closed), 1 check or runtime failure, 2 usage. Not 3 or 4 (stoprule uses them). Humans, other skills and agents rely on `result.json` plus the code; callers with Bash use the command, and a no-tools agent gets its input from its parent.
5. **Write discipline (adopted from V2):** temp-then-rename writes, exclusive `run.lock`, digest and revision per card, resume from stage files, and a schema-string check on every engine call.
6. **Owners and rules:** the Decide build owns the edits but files each as a sub-item under 549 with owner acknowledgement; each is additive, with a test that default manifest output, the pinned `STATES` and the 13 recorded manifests are unchanged. The stage-list edit waits for M1-12 or goes in as a default-preserving parameter. Gateway dispatch is a Decide-owned choice first (owner item O-2), upstreamed later.
7. **Model ids:** agent files stay alias-only; any full-id role map lives under `cli/review/data/` only; eval-time ids go in generated files outside `src`, after a pilot.
8. **Flip to Option S if:** the owner will not accept the edits under 549, or they sit unreviewed for a week; the `LENSES` or `_check` edits cannot be made additive; a real unification branch appears and conflicts; or the owner settles `cli/review/` ownership toward skill scripts (MS-22), which would make the skill route the repo's norm.

