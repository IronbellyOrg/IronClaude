# Base Selection Report

Decision under debate: issue 733, decision 4 (does a refusal before any plan exists write a result record under `/sc:implement --unattended`). Mode B, `--depth standard`, four advocates: variant-1-opus-architect (YES), variant-2-sonnet-analyzer (YES), variant-3-opus-qa (NO), variant-4-sonnet-architect (NO). Judge class for both qualitative passes and the re-evaluation: fable (a different model class from the opus and sonnet advocates). Candidate manifest: `candidate-inputs.json` (saved before evaluation). Scoring record: `scoring-record.json`.

## Quantitative Scoring (50% weight)

Computed by the stdlib script `rounds/quant.py` (run twice, outputs byte-identical; details in `rounds/quant.json`). The source has no formal requirement IDs, so requirement coverage uses section-level topic matching over 10 required topics (4 format rules plus the 5 weighings and the recommended-answer rule). Metric definitions are those of `scoring-protocol.md` A.1, adapted to position papers.

