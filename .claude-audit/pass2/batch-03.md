# Batch 03 Audit (Pass 2)

**Status**: Complete
**Files audited**: 25 / 25 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 03

Shared search notes, used by every profile below:

- **"Live-tree grep"** means the Grep tool on the repository root with glob `{src,tests,docs,scripts,plugins,skills,agents,.github}/**` and the pattern named in the profile.
- **"CI grep"** means one combined pattern (`orchestrator-mode-review|peer-coordinator|prd-spec-flag|spec-panel-review-loop|surgical-remediation|migration-skill|git-standards-protocols|contributor-knowledge-base|RELEASE-GUIDE|docs/mcp|WORKFLOW_METRICS_SCHEMA|docs/designs|docs/generated`) run separately on `.github/`, `Makefile`, `pyproject.toml` and `.pre-commit-config.yaml`. It returned 0 matches in the first three and 1 match in `.pre-commit-config.yaml` (line 164, `migration-skill`).
- `package.json`, compose files and Dockerfiles were not searched.
- `.dev/` was not searched, as the shared context instructs.
- Several long files were read in part only; each profile says how much.

## Profiles

### `docs/designs/orchestrator-mode-review-1.md`

| Field | Value |
|-------|-------|
| **What it does** | Record of the first independent review (verdict FAIL, 3 blocking findings B1 to B3, 11 minor notes) of the Phase 1 `/sc:sweep` design, dated 2026-11-08. |
| **Nature** | one-time artifact (review record), doc |
| **References** | Live-tree grep `orchestrator-mode-review`: `docs/designs/orchestrator-mode.md:833` (names it as a source of the deviations), `docs/designs/orchestrator-mode.md:1028` (fix-cycle log), `docs/designs/orchestrator-mode-review-2.md:3` (input of review 2), plus the range shorthand at `docs/designs/orchestrator-mode.md:9`. No hit in `src/`, `tests/`, `scripts/`, `plugins/`. |
| **CI/CD usage** | None. CI grep: 0 matches for `orchestrator-mode-review`. |
| **Superseded by / duplicates** | No superseding file found. Reviews 2 and 3 are later rounds, not replacements. The design itself is marked "Historical document" at `docs/designs/orchestrator-mode.md:3` and points to `docs/user-guide/orchestrator-mode.md`. |
| **Risk notes** | Removing it leaves three path citations in the kept design pointing at nothing. No runtime, test or CI impact. |
| **Recommendation** | KEEP — VERIFIED OK — it is a cited source of a kept historical design, and its findings are how that design explains its deviations section. |
| **Verification notes** | Read lines 1-60 of the file (not the rest). Read `orchestrator-mode.md:1-30`. Confirmed the cited SPEC file `.dev/brainstorms/20261108-024258-orchestrator-mode-phase1/merged-requirements.md` exists (Glob). Confirmed `src/superclaude/cli/sweep/` now exists (14 modules), so the design was built. Live-tree grep and CI grep as above. |

### `docs/designs/orchestrator-mode-review-2.md`

| Field | Value |
|-------|-------|
| **What it does** | Record of the second independent review (FAIL, findings R2-B1 to R2-B3) of the same design after fix cycle 1, with evidence tables against the ccsession source. |
| **Nature** | one-time artifact (review record), doc |
| **References** | Live-tree grep `orchestrator-mode-review`: `docs/designs/orchestrator-mode.md:1038` (fix-cycle 2 log names it), `docs/designs/orchestrator-mode-review-3.md:3` (input of review 3), and the range at `orchestrator-mode.md:9`. No hit in `src/`, `tests/`, `scripts/`, `plugins/`. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks two path citations in kept files. No runtime or test impact. |
| **Recommendation** | KEEP — VERIFIED OK — cited by the kept historical design and by review 3. |
| **Verification notes** | Read lines 1-50 (not the rest). Checked the referrers above with the live-tree grep. Checked CI grep. Its line-number citations into `src/superclaude/skills/ccsession-tag/ccsession` were not re-verified; they are dated 2026-11-08 and have probably drifted. |

### `docs/designs/orchestrator-mode-review-3.md`

| Field | Value |
|-------|-------|
| **What it does** | Record of the third review (FAIL, findings R3-B1 to R3-B3) of the same design after fix cycle 2. The design carries these three findings forward as its first fix tasks. |
| **Nature** | one-time artifact (review record), doc |
| **References** | Only the shorthand "`orchestrator-mode-review-1.md` to `-3.md`" at `docs/designs/orchestrator-mode.md:9`. The same paragraph lists R3-B1 to R3-B3 by id at lines 11-13. No full-path citation anywhere (live-tree grep `orchestrator-mode-review`). |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | No superseding file found. `orchestrator-mode.md:9` says its three findings were closed by review gates in the task package. |
| **Risk notes** | Removing it leaves the R3 ids in the design with no source text. No runtime or test impact. |
| **Recommendation** | KEEP — VERIFIED OK — it is the source of the R3 findings the kept design still names; the three reviews should be kept or archived together with the design, never separately. |
| **Verification notes** | Read lines 1-50 (not the rest). Confirmed the R3 ids appear at `orchestrator-mode.md:11-13`. Live-tree grep and CI grep as above. |

### `docs/designs/peer-coordinator-checks.md`

| Field | Value |
|-------|-------|
| **What it does** | Index of five evidence records for issue 1091 (how one project's coordinator session may ask another's). It also holds a scan of existing rule text, the regression results, and the rule for how later rule changes must cite these records. |
| **Nature** | doc (evidence index), one-time artifact of issue 1091 |
| **References** | Live-tree grep `peer-coordinator`: the "Index" field at line 11 of each of the five records (`peer-coordinator-discovery-check.md:11`, `-hook-feasibility-check.md:11`, `-permission-modes-check.md:11`, `-real-prompt-check.md:11`, `-reply-wakeup-check.md:11`). No hit in `tests/`, `scripts/`, `plugins/`. One `src/` hit names a sibling record, not this index: `src/superclaude/cli/coord_standing/evidence.py:11`. |
| **CI/CD usage** | None. CI grep: 0 matches. The file itself says `tests/docs/test_retired_docs_absent.py` reads it; that test scans every `docs/**/*.md` for links to retired files (`tests/docs/test_retired_docs_absent.py:41-42`), so it reads this file but does not depend on it. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Its section "How to cite a record" (line 218) is the stated interface for later rule work on the peer-question rule (WC-18). Removing it removes the gate table that says which behaviours may not yet be written into the rules. No runtime impact. |
| **Recommendation** | KEEP — VERIFIED OK — the Pass 1 doubt ("four still inconclusive") is correct but is the recorded final state: the owner ruling at line 242 closes the work with the evidence as it stands. |
| **Verification notes** | Read the whole file (243 lines). Confirmed `src/superclaude/core/WORKER-CONTRACT.md` still holds the scanned phrases (grep `WC-18|reasonable wait|fixes no discovery command`: 9 matches). Live-tree grep and CI grep as above. Not checked: the cited `.dev/tasks/done/TASK-WF-designSpec-20261211-130756/artifacts/regression-gate.md`, and whether the scan's line numbers (for example `WORKER-CONTRACT.md:391`) still match. |

### `docs/designs/peer-coordinator-hook-feasibility-check.md`

| Field | Value |
|-------|-------|
| **What it does** | Dated record (2026-12-11, status inconclusive) of a paper study: could a hook force a message between coordinator sessions to be read-only, and what would it cost. |
| **Nature** | doc (evidence record), one-time artifact of issue 1091 |
| **References** | `docs/designs/peer-coordinator-checks.md:12` and `:22` (live-tree grep `peer-coordinator`). No hit in `src/`, `tests/`, `scripts/`, `plugins/`. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | No superseding file found. It has a single record (PCC-H-R1). |
| **Risk notes** | Removing it breaks two index rows in the kept index. No runtime or test impact. |
| **Recommendation** | KEEP — VERIFIED OK — part of an evidence set that the index declares as the basis for later rule work; "inconclusive" is its recorded final status. |
| **Verification notes** | Read lines 1-28 (header, question, start of the record; not the findings). Confirmed the index row and the Index back-link. Live-tree grep and CI grep as above. |

### `docs/designs/peer-coordinator-permission-modes-check.md`

| Field | Value |
|-------|-------|
| **What it does** | Dated record (three records, latest PCC-M-R3, status inconclusive) of how an incoming message between sessions is held, approved or expired under different permission modes. |
| **Nature** | doc (evidence record), one-time artifact of issue 1091 |
| **References** | `docs/designs/peer-coordinator-checks.md:11`, `:21`, `:39` (live-tree grep `peer-coordinator`). No hit in `src/`, `tests/`, `scripts/`, `plugins/`. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks three index rows. No runtime or test impact. |
| **Recommendation** | KEEP — VERIFIED OK — same evidence set as above. |
| **Verification notes** | Read lines 1-22 (not the records). Confirmed the header fields match the index row (PCC-M-R3, inconclusive). Live-tree grep and CI grep as above. |

### `docs/designs/peer-coordinator-real-prompt-check.md`

| Field | Value |
|-------|-------|
| **What it does** | Dated record (status answered) confirming that the installed worker contract holds the peer-question rule and showing the coordinator launch prompt rendered by hand. |
| **Nature** | doc (evidence record), one-time artifact of issue 1091 |
| **References** | `docs/designs/peer-coordinator-checks.md:13` and `:23` (live-tree grep `peer-coordinator`). No hit in `src/`, `tests/`, `scripts/`, `plugins/`. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | It is the only record of the set whose requirement is "met"; removing it breaks two index rows. No runtime or test impact. |
| **Recommendation** | KEEP — VERIFIED OK — same evidence set. |
| **Verification notes** | Read lines 1-22 (not the findings). Confirmed its header matches the index row (PCC-R-R1, answered). Live-tree grep and CI grep as above. |

### `docs/designs/peer-coordinator-reply-wakeup-check.md`

| Field | Value |
|-------|-------|
| **What it does** | Dated record (three records, latest PCC-W-R3, status inconclusive) of whether a reply wakes a coordinator session that is waiting. |
| **Nature** | doc (evidence record), one-time artifact of issue 1091 |
| **References** | `docs/designs/peer-coordinator-checks.md:10`, `:20`, `:36` (live-tree grep `peer-coordinator`). No hit in `src/`, `tests/`, `scripts/`, `plugins/`. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | Removing it breaks three index rows and the gate for "a fixed wait" and "a wake-up guarantee". No runtime or test impact. |
| **Recommendation** | KEEP — VERIFIED OK — same evidence set. |
| **Verification notes** | Read lines 1-22 (not the records). Confirmed its header matches the index row (PCC-W-R3, inconclusive). Live-tree grep and CI grep as above. |

### `docs/designs/prd-spec-flag.md`

| Field | Value |
|-------|-------|
| **What it does** | Design, dated 2026-06-04, for a `--spec FILE` option on a `superclaude prd run` command, with line-level citations into a `prd` CLI package. |
| **Nature** | doc (design record) |
| **References** | One inbound mention: `docs/designs/sc-issue-command.md:452`, which uses it only as an example that the `docs/designs/` folder exists. Live-tree grep `prd-spec-flag`: no other hit outside the file itself. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | No superseding file found. The thing it designs is gone and no replacement design was found. |
| **Risk notes** | A reader would take line 3 ("Phase 1 implementation") and line 5 ("Source of truth: `src/superclaude/cli/prd/`") as current. Removing the file needs one edit at `sc-issue-command.md:452`. |
| **Recommendation** | FLAG — STALE and BROKEN REFS — the doc describes a CLI that does not exist. A developer should either add a "Historical: the `prd` CLI was removed" banner or delete it and reword `docs/designs/sc-issue-command.md:452`; the release note or commit that removed `superclaude prd` would settle which. |
| **Verification notes** | Read lines 1-60 (not the rest). False claims found: (1) `src/superclaude/cli/prd/` does not exist (Glob `src/superclaude/cli/prd*`: 0 files); (2) no `prd` command is registered, since `src/superclaude/cli/main.py:570-631` registers 16 groups and none is `prd`; (3) grep `spec_files|_bind_specs|"--spec"|prd run` in `src/` gives 11 matches in 7 unrelated files, none under a `prd` package. Not checked: whether the branch `feature/prd-spec-flag` ever merged. |

### `docs/designs/spec-panel-review-loop.md`

| Field | Value |
|-------|-------|
| **What it does** | Design, dated 2026-11-07, for issue 346: adds a "Review Loop" section and a `--re-review`/`--baseline` option pair to the `/sc:spec-panel` command so document review loops stop and narrow. |
| **Nature** | doc (design record of a shipped change) |
| **References** | No inbound link from a live doc (live-tree grep `spec-panel-review-loop`: only its own line 120). Mentioned as stale by release-test records: `docs/testing/v6.4.1/post-release-report.md:105`, `docs/testing/master-51f0c9a1/post-release-report.md:139`, `docs/testing/v6.4.0/post-release-manifest.json:2914`. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | The shipped text is the current source: `src/superclaude/commands/spec-panel.md:256` (`## Review Loop`) and `:22` (the Usage line with `--re-review <prior-findings-file> --baseline <saved-copy>`). |
| **Risk notes** | Line 3 says "Design only (nothing implemented)", which is false. No runtime or test impact from the doc itself. |
| **Recommendation** | FLAG — STALE and BROKEN REFS — the design shipped but its status line says nothing was built, and it names two files that no longer exist. A developer should replace line 3 with a "Historical: shipped, see `src/superclaude/commands/spec-panel.md`" banner (the form `docs/designs/orchestrator-mode.md:3` uses). Three release-test reports have raised this without a decision. |
| **Verification notes** | Read lines 1-50 (not the rest). Verified shipped: `## Review Loop` at `spec-panel.md:256`, the two options at `spec-panel.md:22`, and the test it planned exists (`tests/skills/test_spec_panel_review_loop.py`). False or broken: `docs/guides/prd-skill-release-guide.md` and `docs/guides/tdd-skill-release-guide.md` (lines 39, 85, 119) do not exist; `docs/guides/` holds 4 files, neither of them these. Not re-checked: the fix-cycle number (the v6.4.1 report says the doc still says 2). |

### `docs/designs/surgical-remediation.md`

| Field | Value |
|-------|-------|
| **What it does** | Design, dated 2026-11-17, for repairing a reviewed plan in place (fixing only the blocking findings) instead of regenerating the whole plan, owned by the `/sc:workflow` skill. |
| **Nature** | doc (design record of a shipped change) |
| **References** | No inbound link from a live doc (live-tree grep `surgical-remediation`: 0 hits outside release-test records). Mentioned as stale at `docs/testing/v6.4.1/post-release-report.md:105` and `docs/testing/master-51f0c9a1/post-release-report.md:139`. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | The current rule lives in `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`; the doc itself says so at line 49 ("Changed by issue 1319 ... current rule in `refs/remediation.md` section 1"). |
| **Risk notes** | Line 5 still says "proposed design (planning only, no code)". Lines 83, 140 and 159 state "2 fix cycles" as the escalation point, while line 49 says the rule was changed. A reader gets two answers from one file. |
| **Recommendation** | FLAG — STALE — the design shipped and was then changed by issue 1319, but only one line was updated. A developer should put a "Historical: shipped, current rule in the sc-workflow-protocol skill's `refs/remediation.md`" banner at the top; no content needs moving. |
| **Verification notes** | Read lines 1-50 and grepped the file for `fix cycles|Changed by issue|superseded|Status:` (11 hits). Verified shipped: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` and `scripts/remediate.py` both exist (Glob). Not checked: the cited `src/superclaude/rules/prompts/document_review_loop_prompts.md`, and whether the four packages named at line 18 are still in `.dev/tasks/to-do/`. |

### `docs/dev/migration-skill.md`

| Field | Value |
|-------|-------|
| **What it does** | Contributor note for the period when the `sc-bare-review` skill was being rewritten as a thin wrapper over `superclaude swarm run`: edit the source copy, sync, and a dedicated pre-commit check keeps the two copies equal. |
| **Nature** | doc (migration note for a finished migration) |
| **References** | `.pre-commit-config.yaml:164` (comment "See docs/dev/migration-skill.md" above the hook `verify-bare-review-mirror-matches-src`), `docs/swarm/release-notes-v1.md:333` and `:353` (markdown links). Live-tree grep `migration-skill`: the other hits are release-test records (`docs/testing/v5.0.0/post-release-manifest.json:1197`, `post-release-report.md:116`). |
| **CI/CD usage** | Indirect. The pre-commit hook at `.pre-commit-config.yaml:167-172` runs `scripts/precommit_verify_bare_review_sync.sh` (exists) and names this doc in a comment only. Nothing executes or parses the doc. |
| **Superseded by / duplicates** | Partly duplicated by `docs/dev/sync-discipline.md` (exists), which the doc itself calls the broader rule. The skill's own text states the end state: `src/superclaude/skills/sc-bare-review/SKILL.md:10` ("legacy bundled scripts retired"). |
| **Risk notes** | Deleting it breaks two markdown links in `docs/swarm/release-notes-v1.md` and one comment in `.pre-commit-config.yaml`. Keeping it as written tells contributors a migration is still under way. |
| **Recommendation** | FLAG — STALE and BROKEN REFS — the migration is over but the doc speaks in the present tense about legacy shell scripts that are gone. A developer should rewrite the status block to "migration complete; the hook stays as a parity check", or retire the doc together with the hook and fix the three referrers. Whether the narrowed hook is still wanted, now that `make verify-sync` covers the skill, settles it. |
| **Verification notes** | Read the whole file (125 lines). False claims: line 38 says `src/superclaude/skills/sc-bare-review/scripts/*.sh` is the "source-of-truth here until MIG-003 deletes them", but Glob `src/superclaude/skills/sc-bare-review/**` returns 2 files (`SKILL.md`, `refs/templates/bare-review-output.md`) and no `scripts/`; lines 96-110 describe that deletion as future. True claims: both pre-commit scripts exist, `docs/dev/sync-discipline.md` exists, `src/superclaude/cli/swarm/` exists (15 modules), and the hook id and trigger match `.pre-commit-config.yaml:167-172`. Not checked: `.dev/releases/Current/MultiModelSwarm/tasklist/phase-8-tasklist.md` (line 124). |

### `docs/developer-guide/git-standards-protocols.md`

| Field | Value |
|-------|-------|
| **What it does** | A 890-line git workflow standard written for a different project ("GFxAI": release-scoped feature branches, golden-path test tiers, backend and frontend code owners). One line (595) was later pointed at IronClaude's release procedure. |
| **Nature** | doc (imported from another project) |
| **References** | `docs/developer-guide/README.md:76` ("imported from another project and not IronClaude's process; do not follow it") and `docs/developer-guide/documentation-index.md:46` ("imported, not IronClaude's process"). Live-tree grep `git-standards-protocols`: the rest are release-test records that list it as an open item since v5.0.0 (`docs/testing/v5.0.0/post-release-manifest.json:1193`, `docs/testing/v6.0.0/post-release-report.md:176`, `docs/testing/master-51f0c9a1/post-release-report.md:141`). No hit in `src/`, `tests/`, `scripts/`, `plugins/`. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | IronClaude's real process is in the root `CLAUDE.md` ("Git Workflow") and `docs/developer-guide/release-procedure.md`, which line 595 links. The doc's own header says it "consolidates development-workflow.md", a file of the other project. |
| **Risk notes** | Its branch model contradicts this repository's (`master`, `integration`, `feature/*`). The two index entries already warn readers off. Deleting it needs those two entries removed. |
| **Recommendation** | FLAG — STALE and BROKEN REFS — it documents another project's process, both indexes say not to follow it, and six of its link targets do not exist. Recommended action: delete it and remove `docs/developer-guide/README.md:76` and `documentation-index.md:46`. I did not mark it DELETE because no single successor file covers the same sections and three release reports have left it as an owner decision. |
| **Verification notes** | Read lines 1-137 and grepped the headings and all relative links. Broken targets (Glob `docs/**/{10_development_process,11_testing_qa,12_deployment_ops,development-methodology,testing-strategy,cicd-pipeline}.md`: 0 files): `../10_development_process.md` (line 52), `../11_testing_qa.md` (877), `../12_deployment_ops.md` (878), `development-methodology.md` (277), `testing-strategy.md` (281), `cicd-pipeline.md` (881). False for this repo: frontmatter id `GFXAI-GIT-STANDARDS-PROTOCOLS` (line 2), status "To Do" (line 6), "GFxAI uses a monorepo architecture" (line 96). The one valid link is `release-procedure.md` (line 595). |

### `docs/generated/contributor-knowledge-base/README.md`

| Field | Value |
|-------|-------|
| **What it does** | Index page of a generated set of contributor orientation pages; lists four of the six other pages and a suggested reading order. |
| **Nature** | doc (generated snapshot) |
| **References** | None from outside the folder. Live-tree grep `contributor-knowledge-base`: hits only inside the bundle (`architecture-guide.md:11`, `visual-architecture-summary.md:11`, `:452`), plus `tests/docs/test_retired_docs_absent.py:27`, which names an already-deleted sibling (`commands-skills-cross-reference.md`), not this file. |
| **CI/CD usage** | None. CI grep: 0 matches for `contributor-knowledge-base` and `docs/generated`. A separate grep for `docs/generated|generated/` in `Makefile`, `pyproject.toml`, `package.json`, `README.md`, `CLAUDE.md`, `scripts/**`, `src/superclaude/cli/**` found 0 matches, so no generator for this bundle was found in the repo. |
| **Superseded by / duplicates** | Line 66 says the bundle "does not replace the existing hand-maintained docs"; the maintained equivalents are the root `CLAUDE.md` and `docs/developer-guide/`. No `_v2` variant found. |
| **Risk notes** | No link, test or tool depends on it. Removing the bundle as a set breaks nothing outside it. Keeping it leaves an orientation set that describes an older repository under the old name. |
| **Recommendation** | FLAG — STALE — the index is incomplete and fronts a snapshot that was never regenerated. Decide for the seven files as one set: regenerate from the current tree or delete the folder. If deleted, adding the seven paths to `_RETIRED` in `tests/docs/test_retired_docs_absent.py` follows the pattern already used for the sibling page. |
| **Verification notes** | Read the whole file (68 lines). False claim: the "Bundle map" (lines 55-62) and the list (lines 9-12) show five files, but the folder holds seven; `cli-api-inventory.md` and `visual-architecture-summary.md` are missing from both. True claims: the four linked pages exist; `src/superclaude/pm_agent/` and `src/superclaude/pytest_plugin.py` are named as in `pyproject.toml`. Calls the project "SuperClaude Framework" (line 27); this repository is the IronClaude fork. |

### `docs/generated/contributor-knowledge-base/architecture-guide.md`

| Field | Value |
|-------|-------|
| **What it does** | Generated page that explains the repository as layers (guidance, source package, runtime code, framework assets, packaging, installed copies) with diagrams. |
| **Nature** | doc (generated snapshot) |
| **References** | `docs/generated/contributor-knowledge-base/README.md:10` and `visual-architecture-summary.md:461` (grep `architecture-guide`). None outside the bundle. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | `docs/developer-guide/technical-architecture.md` is the maintained architecture page named by the root `CLAUDE.md`; overlap not measured. No `_v2` variant found. |
| **Risk notes** | No dependency. The part I read is mostly still true at a high level, so the harm is low; the stale parts are naming and missing subsystems. |
| **Recommendation** | FLAG — STALE — decide with the rest of the bundle (see the README profile); on its own this page is the least wrong of the seven. |
| **Verification notes** | Read lines 1-70 only (not the rest). True claims: `src/superclaude/` is the source of truth and `.claude/` holds development copies (matches the root `CLAUDE.md`); `src/superclaude/mcp/` and `src/superclaude/modes/` exist (Glob); `pm_agent/` and `execution/` exist. Stale: names the repository `SuperClaude_Framework` (line 3). Lines 71 onward not verified. |

### `docs/generated/contributor-knowledge-base/cli-api-inventory.md`

| Field | Value |
|-------|-------|
| **What it does** | Generated inventory of the Python code under `src/superclaude/cli/` "as it exists in this repository on 2026-03-09": commands, modules and two subpackages. |
| **Nature** | doc (generated, dated snapshot) |
| **References** | `docs/generated/contributor-knowledge-base/visual-architecture-summary.md:464` only (grep `cli-api-inventory`). `docs/testing/v5.0.0/post-release-manifest.json:1201` lists it as "understates update". Not linked from the bundle README. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | No superseding file found. `superclaude --help` and `src/superclaude/cli/main.py` are the live source. |
| **Risk notes** | A contributor using it to find where a command lives would miss most of the CLI. No runtime, test or CI dependency. |
| **Recommendation** | FLAG — STALE — an inventory that omits 15 of 17 subpackages and all 16 registered command groups is wrong as an inventory. Regenerate or delete with the bundle. |
| **Verification notes** | Read lines 1-70 and grepped its headings. False by omission: the directory map (lines 22-35) shows 8 top-level modules and 2 subpackages (`audit/`, `pipeline/`), while the tree has 25 top-level modules and 17 subpackages (Glob `src/superclaude/cli/*.py` and `src/superclaude/cli/*/__init__.py`); it has no section for the 16 groups registered at `src/superclaude/cli/main.py:570-631` (`eval`, `swarm`, `reflect`, `sweep`, `asks`, `engine`, `review` and others). Still true: the six top-level commands of lines 49-54 exist (`main.py:55`, `331`, `367`, `487`, `520`, `563`), and `install_mcp.py` exists. |

### `docs/generated/contributor-knowledge-base/components-guide.md`

| Field | Value |
|-------|-------|
| **What it does** | Generated page that lists the main parts of the package (CLI, pytest plugin, PM agent, execution helpers, commands, skills, agents) and what each is for. |
| **Nature** | doc (generated snapshot) |
| **References** | `docs/generated/contributor-knowledge-base/README.md:11` and `visual-architecture-summary.md:462` (grep `components-guide`). None outside the bundle. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | Overlaps the "Project Structure" section of the root `CLAUDE.md` and `docs/developer-guide/technical-architecture.md`; overlap not measured. No `_v2` variant found. |
| **Risk notes** | No dependency. It names only two CLI subpackages as "important", which misleads by omission. |
| **Recommendation** | FLAG — STALE — same snapshot problem as the CLI inventory; decide with the bundle. |
| **Verification notes** | Read lines 1-70 only (not the rest). True: the seven paths in the component map (lines 8-16) exist; the top-level commands listed at lines 26-32 exist in `main.py`. Stale by omission: "Important CLI subpackages" names only `pipeline/` and `audit/` out of 17. Lines 71 onward not verified. |

### `docs/generated/contributor-knowledge-base/contributor-workflow.md`

| Field | Value |
|-------|-------|
| **What it does** | Generated page listing everyday contributor commands (setup, tests, lint, sync, plugin build) and the order of sources to trust. |
| **Nature** | doc (generated snapshot) |
| **References** | `docs/generated/contributor-knowledge-base/README.md:12` and `visual-architecture-summary.md:463` (grep `contributor-workflow`). None outside the bundle. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | Duplicates the "Development Workflow" section of the root `CLAUDE.md`, which is maintained. No `_v2` variant found. |
| **Risk notes** | A contributor following it runs a command that does not exist. No runtime, test or CI dependency. |
| **Recommendation** | FLAG — STALE and BROKEN REFS — it gives a setup command the Makefile does not have, and the maintained `CLAUDE.md` already covers the same ground. Decide with the bundle; if the bundle is kept, this page is the first to fix. |
| **Verification notes** | Read lines 1-70 only (not the rest). False: `make dev` (line 32) is not a Makefile target; grep `^(dev|verify|doctor|build-plugin|sync-plugin-repo|sync-dev|verify-sync|install|test|lint|format)\s*:` on `Makefile` matched every name except `dev` (the real target is `install`, `Makefile:6`). True: `make verify`, `lint`, `format`, `doctor`, `sync-dev`, `verify-sync`, `build-plugin`, `sync-plugin-repo` exist; `plugins/superclaude/manifest/` is missing (Glob: 0 files), as line 63 says. Partly checked: `uv run pytest tests/pm_agent/ -v` (lines 22, 40): Glob `tests/pm_agent/*.py` found 0 files; subfolders were not searched. |

### `docs/generated/contributor-knowledge-base/repository-overview.md`

| Field | Value |
|-------|-------|
| **What it does** | Generated overview of what the repository is, its top-level folders and why each matters. |
| **Nature** | doc (generated snapshot) |
| **References** | `docs/generated/contributor-knowledge-base/README.md:9` and `visual-architecture-summary.md:460` (grep `repository-overview`). None outside the bundle. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | The root `README.md` and `CLAUDE.md` cover the same ground and are maintained. No `_v2` variant found. |
| **Risk notes** | States a package version two major versions old as a fact read from `pyproject.toml`. No runtime, test or CI dependency. |
| **Recommendation** | FLAG — STALE — the Pass 1 note is confirmed: the version it quotes is wrong. Decide with the bundle. |
| **Verification notes** | Read lines 1-70 only (not the rest). False: "version: `4.2.0`" (line 17), while `pyproject.toml:7` says `version = "6.5.0"`. True: package name `superclaude` (`pyproject.toml:6`); `cli/`, `pm_agent/`, `execution/`, `commands/`, `skills/`, `agents/` exist under `src/superclaude/`. Stale naming: the layout block is headed `SuperClaude_Framework/` (line 23). Not checked: `.vendor/` (hidden path, out of scope). |

### `docs/generated/contributor-knowledge-base/visual-architecture-summary.md`

| Field | Value |
|-------|-------|
| **What it does** | Generated page of diagrams mapping the repository: entry points, components, CLI subsystems, command-to-skill relationships and where to make a change. |
| **Nature** | doc (generated snapshot) |
| **References** | None found. Live-tree grep `visual-architecture-summary`: 0 hits; the bundle README does not link it. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | Overlaps `architecture-guide.md` in the same folder (both open with the same layered diagram); overlap not measured. No `_v2` variant found. |
| **Risk notes** | Nothing links to it, so removal breaks nothing. Its own line 15 warns that two make targets in its diagrams are broken. |
| **Recommendation** | FLAG — STALE — an unlinked diagram page of an older tree; decide with the bundle. It is the only page that links `cli-api-inventory.md`, so the two go together. |
| **Verification notes** | Read lines 1-60 only, of about 470 (not the diagrams after that). True: `superclaude.cli.main:main` and `superclaude.pytest_plugin` are the entry points it names; `core/`, `mcp/`, `modes/`, `hooks/`, `scripts/` exist under `src/superclaude/` per the shared context and Glob; `plugins/superclaude/manifest/` is missing, as line 15 says. Stale: calls the repository `SuperClaude_Framework` (line 3). Not verified: the "Task-surface deprecation map" and the command-to-skill diagrams. |

### `docs/guides/RELEASE-GUIDE-INSTRUCTIONS.md`

| Field | Value |
|-------|-------|
| **What it does** | Authoring rules for "release guides": when to write one, the file name to use, and the 13 sections each must have. |
| **Nature** | doc (authoring instructions) |
| **References** | None from a live doc, source or test. Live-tree grep `RELEASE-GUIDE-(INSTRUCTIONS|TEMPLATE)|release-guide\.md`: only its own lines and release-test records (`docs/testing/master-51f0c9a1/post-release-manifest.json:2518`, `post-release-report.md:72`). |
| **CI/CD usage** | None. CI grep: 0 matches for `RELEASE-GUIDE`. |
| **Superseded by / duplicates** | No superseding file found. No skill or command was found that writes release guides from it (0 hits in `src/`). |
| **Risk notes** | No dependency. It contradicts itself, so a writer cannot follow it as written. |
| **Recommendation** | FLAG — STALE — the naming rule and its own examples disagree, and no file in the folder follows the rule. A developer should either fix lines 25-32 to the naming actually in use (`<name>-guide.md`) or remove this file and the template together. Whether anyone still writes these guides settles it. |
| **Verification notes** | Read lines 1-60 (not the rest). Contradiction: line 26 prescribes `docs/guides/[component-name]-release-guide.md`, but the two "existing guide" examples at lines 31-32 are `reflect-cli-tools-guide.md` and `suites-guide.md`. Glob `docs/guides/*` returns 4 files: these two, the instructions and the template; no `*-release-guide.md` exists. True: both example guides exist, and the template it names at line 34 exists. Not checked: whether the two existing guides have the 13 required sections. |

### `docs/guides/RELEASE-GUIDE-TEMPLATE.md`

| Field | Value |
|-------|-------|
| **What it does** | Fill-in-the-blanks skeleton for a release guide: frontmatter and 13 numbered sections with bracketed placeholders. |
| **Nature** | doc (template) |
| **References** | `docs/guides/RELEASE-GUIDE-INSTRUCTIONS.md:34` only (same grep as above). No hit in `src/`, `tests/`, `scripts/`, `plugins/`. |
| **CI/CD usage** | None. CI grep: 0 matches. Not under `src/superclaude/templates/`, so `superclaude install` does not copy it. |
| **Superseded by / duplicates** | No superseding file found. |
| **Risk notes** | No dependency. Its only referrer is itself unreferenced. |
| **Recommendation** | FLAG — STALE — it stands or falls with the instructions file; take the same decision for both. If kept, no change is needed in the template itself. |
| **Verification notes** | Read lines 1-40 (not the rest). Confirmed it is a pure placeholder file (bracketed fields from line 2 on). Confirmed the single referrer. Confirmed no generated guide carries its frontmatter keys by file name (Glob `docs/guides/*`); the content of the two existing guides was not compared with the template. |

### `docs/mcp/mcp-integration-policy.md`

| Field | Value |
|-------|-------|
| **What it does** | Policy page listing each MCP server (external tool server Claude Code can call) the framework knows, what it is for, how it is installed and when to use it. |
| **Nature** | doc (policy/reference) |
| **References** | None found by file name. Live-tree grep `mcp-integration-policy|mcp-optional-design|docs/mcp/`: only release-test scan lists (`docs/testing/v5.0.0/post-release-report.md:54`, `docs/testing/v6.0.0/post-release-manifest.json:1736`), which show the folder was reviewed in those releases. |
| **CI/CD usage** | None. CI grep: 0 matches for `docs/mcp`. |
| **Superseded by / duplicates** | Possible overlap with `docs/reference/mcp-server-guide.md` and `docs/user-guide/mcp-installation.md` (both exist); the content was not compared, so no duplicate is claimed. |
| **Risk notes** | Unlinked, so removal breaks no link. The content is current, so removal would lose a maintained page. |
| **Recommendation** | KEEP — VERIFIED OK — the Pass 1 doubt (no inbound links) is true but the content checks out against the code. Suggested follow-up for Pass 3: compare it with `docs/reference/mcp-server-guide.md` for duplication, and link it from a docs index. |
| **Verification notes** | Read lines 1-90 (not the rest). Claims verified true: pinned codegraph version 1.6.2 (`src/superclaude/cli/install_codegraph.py:26`); `superclaude mcp --servers <name>` (`src/superclaude/cli/main.py:312`, `:338`); `src/superclaude/pm_agent/reflexion.py` exists and has `_search_mindbase` (`reflexion.py:172`); linked pages `docs/user-guide/memory-system.md` and `docs/user-guide/codegraph.md` exist. Not verified: that `_search_mindbase` "always returns None", and the 0.7 overlap threshold. |

### `docs/mcp/mcp-optional-design.md`

| Field | Value |
|-------|-------|
| **What it does** | Design note, written partly in Japanese, saying every MCP server except codegraph is optional at run time and listing the built-in tool each one falls back to. |
| **Nature** | doc (design note) |
| **References** | None found by file name (same grep and same release-test scan lists as the policy page). |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | Its install paragraph (line 9) defers to `docs/user-guide/mcp-installation.md` (exists). No `_v2` variant found. |
| **Risk notes** | Unlinked, so removal breaks no link. As written it tells readers that folders exist and that an agent runs at session start, neither of which is true. |
| **Recommendation** | FLAG — STALE and BROKEN REFS — the install paragraph is current but the "PM Agent Without MCPs" part describes folders that do not exist and behaviour the agent definition denies. A developer should cut lines 57-120 or rewrite them against `src/superclaude/agents/pm-agent.md`, and translate the Japanese headings and comments, since every other page in `docs/` is English. |
| **Verification notes** | Read lines 1-90 and grepped the headings and path mentions to the end. False: `docs/patterns/` (lines 66, 72, 79, 85, 108, 114, 272) and `docs/mistakes/` (lines 80, 86, 109, 115) do not exist (Glob `docs/{patterns,mistakes}/*`: 0 files); "PM Agent reads them at session start" (line 53) contradicts `src/superclaude/agents/pm-agent.md:13` ("nothing starts PM Agent or loads its memory at session start"). True: codegraph is a required install phase and other servers are added with `superclaude mcp` (`main.py:331`); `.superclaude/memory/` is the memory location (`pm-agent.md:21`); lines 205-207 already label the config sketch as illustrative. |

### `docs/memory/WORKFLOW_METRICS_SCHEMA.md`

| Field | Value |
|-------|-------|
| **What it does** | Describes the fields of `docs/memory/workflow_metrics.jsonl`, a log of per-task token and time figures from a 2025-10-17 design, and how two analysis scripts would read it. |
| **Nature** | doc (schema of a data file) |
| **References** | `docs/memory/README.md:66` (markdown link) and `:78` (section about it); `docs/memory/last_session.md:56` (records its creation). Live-tree grep `WORKFLOW_METRICS_SCHEMA|workflow_metrics`. No hit in `src/` or `tests/`. |
| **CI/CD usage** | None. CI grep: 0 matches. |
| **Superseded by / duplicates** | No superseding file found. Line 7 points to `docs/user-guide/memory-system.md` (exists) for the separate error-learning flow. |
| **Risk notes** | Removing it breaks the link at `docs/memory/README.md:66` and leaves the tracked data file and two scripts with no field description. |
| **Recommendation** | KEEP — VERIFIED OK — the Pass 1 doubt (nothing writes the file) is stated openly in the doc's own status note at line 7, and everything it names exists. Whether the unused metrics flow as a whole (doc, data file, two scripts) should stay is a Pass 3 question, not a defect of this file. |
| **Verification notes** | Read lines 1-60 (not the rest) and grepped its path mentions to the end. Verified: `docs/memory/workflow_metrics.jsonl` exists (Glob `docs/memory/*`); `scripts/analyze_workflow_metrics.py` and `scripts/ab_test_workflows.py` exist (Glob `scripts/*workflow*`); `docs/user-guide/memory-system.md` exists. Not verified: that the two scripts only read the file, and the claim that one existing record still carries `mindbase_used`. |

## Broken References Found

- [ ] `docs/designs/prd-spec-flag.md:5` -> `src/superclaude/cli/prd/` — named as "Source of truth"; the package does not exist and no `prd` command is registered
- [ ] `docs/designs/spec-panel-review-loop.md:39` -> `docs/guides/prd-skill-release-guide.md` — listed as a file to edit (also lines 85, 119)
- [ ] `docs/designs/spec-panel-review-loop.md:39` -> `docs/guides/tdd-skill-release-guide.md` — listed as a file to edit (also lines 85, 119)
- [ ] `docs/dev/migration-skill.md:38` -> `src/superclaude/skills/sc-bare-review/scripts/*.sh` — described as still in the tree; the skill folder has no `scripts/`
- [ ] `docs/developer-guide/git-standards-protocols.md:52` -> `docs/10_development_process.md` — "Back to" link (also lines 876, 887)
- [ ] `docs/developer-guide/git-standards-protocols.md:877` -> `docs/11_testing_qa.md` — resources list (also line 888)
- [ ] `docs/developer-guide/git-standards-protocols.md:878` -> `docs/12_deployment_ops.md` — resources list (also line 889)
- [ ] `docs/developer-guide/git-standards-protocols.md:277` -> `docs/developer-guide/development-methodology.md` — "see" link (also lines 306, 879, 890)
- [ ] `docs/developer-guide/git-standards-protocols.md:281` -> `docs/developer-guide/testing-strategy.md` — "See also" link (also lines 306, 331, 502, 697, 880, 891)
- [ ] `docs/developer-guide/git-standards-protocols.md:881` -> `docs/developer-guide/cicd-pipeline.md` — resources list (also line 892)
- [ ] `docs/generated/contributor-knowledge-base/contributor-workflow.md:32` -> `make dev` — no such Makefile target (the setup target is `install`)
- [ ] `docs/mcp/mcp-optional-design.md:66` -> `docs/patterns/` — folder does not exist (also lines 72, 79, 85, 108, 114, 272)
- [ ] `docs/mcp/mcp-optional-design.md:80` -> `docs/mistakes/` — folder does not exist (also lines 86, 109, 115)

## Remaining / Not Audited

- (none) — all 25 files have a profile. Limits: most files over 100 lines were read in part (each profile states the lines read); `.dev/` paths cited inside the files were not checked except one; `package.json`, compose files and Dockerfiles were not searched for CI use.

## Summary

- KEEP: 10 | MOVE: 0 | DELETE: 0 | FLAG: 15 | Broken references: 13
