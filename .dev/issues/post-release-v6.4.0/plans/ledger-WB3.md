# Ledger WB3 (writer WB3, /sc:post-release v6.4.0)

Status: complete. No existing file was edited. All claims were re-read from live source at the tag (tree == tag); line numbers cited in the docs are from that tree.

## New files (all under /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/developer-guide/)

WB1/orchestrator: none of these is linked from anywhere yet; add index links (README.md Technical Notes list and documentation-index.md Design and Procedure Notes).

| Path | Purpose | S4 row |
|---|---|---|
| docs/developer-guide/release-pipeline.md | Branch roles file and its readers, the literal lists a test keeps in step, the staging ruleset and parity script, the chain release-prep, release-testing, release, post-release (scripts, words, locks, verdict rules), built vs not built, where a change must be made together | M1 |
| docs/developer-guide/pr-submit-merge-guard.md | The pr-submit merge guard (pure decision core, engage, checkpoints, final decision order, post-ready window, resume, report), `--frozen-head` (clamps, report, what it never does, tests) and `--worktree` binding | M2 |
| docs/developer-guide/test-suite-and-ci.md | tests/ layout (37 folders, 6 new since 51f0c9a1), runner settings, the paid-test switches, byte-pinned text tests, what test.yml runs | M3 |
| docs/developer-guide/plugin-mirror.md | What plugins/superclaude holds (22/7/20/15, 145 twins, 48 differ), what tests tie it to source, what to do when a source primitive changes | M4 |
| docs/developer-guide/pragmatic-helper-style.md | Why the Pragmatic style has a generated 9,600-character helper, how it is built, the sync-dev and verify-sync gates, the edit procedure | M7 |

## Scan rows applied (S4 section 3)

M1, M2, M3, M4, M7 applied. Every S4 fact in them was re-read and held, with these checks beyond the scan text:
- M1: staging absent on origin re-checked live (`git ls-remote --heads origin staging` printed nothing, 2026-12-15). v6.4.0 tag message has no `(parent issue #n)` suffix that release.sh:640 writes, so the tag was not made by `release.sh tag` (stated in the doc as that fact only). 31 catalogue rows = G01-G18 + C1, B1, U1-U3, A1-A6, P1, R1 (SKILL.md:19). Fix cap: record.sh:97 `passes ... of 3 fix_cycles ... of 2`.
- M2: frozen-head makes the guard inert because the clamped ordinal 1 is below `_MIN_ORDINAL = 3` (merge_guard.py:45,419,491); the doc states this as the mechanism with its cites.
- M3: 37 folders now, 31 at 51f0c9a1 by `git ls-tree -d`; the six new ones are exactly adversarial, coord_watch, engine, identity, lifecycle, release_prep.
- M4: counts 22/7/20/15 and 48 differing twins (of 145) re-measured with `ls` and a `cmp` loop; the drift list has 48 lines.
- M7: marked blocks 15, helper 9,486 chars vs cap 9,600, hook registration hooks.json:159,169-177.

## Rows declined / skipped

- M5 (implement --unattended and post-release resolve.py note): skipped. The two script headers (unattended_report.py:1-50, resolve.py:1-26) were read and give the subcommands, but the result words (TAG_OK ... TAG_BAD_NAME etc.) and the intake refusals would need 1,900 lines of script read; not completed in reasonable time. Gap, not a wrong row. Remedy: a maintainer note under docs/developer-guide/ built from resolve.py and unattended_report.py once read in full.
- M6 (docs/memory/README.md reflect/ section): out of scope for WB3 (edit of an existing file outside docs/developer-guide). Row stays with whoever owns docs/memory (plan says docs/memory/* is never touched).
- M8 (docs/designs/README.md status index): out of scope (docs/designs/* is never touched).
- No S4 section-3 row was wrong.

## New gaps found (workstream B, product or doc defects; nothing edited)

1. src/superclaude/commands/release-prep.md:14 says the check has "eight named legs"; scripts/release_prep.py:4 and 824-834 have nine (version_format, version_files, unreleased_empty, section_ok, entries_kept, tag_absent, source_tags, notes, scope). Remedy: change "eight" to "nine" in the command text (src/ only, then make sync-dev).
2. scripts/build_superclaude_plugin.py:18,22,84,89 opens plugins/superclaude/manifest/metadata.json and two templates in that folder unconditionally; no plugins/superclaude/manifest/ exists in the tree and git history shows none. `make build-plugin` is therefore expected to fail at the tag. Static reading only; not run (writers may not run make). Remedy: add the folder or make the script tolerate its absence; or retire the target. Flagged UNVERIFIED by execution in plugin-mirror.md.
3. docs/designs/sc-release-testing.md has no status line and section 10 (343-350) still describes the post-release split as future work although sc-post-release-protocol has three workstreams (S4-067, S4-068 already in the scan; design docs are not edited here).
4. src/superclaude/pr_submit/merge_guard.py:52-54 defines constants for three request purposes (created_draft, final, post_ready); `attach`, named in refs/merge-guard.md:54, has no constant. Low: documented in the page; no behaviour effect found.
5. SKILL.md:328 allows a frozen-head run's Wave 6b fallback to post one review comment; the command text says a frozen run never replies. Not a conflict (the comment is a review, not a reply) but worth one sentence in commands/pr-submit.md; stated in the new page.
6. The staging branch is not on origin and the branch-protection.md run sheet R0-R8 is unexecuted; CLAUDE.md:128,135 and documentation-index.md:50 still describe two branches (already in the plan seeds; owner decision on timing).
7. test-suite-and-ci.md does not describe the 31 older test folders one by one (marked UNVERIFIED in the text); a purpose-per-folder table is still missing.
8. Cross-writer note, not mine: `uv run pytest tests/docs` fails one test, tests/docs/test_tavily_doc_alignment.py::test_docs_no_default_params_duplication, because docs/testing/v6.4.0/user/D02-mcp-servers.md (a WD-owned hand guide) duplicates DEFAULT_PARAMETERS values. The writer of D02 should point to MCP_Tavily.md instead.

## Tests run

- `env -i HOME=/tmp/pr-640/work/WB3/home ... uv run pytest tests/docs tests/core/test_project_claude_md_absolute_rules.py -q -p no:cacheprovider`: 187 passed, 1 skipped, 1 failed. The one failure is item 8 above (another writer's file). No test reads the five new files; none of them is pinned.
- Checked the five new files for em and en dashes: none.
