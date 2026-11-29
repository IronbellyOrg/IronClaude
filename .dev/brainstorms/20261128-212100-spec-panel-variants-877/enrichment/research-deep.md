# Research-deep: multi-round LLM review loops of specifications

Wave 2A enrichment, quality_tier: primary (`deep-research` agent, Tavily search and extract). The agent had no Write tool and returned the text; the orchestrator saved it here unchanged in substance.

Date: 2026-11-28. Backend: Tavily search for every claim. Tavily extract confirmed the Kodus, arXiv 2607.14713, Huang et al., G-Research, yannick555, 2606.27009, ICSOFT and arXiv 2509.05396 pages. No WebSearch/WebFetch fallback was used. No project, person or internal detail was in any query.

Grades: **S** = peer-reviewed or controlled study, **M** = preprint or vendor measurement with numbers, **A** = anecdotal (blog, forum, vendor claim, practitioner guide). Almost no study reviews specifications. Most evidence is from code review or reasoning benchmarks and carries over by analogy only.

## 1. Stop rules and termination

- **Fixed caps are the norm, and the best-known loop used one.** Self-Refine stopped at a task criterion or at most 4 iterations. Its gains shrank with each iteration, and some multi-aspect tasks got worse on one aspect while improving on another (NeurIPS 2023, **S**): https://arxiv.org/pdf/2303.17651
- **Intrinsic self-review without an external signal can lower accuracy.** When models had to decide for themselves when to stop revising, accuracy dropped on every benchmark tested. Gains reported elsewhere relied on oracle labels. This is on reasoning tasks with 2023-era models (ICLR 2024, **S**): https://arxiv.org/pdf/2310.01798 (confirmed by extract)
- **A cap alone is blind to content.** A preprint argues it over-spends on easy inputs and truncates hard ones. It proposes halting when consecutive drafts stop changing and quality stops improving, with an explicit critic approval and a hard failsafe cap behind that. Its own result is modest: iteration did not pay on its benchmark, though the stopper saved tokens with no detectable quality loss. The authors also retracted an earlier convergence theorem as unsupported (**M**): https://arxiv.org/html/2606.27009v1
- **"Stop at zero findings, minimum two passes, about 5 rounds" is a practitioner rule.** The author's model is a fixed fraction of remaining errors caught per round, with the share of improvement halving each round, so most gain lands in rounds 1 to 3. It cites a theory paper (Yang et al., EMNLP 2025) that the agent did not open. The post also warns that rounds beyond 6 risk the model "fixing things that were not broken" (**A**): https://dev.to/yannick555/iterative-review-fix-loops-remove-llm-hallucinations-and-there-is-a-formula-for-it-4ee8
- **Treat stopping and accepting as separate states.** A practitioner guide uses a cap of 3, an EXHAUSTED terminal state for a spent budget without acceptance, and a rule that failed or timed-out results are "not a clear review". Acceptance means blocking findings have verified dispositions on the current revision (**A**): https://cc.bruniaux.com/guide/workflows/iterative-refinement
- **Why a "no new findings" signal is noisy.** Models differ run to run even at temperature 0, with accuracy varying up to 15% and best-to-worst gaps up to 70% on some tasks (**M**): https://arxiv.org/html/2408.04667v5. A second study found gpt-4o-mini gave distinct outputs about a quarter of the time on identical settings (**M**): https://arxiv.org/html/2601.19934v1. The step to "a single clean round is weak evidence of convergence" is the agent's inference, not a stated finding.
- **Observed failure of unbounded re-review.** A user report describes Copilot code review producing new comments on every push, about 21 of them low-value, with severity labels that did not track impact (**A**): https://github.com/orgs/community/discussions/189767

Not confirmed: any published study of "N consecutive rounds with zero new confirmed blocking findings" as a stop rule. No study of a frozen rubric was found. The nearest sources only say that vague criteria turn the critique into a rubber stamp and that terms should be defined, with binary choices preferred (**A**): https://mastra.ai/articles/llm-as-a-judge and https://jfdtech.info/blog/loop-prompting-iterative-prompt-engineering

## 2. Independent confirmation of findings

- **Splitting finder and verifier is the common production pattern.** G-Research found one pass gave about 8 findings with 2 or 3 false positives. They added a second call that filters, and say "splitting recall and precision into separate prompts" beat one complex prompt. They also say to treat LLM output as unverified input (**A/M**): https://www.gresearch.com/news/building-a-code-review-tool-the-llm-patterns-that-actually-work
- **A parallel-finders plus serial-verifier pipeline.** The verifier returns confirmed, refuted or uncertain per finding id, can override severity, and refuted findings are dropped (**A**): https://forum.level1techs.com/t/how-i-do-llm-assisted-code-reviews/250113. Another practitioner post uses a separate validation agent per finding plus a confidence cut-off at 75 (**A**): https://dev.to/teppana88/how-i-validate-quality-when-ai-agents-write-my-code-481c
- **Measured trade-off: more verifiers cost real findings.** Kodus tested several verifiers per finding with majority vote. The pool went from 83 true and 294 false positives to 52 true and 159 false. Precision rose but 31 real bugs were lost. They conclude that consensus was a confidence signal and not an oracle, because models share blind spots. They moved toward executable verification (**M**, vendor, numbers confirmed by extract): https://kodus.io/en/ai-code-review-recall
- **A heavier multi-finder mode raised recall but not usefulness.** Recall went from about 53% to 62% while false positives went from 170 to 328 (**M**, same source).
- **A verifier needs the evidence, not only the finding text.** A verifier given only comment wording has little to judge. A confident comment can omit the conditions that decide whether it is true (**A**): https://evolink.ai/blog/ai-code-review-false-positives
- **Ground the check in something external.** Huang et al. point to code execution results, retrieval and specialized verifiers as the feedback that works (**S**, link in section 1).
- **Same-model reviewers repeat the author's errors.** Greptile's vendor claim is that same-model review misses the errors the author made and nitpicks more. Another practitioner uses a different model family and a cold read with the diff only (**A**): https://www.greptile.com/content-library/reduce-false-positives-with-ai-code-review and https://zackproser.com/blog/codex-reviews-claudes-diffs
- **LLM critics find more inserted bugs than paid human reviewers, with more hallucinated bugs.** A human plus critic team hallucinated less than the critic alone (OpenAI's CriticGPT paper, **S**, read via secondary summaries, not the paper itself): https://blog.athina.ai/llm-critics-help-catch-llm-bugs and https://www.zdnet.com/article/openai-proposes-a-second-neural-net-to-catch-chatgpts-code-mistakes
- **Spec-defect detection by LLMs is weak.** A September 2026 benchmark reports the best Anthropic model found a median 47% of expert-identified requirements issues, with 11% false flags. Read only through a trade-press summary; the arXiv paper was not opened (**M**, unconfirmed at source): https://www.icsoft.org/article/study-finds-off-the-shelf-llms-miss-critical-requirements-defects.html
- **GPT-4 was better at finding incompleteness than inconsistency or ambiguity in requirements.** This is from a related-work description of Mahbub et al. (**M**, secondhand): https://arxiv.org/html/2608.21298v1

## 3. Computed verdicts and fail-closed parsing

- **No controlled study found** comparing script-derived verdicts with model-typed verdicts in a review loop. What exists is guidance.
- **Judges have known biases that argue against letting them assign the final verdict:**
  - Position bias: GPT-4 gave consistent verdicts under answer swap only 65.0% of the time on a deliberately hard similar-answer test.
  - Verbosity and self-enhancement biases, and weak grading of math and reasoning.
  - Swapping order and accepting only consistent verdicts is a stated mitigation.
  - Source is the MT-Bench judge paper (**S**): https://www.alphaxiv.org/abs/2306.05685 and https://www.lmsys.org/blog/2023-06-22-leaderboard
- **Code for what can be computed, a model for what must be read** (**A**, vendor comparison table): https://befailproof.ai/compare/llm-judge-vs-code-judge
- **Fail-closed parsing is practitioner consensus, not a studied result:**
  - Reject the payload, log it, retry with bounded attempts, and otherwise fail closed (**A**): https://www.glukhov.org/llm-performance/benchmarks/llm-structured-output-validation-python
  - G-Research detects truncation by finish reason and retries with a lower findings cap, with a guard against infinite retries.
  - They allow one repair attempt that fixes structure only, and normalise provider wrappers such as markdown fences (**A/M**, G-Research link above).
  - A cross-model reviewer in a Stop hook wires a verdict enum to an exit code, so a `block` forces a response (**A**, Proser link above).
- **A caution on schemas.** Strict JSON constraints can hurt reasoning. When the answer field came before the reason field, models often skipped reasoning. Looser schemas did better on reasoning tasks. It was tested on small models and 2024 versions (**S/M**): https://arxiv.org/html/2408.02442v3. The design implication, which is the agent's and not a study result, is to put evidence and reasoning fields before the verdict field, and compute the verdict from the fields in code.

## 4. Append-only or sealed ledgers and counting rules

- **No published evidence found** on sealed or append-only finding ledgers, or on counting rules. No source that tests them was confirmed.
- **Indirect support for needing a counting rule:**
  - Run-to-run variation in what a reviewer reports (section 1) and the endless re-review report (**A**, Copilot link above).
  - Kodus saw paraphrases of the same bug inflate candidate counts (**M**, link above).
  - BitsAI-CR deduplicates by embedding cosine similarity and keeps one comment at random per similar group (**M**): https://arxiv.org/html/2501.15134v1
  - Self-Refine kept prior feedback and drafts in the prompt so the model does not repeat past mistakes (**S**, link above).
- **A mid-2026 interpretability summary reports answer wavering** across 10 self-correction rounds: GPT-3.5-turbo changed its answer more than 6 times in over 81% of cases. This is a secondary summary; the primary study was not opened (**M**, secondhand): https://www.emergentmind.com/topics/intrinsic-self-correction

## 5. Diff-based re-review surfaces

- **Reviewing only the last round's fixes is a stated practice.** One practitioner says it keeps the model from second-guessing content it already validated (**A**, yannick555 link above).
- **Users also report the opposite problem.** They want fix pushes to only verify prior comments, because a reviewer that finds an issue in round 3 should have found it in round 1 (**A**, Copilot link above).
- **Known failure modes of diff-only surfaces:**
  - The reviewer sees the diff and file but not intended behavior, prior behavior, or interaction with the rest of the system, so logic and regression bugs are missed (**A**): https://dev.to/novaelvaris/why-your-ai-code-review-misses-logic-bugs-and-a-4-step-fix-2na2
  - Added context can rationalise the current change and suppress issues that no-context review found. Merging no-context and context-enhanced candidates scored best, 28.00% against 25.59% for the best single context setting and 21.83% with none (**M**, 1,438 Go review instances, code only): https://arxiv.org/html/2606.01859v1
  - Reviewers trained to pick one "primary concern" per hunk missed issues that an issue-list prompt found (**M**, same source).
  - Defect detection reportedly drops after about 400 changed lines (**A**, attributed secondhand): https://www.coderabbit.ai/guides/code-review-best-practices-for-ai-generated-code
- **Mitigations in shipped tools:**
  - BitsAI-CR splits the diff by hunk header, expands each hunk to its function boundary, and marks each line's change status (**M**): https://arxiv.org/html/2501.15134v1
  - Qwen Code adds a cross-file tracer that walks callers of every changed symbol and read sites of every added field, plus an incremental review cache. In cross-repo mode with no local checkout it loses the tracer (**A**, docs): https://qwenlm.github.io/qwen-code-docs/en/users/features/code-review
- **Re-review can damage correct content.** In Huang et al., self-correction lowered accuracy on every benchmark tested, which supports guarding unchanged text from re-review rewrites (**S**, reasoning tasks).

Not confirmed: any study of changed-hunk re-review specifically for prose specifications.

## 6. Multi-agent or debate review versus one strong pass

**Against multi-agent gains (strongest evidence):**

- At equal response counts, multi-agent debate was no better than self-consistency (**S**, Huang et al., link above).
- Majority voting alone captured most of the gains attributed to debate across 7 benchmarks. The paper models debate as inducing a martingale over belief trajectories, so rounds alone do not raise expected correctness. Targeted interventions can help. Theory holds only under stated conditions (NeurIPS 2025 Spotlight, **S**): https://arxiv.org/abs/2508.17536
- Debate accuracy can fall over rounds even when stronger models outnumber weaker ones. Correct-to-incorrect flips outnumber the reverse, and resistance falls in later rounds (**M**, confirmed by extract): https://arxiv.org/html/2509.05396v2
- With 7-8B models, isolated self-correction beat unguided homogeneous debate at 2.1 to 3.4 times fewer tokens. Modal adoption reached 85.5% (**M**, small models): https://huggingface.co/papers/2605.00914
- A pre-registered comparison on 44 research papers had authors rank feedback. The single pass ranked above two multi-agent debate tools on 32 and 30 of 44 papers. This is the closest analogue to spec review. The authors say they have not shown debate fails, and that their cost cap and length normalisation may explain part of it (**M**, confirmed by extract): https://arxiv.org/html/2607.14713v1
- A preprint reports single agents beat multi-agent systems on multi-hop reasoning at equal thinking-token budgets. Only the title and snippets were seen (**M**, partially read): https://arxiv.org/html/2604.02460v2

**For multi-agent gains:**

- A vendor-reported 90.2% gain from a lead agent with sub-agents over a single agent, on breadth-first research with independent sub-questions and not on review. It is an internal eval seen through secondary pages (**A**): https://www.augmentcode.com/guides/single-agent-vs-multi-agent-ai
- Heavier multi-finder review raised recall about 9 points at the cost of doubled false positives (**M**, Kodus above).
- The critic-assisted human result in section 2 (**S**).
- The debate-versus-vote summary notes that tuned protocols such as Multi-Persona can surpass single-agent baselines, but this was seen only secondhand (**A**): https://multiagentdebates.com/research/multi-agent-debate-vs-self-consistency
- An agent cascade, taking the single-agent answer first, escalating to multi-agent, and accepting when either is right, beat both. It needs an easy accept/reject check (**M**): https://arxiv.org/pdf/2505.18286

## Strength summary

| Claim | Strength |
|---|---|
| Intrinsic self-review without external signal does not reliably help and can hurt | Strong (reasoning tasks, older models) |
| Debate is no better than voting or a single sampled pass at equal budget | Strong to moderate; the one document-feedback study favors the single pass, with caveats |
| Debate can flip correct answers to wrong (conformity) | Moderate (several preprints, small models) |
| A verifier pass cuts false positives | Moderate to anecdotal; the one hard measurement shows it costs recall |
| LLM judges have position, verbosity and self-enhancement bias | Strong (MT-Bench paper) |
| Run-to-run output variance at fixed settings | Strong to moderate |
| Fixed caps with diminishing returns after 3 to 4 rounds | Moderate (Self-Refine) plus anecdotal |
| Computed verdicts, fail-closed parsing, sealed ledgers, frozen rubrics | Anecdotal or no evidence found |
| Diff-only re-review failure modes | Anecdotal, plus one code-review study on context effects |
| LLM spec or requirements defect detection misses much | Moderate, secondhand for the 47% and 11% figures |

## Open questions and gaps

- Not opened: the arXiv paper behind the ICSOFT 47% and 11% figures, the CriticGPT paper, the MAD tuned-protocol papers (Smit et al., Multi-Persona), and arXiv 2608.21298 beyond its abstract fragments.
- No controlled evidence found for the "no new confirmed blocking findings" stop rule, ledgers, frozen rubrics, or script-derived verdicts. These stay design judgment.
- Most numbers come from code review or math and reasoning benchmarks. Transfer to specification review is by analogy. Vendor and blog pages (Kodus, Greptile, Qwen docs, Warp, CodeRabbit) are self-reported.
