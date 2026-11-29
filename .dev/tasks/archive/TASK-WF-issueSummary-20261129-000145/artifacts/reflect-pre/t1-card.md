# Model ID plan reflection card

## Scope and grounding

Three ordered tasks: supported route probe, policy tests, documentation and small pilot. Grounding is in ../codegraph-grounding.md. No new runtime router, gateway changes, model migrations or headless launches are planned. Current subagent docs accept literal full IDs in frontmatter but only aliases on the Agent call. Maintained gateway names must come from the existing alias builder, not string-prefix acceptance.

## Coverage matrix

coverage.md records 0 parsed IDs and 20 quote-pinned inferred rows, 5 matched by deterministic containment (0.25 union coverage). Many unmatched rows are covered substantively by global constraints or synonymous task wording; the parsed-sparse guard still mandates Tier 2. S_scope=3; S_domains=3 (tests, docs, JSON config). Reuse-audit.yaml identifies existing frontmatter parser and alias builder to reuse, advisory only.

## Risk surface

The policy must preserve exact issue-worker pins, opus exceptions and alias-only skill/command frontmatter. A tier/named request may silently fail over; the proposed pilot must not score unknown or substituted responses. New project-agent discovery can fail when the agents directory did not exist at session startup. Updating the review-data note can change a golden hash, which Task 3 names explicitly.

## Findings

Candidate B-001: coverage worker reports missing shared-file start gate (source.md:21); already run before claim with result [] under story step 3, so no confirmed missing implementation task. Candidate B-002: source.md:16 requires route publication in PR, while Task 1 provides local route evidence; explicit PR publication remains story step 10. Neither candidate is silently dropped: Tier 2 must decide consequence against the entire governing story. No other concrete defect established. Current policy rejects maintained IDs outside pins; Task 2 changes that boundary with negative fixtures. Static parser/paths only; no abstract implementor surface added.

## Recommendation

Escalate to the prescribed independent coverage/risk review because the spec is parsed-sparse and spans three domains. Retain the two candidate gaps for adjudication, not an automatic repair of mechanical containment misses. The reviewed plan may proceed only after workflow consumes the evidence-validated review and repairs confirmed blocking gaps through its remediation route.
