# Adversarial Debate Transcript

## Metadata
- Depth: deep
- Rounds completed: 3 (Round 1 parallel statements, Round 2 sequential rebuttals, Round 2.5 invariant probe, Round 3 final arguments)
- Convergence achieved: 100% (26 of 26 diff points agreed by at least 2 of 3 advocates after Round 3; 3 invariant-level sub-disagreements in Round 3 settled 2 of 3)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (variant-A, variant-B, variant-C; blind: advocates saw no model names; they argue as architect, analyzer and backend)
- Taxonomy coverage: L1 surface 2 points, L2 structural 10 points, L3 state-mechanics 14 points (all covered; no forced round needed)
- Source files: advocate statements are the unedited files `rounds/r1-*.md`, `rounds/r2-*.md`, `rounds/r3-*.md`; the Round 2.5 table is `invariant-probe.md`; the consensus snapshot after Round 2 is `rounds/consensus-after-r2.md`

## Round 1: Advocate Statements

### Variant A Advocate (architect)

**Position**

Variant A should be the base of the merged spec. It is the only variant whose design has named extension points (a new summary kind is "one summarizer function, one registry row and one fixture test", A section 2; a new guard rule is "one row in the rule table", FR-010, NFR-007), one pure decision shared by every guard site (A section 2, FR-012), and a rollout that measures thresholds before it enforces them (S0) and makes the archive safe before any producer writes to the spool (S2). Two things from B must replace parts of A: the guard must sit inside `vcs stage-plan` (B FR-031), and the pure policy module must live where that helper can import it. C contributes a stronger red test, typed result states and wider producer coverage, but its network-gated commit model should not be adopted.

**Steelman of Variant B**

B is the best-grounded variant. Its root-cause table (C1-C8) ties every requirement to the link it cuts. It found the strongest single fact in the debate: `vcs stage-plan` is the first step of every `/sc:implement` commit and of `/sc:git`, so a refusal there happens before any commit exists, with no amend or reset needed (B FR-031, U-007). It proves why "ignore package logs" is a trap: an ignored path is skipped without a refusal (U-006). Its prompt rule EV-PROMPT refuses an unelided saved prompt at any size by checking a content marker, which no size threshold can match. It is also the leanest: one CLI verb, one rule module, and a slice order that ships the biggest single cut (`-v`) first and independently.

**Steelman of Variant C**

C treats the summary as a claim that must stay provable. Its manifest has per-member SHA-256, a `capture_complete` flag, and a result enum with `interrupted`, `skipped` and `not-run`, so an interrupted or partial stream can never read as a pass (U-009). It insists on a behavioral red test: a 400 KiB log and a full prompt, both under the old 1000 KB limit, accepted by the old wiring; "a missing checker import alone is not an adequate red test" (C-013). It names owners for backup, recovery and reader failure (`unavailable`, never `pass`). Its producer table is the widest (28 rows), it catches renamed old raw blobs, and it lists file kinds (`.jsonl`, `.diff`, archives) that a `.log`-only rule misses.

**Verified claims**

Read in this session, read-only.

1. Launch-level pre-push hook is governed-only: an ordinary push "exits 0 at once and silently, without reading stdin". CONFIRMED, `src/superclaude/hooks/scripts/launch-level-pre-push.sh:7-10`. Supports A's alternative A5 and X-003; also shows C's "chain before the identity early return" changes the hook's documented stdin contract.
2. The same hook refuses only removed ignore lines and added `!` lines. CONFIRMED, `launch-level-pre-push.sh:448-449`. So A's plain added line `.dev/evidence/` (FR-001) passes.
3. P5 lists added paths of every commit (`log -c --no-renames --diff-filter=A`) and P6 refuses only `check-ignore` matches. CONFIRMED, `launch-level-pre-push.sh:642-647,661-677`. So a force-added spool file is already refused for governed pushes (A section 7 "Bonus"); re-allowed task logs pass it by design (B C7).
4. `vcs stage-plan` skips ignored paths silently: `REFUSING_WHYS = (DEV_COPY_PATH, OUTSIDE_REPO, PATH_UNREPRESENTABLE)` omits `IGNORED`. CONFIRMED, `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1008,1017,1178-1181`. B's U-006 holds; A's alternative A2 rejection is strengthened by it.
5. `vcs stage-plan` is step 1 of the `/sc:implement` commit and `--no-verify`, `SKIP=` and `--amend` are banned. CONFIRMED, `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:133,162`. This is why B's placement beats A's G2.
6. The git helper runs with `uv run --no-project`, and `vcs_plan.py` imports only stdlib and sibling `vcs_rules`. CONFIRMED, `src/superclaude/skills/sc-git-protocol/SKILL.md:54`, `vcs_plan.py:73-88`. Consequence: A's policy at `src/superclaude/evidence/policy.py` cannot be imported by the helper; it must live beside `vcs_plan.py` (installed with the skill) or be copied with a parity test.
7. `worktree_cleanup.py` runs `uv run --no-project` (line 38). CONFIRMED, `scripts/worktree_cleanup.py:38`. This grounds A's FR-005 parity copy of the secret patterns and REFUTES B FR-007's "one package module that both `worktree_cleanup.py` and capture import": the script cannot import the package.
8. Archive saves ignored `.dev/` files and fails closed (lines 13-15); only `.dev` and `.superclaude` paths are droppable (2894-2895); and what does not fit "is not saved ... and is deleted at retire". CONFIRMED, `scripts/worktree_cleanup.py:13-15,2894-2895`; `src/superclaude/commands/worktrees.md:17`. A's P14 and FR-019 are required, not optional, and S2 must land before producers.
9. The overflow refusal text names only "files outside .dev". CONFIRMED, `scripts/worktree_cleanup.py:4321-4325`. A's FR-019 already requires that message to also name spool files.
10. CI passes `-v` itself at `.github/workflows/test.yml:55,104,183`, and `addopts` holds `"-v"` at `pyproject.toml:108`. CONFIRMED.
11. FINAL compares the lines after the start-sha header and outside the slots (`qa.md:297`), and the copied-log-value rule is a substring test on the anchor line (`qa.md:75`). CONFIRMED, `src/superclaude/skills/sc-implement-protocol/refs/qa.md:75,297`. Verbatim plain-text kept lines (A, B) satisfy both directly.
12. C's spool root is the cleanup state folder `~/.local/state/worktree-cleanup` (`DEFAULT_OUT`). CONFIRMED, `scripts/worktree_cleanup.py:71`. The existing archive saves the worktree's `.dev/` only (lines 13-15), so a spool outside the checkout is NOT covered by it; C needs its new publish path for every byte.
13. `/sc:worktrees` is never run by a dispatched worker. CONFIRMED, `src/superclaude/commands/worktrees.md:19`.
14. `merge_guard.py` "only DECIDES. It does no I/O". CONFIRMED, `src/superclaude/pr_submit/merge_guard.py:10`.

**Key strengths claimed**

- **Extension scaffolding.** Kinds sit in one registry; "Adding a kind changes no other module" (FR-010). Rules and reviewed exceptions are table rows (section 7, X1 row mirrors `.gitignore:89`). Neither B (a fixed `--kind` list and a first-match rule list) nor C (contract prose, "exact new executable names are implementation-plan decisions") gives a maintainer one place to extend.
- **Pure core, thin I/O, one decision.** `policy.decide(...)` is pure (FR-012), modelled on a verified in-repo pattern (claim 14), so every guard site gives the same verdict by construction.
- **Calibrate before enforcing.** S0 sets E1-E3 "above the 99th percentile of non-raw files" over 60 commits. B and C pick 64 KiB / 256 KiB / 2 MiB without measurement (C itself marks its limits UNVERIFIED).
- **Correct slice dependencies.** S2 (never-drop) "must land before any producer writes to the spool"; claim 8 shows why: today a dropped file is deleted at retire. S5 guard wiring comes after S4 producers "so that in-flight runs get the helper before they get the refusal".
- **Least churn for consumers.** Summaries keep the `.log` name, so ledger grammar and pinned examples stay (section 5 citation rule); the LC shape is preserved by `--keep-first` (FR-003, U-003); the `argv:`/`exit code:` names are taken from the template on purpose.
- **Edge cases named and tested.** Add-then-delete inside a PR (AC-03), pure-move exemption (section 7), exit 2 fails closed (FR-013), spool survives the retry revert and Q0 snapshot (risk table, U-004), grounded in `retry.md:26` (".dev/ is not git-ignored, so Q0 and every snapshot include..." , read this session).
- **No network at run time** (NFR-004), with the reason grounded in claim 13: a worker cannot run the archive, so per-gate pushes (C) need a new writer.

**Weaknesses identified in B**

- FR-007 requires "one package module that both `worktree_cleanup.py` and capture import". Claim 7 refutes the premise: the script runs `--no-project`. B needs A's parity-copy approach.
- EV-PROMPT keys on line 2 `slots: elided`, but `qa.md:297` compares "the lines after the start-sha header ... with the reviewer template" (claim 11). A new line 2 is an added non-blank line, i.e. `issues`, unless qa.md wording changes; B's FR-024 does not state that change.
- EV-LOG matches `.log` only; a raw dump saved as `.txt` passes until 512 KiB. A's E1 covers `.log` and `.txt`.
- Renaming summaries to `.md` (FR-018, FR-021, FR-026) forces pinning-test and example churn that A avoids.
- No pre-PR range check before the first push: a bypassing person's commit is caught only by CI after the push. A's FR-017 catches it locally.
- FR-031's coverage depends on OQ-5, which B marks UNVERIFIED. No extension story: adding a kind or a rule is not specified as a bounded change.

**Weaknesses identified in C**

- Commit eligibility waits on a remote read-back (FR-002, C-010, X-002). Every gate gains a network and credential dependency, and claim 13 shows workers cannot run the archive, so C must create a new writer role and make the coordinator publish after every batch: a new standing duty and a new failure mode on the critical path.
- The spool outside every checkout (X-001) is not covered by the existing archive (claim 12), so C rebuilds transport, manifest layout and resolve instead of reusing the one script all three variants agree to reuse.
- CI read-back needs archive credentials in a pull-request job (C-008); C itself says this must be isolated from untrusted code and that "no safe credential route" blocks rollout. A design whose mandatory gate can block its own rollout is fragile.
- Chaining a new check into the launch-level hook before its identity early return (X-003) changes the hook's stated contract, "exits 0 at once and silently, without reading stdin" (claim 1), in a versioned security script (line 2, version 5).
- "Stream-shaped content moved to a `.md`" detection is a heuristic with unmeasured false positives on legitimate decision records; C concedes "this is a backstop, not a claim to recognize every possible disguise".
- About 20 required JSON fields per summary with no named files, executables or test file names makes the spec hard to slice and hard to verify; several of its 28 producer rows are not shown to be bulky (its own "completeness beyond this table is UNVERIFIED").

**Concessions**

- A's red test is weak. "Before S1 it fails because `superclaude evidence` does not exist" is exactly the import-only red that C rejects. The merged test must be behavioral (C-013).
- A's G2 as a separate prose step in commit-step.md is the wrong seam. `vcs stage-plan` already runs first in every commit (claim 5); the refusal belongs there as a new refusal reason (B FR-031).
- A's kernel location breaks its own "one module, three sites" claim: the git helper cannot import `src/superclaude/evidence/policy.py` (claim 6). The pure policy must move beside `vcs_plan.py` (installed with the skill) and be called by the CLI, pre-commit and CI from there.
- A's blob-id exemption lets a copy of an old raw blob into a new path pass. C is right that only a true move (blob leaves its old path in the same range) should be exempt.
- Threshold-only rules let a 399-line raw log, or many split small logs, through. B's content marker for prompts and C's range budget address this; A has neither.
- A records only `exit code`, with no result enum. An interrupted run with exit 0 is not distinguishable. C's `interrupted`/`not-run` states are needed.
- A's redaction changes spool bytes, so the "full copy" is not byte-exact; this is a deliberate trade (the archive's secret scan would otherwise refuse the save), but it should be stated as such.
- A has no root-cause section; B's C6 (pre-commit never installed, likeliest cause of the 5 MB file) is the better justification for G3 being mandatory.

**Per-point positions**

- S-001: winner=none/hybrid confidence=60% reason=Open with A's decision table and follow it with B's root-cause table, so each decision names the cause it cuts.
- S-002: winner=A confidence=60% reason=Implementation-level FRs grouped by kernel, guard and producers map one-to-one onto slices and tests; C's outcome FRs cannot be checked as written.
- S-003: winner=A confidence=65% reason=The V / PS / UNVERIFIED legend separates "read here" from "copied from the producer search", which B's binary marking and C's absolute paths do not.
- C-001: winner=A confidence=65% reason=Plain verbatim lines under `@@ raw a-b` satisfy the `qa.md:75` substring rule directly; C's JSON-first header adds parse and schema load to every reader for little gain, though its `excerpt_sha256` per kept block is worth adding.
- C-002: winner=none/hybrid confidence=60% reason=Keep A's registry and cap, add B's `review` and `transcript` kinds as registry rows, and take C's typed counts for the pytest kind only.
- C-003: winner=A confidence=60% reason=Keeping the `.log` name leaves ledger grammar and pinned examples untouched; B's `.md` rename churns four pinning tests and C's citation map adds a resolver nobody needs if old files are never rewritten.
- C-004: winner=none/hybrid confidence=60% reason=A's per-slot elision line keeps FINAL's outside-slot comparison valid, and B's content check (refuse a non-elided prompt at any size) should be keyed on the elision line itself, not a new line 2 that `qa.md:297` would flag.
- C-005: winner=none/hybrid confidence=65% reason=A's CLI group and registry, but the pure policy must sit beside `vcs_plan.py` (B's location) because the helper runs `--no-project`.
- C-006: winner=none/hybrid confidence=70% reason=B's `stage-plan` refusal replaces A's G2 commit step; keep A's pre-commit hook, A's `/sc:pr-submit` pre-PR range check and the CI job; reject C's pre-push chaining.
- C-007: winner=none/hybrid confidence=60% reason=A's rule table as the structure, with rows for B's prompt marker check and C's `.jsonl`/`.diff`/archive suffixes; C's stream-shape heuristic at most advisory.
- C-008: winner=A confidence=70% reason=An offline CI guard needs no archive credentials in a PR job; C's own open question admits the credential route may not exist.
- C-009: winner=C confidence=60% reason=C's wider table should be the search list, but each extra row must be confirmed bulky and tracked before it becomes a requirement, as A and B do with their no-change lists.
- C-010: winner=A confidence=60% reason=The committed summary holds every cited line, so a local pointer until the fail-closed archive is safe; C's commit block on remote verification trades availability for an integrity gain the summary already gives.
- C-011: winner=A confidence=55% reason=Reusing the existing archive owner (person or coordinator at retire) adds no new duty; C's named reader and recovery roles are worth a sentence in risks.
- C-012: winner=A confidence=60% reason=Measure limits (S0) and make the archive safe (S2) before producers write; B's `-v`-first is compatible and can move to the front.
- C-013: winner=C confidence=75% reason=A red caused by a missing CLI proves nothing about the old wiring; the red must show the old path accepting a sub-1000 KB raw log and full prompt.
- X-001: winner=A confidence=70% reason=An ignored `.dev/evidence/` inside the worktree is already saved by the existing archive (`worktree_cleanup.py:13-15`); C's outside-checkout spool is not.
- X-002: winner=A confidence=60% reason=Backup at retire with fail-closed save avoids per-gate network; C's pre-commit verification is stronger only against machine loss before retire, which the summary already mitigates.
- X-003: winner=A confidence=75% reason=The hook is governed-only by design (`launch-level-pre-push.sh:7-10`) and already refuses force-added ignored paths; growing it adds risk without covering a person's commit.
- X-004: winner=A confidence=55% reason=Redaction keeps the archive save possible (its secret scan would otherwise refuse the whole save), but it must be stated that the spool is redacted, not byte-exact.
- X-005: winner=none/hybrid confidence=60% reason=Exempt a base-tree blob only when the same range also removes it from its old path (a true move); a copy to a new path is checked, as C says.
- X-006: winner=A confidence=70% reason=A one-line change to `_DROPPABLE_TOPS` handling in `split_for_limit` plus the overflow message fixes the loss path; C's new publish path duplicates the archive.

**Shared assumptions**

- A-001: QUALIFY. Safety must not depend on the helper being used: with the refusal in `vcs stage-plan` (commit-step.md:133), the pre-commit hook and CI, an agent that writes `> ./artifacts/x.log` is refused at commit, so the helper is a convenience path and the guard is the control.
- A-002: QUALIFY. Holds only if spool files are never droppable (today a non-fitting file "is deleted at retire", `worktrees.md:17`) and the committed summary holds every cited line; a hand-deleted worktree then loses only uncited raw lines.
- A-003: QUALIFY. Installed skills and the package ship by different routes, so the stage-plan check must not depend on `superclaude evidence` at all (policy beside `vcs_plan.py`, run `--no-project`), and a skill that names `superclaude evidence run` must STOP with a clear code when the verb is missing, never fall back to raw output in `artifacts/`.
- A-004: ACCEPT. A writes create-exclusive and never rewrites old files (FR-002, section 5 "Citations made before this change ... stay valid"), keeps the `.log` name, and the guard's base-tree exemption keeps old blobs passing, so old citations and pins keep resolving.

**Must adopt / must keep**

Must adopt from the other variants:

1. B: the guard as a new `vcs stage-plan` refusal reason (`bulky-evidence`, FR-031), with the pure policy module beside `vcs_plan.py` so the `--no-project` helper can import it.
2. B: the root-cause table (C1-C8), including C6 (pre-commit likely never installed) as the reason the CI job must be required.
3. B: a content rule for saved prompts that refuses a non-elided prompt at any size, keyed on the elision line so `qa.md:297` stays valid.
4. C: the behavioral red test (sub-1000 KB raw log and full prompt accepted by the old wiring) replacing A's import-only red.
5. C: typed result states (`pass`, `fail`, `error`, `interrupted`, `not-run`) and a completeness flag in the summary header, so an interrupted run never reads as a pass.
6. C: rename-into-new-path is not exempt; rows for `.jsonl`, `.diff`/`.patch` and archive suffixes; its wider producer list as the search list for the plan.

Must not drop from variant A:

1. The pure rule table plus kind registry as the single extension point (U-001, FR-010, FR-012, NFR-007).
2. S0 calibration before limits are enforced, and S2 never-drop before any producer writes to the spool (U-002, FR-019).
3. `--keep-first` and the `.log` file name, so the LC evidence shape, ledger grammar and pinned examples stay unchanged (U-003).
4. The spool-survives-revert and Q0-snapshot test (U-004) and the redaction parity test against `worktree_cleanup.py` (FR-005), which claim 7 shows is the only workable way to share the patterns.
5. The `/sc:pr-submit` pre-PR range check (FR-017) and exit 2 fails closed at every site (FR-013).

### Variant B Advocate (analyzer)

**Position**
Variant B is the best base because every requirement is tied to a traced cause (B section 1, C1 to C8), and the one place B puts the guard, `vcs stage-plan`, is the step every protocol commit already passes through, before any commit exists. That cuts the bulk at the real choke point with the smallest new surface. B should absorb A's calibration, `.txt` and line limits and LC-shape preservation, and C's wider producer table and content-shape checks. B should not absorb C's remote-receipt-before-commit model or C's change to the pre-push hook.

**Steelman of Variant A**
A has the cleanest long-term structure: one pure `policy.py` rule table that the three guard sites share, so they can never disagree (A section 2, NFR-007). Adding a kind or a rule means one row and one test (FR-010). A is the only variant that noticed the workflow LC evidence shape fixes lines 1 and 2 (`00_mdtm_template_simple_task.md:20`) and keeps it with `--keep-first` (A section 5, FR-003). Its S0 slice measures real `.dev/` file sizes before it sets any limit, which is the only evidence-based way to pick thresholds. It correctly sees that `worktree_cleanup.py` runs with `uv run --no-project` and so cannot import the package; it keeps a copy of the secret patterns plus a parity test (FR-005). Its rules also cover `.txt` and count lines as well as bytes (E1). It adds a `/sc:pr-submit` range check before the first push (FR-017).

**Steelman of Variant C**
C treats a committed pointer as a promise and makes that promise checkable. It uses an immutable manifest with per-member and per-part SHA-256 and a `capture_complete` flag, so an interrupted run can never prove a pass. It adds a result enum with `interrupted` and `not-run`, idempotent publishing, and a rule that the same identity with different bytes is a conflict (U-009). It names an owner for every operational duty (U-010). Its producer table is the broadest: 28 rows, each checked in live source, including the swarm event writer, issue-folder copies and adversarial transcripts. Its guard looks at content as well as names and sizes ("stream-shaped content moved to a `.md` or `.txt`"). It also sets a range budget, so a PR made of many small copies cannot slip past a per-file limit. Its red test is defined as a behavioral red, not a failed import (C-013). These are real gaps that A and B leave open.

**Verified claims**
All of these were read this session with Read or Grep.
1. CONFIRMED `launch-level-pre-push.sh:7-8`: "an ordinary push exits 0 at once and silently". `:2` shows `launch-level-pre-push-version: 5`, and `:4` says it is installed "by the claim". `:273-277` gives a 30-second total budget. So it is governed-only, versioned, and already time-boxed (supports B alternative E and works against C on X-003).
2. CONFIRMED `launch-level-pre-push.sh:647`: P5 lists added paths with `log -c --no-renames --diff-filter=A`. `:666-677`: P6 refuses only paths that `check-ignore` matches. Re-allowed package logs are not matched, so they pass (cause C7).
3. CONFIRMED `vcs_plan.py:1017`: `REFUSING_WHYS = (DEV_COPY_PATH, OUTSIDE_REPO, PATH_UNREPRESENTABLE)`, with no rule on size or file kind (cause C8). `:1180-1181` returns `IGNORED`, which is not in `REFUSING_WHYS`. The path is only skipped (`:1300`, `:1305`), so an ignored log would vanish with no message (B alternative B, U-006).
4. CONFIRMED, and it settles B's OQ-5: `vcs_plan.py:1642-1658` builds `extra_paths` as "the literal expansion of the package folder of a managed run" (`ls-files --cached --others --exclude-standard`). Those paths are joined to the commit set at `:1311-1312`, which runs after the refusal check at `:1305`. So package files are in the commit set today, but no refusal ever looks at them. FR-031 must check the union, as B already requires.
5. CONFIRMED `worktree_cleanup.py:2895`: `_DROPPABLE_TOPS = (".dev", ".superclaude")`. `:2976-2981`: `split_for_limit` already has a "fixed" class that is never dropped, with an `overflow` result. Classing `.dev/evidence/` as fixed is a one-line change of the kind FR-004 asks for (X-006). `:4243-4246`: dropped files "are never opened, hashed or scanned".
6. CONFIRMED `worktree_cleanup.py:38` (`uv run --no-project`) and `sc-git-protocol/scripts/vcs.py:3` (same). Neither can import the `superclaude` package. This refutes B's FR-007 wording "moves to one package module that both ... import" (see Concessions).
7. CONFIRMED `.github/workflows/test.yml:6-7` (pull_request to master, integration, staging) and `:55,104,183` (each pytest call passes `-v`). CONFIRMED `pyproject.toml:107-111`: `addopts` holds `-v`, `--strict-markers` and `--tb=short`.
8. CONFIRMED `.pre-commit-config.yaml:30-31` (`--maxkb=1000`). Grep found no `pre-commit` in `Makefile` and no file under `.github/` mentioning it (cause C6).
9. CONFIRMED `qa.md:297`: FINAL "compares the lines after the start-sha header and outside the slots with the reviewer template". The slots are at `:324-330`. A slot-elided copy is enough for FINAL, so C's remote fetch for comparison is not needed.
10. CONFIRMED `commit-step.md:133,137,162`: stage-plan is step 1, `git add -- .dev/tasks` is step 5, and `--amend`, reset and rebase are forbidden. `sc-git-protocol/refs/commit.md:23,34`: `/sc:git` also runs `vcs stage-plan`. One choke point covers both commit paths.
11. CONFIRMED `.gitignore:90-92`: line 90 is the owner-rule comment and lines 91-92 are the re-allows. CONFIRMED `launch-level-pre-push.sh:448-449`: a removed rule line or an added `!` line is refused, so the plain added line `.dev/evidence/` passes.

**Key strengths claimed**
- **Each cause gets its own cut (U-005).** B section 1 traces the 5.16 MB file through eight links, C1 to C8, and every FR names the link it cuts. B also shows that the 1000 KB check would not fix the volume even if it were installed: the mean gate log is about 960 lines and the mean prompt copy about 280 lines, and both pass a per-file limit (B section 1, "Why the 1000 KB check is not enough"). A and C do not explain why their thresholds sit where they do relative to that volume.
- **The guard sits at the real choke point (U-007, FR-031).** Verified claims 3, 4 and 10 show that stage-plan is step 1 of `/sc:implement` and of `/sc:git`, that it already returns `refused` with a reason, and that it already computes the package's paths. Adding one refusal reason there stops the commit before it exists. That matters because `commit-step.md:162` forbids amend and reset, so a refusal after the commit has no clean exit. A's G2 is a separate `check --staged` call that agents must remember to run. C's pre-push check fires only after the commit exists.
- **It ships by the same route as the skill.** `vcs.py` is a skill script run with `uv run --no-project` (claim 6). Putting the rule module beside it (`sc-git-protocol/scripts/vcs_evidence.py`, FR-030) means stage-plan can import a sibling file that is installed with the skill text. The existing `vcs_rules.py` single-source pattern (`refs/safety.md:3`) is the model. This partly avoids A-003 for the most important guard site, where A's package-only `superclaude evidence check` depends on the CLI version on the worker machine.
- **Its reason for keeping the re-allow is mechanical (U-006).** An ignored path is skipped silently (claim 3), so ignoring package logs would make evidence vanish with no message. A's reason (the pre-push hook refuses a removed line) applies only to governed sessions. C asserts the conclusion without the mechanism.
- **A marker the guard can decide on (FR-015, EV-PROMPT).** Line 2 `slots: elided` plus per-slot hashes give the guard a yes-or-no test for prompt copies of any size. FINAL still works because the comparison runs outside the slots (claim 9).
- **`--from` moves (FR-002, U-008).** When a raw file already sits in a package, the fix moves it rather than copying or deleting it, so the only copy is never lost while the refusal is being repaired.
- **Fail-closed backup with the smallest change (FR-004, X-006).** This reuses the existing never-drop class and overflow path of `split_for_limit` (claim 5).

**Weaknesses identified in A**
- A has no commit-time choke point: G2 is a new step added to the commit-step text, not a refusal inside the helper that computes the commit set. An agent using `/sc:git` instead of `/sc:implement` skips G2 entirely (A FR-016 covers only `/sc:implement`). Claim 10 shows `/sc:git` also runs stage-plan.
- The red test is weak (C-013). "Before S1 it fails because `superclaude evidence` does not exist" (A section 14) proves only that a module is missing, not that the old wiring accepts a bulky file.
- Keeping the `.log` name for summaries (A section 5, "The file name keeps its `.log` form") removes the one signal a human or the guard can see at a glance: name tells raw from summary. E1 must then rely only on size and lines. The LC shape already allows `.md` (`00_mdtm_template_simple_task.md:20`, `.(log|md)`), so a rename costs less than A suggests.
- Redaction in place (FR-005) changes the bytes, so `sha256=` describes a file that never existed as output. It also silently rewrites evidence, and a test fixture that builds a token-shaped string could have its failure text altered.
- E4 SPOOL ("always refuses `.dev/evidence/**`") repeats what P6 already does for governed sessions (claim 2), and for a person a force-add is a deliberate act. It is harmless but adds nothing new.

**Weaknesses identified in C**
- **Backup before commit (X-002) puts network, credentials and a coordinator round trip into every evidence-bearing commit.** C itself says the cleanup command "is not a worker-run command" (`worktrees.md:15-23`), and C makes a pending backup block completion. This adds an availability dependency to a problem whose cause is bulk in git history, not durability. Gate output is reproducible, and the committed summary keeps the cited lines.
- **CI reading the archive (C-008)** needs read credentials kept away from untrusted PR code, and C's own open question admits "If no safe credential route exists, block rollout". That makes the guard, which is the part that actually stops the bulk, depend on an unresolved credential design.
- **Chaining into the launch-level hook (X-003)** edits a version-5 security boundary that has a 30-second total budget (claim 1) and is installed only by a claim (`:4`). A person's push in an unclaimed clone would never run it, so it is not actor-independent in practice.
- **The spool outside the checkout (X-001)** is not reached by `archive_worktree`, which saves the worktree's `.dev` files (`worktree_cleanup.py:4232`). That forces the new publish path C requires, so a working backup is replaced with new code.
- **No grandfathering for renames (X-005)** gains nothing: git stores a blob once by its content, so re-adding an identical blob adds zero bytes to history. It also breaks the archive helper's package moves on legacy logs.
- **C has no named executables and no FR-level traceability** ("Exact new executable names are implementation-plan decisions"), and its acceptance criteria are bullets without ids. The spec cannot be checked line by line.
- **The schema weight** (about 20 JSON fields, anchors with `excerpt_sha256`, summary-line back-references) makes a small summary depend on a renderer that must compute its own line numbers before publishing. It also fails if anything reformats the file. That is fragile for evidence that agents cite by line.

**Concessions**
- **FR-007 is wrong as written.** `worktree_cleanup.py:38` and `vcs.py:3` both run with `--no-project` (claim 6), so neither can import a package module. A's copy-plus-parity-test (A FR-005) is the correct form.
- **B breaks the workflow LC evidence shape.** `00_mdtm_template_simple_task.md:20` fixes line 1 as `LC-<n> result:` and line 2 as `argv:`, and "the reviewer fails an evidence file that breaks any of these lines". B's header puts `evidence-summary: v1` on line 1, and FR-021 does not reconcile this. A's `--keep-first` (U-003) is needed.
- **EV-LOG matches only `.log`.** A raw dump saved as `.txt` or `.md` passes until 512 KiB. A's E1 (`.txt` plus a line limit) and C's stream-shape check close this.
- **EV-PROMPT trusts a self-declared marker.** A copy that writes `slots: elided` on line 2 but pastes the full diff anyway passes until EV-SIZE. A size or line limit must apply to prompt copies as well (A's E2).
- **B's thresholds (64 and 512 KiB) are not measured.** A's S0 calibration should come before the guard is turned on.
- **B has no range budget across commits.** Many small summaries or small logs in one PR are each under the limit. C's range budget addresses the volume shape that B's own root-cause table found (many files of about 960 lines).
- **`--from` (FR-002) should say what happens to the moved file's old path in the index** when it was already staged. B is silent on this.

**Per-point positions**
- S-001: winner=B confidence=60% reason=Putting the root cause first lets every later requirement be checked against the link it cuts; order is otherwise cosmetic.
- S-002: winner=B confidence=65% reason=FRs grouped by issue point and tied to causes are traceable; C's 12 outcome FRs and unnumbered ACs cannot be checked line by line, and A's are good but carry no cause.
- S-003: winner=A confidence=55% reason=A's V/PS/UNVERIFIED legend separates what was re-read from what was inherited more precisely than B's inline marks.
- C-001: winner=none/hybrid confidence=65% reason=Plain-text header and verbatim blocks (A and B) keep line citations and the `qa.md:75` substring rule simple; C's JSON block is fragile to cite by line, but its typed `result` enum (including `interrupted`, `not-run`) should become one header line.
- C-002: winner=none/hybrid confidence=60% reason=B's kinds (review, transcript, keep-whole files) plus A's `command` and `diff` kinds; the caps should be set by A's S0 measurement, not by any variant's guess.
- C-003: winner=B confidence=55% reason=Renaming summaries to `.md` is already allowed by the LC shape (`.(log|md)` at `00_mdtm_template_simple_task.md:20`) and lets the name tell raw from summary; A's lower churn is a real but smaller benefit.
- C-004: winner=B confidence=60% reason=Unconditional slot elision with a line-2 marker and per-slot hashes is decidable by the guard and enough for FINAL (`qa.md:297`); C's remote fetch adds a network dependency the comparison does not need.
- C-005: winner=none/hybrid confidence=60% reason=The rule module must sit where stage-plan can import it without the package (B, `vcs.py:3`), while capture and CI can use A's `superclaude evidence` CLI surface over that same module.
- C-006: winner=B confidence=65% reason=stage-plan refuses before the commit exists for both `/sc:implement` and `/sc:git`; add A's `/sc:pr-submit` range check as a second agent site, not C's pre-push chain.
- C-007: winner=none/hybrid confidence=65% reason=B's codes and prompt marker, plus A's `.txt` and line limits and X1 fixture exception, plus C's range budget; C's full schema validation in the guard is too heavy for round one.
- C-008: winner=B confidence=70% reason=An archive read-back in CI needs isolated credentials that C itself leaves unresolved, and the root cause (bulk in history) is fully addressed without it (A=B on this point).
- C-009: winner=C confidence=70% reason=C's 28 rows are each checked in live source and include writers that A and B list as UNVERIFIED or miss (swarm event writer, issue-folder copy, adversarial transcripts).
- C-010: winner=B confidence=60% reason=Keeping a failed or pending backup out of the commit path avoids an availability dependency, and B's FR-019 says exactly what FINAL may do when the full copy is gone; C's "pending is never pass" should still apply to any summary whose own result is unknown.
- C-011: winner=none/hybrid confidence=55% reason=The existing `/sc:worktrees archive` at retire is the backup (A and B), but C is right that a named owner for pending or failed archives is needed.
- C-012: winner=A confidence=60% reason=Calibrating first (S0) and making the archive safe before any producer writes to the spool is the correct order; B's `-v` first slice can still lead because it is independent.
- C-013: winner=none/hybrid confidence=60% reason=B and C both require a behavioral red (an old stage-plan returns `ok` for a sub-1000 KB log); C adds the useful index-versus-work-tree case; A's import red is inadequate.
- X-001: winner=none/hybrid confidence=75% reason=A and B agree on an ignored `.dev/evidence/` inside the worktree, which the existing archive already saves; C's outside location needs new publish code (`worktree_cleanup.py:4232`).
- X-002: winner=B confidence=65% reason=The cause is bulk in history, not durability, and gate output is reproducible; C's remote receipt before commit adds network and credentials to every gate, though C's risk of machine loss is real and argues for a named archive owner.
- X-003: winner=B confidence=70% reason=The hook is governed-only (`:7-8`), installed by a claim (`:4`), version-pinned (`:2`) and has a 30 s budget (`:273-277`); stage-plan plus CI covers every actor without touching it (A=B).
- X-004: winner=none/hybrid confidence=55% reason=Refuse (B and C) for content going to a committed or archived copy, but record a count without rewriting raw bytes; A's redaction makes the hash describe output that never existed.
- X-005: winner=B confidence=70% reason=Git stores identical blobs once, so an exemption by blob already in the base tree adds zero bytes and keeps archive-helper package moves working (A=B); C's rename rule gains no size protection.
- X-006: winner=B confidence=75% reason=`split_for_limit` already has a never-drop class and an overflow refusal (`worktree_cleanup.py:2976-2981`), so a one-class change is enough; C's separate publish path duplicates working, verified code (A=B).

**Shared assumptions**
- A-001: QUALIFY. The helper will be bypassed (`> ./artifacts/x.log`), so the spec must not rely on it. The guarantee comes from the stage-plan refusal (claim 4: package paths are already in the commit set) plus CI, and each refusal must print the exact `capture --from` fix.
- A-002: QUALIFY. Retire archives first and fails closed (`worktree_cleanup.py:13-15`), but removing a worktree by hand or losing the machine loses the spool. That is acceptable only because the committed summary keeps every cited line and the outcome. The spec must say so and name who resolves a failed archive.
- A-003: QUALIFY. Installed skills and the package ship by different routes. The guard's commit-time rule should live beside `vcs.py` (installed with the skill, `--no-project`). Skill text that names `superclaude evidence capture` must STOP with a clear error when the verb is missing, never fall back to raw output in the package.
- A-004: ACCEPT. All three variants leave old files unrewritten. The base-tree blob exemption (B FR-030, A section 7) means legacy logs in moved packages pass, and new citations take the new form only after the protocol wording lands (B slice S3 before S4).

**Must adopt / must keep**
Must adopt from the others:
1. A's `--keep-first` LC-shape handling (U-003, FR-003), so `00_mdtm_template_simple_task.md:20` line 1 and line 2 stay valid.
2. A's S0 calibration slice (U-002) before any threshold is enforced, and A's `.txt` coverage plus line limits (E1, E2) applied to prompt copies as well as the marker.
3. A's secret-pattern copy plus parity test (A FR-005) in place of B's FR-007 shared import.
4. A's `/sc:pr-submit` range check before the first push (A FR-017) as a second agent-side site.
5. C's producer rows that A and B lack (swarm event writer, issue-folder copy at `orca_worktree.py:481-527`, adversarial and cli-eval transcripts, pr-submit conflict evidence), each re-read before planning.
6. C's range budget across all commits of a PR, and C's result enum with `interrupted` and `not-run` as a summary header field, so an interrupted capture can never read as a pass.
7. C's definition of a behavioral red test, including the case where the work tree changes after staging.

Must keep from B:
1. The guard as a new `bulky-evidence` refusal reason in `vcs stage-plan` (FR-031), checking the commit set and the package `extra_paths` together, so a bulky commit is never created.
2. The root-cause table (C1 to C8) with each FR naming the cause it cuts, and the explanation of why a per-file 1000 KB limit cannot fix the volume.
3. The verified reason for keeping the `.gitignore` re-allow: ignored paths are skipped silently by stage-plan (`vcs_plan.py:1180-1181`, `:1305`).
4. `--from` as a move, never a copy then delete (FR-002), and FINAL's rule that a missing full copy is not `issues` when the summary holds the evidence (FR-019).
5. Unconditional slot elision with a line-2 marker and per-slot hashes (FR-015), kept compatible with `qa.md:297`.
6. The never-drop class for `.dev/evidence/` in `split_for_limit`, failing closed (FR-004), and no change to the launch-level pre-push hook (alternative E).

### Variant C Advocate (backend)

**Position**
Prefer Variant C's verified-backup contract, strengthened with Variant B's before-commit check and Variant A's shared policy design. A source commit must not claim durable evidence while its only complete copy remains in a disposable checkout. The price is delayed completion during an archive outage, not lost evidence or a false pass.
Sources for section and requirement citations below:
- Variant A, the shared-helper proposal: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/blind/variant-A.md.
- Variant B, the cause-linked proposal: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/blind/variant-B.md.
- Variant C, the verified-copy proposal: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/blind/variant-C.md.

**Steelman of Variant A**
Its strongest argument is operational simplicity: capture locally without network access, preserve readable evidence in the committed summary, and reuse existing closeout backup instead of adding a new publication dependency. Section 2 separates decisions from file/network operations, and the extension rule requires only one summarizer, one registry entry and one fixture. Section 7 checks every introduced commit, not merely the final files. Section 13 measures legitimate files before choosing limits and tests backup safety before switching producers. Those are real maintainability and rollout strengths, not merely a weaker version of C.

**Steelman of Variant B**
Its strongest argument is to stop the actual failure before a commit exists. Section 1 traces output volume through producer instructions, retry copies, staging and absent effective enforcement; section 3's before-commit refusal requirement (FR-031) targets the existing commit planner rather than assuming hook installation. Its test plan requires the old planner to accept the unwanted log, establishing the behavior that must change. Its small local capture contract preserves command exit status, and its no-ignore change protects evidence citations. This is the most direct preventive integration of the three.

**Verified claims**
- CONFIRMED: the existing push hook bypasses ordinary actors before reading push input; the identity-independent evidence check cannot live after that return. Actual control flow: /home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/hooks/scripts/launch-level-pre-push.sh:760-770.
- CONFIRMED: the commit planner's main refusal list contains generated-copy, outside-repository and unrepresentable-path reasons, not an evidence-size or evidence-kind reason. This supports B's proposed before-commit integration, not a claim that it already exists: /home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1005-1020.
- CONFIRMED: an ignored path is classified separately from those refusal reasons. Hiding package logs through ignore rules is not equivalent to rejecting a bad commit: /home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1178-1189, read together with the refusal list above.
- CONFIRMED: cleanup splits kept and dropped units before constructing its saved-file lists; checks then operate on kept paths. It is not already a complete-evidence publication contract: /home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/worktree_cleanup.py:4319-4347,4363-4375.
- CONFIRMED: saved-prompt comparison excludes filled slots, but the producer must preserve the exact prompt and recovery can resend a saved prompt. A and B are right about the comparison scope; retaining only the template is not the whole consumer contract: /home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/qa.md:294-298,367-374,379.
- CONFIRMED: the existing test workflow runs for pull requests to the release, development and staging branches; this confirms a wiring surface, not whether a future evidence check is required by repository settings: /home/coder/workspaces/worktrees/IronClaude/issue-1591/.github/workflows/test.yml:3-7.
- CONFIRMED: cleanup already names the proposed evidence repository and local state root, uses 85 MiB parts, and excludes gate-log names. Those existing constants do not establish the proposed per-run receipt interface: /home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/worktree_cleanup.py:69-82.
- UNVERIFIED: live archive permissions, private-reader access and required-check settings were not probed; this assignment permits source reads only. No failed source lookup was hidden, and no source claim above required a missing file.

**Key strengths claimed**
- Retrying publication does not create another attempt or overwrite evidence. The safe-retry requirement says, "Different bytes under the same identity are a conflict, not an overwrite" (C, Functional requirements, FR-005). Operations explicitly recover a crash after remote success but before local receipt. Exclusive filenames in A and B prevent replacement but do not establish this retry contract.
- A verified copy is not a passing run. C's Summary and archive contracts say, "A verified receipt proves that every declared captured byte is backed up, not that execution completed." The separate capture-completeness flag, interrupted result, nullable counts and tested-tree identity prevent incomplete output or dirty inputs from being presented as a clean pass (FR-003, FR-004, FR-006).
- References are portable and checkable. The archive contract pins a commit, manifest and exact member bytes; the helper boundary returns checked bytes or a typed failure. Operations require readers to return "unavailable, never pass" when retrieval fails (FR-002, FR-011). This protects readers after package movement and machine loss.
- Trust stays narrow. Workers submit bytes, not archive-writer shell commands; only the designated writer publishes, while local policy checking remains offline. This avoids giving every producer archive-write access (C, helper boundary and operations, FR-002, FR-008).
- Small files cannot multiply without limit. C checks introduced blobs across the entire range and imposes an aggregate budget, alongside summary validation and content checks (Mechanical enforcement, FR-008). It also requires a real old-behavior failure, not an absent import, in its acceptance test plan.

**Weaknesses identified in A**
- The durability promise starts too late. Section 15 accepts loss of "excess raw lines" if a checkout disappears before archival; those lines include full prompts and omitted failures that a later investigation may need. A committed local pointer is not a verified remote reference.
- The guard measures bulk without requiring valid evidence. The policy signature receives path, size and line facts, not outcome or archive validity (section 10, FR-012). Small copied prompts, repeated small logs and disguised streams can pass its individual thresholds.
- The red-test definition proves missing functionality, not the original defect: section 14 says it fails because the new command "does not exist." B's planner test and C's old-wiring test establish actual acceptance of unwanted evidence instead.
- Automatic redaction changes the full-copy claim. Section 10's secret rule hashes redacted bytes (FR-005); that can be a safe derived record, but it is no longer the exact original prompt. The summary must distinguish a sanitized derivative from original execution input rather than treating them as interchangeable.

**Weaknesses identified in B**
- Backup at closeout leaves the same single-copy window as A. The pointer requirement (section 3, FR-005) has no immutable archive commit or manifest, so finding a saved filename is also part of the reader's recovery burden.
- A label is not validation. The prompt rule accepts a second-line marker saying the slots were elided (section 3, FR-030), without checking whether the rest actually contains a copied full prompt. A small renamed stream is outside its log suffix rule.
- Early planning uses filesystem size, not necessarily the staged bytes that will be committed (section 4, NFR-001). Keep the planner check, but make the final index-based check authoritative when staged and working files differ.
- Secret handling is deferred for the full copy. Section 3 scans the summary before writing (FR-007), while raw material is scanned by later archival; a secret absent from the selected summary can therefore enter the durable local spool first.

**Concessions**
- C is a larger operational change. A and B avoid network dependence until closeout; C blocks evidence-dependent commits during an outage. Before enforcing it, prove writer access, read-only reviewer access and a safe CI credential path, exactly as C's open questions require.
- C omits B's strongest preventive integration: the existing commit planner. A pre-push refusal is too late to prevent the local bulky commit. Add B's planner check and keep C's final staged-byte validation.
- C's generic capture interface does not clearly return the underlying command's exit status. Adopt the explicit propagation required by A's command-runner requirement and B's capture requirement; represent capture/publication failure separately from command failure.
- C's hard file and range limits are not measured. Its metadata and per-member/part lists can themselves strain the 200-line cap, while excluding ordinary command checks from its named kinds leaves an adapter gap. Adopt A's calibration and define a compact canonical rendering plus a generic check outcome before freezing the schema.
- C's old-blob rename ban is too broad for legitimate whole-package completion moves. Allow a verified package move that introduces no new raw content, while rejecting reuse of an old raw blob as new evidence. A and B expose this real compatibility requirement.
- C must not imply that all saved-prompt slots require template comparison: existing comparison excludes slots. Its advantage is preserving exact input for recovery and audit, while retaining that established comparison scope.
- Content-shape detection cannot reliably recognize every disguised stream. C itself admits this limit; acceptance tests must pin concrete detections and legitimate authored-text cases, not promise universal recognition.

**Per-point positions**
S-001: winner=B confidence=72% reason=The cause-first presentation explains which failure each requirement prevents before asking readers to accept a larger design.
S-002: winner=none/hybrid confidence=86% reason=Keep C's outcome requirements but give its detailed contracts and acceptance checks B-style traceable identifiers.
S-003: winner=none/hybrid confidence=80% reason=A's explicit read-versus-inventory labels and C's absolute source citations serve different useful purposes and should coexist.
C-001: winner=C confidence=90% reason=Typed status, source identity and archive references support machine validation that the four-line formats cannot express reliably.
C-002: winner=none/hybrid confidence=82% reason=Keep C's honest result and count types but add B's generic check coverage and calibrate the cap before freezing it.
C-003: winner=C confidence=90% reason=Outcome-line citations plus explicit original-line mapping preserve meaning without pretending shortened files retain old line numbers.
C-004: winner=C confidence=85% reason=Retrievable exact prompts support both recovery and audit, provided template comparison still excludes filled slots as the current contract requires.
C-005: winner=none/hybrid confidence=84% reason=Use C's capture/publication/reading boundaries with A's shared installed-package surface rather than scattering policy beside one protocol.
C-006: winner=none/hybrid confidence=93% reason=B's early planner refusal should join C's actor-independent push and CI checks, with the actual index checked before committing.
C-007: winner=C confidence=86% reason=Schema validation and aggregate introduced-blob budgets close small-file and renamed-stream gaps, although detection rules and exceptions need positive fixtures.
C-008: winner=C confidence=83% reason=A committed receipt should be checked against the archived bytes independently, but a safe read-only credential route is a rollout prerequisite.
C-009: winner=C confidence=85% reason=C's producer-and-consumer table addresses recovery readers and ignored outputs rather than equating ignored files with durable backup.
C-010: winner=C confidence=88% reason=Blocking affected evidence commits preserves the verified-reference promise while a pending local record still truthfully records failure.
C-011: winner=C confidence=88% reason=Named publication and recovery owners plus bounded batch retries provide a usable operating contract instead of an implicit closeout dependency.
C-012: winner=none/hybrid confidence=89% reason=Run A's calibration before C's schema freeze, then ship working readers and producers before mandatory enforcement.
C-013: winner=none/hybrid confidence=95% reason=B's old-planner acceptance test and C's real-entry-point rejection test both demonstrate the defect, unlike a missing-command failure.
X-001: winner=C confidence=87% reason=A spool outside project checkouts survives ordinary checkout disposal, although remote verification is still needed against machine loss.
X-002: winner=C confidence=90% reason=Backup before committing is the only proposed ordering that makes a committed full-evidence reference durable at creation.
X-003: winner=none/hybrid confidence=76% reason=Keep C's universal push coverage through a separately tested composition layer while preserving the identity guard's authority and input contract.
X-004: winner=C confidence=89% reason=Refusing suspected-secret publication preserves the distinction between original input and sanitized derivatives without silently changing archived evidence.
X-005: winner=none/hybrid confidence=92% reason=Allow verified whole-package moves with no new raw content but do not exempt arbitrary new evidence references merely because their bytes once existed.
X-006: winner=C confidence=86% reason=Share transport and checking internals but keep complete-run publication separate from cleanup's deliberately dropping lifecycle.

**Shared assumptions**
A-001: QUALIFY. Producer adoption needs an installed-capability check and coverage tests, while the independent guard must still reject prohibited bytes written without the helper.
A-002: REJECT. Checkout removal and machine loss cannot be assumed away, so C requires an outside-checkout spool and verified remote backup before evidence-dependent commits.
A-003: QUALIFY. Matching installed instructions and helper capabilities must be demonstrated before producer rollout, with an explicit blocking compatibility error instead of raw-output fallback.
A-004: QUALIFY. C's preserved old records and citation maps need end-to-end tests across in-flight retries, exact prompt recovery and legitimate package moves before compatibility can be claimed.

**Must adopt / must keep**
Adopt from the others:
- A's one shared policy implementation with thin hook adapters and a small summarizer registry (section 2 and maintainability requirement, NFR-007).
- A's measured-limit calibration before enforcement (section 13, first rollout slice), without using measurements to permit raw streams as ordinary decision records.
- B's refusal in the existing commit planner before a commit exists (section 3, FR-031), paired with authoritative staged-byte checking.
- A's explicit test that retry recovery preserves the full spool (section 15), and both variants' explicit underlying-command exit-status propagation (A FR-003; B FR-002).
- A and B's legitimate old-package move compatibility, narrowed to actual moves rather than any reuse of an old blob (A acceptance criterion AC-03; B AC-5).
Keep from C:
- Verified immutable archive receipts before affected evidence is commit-eligible, with an outside-checkout spool and independent read-back (FR-001, FR-002).
- Same-identity/same-bytes retry reuse, conflict on changed bytes, and crash-after-publication recovery without rerunning execution (FR-005 and operations).
- Interrupted and unknown outcomes, typed nullable counts, tested-tree identity and explicit capture completeness; copying bytes successfully never proves a passing test (FR-003, FR-006 and contracts).
- Actual summary outcome lines, exact archived prompts and unambiguous citation maps; digests never replace reading the evidence (FR-004, FR-011, FR-012).
- Independent actor coverage, introduced-blob range budgets, safe refusal and checked retrieval, with archive credentials kept out of producers (FR-008 and operations).
No tests, commands, live permission probes or infrastructure changes were run; archive access and required-check settings remain unverified rollout risks.


## Round 2: Rebuttals

### Variant A Rebuttal (architect)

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

### Variant B Rebuttal (analyzer)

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

### Variant C Rebuttal (backend)

**Responses to criticisms**
1. **Network before commit and a new coordinator duty (both rounds): CONCEDED.** C's publication-before-commit requirement, in /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/blind/variant-C.md:16, requires a new writer interaction. Existing cleanup forbids worker execution and requires permission for that worktree (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/commands/worktrees.md:19-23). Withdraw mandatory remote verification before commit; retain explicit ownership and honest backup status.
2. **Outside-checkout storage duplicates backup and shares machine-loss risk: CONCEDED.** Accept the ignored in-worktree spool and existing archive. A different local directory does not establish a second machine or failure domain; C's stronger durability promise depended on its separate publisher, which I withdraw.
3. **Archive credentials in pull-request checks can block rollout: CONCEDED.** Make the history guard offline, with no archive credentials. Verification of stored bytes belongs to authorized archival and later retrieval, not the required pull-request job; a local pointer must not claim an already verified remote copy.
4. **Push-hook chaining changes a security contract and misses unclaimed clones: CONCEDED.** Withdraw the composition layer, not merely its placement. Use the commit planner, local commit hook, pre-submission range check and required CI range check instead. The independent-actor outcome survives without changing the launch hook.
5. **Unmeasured stream detection and arbitrary limits: CONCEDED in part.** Do not block authored records using an uncalibrated resemblance test. Keep concrete file-kind rules, prompt bounds, positive fixtures and a measured aggregate budget; unknown formats must not be interpreted as passing evidence.
6. **Heavy JSON, self-numbered anchors and formatting fragility: CONCEDED.** Drop the mandatory JSON block and renderer-computed back-references. Keep plain-text typed outcomes, completeness and copied outcome lines; C's useful invariant is that an interrupted capture cannot prove pass, not its serialization (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/blind/variant-C.md:41-50).
7. **No checkable requirement map, unnamed helpers and overbroad producer mandates: CONCEDED.** Number every acceptance check, name existing integration points, and link requirements to causes. Treat the wider producer table as an inspection inventory: require a change only after confirming bulky output and its readers, not merely finding a writer. Accept the shared rule module beside the planner and the small summary-kind registry.
8. **Overbroad rename ban breaks legacy package moves: CONCEDED.** Allow verified whole-package moves with unchanged bytes; withdraw a blanket ban justified only by a new pathname. An old blob is still not proof of a newly executed attempt, which is a summary-truth requirement rather than a size-rule exception.
9. **Exact prompts are unnecessary because recovery rebuilds them (A): REFUTED as a universal claim.** New recovery constructs a diff, but unfinished recovery explicitly resends the existing saved prompt (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/qa.md:374-375). B's revised checked-spool resend preserves that case; remote fetching for ordinary template comparison is unnecessary. If the full input is gone, a new review is a new identity, not an exact replay.
10. **Secret refusal strands cleanup, while redaction changes evidence: CONCEDED with a boundary.** One suspect saved file refuses the whole archive (/home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/worktree_cleanup.py:4390-4406). Accept a sanitized spool copy, labelled `redactions=<n>` and hashed after redaction; never call it the exact original or silently resend it as original input. No silent overwrite of an earlier attempt.
11. **Index-only checking measures the wrong bytes in some modes (B): CONCEDED and corrected.** Named-path commits use `--only`, while pathless commits use the index (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1289-1293,1347-1357). Adopt B's per-mode sources and candidate-tree check, not C's blanket index rule.
12. **A new publisher duplicates cleanup's never-drop mechanism; ordinary refusals demand owner action: CONCEDED.** Reuse cleanup with a never-drop spool class weighing one per owner folder. Make the bulky-evidence refusal repairable through the existing later-run retry pattern, without changing product review or allowing an automatic same-run commit loop. Pending backup still is not verified storage.

**New evidence**
- **B's new refusal-placement claim (NB1): CONFIRMED.** The refusal filter sees only skipped paths; the actual commit paths are assembled afterward. The new guard must check that assembled list, not add an entry to the existing refusal tuple (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1302-1312).
- **B's owner-stop and retry claim (NB3): CONFIRMED.** Ordinary refusals stop; an evidence-only rebuild permits a later flagged retry without product re-review, not an automatic same-run retry (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:145-152).
- **B's resend claim (NB4): CONFIRMED; A's rebuild-only conclusion (N6): REFUTED as universal.** The resend instruction is at line 374, not line 372 in the current file; the new-diff instruction is at 375 (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/qa.md:372-375). This is a citation correction, not a missing consumer.
- **B's superseded-prompt coverage claim (NB5): CONFIRMED.** The current move instruction is at line 379, not 378; it names a different folder and a task-prefixed filename. Match both locations and names (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/qa.md:379).
- **NEW repository fact 1, skipping precedes the save limit: CONFIRMED.** An explicit skip puts a path in the leaving set before any never-drop classification (/home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/worktree_cleanup.py:4312-4320). Weight one and never-drop alone do not prevent spool loss; reject skips intersecting protected spool folders unless a separate verified copy is established. Do not disguise deliberate evidence disposal as a successful complete archive.
- **NEW repository fact 2, copied bytes already get checked: CONFIRMED.** Cleanup checks the copied-file digest and separately checks the ignored archive's complete member names and member digests (/home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/worktree_cleanup.py:4531-4562). C's check-after-capture invariant can reuse this mechanism rather than require a replacement publisher.
- **Verification limits.** No tests, commands, live permissions or required-check settings were inspected. Source reads establish these branches, not runtime success. The first output edit was blocked by the freshness check; reading the output and retrying resolved it without changing another file.

**Updated assessment**
- **A, steelman first:** measured limits, one shared decision table and archive safety before producer rollout give the smallest maintainable rollout. Its revised plain-text contract now retains C's important status distinctions (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/rounds/r2-A.md:38-56). Updated judgment: accept its architecture, but reject its universal rebuild-only recovery claim and strengthen never-drop against explicit skips.
- **B, steelman first:** checking exactly the prospective commit paths and identifying the later-run repair route addresses the real failure without another storage system. Its checked-spool resend and missing-copy replacement preserve distinct recovery cases (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/rounds/r2-B.md:54-66). Updated judgment: B is the strongest integration base; sanitized input still needs a rule forbidding claims of exact replay.
- **C, revised:** the remote-before-commit design is not justified as a mandatory dependency for stopping bulky history. Keep C's truth and integrity requirements inside A/B's local capture and later archive, rather than preserving C's transport machinery. Machine loss before archive remains a disclosed loss window, not a guarantee eliminated by a committed summary.

**Merged proposals for split and contested points**
S-002: winner=hybrid confidence=92%. Requirement structure: use A's implementation groups, B's cause links and numbered acceptance checks, with C's outcome statement introducing each group. Trace capture, readers, guard, repair and archival separately so no operational promise is hidden in prose.

C-001: winner=hybrid confidence=94%. Summary format: use small `.md` files with plain-text `result: pass|fail|error|interrupted|not-run` and `complete: yes|no`, command outcome, tested-input identity, spool hash and redaction count. Preserve the existing launch-evidence first two lines, and do not invent an exit code for a command never run; the template explicitly forbids that (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20). Keep C's durable rule in the local summary validator: incomplete capture, unknown interpretation or a failing outcome cannot become pass merely because the process exited zero.

C-003: winner=B confidence=91%. Citations: new references name actual outcome lines in new `.md` summaries, with copied blocks identifying original spool line ranges. Leave old files and citations unchanged; drop the universal migration map, adding an explicit mapping only if a specific in-flight migration actually relocates cited content.

C-004: winner=hybrid confidence=93%. Saved prompts: commit the starting revision and unchanged template text with every non-empty slot replaced by a bounded elision record, covering both active and superseded filenames. Compare outside slots locally; resend only the hash-checked unredacted full input, otherwise create a new review identity under an explicitly updated recovery rule. Keep C's identity-and-bytes rule in the capture/reader contract: sanitized or reconstructed input is not the same original attempt.

X-001: winner=hybrid confidence=91%. Storage location: use the ignored in-worktree spool at `/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/evidence/<owner-id>/`, never-droppable and weighing one per owner folder, with 250-file and retry/snapshot-survival checks. Preserve C's no-overwrite requirement in capture: the same identity with the same bytes reuses its record; different bytes cause a conflict, and explicit skips must not silently discard protected evidence.

X-002: winner=hybrid confidence=86%. Backup ordering: allow commits before archive, reuse authorized fail-closed archival at retire, and name the coordinator as responsible for pending or failed backups without granting new permission. Keep C's truthful-status requirement in summaries and closeout: local capture is not verified remote storage, and pre-archive machine loss can lose uncited full output.

X-003: winner=B confidence=96%. Enforcement placement: leave the launch-level push hook unchanged; add a new check over actual commit paths inside `vcs stage-plan`, the existing commit-planning command, with a shared sibling policy module, plus local commit, pre-submission and required CI checks. Keep C's effective-byte requirement in those adapters: named-path mode checks work-tree bytes, pathless mode checks index bytes, the candidate tree is checked again, and CI checks every introduced commit with a calibrated distinct-blob range budget.

C-008: winner=B confidence=92%. CI archive access: no archive credentials or network read-back in the required bulky-evidence job. Keep C's verify-before-trust rule in authorized archive and retrieval instead: stored members must match their hashes before a reader calls those bytes verified; any later separate verification job is not a prerequisite for this rollout.

C-010: winner=hybrid confidence=94%. Failure handling: backup failure blocks retire, not an otherwise valid evidence-summary commit; missing required raw detail returns `unavailable`, never pass, while sufficient committed outcome lines remain usable. Keep C's unavailable-state requirement in readers and make bulky-evidence a later-run repairable refusal, following evidence-only rebuild reconciliation without product re-review or a same-run retry loop.

**Residual disagreements**
1. **Never-drop must cover explicit skips too.** Strongest evidence: skip handling removes files before limit classification (/home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/worktree_cleanup.py:4313-4320). C's no-silent-loss requirement fits in A/B's archive selection, not a new publisher.
2. **A redacted saved prompt cannot silently become an exact resend.** Strongest evidence: unfinished recovery resends the saved prompt (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/qa.md:374). C's unchanged-identity/unchanged-bytes rule belongs in the spool reader; redaction or reconstruction requires a distinct new input record.
3. **Required header fields need a consistency check, not presence alone.** Strongest evidence: C explicitly separates backed-up bytes from execution completeness (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/blind/variant-C.md:50). Keep that narrow check in capture and the shared policy without restoring the full JSON schema.
4. **Missing raw material is acceptable only when the summary actually proves the claim.** Strongest evidence: the existing final review fails when required evidence cannot be found or its outcome is failure (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/qa.md:311). C's unavailable-never-pass rule belongs in readers; a checksum or asserted status alone cannot waive missing required evidence.

**C requirements retained:** explicit result and completeness with interrupted never pass; same identity plus changed bytes is a conflict; unavailable raw evidence never implies pass; named ownership of pending archives; a calibrated distinct-blob range budget; and verification after capture using existing copy/member checks. The behavioral old-wiring regression also survives. These are requirements of the merged design, not claims that today's code already enforces them.

No tests or live access checks were run. The smaller design skips C's separate publisher, external spool and credentialed CI; the remaining risk is loss of uncited full evidence before authorized archival.

## Round 2.5: Invariant Probe

Full table in `invariant-probe.md` (24 findings; 7 ADDRESSED, 17 UNADDRESSED: 2 HIGH, 14 MEDIUM, 1 LOW). Round 3 disposition is appended there.

## Round 3: Final Arguments

### Variant A Final Argument (architect)

All file:line citations below were read this round (Read, Grep or `sed -n`). Paths are repo-relative to /home/coder/workspaces/worktrees/IronClaude/issue-1591 unless absolute. One principle runs through every answer: one shared policy function (the rule table and kind registry beside `vcs_plan.py`) is called at every point where a file becomes evidence or enters a commit, so the rules cannot drift between sites.

**Invariant responses**

- INV-002: RESOLVE. "When `capture` creates `.dev/evidence/` it also writes `.dev/evidence/.gitignore` holding `*`, then runs `git check-ignore -q` on the target path and refuses `spool-not-ignored` before writing any byte." The folder then ignores itself in any checkout, older branch or other project, whatever the root `.gitignore` says (root has only `*.log` at `.gitignore:86`), and the ignored `.gitignore` never enters a Q0 snapshot, which adds no ignored data (`commit-step.md:169`).
- INV-003: RESOLVE. "`capture` takes a required `--owner`: the package folder name inside a managed package, else the basename of the producer's run folder (`.dev/implement/<slug>`, `.dev/issues/<n>` as `issue-<n>`, a troubleshoot or reflect run folder), else `adhoc`." No producer is left without an owner, and B's run-folder fallback comes back.
- INV-008: RESOLVE. "`capture --from` refuses input that `lstat` does not report as a regular file, and refuses when `.dev/evidence/` or `<owner-id>/` is a symlink or has a symlinked parent." This is the rule the protocol already sets for `superseded-prompts/` (`qa.md:379`) and the planner's `_through_symlink` (`vcs_plan.py:1139-1150`), copied into the stdlib-only module, not imported.
- INV-009: RESOLVE. "`<owner-id>` and `<stem>` each match `^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$`, are not `.` or `..`, and the joined path must resolve under `.dev/evidence/`; anything else refuses `bad-spool-name`." Same shape as the skip check in `worktree_cleanup.py:2906-2917`.
- INV-010: RESOLVE. "Spool lines are numbered from 1 and split on LF only; `@@ raw a-b` is inclusive; a last line with no LF is a line; redaction replaces bytes inside a line and never adds or removes an LF; every size limit refuses only when the count is greater than the limit." D16 adds an at-limit case and a no-final-newline case.
- INV-011: ACCEPT with a restated invariant (the finding is half right). The spool is ignored, and ignored files are written as members of the save archive, not as separate files (`worktree_cleanup.py:4546-4553`; parts capped at 85 MB, `:75`), so weight 1 does not make a save write 10,000 files. But the comment at `:77-79` and the room sum at `:4327` must be reworded: "SAVE_MAX_FILES counts save units; a protected spool owner folder is one unit, stored inside the archive, and `capture` refuses a new file once an owner folder holds the S0-calibrated maximum."
- INV-012: RESOLVE. "Prompt globs are `<pkg>/artifacts/retries/**/prompt-*-*.md`, `.dev/implement/*/retries/**/prompt-*-*.md` and `**/superseded-prompts/T*-prompt-*-*.md`." The moved name is `T<id>-prompt-<k>-<j>.md` (`qa.md:379`); the move is unchanged, so an elided copy stays elided.
- INV-013: RESOLVE. "When a summary would pass its cap, capture keeps, in this order: the header, the outcome line, one line per failing id; traceback blocks go first, then failing-id lines past the cap become one `failures-elided: <n> raw: <a>-<b>` line. The summary cap is set below the guard limit, so a capture-made summary is never refused." FINAL needs only the outcome line of a cited log (`qa.md:311`; outcome-line rule at `ledger.md:249`), and that line is never dropped.
- INV-014: RESOLVE. "Pytest exit 5 (no tests collected) is `result: not-run` with `exit code: 5`; an empty raw output is `result: error` unless the kind registry says empty output with exit 0 is a pass for that kind." Exit 5 is success only for collection (`ci_selection.py:1166`); a test run with no tests proves nothing.
- INV-016: RESOLVE (HIGH). Design below: the shared check runs before any citation is written, and `--from` refuses a path the ledger already cites.
- INV-017: RESOLVE. "Summaries are always `.md`; copied lines drop a CR before LF and write any other CR as the two characters `\r`; the file ends with exactly one LF; the excerpt hash covers the summary bytes as written." See Verified for why `.md` matters.
- INV-018: RESOLVE. "`--from` renames the file into the spool (never copy-then-delete); when redaction finds a value it then writes the redacted copy to a temp file beside it and renames it over the spool copy. The unredacted bytes are then kept nowhere, which is the point: the archive refuses the whole save on one token-shaped value (`worktree_cleanup.py:4390-4406`)." Pure move and redaction are two atomic steps, not one.
- INV-019: RESOLVE. "An unfinished re-review (`qa.md:374`) resends the spool copy only when its hash matches and its header says `redactions=0`; otherwise the executor builds a new template-exact prompt per `qa.md:375` and saves it as the next unused `j`." This is C's Round 2 residual 2, accepted.
- INV-020: RESOLVE. "D11 and the `_collect` change land in one commit: `scripts/ci_selection.py:1140` passes `-q` instead of `-qq` and its docstring (`:1139`) says so; `test_the_real_collection_returns_one_id_per_line` (`tests/ci_support/test_selection_trials.py:210-217`) pins it." With `-v` still in addopts, `-q` gives verbosity 0 (tree output), so the two changes cannot ship apart.
- INV-022: RESOLVE (HIGH). Design below: a shape rule for every introduced file under a package's `artifacts/` and `retries/`, whatever its name.
- INV-023: RESOLVE. Restate the sufficiency claim: "Every protocol commit is refused at `vcs stage-plan`; a commit made outside it is refused only where the pre-commit hook is installed (`default_stages: [commit]`, `.pre-commit-config.yaml:165`, and nothing installs it), and is caught at the pull request only when the owner makes the CI range job a required check."
- INV-024: RESOLVE. "S0 derives each limit only from files the kind registry classes as decision files (review, repair, notes, brief, README, plan, source) and excludes `*.log`, `gate-*`, `t*-lc*` and any file with pytest result lines (`::` followed by PASSED, FAILED, ERROR or SKIPPED); if a derived limit is not below the median size of the excluded raw files, S0 stops and reports instead of shipping that limit." Task logs are tracked (`.gitignore:91-92`), so without this the raw logs set their own limit.

**Verified**

- INV-016: CONFIRMED. Q8a runs "after Q7 flushed `complete`" (`commit-step.md:123`; Q7 writes the ledger line, `SKILL.md:157`). The ledger is "Append-only" (`ledger.md:3`) and the resume parser turns any unknown record into `E-LEDGER-CORRUPT` (`ledger.md:127`). The only re-append of a `complete` line is the re-review line, legal "only after a `FINAL:` line" (`ledger.md:86`); there is no correction or supersede record for a citation. FINAL returns `issues` when "no evidence for it can be found in the current files or logs" (`qa.md:311`). Also: D8's retry is not yet wired, because reconcile names `retry` only after `hook-rewrite-evidence` or `hook-rewrite` (`commit-step.md:152`), while a stage-plan refusal is a plain stop (`commit-step.md:145`).
- INV-020: CONFIRMED, with one correction. `_collect` runs `pytest --collect-only -qq` and keeps only lines with `::` (`scripts/ci_selection.py:1140,1152`); `trials --verify` feeds it (`:1203-1206`, `:1165`). Pytest prints `path: count` lines, with no `::`, when test-case verbosity is below -1, and node ids only at -1 (`/home/coder/workspaces/IronClaude/.venv/lib/python3.11/site-packages/_pytest/terminal.py:958-967`; that is the main checkout's installed pytest, version not checked). Today `-v` (`pyproject.toml:108`) plus `-qq` gives -1; without `-v` it is -2, `ids` is empty and every manifest id reads as "no longer collect" (`:1171-1173`); the real-collection test (`tests/ci_support/test_selection_trials.py:210-217`, `assert ids`) would fail. Correction: the `addopts = ["-v"]` fixture at `tests/ci_support/test_selection_inventory.py:23` belongs to the `inventory` test (`:1`, `:63`), not to `trials --verify`. Two other `-qq` callers (`tests/ci_support/test_selection_check.py:661`, `tests/ci_support/test_serial_guard.py:32`) do not parse node ids in the lines I read; not checked further.
- INV-017: CONFIRMED. `end-of-file-fixer` excludes only a few named paths, not `.md` (`.pre-commit-config.yaml:17-24`), and `mixed-line-ending --fix=lf` excludes only `tests/troubleshoot/fixtures/` (`:34-36`), so both rewrite a summary under `.dev/tasks/`. New detail: `trailing-whitespace` excludes `\.md$` (`:9-15`), so copied trailing spaces survive only in `.md`; an LC summary named `.log`, which the template allows (`00_mdtm_template_simple_task.md:20`), would have them stripped. Hence "summaries are always `.md`".

**Design for INV-016 and INV-022**

INV-016, options weighed:
- (a) Check before any citation exists. Chosen. It needs no new ledger record and no parser change, and it uses the one policy function the commit guard already calls.
- (b) Line-preserving repair. Rejected: a file shrinks only by losing lines, and a raw log padded with blank lines to keep its numbering is still over the line limit.
- (c) Ledger correction line. Rejected: it is a new record kind in an append-only ledger whose parser rejects unknown records (`ledger.md:3,127`), plus a FINAL change. The only existing re-append is legal only after FINAL (`ledger.md:86`).
- (d) Citation map for repaired files. Rejected: it brings back the map all three advocates dropped (C-003), for a case that (a) removes.

Spec text for (a): "The executor runs `superclaude evidence check` (the same function stage-plan calls) over every file the task wrote under its package or run folder at two points: after Q1, before Q2 takes the diff, so the reviewer reads and cites the summary (`SKILL.md:145,149`); and after Q6 extras, before Q7 writes the ledger line (`SKILL.md:155,157`). A refusal is repaired at once with `capture --from` and the check runs again, so no `evidence=` or `notes@` token ever cites a refused file. `capture --from` refuses a path cited by any `evidence=` or `notes@` token in the ledger (`cited-evidence`). At commit, a `bulky-evidence` refusal of a cited path means the file changed after it was cited: STOP `E-COMMIT-REFUSED reason=bulky-evidence-cited` with the owner choices, never repaired automatically. A refusal of an uncited path keeps D8: `--from`, then a later flagged run retries, and reconcile names `retry` for `bulky-evidence` as it does for `hook-rewrite-evidence` (`commit-step.md:152`)."

INV-022, shape rule. Spec text: "Every file that a commit adds or changes under `<pkg>/artifacts/` (with `retries/` and `superseded-prompts/`) or `.dev/implement/<slug>/retries/`, whatever its extension, must be one of three things, or it is refused `bulky-evidence`: (1) a capture summary: the D3 header is present and consistent (`complete: no` never pairs with `result: pass`; an LC file keeps lines 1 and 2 first) and the file is under the summary cap; (2) a registry kind (saved prompt per D6, `review-*.md`, `repair-*.md`, `notes.md`, brief, `README.md`) under that kind's line limit; (3) any other file under the S0 decision-file limit. Whole-package moves of unchanged bytes stay exempt." It lives in the shared policy module and runs at all four sites: the Q1/Q6 checks above, `vcs stage-plan`, the pre-commit hook and the CI range job. So a person's `uv run pytest ... -v` output (`CLAUDE.md:110`; `sc-task-protocol/SKILL.md:101`) saved as `t3-lc1.md` fails (1) for lack of a header and fails (3) when it is bulky. The 40-line `commit-refused-<n>.log` (`commit-step.md:151`) passes (3). The sufficiency claim narrows on purpose: "a raw output file larger than the decision-file limit is refused whatever its name". A small raw file is allowed, because a small file is not the problem this issue is about.

**Final positions**

- X-001 (spool inside the worktree): CONFIRM. Add INV-002's self-ignoring folder and INV-011's restated count rule.
- X-002 (backup after commit, through the existing archive at retire): CONFIRM. Ignored spool files go into the archive, and the archive checks each member's hash (`worktree_cleanup.py:4546-4562`).
- X-003 (launch-level pre-push hook unchanged): CONFIRM. Coverage is conditional, as INV-023 now states.
- C-008 (offline CI range job, no archive credentials): CONFIRM.
- C-010 (failed backup blocks retire, not commit; missing raw returns `unavailable`): CONFIRM, refined. Because of INV-016 (a), a cited file never needs `unavailable` as a result of a repair; `unavailable` remains only for raw bytes lost before archive.

**Residual disagreements**

1. INV-016 placement. I hold (a) over (c): a correction record changes an append-only grammar and its corrupt-ledger rule (`ledger.md:3,127`) to fix a case that checking earlier prevents.
2. INV-011 severity. Weight 1 is not a broken invariant, because spool files are archive members (`worktree_cleanup.py:4546-4553`), but the comment and a per-folder cap must change. An advocate who reads `:77-79` literally may still want spool files counted one by one, which would bring back the overflow at 200 files (`:2979-2981`).
3. INV-022 scope. The shape rule refuses bulky raw files whatever their name, not every raw file. Refusing small raw files too would need a content classifier, which S0 has not measured.


### Variant B Final Argument (analyzer)

Every file:line below was read this round (Read, Grep, or `sed`/`wc` in one read-only Bash call). Repo paths are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1591; skill refs sit under `src/superclaude/skills/`. Artifact sizes come from `wc -l` over all 14,993 files under `.dev/tasks/{done,to-do}/*/artifacts/` (236 packages).

**Responses to A's resolutions**

- INV-002: AGREE.
- INV-003: AGREE.
- INV-008: AGREE.
- INV-009: AGREE. The longest package folder name today is 58 characters and the longest `.dev/implement/` slug 40, so the 64-character cap refuses no real owner.
- INV-010: AGREE.
- INV-011: AMEND. Weight 1 is safe only after a code change A does not name, and the per-folder count cap is harmful. Replacement for D9: "In `archive_worktree`, every status-listed path under `.dev/evidence/<owner-id>/` joins one `SaveUnit` per owner folder with `files=1`, and that unit goes to the fixed (never droppable) list of `split_for_limit` (`scripts/worktree_cleanup.py:2976-2979`); spool files are ignored, so they are written only as members of `ignored.tar.gz`, split at 85 MiB (`:75`, `:4546-4553`), never as separate files. The comment at `:77-79` reads: 'A save never writes more than this many separate files per package; ignored files count by save unit and travel inside the archive.' The overflow message (`:4321-4324`) names the spool when spool units take part. `capture` has no file-count cap; the archive log line reports spool files and bytes per owner, and unbounded spool bytes are a disclosed risk." Reason: a capture-time cap would make a Q6 test run fail mid-task over a count that the byte-split archive does not need.
- INV-012: AGREE.
- INV-013: AGREE.
- INV-014: AGREE, with one boundary: the D3 `result:` line is a separate line below the LC lines and never replaces LC line 1, whose words stay `works|not run|not applicable` (`sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20`).
- INV-016: AMEND (flaw, see Corrections).
- INV-017: AGREE.
- INV-018: AGREE.
- INV-019: AGREE.
- INV-020: AMEND. Replacement: "D11 and the collection change land in one commit: `scripts/ci_selection.py:1140` and its docstring (`:1139`), and `tests/ci_support/test_serial_guard.py:32`, pass `-q` instead of `-qq`; the example in the `Makefile:25` comment says `--collect-only -q`. `test_the_real_collection_returns_one_id_per_line` (`tests/ci_support/test_selection_trials.py:210-217`) and `test_collection_succeeds_without_the_worker_variable_and_lists_every_test` (`tests/ci_support/test_serial_guard.py:54-64`) pin it."
- INV-022: AMEND (limits, see Corrections).
- INV-023: AGREE.
- INV-024: AMEND. Replacement: "S0 measures each registry kind separately and sets that kind's limit from its own population; the decision classes include the workflow remediation files `old-plan.md`, `prior-findings.md` and `plan.diff` and the retry files `attempt-<k>.diff`; the raw-output exclusion (pytest result lines, `*.log`, `gate-*`, `t*-lc*`) is applied to every class, so a file like `regression-gate.md` never sets a limit."

**Verified**

- (i) INV-016 check points: CONFIRMED. Q1 EXEC `sc-implement-protocol/SKILL.md:140`, Q2 DIFF `:145`, Q3 reviewer `:149`, Q6 EXTRAS `:155`, Q7 writes the ledger line `:157`; Q8a runs after Q7 flushed `complete` (`refs/commit-step.md:123`). Ledger rule: CONFIRMED with a precision. The ledger is append-only (`refs/ledger.md:3`), but the resume check tests only the last line against the known regexes (`:127`), so a new record kind is corrupt whenever it is the last line; the re-review `complete` line is legal only after `FINAL:` (`:86`). Can `capture --from` know the cited paths: PARTLY REFUTED. Ledger tokens are parseable (`:44`, `:51`, `:57`, `:248`), but the ledger is not the only citer: a retry brief cites `attempt-<k>.diff:<line>`, `review-<k>.md:<line>` and `extras-<k>.log:<line>` (`refs/retry.md:73`), and FINAL reads every file in `<retries>/T<id>/` (`refs/qa.md:311`). `attempt-<k>.diff` and `extras-<k>.log` are written at retry procedure step 2 (`refs/retry.md:69`, layout `:23`), after the failed attempt's Q6 and before the adviser cites them, so neither of A's two check points sees them first.
- (ii) INV-020: CONFIRMED for `_collect` (`scripts/ci_selection.py:1139-1140`, `::` filter `:1152`, exit 5 accepted `:1166`) and its test (`tests/ci_support/test_selection_trials.py:210-217`). The installed pytest in the main checkout's venv is 9.2.0; its `_printcollecteditems` prints `path: count` below verbosity -1 and node ids at -1 (`_pytest/terminal.py:958-967`). `addopts` holds `-v` (`pyproject.toml:107-111`); CI passes `-v` itself (`.github/workflows/test.yml:55,104,183`). REFUTED: A's "two other `-qq` callers do not parse node ids". `tests/ci_support/test_serial_guard.py:32` collects with `-qq` and `:57-64` builds `ids` from `::` lines and asserts `ids == expected`, so it fails once `-v` leaves `addopts`. `tests/ci_support/test_selection_check.py:661` reads `record.json` instead (`:673`, `:680`) and needs no change (that `--ci-record` ignores verbosity is UNVERIFIED). Grep for `PASSED` in `scripts/`, `tests/`, `Makefile`, `.github/` finds no consumer of pytest's per-test lines; the hits are unrelated words.
- (iii) INV-011: CONFIRMED with a gap. Ignored files go into archive members (`scripts/worktree_cleanup.py:4546-4553`); only untracked files are copied one by one (`:4531-4538`). But today each status-listed path is its own unit (`:4300-4318`, weight `len(files)` at `:4317`; status runs with `--untracked-files=all`, `:1670`), and `.dev` is a droppable top (`:2976-2978`), so without grouping and a fixed class the spool is dropped by rank, not kept. The secret scan still runs per file (`:4390-4406`), which A's INV-018 redaction already serves.
- (iv) INV-022 limits: A's rule would REFUSE legitimate files. Measured line counts (n, median, p95, max): `review-*` 574, 7, 50, 5241; `repair-*` 49, 4, 5, 6; `notes.md` 752, 3, 7, 18; briefs 53, 23, 56, 90; `README.md` 8, 11, 21, 21; revision logs 123, 16, 24, 33. These decision files would give one small limit, yet the workflow remediation files written by `sc-workflow-protocol` (`refs/remediation.md:41,59`) are larger: `old-plan.md` 119, 159, 363, 418; `prior-findings.md` 119, 61, 270, 688; `plan.diff` 119, 40, 101, 214; review delta diffs `T<id>-r<k>-<j>.diff` 108, 164, 581, 773 (writer not checked). Retry `attempt-<k>.diff` 59, 248, 4653, 11005, capped at 256 KiB by `refs/retry.md:69`. Real raw `.md` exists: `.dev/tasks/done/TASK-WF-designSpec-20261211-130756/artifacts/regression-gate.md` is 70,810 lines, 69,457 of them pytest `PASSED` lines, under a prose `#` heading, so only size catches it; `.dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/review-input-T3-A2.md` (5,241 lines) is a saved review prompt (line 1 `start=`) whose name a `review-*.md` glob would wrongly give the review limit.

**Corrections and pins**

INV-016, flaw 1 (missed citer): A scans only ledger tokens and checks only after Q1 and Q6, but the retry ladder writes `attempt-<k>.diff` and `extras-<k>.log` between those points and the adviser's brief cites them (`refs/retry.md:69,73`). Flaw 2 (aggregate rule): if the range budget runs at stage-plan, it can refuse a cited file that never changed, and A's design then turns that into an owner stop, the failure NB3 was meant to remove (`refs/commit-step.md:58,145`). Corrected spec text, replacing A's first and second sentences and keeping the rest of A's (a):

"The executor runs `superclaude evidence check` (the per-file rules stage-plan calls, on the same bytes) over every file the task or its retry attempt wrote under its package or run folder immediately before each write that can cite one: after Q1 before Q2; after Q6 before Q7 (`SKILL.md:145,155,157`); at retry procedure step 2, after `attempt-<k>.diff` and `extras-<k>.log` are written and before the adviser runs (`refs/retry.md:69`); and before a re-review `complete` line (`refs/qa.md:374`). `attempt-<k>.diff` and `extras-<k>.log` are written through `capture` (kinds `diff` and `pytest` or `command`), so the file in `<retries>/T<id>/` is a summary whose `raw:` line names the spool copy the adviser may Read; this replaces the 256 KiB cut, which already hands the adviser a partial diff (`refs/retry.md:69`). `capture --from` refuses `cited-evidence` for a path named by a ledger `evidence=` or `notes@` token or by a `<file>:<line>` citation in any `T<id>_brief-<n>.md` of the same owner. The range budget runs only in the `/sc:pr-submit` range check and the CI range job, never in stage-plan or at these check points."

Pin for INV-016 (one behavioral test): a managed-run fixture whose Q6 writes a 5,000-line pytest log and whose retry step 2 produces a 20,000-line attempt diff. Assert that the ledger `complete` line and the brief cite only summary paths, that `capture --from` on each cited summary refuses `cited-evidence`, and that `vcs stage-plan` over the package returns `ok`.

INV-022: A's three-way rule is right and it catches the real `regression-gate.md` by size, but rule (2) must use exact names and per-kind limits, or it refuses remediated workflow packages and misfiles prompts. Replacement for A's item (2): "(2) a registry kind matched by exact basename pattern, not by glob: `^review-\d+(-\d+)?\.md$`, `^repair-\d+-\d+\.md$`, `notes.md`, `^T[0-9A-Za-z.-]+_brief-[345]\.md$`, `README.md`, saved prompts per INV-012, and the workflow kinds `old-plan.md`, `prior-findings.md`, `plan.diff`; each kind is under its own S0 limit. `attempt-<k>.diff` and `extras-<k>.log` must be capture summaries (rule 1). S0 stops and reports when a derived limit would refuse any existing non-raw file of its kind." Pin: one parametrized test over the policy function: refuse a file named `t3-lc1.md` with a `#` heading and 2,000 `tests/x.py::t PASSED` lines, and a 5,241-line file named `review-input-T3-A2.md`; accept a 418-line `old-plan.md`, a 688-line `prior-findings.md` and a 40-line `commit-refused-1.log` (sizes taken from the measured maxima above).

**Final positions**

- X-001 (ignored spool inside the worktree): CONFIRM, with INV-002's self-ignoring folder and my INV-011 grouping text.
- X-002 (backup after the commit, by the existing archive at retire): CONFIRM. Ignored spool files are archive members whose digests are checked (`scripts/worktree_cleanup.py:4557-4562`).
- X-003 (launch-level pre-push hook unchanged): CONFIRM, with coverage stated as conditional (INV-023).
- C-008 (offline CI range job, no archive credentials): CONFIRM. With the `/sc:pr-submit` range check it is the only place the range budget runs (INV-016 correction).
- C-010 (a failed backup blocks retire, not commit; missing raw returns `unavailable`): CONFIRM. With the INV-016 correction no cited file is ever moved, so `unavailable` covers only raw bytes lost before archive.

**Residual disagreements**

1. INV-016 scope. A checks two points and scans the ledger only; I hold that the check runs before every write that cites package evidence (Q1, Q6, retry step 2, re-review) and that `cited-evidence` also scans briefs (`refs/retry.md:73`), with the range budget kept off the commit path.
2. INV-011 cap. A caps files per owner folder at capture; I hold that there is no count cap, because ignored files travel inside the byte-split archive (`scripts/worktree_cleanup.py:75`, `:4546-4553`), and a capture refusal would fail a test run mid-task. The growth in bytes is a disclosed risk.
3. INV-022 limits. A uses one decision-file limit and a `review-*.md` glob; I hold exact names and a limit per kind, because measured remediation files (`old-plan.md` up to 418 lines, `prior-findings.md` up to 688) exceed every review, notes, brief and README file, and `review-input-*.md` is a saved prompt.

### Variant C Final Argument (backend)

**Responses**
A's strongest point is preventing broken citations before they exist; B's strongest point is that the retry adviser also writes citations and ignored files are archived together, not copied separately.
- INV-011: AMEND. Choose B: group all spool members by owner with weight one, put those groups in the never-drop class, preserve their member lists through archive expansion, reject both explicit skips and disposable-name exclusions for protected members, revise the save-limit wording, report file and byte totals, and impose no capture-time file-count cap; accept disk growth, but a full disk must return an error, not a successful capture. The present selector drops skipped paths before classification and treats `.dev` as droppable (/home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/worktree_cleanup.py:4313-4339,2976-2981); ignored members are archived and checked individually (/home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/worktree_cleanup.py:4546-4562).
- INV-016: AMEND. Choose B's checks before every citation boundary, including retry inputs and re-review, with the range budget confined to pre-submission and CI; additionally freeze bytes once handed to a citer and reject conversion of paths cited in saved reviews, advice or notes as well as ledgers and briefs. New retry diff and extras summaries must use `.md`, with their writers, adviser instructions, citation checks and resume readers changed together; legacy names remain readable and unchanged. Retry writes raw extras before its blocked record and creates the diff before adviser citations (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/retry.md:58-79); committing follows ledger completion (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:123,145-152). Repair only uncited files before citation, or by a later flagged commit retry; changed cited evidence stops without moving it or rewriting its record.
- INV-012: AGREE with A's active and task-prefixed superseded prompt patterns (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/qa.md:367,379).
- INV-019: AGREE with A's checked, unredacted-only resend and otherwise a fresh review identity (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/qa.md:374-375).
- INV-022: AMEND. Choose B's anchored names and separate limits per kind, retain A's extension-independent summary/decision/fallback rules, and require known capture roles to satisfy the summary rule rather than escape through fallback; small unknown raw files remain allowed. A prose heading does not make raw output a decision record (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/done/TASK-WF-designSpec-20261211-130756/artifacts/regression-gate.md:1-18); `review-input-*` is not an anchored review result (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/review-input-T3-A2.md:1-15). Legitimate remediation inputs need their own kinds (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:59); adopt B's positive and negative fixtures, not its unverified population totals as new measurements.
- INV-024: AMEND. Calibrate each exact decision kind separately, exclude raw-role names and pytest result streams from every population, include remediation records as distinct kinds, and stop rollout if limits reject any verified non-raw example or fail to reject the raw regression fixtures; retain A's below-raw-median separation check wherever that raw population exists, and report insufficient samples rather than inventing a threshold. Existing remediation placement explicitly writes the decision files (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:59), while the raw Markdown example carries a human heading (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/done/TASK-WF-designSpec-20261211-130756/artifacts/regression-gate.md:1-18).
- INV-002: AGREE with A's self-ignoring spool and refusal before raw writes if ignore verification fails; existing task-log exceptions remain untouched (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.gitignore:86-92; /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/rounds/r3-A.md:7).
- INV-003: AGREE with A's required owner and explicit package, run-folder, issue-folder and ad-hoc fallbacks (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/rounds/r3-A.md:8).
- INV-008: AMEND. Refuse non-regular imports and symbolic links at the input leaf, its parent path, the summary destination and every spool directory, before creating even the ignore marker; do not follow a link simply because its target stays inside the checkout. The existing parent-path detector deliberately rejects inward links too (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1139-1150).
- INV-009: AGREE with A's bounded owner/stem alphabet, forbidden dot components and resolved-path containment check (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/rounds/r3-A.md:10).
- INV-010: AGREE with A's one-based inclusive LF ranges, unterminated-final-line handling, line-preserving redaction and strictly-greater-than refusal boundary (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/rounds/r3-A.md:11).
- INV-017: AGREE with A's Markdown-only summaries, CR normalization, one final LF and hashes over the rendered excerpt payload, distinguished from the whole spool's byte hash; the current hooks otherwise change endings (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.pre-commit-config.yaml:9-25,34-36).
- INV-013: AMEND. Keep A's header/outcome-first order, drop traceback blocks before failure identifiers, reserve space for an omitted-failure count and raw ranges, and apply both byte and line caps; if even the required header and outcome cannot fit, emit a bounded error summary, never a shortened success claim. A cited outcome must remain actual evidence, not just an exit code (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/ledger.md:249).
- INV-014: AGREE with A's no-tests and empty-output mappings and B's separate typed result below the unchanged launch-evidence first two lines; collection accepting exit 5 is not proof of a test run passing (/home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/ci_selection.py:1165-1173; /home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20).
- INV-020: AGREE with B's coupled removal of default verbosity, both node-list collection callers and the example update; the second caller really asserts collected identifiers, so A's smaller change is insufficient (/home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/ci_selection.py:1138-1152; /home/coder/workspaces/worktrees/IronClaude/issue-1591/tests/ci_support/test_serial_guard.py:21-64; /home/coder/workspaces/worktrees/IronClaude/issue-1591/Makefile:25).
- INV-018: AMEND. Import by rename into private ignored staging, refuse cross-filesystem moves without deleting the source, sanitize before publishing a create-exclusive final spool record, and publish its summary last; never rename over an existing completed capture. A crash can leave sensitive staging bytes, so do not claim that unredacted bytes can never exist: recovery must sanitize them before use, and the archive's existing secret refusal still applies (/home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/worktree_cleanup.py:4382-4406).
- INV-023: AMEND. State coverage by adapter, not by actor: stage-plan protects its actual commit set; direct commits, including protocol fix commits, depend on an installed commit hook; pre-submission checks protect their invocation, and merge-wide enforcement depends on the new CI job being required. Direct protocol commits exist (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:360); the hook configuration names its stage but does not prove installation (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.pre-commit-config.yaml:165). These are proposed resolutions, not claims that today's checkout enforces them.

**Operations and integrity checks**
- (a) RESOLVE, repeat capture. Define capture identity from owner, task start, attempt, kind and logical output, not timestamp or task alone; serialize one writer per identity, reserve names exclusively, compare full hashes and execution facts, and reuse the first completed summary byte-for-byte, including its original raw pointer, even if a retry proposed another timestamped spool name. Different bytes or facts conflict; a genuine new execution needs a new identity. The consensus leaves this distinction unspecified (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/rounds/consensus-after-r2.md:7-10); the existing ledger already assumes one writer (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/ledger.md:149).
- (b) RESOLVE, crash recovery. Make the sanitized spool durable before atomically publishing its summary; the complete summary is the publication marker, not a timestamp. With only a spool, retain it and recover a diagnostic summary marked incomplete and interrupted, without inventing an exit code or rerunning under that identity; with a summary but missing or mismatched raw bytes, retain its committed proof but report unavailable raw detail. Conflicting orphan candidates stop rather than selecting the newest; unfinished sanitation stays private and cannot prove success. This supplies missing ordering and recovery rules on top of the two-file contract (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/rounds/consensus-after-r2.md:7-11).
- (c) RESOLVE, incomplete results. The shared guard permits bounded honest failure/interruption diagnostics but rejects contradictions such as `complete: no` with `result: pass`; a successful launch label must not contradict incomplete capture, so preserve such diagnostics outside the launch-success file and leave that launch claim unmet. FINAL cannot use incomplete, interrupted or unknown output as proof that required execution succeeded, and missing raw is acceptable only when the summary itself proves the exact claim, not because its header says pass (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-implement-protocol/refs/qa.md:311; /home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:20).
- (d) RESOLVE, archive ownership. The worker reports local-only backup status and owner in its final handoff; the coordinator records pending work when accepting that handoff, reports any archive failure to the person immediately with the retained-worktree location and reason, and clears pending only after archive verification. Pending or failed backup blocks retirement, not a valid summary commit, and gives neither worker nor coordinator new archive permission (/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/commands/worktrees.md:19-23; /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/rounds/consensus-after-r2.md:15-16).
- (e) RESOLVE, repeated redaction. Count replacements in the full spool, not again when copying excerpts; reuse preserves that count, and a hash-verified derivative inherits the known cumulative count plus newly replaced spans, never re-counting placeholders. Unknown prior sanitation is explicitly `redactions=unknown`, not zero, and exact replay requires verified original-capture provenance as well as zero replacements and a matching hash; redaction is repeat-safe, and any sanitized or unknown-origin prompt gets a new review identity. This refines the existing sanitized-derivative contract rather than treating a second scan's zero matches as original input (/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/rounds/consensus-after-r2.md:11-12).

**Final merged resolution list**
1. R1: After rejecting linked directories, create the spool's own ignore marker, retain the root ignore rule, and verify every target is ignored before writing raw bytes without changing package staging rules (INV-002, INV-001).
2. R2: Require an owner chosen from package name, producer run basename, `issue-<number>` or `adhoc`, validate owner and stem against `^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$`, reject dot components, and require resolved containment in the spool (INV-003, INV-009).
3. R3: Accept only regular imported files, reject symbolic links in source, spool and summary paths, import by rename with cross-filesystem refusal rather than copy/delete, and sanitize private staging before exclusively publishing final records (INV-008, INV-018).
4. R4: Define spool ranges as one-based inclusive LF-delimited lines with an unterminated final line counted, preserve LF boundaries during sanitation, normalize copied CRLF and lone CR in Markdown summaries, hash rendered excerpt payloads separately from whole spool bytes, and refuse only above each limit (INV-010, INV-017).
5. R5: Reserve header, actual outcome and omitted-failure count/ranges within both summary caps, discard traceback blocks before excess failure identifiers, and emit an error rather than a success claim if required proof cannot fit (INV-013).
6. R6: Map pytest no-tests exit 5 to not-run, map empty output to error unless that exact kind explicitly permits empty success, and preserve launch-evidence first-line vocabulary and command/exit-code rules separately from the typed capture result (INV-014).
7. R7: Group spool members per owner at weight one in the never-drop class, preserve every member through expansion and hash verification, prohibit skip/disposable-name losses, retain the existing 85 MiB archive splitting, revise save-limit wording, report member counts/bytes, and accept unbounded growth without a capture file-count cap (INV-011).
8. R8: Add an explicit spool-path denial even for force-added files and apply the same extension-independent per-file policy to pre-citation checks, effective commit bytes, candidate trees, the installed commit hook and range checks while retaining unchanged whole-package-move exceptions (INV-005, INV-006, INV-007, INV-022).
9. R9: Require capture-role files to be valid bounded Markdown summaries and classify other artifacts by anchored review/repair/brief names, notes, README, saved prompts and remediation decision kinds with separate measured limits, using a calibrated generic bound only for unknown files (INV-022).
10. R10: Match active `prompt-*-*.md` names in package and legacy retry trees and task-prefixed `T*-prompt-*-*.md` names in both superseded locations, retaining template text and bounded slot elisions (INV-012).
11. R11: Calibrate only verified non-raw examples per kind, including remediation inputs, exclude raw-role names and pytest result streams everywhere, and stop rollout on legitimate-example rejection, raw-fixture acceptance, inadequate samples or failure of the applicable below-raw-median check (INV-024).
12. R12: Check and repair uncited evidence after implementation before diff/review, after extras before every verdict record, after retry evidence creation before advisers, and before re-review completion, freezing bytes when handed to any citer (INV-016).
13. R13: Reject conversion of paths cited in same-owner ledgers, briefs, saved reviews, advice or notes, stop on changed cited evidence without rewriting history, and explicitly permit later flagged reconciliation of repaired uncited bulky-evidence refusals without product re-review or a same-run commit loop (INV-016, INV-021).
14. R14: Route new retry output through capture as `attempt-<k>.md` and `extras-<k>.md`, update all writers/readers/citation checks/resume paths together while retaining legacy inputs, replace the old diff truncation, and let advisers inspect raw bytes but cite only frozen summary lines or a fresh separately identified excerpt summary (INV-016, INV-017).
15. R15: Keep aggregate distinct-introduced-blob budgets off stage-plan and citation checkpoints, enforce them only at pre-submission and CI, and inspect every introduced commit with full history including empty ranges and ranges of 500 commits (INV-015, INV-016).
16. R16: Remove default verbose testing together with both identifier-parsing collection callers' `-qq` to `-q` changes, their documentation/example update and collection regression checks (INV-020).
17. R17: Key capture identity by owner, task start, attempt, kind and logical output, serialize same-identity publication, compare full hashes plus execution facts, reuse the original completed summary and pointer unchanged despite a new proposed spool name, preserve ignored duplicates without overwriting, and require a new identity for a new execution (INV-016, INV-018).
18. R18: Make sanitized spool bytes durable before atomic summary publication, recover spool-only crashes as incomplete interrupted diagnostics without invented exit codes, reject conflicting orphan records, and make capture/publication failures return an error even when the child exited zero (INV-014, INV-018).
19. R19: Validate completeness/result consistency, allow truthful bounded failure diagnostics without treating them as success, keep incomplete diagnostics out of launch-success records, and make FINAL reject unproved required execution while allowing sufficient committed proof without optional raw detail (INV-013, INV-014, INV-022).
20. R20: Count sanitation once over the full spool, inherit only hash-verified cumulative counts, exclude placeholders from new replacements, represent unknown prior sanitation explicitly rather than as zero, and permit exact prompt resend only with matching bytes, zero replacements and verified original provenance, otherwise allocating a new review identity (INV-018, INV-019).
21. R21: At worker handoff report local-only backup and its coordinator owner, have the coordinator track pending work and immediately surface failed archive reasons to the person, clear pending only after verification, and block retirement rather than summary commits without granting new archive authority (INV-004, INV-011).
22. R22: State adapter coverage honestly, including direct protocol commits outside stage-plan, optional local hook installation and required-CI owner settings, leave the launch push hook unchanged, and keep all range checks offline without archive credentials (INV-007, INV-023).
23. R23: Preserve the existing behavioral red, effective-byte, package-move, add-then-delete, secret-parity, 250-member-spool and snapshot/revert checks, and add boundary/no-final-LF, oversized Markdown, exact-kind positive, retry-citation, repeat-identity, orphan/crash, interruption, double-sanitation, disk-full/cross-filesystem and archive-failure handoff cases (INV-001, INV-005, INV-008, INV-010, INV-011, INV-013, INV-014, INV-016, INV-017, INV-018, INV-019, INV-020, INV-022, INV-024).

**Final positions**
The shared storage and failure positions remain supported by /home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/adversarial/adversarial/rounds/consensus-after-r2.md:13-16; archive success follows push and verification, not merely a local copy (/home/coder/workspaces/worktrees/IronClaude/issue-1591/scripts/worktree_cleanup.py:4615-4625).
- CONFIRM ignored storage inside the worktree, with self-ignore verification and protected owner groups (X-001).
- CONFIRM backup after commit through the existing authorized archive, with explicit pending ownership (X-002).
- CONFIRM no launch-level push-hook change, with conditional coverage stated honestly (X-003).
- CONFIRM offline range checks with no archive credentials and no aggregate budget on individual commit planning (C-008).
- CONFIRM failed backup blocks retirement rather than valid summary commits, and unavailable raw never proves pass (C-010).

**Residual disagreements**
- None remain as design objections: both blocking findings have explicit resolutions, and the seven previously addressed findings remain covered by the retained rules and closing list.
- ACCEPT the remaining operational risks: machine loss before archive can lose raw detail, unlimited spool growth can fill disk, and a crash can leave private unsanitized staging bytes; none may become a success or verified-backup claim.
- No tests, archive runs, population remeasurement or live hook/required-check inspections were performed; this closes the requirements debate, not implementation verification.

## Scoring Matrix

Winner and confidence per diff point (orchestrator tally of each advocate's final calibrated line: Round 2 for points resolved in Round 2, Round 1 otherwise; "hybrid" means the merged text in the Evidence column; confidence is the mean of the three advocates' stated confidences, rounded).

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | B with A's decision table (hybrid) | 62% | Cause first, then the decision table; presentation only (r1-B, r1-C) |
| S-002 | hybrid | 79% | A's layers (kernel, guard, producers, backup) with B's cause link per FR, numbered ACs and C's one-line outcome per group (r2-A, r2-B, r2-C) |
| S-003 | A | 62% | V / PS / UNVERIFIED legend separates read from inherited facts (r1-A, r1-B) |
| C-001 | hybrid | 80% | Plain-text `.md` header, `result` enum and `complete:` flag from C, no JSON block, `@@ raw a-b sha256=` blocks (r2-A, r2-B, r2-C) |
| C-002 | hybrid | 67% | A's kind registry, B's extra kinds, C's typed results; caps set by S0 calibration |
| C-003 | B | 74% | New `.md` summaries, cite summary lines, no citation map; LC name pattern already allows `.md` (`00_mdtm_template_simple_task.md:20`) |
| C-004 | hybrid | 79% | One elision line per non-empty slot, length-bound guard instead of a label, resend from the hash-checked unredacted spool copy else a new review identity (`qa.md:372-375`) |
| C-005 | hybrid | 70% | CLI `superclaude evidence capture`; policy module beside `vcs_plan.py` (stdlib only, `--no-project`) |
| C-006 | hybrid | 76% | Primary guard in `vcs stage-plan` over `commit_paths` (not `REFUSING_WHYS`), plus pre-commit hook, `/sc:pr-submit` range check and CI |
| C-007 | hybrid | 70% | A's rule table, B's exact-name kinds, C's kinds and range budget; no stream-shape heuristic |
| C-008 | A and B | 81% | Offline CI range job, no archive credentials (C conceded in r2-C) |
| C-009 | C | 72% | C's 28-row table becomes the inspection inventory; a row changes only after bulk and readers are confirmed |
| C-010 | hybrid | 78% | A failed backup blocks retire, not commit; raw detail missing returns `unavailable`, never `pass` |
| C-011 | hybrid | 66% | Existing archive at retire; the coordinator owns a failed or pending archive (r3-C item d) |
| C-012 | A | 70% | S0 calibration first, archive safety before producers write to the spool |
| C-013 | hybrid | 77% | Behavioral red test: old wiring accepts a sub-1000 KB raw log and an unelided prompt, new wiring refuses |
| X-001 | A and B (hybrid) | 82% | Ignored in-worktree spool; self-ignoring folder, one-per-owner weight in the archive (r3-A, r3-B, r3-C) |
| X-002 | A and B (hybrid) | 77% | Backup after commit by the existing fail-closed archive; no network on the commit path (`commit-step.md:145`) |
| X-003 | A and B | 85% | Launch-level pre-push hook unchanged (not installed when `core.hooksPath` is set, `orca_worktree.py:1271-1273`) |
| X-004 | A, with labelled redaction | 72% | One token-shaped value fails the whole archive (`worktree_cleanup.py:4389-4406`); spool copy redacted and labelled |
| X-005 | hybrid | 74% | Whole-package moves of unchanged bytes are exempt; reuse of an old blob as new evidence is checked |
| X-006 | A and B | 78% | Never-drop plus weight 1 per owner folder; explicit skips may not discard protected spool files (r2-C) |
| A-001 | QUALIFY (all) | 80% | Helper bypass is possible; the guard, not the helper, is the control |
| A-002 | QUALIFY (A, B), REJECT then accept as disclosed risk (C) | 70% | Machine loss before archive loses only uncited raw lines |
| A-003 | QUALIFY (all) | 85% | CLI and skill text ship by different routes; STOP with a clear code, never fall back to raw output |
| A-004 | ACCEPT (A, B), QUALIFY (C) | 85% | Old files never rewritten; old citations stay valid |

## Convergence Assessment
- Points resolved: 26 of 26 diff points (S 3, C 13, X 6, A 4)
- Alignment: 100%
- Threshold: 75%
- Status: CONVERGED (after Round 3)
- Unresolved points: none at the diff-point level. Gate history: after Round 2 the convergence score was already 100%, but the invariant probe gate BLOCKED convergence (2 HIGH UNADDRESSED: INV-016, INV-022); Round 3 resolved both with explicit spec text (R8, R9, R11, R12 to R15 in `rounds/r3-C.md`) and the HIGH-UNADDRESSED count is now 0.
- Remaining sub-disagreements (invariant level, settled 2 of 3 for B and C over A): INV-016 scope (check before every citing write, not only Q1 and Q6), INV-011 (no capture-time file-count cap), INV-022 (exact-name kinds with a limit per kind)
- Accepted risks (named by C in Round 3): machine loss before the archive, unbounded spool growth, private unsanitized staging bytes after a crash
