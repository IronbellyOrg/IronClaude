## Variant A Advocate (architect)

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
