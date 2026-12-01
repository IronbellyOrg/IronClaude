# Decision specification: issue criteria as a checked source document

## 1. Position

Change both claim and reflect, with claim owning normalization and reflect recognizing one checked document block, not GitHub issue layouts. Choose **C**, defined here as a deterministic producer adapter, unchanged coverage matching, and an additive provenance receipt from reflect. Carry the block through brainstorm and design, then let workflow snapshot it normally. Keep the parse-density guard and all existing review-risk rules. This fixes missing source material without disguising uncertain prose as authoritative requirements or promising that every issue receives Tier 1. The seed names A–D but does not actually define A–C; the table below makes those working definitions explicit rather than claiming they were supplied. All proposed file names, fields, commands and behavior below are design decisions, not claims that they already exist.

Evidence was gathered with Read, Grep and Glob. No fresh codegraph run-state envelope was supplied, so codegraph was not used. No tests, installs, network calls or repository mutations were run. Repository-relative citations below are rooted at `/home/coder/workspaces/worktrees/IronClaude/issue-899`.

## 2. Answers to open questions 1–8

1. **Origins are inconsistent.** The command's feature templates have `Acceptance Criteria` checkboxes, with a permitted `Not known yet` placeholder; both bug templates instead provide `Expected Behavior` and reproduction steps. The website feature form has Problem, Proposed solution and additional context, without a criteria field. Brainstorm produces a merged requirements document. Build a structured adapter, not a requirement that authors use one template. Evidence: `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:19-21`, `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md:19-21`, `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:16-22`, `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md:16-22`, `.github/ISSUE_TEMPLATE/feature_request.yml:17-41`, `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:53-60`.

2. **Claim owns issue shapes; reflect owns its existing generic requirements interface plus a receipt.** The worker currently writes prose, estimates and routing, but the summary template has no criteria section. A script must produce the criteria block after the worker returns. Reflect must not acquire a second set of issue-heading heuristics. Evidence: `src/superclaude/skills/sc-issue-protocol/refs/claim.md:54-64`, `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md:1-24`, `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md:21-60`.

3. **Do not remove `parsed-sparse` in this change.** It correctly reports inference-heavy input, although it is not a complexity classification. Improving the source may naturally change the ratio; do not clear the flag because an issue is called simple. The existing pre-filter is table-wide, with explicit pins above it. The two measured examples cannot establish its independent value: their low confidence and poor mapping also support escalation. Evidence: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:284`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md:420-432`. The measurements are reported, not independently reproduced here; see section 9.

4. **Bugs get source preservation, not a new workflow.** Normalize an existing Expected Behavior section as declared conditions; retain reproduction steps as context, never as success conditions. If expected behavior is absent, preserve unstructured quotes for existing Pass 2. Leave simple bugs on troubleshoot → implement; carry the block into the remediation source when a medium/complex bug actually goes through workflow. Evidence: `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:12-22`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md:14-20`.

5. **Use a minor reflect bump, proposed 1.10.0.** Add only `issue_criteria`, an advisory receipt. Do not rename fields, change parsed-only coverage, exempt a source from escalation, or make this receipt a new gate. A changed gate or field meaning requires a major bump, not a minor justified by adding a field. Test the helper, producer checks, carry path, contract compatibility and actual skill behavior. Evidence: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:992-1017`, `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md:67-79`.

6. **Preserve criteria through every transformation, not merely the first summary.** Brainstorm must reattach the checked block after adversarial merge; design must preserve it in its output; workflow verifies before taking its byte-exact source snapshot and puts each declared ID in a real task line. This is necessary because the medium/complex chains plan from the design, not the claim summary. Evidence: `src/superclaude/skills/sc-issue-protocol/refs/chains.md:11-16`, `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:307-317`, `src/superclaude/commands/design.md:28-34`, `src/superclaude/skills/sc-workflow-protocol/refs/input-parse.md:39-46`.

7. **Consume the central decision; retain review evidence.** Once issue 923 defines its result, callers supply its depth through the existing depth input. Reflect keeps confidence calibration, coverage, citations, regression detection and the review-risk escalation rules; none becomes an estimate of implementation hours or product complexity. Do not copy the claim hours table or create a criteria-count scorer. The central ownership direction is taken from the brief and is UNVERIFIED against the live issues. Existing evidence: `src/superclaude/skills/sc-issue-protocol/refs/claim.md:66-74`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md:390-432`.

8. **Build source normalization, carry checks, task references and the additive receipt now.** Central scoring, evaluator placement and policy precedence wait for 923. Do not touch workflow's reflect invocation, owned by 898. Evidence for the existing boundary: `src/superclaude/skills/sc-workflow-protocol/SKILL.md:87-95`; dependency constraint: `.dev/brainstorms/20261201-issue-899-reflect-acceptance-criteria/seed-brief.md:43-49`.

## 3. Options table

A–C below are explicit working definitions because the seed omitted their definitions. D follows the seed's description of adding labels at issue creation. “No bump” means no reflect return-contract change, not permission to make unversioned semantic changes.

| Option | What changes and files touched | Contract bump | Acceptance Criteria heading, no issue edit | Done when heading, no issue edit | Free-form, no issue edit | Bugs | Decision |
|---|---|---|---|---|---|---|---|
| A: claim only | Issue summary template, claim ref and new criteria helper; carrier instructions still required for non-simple chains | None if reflect is untouched | Script emits existing supported IDs | Same normalization | Preserve quotes; Pass 2 remains | Expected Behavior or quotes; existing chains | Viable smaller option, but no explicit receipt tells operators which issue revision reflect reviewed. Reject as the final solution. |
| B: reflect only | Reflect extraction ref and skill, plus a means of supplying raw issue text | Major if parsed-sparse or existing gate meaning changes; additive new source alone can be minor | Can parse it only if it actually receives the issue body | Same input problem | Existing inference can work only on supplied text | Needs Expected Behavior support; simple bugs still bypass reflect | Reject. The body was already lost before reflect; changing its parser cannot recover omitted text. |
| C: producer normalization plus consumer receipt | Issue helper/refs/template; brainstorm/design carry rules; workflow source validation/task references; reflect receipt/report/contract compatibility | Minor, proposed 1.10.0, with all old formulas and gates intact | Normalize declared items to supported IDs | Same | Checked quote-preserving fallback; no automatic promotion to declared criteria | Declared Expected Behavior or quotes; preserve current routes | Choose. One shape adapter and one matcher; source revision is visible. |
| D: require labels in new issue bodies | Create templates/ref and downstream carry; any new ID family also needs reflect changes | None for already-supported IDs; otherwise depends on actual change | Old issues remain unfixed | Old issues remain unfixed | Old issues remain unfixed | Existing bug layouts still need another solution | Reject. It fails the no-issue-edit constraint and does not repair the backlog. |

The current missing-source boundary is concrete: claim's required summary fields omit criteria, and workflow passes its snapshot as the spec. Evidence: `src/superclaude/skills/sc-issue-protocol/refs/claim.md:61`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md:91`.

## 4. The data contract

### Name, ownership and exact shape

Introduce document schema **`issue-criteria/1`**, independent of reflect's return-contract version. The heading is exactly `## Issue acceptance criteria`. The block is bounded by `<!-- issue-criteria:v1:begin -->` and `<!-- issue-criteria:v1:end -->`, exactly once per document. Metadata is one fenced JSON object; the rendered conditions are ordinary Markdown outside that fence. JSON examples below show schema fields, not valid example values.

```text
<!-- issue-criteria:v1:begin -->
## Issue acceptance criteria
```json
{"schema":"issue-criteria/1","issue_url":"<url>","issue_number":899,"kind":"feature","body_sha256":"<64 lowercase hex>","body":"<exact issue body as a JSON string>","status":"explicit","rows":[{"key":"c000001","id":"REQ-899000001","basis":"acceptance-criteria","body_spans":[[12,12]],"parent_key":null,"quote":"<exact original span>"}],"ignored":[]}
```
### Declared conditions
- REQ-899000001 <condition text>
### Other issue text
> <non-extracted issue prose, verbatim apart from quote markup>
<!-- issue-criteria:v1:end -->
```

The outer display fence above illustrates a document containing a JSON fence. The real block has only the JSON fence. No generated ID appears in a second unfenced metadata table. Empty subsections are omitted. Metadata serialization uses UTF-8, sorted keys, JSON string escaping and one terminal newline; body newlines inside the JSON string are escaped. This keeps issue-supplied backticks from closing the metadata fence.

Required metadata fields are exactly those shown. `kind` is `feature|bug`; `status` is `explicit|quote-only|empty`; each row's `basis` is `acceptance-criteria|done-when|expected-behavior`. `ignored` is an ordered list of `{body_spans, reason}` for omitted placeholders, comments and code. Unknown fields are rejected for schema 1 by the producer verifier; a future schema needs an explicit reader decision. `quote` retains original Markdown markers and line breaks; rendered condition text is a deterministic projection of that quote, not a worker paraphrase.

Claim's orchestrator writes the block from script output. The model worker writes only the human summary. Brainstorm, design and troubleshoot act as carriers. Workflow reads the canonical conditions to write task references. Reflect reads the same document with its existing two-pass extraction and emits an advisory provenance receipt.

### Deterministic extraction

1. Capture the raw body once from GitHub as JSON, with issue number, URL and title. Validate types and the already-resolved origin/issue identity. Body SHA-256 is over the UTF-8 bytes of the decoded body, without trimming or newline conversion. Do not hash the JSON envelope or `updatedAt`: comments and serialization must not alter criterion identity.
2. Scan lines with an explicit fence state for backticks and tildes, ignoring fenced code and HTML comments for extraction. An unclosed fence runs to end of body. Retain the full body in metadata regardless; do not execute links, code or commands from it.
3. Recognize ATX headings of levels 1–6 after case-folding, whitespace collapse and removal of one optional trailing colon: `Acceptance Criteria`, `Done when`, and, for bugs only, `Expected Behavior`. A section ends at the next same-or-higher heading. Treat unrecognized layouts as the quote fallback, not a parser error.
4. Under recognized headings, extract list items and standalone non-list paragraphs in document order. A list row owns its direct text and continuation lines, but not nested child items. Flatten nested items into separate rows, recording `parent_key`; prefix the child's rendered condition with the ancestor text, without ancestor IDs, to preserve meaning. Parent text remains a separate declared row when nonempty. Do not silently discard a parent as “just a group.”
5. Omit entries whose entire trimmed visible payload is empty, `Not known yet`, `_No response_`, `TBD`, `TODO`, or `...`, case-insensitively. Omit a whole angle-bracket-only template placeholder. Do not remove a sentence merely because it contains one of those words. Record omissions. Preserve checked and unchecked conditions identically; a checked box does not waive plan coverage.
6. Keep duplicate conditions at different source positions as distinct rows. Deduplicate only the same source span encountered twice by the scanner. Different wording is never merged. This favors preserving obligations over artificially improving the parsed/inferred ratio.
7. Assign ordinal keys `c000001`, `c000002`, etc. IDs are `REQ-` plus the decimal issue number plus the six-digit ordinal, e.g. `REQ-899000001`. Reject more than 999,999 rows rather than widen the scheme silently. Identity is the tuple `(issue_url, body_sha256, key)`, not the bare displayed ID across revisions.
8. Project all remaining nonempty, non-placeholder prose outside extracted spans into `Other issue text`, preserving source order and wording with Markdown quote markup. Keep reproduction steps, constraints and exclusions as context. Strip fence contents from this visible projection; they remain in the raw body. Do not label this material with synthetic parsed IDs. Pass 2 must decide which quoted content is a requirement and cite the current spec lines.
9. `explicit` means at least one declared row. `quote-only` means no declared rows but some visible source prose. `empty` means neither. An issue may have explicit criteria plus other prose that produces inferred requirements; do not suppress that inference.

Reject duplicate block delimiters, reserved delimiters occurring in projected text, malformed metadata, conflicting generated IDs elsewhere in the target document, or a projection inconsistent with the captured body. This is input validation, not an excuse to rewrite the issue. Fenced JSON is deliberately out of the existing requirement parser's scope; the parser already skips fenced code. Evidence: `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md:205-223`.

### Re-claim, revisions and integrity

Store the raw input and canonical block under proposed immutable paths `.dev/issues/<N>/criteria/<body_sha256>/issue.json` and `criteria.md`. The latter begins with the normal issue summary title before the block, preserving the locator's title convention. Existing files are reusable only if their bytes equal the expected output; never overwrite differing bytes at a digest path. These machine artifacts are explicit exceptions to the skill's template-first rule, like its existing machine JSON exception at `src/superclaude/skills/sc-issue-protocol/SKILL.md:52`.

Re-claiming the same body reuses the same criteria bytes and replaces, never appends, the one block in the human summary. Summary prose can change; criteria cannot. No timestamps enter the block. Comments are accuracy-check evidence, not silently merged acceptance criteria.

If a prior canonical summary pins another body hash, save the new revision artifacts and stop before Wave 3 with proposed `E-CRITERIA-REVISION-CHANGED`. Leave the prior summary, next steps, running worker and plan unchanged. Report both hashes and the new criteria path for a fresh planning decision. Do not quietly reuse an old plan against a new body. Existing old-shape summaries have no trustworthy prior body hash: bootstrap a new snapshot and report that its prior revision is unknown, rather than claiming the old plan was validated against it.

Existing workflow source snapshots remain authoritative for their own packages; do not fetch live GitHub data during reflect. The byte-exact snapshot rule already exists at `src/superclaude/skills/sc-workflow-protocol/refs/input-parse.md:39-46`. The current re-claim permission and marked-comment reuse exist at `src/superclaude/skills/sc-issue-protocol/refs/claim.md:40-45`; this proposal adds a source-revision safety condition before assignment, rather than changing comment identity.

## 5. Chosen design

### New helper, proposed interface and exits

Add `src/superclaude/skills/sc-issue-protocol/scripts/criteria.py`, standard library only. Keep one implementation of extraction, rendering and verification. The existing packaged script precedent is standard-library code with explicit exits at `src/superclaude/skills/sc-issue-protocol/scripts/origin_repo.py:1-50`.

Proposed CLI, invoked through `uv run --no-project python <resolved-helper> ...`:

- `extract --issue <issue.json> --kind feature|bug` prints the canonical block to stdout.
- `verify --document <document> [--issue <issue.json>]` prints one JSON receipt; with `--issue`, it also checks the captured origin body, not merely a self-consistent embedded body.
- `carry --source <source-document> --document <draft-document>` prints the draft plus the source's exact block. An identical existing block is retained once; a different block is an error, not silently replaced.
- Exit 0: valid, including `quote-only` and `empty`. Exit 2: argument or unreadable/invalid input. Exit 3: integrity, delimiter or ID collision failure. Exit 4: no criteria block in a document passed to verify/carry. Errors go to stderr without printing the issue body.

The helper writes nothing and does no GitHub lookup. Callers write its validated stdout using their existing artifact-writing permissions. Extraction finding nothing is data, not an error. Revision comparison is claim orchestration, not another helper mode or an extra service. Concurrency assumption: one claim orchestrator owns an issue directory at a time; do not claim this read/Write sequence provides cross-process transactional locking.

Installed lookups name `~/.claude/skills/sc-issue-protocol/scripts/criteria.py` first, then `.claude/skills/sc-issue-protocol/scripts/criteria.py`. Neither installed primitive names a repository source path. This spec names source paths only as maintainer build targets.

### Build targets and exact responsibilities

| Source file or area | Section to change and acceptance condition |
|---|---|
| `src/superclaude/skills/sc-issue-protocol/scripts/criteria.py` (new) | Implement the complete adapter and read-only CLI above, with deterministic output and explicit failures. |
| `src/superclaude/skills/sc-issue-protocol/SKILL.md` | Files inventory; machine-artifact exception; claim Waves 2/4 summary; explain revision stop. Do not alter the hours rubric or create-depth mapping. |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | After existing Wave 2 checks and before Wave 3, capture raw JSON and enforce revision comparison. In Wave 4 pass the fixed snapshot to the worker, append the script block after the worker returns, then verify against that snapshot before Wave 5. |
| `src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md` | Add the reserved criteria heading/insertion slot below the ordinary summary sections; keep the summary title and existing metadata keys. The worker cannot fill this slot. |
| `src/superclaude/skills/sc-issue-protocol/refs/chains.md` | Add a carry invariant for chains and stage routes, without changing depth, implementation boundaries or the default chain commands. |
| `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md` | Wave 1 reads and preserves the input block; Wave 3, after successful/partial merge copy, uses carry and verifies before handoff. Adversarial authors can debate new requirements, not rewrite the inherited block. |
| `src/superclaude/commands/design.md` | Analyze records the input block; Document appends it unchanged and validates it. Issue-derived file handoffs require an actual output file, using the existing output surface, not a chat-only design. |
| `src/superclaude/skills/sc-workflow-protocol/SKILL.md` and `refs/input-parse.md` | Wave 0 verifies a present block before package creation; preserve byte-exact source copying. Wave 2 places each declared ID on an actual task description or acceptance-criterion line. Permit the read-only verification helper in the helper list. Leave the Wave 4 reflect call untouched. |
| `src/superclaude/skills/sc-reflect-protocol/SKILL.md` | Add advisory block verification before 1B.0; add receipt to section 9.1 and an optional-reader row in 9.3. No changes to 1B.2b, 5.1 or 5.3. |
| `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md` | Explain that generated IDs are ordinary supported IDs; metadata is fenced and ignored by extraction. Retain the complete matching/formula rules. |
| `src/superclaude/skills/sc-reflect-protocol/refs/report-template.md` | Version reference and a short criteria provenance subsection, including invalid/absent/helper-unavailable warnings. |
| `src/superclaude/cli/reflect/panel_lint.py` and affected tests | Add version-aware acceptance of the new stable receipt while retaining historical 1.8/1.9 shapes. Do not simply disable unknown-key checks. |
| `plugins/superclaude/commands/design.md` and workflow skill mirror | Carry only the relevant matching behavior changes; do not turn this into an unrelated mirror reconciliation. |

The issue skill inventory is two-way tested: adding a script without naming it breaks the inventory test. Evidence: `tests/skills/test_issue_protocol.py:147-157`. Design has a separate plugin command copy; its existing flow is visible at `plugins/superclaude/commands/design.md:25-31`. Changes to other worker agent definitions are unnecessary because the orchestrator owns the new block; do not rely on a worker obeying a “copy exactly” instruction.

### Task matching and carrier completeness

A declared row is parsed by the existing regex. A task must contain the literal token on a task line; an ID present only in the source, header, footer or a separate coverage table is not a task implementation. Do not turn on fuzzy IDs. An inferred row still gets `INF-NNN`, a verbatim quote of at most two sentences and a current `source.md:line` citation. It matches one best task at word containment of at least 0.6, with the existing stopwords and tie-breaks. Neither this adapter nor a model decides matches. Evidence: `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md:32-60`, `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md:85-109`.

Carry is required for summary → brainstorm seed → merged requirements → design → workflow source, and for troubleshoot report/remediation source → workflow when that path runs. Add the latter instruction in proposed edits to `src/superclaude/skills/sc-issue-protocol/refs/chains.md`: the launched chain must use carry on its troubleshoot-produced source before invoking workflow. Do not modify troubleshoot's general debugging algorithm. Direct calls that were not issue-derived remain unchanged.

Before finalizing every carrier output, verify equal issue URL, body hash and block bytes with its input. If a merge drops the block, reattach it deterministically. If it changes the block or collides with a generated ID, stop that transformation and report the conflict; do not bless the altered output. Workflow cannot discover a completely lost block by magic: therefore the upstream carry checks and their end-to-end test are shipping requirements, not documentation-only suggestions.

Workflow must still consider constraints and design requirements outside the inherited block. Do not replace the full design with the criteria alone, or exempt prose elsewhere from Pass 2. Coverage of a source row means a planned task reference, not proof that the task actually satisfies the condition.

### Reflect receipt and compatibility

Proposed sole new stable top-level field:

```yaml
issue_criteria: null  # absent block, including historical summaries and non-issue specs
# When present:
# {schema: issue-criteria/1, issue_url: <url>, body_sha256: <hex>,
#  block_sha256: <hex>, state: verified|invalid|helper-unavailable,
#  source_status: explicit|quote-only|empty|null, declared_count: <int|null>}
```

`verified` means the embedded body, generated rows and rendered block agree. It is not proof of a live GitHub revision, authorship or completeness of inferred requirements. `block_sha256` hashes the exact bounded block bytes. On an invalid block, untrusted metadata values are null, except the observed schema where safely parsed. This receipt never changes `status`, `coverage_pct`, `coverage_pct_union`, `coverage_degraded`, selected tier or any consumer gate. Reflect continues its existing generic audit with a loud provenance warning. The checked issue→workflow chain rejects an invalid block earlier; standalone reflect remains backward-compatible and does not certify its provenance.

That separation is intentional: making an invalid receipt block a formerly allowed reflect run would be a gate semantic change and require a major release. If that stronger standalone guarantee becomes a requirement, change this decision to a major bump and migrate all section 9.3 consumers first. Do not conceal that change inside 1.10.0.

Preserve old semantics exactly: parsed-only `coverage_pct` and `unmapped_requirements`; union fields and union-based density; inferred-count comparison for `parsed-sparse`. Existing evidence is at `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md:67-79`. The wrapper accepts unknown top-level fields when parsing and rejects unknown major versions, so a major is materially more expensive: `src/superclaude/cli/reflect/contract.py:65-82`, `src/superclaude/cli/reflect/contract.py:178-193`.

## 6. Fit with one central depth and complexity system

**Consumes:** the central evaluator's eventual depth result, its provenance when defined, and explicit user overrides through existing interfaces. No new depth flag, complexity schema or policy thresholds are designed here. The current reflect depth overrides already exist; issue 898 owns delivery from workflow. Evidence: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:390-399`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md:91`.

**Keeps:** evidence quality, requirement mapping, confidence calibration, regression debate, undefined coverage and review-risk signals. A review may need a panel even when implementation is small; that is a finding about the review evidence, not a second rating of implementation complexity. Existing signals and decisions are specified at `src/superclaude/skills/sc-reflect-protocol/SKILL.md:401-432`.

**Must not duplicate:** claim's hours-to-complexity table, create's depth-to-Complexity mapping, implement's size classification, or a new weighted score based on criteria count. Existing independent tables are visible at `src/superclaude/skills/sc-issue-protocol/refs/claim.md:66-72` and `src/superclaude/skills/sc-issue-protocol/refs/create.md:36-38`. This work adds no new one and does not pretend to unify them before 923.

Keep today's precedence until the central framework settles it: quick is a hard Tier-1 pin with warnings, deep is a hard Tier-2 pin, and standard/default uses the existing review-risk rubric. Do not reinterpret a centrally supplied quick as merely advisory in issue 899; that changes existing behavior. The future framework must explicitly decide which review safeguards may override a centrally chosen depth. Its scoring, placement and precedence integration belong in one linked follow-up after 923, coordinating 721, 930 and 898; this read-only task files nothing.

## 7. Failure modes and operations

- **Nothing extracted:** emit `empty` with omission reasons and preserve the body. No placeholder receives an ID. Reflect's existing zero-requirements route remains loud; workflow may independently find nothing actionable. Do not report 100% coverage for zero rows. Existing behavior: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:280-284`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md:67`.
- **Free-form only:** emit `quote-only`; quote-pinned Pass 2 remains necessary. `parsed-sparse` and Tier 2 may remain correct. The success target is usable source evidence without editing the issue, not universal automatic Tier 1.
- **Worker rewrites criteria:** it does not own them. Claim discards any worker-authored insertion slot content, renders from the fixed snapshot and verifies. If the final written summary still fails verification, stop before recommendation/post/launch. Never silently fall back to the paraphrased block.
- **Old-shape summary:** reflect emits `issue_criteria: null` and runs exactly the old extraction and routing. It neither claims criteria preservation nor fetches a live replacement. A new claim can bootstrap the new shape; old packages stay frozen.
- **Changed body after claim:** reflect reviews its snapshot. A later re-claim detects the new hash and pauses before assignment/copy/launch; it never mutates an approved plan to follow a moving issue. Comments do not mutate acceptance scope automatically.
- **Missing helper:** a new claim or carrier requiring it stops before producing a claimed checked handoff. Standalone reflect reports `helper-unavailable` and performs only its old generic audit. Do not require the issue skill merely to review an unrelated spec.
- **Truncated/tampered carrier:** verify body hash, source spans, row order, rendered text, delimiters and ID uniqueness. A single removed row is a failure even when every remaining ID matches a task. Checksums catch accidental changes, not a malicious author rewriting both the body and its checksum.
- **Rollback:** stop emitting new blocks/receipts together in producers, keep historical artifact bytes, and restore the previous shipped primitive set. Supported `REQ-` IDs still work with the old matcher. Do not delete existing issue revisions or mutate task packages. Keep lint support for already-written 1.10 contracts so rollback does not erase audit readability.
- **Observe after shipping:** use local existing run artifacts, not new remote telemetry. Record receipt state, body/block hash, declared and inferred counts, unmatched rows, final tier, overridden warnings and fired rule. Group runs by task package and source hash, not copied artifact count. Compare matched declared conditions and known missing-condition detection before comparing time or Tier-1 share. Existing tier audit fields are documented at `src/superclaude/skills/sc-reflect-protocol/SKILL.md:436-460`.

## 8. Build slicing, tests and evals

All implementation waits for an approved written build plan; this document is a decision variant, not permission to mutate source. Build the following slices now, without waiting for 923.

1. **Adapter and claim boundary.** Add the helper and proposed `tests/skills/test_issue_criteria.py`. Cover both headings; case/colon variations; explicit paragraphs; free-form; bugs; placeholders; checked boxes; nested continuations; identical text at distinct positions; fences/comments/unclosed fences; reserved delimiters; malformed JSON; invalid spans; deterministic serialization; unchanged-body replay; and changed-body revision stop. Extend existing `tests/skills/test_issue_protocol.py` for inventory, orchestrator ownership and pre-assignment comparison. Acceptance is byte equality and exact row sets, not substring-only assertions.
2. **Carrier chain and task references.** Add proposed `tests/skills/test_issue_criteria_carry.py` with transformations through summary, brainstorm merge, design and workflow snapshot. Test the troubleshoot→workflow route too. Remove, rewrite and duplicate the block and require failure; inject an ID collision; ensure nested IDs land in actual task lines. Verify a fully missing upstream carry step is caught by chain tests. Include stage-plan paths and title retention for the locator. Add a fixture proving constraints outside the block survive.
3. **Receipt and version compatibility.** Add proposed `tests/cli/reflect/test_issue_criteria_contract.py`; extend `tests/cli/reflect/test_panel_contract_lint.py` and `tests/cli/reflect/test_verdict_mapping.py`. Keep a historical 1.9 fixture and add a proposed `tests/cli/reflect/fixtures/stable_contract_1_10_0_block.yaml.txt`. Update `tests/cli/reflect/test_shadow_skill_contract.py` deliberately: it currently pins the exact 1.9 block and permits changes only in a narrow section list, so this authorized evolution needs a new baseline without weakening the panel-engine constraints. Evidence: `tests/cli/reflect/test_shadow_skill_contract.py:43-76`, `tests/cli/reflect/test_panel_contract_lint.py:90-113`.
4. **Behavior evals, not just text guards.** Add proposed cases under `.dev/eval-workspaces/sc-reflect/cases/`: `issue-ac-canonical`, `issue-done-when-canonical`, `issue-freeform-quotes`, `issue-bug-expected`, `issue-carrier-loss`, `issue-stale-revision`, and `issue-independent-escalation`. Each gets `input/spec.md`, `input/tasklist.md` where relevant, and `expected.yaml`. Include one missing-ID task, an ID-only deceptive task, one containment match at 0.6 and a below-threshold miss, and high-density/low-confidence escalation despite valid criteria. Structural tests do not prove an agent follows the protocol; that limitation is already documented at `tests/skills/test_reflect_input_snapshot.py:3-13`.
5. **Historical regression and release checks.** Confirm no issue block leaves existing requirement extraction, tier rules and parsed-only metrics unchanged. Confirm unknown receipt fields preserve the wrapper verdict. Add version-aware lint coverage rather than updating one global field count and breaking older fixtures. Keep the source and applicable plugin mirrors in sync, then sync dev copies; stage no generated `.claude/` mirrors. No such checks were executed in this authoring task.

**Wait for 923:** evaluator scoring/placement; a shared classification result schema; replacing local complexity classifications; central-depth provenance and final review-risk precedence; retirement of duplicate composite scoring if required. Prepare one linked build follow-up with these explicit boundaries after this decision is selected. Do not invent its location or API now.

## 9. Risks, UNVERIFIED items and change-of-mind conditions

### Brief corrections and evidence limits

- **Missing option definitions:** the seed calls for A–D but defines only D indirectly; A–C in this variant are stated working definitions. Evidence: `.dev/brainstorms/20261201-issue-899-reflect-acceptance-criteria/seed-brief.md:45-53`.
- **Rule numbering and order matter:** domain escalation is row 4, density is row 5 and confidence is row 6. These are not universally independent because the table is first-match and has earlier stop rows; saying they “also fire” should mean counterfactual escalation after the pre-filter is removed, not multiple recorded fired-rule numbers. Evidence: `src/superclaude/skills/sc-reflect-protocol/SKILL.md:416-432`.
- **Density is more than unmatched-row ratio in some cases:** the coverage reference adds missing implementors and documents a parallel lint/type weight. Do not tune it using only issue criterion counts. Evidence: `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md:156-193`.
- **Not every bug template has Expected Behavior:** that statement is true of the command's two Markdown templates, not the website bug form, which has a free-text Details field. Evidence: `.github/ISSUE_TEMPLATE/bug_report.yml:38-56`. The fallback must handle both.
- **The mirror statement is too narrow:** enrichment mentions the workflow skill mirror, but a design command mirror also exists and matters for this carry path. Evidence: `plugins/superclaude/commands/design.md:19-31`. Its flow is not byte-identical to the source flow at `src/superclaude/commands/design.md:19-34`; do not claim blanket mirror parity.
- **A design file is not automatic:** the chain refers to a design document, but the command says a standalone design writes a file only when output is supplied. A new carry guarantee must require an actual file-valued handoff. Evidence: `src/superclaude/commands/design.md:21-26`.

**Reported measurements, UNVERIFIED here:** the brief reports 7,233 tier files, 430 pre-layout files and 38 content-distinct runs, with 14 parsed-sparse and 35 Tier 2; two issue-derived runs had densities 0.75/0.5745 and confidence 0.58/0.68. It also reports 145 open issues split 56 Acceptance Criteria / 72 Done when / 17 other. These are not a measured treatment effect. The issue's older 110/122 parsed-sparse and 114 Tier-2 counts, and 40/76/16 of 132 issue shapes, are taken-as-given and not reproducible from the supplied counting definition. Source of these reports: `.dev/brainstorms/20261201-issue-899-reflect-acceptance-criteria/seed-brief.md:34-37`. No external workspace scan or live issue read was performed here.

**Central direction, UNVERIFIED against live issue text:** issues 923/721/930/898 ownership and the script-first evaluation plan are accepted requirements from `.dev/brainstorms/20261201-issue-899-reflect-acceptance-criteria/seed-brief.md:39-47`. The actual future evaluator API and shipping schedule are unknown.

### Material risks and decision triggers

- Declared does not mean complete. Unstructured prose can contain stronger obligations than the criteria section. Preserve it and keep Pass 2; do not make the declared block the sole review scope.
- Parent/group rows and duplicates can inflate coverage workload. This design preserves them rather than guessing away meaning. Change the projection only if hand-labelled nested cases show unacceptable false requirements without losing real ones.
- Generated positional IDs are stable only within a body revision. The hash and revision stop are necessary; treating bare IDs as cross-revision identities is a bug.
- Re-claim pause on body change is deliberately conservative and may interrupt routine edits. If that friction is unacceptable, replace it with an explicitly approved revision transition that freezes active source inputs; do not silently overwrite them. Cross-process atomic claim ownership is not solved here.
- Metadata includes the whole issue body and therefore increases artifact size and local retention of sensitive issue text. Keep it out of posted claim comments and diagnostics. If issue bodies are too large or contain secrets, use a protected local snapshot with an explicit resolver design before shipping; do not silently truncate.
- Full source preservation can produce more inferred rows and more Tier-2 reviews before it reduces them. Reject this decision only if controlled coverage tests show no quality improvement, not because Tier-1 share fails to rise immediately.
- The new reflect receipt is intentionally advisory. If standalone reflect must refuse tampered criteria rather than audit them generically with a warning, a major contract change and consumer migration are required. That requirement would change this recommendation.
- Broader ID families in non-issue specs remain outside this scope. Do not widen the regex to solve every historical labeling system while building an issue adapter.

Recommendation for the deciding author: select C for reliable source transfer and measurable provenance, retain current matching and review-risk policy, and commission the bounded build slices above. No implementation or live efficacy claim is made by this variant.
