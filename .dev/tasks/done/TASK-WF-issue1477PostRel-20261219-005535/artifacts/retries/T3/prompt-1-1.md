8ab602bbaa92cbc0c3af544d86b09bdcee88a880
Review one task for spec compliance.

Task brief: ## Task 3: Exclude .dev/ in Step 1 of the additive diff procedure

In `src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md`, Step 1 item 1 ("Code diff"), change the command to `git diff <prev_base>..<this_ref> -- ':(top,exclude).dev'` and say in the same item, in one short clause, that `.dev/` holds working records so every path under it is left out. In the section "Guard against silent drift", change the "Missed delta" rule so that it applies to the diff entries that are left, that is everything but `.dev/`. Keep the text "`<prev_base>..<this_ref>`" in the file, because `tests/skills/test_post_release_contract.py` reads it.

Acceptance criteria (ids T3.AC1, T3.AC2, ... in bullet order):
- The diff command in `refs/additive-diff.md` Step 1 contains the pathspec `':(top,exclude).dev'`.
- The "every diff entry ... categorized" rule in `refs/additive-diff.md` says it covers what is left once `.dev/` is out.
- `uv run pytest tests/skills/test_post_release_contract.py -v` passes.
Global constraints: - Build small: no new module, no new script, no new test file, no new rules file. Every removal is one the issue lists; remove nothing else.
- Edit the source of truth under `src/superclaude/skills/sc-post-release-protocol/`. The skill has no copy under `plugins/superclaude/` and no `.claude/` copy is staged.
- The rest of the helper pattern stays: helpers read, one step merges their findings, writers edit after the plan.
- One small test for the new behaviour, added to an existing test file. No test pins the wording of prose that stays.
- Plain English in every changed text, no em or en dashes.
Start sha: 8ab602bbaa92cbc0c3af544d86b09bdcee88a880
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md b/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
index fb716fa10..92bf64daa 100644
--- a/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
+++ b/src/superclaude/skills/sc-post-release-protocol/refs/additive-diff.md
@@ -20,7 +20,7 @@ The previous sync's own edits are not new delta every release, and they are left
 
 Compute what changed between the previous release and this one from two sources:
 
-1. **Code diff:** `git diff <prev_base>..<this_ref>` (name-only first to scope, then per-file where a workstream needs detail), where `<prev_base>` is the diff base of the "Diff base" section below and `<this_ref>` is this release's tag or, before the tag, its anchor commit. Call the range `<prev_base>..<this_ref>`. When the base is `<prev_tag>`, it is the published tag (`tag_check=TAG_OK`, or fetched by `lineage <prev_tag>` as Wave 1 of the skill says). This is the ground truth for "what actually changed."
+1. **Code diff:** `git diff <prev_base>..<this_ref> -- ':(top,exclude).dev'` (name-only first to scope, then per-file where a workstream needs detail; `.dev/` holds working records, so every path under it is left out), where `<prev_base>` is the diff base of the "Diff base" section below and `<this_ref>` is this release's tag or, before the tag, its anchor commit. Call the range `<prev_base>..<this_ref>`. When the base is `<prev_tag>`, it is the published tag (`tag_check=TAG_OK`, or fetched by `lineage <prev_tag>` as Wave 1 of the skill says). This is the ground truth for "what actually changed."
 2. **Release intent:** the new version's PRD/TDD/spec under the release directory, plus every `CHANGELOG.md` section above the baseline up to `<version>`, read from the file at the scanned ref (`git show <this_ref>:CHANGELOG.md`; the headings may omit the leading `v`). This tells you *why* it changed and which changes are user- vs. sysop- vs. internally-facing.
 
 Cross the two: the code diff catches changes the PRD forgot to mention; the PRD catches intent the diff can't express. Build a **delta feature list** — new capabilities, changed capabilities, removed capabilities — each tagged with the audience(s) it touches (user / sysop / implementer / installer).
@@ -71,5 +71,5 @@ The report still summarizes all three workstreams, but each section leads with t
 
 Two failure modes to watch:
 
-- **Missed delta** — a code change that had surface impact but wasn't mapped to a workstream. Mitigation: every diff entry must be explicitly categorized (touched-a-workstream **or** internal-only). An uncategorized diff entry is a bug in the run.
+- **Missed delta** — a code change that had surface impact but wasn't mapped to a workstream. Mitigation: every diff entry that is left once `.dev/` is out must be explicitly categorized (touched-a-workstream **or** internal-only). An uncategorized diff entry is a bug in the run.
 - **Stale carry-forward** — an unchanged-looking doc that's actually wrong because a *dependency* changed. Mitigation: when a delta item changes a shared surface (a flag, a default, a path), grep the carried-forward artifacts for references to it before trusting them.


Codegraph context: index_state: unavailable (graph:unlisted); call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: readers of the ref files outside the touched set are tests/skills/test_post_release_contract.py, tests/skills/test_release_prep_runs_post_release.py and tests/unit/test_cli_install.py (file list only); they are context, not a wider scope.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (none)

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
