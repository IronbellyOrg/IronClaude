## Variant B Rebuttal (analyzer)

All file:line citations below were read this round with Read or Grep. Repo paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1591/`; skill paths sit under `src/superclaude/skills/`.

**Responses to criticisms**

From A (Round 1 and r2-A):
1. *FR-007 shared package import.* Conceded in Round 1; stands. Copy plus parity test (A FR-005).
2. *Line-2 `slots: elided` is self-declared and is an added non-blank line that FINAL compares* (r1-A, r2-A). CONCEDED in full. `qa.md:297` compares "the lines after the start-sha header and outside the slots", and "any ... added ... non-blank line is `issues`". The marker goes; each slot body becomes one elision line (A's form), and the guard decides on length, not on a label (C-004 below).
3. *EV-LOG is `.log` only.* Conceded in Round 1; stands (`.txt` plus line limits).
4. *`.md` rename churn.* COUNTER, now accepted by A (r2-A item 3): the LC name already allows `.(log|md)` (`sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20`).
5. *No pre-PR range check.* Conceded in Round 1; A's `/sc:pr-submit` check is adopted as a second site.
6. *FR-031 rests on UNVERIFIED OQ-5; no extension story.* OQ-5 is now settled, with a correction to my own text: `extra_paths` exist only in ledger mode (`_stage_inputs`, `vcs_plan.py:1639-1685`, used at `:1831-1836`); `/sc:git` path mode has none. FR-031's phrase "plus the package paths commit step 5 stages" is wrong: step 5's `git add -- .dev/tasks` (`commit-step.md:137`) stages more, but step 7 commits `--only` the pathspec file (`vcs_plan.py:1347-1354`), so the commit holds exactly `commit_paths`. The guard checks `commit_paths`, nothing else. Extension story: CONCEDED to A's rule table and kind registry.

From C (Round 1):
7. *Backup at closeout leaves a single-copy window; the pointer names no archive commit or manifest.* PARTLY CONCEDED. A commit cannot name an archive commit made later, so the pointer stays `raw: <spool path> sha256=`; the hash checks bytes wherever they are found (`saved-paths.txt` is written per save, `worktree_cleanup.py:4575-4578`). C's window is real for machine loss only; the cited lines are in git, so loss costs uncited lines. Concession: a reader returns `unavailable`, never `pass`, and the coordinator owns a failed or pending archive.
8. *A label is not validation; a renamed small stream escapes the suffix rule.* Label: conceded (item 2). Renamed stream: covered by A's E3 any-`.dev/` byte and line limit plus C's range budget, both adopted in Round 1.
9. *Planning uses filesystem size, not staged bytes.* COUNTER on the mechanism, CONCEDED for one mode. Path and ledger modes commit with `commit --only` and the pathspec file (`vcs_plan.py:1347-1354`), which takes work-tree content, and the candidate tree is built "with `paths` taken from the work tree" (`:1466-1467`). So `lstat` is the right size there and C's "read the index, never the working tree" would measure the wrong bytes. The pathless commit (`:1357`, `commit -F` with no paths) commits the index change set frozen at `:1289-1293`; there the guard must use index blob sizes (`ls-files --stage`, `:1082`). C is right for that mode only.
10. *Secrets reach the spool before any scan.* CONCEDED to A's redaction at capture. One token-shaped value in any stored file fails the whole save (`worktree_cleanup.py:4389-4406`), so refusing and leaving the raw in the spool (my Round 1 X-004 stance) blocks retire of the whole worktree. Redact, label the copy `redactions=<n>`, hash the redacted bytes.

**New evidence**

New facts, not cited in any earlier round:
- **NB1: the refusal list cannot hold the new rule.** `hits = [(p, w) for p, w in skipped_list if w in refusing]` (`vcs_plan.py:1305`) tests only skipped paths. A bulky log is kept, not skipped, and extras join after (`:1311-1312`). Adding `bulky-evidence` to `REFUSING_WHYS` would refuse nothing. The rule must be a new check over `commit_paths` after `:1312`, in all three modes.
- **NB2: byte source per mode** (item 9): `--only` commits work-tree content (`:1347-1354`, `:1466-1467`); pathless commits the index (`:1357`, `:1289-1293`). Between step 1 and step 7 a file can still grow. The candidate tree (step 4, `vcs_plan.py:1854-1865`) holds the bytes the commit must match, and `verify` classes a different commit tree as a rewrite (`commit-step.md:150`). So running the same rule over the candidate tree's blob sizes closes the gap.
- **NB3: a stage-plan refusal halts the run and goes to the owner.** A refused stage-plan appends `commit refused ... reason=` and STOPs `E-COMMIT-REFUSED` "with the owner choices" (`commit-step.md:145`); those are only `abandon` and `adopt`, with "no automatic retry in the same run" (`:58`). Retry is allowed only for named classes (`:152`), and an unsettled refused boundary blocks the managed archive with `E-ARCHIVE-BLOCKED` (`managed-workspace.md:52`). No variant gives `bulky-evidence` a repair path, so every refusal would cost an owner stop. The `hook-rewrite-evidence` precedent ("evidence rebuilt and no product re-review", `:152`) is the right model.
- **NB4: the saved prompt is sometimes resent as is.** An unfinished re-review means "send that saved prompt as the review, save no new one" (`qa.md:372`). An elided committed prompt cannot be sent as is. This partly REFUTES A's N6.
- **NB5: B's prompt glob misses a real path.** Defective prompts move to `<pkg>/artifacts/superseded-prompts/T<id>-prompt-<k>-<j>.md` (`qa.md:378`), which `.dev/**/retries/**/prompt-*.md` does not match.
- **NB6: grouping alone does not fix N1.** A unit's weight is its file count (`SaveUnit.files`, `worktree_cleanup.py:2931-2939`; `len(files)` at `:4317`), and the status read uses `--untracked-files=all` (`:1670`), so each ignored file is listed on its own (inferred, not run). Ignored files travel in one `ignored.tar.gz` split at 85 MiB (`:2609`, `:73-75`). A spool unit therefore needs weight 1 per spool folder, not just one group, or 250 files still overflow.

A's N1-N6, checked:
- N1 CONFIRMED (`worktree_cleanup.py:79`, `:2974-2981`), with NB6 as a correction to its fix.
- N2 CONFIRMED (`retry.md:205`, `:211`).
- N3 CONFIRMED (`worktree_cleanup.py:4389-4406`).
- N4 CONFIRMED (`:81-82`, `:2890`, `:2898-2903`).
- N5 CONFIRMED (`orca_worktree.py:1023`, `:1271-1273`, `:1532-1534`); `.pre-commit-config.yaml` has only `commit-msg` (`:83`) and `default_stages: [commit]` (`:165`).
- N6 PARTLY REFUTED. `qa.md:375` rebuilds the diff from git for a new re-review, but `:372` resends an existing saved prompt (NB4).

**Updated assessment**

- **A (updated: now the closest partner).** Steelman: A took the commit seam, the behavioural red and the `.md` naming. It found N1 (the 200-file limit) and N3 (one secret fails the whole save), which change two of my own Round 1 positions: never-drop needs a weight fix, and redaction beats refusal. Remaining gaps: its fix for N1 counts files (NB6), and its N6 overlooks the resend case (NB4). Neither A nor I had covered the owner stop (NB3) or the per-mode byte source (NB2).
- **C (updated: right on two mechanisms, wrong on placement and network).** Steelman: C's staged-bytes worry is correct for the pathless commit (NB2), and its "recovery can resend a saved prompt" is correct (NB4, `qa.md:372`). C's typed result, completeness flag and `unavailable`-never-`pass` are now shared ground. Its remaining dissent, a remote receipt before commit, would add a network failure to step 1. Every step-1 refusal there is an owner stop (`commit-step.md:145`), so an archive outage would halt every managed run. Its spool outside the checkout sits on the same disk as the worktree (`DEFAULT_OUT`, `worktree_cleanup.py:71`), so it buys no protection against machine loss without the remote copy.
- **B (self).** B keeps the root-cause frame and the seam, but this round corrects its FR-031 scope (item 6), its prompt marker (item 2), its X-004 stance (item 10) and its `-v`-first slice order (S0 calibration now comes first).

**Merged proposals for split and contested points**

SPLIT:
- **S-002.** FRs grouped by layer (kernel, guard, producers, backup) as in A. Each FR carries the B cause it cuts (C1-C8). Every AC is numbered, and each group opens with C's one-line outcome.
  `S-002: winner=hybrid confidence=75%`
- **C-001.** A plain-text header. For an LC file, lines 1-2 are `LC-<n> result:` and `argv:` as the template fixes them (`...simple_task.md:20`). Then come `exit code:`, `result: pass|fail|error|interrupted|not-run`, `complete: yes|no`, `kind=... kept=... of=...` and `raw: <spool path> sha256=... redactions=<n>`. Each kept block opens `@@ raw <a>-<b> sha256=<excerpt hash>`, and lines are copied verbatim so the `qa.md:75` substring rule holds. No JSON.
  `C-001: winner=hybrid confidence=75%`
- **C-003.** New summaries are `.md` wherever the producer's name pattern allows it, and new citations cite summary lines. Old files are never rewritten, so no citation map is needed. The ledger example and the four pinning tests change in the wording slice.
  `C-003: winner=B confidence=70%`
- **C-004.** The committed prompt keeps line 1 (the start sha) and the template lines verbatim. Each non-empty slot body becomes one line, `<<slot elided: name= sha256= lines= raw=>>`, and qa.md gains one sentence saying an elision line is slot content. The guard rule matches `prompt-*.md` under `retries/` and `superseded-prompts/` (NB5). It refuses a copy longer than the template's line count plus one line per slot plus a calibrated margin, so no marker is trusted. Resending a saved prompt (`qa.md:372`) sends the spool full copy after its sha256 matches. When that copy is gone, a fresh template-exact prompt is built as the next `j` (`qa.md:375`).
  `C-004: winner=hybrid confidence=75%`

CONTESTED:
- **X-001.** The spool is ignored `.dev/evidence/<owner-id>/` inside the worktree; B's package-folder id stays stable from `to-do/` to `done/`. In `split_for_limit` the spool is never droppable and weighs 1 per owner folder (NB6), and the overflow text names it. Tests pin 250 spool files, survival of the revert (`retry.md:211`) and the Q0 snapshot.
  `X-001: winner=hybrid confidence=80%`
- **X-002.** Backup comes after the commit, by the existing fail-closed archive at retire. No commit waits on the network, because a step-1 failure is an owner stop (`commit-step.md:145`). The coordinator owns a failed or pending archive and may run it early with the person's yes.
  `X-002: winner=hybrid confidence=75%`
- **X-003.** No change to the launch-level pre-push hook. Coverage comes from the stage-plan check (all three modes), the pre-commit hook, the `/sc:pr-submit` range check and the required CI range job.
  `X-003: winner=B confidence=80%`
- **C-008.** CI runs the same offline rule over every commit of `base..head`, with no archive credentials in a pull-request job. Any read-back is a later, separate, non-required job.
  `C-008: winner=B confidence=80%`
- **C-010.** A pending or failed backup never blocks a commit; it blocks retire, which already fails closed. A reader that needs raw bytes that are gone returns `unavailable`, never `pass`. FINAL does not return `issues` when the summary holds the cited lines (B FR-019). `bulky-evidence` becomes a retryable refusal: after `capture --from` moves the file, reconcile names `retry` with no product re-review (the `hook-rewrite-evidence` model, `commit-step.md:152`), so a refusal does not end in `abandon` or `adopt` (NB3).
  `C-010: winner=hybrid confidence=70%`

**Residual disagreements**

1. **The guard is a new check over `commit_paths` inside stage-plan, in path, ledger and pathless modes. It measures work-tree bytes under `--only`, index bytes when pathless, and runs again over the candidate tree.** Evidence: the existing refusal tests only skipped paths (`vcs_plan.py:1305`), and `--only` takes work-tree content (`:1347-1354`, `:1466-1467`).
2. **`bulky-evidence` must be retryable after `capture --from`; otherwise each refusal is an owner stop that also blocks the archive.** Evidence: `commit-step.md:58`, `:145`, `:152`; `managed-workspace.md:52`.
3. **No network or remote receipt on the commit path.** Evidence: a step-1 refusal STOPs with only `abandon` or `adopt` (`commit-step.md:145`, `:58`), so an archive outage would halt every managed run.
4. **No change to the launch-level pre-push hook.** Evidence: the claim script reports it "unsupported" when `core.hooksPath` is set (`orca_worktree.py:1271-1273`, `:1532-1534`), so it is not actor-independent.
5. **The spool weighs 1 per owner folder in the save limit, not its file count.** Evidence: the weight is `len(files)` (`worktree_cleanup.py:4317`) and the overflow check is `used > limit` (`:2979-2981`).
