# Code analysis: #801 kept escalation rules

## Scope and method

Standard `/sc:analyze` pass (no depth flag), following the installed analyze command: discover, scan, evaluate, recommend and report. Target: `src/superclaude/core/WORKER-CONTRACT.md`, section 4; supporting tests: `tests/skills/test_worker_contract.py`. Evidence baseline: `origin/integration` at `37d470350c999b97a150c8b50de76ebb981bbfe0`, not the older Coordinator worktree contents. The 2026-12-03 shrink governs scope; delete boundaries, command refusals and transcript caps are excluded.

Codegraph: index_state=fresh, checked_at=2026-12-03T12:08:56Z; degraded: graph:unlisted

The CLI readiness check reported an up-to-date local index, but MCP lookup tools and Augment are unavailable in this worker. Used Grep, Read, tree inspection and remote-ref file reads instead. The local graph does not establish the state of origin/integration; Markdown contract text is not indexed. No source edits or dynamic tests ran.

## Discovery and scan

- Section 4 holds coordinator rules. WC-18 is the peer-first, read-only cross-project question rule. Its six numbered clauses preserve human decision-making and prohibit delegating writes or treating a peer reply as approval.
- The Issue pipeline duties explicitly apply WC-18 to every duty. This is an existing integration point, not a new coordinator API.
- The two kept additions are absent: escalation before accepting an unnamed skill/agent deletion, and a worker-question check in the order issue text, code, docs, web search.
- `tests/skills/test_worker_contract.py` already has semantic phrase checks, negative mutation checks, and checks of the WC-18 section boundaries. A text change can affect those boundary-sensitive checks even when no runtime code changes.
- PR #1123 has merged the startup-only coordinator skill and command. PR #1124 remains open and supplies the larger wave layout. Neither implements the kept #801 rules.
- The historical spec, decisions and section analyses are tracked on origin/integration. The issue's claim that they were never pushed is false. Treat them as historical references, not authority over the newer owner ruling.

## Findings and impact

| Severity | Finding | Evidence | Impact |
|---|---|---|---|
| Medium | The two kept admission/escalation rules remain unstated. | `src/superclaude/core/WORKER-CONTRACT.md`, section 4 and WC-18; integration search found neither kept rule. | Existing peer consultation does not supply the worker's local evidence-check order or protect unnamed skill/agent deletions. This is a documentation/protocol gap, not a demonstrated runtime exploit. |
| Low | Issue background incorrectly describes the repository state. | PR #1123; tracked `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`, `DECISIONS.md` and `.dev/implement/reference-our-research-a-3463b8ef/sections/`. | A builder could unnecessarily wait for a skill to exist or fail to consult available history. |
| Low | WC-18 tests have textual section assumptions. | `tests/skills/test_worker_contract.py`, peer-question phrase and section checks. | Moving headings or weakening MUST clauses can break regression checks or remove safety language. |

## Recommendations

1. Add only the two requested rules to section 4. Place the worker-question sequence with WC-18 and make the relationship explicit, rather than creating a competing peer route. Preserve peer replies as data, the human-only approval requirement and the project's read boundary.
2. State deletion escalation as a coordinator admission rule. Do not implement a file-deletion interceptor, refuse list, transcript cap or moved #322 boundary here.
3. Run the existing contract checks after the text edit. If necessary, adjust boundary-sensitive assertions without weakening existing WC-18 guarantees. A small phrase/mutation assertion for each addition would provide regression coverage; this is a recommendation, not an extra acceptance requirement or live fixture demand.
4. Correct the issue's background about pushed plans and the startup skill; retain the kept scope unchanged. The former row-5/row-8 question does not block this reduced version because the owner removed those labels from its acceptance criteria.

## Quality, security, performance and validation

Quality: one shared contract remains the source of the rules. Security: preserve the separation between information, decisions and write approval; do not claim text alone enforces tool access. Performance: no runtime code or measurable performance change is proposed. Validation is static only; no incident reproduction, live coordinator run, external web search or test execution was performed. Estimated kept work: 3 hours in one protocol area, simple under the claim rubric.
