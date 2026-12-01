# Deep research: estimating task effort from our own history (quality_tier: primary; /sc:research --depth deep, Tavily, 3 hops)

- Run: 2026-11-28 (research engine: Tavily search and extract; Playwright not used; no map or crawl)
- Question: how to estimate software task effort from historical data instead of expert or model guesses; reference-class forecasting; empirical distributions per size class; calibrated probabilities; active time versus wall-clock time for AI coding agents; small-sample limits.
- Placement note: `/sc:research` saves to `claudedocs/` by default; this report is written once, here, because the brainstorm protocol names this path and `claudedocs/` is not a tracked output folder of this repository.
- Source tiers follow `RESEARCH_CONFIG.md` (T1 peer-reviewed or official, T2 established, T3 community, T4 vendor blog or forum). Confidence is mine, 0.0 to 1.0.

## Executive summary

1. The method the owner asked for has a name: reference-class forecasting (the "outside view"). Pick a class of finished, comparable items, take the distribution of what they actually took, and place the new item in it. It is meant to replace a guess made from the item's own details. (Confidence 0.9.)
2. A small reference class is still useful but gives an order of magnitude, not a precise percentile. Guidance: ten to fifteen honestly measured comparable items beat no outside check; the wider the spread, the more items the percentiles need. Our data will be small (see `codebase-context.md`: at most about 64 typed closed issues). Report quantiles with their sample size, and show the spread rather than one number. (0.8.)
3. Showing a number to an estimator anchors the estimator, even when the estimator is told the number is irrelevant (Jørgensen 2001). This supports removing the scout's first complexity guess from the estimator's input. The evidence is on humans doing small programming estimates; no study on LLM estimators was found, so applying it to the workers is an inference. (0.8 for humans, 0.5 for the workers.)
4. "Active working time" is a definition, not a measurement: the same workday gave different totals under three idle thresholds. The idle threshold has to be frozen and written down before measuring, and the result should be reported at more than one threshold. (0.8.)
5. Benchmarks such as METR's time horizon measure the human time of a task, not the time the agent spends; METR says agent time varies by provider and setup and does not report it. So an external benchmark cannot supply our "active hours" and cannot replace our own log-based measurement. (0.9.)
6. For agent-assisted work the complexity label and the effort come apart: one exploratory study found most "high complexity" tasks finished with under a quarter of the expected human effort, while about a fifth of "low complexity" tasks took over 180 percent. The authors call it illustrative, not predictive. It is a reason to measure, not a result to copy. (0.5.)
7. Jev (TypeSafe's typed decision model, released 15 September 2026) answers typed questions (yes or no, choose one option, ordered score) with a probability per option and no free text. That fits yes or no and choice questions about an issue ("does this touch more than one subsystem?"), not producing hours. Its calibration has been audited by one independent paper on one domain (police crash narratives); that paper says calibration varies by model and each model must be audited. So any Jev use here must be audited on our own data first. (0.7.)
8. Lead time (request to done, includes waiting) and cycle time (start of work to done) are different clocks, and forecasts built on lead time answer a different question than "how long does the agent work". Our clock choices must say which one each number is. (0.8.)

## Findings with sources

### F1. Reference-class forecasting: steps and sample size
- Three steps (Flyvbjerg 2006): identify a class "broad enough to be statistically meaningful, but narrow enough to be truly comparable"; establish its distribution from credible empirical data; compare the specific project with the class distribution. Source: PMI article "From Nobel Prize to project management" https://www.pmi.org/learning/library/nobel-project-management-reference-class-forecasting-8068 (T2).
- Scale of published classes: UK Department for Transport guidance used 260 projects, a rail class of 46; the road distribution used 172. A class of ten or fifteen comparable, honestly measured items "still beats an inside-view estimate with no outside check at all"; with a small class you establish an order of magnitude and that the correction is not zero, not a precise percentile. Do not quietly exclude cases. Source: https://incertive.com/blog/reference-class-forecasting (T4, practitioner blog; the figures it quotes are from the published guidance, which I did not open).
- Compare, do not average: when the bottom-up estimate and the reference-class benchmark diverge, the gap is the signal to investigate. Source: https://cenex.au/risk/reference-class-forecasting.html (T4).
- Peer-reviewed survey of the method, including hybrids with nearest-neighbour class selection and kernel-density smoothing: https://www.tandfonline.com/doi/full/10.1080/09537287.2025.2578708 (T1; only snippets read).
- Consequence for #721: the claim should place the new issue in a class (by Complexity and size) and report the class quantiles plus n; with n under about 10 it should say "thin evidence" instead of a figure.

### F2. Percentiles, not averages, for delivery times
- Kanban practice reads the 85th percentile of past lead times as a service-level expectation ("85 out of 100 similar items finished in N days or fewer") because averages move with outliers. Sources: https://www.wrike.com/kanban-guide/kanban-metrics (T3), https://kanbanwp.com/article/lead-time-vs-cycle-time (T3).
- Lead time starts at the request and includes waiting; cycle time starts when work starts. Same two sources.
- Monte Carlo forecasts of throughput suggest at least about 6 periods and 50 completed items for a stable range (a Jira-plugin vendor's guidance, T4: https://www.brokenbuild.net/examples/kanban-monte-carlo-simulation-chart). We do not have 50 items per class, so Monte Carlo is out of reach; a plain empirical table is not.

### F3. Anchoring on a first number
- Jørgensen (2001), "Impact of Effort Estimates on Software Project Work": effort estimates "can be strongly impacted by anchor values, e.g., early indications on the required effort ... even when the estimators are told that the anchor values are irrelevant". Authors' limits: small experiments, small tasks, few subjects. Source: https://cms.simula.no/sites/default/files/publications/SE.4.Joergensen.2001.a.pdf (T1, read).
- Follow-up poster (Mair and Shepperd): with 410 participants, a high anchor gave a mean estimated productivity of 82.1 versus 24.2 with a low anchor; a workshop on cognitive bias reduced the effect. Source: https://ualresearchonline.arts.ac.uk/id/eprint/7334/1/BPS_Poster_2014_Mair_Shepperd_A0.pdf (T2, snippet).
- Consequence: the estimator should receive facts (merged pull requests, changed files, the issue text) and not the scout's `Complexity:` guess. Whether it also should not receive the issue's own stated hours is a design question for the brainstorm.

### F4. How wrong estimates are
- A practitioner summary of the literature: for tasks of a few hours, about 33 percent of human estimates are accurate, 66 percent within a factor of two, 95 percent within a factor of four (the blog's figures; I did not locate the underlying study). Source: https://shape-of-code.com/2026/05/10/software-task-estimation-using-llms-is-fake-research (T3). It also argues that LLM estimation research is weak because training data lack the needed information; opinion.
- Planning fallacy: without structured planning, people underestimate; in the cited study the "worst case at 99 percent certainty" was exceeded in 55 percent of cases. Source: https://www.culturainimpresa.com/en/planning-errors-planning-fallacy (T4, secondary).
- No study that measured an LLM's effort estimates against actual agent time was found in three searches. That gap is itself a finding: our own back-test would be new evidence, and the proposal must not claim more than its sample supports.

### F5. Human time versus agent time (METR)
- The "time horizon" is the human-expert duration of tasks an agent completes with a stated probability; it "measures task difficulty, not how long the AI spends". METR does not report agent time because it "varies greatly by inference provider and exact agent setup"; agents are "typically several times faster than humans on tasks they complete successfully". It is closer to what a low-context person could do. Measurements above 16 hours are unreliable with its current suite. Source: https://metr.org/time-horizons (T1, read).
- Success falls with task length (almost 100 percent under 4 minutes, under 10 percent over about 4 hours for the 2025 models): https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks (T1, snippet).
- Consequence: the 16-hour line in the claim is a human-hours notion if the model writes hours as a human would, but our launched agent's active time is a different quantity. The back-test has to say which one the rubric hours mean (a proposal question, see the seed brief).

### F6. Complexity labels and effort decouple for LLM-assisted work
- "Toward LLM-aware software effort estimation: a conceptual framework" reports, from an exploratory analysis, that in 78 percent of tasks labelled high complexity the LLM used under 25 percent of the expected human effort, and about 22 percent of low-complexity tasks needed over 180 percent, because of validation and integration overhead. The authors state this is illustrative and not predictive. Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC13050940 (T2, read snippets).

### F7. Calibration and sample size
- Brier score and reliability diagrams need enough data per probability bin; reliability diagrams "require a fairly large dataset"; Wilks (2010) found n above 1000 may be needed for rare events with higher skill. Sources: https://www.spaceweather.gov/sites/default/files/images/u30/Ensemble%20Forecast%20Verification.pdf (T2), https://en.wikipedia.org/wiki/Brier_score (T3). Binning choices make reliability diagrams unstable even for large data: https://pmc.ncbi.nlm.nih.gov/articles/PMC7923594 (T1).
- Consequence: with roughly 100 completed issues we cannot demonstrate calibrated probabilities per complexity class. We can show a table of observed quantiles with n, and one coverage check ("did the stated 80 percent range contain the actual time, and how often") on a frozen split, with wide uncertainty stated.

### F8. Jev
- TypeSafe AI announced Jev on 15 September 2026 as the first "System One" model: takes a state and typed questions (a binary presence question, a choice among named options, an ordered score) and returns an answer with a probability for each option in one parallel pass, no generated text; priced at $0.042 per million input tokens, output free; trained with reinforcement learning for calibrated decisions. Sources: https://docs.typesafe.ai/concepts/system-one (T2, vendor docs), https://arxiv.org/html/2609.24052v1 (T1-T2, independent audit), https://ntorres.dev/blog/jev-typesafe-system-one-model (T4).
- Independent audit (crash-narrative corpus, 16 variables, 2,416 usable judgments against human labels): typed model reached 0.908 on the paper's headline metric; one frontier LLM did better by 0.059 and one was indistinguishable; "calibration varies by model rather than by paradigm, so each model must be audited"; the model reports probabilities on a discrete two-decimal grid, which puts a floor on attainable calibration error for rare events; recalibration on the same labels cut calibration error by a factor of 3.3. Source: https://arxiv.org/html/2609.24052v1 (read, abstract and body excerpts).
- Fit to #721: good for yes or no and choice questions about an issue (more than one subsystem? touches a security or data-migration path? how many distinct areas?). Not a source of hours. The vendor's claim of calibration is not evidence for our domain, and the outside issues #611 and #602 hold the experiment rules (data-sharing permission, one grant per live run, cost approval); no live Jev call is made in this work.

### F9. Active versus idle time
- The idle threshold "is the single most consequential setting in any computer time tracker": the same eight hours came out as 7h45, 5h10 and 6h55 under three tools with different thresholds, "entirely a definitional artifact". Source: https://www.desktrust.com/blog/active-vs-idle-time-tracking (T4, vendor blog; illustrative). A labelling product documents the same design: active time includes the gap up to the idle timeout; idle starts after it (https://docs.imerit.net/core-concepts/idle-time-detection-and-time-tracking, T3); typical timeouts quoted: 5 minutes, and 10 to 15 minutes for developers (https://flowace.ai/blog/excluding-apps-websites-idle-detection, T4).
- For agent sessions the equivalent is the gap between consecutive transcript events. A threshold must be chosen, written down before measuring, and results reported at two or three thresholds (for example 5, 15 and 30 minutes) to show how much the answer depends on it.

## Contradictions and gaps

- No contradiction between sources on the main points. The 33/66/95 percent accuracy figures (F4) and the 10 to 15 item minimum (F1) are from secondary sources and were not traced to the original studies.
- Not found: any published back-test of LLM-written effort estimates against measured agent active time; any published Jev use on effort estimation. Not searched: Orca `worker_done` semantics (internal to this repository), which the codebase enrichment covers.
- Not run: no live model call, no Jev call, no data from our repositories beyond the issue counts in `codebase-context.md`.

## Confidence

Overall 0.75 for the method conclusions (F1, F2, F3, F5, F9); 0.5 for any claim about LLM estimators (F4, F6); 0.7 for Jev fit (F8). Below the deep profile's target of 0.8 mainly because the best sources for F4 and F6 are secondary or exploratory.
