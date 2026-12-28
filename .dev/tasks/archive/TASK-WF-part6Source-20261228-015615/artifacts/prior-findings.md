review: 2 of 4

# Re-review of the part 6 plan

## In plain words

Background: the three blocking findings of the first review were repaired and re-checked by one read-only reviewer.
What each answer does: No answer needed.
Risks: one reviewer; it ran no commands.

verdict: PASS

## Prior blocking findings

B1, B2 and B3 are resolved.

## New findings

- F1 Medium: in Task 1 a one-line command passes the scan when its line merely names a reading block; a whole bullet is one line, so a mention anywhere excuses every command in it. Fix: require the mention to be the same command span's stated reading block, or require the span itself to assign the name.
- F2 Medium: no acceptance check of Task 3 would fail if the `refs/merge-guard.md` lookup command or the general sentence in `SKILL.md` were left out. Fix: add a test that pins both.

## Findings block

```findings-v1
{"prior": "B1", "status": "resolved"}
{"prior": "B2", "status": "resolved"}
{"prior": "B3", "status": "resolved"}
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "a span also passes when its line names the block or section holding the reading lines", "refs": ["Task 1"], "claim": "A loosely built scan could pass a one-line command whose variable is never set in its shell call."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "add to `SKILL.md` one sentence: any command composed with a branch name, one described in words included, follows the same rule", "refs": ["Task 3"], "claim": "The acceptance checks would still pass if the lookup command or the general sentence were left out."}
```
