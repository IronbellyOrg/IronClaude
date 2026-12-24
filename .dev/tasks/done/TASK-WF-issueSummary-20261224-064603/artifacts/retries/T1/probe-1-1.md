86697b72d3fd5c728a5312b8081b590629e8b87c
## family isolated-mode-untested
defect: a saved-file test covers only one of the two log modes
command: grep -n -E 'leaky_call\(' tests/skills/test_allowed_files_eval.py
before:
1347:def leaky_call(log):
1368:    rows, _ = go(env, fake=leaky_call(env["log"]))
1379:        call=leaky_call(log), out=lambda line: None, cwd=tmp_path,
coupled: go() defaults shared_log=True; iso_go passes shared_log=False

## family mask-claim-too-wide
defect: a docstring claims masking wider than the code does
command: grep -n -E 'masked|gateway password' src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py
before:
44:        ``https`` address is masked in everything saved from a call.
910:    the password of any address, loopback included, are masked."""
1069:    The output and the window are returned with every address's user part masked, so
1070:    nothing the caller saves holds a gateway password."""
coupled: redact_gateway, stop_call_proxy, attributed_call docstrings
after:
1347:def leaky_call(log):
1369:    rows, _ = go(env, fake=leaky_call(env["log"]))
1379:    rows, _ = iso_go(env, fake=leaky_call(None))
1390:        call=leaky_call(log), out=lambda line: None, cwd=tmp_path,
44:        the user and password part of any ``http`` or ``https`` address masked.
910:    the password of any address, loopback included, are masked."""
1069:    The output and the window are returned with every address's user part masked, so
1070:    nothing the caller saves holds a gateway password."""
