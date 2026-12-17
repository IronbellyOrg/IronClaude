# Reuse audit of Decide components C1 to C14

Provenance: returned inline by the `reuse-auditor` agent (pinned `model: sonnet` in its agent file; its permission mode is plan, so it could not write files). Saved verbatim by the orchestrator. Paths are under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/` ("rv/") unless stated. The auditor ran no gh, orca or superclaude command. Its own limits: it read code, but not the bodies of findings_v2, cluster.py or ledger.py; line cites come from the research report except where it read the code; it did not read manifest.validate.

| C# | Closest piece | Verdict | Decide adds |
|---|---|---|---|
| C1 run manifest | rv/manifest.py: STATES tuple :39, advance_stage :277, resume :422, publish_files :476 | extract-shared | Stage list is a fixed 9-name tuple (frozen..published), init needs snapshot and 3 caller-passed hashes (manifest_cmd.py:67-69). Decide needs a profile-declared stage list and per-card digests. |
| C2 slot and model resolution | rv/panel.py: resolve :585, resolve_slot :520 (seeded random, sha256_json); telemetry.py:49 (resolved/launch/observed keys) | reuse-by-import (resolve), mirror-shape (identity) | Per-advocate-role slots, distinct per role. The requested/launched/served record has no writer: nothing in src writes telemetry. |
| C3 citation and quote re-fetch | rv/verify_cmd.py: _check :42 (missing-file, out-of-range, quote-not-found) | mirror-shape | Quote must be in the cited lines; the path must be in a snapshot and inside --root. It reads findings-v2 cards and writes <out>/panel/precheck.json, advisory only. Decide needs a hard-fail checker over cards. Lift _check. |
| C4 blind grader | ~/.claude/agents/finding-grader.md (tools Read, model sonnet, plan) + ~/.claude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py | reuse (agent), distinct (rubric) | Decide's own frozen rubric. The grader is JSON-lines, blind, shadow-only in the research design. |
| C5 repair and round cap | stoprule.py: cap, exit 3 repairable once, 4 HALT at cap; rv/ledger.py cap | mirror-shape | Cap of 2 repairs per card, counted by script, result BLOCKED. stoprule's cap is per review loop, not per card. |
| C6 claim/finding schema | rv/findings_v2.py: check_finding :84, parse_block :215, LENSES :36 (closed tuple: spec, reflect-pre, reflect-post) | extract-shared | Claim/card schema with per-line validity. The container, per-line rejection and citations[] shape fit; the field set is review-specific. |
| C7 lens or profile registry | rv/findings_v2.py LENSES + REFLECT_CATEGORIES; cluster.py PRIMARY_ROLES :67; installed review_ledger.py PROFILES | distinct today | LENSES is code, not data. The research registry (severity_words, id_grammar, blocking_predicate) is [proposed], not built. Decide would build the data-driven one. |
| C8 debate and merge | ~/.claude/skills/sc-adversarial-protocol; rv/merge_cmd.py; ledger.py veto | distinct | Decide's advocates, anonymized objections, judge; adversarial is reflect-shaped, not decision-shaped. |
| C9 alias and tier policy | docs/reference/model-aliases.md; tests/skills/test_model_alias_policy.py:83 | reuse-by-import | A new agent file uses model: sonnet|haiku|opus|inherit. The test checks frontmatter (alias only, no dated ids), so new agents fall under it automatically. |
| C10 recording writer | None. Only sc-issue-protocol/refs/create.md:96 (type read-back) and orchestrator-writes rule. grep for body-backup in src: no hit | distinct | New. Backup, live re-read, merge, read-back. |
| C11 pack checker script | None. verify_cmd.py precheck is the nearest | distinct | New pack checker. |
| C12 authority labels and legend | Prose only: core/WORKER-CONTRACT.md:57-63 (Ruling, executor-invented approval); sc-implement-protocol/refs/ledger.md Ruling-line regex | distinct | No vocabulary or parser covers the 7 labels (grep "agent-accepted" and "agent triage" found nothing in src, scripts or docs). Decide defines them. |
| C13 card rendering and blind-reader test | rv/card_convert.py | distinct | card_convert is finding conversion, not decision-card rendering. |
| C14 dependency graph and invalidation | None found. stoprule ledger chains, not dependency graphs | distinct | New. |

## Defects and readiness
- D11: still present. resolve_slot :559-563 re-admits an already-used model when the pool is empty unless hard_exclude or strict_distinct is set. strict_distinct defaults False, and the resolver only raises ExclusionExhausted when those are set. Decide must pass --strict-distinct.
- D12: confirmed. panel_cmd.py:143 calls validate_panel(obj) with no profile rules.
- Policy hashes are caller-supplied (manifest_cmd.py:67-69). The validate recount and deps.prev checks are listed as missing in the research (MS-04); the auditor did not read manifest.validate.
- CLI subcommands: all emit JSON or files. panel resolve, manifest init/advance/validate, cluster, verify-citations and ledger exist today. Stable output: panel resolve and manifest are the safest; each has tests, and the research flags a pinned stdout and last line for ledger verdict. Skills already call panel resolve, cluster and verify-citations in the reflect shadow steps (SKILL.md:338-349). Not stable for Decide: verify-citations needs a findings-v2 card layout and snapshot. Manifest init needs a snapshot.
- Telemetry has no caller: nothing in src writes it.

## Minimum coupling
- Import panel.resolve (or call panel resolve with --strict-distinct) for C2. Import nothing else from rv/.
- Lift verify_cmd._check into a shared function for C3 (Decide's own quote/path/line check on its card JSON).
- Copy the manifest shape (hash chain, sha256_json, atomic save) rather than STATES. Extract a parameterized stage list only if a second consumer appears.
- Reuse the finding-grader agent file only if its rubric is replaced; otherwise create decide-grader.md with model: sonnet.
- C6, C7, C11, C13, C14 stay in Decide.

## Orchestrator's reading (not the auditor's)
Of 14 components: 2 reuse-by-import (C2 resolve, C9 alias policy), 4 mirror or extract (C1, C3, C5, C6), 1 reuse-agent with new rubric (C4), 7 distinct or new (C7, C8, C10, C11, C12, C13, C14). So the review core supplies the model-slot and stage-state plumbing, not the decision-specific parts. Coupling should stay minimal: one import, copy shapes, lift one function.
