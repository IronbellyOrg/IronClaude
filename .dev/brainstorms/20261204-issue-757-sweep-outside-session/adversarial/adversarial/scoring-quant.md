---
artifact: scoring-quant
layer: quantitative (deterministic, text-based, no quality judgment)
variants: [A, B, C]
generated: 2026-12-04
inputs:
  - adversarial/adversarial/blind/variant-A.md
  - adversarial/adversarial/blind/variant-B.md
  - adversarial/adversarial/blind/variant-C.md
  - seed-brief.md (source requirements)
  - adversarial/adversarial/diff-analysis.md (cross-variant contradictions X-001 to X-008, read for context only)
formula: quant_score = RC*0.30 + IC*0.25 + SR*0.15 + DC*0.15 + SC*0.15
---

# Quantitative scoring of blind variants A, B, C

Base directory for all paths: `.dev/brainstorms/20261204-issue-757-sweep-outside-session/`. Counts were taken with one read-only batch of `grep`/`awk`/`sed` over the three variant files (no live command, no git, no gh). Line numbers below are file line numbers of the variant files.

## 1. Metric 1: requirement_coverage (RC)

Method. The requirement list is built first from `seed-brief.md` (27 items = 5 Success Criteria + 6 Constraints + 7 open questions + 4 issue acceptance criteria + 5 owner additions of 2026-12-03). A requirement is matched (yes) when the variant contains a statement that addresses it (keyword or three consecutive words). A question Qn is matched when the variant states a decision on it. RC = matched / 27. Evidence is the quoted phrase.

| ID | Requirement (source) | A | B | C |
|---|---|---|---|---|
| SC1 | Two unchanged ticks: no wake, no coordinator-facing output, no model turn, no new report file | yes: "Two unchanged complete ticks: no send, no stdout, no new file under `.dev/sweeps/`" | yes: "G1 no turn, wake or coordinator-facing output when nothing changed" | yes: "Two complete unchanged ticks perform no send, model call, or publication." |
| SC2 | One wake per distinct change, delivered at least once | yes: "at-least-once delivery of each distinct change" | yes: "G2 one wake per distinct change, at least once" | yes: "Each stable transition has one logical event." |
| SC3 | Writes confined to own state and `.dev/sweeps/`; test pinned | yes: "Boundary test records paths of patched `os.open`, `os.replace`, `os.rename`, `os.unlink`" | yes: "Writes only to its state file, the ask store, the run ledger and `<root>/.dev/sweeps/`." | yes: "All writes stay inside checker-owned XDG state and the existing project sweep folder." |
| SC4 | WC-16, "Liveness supervision", orchestrator-mode.md describe one division of duty | yes: "so both files match word for word" | yes: "G5 WC-16, "Liveness supervision" and `docs/designs/orchestrator-mode.md` agree." | yes: "Apply the same replacement to the matching paragraph in" (orchestrator-mode.md) |
| SC5 | Decisions with a recommendation each: scheduler, state source, wake sender, scope, cadence | yes: "### D1. Scheduler and where it runs (Q1)" ... "### D5. Cadence and health limit (Q5)" | yes: "**D1. Scheduler (Q1).** Recommended:" ... "**D5. Cadence and health (Q5).** Recommended:" | yes: "D1, Q1: system cron owns scheduling." ... "D5, Q5: five-minute collection, fifteen-minute checker health limit." |
| CN1 | No model in the outside job; read-only apart from own state and report files | yes: "Build one model-free job" | yes: "G3 one model-free job, one sweep per tick" | yes: "collects current project state without a model" |
| CN2 | WC-10 and WC-16 stay authoritative: only Orca stall proofs; sweep recommends nothing; missing heartbeat is absence | yes: "A wake is never a stall proof (WC-10)." | **no**: zero hits for WC-10, WC-19, "recommend" or "heartbeat" as a rule; only context "the stall rules fire on the absence of change" (line 13), which does not restate the constraint | yes: "Retain the WC-10 rule: only Orca stall proofs make a worker stalled; a missing heartbeat is absence, never death, and the sweep recommends nothing." |
| CN3 | Compatible with `orchestration check --wait` and its re-arm | yes: "keep the command and its `--types`" | yes: "`status` stays in `--types`" | yes: "Timeout still re-arms; it does not force another sweep." |
| CN4 | No `src/superclaude` path in installed primitives; synced core file (`make verify-sync`); generated copies never staged | yes: "then `make sync-dev`, `make verify-sync`; nothing under ... is staged" | yes: "synced core file: `make sync-dev`, `make verify-sync`; never stage ..." | yes (indirect, no `verify-sync` literal): "Update contract pins and sync tests without staging generated copies." |
| CN5 | Every live check named as a later, owner-gated step | yes: "Every later step is a live Orca action or an install and needs the owner's go in chat" | yes: "Live, each a separate owner-gated step approved in chat before any build or install" | yes: "This session performs none of these live actions." |
| CN6 | Spec only, no code | yes: "Status: requirements, no code" | yes: "Design requirements, not code." | yes: "This is a requirements document, not deployment approval." |
| Q1 | Scheduler | yes: "hybrid, system cron for the watcher, the existing Orca automation for the sweep" | yes: "Recommended: extend the ask net." | yes: "D1, Q1: system cron owns scheduling." |
| Q2 | State to compare | yes: "`latest.json` is the input, an own state file is the baseline" | yes: "Recommended: own state file beside the ask store" | yes: "D2, Q2: maintain a durable delivery ledger." |
| Q3 | Wake sender and identity | yes: "the cron process sends with `--from <coordinator handle>`" | yes: "Recommended: the model-free process that compared sends" | yes: "D3, Q3: the checker sends directly." |
| Q4 | Scope: sweep-change only, or the whole 2026-12-03 addition | yes: "Rejected: sweep-change wake only." | yes: "Recommended: one issue, three phases." | yes: "D4, Q4: include the full owner addition." |
| Q5 | Cadence, health limit, idle-wait cost | yes: "Watcher tick every 5 minutes" | yes: "ride the 5-minute ask-net tick; health limit 15 minutes (3 ticks)" | yes: "D5, Q5: five-minute collection, fifteen-minute checker health limit." |
| Q6 | Unscanned sources must not give false "no change" | yes: "Rejected: partial treated as complete." | yes: "Recommended: a tick is complete, partial (any `sources[].unscanned`) or unreadable." | yes: "D7, Q6: incomplete means degraded." |
| Q7 | One sweep per tick or two | yes: "The ask net's sweep is the single producer." | yes: "Recommended: one, reused from `check()`." | yes: "D6, Q7: one collection per tick." |
| AC1 | No per-tick coordinator output and no model tokens on an unchanged tick | yes: "`tick` uses no model, starts no agent, never calls `orchestration check`" | yes: "no send, no output, only `last_tick_at` changes" | yes: "Quiet tick stdout and stderr are empty." |
| AC2 | Wake on a real change | yes: "sends one Orca `status` wake only on a real change or a first-time outstanding decision" | yes: "sends the wake itself" | yes: "It wakes the coordinator only for a material change, a due ask relay, or a health transition." |
| AC3 | Read-only apart from own state and report files | yes: "Writes: state file, lock, renamed-aside corrupt file" | yes: "Writes only to its state file, the ask store, the run ledger" | yes: "Filesystem instrumentation rejects other writes." |
| AC4 | WC-16 and "Liveness supervision" updated | yes: "`### WC-16. Coordinator loop`" and "`### Liveness supervision`, per-type paragraph" | yes: "`### WC-16. Coordinator loop`: replace" and "`### Liveness supervision`, "The wait."" | yes: "change these exact headings: “Liveness supervision” and “WC-16. Coordinator loop.”" |
| OA1 | Deploy the merged ask net | yes: "Install the ask net" (rollout step 2) | yes: "A: deploy the ask net with the owner's go (U1)" | yes (indirect): "Deliver the merged ask-net behavior through the common checker" and "Verify deployment status first." |
| OA2 | Merged-PR check | yes: "Merged-PR check | Yes, detector 2" | yes: "B: merged-PR and claim-without-worktree checks as extra fingerprint keys." | yes: "include merged-PR and claim-without-worktree observations" |
| OA3 | Claim-without-worktree check | yes: "Claim-without-worktree check | Yes, detector 3" | yes (same B phrase as OA2) | yes (same C phrase as OA2) |
| OA4 | Timeout on every `orca terminal` read | yes: "Timeout on every `orca terminal` read" (scoped to the watcher's own path) | yes: "C: a timeout on every `orca terminal` read" | yes: "bound every terminal read" |
| OA5 | Drop the implement-finished watcher | yes: "Drop the implement-finished watcher | Yes" | yes: "drop the implement-finished watcher" | yes: "retire the implement-finished watcher after handover" |
| | **Matched / 27** | **27** | **26** | **27** |
| | **RC** | **1.00000** | **0.96296** | **1.00000** |

Notes: B has no statement of the WC-10 rule (its only hit for "stall" is the context phrase in the "does NOT save" paragraph). C is scored yes on CN4 and OA1 by keyword ("sync tests without staging generated copies"; "ask-net" with "deployment status") although both are indirect.

## 2. Metric 2: internal_consistency (IC)

Method. IC = 1 - contradictions / claims, per variant.

- Claims = distinct falsifiable statements in the decision sections (A lines 13-60 = Section 2; B lines 42-63 = Section 3; C lines 17-31 = Section 2). Operational count: T + H + R - VG where
  - T = sentence terminators `[.!?]` followed by whitespace or end of line, after deleting `**`, the label `Choice.`, and B's label `D<n>. <title> (Q<n>).`; abbreviation lookbehinds for `D<n>`, `e.g`, `i.e`; heading lines (`#`) excluded.
  - H = decision statements that sit in a `### D<n>` heading (A only, 7) because headings are excluded from T.
  - R = table body rows in the decision section (A only: 6 rows in the D4 scope table; header and separator excluded).
  - VG = vague-list hits inside the decision section (0 in all three).
- Contradiction = two statements of the same variant that cannot both hold as written (a number or a rule stated two ways), with no qualifier tying them together. Cross-variant conflicts (diff-analysis X-001 to X-008) are not counted.

| Variant | T | H | R | VG | Claims | Contradictions | IC |
|---|---|---|---|---|---|---|---|
| A | 42 | 7 | 6 | 0 | 55 | 1 | 1 - 1/55 = 0.98182 |
| B | 39 | 0 | 0 | 0 | 39 | 1 | 1 - 1/39 = 0.97436 |
| C | 45 | 0 | 0 | 0 | 45 | 1 | 1 - 1/45 = 0.97778 |

Contradictions counted (both quotes):

- **A-1** (rule stated two ways, baseline movement). FR-004: "The delivered baseline moves only after a send returns `ok: true`" (line 70). Against Section 4, line 91: "a version bump re-baselines that detector silently (no wake)", and Section 6, line 119: "first complete snapshot becomes the baseline silently". A baseline moves with no send.
- **B-1** (rule stated two ways, sweeps per tick). Section 1, line 9: "G3 one model-free job, one sweep per tick", and D6 "Rejected: two sweeps". Against D6, line 58: "`relay --send` keeps its own sweep and never runs the change check". On a tick where asks exist and the paid agent runs, `check()` and `relay --send` each sweep.
- **C-1** (rule stated two ways, delivery order). Section 5: "Retry the oldest pending event once per due tick before newer delivery." Against the same section: "an urgent ask must not wait behind a general-event backlog." One rule is strict oldest-first, the other lets an urgent ask overtake it.

Checked and not counted (borderline, kept out so the count stays strict):

- A: Section 1 "The ask net stays the only sweep producer" vs D6 fallback "Only when it is stale does the tick run `superclaude sweep run`": the fallback runs only when the net did not publish, so two sweeps in one window do not occur.
- A: "wake only on a real change or a first-time outstanding decision" vs the `blind` and `net_lapsed` event kinds: both are listed in the Section 5 `kinds[]`, treated as health changes.
- B: G1 "no ... wake ... when nothing changed" vs FR-008 `watch_degraded` after the health limit: a health transition.
- B: FR-005 "baseline moves only after an accepted send" vs "An id leaves `delivered_decisions` only after 2 complete ticks without it": housekeeping of a set, not a delivered change.
- C: envelope field `duplicate_possible` vs "Never edit a queued payload under its ID": C puts duplicate uncertainty "in transport metadata".
- C: D5 "fifteen-minute degraded delivery limit" vs Section 7 "Fifteen minutes without completion means stale; ten minutes ... means degraded": naming only, numbers agree.
- Numbers cross-checked and equal within each variant: A 5-minute tick, 600 s freshness, 55-minute lapse (FR-009, D5, Section 6, Section 7), 180000 and 2700000 ms = 3 and 45 minutes; B 15 minutes = 3 ticks, 12 an hour at 300000 ms, 20 an hour at 3 minutes, 1.33 an hour at 45 minutes; C 5/10/15 minutes, 120 s tick, 10 s read, 90 s collection, exit codes 0-8 and the exit codes quoted in Section 7 (6 overlap, 5 corrupt, 4 refused, 3 partial).

## 3. Metric 3: specificity_ratio (SR)

Method. SR = concrete / (concrete + vague), counted as token occurrences on the body text of each variant. Excluded: lines 1-3 (title, subtitle, metadata), heading lines (`#`), blank lines, table separator rows. There is no table of contents in any variant.

Concrete pattern (`grep -oP`, `LC_ALL=C`, alternation so spans do not overlap; one match = one token):

```
`[^`]+`|"[^"]+"|\xe2\x80\x9c.*?\xe2\x80\x9d|\b[A-Za-z0-9_-]+\.(?:md|py|json|yaml|lock)\b|\b[a-z][a-z0-9]*(?:_[a-z0-9]+)+\b|(?<![\w\-./])\d[\d,.]*\d?(?![\w])
```

That is: backticked spans (named files, commands, fields), straight-quoted and curly-quoted phrases (quoted source phrases), bare file names, snake_case field names, and numbers not attached to an identifier (so `FR-001`, `D1`, `E12` do not count).

Vague pattern (`grep -oiP`, whole words, case-insensitive; the six words of the brief plus close synonyms):

```
\b(appropriate(ly)?|as needed|properly|adequate(ly)?|should consider|might|various|etc|best[- ]practices?|reasonable|suitable|robust|as required|where possible|if possible|sufficient|generally|typically|usually)\b
```

| Variant | Body lines | Concrete tokens | Vague tokens | SR |
|---|---|---|---|---|
| A | 98 | 393 | 0 | 393 / 393 = 1.00000 |
| B | 112 | 409 | 0 | 409 / 409 = 1.00000 |
| C | 70 | 131 | 0 | 131 / 131 = 1.00000 |

Remark: the fixed vague list has no hit in any variant, so SR does not separate them. The explicit labels `UNVERIFIED` and `PROPOSED` are counted as neither concrete nor vague (they are epistemic tags, not hedges). C has a much lower concrete density (131 tokens in 70 body lines against 393 in 98 for A and 409 in 112 for B) but the ratio metric does not show it.

## 4. Metric 4: dependency_completeness (DC)

Method. Internal references are matched by fixed patterns; each is resolved if its target exists in the same variant. Excluded as external: references that name another document (`research section 3`, `research-deep.md section 4`, `accuracy-check.md row 11`), contract and test IDs from `results.md` (`T0` to `T3`, `M1` to `M4`, `S9`, `S14`, `WC-10`, `WC-19`), `Q1` to `Q7` (they point at the seed brief), and the definitions themselves (`### D<n>`, `**D<n>`, table rows `| FR-nnn |`, `| E<n> |`, bullets `- LC<n>`, `Phase A` used as a section label, `T-A`..`T-G` list items). A composite such as "section 7, item 2" is one reference.

Patterns: `\bD[0-9]+\b`, `\bFR-\d{3}\b`, `\bE\d{1,2}\b`, `\bLC\d\b`, `\b[Ss]ection \d+`, `\bitems? \d+`, `\bPhase [A-Z]\b`, `\bG[0-9]\b`, `\bU\d+\b`.

| Variant | References found (internal) | Resolved | Unresolved | DC |
|---|---|---|---|---|
| A | D5 x2 (item 4 of Section 7; rollout step 6); FR-001 and FR-013 (test plan "FR-001 to FR-013"); "section 7, item 2" (line 105); "section 4" (failure table, line 117); "item 1" (line 134) = 7 | 7 | 0 | 7 / 7 = 1.00000 |
| B | D1 x1, D7 x2; E1..E20 x36 (E-table has E1 to E21); LC1 x4, LC4, LC5, LC6 (LC1 to LC6 defined) = 7; "Section 6" (line 53) and "section 6" (line 79); "Phase B" x2 (lines 53, 85; phase B defined in D4); G1 x1 (line 50; G1 to G5 defined line 9); U1 x2 (lines 52, 161) = 53 | 51 | 2 (`U1`: used as "(U1)" and "owner's U1 go", defined nowhere in B) | 51 / 53 = 0.96226 |
| C | "section 5" (Section 4 table row `pending`, line 58) = 1 | 1 | 0 | 1 / 1 = 1.00000 |

Remarks: A's pointer "Carry forward (section 4)" resolves because Section 4 exists; the carry-forward rule itself is written in D7 (Section 2), so the pointer is loose, but the metric tests existence only. C has almost no cross-references, so its DC rests on one reference.

## 5. Metric 5: section_coverage (SC)

Method. SC = number of H2 headings (`^## `) in the variant / maximum across variants. Counted with `grep -c '^## '`.

| Variant | H2 count | SC |
|---|---|---|
| A | 10 | 10 / 11 = 0.90909 |
| B | 10 | 10 / 11 = 0.90909 |
| C | 11 | 11 / 11 = 1.00000 |

(H3 count: A 7 (`### D1`..`### D7`), B 0, C 0; not used.)

## 6. Arithmetic

quant_score = RC x 0.30 + IC x 0.25 + SR x 0.15 + DC x 0.15 + SC x 0.15

- **A** = 1.00000 x 0.30 + 0.98182 x 0.25 + 1.00000 x 0.15 + 1.00000 x 0.15 + 0.90909 x 0.15
  = 0.30000 + 0.24545 + 0.15000 + 0.15000 + 0.13636 = 0.98182 -> **0.982**
- **B** = 0.96296 x 0.30 + 0.97436 x 0.25 + 1.00000 x 0.15 + 0.96226 x 0.15 + 0.90909 x 0.15
  = 0.28889 + 0.24359 + 0.15000 + 0.14434 + 0.13636 = 0.96318 -> **0.963**
- **C** = 1.00000 x 0.30 + 0.97778 x 0.25 + 1.00000 x 0.15 + 1.00000 x 0.15 + 1.00000 x 0.15
  = 0.30000 + 0.24444 + 0.15000 + 0.15000 + 0.15000 = 0.99444 -> **0.994**

## 7. Final table

| Variant | RC | IC | SR | DC | SC | quant_score |
|---|---|---|---|---|---|---|
| A | 1.000 | 0.982 | 1.000 | 1.000 | 0.909 | 0.982 |
| B | 0.963 | 0.974 | 1.000 | 0.962 | 0.909 | 0.963 |
| C | 1.000 | 0.978 | 1.000 | 1.000 | 1.000 | 0.994 |

## 8. Reproduction notes and limits

- Re-run: apply the three greps of section 3 to the body file (`awk 'NR>3 && $0 !~ /^#/ && $0 !~ /^[ \t]*$/ && $0 !~ /^\|[-: |]+\|$/'`), the sentence-terminator count of section 2 to the decision line ranges A 13-60, B 42-63, C 17-31, and the reference patterns of section 4 to the whole file. RC and the contradictions are read from the quoted text and are the only parts that need reading rather than a pattern.
- Limits: the claim count is a sentence count, so it follows prose style (C writes long paragraphs but has 45 sentence-level claims in 15 lines); a period inside quotes before a closing quote is not counted; with one contradiction per variant, IC differs only through the claim count, so a one-contradiction change moves a score by about 0.005 to 0.007.
- No judgment of quality is in this file; the qualitative layer is separate.
