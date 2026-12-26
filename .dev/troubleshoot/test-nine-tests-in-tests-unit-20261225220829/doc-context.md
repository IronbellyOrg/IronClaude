# Documentation Context Card

**Generated**: 2026-12-25T22:27:06Z
**Wave**: 1.5
**Scope**: tests/unit

## Release context

- **Release**: None found
- **Artifacts**: none
- **Summary**: No release document says how the session tool's models.py or proxy must be loaded, and none covers tests leaking modules.
- **Confidence**: 0.0

## Architectural docs consulted

- `docs/developer-guide/test-suite-and-ci.md` — verdict: `unknown` — CI splits test files across processes; `make test` runs one process; no rule that tests must not leave entries in sys.modules.
- `.dev/issues/1104/research/RUNBOOK.md` — verdict: `unknown` — after the freeze the runner run.py must not change; a change needs a new freeze and a rerun of every paid measure command.
- `.dev/issues/1104/research/report.md` — verdict: `unknown` — records that run.py matches the hashes in freeze.json.
- `docs/memory/reflect/deviation-patterns-orca-default-worktree-paths.md` — verdict: `unknown` — why loaders register a script in sys.modules before exec (dataclasses); silent on removal.
- `src/superclaude/skills/ccsession-tag/README.md` — verdict: `unknown` — does not document how the proxy finds models.py.

> CAUTION: all five documents are `unknown` per the Section 2 currency check (file times in a fresh worktree are checkout times); treat their claims as advisory. The freeze rule is also enforced in code (run.py:955) and recorded in freeze.json line 5.

## Restrictions / decisions that constrain the fix

- `.dev/issues/1104/research/RUNBOOK.md:91` (run.py and other frozen files) — "From here on, do not change the runner, the scorer, the manifest, the cases, the check's own files, or these settings in your Claude Code user settings file: hooks, permissions, env, outputStyle, enabledPlugins, effortLevel, alwaysThinkingEnabled. Any change needs `freeze --replace` and a rerun of every `measure` command:"
- `.dev/issues/1104/research/RUNBOOK.md:28` (run.py) — "Change this in `run.py` only together with a new freeze."
- `.dev/issues/1104/research/RUNBOOK.md:153` (commits under the research folder) — "Committing `.dev/issues/1104/research/` needs the coordinator's go. Never commit `research/data/`: it holds issue text and model replies."
- `.dev/issues/1104/research/run.py:955` (check_freeze) — "raise Stop(f\"differs from the freeze: {name}\")"
- `.dev/issues/1104/research/run.py:87` (load_module) — "sys.modules[spec.name] = module  # dataclasses look their module up by name"
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:210` (proxy module lookup) — "0, os.environ.get(\"CCSESSION_DIR\") or os.path.dirname(os.path.abspath(__file__))"

## Re-frame signals

- The frozen research runner must not be edited, so the repair of the leak belongs in the tests that drive it (or in how the consumer loads the module), not in run.py.
- No document declares the observed behavior (a test leaving a foreign `models` module behind) as intended; the failing tests assert documented model data, so the nine tests are right and the leak is the defect.
- A proxy-side change must keep honoring CCSESSION_DIR.
