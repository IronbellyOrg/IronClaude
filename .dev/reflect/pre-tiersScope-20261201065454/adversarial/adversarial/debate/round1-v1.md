## Advocate: Variant 1 (sonnet:analyzer)

Live files I Read for this statement: plan (TASK-WF-tiersScope-20261201-064958.md), source.md, docs/reference/model-aliases.md, tests/skills/test_model_alias_policy.py, tests/agents/test_tavily_tool_parity.py, src/superclaude/skills/sc-issue-protocol/refs/tiers.md, src/superclaude/skills/sc-implement-protocol/refs/retry.md, the cleanup-audit SKILL and command, docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md, .dev/issues/916/sweep-callers.sh, and the frontmatter of every plugins/superclaude/agents file.

### Position Summary (1-3 sentences)

V1 found the one finding that changes the plan (the Task 8 grep cannot see docs line 50), found the only live sentence that the plan's own scope narrowing leaves false (tiers.md:68), and raised the outside-a-tier-workspace exposure. V3 is the better-graded and more complete card and should be the base of the merge; V2's two Blocking grades do not survive a live check, and V1's three Notes (F4, F5, F6) are weak and I drop them.

### Steelman: Variant 2

The strongest version of V2 is a strict traceability audit. The spec writes "(README excluded)" in so many words (source.md:16) and says "read these, re-check them" about retry.md lines 187 and 189 (source.md:17). The plan drops both (plan:91 and plan:28), and the coverage matrix marked the inventory covered anyway. A plan that silently drops an explicit spec instruction is a coverage failure even when the dropped text looks harmless, and V2 is the only card that applied that rule without exceptions. V2 also stated plainly that it ran nothing and that runtime results are unverified, and it gave a clear verdict line.

### Steelman: Variant 3

V3 is the most complete and best-calibrated card (calibrated 0.82; calibration.yaml says no grade disagreements). Its F1 names the affected action and gives a working fix (`wait(s|ing)? for \[?issue #?932`). It separates "gap between plan and spec" from "flaw in the spec's premise" (F4). It finds the non-empty-guard hole with a repo precedent (test_tavily_tool_parity.py:51), the two other stale lines in model-aliases.md (39 and 45), and the narrowed edit scope (plan:21 against source.md:25). Its "Checked, no defect" section proves the new parity test would pass after Tasks 2 to 6, which is the evidence the plan most needs. It also grades the README and retry.md points as Notes, with reasons.

### Key Strengths Claimed (numbered, with evidence)

1. F1 is the one finding that changes a plan check. Live docs/reference/model-aliases.md:50 reads "(issue #916, waiting for issue #932)". The Task 8 pattern (plan:107) has `waits? for`, which matches "wait for" and "waits for" but not "waiting for". Lines 3, 33 and 194 are caught by `until`, `keep that alias` and `after issue #932`. Line 50 matches nothing, so an unedited line 50 prints nothing and the check passes. Spec item 4 (source.md:18) requires that sentence rewritten. V1 reported it with the exact line and the cause. V2 missed it (calibration.yaml: "missed by the card").
2. F2 is real and unique to V1 and V3's neighbour finding. tiers.md:68 says the issue workers and judges "are the files that pin a picker ID in frontmatter `model:`; the other agent, skill and command files ... name an alias". After Tasks 2 to 5 twelve more agent files pin `claude-gw-tier1b`, so the sentence becomes false. Plan line 21 narrows edits to `src/superclaude/agents/`, so nothing in the plan can fix it. This is a sentence the change itself makes false, which is the class spec item 4 cares about.
3. F3 identified the outside-a-tier-workspace exposure. test_model_alias_policy.py:26-28 says pinned agents "stop with E-TIER-UNAVAILABLE outside a ccsession tier workspace", and model-aliases.md:17 says outside tier mode Claude Code's own defaults stay in effect. V1 also named the plugin users as the most exposed group, which V3 did not.
4. F2 and F3 both said plainly that nothing named rests on them. That matches the grade rule: they are Medium, not Blocking.
5. V1's "Checked, no defect" counts (12 `sonnet` sources, 22 plugin `.md` files, 20 named plus `implement-retry-adviser` plus `workflow-reviser`) hold up. Live: Grep for `^model: sonnet` in src/superclaude/agents returns exactly the 12 named files; the plugin folder has 22 `.md` files and no README.

### Weaknesses in Variant 2 (numbered, with evidence)

1. F1 (README) is over-graded. A Glob of `plugins/superclaude/agents/*` shows no README. `_frontmatter_model` returns `None` for a file without a leading `---` (test_model_alias_policy.py:124-125). The source README has no frontmatter, so a plugin README would compare `None` with `None` and pass. V2 itself says "not a claim that the current files would fail". Dropping the words "README excluded" changes no outcome. By the grade rule this is a Note.
2. F2 (retry.md re-check) is over-graded and its premise is wrong in substance. Spec source.md:17 says in the same sentence that lines 187 and 189 are "for `implement-retry-adviser` (already `inherit`, not one of the 12)". I Read retry.md:185-190: both lines are about the launch alias and the primary ladder. A Grep of retry.md for all 12 agent names returns zero hits, and retry.md is under `src/superclaude/skills`, which Task 1's sweep covers. The "re-check" has nothing to find. Not Missing in substance; Note.
3. V2 missed C-001. A card that leads with "Verdict: FAIL" for two findings that grade as Notes, and misses the one finding that grades Blocking, has a verdict that is right by accident.
4. F3 is about the reflect run's own coverage matrix, not the plan, and it was already fixed (INF-019 added, per the diff analysis). It also says the plan "does preserve" the restriction. It does not: source.md:25 allows `src/superclaude/`, plan:21 allows only `src/superclaude/agents/`.
5. Self-confidence 0.96 against calibrated per-finding 0.45, 0.30 and 0.90. The card was overconfident on its two Blocking grades.

### Weaknesses in Variant 3 (numbered, with evidence)

1. F5 (developer guide line 414) is graded Medium but is not a plan weakness. The line says the policy test "requires `opus`, `sonnet`, `haiku` or `inherit`" except for the issue workers. I Read it. It has been stale since PR 935 (V3 says so), and the file is outside both the spec's and the plan's edit lists (source.md:25). A plan that must not touch the file cannot be faulted for not fixing it. This is a follow-up Note.
2. F2 is partly overstated. Line 39 ("cleanup-audit pin ... guards remain unchanged") is a fair Medium, because Task 3 changes what that guard asserts. Line 45 ("No production model field changes here") sits in the PR 935 allow-list paragraph and describes that policy PR, not this one. I grade line 45 a Note.
3. F3 says "three" cleanup-audit texts. Live there are more hits: SKILL.md:68, :95, :114 and commands/cleanup-audit.md:46, :56. The point stands but the count is low. V3 itself notes that tier 1b's first model is a Sonnet model here, so the text is stale rather than false. Medium is right.
4. F9 (reuse `.dev/issues/916/sweep-callers.sh`) is weaker than stated. I Read that script. It lists 32 other agent names, uses a spawn-like regex, and scans only `src/superclaude/skills` and `src/superclaude/commands`, not `cli` or the plugin folders. It cannot simply be reused for the 12 names without rewriting it. A Note at most.
5. F4 leaves the exact failure for the 12 agents UNVERIFIED (V3 says so). Fair, but V1's F3 adds the plugin-user exposure that V3 lacks.

### Concessions

1. My card was truncated in transport: no verdict line, no self-assessed confidence, and "Checked, no defect" stops after "12 + 21". I do not claim the missing part.
2. F1 is graded "Blocking" in its heading while the body says "borderline Medium". V3's version (same finding, affected action named, working regex, calibrated 0.85) is cleaner. V3's framing should win. The grade stays Blocking (Decision) under A-001.
3. F2 is wrong about the spec. I wrote that "the spec (source.md:25) limit[s] edits to the listed paths, and `tiers.md` is not among them". source.md:25 lists `src/superclaude/`, which contains tiers.md. Only the plan narrows the scope (plan:21). V3's X-001 reading is correct, and the calibrator flagged this too.
4. F3 says "the plan carries over 'behaviour does not change'". The plan has no such sentence (Grep of the plan for behaviour, ccsession, tier workspace and E-TIER: no match). The sentence is at source.md:7. V3's framing as a spec-premise issue is correct. The "consumer-unknown" tag was also misapplied, as the calibrator said.
5. F4 is not a defect. Test line 186 is the `def` of `test_every_agent_has_an_explicit_model_outcome` (I Read it; it ends at 198). The plan's "(line 186)" is a true locator. At most a wording Note, and I drop it.
6. F5 is not a plan defect. The plan uses 194, which is right. It is trivia about the spec.
7. F6 is mostly wrong. Task 6 says "some end with a `tools:` list or other keys". Live frontmatter shows 18 of the 20 end with `category:` and `disallowedTools:` (lines 4-5), and two end with `category:` only. "Other keys" is true. I was right only that none has `tools:`. Reject.
8. V1 missed V3's F2 (lines 39 and 45), F6 (non-empty guard), F3's cleanup-audit texts, F5, F7, F8 and F9. Coverage is lower than V3's.

### Shared Assumptions (A-001, A-002, A-003: ACCEPT/REJECT/QUALIFY + reason)

- **A-001: ACCEPT.** The grade rule counts a change to "an acceptance check" as Decision. Task 8's grep is the only mechanical gate for the doc rewrite, and it cannot fail on the line it exists to catch (docs:50 against plan:107). It does not matter that the task text names line 50; the check is wrong whatever the executor does.
- **A-002: ACCEPT.** retry.md is under `src/superclaude/skills`, which Task 1 sweeps. A Grep of retry.md for all 12 agent names returns zero hits (it names `implement-retry-adviser` twice). A "none found" there is the whole substance of the spec's re-check of lines 187 and 189.
- **A-003: QUALIFY.** A "within a few lines" proximity filter can miss a model value set far from the spawn. sc-reflect-protocol resolves aliases at Wave 0 (SKILL.md:125) and composes the reviewer spec at step 3A (SKILL.md:157), away from the spawn text. The plan bounds this: Task 1 names reflect §7.1 and the `workflow-reviser` start in remediation.md explicitly, and it must state the list may be incomplete and the `CLAUDE_CODE_SUBAGENT_MODEL` residual risk (plan:28). So the assumption holds for the two known callers and is disclosed for the rest. Not a defect.

### Per-Point Positions

| Point | Superior treatment (V1, V2, V3, or "merge V_+V_") | Proposed merged grade (Blocking (Decision/Missing/Safety) / Medium / Note / Reject / n.a.) | Disposition (KEEP / MERGE / DROP) | One-line evidence (file:line) |
|---|---|---|---|---|
| S-001 | V2 for having a verdict line; verdict to be derived from merged grades | n.a. | MERGE | V2 card line 5; merged set still has one Blocking (C-001), so FAIL stands, for a different reason than V2 gave |
| S-002 | V3 (9 findings, graded across all three levels) | n.a. | KEEP | V3 card F1-F9; V1 has 3 weak Notes, V2 has 3 findings |
| S-003 | V3 (Grade, Affected action, Evidence, Fix, Confidence) | n.a. | KEEP | V3 card F1 "Affected action"; V2 "What changes if corrected" also fits the grade rule; V1 has no such field |
| S-004 | V3 (complete card with a full "Checked, no defect") | n.a. | KEEP | V1 card line 3 and line 49: truncated, confidence "Not delivered" (conceded) |
| C-001 | merge V1+V3 (V3's affected-action framing and regex; V1 corroborates independently) | Blocking (Decision) | MERGE | plan:107 `waits? for` vs docs/reference/model-aliases.md:50 "waiting for issue #932"; source.md:18 |
| C-002 | V3 (F7) | Note | KEEP | test_model_alias_policy.py:124-125 returns None without frontmatter; no plugin README (Glob); source README has no frontmatter |
| C-003 | V3 (F8) | Note | KEEP | source.md:17 says "not one of the 12"; retry.md:187-189 are about launch alias; Grep of retry.md for the 12 names: 0 hits |
| C-004 | merge V1+V3 (V1: tiers.md:68 becomes false; V3: cleanup-audit "(Sonnet)" text and the "Haiku"-only guard) | Medium | MERGE | tiers.md:68; cleanup-audit SKILL.md:68, :95; test_model_alias_policy.py:323-330; plan:21 narrows source.md:25 |
| C-005 | merge V1+V3 (V3's spec-premise framing; V1's plugin-user exposure) | Medium | MERGE | test_model_alias_policy.py:26-28; model-aliases.md:17; source.md:7; plan has no such sentence |
| C-006 | V3 (line 39 Medium; line 45 Note) | Medium | KEEP | model-aliases.md:39 (guard "remains unchanged" vs Task 3 plan:49), :45; plan:104 lists only 3, 33, 50, 194 |
| C-007 | V3, downgraded from Medium (outside both edit lists, already stale since PR 935) | Note | KEEP | SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414; source.md:25 |
| C-008 | V3 | Medium | KEEP | plan:91 "hard-codes no count", no `assert files`; tests/agents/test_tavily_tool_parity.py:51 has `assert files` |
| C-009 | V3 (checked: line numbers right); V1 F4 dropped | Note | DROP | test_model_alias_policy.py:186 is the `def`, body ends 198; plan:91 locator is true |
| C-010 | V3 (checked; V2 agrees); V1 F5 dropped | Note | DROP | plan Task 8 uses 194 (docs:194 "after issue #932"); the spec's 150 is stale but the plan is right |
| C-011 | V3 (checked); V1 F6 dropped | Reject | DROP | plugins/superclaude/agents/*.md lines 4-5 are `category:` and `disallowedTools:`, covered by "or other keys" (plan:81) |
| C-012 | V2 (sole raise) but about the review's own matrix and already fixed | Note | DROP | source.md:25 vs plan:21; matrix extended (INF-019) per diff-analysis.md:13 |
| C-013 | V3 | Note | KEEP | .dev/issues/916/sweep-callers.sh:2-5 scans skills and commands only, with 32 other names and a spawn-like regex; not directly reusable |
| X-001 | V3 | n.a. | KEEP | source.md:25 allows `src/superclaude/`; plan:21 allows only `src/superclaude/agents/`; V1 and V2 both misread this |
| X-002 | V3 | n.a. | KEEP | plan has no sentence with behaviour, ccsession, tier workspace or E-TIER (Grep: no match); sentence is at source.md:7 |
| X-003 | V3 | n.a. | KEEP | test_model_alias_policy.py:186 is the function's `def`; V1 F4 misreads a true locator |
| A-001 | n.a. (ACCEPT) | n.a. | KEEP | grade rule counts an acceptance check; plan:107 |
| A-002 | n.a. (ACCEPT) | n.a. | KEEP | retry.md has 0 hits for the 12 names; file is inside Task 1's scan scope (plan:28) |
| A-003 | n.a. (QUALIFY) | n.a. | MERGE | sc-reflect-protocol SKILL.md:125 and :157 (alias and spawn composition are separated); plan:28 names §7.1 and discloses incompleteness |
