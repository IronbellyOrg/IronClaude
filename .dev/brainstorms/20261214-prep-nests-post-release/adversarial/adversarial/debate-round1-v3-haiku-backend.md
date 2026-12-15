# Round 1: Variant 3 Advocate (haiku:backend)
## Position
Variant 3 contributes the strongest rules for preserving evidence and retrying safely, but its full script extension is too large for this request. I favor Variant 1's small integration, Variant 2's explicit commit input, and Variant 3's rule that evidence must keep the identity of the code actually checked. Repository citations below are relative to `/home/coder/workspaces/worktrees/IronClaude/release-prep-docs-sync`.
## Steelman of Variant 1
Its strongest argument is that moving the call before the pull request solves the timing defect without building a new release gate. It genuinely gets the separation of jobs right: prep already commits before opening its pull request, and its merged check hands the merge commit to testing (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:23-28`; `scripts/release_prep.py:682-688`). Its own install smoke also respects the existing requirement to rerun changed scripts (`src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:102`). The smallest complete proposal should start here.
## Steelman of Variant 2
Its strongest argument is that an explicit commit input removes ambiguity while keeping the old standalone command usable. It genuinely gets install ownership right: release testing requires a record for the exact head being merged, not whichever earlier commit prep scanned (`src/superclaude/skills/sc-release-testing-protocol/refs/run.md:64-75`). Deferral is honest if recorded as deferral, and avoids pretending an install of an earlier commit tested later script edits. Its weakness is not the goal but adding three options and a skip value to obtain it.
## Key strengths claimed
1. Variant 3 section 8 preserves the distinction between completed evidence and an interrupted attempt. The existing protocol already records aborted runs and forbids inventing a completion block after an abort (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:230-241`). Keep the retry table, without necessarily implementing its new routing states.
2. Variant 3 sections 2 and 9 name the commit actually installed and require checking its reported version. The runner installs a commit and prints the version, but those lines contain no equality assertion (`docs/testing/release/e2e-install.sh:262-272`). Saving that identity prevents a later commit from inheriting an unearned pass.
3. Variant 3 section 5 stages only planned output. The existing consolidated plan already gates writers (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:165-171`). An explicit path list uses that boundary better than staging everything; this benefit does not require content hashes.
4. Variant 3 section 6 retains a recorded commit as the next baseline instead of silently substituting a later tag. The existing rules require accounting for every changed entry and checking carried-forward claims (`src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md:61-62`). A baseline newer than the last scan risks skipping the intervening changes.
## Weaknesses identified in Variant 1
Section 4 overstates its second check. The notes check only rejects template tokens, and the changelog check preserves required baseline lines rather than comparing whole files (`scripts/release_prep.py:522-539,569-583`). Valid-looking but wrong additions can pass. Keep the check as a structural guard, not proof that the files were unchanged.

Section 4's broad staging also excludes every task package under `.dev`, contrary to the explicit staging rule (`CLAUDE.md:35-37`). Use planned output paths and stage any task packages separately.

Section 6 can substitute a later tag for the last scanned commit when choosing a baseline. That can hide changes between the scan and tag if its optional follow-up was skipped; the existing missed-change rule requires accounting for every change (`src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md:61`).
## Weaknesses identified in Variant 2
Section 4's automatic restore can discard useful edits and does not run when a wrong edit still passes the structural checks (`scripts/release_prep.py:569-583`). The protection option is stronger than relying on those checks, but a direct comparison with the metadata commit is the missing verification, not automatic deletion of differences.

The same broad staging excludes task packages despite `CLAUDE.md:35-37`. The skip value also permits completing prep without doing the work this request adds. Finally, section 6's preference for a later tag over the recorded scan has Variant 1's missed-change problem (`src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md:61-62`). Carrying that gap into another release is not fixing the stated defect.
## Concessions
The minimal-scope objection is correct (X-007). Read-only does not mean small: Variant 3 sections 4, 5 and 9 turn today's two-subcommand interface (`scripts/release_prep.py:700-718`) into a documentation-evidence validator, despite the seed's narrow scope and substitutable-skill rule (`seed-brief.md:31-34`). Reading one particular skill's manifest, hashes and transcripts also couples prep to its internals. Drop those modes, routing words, refusal tokens and hashes from this change; keep the evidence principles in the existing documentation protocol.

My fresh-green requirement also overrides the existing permission to carry forward an unchanged install result (`src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md:42`). Variant 1's smoke plus release testing's final proof is smaller. My default HEAD changes today's tagged standalone meaning (`src/superclaude/commands/post-release.md:15,35`); Variant 2's explicit override preserves it. My size budget is not measured, and my missing error-code mapping is unfinished design work. A justified documentation gap should not automatically become a new release blocker; the existing result separates gaps from install results (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:285-292`).

I ran no tests, builds or installs. Runtime skill resolution and nested tool permissions remain unverified; those are risks, not proven capabilities.
## Shared-assumption responses
- A-001: QUALIFY. Finishing without questions requires an explicit output path and only actions already authorized by the person; prep bans questions, while the nested protocol requires directory clarification and authorization for real-target actions (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:60`; `src/superclaude/skills/sc-post-release-protocol/SKILL.md:221,347`). Otherwise stop with the missing authorization, not an invented yes.
- A-002: QUALIFY. The resolved installed copy must be checked for commit-input support before nesting: changing source and syncing local copies are separate operations (`CLAUDE.md:112-120`), and today's source still stops without a tag (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:71`). This run did not inspect the runtime-resolved copy.
- A-003: QUALIFY. Prep lists no agent-spawning tool, while the nested protocol lists Task (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:4`; `src/superclaude/skills/sc-post-release-protocol/SKILL.md:4`). Neither line proves how nested permissions combine; require a runtime check or an explicitly approved direct pass rather than assuming fan-out works.
- A-004: REJECT. The second check does not prove byte-for-byte preservation: the notes check accepts any text without template tokens (`scripts/release_prep.py:569-583`). Compare protected paths with the metadata commit, and review any intentional wording changes separately.
## Per-point verdicts
V1, V2 and V3 mean the three supplied proposals. HYBRID names the parts to combine, not blanket approval of either proposal.

| ID | Superior | One-line evidence |
|---|---|---|
| S-001 | V1 | Its front matter and full evidence labels make its sources easier to audit (V1 introduction). |
| S-002 | V3 | Its section 8 title makes safe retries visible rather than burying them. |
| S-003 | V2 | Its section 1 subheadings separate causes from rejected explanations. |
| S-004 | V2 | Its section 1 explains the ordering mechanism; the current tag stop is explicit (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:71`). |
| S-005 | V1 | Its decision tables place citations beside claims instead of clustering them elsewhere (V1 sections 5-6). |
| S-006 | HYBRID V1+V3: flip table and retry risks | V1 section 12 exposes choices; V3 section 12 adds recovery consequences. |
| C-001 | HYBRID V2+V3: explicit input and full saved identity | Preserve standalone tag selection, pass a frozen commit when nested; today's scan already requires a fixed source (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:57`). |
| C-002 | V1 | Reuse prep's development-ancestry check, not another default-branch test (`scripts/release_prep.py:358-363`). |
| C-003 | HYBRID V1+V3: stop on mismatch | An untagged candidate must identify the requested version, matching the existing install requirement (`src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:95`). |
| C-004 | V1 | Parameterize both nested choices locally; prep already owns pull-request invocation (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:16,27`). |
| C-005 | HYBRID V1+V2: small interface and explicit commit | Pass output plus frozen identity, read public results; do not parse private evidence (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:13`). |
| C-006 | NONE | No proposal proves protected files unchanged; the notes check is only a token check (`scripts/release_prep.py:575-583`). |
| C-007 | HYBRID V1+V3: two commits, extra fix only when needed | Keep one prep pull request; script changes still need another real run (`src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:102`). |
| C-008 | V3 | Exact planned paths are safer than staging everything; the approved plan already gates writing (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:165-171`). |
| C-009 | V1 | Update the handoff wording, not the testing gate; testing already binds release to its exact head (`src/superclaude/skills/sc-release-testing-protocol/refs/run.md:64-75`). |
| C-010 | V1 | Keep the unrelated-change refusal and explicit recovery boundary (`scripts/release_prep.py:350-357`). |
| C-011 | V1 | Keep eight metadata checks instead of adding a private manifest validator (`scripts/release_prep.py:586-595`). |
| C-012 | V1 | Keep the existing clean-environment smoke rather than a duplicate full matrix (`src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:95,102`). |
| C-013 | HYBRID V2+V3: testing owner and optional tagged verification | Final proof belongs to the exact tested head; later verification need not become another full pass (`src/superclaude/skills/sc-release-testing-protocol/refs/run.md:64-75`). |
| C-014 | V1 | Its detailed move plan preserves literal markers required by the wiring check (`src/superclaude/cli/eval/suites/post_release_command_contract.yaml:89`). |
| C-015 | V1 | Its specific assertion edits are more actionable than V3's file list; current tag pins are explicit (`tests/skills/test_post_release_base_branch.py:123-137`). |
| C-016 | V2 | It acknowledges reversing the no-untagged rule; the current test explicitly names that rule (`tests/skills/test_post_release_base_branch.py:123-137`). |
| C-017 | HYBRID V2+V3: no routine docs run after publication | Move the call before submission, where prep already opens its one pull request (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:27`). |
| C-018 | V1 | Fold into item 6 so later item references remain valid (`docs/developer-guide/release-procedure.md:67-75`). |
| C-019 | V3 | Use the recorded scan commit, not a newer tag that can skip unexamined changes (`src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md:61-62`). |
| C-020 | HYBRID V1+V3: small anchor fields and actual install identity | Add identity to today's version/tag record, omit hashes and path permissions (`src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json:4-8`). |
| C-021 | HYBRID V2+V3: standalone repair, no required follow-up | Keep the command, remove timing as a prerequisite rather than scheduling another normal pass (current stop: `src/superclaude/skills/sc-post-release-protocol/SKILL.md:71`). |
| C-022 | HYBRID V1+V3: justified gaps allowed, red is not complete | Honest failure is reportable but never a completed install (`src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:106-108`). |
| C-023 | V3 | Its retry table addresses interruption without relabeling old proof; existing refusal needs explicit recovery (`scripts/release_prep.py:350-357`). |
| C-024 | V1 | Its section 5 names a stop and budgets its lines; prep already requires a defined stop shape (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:32`). |
| C-025 | V3 | Direct skill invocation with an explicit trigger update resolves today's command-only restriction (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:30-37`). |
| X-001 | V1 | Leave the script unchanged for this narrow move; its eight checks remain useful (`scripts/release_prep.py:586-595`). |
| X-002 | V1 | A smoke retains immediate feedback without moving the release matrix into prep (`src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:95`). |
| X-003 | V2 | Keeping the missing-tag stop only for the default tagged route preserves compatibility (current route: `src/superclaude/skills/sc-post-release-protocol/SKILL.md:69-71`). |
| X-004 | HYBRID V2+V3: completion, optional repair | Routine documentation belongs before testing, not a second normal handoff (`src/superclaude/skills/sc-release-testing-protocol/refs/run.md:74-75`). |
| X-005 | V1 | Parameterizing pull-request submission too requires updating its existing fixed invocation (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:27`). |
| X-006 | HYBRID V1+V3: stop on mismatch | Do not document the wrong version under the requested label (`src/superclaude/skills/sc-post-release-protocol/refs/workstream-playbook.md:95`). |
| X-007 | HYBRID V1+V2: no script expansion | Both respect the seed's minimal-scope boundary better than my validator (`seed-brief.md:31-34`). |
| A-001 | NONE | Every proposal needs explicit authorization conditions; real-target confirmation still applies (`src/superclaude/skills/sc-post-release-protocol/SKILL.md:347`). |
| A-002 | NONE | Every proposal needs a resolved-copy capability check; source and local copies are separate (`CLAUDE.md:112-120`). |
| A-003 | NONE | None establishes nested tool permissions; prep's allowed list omits agent spawning (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:4`). |
| A-004 | NONE | None supplies byte comparison of protected paths; passing the notes check proves only no placeholder tokens (`scripts/release_prep.py:575-583`). |

