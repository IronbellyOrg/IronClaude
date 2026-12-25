78f22fd1e98ca71ee5c4585185da3d2fb90eabde

family: helper-started-job
form: a job the main log cannot name, so it is never counted as pending
search: grep -n -E 'subagents|agentId|agent_id|resumedAgentId' src/superclaude/cli/sweep/probes.py
coupled: probes.py _Jobs, _turn_end, _turn_end_cut, _transcript
before:
1159:                result.get("agentId") or result.get("agent_id") or result.get("taskId")
1161:        elif result.get("resumedAgentId"):
1162:            job = result["resumedAgentId"]
1339:    folder = session / "subagents"

family: quoted-expiry-words
form: a marker text matched anywhere in a record, so job output can forge it
search: grep -n -E 'Monitor expired|<status>|not running|startswith' src/superclaude/cli/sweep/probes.py
coupled: probes.py _Jobs._notice; _Jobs._stopped (not running is read only from an errored TaskStop result, which is the tool's own text)
before:
383:    if text.strip().startswith(_NO_BINDING):
610:        and (result.reason or "").startswith("timeout")
753:    if fields and fields[0].startswith("## "):
775:    if header.startswith("HEAD (no branch)"):
784:    if header.startswith("No commits yet"):
786:    if header.startswith("HEAD (no branch)"):
809:    return reason[len("unscanned: ") :] if reason.startswith("unscanned: ") else reason
859:    return any(line.lstrip().startswith("FINAL:") for line in text.splitlines())
1083:        if not (isinstance(cwd, str) and cwd.startswith("/") and "\x00" not in cwd):
1146:        if not block.get("is_error") or "not running" in str(block.get("content")):
1169:        if not isinstance(text, str) or not text.lstrip().startswith(
1176:        if task and ("<status>" in head or "<event>[Monitor expired after" in text):
1433:            names = sorted(e.name for e in scan if not e.name.startswith("."))
1515:        dev_tasks_unsaved=any(p.startswith(".dev/tasks/") for p in changed),
1530:    return any(p.startswith(prefixes) for p in changed)
1555:        and key.startswith(b"filter.")
2096:        cut = str(exc).startswith("timeout") and budget.cut()
2622:    if not running and budget.reserved():

after (both families):
383:    if text.strip().startswith(_NO_BINDING):
610:        and (result.reason or "").startswith("timeout")
643:# --- Parsing helpers --------------------------------------------------------------------
753:    if fields and fields[0].startswith("## "):
775:    if header.startswith("HEAD (no branch)"):
784:    if header.startswith("No commits yet"):
786:    if header.startswith("HEAD (no branch)"):
809:    return reason[len("unscanned: ") :] if reason.startswith("unscanned: ") else reason
859:    return any(line.lstrip().startswith("FINAL:") for line in text.splitlines())
1083:        if not (isinstance(cwd, str) and cwd.startswith("/") and "\x00" not in cwd):
1147:        if not block.get("is_error") or "not running" in str(block.get("content")):
1153:        for key in ("agentId", "agent_id", "resumedAgentId"):
1163:                result.get("agentId") or result.get("agent_id") or result.get("taskId")
1165:        elif result.get("resumedAgentId"):
1166:            job = result["resumedAgentId"]
1173:        if not isinstance(text, str) or not text.lstrip().startswith(
1184:        expired = text.startswith("<event>[Monitor expired after", len(head))
1185:        if "<status>" in head or expired:
1190:    records: Iterable[object], helpers: frozenset[str] = frozenset()
1195:    ``helpers`` are the ids of the session's helper logs. A helper's own helper has no start
1216:    if jobs.pending or jobs.wakes or helpers - jobs.named:
1225:    helpers: frozenset[str],
1246:            return _turn_end(records(handle), helpers)
1257:    helpers: frozenset[str] = frozenset(),
1302:        turn_ended_ts=_turn_end(parsed, helpers if complete else frozenset())
1359:    A session waiting on its helpers writes nothing to its own transcript. The logs are only
1363:    folder = session / "subagents"
1385:    folder = session / "subagents"
1394:                if e.name.startswith("agent-") and e.name.endswith(".jsonl")
1454:    helpers = _helper_ids(path, root)
1456:        path, data, complete, mtime, start_ts, helpers or frozenset()
1458:    if helpers is None:
1461:        ended = _turn_end_cut(path, size, tail.turn_ended_ts, helpers, budget)
1485:            names = sorted(e.name for e in scan if not e.name.startswith("."))
1567:        dev_tasks_unsaved=any(p.startswith(".dev/tasks/") for p in changed),
1582:    return any(p.startswith(prefixes) for p in changed)
1607:        and key.startswith(b"filter.")
2148:        cut = str(exc).startswith("timeout") and budget.cut()
2674:    if not running and budget.reserved():
