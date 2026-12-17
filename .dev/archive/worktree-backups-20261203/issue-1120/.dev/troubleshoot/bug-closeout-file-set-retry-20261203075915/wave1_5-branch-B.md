# Wave 1.5 branch B (architectural docs), returned by troubleshoot-analyst

currency_verdict: unknown for every doc (parent collects mtimes; header markers below).

| doc | header marker | relevant |
|---|---|---|
| docs/designs/sc-closeout.md | line 3 "Status: Design only. Nothing is built..." (stale: skill and scripts exist); line 6 produced 2026-11-19, Revisions 4 and 5, D21 reopen guard reads every timeline page | spec for both defects |
| src/superclaude/skills/sc-closeout-protocol/refs/settle.md | none | line 52 `reopened` sentence only |
| src/superclaude/skills/sc-closeout-protocol/SKILL.md | none | lines 64, 77, 88 restate the reopen guard; no K/rebase |
| src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md | none | lines 42, 69 restate three-dot rule |
| docs/designs/issue-closeout-coordinator-route.md | line 3 revised 2026-12-01 | not a spec for this behaviour |
| docs/designs/issue-watcher-status-pipelines.md | not read | line 177 precedent: re-arm compared with `>=` "not `>`", marker window stays strict |

Verbatim spec lines in docs/designs/sc-closeout.md:
- 275: "The question: is what the merge changed the same set of files that the pull request held? The check compares file names, not contents..."
- 278: held = `git diff --no-renames --name-only <merge>~K...<head>`
- 279: merged = for each of the K newest commits c on the base, `git diff-tree -r --no-renames --name-only <c>^1 <c>`, union
- 282: "`K` is 1 for a squash merge or a merge commit. If the sets differ and the pull request has more than one commit (`commits` in the state read), the script tries `K` equal to that number, which is what a rebase merge leaves. Equal sets give `match=same`; otherwise `match=differs`. Any failed step gives `match=unchecked`."
- 284: "No rebase merge was among the 12, so the second try is untested (U2)."
- 294-296: squash `match=same`; two parents `K=1`; rebase "same (via the second try)", UNVERIFIED which commit GitHub reports as the merge commit for a rebase (U2).
- 332: "if the issue's timeline holds a `reopened` event later than that comment" and "A `reopened` time after the comment: the item is `escalated why=reopened`"; "text order is time order". No sentence for a tie. Lines 77, 351, 429 say "after the note".
