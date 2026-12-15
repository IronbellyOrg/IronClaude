# Round 2: Variant 3 Rebuttal (haiku:backend)

## Response to criticisms
Code citations are relative to `/home/coder/workspaces/worktrees/IronClaude/release-prep-docs-sync`. Variant and debate filenames refer to `.dev/brainstorms/20261214-prep-nests-post-release/adversarial/adversarial/`; `seed-brief.md` refers to `.dev/brainstorms/20261214-prep-nests-post-release/seed-brief.md`. V1, V2 and V3 name the supplied designs.

1. **CONCEDE.** Withdraw both check modes, ninth leg, routing words, refusal tokens, saved-base field, hashes, manifest-based cleanliness and release-testing gate. Read-only was not small enough for `seed-brief.md:31-34`. Keep frozen evidence identity, exact-path staging, recorded-baseline selection and explicit retries as protocol text, not script features.
2. **CONCEDE.** My extension breaks the eight-check pin (`tests/release_prep/test_check.py:90-91`), fixed word set and last-line grammar (`tests/release_prep/test_script_rules.py:13-27`), and import whitelist, which excludes `hashlib` (`:115`). Withdraw those test changes rather than weaken their boundaries.
3. **CONCEDE.** The current unrelated-change detector uses a fixed allowance (`scripts/release_prep.py:306-318`). Letting the writer's manifest enlarge it makes permission depend on writer output. Keep the detector unchanged; an interrupted run needs explicit recovery, not self-issued permission.
4. **CONCEDE.** The command-only restriction is explicit (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:30,37`). Call the command through a parameter, as prep already calls submission through Skill (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:27`). Withdraw direct protocol invocation and its trigger edit.
5. **CONCEDE.** Today's standalone input means an existing tag (`src/superclaude/commands/post-release.md:15,35`). Withdraw default HEAD. Prefer V2's explicit commit override while preserving the tagged default.
6. **CONCEDE.** The runner resolves committed objects (`docs/testing/release/e2e-install.sh:70-73`). My commit, re-anchor and rerun cycle follows from using that runner for uncommitted fixes. Withdraw the fresh full matrix inside prep; prefer C's existing throwaway smoke (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:131`), with final proof owned by release testing.
7. **CONCEDE.** A documented gap is correct (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:59`). Withdraw success-only admission. Preserve honest failure reporting without calling a red install complete (`:191,302`).
8. **CONCEDE.** Withdraw the documentation-only gate in testing. My proposal adds that gate explicitly (`variant-3-haiku-backend.md:249-253`), beyond the seed's surgical move (`seed-brief.md:31-34`).
9. **CONCEDE.** My contract decisions lack nearby sources (`variant-3-haiku-backend.md:93-111,123-136`). Proposed rules need cited reasons, not just an INFERRED label. This rebuttal ties decisions to the live source.

## Response to the Variant 1 and Variant 2 rebuttals
**Steelman first.** V1's revised byte comparison stops rather than discards edits; V2 preserves standalone selection and drops its skip option (`debate-round2-v1-opus-architect.md:11`; `debate-round2-v2-sonnet-analyzer.md:17,21`). Both retain my baseline and rerun principles without script expansion (`:36` in V2). That is the right scope correction.

**Baseline: accept, with a limit.** Use the saved scan commit, not the later tag. The release page equates the shipped tree with the release PR's reviewed head, not the prep anchor (`docs/developer-guide/release-procedure.md:85,121`). This preserves later discovery of intervening changes; it does not prove they were documented before this release. Missing-baseline recovery should be explicit.

**Reruns: qualify.** A docs commit's existence is not sufficient proof of reusable evidence. Require a completed result for the same version and saved anchor, and review later source changes before skipping. Today's protocol forbids inventing RESULT after abort (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:241`). Keep interrupted edits for recovery. No hashes or new routing words are necessary.

**Five protected paths: accept.** Stop on differences, never restore automatically. The existing notes check tests placeholders, not equality (`scripts/release_prep.py:575-583`). This retains my preservation goal and improves my original permission to reword notes.

**Staging: neither replacement is complete.** V1 mistakes counts for path lists (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:268,288-290`). V2's tracked-update step includes existing technical notes, but its exclusion still omits newly created technical notes under `.dev/` outside tasks, a valid writing surface (`:118`). Nor does prep prove an entirely clean tree: it permits untracked `.dev/` files (`scripts/release_prep.py:315-316`). Prefer reviewing changed and new paths against the approved plan (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:166-167`), staging explicit approved paths and task packages separately. This needs no private manifest validator.

## Updated assessment of Variants 1 and 2
Prefer V2's explicit anchor with V1's smaller package-smoke approach and local parameter table. Keep V3's preservation and retry principles, not its validator. The prose-only versions preserve the intended workflow, not machine-enforced evidence validation: today's script runs only its eight checks (`scripts/release_prep.py:586-595`). That tradeoff meets the scope. Reject claims that a completion message or a matching commit title proves source coverage, which the current protocol requires from actual code (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:57`).

## New evidence
- Prep accepts a merged commit ID without checking parent count (`scripts/release_prep.py:620-632`). Accept V2's missing-object fallback rather than my ancestry requirement for baseline comparison. A squash need not invalidate an available scan tree; if unavailable or uncertain, prefer a full scan (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:101`). This does not authorize reusing an old install pass.
- Actual file arrays live in the manifest template, not the return counts (`src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json:30-47`). They can inform review, without becoming cleanliness permissions.
- No tests, builds or installs ran. Nested tool permissions remain unverified: prep omits Task, while post-release lists it (their respective `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:4` and `src/superclaude/skills/sc-post-release-protocol/SKILL.md:4`).

## Updated per-point verdicts
HYBRID means combine the named designs. Round 1 entries retain my previous selections (`debate-round1-v3-haiku-backend.md:37-80`); reasons below qualify approval.

| ID | Round 1 verdict | Round 2 verdict | Changed? | One-line reason |
|---|---|---|---|---|
| S-001 | V1 | V1 | No | Prefer explicit evidence labels (`variant-1-opus-architect.md:13`). |
| S-002 | V3 | V3 | No | Retry heading stays useful (`variant-3-haiku-backend.md:199`). |
| S-003 | V2 | V2 | No | Cause and alternatives have separate headings (`variant-2-sonnet-analyzer.md:25,39`). |
| S-004 | V2 | V2 | No | Ordering analysis is explicit (`variant-2-sonnet-analyzer.md:29-37`). |
| S-005 | V1 | V1 | No | Prefer citations beside decisions (`variant-1-opus-architect.md:101-114`). |
| S-006 | HYBRID V1+V3 | HYBRID V1+V3 | No | Keep choices and recovery risks (`variant-3-haiku-backend.md:314-333`). |
| C-001 | HYBRID V2+V3 | HYBRID V2+V3 | No | Explicit anchor, saved identity; withdraw HEAD default (`src/superclaude/commands/post-release.md:15`). |
| C-002 | V1 | V1 | No | Reuse development ancestry check (`scripts/release_prep.py:358-363`). |
| C-003 | HYBRID V1+V3 | HYBRID V1+V3 | No | Prefer mismatch stop for named candidates (`src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:95`). |
| C-004 | V1 | V1 | No | Local shared defaults meet nesting requirement (`.dev/issues/1374/issue-summary.md:74`). |
| C-005 | HYBRID V1+V2 | HYBRID V1+V2 | No | Output plus anchor, no private validation (`seed-brief.md:33`). |
| C-006 | NONE | HYBRID V1+V3 | Yes | Byte comparison replaces shape-only protection (`scripts/release_prep.py:575-583`). |
| C-007 | HYBRID V1+V3 | HYBRID V1+V2 | Yes | Keep separate docs commit; withdraw forced re-anchor cycle (`variant-1-opus-architect.md:229`). |
| C-008 | V3 | V3 | No | Explicit reviewed paths, not writer-issued permissions (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:166-167`). |
| C-009 | V1 | V1 | No | Wording only, no new testing gate (`src/superclaude/skills/sc-release-testing-protocol/refs/run.md:74-75`). |
| C-010 | V1 | V1 | No | Keep fixed unrelated-change allowance (`scripts/release_prep.py:306-318`). |
| C-011 | V1 | V1 | No | Keep eight checks (`scripts/release_prep.py:586-595`). |
| C-012 | V1 | V1 | No | Prefer existing package smoke (`src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:95`). |
| C-013 | HYBRID V2+V3 | HYBRID V2+V3 | No | Final evidence belongs to exact tested head (`src/superclaude/skills/sc-release-testing-protocol/refs/run.md:64-75`). |
| C-014 | V1 | V1 | No | Keep literal markers required by eval (`src/superclaude/cli/eval/suites/post_release_command_contract.yaml:89`). |
| C-015 | V1 | V1 | No | Prefer precise pin-change list (`variant-1-opus-architect.md:264-278`). |
| C-016 | V2 | V2 | No | Explicitly acknowledges removed route (`variant-2-sonnet-analyzer.md:50`). |
| C-017 | HYBRID V2+V3 | HYBRID V2+V3 | No | Prefer repair-only follow-up (`variant-3-haiku-backend.md:192-197`). |
| C-018 | V1 | V1 | No | Fold sync into existing item 6 (`docs/developer-guide/release-procedure.md:67-75`). |
| C-019 | V3 | HYBRID V2+V3 | Yes | Saved baseline tree, not ancestry requirement (`debate-round2-v2-sonnet-analyzer.md:28`). |
| C-020 | HYBRID V1+V3 | HYBRID V1+V3 | No | Reuse saved anchor name, omit hashes (`docs/testing/master-51f0c9a1/post-release-manifest.json:5-7`). |
| C-021 | HYBRID V2+V3 | HYBRID V2+V3 | No | Standalone repair remains useful (`variant-2-sonnet-analyzer.md:224-228`). |
| C-022 | HYBRID V1+V3 | HYBRID V1+V2 | Yes | Withdraw success-only gate; preserve honest gaps (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:59`). |
| C-023 | V3 | V3 | No | Keep retry cases as text, qualify skip (`variant-3-haiku-backend.md:219-229`). |
| C-024 | V1 | V1 | No | Prefer explicit stop and return-clause repair (`debate-round2-v1-opus-architect.md:25`). |
| C-025 | V3 | HYBRID V1+V2 | Yes | Invoke command, not protocol directly (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:30,37`). |
| X-001 | V1 | V1 | No | Script expansion withdrawn (`seed-brief.md:31-32`). |
| X-002 | V1 | V1 | No | Full runner cannot see uncommitted fixes (`docs/testing/release/e2e-install.sh:70-73`). |
| X-003 | V2 | V2 | No | Preserve tagged default, rename obsolete test (`tests/skills/test_post_release_base_branch.py:123-137`). |
| X-004 | HYBRID V2+V3 | HYBRID V2+V3 | No | Prefer completion with optional repair (`variant-3-haiku-backend.md:256-258`). |
| X-005 | V1 | V1 | No | Shared submission default needs pin edit (`tests/skills/test_release_prep_protocol.py:90-95`). |
| X-006 | HYBRID V1+V3 | HYBRID V1+V3 | No | Named candidate should report requested version (`src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:95`). |
| X-007 | HYBRID V1+V2 | HYBRID V1+V2 | No | Keep surgical boundary (`seed-brief.md:31-34`). |
| A-001 | NONE | HYBRID V1+V2 | Yes | Output and standing authorization address questions (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:221,336`). |
| A-002 | NONE | NONE | No | Missing result stops safely, but runtime copy remains unchecked (`debate-round2-v2-sonnet-analyzer.md:17`). |
| A-003 | NONE | NONE | No | Nested permissions remain unverified, as recorded above. |
| A-004 | NONE | HYBRID V1+V3 | Yes | Detect byte changes, stop without deletion (`debate-round2-v1-opus-architect.md:11`). |
