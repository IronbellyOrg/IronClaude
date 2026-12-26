by-hand check: run

# Task 4 by-hand check (issue 1766, part 05)

The two runs were made by the script `./artifacts/t4-byhand-run.sh`; its output is the log `./artifacts/t4-byhand-run.log` (start 2026-12-26T13:12:11Z, end 2026-12-26T13:12:15Z, throwaway home `/tmp/sc-byhand.DsfKfNx7`). The coordinator's approval of 11:49Z, 2026-12-26, in the coordinator's words: "You run the Task 1 proof and the Task 4 by-hand list call yourself".

The script makes the throwaway home with `mktemp -d`, exports `HOME` and `CLAUDE_CONFIG_DIR` as that folder before any other command, and creates the two folders and two files of the source's section "Acceptance checks". Both runs use `uv run --no-sync` so that nothing is installed or downloaded.

## Run 1: `claude` on the `PATH`

- `claude` was found at `/usr/local/bin/claude` (log line 4).
- Command: `HOME=<throwaway> CLAUDE_CONFIG_DIR=<throwaway> uv run --no-sync superclaude mcp --list`.
- Exit code 0 (log line 39). The output lists the gateway and the seven servers of the registry (`context7`, `playwright`, `morphllm-fast-apply`, `tavily`, `auggie`, `codegraph`, `litellm`), each as "not installed", which is right for an empty throwaway settings folder (log lines 6-38).

## Run 2: a `PATH` that holds `uv` and no `claude`

- `PATH` was the one folder `<throwaway>/bin`, which holds only a link to `uv`. A lookup of `claude` on that `PATH` gave "none" (log line 42).
- Command: `PATH=<throwaway>/bin HOME=<throwaway> CLAUDE_CONFIG_DIR=<throwaway> uv run --no-sync superclaude mcp --list`.
- Exit code 0 (log line 76). The gateway and all seven servers are listed as "not installed" (log lines 43-75). The log holds no line with the word "Traceback".

## After both runs

- `<throwaway>/.claude/settings.json` still holds `{"keep": 1}` (log line 78).
- `git status --porcelain --untracked-files=all`, taken before the first run and after the second, compared by name: "same before and after" (log line 80).

## Two earlier tries of the script

The script was started twice before this run with a mistake of its own in run 2: it called `timeout` and `sh` by bare name on the `PATH` that holds only `uv`, so run 2 never started the product (exit 127, "timeout: command not found"). Run 1 of those tries gave the same result as above. The log of the first try is kept as `./artifacts/t4-byhand-run-first-try.log` (throwaway home `/tmp/sc-byhand.rPc4uOc6`); the second try (throwaway home `/tmp/sc-byhand.z1fxaK1u`) was the same unchanged script started again by mistake, and its log was replaced by the log of this run. The three throwaway folders are still in `/tmp`.

Not checked: a signed-in session, and a run with servers registered.
