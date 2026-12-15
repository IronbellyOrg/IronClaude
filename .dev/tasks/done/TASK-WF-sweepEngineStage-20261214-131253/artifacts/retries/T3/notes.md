b8d02a2edc61583d3176e108f7b421109794b5d5
A1 r1-1 F1.1 note src/superclaude/cli/engine/cli.py:45 ac=scope n,n,n,n the --module help still says "Run only this tick module." although --module <dependent> now also runs its needs; wording only, behaviour reaches plan_tick
A1 r1-1 F1.2 note tests/engine/test_cli.py:1 ac=T3.AC3 n,n,n,n cli.py and test_cli.py are unchanged although the task text lists them; the --module behaviour is proved at run_tick level in test_worker.py, no CliRunner test goes through the click command
