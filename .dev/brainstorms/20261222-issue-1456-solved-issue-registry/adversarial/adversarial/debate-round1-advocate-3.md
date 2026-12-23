# Round 1: Variant 3 backend advocate

## Position summary
Variant 3 is the strongest base for reliable writes and reads: it defines conflicting records, uncertain posts, incomplete reads, safe file lists and recovery without changing issue settlement. Keep its conservative data rules, but borrow Variant 1's explicit first-run support for merge-closed issues and consider its read-only route for older named precedents.

Evidence names below refer to these live sources: Variant 1 (architect proposal), `/home/coder/workspaces/worktrees/IronClaude/issue-1456/.dev/brainstorms/20261222-issue-1456-solved-issue-registry/adversarial/adversarial/variant-1-opus-architect.md`; Variant 2 (evidence-led proposal), `/home/coder/workspaces/worktrees/IronClaude/issue-1456/.dev/brainstorms/20261222-issue-1456-solved-issue-registry/adversarial/adversarial/variant-2-sonnet-analyzer.md`; Variant 3 (backend proposal), `/home/coder/workspaces/worktrees/IronClaude/issue-1456/.dev/brainstorms/20261222-issue-1456-solved-issue-registry/adversarial/adversarial/variant-3-haiku-backend.md`. References below name their sections, not an implementation that already exists.

## Steelman of Variant 1
Variant 1 solves the adoption problem, not just the storage problem. Its “Registry form” can derive a named older precedent from exactly one merged closing pull request without publishing anything, and its writer explicitly handles an issue already closed by its merge when the audit provides a done verdict. Its rebuildable outside-checkout cache addresses growing history, and its requirements/tests table states how removal of each behavior should fail. These are real strengths even though the cache's correctness rules need tightening.

## Steelman of Variant 2
Variant 2 correctly separates the desired saving from the workers that cannot disappear while duplicate checks stay. Its “Root cause and evidence” traces each quoted worker run and labels the 35.6% token figure an upper bound, not a measured saving. It also identifies the exact 100-line command constraint, keeps existing agent files untouched, and proposes a cross-test that sends the real shell-rendered comment into the reader. That is the strongest evidence discipline and the smallest drafting surface of the three.

## Strengths claimed
1. Repeat-safe writes have a defined failure outcome. Variant 3, “Decisions”, says an identical valid payload is `already_present`, a different payload for the same repository/issue/PR is `conflict`, and an uncertain POST is not retried blindly. Its “Risks” honestly limits the guarantee to one logical entry under concurrent identical posts, not one physical comment.
2. Lookup cannot confuse failure with absence. Variant 3, requirement 3, requires a failed page, permission check, malformed response or incomplete scan to return `unavailable`, not `none`; its 30-second request and 120-second total budgets make the ordinary route explicit rather than silently selecting from partial data.
3. The record and the closing decision are separate. Variant 3, “Entry schema”, validates optional registry metadata separately so a bad registry section cannot invalidate a valid done verdict; requirement 2 keeps registry errors from changing issue/task/terminal behavior.
4. File reuse has a stronger boundary. Variant 3, requirement 6, excludes untracked, escaping, non-regular and symlinked paths, requires fresh reading and revalidation after tree changes, and prevents raw summary text from reaching a shell-capable worker. “Entry schema” also refuses truncated file lists rather than treating them as complete.
5. Worker reduction does not copy old routing decisions. Variant 3, requirement 4, combines the standard-depth flag-choice and body jobs with fresh reasoning, keeps every screening/judge job and leaves quick/deep safeguards alone. The real create contract currently chooses flags and a body separately at standard depth, as read in `/home/coder/workspaces/worktrees/IronClaude/issue-1456/src/superclaude/skills/sc-issue-protocol/refs/create.md`, “Wave 2” and “Wave 4”.
6. Acceptance evidence measures behavior. Variant 3, “Tests”, requires actual recorded Agent calls on the same frozen request/corpus and says a hand-made spawn fixture alone does not pass the saving criterion. This tests whether the route changed, not merely whether a counter can subtract two invented lists.

## Weaknesses identified in the other variants
1. Variant 1's cache needs rules for revoked records. “Registry form” refreshes only closed issues changed since a cursor, and “Create use” uses the cache after refresh failure; an issue reopened since the prior scan is absent from that closed-only refresh. No eviction or mandatory fresh issue-state check on cache reuse is specified. Variant 3's fresh state checks and unavailable result avoid adopting that stale record.
2. A marker is not a receipt for a full record. Variant 1's writer returns `already_there` when its marker counts, and Variant 2's requirements promise the same second-run result. Neither defines Variant 3's same-key/different-payload conflict or full read-back comparison after a possibly successful POST. A partial or conflicting record can therefore block repair without an explicit conflict outcome.
3. Variant 2 excludes a known closing route. Its “Who writes” requires a prior done marker and explicitly excludes merge-closed issues; the actual closed-issue branch returns before loading a verdict in `/home/coder/workspaces/worktrees/IronClaude/issue-1456/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, the closed-state branch read during this review. Variant 1 explicitly accepts a fresh audit verdict instead. Variant 3 should make that first-run case equally explicit.
4. Both alternatives accept weaker file evidence. Variant 1's “Stale check” asks whether the path is tracked, not whether the current file exists and is regular; Variant 2's check asks whether it exists in a commit tree, not the working tree. Variant 2's “Risks” even says a truncated entry remains usable. Variant 3 refuses incomplete lists and checks the file the next worker will actually read.
5. Old routing values are not new-request reasoning. Variant 1's “Create use” can skip even deep independent flag review when old flags agree; Variant 2 copies missing flags from a record whose schema has no `area`/type field. Variant 3's combined worker decides flags afresh and does not need the record to carry that missing field.
6. Association alone is weaker than the existing permission gate. Both readers' schema rules accept OWNER/MEMBER/COLLABORATOR association; the actual marker reader also calls the permission lookup before counting a marker (`/home/coder/workspaces/worktrees/IronClaude/issue-1456/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, “scan_marker”). Variant 3 preserves that stronger rule.

## Concessions
- Variant 3 cannot use an older named issue such as 926 without a structured entry: “Risks” and “Assumptions” deliberately exclude historical backfill. Variant 1's read-only derivation would solve that immediate example without a publishing migration; it deserves incorporation after the same eligibility and path checks.
- Variant 3's requirement 2 says “newly closed” while its recovery clauses cover already-closed issues. Adopt Variant 1's explicit first-run audit-verdict case; do not imply that a second run is inherently required.
- Variant 3 changes three worker-agent files and the verdict/result/template surfaces (“Files to change”), beyond the brief's original allowed files. The eventual plan must obtain scope clearance; this debate supplies none. Variant 2 has the smaller agent-file surface.
- No cache means repeated comment reads can hit the 120-second budget (“Risks”). Safe fallback is not a speed guarantee; elapsed time, API calls and successful match coverage need measurement.
- Combining jobs introduces a new worker contract and uses the flag-choice tier for drafting. Exactly one fewer successful spawn is not proof of fewer tokens or equal draft quality; the recorded comparison and required-section checks remain acceptance gates (“Requirements”, item 4).
- The original one-worker/no-judge criterion remains unmet. Variant 3 explicitly calls its replacement an amendment and returns the choice to the parent (“Owner decisions needed”). No owner approval is inferred.
- The diff's completeness claim for Variant 1 is stale: the live file's “Risks”, “Owner decisions needed” and “Assumptions” are filled. I do not score missing placeholders against it.

## Shared assumptions
A-001 | QUALIFY | A second comment does not write a repository file, but it is a new outward write that must be declared in closeout's matching boundaries; Variant 1's “Owner decisions needed” explicitly treats its scope as a decision, not blanket authority to post.
A-004 | QUALIFY | One entry may describe one target PR if it is labelled as that PR's file set; Variant 3's “Assumptions” says a whole multi-PR solution needs per-PR provenance, so no reader may call one entry the complete issue solution.
A-005 | QUALIFY | Future closeout coverage is conditional, not guaranteed; Variant 3's “Assumptions” limits automatic recording to future closeouts, while Variant 1's “Registry form” supplies read-only derivation for a named older issue.
A-007 | REJECT | Association alone is not sufficient, and the diff wrongly attributes this assumption to Variant 3: its “Entry schema” requires current close permission, matching the actual permission lookup in the closeout marker reader.
A-008 | REJECT | The diff's “Shared Assumptions” records the default branch as `integration`, not `master`; Variant 1's “Who writes” uses that verified result. Do not base coverage on the incorrect branch assumption or infer a measured frequency of merge-closes from branch identity alone.

## Position table
V1, V2 and V3 mean Variants 1, 2 and 3 above; none means no sole winner. Levels mean L1 surface wording/format, L2 component or interface structure, L3 state, guards, boundaries or repeat safety.

| Point | Winner | Evidence | Level |
|---|---|---|---|
| S-001 | none | All live variants now have filled required sections; Variant 1's final sections are not placeholders as the diff says. | L2 |
| S-002 | V3 | Its seven “Requirements” map each requested criterion to target files and behavioral checks directly. | L2 |
| S-003 | V1 | Its “Tests” table adds a concrete “Fails without the feature because” column that the other formats lack. | L1 |
| S-004 | none | Absolute versus relative presentation does not change the proposed reader/writer behavior. | L1 |
| C-001 | V3 | “Decisions” clearly places recording after issue settlement and audit and before terminal handling without Variant 2's mismatched step label. | L2 |
| C-002 | V1 | “Who writes” and requirement R4 explicitly cover an already merge-closed issue with the current audit's done verdict. | L3 |
| C-003 | V3 | “Decisions” combines checked verdict, completion-state read and freshly merged origin PR rather than mere closed state or a required historical marker. | L3 |
| C-004 | V3 | “Entry schema” defines one strict JSON object and one shared validator without an additional cache consistency contract. | L2 |
| C-005 | V3 | Requirement 3 declines optimization on incomplete reads and states bounded request/total runtime; Variant 1's cache reuse lacks explicit reopened-entry eviction. | L3 |
| C-006 | V1 | “Registry form” derives a named no-note precedent from one merged closing PR with no write, unlike the other variants' cold-start fallback. | L3 |
| C-007 | V3 | Requirement 6 checks local tracked regular non-symlink files and revalidates on tree changes, beyond tracked-index or commit-tree existence. | L3 |
| C-008 | V3 | Requirement 4 merges standard drafting jobs but retains fresh flag reasoning and quick/deep safeguards instead of trusting old routing values. | L3 |
| C-009 | V2 | “How claim uses” explicitly defines an idempotent marked summary block on re-claim without changing routing fields. | L3 |
| C-010 | V3 | “Tests” requires actual recorded Agent calls and refuses a hand-made count fixture as acceptance evidence. | L3 |
| C-011 | V2 | “Files to change” explicitly merges text into an existing command bullet to preserve the exactly-100-line pin. | L1 |
| C-012 | V2 | “Files to change” names the byte-copy test and mirror regeneration, while Variant 1 labels mirror checking unverified. | L2 |
| C-013 | V2 | “Files to change” avoids agent-file edits by passing sanitized data in existing prompts; Variant 3 needs broader scope for its combined job. | L2 |
| C-014 | V3 | “Entry schema” bounds kind and keywords and defines deterministic matching and ambiguous ties rather than adding a threshold configuration file. | L3 |
| C-015 | V3 | “Repeat-safe writes” defines payload equality, conflict, complete read-back and recovery after uncertain POST, not marker-only suppression. | L3 |
| C-016 | V3 | “Entry schema” requires full merge identity, complete file lists, strict keys/types and a valid test subset, and refuses truncation. | L3 |
| C-017 | V3 | “Entry schema” requires current permission to close, not only the comment's association class. | L3 |
| C-018 | none | Variants 2 and 3 both accept named phrases without adding Variant 1's new public command flag. | L2 |
| C-019 | V3 | Requirement 4 promises one fewer successful normal-route worker only for a stated standard-depth case and preserves screened/judged coverage. | L3 |
| C-020 | V2 | “Root cause and evidence” traces the quoted worker totals and marks achievable token savings unmeasured. | L2 |
| X-001 | V1 | Its explicit audit-verdict path handles merge-closed issues on the first eligible closeout; Variant 3's “newly closed” wording needs repair. | L3 |
| X-002 | V2 | It specifies no new line in the command and the same merged boundary bullet in the skill. | L1 |
| X-003 | V3 | “Files to change” puts the shared parser/serializer beside the writer and defines installed/project lookup and missing-helper fallback. | L2 |
| X-004 | V3 | The final acceptance run requires the caller's real spawn evidence rather than a manually invented baseline. | L3 |
| X-005 | V1 | Its read-only derivation addresses the motivating older named example without retroactive publishing. | L3 |
| X-006 | V3 | Requirement 6 checks the actual local files the next worker reads and excludes symlinks, rather than only a branch's commit tree. | L3 |

No tests, GitHub calls or source edits were run for this debate; proposed timing, concurrency behavior and worker savings remain unmeasured.
