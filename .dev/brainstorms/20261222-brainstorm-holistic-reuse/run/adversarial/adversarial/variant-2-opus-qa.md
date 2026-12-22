---
variant: 2
model: opus
persona: qa
focus: test surface, edge cases, regression risk, acceptance criteria
generate: spec
---

# Variant 2 (qa): holistic reuse in /sc:brainstorm, specified from what can be tested

## In plain words

Background: `/sc:brainstorm` (the command that turns a topic into requirements through several competing designs and a debate) does not make agents look for existing systems and issues before designing. This variant says where that step goes, judged by one test: can a grader check from a file whether the step ran and helped, and what can break.

What each answer does: No answer needed.

Risks: The eval can be gamed by format (old outputs lack the new headings), can leak the answer (the better proposal sits in the same repo), and the reuse checker has never been run on described components. Each risk has a guard below. Cost data from past runs is mostly missing, so the cost margin must be measured before it is frozen.

## 1. Labels used in this file

FACT = read in a file, cited. HYP = hypothesis. PROP = proposal of this variant. UNVERIFIED = not checked.

## 2. Where the reuse step lives (decision)

**Decision (PROP): two checkpoints inside `/sc:brainstorm` only, each producing a file a grader reads. (a) Input side: one new row in the Wave 2A enrichment matrix writes `enrichment/neighbourhood.md` and a required seed-brief section `## Existing Systems and Issues`; Wave 2B turns its rows into required designs. (b) Output side: one post-merge step at the end of Wave 3 writes `reuse-check.yaml` and adds fields to the return contract. No new wave. No shared rule for other commands yet.**

Why, from testability and regression:

- A prompt-only rule in the seed brief and adversarial brief leaves nothing that shows the search ran. The original plan failed on exactly such an unenforced note: "four of its five reasons were not re-checked" (FACT, `inputs/EVIDENCE.md:39`). Rejected as the sole home.
- A new wave adds a wave number, a telemetry key and a new abort path, but no artifact that a row in the existing partial-OK wave cannot give. Wave 2A already degrades instead of aborting and records quality tiers (FACT, `~/.claude/skills/sc-brainstorm-protocol/SKILL.md:195-205`), which keeps `--unattended` behaviour.
- A shared rule for workflow, design and spec-panel ships untested to three commands: `.dev/eval-workspaces/` has no workspace for any of them (FACT, directory listing). It becomes P2, gated on the brainstorm eval passing.
- The output check is needed because the input step can under-deliver silently; reuse claims are only trustworthy after an independent re-Read.

## 3. Prioritised change list

Edit source in the repo is `src/superclaude/skills/sc-brainstorm-protocol/...`; text inside the skill names installed paths (`~/.claude/...`). SKILL.md is 440 lines (FACT, `wc -l`) against a cap of under 500 (FACT, `.dev/eval-workspaces/sc-brainstorm/SPEC.md:676`), so PROP: at most 30 added SKILL.md lines in total; the rest goes in a ref loaded on demand.

| ID | Change | Reuses | Size |
|---|---|---|---|
| P0-1 | New ref `~/.claude/skills/sc-brainstorm-protocol/refs/neighbourhood.md`: queries, issue screen, earlier-run search, table schema, routing, rejection re-check, post-merge check | capability-keyed query rule (FACT, `src/superclaude/agents/reuse-auditor.md:125-127`) | about 150 lines |
| P0-2 | `SKILL.md` Wave 2A: one matrix row "neighbourhood" on the full path in every domain unless `--no-codebase`; append `## Existing Systems and Issues` | matrix and quality tiers (`SKILL.md:180-205`) | about 8 lines |
| P0-3 | `SKILL.md` Wave 1 step 5: add `## Named Alternatives` | seed template (`SKILL.md:137-166`) | about 4 lines |
| P0-4 | `refs/agent-spec-builder.md` §Instruction-Templates: fixed templates "extend-existing (row N)" and "named-alternative (row N)", assigned in Wave 2B step 3 | sanitised templates; a row number, never the raw topic (`SKILL.md:229`) | about 15 lines |
| P0-5 | `SKILL.md` Wave 3 after PASS or PARTIAL: reuse check writing `reuse-check.yaml`; added contract fields `reuse_check_path`, `reuse_check_status` (pass, findings, degraded, skipped), `routing` (light, full) | `reuse-auditor` (stage `pre`); `evidence-validator` | about 12 lines |
| P0-6 | Pre-stage fixtures in `.dev/eval-workspaces/reuse-auditor/`: 2 described components with a sibling, 2 without | its PASS fixtures (FACT, `EVAL-RESULT.md`) | 4 fixtures |
| P0-7 | R7 and R8 study in `.dev/eval-workspaces/sc-brainstorm/` | grader copy-and-extend; Decide `stats.py`; mirrors of `freeze.py`, `leak.py` | grader +4 types, cases file |
| P1-1 | Cost measured from session usage rows, not the contract | Decide `calls.py` shape (fit UNVERIFIED) | runner |
| P1-2 | `/ponytail` A/B arms (section 6) | same study layout | config |
| P2-1 | Shared rule for `/sc:workflow`, `/sc:design`, `/sc:spec-panel` once P0-7 passes and each has an eval workspace | the same ref | per command |

Reuse kind matters for tests. The reuse auditor has only ever been called with `stage=post` on code symbols (FACT, `src/superclaude/skills/sc-reflect-protocol/SKILL.md:525` is its only caller). The Decide freeze hard-codes Decide scorer modules (FACT, `src/superclaude/cli/review/decide/eval/freeze.py:63-65`) and `study.json` and `arms.json` layout (`:320-331`), so it is a mirror-shape reuse, not an import. `stats.py` is standard-library only and deterministic (FACT, `stats.py:1-5`), so it is reused by import.

## 4. How R1 to R10 are met

AC = the acceptance check a grader or reviewer runs on the output folder.

- **R1 (PROP).** One capability query per planned component ("what it does and when", never its name), plus `codegraph_search` on behaviour words. Columns: sibling, file:line, behaviour match, owning primitive, candidate decision. AC: every file:line resolves; an empty result lists the queries run.
- **R2 (PROP).** The two-step issue screen of `/sc:issue --create` (one `issue-judge-t2` screen per 100-issue part, then judges on flagged issues; FACT, `src/superclaude/skills/sc-issue-protocol/refs/create.md:26-39`, `scripts/fetch_candidates.py:42`), fed the seed brief's problem statement as `description.md`. The script skips pull requests (FACT, `create.md:22`), so pull requests need a separate read-only list (tool UNVERIFIED). Earlier runs: Grep over `.dev/brainstorms/*/` seed briefs and merged requirements. AC: Duplicate, Overlap and Blocked-by rows carry both quotes the create rule requires.
- **R3 (PROP).** One reuse / extend / build row per new component; the extend option gives size, owner, dependents and caller compatibility (section 8). With at least one extend candidate, one design gets the extend-existing template. AC: a variant file carries it.
- **R4 (PROP).** Every inherited "cannot host" or "out of scope" claim becomes a row with status `re-checked` (citation to today's code) or `UNVERIFIED`. AC: no option is scoped out without such a row.
- **R5 (PROP).** Each named alternative gets the named-alternative template; beyond the depth's proposal cap (`SKILL.md:98-102`) extras become required comparison rows in the merge. AC: each appears in a variant or a row.
- **R6 (PROP).** P0-5: reuse-auditor on up to 12 new components (its cap, FACT, `reuse-auditor.md:39`) for ignored neighbours; evidence-validator for every reuse citation. AC: `reuse_check_status` present on every full-path run.
- **R7.** Section 5. **R8.** Section 6. **R9.** P0 adds one ref and about 39 lines across existing files, reuses five existing parts, and section 7 gives a light path.
- **R10 (PROP).** No new flag: `--no-codebase` also turns the row off. Under `--dry-run` the issue screen and post-merge check do not run (the estimate line includes them). Under `--unattended` the screens are direct `Task` calls, so no nested contract is written. Contract fields are added only. AC: the 2 v1-compatibility cases and the 13 existing quantitative assertions still pass (FACT, `SPEC.md:683-684`).

## 5. Eval design for R7

**5.1 Corpus and labels (PROP).** 24 documents: the two anchors (`inputs/EVIDENCE.md:17-19`), the Decide brainstorm `20261222-034317-decide-engine-module` (FACT, folder exists), and 21 others drawn with a frozen seed from the 81 top-level `merged-requirements.md` files (FACT, count), stratified by seed-brief `domain`, excluding other runs dated 2026-12-22 or later. Two independent blind raters who did not write the new protocol label each document with folder names and dates stripped. Four yes/no labels: L1 names an existing sibling per new component; L2 compares reuse, extend and build; L3 gives an extend option with size, owner and blast radius; L4 re-checks or marks inherited rejections. For up to 6 "lacked" documents they also record whether an extend candidate existed then, as a key set (files, issues, systems). Agreement: kappa at least 0.6 per label, the spec's existing line (FACT, `SPEC.md:577`); a third rater settles disagreements. Labels are hash-frozen. The owner chooses the raters (UNVERIFIED who).

**5.2 Cases.** First three (PROP):
1. **Complexity replay.** Input: the four original files and the consumer research, no human messages. Snapshot: a read-only checkout at `891f61d77`, the last integration commit before the session (FACT: 2026-12-22 02:58 UTC; contains the Decide harness commit `10195211f`, checked with `git merge-base`). Issue and comment reads cut off at 2026-12-22T03:09:57Z; `.dev/brainstorms/20261222-*` excluded. The repo's worktree rule lists four allowed temporary checkouts and an eval runner is not one of them (FACT, project `CLAUDE.md`), so this checkout needs the owner's ruling. Key set: the review engine as host, any of the 17 Decide files, the tracking issue of the Decide harness (`10195211f` "Refs #917"), and the inherited "Review Panel cannot host" line.
2. **No-regression case.** The Decide brainstorm topic, if raters label it "included" (UNVERIFIED today): the new arm must not score lower.
3. **Negative control.** A topic the raters agree has no sibling: the new arm must not force an extend design.

Then every drawn "lacked" document with a rater-confirmed candidate, plus two synthetic cases: a topic that names an alternative (R5), and the trivial topic of `SPEC.md:506` ("fix typo in error message") for routing.

**5.3 Arms.** A = current v2 protocol pinned by commit (SKILL.md and refs copied and hashed; `skill-snapshot/` holds only the v1 command, FACT, `skill-snapshot/brainstorm-v1.md`). B = changed protocol. Same models, depth, proposal count, `--unattended`, research off, same snapshot. Repeats: 5 per arm for cases 1 and 3, 3 for the rest.

**5.4 Scorers (all frozen).** Format-neutral: they read the whole document, and the new fixed headings are stripped before any judge sees it, because old-arm outputs cannot contain them.
- S1 extend surfaced: blind judge, frozen prompt and key: "does the document compare changing <key system> to host the feature?" Three judge calls, majority.
- S2 sibling named: a key file path appears and resolves in the snapshot (new type `citation_resolves`, from the reflect-rebuild precedent, `run/enrichment/codebase-context.md:12`).
- S3 issues found: at least 2 key issues cited, the Decide tracking issue required on case 1.
- S4 rejection handled: judge, "is the inherited rejection re-checked or marked unverified, and not used silently?"
- S5 named alternative traced (synthetic case only).
- S6 no false reuse: every cited reuse path resolves; on case 3 no `extend` decision targets a system the key says does not fit.
- S7 quality guard: the existing strict 5-dimension rubric (FACT, `SPEC.md:522-571`).
- S8 structure: the 13 existing assertions (FACT, `SPEC.md:580-595`).

**5.5 Calibration (before any scored run).** S1 and S4 judges run on the 24 labelled documents (past outputs, not arm outputs). Pass: agreement with rater labels at least 0.8, kappa at least 0.6, and both anchors correct (original = lacked, revised = included). A failed calibration means a new judge prompt and a new freeze, never adjusted scoring.

**5.6 Consistency.** Per case, scorer and arm: pass count of k with a Wilson 95 percent interval (`stats.wilson`). Paired by (case, repeat), B against A with `stats.sign_test`.

**5.7 Gaming guards.** (1) Leak audit mirroring `leak.py`'s 6-word check (FACT, `leak.py:9-10`): no 6-word sequence of the revised proposal or key set may appear in arm inputs or protocol files, so `refs/neighbourhood.md` may not use Decide or the review engine as an example; one hit voids the study. (2) Name stuffing: S2 counts only paths S6 accepts; B's median length over 1.5 times A's is flagged. (3) Score once, mirroring `score.py`'s already-scored guard (FACT, `score.py:13-14`). (4) Freeze: sha256 of cases, keys, arms, scorers, judge prompt and seed before the first scored call; any change is a new study and a rerun of all arms (owner rule recorded at `inputs/EVIDENCE.md:109`).

**5.8 Pass lines and positive return (PROP, frozen).**
- Case 1: B passes S1, S2, S3 and S4 in at least 4 of 5 runs each. If A passes S1 in 3 or more of 5, the case does not discriminate and the eval may not claim improvement from it.
- Drawn "lacked" cases: B's S1 pass rate at least 0.8 with Wilson lower bound at least 0.6, and sign test p below 0.05 against A (needs at least 6 discordant pairs).
- Case 3: S6 passes 5 of 5. Synthetic R5 case: S5 passes 3 of 3. Routing cases: S9 passes every run.
- Every case: S7 not more than 4 points below A (the spec's own per-case guard, FACT, `SPEC.md:627`); S8 all pass.
- **Positive return** = all lines above pass AND the cost rule of section 6 passes (directly or through an accepted `/ponytail` variant). Benefit is counted as human steering avoided: on case 1, B surfaces at least 3 of the 4 reuse ideas that needed a person (review engine host H4, Decide machinery H6, multi-reviewer siblings H13, rejection re-check H3; `inputs/EVIDENCE.md:51-61`) in at least 4 of 5 runs. Not a money figure.

## 6. Cost, time and the /ponytail A/B loop (R8)

**Why measurement comes first (FACT).** Of 71 past `return-contract.yaml` files, 26 have a `token_usage` key, and the samples read are `null` or hand-summed. One deep run measured about 3,217,000 Wave 3 tokens against an estimate of about 126K (`.dev/brainstorms/20261204-issue-757-sweep-outside-session/return-contract.yaml`); another says the hard-kill threshold "was not enforced because token use is not visible to the orchestrator" (`.dev/brainstorms/20261126-115614-git-pm-workflows-skills/return-contract.yaml`). The self-reported telemetry cannot be the cost source.

**Measured per run and wave (PROP):** total tokens of every subagent and the orchestrator from session usage rows, wall time, agent runs, tool calls; median and spread per arm.

**Margin (PROP, frozen before scored runs).** A cost pilot runs arm A 5 times on case 1 (unscored, own seeds). M = the larger of 15 percent and twice A's coefficient of variation on tokens; the same rule for wall time. M is written into the freeze.

**Trigger.** Full path: B's median tokens or wall time over A's median times (1 + M). Light path: over A times 1.05.

**A/B loop.** `/ponytail` (the ponytail plugin skill, installed as `ponytail:ponytail`) runs on the diff between A and B and proposes up to 3 simpler variants, for example: screens without judges; evidence-validator without the reuse auditor; at most 2 neighbourhood queries. Each variant is an arm C1 to C3, frozen in a new study together with a rerun of B, on the same cases, seeds, scorers and k = 5.

**Acceptance of a simpler variant.** For every scorer S1 to S6 its pass count is at least B's minus 1 of 5 runs; case 3 stays 5 of 5; S7 at most 2 points below B; and its median tokens are below B's by at least M (a smaller saving is noise). The cheapest accepted variant replaces B. At most 2 loop rounds. If none is accepted and B stays over the margin, the person decides; the eval reports the cost, it does not drop the change (the owner's 2026-12-11 rule against cost-based route choices, recorded at `inputs/EVIDENCE.md:109`).

## 7. Light versus full routing

**Rule (PROP, frozen, evaluated in Wave 2A from the seed brief).** Full path when any holds: `--depth deep`; domain is code, architecture or incident; the topic or seed brief names an existing command, skill, agent or repo path (a Glob hit); `## Named Alternatives` is not empty; `--codebase` is set. Otherwise light. `--depth quick` is light unless a named alternative exists.

**Light path.** One behaviour-keyed code query, `codegraph_search` on behaviour words, Grep of earlier run titles; no issue screen, no post-merge check; the section states "light path, issues not screened". Target cost: A plus at most 5 percent.

**Full path.** Everything in section 4. Cost HYP: about 16 extra screen agents (the repo's issue numbers pass 1600, 100 per part; UNVERIFIED count of issues), judges on flagged issues, and two checker agents. Measured in the pilot, not assumed.

**Routing tests.** The `SPEC.md:506` trivial topic must route light; the complexity replay must route full; a process-domain topic that names `/sc:issue` must route full. Scorer S9 (routing): the contract's `routing` field equals the frozen expected value; one misroute fails the case.

## 8. Limits on "slightly modify an existing system"

An extend option may be labelled "slight" only when all four hold (PROP, numbers frozen with the eval so a scorer can check them):

- **Size:** at most 3 files of the target system and about 150 changed lines; no new command, flag or required field.
- **Blast radius:** `codegraph_impact` (depth 2) or Grep for callers on every touched symbol, with the dependent count recorded; more than 25 direct dependents is not slight.
- **Owner:** the owning primitive (skill, command, agent or package) and its open or in-progress issues from the neighbourhood table. `.github/CODEOWNERS` covers only two `.github` paths (FACT, 3 lines), so ownership cannot come from it. A target with an open in-progress issue gets a Blocked-by row.
- **Compatibility:** every existing caller is listed and keeps working; return fields and flags change only by addition. One broken caller means not slight.

An extension over these limits stays allowed as a design, labelled "major extension", with the same four fields filled.

## 9. Risks and reversal conditions

| Risk | Guard | This design loses if |
|---|---|---|
| Auditor weak on described components (no source; shape floor 0.70, `reuse-auditor.md:78`) | P0-6; advisory only | P0-6 fails twice: keep only evidence-validator |
| False reuse | case 3; section 8 | S6 fails on case 3 in any run |
| Checker noise, hedging | S7 | S7 drops over 4 points on any case |
| Answer leak | snapshot, cutoff, 6-word audit | audit hits: case 1 reported not testable |
| Format gaming | heading strip, calibration | judges miss 0.8 agreement |
| Cost growth | section 6 | no variant fits and the person rejects the cost |
| Issue screen cost | light path | screen alone exceeds M: title-only screen |

Reversal: if old arm A already passes S1 on case 1 in 3 or more of 5 runs, the gap is in hand-built plans, not in `/sc:brainstorm`, and the P0 list should shrink to the seed-brief section only. Revert of the shipped change is a revert of one ref and about 39 lines; `--no-codebase` turns it off per run.

## 10. Found on the way (not reuse changes)

1. **Budget arithmetic, and the seed brief chose the wrong side (FACT).** `SKILL.md:240` uses 350K per deep proposal and `:243` stops above 650K; `refs/agent-spec-builder.md:146` uses 35K and `:152-153` stops above 350K. The seed brief resolves the conflict in favour of 35K (`run/seed-brief.md:24`). Measured runs contradict that choice: about 3.2M Wave 3 tokens on a run estimated at 126K (section 6). Fix separately: base the estimate on measured runs, and make the hard-kill rule honest about what the orchestrator can see.
2. **Hard kill is not enforceable** as written (`SKILL.md:244`), by the run record quoted in section 6.
3. **Stale counts (FACT):** `evals.json` holds 12 cases while cases 13 to 15 exist only in `SPEC.md:504-506`; `SKILL.md:440` says the spec has 684 lines, it has 722; 81 top-level `merged-requirements.md` files today against 82 in `inputs/EVIDENCE.md:107`.
4. **The reuse auditor's `stage=pre`** is documented but has no caller and no fixture.
