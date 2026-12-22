The audit found no duplicates among the four candidates. All four are `distinct`, and the highest overlap score is 0.55 (candidate 1, its symbolic reviewer paths).

I searched with Grep and file Reads only. I called no codegraph or Augment tool, because the change is unpushed and Augment only sees pushed code. Every neighbour below was read at the cited line in this run, so I recorded the run as degraded. All four candidates would stay below the hard-duplicate bar either way.

```yaml
stage: post
candidates_scanned: 4   # candidate 4 is five helpers counted as one group
neighbours_found: 9
max_overlap: 0.55
degraded: ["neighbour-search:grep_floor_only"]
sampled: false
findings:
  - candidate: ReflectRunner._preview_text   # src/superclaude/cli/reflect/runner.py:520
    capability_tag: render the dry-run plan for the route that will run (legacy argv plus prompt, or ensemble reviewer brief plus conditional scorer)
    neighbours:
      - ref: src/superclaude/cli/reflect/ensemble.py:582
        snippet: "def build_adversarial_prompt(final_paths: list[str], output_dir: Path) -> str:"
        note: already reused by import at runner.py:557; the scorer stdin shown is the real builder's output
      - ref: src/superclaude/cli/reflect/ensemble.py:601
        snippet: "def build_worker_prompt(config: ReflectConfig) -> str:"
        note: already reused at runner.py:579 for the reviewer brief
      - ref: src/superclaude/cli/reflect/runner.py:494
        snippet: "def _claude_argv_preview(self) -> str:"
        note: already reused at runner.py:532 for the scorer argv line
      - ref: src/superclaude/cli/reflect/ensemble.py:846
        snippet: 'base = f"{REFLECT_REVIEW_LENS}-{worker.index:02d}-{slug}"'
        note: the only partial mirror; the preview writes the same name shape with a symbolic "<model>" at runner.py:554
    C_cap: 0.45
    C_shape: 0.40
    C_aug: 0.0
    S_reuse: 0.55
    confidence: 0.80
    tier: distinct
    verdict: distinct
    shape_divergence: false
    consolidation: {N: 1, recommend_centralize: false, centralize_target: null}
    evidence_grounded: true
    advisory_note: >
      The preview reuses all three real builders. The one copied piece is the file-name
      layout (lens, two-digit index, model, ".final.md"). The symbolic form cannot call
      the real builder, because no model slug exists before the run. Drift is guarded by
      REAL_NAME and PREVIEW_NAME in the new test file (tests/cli/reflect/test_preview_matches_process.py:42-43,
      used at 284-286). No extraction is needed.

  - candidate: ReflectRunner._uses_ensemble_route and _TIER2_DEPTHS   # runner.py:595 and runner.py:77
    capability_tag: one predicate for "Tier-2 depth and the production ClaudeProcess is in place", shared by launch and preview
    neighbours:
      - ref: src/superclaude/cli/reflect/runner.py:632
        snippet: "expected_tier = 2 if config.depth in _TIER2_DEPTHS else 1"
        note: same-file consumer of the same constant; the depth set is stated once. Line 634 calls the predicate. No second copy of the route test remains.
      - ref: src/superclaude/cli/reflect/config.py:319
        snippet: 'resolved_depth = "standard" if depth == "quick" else depth'
        note: floors quick to standard; a different job (normalising input, not choosing a route)
      - ref: src/superclaude/cli/reflect/commands.py:255
        snippet: 'type=click.Choice(["standard", "deep"], case_sensitive=False),'
        note: the CLI's list of accepted values; a different job
    C_cap: 0.30
    C_shape: 0.25
    C_aug: 0.0
    S_reuse: 0.30
    confidence: 0.85
    tier: distinct
    verdict: distinct
    shape_divergence: false
    consolidation: {N: 1, recommend_centralize: false, centralize_target: null}
    evidence_grounded: true
    advisory_note: >
      This is the consolidation, not a new copy. Other "standard"/"deep" literals in
      src/ (asks/decision_record.py:60, review/decide/contract.py:42, audit/auto_config.py:27)
      are unrelated depth vocabularies for other pipelines.

  - candidate: FakePopen and the fake_process fixture   # test_preview_matches_process.py:58 and :93
    capability_tag: fake Popen at the ClaudeProcess process boundary that records argv, cwd and a readable stdin file
    neighbours:
      - ref: tests/review/decide/eval/fixtures/runner_fakes.py:114
        snippet: "class FakePopen:"
        note: same class name, different boundary. It is the return value of a fake ClaudeProcess.start(), has only poll(), and records nothing.
      - ref: tests/pipeline/test_process_hooks.py:44
        snippet: "fake_popen = MagicMock(spec=subprocess.Popen)"
        note: patched through the string "superclaude.cli.pipeline.process.subprocess.Popen" (lines 48-50). That reaches the shared stdlib module, which the new module's docstring (lines 5-8) says it avoids on purpose. Mocks only; nothing is recorded.
    C_cap: 0.35
    C_shape: 0.40
    C_aug: 0.0
    S_reuse: 0.37
    confidence: 0.80
    tier: distinct
    verdict: distinct
    shape_divergence: false
    consolidation: {N: 1, recommend_centralize: false, centralize_target: null}
    evidence_grounded: true
    advisory_note: >
      No existing fixture captures the real stdin and argv that the production
      ClaudeProcess hands to Popen, and that capture is what the new test needs.
      The FakePopen name collision with runner_fakes.py is lexical only.

  - candidate: _index_of, _brief, _scorer_line, _scorer_section, _list_after   # test_preview_matches_process.py:156-181
    capability_tag: parse the preview text and the scorer stdin (brief between markers, scorer section and line, comma list after a flag, index from a file name)
    neighbours:
      - ref: tests/cli/reflect/test_reviewer_brief_constraints.py:26
        snippet: "def _section(text: str, start_pat: str, end_pat: str = r\"\\n#{1,3} \") -> str:"
        note: slices markdown by heading; the preview text has no headings, so it does not fit
      - ref: tests/cli/reflect/test_ensemble_unit.py:530
        snippet: "def test_build_adversarial_prompt_shell_quotes_paths() -> None:"
        note: checks the prompt by substring, with no parser to reuse. It is a test, not a helper.
      - ref: tests/commands/test_sweep_command.py:80
        snippet: "def _section(text: str, heading: str) -> str:"
        note: one of roughly 30 per-file markdown "_section" helpers; the same kind of work, different input format
    C_cap: 0.20
    C_shape: 0.30
    C_aug: 0.0
    S_reuse: 0.24
    confidence: 0.85
    tier: distinct
    verdict: distinct
    shape_divergence: false
    consolidation: {N: 1, recommend_centralize: false, centralize_target: null}
    evidence_grounded: true
    advisory_note: >
      Each helper is tied to the preview's own marker strings. A repo-wide helper
      would only add indirection.
```

| Status | Result |
|---|---|
| DONE | Searched src/ and tests/ for all four candidates. Every verdict is distinct, and nothing needs consolidating. |
| NEXT | None. The orchestrator persists these findings. |

I changed no files. I did not run the new tests or the change itself, so this audit says nothing about whether they pass.
