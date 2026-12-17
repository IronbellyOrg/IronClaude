# Evidence Validation Report

(Returned by the evidence-validator agent; persisted by the orchestrator on receipt, condensed.)

**Report under validation**: .dev/issues/517/worker-debug/REPORT.md.draft
**Total citations**: 7 | **Verified**: 6 | **Dropped**: 0 | **Passed through (command, no reexec)**: 1
**Suggested report status**: success (validator view); orchestrator keeps `partial` from the draft's own Grounding Gaps.

## Verified citations

All six proxy citations verified at the cited lines of `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`: 396 (`SWITCH_RULES`, list ends 414, no effort 400 entry), 422 (`_TEXT_ONLY`), 915 (`cool_down` inside `if reason:`), 945 (`kind=request count=` audit), 956 (`_TEXT_ONLY` branch), 962 (final `return self._send_body`); plus the 975-987 text_only terminal branch cited in prose.

## Dropped citations

None.

## Passed-through command

`uv run pytest .dev/issues/517/worker-debug/repro/test_repro_517.py ...`: not re-executed (policy); `repro/run1.txt` shows `1 failed, 1 passed`, `assert 400 == 200`, matching the draft.

## Structural assertions

| id | fired | evidence |
|---|---|---|
| A1 | no | headline is a cause class, not an enum token; confidence 0.92 |
| A2 | skipped | diff_path null |
| A3 | no | draft date within 5 min of mtime |
| A4 | no | no pipeline_hardening_verdict field |
| A5 | skipped | candidate-fixes.md absent |
| A6 | no | no Reference-context value |
| A7 | skipped | producers_path absent |
| A8 | no | OBSERVE-VIA same-shell, not CI |
| A9 | skipped | no reference arm |
| A10 | no | no capability-verdict blocked |

## Notes

The tier3/GLM-5.3 effort text is historical evidence from the issue body, not verified here. The first model in the repro is the tier2 scripted stand-in.
