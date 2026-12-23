## Variant B Advocate (analyzer)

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
