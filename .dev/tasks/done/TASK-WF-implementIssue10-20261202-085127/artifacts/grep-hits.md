# src/superclaude grep hits in installed primitives (issue 1004, RP-7)

Command, run 2026-12-02 on HEAD 67421ff85 (contains origin/integration 213dea054):

```text
git grep -n 'src/superclaude' -- src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks
```

Files hit: 50 (the issue's last check also gave 50).

## The one stoprule hit

- `src/superclaude/commands/spec-panel-stoprule.md:228`: the Tool Coordination line "**Read**: Specification content analysis and parsing; `src/superclaude/examples/release-spec-template.md` — read when generating scoped release spec output from TDD input".
- Justification: it is the same inherited line as `src/superclaude/commands/spec-panel.md:220` (the base command the variant was copied from). Pull request 1035 kept it as owner choice (a) and left the rewrite to a pinned follow-up. `tests/skills/test_spec_panel_stoprule.py:322` pins that the variant has exactly as many `src/superclaude` strings as the base command, so the variant adds none.

## Every stoprule file accounted for

| File | Hit? | Justification |
|---|---|---|
| `src/superclaude/commands/spec-panel-stoprule.md` | 1 (line 228) | inherited from the base command, see above |
| `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` | none | pinned by `tests/skills/test_spec_panel_stoprule.py:320-321` |
| `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/` (`rubric.md`, `canaries.json`) | none | `rubric.md` pinned by the same test; `canaries.json` checked with `grep` in this run |
| `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` | none | checked with `grep` in this run |
| `src/superclaude/agents/finding-grader.md` | none | pinned by `tests/skills/test_spec_panel_stoprule.py:320-321` |
| `plugins/superclaude/` mirror of the stoprule files | 1 (`plugins/superclaude/commands/spec-panel-stoprule.md:228`) | `git grep -n 'src/superclaude' -- plugins/superclaude` filtered for stoprule finds only that line; `cmp` shows the mirrored command is byte-identical to the source command, so it is the same inherited line |

## The other 49 files

Every other hit is in a primitive outside stoprule's file list (other commands, skills, agents, core docs and hooks). They are not stoprule's, were not changed by this plan, and are outside this issue's scope.
