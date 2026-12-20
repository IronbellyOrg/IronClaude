ce70b4dda58c8437712f44875cdfa5f70e99949f
family: F1.1 the remembered Orca state is stored only when another reason writes the file, so ok after missing is never remembered
command: grep -n -E 'old_o.ca|o.ca_states|"o.ca"' src/superclaude/cli/engine/workspace.py
before:
108:    orca_states: list[str],
121:    seen = [s for s in orca_states if s in ("ok", "failed")]
122:    orca = seen[-1] if seen else (prior or {}).get("orca")
126:    old_orca = (prior or {}).get("orca")
127:    if old_orca in ("ok", "failed") and orca in ("ok", "failed") and orca != old_orca:
146:                    "orca": orca,
176:    orca_states: list[str] = []
178:        found = find(workspace, on_orca=orca_states.append)
184:    _note_discovery(Path(workspace).resolve(), roots, orca_states, home, now(), log)
after:
108:    orca_states: list[str],
122:    seen = [s for s in orca_states if s in ("ok", "failed")]
123:    old_orca = (prior or {}).get("orca")
124:    orca = seen[-1] if seen else old_orca
128:    if old_orca in ("ok", "failed") and orca in ("ok", "failed") and orca != old_orca:
134:    if not reasons and orca == old_orca:
148:                    "orca": orca,
180:    orca_states: list[str] = []
182:        found = find(workspace, on_orca=orca_states.append)
188:    _note_discovery(Path(workspace).resolve(), roots, orca_states, home, now(), log)
coupled sites: the early return at the end of the reasons block (line 133, no write without a reason) and the write condition at line 139 (both decide when the remembered state is stored); the docstring of _note_discovery (lines 113-117) that says the file is written only with a line
