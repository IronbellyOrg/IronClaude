66e992159d30eac849abcd4e27c8e458ec940c6d
family diff-size: the task diff is larger than the stated size 'about 6 lines'
command: grep -n -E "guess_terminal|ORCA_AGENT_SESSION_ID|ORCA_TERMINAL_HANDLE" src/superclaude/cli/sweep/commands.py src/superclaude/cli/sweep/module.py
before:
src/superclaude/cli/sweep/commands.py:522:    guess_terminal: bool = True,
src/superclaude/cli/sweep/commands.py:544:                    guess_terminal
src/superclaude/cli/sweep/commands.py:545:                    or os.environ.get("ORCA_AGENT_SESSION_ID", "").strip()
src/superclaude/cli/sweep/commands.py:546:                    or os.environ.get("ORCA_TERMINAL_HANDLE")
src/superclaude/cli/sweep/module.py:174:            now, span, checkout, scope, runs, guess_terminal=False
coupled sites: none (the guard condition and the keyword at the one call in module.py are the whole change)
after:
src/superclaude/cli/sweep/commands.py:522:    guess_terminal: bool = True,
src/superclaude/cli/sweep/commands.py:543:                if not (guess_terminal or os.environ.get("ORCA_AGENT_SESSION_I
src/superclaude/cli/sweep/module.py:173:        sweep_ctx, budget = commands._build_context(now, span, checkout, scope, 
