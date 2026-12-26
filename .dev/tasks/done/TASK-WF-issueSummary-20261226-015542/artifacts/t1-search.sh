#!/usr/bin/env bash
# Task 1 searches. Run from the repository root: bash <this file> <artifacts dir>
# Each output line is: <term><TAB><file>:<line>:<text>   or   <term><TAB>no match
set -u -o pipefail
out=$1
scope=(src/superclaude/commands src/superclaude/skills)

run() { # run <outfile> <term> <grep args...>
  local f=$1 term=$2
  shift 2
  local hits
  hits=$(git grep -n -i "$@" -- "${scope[@]}" || true)
  if [ -z "$hits" ]; then
    printf '%s\tno match\n' "$term" >>"$f"
  else
    printf '%s\n' "$hits" | while IFS= read -r l; do printf '%s\t%s\n' "$term" "$l"; done >>"$f"
  fi
}
runs() { # same, over files that are not Markdown
  local f=$1 term=$2
  shift 2
  local hits
  hits=$(git grep -n -i "$@" -- "${scope[@]}" ':(exclude)*.md' || true)
  if [ -z "$hits" ]; then
    printf '%s\tno match\n' "$term" >>"$f"
  else
    printf '%s\n' "$hits" | while IFS= read -r l; do printf '%s\t%s\n' "$term" "$l"; done >>"$f"
  fi
}

: >"$out/t1-hits-core.txt"
for t in 'AskUserQuestion' 'DECISION NEEDED' 'ask the user' 'STOP and ask'; do
  run "$out/t1-hits-core.txt" "$t" -F -e "$t"
done

: >"$out/t1-hits-wide.txt"
for t in 'prompt user' 'prompt the user' 'ask user' 'asks the user' 'wait for the user' 'user approval' \
  'confirm with the user' 'confirm before' 'present to user' 'present to the user' 'y/n' 'yes/no' 'yes / no' \
  'STOP AND WAIT' '--interactive' 'outstanding decisions' 'user decision'; do
  run "$out/t1-hits-wide.txt" "$t" -F -e "$t"
done

: >"$out/t1-hits-scripts.txt"
for t in 'input(' 'getpass' 'read -p' 'read -r -p' 'click.confirm' 'click.prompt' 'questionary'; do
  runs "$out/t1-hits-scripts.txt" "$t" -F -e "$t"
done
runs "$out/t1-hits-scripts.txt" 'select (start of a shell line)' -E -e '^[[:space:]]*select '

wc -l "$out"/t1-hits-*.txt
