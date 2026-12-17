# Wave 3 steps 2-4: debate, scoring, base selection, merge (run inline by one agent)

Disclosure: the debate is one agent arguing every side in written turns. Each critique is preceded by a steelman of the proposal it attacks. No second reviewer exists; a reader should treat the scores as one analyst's judgment, not as independent agreement.

## Round 1: steelman then critique

**Steelman of P1 (by qa).** It is the only option that reaches the whole 3.15 percent, it uses a switch the vendor documents for exactly this purpose, it needs no repository edit and it is undone by deleting a key. Eight calls in 817,542 shows the owner almost never publishes.
**Critique of P1 (by qa).** The owner asked not to break sessions that publish pages. The switch is global: it also kills publishing in the sessions that do publish (this team's own tool list carries the tools). The docs say `enableArtifact:false` cannot be turned back on by a project or local file, so a per-project escape hatch does not exist; the only way back is editing the user file. If tool search or the harness only drops `Artifact` and keeps the other two names, the real saving is below the ceiling and nothing proves otherwise before a test (UNVERIFIED). A deny rule also invalidates the prompt cache once in sessions that are already running.

**Steelman of P2 (by architect).** Every change is inside files we own, reviewable, covered by git, and uses the documented `disallowedTools` field. No code path that publishes today is touched, so the failure mode "someone cannot publish" cannot occur. It can ship today.
**Critique of P2 (by architect).** It captures a small slice: about 700 transcripts by agent type (breakdown says 1,444 sessions) against 5,167, and none of the 3,723 general-purpose ones. Owner pays for 20 file edits and a mirror (`plugins/superclaude/agents/`) to save about 0.2 to 0.45 percent of the bill.

**Steelman of P3 (by qa).** It puts the switch where the cost is and publishing is impossible or already forbidden: worker sessions (WC-9), gateway sessions that cannot publish at all per the docs. Subagents inherit it, so the large general-purpose bucket is reached without losing interactive publishing.
**Critique of P3 (by architect).** The launcher is outside this repository's agent files; the covered share is unmeasured; an env var set by mistake on a person's session silently removes publishing, and the docs say once the env var is set no settings file turns it back on within that session. Whether sessions are logged in is unknown, so "cannot publish anyway" is not proven for any session class.

## Round 2: scoring (weights chosen to follow the owner's rule: risk 50, saving 25, reversibility and verifiability 15, effort and ownership 10; each 0-10)

| Proposal | Risk (10 = safest) | Saving | Reversible and testable | Effort and ownership | Weighted |
|---|---|---|---|---|---|
| P1 switch off globally | 3 | 10 | 8 | 10 | 6.20 |
| P2 subagent files only | 9 | 3 | 9 | 7 | 7.30 |
| P3 launch-scoped env | 6 | 6 | 7 | 4 | 5.95 |

Sensitivity: with risk weight 30 and saving weight 45, P1 scores 6.9 and P2 6.0, so the order flips only if the owner values the saving over publishing. That is an owner decision, listed in PROPOSAL.md.

## Round 3: diff analysis (what the three agree on, what differs)
Agreed (8): the tools are almost unused; official documented lever exists; `disallowedTools` is official; savings must be measured from transcripts; rollback must be one step; no change may alter a permission or guard; installed primitives must not name `src/superclaude`; a first live test must read the first request of a new interactive session.
Differ (2): scope (global vs agents vs launch) and who owns the change (us vs the launcher). Convergence: 8 of 10 points = 0.80 (self-assessed, one agent).

## Base selection and merge log
- Base: P2 (highest weighted score, lowest risk).
- Merged from P1: the documented switch as the step-2 candidate, with the verification gap (does it drop all three tools) turned into a test before anyone depends on it; the `/config` Artifacts row as the owner's own one-click rollback.
- Merged from P3: launch-scoped env as the step-2 alternative that keeps interactive publishing; recorded as needing a launcher owner.
- Dropped: overriding the built-in general-purpose agent with a custom file of the same name (unverified that a custom file replaces a built-in; changes that agent's prompt; high risk).
- Dropped: relying on tool search to defer built-in tools (no documented control; none observed on this host).
- Added by the merge: an ordered rollout with a measurement gate between steps.
