## Variant C Advocate (backend)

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

