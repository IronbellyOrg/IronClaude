# Scanner brief (shared by all Wave 3 scanners)

Run: `/sc:post-release master-51f0c9a1` — UNTAGGED, anchored to IronClaude `master` commit
`51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998` (after release PRs 1229 and 1248). Mode: ADDITIVE.
Baseline for the delta: tag `v6.0.0` (the last post-release run; its manifest is
`docs/testing/v6.0.0/post-release-manifest.json`, its report `docs/testing/v6.0.0/post-release-report.md`).
Tag `v6.1.0` was never post-released, and 1005 commits sit between `v6.1.0` and the anchor, so the
delta you scan is `v6.0.0..51f0c9a1`, not `v6.1.0..51f0c9a1`.

## Paths

- **Code to read (read-only, the anchor):** `/tmp/pr-anchor-51f0c9a1` (detached checkout of 51f0c9a1). Never edit it.
- **Docs to read (the files we will edit):** `/home/coder/workspaces/worktrees/IronClaude/post-release-master-51f0c9a1`
  (called WT below; it is `origin/integration`). WT differs from the anchor in 16 non-`.dev` files:
  `.github/PULL_REQUEST_TEMPLATE.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `docs/designs/issue-watcher-setup.md`,
  `docs/developer-guide/{branch-protection,contributing-code,documentation-index,release-procedure}.md`,
  `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `src/superclaude/cli/swarm/recipes/bare_review_v1.py`,
  `src/superclaude/core/HOW-WE-WORK.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md`,
  and three `tests/paid/*` files + `tests/docs/test_release_procedure.py`. For every doc, read the WT copy.
  For every code claim, read the anchor copy. Cite paths relative to the repo root.
- **Real CLI at the anchor:** `HOME=$(mktemp -d) /tmp/pr-anchor-venv/bin/superclaude <group> --help`.
  ALWAYS set a throwaway `HOME`. Never run `install`/`update` (they write to HOME) — another step does that.
  `--help` output is real evidence; quote it.
- **Git history:** `git -C /tmp/pr-anchor-51f0c9a1 diff --no-renames v6.0.0 51f0c9a1 -- <path>` and `git log`.
  `CHANGELOG.md` sections `[Unreleased]` and `[6.1.0]` describe the intent of the delta.
  `docs/releases/v6.1.0.md` is the 6.1.0 release note.
- The v6.0.0 report/manifest tell you what was already verified then (61 capabilities, ids like `cli-install`).

## Rules (golden rule — read `~/.claude/skills/sc-post-release-protocol/refs/golden-rule-evidence.md`)

1. You are READ-ONLY. The only file you may create is your own output file (path given in your task). Do not edit,
   move, delete or stage anything else. No git writes (no add/commit/checkout/stash/fetch/push). No installs.
   Do not touch the real `~/.claude`, `~/.local`, `~/.codegraph`.
2. Never fabricate. Every claim cites evidence: `path:line`, quoted `--help` output, or `git diff` hunk. If you
   cannot verify, write `UNVERIFIED` and why. "Missing" and "unknown" are valid answers.
3. Derive facts from the code at the anchor, never from memory or from the docs you are checking.
4. No secrets in anything you write.
5. Plain English in your report. No em dashes.
6. Stub first: create your output file with a header and the section skeleton, then append section by section.
   Do not hold the whole report in your head and write it once.
7. Keep the report tight (aim under 350 lines). Tables over prose. Do not paste whole files.
8. Your final message back to the orchestrator is ONLY: the output path, a count of rows per section, and the
   five most important findings (one line each). Do not return the report body.

## Report format (use exactly these sections)

```
# Scan: <partition name>
Anchor: 51f0c9a1 | baseline: v6.0.0 | scanner: <name>

## 1. Delta inventory
| id | capability | audience (user/sysop/implementer/installer) | change since v6.0.0 (new/changed/removed/unchanged) | code evidence (path:line) | A user doc cell | B tech doc cell | D guide cell | E guide cell | proposed remedy |
(cells: current / stale / missing / unverified / n/a, with the doc path in the cell)

## 2. Stale or wrong claims in existing docs
| doc path:line | what it says | what the code says | evidence | fix (one line) |

## 3. Internal-only changes (considered, no surface impact)
(one line each: path or area, why internal)

## 4. Unverified / could not check
(what and why)

## 5. Gaps (documents or guides that should exist and do not)
| gap | evidence | proposed file | audience |
```
