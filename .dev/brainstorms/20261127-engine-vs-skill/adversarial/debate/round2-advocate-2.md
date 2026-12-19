# Round 2, advocate for V2 (Decide as a skill): rebuttal and final recommendation

Inputs read 2026-11-28 in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/adversarial/debate/`: `round1-advocate-1.md`, `round1-advocate-2.md`, `round2-advocate-1.md`, `claims-verification.md`. "Row N" is claim N of the verification file. X, C and A codes are contradiction rows, content-difference rows and shared assumptions of the diff analysis. Issue 549 is Review-Panel Merged Efforts, the owner's tracker for unifying the review engine. The Opus model is not used. I ran no command; every repository fact below comes from the verification file or my Round 1 reading.

## 1. Final votes on the unresolved points
"syn" is a synthesis of both papers. Columns: my Round 1 vote, advocate 1's final vote, my final vote.

| id | mine R1 | adv 1 final | FINAL | What changed it |
|---|---|---|---|---|
| X-002 (cost of waiting) | V1 | V1 | **V1** | No change. The assessment calls the dependence soft, so "bounded below by unowned engine work" is false |
| X-007 (is eval dispatch gated by the engine?) | V2 | syn | **syn** | Row 33: the repo CLI already starts `claude -p` (`cli/reflect/runner.py:501`), so Decide can own dispatch with no engine step. My "pilot cannot start" fails; V1's "fixes it for every consumer" has no plan step either |
| X-009 (must an agent load a skill?) | syn | syn | **syn** | Agreed. Row 38: skill scripts run as `uv run --no-project python <path>`; a no-tools agent can run neither a script nor a CLI (verification question 2) |
| X-011 (size of the copies) | syn | syn | **syn** | Agreed. Row 14: the manifest has a hash chain, atomic save, resume and `deps.prev` checks (`manifest.py:156-475`); not one small function |
| X-012 (regression risk to other consumers) | V1 | V1 | **V1** | No change. Row 37: the engine's tests guard reflect (shadow only), `safety-scan` and `fixcheck`, not spec review. My "regression risk to a working consumer" was overstated |
| X-013 (does the alias test favor either?) | syn | V1 | **V1** (60) | Row 18: full model ids may live only under `cli/review/data/`, and `.py` files may not hold them. A skill-folder `roles.json` must stay alias-only. This gives the package one real, narrow edge. It matters only if a production role map ever needs full ids, which neither paper plans |
| C-003 (a human calls Decide) | syn | syn | **syn** | Agreed. A `uv` script is also session-less (row 38); the CLI's edge is one command name |
| C-007 (what starts now) | V2 | syn | **syn** | The assessment's list of "earliest work, no engine change" is location-neutral. I was claiming the folder, not the slice |
| C-009 (coupling to an unfinished engine) | V2 | syn | **syn** | Row 37 lowers the regression risk to others. The pinned `STATES` test and the collision risk with unification branches (assessment risk 1) remain |
| C-010 (divergence from copying) | syn | syn | **syn** | Agreed. Finding (g): the repo already holds an unreconciled twin (skill scripts `review_ledger.py` and `stoprule.py` against `cli/review/ledger.py`) with no register or contract test. My controls are proposals, not precedent |
| C-012 (alias-policy test) | syn | syn | **syn** | Same as X-013: unchanged by either option, but where full ids may live differs |
| C-021 (quality of the steelman) | V1 | V2 | **V2** (50) | Both fair. V1's original steelman of Option S missed the adapter, lock and file contract; mine missed the sweep precedent |

Assumptions: **A-005 REJECT** and **A-013 REJECT as written**, both as advocate 1 now says. A-013 is safe only with small additive pull requests merged while no unification branch exists, which the assessment confirms today (no `feat_review-panel/...` branch on origin, no open review pull request).

## 2. Rebuttal and concessions
**Strongest criticism of V2: the repo already shows what a skill plus an overlapping engine becomes.** Finding (g) and verification question 4: spec review kept its ledger and stop-rule logic as skill scripts, the engine grew a twin (`cli/review/ledger.py`), nobody reconciled them, and ownership of `cli/review/` is recorded as undecided (MS-22). My copy register and contract test would be the first such control in the repo, so "copies are controlled" is a promise, not a record. The only engine-first precedent with a thin skill is `sweep` (`sc-sweep-protocol`: the command does the work, the skill starts it and relays). I concede this is the best evidence against pure Option S. It does not make the package the better place for the first slice, but it does make the end state "module plus thin skill" the right one.

**Other criticisms, and where I stand.**
1. *"Five edits gate Option I."* Conceded in Round 1; the assessment says soft.
2. *"Replacing `roles.json` with `panel resolve` has no destination."* Conceded. The plan leaves gateway dispatch undefined on purpose (owner item O-2). The role map is Decide's own data first; whether it moves up is a later decision.
3. *"The adapter covers one command; the other mirrors are copies."* True. My contract test runs in this repository and cannot see skew between an installed skill and a different installed CLI elsewhere. A schema-string check at the start of every run (V1 adopted it, advocate 1 item 5) is the only control that works at the caller's site.
4. *"V2's script entry needs installed state too."* True, and it is milder than I said: row 38 shows skill scripts need `uv`, not a matching package. My sentence in my Option I steelman ("depends on `uv` and a matching package version") is FALSE and I withdraw it.
5. *Three verified false claims touching my paper:* row 33 ("a CLI cannot launch Claude agents either", false for `superclaude reflect run`), row 37 (engine tests protect spec review: that was V1's, but my "regression risk to a working consumer" inherits it, since the consumer is reflect in shadow mode), row 38. All three conceded.
6. *"S to I is not shown cheaper than I to S."* Accepted. Both are cheap only if callers key on the three schema files and `/sc:decide`, never on a script path or a package import (A-011). That condition is the real migration control, in either direction.

**What I still hold.** (a) Minimize engine edits in the first slice: Decide has its own card schema (audit C6: the field set is review-specific), so adding `"decide"` to `LENSES` and lifting `_check` with `hard_fail` are needed only when Decide cards go through findings-v2 validation or the engine's quote check. UNVERIFIED whether the first slice needs either; I did not read `_check`'s argument types. (b) Do not promise `decide run` in the first contract: whether one `claude -p` process per role keeps the tool limits Decide needs (a reader with no tools, advocates that see only their brief) is UNVERIFIED. Starting stages stay in the skill; `run` can be added later without changing any `/1` schema.

## 3. FINAL RECOMMENDATION
1. **End state: I accept advocate 1's.** Decide is a `decide` module in `src/superclaude/cli/review/` with `/sc:decide` and `sc-decide-protocol` as a thin skill that runs the orchestration and calls the module's subcommands. Confidence 58 percent that this beats pure Option S or pure Option I.
2. **First slice: the assessment's "no engine change" list**, in `review/decide/` as advocate 1 says, registered by one name in `review/__init__.py` lines 19 to 38, plus agent files and `models.jsonl`. I add: no `LENSES` or `_check` edit until a second consumer or a real need appears.
3. **Contract: adopt advocate 1's**: `decide-request/1`, `decide-card/1`, `decide-result/1`; exit codes 0 READY, 10 PARTIAL, 11 EMPTY, 12 engine schema mismatch, 1 failure, 2 usage (my old code 2 is dropped). Files are the contract, never script paths or imports. Write discipline stays: temp-then-rename, `run.lock`, per-card digest, resume.
4. **Owner of edits:** the Decide build, each filed as a sub-item under 549 with owner acknowledgement, additive, with a test that default manifest output, pinned `STATES` and the 13 recorded manifests are unchanged.
5. **Flip to the skill folder for the first slice if:** the owner will not file the work under 549 or `cli/review/` ownership is not settled (MS-22); the `__init__.py` edit sits unreviewed a week; or a unification branch appears and touches `manifest.py`, `findings_v2.py` or `verify_cmd.py`.
6. **Flip to pure V1 if:** a pilot shows one `claude -p` process per role keeps Decide's tool limits, so `decide run` is safe to promise.
7. **Still disagree with advocate 1 on two small points:** the `decide` lens entry and `_check` lift (point 2), and promising `decide run` before a pilot (Round 2 section 2, item b).
8. **Model ids:** agent files alias-only; any full-id role map only under `cli/review/data/`; eval-time ids in generated files outside `src` after a pilot.
