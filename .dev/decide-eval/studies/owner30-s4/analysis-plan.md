# Analysis plan of study owner30-s4 (pre-registered, frozen before any scored call)

Study owner30-s4: 15 cases (`c01` to `c15`; `c16` was dropped by the case audit), 5 arms, 3 repeats, 2 judges.
Opaque ids and numbers only.
It supersedes `owner30-s3`, whose judge calibration ended `E-CALIBRATION-FAILED` on the synthetic probe set (both judges
answered `equal` on one of the two `insufficient_evidence` probes, as in `owner30-s2`); no scored call was made in
`owner30-s2` or `owner30-s3`. By the owner's ruling of 2026-12-20 ("917 b"), the sentences of `data/judge-prompt.md` that
tell the judge when to answer `equal` and when `insufficient_evidence` are reworded. Cases, arms, judges, repeats,
thresholds and the judge-call bound are the same; the calibration probes are fresh.

## Pre-registered comparisons (FR-A-079)

Arm labels in reports: A0 `v0-t1b`, A1 `v0-t3`, A2 `panel-wonsol`, A3 `panel-small3`, A4 `panel-small2`.

- Primary: A3 against A0.
- Secondary: A4 against A0.
- Secondary (Tier 2 stand-in, FR-A-045): A3 against A1 and A4 against A1.
- Panel-versus-model reading: A1 against A0, read beside A3 against A0.
- A2 is reported without an offload outcome (FR-A-047).
- Every other comparison is exploratory, unadjusted for multiple comparisons, and labelled so.

## Thresholds

- bootstrap_seed: 917
- bootstrap_n: 10000
- comparable_fraction: 0.9
- unresolved_max: 0.10
- equal_share_max: 0.5
- min_valid_repeats: 2
- min_comparable_pairs: 2
- per_repeat_min_differing: 10
- stability_range_flag: 0.20
- minimum discordant cases for a split (k+ plus k-): 6
- wide_margin_bad_ratio: 0.75
- wide_margin_consistency: "no lower"

A configuration outperforms by a wide margin only if its count of bad decisions (the sum over its valid
cases of each case's failure share, that is the share of that case's calls with a known outcome that are
rated worse or failed, equal to n_valid times (1 minus Q), FR-A-071) is at most 0.75 times that of the best
non-Opus configuration on the same cases, and its all-repeats-agree share (FR-A-056) is no lower than that
of that same best non-Opus configuration. Read by the later Opus deep-panel study of Track B; not computed
in study 1.

## Judge-call bound

- judge_call_bound: 152 (4 times the sum over the 15 cases of C(m_c, 2); m_c is the option count of case
  c: 5 cases with 2 options, 9 cases with 3 options and 1 case with 4 options, so the sum is 5 + 27 + 6 = 38)

## Acceptable-loss margin

None stated. The owner stated no acceptable-loss margin in chat before this freeze (FR-A-075).
