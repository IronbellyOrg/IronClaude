# Writer brief (shared by all Wave 4 writers)

Read first, in full: `.dev/issues/post-release-master-51f0c9a1/plans/scanner-brief.md` (paths, anchor, baseline, golden rule) and
`.dev/issues/post-release-master-51f0c9a1/plans/consolidated-plan.md` (ownership, out-of-scope list, version wording rule).
All paths below are relative to WT = `/home/coder/workspaces/worktrees/IronClaude/post-release-master-51f0c9a1`.
The anchor code (read only) is `/tmp/pr-anchor-51f0c9a1`. The real CLI at the anchor is `/tmp/pr-anchor-venv/bin/superclaude`.

## Hard rules

1. **You may write only the files your task names as yours** (plus your ledger file). Do not edit anything else. In particular never
   edit `src/superclaude/**`, `plugins/**`, `scripts/**`, `tests/**`, `.claude/**`, `docs/testing/v5.0.0/**`, `docs/testing/v6.0.0/**`,
   `docs/designs/**`, `docs/releases/v*.md`, or the anchor checkout. If you find a defect in one of those, write it in your ledger
   under `GAPS` with evidence and move on.
2. **No git writes at all** (no add, commit, checkout, stash, reset, push). The orchestrator commits. No installs, no network writes,
   no GitHub or ClickUp writes, no Orca commands, no paid model calls. Never run `superclaude install`, `update` or `install-skill`.
3. **HOME safety.** Never `export HOME`. Per command only: `T=$(mktemp -d) && [ -n "$T" ] && HOME="$T" <command>`.
   Do not delete temp dirs (the orchestrator removes them). If you must delete anything, only `rm -rf -- "$T"` after
   `case "$T" in /tmp/*) ;; *) exit 1;; esac`. Never delete anything via `$HOME`. Never touch the real `~/.claude`, `~/.local`,
   `~/.codegraph`.
4. **Golden rule.** Every statement you write must trace to the anchor code, a real `--help`/command run at the anchor, or a line
   in a scan report that you re-checked. Re-check before you rely on a scan: scans can be wrong. If you cannot verify, write
   `UNVERIFIED` in the text (guides) or leave the claim out and list it in your ledger (docs). Never invent a flag, count, path,
   default or expected result. A documented gap is a correct outcome.
5. **Surgical edits to existing docs.** Fix the claim; do not rewrite the page or restyle it. If the WT copy is already correct
   (WT is newer than the anchor for 16 files), do not edit it. Keep each page's existing voice and heading structure.
6. **Plain English, no em dashes, no en-dash ranges.** Explain a technical term in a few words the first time it appears on a page.
7. **Version wording.** Follow the rule in the consolidated plan: say whether a count or behaviour is for `master` (anchor) or for the
   `v6.1.0` tag. Do not write "6.1.0 release" for behaviour that only exists after the tag.
8. **Links.** Every relative link you add or leave in an edited page must resolve inside WT. Check them.
9. **No secrets**, no real tokens, no real hostnames beyond the repository's own public ones.
10. Do not run the repository's `make sync-dev` or anything that writes `.claude/`.

## Ledger (required)

Create `.dev/issues/post-release-master-51f0c9a1/plans/ledger-<your-id>.md` first (stub), append as you work:

```
# Ledger <id>
## EDITED
| file | what changed (one line) | evidence (path:line at anchor, or command + result) |
## CREATED
| file | purpose | evidence base |
## GAPS (found, not fixed; why)
| item | evidence | why not fixed |
## UNVERIFIED (claims left out or marked, and why)
```

## Final message

Only: your ledger path, counts (edited / created / gaps / unverified), and anything that blocked you. Do not return file bodies.

## Guides only (writers WD*, WS*)

Use the templates `~/.claude/skills/sc-post-release-protocol/templates/user-test-guide.md` (user) and `sysop-test-guide.md` (sysop);
read the matching playbook sections in `~/.claude/skills/sc-post-release-protocol/refs/workstream-playbook.md` (workstreams D and E).
Output folders: `docs/testing/master-51f0c9a1/user/` (file `D<nn>-<slug>.md`) and `docs/testing/master-51f0c9a1/sysop/` (file `E<nn>-<slug>.md`).
Id map: S6 guide `Unn` becomes `Dnn`; `Snn` becomes `Enn`. The block for each guide in
`.dev/issues/post-release-master-51f0c9a1/scans/S6-test-guides-plan.md` (section 6) is your starting point: it lists the capabilities,
entry points, what is safe to run locally, the source files to read, and steps with expected results the scanner already derived.
You must re-derive each expected result yourself from code or a real safe local run; quote the evidence in the guide
(`Source:` line per step, as the template shows). Tester steps that need GitHub, Orca, a paid model or a Coder workspace are
written, but their expected result is marked `UNVERIFIED (not run: needs <x>)` unless you can derive it from code, and the guide
says up front which steps need what. Every guide: preconditions, numbered actions, expected result, pass/fail line, and a header
line `Anchor: 51f0c9a1 (untagged, version metadata 6.1.0)`. Each guide states which v5.0.0 guide it supersedes, if any.
Guides are for a person to run by hand: commands must be copy-pasteable and must use a throwaway HOME (say how) whenever they
could write to a home directory. Never put a step that deletes outside a folder the guide itself created.
