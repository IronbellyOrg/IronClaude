a4758f11b296bd7170984654acf85835d00b4c64
family: tool-list-vs-skill
defect form: a sentence of the command file states which shell commands the review may run and names fewer than the skill's `allowed-tools` line allows.
command: grep -n -e 'Bash (fixed' -e 'commands only' src/superclaude/commands/auggie-review.md
before:
85:- **Bash (fixed `git` and `gh` commands only)**: the skill's `allowed-tools` line lists each one; `git` resolves commits, diffs and file lists and saves the reviewed files, `gh` fetches PR metadata and posts review comments
coupled sites: none. Line 85 is the only line of the command file that states the limit, and the skill file states it only in its `allowed-tools` line (SKILL.md:4), which is the source.
after:
85:- **Bash (fixed commands only, no wildcard `git` or `gh`)**: the skill's `allowed-tools` line lists each one; `git` resolves commits, diffs and file lists and saves the reviewed files, `gh` fetches PR metadata and posts review comments, and `mkdir`, `find`, `wc`, `date`, `jq` and `printf` handle the evidence folder and its files
