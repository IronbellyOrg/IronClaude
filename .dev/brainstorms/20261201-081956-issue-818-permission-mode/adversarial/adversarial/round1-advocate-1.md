# Round 1, advocate for Variant 1 (opus architect)

Re-checked 2026-12-01, read-only: `docs/designs/issue-watcher-setup.md:619-679`, `docs/designs/issue-watcher.md:865`, `src/superclaude/skills/ccsession-tag/ccsession:123-165`, `src/superclaude/hooks/scripts/freshness-user-prompt.sh:20-24`, `tests/issue_watch/test_cli.py:360-376`, grep of `tests/` for the runbook phrases.

## Position summary

V1 is the only variant that both drops the count-based approver rule (no code, T10 pin untouched) and replaces it with something that can actually fire: a residual-risk row tied to #722, FU-6 re-keyed in both design docs, and an `enabled: true` gate tied to a per-session-kind mode verdict. Its weakest part is that the verdict rule draws on configuration evidence. V3 is right about that, and I concede where it applies.

## Steelman of each opposing variant

**V2 (refactorer).** Strongest form: the rule "no second approver before FU-6" is already broken by default (two built-in logins, `defaults.py:28`). Any flag would have to be added at two sites (`cli.py:224`, `first_run.py:245`) with two test sets. So the cheapest correct move is to delete one sentence, rewrite line 623 to say "not yet read", and fold the edit into #823 as was done for #813. What V2 gets right: the decision, the zero-code result, the debt-cost column, the `issue-pipeline-fu1.md` acceptance home (runbook line 627 names it), and the point that the record "never existed" rather than "was removed". My critique: V2 stops at deleting text. It leaves R13 and R18 (`issue-watcher-setup.md:642`, `:647`) still naming "the permission mode" as a mitigation as if it were known. It does not touch the second FU-6 copy at `issue-watcher.md:865` ("before a second approver"), so its AC-4 passes while the twin claim survives. It adds no gate between a bypass verdict and `enabled: true`; its I-4 says "re-read", which is not a condition anyone can check. It also misses `permissions.defaultMode` in settings, a route that sets the mode with an argv that has no permission word.

**V3 (QA).** Strongest form: configuration is intent, not effect. A wrapper default, an env var or an absent flag does not prove what the running session does. The hook fallback (`freshness-user-prompt.sh:24`, `// "default"`) fabricates `default` when the field is missing. So only a session-bound, time-stamped in-session observation counts, and `unobserved` is a valid, honest result. Keeping a warning keeps the unresolved risk visible. What V3 gets right: the E9 fallback hazard; per-session, time-bound rows with a session id and timezone; T-15 (never describe a hand launch as a poll launch); reading line 627 precisely (the first session IS the claim); and the fact that `generate.py` requests only maintain collaborators, so it does not prove admins are included. My critique is below (W3 to W5).

## Strengths claimed

1. **Right axis for the risk.** The danger is who acts and in what mode, not how many ids are listed (V1 section 4). That is why both block and flag fail against #753 and #722. Evidence: `validate_approvers` has no ceiling (`cycle.py:323-329`). Generated files normally hold 2 or more ids (`generate.py:233-247`).
2. **Zero code; the T10 pin stays byte-identical** (R-12, I-1). Evidence: the literal 12-element pins at `test_launch.py:141-175` and `test_security_invariants.py:986-1008`.
3. **Complete doc surgery.** V1 rewrites R13 and R18 (F12, R-10). It re-keys FU-6 in BOTH `issue-watcher-setup.md:674` and `issue-watcher.md:865` (R-9; grep confirms `:865` reads "before a second approver"). It moves the "trace Orca default args" half into FU-1, where R-1 answers it. It adds R19 so dropping the rule does not read as "risk gone".
4. **An enable gate that can be checked** (R-11). `enabled: true` needs, per session kind, either a `default` verdict or written acceptance covering that kind. V3 has the same idea but no owner of the switch. V1 ties it to section 8.6 (line 619: "`enabled` changes to `true` only in section 8.6").
5. **Broadest route coverage.** Only V1 names `permissions.defaultMode` (section 3 item 2) and Orca's Claude-command setting (M1, `ccsession-orca:7-12`). Both can change the mode without touching argv, so T10 alone does not fix the mode.
6. **Fail-safe asymmetry in the verdict.** Positive config evidence of bypass gives a bypass verdict, which is conservative. `default` needs M2 to M4 clean AND M5 to agree. Any read failure or disagreement gives `unknown` (R-2, E-1). I-3 already rejects "no `mode=` in the envelope" as proof of `default`.
7. **Secret hygiene** (R-4). M3 reads two named variables, never the whole `/proc/<pid>/environ`.

## Weaknesses identified in others

1. **V2: residual false claims.** R13 and R18 (`:642`, `:647`) and `issue-watcher.md:865` stay as they are. V2's file table lists only `issue-watcher-setup.md`.
2. **V2: no gate.** I-4 ("re-read acceptance before the first governed launch") has no pass/fail condition. With `GOVERNED_LEVELS_ALLOWED = True` (`launch.py:49`), that gap is real.
3. **V3: the flag fires on the normal state and has no exit.** By V3's own E4, generated files are multi-id, so the warning appears on nearly every config. #722 blocks the per-actor check that would clear it. A warning that can never be resolved teaches readers to skip `check-config` warnings, including the one that can be acted on, `approver_is_launch_account`.
4. **V3: it breaks a green test for no safety gain.** `test_cli.py:369-374` asserts exact output for a two-id file. V3 must rewrite that golden output, which costs code, tests and the duplicate site at `first_run.py:242-245`. V3's R-3 does not even add the warning to the first-run report, so the two warning surfaces would drift. That drift is the one V1's S-2 warns about.
5. **V3: it throws away the strongest positive evidence.** If argv contains `--dangerously-skip-permissions` (ccsession `:161`), that flag is direct proof that the CLI was told to bypass. Under V3 R-1 it "shall not count". In Claude Code the default mode generally shows as the ABSENCE of an indicator, so V3's indicator-only rule can rarely prove `default` either. V3's method tends toward `unobserved`, and every `unobserved` row is a no-go.
6. **V3: misleading wording.** The name `multiple_approvers_before_fu6` keeps the "before FU-6" framing that V3's own R-5 retires.

## Concessions

- **C-1.** M3 is weaker than I wrote. ccsession can take `CC_CLAUDE_FLAGS` from `~/.claude/ccsession.env` (comment at `:129-132`), which may not appear in the `claude` process's environment. M2 (argv) already captures the effect, so M3 corroborates and should not feed the verdict.
- **C-2.** V3's record metadata is better than V1's bare M1 to M5: session id, timestamp with timezone, evidence reference, acceptance reference, and the hand-launch versus poll label. The merge should add those fields to V1's block.
- **C-3.** V3's line-627 reading is more precise (X-002). V1 R-11 is compatible with it but should say "first test claim" explicitly.
- **C-4.** V2's #823 route is a concrete recommendation where V1 leaves D-3 open. V2 also correctly names `issue-pipeline-fu1.md` as the acceptance home, while V1 R-11 leaves the acceptance location vague.
- **C-5.** A config-based `default` verdict would be unsafe. V1 already guards against it (R-2 needs M5), but the merge should state V3's rule "never infer `default` from absence" in so many words.

## Per-point verdict table

| Point | Winner | Conf. | Evidence |
|---|---|---|---|
| S-001 | V1 | 60 | F1-F13 table, each with file:line, makes every later claim checkable; V3's E1-E9 is close |
| S-002 | V2 | 55 | Same option table as V1 plus a debt-cost column naming both warning sites and test sets |
| C-001 | V1 (=V2) | 80 | Count is the wrong axis; `validate_approvers` has no ceiling; generated files are multi-id by design |
| C-002 | V1 (=V2) | 85 | A flag forces rewriting `test_cli.py:369-374` and splits from `first_run.py:242-245` |
| C-003 | V1 | 70 | Argv bypass flag is direct positive evidence; `default` still needs in-session agreement; V3 alone tends to `unobserved` |
| C-004 | V3 | 60 | Session id, tz timestamp, acceptance ref make rows auditable; merge into V1's M1-M5 |
| C-005 | V1 | 80 | Only V1 fixes R13/R18 (`:642`, `:647`) and the FU-6 twin at `issue-watcher.md:865` |
| C-006 | V1 | 70 | R-11 is a checkable condition on the section 8.6 switch; V2 has none; V3's is unowned |
| C-007 | V2 | 55 | #813 precedent; but line 623 stays false until #823 lands, so "now" is defensible |
| C-008 | V1 | 65 | `permissions.defaultMode` and Orca's command setting are routes the others miss; V3's hook-fallback point is the best of the rest |
| X-001 | V1 | 65 | Config can prove bypass (positive evidence) but never `default`; V1's R-2 is already asymmetric |
| X-002 | V3 | 65 | Line 627: "Since 2026-11-17 the first session is the claim" |
| X-003 | V1 | 80 | Fires on the normal multi-id state; no exit while #722 holds; muddies the one actionable warning |

## Shared-assumption responses

- **A-001 QUALIFY:** the doc edits stand without the live test; only the verdict and the R-11 gate wait on it, and they stay closed (`unknown`) until it runs.
- **A-002 QUALIFY:** argv, env and settings can be read with `ps` and `/proc` by the same Linux user. Reading the mode inside the session is UNVERIFIED (V1 A-3), so `unknown`/`unobserved` must stay valid results.
- **A-003 ACCEPT:** the orchestrator confirmed both open on 2026-12-01, and no variant's decision depends on their wording beyond the summary.
- **A-004 ACCEPT:** grepping `tests/` for "second approver", "default, interactive" and "FU-6" finds nothing. The only runbook citations are line references in `tests/review/fixtures/reflect_cards/yaml-deviation-class.yaml`, which are already stale (e.g., ":637 FU-2 row") and are not checked against the doc.
- **A-005 REJECT:** the risk depends on who the actor is and what mode the session runs in, not on how many ids are listed; one shared login (#722) is just as risky with one listed id.
