# Consolidated plan: /sc:post-release v6.4.0 (additive; gates all writes)

Tag v6.4.0 = f06c16c61 = HEAD of this worktree (byte-identical, verified `git diff --quiet v6.4.0 HEAD`).
Baseline: docs/testing/master-51f0c9a1/ (anchor 51f0c9a13). Delta = `git diff 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 v6.4.0`.
Output dir: docs/testing/v6.4.0/. Scans: /tmp/pr-640/scan/S1..S5.md. Install run: docs/testing/v6.4.0/c-e2e-transcript.txt (GREEN).

## Measured at the tag (use these, not older numbers)
- 41 installed commands (42 .md minus README), 45 agents, 33 skills (28 `-protocol` folders + ccsession-tag, confidence-check, sc-bare-review, sc-crash-recovery, sc-recommend), 21 hook files, 3 templates dirs entries (`ls`), 3 rules entries, 2 output styles (pragmatic, pragmatic-helper), 15 core md files; 20 CLI groups (new: `engine`). `superclaude --version` = 6.4.0.
- Fresh install: 1 saved copy (settings.json). Upgrade from 6.1.0: 91 saved copies (commands 14, rules 6, output-styles 1, settings.json 2, core files 5, agents 37, skills 0); 92 after a second forced install; 72 remain after the documented clean-up of commands/rules/output-styles. Upgrade from 5.0.0: 110 saved copies (commands 30, rules 6, output-styles 1, settings.json 2, core 8, agents 35); 111 after second install; 75 remain after the documented clean-up. All nine retired agents are removed on upgrade from 6.1.0 except an edited copy (rf-team-lead), which is kept and removable with the printed `rm`. Doctor exits 0 after that (while the edited retired copy is kept: exit 0 for 6.1.0, 1 for 5.0.0 because of the kept edited retired items). Retention: managed value on this host is 90; installer raises a lower value to 90, never lowers 500, leaves non-JSON alone (exit 3).
- Transcript line anchors: scenario 1 starts line 10, scenario 2 line 925, scenario 3 line 1998, scenario 4 line 3146.

## Release-integrity findings (for the report; not for writers)
1. v6.4.0 is NOT an ancestor of origin/integration (default branch, resolved live). Only origin/master holds it. Expected until this PR merges to integration and integration is merged to master.
2. package.json says 4.1.7 (npm wrapper), VERSION says 3.7: carried forward, unchanged.
3. Working tree equals tag; scans read the tree.

## Rules for every writer
- Edit ONLY the files assigned to you. You may read anything. No git add/commit/checkout/stash/push. No `make`. UV only (`uv run ...`, never bare python/pip/python3).
- Re-read the live source (file:line at the tag) before you write or change any claim; the scan rows are leads, not truth. If a scan row is wrong, do not apply it and say so in your ledger. Mark anything you could not verify `UNVERIFIED` in the text and say why.
- Update surgically (additive mode): change only what the delta made stale. Do not rewrite unchanged prose.
- Never touch `.claude/`, `src/superclaude/` (product text; defects found go into your ledger as gaps, not edits), `docs/releases/v6.4.0.md` (published release note), `CLAUDE.md`, `PROJECT_INDEX.*`, `docs/designs/*`, `docs/memory/*`, `plugins/`.
- Never write secrets. Do not write outside your assigned files and your scratch dir /tmp/pr-640/work/<writer>/. For any command run that could touch a home dir use `env -i HOME=/tmp/pr-640/work/<writer>/home PATH=/usr/bin:/bin:$PATH_OF_UV ...`; never read or write the real ~/.claude.
- After editing run `uv run pytest <tests that read your files> -q` where a test pins your files (grep `tests/` for the file names). Report results honestly; do not edit tests.
- Write your ledger to /tmp/pr-640/ledger/<writer>.md: files changed (path + one line each), scan rows applied (id), rows declined (id + evidence), new gaps found (workstream, gap, evidence file:line, remedy), tests run with result. Create the ledger as a header stub first and append as you go. Return ONLY the ledger path and a 6-line summary.

## Writer assignments (disjoint files)
A (user docs):
- WA1: docs/user-guide/{cli-groups,orchestrator-mode,observer,run-ledger,session-management,ccsession}.md, docs/reference/{README,troubleshooting,common-issues}.md. Rows: S1 (user docs), S3 cli-groups rows. Add the `## superclaude engine` section.
- WA2: docs/user-guide/{commands,flags,how-we-work,brainstorm}.md, docs/guides/{RELEASE-GUIDE-INSTRUCTIONS,reflect-cli-tools-guide}.md, docs/getting-started/quick-start.md. Rows: S2, plus S3 rows on commands.md/flags.md.
- WA3: docs/user-guide/{agents,freshness-hooks,mcp-servers,codegraph}.md, docs/getting-started/{installation,upgrading}.md, docs/reference/{model-aliases,complexity-framework,review-panel-callers,review-panel-live7}.md. Rows: S3 + the measured install numbers above (upgrading.md saved-copy counts).
- WA4: README.md and CHANGELOG.md only. All rows of S1, S2, S3, S4 that name those two files. CHANGELOG: correct factual errors in the existing 6.4.0 entry and add the omitted user-visible items (engine group, review cap, Stop guard enforce, pr-submit flags and merge guard, implement unattended, staging) under the 6.4.0 heading, each verified. Do not edit docs/releases/v6.4.0.md.
B (technical docs):
- WB1: docs/developer-guide/{review-severity-rule,technical-architecture,contributing-code,sweep-engine,sweep-engine-runbook,orchestration-cli-internals,lifecycle-matrix,paid-tests,release-procedure,SuperClaude-Developer-Guide-Commands-Skills-Agents,branch-protection,branch-protection-multi-repo,documentation-index,README,testing-debugging,session-memory}.md. Rows: S4 (+ S1 rows for sweep-engine*, orchestration-cli-internals, lifecycle-matrix, S3 rows for review-severity-rule). technical-architecture.md has sha256-pinned four-backtick blocks (tests/core/test_project_claude_md_absolute_rules.py): do not change inside them.
- WB2: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (section 1.1 only), CONTRIBUTING.md, KNOWLEDGE.md, docs/testing/release/G08-coordination.md (line 90 module count) and docs/testing/release/plugin-drift.md / XC-cross-cutting.md only where S4 rows name them.
- WB3: CREATE new technical docs from S4 section 3 (M1..M8): create the high-priority ones (branch-role and release-pipeline model; pr-submit merge guard and --frozen-head) and any medium ones whose facts are fully verifiable; new files under docs/developer-guide/ (link them from nowhere: WB1 owns the index files, so list your new files in your ledger and WB1/orchestrator adds links).
D/E (hand-test guides; written to docs/testing/v6.4.0/user/ and docs/testing/v6.4.0/sysop/, superseding the master-51f0c9a1 ones, which stay as history). Form: ~/.claude/skills/sc-post-release-protocol/templates/{user,sysop}-test-guide.md and the existing guide of the same ID. Copy the old guide into the new dir and apply the S5 section b verdict items (re-verified), or write the new one from the S5 section d spec. Steps needing Claude, GitHub, Orca or a paid model: write them, mark `UNVERIFIED (not run: needs <x>)`. Plain-host steps: run them in a throwaway HOME and record the real output as the expected result.
- WD1: D01-D04. WD2: D05-D08. WD3: D09-D13 + new D14 (review CLI), D15 (spec-panel-stoprule), D16 (git modular ops).
- WE1: E01-E04 + E12. WE2: E05-E10 (E11 is OK: write a 5-line pointer file E11-worktree-cleanup.md saying it is carried forward unchanged from master-51f0c9a1). WE3: new E13 (engine + coord_watch), E14 (estimate), E18 (staging_parity.py), E19 (implement --unattended), E20 (post-release resolve.py). WE4: new E15 (release-prep), E16 (release-testing), E17 (release).

## Gap list seeds (the report completes it from the ledgers)
- PROJECT_INDEX.md/.json 4.3.5-era (S3); VERSION 3.7; package.json 4.1.7: carried forward, owner decision.
- docs/releases/v6.4.0.md and CHANGELOG omit engine group, review cap, Stop guard enforce, pr-submit flags, staging; release note says launch-level guard "version 2" (script is 6). Release note not edited (published); CHANGELOG corrected.
- CLAUDE.md:128,135 and documentation-index.md:50 describe the pre-staging flow; owner decision on timing (staging branch does not exist on origin).
- Six docs/designs status lines say "not built" for built things; design docs are dated records: owner decision.
- Product defects (not edited): record.sh:248 copies old cap sentence ("2 fix cycles") while rule says 3; engine/cli.py:3-5 comment and observe --sweep-max-age help text disagree with behaviour; `estimate table <missing folder>` traceback; sc-coordinator-protocol refs for waves 1-9 are placeholders; "six process levels" text; orca-ide hook hole; reflect --isolate-reviewers parser.
- Hand guides: 19 slash commands still without a hand guide; live steps UNVERIFIED.
- Upgrade leaves 72 (from 6.1.0) and 75 (from 5.0.0) saved copies after the documented clean-up, because the clean-up covers commands, rules and output styles only (agents 35-37 remain).
- Skill copy: installed copy predates 6.4.0.
