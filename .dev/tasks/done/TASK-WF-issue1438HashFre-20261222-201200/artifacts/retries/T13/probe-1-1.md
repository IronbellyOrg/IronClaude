b490ea02a660361953d8a03d7f28da7daf158d3a

Search for all families: grep -n -E 'real reviews|planted check|really worse|cached input|best of them|same time|INVALID' tests/review/grader_eval/comparison.md
Before: comparison.md lines 14, 52, 66, 89, 93, 95, 99, 105, 108, 109.

## family: claims-provenance
- Defect form: the report says no claim is real. Coupled sites: none besides comparison.md:105. Check: 8 of 36 items in cases.json have source real and no expected label (R3-1 to R3-6, R3-8, R3-9).

## family: planted-check
- Defect form: "every planted check" said of a setup whose model got one wrong in an unscored call. Coupled sites: comparison.md:89, :93. Check: qwen4-max is INVALID once, batch B5 call 8.

## family: sonnet-inference
- Defect form: a range against Opus used to say something about Sonnet against the passing setups. Coupled sites: comparison.md:95. Check: the frozen bootstrap on Sonnet minus qwen4-max gives -0.222 to -0.028.

## family: cached-token-column
- Defect form: two token columns computed over different calls. Coupled sites: comparison.md:52, :54-57, :99, :109. Check: over the scored calls the cached-input medians are Opus 6685, qwen4-max 5193, muse-wonder 5528, muse-ember 6463, the pair 11162.

## family: best-claim
- Defect form: one setup called best among setups that tie it. Coupled sites: comparison.md:89, :117. Check: gpt-6.1-sol and qwen4-max both have 35.
after:
14:- Task: the stop-rule claim grader (blind marking of review claims under its frozen rubric). 36 claim items in 6 batches, each batch with two planted check claims ("canaries", one clearly blocking 
52:| Passing setup | Seats | Consistent items | Agrees with Opus majority | Median time (Opus 8.3 s) | Median tokens, frozen count (Opus 935) | Median tokens with cached input counted (Opus about 6,70
67:| Model | Calls | INVALID | Median s | 90th percentile s | Longest s |
90:Quality means agreement with the Opus majority plus the planted checks. Passing setups agree on 154 to 171 of 180 repeats (Opus agrees with its own majority on 176). Every passing setup answered ev
94:- 19 of 600 calls are INVALID: 12 wrong planted check on batch B4 (grok-4.7 4, muse-spark-1.3 4, gpt-6.1-terra 3, muse-wonder-full-1.0 1), 6 missing or too long reason (claude-haiku-5-5), 1 wrong p
100:- The passing Muse models take about the same time as Opus (9 to 10 s against 8 s); qwen4-max takes 14.5 s. With cached input counted, a passing single smaller model uses fewer tokens than Opus (5
109:- 19 of 600 calls are INVALID, and an INVALID call counts against consistency. So does a split vote: two-seat panels split on 4 to 38 of their repeats (7 of 180 for the passing pair). Three-seat p
110:- The frozen token count reads input and output tokens only. For Claude models almost the whole prompt is recorded as cache writing or cache reading, so their input counts as 2. The "cached input 
