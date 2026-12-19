# Invariant probe (raw): fault-finder, Round 2.5

Scope: probes only the emerging consensus (merged verdict PASS, zero blocking, six "required before execution" edits, the three-part blocking rule) about the existing findings V1.F1 to V1.F4, V2.F3 and the merged V1.F2/V2.F2. No new card findings are introduced.

Short names: plan = TASK-WF-issueSummary-20261217-142855.md; source = source.md beside it; guide = docs/getting-started/installation.md; R1/R2 = round1/round2 files in this folder; SKILL = ~/.claude/skills/sc-implement-protocol/SKILL.md; cached = ~/.claude/plugins/cache/ironclaude/ponytail/5.3.3/hooks/. No branch-trace.md exists; the category 6 enumeration is inline in INV-001 and INV-006.

<!-- ENTRIES-BEGIN -->
ID: INV-001
CATEGORY: sufficiency_challenge
ASSUMPTION: Clause (iii) of the agreed blocking rule ("a numbered REQ ends with no evidence of any kind and the plan still reports it covered, with no one-clause fix inside the plan") is a real test that some finding could fail. It is not. Every finding a reviewer reports comes with a remedy, and almost every remedy fits in one clause, so (iii) can never fire for a finding that has a stated fix. It makes a finding non-blocking by construction.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Inline enumeration, plan-as-written against the three clauses.
  - Clause (iii) as applied in R2-variant-2 line 76: "Path (iii) is real only on the all-`not checked` branch, which the stop clause removes." The rule is judged against a plan that already contains the fix, not against the plan under review. R2-variant-1 lines 13 and 59 do the same ("the one clause in (b) closes").
  - The eight dispositions in R2-variant-2 lines 89-98 are all `false`. Each has a one-clause remedy attached, so none could have passed (iii).
  - Counter-example built from this plan. Delete Task 3 (plan lines 50-61). REQ-1252006 (source line 62) then has no test and no evidence in the plan. The shipped product still keeps `lite` (the merge adds only absent keys, R1-variant-1 line 11), so clause (i) does not fire. Clause (ii) does not fire. Clause (iii) does not fire either, because "add Task 3 back" is a one-clause fix. A plan with a whole requirement unowned would be PASS.
  - "Inside the plan" is ambiguous. Read as "no fix exists in the plan as written", it is true here (plan lines 73-77 hold no stop clause and no per-REQ label), so the all-`not checked` branch is blocking. The advocates silently read it as "a fix is easy to write", which the reviewer's own remedy text always satisfies.
  - Reachability of the branch as written: plan line 75 allows `not checked` with a reason; plan lines 74, 76, 77 can all pass with every section `not checked`; plan line 67 still says `Covers: REQ-1252004, REQ-1252005`; SKILL line 156 (Q8) treats a `compliant` task as complete. So with every acceptance line passing, the plan reports both REQs covered with zero evidence. That is (iii) read literally.
  - Partial mitigant, unverified: SKILL line 195 says a managed package always runs a fresh FINAL review that is "Not advisory and never skipped". I did not read refs/qa.md, so I cannot say the FINAL would flag a `Covers:` claim backed only by `not checked`.

ID: INV-002
CATEGORY: interaction_effects
ASSUMPTION: A defect that both advocates call "required before execution" can carry blocking=false without contradiction. It cannot. In a pre-execution review, "required before execution" is what blocking means; the consensus uses the word "required" and the flag `false` for the same item.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: R2-variant-1 line 108 ("Required edits before execution") and R2-variant-2 lines 152-157 ("Required one-clause edits before execution", six items) sit next to R2-variant-2 lines 89-98 (all `false`). Consequence for the pipeline: PASS lets the plan go to /sc:implement as written. The reviser agent in this session's agent list is described as repairing "only the blocking findings of a review report", so a non-blocking "required" edit has no stated path to be applied (I did not read the sc:workflow protocol, so this is unverified). Edit 5 (coverage slice "covered at source-read level") is not a plan edit: the plan has no coverage slice (plan lines 1-117); the slice sits in the reviewer brief (brief lines 16-36, cited in R2-variant-2 line 26), which no plan reviser edits. Owner memory "auto fix cycles" says blockers and mediums are fixed surgically; a PASS carrying two MAJOR items skips that cycle (memory text only, not checked against the skill).

ID: INV-003
CATEGORY: collection_boundaries
ASSUMPTION: The stop clause ("if all three sections are `not checked`, Task 4 is not complete") closes clause (iii). It does not, because it is task-wide and all-or-nothing while clause (iii) is per numbered REQ. Task 4 has three sections for two REQs: session start and subagent (REQ-1252004, source line 60) and `/ponytail lite` (REQ-1252005, source line 61), plan line 74. If only the `/ponytail lite` section is `not checked`, REQ-1252005 ends with zero evidence, the stop clause does not fire, and `Covers:` (plan line 67) still lists it. Same for REQ-1252004 if one limb (for example the session-start limb, "no `PONYTAIL MODE ACTIVE` context") is `not checked` and the subagent limb is read: partial evidence, REQ reported covered.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Plan lines 67, 74, 75; source lines 60-61; R2-variant-1 line 13 and R2-variant-2 line 82 both word the clause as "all three sections". The fix is cheap (make it per REQ: a REQ whose every section is `not checked` stops the task), which is exactly why INV-001 says the rule hides it.

ID: INV-004
CATEGORY: count_divergence
ASSUMPTION: The consensus edit list is the list both advocates endorsed, and the section counts it quotes stay true after the edits. Neither holds.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE:
  - Edit counts disagree: V1 lists four (R2-variant-1 line 108, one optional), V2 lists six (R2-variant-2 lines 152-158, one optional), the consensus summary lists five. The item missing from the consensus is the second clause of V2's edit 2: "list every hook the pinned manifest registers and whether any can emit context under `off`" (R2-variant-2 lines 83 and 154). That clause is the only edit aimed at the residue V1 calls open ("whether the pinned hooks manifest registers other context-emitting hooks", R2-variant-1 lines 65 and 108).
  - Section count: the stop clause says "three"; adding the statusline section makes four (edit 3); widening section 3 (edit 4) turns one behaviour into four (lite, full, ultra, bare). The clause must become "every section of a REQ", which feeds INV-003.
  - Task 5 change list: plan lines 89-94 are six bullets; edit 3 makes seven. The "otherwise unchanged" list at plan line 101 does not name the statusline paragraph (guide lines 517-524, which sit between the 504-515 and 526-535 ranges of plan lines 90 and 94).
  - Finding count: eight raw findings, five after the merges (V1.F1, V1.F2+V2.F2, V1.F3, V1.F4+V2.F1, V2.F3). R2-variant-2 lines 89-98 still list eight rows, so a consumer counting rows gets 8 and one counting merged findings gets 5.

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: The guard on `not checked` ("when it could not read that file", plan line 75) is a real gate. It is a self-report with no check, and it covers a narrower set of files than the behaviours depend on.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan lines 71 and 75 name three hook files. In the cached copy the deciding logic spans more: activate line 193 calls `getDefaultMode()`, which lives in ponytail-config.js (env var first at lines 85-88, then a config file, then `full` at lines 103-104); the subagent hook's silence comes from `readMode()` in ponytail-runtime.js (lines 75-81), not from the hook file alone (ponytail-subagent.js lines 17-22). A section that quotes only activate lines 33-36 satisfies plan line 75 yet omits the line that decides whether `off` is ever the value. Nothing makes a reviewer check that "could not read" was true: an executor can choose `not checked` on a reachable file, or quote a reachable file selectively. The guard also says nothing about "read but too little to decide", the likely WebFetch outcome (INV-007).

ID: INV-006
CATEGORY: sufficiency_challenge
ASSUMPTION: The all-`not checked` path is rare ("`not checked` because the source was unreachable should be rare", R2-variant-1 line 64), so the verdict can rest on a clause the advocates call cheap. Whether it is reachable in a realistic execution environment is what they disagree on, and neither reconciled it.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Falsifying condition for "the plan as written passes": the executor session cannot fetch the pinned source verbatim. Does it hold? Mixed and unresolved.
  - For reachable: R2-variant-1 line 64 reports a plain HTTP GET returning 200 with 9382, 3497 and 10370 bytes.
  - Against: R2-variant-2 line 121 reports that a direct GitHub API call from Bash "was refused by this session's launch guard", so its pinned read used WebFetch. The project rules and owner memory describe worker sessions running behind such a guard ("worker guard blocks commit", "launch guard blocks the merge"). An /sc:implement run of this plan is a worker session, not a review session; its guard rules are not in evidence.
  - The two reports used different endpoints (a plain GET versus the GitHub API), so they do not contradict each other. They do show that "read-only fetch" in plan line 71 names no method, and that at least one tested method is refused in at least one session.
  - Net: reachable in a realistic environment. I found no evidence that rules it rare, and the only environment-specific evidence supports it. The honest status of the consensus is "branch reachable, rate unknown", not "rare".

ID: INV-007
CATEGORY: guard_conditions
ASSUMPTION: "Nothing false ships" (R2-variant-2 lines 52-53) because Task 5 and Task 6 may say only what Task 4 supports (plan lines 87, 100, 117). That safeguard binds the docs to the artifact, not to the truth of the artifact. It assumes the artifact's "quotes with file and line range" (plan line 75) are verbatim.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The tool that remains when a Bash fetch is refused is WebFetch, which here answers a prompt "using a small fast model" (tool description), that is, it returns a summary. R2-variant-2 calls its own pinned reads "summarizer level" and "a WebFetch summary, not a verbatim read" (lines 55 and 121) and says it "did not myself confirm" V1's line numbers 73-133 (line 20). An executor in the same position cannot honestly give deciding lines with line ranges (plan line 75), so it either writes `not checked` (INV-001, INV-003) or writes reconstructed quotes. Reconstructed quotes pass plan lines 74-77 and then feed Task 5 and Task 6 as "evidence". The per-task reviewer in /sc:implement checks acceptance criteria against the executor's work (SKILL lines 146-149); nothing in the plan makes it re-fetch the pin. Rule (ii) ("a shipped statement is false") is the clause that would catch this, and it is never tested against that branch.

ID: INV-008
CATEGORY: interaction_effects
ASSUMPTION: Adding the stop clause is a free improvement. It interacts with the plan's own degraded path and with the environment from INV-006.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan lines 87, 100 and 117 already define what happens when Task 4 says `not checked`: word the sentence as not verified. That is a designed degrade path. The stop clause turns the same condition into an incomplete Task 4. SKILL line 156 (Q8): next task only "if complete (compliant, or non-compliant plus operator Ruling). Else STOP." So the first environment where the pinned source cannot be read (INV-006) halts Tasks 5 and 6, which carry REQ-1252003 and the whole guide and changelog work (plan lines 81-117), until an operator Ruling. Whether that is better than hedged docs is a design choice neither side priced. Both intents (hedge and continue, stop) would sit in the same plan, leaving plan lines 87, 100 and 117 as dead text for the all-`not checked` case.

ID: INV-009
CATEGORY: sufficiency_challenge
ASSUMPTION: V1.F1 (stale statusline paragraph, guide lines 517-524) is non-blocking because plan line 100 is a backstop: with every acceptance line passing, the unedited sentence cannot ship unhedged (R2-variant-1 lines 21 and 41; R2-variant-2 line 66). Both advocates also call that backstop "incidental, not a directive". If it is not a directive, the rule (ii) test ("with every acceptance line passing, a shipped statement is false") is met.
STATUS: ADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Guide lines 517-518: "the first session on the workspace gets a one-time note". Cached activate lines 33-36 exit under `off` before the statusline step (lines 73-74) and before the note is built and written (lines 133-163); both advocates report the same exit at the pin (R2-variant-1 line 20, R2-variant-2 line 20). Under the new default the note never appears in any session, not only the first, because every session start exits at line 33. Plan lines 89-94 do not name the paragraph and plan line 101 does not list it as unchanged. Plan line 100 reads "No sentence about session or subagent behavior is stronger than the evidence in `./artifacts/t4-pinned-hooks.md`", and Task 4 has no statusline section (plan line 74). /sc:implement reviews the diff of touched files (SKILL lines 142-144), and an unedited paragraph is not in the diff, so a reviewer can mark line 100 met without reading it. The consensus settles this with an interpretation of one acceptance line that its own authors call incidental. I rate that interpretation weak but not clearly wrong, hence MEDIUM, not HIGH.

ID: INV-010
CATEGORY: state_variables
ASSUMPTION: Source reading shows REQ-1252004 is "true of the product after Task 1" (R2-variant-1 line 49) because activate and the subagent hook exit under `off`. The subagent hook does not read the default. It reads a flag file that is per project directory and shared by every session in that directory, so the subagent half of REQ-1252004 is a function of other sessions' state.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Cached ponytail-subagent.js lines 17-22 exit only when `readMode()` is absent or `off`. ponytail-runtime.js lines 46-50: "sessions in the SAME repo still share one mode ... (last write wins)"; `setMode` writes the project and the shared flag (lines 60-66); `clearMode` removes them (lines 68-72). So (a) a session in the same project directory that ran `/ponytail lite` makes a second, default-`off` session's subagents receive rules; (b) if the session-start hook fails or times out (timeout 15 in claude-codex-hooks.json), a leftover `lite` flag from an old release survives and the subagent hook injects. For a fresh install and one session this does not bite. Task 4 sections (plan line 74) record neither, and the guide sentence in plan line 90 ("with the default `off` a session start and a subagent start get no Ponytail rules") is stated without the single-session condition. Low because the limit applies mainly to shared-directory use.

ID: INV-011
CATEGORY: state_variables
ASSUMPTION: Which hooks Claude Code loads at the pin is known or irrelevant. The only evidence is a root plugin.json that holds `{"name":"ponytail"}`, which R2-variant-2 (line 55) reads as "could not confirm that this is the file Claude Code loads".
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: In the cached 5.3.3 copy the root plugin.json is exactly `{"name": "ponytail"}`, while `.claude-plugin/plugin.json` carries `"hooks": ["./hooks/claude-codex-hooks.json", "./hooks/claude-band.json"]`; there is no hooks/hooks.json in hooks/. So the "name only" file V2 saw at the pin is probably the root file, not the loaded manifest, and the real manifest at the pin was not read by either advocate. `claude-band.json` is `{"hooks": {}, "modules": ["./band/register.tsx"]}` (a UI module). Plan line 71 tells the executor to read the manifest, but the Task 4 acceptance lines 73-77 do not require the artifact to name it or list its hooks, which is why V2's second clause (INV-004) mattered and was dropped from the consensus list. In plain terms: "no context appears under `off`" is argued from three files, and nothing in the plan makes the executor show those are all the context-emitting hooks.

ID: INV-012
CATEGORY: count_divergence
ASSUMPTION: The pinned-file line numbers the two advocates quote (activate 33-35 versus 33-36, subagent 19-21, tracker 112-124, statusline nudge 73-133) can be copied into plan edits or findings as citations. They come from two non-verbatim reads.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: R2-variant-1 lines 20 and 49 (pin: activate 33-35, subagent 19-21, tracker 112-124) versus R2-variant-2 line 20 (pin: activate 33-36, and "I did not myself confirm V1's line numbers 73-133"). Cached: activate 33-36, subagent 20-22, tracker `lite` at line 105 and bare `/ponytail` at 109-119. R2-variant-1 lines 20 and 76 also say all three pinned files differ from the cache by `diff -q` and that the differences were not characterized. Plan line 76 requires the artifact to list every behaviour that differs from the 5.3.3 lead; with three differing files that list is non-empty by construction, yet no advocate has it. Fine for a verdict, wrong for a citation.

ID: INV-013
CATEGORY: interaction_effects
ASSUMPTION: The agreed blocking rule fits the purpose of a pre-execution review. The pre-execution use of sc:reflect is described (skill list in this session) as validating a plan "against its driving spec/PRD for coverage and best-practice compliance". The rule makes a coverage gap blocking only when a numbered REQ ends false or a statement ships false, which a pre-execution reviewer can almost never show.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Clauses (i) and (ii) are judged on the delivered state, which a pre-execution reviewer cannot see; clause (iii) is non-falsifiable (INV-001). What remains catches an omitted task (REQ-1252001 with no Task 1) and not much else. R1-variant-1 line 46 and R1-variant-2 line 45 each proposed a rule that made the same findings non-blocking, and R2 only adjusted the wording. The brief's only stated rule is that "a MINOR finding is never blocking" (diff-analysis line 56); the consensus rule turns MAJOR findings into advisory ones without a brief rule saying so. The severity word (MAJOR on V1.F1 and V1.F2) and the blocking flag now disagree in meaning: MAJOR no longer implies any consequence.
<!-- ENTRIES-END -->

## Fault-finder conclusion

The merged PASS does not follow from the evidence in this folder. It follows from a blocking rule whose third clause cannot fail (INV-001) and from a "required before execution" list that nothing enforces (INV-002).

Which existing finding should carry blocking=true:

1. **V1.F2 merged with V2.F2 (REQ-1252004 and REQ-1252005 can end with zero evidence while Task 4 still claims `Covers:`): blocking=true.** Read literally, the agreed rule's clause (iii) is met by the plan as written: plan line 75 permits `not checked`, plan lines 74, 76, 77 can all pass, plan line 67 still claims the REQs, and the plan holds no fix. The branch is reachable in at least one observed environment (INV-006). The proposed stop clause is also too narrow, because it is task-wide while the gap is per REQ (INV-003). The repair is one clause, so making the flag true costs one surgical fix, while leaving it false leaves the gap with no owner (INV-002). If the consensus insists on false, the PASS has to be stated as "PASS only after these edits are applied", and the stop clause has to be per REQ.
2. **V1.F1 (statusline paragraph, guide lines 517-524): keep false, with a condition.** The paragraph is false under the new default (INV-009), but plan line 100 gives a weak backstop and the fix is local. If the edits in the consensus are not applied before execution, this finding moves to blocking=true under clause (ii), because an unedited paragraph passes every acceptance line.
3. V1.F3, V1.F4 (and V2.F1 merged into it) and V2.F3: false. Nothing in my probe changes them.

Other points to carry into the merge:
- Fix the wording of clause (iii) so "inside the plan" means the plan as written (INV-001), or drop the clause.
- Do not put pinned-hook line numbers into plan text or findings until someone has read the pinned files verbatim (INV-012).
- Restore V2's manifest-listing clause to the edit list (INV-004, INV-011) and widen Task 4's file list to the config and runtime files that decide the behaviour (INV-005).
- Resolve the stop-versus-hedge conflict before editing: plan lines 87, 100, 117 and the new stop clause cannot both be the plan for all-`not checked` (INV-008).
- Say in the guide wording that subagent silence assumes no other session in the same project directory has turned Ponytail on (INV-010).

Limits of this probe: I read the debate files, the plan, the source, the guide, the cached 5.3.3 hooks and manifests, and the implement skill. I did not read the pinned v5.4.0 files, refs/qa.md, the sc:workflow protocol or the reviewer brief, and I ran nothing that changes state.
