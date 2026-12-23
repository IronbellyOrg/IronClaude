f19f2c97578138665d2d6c9f6fa22cc8532f36cb
Implementer claims, not facts.
A repo-local pre-commit hook runs the checkout's own command line on the staged files and blocks when it cannot run.
A fix pass stopped using uv run and calls .venv/bin/superclaude directly; its message names two ways to create that environment.
Believed met: T15.AC1-AC5.
