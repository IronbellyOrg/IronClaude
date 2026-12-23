## Calibration of reviewer-2-card.yaml

**Verdict: the card is mostly sound. Its blocking labels run high.** I read the plan, the spec (`source.md`), the coverage matrix, the requirements file and `/home/coder/workspaces/worktrees/IronClaude/issue-1099/src/superclaude/cli/observe/commands.py` to check the citations.

### Citation checks

- **F1:** The numbers hold. 100 worktrees times 235 package entries times 86 bytes is 2,021,000 bytes, and the 1.75 MiB budget is 1,835,008 bytes.
  - Task 9 runs the step-1 fit first. The rest of the scan already exceeds the budget, so every progress row is dropped.
  - Task 9's own acceptance check then wants progress rows kept for the first worktrees. That contradicts the plan, and the contradiction is real.
- **F2:** Task 9's acceptance check says only `progress` and `packages_omitted` differ, but the cut also empties `packages`. This is a real wording contradiction, but a small one.
- **F3:** Task 3's fixture has two complete tasks, one blocked and one untouched, and expects `running`. The spec says blocked when a task is blocked and none is running. The coverage matrix (INF-015) flags the same contradiction.
- **F4:** `PackageFacts` is introduced in Task 4, but Task 2 only defines `TaskCounts` and `LedgerFacts`. Task 3's `measure_package` is specified to return `PackageFacts`, so there is a real ordering gap. Task 3's text never names the type, which weakens the "unpassable" label.
- **F5:** `unknown_worktree(reason)` takes only a reason, but `WorktreeFacts` needs a `worktree_key` and a `label`. `build_document` also receives a None `progress` with no identity. This is a real gap.
- **F6:** Task 13 exports "the fields `parse_consumer` keeps". Spec 6.4 says "the document unchanged". The plan departs from the spec here. The practical harm is small, because a version-1 document has no unknown fields.
- **F7:** Task 11's acceptance checks only test `observedAt` in the future. The plan text names `generatedAt`, but nothing tests it. Nothing tests keeping the age of the retained object either. This is a real test gap.
- **F8:** The spec's work package 8 asks for a live look at the screen on a known fixture. No plan task carries it.
- **F9:** Task 13 says "known worktrees over discovered". The requirements file (line 275) says active plus unknown. The spec citation at line 227 doesn't support this claim, but the requirements citation does.
- **F10:** Source line 192 holds both the unbound-package rule and "stage counts use the word, not the index". The matrix row INF-016 captures only the first rule. This is verified.
- **F11:** `commands.py:529-531` still says "two intervals of the 10 minute sweep job". Task 12's acceptance check covers comments only, so a help string would slip through. This is verified.

### Dimension scores (5-dimension rubric)

| Dimension | Score | Why |
|---|---|---|
| Citation grounding | 0.85 | Nearly every plan, spec and matrix citation resolves. F9's spec line 227 is a miss. The summary's F-01 to F-13 references and "I verified the clock-placement concern" have no citations. |
| Coverage completeness | 0.75 | The card says it audited all 16 tasks and answered the Tier 1 list. It gives no coverage figure and no gap list. |
| Deviation-classification clarity | 0.65 | Categories are mostly clear. F10 has severity MAJOR but a "Medium" prefix in the claim. F2, F6, F8 and F9 are marked blocking where they are wording or minor gaps. |
| Risk surface coverage | 0.80 | It covers size-budget logic, phase semantics, schema identity, observer clock rules, rendering verification and denominators. |
| Recommendation actionability | 0.85 | Almost every finding names the task and the exact fix. F1 states the contradiction but not the fix. |

- **calibrated_confidence: 0.76.** This is the mean of the five scores, 0.78, nudged down for the severity inflation.
- **Inflation verdict: mild severity inflation, no content inflation.**
  - Nine of eleven findings are blocking, but only F1, F3, F5 and probably F7 clearly justify that.
  - Nothing is fabricated, and the three strongest findings are verified.
  - The self-reported model is a ChatGPT backend, while the card header says `claude-haiku-5-5` (`haiku`). That mismatch may matter for calibrator diversity.

```yaml
calibration:
  per_finding:
    F1: 0.85
    F2: 0.65
    F3: 0.80
    F4: 0.55
    F5: 0.75
    F6: 0.50
    F7: 0.65
    F8: 0.55
    F9: 0.65
    F10: 0.80
    F11: 0.85
```

I did not check whether the plan's Task 1 or Task 2 text defines `PackageFacts` elsewhere beyond what I read, and I did not re-measure any sizes. I wrote no files.
