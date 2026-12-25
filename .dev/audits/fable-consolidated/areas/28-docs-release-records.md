# Area 28: Release test records under `docs/testing`

Part of the consolidated report `.dev/audits/fable-consolidated/CONSOLIDATED.md` (written 2026-12-25). This file holds 25 statements of the three audits about 18 files or subjects: audit 1 (cleanup audit of 2026-12-23) 12, audit 2 (code review of 2026-12-25) 0, audit 3 (three-pass cleanup audit of 2026-12-25) 13. Each statement appears here and nowhere else in the report.

Sub-issue: see CONSOLIDATED.md (Medium, feature). Issue text: `.dev/audits/fable-consolidated/issues/28-docs-release-records.md`.

Tags: VERIFIED = this report read the file and line again on 2026-12-25 and the claim holds. UNVERIFIED = the claim is a high finding or a delete, move or merge recommendation that this report could not confirm. NOT RE-READ = taken from the audit as written. Statements are sorted by grade inside each file.

### `docs/testing/v6.4.1/post-release-report.md`
Audits: 1, 3 · statements: 2 · strongest grade: broken reference · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1514** · audit 3 (Pass 3, Group 05: `docs/testing/` release records) · broken reference · `docs/testing/v6.4.1/post-release-report.md:120` · `docs/testing/v6.4.1/post-release-report.md:120` -> `docs/testing/v6.4.1/audit.log` (missing; Glob `docs/testing/**/audit.log` returns only the `master-51f0c9a1`, `v6.0.0`, `v6.4.0` copies) *[NOT RE-READ by this report]*
- **C-0138** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 08)) · look at · `docs/testing/v6.4.1/post-release-report.md` · release record; only `.dev/` and itself mention it by path; likely keep as history. *[NOT RE-READ by this report]*

### `docs/testing/v6.5.0/post-release-report.md`
Audits: 1, 3 · statements: 2 · strongest grade: broken reference · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1515** · audit 3 (Pass 3, Group 05: `docs/testing/` release records) · broken reference · `docs/testing/v6.5.0/post-release-report.md:103` · `docs/testing/v6.5.0/post-release-report.md:103` -> `docs/testing/v6.5.0/audit.log` (missing; same Glob) *[NOT RE-READ by this report]*
- **C-0139** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 08)) · look at · `docs/testing/v6.5.0/post-release-report.md` · release record; no outside path mention found; status partial; likely keep as history. *[NOT RE-READ by this report]*

### `docs/testing/v5.0.0/README.md`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1501** · audit 3 (Pass 1 and Pass 2) · low · `docs/testing/v5.0.0/README.md` · FLAG: STALE: add a short banner at the top saying the folder is the 5.0.0 record, that D04, D10, D11 and D13 describe commands removed since, and that 11 guides are still reused by `docs/testing/release/` through `reuse:` lines (so the folder must not be moved without updating those 45 lines). Evidence that settles it: the owner's decision on whether old test records stay under `docs/` or move to an archive. (full profile: `.claude-audit/pass2/batch-06.md`) *[NOT RE-READ by this report]*

### `docs/testing/v5.0.0/impact-validation/leandro.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1502** · audit 3 (Pass 1 and Pass 2) · low · `docs/testing/v5.0.0/impact-validation/leandro.md` · FLAG: MISPLACED: a dated task brief for one person, not a test guide; once issue 354 is confirmed closed, move it to the issue's record folder (for example `.dev/issues/354/`) or delete it, with no references to update. Evidence that settles it: `gh issue view 354 --repo IronbellyOrg/IronClaude --json state` (I could not run it; I have no shell). (full profile: `.claude-audit/pass2/batch-06.md`) *[NOT RE-READ by this report]*
- **C-0131** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 06)) · look at · `docs/testing/v5.0.0/impact-validation/leandro.md` · one-person instructions for issue 354; only `.dev/` records mention it; issue state not checked. *[NOT RE-READ by this report]*

### `docs/testing/v5.0.0/impact-validation/william.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1503** · audit 3 (Pass 1 and Pass 2) · low · `docs/testing/v5.0.0/impact-validation/william.md` · FLAG: MISPLACED: same as `leandro.md`: a dated task brief, to be moved to the issue's record folder or deleted once issue 354 is confirmed closed; the fixture string is historical data and needs no update. Evidence that settles it: the state of issue 354, and one run of `uv run pytest tests/pr_submit -q` after the move. (full profile: `.claude-audit/pass2/batch-06.md`) *[NOT RE-READ by this report]*
- **C-0132** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 06)) · look at · `docs/testing/v5.0.0/impact-validation/william.md` · same kind of one-off instructions; only outside mention is captured comment data in a test fixture (line 31). *[NOT RE-READ by this report]*

### `docs/testing/v5.0.0/user/D04-session-memory.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1504** · audit 3 (Pass 1 and Pass 2) · low · `docs/testing/v5.0.0/user/D04-session-memory.md` · FLAG: STALE: this guide describes things that do not exist: mark it at the top as covering removed commands, and decide whether the surviving part (`/sc:pm` reading `.superclaude/memory/`) needs a current guide, since the v6.4.0 manifest shows none. Evidence that settles it: the owner's answer on whether file memory is still a supported feature. (full profile: `.claude-audit/pass2/batch-06.md`) *[NOT RE-READ by this report]*
- **C-0133** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 07)) · look at · `docs/testing/v5.0.0/user/D04-session-memory.md` · tests `/sc:save` and `/sc:load`, whose command files are gone; historical record, listed at v5.0.0/README.md:38 *[NOT RE-READ by this report]*

### `docs/testing/v5.0.0/user/D10-sprint.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1505** · audit 3 (Pass 1 and Pass 2) · low · `docs/testing/v5.0.0/user/D10-sprint.md` · FLAG: STALE: this guide describes a command group that does not exist: either add a "removed in 6.0.0" banner (cheapest, keeps the v5.0.0 record whole) or delete it together with its README row and manifest entries. Evidence that settles it: the owner's rule for removed-feature guides inside a kept release record. (full profile: `.claude-audit/pass2/batch-06.md`) *[NOT RE-READ by this report]*
- **C-0134** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 07)) · look at · `docs/testing/v5.0.0/user/D10-sprint.md` · tests the removed `superclaude sprint` commands; historical record, listed at v5.0.0/README.md:44 *[NOT RE-READ by this report]*

### `docs/testing/v5.0.0/user/D11-roadmap-tasklist.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1506** · audit 3 (Pass 1 and Pass 2) · low · `docs/testing/v5.0.0/user/D11-roadmap-tasklist.md` · FLAG: STALE: this guide describes two command groups that do not exist: same action as D10 (banner or removal together with its README row and manifest entries), and both should be decided together. (full profile: `.claude-audit/pass2/batch-06.md`) *[NOT RE-READ by this report]*
- **C-0135** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 07)) · look at · `docs/testing/v5.0.0/user/D11-roadmap-tasklist.md` · tests removed roadmap and tasklist commands; historical record, listed at v5.0.0/README.md:45 *[NOT RE-READ by this report]*

### `docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1507** · audit 3 (Pass 1 and Pass 2) · low · `docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt` · FLAG - STALE - a 4,420-line generated log whose only unique content is its last 15 lines. Action: the owner decides whether to replace it with those lines plus a sha256 and update the 6 references. The owner's recorded rule for such files (memory file `long-generated-records-stay-out-of-git.md`, 2026-12-23) reads: "no files longer than 1000 lines kept out but only log files ir evidence, not code or planning docs. just generated artifacts". Whether that rule reaches back to already-committed release records is the open point. (full profile: `.claude-audit/pass2/batch-08.md`) *[NOT RE-READ by this report]*

### `docs/testing/master-51f0c9a1/audit.log`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0328** · audit 1 (.claude-audit/pass1/look-at/tracked-but-ignored.md) · look at · `docs/testing/master-51f0c9a1/audit.log` · tracked in git but also matched by .gitignore *[NOT RE-READ by this report]*

### `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0136** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 07)) · look at · `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md` · tests removed command-line pipelines; still cited by v6.4.0/user/D13-cleanup-audit-swarm-wizard.md:7 *[NOT RE-READ by this report]*

### `docs/testing/v6.0.0/audit.log`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0329** · audit 1 (.claude-audit/pass1/look-at/tracked-but-ignored.md) · look at · `docs/testing/v6.0.0/audit.log` · tracked in git but also matched by .gitignore *[NOT RE-READ by this report]*

### `docs/testing/v6.4.0/README.md`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0137** · audit 1 (.claude-audit/pass1/look-at/docs.md (batch 07)) · look at · `docs/testing/v6.4.0/README.md` · folder index for the 6.4.0 record; no file links to it; recommend keeping *[NOT RE-READ by this report]*

### `docs/testing/v6.4.0/audit.log`
Audits: 1 · statements: 1 · strongest grade: look at · Agreement: only audit 1 names this file.
- **C-0330** · audit 1 (.claude-audit/pass1/look-at/tracked-but-ignored.md) · look at · `docs/testing/v6.4.0/audit.log` · tracked in git but also matched by .gitignore *[NOT RE-READ by this report]*

### `docs/testing/`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
Re-read for this report (VERIFIED): `.gitignore:86` is `*.log`; three `audit.log` files are tracked (`master-51f0c9a1`, `v6.0.0`, `v6.4.0`).
- **C-1510** · audit 3 (Pass 3, Group 05: `docs/testing/` release records) · note · `audit.log` · **FLAG 3: `audit.log` is a required record file that git ignores.** `resolve.py:856` and `src/superclaude/skills/sc-post-release-protocol/SKILL.md:114-126,289-332` treat `audit.log` as part of the record; `.gitignore:86` ignores `*.log`. Result: three folders have it by force-add (`v6.0.0`, `master-51f0c9a1`, `v6.4.0`; `v6.4.0/post-release-report.md:154` says so), three do not (`v5.0.0`, `v6.4.1`, `v6.5.0`). Action: add an exception line for `docs/testing/**/audit.log` to `.gitignore`, or make the skill stop listing the file as a committed artifact. What settles it: whether the next run should commit it. *[NOT RE-READ by this report]*

### `docs/testing/master-51f0c9a1/`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1508** · audit 3 (Pass 3, Group 05: `docs/testing/` release records) · note · `docs/testing/master-51f0c9a1/` · **FLAG 1: no retention rule, and two guide generations with no reader.** Paths: `docs/testing/master-51f0c9a1/` (31 files) and the 36 guides under `docs/testing/v6.4.0/{user,sysop}/`. Evidence: 0 outside references to either guide set (search above); 87% overlap between them; the master manifest can never be picked (`"tag": null`, `resolve.py:459-461`). Action: write one retention rule (a short `docs/testing/README.md`, or a paragraph in `docs/developer-guide/release-procedure.md` near line 264) that says which folders are live, which are history, and when a history folder moves to an archive tag. If `master-51f0c9a1` is archived, first repoint `docs/getting-started/upgrading.md:44,414` and replace the pointer `docs/testing/v6.4.0/sysop/E11-worktree-cleanup.md` with the guide text. What settles it: the owner's answer on whether "stay as history" means "in the working tree for good". *[NOT RE-READ by this report]*

### `docs/testing/release/`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
Re-read for this report (VERIFIED): 41 `reuse:` lines in 10 files of `docs/testing/release/` point at `docs/testing/v5.0.0/` (the audit counted 38 lines in 9 files).
- **C-1509** · audit 3 (Pass 3, Group 05: `docs/testing/` release records) · note · `reuse:` · **FLAG 2: the live release test depends on the oldest folder.** 38 `reuse:` lines in 9 files of `docs/testing/release/` point at 11 guides of `docs/testing/v5.0.0/` (`D03`, `D05`, `D06`, `D07`, `D08`, `D09`, `D12`, `D14`, `D16`, `E01`, `E02`), although `master-51f0c9a1` and `v6.4.0` hold newer versions of the same guides. `release/README.md:90` admits every expected value there is stale. Pass 2 recorded the dependency for `v5.0.0/README.md` (it said 45 lines; my anchored count is 38 plus one example). New here: the newer generations are bypassed, so `v5.0.0` is the one history folder that cannot be archived. Action: either copy the reused "Do" blocks into the `release/` step files, which frees `v5.0.0`, or state in the retention rule that `v5.0.0` is a live dependency. What settles it: a decision on whether step files may depend on a release record. *[NOT RE-READ by this report]*

### `docs/testing/v5.0.0/user/D12-reflect.md`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1511** · audit 3 (Pass 3, Group 05: `docs/testing/` release records) · note · `v5.0.0` · **FLAG 4: "history, never edited" is contradicted in `v5.0.0`.** `tests/skills/test_model_alias_policy.py:376-381` fails if `docs/testing/v5.0.0/user/D12-reflect.md` contains `claude-opus-4-8`, and `docs/testing/v5.0.0/user/D07-pr-submit.md:3` carries a later-added banner (issue 1102). Action: reword `release/README.md:90` and the "stay as history" sentences to say what is actually allowed (banners and model-name fixes), or drop the test. Impact: wording only. *[NOT RE-READ by this report]*
