# Round 1 statement: advocate for Variant C (haiku, backend lens)

## Position
All three variants agree on the packaging: the three closed commands stay separate, no pipeline, no modes, `next:` lines as the chain (C-001). The live fight is only prep. My position: prep needs a deterministic, re-runnable owner (X-001, X-002), and the hand-off out of prep must be pinned to a commit, not to a branch tip (U-001). The lens is data integrity and restart safety: every step reads first, a rerun converges, and nothing the owner decided lives in chat.
The weak spot is size. C is the biggest build of the three (SKILL.md 80 lines, command 70, `prep.sh` about 140 lines, about 8 registration kinds). The extra size buys a prep `state` word, the sha pin and a placeholder gate inside `apply`. If the owner judges those not worth a command, B is the right fallback, not A.

## Steelman of the other two variants
**A (architect).** Strongest case: keep the script read-only (`propose`, `check --ref`), so the one thing that must be deterministic is the check and the model makes the edits (variant-1, Prep). A slip is caught before the PR merges, `check --ref origin/<development>` proves `already_final` after the merge, and the release page gets a four-row command table pinned by a page-test row (U-006). It also states the worktree rule (U-009). It gets right: no `apply` code to maintain and the smallest script that still gates.
**B (analyzer).** Strongest case: packaging cannot save more than about one typed line (6 slash lines and 9 other owner acts either way; U-002), a command plus skill costs about 8 registration kinds for a protocol the size of `sc-sweep-protocol`, and a repo script plus page lines, pinned by the existing page test, is the cheapest thing that closes the gap. It holds the best single fact in the debate: "any Breaking means MAJOR" would have proposed 7.0.0 for 6.1.0 (CHANGELOG lines 146 to 150; U-003). It gets right: no new never-as-worker entry, and the script writes only 3 files.

## Strengths of my variant (with evidence)
1. **Idempotent writes.** `apply` reads first and prints `already_final` or `done` per step (variant-3, Prep, Script). A cut typed by the model after a crash can leave two `[X.Y.Z]` headings (variant-3, Why D lost). A's model-typed cut has that risk; A's `check` catches it only after the fact.
2. **The hand-off is pinned.** Release-testing defaults to the development tip (RT design line 48) and its gate line 4 refuses when `## [Unreleased]` holds entries (RT design lines 71-73, `version_not_ready`, read this run). Any daily PR merged after the prep PR reopens `[Unreleased]` and trips line 4. Only C's `state` prints `MERGED commit=<40hex>` and `next: /sc:release-testing --commit <40hex>` (variant-3 steps 5 and 7). A makes `--commit` a conditional ("if development moved", variant-1 step 5); B omits it (A-005).
3. **Restart safety.** The version is the command argument, so no confirmation lives in chat (variant-3 step 2). B's `prepare X.Y.Z` chat reply is lost on a restart (X-004); the brief says a restart killed all workers on 9 Dec (05-release-packaging.md line 15).
4. **Placeholders block the commit inside `apply`.** It exits 1 with `NEXT write_notes` while `X.Y.Z`, `YYYY-MM-DD` or `[SHORT DESCRIPTION]` remain, because the notes file is the GitHub release body (variant-3, Assumed answer 5). A and B check this too (B's U-010 evidence: template 5, 10, 9 tokens, v6.1.0 notes 0), so this is parity, with C refusing earlier.
5. **A written failure case and cure** (U-007): development moves while the prep PR waits; it fails closed at line 4 and a rerun converges to the same files (variant-3, Risks). Neither other variant states a cure.
6. **A cross-phase test** (U-008): run `apply` on a fixture, feed it to the real line-4 test, so the copies of the prep rule cannot drift. B accepts drift with a shared case list; A accepts three copies.

## Weaknesses of the other two (with evidence)
**A.** (a) Its `propose` level rule (Breaking = MAJOR) is contradicted by 6.1.0: the 6.1.0 section holds a `### Breaking:` heading (CHANGELOG line 150, per diff-analysis) and shipped as a minor. A softens it to a `WARN` (variant-1, "How the version is proposed"), but a wrong default shown to the owner is still wrong advice. (b) The model types the two version edits and the cut; B's own reason applies: "a wrong edit is silent" (variant-2, Prep). (c) `next: /sc:release-testing` carries no sha, so the tip trap stays (A-005). (d) The drift list of up to 20 files is unpinned noise (variant-1 UNVERIFIED).
**B.** (a) No prep `state`: after the prep PR merges nothing prints the merged commit, so step 6 runs `/sc:release-testing` on the tip. (b) The version answer lives in chat (X-004). (c) No command means no routing row and no never-as-worker entry; a coordinator can start testing first and only the late refusal stops it. (d) B's own Registration list leaves open whether `check` needs a Generator-Constraint section and whether `scripts/` is covered by the identity scan (variant-2 UNVERIFIED), so part of its saving is unproven. (e) The `release_pending` and double-cut rules live only in page prose and one script.

## Concessions
- B is right that packaging saves at most about one typed line; my "about three" (C-012) is a guess and the weakest number in my spec.
- B is right that a heading-count rule must not pick the version. My `propose` prints counts and three candidates and the model reasons, which already matches B.
- A is right that a shared "release is ready" predicate is not worth a cross-skill dependency (X-006); my cross-phase test is a test, not shared code.
- My `apply` runs `gen_retired_install_data.py` inside the script (UNVERIFIED that `uv run` works in a skill session). If not, that leg becomes a typed line.
- Every size is an estimate; nothing exists as code (design-facts F7).

## Shared assumptions
- **A-001 (owner types every phase): QUALIFY.** The shared context says "Agents run all of this. A person decides only: go or no-go, approving the release PR" (00-SHARED-CONTEXT.md line 15). Every boundary still holds an owner act, so a chain stops at each; but "types" should read "starts or relays". Condition: if an agent starts the next phase, the `next:` line must be exact and carry the sha (C's does).
- **A-002 (a fresh session follows `next:`): QUALIFY.** Holds only if each phase re-reads state first (all three do) and a `next:` line without a 40-hex sha is never replayed (variant-3, operator rule; U-011).
- **A-004 (prep branch holds the tip, pr-submit accepts the head): QUALIFY.** C's `stale_base` refuses a branch lacking the tip. The pr-submit head binding is UNVERIFIED in all three.
- **A-005 (testing picks the prep merge, `[Unreleased]` empty): REJECT as stated.** RT's default is the tip (line 48) and line 4 refuses non-empty `[Unreleased]` (lines 71-73). It holds only if `--commit <prep merge sha>` is passed. C pins it, A mentions it, B does not.
- **A-006 (closed designs change almost nothing): ACCEPT.** The edits are a `next:` key, a refusal sentence, a routing row. One condition: whether `templates/result.md` can take a `next:` key is UNVERIFIED (A-003).
- **A-007 (prep needs something deterministic): ACCEPT.** The 6.1.0 prep touched 7 files with drift (prep-facts, as cited by variant-3), and a double cut is silent. A page-only prep is cheaper only if the owner accepts that risk.

## Point-by-point
| point | best variant | confidence | reason |
|---|---|---|---|
| X-001 own command or not | B | 60 | Owner wants the smallest design; script plus page closes the gap. C second: worth it only if the routing row and never-as-worker entry matter. |
| X-002 script writes files | C | 70 | A rerun must converge; B's 3-file `apply` is nearly as good. |
| X-003 level from headings | B | 85 | The 6.1.0 counter-example is verified; print facts, pick nothing. |
| X-004 where the confirmation lives | C | 80 | A command-line argument survives a restart; a chat reply does not (A agrees). |
| X-005 page-only prep acceptable | C | 65 | A double cut and placeholders are silent; B's script covers most of it. |
| X-006 shared readiness rule | A | 60 | Three copies of four reads beat a cross-skill dependency; add C's one fixture test. |
| C-002 what the script does | B | 60 | Writes 3 files only; C's notes scaffold and generator call are extra surface. |
| C-003 where the script lives | B | 55 | `scripts/merged_pr_log.py` with a test folder is a precedent; C's folder only pays off with its own command. |
| C-004 how the version is proposed | B | 85 | Facts and candidates, the model reasons. |
| C-005 how the owner confirms | C | 80 | The argument, not chat. |
| C-006 early check vs later gates | A | 60 | Copy token names, no shared code; add C's fixture test. |
| C-008 where the chain is documented | A | 60 | The four-row page table with a page-test row is the only pinned form, for one row of cost. |
| C-011 what `next:` carries | C | 85 | A full 40-hex sha avoids the tip trap (RT lines 71-73). |

