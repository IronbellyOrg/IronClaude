cd1b7fc91efef0492bece0f055e1d90f867bcc22
Review one task for spec compliance.

Task brief: ## Task 2: Resolve the tag by exact name, stop when there is none, and guard the fetch

Depends on: Task 1

Covers design section 2.1 rows E1, E2, E3 and E4 in `src/superclaude/skills/sc-post-release-protocol/SKILL.md`.

Replace the `**Required:**` bullet of Wave 0 (it ends with the sentence about the tag "whose name contains it") with the E1 text: exact name, `git check-ref-format refs/tags/<version>`, both lookups `git tag --list -- <version>` and `git ls-remote --tags origin refs/tags/<version>`, the printed ref must equal `refs/tags/<version>`, no fetch in this wave. Replace the `**STOP**` bullet that mentions "the user has not confirmed a pre-tag run" with the E2 text (the one-sentence "No tag `<version>` found locally or on origin ..." message and the two other stop sentences, "tag exists only locally" and "tag not found locally and origin could not be reached"). In the error table, replace the `<version>` not tagged row with the E3 row. Add the E4 paragraph `**The tag must be local after the fetch.** If `<version>` is not in `git tag --list` after the fetch above, STOP.` directly after the Anchor paragraph, with a blank line on each side, and leave the Anchor paragraph itself byte for byte unchanged.

Acceptance criteria:
- SKILL.md contains `git check-ref-format refs/tags/<version>`, `git tag --list -- <version>`, `git ls-remote --tags origin refs/tags/<version>`, `tag exists only locally`, `origin could not be reached`, the E2 sentence beginning ``No tag `<version>` found locally or on origin``, and `**The tag must be local after the fetch.**`.
- SKILL.md contains neither `whose name contains it` nor `pre-tag`.
- The Anchor paragraph and the WARN bullet ending `then continue, anchored to the tag` are unchanged, and exactly one line contains `then continue, anchored to the tag`.
- None of the new lines matches the write-verb regex of `tests/skills/test_worker_contract.py` (`WRITE_VERB_RE`), checked by running that regex over the new text.

AC ids (task T2):
T2.AC1: SKILL.md contains `git check-ref-format refs/tags/<version>`, `git tag --list -- <version>`, `git ls-remote --tags origin refs/tags/<version>`, `tag exists only locally`, `origin could not be reached`, the E2 sentence beginning ``No tag `<version>` found locally or on origin``, and `**The tag must be local after the fetch.**`.
T2.AC2: SKILL.md contains neither `whose name contains it` nor `pre-tag`.
T2.AC3: The Anchor paragraph and the WARN bullet ending `then continue, anchored to the tag` are unchanged, and exactly one line contains `then continue, anchored to the tag`.
T2.AC4: None of the new lines matches the write-verb regex of `tests/skills/test_worker_contract.py` (`WRITE_VERB_RE`), checked by running that regex over the new text.
Global constraints: ## Constraints

- The design `.dev/designs/20261210-post-release-update/design.md` is the single source of exact wording: each task names its section and edit row (E1 to E24, T1 to T4) and the executor takes the exact replacement text from that row. Its summary is `.dev/designs/20261210-post-release-update/summary.md`. The design folder and the issue files under `.dev/issues/1270/` are not part of the 16 product files.
- The 16 product files are `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, its `refs/additive-diff.md`, `refs/workstream-playbook.md`, `refs/golden-rule-evidence.md`, `templates/post-release-manifest.json`, `templates/post-release-report.md`, the two deleted templates `templates/user-test-guide.md` and `templates/sysop-test-guide.md`, `src/superclaude/commands/post-release.md`, `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/recommend/fixtures/routing_refresh_cases.json`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/skills/test_post_release_base_branch.py` and `tests/unit/test_cli_install.py`. Stop and record the reason instead of editing any other product file.
- Cite lines by their text, not by number: the development branch moved since the design was written (design section 4.5 lists the moved lines). Line numbers in the design are those of the older tip unless that section says otherwise.
- Lines that tests pin by text stay unchanged: the Anchor paragraph (starts `**Anchor the scan to the tagged commit.**`), the WARN bullet that ends `then continue, anchored to the tag`, the Output line and the Exit criteria line of Wave 0, the guardrail line `**PR target**` (two of its phrases, "offline fallback" and "ask the user", are pinned), the guardrail line that starts `**Never stage machine-generated / sync-output dirs**` (the second of the two audit rows of `tests/skills/test_worker_contract.py` quotes it; the first quotes the Anchor paragraph), and the six phrases of the S13 routing row (design section 2.6).
- New installed text names no `src/superclaude/...` path and no real branch name, uses role words (development branch, release step), and no command or script that matches the verb audit of design section 3 trap 1 (`git add`, `git commit`, `git push`, `git merge`, `gh pr`, `gh api`).
- Do not edit `refs/fan-out-pattern.md`, `src/superclaude/cli/eval/suites/post_release_command_contract.yaml`, `docs/developer-guide/release-procedure.md`, `tests/docs/test_release_procedure.py`, anything under `docs/testing/`, or `.claude/`. Do not open a pull request, push, or merge.
- Issues 1267, 1269 and 1321 also add rows and entries to the routing guide, its plugin copy, `CHANGELOG.md`, `docs/user-guide/commands.md`, the never-as-worker lists and two routing-test sets. Edit only the post-release rows and sections and keep every other addition that is already on the branch.
- Use a plain hyphen, never an em dash, an en dash or an arrow, in new text of the design's rows (the design writes those characters as words where the file has them).
Start sha: cd1b7fc91efef0492bece0f055e1d90f867bcc22
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-post-release-protocol/SKILL.md b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
index 7fc355be1..8a32c8e67 100644
--- a/src/superclaude/skills/sc-post-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
@@ -68,9 +68,9 @@ Three design choices make this reliable rather than theatrical:
 
 **Resolve inputs:**
 
-- **Required:** `<version>` (e.g. `v1.4.1`). Resolve its tag: prefer an exact tag match (`git tag --list <version>`), else the tag whose name contains it. If the version isn't tagged yet, say so and confirm before proceeding — this protocol runs *after* the tag.
+- **Required:** `<version>` (e.g. `v1.4.1`). Resolve its tag by exact name only, with the leading `v` if the tag has one: `git check-ref-format refs/tags/<version>` must pass, then run both lookups, `git tag --list -- <version>` and the read-only `git ls-remote --tags origin refs/tags/<version>`; a hit of either counts as found, and an `ls-remote` hit counts only when the printed ref is exactly `refs/tags/<version>` (the query matches by tail). A partial or substring name never counts: if only longer names start with it, list them and STOP, never pick one. Do not fetch in this wave.
 - **STOP** if no `<version>` argument is given — the protocol has no target release to work from.
-- **STOP** if `<version>` resolves to no tag AND the user has not confirmed a pre-tag run — this protocol runs *after* the tag lands.
+- **STOP** if `<version>` resolves to no tag locally or on origin: say "No tag `<version>` found locally or on origin (tags are matched by exact name, with the leading `v`). The release step creates the tag and merges it back; run this after it." If origin answered and lacks a tag that exists locally, STOP with "tag exists only locally"; if origin could not be reached and the tag is not local, STOP with "tag not found locally and origin could not be reached".
 - **WARN** (and record as a release-integrity finding) if the resolved tag is not an ancestor of the mainline, or the working tree's version metadata disagrees with the tag — then continue, anchored to the tag.
 - **WARN** if the output-directory convention is ambiguous — confirm, else use the default and state where artifacts landed.
 - **Detect previous release tag** (for additive mode): `git tag --sort=-creatordate` and pick the highest tag strictly below `<version>` under the repo's version scheme. Record it; the diff uses `<prev_tag>..<this_tag>`.
@@ -90,6 +90,8 @@ Three design choices make this reliable rather than theatrical:
 
 **Anchor the scan to the tagged commit.** Once the tag is resolved, read the release's code surface **at that tag** — e.g. `git show <tag>:<path>`, `git ls-tree <tag>`, or a `git worktree add` / `git archive` checkout of the tag — rather than the current working tree. Such a checkout is made in a temporary directory and removed with `git worktree remove` after the scan. Confirm the tag actually belongs to the release lineage. Resolve the default branch `<default-branch>` live with `git ls-remote --symref origin HEAD` (the `ref: refs/heads/<name>` line gives `<name>`); only when that call cannot reach the remote, fall back to `git symbolic-ref refs/remotes/origin/HEAD`, which can be stale. Record the value and which source gave it. Then run `git fetch origin '+refs/heads/<default-branch>:refs/remotes/origin/<default-branch>' --tags` (an explicit mapping, because `remote.origin.fetch` can leave that branch out and its tracking ref stale or absent) and `git merge-base --is-ancestor <tag> refs/remotes/origin/<default-branch>`; never compare against a bare local branch name, which can be far behind its remote. If the fetch fails or the value came from the fallback, report the ancestry check as **unverified**, never as passed. If the tag is **not** an ancestor of the mainline, or the tree's version metadata disagrees with the tag, treat that as a release-integrity finding and report it before proceeding; with the finding, first refresh every remote branch ref with `git fetch origin --prune '+refs/heads/*:refs/remotes/origin/*'` (the earlier fetch got only the default branch; this explicit mapping does not depend on `remote.origin.fetch`, which a single-branch clone narrows, and `--prune` drops the tracking refs of branches deleted on the remote; it has no `--tags` because with `--prune` that would also delete local tags the remote lacks; if this one fails, say the list may be incomplete), then list the remote branches that contain the tag (`git branch -r --contains <tag>`, without the `origin/HEAD ->` alias line, at most 10, say when the list is cut off; when none: "no remote branch contains `<tag>`") and say that the release branch may not yet have been merged back into the default branch and should be merged back by pull request. Never hard-code a branch name.
 
+**The tag must be local after the fetch.** If `<version>` is not in `git tag --list` after the fetch above, STOP.
+
 ### Two run modes (auto-detect — do not ask)
 
 Detect the mode from whether a prior manifest exists for this repo. Search these locations, newest first:
@@ -300,7 +302,7 @@ On completion, report these fields (and emit the RESULT header above) for a call
 | Scenario | Behavior | Fallback |
 |---|---|---|
 | No `<version>` argument | STOP with a clear message | none |
-| `<version>` not tagged | STOP; confirm a pre-tag run before proceeding | none |
+| `<version>` not tagged | STOP (no tag locally or on origin); run it after the release step | none |
 | Tag not an ancestor of mainline / tree version disagrees | WARN, record as a release-integrity finding, continue anchored to the tag | report the defect |
 | A discovery surface is absent (no deploy assets, no sysop surface) | Record as a finding; propose the artifact where useful | honest "none", never fabricate |
 | Workstream C e2e cannot reach green | Report RED with the failure point + transcript; do NOT mark C done | valid honest outcome |

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
