# Plan review 2: TASK-WF-designSpec-20261224-011432 against its design

## In plain words

Background: The second review, of the replacement plan for issue 1716. Nothing is built.
What each answer does: No answer needed. The three medium findings get one repair pass and a final check.
Risks: One of the two reviewers shares the plan author's model family. No code exists yet.

## Result

Verdict: PASS. Blocking 0, medium 3, note 3. One claim rejected. Coverage of the seven issue requirements: 7 of 7. All findings of review 1 are fixed.

Full findings with file and line evidence: `adversarial/merged-verdict.yaml`. A citation check re-read 23 citations and dropped none. It found one flaw in the proposed design wording for M3 (dates of different shapes cannot be ordered as plain numbers); the design states that as a limit.

The advocates split on M1 (medium or blocking). It is graded medium because the behaviour is already required by the design and only a test example was missing. It is repaired either way.

## How it was reviewed

Tier 2. Two read-only reviewers (sonnet: PASS; opus: PASS), blind re-grades (first pass 0.74, reviewers 0.52 and 0.62), merged by the adversarial protocol at quick depth.

## Medium findings

```findings-v1
{"id": "M1", "severity": "MAJOR", "blocking": false, "category": "test-coverage", "anchor": "`model_family` gives `claude-haiku` for `claude-haiku-5-5`", "citations": [{"path": "TASK-WF-designSpec-20261224-011432.md", "line_start": 64, "role": "plan"}], "claim": "No check covers the family of a Claude name with a provider prefix or -v1:0 ending.", "correction": "Task 3, add to the first acceptance line: `model_family` also gives `claude-haiku` for `anthropic/claude-haiku-5-5` and `us.anthropic.claude-haiku-5-5-v1:0`."}
{"id": "M2", "severity": "MAJOR", "blocking": false, "category": "missing-rule", "anchor": "each other model once at its best slot", "citations": [{"path": "TASK-WF-designSpec-20261224-011432.md", "line_start": 66, "role": "plan"}], "claim": "Two spellings of one model can tie on family, version and date and no rule says which is first.", "correction": "Task 3, add an acceptance line: When two names of one family tie on version and date, a name held in the owner's tiers comes before one that is not, then the one `best_slot` ranks higher comes first and sets the window; shown with `claude-haiku-5-5` and `anthropic/claude-haiku-5-5` in two slots."}
{"id": "M3", "severity": "MAJOR", "blocking": false, "category": "missing-rule", "anchor": "`model_version` orders `qwen4-max` above `Qwen3.8-max`", "citations": [{"path": "TASK-WF-designSpec-20261224-011432.md", "line_start": 65, "role": "plan"}], "claim": "Only 8-digit dates are left out of the version, so kimi-k2-0905 would beat kimi-k2.7.", "correction": "Task 3, add to the model_version acceptance line: `kimi-k2.7` ranks above `kimi-k2-0905`, and `qwen4-max` above `qwen-max-2025-01-25`."}
```
