# Judge review: bug and feature proposals, and the final template update

Written 2026-11-27 by COORD-IronClaude. Inputs: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/templates/refactor/bug-proposal.md` (bugx, 629 lines) and `feature-proposal.md` (featx, 857 lines), brief `00-brief.md`. Tags: VERIFIED (I read it or ran it), INFERRED, UNVERIFIED. Nothing under `src/`, `tests/` or `docs/` was changed (`git status --short src tests` printed nothing).

## 1. Review of the BUG proposal (reviewed first)

**Strong:** 11 in-section changes and no new heading; ran the repo's real pytest on a temporary copy (77 template tests pass before and after) and a mutation check; found that `tests/skills/test_worker_contract.py:3113-3119` pins `SKILL.md:103` verbatim (so no `SKILL.md` edit); found that T0 would fail the skill-folder tests (`src/superclaude/` path) and has no markers; showed that nothing in code parses an issue body.
**Weak, and my ruling:**
- C10 (reply codes in the complex bug body): `--create` posts in one shot and never shows the body, so no answer can come back. **Dropped.**
- C4 `Re-check:` may change state, unlike the new family's read-only rule. **Kept, with "say so if it changes anything".**
- "Allowed files ... diff under <n>" asks the cheap quick-depth worker (`effort: low`) for a number it cannot know. **Kept, labelled "an estimate"** as the plan-rule requires for assumptions.
- It wants one sentence added to each of the three worker agents. **Not adopted:** the pinned rule sentence must stay verbatim and once per file, and the template's own header comment already carries the tag rule; revisit only if workers ignore it.
- `N/A: not known yet` (bridge phrase) gives no reason. **Replaced** by featx's `N/A: not known: <what was searched>`.
- T1 +372 over its band by 291, T2 over by 4: **accepted, owner may cut** (see section 4).

## 2. Review of the FEATURE proposal (reviewed second)

**Strong:** placeholder-only changes; 20-row requirements audit with path and line; ran the repo's own `headings`, `plan_section_problems`, `last_nonempty_line`; found that `/sc:issue --create` posts with no preview (so the new family cannot go through it) and that closeout reads only the first 20,000 characters of a body (`settle.sh:928-930`), which would cut a Full-sized issue; smaller subset (C3, C7, C8).
**Weak, and my ruling:**
- Effort "bands" (4 and 16 hours) copy a rubric that lives in `refs/claim.md:66` and design D5. **Hours only; no bands; no Complexity word in the new body** (Complexity is a GitHub field set from `--depth`).
- Success metrics and documentation checks in T0 (N5): **kept in T0 only, optional.**
- C1 to C13 grow simple by 48%: **kept**, with the smaller subset listed as the cut (section 4).
- Cards-comment marker `<!-- sc:issue:decision-cards -->` has no reader today: **kept as a convention**, flagged.

## 3. Conflicts between the two, and how they were settled

| Topic | bugx | featx | Final |
|---|---|---|---|
| Plan block (`## Priority` to `## Test plan`) | Allowed files + "Rollback ... Stop and ask first if" + checkbox verify | Allowed files + stop-and-ask + "Drawback and Rollback" + gate as commands | One merged block, byte-identical in all four templates (checked by script) |
| Unknown-part bridge in the new family | `N/A: not known yet` | `N/A: not known: <what was searched>` | featx's (records a reason) |
| Effort and complexity in the new family | not adopted (duplicates the GitHub field) | hours plus bands | hours only, optional |
| Decision codes in old templates | optional C10 | not proposed (no channel) | not adopted |
| Edits to `refs/create.md` | lines 68 and 69 | lines 68 and 69 | lines 68 and 69, same new text; line 65 untouched |
| Worker agent edits | one sentence in each of t1, t2, t3 | none | none |
| Marker on T0 body and cards comment | yes | yes | yes (names follow issue 921 decision D3) |
| Portable repo ban in T0 | yes (fails skill-folder test otherwise) | not noticed | yes |

## 4. The final update: four templates (full text is in this folder)

Files: `issue-bug-simple.md`, `issue-bug-complex.md`, `issue-feature-simple.md`, `issue-feature-complex.md` in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/templates/final/`. No heading, marker or "Not known yet" intake rule changes.

| File | Before | After |
|---|---|---|
| bug simple | 2,402 | 3,493 |
| bug complex | 3,180 | 4,343 |
| feature simple | 2,210 | 3,330 |
| feature complex | 3,183 | 4,510 |

**What each gained:** the tag rule in the header comment (VERIFIED, INFERRED, UNVERIFIED; never "decided" unless the user said so); bug: a read date on the version, tagged observations and code context, a `Re-check:` line, typed related issues, tags on attempted solutions and root cause; feature: who needs it and the reader's ask in the summary, a command per acceptance criterion, forbidden items in Out of Scope, tags on components, typed related issues, and (complex) a reader command per success metric, dependency state and date, documentation paths, for-and-against per alternative, tests in integration impact; all four: the merged plan block (allowed files and diff estimate, stop-and-ask, drawback and rollback, a test that fails without the change, reviewer checkboxes with commands).
**The cut if this is too much for the quick-depth worker:** keep only the merged plan block's three changes (allowed files, drawback and rollback, negative test and checkboxes) and drop the intake wording. I did not measure that subset.

## 5. Requirements that the final text preserves (VERIFIED by running the repo's own functions)

For each of the four: headings equal the pinned list in order; Priority, Fix approach and Test plan are last, non-empty and free of "Not known yet" (`plan_section_problems` returned `[]`); the last non-empty line is the exact marker; no "clickup", no `src/superclaude`, no `{owner}/{repo}`, no `orca` command line, no `summary.md` name; the plan block is identical in all four. Not run: the full repo pytest on the real tree (nothing is applied), a live worker, `make sync-dev`.

## 6. Prose that must change with them (no code or test edits)

1. `src/superclaude/skills/sc-issue-protocol/refs/create.md` line 68 (Fix approach): append "; the allowed files with an estimated diff size and one stop-and-ask sentence; and one line each for the drawback and the rollback". Line 69 (Test plan): "the tests to add or change (one of them fails without the change), the regression gate (each as a command), and how a reviewer verifies the result, as checkboxes that each name the command". Line 65 (the pinned sentence) untouched.
2. `docs/designs/sc-issue-command.md` line 288: note the plan block now carries the allowed files, rollback and stop-and-ask. Not pinned by a test.
3. After editing templates and the ref: `make sync-dev` then `make verify-sync`.
4. Do not edit `SKILL.md`, the three worker agents, or any test.

## 7. Changes agreed for the NEW family (T0, T1, T2); text not produced here

Add: a Priority line pointing at `refs/create.md` (T0 metadata; T1 and T2 after the TL;DR); the bridge `N/A: not known: <what was searched>` plus "Priority, the plan and Done when are never N/A"; "who needs it" in the TL;DR; hours (optional) with no Complexity word; an ordered Steps item labelled "a proposal until the owner answers"; "a test that fails without the change" in T1's Done when; for T0 only: a defect-facts sentence in the fact register, optional success-measure and documentation checks, a body marker and a cards-comment marker, and a portable repo-ban line (no `src/superclaude/` or home paths). Remove Type and Suggested label from T0 metadata (GitHub fields set by whoever files). Sizes: T0 about +1.5k, T1 about +1.0k (over its 4,600 band), T2 about +0.3k (over its 1,200 band by about 140). Owner decides whether the band or the content wins.

## 8. Findings that affect issue 921

1. `/sc:issue --create` posts with no preview, so T0 to T2 stay the rule-10 route; rule 10 does not today say to wait for the owner's typed go.
2. Closeout reads 20,000 characters of the body; a Full-sized issue (about 50,000) is cut after its first 40 percent (INFERRED, script not run). Keep Done when inside the first 20,000, or accept it.
3. Putting T1 or T2 in the skill folder needs a `SKILL.md` row (`test_issue_protocol.py:147-157`) and a pointer to `~/.claude/skills/sc-issue-protocol/refs/create.md` makes a core file depend on the skill being installed (plugin-only installs UNVERIFIED).

## 9. Open questions for the owner (not decided here)

1. Accept the old templates growing 37 to 51 percent, or apply only the plan-block subset?
2. Keep two unknown phrases (old "Not known yet", new `N/A: <reason>`), or unify later at a cost of about 10 files and one pinned constant?
3. Should rule 10 filings wait for the owner's typed go?
