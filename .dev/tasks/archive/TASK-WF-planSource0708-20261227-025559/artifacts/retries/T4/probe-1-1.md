dd5819cfc424ad0d71c94c70f680e48de046dc40
family=part-file-left
form: a part file written outside a block that removes it on failure
command: grep -n -F '.part' .dev/eval-workspaces/exp-finding-followups/collect.py
86:    if not re.fullmatch(r"[A-Za-z0-9._-]+", call_id) or "local" not in pathlib.PurePath(os.path.normpath(out_dir)).parts:
107:        (out / f"{call_id}.json.part").write_bytes(reply.encode("utf-8"))
108:        (out / f"{call_id}.json.part").replace(out / f"{call_id}.json")
coupled: steps.py _write (removes its parts already); test_steps.py interrupted-step test
family=untested-step
form: a step function no test calls
command: grep -n -F 'steps.export' .dev/eval-workspaces/exp-finding-followups/test_steps.py
253:    steps.export()
256:    steps.export()
coupled: none
after:
86:    if not re.fullmatch(r"[A-Za-z0-9._-]+", call_id) or "local" not in pathlib.PurePath(os.path.normpath(out_dir)).parts:
107:        part = out / f"{call_id}.json.part"
253:    steps.export()
256:    steps.export()
