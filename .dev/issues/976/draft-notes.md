# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. -->

- Integration already accepts Implement, maps it to an implement-stage claim and locates a tasklist for `/sc:implement`; eligible claims have additional gates (git show origin/integration:src/superclaude/cli/issue_watch/predicates.py, launch.py, cycle.py and src/superclaude/skills/sc-issue-protocol/refs/claim.md).
- Current checkout omits Implement and integration is not an ancestor of HEAD (src/superclaude/cli/issue_watch/predicates.py:300; git merge-base --is-ancestor origin/integration HEAD).
- Verify deployment and #446's actual skip reason rather than infer the reason; issue #446 is open (gh issue view 446 --repo IronbellyOrg/IronClaude).
- Proposed duplicate closure if the request is fully covered by #891; #944 and #946 target integration and are merged (gh pr view 944 and 946 --repo IronbellyOrg/IronClaude; scout.md).
- #943 is open and documents claim-status not checking open state (gh issue view 943 --repo IronbellyOrg/IronClaude).
- #946 records outstanding operator documentation, per-cycle read-count documentation and repeated-read follow-ups (gh pr view 946 --repo IronbellyOrg/IronClaude).
- Medium priority follows the planned feature trigger (refs/create.md, Priority rule set).
- Proposed command sequence and test/regression plan use existing test paths and project gates (git ls-tree origin/integration; project CLAUDE.md).
- Codegraph CLI status was fresh but MCP lookup tools and Auggie were unavailable; the pass used file reads, search and git show (codegraph status; session tool list).
- Assumption: deployment and audit evidence is available to the operator or reviewer; otherwise its absence remains unverified.
- Assumption: a distinct missing behavior needs a code change rather than a deployment update.
- Assumption: existing tests can be extended for an observed gap.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, one per line, in this form: category, the user's own words and conflicting evidence. -->

- None
