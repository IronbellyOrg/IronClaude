# Spec: owner-reviewed decisions on the five spec-panel variants (issue 877)

- Status: requirements draft for the owner's review. It is not the decision.
- Lens: technical debt, simplification and the lowest-risk path. The cheapest correct outcome wins by default: a decision that adds code must show why one that adds none would fail.
- Baseline: the repository `spec-panel.md` command at commit `44e877319` (488 lines; `## Review Loop` at line 256, `## Review-loop prompts (hard gate)` at line 266, `## Unattended mode` at line 453).

## 1. Purpose

Five variants of `/sc:spec-panel` (armb, diffgate, ledger, ponytail, stoprule) came out of the 346 review-loop experiments. They are installed on one machine only. The repository keeps archived copies under `.dev/` but ships none of them. This spec sets out how the decision work must be done and what the findings document for the owner (Clay) must contain. The goal is that each variant gets one decision backed by evidence, and that no variant ends up half-promoted.

## 2. Scope and non-goals

**In scope:** one decision per variant in the C-3 order; the findings document; the rules for evidence, for the comparison with the baseline and for the test that an "iterate" decision must state; and the file list and checks that a later promotion must meet. That promotion happens only after approval.

**Non-goals:**

- Making the decisions here.
- Copying any variant file into the repository, or changing any command, before approval (C-1, C-2).
- Writing #734's `## Unattended mode` or #733's unattended gate.
- Merging the two ledger shapes or the three `Finding` models. They are recorded as debt (FR-12) and left to #520 and #549.
- Fixing the existing drift in the plugin mirror of `spec-panel.md` (38,258 against 40,197 bytes).
- Re-running the 346 experiments or rebuilding the figures #890 disputes.
- Deleting or moving the `.dev/` archives.

## 3. Definitions

| Term | Meaning |
|---|---|
| Package root | The package folder under `src/`, the only place distributable primitives are edited. |
| Baseline | Today's `spec-panel.md` under the package root, pinned to commit `44e877319`. |
| Base text | The 472-line PR 427 text (Arm B) that all five variants were built on. It has no hard-gate prompts and no unattended mode. |
| Outcome | The one decision for a variant: **keep-and-commit**, **fold**, **retire** or **iterate**. Keep-and-commit and fold are the two forms of the issue's "align". |
| Keep-and-commit | The variant becomes a separate distributable command, and its supporting files go under the package root. |
| Fold | Named contracts from the variant are merged into the baseline. The variant itself is not promoted. |
| Retire | Nothing is promoted, and the `.dev/` archive is the record. |
| Iterate | The variant stays out of the repository until a stated test (FR-9) shows that it beats the baseline. |
| Disposition | What happens to one part of a variant: **keep**, **merge** or **drop**. |
| Contract | A rule the variant enforces (for example the review cap, fail-closed parsing or model provenance), as distinct from the script that enforces it. |
| #890-affected figure | Any number from `.dev/eval-workspaces/tasklist-review-panel/` that #890 says is overstated, or any number derived from one. |
| Shared finding model | `cli/review/` under the package root, with the contracts `review-panel-resolution/1` and `review-ledger/1`. |
| UNVERIFIED | A label for any claim about the installed files, which are not on this machine. |

## 4. Transformation principles

When two outcomes are both possible, these principles decide between them. Each decision names the principle it relied on.

- **P-1. Contracts move; scripts are kept whole or dropped.** The research says the pieces that can transfer are "contracts and invariants, not scripts" (report line 2934). A script is never cut down or merged in part.
- **P-2. Retire is free.** The archives already exist twice (`final-bundle/builds/` and the `exp346/` mirror), so retiring a variant needs no code and no deletion.
- **P-3. Prose before code.** If the baseline already states a contract in prose, folding it means tightening that prose, not adding a script. The research places all six named values at baseline lines 256 to 264, by its own line numbering.
- **P-4. Copy, then check the hash; never retype.** Promoted files are copied from the archive and their sha256 is checked. Only the edits listed in FR-10 are allowed after the copy.
- **P-5. One variant per change set.** Each promotion can be reverted on its own and includes no unrelated clean-up.
- **P-6. Every iterate decision has an end.** It names a date and the outcome that applies if its test fails or is not run by then.

## 5. Functional requirements

**FR-1. Findings before change.** One findings document is written under `.dev/issues/877/` before any promotion.
*Acceptance:* the commit that adds it changes nothing under the package root, `tests/`, `docs/` or `plugins/`, and nothing in the sync-dev output folder or the installed command folder.

**FR-2. Approval record.** The document ends with a record of Clay's review: the date, each decision marked approved or amended, and the text of each amendment. The pull request body repeats it.
*Acceptance:* every commit that touches the package root comes after the commit that fills in the record. A promotion of a variant that is not marked approved is refused in review.

**FR-3. Order.** The decisions are made, and appear in the document, in this order: stoprule, ledger, then diffgate, ponytail and armb. The last three do not wait for the #549 plan.
*Acceptance:* the section order matches. Stoprule's outcome is recorded as keep-and-commit, with its file list and the reason "#733 and #734 have no other computed verdict source".

**FR-4. Complete template.** Each variant has one section that uses the Section 7 template.
*Acceptance:* there are five sections, every field is filled in and each section names exactly one outcome. A field that cannot be filled says UNVERIFIED and gives the reason.

**FR-5. Evidence rules.** Every factual claim cites a repository path (with the line where there is one), an issue or PR number, or a hash. No #890-affected figure is used for or against any variant, and claims about the installed files are labelled UNVERIFIED.
*Acceptance:* each citation of `.dev/eval-workspaces/tasklist-review-panel/` says which #890 claim it falls outside, or it is removed. A reviewer can open every cited path at `44e877319` or later.

**FR-6. Comparison with the baseline.** For each variant the document states:
- the section it adds or replaces in the `## Review Loop` area;
- whether it has the hard-gate prompts and `## Unattended mode`;
- whether it accepts or refuses `--unattended`;
- the text it was built from.

*Acceptance:* a table with one row per variant, where every cell cites an archive path and line.

**FR-7. Contract inventory.** Each decision lists the variant's contracts. For each contract it gives one disposition, says whether the baseline already states it in prose, and says whether it has incident evidence (only c3, fail-closed parsing, and c4, model provenance, are known to).
*Acceptance:* each contract appears once with one disposition. No script has the disposition "merge" (P-1). Every "merge" names the baseline section it goes into.

**FR-8. Shared finding model (#520).** Each keep-and-commit or fold decision states its relation to the shared finding model as one of three values:
- *uses the shared model*;
- *declared exception*, naming the tracking issue and the convergence path;
- *not applicable*.

*Acceptance:* the field is present and holds one of these three values. If stoprule's report forms a separate loop, it is recorded as a declared exception tied to #520 or #549, not as compliant.

**FR-9. Iterate test.** Before any work on the variant, an iterate decision states:
1. the hypothesis;
2. the comparison arm, which is the baseline at a pinned commit;
3. a fixed list of input specs, none drawn from #890-affected material;
4. the metric, computed only from data the test itself produces;
5. the pass threshold;
6. an equal reviewer budget for both arms (the research finds that debate is no better than a single pass at equal budget);
7. the number of runs and the pass rule across runs;
8. who runs the test, and the date by which it must be run;
9. the default outcome if the test fails or is not run by that date. The default is retire unless the owner says otherwise.

*Acceptance:* all nine items are present, and the metric can be computed without any #890-affected figure. The default outcome is retire or fold, never another iterate.

**FR-10. Promotion file list (keep-and-commit).** The list is taken from the build's `product-paths.txt`, not written from memory. Each row gives:
- the archive source path;
- the target path under the package root or `tests/`;
- the source sha256;
- whether the copy must be byte-identical;
- the edits allowed after the copy. Only three kinds are allowed: front-matter fixes for #878, rewriting hardcoded package-root paths into installed paths with the dual-surface lookup, and the `name:` field.

*Acceptance:* the stoprule rubric and every row with no allowed edits are marked byte-identical. After the copy, each byte-identical target's sha256 equals its source's. A search for the package-root path over the promoted primitives returns only hits the repository rule allows.

**FR-11. Port list for #549.** The document lists the contracts #549 may port (those from keep-and-commit or fold variants) and those it must not port (those from retired variants).
*Acceptance:* every contract in any FR-7 inventory appears in exactly one of the two lists, and the stoprule cap and the sealed ledger are placed explicitly.

**FR-12. Debt register.** The document lists the debt each decision adds or removes, with its size and the cheapest way to reduce it. At minimum it covers:
- lines of promoted script;
- a second ledger schema next to `review-ledger/1`;
- a third `Finding` model;
- sections the base text lacks;
- outside dependencies (ponytail needs `ponytail:ponytail-review`);
- the drift in the plugin mirror.

*Acceptance:* each keep-and-commit or fold decision adds at least one row with a number in it. Retire decisions add no rows.

**FR-13. Disclosure of what could not be checked.** The document states that every comparison uses the repository archives. It lists what is still unverified:
- that the installed files and the issue's archive match the repository archives byte for byte;
- the 17-of-17 match with the install hashes;
- any change made to the installed files after 2026-11-08;
- the six missing control measurement files.

*Acceptance:* the section exists and lists at least these four items.

**FR-14. Retire changes nothing.** A retire decision names the archive path and its mirror as the record.
*Acceptance:* applying every retire decision changes no file outside the findings document.

**FR-15. Promotion after approval.** Promotions run in the FR-3 order, one variant per change set (P-5). Each change set:
- edits only the package root and `tests/` (and the plugin mirror, if OQ-6 says so);
- runs `make sync-dev`, then `make verify-sync`;
- adds the variant's tests;
- runs the #878 front-matter check if #878 has merged.

*Acceptance:* `make verify-sync` passes, the variant's tests pass under `uv run pytest`, and nothing in the sync-dev output folder is staged. Reverting the change set leaves the baseline byte-identical.

## 6. Constraints

- **C-1. Owner gate.** Clay's instruction of 28 Nov 2026 is binding: findings come first, and nothing is promoted until he approves.
- **C-2. Nothing is copied and no command is changed before approval.** This covers the baseline, its plugin mirror, the installed copies and any new `spec-panel-*` command.
- **C-3. Order.** Stoprule comes first and is recorded as keep-and-commit. Its files are the source command, the skill `sc-spec-panel-stoprule-protocol`, `stoprule.py`, `refs/rubric.md`, `refs/canaries.json` and the agent `finding-grader.md`. Ledger comes second, then diffgate, ponytail and armb.
- **C-4. Only evidence #890 leaves alone.** Where no such figures exist, decisions rest on structure and dependencies, not on measured wins. The phase-5 report says "Convergence not proven; no validated winner" (`.dev/experiments/346-validation/phase5/FINAL-REPORT.md:42`).
- **C-5. One review loop (#520).** spec-panel is a named caller of the shared panel. A kept or folded variant must not run a second loop outside the shared finding model unless it is a declared exception (FR-8).
- **C-6. #878 front-matter check.** Whichever of #877 and #878 merges second runs the check over the other's command files.
- **C-7. Frozen rubric.** The stoprule rubric is copied byte-identical. Any change to it is a new version and is out of scope.
- **C-8. Repository rules.**
  - Edit only under the package root, then run `make sync-dev` and `make verify-sync`.
  - Never stage the sync-dev output folder.
  - Installed primitives carry no hardcoded package-root paths and use the dual-surface lookup.
  - Skill names must survive the installer's `_has_corresponding_command`, which strips `sc-` and skips any skill whose name matches a command.
  - `.dev/tasks/` stays staged.
- **C-9. #734 and #733.** #877 merges before #734. Stoprule's promotion does not add `## Unattended mode`, because #734 owns that section. Retiring stoprule would void #734 and break #733's gate. That gate reads a stoprule report and needs all of these: verdict PASS, sentinel `review=N/3`, confirmed 0, a matching plan hash and `stoprule.py check` exiting 0.

## 7. Per-variant decision template

| Field | Required content |
|---|---|
| 1. Archive | Path, sha256 prefix, size, and the mirror path with whether its hash matches. |
| 2. What it does | Two to four sentences: the section it adds or replaces, and what its script computes. |
| 3. Supporting files | Skill, script (with line count), agent, rubric, tests, fixtures, designs, outside dependencies. |
| 4. Comparison | Its FR-6 row, and the contracts the baseline already states in prose. |
| 5. Contracts | The FR-7 rows: contract, disposition, already in the baseline, incident evidence. |
| 6. Consumers | Open issues that depend on it, or "none found". |
| 7. Outcome | Exactly one outcome, and the principle (P-1 to P-6) it rests on. |
| 8. Reason | At most five sentences, each with an FR-5 citation. |
| 9. Shared-model status | The FR-8 value. |
| 10. Stated test | The nine FR-9 items, or "not applicable". |
| 11. File list | The FR-10 table (keep-and-commit), the archive record (retire), or the target sections (fold). |
| 12. Debt change | The FR-12 rows. |
| 13. #549 port status | For each contract, may port or must not port. |
| 14. Unverified | Claims that rest on the archive, not the installed file. |

Starting facts the template must use. Hashes and sizes come from the issue analysis; `...` stands for `.dev/experiments/346-validation/phase5/final-bundle/`.

| Variant | Archive command | Size | Supporting files | Consumers |
|---|---|---|---|---|
| stoprule | `.../builds/stoprule/source/spec-panel-stoprule.md` (`c3f7377b`) | 37,770 B, 481 lines | skill `sc-spec-panel-stoprule-protocol`, `stoprule.py` (2,050 lines), rubric, canaries, agent `finding-grader`, 2 tests, fixtures, 2 designs | #733, #734, #731 |
| ledger | `.../builds/ledger/source/spec-panel-ledger.md` (`4624c31f`) | 36,926 B, 475 lines | skill `sc-review-ledger`, `review_ledger.py` (2,668 lines; schema 1, `CAP_REVIEWS = 3`), 2 tests, fixtures, design | none found |
| diffgate | `.../builds/diffgate/source/spec-panel-diffgate.md` (`d144aa09`) | 40,181 B, 481 lines | skill `sc-diffgate`, `diffgate.py` (1,740 lines), test, fixtures, design | none found |
| ponytail | `.../builds/ponytail/source/spec-panel-ponytail.md` (`6f561278`) | 38,027 B, 483 lines | skill `sc-fix-audit`, `fix_audit.py` (1,131 lines), outside skill `ponytail:ponytail-review`, 2 tests, design | none found |
| armb | `.../measurements/diffgate/reviews/instruments/commands/sc/spec-panel-armb.md` (`00cab10e`) | 35,858 B, 472 lines | none; it differs from the PR 427 text only in `name:` | none found |

Seen as debt, the four scripts add up to 7,589 lines of standard-library code. They share no code, schema or grammar with `cli/review` (research report line 2873). Any keep-and-commit adds its own script's share of that total to the register.

## 8. Findings document structure

The document's H2 sections, in this order:

1. **Summary for the owner.** One line per variant giving its outcome, and the decision he should read first.
2. **What was compared and what could not be.** The baseline commit, archive paths and hashes, and the FR-13 disclosure.
3. **Evidence rules applied.** The FR-5 rules and the #890-affected material that was left out.
4. to 8. **The five decisions,** in the order stoprule, ledger, diffgate, ponytail, armb, each using the template.
9. **Port list for #549** (FR-11).
10. **Debt register** (FR-12), with totals before and after.
11. **Promotion plan after approval** (FR-15): the change sets, the checks for each, and how to revert each one.
12. **Open questions** (Section 10), each with a proposed default.
13. **Approval record** (FR-2), left blank for Clay.

Each variant's section, apart from its file list, should fit on one screen.

## 9. Risks

| ID | Risk | Mitigation |
|---|---|---|
| R-1 | Scope grows from 5 command files to about 17 installed files. | Take file lists from `product-paths.txt`; promote one variant per change set (P-5). |
| R-2 | A kept variant runs a second loop next to `review-ledger/1`, against #520. | Use the FR-8 exception field and an FR-12 debt row; leave convergence to #520 and #549. |
| R-3 | #890-affected figures creep into a reason. | Apply the FR-5 citation rule; review every citation of `eval-workspaces/`. |
| R-4 | The archives differ from the installed files. | Make the FR-13 disclosure; record the hashes; settle OQ-5. |
| R-5 | The promoted stoprule lacks the baseline's hard-gate prompts, which is a regression. | Decide OQ-1 before stoprule is promoted. |
| R-6 | #877 and #878 merge in the wrong order, and front-matter checks fail. | Follow C-6; FR-15 runs the check once #878 has merged. |
| R-7 | A formatter or line-ending change alters the frozen rubric. | Check the FR-10 hash after copying; keep the rubric out of formatters. |
| R-8 | The installer silently skips a promoted skill because its name matches a command. | Run the C-8 name check on every row of the file list. |
| R-9 | An iterate decision never ends. | Require the FR-9 date and default outcome (P-6). |
| R-10 | A promotion also fixes neighbouring drift, which makes it hard to revert. | Keep to P-5; handle that drift under OQ-6. |

## 10. Open questions and owners

| ID | Question | Owner | Proposed default |
|---|---|---|---|
| OQ-1 | Does the promoted stoprule command take the baseline's hard-gate prompts, and who merges them, given that #734 adds `## Unattended mode`? | Clay | Promote the archive copy byte-identical in #877, and merge the hard gate in #734's edit, so the command changes only once after promotion. |
| OQ-2 | Can ledger's sealed-ledger and owner-counting-rule contracts be folded in without a second loop? | Clay, with the owner of #520 | Fold them as prose only (P-3), drop `review_ledger.py` (P-1), and leave sealing to `review-ledger/1` through #549. |
| OQ-3 | For diffgate, ponytail and armb, is retiring them enough, or do c3 and c4 justify a fold? | Clay | Retire all three. Fold c3 and c4 as prose, because they have incident evidence, and fold nothing else. |
| OQ-4 | What test would show that an iterated variant beats the baseline without #890 figures? | Clay approves; the decision author drafts it | Needed only if some decision is iterate; otherwise closed as not applicable. |
| OQ-5 | Who gets a readable copy of the installed files? | The issue author, then Clay | Treat the repository archives as authoritative and record their hashes. |
| OQ-6 | Do promoted commands go into the plugin mirror under `plugins/`, and who fixes the existing mirror drift? | Clay | Mirror only the files that are promoted, and fix the existing drift in a separate change. |
| OQ-7 | When does stoprule's report join the shared finding model? | The owners of #520 and #549 (not yet confirmed) | Record a declared exception in #877 and track the convergence in #549. |
