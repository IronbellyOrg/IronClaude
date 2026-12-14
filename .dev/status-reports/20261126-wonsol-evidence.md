# Wonsol evidence PR (2026-11-26)

- PR: https://github.com/IronbellyOrg/IronClaude/pull/886 (base integration, head docs/wonsol-evidence). Open, not merged.
- Files: 535 files, about 2.0 MB, all under `.dev/`. Three commits: evidence (272521d15), script and label fixes (61cb3e0d7), test (f14e5f520).
- Skipped: nothing for type or size (no jsonl, caches, uv.lock, files over 5 MB, nothing under `.claude/`). 169 of the 756 paths in the 15 commits no longer exist at the tip of ironbelly/eval-severity-rule-test; 168 are the harness-s and harness-z0 files, present under the renamed sev-s and sev-z0 folders, plus 20261116-levers-report/SUMMARY-plain.md (gone).
- Still missing from every branch: 20261116-stronger-panel/EXPERIMENT-REPORT.md, 20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json, and the scoring-stronger* and runs-stronger* inputs the joint report reads. Listed in the PR body.
- Scan: no hits for LDToolkit, cons-truckwa, CM-Labs, IronbellyOrg/Coder, CoderOrchestrator, wiancko, keys or private links. Only 127.0.0.1 and "token" in the language-model sense. No line removed.
- Review: Augment and Codex both reviewed. Round 1 (3 Medium, all verified real, fixed, replied and resolved). Round 2 (3 Medium): Augment's test request fixed and resolved; two Codex findings left OPEN on purpose: analyze_s.py blocking recall (would rewrite archived severity-test figures; owner decision, not verified) and run-joint.sh missing stronger-panel inputs (not fixable here). Round cap of 2 reached.
- Checks: all 6 pass. "Test on Python 3.10" failed once on tests/skills/test_closeout_protocol.py::test_verdict_refuses_an_agent_or_model_name_or_a_dash[gpt] (unrelated to this PR) and passed on one rerun.
- Shortcuts: diagnosis done inline, not through /sc:troubleshoot; merge-guard draft step skipped; this worker was not confirmed as a Sonnet-class model.
