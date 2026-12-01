# Round 3 — Variant C final arguments

Citations: A3/B3 denote the sibling `round3-advocate-A.md` and `round3-advocate-B.md`; INV identifiers refer to `invariant-probe.md`. Proposals below are requirements, not claims of implemented safeguards. B's empirical counts are not independently recounted here.

## 1. HIGH findings — supported resolutions

### INV-001 — B's amendment, strengthened
**ADOPT:** Require B's registry/table hash test and A's runtime mismatch fallback, but bind adoption to the exact table content, registry, definitions and evaluation-policy hashes. Read and validate those inputs once per claim; mismatch means no reference-class headline, with the cause recorded. This makes B's check enforceable without confusing hash consistency with evaluation approval (INV-001, INV-002, INV-003).

### INV-006 — A, accepted by B
**ADOPT:** A missing registry means no structural count and today's rubric remains authoritative, with `no subsystem registry` in the basis. Treat an invalid registry as unavailable too, rather than counting every path as unmapped; otherwise the same failure returns through malformed configuration (INV-006). This deliberately preserves the legacy limitation outside registered repositories, not a promise to solve it everywhere (INV-038).

### INV-014 — B's amendment
**OWNER-DECISION:** Retain structural complex/not-complex keys and split the latter using the independent breakdown Total, never the reference median; approve the simple/medium band together with the launch cutoff and time basis. The switch comparison must show complexity, default chain, recommended chain when available, tier and Level. B is right that equal launch levels do not make planning consequences harmless; A's low-stakes argument overlooks those consumers (INV-014, INV-031, INV-026).

### INV-018 — B's amendment
**ADOPT:** Use one versioned path normalizer and ignore policy for both sides, with complete PR-file retrieval and explicit unmapped-path accounting. Compute predicted-versus-actual disagreement and the owner-approved cap on prospective records; replay is sensitivity evidence, not an invented historical prediction. This resolves B's objection that A's historical confusion table lacks contemporaneous predictions (INV-018; B3:15-16).

### INV-026 — A plus B's failure amendment
**ADOPT:** Preserve today's routing inputs and their producer until the single approved switch; shadow results must not influence recommendations, tier selection, Level or spec-route. All new shadow-path failures, including filtering, validation and unavailable workers, record an unsuccessful observation without stopping the existing claim. B's amendment is necessary because an extra STOP changes behavior despite unchanged hours (INV-026; B3:46).

### INV-028 — own amendment to B
**ADOPT:** Keep A's separate estimator without Bash and deterministic subsystem assignment, but create fresh run-specific input/output paths rather than deleting shared filenames. Pass the exact current input, definitions and permitted code roots; do not authorize every issue's input through a wildcard. B correctly identifies the unread-output and `.dev/` contradictions, but its shared-file deletion and cross-issue allowlist introduce avoidable integrity hazards (INV-028; B3:21-24).

### INV-036 — B's enforcement, strengthened
**ADOPT:** Require an exercised per-estimator tool guard, not merely an instruction: canonicalize paths, constrain default searches and escaping patterns, prevent symlink traversal outside approved roots, and restrict Write to the current output. Verify allowed reads and denied escapes in an actual spawn before treating isolation as established. **ACCEPTED-RISK:** allowed source prose and injected session context can still anchor estimates; record modes and test sensitivity, without claiming total removal (INV-036, INV-010; B3:26-28).

### INV-037 — A, accepted by B
**ADOPT:** The breakdown Total is shadow-only until the switch; adopting it as headline is itself a reviewed routing change. Preserve explicit overrides and stored launch levels throughout; neither a new estimate nor a re-claim grants new execution authority (INV-037, INV-005; `tests/skills/test_issue_protocol.py:916,923-925`).

### INV-038 — B's amendment, with narrower restatement handling
**ADOPT:** Review registry changes with the complete dataset's count, word, Level and chain comparison; use identified reproducible cases rather than asserting the original unnamed case is verified. Suppress a restating path only when its source relationship is established, not whenever any unrelated entry changes. **ACCEPTED-RISK:** reviewed capability splits and security/migration flags may still make one-folder work complex, so the guarantee is not folder-count equivalence (INV-038; B3:33-36).

### INV-039 — B, with operational correction
**OWNER-DECISION:** Prefer prospective primary evaluation, keeping replay secondary and minimum evaluable coverage mandatory. **ADOPT:** Replay requires historical title/body/comment reconstruction, complete pagination, bounded pre-claim history and an export-rooted allowlist; materialize sanitized commit facts outside the estimator rather than asking an archive export to run repository-dependent scouting. **ACCEPTED-RISK:** today's registry/definitions and residual anchoring limit replay interpretation; prospective collection prevents hindsight from future fixes, not every bias (INV-039, INV-012, INV-025, INV-036).

## 2. MEDIUM/LOW dispositions rejected

- **INV-004 — ADOPT, own:** replace A/B's shared deletion with unique run paths and a matching run identifier; publish only validated output from that run (A3:77; B3:45).
- **INV-007 — ADOPT, B:** reject A's shadow STOP; record invalid observations and continue today's claim. Retain validation/retry and the separately approved post-switch failure policy (A3:79; B3:46).
- **INV-012 — ADOPT, B:** reject the oldest-edit timestamp heuristic; require reconstructible original content and complete edit, comment, title-event and PR-file pagination, otherwise exclude with a reason (A3:84; B3:47; INV-039).
- **INV-015 — ADOPT, own:** retain exact decimal addition but reject an unrequested one-decimal restriction. Accept finite positive decimal pieces and compare the exact sum without intermediate rounding; precision is not a validity defect (A3:85; INV-015).
- **INV-023 — ADOPT, own:** distinguish verified no-change scope from failed scope discovery. Unknown paths cannot silently become not-complex and thereby help authorize implementation (A3:90; INV-023, INV-013).
- **INV-040 — ADOPT, own:** retain snapshot pinning and content-bound approval; displaying a date detects neither a mixed read nor approval for changed bytes. Installer repair stays out of scope and interruption remains an explicit risk, not an atomic-publication claim (A3:97; INV-040).

## 3. New invariant problems introduced by resolutions

- **NEW-001 | HIGH |** B's read-only guard leaves Write unrestricted: source files remain writable unless the exact output path is also enforced; require that restriction (B3:27; INV-028).
- **NEW-002 | HIGH |** Shared deletion can remove another concurrent claim's input/output; run-specific immutable inputs and isolated outputs avoid that collision (A3:77; B3:24).
- **NEW-003 | MEDIUM |** Unconditional `restates` suppression can hide an independent documentation contract whenever unrelated source changes; require the actual source relationship (INV-038).
- **NEW-004 | HIGH |** Export isolation plus repository-dependent scouting is incomplete: provide bounded historical commit facts explicitly, or fail the replay instead of resolving git context elsewhere (INV-039).
- **NEW-005 | MEDIUM |** A's one-decimal validator rejects otherwise valid positive estimates despite exact arithmetic already solving boundary drift; remove that precision gate (A3:85; INV-015).

No implementation or tests were run; these are specification dispositions. Remaining release decisions are the time bands, evaluation coverage/caps and explicit residual-risk acceptance (INV-014, INV-018, INV-036, INV-039).
