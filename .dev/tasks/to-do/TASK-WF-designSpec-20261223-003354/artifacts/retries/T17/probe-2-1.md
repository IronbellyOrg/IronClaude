14f75fc66b7688feaac05ca89ad11f6812aa842e
family=run-limits
defect form: a verb hands out or offers a model call without asking whether the run limit is reached
search: grep -n -E '"next"|retry_next_model|retry_same|limit_hit|_note_limit|"agents"' src/superclaude/cli/review/handoff_cmd.py
before:
292:        else [Path.home() / ".claude" / "agents", Path(".claude") / "agents"]
510:            "agents": {
809:        "next": step,
947:    limit = accept_mod.limit_hit(state, call.now)
967:    attempt["accepted"], attempt["next"] = code is None, step
1062:        attempt["accepted"], attempt["next"] = True, "done"
1070:        step = "stand_in" if repaired else "retry_same"
1073:        attempt["next"] = step
1078:    attempt["next"] = "done"
1119:def _note_limit(state: RunState, now: datetime, detail: str) -> str | None:
1121:    limit = accept_mod.limit_hit(state, now)
1176:        and not _note_limit(state, call.now, "no re-dispatch")  # design 7.1
1181:            step = f"retry_next_model {agent_name(model)}"
1182:    attempt["accepted"], attempt["next"] = code is None, step
1189:        step = same.get("next") or "done"
1448:        "agents": [
1495:    limit = _note_limit(state, accept_mod.utcnow(), "no review round")
1553:                    "agents": [
1590:    if missing and not _note_limit(state, accept_mod.utcnow(), "reviewers missing"):
coupled sites: unguarded = the assembler retry offer (handoff_cmd.py:1065-1075) and the assemble verb agent list (handoff_cmd.py:1448); already guarded = chunk wave (947), reviewer re-dispatch (1176), round open (1495); prepare hands out the first wave as the clock starts.
after:
after: 292:        else [Path.home() / ".claude" / "agents", Path(".claude") / "agents"]
after: 510:            "agents": {
after: 809:        "next": step,
after: 947:    limit = accept_mod.limit_hit(state, call.now)
after: 967:    attempt["accepted"], attempt["next"] = code is None, step
after: 1062:        attempt["accepted"], attempt["next"] = True, "done"
after: 1070:        step = "stand_in" if repaired else "retry_same"
after: 1071:    if step != "stand_in" and _note_limit(state, call.now, "no assembler retry"):
after: 1075:        attempt["next"] = step
after: 1080:    attempt["next"] = "done"
after: 1121:def _note_limit(state: RunState, now: datetime, detail: str) -> str | None:
after: 1123:    limit = accept_mod.limit_hit(state, now)
after: 1178:        and not _note_limit(state, call.now, "no re-dispatch")  # design 7.1
after: 1183:            step = f"retry_next_model {agent_name(model)}"
after: 1184:    attempt["accepted"], attempt["next"] = code is None, step
after: 1191:        step = same.get("next") or "done"
after: 1443:    limit = _note_limit(state, accept_mod.utcnow(), "no assembler call")
after: 1452:        "agents": [{"model": m, "agent": agent_name(m)} for m in models],
after: 1500:    limit = _note_limit(state, accept_mod.utcnow(), "no review round")
after: 1558:                    "agents": [
after: 1595:    if missing and not _note_limit(state, accept_mod.utcnow(), "reviewers missing"):
