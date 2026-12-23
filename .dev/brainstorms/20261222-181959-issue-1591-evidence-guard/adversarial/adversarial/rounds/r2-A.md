## Variant A Rebuttal (architect)

**Responses to criticisms**

From B:
1. *No commit-time choke point; `/sc:git` skips G2.* CONCEDED in full. The refusal moves into `vcs stage-plan` (B FR-031); A's G2 prose step is withdrawn. A's `/sc:pr-submit` range check stays as a second site, not as the commit control.
2. *Import-only red test.* CONCEDED. The red must show the old wiring accepting a sub-1000 KB raw log and an unelided prompt (B/C).
3. *Keeping `.log` hides raw-versus-summary.* CONCEDED on the facts. The LC evidence name already allows `.md`: `./artifacts/t<N>-lc<n>[-<slug>].(log|md)` (`sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20`, read this round). My churn claim was overstated: `ledger.md:259` is only an example line (`T1.AC1@./artifacts/t1-test.log:3`), and the grammar at `ledger.md:51` does not pin a suffix. `--keep-first` is still needed, because the LC line 1 and line 2 rule holds for `.md` too (same line 20).
4. *Redaction makes the hash describe output that never existed; it can alter fixture failure text.* COUNTER, with one concession. The archive fails the whole save when any saved file holds a token-shaped value: `secret = next(... first_secret(...))` then `return _fail(f"possible secret in {secret}")` (`scripts/worktree_cleanup.py:4389-4406`). An unredacted spool file therefore blocks the archive, and so blocks retire, of the whole worktree, tracked edits included. Refusing and leaving the raw in place (B, C) gives the same block. Concession: the header must say the spool copy is a sanitized derivative (`redactions=<n>`, hash over redacted bytes), as C asks.
5. *E4 SPOOL repeats the push hook's P6.* PARTLY CONCEDED. P6 covers governed pushes only; E4 is one table row that also covers a person and CI. Keep it, at zero design cost.

From C:
6. *Durability starts too late (A section 15).* COUNTER. The repo already treats gate output as disposable at retire: `NOT_SAVED_NAME_GLOBS = ("gate-*.log", "gate-*.txt")`, "gate output, deleted at retire" (`worktree_cleanup.py:81-82`). C's spool under `DEFAULT_OUT = "~/.local/state/worktree-cleanup"` (`:71`) sits on the same disk, so it does not survive machine loss either; only the remote copy does, and that is the archive A reuses. Concession: name an owner for a failed or pending archive (C-011).
7. *The guard measures bulk, not evidence validity; split small files pass.* PARTLY CONCEDED. Validity is FINAL's job (`qa.md:294-297`), not the commit guard's. But C's range budget and a header-presence check are real gaps; in A's design each is one rule row (A section 2, extension point b).
8. *Redaction changes the full-copy claim.* Same as item 4.
9. *Exact prompts are needed for recovery* (C, r1-C verified claim 5). REFUTED. The defective-prompt recovery builds a fresh template-exact prompt from `git diff <start sha> -- <files=>` (`qa.md:374-375`); it never resends saved slot bytes. Elided slots do not block recovery.

**New evidence**

All read this round with Read or Grep; none was cited in Round 1.

- N1 CONFIRMED, cuts against A and B: `SAVE_MAX_FILES = 200` (`worktree_cleanup.py:79`), and units outside the droppable class "use up the limit first"; when they exceed it, `split_for_limit` returns `overflow` (`:2970-2981`) and the save is refused. Making `.dev/evidence/` never-droppable (A FR-019, B FR-004) means a long run with more than about 200 create-exclusive spool files blocks retire. The merged spec must count the spool as one save unit (or pack it per scope) and test 250 spool files.
- N2 CONFIRMED: the retry revert domain excludes "every other `.dev/` path that is not named in the `files=` field" (`sc-implement-protocol/refs/retry.md:211`), and the domain comes from `git diff` of two snapshots (`:205`). A spool file is outside the revert unless an executor names it, which settles A's UNVERIFIED revert risk (A section 15) in favour of an in-worktree spool (X-001); A's survival test stays as a pin.
- N3 CONFIRMED: any saved file with a token-shaped value fails the whole archive (`worktree_cleanup.py:4389-4406`); see item 4. Bears on X-004 and X-002.
- N4 CONFIRMED: gate logs under `.dev/issues/<n>/` are never saved (`worktree_cleanup.py:81-82, 2890, 2898-2903`). House precedent: gate output is reproducible, not archive-critical (X-002, C-010).
- N5 CONFIRMED: the launch-level hook is installed by the claim script, which pins `L2_VERSION_LINE = "# launch-level-pre-push-version: 5"` (`sc-issue-protocol/scripts/orca_worktree.py:1023`) and reports "unsupported" when `core.hooksPath` is set (`:1271-1273, 1532-1534`). `.pre-commit-config.yaml` has no pre-push stage (Grep: no match). So C's chained check (X-003) needs a coordinated version bump in a second file and still never runs in a clone without a claim or with `core.hooksPath`. It is not actor-independent.
- N6 CONFIRMED: qa.md recovery rebuilds the diff from git (`qa.md:375`); see item 9 (C-004).

**Updated assessment**

- **B (updated: stronger).** Steelman: B found the one seam every protocol commit passes, and its R1 claim 4 (`vcs_plan.py:1642-1658`, package `extra_paths` joined after the refusal check) shows why the refusal must cover the union. B's concessions (FR-007 import, LC shape, `.txt`) leave its core sound. Remaining weakness: the line-2 `slots: elided` marker is self-declared and adds a non-blank line that `qa.md:297` compares; the elision line itself is the better marker. B and A now differ mostly in structure, not in behaviour.
- **C (updated: right on typing and tests, wrong on the network path).** Steelman: C keeps a summary from ever claiming a pass it cannot prove, and its range budget, result enum and behavioural red are now shared ground. C's own R1 concessions (network dependence, unmeasured caps, too-broad rename ban, planner check) narrow its dissent to durability. N4 and N5 weaken that dissent: the repo already discards gate logs at retire, and the push hook it wants to extend is not installed everywhere. C's outside-checkout spool shares the disk's fate, so it buys checkout-removal safety only, which N2 and the fail-closed archive already give.
- **A (updated).** A keeps its structural lead (rule table, kind registry, S0, S2 ordering) but loses the commit seam to B, the red test to C, and the `.log` naming to B. N1 is a real gap in A's own S2 that I must fix.

**Merged proposals for split and contested points**

SPLIT:
- **S-002.** Implementation-level FRs grouped by layer (kernel, guard, producers, backup) as in A, each FR tagged with the B cause it cuts (C1-C8), and every AC numbered; C's outcome statements become the one-line purpose above each group.
  `S-002: winner=hybrid confidence=70%`
- **C-001.** Plain-text header: the LC keep-first lines, then `argv:`, `exit code:`, `result: pass|fail|error|interrupted|not-run`, `complete: yes|no`, `summary: kind=... kept=... of=...`, `raw: <spool path> sha256=... redactions=<n>`; each kept block opens `@@ raw <a>-<b> sha256=<excerpt hash>`. No JSON block.
  `C-001: winner=hybrid confidence=70%`
- **C-003.** New summaries use `.md` where the producer's name pattern allows it (LC files per template line 20; new kinds), and new citations cite summary lines; old files are never rewritten, so old citations stay valid without C's citation map.
  `C-003: winner=B confidence=60%`
- **C-004.** Commit the template with each slot over 40 lines replaced by one `<<slot elided: name= sha256= lines= raw=>>` line; qa.md gains one sentence that an elision line is slot content; the full prompt stays in the spool; the guard refuses a prompt copy over the calibrated E2 limit whether or not it holds an elision line (no self-declared marker). Recovery needs nothing more (`qa.md:375`).
  `C-004: winner=hybrid confidence=70%`

CONTESTED:
- **X-001.** Spool at ignored `.dev/evidence/<scope>/` inside the worktree; S2 makes it never-droppable AND counts it as one save unit (or packs it per scope) so the 200-file limit (N1) cannot block retire; tests pin revert survival (N2) and a 250-file spool.
  `X-001: winner=A confidence=75%`
- **X-002.** Backup after commit, by the existing fail-closed archive at retire; no commit waits on a remote receipt. The coordinator is named owner of a failed or pending archive and may run `archive` early with the person's yes (`worktrees.md:19`).
  `X-002: winner=A confidence=70%`
- **X-003.** No change to the launch-level pre-push hook; coverage comes from the stage-plan refusal, the pre-commit hook, the `/sc:pr-submit` range check and the required CI job (N5).
  `X-003: winner=A confidence=80%`
- **C-008.** CI runs the guard offline over every commit of the range; no archive credentials in a pull-request job. An archive read-back may be added later as a separate non-required job once a safe credential route exists.
  `C-008: winner=A confidence=75%`
- **C-010.** A pending or failed backup never blocks commit; it blocks retire (already fail-closed). Any reader that needs raw bytes that are gone returns `unavailable`, never `pass` (C), and FINAL does not return `issues` when the summary holds the cited evidence (B FR-019).
  `C-010: winner=hybrid confidence=70%`

**Residual disagreements**

1. **No network or credential on the commit path (X-002, C-010).** Strongest evidence: a dispatched worker never runs the archive; `/sc:worktrees` is for a person, or the coordinator after the person's yes (`src/superclaude/commands/worktrees.md:19`), so per-commit backup needs a new writer role on the critical path.
2. **No change to the launch-level pre-push hook (X-003).** Strongest evidence: it runs only where the claim installed it and is "unsupported" when `core.hooksPath` is set (`orca_worktree.py:1271-1273, 1532-1534`).
3. **Spool inside the worktree (X-001).** Strongest evidence: the existing archive already saves ignored `.dev/` files and fails closed (`worktree_cleanup.py:13-15`), and the revert leaves unnamed `.dev/` paths alone (`retry.md:211`).
4. **One pure rule table and one kind registry as the extension point**, placed beside `vcs_plan.py` and imported by stage-plan, pre-commit and CI. Strongest evidence: `vcs_plan.py` imports only the standard library and its sibling `vcs_rules` (`vcs_plan.py:73-88`), so a sibling module is the only form all three sites can share.
5. **Redact the spool copy, labelled as sanitized (X-004).** Strongest evidence: one token-shaped value in any saved file fails the whole archive (`worktree_cleanup.py:4389-4406`).
