# Round 2, advocate for Variant 1 (opus architect): rebuttals

Re-read 2026-12-01, read-only: `docs/designs/issue-watcher-setup.md:264-278, 578-629, 688-712`; `src/superclaude/cli/issue_watch/first_run.py:1-26`; `src/superclaude/skills/ccsession-tag/ccsession:123-169` and its `exec` lines; `ccsession-orca:92-113`.

## Response to criticisms

**1. V2: "R-11 is scope creep."** Steelman: the issue asks for a mode record and a rule decision. A new condition on `enabled: true` is owner policy, and a doc-only fix should not invent policy. My answer, in two parts. First, R-11 adds no new rule on the hand path. It joins three rules the runbook already has: no enable until the live test passes (line 582), bypass needs written acceptance (line 626), and the 2026-11-14 acceptance covers the first test claim only (line 627). Second, and I concede this, I overstated R-11 as "a gate that can be checked". New evidence N1 shows it binds only the hand path (section 8.6). On the automatic path, code sets `enabled: true` without reading the live-test record or any acceptance. So a runbook R-11 gives false comfort on the path the Coder template actually uses. I withdraw R-11 as a requirement (see Merge position).

**2. V3: "R-2 mixes configuration with observation and conflicts with E-1."** Steelman: configuration shows intent, not effect. A verdict that ranks sources by "the safer-looking value" invents a fact. V3 is right that R-2 and E-1 disagree: R-2 ranks bypass first, but E-1 calls the same conflict `unknown`. I concede the precedence bug. What I keep is narrower. A bypass flag on the live `claude` argv is not wrapper intent. Every ccsession launch runs `exec "$CLAUDE_BIN" $CC_CLAUDE_FLAGS ...` (`ccsession:2460-2530`), so `ps` shows the flags the CLI actually received. That is positive evidence of bypass *at launch*. It is never evidence of `default`. Both labels block the gate, so the precedence question changes the label, not the go/no-go. The fixed rule is below.

**3. M3 reads `/proc/<pid>/environ`, which holds secrets.** I concede, and drop M3 entirely rather than fence it. `ccsession:151` says the environment carries auth tokens (from `~/.claude/ccsession.env`). M3 is also redundant (N2): both knobs end up on argv, which M2 already reads. No step reads the process environment at all, so R-4 goes away.

## Updated assessment

- **V2** moved toward the merged position after its Round 1 concessions: it now treats `ps` as strong evidence, not proof, allows `unobserved`, and adopts R13/R18 and R19. Its scope-creep charge lands partly (point 1). Two gaps remain. Its file list still skips the FU-6 twin at `issue-watcher.md:865`, and its I-4 ("re-read the acceptance") has no pass/fail condition. V3 also caught its retry argv count error: it is 14, not 13.
- **V3** wins on evidence discipline (C-003, C-004, X-001, X-002), and I adopt that whole frame. On the flag (C-001), its own confidence is 60 to 64, and it concedes that count does not measure actor risk. V3 is right that the duplicated warning site does not force a second site by itself. N3 is a stronger objection: a `check-config`-only warning is never seen on the automatic path.

## New evidence

- **N1.** On the automatic path, `enabled` is set by code. `issue-watcher-setup.md:707`: "A passing check sets `enabled` to `true`". `first_run.py:3-16` runs six mechanical steps (config, label, init_state, dry_run, lock, restart), none of which reads `issue-watcher-live-test.md`, a mode or an acceptance. The ship gate is also open (`launch.py:49`, `setup.md:710`). So on that path, production claims launch in whatever mode Orca's Claude command gives. Section 3 of V1 explains why that is likely bypass when the command is `ccsession-orca`.
- **N2.** `CCSESSION_PERMISSIONS` and `CC_CLAUDE_FLAGS` only shape `$CC_CLAUDE_FLAGS`, which is put on argv at every `exec` (`ccsession:159-165`, `:2460-2530`). M2 therefore captures them. The argv can also carry `--settings <file>` (`ccsession:1375`, `:1490`). That file is a fourth settings source M4 must read. A grep of `ccsession-tag/` finds no `defaultMode`.
- **N3.** `ccsession-orca:104-105` treats `--permission-mode` and `--settings` as value-taking flags passed through from its caller. So Orca, or the Claude command settings, can set the mode on argv. That is the FU-6 "Orca default arguments" question, and the M2 argv read answers it directly.
- **N4.** The automatic path's only report is `<state dir>/first-run.txt` (`setup.md:707`, `first_run.py:16-20`), not `check-config` output. V3's R-3 warning, added to `cli.py` only, would never appear where the owner reads results.

## Merge position

**C-003 verdict rule** (one rule per session kind, one time-stamped row per observation, with V3's R-2 metadata):
- **Proves bypass:** any one of these shows a bypass mode: (a) `--dangerously-skip-permissions` or `--permission-mode bypassPermissions` on the live `claude` argv (`ps -o args= -p <pid>`); (b) `permissions.defaultMode` set to `bypassPermissions` in the user, project or local settings, or in a `--settings` file named on that argv; (c) the in-session indicator. Verdict `bypass (at launch)`. It is not a claim about the mode for the whole session.
- **Never proves default:** absent flags; no `mode=` in the envelope; the hook fallback (`freshness-user-prompt.sh:24`); the value of `CCSESSION_PERMISSIONS`; the wrapper source; a launch receipt; no prompts being seen; the model's own report.
- **Proves default:** only a session-bound, time-stamped in-session observation of the default mode, or a raw `permission_mode: "default"` captured from that session's hook input, AND no item from "proves bypass".
- **Otherwise:** `conflict` (sources disagree; record both values, pick neither), or `unobserved` (no observation surface worked; record what was tried).
- **Gate effect:** `default` passes. `bypass` passes only if acceptance in `issue-pipeline-fu1.md` covers that session kind (V3 reading of line 627). `conflict` and `unobserved` (V1's old `unknown`) block, with no exception.

**C-006 (enable gate):** no new requirement. 14.2 gets one pointer sentence: before section 8.6, apply the verdict rule above with lines 626-627. Add a residual-risk row and an owner decision for N1: the automatic path enables with no live-test record and no mode verdict. Choices: accept it in writing, or file a follow-up to make `first_run` check the record (that is code, so out of scope for #818). This meets V2's scope objection and V3's "unknown never yields go" without claiming enforcement that does not exist.

**S-001 (layout):** one evidence table: V1's F-rows merged with V3's E-rows, duplicates removed, each with file:line. V2's seed-claim check becomes a column of that table. Requirements are numbered once. Keep V3's T-12 to T-15 as the manual live-test matrix. T-1 to T-11 go, because the flag goes.

**Unchanged:** DROP the count rule (C-001/X-003, made stronger by N4); no code, T10 pin byte-identical; R-8 to R-10 (R19, the FU-6 twin, R13/R18); hand launch never described as a poll launch (V3 T-15); delivery route stays owner decision D-3, with V2's #823 fold as the default.
