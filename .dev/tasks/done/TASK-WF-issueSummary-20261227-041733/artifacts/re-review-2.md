review: 2 of 4

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Step 1: evidence

The lines below are copied from my reads of both files at the line numbers you gave. I did not run the diff. The slug line (line 6) also differs, as expected.

**BEFORE (baseline)**
```
< - `RULE_PHRASE` becomes "is `sonnet` for every adviser"; `T3_SENTENCE` becomes "Every adviser on either ladder is launched on `sonnet`, and a pick whose id does not start with `claude-` carries `family-fallback`."
< - Line 192: the sentence becomes "Every adviser on either ladder is launched on `sonnet`, and a pick whose id does not start with `claude-` carries `family-fallback`." The rest of the line, including "Worked example with the fallback ladder:", stays.
< - Line 207 ("**Launch alias.**"): the two sentences "On the fallback ladder the call's `model` is the rung's own alias. On the primary ladder the call's `model` is `opus` for every adviser: ..." become one rule for both ladders: "On both ladders the call's `model` is `sonnet` for every adviser: adviser A, adviser B, the critique adviser and both escalation-2 advisers." The non-Claude sentence says "is still launched on `sonnet`". The line then carries the sentence pinned by Task 1: "Both escalations start on the same name, also when the executor itself is on `sonnet`, so they differ by their input and their answer, not by model strength: escalation 2's advisers also read the evidence of the failed attempt 3, and every answer's `differs-by:` line must name a decision that differs from every earlier approach." (This restates lines 91-97 of the same file: advisers read the failed attempt's evidence, the answer carries `differs-by:`, and the parent check fails an empty one.) The phrases "takes only `opus`, `sonnet`, `haiku` or `fable`", "never a full model id" and "`family-fallback: <reason>`" stay, and `opus` appears on this line only inside the "takes only" phrase.
< Edit only line 317 of `docs/reference/model-aliases.md` (the bullet "**Implement retry ladder.**" under "## Known consequences"). Replace "Every primary-ladder adviser launches on `opus`; a picked ID not starting `claude-` gets a `family-fallback` note. Otherwise the separate fallback ladder is `haiku`, `sonnet`, `opus`, and advisers launch with their rung's alias (adviser A can therefore launch on `sonnet`)." with text that matches the changed rule: every adviser launches on `sonnet` on either ladder; a picked ID not starting `claude-` gets a `family-fallback` note; otherwise the separate fallback ladder is `haiku`, `sonnet`, `opus`, used to match the executor's own model and to record the pick. Replace the closing sentence "This documents the existing workaround; it does not change the ladder or assume current machine-local slot values." with one that still says the page assumes no machine-local slot values and names issue 1950 as the source of the `sonnet` rule. The sentences "The two ladders are never mixed." and "Adviser headers distinguish the requested pick from the launch alias and do not establish which backend served it." stay.
```

**AFTER (candidate)**
```
> - `RULE_PHRASE` becomes "is `sonnet` for every adviser"; `T3_SENTENCE` becomes "Every adviser on the primary ladder is launched on `sonnet`, and a pick whose id does not start with `claude-` carries `family-fallback`." (M1)
> - Line 192: the sentence becomes "Every adviser on the primary ladder is launched on `sonnet`, and a pick whose id does not start with `claude-` carries `family-fallback`." (M1) The rest of the line, including "Worked example with the fallback ladder:", stays.
> - Line 207 ("**Launch alias.**"): the two sentences "On the fallback ladder the call's `model` is the rung's own alias. On the primary ladder the call's `model` is `opus` for every adviser: ..." become one rule for both ladders: "On both ladders the call's `model` is `sonnet` for every adviser: adviser A, adviser B, the critique adviser and both escalation-2 advisers." The non-Claude sentence says "is still launched on `sonnet`" and opens "On the primary ladder, or when no model of the other family can be reached, an adviser whose picked id does not start with `claude-`" (M2). The line then carries the sentence pinned by Task 1: "Both escalations start on the same name, also when the executor itself is on `sonnet`, so they differ by their input and their answer, not by model strength: escalation 2's advisers also read the evidence of the failed attempt 3, and every answer's `differs-by:` line must name a decision that differs from every earlier approach." (This restates lines 91-97 of the same file: advisers read the failed attempt's evidence, the answer carries `differs-by:`, and the parent check fails an empty one.) The phrases "takes only `opus`, `sonnet`, `haiku` or `fable`", "never a full model id" and "`family-fallback: <reason>`" stay, and `opus` appears on this line only inside the "takes only" phrase.
> Edit only line 317 of `docs/reference/model-aliases.md` (the bullet "**Implement retry ladder.**" under "## Known consequences"). Replace "Every primary-ladder adviser launches on `opus`; a picked ID not starting `claude-` gets a `family-fallback` note. Otherwise the separate fallback ladder is `haiku`, `sonnet`, `opus`, and advisers launch with their rung's alias (adviser A can therefore launch on `sonnet`)." with text that matches the changed rule: every adviser launches on `sonnet` on either ladder; a picked ID not starting `claude-` on the primary ladder, and the substitute for an unreachable other-family model on either ladder, get a `family-fallback` note (M2); when the four variables are not all set (M2), the separate fallback ladder is `haiku`, `sonnet`, `opus`, used to match the executor's own model and to record the pick. Replace the closing sentence "This documents the existing workaround; it does not change the ladder or assume current machine-local slot values." with one that still says the page assumes no machine-local slot values and names issue 1950 as the source of the `sonnet` rule. The sentences "The two ladders are never mixed." and "Adviser headers distinguish the requested pick from the launch alias and do not establish which backend served it." stay.
```

## Prior blocking findings

**M1 (a kept test edit lost the sentence it searches for): resolved.**
- The new sentence keeps "on the primary ladder". The "except adviser B" test mutation (`tests/skills/test_implement_launch_alias.py:179-184`) therefore still finds its text exactly once.
- Task 1 (plan line 36) and Task 3 (line 84) quote the same sentence.

**M2 (the substitute marker spread to the fallback list): resolved.**
- The marker sentence on line 192 of the rule file is limited to the primary ladder again.
- The new opening for line 207 limits it to the primary ladder or an unreachable other-family model.
- Line 209 of the rule file (the prefix rule applies to primary-ladder ids only), the test's reference resolver and Task 5 say the same.

## Consistency of the changed lines

I checked these by reading the text; no test was run.
- **Pinned sentence:** it adds no `opus`, `haiku`, `fable` or full model id. The new mutation's deleted words occur only in that sentence.
- **Other mutations:** each text they search for still occurs once after the planned edits.
- **Acceptance lines of Task 3:** they still hold with the new wording.
- **Docs text (Task 5):** it agrees with lines 182-209 of the rule file as Task 3 would change them.

## Follow-up candidates (never block)

**N1 (Note, origin=changed):** "when no model of the other family can be reached" is always true on the fallback list. A reader could therefore apply the marker to any fallback adviser whose recorded id is not a Claude id. The unchanged line 209 of the rule file, which limits the prefix rule to primary-ladder ids, rules that reading out. No change is needed.

## Coverage

I covered the four changed lines, the two prior blockers, the launch test, rule file lines 182-209 and docs line 317. I did not run `diff`, `grep` or any test, and did not check the two file hashes. I also did not re-check the earlier Medium findings or the other test files.

## Findings block

```findings-v1
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "On the primary ladder, or when no model of the other family can be reached, an adviser whose picked id does not start with `claude-`", "refs": ["REQ-1950001"], "claim": "The unreachable-model clause could be read as covering every fallback-ladder adviser with a non-Claude id, though the unchanged header rule excludes that reading."}
```
